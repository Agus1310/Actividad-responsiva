# Evaluación 3 - Fit Express (Caso 21): integración frontend-backend y validación

Versión final: **3.0.1** (archivo `VERSION`, commit 60c7437). Integrante: Agustín Llancao.

Frontend responsivo conectado al backend seguro de la Solemne 2 (API Gateway, Auth Service, Vault, GraphQL Gateway, inventory, orders, clients y payments), más el expediente de validación: plan de pruebas, ejecuciones, evidencias, incidencias, matriz y bitácora.

```
solemne3-fitexpress/
├── frontend/                 página (Menú, Detalle, Mi pedido, Cuenta, Mis pedidos, Mi cuenta, Panel del operador)
├── backend/
│   ├── api_gateway/          entrada única (8000)
│   ├── auth_service/         login y sesiones (8100)
│   ├── inventory/            menú y stock (9001)
│   ├── orders/               pedidos y ventas del día (9002)
│   ├── clients/              perfiles (9003)
│   ├── payments/             pagos (9004)
│   ├── graphql_gateway/      Mis pedidos con GraphQL (9005)
│   ├── proveedor_pagos/      pasarela de pago SIMULADA, doble de prueba (9100)
│   ├── comun/                Vault, llaves internas, logs con X-Request-Id, SQLite
│   ├── pruebas/              plan.py, ejecutar_validacion.py y suite pytest
│   ├── iniciar.py            levanta todo (--restaurar deja los datos en el estado inicial)
│   └── cargar_secretos.py    genera las llaves y las guarda en Vault
├── herramientas/             scripts del expediente (no son parte de la aplicación)
└── docs/
    ├── Informe_Evaluacion3_FitExpress.docx
    ├── Matriz_Trazabilidad_FitExpress.xlsx
    ├── BITACORA.md
    ├── PROTOCOLO_RESPONSIVO.md
    ├── diagramas/            .puml editables y .png (06 y 07 son de esta unidad)
    ├── evidencias/           INDICE.md + RUN00, RUN-RC1, RUN01, RUN02, RUN03, RUN04, DIAG-RC1, DIAG-INC04, CONTRATOS
    └── unidad2/              informe y evidencias de la Solemne 2
```

## 1. Iniciar el sistema (Windows / PowerShell)

1. Vault con Docker (modo desarrollo):

```
docker run --name vault-dev -p 8200:8200 -e VAULT_DEV_ROOT_TOKEN_ID=elige-un-token -d hashicorp/vault
```

Si ya existe: `docker start vault-dev`.

2. Backend:

```
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

En `.env` completar `VAULT_TOKEN` (el mismo de Docker), `ADMIN_PASSWORD` y las contraseñas de las cuentas demo `DEMO_CLIENTE_A_PASSWORD` y `DEMO_CLIENTE_B_PASSWORD` (mínimo 8 caracteres, inventadas). Nunca subir el `.env` al repositorio.

3. Secretos (repetir cada vez que se reinicia Vault, porque en modo dev parte vacío):

```
python cargar_secretos.py
```

4. Levantar todo desde datos limpios:

```
python iniciar.py --restaurar
```

Abrir **http://127.0.0.1:5500** (no abrir el index.html con doble clic). Cuentas: operador = `ADMIN_EMAIL`/`ADMIN_PASSWORD`; clientes demo A y B = los del `.env`. Detener con `Ctrl+C`.

Para pagar: en Mis pedidos o después de confirmar, apretar **Pagar**. Se abre la pasarela simulada (puerto 9100) con botones Pagar y Rechazar; al volver, el pedido se actualiza solo.

## 2. Restaurar los datos

`python iniciar.py --restaurar` borra las bases SQLite de cada servicio y las vuelve a crear con el menú de 6 productos, el operador y las cuentas demo. Es el estado inicial de todas las pruebas.

## 3. Repetir la validación

Requisitos extra (solo para las pruebas de interfaz):

```
pip install -r requirements-pruebas.txt
python -m playwright install chromium
```

Con Vault arriba y los secretos cargados, y **sin** tener `iniciar.py` corriendo (el ejecutor levanta y detiene todo solo):

```
python pruebas/ejecutar_validacion.py --run RUN05
```

Hace, en unos 2 minutos: restaurar datos → 18 pruebas en escritorio 1366x768 → fallos controlados (inventory detenido, payments detenido, inventory demorado 9 s) → recorrido completo en móvil emulado 390x844 → suite pytest. Deja todo en `docs/evidencias/RUN05/` (ficha, resultados, capturas, solicitudes y respuestas, logs, persistencia). Las contraseñas y tokens se ocultan antes de guardar. Usar un ID nuevo en cada ejecución para no pisar las anteriores.

Partes que requieren intervención manual: tener Docker/Vault iniciado y el `.env` completo. El protocolo manual responsivo está en `docs/PROTOCOLO_RESPONSIVO.md`.

Solo la suite API (con `iniciar.py` corriendo en otra terminal):

```
python -m pytest pruebas -v
```

La última prueba bloquea el login por un minuto (límite de intentos).

## 4. Herramientas del expediente

Desde la raíz del proyecto:

| Script | Qué hace |
|---|---|
| `herramientas/linea_base.py <carpeta backend> <salida.json>` | Controles LB01-LB06 de la línea base (versión 2.0) |
| `herramientas/revisar_contratos.py` | Compara las llamadas del frontend con las rutas del gateway |
| `herramientas/diagnostico_inc04.py` | Diagnóstico de INC-04 (ventas del día) |
| `herramientas/expediente.py` | Junta plan, ejecuciones, incidencias y conclusiones en `docs/expediente.json` |
| `herramientas/generar_matriz.py` | Crea la matriz de trazabilidad (.xlsx) |
| `herramientas/generar_indice.py` | Crea `docs/evidencias/INDICE.md` |
| `herramientas/generar_bitacora.py` | Crea `docs/BITACORA.md` |
| `herramientas/huella.py` | Calcula la huella de frontend/ y backend/ para comprobar que el código es el validado (3.0.1 = `676804103613`) |

## 5. Resultado de la versión final

| | RUN03 | RUN04 |
|---|---|---|
| Pruebas del plan (P01-P22) | 22 aprobadas | 22 aprobadas |
| Suite pytest | 48 aprobadas, 3 omitidas | 48 aprobadas, 3 omitidas |

Incidencias: INC-01 a INC-04, todas cerradas con nueva ejecución. Requisitos demostrados en el entorno evaluado: 9 de 10; R06 (pago) queda parcialmente demostrado porque se usa una pasarela simulada. El detalle está en el informe y en la matriz.

## Versión, commits y huella

Los commits citados en las fichas y en `docs/BITACORA.md` (por ejemplo 60c7437) son del historial de trabajo local. En GitHub los commits tienen otros identificadores porque los archivos se suben por la web. Para comprobar que el código es el mismo que se validó, usar `python herramientas/huella.py` (debe dar `676804103613`). En Windows, el ejecutor puede anotar otra huella en la ficha porque arma las rutas con `\`; `huella.py` no tiene ese problema.

## Entorno donde se generaron las evidencias

Las ejecuciones RUN-RC1 a RUN04 se hicieron en Linux con OpenBao 2.5.2 (versión de código abierto de Vault, misma API KV v2) en modo desarrollo, Chromium 153 (Playwright) y Python 3.13. En Windows se usa Vault de HashiCorp con Docker como indica el paso 1; el código es el mismo.

## Rutas principales

| Verbo | Ruta | Acceso |
|---|---|---|
| GET | /api/v1/products, /api/v1/products/{id} | público |
| POST | /api/v1/auth/registro, /api/v1/auth/login | público |
| POST | /api/v1/auth/logout | con sesión |
| GET, PUT | /api/v1/clients/me | con sesión |
| POST | /api/v1/orders (con Idempotency-Key) | cliente |
| GET | /api/v1/orders, /api/v1/orders/{id} | con sesión (solo los propios) |
| PATCH | /api/v1/orders/{id}/cancelar | con sesión (solo los propios) |
| POST | /api/v1/payments (devuelve url_pago) | cliente |
| GET | /api/v1/payments/{id} | con sesión (solo los propios) |
| POST | /api/v1/payments/webhook | proveedor (firma HMAC) |
| POST | /api/v1/graphql | con sesión |
| GET, POST, PUT, PATCH, DELETE | /api/v1/admin/products, /api/v1/products/..., /api/v1/orders/{id}/estado, /api/v1/clients, /api/v1/orders/reporte/diario | operador |

Todas las respuestas traen `X-Request-Id`, que también aparece en los logs de cada servicio y en los mensajes de error de la página como "código".
