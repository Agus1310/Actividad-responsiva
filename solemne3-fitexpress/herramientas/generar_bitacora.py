import os
import json
import subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(RAIZ, "docs", "expediente.json"), encoding="utf-8"))


def celda(t):
    return str(t).replace("|", "/").replace("\n", " ")


L = ["# Bitácora de integración y contribuciones - Fit Express", "",
     "Integrante: Agustín Llancao (trabajo individual). Todas las tareas, commits y ejecuciones de esta bitácora son de su autoría.", "",
     "Horas en hora de Chile (America/Santiago, UTC-3). El historial completo está en `git log` del repositorio.", "",
     "## Incrementos", "",
     "| Incremento | Fecha | Versión / commit | Flujo | Diferencia de contrato o brecha | Cambio realizado | Prueba asociada | Estado | Siguiente acción |",
     "|---|---|---|---|---|---|---|---|---|"]
for b in D["bitacora"]:
    L.append("| " + " | ".join(celda(b[k]) for k in ("inc", "fecha", "version", "flujo", "diferencia", "cambio", "prueba", "estado", "siguiente")) + " |")
L += ["", "## Incidencias", "",
      "| ID | Origen | Prioridad | Causa | Corrección | Versión | Nueva ejecución | Regresión | Estado |", "|---|---|---|---|---|---|---|---|---|"]
for i in D["incidencias"]:
    L.append("| " + " | ".join(celda(i[k]) for k in ("id", "origen", "prioridad", "causa", "correccion", "version", "nueva_ejecucion", "regresion", "estado")) + " |")
L += ["", "Incidencias abiertas: ninguna. Limitaciones que siguen vigentes: ver la hoja Amenazas de la matriz y el informe.", "",
      "## Cambios del plan de pruebas", "", "| Versión | Fecha | Cambio | Pruebas a repetir |", "|---|---|---|---|"]
for c in D["plan"]["cambios"]:
    L.append(f"| {c['version']} | {c['fecha']} | {celda(c['cambio'])} | {celda(c['repetir'])} |")
L += ["", "## Ejecuciones", "", "| Corrida | Versión | Commit | Inicio | Resultado | Uso |", "|---|---|---|---|---|---|"]
for r, v in D["runs"].items():
    f = v["ficha"]
    conteo = ", ".join(f"{n} {k.lower()}s" for k, n in f["conteo"].items())
    L.append(f"| {r} | {f['version']} | {f['commit']} | {f['inicio']} | {conteo} | {'Final' if r in ('RUN03', 'RUN04') else 'Historial'} |")
log = subprocess.run(["git", "log", "--reverse", "--date=format-local:%d-%m-%Y %H:%M", "--format=%h|%cd|%s"], cwd=RAIZ, capture_output=True, text=True,
                     env={**os.environ, "TZ": "America/Santiago"}).stdout.strip().splitlines()
NOTAS = {"433fdc0": "Por un error al agregar los archivos, este commit solo trasladó los documentos de la Unidad 2 a docs/unidad2; las evidencias de 3.0.0 quedaron en el commit del expediente. No se reescribió el historial para no cambiar los commits ya citados en las fichas de ejecución."}
L += ["", "## Historial de commits", "", "Los commits del expediente posteriores a 60c7437 solo agregan documentos y evidencias; no cambian frontend/ ni backend/ (la huella de código sigue siendo 676804103613, se puede comprobar con `python herramientas/huella.py`).", "",
      "| Commit | Fecha | Descripción | Nota |", "|---|---|---|---|"]
for linea in log:
    h, f, s = linea.split("|", 2)
    L.append(f"| {h} | {f} | {celda(s)} | {NOTAS.get(h, '')} |")
L += ["", "## Contribuciones", "",
      "| Integrante | Aportes | Respaldo |", "|---|---|---|",
      "| Agustín Llancao | Alcance e inventario de flujos; criterios y plan de pruebas; integración incremental frontend-backend; pasarela de pago simulada; ejecutor de validación; ejecuciones RUN00 a RUN04; diagnóstico y corrección de INC-01 a INC-04; matriz, informe y paquete de evidencias | Commits de esta bitácora; carpetas docs/evidencias/RUN*; docs/Matriz_Trazabilidad_FitExpress.xlsx |", ""]
with open(os.path.join(RAIZ, "docs", "BITACORA.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L))
print(len(L))
