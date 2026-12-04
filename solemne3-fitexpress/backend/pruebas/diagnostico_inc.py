import os
import re
import sys
import json
import sqlite3

from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
BACK = os.path.dirname(AQUI)
sys.path.insert(0, BACK)
from iniciar import leer_env

FRONT = "http://127.0.0.1:5500"
salida = sys.argv[1]
env = leer_env()
email, clave = env["DEMO_CLIENTE_A_EMAIL"], env["DEMO_CLIENTE_A_PASSWORD"]
resultado = {}


def login(pg):
    pg.goto(FRONT)
    pg.wait_for_selector(".menu-card")
    pg.fill("#loginEmail", email)
    pg.fill("#loginPassword", clave)
    pg.click("#formLogin button[type=submit]")
    pg.wait_for_selector("#sesionActiva:not([hidden])")


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1366, "height": 768})
    pg.route(re.compile(r"fonts\.(googleapis|gstatic)"), lambda r: r.abort())

    login(pg)
    resultado["H1_barra_al_mostrar_sesion"] = pg.locator("#navUsuario").inner_text()
    pg.fill("#perfilTelefono", "abc")
    escrito = pg.locator("#perfilTelefono").input_value()
    pg.wait_for_timeout(1500)
    resultado["H2_telefono_escrito"] = escrito
    resultado["H2_telefono_1_5s_despues"] = pg.locator("#perfilTelefono").input_value()
    resultado["H1_barra_1_5s_despues"] = pg.locator("#navUsuario").inner_text()

    pg.click("#btnSalir")
    pg.wait_for_selector("#formLogin:not([hidden])")
    pg.route("**/api/v1/clients/me", lambda r: r.fulfill(status=401, json={"detail": "Sesion invalida o expirada"}))
    pg.fill("#loginEmail", email)
    pg.fill("#loginPassword", clave)
    pg.click("#formLogin button[type=submit]")
    pg.wait_for_timeout(1500)
    resultado["H3_mensaje_si_la_sesion_cae_al_cargar_perfil"] = pg.locator("#errorLogin").inner_text()
    pg.screenshot(path=os.path.join(salida, "diagnostico_H3.png"))
    b.close()

with open(os.path.join(salida, "diagnostico.json"), "w", encoding="utf-8") as f:
    json.dump(resultado, f, ensure_ascii=False, indent=2)
print(json.dumps(resultado, ensure_ascii=False, indent=2))
