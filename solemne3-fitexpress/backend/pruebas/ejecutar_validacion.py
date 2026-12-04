import os
import re
import sys
import json
import time
import uuid
import socket
import sqlite3
import hashlib
import getpass
import platform
import subprocess
import traceback
import xml.etree.ElementTree as ET
from datetime import datetime
from zoneinfo import ZoneInfo

import httpx
from playwright.sync_api import sync_playwright, expect

AQUI = os.path.dirname(os.path.abspath(__file__))
BACK = os.path.dirname(AQUI)
RAIZ = os.path.dirname(BACK)
sys.path.insert(0, BACK)
sys.path.insert(0, AQUI)

from iniciar import leer_env
from plan import PRUEBAS, CRITERIOS, VIEWPORT_ESCRITORIO, VIEWPORT_MOVIL, VERSION_PLAN

API = "http://127.0.0.1:8000/api/v1"
FRONT = "http://127.0.0.1:5500"
TZ = ZoneInfo("America/Santiago")
PUERTOS = [8000, 8100, 9001, 9002, 9003, 9004, 9005, 9100, 5500]
ENTORNO_E2E = {"LIMITE_POR_MINUTO": "3000", "LIMITE_LOGIN_POR_MINUTO": "300"}


def ahora():
    return datetime.now(TZ)


def hora(dt=None):
    return (dt or ahora()).strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")


class Fallo(Exception):
    pass


class Bloqueo(Exception):
    pass


def ocultar(dato):
    if isinstance(dato, dict):
        return {k: ("***" if k.lower() in ("password", "access_token", "token") else ocultar(v)) for k, v in dato.items()}
    if isinstance(dato, list):
        return [ocultar(x) for x in dato]
    return dato


def json_o_texto(texto):
    if texto is None:
        return None
    try:
        return ocultar(json.loads(texto))
    except Exception:
        return texto[:500]


def terminar(proceso):
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proceso.pid), "/T", "/F"], capture_output=True)
    else:
        proceso.terminate()
    proceso.wait(timeout=30)


def consultar(base, sql, params=()):
    ruta = os.path.join(BACK, base)
    con = sqlite3.connect(f"file:{ruta}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    filas = [dict(f) for f in con.execute(sql, params).fetchall()]
    con.close()
    return filas


def modificar(base, sql, params=()):
    con = sqlite3.connect(os.path.join(BACK, base))
    con.execute(sql, params)
    con.commit()
    con.close()


class Backend:
    def __init__(self, carpeta_logs):
        self.logs = carpeta_logs
        self.principal = None
        self.aparte = {}
        self.env = dict(os.environ)
        self.env.update(leer_env())
        self.env["PYTHONUNBUFFERED"] = "1"

    def _archivo(self, nombre):
        return open(os.path.join(self.logs, nombre), "a", encoding="utf-8")

    def esperar(self, puerto, segundos=40):
        for _ in range(segundos * 2):
            try:
                if httpx.get(f"http://127.0.0.1:{puerto}/health", timeout=1).status_code == 200:
                    return True
            except httpx.RequestError:
                pass
            time.sleep(0.5)
        raise RuntimeError(f"El puerto {puerto} no respondio")

    def iniciar_principal(self, restaurar=False, extra=None):
        env = dict(self.env)
        env.update(extra or {})
        args = [sys.executable, "iniciar.py", "--excepto", "inventory,payments"]
        if restaurar:
            args.append("--restaurar")
        self.principal = subprocess.Popen(args, cwd=BACK, env=env, stdout=self._archivo("backend.log"), stderr=subprocess.STDOUT)
        for p in (8100, 9003, 9002, 9005, 9100, 8000):
            self.esperar(p)
        time.sleep(1.5)

    def detener_principal(self):
        if self.principal:
            terminar(self.principal)
            self.principal = None
        time.sleep(1)

    def iniciar_servicio(self, nombre, puerto, extra=None):
        env = dict(self.env)
        env.update(extra or {})
        self.aparte[nombre] = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", f"{nombre}.main:app", "--host", "127.0.0.1", "--port", str(puerto), "--log-level", "warning"],
            cwd=BACK, env=env, stdout=self._archivo(f"{nombre}.log"), stderr=subprocess.STDOUT)
        self.esperar(puerto)

    def detener_servicio(self, nombre):
        p = self.aparte.pop(nombre, None)
        if p:
            terminar(p)
        time.sleep(0.5)

    def detener_todo(self):
        for n in list(self.aparte):
            self.detener_servicio(n)
        self.detener_principal()

    def buscar_en_logs(self, ids):
        lineas = []
        for archivo in sorted(os.listdir(self.logs)):
            with open(os.path.join(self.logs, archivo), encoding="utf-8", errors="replace") as f:
                for linea in f:
                    if any(i and i in linea for i in ids):
                        lineas.append(f"[{archivo}] {linea.rstrip()}")
        return lineas


class Ejecucion:
    def __init__(self, run, prueba, vp, carpeta):
        self.run = run
        self.prueba = prueba
        self.vp = vp
        self.id = f"{run}-{prueba}-{'MOV' if vp == 'movil' else 'ESC'}"
        self.dir = os.path.join(carpeta, f"{prueba}_{vp}")
        os.makedirs(self.dir, exist_ok=True)
        self.pasos = []
        self.evidencias = []
        self.correlacion = []
        self.respuestas = []
        self.extra_red = []
        self.inicio = ahora()

    def paso(self, texto):
        self.pasos.append(f"{ahora().strftime('%H:%M:%S')} {texto}")

    def verificar(self, condicion, texto):
        self.paso(("OK  " if condicion else "NO  ") + texto)
        if not condicion:
            raise Fallo(texto)

    def _evid(self, tipo, nombre, desc):
        n = len(self.evidencias) + 1
        eid = f"E-{self.id}-{n:02d}"
        self.evidencias.append({"id": eid, "tipo": tipo, "ruta": os.path.relpath(os.path.join(self.dir, nombre), os.path.dirname(os.path.dirname(self.dir))), "descripcion": desc})
        return eid

    def captura(self, objetivo, nombre, desc):
        objetivo.screenshot(path=os.path.join(self.dir, nombre))
        return self._evid("Captura", nombre, desc)

    def guardar(self, nombre, datos, tipo, desc):
        with open(os.path.join(self.dir, nombre), "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        return self._evid(tipo, nombre, desc)

    def persistencia(self, nombre, base, sql, params, desc):
        filas = consultar(base, sql, params)
        self.guardar(nombre, {"base": base, "consulta": sql, "parametros": list(params), "resultado": filas,
                              "momento": hora()}, "Persistencia", desc)
        return filas

    def correlacionar(self, *ids):
        for i in ids:
            if i and i not in self.correlacion:
                self.correlacion.append(i)


class Contexto:
    def __init__(self, run, carpeta, backend):
        self.run = run
        self.carpeta = carpeta
        self.backend = backend
        env = leer_env()
        self.cuentas = {
            "A": (env["DEMO_CLIENTE_A_EMAIL"], env["DEMO_CLIENTE_A_PASSWORD"]),
            "B": (env["DEMO_CLIENTE_B_EMAIL"], env["DEMO_CLIENTE_B_PASSWORD"]),
            "OP": (env["ADMIN_EMAIL"], env["ADMIN_PASSWORD"]),
        }
        self.estado = {}
        self.actual = None
        self.resultados = []

    def token_api(self, cuenta):
        email, clave = self.cuentas[cuenta]
        r = httpx.post(f"{API}/auth/login", json={"email": email, "password": clave}, timeout=10)
        if r.status_code != 200:
            raise Bloqueo(f"No se pudo entrar por API como {cuenta}: {r.status_code}")
        return {"Authorization": "Bearer " + r.json()["access_token"]}

    def user_id(self, email):
        filas = consultar("auth_service/data/auth.db", "SELECT id FROM usuarios WHERE email = ?", (email,))
        return filas[0]["id"] if filas else None


def preparar_pagina(pagina, ctx):
    pagina.route(re.compile(r"fonts\.(googleapis|gstatic)"), lambda r: r.abort())
    pagina.on("dialog", lambda d: d.accept())

    def al_responder(resp):
        if "/api/v1/" in resp.url and ctx.actual is not None:
            ctx.actual.respuestas.append(resp)
            rid = resp.headers.get("x-request-id")
            ctx.actual.correlacionar(rid)
    pagina.on("response", al_responder)


def cerrar_red(ej):
    red = []
    for resp in ej.respuestas:
        req = resp.request
        try:
            cuerpo = resp.text()
        except Exception:
            cuerpo = None
        red.append({
            "metodo": req.method,
            "url": resp.url.replace(API, "/api/v1"),
            "status": resp.status,
            "x_request_id": resp.headers.get("x-request-id"),
            "idempotency_key": req.headers.get("idempotency-key"),
            "authorization": "[omitido]" if req.headers.get("authorization") else None,
            "cuerpo_enviado": json_o_texto(req.post_data),
            "cuerpo_respuesta": json_o_texto(cuerpo),
        })
    red.extend(ej.extra_red)
    if red:
        ej.guardar("red.json", red, "Solicitudes y respuestas",
                   "Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos)")


def visible_nav(pagina, selector):
    if pagina.locator("#navToggle").is_visible() and not pagina.locator(selector).is_visible():
        pagina.click("#navToggle")
    pagina.click(selector)


def abrir(pagina):
    pagina.goto(FRONT)
    pagina.wait_for_selector(".menu-card", timeout=20000)


def entrar(pagina, ctx, cuenta):
    email, clave = ctx.cuentas[cuenta] if cuenta in ctx.cuentas else cuenta
    if pagina.locator("#sesionActiva").is_visible():
        salir(pagina)
    if pagina.locator(".tab[data-tab='login']").is_visible():
        pagina.click(".tab[data-tab='login']")
    pagina.fill("#loginEmail", email)
    pagina.fill("#loginPassword", clave)
    pagina.click("#formLogin button[type=submit]")
    pagina.wait_for_selector("#sesionActiva:not([hidden])", timeout=15000)


def salir(pagina):
    visible_nav(pagina, "#btnSalir")
    pagina.wait_for_selector("#formLogin:not([hidden])", timeout=10000)
    if pagina.locator("#mainNav.abierto").count():
        pagina.click("#navToggle")


def agregar(pagina, producto, veces=1):
    for _ in range(veces):
        pagina.locator(f".menu-card[data-producto='{producto}'] [data-agregar]").click()


def respuestas(ej, metodo, fragmento):
    return [r for r in ej.respuestas if r.request.method == metodo and fragmento in r.url]


def stock(producto):
    return consultar("inventory/data/inventory.db", "SELECT stock FROM productos WHERE id = ?", (producto,))[0]["stock"]


def tarjeta(pagina, pedido_id):
    return pagina.locator(f"#misPedidosLista .pedido-card[data-pedido='{pedido_id}']")


def refrescar_mis_pedidos(pagina):
    pagina.click("#btnActualizarPedidos")
    pagina.wait_for_timeout(1200)


def confirmar_y_leer(pagina):
    pagina.click("#btnConfirmarPedido")
    pagina.wait_for_selector("#pedidoConfirmado:not([hidden])", timeout=15000)
    texto = pagina.locator("#pedidoConfirmadoTexto").inner_text()
    pid = re.search(r"PED-[0-9a-f]+", texto).group(0)
    total = int(re.search(r"\$([\d.]+)\.", texto).group(1).replace(".", ""))
    return pid, total, texto


def pagar_en_pasarela(pagina, boton_selector, decision, ej, nombre_captura):
    with pagina.expect_popup() as info:
        pagina.locator(boton_selector).click()
    popup = info.value
    popup.wait_for_selector("#btnAprobar", timeout=15000)
    ej.captura(popup, f"{nombre_captura}_pasarela.png", "Pasarela de pago simulada (doble de prueba) con el monto del pedido")
    popup.click("#btnAprobar" if decision == "aprobado" else "#btnRechazar")
    popup.wait_for_selector("#resultado", timeout=15000)
    resultado = popup.locator("#resultado").inner_text()
    ej.captura(popup, f"{nombre_captura}_resultado.png", f"Resultado mostrado por la pasarela: {resultado}")
    popup.close()
    return resultado


def p01(ctx, pg, ej):
    abrir(pg)
    ids_ui = pg.eval_on_selector_all(".menu-card", "els => els.map(e => e.dataset.producto)")
    precios_ui = [int(t.replace("$", "").replace(".", "")) for t in pg.locator(".menu-card .precio").all_inner_texts()]
    api = httpx.get(f"{API}/products", timeout=10)
    ej.guardar("api_products.json", {"x_request_id": api.headers.get("x-request-id"), "status": api.status_code, "cuerpo": api.json()},
               "Respuesta API", "Consulta independiente a GET /api/v1/products (sin navegador)")
    datos = api.json()
    ej.verificar(sorted(ids_ui) == sorted(p["id"] for p in datos), f"Ids en pantalla ({len(ids_ui)}) iguales a la API ({len(datos)})")
    ej.verificar(sorted(precios_ui) == sorted(p["precio"] for p in datos), "Precios en pantalla iguales a la API")
    ej.verificar(all("stock" not in p for p in datos), "La API pública no expone el stock exacto")
    ej.verificar(len(respuestas(ej, "GET", "/products")) >= 1, "La pantalla hizo GET /api/v1/products al gateway")
    ej.captura(pg.locator("#menu"), "menu.png", "Pantalla Menú cargada desde la API")


def p03(ctx, pg, ej):
    pg.locator(".menu-card[data-producto='bowl-pollo'] [data-ver-detalle]").click()
    pg.wait_for_selector("#detalleContenido ul li")
    ing_ui = pg.locator("#detalleContenido ul li").all_inner_texts()
    api = httpx.get(f"{API}/products/bowl-pollo", timeout=10).json()
    ej.guardar("api_detalle.json", api, "Respuesta API", "GET /api/v1/products/bowl-pollo")
    ej.verificar(ing_ui == api["ingredientes"], f"Ingredientes en pantalla iguales a la API ({len(ing_ui)})")
    ej.verificar(f"{api['calorias']} kcal" in pg.locator("#detalleContenido").inner_text(), "Calorías mostradas iguales a la API")
    ej.captura(pg.locator("#detalle"), "detalle.png", "Pantalla Detalle de Bowl de Pollo")


def p04(ctx, pg, ej, vp="escritorio"):
    abrir(pg)
    pg.click(".tab[data-tab='registro']")
    pg.fill("#nombre", "A")
    pg.fill("#email", "correo-malo")
    pg.fill("#direccion", "x")
    pg.fill("#password", "123")
    pg.click("#formRegistro button[type=submit]")
    errores = [pg.locator(f"#{e}").inner_text() for e in ("errorNombre", "errorEmail", "errorDireccion", "errorPassword")]
    ej.verificar(all(errores), f"Errores por campo mostrados: {errores}")
    ej.verificar(not respuestas(ej, "POST", "/auth/registro"), "Con datos inválidos no se envió POST /auth/registro")
    ej.captura(pg.locator("#cuenta"), "registro_invalido.png", "Registro con datos inválidos: errores por campo")
    email = f"nuevo.{ctx.run.lower()}.{vp}.{uuid.uuid4().hex[:4]}@correo-prueba.cl"
    pg.fill("#nombre", "Valentina Soto")
    pg.fill("#email", email)
    pg.fill("#direccion", "Av. Matta 845, Santiago")
    pg.fill("#password", "Clave" + uuid.uuid4().hex[:8])
    pg.click("#formRegistro button[type=submit]")
    pg.wait_for_selector("#sesionActiva:not([hidden])", timeout=15000)
    r = respuestas(ej, "POST", "/auth/registro")
    ej.verificar(len(r) == 1 and r[0].status == 201, "POST /auth/registro respondió 201")
    filas = ej.persistencia("clients_db.json", "clients/data/clients.db", "SELECT user_id, nombre, email, direccion FROM perfiles WHERE email = ?", (email,), "Perfil creado en clients.db")
    ej.verificar(len(filas) == 1, "Existe el perfil en clients.db")
    cred = consultar("auth_service/data/auth.db", "SELECT email, length(password_hash) AS largo_hash, length(salt) AS largo_sal FROM usuarios WHERE email = ?", (email,))
    ej.guardar("auth_db.json", {"consulta": "usuarios por email (sin mostrar hash)", "resultado": cred}, "Persistencia", "Credencial guardada como hash con sal en auth.db")
    ej.verificar(len(cred) == 1 and cred[0]["largo_hash"] == 64, "La contraseña quedó como hash (64 caracteres) en auth.db")
    ej.verificar(pg.locator("#navUsuario").inner_text() == "Valentina", "La barra muestra el nombre del perfil")
    ej.captura(pg, "registro_ok.png", "Cuenta creada y sesión iniciada")
    ctx.estado[f"nuevo_{vp}"] = email
    return email


def p05(ctx, pg, ej):
    email, clave = ctx.cuentas["A"]
    if pg.locator("#sesionActiva").is_visible():
        salir(pg)
    pg.click(".tab[data-tab='login']")
    pg.fill("#loginEmail", email)
    pg.fill("#loginPassword", "ClaveEquivocada99")
    pg.click("#formLogin button[type=submit]")
    pg.wait_for_function("document.getElementById('errorLogin').textContent.length > 0")
    texto = pg.locator("#errorLogin").inner_text()
    ej.verificar("Credenciales incorrectas" in texto, f"Mensaje mostrado: '{texto}'")
    ej.verificar(not pg.locator("#sesionActiva").is_visible(), "No quedó sesión iniciada")
    ej.captura(pg.locator("#cuenta"), "clave_incorrecta.png", "Entrada con clave incorrecta")
    entrar(pg, ctx, "A")
    token = pg.evaluate("() => sesion.token")
    salir(pg)
    restos = {c: pg.locator(f"#{c}").input_value() for c in ("perfilEmail", "perfilNombre", "perfilDireccion", "perfilTelefono")}
    ej.guardar("datos_tras_salir.json", restos, "Inspección de página", "Valores del formulario Mi cuenta en la página después de salir")
    ej.verificar(not any(restos.values()), "Después de salir no quedan datos del perfil en la página (control de INC-03)")
    r = httpx.get(f"{API}/clients/me", headers={"Authorization": "Bearer " + token}, timeout=10)
    ej.guardar("token_revocado.json", {"solicitud": "GET /api/v1/clients/me con el token usado antes de salir (token oculto)",
                                       "status": r.status_code, "x_request_id": r.headers.get("x-request-id"), "cuerpo": r.json()},
               "Respuesta API", "Uso del token después de cerrar sesión")
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.verificar(r.status_code == 401, f"Token usado después de salir responde {r.status_code}")
    pg.route(f"{API}/clients/me", lambda r: r.fulfill(status=401, json={"detail": "Sesion invalida o expirada"}))
    pg.fill("#loginEmail", email)
    pg.fill("#loginPassword", clave)
    pg.click("#formLogin button[type=submit]")
    pg.wait_for_function("document.getElementById('errorLogin').textContent.length > 0")
    texto = pg.locator("#errorLogin").inner_text()
    pg.unroute(f"{API}/clients/me")
    ej.paso("Fallo simulado en el navegador: GET /clients/me responde 401 justo después de entrar")
    ej.verificar("sesión expiró" in texto and "Cannot" not in texto and not pg.locator("#sesionActiva").is_visible(),
                 f"Mensaje entendible y sin sesión a medias: '{texto}' (control de INC-01)")
    ej.captura(pg.locator("#cuenta"), "sesion_cae_al_entrar.png", "La sesión deja de ser válida mientras se entra")
    entrar(pg, ctx, "A")
    uid = ctx.user_id(email)
    modificar("auth_service/data/auth.db", "UPDATE sesiones SET expira_en = '2000-01-01T00:00:00+00:00' WHERE user_id = ? AND revocada = 0", (uid,))
    ej.paso("Precondición controlada: se vencieron en auth.db las sesiones activas de la cuenta A")
    pg.click("#btnActualizarPedidos")
    pg.wait_for_selector("#formLogin:not([hidden])", timeout=10000)
    texto = pg.locator("#misPedidosEstado").inner_text() + " " + (pg.locator("#aviso").inner_text() if pg.locator("#aviso").is_visible() else "")
    ej.verificar(not pg.locator("#sesionActiva").is_visible() and pg.locator("#formLogin").is_visible(), "Volvió al formulario de entrada")
    ej.captura(pg, "sesion_vencida.png", "Acción con sesión vencida: vuelve a pedir entrar")
    r401 = [x for x in respuestas(ej, "POST", "/graphql") if x.status == 401]
    ej.verificar(len(r401) >= 1, "El gateway respondió 401 a la acción con sesión vencida")


def p06(ctx, pg, ej, vp="escritorio"):
    entrar(pg, ctx, "A")
    email = ctx.cuentas["A"][0]
    uid = ctx.user_id(email)
    antes = {p: stock(p) for p in ("bowl-pollo", "batido-proteico")}
    precios = {p["id"]: p["precio"] for p in httpx.get(f"{API}/products", timeout=10).json()}
    agregar(pg, "bowl-pollo")
    pg.locator("[data-mas='bowl-pollo']").click()
    agregar(pg, "batido-proteico")
    pg.locator("#pedido").scroll_into_view_if_needed()
    ej.captura(pg.locator("#pedido"), "carrito.png", "Carrito: 2 Bowl de Pollo + 1 Batido Proteico")
    pid, total_ui, texto = confirmar_y_leer(pg)
    r = respuestas(ej, "POST", "/orders")[-1]
    cuerpo = r.json()
    ej.correlacionar(pid, r.headers.get("x-request-id"))
    esperado = precios["bowl-pollo"] * 2 + precios["batido-proteico"]
    ej.verificar(r.status == 201 and cuerpo["id"] == pid, f"POST /orders 201 con id {pid} igual al mostrado")
    ej.verificar(total_ui == cuerpo["total"] == esperado, f"Total en pantalla {total_ui} = respuesta {cuerpo['total']} = precios oficiales {esperado}")
    ej.captura(pg.locator("#pedido"), "pedido_confirmado.png", f"Pedido {pid} confirmado")
    filas = ej.persistencia("orders_db.json", "orders/data/orders.db", "SELECT id, user_id, estado, total, direccion_entrega FROM pedidos WHERE id = ?", (pid,), f"Pedido {pid} en orders.db")
    ej.verificar(len(filas) == 1 and filas[0]["total"] == esperado and filas[0]["estado"] == "pendiente_pago" and filas[0]["user_id"] == uid,
                 "orders.db: pedido existe, total correcto, pendiente_pago y dueño = cuenta A")
    despues = {p: stock(p) for p in antes}
    ej.guardar("inventory_db.json", {"stock_antes": antes, "stock_despues": despues,
                                     "reserva": consultar("inventory/data/inventory.db", "SELECT order_id, estado, items FROM reservas WHERE order_id = ?", (pid,))},
               "Persistencia", "Stock antes y después en inventory.db y reserva del pedido")
    ej.verificar(despues["bowl-pollo"] == antes["bowl-pollo"] - 2 and despues["batido-proteico"] == antes["batido-proteico"] - 1,
                 f"Stock descontado: {antes} -> {despues}")
    salir(pg)
    entrar(pg, ctx, "A")
    pg.locator("#mis-pedidos").scroll_into_view_if_needed()
    expect(tarjeta(pg, pid)).to_be_visible(timeout=10000)
    ej.verificar(tarjeta(pg, pid).locator(".estado").inner_text() == "Pendiente de pago", "En una sesión nueva el pedido aparece en Mis pedidos como Pendiente de pago")
    ej.captura(pg.locator("#mis-pedidos"), "nueva_sesion.png", "Mis pedidos en una sesión nueva")
    ctx.estado[f"pedido_A_{vp}"] = pid
    return pid


def p07(ctx, pg, ej):
    if pg.locator("#sesionActiva").is_visible():
        salir(pg)
    agregar(pg, "snack-energetico")
    antes_post = len(respuestas(ej, "POST", "/orders"))
    pg.click("#btnConfirmarPedido")
    pg.wait_for_timeout(800)
    aviso = pg.locator("#aviso").inner_text()
    ej.verificar("Entra a tu cuenta" in aviso, f"Sin sesión se muestra: '{aviso}'")
    ej.verificar(len(respuestas(ej, "POST", "/orders")) == antes_post, "Sin sesión no se envió POST /orders")
    ej.captura(pg, "sin_sesion.png", "Confirmar sin sesión")
    pg.click("#btnVaciarPedido")
    op = ctx.token_api("OP")
    httpx.patch(f"{API}/products/ensalada-fit/stock", json={"stock": 2}, headers=op, timeout=10)
    ej.paso("Precondición: el operador deja ensalada-fit con stock 2 (PATCH por API)")
    entrar(pg, ctx, "B")
    uid = ctx.user_id(ctx.cuentas["B"][0])
    pedidos_antes = consultar("orders/data/orders.db", "SELECT COUNT(*) AS n FROM pedidos WHERE user_id = ?", (uid,))[0]["n"]
    agregar(pg, "ensalada-fit", 3)
    pg.click("#btnConfirmarPedido")
    pg.wait_for_selector("#pedidoError:not([hidden])", timeout=10000)
    texto = pg.locator("#pedidoError").inner_text()
    ej.verificar("stock" in texto.lower(), f"Mensaje mostrado: '{texto}'")
    r = respuestas(ej, "POST", "/orders")[-1]
    ej.verificar(r.status == 409, f"POST /orders respondió {r.status}")
    ej.captura(pg.locator("#pedido"), "sin_stock.png", "Pedido con más unidades que el stock")
    despues = consultar("orders/data/orders.db", "SELECT COUNT(*) AS n FROM pedidos WHERE user_id = ?", (uid,))[0]["n"]
    ej.guardar("persistencia.json", {"pedidos_de_B_antes": pedidos_antes, "pedidos_de_B_despues": despues, "stock_ensalada": stock("ensalada-fit")},
               "Persistencia", "Pedidos de B y stock de ensalada-fit después del rechazo")
    ej.verificar(despues == pedidos_antes and stock("ensalada-fit") == 2, "No se creó pedido y el stock sigue en 2")
    pg.click("#btnVaciarPedido")
    httpx.patch(f"{API}/products/ensalada-fit/stock", json={"stock": 20}, headers=op, timeout=10)
    ej.paso("Restauración: ensalada-fit vuelve a stock 20")


def p08(ctx, pg, ej):
    entrar(pg, ctx, "B")
    uid = ctx.user_id(ctx.cuentas["B"][0])
    agregar(pg, "snack-energetico")
    perdida = {}

    def interceptar(route):
        if route.request.method == "POST" and not perdida:
            resp = route.fetch()
            perdida["status"] = resp.status
            perdida["cuerpo"] = resp.json()
            perdida["x_request_id"] = resp.headers.get("x-request-id")
            perdida["idempotency_key"] = route.request.headers.get("idempotency-key")
            route.abort("failed")
        else:
            route.continue_()
    pg.route(f"{API}/orders", interceptar)
    try:
        p08_pasos(ctx, pg, ej, uid, perdida)
    finally:
        pg.unroute(f"{API}/orders")


def p08_pasos(ctx, pg, ej, uid, perdida):
    pg.click("#btnConfirmarPedido")
    pg.wait_for_selector("#pedidoError:not([hidden])", timeout=10000)
    texto = pg.locator("#pedidoError").inner_text()
    ej.extra_red.append({"metodo": "POST", "url": "/api/v1/orders", "nota": "respuesta descartada a propósito antes de llegar al navegador",
                         "status": perdida.get("status"), "x_request_id": perdida.get("x_request_id"),
                         "idempotency_key": perdida.get("idempotency_key"), "cuerpo_respuesta": perdida.get("cuerpo")})
    ej.correlacionar(perdida.get("x_request_id"), perdida["cuerpo"].get("id"))
    ej.verificar("no se duplicará" in texto, f"La pantalla ofrece reintentar: '{texto}'")
    ej.captura(pg.locator("#pedido"), "respuesta_perdida.png", "Confirmar con la respuesta perdida")
    pid, _, _ = confirmar_y_leer(pg)
    segundo = respuestas(ej, "POST", "/orders")[-1]
    ej.correlacionar(segundo.headers.get("x-request-id"))
    ej.verificar(segundo.request.headers.get("idempotency-key") == perdida["idempotency_key"], "El reintento usó la misma Idempotency-Key")
    ej.verificar(pid == perdida["cuerpo"]["id"], f"El reintento devolvió el mismo pedido {pid}")
    filas = ej.persistencia("orders_db.json", "orders/data/orders.db", "SELECT id, estado, total FROM pedidos WHERE user_id = ? AND idempotency_key = ?",
                            (uid, perdida["idempotency_key"]), "Pedidos de B con esa Idempotency-Key")
    ej.verificar(len(filas) == 1, f"orders.db tiene {len(filas)} pedido para esa clave")
    ej.captura(pg.locator("#pedido"), "reintento_ok.png", f"Reintento confirmado: {pid}")


def p10(ctx, pg, ej, vp="escritorio", cuenta="A"):
    pid = ctx.estado.get(f"pedido_A_{vp}") if cuenta == "A" else ctx.estado.get(f"pedido_{cuenta}")
    if not pid:
        raise Bloqueo("No existe el pedido de la prueba anterior")
    entrar(pg, ctx, cuenta)
    refrescar_mis_pedidos(pg)
    pg.locator("#mis-pedidos").scroll_into_view_if_needed()
    resultado = pagar_en_pasarela(pg, f".pedido-card[data-pedido='{pid}'] [data-pagar]", "aprobado", ej, "pago")
    ej.verificar(resultado == "Pago aprobado", f"La pasarela muestra '{resultado}'")
    expect(tarjeta(pg, pid).locator(".estado")).to_have_text("Pagado", timeout=20000)
    ej.verificar(True, "Mis pedidos pasó a 'Pagado' sin recargar (consulta periódica)")
    ej.verificar("Pago aprobado" in tarjeta(pg, pid).inner_text(), "La tarjeta muestra 'Pago aprobado'")
    ej.captura(tarjeta(pg, pid), "pedido_pagado.png", f"Pedido {pid} pagado en Mis pedidos")
    pagos = ej.persistencia("payments_db.json", "payments/data/payments.db", "SELECT id, order_id, monto, estado, provider_ref FROM pagos WHERE order_id = ?", (pid,), "Pagos del pedido en payments.db")
    eventos = consultar("payments/data/payments.db", "SELECT event_id, resultado FROM eventos_proveedor WHERE provider_ref = ?", (pagos[-1]["provider_ref"],))
    orden = ej.persistencia("orders_db.json", "orders/data/orders.db", "SELECT p.id, p.estado, p.total, h.estado AS historial, h.actor FROM pedidos p JOIN historial_estados h ON h.pedido_id = p.id WHERE p.id = ?", (pid,), "Pedido e historial en orders.db")
    ej.guardar("eventos_proveedor.json", eventos, "Persistencia", "Aviso del proveedor registrado una vez")
    ej.correlacionar(pid, pagos[-1]["id"], pagos[-1]["provider_ref"])
    ej.verificar(pagos[-1]["estado"] == "aprobado" and len(eventos) == 1, "payments.db: pago aprobado y un evento del proveedor")
    ej.verificar(orden[0]["estado"] == "pagado" and any(h["historial"] == "pagado" and h["actor"].startswith("payments:") for h in orden),
                 "orders.db: estado pagado, cambio hecho por payments")
    return pid


def p11(ctx, pg, ej):
    entrar(pg, ctx, "A")
    agregar(pg, "batido-proteico")
    pid, total, _ = confirmar_y_leer(pg)
    ej.correlacionar(pid)
    refrescar_mis_pedidos(pg)
    resultado = pagar_en_pasarela(pg, f".pedido-card[data-pedido='{pid}'] [data-pagar]", "rechazado", ej, "pago1")
    ej.verificar(resultado == "Pago rechazado", f"La pasarela muestra '{resultado}'")
    expect(tarjeta(pg, pid).locator(".pago-rechazado")).to_be_visible(timeout=20000)
    ej.verificar(tarjeta(pg, pid).locator(".estado").inner_text() == "Pendiente de pago", "El pedido sigue Pendiente de pago")
    ej.captura(tarjeta(pg, pid), "pago_rechazado.png", "Tarjeta después del rechazo")
    filas = consultar("payments/data/payments.db", "SELECT estado FROM pagos WHERE order_id = ?", (pid,))
    ej.verificar([f["estado"] for f in filas] == ["rechazado"], "payments.db: un pago rechazado")
    ej.verificar(consultar("orders/data/orders.db", "SELECT estado FROM pedidos WHERE id = ?", (pid,))[0]["estado"] == "pendiente_pago", "orders.db: pendiente_pago")
    resultado = pagar_en_pasarela(pg, f".pedido-card[data-pedido='{pid}'] [data-pagar]", "aprobado", ej, "pago2")
    expect(tarjeta(pg, pid).locator(".estado")).to_have_text("Pagado", timeout=20000)
    ej.verificar(True, "Segundo intento aprobado: pedido Pagado")
    filas = ej.persistencia("payments_db.json", "payments/data/payments.db", "SELECT id, estado, monto FROM pagos WHERE order_id = ? ORDER BY creado_en", (pid,), "Dos pagos: rechazado y aprobado")
    ej.verificar([f["estado"] for f in filas] == ["rechazado", "aprobado"], "payments.db: rechazado y luego aprobado")
    ej.captura(tarjeta(pg, pid), "reintento_pagado.png", "Pedido pagado en el segundo intento")
    ctx.estado["pedido_A_rechazo"] = pid


def p13(ctx, pg, ej):
    entrar(pg, ctx, "A")
    refrescar_mis_pedidos(pg)
    gql = respuestas(ej, "POST", "/graphql")[-1]
    datos = json.loads(gql.text())
    ej.correlacionar(gql.headers.get("x-request-id"))
    lista = datos["data"]["misPedidos"]
    h = ctx.token_api("A")
    rest = {p["id"]: p for p in httpx.get(f"{API}/orders", headers=h, timeout=10).json()}
    ids_ui = pg.eval_on_selector_all("#misPedidosLista .pedido-card", "els => els.map(e => e.dataset.pedido)")
    ej.verificar(ids_ui == [p["id"] for p in lista], f"La pantalla muestra los {len(ids_ui)} pedidos de la respuesta GraphQL")
    for p in lista:
        texto = tarjeta(pg, p["id"]).inner_text()
        ej.verificar(rest[p["id"]]["estado"] == p["estado"] and rest[p["id"]]["total"] == p["total"], f"{p['id']}: estado y total GraphQL = REST orders")
        pagos = consultar("payments/data/payments.db", "SELECT estado FROM pagos WHERE order_id = ? ORDER BY creado_en DESC LIMIT 1", (p["id"],))
        ej.verificar((p["pago"] or {}).get("estado") == (pagos[0]["estado"] if pagos else None), f"{p['id']}: pago GraphQL = payments.db")
        ej.verificar(f"${p['total']:,}".replace(",", ".") in texto, f"{p['id']}: total visible en la tarjeta")
    ej.guardar("comparacion.json", {"graphql": datos, "rest_orders": list(rest.values())}, "Respuesta API", "GraphQL misPedidos y GET /orders del mismo usuario")
    logs = ctx.backend.buscar_en_logs([gql.headers.get("x-request-id")])
    servicios = {s for s in ("graphql", "orders", "inventory", "payments") if any(f" {s} request_id" in l for l in logs)}
    ej.verificar(servicios == {"graphql", "orders", "inventory", "payments"}, f"La misma solicitud pasó por {sorted(servicios)}")
    ej.captura(pg.locator("#mis-pedidos"), "mis_pedidos.png", "Mis pedidos de la cuenta A")


def p14(ctx, pg, ej):
    pid = ctx.estado.get("pedido_A_escritorio")
    if not pid:
        raise Bloqueo("No existe el pedido de A")
    entrar(pg, ctx, "B")
    refrescar_mis_pedidos(pg)
    ids_b = pg.eval_on_selector_all("#misPedidosLista .pedido-card", "els => els.map(e => e.dataset.pedido)")
    ej.verificar(pid not in ids_b, f"El pedido {pid} de A no aparece en Mis pedidos de B ({len(ids_b)} pedidos propios)")
    ej.captura(pg.locator("#mis-pedidos"), "mis_pedidos_B.png", "Mis pedidos de la cuenta B")
    h = ctx.token_api("B")
    r1 = httpx.get(f"{API}/orders/{pid}", headers=h, timeout=10)
    q = "query ($id: ID!) { resumenPedido(id: $id) { id total items { nombre } } }"
    r2 = httpx.post(f"{API}/graphql", headers=h, json={"query": q, "variables": {"id": pid}}, timeout=10)
    propio = ids_b[0] if ids_b else None
    r3 = httpx.post(f"{API}/graphql", headers=h, json={"query": "query ($id: ID!) { resumenPedido(id: $id) { id clienteId } }", "variables": {"id": propio}}, timeout=10) if propio else None
    ej.guardar("intentos_B.json", [
        {"solicitud": f"GET /api/v1/orders/{pid} como B", "status": r1.status_code, "x_request_id": r1.headers.get("x-request-id"), "cuerpo": r1.json()},
        {"solicitud": "GraphQL resumenPedido del pedido de A como B", "status": r2.status_code, "x_request_id": r2.headers.get("x-request-id"), "cuerpo": r2.json()},
        {"solicitud": "GraphQL clienteId de un pedido propio como B", "status": r3.status_code if r3 else None, "cuerpo": r3.json() if r3 else None},
    ], "Respuesta API", "Intentos de la cuenta B sobre el pedido de A")
    ej.correlacionar(r1.headers.get("x-request-id"), r2.headers.get("x-request-id"))
    ej.verificar(r1.status_code == 404 and "items" not in r1.json(), "GET /orders/{id} ajeno: 404 sin datos del pedido")
    ej.verificar(r2.json()["data"]["resumenPedido"] is None and r2.json()["errors"][0]["message"] == "Pedido no encontrado", "GraphQL: 'Pedido no encontrado' y data null")
    if r3:
        ej.verificar(r3.json()["errors"][0]["extensions"]["code"] == "PROHIBIDO", "GraphQL: clienteId negado a un cliente")
    sigue = consultar("orders/data/orders.db", "SELECT estado FROM pedidos WHERE id = ?", (pid,))[0]["estado"]
    ej.guardar("pedido_A_sin_cambios.json", {"pedido": pid, "estado": sigue}, "Persistencia", "Estado del pedido de A después de los intentos de B")


def p17(ctx, pg, ej):
    entrar(pg, ctx, "A")
    antes = stock("snack-energetico")
    agregar(pg, "snack-energetico", 2)
    pid, _, _ = confirmar_y_leer(pg)
    ej.correlacionar(pid)
    ej.verificar(stock("snack-energetico") == antes - 2, "Al confirmar se reservaron 2 unidades")
    refrescar_mis_pedidos(pg)
    tarjeta(pg, pid).locator("[data-anular]").click()
    expect(tarjeta(pg, pid).locator(".estado")).to_have_text("Anulado", timeout=10000)
    ej.verificar(True, "La tarjeta muestra 'Anulado'")
    r = respuestas(ej, "PATCH", "/cancelar")[-1]
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.captura(tarjeta(pg, pid), "anulado.png", f"Pedido {pid} anulado")
    filas = ej.persistencia("orders_db.json", "orders/data/orders.db", "SELECT id, estado FROM pedidos WHERE id = ?", (pid,), "El pedido anulado sigue en orders.db")
    reserva = consultar("inventory/data/inventory.db", "SELECT estado FROM reservas WHERE order_id = ?", (pid,))
    ej.guardar("inventory_db.json", {"stock_antes": antes, "stock_final": stock("snack-energetico"), "reserva": reserva}, "Persistencia", "Stock y reserva después de anular")
    ej.verificar(filas[0]["estado"] == "cancelado" and stock("snack-energetico") == antes and reserva[0]["estado"] == "liberada",
                 "orders.db cancelado (no borrado), stock devuelto y reserva liberada")


def p18(ctx, pg, ej):
    entrar(pg, ctx, "A")
    pg.locator("#mi-cuenta").scroll_into_view_if_needed()
    ej.verificar(pg.locator("#perfilEmail").input_value() == ctx.cuentas["A"][0], "Mi cuenta muestra el email de A")
    pg.fill("#perfilTelefono", "abc")
    puts = len(respuestas(ej, "PUT", "/clients/me"))
    pg.click("#formPerfil button[type=submit]")
    ej.verificar(pg.locator("#errorPerfilTelefono").inner_text() != "" and len(respuestas(ej, "PUT", "/clients/me")) == puts,
                 "Teléfono inválido: error en el campo y no se envió PUT")
    ej.captura(pg.locator("#mi-cuenta"), "perfil_invalido.png", "Teléfono inválido")
    pg.fill("#perfilDireccion", "Los Leones 456, Providencia")
    pg.fill("#perfilTelefono", "+56 9 1111 2222")
    pg.click("#formPerfil button[type=submit]")
    pg.wait_for_timeout(1000)
    r = respuestas(ej, "PUT", "/clients/me")[-1]
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.verificar(r.status == 200, "PUT /clients/me respondió 200")
    filas = ej.persistencia("clients_db.json", "clients/data/clients.db", "SELECT email, direccion, telefono FROM perfiles WHERE email = ?", (ctx.cuentas["A"][0],), "Perfil de A en clients.db")
    ej.verificar(filas[0]["direccion"] == "Los Leones 456, Providencia" and filas[0]["telefono"] == "+56 9 1111 2222", "clients.db guardó los cambios")
    salir(pg)
    entrar(pg, ctx, "A")
    pg.locator("#mi-cuenta").scroll_into_view_if_needed()
    ej.verificar(pg.locator("#perfilDireccion").input_value() == "Los Leones 456, Providencia", "En sesión nueva Mi cuenta muestra la dirección nueva")
    ej.captura(pg.locator("#mi-cuenta"), "perfil_guardado.png", "Mi cuenta en una sesión nueva")


def p19(ctx, pg, ej):
    pid = ctx.estado.get("pedido_A_escritorio")
    entrar(pg, ctx, "OP")
    pg.locator("#panel").scroll_into_view_if_needed()
    pg.fill("#prodId", "wrap-atun")
    pg.fill("#prodNombre", "Wrap de Atún")
    pg.fill("#prodTag", "Alto en proteína")
    pg.fill("#prodPrecio", "4500")
    pg.fill("#prodDescripcion", "Tortilla integral con atún, palta y tomate.")
    pg.fill("#prodIngredientes", "Tortilla integral, Atún, Palta, Tomate")
    pg.fill("#prodCalorias", "410")
    pg.fill("#prodStock", "15")
    pg.click("#btnGuardarProducto")
    expect(pg.locator(".menu-card[data-producto='wrap-atun']")).to_be_visible(timeout=10000)
    ej.verificar(True, "El producto nuevo aparece en el menú público")
    ej.captura(pg.locator("#panel"), "producto_creado.png", "Panel con Wrap de Atún creado")
    pg.locator("[data-editar-producto='wrap-atun']").click()
    pg.fill("#prodPrecio", "4700")
    pg.click("#btnGuardarProducto")
    expect(pg.locator(".menu-card[data-producto='wrap-atun'] .precio")).to_have_text("$4.700", timeout=10000)
    api = httpx.get(f"{API}/products/wrap-atun", timeout=10).json()
    ej.verificar(api["precio"] == 4700, "Precio editado: menú y API muestran 4700")
    ej.captura(pg.locator(".menu-card[data-producto='wrap-atun']"), "producto_editado.png", "Tarjeta con precio editado")
    pg.locator("[data-retirar-producto='wrap-atun']").click()
    expect(pg.locator(".menu-card[data-producto='wrap-atun']")).to_have_count(0, timeout=10000)
    r = httpx.get(f"{API}/products/wrap-atun", timeout=10)
    filas = ej.persistencia("inventory_db.json", "inventory/data/inventory.db", "SELECT id, precio, activo FROM productos WHERE id = 'wrap-atun'", (), "Producto retirado: sigue en la base con activo = 0")
    ej.verificar(r.status_code == 404 and filas[0]["activo"] == 0, "Retirado: 404 en la API pública y activo = 0 en inventory.db")
    if pid:
        pg.locator("#btnActualizarPanel").click()
        pg.wait_for_timeout(1000)
        boton = pg.locator(f"#panelPedidos [data-avanzar='{pid}']")
        boton.click()
        pg.wait_for_timeout(1000)
        estado_api = httpx.get(f"{API}/orders/{pid}", headers=ctx.token_api("A"), timeout=10).json()["estado"]
        ej.verificar(estado_api == "en_preparacion", f"El cliente A ve su pedido {pid} en estado {estado_api}")
        ej.captura(pg.locator("#panelPedidos"), "estado_avanzado.png", f"Pedido {pid} marcado en preparación")
        ej.correlacionar(pid)
    h = ctx.token_api("A")
    r = httpx.delete(f"{API}/products/bowl-pollo", headers=h, timeout=10)
    ej.guardar("cliente_sin_permiso.json", {"solicitud": "DELETE /api/v1/products/bowl-pollo como cliente A", "status": r.status_code,
                                            "x_request_id": r.headers.get("x-request-id"), "cuerpo": r.json()}, "Respuesta API", "Cliente intenta administrar el menú")
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.verificar(r.status_code == 403 and httpx.get(f"{API}/products/bowl-pollo", timeout=10).status_code == 200, "Cliente recibe 403 y el producto sigue en el menú")


def p20(ctx, pg, ej):
    zona = ZoneInfo("America/Santiago")
    hoy = datetime.now(zona).date()
    pagados = consultar("orders/data/orders.db", "SELECT id FROM pedidos WHERE estado NOT IN ('pendiente_pago', 'cancelado') ORDER BY creado_en")
    ej.verificar(len(pagados) >= 2, f"Hay {len(pagados)} pedidos pagados para la prueba")
    tarde_hoy = datetime(hoy.year, hoy.month, hoy.day, 23, 30, tzinfo=zona)
    tarde_ayer = datetime.fromordinal(hoy.toordinal() - 1).replace(hour=23, minute=30, tzinfo=zona)
    utc = ZoneInfo("UTC")
    modificar("orders/data/orders.db", "UPDATE pedidos SET creado_en = ? WHERE id = ?", (tarde_hoy.astimezone(utc).isoformat(), pagados[0]["id"]))
    modificar("orders/data/orders.db", "UPDATE pedidos SET creado_en = ? WHERE id = ?", (tarde_ayer.astimezone(utc).isoformat(), pagados[1]["id"]))
    ej.paso(f"Precondición controlada: {pagados[0]['id']} queda creado hoy a las 23:30 de Chile ({tarde_hoy.astimezone(utc).isoformat()} en UTC) y {pagados[1]['id']} ayer a las 23:30 de Chile")
    ej.correlacionar(pagados[0]["id"])
    ej.correlacionar(pagados[1]["id"])
    if not pg.locator("#panel").is_visible():
        entrar(pg, ctx, "OP")
    pg.locator("#btnActualizarPanel").click()
    pg.wait_for_timeout(1200)
    filas_ui = [[c.strip() for c in f.split("\t")] for f in pg.locator("#panelVentas tr").all_inner_texts()]
    db = consultar("orders/data/orders.db", """SELECT p.id, p.creado_en, p.estado, d.nombre, d.cantidad, d.subtotal
        FROM pedidos p JOIN detalle_pedido d ON d.pedido_id = p.id WHERE p.estado NOT IN ('pendiente_pago', 'cancelado')""")
    totales = {}
    for f in db:
        f["dia_chile"] = datetime.fromisoformat(f["creado_en"]).astimezone(zona).date().isoformat()
        if f["dia_chile"] == hoy.isoformat():
            t = totales.setdefault(f["nombre"], [0, 0])
            t[0] += f["cantidad"]
            t[1] += f["subtotal"]
    esperado = [[n, str(u), f"${v:,}".replace(",", ".")] for n, (u, v) in totales.items()]
    ej.guardar("ventas.json", {"hoy_chile": hoy.isoformat(), "pantalla": filas_ui, "orders_db": db, "esperado_calculado": esperado},
               "Persistencia", "Ventas del día en pantalla y cálculo independiente desde orders.db con la fecha de Chile")
    ej.verificar(sorted(filas_ui) == sorted(esperado), f"Las {len(esperado)} filas de la pantalla coinciden con el cálculo desde orders.db para el {hoy.isoformat()} (hora de Chile)")
    hoy_ids = {f["id"] for f in db if f["dia_chile"] == hoy.isoformat()}
    ej.verificar(pagados[0]["id"] in hoy_ids and pagados[1]["id"] not in hoy_ids, "El pedido de las 23:30 de hoy cuenta en el día y el de ayer a las 23:30 no")
    ej.captura(pg.locator("#panelVentas").locator(".."), "ventas.png", "Ventas del día en el panel")


def p09(ctx, pg, ej):
    entrar(pg, ctx, "A")
    uid = ctx.user_id(ctx.cuentas["A"][0])
    agregar(pg, "bowl-vegano")
    antes = consultar("orders/data/orders.db", "SELECT COUNT(*) AS n FROM pedidos WHERE user_id = ?", (uid,))[0]["n"]
    ctx.backend.detener_servicio("inventory")
    ej.paso("Fallo controlado: se detiene el proceso de inventory")
    pg.click("#btnConfirmarPedido")
    pg.wait_for_selector("#pedidoError:not([hidden])", timeout=20000)
    texto = pg.locator("#pedidoError").inner_text()
    r = respuestas(ej, "POST", "/orders")[-1]
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.verificar(r.status == 503 and "código" in texto, f"Respuesta {r.status}; pantalla: '{texto}'")
    ej.captura(pg.locator("#pedido"), "inventory_caido.png", "Confirmar con inventory detenido")
    medio = consultar("orders/data/orders.db", "SELECT COUNT(*) AS n FROM pedidos WHERE user_id = ?", (uid,))[0]["n"]
    ej.verificar(medio == antes, "No se creó pedido mientras inventory estaba detenido")
    ctx.backend.iniciar_servicio("inventory", 9001)
    ej.paso("Recuperación: inventory vuelve a iniciarse")
    pid, _, _ = confirmar_y_leer(pg)
    ej.correlacionar(pid)
    despues = consultar("orders/data/orders.db", "SELECT COUNT(*) AS n FROM pedidos WHERE user_id = ?", (uid,))[0]["n"]
    ej.guardar("persistencia.json", {"pedidos_A_antes": antes, "durante_fallo": medio, "despues": despues, "pedido_nuevo": pid}, "Persistencia", "Conteo de pedidos de A en orders.db")
    ej.verificar(despues == antes + 1, "Con inventory de vuelta el mismo carrito se confirmó (un pedido nuevo)")
    ej.captura(pg.locator("#pedido"), "recuperado.png", f"Pedido {pid} confirmado después de la recuperación")
    ctx.estado["pedido_A_p09"] = pid


def p15(ctx, pg, ej):
    if not pg.locator("#sesionActiva").is_visible():
        entrar(pg, ctx, "A")
    ctx.backend.detener_servicio("payments")
    ej.paso("Fallo controlado: se detiene el proceso de payments")
    refrescar_mis_pedidos(pg)
    gql = respuestas(ej, "POST", "/graphql")[-1]
    datos = json.loads(gql.text())
    ej.correlacionar(gql.headers.get("x-request-id"))
    codigos = {e.get("extensions", {}).get("code") for e in datos.get("errors", [])}
    tarjetas = pg.locator("#misPedidosLista .pedido-card").count()
    parciales = pg.locator("#misPedidosLista .parcial").count()
    ej.verificar("DATO_PARCIAL" in codigos, "GraphQL respondió con error DATO_PARCIAL")
    ej.verificar(tarjetas > 0 and parciales == tarjetas, f"Se muestran {tarjetas} pedidos y todos con el aviso de pago no disponible")
    ej.captura(pg.locator("#mis-pedidos"), "payments_caido.png", "Mis pedidos con payments detenido")
    pendiente = ctx.estado.get("pedido_A_p09")
    if pendiente:
        tarjeta(pg, pendiente).locator("[data-pagar]").click()
        pg.wait_for_timeout(1500)
        aviso = pg.locator("#aviso").inner_text()
        ej.verificar("no esta disponible" in aviso and "código" in aviso, f"Pagar con payments detenido: '{aviso}'")
        ej.captura(pg, "pagar_sin_payments.png", "Intento de pago con payments detenido")
        for p in pg.context.pages[1:]:
            p.close()
    ctx.backend.iniciar_servicio("payments", 9004)
    ej.paso("Recuperación: payments vuelve a iniciarse")
    refrescar_mis_pedidos(pg)
    ej.verificar(pg.locator("#misPedidosLista .parcial").count() == 0 and pg.locator("#misPedidosLista .pago-aprobado").count() >= 1,
                 "Con payments de vuelta ya no hay avisos parciales y se ven los pagos aprobados")
    ej.captura(pg.locator("#mis-pedidos"), "payments_recuperado.png", "Mis pedidos con payments de vuelta")


def p02(ctx, pg, ej):
    ctx.backend.detener_servicio("inventory")
    ctx.backend.iniciar_servicio("inventory", 9001, {"DEMORA_INVENTORY_MS": "9000"})
    ej.paso("Fallo controlado: inventory responde el menú con 9 s de demora; el gateway espera máximo 8 s")
    inicio = time.time()
    pg.goto(FRONT)
    pg.wait_for_selector("#menuEstado.error-caja", timeout=25000)
    segundos = round(time.time() - inicio, 1)
    texto = pg.locator("#menuEstado").inner_text()
    r = respuestas(ej, "GET", "/products")[-1]
    ej.correlacionar(r.headers.get("x-request-id"))
    ej.verificar(r.status == 504 and "no respondio a tiempo" in texto and "Reintentar" in texto, f"Respuesta {r.status} en {segundos} s; pantalla: '{texto}'")
    ej.captura(pg.locator("#menu"), "menu_demorado.png", "Menú con inventory demorado")
    ctx.backend.detener_servicio("inventory")
    ctx.backend.iniciar_servicio("inventory", 9001)
    ej.paso("Recuperación: inventory vuelve sin demora")
    pg.click("#btnReintentarMenu")
    pg.wait_for_selector(".menu-card", timeout=15000)
    ej.verificar(pg.locator(".menu-card").count() >= 6, "Reintentar cargó el menú")
    ej.captura(pg.locator("#menu"), "menu_recuperado.png", "Menú después de reintentar")


def p22(ctx, pg, ej):
    abrir(pg)
    ej.verificar(pg.locator(".menu-card").count() >= 6, "Menú cargado en móvil")
    ej.captura(pg, "movil_menu.png", "Menú en 390x844")
    pg.click("#navToggle")
    pg.wait_for_timeout(300)
    ej.captura(pg, "movil_nav.png", "Menú hamburguesa abierto")
    pg.click("#navToggle")
    email = p04(ctx, pg, ej, "movil")
    uid = ctx.user_id(email)
    agregar(pg, "bowl-pollo")
    agregar(pg, "snack-energetico")
    pg.locator("#pedido").scroll_into_view_if_needed()
    pid, total, _ = confirmar_y_leer(pg)
    ej.correlacionar(pid)
    ej.captura(pg, "movil_confirmado.png", f"Pedido {pid} confirmado en móvil")
    ctx.estado["pedido_movil"] = pid
    refrescar_mis_pedidos(pg)
    pg.locator("#mis-pedidos").scroll_into_view_if_needed()
    resultado = pagar_en_pasarela(pg, f".pedido-card[data-pedido='{pid}'] [data-pagar]", "aprobado", ej, "movil_pago")
    expect(tarjeta(pg, pid).locator(".estado")).to_have_text("Pagado", timeout=20000)
    ej.verificar(resultado == "Pago aprobado", "Pago aprobado desde móvil")
    ej.captura(pg, "movil_pagado.png", "Mis pedidos en móvil con el pedido pagado")
    filas = ej.persistencia("orders_db.json", "orders/data/orders.db", "SELECT id, user_id, estado, total FROM pedidos WHERE id = ?", (pid,), "Pedido hecho desde móvil en orders.db")
    ej.verificar(filas[0]["estado"] == "pagado" and filas[0]["user_id"] == uid, "orders.db: pedido pagado y del usuario creado en móvil")


def ejecutar(ctx, pagina, prueba, vp, funcion, **kw):
    ej = Ejecucion(ctx.run, prueba, vp, ctx.carpeta)
    ctx.actual = ej
    info = next(p for p in PRUEBAS if p["id"] == prueba)
    estado, motivo = "Aprobada", ""
    print(f"  {ej.id} ...", end=" ", flush=True)
    try:
        funcion(ctx, pagina, ej, **kw)
    except Fallo as e:
        estado, motivo = "Fallida", str(e)
    except Bloqueo as e:
        estado, motivo = "Bloqueada", str(e)
    except Exception as e:
        estado, motivo = "Fallida", f"{type(e).__name__}: {str(e).splitlines()[0][:300]}"
        ej.paso("ERROR " + traceback.format_exc().splitlines()[-1][:300])
        try:
            ej.captura(pagina, "error.png", "Pantalla al momento del error")
        except Exception:
            pass
    ctx.actual = None
    cerrar_red(ej)
    lineas = ctx.backend.buscar_en_logs(ej.correlacion)
    if lineas:
        with open(os.path.join(ej.dir, "logs.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lineas) + "\n")
        ej._evid("Logs", "logs.txt", "Líneas de logs del backend con los identificadores de esta ejecución")
    fin = ahora()
    res = {"ejecucion": ej.id, "prueba": prueba, "flujo": info["flujo"], "criterio": info["ca"], "tipo": info["tipo"],
           "viewport": f"{vp} {VIEWPORT_MOVIL['width']}x{VIEWPORT_MOVIL['height']}" if vp == "movil" else f"{vp} {VIEWPORT_ESCRITORIO['width']}x{VIEWPORT_ESCRITORIO['height']}",
           "inicio": hora(ej.inicio), "fin": hora(fin), "duracion_s": round((fin - ej.inicio).total_seconds(), 1),
           "esperado": CRITERIOS[info["ca"]], "observado": ej.pasos, "estado": estado, "motivo": motivo,
           "correlacion": ej.correlacion, "evidencias": ej.evidencias}
    with open(os.path.join(ej.dir, "ficha.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    ctx.resultados.append(res)
    print(estado, ("- " + motivo) if motivo else "")
    return res


def huella_version():
    h = hashlib.sha256()
    for base in ("frontend", "backend"):
        for raiz, carpetas, archivos in os.walk(os.path.join(RAIZ, base)):
            carpetas[:] = sorted(c for c in carpetas if c not in ("data", "__pycache__", ".pytest_cache", "logs", ".venv"))
            for a in sorted(archivos):
                if a in (".env",) or a.endswith((".pyc", ".db")):
                    continue
                ruta = os.path.join(raiz, a)
                h.update(os.path.relpath(ruta, RAIZ).encode())
                with open(ruta, "rb") as f:
                    h.update(f.read())
    return h.hexdigest()[:12]


def commit_git():
    try:
        c = subprocess.run(["git", "-C", RAIZ, "rev-parse", "--short", "HEAD"], capture_output=True, text=True, timeout=5)
        sucio = subprocess.run(["git", "-C", RAIZ, "status", "--porcelain", "--", "frontend", "backend"], capture_output=True, text=True, timeout=5)
        return (c.stdout.strip() + (" (con cambios sin commit)" if sucio.stdout.strip() else "")) if c.returncode == 0 else "sin git"
    except Exception:
        return "sin git"


def suite_api(ctx):
    print("  Suite API (pytest) ...", flush=True)
    xml = os.path.join(ctx.carpeta, "pytest_junit.xml")
    salida = subprocess.run([sys.executable, "-m", "pytest", "pruebas", "-q", "-p", "no:cacheprovider", f"--junitxml={xml}",
                             "--ignore=pruebas/ejecutar_validacion.py"], cwd=BACK, capture_output=True, text=True, timeout=600)
    with open(os.path.join(ctx.carpeta, "pytest_salida.txt"), "w", encoding="utf-8") as f:
        f.write(salida.stdout[-20000:] + salida.stderr[-5000:])
    casos = {}
    for caso in ET.parse(xml).getroot().iter("testcase"):
        resultado = "aprobada"
        if caso.find("failure") is not None or caso.find("error") is not None:
            resultado = "fallida"
        elif caso.find("skipped") is not None:
            resultado = "omitida"
        casos[caso.get("name")] = {"archivo": caso.get("classname"), "resultado": resultado}
    with open(os.path.join(ctx.carpeta, "pytest_resultados.json"), "w", encoding="utf-8") as f:
        json.dump(casos, f, ensure_ascii=False, indent=2)
    for p in PRUEBAS:
        if "pytest" not in p:
            continue
        estados = {n: casos.get(n, {}).get("resultado", "no encontrada") for n in p["pytest"]}
        estado = "Aprobada" if all(v == "aprobada" for v in estados.values()) else "Fallida"
        ctx.resultados.append({"ejecucion": f"{ctx.run}-{p['id']}-API", "prueba": p["id"], "flujo": p["flujo"], "criterio": p["ca"], "tipo": p["tipo"],
                               "viewport": "no aplica (API)", "inicio": hora(), "fin": hora(), "duracion_s": None,
                               "esperado": CRITERIOS[p["ca"]], "observado": [f"{n}: {v}" for n, v in estados.items()], "estado": estado,
                               "motivo": "" if estado == "Aprobada" else "Algún caso pytest no aprobó", "correlacion": [],
                               "evidencias": [{"id": f"E-{ctx.run}-{p['id']}-API-01", "tipo": "Reporte automático", "ruta": "pytest_junit.xml",
                                               "descripcion": "Reporte JUnit de la suite pytest"}]})
    return casos


def puertos_libres():
    ocupados = []
    for p in PUERTOS:
        s = socket.socket()
        if s.connect_ex(("127.0.0.1", p)) == 0:
            ocupados.append(p)
        s.close()
    return ocupados


def main():
    if "--run" not in sys.argv:
        print("Uso: python pruebas/ejecutar_validacion.py --run RUN01 [--salida ../docs/evidencias]")
        sys.exit(1)
    run = sys.argv[sys.argv.index("--run") + 1]
    salida = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else os.path.join(RAIZ, "docs", "evidencias")
    carpeta = os.path.join(os.path.abspath(salida), run)
    if os.path.exists(carpeta):
        print(f"Ya existe {carpeta}. Usa otro ID de ejecución para no mezclar resultados.")
        sys.exit(1)
    ocupados = puertos_libres()
    if ocupados:
        print(f"Hay puertos ocupados {ocupados}: deten iniciar.py antes de validar.")
        sys.exit(1)
    os.makedirs(os.path.join(carpeta, "logs"))
    env = leer_env()
    try:
        vault = httpx.get(env.get("VAULT_ADDR", "http://127.0.0.1:8200") + "/v1/sys/health", timeout=3).json()
    except Exception:
        print("Vault no responde. Levántalo y corre cargar_secretos.py antes de validar.")
        sys.exit(1)

    backend = Backend(os.path.join(carpeta, "logs"))
    ctx = Contexto(run, carpeta, backend)
    inicio = ahora()
    with open(os.path.join(RAIZ, "VERSION"), encoding="utf-8") as f:
        version = f.read().strip()
    ficha = {"ejecucion": run, "version": version, "huella_codigo": huella_version(), "commit": commit_git(), "plan": VERSION_PLAN,
             "inicio": hora(inicio), "zona_horaria": "America/Santiago",
             "ejecutor": os.getenv("EJECUTOR", getpass.getuser()) + " (ejecución automatizada con pruebas/ejecutar_validacion.py)",
             "sistema": f"{platform.system()} {platform.release()} ({platform.machine()})", "python": platform.python_version(),
             "gestor_secretos": f"{vault.get('version', '?')} (dev, KV v2) en {env.get('VAULT_ADDR')}",
             "viewports": {"escritorio": VIEWPORT_ESCRITORIO, "movil": VIEWPORT_MOVIL},
             "dependencias": {"inventory, orders, clients, payments, auth, gateway, graphql": "Reales (procesos locales)",
                              "Gestor de secretos": "Real (Vault/OpenBao en modo desarrollo)",
                              "Proveedor de pagos": "Doble de prueba (proveedor_pagos, puerto 9100)",
                              "Analítica y gRPC": "No aplican (ADR 01 de la Unidad 2)"},
             "configuracion_ejecucion": {"limites_e2e": ENTORNO_E2E, "limites_suite_api": "valores por defecto del .env (300 y 20 por minuto)",
                                         "timeout_gateway_s": 8, "demora_inventory_P02_ms": 9000},
             "estado_inicial": "python iniciar.py --restaurar: bases borradas y recreadas (menú de 6 productos, operador y clientes demo A y B)"}
    print(f"Validación {run} - versión {version} ({ficha['huella_codigo']}) - {ficha['inicio']}")
    try:
        backend.iniciar_principal(restaurar=True, extra=ENTORNO_E2E)
        backend.iniciar_servicio("inventory", 9001)
        backend.iniciar_servicio("payments", 9004)
        with sync_playwright() as p:
            navegador = p.chromium.launch()
            ficha["navegador"] = f"Chromium {navegador.version} (Playwright, sin interfaz)"
            esc = navegador.new_context(viewport=VIEWPORT_ESCRITORIO)
            pg = esc.new_page()
            preparar_pagina(pg, ctx)
            print("Fase 1: recorridos en escritorio")
            for prueba, funcion in [("P01", p01), ("P03", p03), ("P04", p04), ("P05", p05), ("P06", p06), ("P07", p07), ("P08", p08),
                                    ("P10", p10), ("P11", p11), ("P13", p13), ("P14", p14), ("P17", p17), ("P18", p18), ("P19", p19), ("P20", p20)]:
                ejecutar(ctx, pg, prueba, "escritorio", funcion)
            print("Fase 2: fallos controlados")
            for prueba, funcion in [("P09", p09), ("P15", p15), ("P02", p02)]:
                ejecutar(ctx, pg, prueba, "escritorio", funcion)
            esc.close()
            print("Fase 3: móvil (emulado)")
            mov = navegador.new_context(viewport=VIEWPORT_MOVIL, is_mobile=True, has_touch=True, device_scale_factor=2)
            pm = mov.new_page()
            preparar_pagina(pm, ctx)
            ejecutar(ctx, pm, "P22", "movil", p22)
            mov.close()
            navegador.close()
        print("Fase 4: suite API con límites normales")
        backend.detener_principal()
        backend.iniciar_principal(restaurar=False)
        suite_api(ctx)
    finally:
        backend.detener_todo()

    fin = ahora()
    ficha["fin"] = hora(fin)
    ficha["duracion_min"] = round((fin - inicio).total_seconds() / 60, 1)
    conteo = {}
    for r in ctx.resultados:
        conteo[r["estado"]] = conteo.get(r["estado"], 0) + 1
    ficha["conteo"] = conteo
    with open(os.path.join(carpeta, "ficha_ejecucion.json"), "w", encoding="utf-8") as f:
        json.dump(ficha, f, ensure_ascii=False, indent=2)
    with open(os.path.join(carpeta, "resultados.json"), "w", encoding="utf-8") as f:
        json.dump(ctx.resultados, f, ensure_ascii=False, indent=2)
    print(f"\nListo: {conteo} - {carpeta}")


if __name__ == "__main__":
    main()
