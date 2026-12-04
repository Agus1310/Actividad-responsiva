import os
import sys
import json

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVID = os.path.join(RAIZ, "docs", "evidencias")
sys.path.insert(0, os.path.join(RAIZ, "backend", "pruebas"))
from plan import REQUISITOS, FLUJOS, CRITERIOS, PRUEBAS, VERSION_PLAN, CAMBIOS_PLAN, VIEWPORT_ESCRITORIO, VIEWPORT_MOVIL

FICHAS = {
    "P01": ("Frontend en :5500, datos restaurados. Visitante sin sesión.", "Abrir la página y esperar las tarjetas del Menú. Leer ids y precios de la pantalla. Consultar GET /api/v1/products por fuera del navegador.", "Captura del Menú; respuesta de la API guardada; red.json con el GET del navegador y su X-Request-Id; logs con ese id.", "No modifica datos."),
    "P02": ("inventory reiniciado con DEMORA_INVENTORY_MS=9000 (solo para esta prueba). Gateway con timeout de 8 s.", "Recargar la página; esperar el mensaje de error del Menú; reiniciar inventory sin demora; apretar Reintentar.", "Capturas antes y después; status 504 y X-Request-Id en red.json; tiempo medido; logs.", "Reiniciar inventory sin la variable DEMORA_INVENTORY_MS."),
    "P03": ("Menú cargado.", "Apretar 'Ver detalle' en Bowl de Pollo; comparar ingredientes y calorías con GET /api/v1/products/bowl-pollo.", "Captura del detalle y respuesta de la API.", "No modifica datos."),
    "P04": ("Visitante sin sesión. Email nuevo generado al azar.", "Registrar con nombre 'A', email 'correo-malo', dirección 'x', contraseña '123'; revisar errores. Luego registrar con datos válidos.", "Capturas; red.json (sin POST en el intento inválido, 201 en el válido); filas en clients.db y auth.db (largo del hash, sin mostrarlo).", "Restaurar con iniciar.py --restaurar (la cuenta nueva no afecta otras pruebas)."),
    "P05": ("Cuenta demo A. Precondición controlada: se vencen en auth.db las sesiones activas de A.", "Entrar con clave equivocada; entrar bien; salir y usar el token anterior por API; revisar que el formulario Mi cuenta quedó vacío; simular 401 en GET /clients/me al entrar; entrar; vencer sesiones; apretar Actualizar en Mis pedidos.", "Capturas; respuesta 401 del token revocado; datos del formulario tras salir; 401 del gateway en red.json.", "La siguiente entrada crea una sesión nueva."),
    "P06": ("Cuenta demo A, carrito vacío, stock inicial conocido.", "Entrar como A; agregar 2 Bowl de Pollo y 1 Batido; confirmar; salir y volver a entrar; revisar Mis pedidos.", "Capturas; POST /orders con id, total, Idempotency-Key y X-Request-Id; fila en orders.db; stock antes y después en inventory.db; logs de gateway, auth, clients, inventory y orders con el mismo id.", "iniciar.py --restaurar o anular el pedido."),
    "P07": ("Sin sesión; luego cuenta B con ensalada-fit en stock 2 (fijado por el operador por API).", "Sin sesión: agregar y confirmar. Con B: agregar 3 ensaladas y confirmar.", "Aviso en pantalla; ausencia de POST /orders sin sesión; 409 con sesión; conteo de pedidos de B y stock en las bases.", "El operador vuelve ensalada-fit a stock 20."),
    "P08": ("Cuenta B. El navegador descarta a propósito la primera respuesta de POST /orders (el servidor sí la procesa).", "Agregar 1 Snack; confirmar (la respuesta se pierde); volver a apretar Confirmar.", "Respuesta descartada guardada; segunda solicitud con la misma Idempotency-Key; un solo pedido en orders.db para esa clave.", "iniciar.py --restaurar."),
    "P09": ("Cuenta A con 1 Bowl Vegano en el carrito. Fallo controlado: se detiene el proceso de inventory.", "Confirmar con inventory detenido; iniciar inventory; volver a confirmar.", "Mensaje con código en pantalla; 503 y X-Request-Id; conteo de pedidos antes, durante y después.", "inventory queda iniciado; el pedido creado se puede anular."),
    "P10": ("Pedido de A de P06 pendiente de pago. Proveedor simulado en :9100.", "En Mis pedidos apretar Pagar; en la pasarela apretar Pagar; volver.", "Capturas de pasarela y tarjeta; filas en payments.db (pago aprobado, un evento) y orders.db (estado e historial con actor payments).", "iniciar.py --restaurar."),
    "P11": ("Cuenta A, nuevo pedido de 1 Batido.", "Pagar y rechazar en la pasarela; revisar tarjeta; pagar de nuevo y aprobar.", "Capturas; payments.db con un pago rechazado y otro aprobado; orders.db pendiente_pago tras el rechazo.", "iniciar.py --restaurar."),
    "P12": ("Backend con límites normales; suite pytest.", "Correr pytest (test_4_pagos): aviso con firma falsa, con monto 1, aviso repetido, cliente intentando marcar pagado.", "pytest_junit.xml y pytest_resultados.json de la ejecución.", "Los datos de la suite no se usan en otras pruebas."),
    "P13": ("Cuenta A con pedidos pagados y pendientes.", "Apretar Actualizar en Mis pedidos; comparar cada tarjeta con GET /orders (REST) y payments.db; buscar el X-Request-Id de la consulta GraphQL en los logs.", "comparacion.json (GraphQL y REST); captura; logs que muestran graphql, orders, inventory y payments con el mismo id.", "No modifica datos."),
    "P14": ("Cuentas A y B; pedido de A de P06.", "Entrar como B y revisar Mis pedidos; por API como B pedir GET /orders/{id de A}, GraphQL resumenPedido del pedido de A y clienteId de un pedido propio.", "Captura de Mis pedidos de B; respuestas 404 / 'Pedido no encontrado' / PROHIBIDO; estado del pedido de A sin cambios.", "No modifica datos."),
    "P15": ("Cuenta A con pedidos pagados y uno pendiente (P09). Fallo controlado: se detiene payments.", "Actualizar Mis pedidos; intentar Pagar; iniciar payments; actualizar de nuevo.", "Respuesta GraphQL con DATO_PARCIAL; capturas con aviso parcial y después recuperado; mensaje con código al pagar.", "payments queda iniciado."),
    "P16": ("Suite pytest.", "test_limite_de_profundidad, test_limite_de_alias, test_limite_de_resultados, test_introspeccion_desactivada.", "pytest_junit.xml.", "No modifica datos."),
    "P17": ("Cuenta A, stock de Snack conocido.", "Confirmar 2 Snack; en Mis pedidos apretar Anular y aceptar.", "Captura; pedido cancelado en orders.db; stock y reserva liberada en inventory.db.", "No requiere: el stock vuelve solo."),
    "P18": ("Cuenta A.", "En Mi cuenta escribir teléfono 'abc' y guardar; luego dirección y teléfono válidos; salir y entrar.", "Capturas; ausencia de PUT con teléfono inválido; PUT 200; fila en clients.db.", "iniciar.py --restaurar."),
    "P19": ("Operador; pedido de A pagado (P10).", "Crear Wrap de Atún; editar precio a 4700; retirarlo; marcar el pedido de A 'en preparación'; por API como A intentar DELETE de un producto.", "Capturas del panel y del menú; inventory.db con activo = 0; estado del pedido visto por A; 403 del cliente.", "iniciar.py --restaurar."),
    "P20": ("Operador; al menos 2 pedidos pagados. Precondición controlada en orders.db: uno queda creado hoy a las 23:30 de Chile y otro ayer a las 23:30.", "Apretar Actualizar en el panel; calcular por separado, desde orders.db y con la fecha de Chile, las unidades y montos de hoy; comparar con la tabla Ventas del día.", "ventas.json (pantalla, filas de orders.db y cálculo esperado) y captura.", "iniciar.py --restaurar (se cambiaron fechas de dos pedidos)."),
    "P21": ("Suite pytest.", "test_acceso_directo_al_backend_sin_llave_da_403, test_acceso_directo_con_llave_falsa_da_403, test_cabeceras_de_identidad_falsas_se_ignoran.", "pytest_junit.xml.", "No modifica datos."),
    "P22": ("Contexto móvil emulado 390x844 (is_mobile, táctil). Email nuevo.", "Abrir; abrir el menú hamburguesa; registrar; agregar 2 productos; confirmar; pagar y aprobar; revisar Mis pedidos.", "Capturas en móvil; pasarela; pedido pagado en orders.db.", "iniciar.py --restaurar."),
}

INCIDENCIAS = [
    {"id": "INC-01", "origen": "RUN-RC1-P05-ESC: la prueba quedó esperando 30 s (TimeoutError) y la captura error.png muestra el mensaje", "prioridad": "Media",
     "sintoma": "Al entrar, si la sesión deja de ser válida mientras se carga el perfil, aparece el texto técnico 'Cannot read properties of null (reading 'nombre')' bajo el formulario y la sesión queda a medias.",
     "impacto": "El usuario ve un error que no entiende y no sabe que debe volver a entrar. No hay pérdida de datos.",
     "reproducir": "Entrar con la cuenta A haciendo que GET /clients/me responda 401 (DIAG-RC1, H3).",
     "esperado": "Mensaje 'Tu sesión expiró, vuelve a entrar.' y ninguna sesión a medias.",
     "causa": "Confirmada (H3): iniciarSesion mostraba la sesión antes de cargar el perfil; un 401 en ese momento dejaba sesion = null y el formulario de entrada leía sesion.nombre. La prueba además venció las sesiones antes de que terminara la entrada, lo que hizo visible el problema.",
     "correccion": "El perfil se carga antes de mostrar la sesión; si falla, la sesión se descarta y se muestra el mensaje del error. Se protege el saludo con if (sesion).",
     "version": "3.0.0 (c02bc9b)", "nueva_ejecucion": "RUN01-P05-ESC y RUN02-P05-ESC: control 'Mensaje entendible y sin sesión a medias' aprobado; se mantiene en RUN03 y RUN04 (3.0.1)",
     "regresion": "RUN01 y RUN02 completos: 22/22 aprobadas; pytest 48 aprobadas / 3 omitidas", "estado": "Cerrada"},
    {"id": "INC-02", "origen": "RUN-RC1-P04-ESC y RUN-RC1-P18-ESC", "prioridad": "Baja",
     "sintoma": "La sesión aparece como lista antes de cargar el perfil: la barra muestra el email en vez del nombre y lo que se escribe en Mi cuenta durante la carga se borra.",
     "impacto": "Molestia visual y pérdida de lo escrito si el servidor demora. Depende del tiempo de respuesta, por eso es intermitente.",
     "reproducir": "Retrasar GET /clients/me 1,5 s al entrar (DIAG-RC1, H5): barra = email y el teléfono escrito 'abc' queda vacío. Sin retraso (H1, H2) no se reproduce.",
     "esperado": "La sesión se muestra solo con el perfil cargado.",
     "causa": "Confirmada (H5): actualizarVistaSesion se llamaba antes de cargarPerfil.",
     "correccion": "Mismo cambio que INC-01: la vista de sesión se actualiza después de cargar el perfil.",
     "version": "3.0.0 (c02bc9b)", "nueva_ejecucion": "RUN01 y RUN02: P04 (barra con el nombre) y P18 aprobadas; se mantiene en RUN03 y RUN04 (3.0.1)",
     "regresion": "RUN01 y RUN02 completos", "estado": "Cerrada"},
    {"id": "INC-03", "origen": "Análisis de RUN-RC1-P18-ESC (DIAG-RC1, H4 y diag_P18_repeticion.txt)", "prioridad": "Media",
     "sintoma": "Después de Salir, los datos del perfil de la cuenta anterior (email, nombre, dirección) quedan en el formulario oculto de la página.",
     "impacto": "En un computador compartido otra persona podría ver esos datos inspeccionando la página. También explica el fallo de P18: la prueba vio un email viejo y creyó que el perfil ya estaba cargado.",
     "reproducir": "Entrar como A, salir y leer los campos de Mi cuenta (H4).",
     "esperado": "Al salir no quedan datos personales en la página.",
     "causa": "Confirmada (H4): cerrarSesionLocal no limpiaba los formularios ni las listas.",
     "correccion": "Nueva función limpiarDatosPersonales al cerrar o perder la sesión. Se agregó el control a P05 (PLAN v1.1).",
     "version": "3.0.0 (c02bc9b)", "nueva_ejecucion": "RUN01-P05-ESC y RUN02-P05-ESC: 'Después de salir no quedan datos del perfil' aprobado; se mantiene en RUN03 y RUN04 (3.0.1)",
     "regresion": "RUN01 y RUN02 completos", "estado": "Cerrada"},
    {"id": "INC-04", "origen": "Revisión de resultados de RUN01-P20-ESC y RUN02-P20-ESC (la prueba aprobó, el problema salió al analizar cómo se calculaba el día)", "prioridad": "Media",
     "sintoma": "Ventas del día agrupaba por la fecha UTC y el panel mostraba el último día con ventas, no el día actual. En Chile (UTC-3) las ventas de 21:00 a 23:59 se sumaban al día siguiente y, si hoy no había ventas, aparecían las de otro día. Las fechas de los pedidos se mostraban con la zona del navegador.",
     "impacto": "El operador podía ver montos del día equivocados en el cierre de caja. No cambia pedidos ni pagos.",
     "reproducir": "DIAG-INC04, H6b: en una copia de orders.db se deja un pedido a las 12:00 y otro a las 22:30 de hoy (hora de Chile); la lógica de 3.0.0 muestra solo el de las 22:30 (Batido 3 / $9.600 en vez de 5 / $16.000).",
     "esperado": "Ventas del día = pedidos pagados de hoy en hora de Chile.",
     "causa": "Confirmada (H6): orders usaba substr(creado_en, 1, 10) sobre la hora UTC y el frontend tomaba ventas[0].dia. P20 no lo detectó porque repetía la misma consulta del servicio y todas las ventas de RUN01/RUN02 se hicieron después de las 21:00 (H6a: coinciden por casualidad).",
     "correccion": "orders calcula el día con America/Santiago (variable ZONA_HORARIA, se agrega tzdata a requirements.txt); el frontend filtra por la fecha de hoy en Chile y muestra las fechas en esa zona. P20 calcula lo esperado por su cuenta y prueba un pedido de hoy 23:30 y otro de ayer 23:30 (PLAN v1.2).",
     "version": "3.0.1 (60c7437)", "nueva_ejecucion": "RUN03-P20-ESC y RUN04-P20-ESC aprobadas con el control nuevo",
     "regresion": "RUN03 y RUN04 completos: 22/22 cada una; pytest 48 aprobadas / 3 omitidas", "estado": "Cerrada"},
]

BITACORA = [
    {"inc": "Línea base", "fecha": "27-11-2026 21:23", "version": "2.0 (f333716)", "flujo": "Todos",
     "diferencia": "Estado inicial (RUN00): menú desde API y sesión vencida OK; sin X-Request-Id visible (LB02), sin Mi cuenta (LB03), sin productos en panel (LB04), pago no se completa desde la interfaz (LB05).",
     "cambio": "-", "prueba": "RUN00: pytest 48/48 y controles LB01-LB06", "estado": "Registrado", "siguiente": "Exponer X-Request-Id y completar el pago"},
    {"inc": "INC01", "fecha": "27-11-2026 21:29", "version": "6b29bee", "flujo": "Transversal, F01",
     "diferencia": "LB02: el gateway enviaba X-Request-Id pero CORS no lo dejaba leer al navegador, así que no se podía unir una acción de la pantalla con los logs.",
     "cambio": "expose_headers=['X-Request-Id']; timeout del gateway configurable (TIMEOUT_SERVICIOS, por defecto 8 s); demora de prueba en inventory (DEMORA_INVENTORY_MS, por defecto 0).",
     "prueba": "P01, P02 y la correlación de todas las pruebas", "estado": "Integrado", "siguiente": "Pago desde la interfaz"},
    {"inc": "INC02", "fecha": "27-11-2026 21:29", "version": "ae935bb", "flujo": "F06",
     "diferencia": "LB05: payments no entregaba una URL de pago y el aviso del proveedor solo se podía enviar con un script.",
     "cambio": "Proveedor de pagos simulado en :9100 (doble de prueba) con página Pagar/Rechazar; payments registra la transacción con X-Api-Key (secreto nuevo provider_api_key en Vault) y devuelve url_pago.",
     "prueba": "P10, P11, P12", "estado": "Integrado con doble de prueba", "siguiente": "Restauración de datos"},
    {"inc": "INC03", "fecha": "27-11-2026 21:29", "version": "4c999d3", "flujo": "Entorno",
     "diferencia": "No había forma documentada de volver al estado inicial ni cuentas por rol fijas.",
     "cambio": "iniciar.py --restaurar borra las bases; cuentas demo A y B desde el .env.", "prueba": "Usado al inicio de RUN-RC1, RUN01 y RUN02", "estado": "Integrado", "siguiente": "Pantallas faltantes"},
    {"inc": "INC04", "fecha": "27-11-2026 21:29", "version": "364bb15", "flujo": "F07, F08, F09",
     "diferencia": "LB03 y LB04: faltaban Mi cuenta y la administración de productos en el panel. La consulta misPedidos no pedía ningún dato de inventory.",
     "cambio": "Mi cuenta (GET/PUT /clients/me); crear, editar y retirar productos; pasos del pedido; errores con código de soporte; Mis pedidos pide disponibleHoy (inventory).",
     "prueba": "P13, P18, P19. Regresión pytest en consola: 48/48 (salida no guardada; la regresión formal es RUN-RC1)", "estado": "Integrado", "siguiente": "Plan y ejecutor de pruebas"},
    {"inc": "INC05", "fecha": "27-11-2026 21:36", "version": "3fddd56 (3.0.0-rc1)", "flujo": "Todos",
     "diferencia": "-", "cambio": "Plan de pruebas v1.0 y ejecutor automático de validación.", "prueba": "RUN-RC1: 19 aprobadas, 3 fallidas", "estado": "Con incidencias", "siguiente": "Diagnóstico DIAG-RC1"},
    {"inc": "Corrección", "fecha": "27-11-2026 21:41", "version": "c02bc9b", "flujo": "F03, F04, F08",
     "diferencia": "INC-01, INC-02, INC-03", "cambio": "Perfil cargado antes de mostrar la sesión; limpieza de datos al salir; PLAN v1.1.", "prueba": "RUN01 y RUN02", "estado": "Corregido", "siguiente": "Versión final"},
    {"inc": "Final", "fecha": "27-11-2026 21:41", "version": "36935c2 (3.0.0)", "flujo": "Pruebas",
     "diferencia": "Las pruebas pytest tenían una contraseña fija en el código.", "cambio": "Contraseñas de prueba generadas al azar.", "prueba": "RUN01 y RUN02: 22/22 cada una", "estado": "Validado (3.0.0)", "siguiente": "Revisar resultados y armar expediente"},
    {"inc": "Corrección", "fecha": "27-11-2026 22:01", "version": "60c7437 (3.0.1)", "flujo": "F10",
     "diferencia": "INC-04: el reporte diario devolvía días en UTC y el frontend mostraba el último día con ventas.", "cambio": "Día calculado en hora de Chile en orders; frontend filtra por hoy en Chile; P20 con cálculo independiente; PLAN v1.2.",
     "prueba": "DIAG-INC04; RUN03 y RUN04: 22/22 cada una", "estado": "Versión final validada", "siguiente": "Entrega"},
]

CONCLUSIONES = {
    "R01": ("El Menú muestra lo que entrega inventory por el gateway y, si inventory demora, avisa y se recupera con Reintentar.", "Demostrado en el entorno evaluado", "Datos ficticios (6 productos); demora probada solo en el Menú.", "Probar con un menú más grande.", "Bajo: un menú grande podría cargar lento y no se midió."),
    "R02": ("Ver detalle muestra los ingredientes y calorías del servicio.", "Demostrado en el entorno evaluado", "Probado con un producto (Bowl de Pollo).", "-", "Bajo."),
    "R03": ("Confirmar pedido guarda el pedido con el total del servidor, descuenta stock, no duplica al reintentar y no crea pedidos si inventory falla.", "Demostrado en el entorno evaluado", "Un cliente a la vez; no se probó concurrencia de muchos clientes sobre el mismo stock en esta unidad.", "Prueba de concurrencia de stock.", "Medio: dos clientes comprando la última unidad al mismo tiempo no se probó."),
    "R04": ("El registro valida en pantalla y en el servidor, guarda el perfil y la contraseña como hash.", "Demostrado en el entorno evaluado", "Validaciones de formato; no se probó correo duplicado desde la interfaz (sí en pytest).", "-", "Bajo."),
    "R05": ("Entrar, salir y sesión vencida funcionan; al salir el token se revoca y no quedan datos en la página.", "Demostrado en el entorno evaluado", "El vencimiento se provocó modificando auth.db, no esperando 30 minutos.", "-", "Medio: el token vive en memoria; al recargar la página hay que volver a entrar."),
    "R06": ("Pagar, rechazar y volver a pagar funcionan contra el proveedor simulado; avisos falsos, alterados o repetidos se rechazan.", "Parcialmente demostrado", "El proveedor es un doble de prueba: no demuestra que funcione con Webpay u otro proveedor real.", "Integrar con el ambiente sandbox de un proveedor real.", "Alto: no hay integración con un proveedor real (Webpay u otro)."),
    "R07": ("Mis pedidos combina orders, inventory y payments, no muestra pedidos ajenos, avisa cuando falta el pago y respeta los límites de GraphQL. Anular devuelve el stock.", "Demostrado en el entorno evaluado", "Fallo parcial probado solo con payments detenido.", "Probar caída de inventory en Mis pedidos.", "Bajo: caída de inventory durante Mis pedidos no se probó."),
    "R08": ("Mi cuenta guarda los cambios y los muestra en una sesión nueva.", "Demostrado en el entorno evaluado", "Solo en escritorio.", "Agregar P18 en móvil.", "Bajo."),
    "R09": ("El operador crea, edita y retira productos, cambia stock y avanza estados; un cliente no puede hacerlo.", "Demostrado en el entorno evaluado", "El listado de clientes (S22) existe y está probado por API, pero no tiene pantalla.", "Agregar listado de clientes al panel.", "Bajo: el operador no puede ver la lista de clientes desde la pantalla."),
    "R10": ("Ventas del día en pantalla coincide con un cálculo independiente desde orders.db usando la fecha de Chile, incluido el borde de las 23:30.", "Demostrado en el entorno evaluado", "Pocos pedidos; el día anterior se simuló cambiando la fecha de un pedido en la base.", "-", "Bajo: el cambio de horario de verano/invierno de Chile no se probó."),
}

AMENAZAS = [
    "Datos pequeños y ficticios: 6 productos, cuentas demo y pedidos creados por las pruebas.",
    "Entorno local: todos los servicios en un mismo equipo (127.0.0.1). No se probó red real, HTTPS ni varios servidores.",
    "Gestor de secretos: en el equipo de ejecución se usó OpenBao 2.5.2 (versión de código abierto de Vault, misma API KV v2) en modo desarrollo, porque Docker no estaba disponible ahí. En el equipo de desarrollo se usa hashicorp/vault en Docker.",
    "Proveedor de pagos simulado (doble de prueba): las conclusiones de pago valen solo para el contrato simulado.",
    "Móvil emulado en Chromium (390x844), no un teléfono físico.",
    "Un solo navegador (Chromium sin interfaz).",
    "Quien escribió las pruebas es quien implementó la aplicación (trabajo individual).",
    "Algunos fallos se provocaron de forma controlada (detener procesos, demora de 9 s, sesiones vencidas en la base, respuesta descartada en el navegador); no son fallos reales espontáneos.",
    "Dos ejecuciones dan repetibilidad básica, no disponibilidad ni confiabilidad de producción.",
    "No se midió rendimiento en esta unidad, por lo que no se concluye nada sobre él.",
    "Los logs del backend registran la hora en UTC y las fichas en hora de Chile (UTC-3).",
    "El navegador de las pruebas usó la zona horaria del equipo (UTC). En las capturas de la versión 3.0.0 (RUN-RC1, RUN01, RUN02) la fecha de los pedidos aparece 3 horas adelante; desde 3.0.1 el frontend usa siempre la hora de Chile.",
    "Todas las ejecuciones se hicieron el 27-11-2026 entre las 21:36 y las 22:05 (hora de Chile), justo en el tramo donde el día UTC ya cambió. El caso de un pedido a mediodía se probó en el diagnóstico DIAG-INC04 y en P20 con fechas controladas, no con pedidos reales a esa hora.",
    "Revisión del protocolo: al ser trabajo individual, el plan no fue revisado por otro integrante; para compensarlo los criterios se escribieron con valores observables y se ejecutaron de forma automática.",
]


def cargar(run):
    return json.load(open(os.path.join(EVID, run, "resultados.json"), encoding="utf-8")), json.load(open(os.path.join(EVID, run, "ficha_ejecucion.json"), encoding="utf-8"))


def main():
    runs = {r: cargar(r) for r in ("RUN-RC1", "RUN01", "RUN02", "RUN03", "RUN04")}
    base = json.load(open(os.path.join(EVID, "RUN00-LINEA-BASE", "verificacion_integracion.json"), encoding="utf-8"))
    contratos = json.load(open(os.path.join(EVID, "CONTRATOS", "revision_contratos.json"), encoding="utf-8"))
    consolidado = []
    for p in PRUEBAS:
        est = {r: next(x for x in runs[r][0] if x["prueba"] == p["id"]) for r in runs}
        a, b = est["RUN03"], est["RUN04"]
        final = "Aprobada" if a["estado"] == b["estado"] == "Aprobada" else ("Intermitente (cuenta como fallida)" if "Aprobada" in (a["estado"], b["estado"]) else a["estado"])
        consolidado.append({"prueba": p["id"], "rc1": est["RUN-RC1"]["estado"], "run01": est["RUN01"]["estado"], "run02": est["RUN02"]["estado"],
                            "run03": a["estado"], "run04": b["estado"], "final": final,
                            "ejecuciones": [a["ejecucion"], b["ejecucion"]],
                            "evidencias": [e["id"] for e in a["evidencias"]] + [e["id"] for e in b["evidencias"]]})
    distintas = len(PRUEBAS)
    ejecutadas = sum(1 for c in consolidado if c["run03"] in ("Aprobada", "Fallida") and c["run04"] in ("Aprobada", "Fallida"))
    aprobadas = sum(1 for c in consolidado if c["final"] == "Aprobada")
    req_con_pruebas = {f["req"] for f in FLUJOS}
    demostrados = [r for r, c in CONCLUSIONES.items() if c[1].startswith("Demostrado")]
    indicadores = {
        "cobertura_diseno": {"num": len(req_con_pruebas), "den": len(REQUISITOS)},
        "ejecucion_plan": {"num": ejecutadas, "den": distintas, "bloqueadas": 0, "no_ejecutadas": 0},
        "aprobacion_observada": {"num": aprobadas, "den": ejecutadas},
        "logro_demostrado": {"num": len(demostrados), "den": len(REQUISITOS), "parciales": [r for r in CONCLUSIONES if r not in demostrados]},
        "historial": {r: sum(1 for c in consolidado if c[k] == "Aprobada") for r, k in (("RUN-RC1", "rc1"), ("RUN01", "run01"), ("RUN02", "run02"), ("RUN03", "run03"), ("RUN04", "run04"))},
        "repeticiones": {"ejecuciones_run03": len(runs["RUN03"][0]), "ejecuciones_run04": len(runs["RUN04"][0])},
    }
    pytest = {r: json.load(open(os.path.join(EVID, r, "pytest_resultados.json"), encoding="utf-8")) for r in runs}
    pytest_conteo = {r: {k: sum(1 for v in d.values() if v["resultado"] == k) for k in ("aprobada", "fallida", "omitida")} for r, d in pytest.items()}
    salida = {"plan": {"version": VERSION_PLAN, "cambios": CAMBIOS_PLAN, "requisitos": REQUISITOS, "flujos": FLUJOS, "criterios": CRITERIOS,
                       "pruebas": PRUEBAS, "fichas": FICHAS, "viewports": {"escritorio": VIEWPORT_ESCRITORIO, "movil": VIEWPORT_MOVIL}},
              "linea_base": base, "contratos": contratos,
              "runs": {r: {"ficha": f, "resultados": res} for r, (res, f) in runs.items()},
              "consolidado": consolidado, "indicadores": indicadores, "pytest": pytest_conteo,
              "incidencias": INCIDENCIAS, "bitacora": BITACORA, "conclusiones": CONCLUSIONES, "amenazas": AMENAZAS}
    with open(os.path.join(RAIZ, "docs", "expediente.json"), "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)
    print(json.dumps(indicadores, ensure_ascii=False))
    print(pytest_conteo)


if __name__ == "__main__":
    main()
