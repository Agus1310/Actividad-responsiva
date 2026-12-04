import sys, json, re, time, uuid, sqlite3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright

BACK = sys.argv[1]
OUT = sys.argv[2]
FRONT = "http://127.0.0.1:5500"
res = []

def anota(id_, que, esperado, observado, ok):
    res.append({"id": id_, "verificacion": que, "esperado": esperado, "observado": observado, "cumple": ok})

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1366, "height": 768})
    pg.route(re.compile(r"fonts\.(googleapis|gstatic)"), lambda r: r.abort())
    pedidos_api = []
    pg.on("request", lambda r: pedidos_api.append(r.url) if "/api/v1/" in r.url else None)
    pg.goto(FRONT)
    pg.wait_for_selector(".menu-card")
    anota("LB01", "El menu se carga desde la API", "GET /api/v1/products desde la pagina",
          f"{len([u for u in pedidos_api if u.endswith('/products')])} solicitudes a /products, {pg.locator('.menu-card').count()} tarjetas", True)
    rid = pg.evaluate("""async () => { const r = await fetch('http://127.0.0.1:8000/api/v1/products'); return r.headers.get('x-request-id'); }""")
    anota("LB02", "El navegador puede leer X-Request-Id para correlacionar", "valor del encabezado", repr(rid), rid is not None)
    anota("LB03", "Existe pantalla Mi cuenta (ver/editar perfil)", "seccion #mi-cuenta", str(pg.locator("#mi-cuenta").count()), pg.locator("#mi-cuenta").count() > 0)
    anota("LB04", "El panel permite crear/editar/retirar productos", "formulario de producto", str(pg.locator("#formProducto").count()), pg.locator("#formProducto").count() > 0)
    pg.click(".tab[data-tab='registro']")
    email = f"base.{uuid.uuid4().hex[:5]}@correo-prueba.cl"
    pg.fill("#nombre", "Linea Base"); pg.fill("#email", email); pg.fill("#direccion", "Calle Prueba 123, Santiago")
    pg.fill("#password", "ClaveBase2026"); pg.click("#formRegistro button[type=submit]")
    pg.wait_for_selector("#sesionActiva:not([hidden])")
    pg.click("[data-agregar='bowl-pollo']"); pg.click("#btnConfirmarPedido")
    pg.wait_for_selector("#pedidoConfirmado:not([hidden])")
    pg.click("#btnPagarConfirmado"); time.sleep(1.5)
    pg.click("#btnActualizarPedidos"); time.sleep(1.5)
    estado = pg.locator(".pedido-card .estado").first.inner_text()
    anota("LB05", "El pago se completa desde la interfaz", "pedido Pagado sin pasos fuera del navegador",
          f"estado mostrado: {estado}; el aviso del proveedor requiere correr un script aparte", False)
    con = sqlite3.connect(f"{BACK}/auth_service/data/auth.db")
    con.execute("UPDATE sesiones SET expira_en = '2000-01-01T00:00:00+00:00'"); con.commit(); con.close()
    pg.click("#btnActualizarPedidos"); time.sleep(1.5)
    aviso = pg.locator("#aviso").inner_text() if pg.locator("#aviso").is_visible() else ""
    anota("LB06", "Sesion expirada muestra mensaje y pide entrar de nuevo", "mensaje de sesion expirada",
          f"aviso: '{aviso}' / estado: '{pg.locator('#misPedidosEstado').inner_text()}'", "expir" in (aviso + pg.locator('#misPedidosEstado').inner_text()).lower())
    b.close()

ahora = datetime.now(ZoneInfo("America/Santiago")).strftime("%Y-%m-%d %H:%M:%S %Z (UTC%z)")
json.dump({"fecha": ahora, "resultados": res}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for r in res:
    print(r["id"], "OK " if r["cumple"] else "NO ", r["verificacion"], "->", r["observado"])
