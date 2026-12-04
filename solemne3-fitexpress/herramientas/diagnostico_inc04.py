import os
import json
import shutil
import sqlite3
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(RAIZ, "backend", "orders", "data", "orders.db")
SALIDA = os.path.join(RAIZ, "docs", "evidencias", "DIAG-INC04")
ZONA = ZoneInfo("America/Santiago")

viejo = subprocess.run(["git", "show", "36935c2:backend/orders/main.py"], cwd=RAIZ, capture_output=True, text=True).stdout
inicio = viejo.index('"""SELECT substr(')
sql_viejo = viejo[inicio + 3:viejo.index('"""', inicio + 3)]

def evaluar(ruta, hoy):
    con = sqlite3.connect(ruta)
    con.row_factory = sqlite3.Row
    filas_viejas = [dict(f) for f in con.execute(sql_viejo).fetchall()]
    detalle = [dict(f) for f in con.execute("""SELECT p.id, p.creado_en, d.nombre, d.cantidad, d.subtotal
        FROM pedidos p JOIN detalle_pedido d ON d.pedido_id = p.id WHERE p.estado NOT IN ('pendiente_pago', 'cancelado')""").fetchall()]
    con.close()
    ultimo = filas_viejas[0]["dia"] if filas_viejas else None
    panel_viejo = sorted((f["nombre"], f["unidades"], f["ventas"]) for f in filas_viejas if f["dia"] == ultimo)
    esperado = {}
    for f in detalle:
        f["dia_utc"] = f["creado_en"][:10]
        f["dia_chile"] = datetime.fromisoformat(f["creado_en"]).astimezone(ZONA).date().isoformat()
        if f["dia_chile"] == hoy:
            e = esperado.setdefault(f["nombre"], [0, 0])
            e[0] += f["cantidad"]
            e[1] += f["subtotal"]
    esperado = sorted((n, u, v) for n, (u, v) in esperado.items())
    return {"dia_que_mostraba_el_panel_3_0_0": ultimo, "panel_3_0_0": panel_viejo, "panel_esperado_hoy_chile": esperado,
            "pedidos": [{k: f[k] for k in ("id", "creado_en", "dia_utc", "dia_chile")} for f in detalle],
            "coinciden": panel_viejo == esperado}


ahora = datetime.now(ZONA)
hoy = ahora.date()
copia = os.path.join(SALIDA, "orders_copia_diagnostico.db")
shutil.copy(DB, copia)
real = evaluar(copia, hoy.isoformat())
con = sqlite3.connect(copia)
ids = [r[0] for r in con.execute("SELECT DISTINCT id FROM pedidos WHERE estado NOT IN ('pendiente_pago', 'cancelado') ORDER BY id")]
horas = [datetime(hoy.year, hoy.month, hoy.day, 12, 0, tzinfo=ZONA), datetime(hoy.year, hoy.month, hoy.day, 22, 30, tzinfo=ZONA)]
for pid, h in zip(ids, horas):
    con.execute("UPDATE pedidos SET creado_en = ? WHERE id = ?", (h.astimezone(ZoneInfo("UTC")).isoformat(), pid))
con.commit()
con.close()
controlado = evaluar(copia, hoy.isoformat())
controlado["cambio_aplicado_en_la_copia"] = {pid: h.isoformat() for pid, h in zip(ids, horas)}
os.remove(copia)

resultado = {
    "fecha": ahora.strftime("%Y-%m-%d %H:%M:%S %z"),
    "hoy_en_chile": hoy.isoformat(),
    "hipotesis": "H6: la versión 3.0.0 agrupa las ventas por la fecha UTC (substr de creado_en) y el panel muestra el último día con ventas, no el día actual de Chile",
    "consulta_3_0_0": sql_viejo.strip(),
    "H6a_datos_reales_de_RUN04": real,
    "H6b_copia_con_un_pedido_a_las_12_00_y_otro_a_las_22_30_de_hoy": controlado,
    "conclusion": ("H6 confirmada" if not controlado["coinciden"] else "H6 no confirmada")
                  + ". Con los datos de RUN04 (todos los pedidos de hoy hechos después de las 21:00) la lógica antigua coincide por casualidad"
                  + (" y por eso RUN01 y RUN02 no detectaron el error." if real["coinciden"] else "."),
}
with open(os.path.join(SALIDA, "diagnostico.json"), "w", encoding="utf-8") as f:
    json.dump(resultado, f, ensure_ascii=False, indent=2)
print(json.dumps({"H6a": {k: real[k] for k in ("dia_que_mostraba_el_panel_3_0_0", "panel_3_0_0", "panel_esperado_hoy_chile", "coinciden")},
                  "H6b": {k: controlado[k] for k in ("dia_que_mostraba_el_panel_3_0_0", "panel_3_0_0", "panel_esperado_hoy_chile", "coinciden")},
                  "conclusion": resultado["conclusion"]}, ensure_ascii=False, indent=1))
