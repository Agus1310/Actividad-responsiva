import os
import json
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(RAIZ, "docs", "expediente.json"), encoding="utf-8"))
P = D["plan"]

NEGRITA = Font(bold=True, name="Calibri", size=11)
NORMAL = Font(name="Calibri", size=10)
GRIS = PatternFill("solid", start_color="D9D9D9")
LINEA = Side(style="thin", color="000000")
BORDE = Border(left=LINEA, right=LINEA, top=LINEA, bottom=LINEA)
AJUSTE = Alignment(wrap_text=True, vertical="top")

wb = Workbook()
wb.remove(wb.active)


def hoja(nombre, encabezados, filas, anchos, titulo=None):
    ws = wb.create_sheet(nombre)
    fila0 = 1
    if titulo:
        ws.cell(row=1, column=1, value=titulo).font = Font(bold=True, size=13)
        fila0 = 3
    for i, h in enumerate(encabezados, 1):
        c = ws.cell(row=fila0, column=i, value=h)
        c.font = NEGRITA
        c.fill = GRIS
        c.border = BORDE
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for r, fila in enumerate(filas, fila0 + 1):
        for i, v in enumerate(fila, 1):
            if isinstance(v, (list, tuple)):
                v = "\n".join(str(x) for x in v)
            c = ws.cell(row=r, column=i, value=v)
            c.font = NORMAL
            c.border = BORDE
            c.alignment = AJUSTE
    for i, a in enumerate(anchos, 1):
        ws.column_dimensions[get_column_letter(i)].width = a
    ws.freeze_panes = ws.cell(row=fila0 + 1, column=1)
    ws.auto_filter.ref = f"A{fila0}:{get_column_letter(len(encabezados))}{fila0 + max(len(filas), 1)}"
    return ws, fila0


flujos = {f["id"]: f for f in P["flujos"]}
consol = {c["prueba"]: c for c in D["consolidado"]}
runs = {r: {x["prueba"]: x for x in D["runs"][r]["resultados"]} for r in D["runs"]}


def req_de(prueba):
    ids = [x.strip() for x in prueba["flujo"].split(",")]
    if ids[0] == "Transversal":
        return "Transversal (R03, R06, R07)", "Transversal", "Todas", "Cliente / sin sesión", "API Gateway → todos los servicios"
    fs = [flujos[i] for i in ids]
    reqs = ", ".join(dict.fromkeys(f["req"] for f in fs))
    return reqs, ", ".join(ids), ", ".join(f["pantalla"] for f in fs) if len(fs) == 1 else "Recorrido móvil completo", ", ".join(dict.fromkeys(f["rol"] for f in fs)), "; ".join(dict.fromkeys(f["servicios"] for f in fs))


leeme = [
    ["Proyecto", "Fit Express (caso 21) - Evaluación 3: integración frontend-backend y validación basada en evidencias"],
    ["Integrante", "Agustín Llancao"],
    ["Versión final validada", "3.0.1 (commit 60c7437, huella de código 676804103613). Ejecuciones finales: RUN03 y RUN04"],
    ["Plan de pruebas", P["version"]],
    ["Cadena", "Requisito → flujo → pantalla → rol → servicio → criterio (CA) → prueba (P) → ejecución (RUN) → evidencia (E) → conclusión"],
    ["IDs", "R = requisito, F = flujo, CA = criterio de aceptación, P = prueba, RUNxx-Pyy-ESC/MOV/API = ejecución, E-... = evidencia (rutas en docs/evidencias/INDICE.md)"],
    ["Estado final de una prueba", "Aprobada solo si aprobó en RUN03 y en RUN04 (dos ejecuciones independientes sobre 3.0.1, cada una desde datos restaurados). Si aprueba en una y falla en la otra se cuenta como fallida (intermitente). RUN-RC1 (3.0.0-rc1), RUN01 y RUN02 (3.0.0) son historial y no se suman."],
    ["Hojas", "Trazabilidad, Requisitos, Flujos, Criterios, Pruebas, Ejecuciones, Incidencias, Bitácora, Indicadores, Línea base, Contratos, Amenazas"],
    ["Cómo editar", "Las columnas de estado tienen lista desplegable. Los indicadores se recalculan con fórmulas a partir de la hoja Trazabilidad y Requisitos."],
]
ws, _ = hoja("Léeme", ["Campo", "Detalle"], leeme, [26, 120], "Matriz de trazabilidad - Fit Express 3.0.0")

filas = []
for p in P["pruebas"]:
    reqs, fl, pant, rol, serv = req_de(p)
    c = consol[p["id"]]
    ev = c["evidencias"]
    filas.append([reqs, fl, pant, rol, serv, p["ca"], p["id"], p["desc"], p["tipo"], p["via"],
                  "Sí" if p.get("critico") else "No", c["ejecuciones"][0], c["run03"], c["ejecuciones"][1], c["run04"],
                  c["final"], len(ev), f"{ev[0]} ... {ev[-1]}" if ev else "-", c["rc1"], c["run01"], c["run02"]])
cab = ["Requisito", "Flujo", "Pantalla", "Rol", "Servicios", "Criterio", "Prueba", "Descripción", "Tipo", "Vía", "Recorrido crítico",
       "Ejecución 1", "Estado RUN03", "Ejecución 2", "Estado RUN04", "Estado final (3.0.1)", "N° evidencias", "Evidencias (primera ... última)",
       "Historial RUN-RC1 (3.0.0-rc1)", "Historial RUN01 (3.0.0)", "Historial RUN02 (3.0.0)"]
ws, f0 = hoja("Trazabilidad", cab, filas, [16, 14, 18, 16, 30, 9, 8, 32, 16, 16, 10, 18, 11, 18, 11, 12, 9, 46, 12, 12, 12])
dv = DataValidation(type="list", formula1='"Aprobada,Fallida,Bloqueada,No ejecutada,Intermitente (cuenta como fallida)"', allow_blank=True)
ws.add_data_validation(dv)
for col in ("M", "O", "P", "S", "T", "U"):
    dv.add(f"{col}{f0 + 1}:{col}{f0 + len(filas)}")
N_TRAZ = len(filas)

filas = []
for rid, desc in P["requisitos"].items():
    fs = [f for f in P["flujos"] if f["req"] == rid]
    ps = [p["id"] for p in P["pruebas"] if any(x.strip() in [f["id"] for f in fs] for x in p["flujo"].split(","))]
    ejs = [e for pid in ps for e in consol[pid]["ejecuciones"]]
    nev = sum(len(consol[pid]["evidencias"]) for pid in ps)
    con = D["conclusiones"][rid]
    filas.append([rid, desc, ", ".join(f["id"] for f in fs), ", ".join(sorted({ca for f in fs for ca in f["ca"]})), ", ".join(ps),
                  ejs, f"{nev} evidencias (ver Trazabilidad e INDICE.md)", con[0], con[1], con[2], con[4], con[3]])
ws, f0 = hoja("Requisitos", ["Requisito", "Descripción", "Flujos", "Criterios", "Pruebas", "Ejecuciones (3.0.1)", "Evidencias", "Afirmación (qué se demostró)", "Resultado", "Límite de validez", "Riesgo pendiente", "Próxima acción"],
              filas, [9, 32, 10, 20, 18, 22, 18, 48, 20, 40, 30, 28])
dv2 = DataValidation(type="list", formula1='"Demostrado en el entorno evaluado,Parcialmente demostrado,No demostrado,No evaluado"', allow_blank=False)
ws.add_data_validation(dv2)
dv2.add(f"I{f0 + 1}:I{f0 + len(filas)}")
N_REQ = len(filas)

filas = [[f["id"], f["req"], f["objetivo"], f["rol"], f["pantalla"], f["servicios"], f["datos"], f["criticidad"], f["justificacion"],
          "Sí" if f["critico"] else "No", f["inicial"], "Agustín Llancao", f["dependencia"], ", ".join(f["ca"])] for f in P["flujos"]]
hoja("Flujos", ["Flujo", "Requisito", "Objetivo", "Rol", "Pantalla", "Servicios", "Datos", "Criticidad", "Justificación", "Recorrido crítico", "Estado en línea base", "Responsable", "Dependencia externa", "Criterios"],
     filas, [7, 9, 26, 16, 18, 34, 24, 10, 36, 10, 22, 16, 24, 22])

filas = []
for ca, txt in P["criterios"].items():
    ps = [p["id"] for p in P["pruebas"] if p["ca"] == ca]
    filas.append([ca, txt, ", ".join(ps)])
hoja("Criterios", ["Criterio", "Texto verificable", "Pruebas"], filas, [9, 110, 12])

filas = []
for p in P["pruebas"]:
    fi = P["fichas"][p["id"]]
    esperado = runs["RUN01"][p["id"]]["esperado"]
    filas.append([p["id"], p["ca"], p["flujo"], p["desc"], p["tipo"], p["via"], fi[0], fi[1], esperado, fi[2], fi[3], ", ".join(p.get("pytest", [])) or "-"])
hoja("Pruebas", ["Prueba", "Criterio", "Flujo", "Descripción", "Tipo", "Vía", "Precondiciones / datos", "Procedimiento", "Resultado esperado", "Cómo se verifica (evidencias)", "Restauración", "Tests pytest"],
     filas, [8, 9, 12, 28, 16, 14, 36, 50, 44, 44, 26, 34])

INC_DE = {"RUN-RC1-P05-ESC": "INC-01", "RUN-RC1-P04-ESC": "INC-02", "RUN-RC1-P18-ESC": "INC-02, INC-03", "RUN01-P20-ESC": "INC-04 (hallada al analizar)", "RUN02-P20-ESC": "INC-04 (hallada al analizar)"}
filas = []
for r in ("RUN-RC1", "RUN01", "RUN02", "RUN03", "RUN04"):
    fi = D["runs"][r]["ficha"]
    final = r in ("RUN03", "RUN04")
    for x in D["runs"][r]["resultados"]:
        inc = INC_DE.get(x["ejecucion"], "-")
        seguimiento = "Versión final: cuenta para el resultado" if final else "Historial: no se suma al resultado final"
        if inc != "-":
            seguimiento += "; repetida en RUN01/RUN02 y en RUN03/RUN04" if r == "RUN-RC1" else "; repetida con el control nuevo en RUN03/RUN04"
        filas.append([x["ejecucion"], r, fi["version"], fi["commit"], x["prueba"], x["criterio"], x["viewport"], x["inicio"], x["fin"], x["duracion_s"],
                      x["esperado"], x["observado"], x["estado"], x.get("motivo") or "-", ", ".join(x.get("correlacion", [])[:6]) or "-",
                      [f"{e['id']}: {e['ruta']}" for e in x["evidencias"]], inc, seguimiento])
hoja("Ejecuciones", ["Ejecución", "Corrida", "Versión", "Commit", "Prueba", "Criterio", "Viewport", "Inicio", "Fin", "Duración (s)", "Esperado", "Observado", "Estado", "Motivo si falla", "Correlación (X-Request-Id / pedido)", "Evidencias", "Incidencia asociada", "Seguimiento"],
     filas, [20, 9, 10, 9, 8, 9, 18, 24, 24, 9, 40, 70, 10, 30, 40, 60, 14, 30])

filas = []
for r in ("RUN00-LINEA-BASE", "RUN-RC1", "RUN01", "RUN02", "RUN03", "RUN04"):
    if r == "RUN00-LINEA-BASE":
        filas.append([r, "2.0", "f333716", "-", D["linea_base"]["fecha"], "-", "-", "Sonda de línea base (LB01-LB06): 2 de 6 controles cumplidos; pytest 48 aprobadas, 3 omitidas", "Línea base"])
        continue
    fi = D["runs"][r]["ficha"]
    cnt = D["pytest"][r]
    conteo = ", ".join(f"{v} {k.lower()}s" for k, v in fi["conteo"].items())
    filas.append([r, fi["version"], fi["commit"], fi["huella_codigo"], fi["inicio"], fi["fin"], fi["plan"],
                  f"{conteo}; pytest {cnt['aprobada']} aprobadas, {cnt['fallida']} fallidas, {cnt['omitida']} omitidas",
                  "Final" if r in ("RUN03", "RUN04") else "Historial"])
f3 = D["runs"]["RUN03"]["ficha"]
hoja("Corridas", ["Corrida", "Versión", "Commit", "Huella código", "Inicio", "Fin", "Plan", "Resultado", "Uso"], filas, [18, 10, 9, 14, 26, 26, 22, 60, 10],
     f"Entorno: {f3['sistema']}; Python {f3['python']}; OpenBao {f3['gestor_secretos']}; {f3['navegador']}; zona {f3['zona_horaria']}")

filas = [[i["id"], i["origen"], i["prioridad"], i["sintoma"], i["impacto"], i["reproducir"], i["esperado"], i["causa"], i["correccion"], i["version"], i["nueva_ejecucion"], i["regresion"], i["estado"]] for i in D["incidencias"]]
hoja("Incidencias", ["ID", "Origen (ejecución)", "Prioridad", "Síntoma", "Impacto", "Cómo reproducir", "Comportamiento esperado", "Causa", "Corrección", "Versión corregida", "Nueva ejecución", "Regresión", "Estado"],
     filas, [8, 30, 9, 40, 34, 34, 28, 44, 40, 14, 36, 24, 9])

filas = [[b["inc"], b["fecha"], b["version"], b["flujo"], b["diferencia"], b["cambio"], b["prueba"], b["estado"], b["siguiente"]] for b in D["bitacora"]]
hoja("Bitácora", ["Incremento", "Fecha y hora (Chile)", "Versión / commit", "Flujo", "Diferencia detectada", "Cambio realizado", "Prueba / ejecución", "Estado", "Siguiente acción"],
     filas, [12, 18, 18, 14, 48, 48, 30, 18, 26])

ws = wb.create_sheet("Indicadores")
ws["A1"] = "Indicadores (se recalculan desde Trazabilidad y Requisitos)"
ws["A1"].font = Font(bold=True, size=13)
cab = ["Indicador", "Numerador", "Denominador", "Resultado", "Cómo se calcula"]
for i, h in enumerate(cab, 1):
    c = ws.cell(row=3, column=i, value=h)
    c.font = NEGRITA
    c.fill = GRIS
    c.border = BORDE
t0, t1 = 2, 1 + N_TRAZ
r0, r1 = 2, 1 + N_REQ
filas = [
    ["Cobertura de diseño", f"=COUNTIFS(Requisitos!E{r0}:E{r1},\"<>\")", f"=COUNTA(Requisitos!A{r0}:A{r1})", "Requisitos con criterios y pruebas definidos / requisitos del alcance. Mide planificación, no logro"],
    ["Ejecución del plan", f"=COUNTA(Trazabilidad!G{t0}:G{t1})-COUNTIF(Trazabilidad!P{t0}:P{t1},\"Bloqueada\")-COUNTIF(Trazabilidad!P{t0}:P{t1},\"No ejecutada\")", f"=COUNTA(Trazabilidad!G{t0}:G{t1})", "Pruebas distintas con resultado aprobado o fallido / pruebas planificadas. Bloqueadas: 0. No ejecutadas: 0"],
    ["Aprobación observada", f"=COUNTIF(Trazabilidad!P{t0}:P{t1},\"Aprobada\")", "=B5", "Pruebas distintas aprobadas en RUN03 y RUN04 / pruebas distintas ejecutadas. Intermitente = fallida"],
    ["Logro demostrado", f"=COUNTIF(Requisitos!I{r0}:I{r1},\"Demostrado en el entorno evaluado\")", f"=COUNTA(Requisitos!A{r0}:A{r1})", "Requisitos demostrados / requisitos del alcance. R06 es parcial (pago con doble de prueba) y no cuenta"],
    ["Historial RUN-RC1 (3.0.0-rc1)", f"=COUNTIF(Trazabilidad!S{t0}:S{t1},\"Aprobada\")", f"=COUNTA(Trazabilidad!G{t0}:G{t1})", "Antes de corregir INC-01 a INC-03. No se suma al resultado final"],
    ["Historial RUN01 y RUN02 (3.0.0)", f"=COUNTIFS(Trazabilidad!T{t0}:T{t1},\"Aprobada\",Trazabilidad!U{t0}:U{t1},\"Aprobada\")", f"=COUNTA(Trazabilidad!G{t0}:G{t1})", "Antes de corregir INC-04 (P20 aprobaba porque repetía la consulta del servicio). No se suma"],
]
for r, f in enumerate(filas, 4):
    vals = [f[0], f[1], f[2], f"=IF(C{r}=0,\"-\",B{r}/C{r})", f[3]]
    for i, v in enumerate(vals, 1):
        c = ws.cell(row=r, column=i, value=v)
        c.border = BORDE
        c.font = NORMAL
        c.alignment = AJUSTE
    ws.cell(row=r, column=4).number_format = "0.0%"
ws.cell(row=11, column=1, value="Pytest (suite API)").font = NEGRITA
for i, (run, cnt) in enumerate(D["pytest"].items(), 12):
    ws.cell(row=i, column=1, value=run)
    ws.cell(row=i, column=2, value=f"{cnt['aprobada']} aprobadas, {cnt['fallida']} fallidas, {cnt['omitida']} omitidas (test_6_caidas, se omiten si no se detienen servicios a mano)")
for col, a in zip("ABCDE", [34, 18, 14, 12, 80]):
    ws.column_dimensions[col].width = a

filas = [[x["id"], x["verificacion"], x["esperado"], x["observado"], "Cumple" if x["cumple"] else "No cumple"] for x in D["linea_base"]["resultados"]]
hoja("Línea base", ["Control", "Verificación (versión 2.0)", "Esperado", "Observado", "Resultado"], filas, [8, 46, 34, 60, 12], f"Línea base RUN00 - {D['linea_base']['fecha']}")

ct = D["contratos"]
filas = [[x["metodo"], x["ruta"], "Sí" if x["publicada_en_gateway"] else "No", "Usada por el frontend"] for x in ct["llamadas_del_frontend"]]
filas += [[x.split(" ", 1)[0], x.split(" ", 1)[1], "Sí", "Publicada pero sin pantalla (uso por API, webhook o pruebas)"] for x in ct["rutas_del_gateway_que_el_frontend_no_usa"]]
hoja("Contratos", ["Método", "Ruta", "Publicada en gateway", "Observación"], filas, [9, 44, 12, 56])

hoja("Amenazas", ["N°", "Amenaza a la validez"], [[i, a] for i, a in enumerate(D["amenazas"], 1)], [5, 130])

for w in wb.worksheets:
    w.sheet_view.zoomScale = 90
salida = os.path.join(RAIZ, "docs", "Matriz_Trazabilidad_FitExpress.xlsx")
wb.save(salida)
print(salida)
