const API = "http://127.0.0.1:8000/api/v1";

let productos = [];
let pedido = [];
let sesion = null;
let claveIdempotencia = null;
let filtroTag = "Todos";
let ultimoPedidoId = null;
let productosAdmin = [];
let revisionPagos = null;

const ESTADOS = {
    pendiente_pago: "Pendiente de pago",
    pagado: "Pagado",
    en_preparacion: "En preparación",
    despachado: "En camino",
    entregado: "Entregado",
    cancelado: "Anulado"
};

const PASOS = ["pendiente_pago", "pagado", "en_preparacion", "despachado", "entregado"];

const SIGUIENTE_ESTADO = {
    pagado: "en_preparacion",
    en_preparacion: "despachado",
    despachado: "entregado"
};

const $ = id => document.getElementById(id);

function esc(texto) {
    const div = document.createElement("div");
    div.textContent = texto == null ? "" : String(texto);
    return div.innerHTML;
}

function formatearPrecio(numero) {
    return "$" + Number(numero).toLocaleString("es-CL");
}

const ZONA_LOCAL = "America/Santiago";

function formatearFecha(iso) {
    return new Date(iso).toLocaleString("es-CL", { dateStyle: "short", timeStyle: "short", timeZone: ZONA_LOCAL });
}

function hoyLocal() {
    return new Intl.DateTimeFormat("en-CA", { timeZone: ZONA_LOCAL }).format(new Date());
}

function nuevaClave() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return Date.now() + "-" + Math.random().toString(16).slice(2);
}

let temporizadorAviso = null;
function avisar(mensaje, tipo = "ok") {
    const aviso = $("aviso");
    aviso.textContent = mensaje;
    aviso.className = "aviso " + tipo;
    aviso.hidden = false;
    clearTimeout(temporizadorAviso);
    temporizadorAviso = setTimeout(() => { aviso.hidden = true; }, 5000);
}

class ErrorApi extends Error {
    constructor(mensaje, status, codigo) {
        super(codigo ? `${mensaje} (código ${codigo})` : mensaje);
        this.status = status;
        this.codigo = codigo;
    }
}

async function api(metodo, ruta, cuerpo, headersExtra = {}) {
    const headers = { ...headersExtra };
    if (cuerpo !== undefined) headers["Content-Type"] = "application/json";
    if (sesion) headers["Authorization"] = "Bearer " + sesion.token;

    let respuesta;
    try {
        respuesta = await fetch(API + ruta, {
            method: metodo,
            headers,
            body: cuerpo !== undefined ? JSON.stringify(cuerpo) : undefined
        });
    } catch (e) {
        throw new ErrorApi("No hay conexión con el servidor. Intenta de nuevo en un momento.", 0, null);
    }

    const requestId = respuesta.headers.get("X-Request-Id");
    const codigo = requestId ? requestId.slice(0, 8) : null;
    console.info(`[api] ${metodo} ${ruta} -> ${respuesta.status} request_id=${requestId}`);

    if (respuesta.status === 204) return null;
    const datos = await respuesta.json().catch(() => ({}));

    if (respuesta.status === 401 && sesion) {
        cerrarSesionLocal();
        throw new ErrorApi("Tu sesión expiró, vuelve a entrar.", 401, null);
    }
    if (!respuesta.ok) {
        const detalle = Array.isArray(datos.detail) ? "Revisa los datos ingresados." : datos.detail;
        throw new ErrorApi(detalle || "Ocurrió un error (" + respuesta.status + ")", respuesta.status, codigo);
    }
    return datos;
}

async function cargarMenu() {
    $("menuEstado").hidden = false;
    $("menuEstado").className = "estado-carga";
    $("menuEstado").textContent = "Cargando el menú...";
    try {
        productos = await api("GET", "/products");
        $("statProductos").textContent = productos.filter(p => p.disponible).length;
        if (productos.length === 0) {
            $("menuEstado").textContent = "Hoy no hay preparaciones en el menú.";
        } else {
            $("menuEstado").hidden = true;
        }
        renderizarFiltros();
        renderizarMenu();
        renderizarPedido();
    } catch (error) {
        $("menuGrid").innerHTML = "";
        $("menuEstado").className = "error-caja";
        $("menuEstado").innerHTML = "No pudimos cargar el menú. " + esc(error.message) +
            ' <button type="button" class="btn-chip" id="btnReintentarMenu">Reintentar</button>';
        $("btnReintentarMenu").addEventListener("click", cargarMenu);
    }
}

function buscarProducto(id) {
    return productos.find(p => p.id === id);
}

function renderizarFiltros() {
    const tags = ["Todos", ...new Set(productos.map(p => p.tag))];
    if (!tags.includes(filtroTag)) filtroTag = "Todos";
    $("filtros").innerHTML = tags.map(tag =>
        `<button type="button" class="btn-chip ${tag === filtroTag ? "activo" : ""}" data-filtro="${esc(tag)}">${esc(tag)}</button>`
    ).join("");
}

function imagenProducto(id) {
    return `images/${esc(id)}.jpg`;
}

function renderizarMenu() {
    const lista = filtroTag === "Todos" ? productos : productos.filter(p => p.tag === filtroTag);
    $("menuGrid").innerHTML = lista.map(p => `
        <article class="menu-card ${p.disponible ? "" : "agotado"}" data-producto="${esc(p.id)}">
            <img src="${imagenProducto(p.id)}" alt="${esc(p.nombre)}" class="menu-img" loading="lazy"
                 onerror="this.onerror=null;this.src='images/hero-fitexpress.jpg'">
            <span class="tag">${esc(p.tag)}</span>
            <h3>${esc(p.nombre)}</h3>
            <p>${esc(p.descripcion)}</p>
            <div class="card-pie">
                <span class="precio">${formatearPrecio(p.precio)}</span>
                <span class="kcal">${esc(p.calorias)} kcal</span>
            </div>
            <div class="acciones">
                <button type="button" class="btn-chip" data-ver-detalle="${esc(p.id)}">Ver detalle</button>
                ${p.disponible
                    ? `<button type="button" class="btn btn-primary" data-agregar="${esc(p.id)}">Agregar</button>`
                    : `<span class="etiqueta-agotado">Agotado por hoy</span>`}
            </div>
        </article>
    `).join("");
}

async function mostrarDetalle(id) {
    $("detalle").hidden = false;
    $("detalleContenido").innerHTML = "<p>Cargando...</p>";
    $("detalle").scrollIntoView({ behavior: "smooth" });
    try {
        const p = await api("GET", "/products/" + encodeURIComponent(id));
        $("detalleContenido").innerHTML = `
            <img src="${imagenProducto(p.id)}" alt="${esc(p.nombre)}" class="detalle-img" loading="lazy"
                 onerror="this.onerror=null;this.src='images/hero-fitexpress.jpg'">
            <span class="tag">${esc(p.tag)}</span>
            <h3>${esc(p.nombre)}</h3>
            <p>${esc(p.descripcion)}</p>
            <p><strong>${esc(p.calorias)} kcal</strong> aproximadas por porción</p>
            <ul>${p.ingredientes.map(i => `<li>${esc(i)}</li>`).join("")}</ul>
            <p class="precio">${formatearPrecio(p.precio)}</p>
            ${p.disponible
                ? `<button type="button" class="btn btn-primary" data-agregar="${esc(p.id)}">Agregar al pedido</button>`
                : `<span class="etiqueta-agotado">Agotado por hoy</span>`}
        `;
    } catch (error) {
        $("detalleContenido").innerHTML = `<p class="error">${esc(error.message)}</p>`;
    }
}

function cambioEnCarrito() {
    claveIdempotencia = null;
    $("pedidoConfirmado").hidden = true;
    $("pedidoError").hidden = true;
    renderizarPedido();
}

function agregarAlPedido(id) {
    const item = pedido.find(p => p.id === id);
    if (item) {
        if (item.cantidad >= 10) return avisar("Máximo 10 unidades por preparación.", "error");
        item.cantidad += 1;
    } else {
        pedido.push({ id, cantidad: 1 });
    }
    cambioEnCarrito();
    avisar("Agregado a tu pedido");
}

function cambiarCantidad(id, delta) {
    const item = pedido.find(p => p.id === id);
    if (!item) return;
    item.cantidad = Math.min(10, item.cantidad + delta);
    if (item.cantidad <= 0) pedido = pedido.filter(p => p.id !== id);
    cambioEnCarrito();
}

function vaciarPedido() {
    pedido = [];
    cambioEnCarrito();
}

function renderizarPedido() {
    const totalItems = pedido.reduce((acc, item) => acc + item.cantidad, 0);
    $("navCartCount").textContent = totalItems;

    const vacio = pedido.length === 0;
    $("pedidoVacio").hidden = !vacio;
    $("pedidoTabla").hidden = vacio;
    $("pedidoAcciones").hidden = vacio;
    if (vacio) return;

    let total = 0;
    $("pedidoBody").innerHTML = pedido.map(item => {
        const producto = buscarProducto(item.id);
        if (!producto) return "";
        const subtotal = producto.precio * item.cantidad;
        total += subtotal;
        return `
            <tr>
                <td>${esc(producto.nombre)}</td>
                <td class="cantidad">
                    <button type="button" class="btn-cantidad" data-menos="${esc(item.id)}" aria-label="Quitar uno">−</button>
                    <span>${item.cantidad}</span>
                    <button type="button" class="btn-cantidad" data-mas="${esc(item.id)}" aria-label="Agregar uno">+</button>
                </td>
                <td>${formatearPrecio(subtotal)}</td>
                <td><button type="button" class="btn-quitar" data-quitar="${esc(item.id)}">Quitar</button></td>
            </tr>`;
    }).join("");
    $("pedidoTotal").textContent = formatearPrecio(total);
}

async function confirmarPedido() {
    if (pedido.length === 0) return;
    if (!sesion) {
        avisar("Entra a tu cuenta para confirmar el pedido.", "error");
        $("cuenta").scrollIntoView({ behavior: "smooth" });
        return;
    }
    if (sesion.rol !== "cliente") {
        return avisar("El operador no puede hacer pedidos.", "error");
    }

    if (!claveIdempotencia) claveIdempotencia = nuevaClave();

    const boton = $("btnConfirmarPedido");
    boton.disabled = true;
    boton.textContent = "Confirmando...";
    $("pedidoError").hidden = true;
    try {
        const items = pedido.map(item => ({ product_id: item.id, cantidad: item.cantidad }));
        const creado = await api("POST", "/orders", { items }, { "Idempotency-Key": claveIdempotencia });
        ultimoPedidoId = creado.id;
        const unidades = creado.items.reduce((acc, i) => acc + i.cantidad, 0);
        pedido = [];
        claveIdempotencia = null;
        renderizarPedido();
        $("pedidoConfirmadoTexto").textContent =
            `Pedido ${creado.id}: ${unidades} preparación(es) por ${formatearPrecio(creado.total)}. ` +
            `Se despacha a ${creado.direccion_entrega} cuando se confirme el pago.`;
        $("pedidoConfirmado").hidden = false;
        cargarMenu();
        cargarMisPedidos();
    } catch (error) {
        if (error.status === 409 || error.status === 404 || error.status === 422) claveIdempotencia = null;
        const reintento = error.status === 0 || error.status >= 500
            ? " Puedes volver a intentar: no se duplicará tu pedido." : "";
        $("pedidoError").textContent = "No se pudo confirmar el pedido. " + error.message + reintento;
        $("pedidoError").hidden = false;
    } finally {
        boton.disabled = false;
        boton.textContent = "Confirmar pedido";
    }
}

async function pagarPedido(id) {
    const ventana = window.open("", "pasarelaFitExpress", "width=480,height=640");
    try {
        const pago = await api("POST", "/payments", { order_id: id });
        if (pago.estado !== "iniciado" || !pago.url_pago) {
            if (ventana) ventana.close();
            avisar("Este pedido ya tiene su pago " + pago.estado + ".");
            return cargarMisPedidos();
        }
        if (ventana) {
            ventana.location = pago.url_pago;
            avisar(`Se abrió la pasarela para pagar ${formatearPrecio(pago.monto)}. Vuelve aquí cuando termines.`);
        } else {
            avisar("Tu navegador bloqueó la ventana de pago. Permite ventanas emergentes e intenta de nuevo.", "error");
        }
        esperarPagos();
        cargarMisPedidos();
    } catch (error) {
        if (ventana) ventana.close();
        avisar(error.message, "error");
    }
}

function esperarPagos() {
    clearInterval(revisionPagos);
    let vueltas = 0;
    revisionPagos = setInterval(async () => {
        vueltas += 1;
        const lista = await cargarMisPedidos(true);
        const pendientes = (lista || []).some(p => p.pago && p.pago.estado === "iniciado");
        if (!pendientes || vueltas > 60 || !sesion) clearInterval(revisionPagos);
    }, 3000);
}

async function anularPedido(id) {
    if (!confirm("¿Seguro que quieres anular el pedido " + id + "?")) return;
    try {
        await api("PATCH", `/orders/${encodeURIComponent(id)}/cancelar`);
        avisar("Pedido anulado.");
        cargarMisPedidos();
        cargarMenu();
    } catch (error) {
        avisar(error.message, "error");
    }
}

const CONSULTA_MIS_PEDIDOS = `{
  misPedidos(limite: 10) {
    id estado total creadoEn
    items { nombre cantidad subtotal disponibleHoy }
    pago { estado monto }
  }
}`;

function barraPasos(estado) {
    if (estado === "cancelado") return `<div class="pasos anulado">Pedido anulado</div>`;
    const actual = PASOS.indexOf(estado);
    return `<ol class="pasos">${PASOS.map((p, i) =>
        `<li class="${i <= actual ? "hecho" : ""}">${esc(ESTADOS[p])}</li>`).join("")}</ol>`;
}

function textoPago(p) {
    if (p.pagoNoDisponible) return `<p class="pedido-meta parcial">No pudimos leer el estado del pago en este momento.</p>`;
    if (!p.pago) return "";
    const textos = { iniciado: "Pago en proceso", aprobado: "Pago aprobado", rechazado: "Pago rechazado, puedes intentar de nuevo" };
    return `<p class="pedido-meta pago-${esc(p.pago.estado)}">${esc(textos[p.pago.estado] || p.pago.estado)}</p>`;
}

function tarjetaPedido(p, acciones, conPasos) {
    return `
        <article class="pedido-card" data-pedido="${esc(p.id)}">
            <div class="pedido-card-top">
                <strong>${esc(p.id)}</strong>
                <span class="estado estado-${esc(p.estado)}">${esc(ESTADOS[p.estado] || p.estado)}</span>
            </div>
            <p class="pedido-meta">${formatearFecha(p.creadoEn || p.creado_en)} · ${formatearPrecio(p.total)}</p>
            ${conPasos ? barraPasos(p.estado) : ""}
            <ul class="pedido-items">
                ${p.items.map(i => `<li>${esc(i.cantidad)} × ${esc(i.nombre)}${i.disponibleHoy === false ? ' <span class="agotado-hoy">(hoy agotado)</span>' : ""}</li>`).join("")}
            </ul>
            ${textoPago(p)}
            <div class="pedido-acciones">${acciones}</div>
        </article>`;
}

async function cargarMisPedidos(silencioso = false) {
    if (!sesion || sesion.rol !== "cliente") return null;
    if (!silencioso) $("misPedidosEstado").textContent = "Cargando...";
    try {
        const respuesta = await api("POST", "/graphql", { query: CONSULTA_MIS_PEDIDOS });
        if (!respuesta.data || !respuesta.data.misPedidos) {
            const msj = respuesta.errors && respuesta.errors[0] ? respuesta.errors[0].message : "Error desconocido";
            $("misPedidosEstado").textContent = "No pudimos cargar tus pedidos: " + msj;
            $("misPedidosLista").innerHTML = "";
            return null;
        }
        const lista = respuesta.data.misPedidos;
        if (respuesta.errors) {
            lista.forEach(p => { if (!p.pago) p.pagoNoDisponible = true; });
        }
        $("misPedidosEstado").textContent = lista.length ? "" : "Aún no tienes pedidos.";
        $("misPedidosLista").innerHTML = lista.map(p => {
            let acciones = "";
            if (p.estado === "pendiente_pago") {
                const enProceso = p.pago && p.pago.estado === "iniciado";
                acciones = `<button type="button" class="btn btn-primary" data-pagar="${esc(p.id)}">${enProceso ? "Continuar pago" : "Pagar"}</button>` +
                    `<button type="button" class="btn btn-outline" data-anular="${esc(p.id)}">Anular</button>`;
            }
            return tarjetaPedido(p, acciones, true);
        }).join("");
        return lista;
    } catch (error) {
        $("misPedidosEstado").textContent = error.message;
        return null;
    }
}

async function cargarPerfil() {
    if (!sesion || sesion.rol !== "cliente") return;
    const perfil = await api("GET", "/clients/me");
    $("perfilEmail").value = perfil.email;
    $("perfilNombre").value = perfil.nombre;
    $("perfilDireccion").value = perfil.direccion;
    $("perfilTelefono").value = perfil.telefono || "";
    sesion.nombre = perfil.nombre.split(" ")[0];
    $("navUsuario").textContent = sesion.nombre;
    $("sesionNombre").textContent = sesion.nombre;
}

function limpiarDatosPersonales() {
    $("formPerfil").reset();
    $("perfilEmail").value = "";
    ["errorPerfilNombre", "errorPerfilDireccion", "errorPerfilTelefono"].forEach(id => { $(id).textContent = ""; });
    $("misPedidosLista").innerHTML = "";
    $("misPedidosEstado").textContent = "";
    $("panelPedidos").innerHTML = "";
    $("panelStock").innerHTML = "";
    $("panelVentas").innerHTML = "";
    $("pedidoConfirmado").hidden = true;
    limpiarFormProducto();
}

async function guardarPerfil(evento) {
    evento.preventDefault();
    const datos = {
        nombre: $("perfilNombre").value.trim(),
        direccion: $("perfilDireccion").value.trim(),
        telefono: $("perfilTelefono").value.trim() || null
    };
    const reglas = [
        ["perfilNombre", "errorPerfilNombre", datos.nombre.length >= 2, "Ingresa tu nombre completo."],
        ["perfilDireccion", "errorPerfilDireccion", datos.direccion.length >= 5, "Ingresa una dirección de entrega."],
        ["perfilTelefono", "errorPerfilTelefono", !datos.telefono || /^[0-9+\s]{7,15}$/.test(datos.telefono), "Revisa el formato del teléfono."]
    ];
    let ok = true;
    reglas.forEach(([input, error, valido, mensaje]) => {
        mostrarError(input, error, valido ? "" : mensaje);
        if (!valido) ok = false;
    });
    if (!ok) return;
    try {
        await api("PUT", "/clients/me", datos);
        avisar("Datos guardados.");
        await cargarPerfil();
    } catch (error) {
        avisar(error.message, "error");
    }
}

async function cargarPanel() {
    if (!sesion || sesion.rol !== "operador") return;
    try {
        const [pedidos, stock, ventas] = await Promise.all([
            api("GET", "/orders"),
            api("GET", "/admin/products"),
            api("GET", "/orders/reporte/diario")
        ]);
        productosAdmin = stock;

        $("panelPedidos").innerHTML = pedidos.length ? pedidos.map(p => {
            const siguiente = SIGUIENTE_ESTADO[p.estado];
            const acciones = siguiente
                ? `<button type="button" class="btn btn-primary" data-avanzar="${esc(p.id)}" data-estado="${siguiente}">Marcar ${esc(ESTADOS[siguiente].toLowerCase())}</button>`
                : "";
            return tarjetaPedido(p, acciones, false);
        }).join("") : "<p>No hay pedidos todavía.</p>";

        $("panelStock").innerHTML = stock.filter(p => p.activo).map(p => `
            <tr data-fila-producto="${esc(p.id)}">
                <td>${esc(p.nombre)}</td>
                <td>${formatearPrecio(p.precio)}</td>
                <td><input type="number" min="0" max="1000" value="${esc(p.stock)}" class="input-stock" id="stock-${esc(p.id)}" aria-label="Stock de ${esc(p.nombre)}"></td>
                <td class="acciones-fila">
                    <button type="button" class="btn-chip" data-guardar-stock="${esc(p.id)}">Guardar</button>
                    <button type="button" class="btn-chip" data-editar-producto="${esc(p.id)}">Editar</button>
                    <button type="button" class="btn-chip peligro" data-retirar-producto="${esc(p.id)}">Retirar</button>
                </td>
            </tr>`).join("");

        const hoy = ventas.filter(v => v.dia === hoyLocal());
        $("panelVentas").innerHTML = hoy.length ? hoy.map(v => `
            <tr><td>${esc(v.nombre)}</td><td>${esc(v.unidades)}</td><td>${formatearPrecio(v.ventas)}</td></tr>`).join("")
            : `<tr><td colspan="3">Sin ventas pagadas hoy.</td></tr>`;
    } catch (error) {
        avisar(error.message, "error");
    }
}

async function avanzarEstado(id, estado) {
    try {
        await api("PATCH", `/orders/${encodeURIComponent(id)}/estado`, { estado });
        avisar(`Pedido ${id}: ${ESTADOS[estado]}`);
        cargarPanel();
    } catch (error) {
        avisar(error.message, "error");
    }
}

async function guardarStock(id) {
    const valor = parseInt($("stock-" + id).value, 10);
    if (isNaN(valor) || valor < 0) return avisar("El stock debe ser un número mayor o igual a 0.", "error");
    try {
        await api("PATCH", `/products/${encodeURIComponent(id)}/stock`, { stock: valor });
        avisar("Stock actualizado.");
        cargarMenu();
        cargarPanel();
    } catch (error) {
        avisar(error.message, "error");
    }
}

function limpiarFormProducto() {
    $("formProducto").reset();
    $("prodEditando").value = "";
    $("campoProdId").hidden = false;
    $("tituloFormProducto").textContent = "Nuevo producto";
    $("btnGuardarProducto").textContent = "Agregar al menú";
    $("btnCancelarEdicion").hidden = true;
    $("errorProducto").textContent = "";
}

function editarProducto(id) {
    const p = productosAdmin.find(x => x.id === id);
    if (!p) return;
    $("prodEditando").value = p.id;
    $("campoProdId").hidden = true;
    $("prodNombre").value = p.nombre;
    $("prodTag").value = p.tag;
    $("prodPrecio").value = p.precio;
    $("prodDescripcion").value = p.descripcion;
    $("prodIngredientes").value = (p.ingredientes || []).join(", ");
    $("prodCalorias").value = p.calorias;
    $("prodStock").value = p.stock;
    $("tituloFormProducto").textContent = "Editar " + p.nombre;
    $("btnGuardarProducto").textContent = "Guardar cambios";
    $("btnCancelarEdicion").hidden = false;
    $("formProducto").scrollIntoView({ behavior: "smooth" });
}

async function guardarProducto(evento) {
    evento.preventDefault();
    $("errorProducto").textContent = "";
    const editando = $("prodEditando").value;
    const datos = {
        nombre: $("prodNombre").value.trim(),
        tag: $("prodTag").value.trim(),
        precio: parseInt($("prodPrecio").value, 10),
        descripcion: $("prodDescripcion").value.trim(),
        ingredientes: $("prodIngredientes").value.split(",").map(x => x.trim()).filter(Boolean),
        calorias: parseInt($("prodCalorias").value, 10),
        stock: parseInt($("prodStock").value, 10)
    };
    if (!editando) datos.id = $("prodId").value.trim();
    if (!datos.nombre || !datos.tag || !(datos.precio > 0) || datos.descripcion.length < 5 ||
        datos.ingredientes.length === 0 || isNaN(datos.calorias) || isNaN(datos.stock) ||
        (!editando && !/^[a-z0-9-]{3,40}$/.test(datos.id))) {
        $("errorProducto").textContent = "Completa todos los campos (código en minúsculas y guiones, precio mayor a 0).";
        return;
    }
    try {
        if (editando) {
            await api("PUT", `/products/${encodeURIComponent(editando)}`, datos);
            avisar("Producto actualizado.");
        } else {
            await api("POST", "/products", datos);
            avisar("Producto agregado al menú.");
        }
        limpiarFormProducto();
        cargarPanel();
        cargarMenu();
    } catch (error) {
        $("errorProducto").textContent = error.message;
    }
}

async function retirarProducto(id) {
    if (!confirm("¿Quitar este producto del menú? Los pedidos anteriores no se borran.")) return;
    try {
        await api("DELETE", `/products/${encodeURIComponent(id)}`);
        avisar("Producto retirado del menú.");
        cargarPanel();
        cargarMenu();
    } catch (error) {
        avisar(error.message, "error");
    }
}

function actualizarVistaSesion() {
    const rol = sesion ? sesion.rol : null;
    document.querySelectorAll("[data-solo]").forEach(el => {
        const solo = el.dataset.solo;
        el.hidden = !((solo === "anonimo" && !rol) || (solo === "sesion" && rol) ||
            (solo === "cliente" && rol === "cliente") || (solo === "operador" && rol === "operador"));
    });
    $("mis-pedidos").hidden = rol !== "cliente";
    $("mi-cuenta").hidden = rol !== "cliente";
    $("panel").hidden = rol !== "operador";
    $("formLogin").hidden = Boolean(rol) || pestanaActiva !== "login";
    $("formRegistro").hidden = Boolean(rol) || pestanaActiva !== "registro";
    document.querySelector(".tabs").hidden = Boolean(rol);
    $("sesionActiva").hidden = !rol;
    if (rol) {
        $("navUsuario").textContent = sesion.nombre;
        $("sesionNombre").textContent = sesion.nombre;
    }
}

async function iniciarSesion(email, password) {
    const datos = await api("POST", "/auth/login", { email, password });
    sesion = { token: datos.access_token, rol: datos.rol, nombre: "Operador" };
    if (sesion.rol === "cliente") {
        try {
            await cargarPerfil();
        } catch (error) {
            sesion = null;
            throw error;
        }
    }
    actualizarVistaSesion();
    if (sesion.rol === "cliente") {
        cargarMisPedidos();
    } else {
        cargarPanel();
    }
}

function cerrarSesionLocal() {
    sesion = null;
    clearInterval(revisionPagos);
    limpiarDatosPersonales();
    cambiarPestana("login");
}

async function cerrarSesion() {
    try { await api("POST", "/auth/logout"); } catch (e) { }
    cerrarSesionLocal();
    avisar("Sesión cerrada.");
}

let pestanaActiva = "login";
function cambiarPestana(nombre) {
    pestanaActiva = nombre;
    document.querySelectorAll(".tab").forEach(t => t.classList.toggle("activa", t.dataset.tab === nombre));
    actualizarVistaSesion();
}

function mostrarError(inputId, errorId, mensaje) {
    $(inputId).classList.toggle("invalido", Boolean(mensaje));
    $(errorId).textContent = mensaje || "";
}

function validarRegistro() {
    let esValido = true;
    const datos = {
        nombre: $("nombre").value.trim(),
        email: $("email").value.trim(),
        direccion: $("direccion").value.trim(),
        telefono: $("telefono").value.trim(),
        password: $("password").value
    };

    const reglas = [
        ["nombre", "errorNombre", datos.nombre.length >= 2, "Ingresa tu nombre completo."],
        ["email", "errorEmail", /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(datos.email), "Ingresa un email válido."],
        ["direccion", "errorDireccion", datos.direccion.length >= 5, "Ingresa una dirección de entrega."],
        ["telefono", "errorTelefono", datos.telefono === "" || /^[0-9+\s]{7,15}$/.test(datos.telefono), "Revisa el formato del teléfono."],
        ["password", "errorPassword", datos.password.length >= 8, "La contraseña debe tener al menos 8 caracteres."]
    ];
    reglas.forEach(([input, error, ok, mensaje]) => {
        mostrarError(input, error, ok ? "" : mensaje);
        if (!ok) esValido = false;
    });
    return { esValido, datos };
}

document.addEventListener("click", (evento) => {
    const t = evento.target;
    const boton = selector => t.closest(selector);

    if (boton("[data-agregar]")) return agregarAlPedido(boton("[data-agregar]").dataset.agregar);
    if (boton("[data-ver-detalle]")) return mostrarDetalle(boton("[data-ver-detalle]").dataset.verDetalle);
    if (boton("[data-quitar]")) { pedido = pedido.filter(p => p.id !== boton("[data-quitar]").dataset.quitar); return cambioEnCarrito(); }
    if (boton("[data-mas]")) return cambiarCantidad(boton("[data-mas]").dataset.mas, 1);
    if (boton("[data-menos]")) return cambiarCantidad(boton("[data-menos]").dataset.menos, -1);
    if (boton("[data-filtro]")) { filtroTag = boton("[data-filtro]").dataset.filtro; renderizarFiltros(); return renderizarMenu(); }
    if (boton("[data-pagar]")) return pagarPedido(boton("[data-pagar]").dataset.pagar);
    if (boton("[data-anular]")) return anularPedido(boton("[data-anular]").dataset.anular);
    if (boton("[data-avanzar]")) return avanzarEstado(boton("[data-avanzar]").dataset.avanzar, boton("[data-avanzar]").dataset.estado);
    if (boton("[data-guardar-stock]")) return guardarStock(boton("[data-guardar-stock]").dataset.guardarStock);
    if (boton("[data-editar-producto]")) return editarProducto(boton("[data-editar-producto]").dataset.editarProducto);
    if (boton("[data-retirar-producto]")) return retirarProducto(boton("[data-retirar-producto]").dataset.retirarProducto);
    if (boton(".tab")) return cambiarPestana(boton(".tab").dataset.tab);
});

$("btnVaciarPedido").addEventListener("click", vaciarPedido);
$("btnConfirmarPedido").addEventListener("click", confirmarPedido);
$("btnPagarConfirmado").addEventListener("click", () => {
    if (ultimoPedidoId) pagarPedido(ultimoPedidoId);
    $("pedidoConfirmado").hidden = true;
});
$("btnActualizarPedidos").addEventListener("click", () => cargarMisPedidos());
$("btnActualizarPanel").addEventListener("click", cargarPanel);
$("btnSalir").addEventListener("click", cerrarSesion);
$("formPerfil").addEventListener("submit", guardarPerfil);
$("formProducto").addEventListener("submit", guardarProducto);
$("btnCancelarEdicion").addEventListener("click", limpiarFormProducto);

$("navToggle").addEventListener("click", () => {
    const abierto = $("mainNav").classList.toggle("abierto");
    $("navToggle").setAttribute("aria-expanded", abierto);
});

$("mainNav").addEventListener("click", (evento) => {
    if (evento.target.tagName === "A") {
        $("mainNav").classList.remove("abierto");
        $("navToggle").setAttribute("aria-expanded", "false");
    }
});

$("formLogin").addEventListener("submit", async (evento) => {
    evento.preventDefault();
    $("errorLogin").textContent = "";
    const email = $("loginEmail").value.trim();
    const password = $("loginPassword").value;
    if (!email || !password) {
        $("errorLogin").textContent = "Ingresa tu email y contraseña.";
        return;
    }
    const boton = $("formLogin").querySelector("button[type=submit]");
    boton.disabled = true;
    try {
        await iniciarSesion(email, password);
        $("formLogin").reset();
        if (sesion) avisar("¡Bienvenido/a, " + sesion.nombre + "!");
    } catch (error) {
        $("errorLogin").textContent = error.message;
    } finally {
        boton.disabled = false;
    }
});

$("formRegistro").addEventListener("submit", async (evento) => {
    evento.preventDefault();
    $("errorRegistro").textContent = "";
    const { esValido, datos } = validarRegistro();
    if (!esValido) return;
    if (!datos.telefono) delete datos.telefono;
    try {
        await api("POST", "/auth/registro", datos);
        await iniciarSesion(datos.email, datos.password);
        $("formRegistro").reset();
        avisar("Cuenta creada. ¡Ya puedes pedir!");
    } catch (error) {
        $("errorRegistro").textContent = error.message;
    }
});

actualizarVistaSesion();
renderizarPedido();
cargarMenu();
