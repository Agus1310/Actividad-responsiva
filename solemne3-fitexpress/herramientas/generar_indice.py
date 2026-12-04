import os
import json

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVID = os.path.join(RAIZ, "docs", "evidencias")

lineas = ["# Índice de evidencias - Fit Express, Evaluación 3", "",
          "Todas las rutas son relativas a `docs/evidencias/`. Los IDs de evidencia tienen la forma `E-<ejecución>-<prueba>-<ESC|MOV|API>-<n>`.",
          "Contraseñas, tokens y encabezados Authorization fueron ocultados (`***` u `[omitido]`) por el ejecutor antes de guardar.", "",
          "## Ejecuciones", "",
          "| Ejecución | Versión | Commit | Huella código | Inicio | Resultado | Carpeta |", "|---|---|---|---|---|---|---|",
          "| RUN00 (línea base) | 2.0 (Solemne 2) | f333716 | - | ver fecha_inicio.txt | pytest 48 aprobadas, 3 omitidas; integración: 2 de 6 controles cumplidos | RUN00-LINEA-BASE/ |"]
for run in ("RUN-RC1", "RUN01", "RUN02", "RUN03", "RUN04"):
    f = json.load(open(os.path.join(EVID, run, "ficha_ejecucion.json"), encoding="utf-8"))
    conteo = ", ".join(f"{v} {k.lower()}s" for k, v in f["conteo"].items())
    uso = " (final)" if run in ("RUN03", "RUN04") else " (historial)"
    lineas.append(f"| {run}{uso} | {f['version']} | {f['commit']} | {f['huella_codigo']} | {f['inicio']} | {conteo} | {run}/ |")
lineas += ["", "La versión final es 3.0.1: su resultado sale de RUN03 y RUN04. RUN-RC1, RUN01 y RUN02 se conservan como historial (versiones anteriores) y no se suman.", "", "Otras fuentes:", "",
           "- `RUN00-LINEA-BASE/`: `pytest_salida.txt`, `pytest_junit.xml`, `verificacion_integracion.json` (controles LB01 a LB06), `version.txt`.",
           "- `DIAG-RC1/`: diagnóstico de las incidencias de RUN-RC1 (`diagnostico.json` con hipótesis H1 a H5, `diagnostico_H3.png`, `diag_P18_repeticion.txt`).",
           "- `DIAG-INC04/diagnostico.json`: diagnóstico de INC-04 (hipótesis H6a con los datos de RUN04 y H6b con una copia de orders.db con fechas controladas).",
           "- `CONTRATOS/revision_contratos.json`: comparación de las llamadas del frontend con las rutas publicadas del gateway.",
           "- Cada ejecución tiene `ficha_ejecucion.json` (contexto), `resultados.json` (todas las pruebas), `logs/` (logs completos del backend) y `pytest_junit.xml`.", ""]

for run in ("RUN03", "RUN04", "RUN-RC1", "RUN01", "RUN02"):
    resultados = json.load(open(os.path.join(EVID, run, "resultados.json"), encoding="utf-8"))
    lineas += [f"## {run}", "", "| Evidencia | Prueba | Tipo | Ruta | Descripción |", "|---|---|---|---|---|"]
    for r in resultados:
        for e in r["evidencias"]:
            ruta = e["ruta"] if e["ruta"].startswith(run) else f"{run}/{e['ruta']}"
            lineas.append(f"| {e['id']} | {r['prueba']} ({r['estado']}) | {e['tipo']} | `{ruta}` | {e['descripcion']} |")
    lineas.append("")

with open(os.path.join(EVID, "INDICE.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lineas) + "\n")
print(len(lineas), "líneas")
