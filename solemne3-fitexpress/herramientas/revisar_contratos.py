import os
import re
import sys
import json

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACK = os.path.join(RAIZ, "backend")
sys.path.insert(0, BACK)

from api_gateway.main import RUTAS

js = open(os.path.join(RAIZ, "frontend", "script.js"), encoding="utf-8").read()
llamadas = set()
for metodo, ruta, concatenado in re.findall(r'api\("(GET|POST|PUT|PATCH|DELETE)",\s*[`"]([^`"]+)[`"]\s*(\+)?', js):
    ruta = re.sub(r"\$\{[^}]+\}", "{id}", ruta).split("?")[0]
    if concatenado:
        ruta += "{id}"
    llamadas.add((metodo, "/api/v1" + ruta))

publicadas = {(v, r) for v, r, *_ in RUTAS}
publicadas.add(("POST", "/api/v1/auth/logout"))
resultado = []
for metodo, ruta in sorted(llamadas, key=lambda x: x[1]):
    resultado.append({"metodo": metodo, "ruta": ruta, "publicada_en_gateway": (metodo, ruta) in publicadas})
sin_uso = sorted(f"{v} {r}" for v, r in publicadas if (v, r) not in llamadas)
salida = {"llamadas_del_frontend": resultado, "rutas_del_gateway_que_el_frontend_no_usa": sin_uso,
          "todas_las_llamadas_existen": all(x["publicada_en_gateway"] for x in resultado)}
print(json.dumps(salida, ensure_ascii=False, indent=2))
