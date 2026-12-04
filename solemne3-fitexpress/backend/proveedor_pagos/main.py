import os
import hmac
import json
import html
import uuid
import hashlib
import secrets

import httpx
from fastapi import FastAPI, HTTPException, Header, Form
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from comun.seguridad import leer_secretos, agregar_logs

GATEWAY_URL = os.getenv("GATEWAY_URL", "http://127.0.0.1:8000")

app = FastAPI(title="Proveedor de pagos simulado (doble de prueba)")
agregar_logs(app, "proveedor")

transacciones = {}


class Transaccion(BaseModel):
    provider_ref: str = Field(max_length=60)
    monto: int = Field(gt=0)
    orden: str = Field(max_length=40)


def pagina(titulo, cuerpo):
    return HTMLResponse(f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>
body {{ font-family: system-ui, sans-serif; background: #eef1f5; margin: 0; padding: 2rem 1rem; color: #1d2433; }}
.caja {{ max-width: 420px; margin: 0 auto; background: #fff; border-radius: 12px; padding: 1.5rem; box-shadow: 0 4px 16px #0001; }}
.aviso {{ font-size: .8rem; background: #fff4d6; padding: .5rem .7rem; border-radius: 8px; margin-bottom: 1rem; }}
.monto {{ font-size: 2rem; font-weight: 700; margin: .5rem 0 1rem; }}
button {{ width: 100%; padding: .8rem; border: 0; border-radius: 8px; font-size: 1rem; font-weight: 600; cursor: pointer; margin-top: .6rem; }}
.aprobar {{ background: #1f6f43; color: #fff; }}
.rechazar {{ background: #e5e7eb; color: #1d2433; }}
</style></head><body><div class="caja">
<div class="aviso">Pasarela de pagos de prueba. No se cobra dinero real.</div>
{cuerpo}
</div></body></html>""")


@app.get("/health")
def health():
    return {"status": "OK", "service": "proveedor-simulado"}


@app.post("/transacciones", status_code=201)
def crear_transaccion(datos: Transaccion, x_api_key: str = Header(default="")):
    esperada = leer_secretos("proveedor-simulado")["provider_api_key"]
    if not secrets.compare_digest(x_api_key, esperada):
        raise HTTPException(status_code=401, detail="Comercio no autorizado")
    transacciones[datos.provider_ref] = {"monto": datos.monto, "orden": datos.orden, "estado": "pendiente"}
    return {"provider_ref": datos.provider_ref}


@app.get("/pagar")
def ver_pago(ref: str):
    t = transacciones.get(ref)
    if t is None:
        return pagina("Transacción no encontrada", "<h2>Transacción no encontrada</h2><p>Vuelve a Fit Express e intenta pagar de nuevo.</p>")
    if t["estado"] != "pendiente":
        return pagina("Pago ya procesado", f"<h2>Este pago ya fue {html.escape(t['estado'])}</h2><p>Puedes cerrar esta ventana.</p>")
    ref_html = html.escape(ref)
    return pagina("Pagar pedido", f"""
<h2>Fit Express</h2>
<p>Pedido {html.escape(t['orden'])}</p>
<div class="monto">${t['monto']:,}</div>
<form method="post" action="/pagar/{ref_html}"><input type="hidden" name="decision" value="aprobado"><button class="aprobar" id="btnAprobar">Pagar</button></form>
<form method="post" action="/pagar/{ref_html}"><input type="hidden" name="decision" value="rechazado"><button class="rechazar" id="btnRechazar">Rechazar pago</button></form>
""".replace(",", "."))


@app.post("/pagar/{ref}")
def decidir_pago(ref: str, decision: str = Form(...)):
    t = transacciones.get(ref)
    if t is None or decision not in ("aprobado", "rechazado"):
        return pagina("Error", "<h2>Transacción no válida</h2>")
    if t["estado"] != "pendiente":
        return pagina("Pago ya procesado", f"<h2>Este pago ya fue {html.escape(t['estado'])}</h2>")

    aviso = {"event_id": "EVT-" + uuid.uuid4().hex[:10], "provider_ref": ref, "estado": decision, "monto": t["monto"]}
    cuerpo = json.dumps(aviso).encode()
    secreto = leer_secretos("proveedor-simulado")["provider_webhook_secret"]
    firma = hmac.new(secreto.encode(), cuerpo, hashlib.sha256).hexdigest()
    try:
        r = httpx.post(f"{GATEWAY_URL}/api/v1/payments/webhook", content=cuerpo, timeout=10,
                       headers={"Content-Type": "application/json", "X-Proveedor-Firma": firma})
    except httpx.RequestError:
        return pagina("Error", "<h2>No pudimos avisar al comercio</h2><p>Intenta de nuevo en un momento.</p>")
    if r.status_code != 200:
        return pagina("Error", f"<h2>El comercio rechazó el aviso ({r.status_code})</h2>")

    t["estado"] = decision
    if decision == "aprobado":
        return pagina("Pago aprobado", "<h2 id='resultado'>Pago aprobado</h2><p>Ya puedes cerrar esta ventana y volver a Fit Express.</p>")
    return pagina("Pago rechazado", "<h2 id='resultado'>Pago rechazado</h2><p>No se hizo ningún cobro. Puedes cerrar esta ventana.</p>")
