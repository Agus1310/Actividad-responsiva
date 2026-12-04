# Índice de evidencias - Fit Express, Evaluación 3

Todas las rutas son relativas a `docs/evidencias/`. Los IDs de evidencia tienen la forma `E-<ejecución>-<prueba>-<ESC|MOV|API>-<n>`.
Contraseñas, tokens y encabezados Authorization fueron ocultados (`***` u `[omitido]`) por el ejecutor antes de guardar.

## Ejecuciones

| Ejecución | Versión | Commit | Huella código | Inicio | Resultado | Carpeta |
|---|---|---|---|---|---|---|
| RUN00 (línea base) | 2.0 (Solemne 2) | f333716 | - | ver fecha_inicio.txt | pytest 48 aprobadas, 3 omitidas; integración: 2 de 6 controles cumplidos | RUN00-LINEA-BASE/ |
| RUN-RC1 (historial) | 3.0.0-rc1 | 3fddd56 | 7a8b0a05c692 | 2026-11-27 21:36:38 -03 (UTC-0300) | 19 aprobadas, 3 fallidas | RUN-RC1/ |
| RUN01 (historial) | 3.0.0 | 36935c2 | 20c4bcdf8a9b | 2026-11-27 21:41:35 -03 (UTC-0300) | 22 aprobadas | RUN01/ |
| RUN02 (historial) | 3.0.0 | 36935c2 | 20c4bcdf8a9b | 2026-11-27 21:43:05 -03 (UTC-0300) | 22 aprobadas | RUN02/ |
| RUN03 (final) | 3.0.1 | 60c7437 | 676804103613 | 2026-11-27 22:01:39 -03 (UTC-0300) | 22 aprobadas | RUN03/ |
| RUN04 (final) | 3.0.1 | 60c7437 | 676804103613 | 2026-11-27 22:03:09 -03 (UTC-0300) | 22 aprobadas | RUN04/ |

La versión final es 3.0.1: su resultado sale de RUN03 y RUN04. RUN-RC1, RUN01 y RUN02 se conservan como historial (versiones anteriores) y no se suman.

Otras fuentes:

- `RUN00-LINEA-BASE/`: `pytest_salida.txt`, `pytest_junit.xml`, `verificacion_integracion.json` (controles LB01 a LB06), `version.txt`.
- `DIAG-RC1/`: diagnóstico de las incidencias de RUN-RC1 (`diagnostico.json` con hipótesis H1 a H5, `diagnostico_H3.png`, `diag_P18_repeticion.txt`).
- `DIAG-INC04/diagnostico.json`: diagnóstico de INC-04 (hipótesis H6a con los datos de RUN04 y H6b con una copia de orders.db con fechas controladas).
- `CONTRATOS/revision_contratos.json`: comparación de las llamadas del frontend con las rutas publicadas del gateway.
- Cada ejecución tiene `ficha_ejecucion.json` (contexto), `resultados.json` (todas las pruebas), `logs/` (logs completos del backend) y `pytest_junit.xml`.

## RUN03

| Evidencia | Prueba | Tipo | Ruta | Descripción |
|---|---|---|---|---|
| E-RUN03-P01-ESC-01 | P01 (Aprobada) | Respuesta API | `RUN03/P01_escritorio/api_products.json` | Consulta independiente a GET /api/v1/products (sin navegador) |
| E-RUN03-P01-ESC-02 | P01 (Aprobada) | Captura | `RUN03/P01_escritorio/menu.png` | Pantalla Menú cargada desde la API |
| E-RUN03-P01-ESC-03 | P01 (Aprobada) | Solicitudes y respuestas | `RUN03/P01_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P01-ESC-04 | P01 (Aprobada) | Logs | `RUN03/P01_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P03-ESC-01 | P03 (Aprobada) | Respuesta API | `RUN03/P03_escritorio/api_detalle.json` | GET /api/v1/products/bowl-pollo |
| E-RUN03-P03-ESC-02 | P03 (Aprobada) | Captura | `RUN03/P03_escritorio/detalle.png` | Pantalla Detalle de Bowl de Pollo |
| E-RUN03-P03-ESC-03 | P03 (Aprobada) | Solicitudes y respuestas | `RUN03/P03_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P03-ESC-04 | P03 (Aprobada) | Logs | `RUN03/P03_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P04-ESC-01 | P04 (Aprobada) | Captura | `RUN03/P04_escritorio/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN03-P04-ESC-02 | P04 (Aprobada) | Persistencia | `RUN03/P04_escritorio/clients_db.json` | Perfil creado en clients.db |
| E-RUN03-P04-ESC-03 | P04 (Aprobada) | Persistencia | `RUN03/P04_escritorio/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN03-P04-ESC-04 | P04 (Aprobada) | Captura | `RUN03/P04_escritorio/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN03-P04-ESC-05 | P04 (Aprobada) | Solicitudes y respuestas | `RUN03/P04_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P04-ESC-06 | P04 (Aprobada) | Logs | `RUN03/P04_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P05-ESC-01 | P05 (Aprobada) | Captura | `RUN03/P05_escritorio/clave_incorrecta.png` | Entrada con clave incorrecta |
| E-RUN03-P05-ESC-02 | P05 (Aprobada) | Inspección de página | `RUN03/P05_escritorio/datos_tras_salir.json` | Valores del formulario Mi cuenta en la página después de salir |
| E-RUN03-P05-ESC-03 | P05 (Aprobada) | Respuesta API | `RUN03/P05_escritorio/token_revocado.json` | Uso del token después de cerrar sesión |
| E-RUN03-P05-ESC-04 | P05 (Aprobada) | Captura | `RUN03/P05_escritorio/sesion_cae_al_entrar.png` | La sesión deja de ser válida mientras se entra |
| E-RUN03-P05-ESC-05 | P05 (Aprobada) | Captura | `RUN03/P05_escritorio/sesion_vencida.png` | Acción con sesión vencida: vuelve a pedir entrar |
| E-RUN03-P05-ESC-06 | P05 (Aprobada) | Solicitudes y respuestas | `RUN03/P05_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P05-ESC-07 | P05 (Aprobada) | Logs | `RUN03/P05_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P06-ESC-01 | P06 (Aprobada) | Captura | `RUN03/P06_escritorio/carrito.png` | Carrito: 2 Bowl de Pollo + 1 Batido Proteico |
| E-RUN03-P06-ESC-02 | P06 (Aprobada) | Captura | `RUN03/P06_escritorio/pedido_confirmado.png` | Pedido PED-fd2de049 confirmado |
| E-RUN03-P06-ESC-03 | P06 (Aprobada) | Persistencia | `RUN03/P06_escritorio/orders_db.json` | Pedido PED-fd2de049 en orders.db |
| E-RUN03-P06-ESC-04 | P06 (Aprobada) | Persistencia | `RUN03/P06_escritorio/inventory_db.json` | Stock antes y después en inventory.db y reserva del pedido |
| E-RUN03-P06-ESC-05 | P06 (Aprobada) | Captura | `RUN03/P06_escritorio/nueva_sesion.png` | Mis pedidos en una sesión nueva |
| E-RUN03-P06-ESC-06 | P06 (Aprobada) | Solicitudes y respuestas | `RUN03/P06_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P06-ESC-07 | P06 (Aprobada) | Logs | `RUN03/P06_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P07-ESC-01 | P07 (Aprobada) | Captura | `RUN03/P07_escritorio/sin_sesion.png` | Confirmar sin sesión |
| E-RUN03-P07-ESC-02 | P07 (Aprobada) | Captura | `RUN03/P07_escritorio/sin_stock.png` | Pedido con más unidades que el stock |
| E-RUN03-P07-ESC-03 | P07 (Aprobada) | Persistencia | `RUN03/P07_escritorio/persistencia.json` | Pedidos de B y stock de ensalada-fit después del rechazo |
| E-RUN03-P07-ESC-04 | P07 (Aprobada) | Solicitudes y respuestas | `RUN03/P07_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P07-ESC-05 | P07 (Aprobada) | Logs | `RUN03/P07_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P08-ESC-01 | P08 (Aprobada) | Captura | `RUN03/P08_escritorio/respuesta_perdida.png` | Confirmar con la respuesta perdida |
| E-RUN03-P08-ESC-02 | P08 (Aprobada) | Persistencia | `RUN03/P08_escritorio/orders_db.json` | Pedidos de B con esa Idempotency-Key |
| E-RUN03-P08-ESC-03 | P08 (Aprobada) | Captura | `RUN03/P08_escritorio/reintento_ok.png` | Reintento confirmado: PED-851c51a4 |
| E-RUN03-P08-ESC-04 | P08 (Aprobada) | Solicitudes y respuestas | `RUN03/P08_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P08-ESC-05 | P08 (Aprobada) | Logs | `RUN03/P08_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P10-ESC-01 | P10 (Aprobada) | Captura | `RUN03/P10_escritorio/pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN03-P10-ESC-02 | P10 (Aprobada) | Captura | `RUN03/P10_escritorio/pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN03-P10-ESC-03 | P10 (Aprobada) | Captura | `RUN03/P10_escritorio/pedido_pagado.png` | Pedido PED-fd2de049 pagado en Mis pedidos |
| E-RUN03-P10-ESC-04 | P10 (Aprobada) | Persistencia | `RUN03/P10_escritorio/payments_db.json` | Pagos del pedido en payments.db |
| E-RUN03-P10-ESC-05 | P10 (Aprobada) | Persistencia | `RUN03/P10_escritorio/orders_db.json` | Pedido e historial en orders.db |
| E-RUN03-P10-ESC-06 | P10 (Aprobada) | Persistencia | `RUN03/P10_escritorio/eventos_proveedor.json` | Aviso del proveedor registrado una vez |
| E-RUN03-P10-ESC-07 | P10 (Aprobada) | Solicitudes y respuestas | `RUN03/P10_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P10-ESC-08 | P10 (Aprobada) | Logs | `RUN03/P10_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P11-ESC-01 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/pago1_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN03-P11-ESC-02 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/pago1_resultado.png` | Resultado mostrado por la pasarela: Pago rechazado |
| E-RUN03-P11-ESC-03 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/pago_rechazado.png` | Tarjeta después del rechazo |
| E-RUN03-P11-ESC-04 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/pago2_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN03-P11-ESC-05 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/pago2_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN03-P11-ESC-06 | P11 (Aprobada) | Persistencia | `RUN03/P11_escritorio/payments_db.json` | Dos pagos: rechazado y aprobado |
| E-RUN03-P11-ESC-07 | P11 (Aprobada) | Captura | `RUN03/P11_escritorio/reintento_pagado.png` | Pedido pagado en el segundo intento |
| E-RUN03-P11-ESC-08 | P11 (Aprobada) | Solicitudes y respuestas | `RUN03/P11_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P11-ESC-09 | P11 (Aprobada) | Logs | `RUN03/P11_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P13-ESC-01 | P13 (Aprobada) | Respuesta API | `RUN03/P13_escritorio/comparacion.json` | GraphQL misPedidos y GET /orders del mismo usuario |
| E-RUN03-P13-ESC-02 | P13 (Aprobada) | Captura | `RUN03/P13_escritorio/mis_pedidos.png` | Mis pedidos de la cuenta A |
| E-RUN03-P13-ESC-03 | P13 (Aprobada) | Solicitudes y respuestas | `RUN03/P13_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P13-ESC-04 | P13 (Aprobada) | Logs | `RUN03/P13_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P14-ESC-01 | P14 (Aprobada) | Captura | `RUN03/P14_escritorio/mis_pedidos_B.png` | Mis pedidos de la cuenta B |
| E-RUN03-P14-ESC-02 | P14 (Aprobada) | Respuesta API | `RUN03/P14_escritorio/intentos_B.json` | Intentos de la cuenta B sobre el pedido de A |
| E-RUN03-P14-ESC-03 | P14 (Aprobada) | Persistencia | `RUN03/P14_escritorio/pedido_A_sin_cambios.json` | Estado del pedido de A después de los intentos de B |
| E-RUN03-P14-ESC-04 | P14 (Aprobada) | Solicitudes y respuestas | `RUN03/P14_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P14-ESC-05 | P14 (Aprobada) | Logs | `RUN03/P14_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P17-ESC-01 | P17 (Aprobada) | Captura | `RUN03/P17_escritorio/anulado.png` | Pedido PED-81e5a310 anulado |
| E-RUN03-P17-ESC-02 | P17 (Aprobada) | Persistencia | `RUN03/P17_escritorio/orders_db.json` | El pedido anulado sigue en orders.db |
| E-RUN03-P17-ESC-03 | P17 (Aprobada) | Persistencia | `RUN03/P17_escritorio/inventory_db.json` | Stock y reserva después de anular |
| E-RUN03-P17-ESC-04 | P17 (Aprobada) | Solicitudes y respuestas | `RUN03/P17_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P17-ESC-05 | P17 (Aprobada) | Logs | `RUN03/P17_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P18-ESC-01 | P18 (Aprobada) | Captura | `RUN03/P18_escritorio/perfil_invalido.png` | Teléfono inválido |
| E-RUN03-P18-ESC-02 | P18 (Aprobada) | Persistencia | `RUN03/P18_escritorio/clients_db.json` | Perfil de A en clients.db |
| E-RUN03-P18-ESC-03 | P18 (Aprobada) | Captura | `RUN03/P18_escritorio/perfil_guardado.png` | Mi cuenta en una sesión nueva |
| E-RUN03-P18-ESC-04 | P18 (Aprobada) | Solicitudes y respuestas | `RUN03/P18_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P18-ESC-05 | P18 (Aprobada) | Logs | `RUN03/P18_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P19-ESC-01 | P19 (Aprobada) | Captura | `RUN03/P19_escritorio/producto_creado.png` | Panel con Wrap de Atún creado |
| E-RUN03-P19-ESC-02 | P19 (Aprobada) | Captura | `RUN03/P19_escritorio/producto_editado.png` | Tarjeta con precio editado |
| E-RUN03-P19-ESC-03 | P19 (Aprobada) | Persistencia | `RUN03/P19_escritorio/inventory_db.json` | Producto retirado: sigue en la base con activo = 0 |
| E-RUN03-P19-ESC-04 | P19 (Aprobada) | Captura | `RUN03/P19_escritorio/estado_avanzado.png` | Pedido PED-fd2de049 marcado en preparación |
| E-RUN03-P19-ESC-05 | P19 (Aprobada) | Respuesta API | `RUN03/P19_escritorio/cliente_sin_permiso.json` | Cliente intenta administrar el menú |
| E-RUN03-P19-ESC-06 | P19 (Aprobada) | Solicitudes y respuestas | `RUN03/P19_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P19-ESC-07 | P19 (Aprobada) | Logs | `RUN03/P19_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P20-ESC-01 | P20 (Aprobada) | Persistencia | `RUN03/P20_escritorio/ventas.json` | Ventas del día en pantalla y cálculo independiente desde orders.db con la fecha de Chile |
| E-RUN03-P20-ESC-02 | P20 (Aprobada) | Captura | `RUN03/P20_escritorio/ventas.png` | Ventas del día en el panel |
| E-RUN03-P20-ESC-03 | P20 (Aprobada) | Solicitudes y respuestas | `RUN03/P20_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P20-ESC-04 | P20 (Aprobada) | Logs | `RUN03/P20_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P09-ESC-01 | P09 (Aprobada) | Captura | `RUN03/P09_escritorio/inventory_caido.png` | Confirmar con inventory detenido |
| E-RUN03-P09-ESC-02 | P09 (Aprobada) | Persistencia | `RUN03/P09_escritorio/persistencia.json` | Conteo de pedidos de A en orders.db |
| E-RUN03-P09-ESC-03 | P09 (Aprobada) | Captura | `RUN03/P09_escritorio/recuperado.png` | Pedido PED-f1dfe362 confirmado después de la recuperación |
| E-RUN03-P09-ESC-04 | P09 (Aprobada) | Solicitudes y respuestas | `RUN03/P09_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P09-ESC-05 | P09 (Aprobada) | Logs | `RUN03/P09_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P15-ESC-01 | P15 (Aprobada) | Captura | `RUN03/P15_escritorio/payments_caido.png` | Mis pedidos con payments detenido |
| E-RUN03-P15-ESC-02 | P15 (Aprobada) | Captura | `RUN03/P15_escritorio/pagar_sin_payments.png` | Intento de pago con payments detenido |
| E-RUN03-P15-ESC-03 | P15 (Aprobada) | Captura | `RUN03/P15_escritorio/payments_recuperado.png` | Mis pedidos con payments de vuelta |
| E-RUN03-P15-ESC-04 | P15 (Aprobada) | Solicitudes y respuestas | `RUN03/P15_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P15-ESC-05 | P15 (Aprobada) | Logs | `RUN03/P15_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P02-ESC-01 | P02 (Aprobada) | Captura | `RUN03/P02_escritorio/menu_demorado.png` | Menú con inventory demorado |
| E-RUN03-P02-ESC-02 | P02 (Aprobada) | Captura | `RUN03/P02_escritorio/menu_recuperado.png` | Menú después de reintentar |
| E-RUN03-P02-ESC-03 | P02 (Aprobada) | Solicitudes y respuestas | `RUN03/P02_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P02-ESC-04 | P02 (Aprobada) | Logs | `RUN03/P02_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P22-MOV-01 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_menu.png` | Menú en 390x844 |
| E-RUN03-P22-MOV-02 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_nav.png` | Menú hamburguesa abierto |
| E-RUN03-P22-MOV-03 | P22 (Aprobada) | Captura | `RUN03/P22_movil/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN03-P22-MOV-04 | P22 (Aprobada) | Persistencia | `RUN03/P22_movil/clients_db.json` | Perfil creado en clients.db |
| E-RUN03-P22-MOV-05 | P22 (Aprobada) | Persistencia | `RUN03/P22_movil/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN03-P22-MOV-06 | P22 (Aprobada) | Captura | `RUN03/P22_movil/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN03-P22-MOV-07 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_confirmado.png` | Pedido PED-8548b22e confirmado en móvil |
| E-RUN03-P22-MOV-08 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN03-P22-MOV-09 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN03-P22-MOV-10 | P22 (Aprobada) | Captura | `RUN03/P22_movil/movil_pagado.png` | Mis pedidos en móvil con el pedido pagado |
| E-RUN03-P22-MOV-11 | P22 (Aprobada) | Persistencia | `RUN03/P22_movil/orders_db.json` | Pedido hecho desde móvil en orders.db |
| E-RUN03-P22-MOV-12 | P22 (Aprobada) | Solicitudes y respuestas | `RUN03/P22_movil/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN03-P22-MOV-13 | P22 (Aprobada) | Logs | `RUN03/P22_movil/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN03-P12-API-01 | P12 (Aprobada) | Reporte automático | `RUN03/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN03-P16-API-01 | P16 (Aprobada) | Reporte automático | `RUN03/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN03-P21-API-01 | P21 (Aprobada) | Reporte automático | `RUN03/pytest_junit.xml` | Reporte JUnit de la suite pytest |

## RUN04

| Evidencia | Prueba | Tipo | Ruta | Descripción |
|---|---|---|---|---|
| E-RUN04-P01-ESC-01 | P01 (Aprobada) | Respuesta API | `RUN04/P01_escritorio/api_products.json` | Consulta independiente a GET /api/v1/products (sin navegador) |
| E-RUN04-P01-ESC-02 | P01 (Aprobada) | Captura | `RUN04/P01_escritorio/menu.png` | Pantalla Menú cargada desde la API |
| E-RUN04-P01-ESC-03 | P01 (Aprobada) | Solicitudes y respuestas | `RUN04/P01_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P01-ESC-04 | P01 (Aprobada) | Logs | `RUN04/P01_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P03-ESC-01 | P03 (Aprobada) | Respuesta API | `RUN04/P03_escritorio/api_detalle.json` | GET /api/v1/products/bowl-pollo |
| E-RUN04-P03-ESC-02 | P03 (Aprobada) | Captura | `RUN04/P03_escritorio/detalle.png` | Pantalla Detalle de Bowl de Pollo |
| E-RUN04-P03-ESC-03 | P03 (Aprobada) | Solicitudes y respuestas | `RUN04/P03_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P03-ESC-04 | P03 (Aprobada) | Logs | `RUN04/P03_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P04-ESC-01 | P04 (Aprobada) | Captura | `RUN04/P04_escritorio/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN04-P04-ESC-02 | P04 (Aprobada) | Persistencia | `RUN04/P04_escritorio/clients_db.json` | Perfil creado en clients.db |
| E-RUN04-P04-ESC-03 | P04 (Aprobada) | Persistencia | `RUN04/P04_escritorio/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN04-P04-ESC-04 | P04 (Aprobada) | Captura | `RUN04/P04_escritorio/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN04-P04-ESC-05 | P04 (Aprobada) | Solicitudes y respuestas | `RUN04/P04_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P04-ESC-06 | P04 (Aprobada) | Logs | `RUN04/P04_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P05-ESC-01 | P05 (Aprobada) | Captura | `RUN04/P05_escritorio/clave_incorrecta.png` | Entrada con clave incorrecta |
| E-RUN04-P05-ESC-02 | P05 (Aprobada) | Inspección de página | `RUN04/P05_escritorio/datos_tras_salir.json` | Valores del formulario Mi cuenta en la página después de salir |
| E-RUN04-P05-ESC-03 | P05 (Aprobada) | Respuesta API | `RUN04/P05_escritorio/token_revocado.json` | Uso del token después de cerrar sesión |
| E-RUN04-P05-ESC-04 | P05 (Aprobada) | Captura | `RUN04/P05_escritorio/sesion_cae_al_entrar.png` | La sesión deja de ser válida mientras se entra |
| E-RUN04-P05-ESC-05 | P05 (Aprobada) | Captura | `RUN04/P05_escritorio/sesion_vencida.png` | Acción con sesión vencida: vuelve a pedir entrar |
| E-RUN04-P05-ESC-06 | P05 (Aprobada) | Solicitudes y respuestas | `RUN04/P05_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P05-ESC-07 | P05 (Aprobada) | Logs | `RUN04/P05_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P06-ESC-01 | P06 (Aprobada) | Captura | `RUN04/P06_escritorio/carrito.png` | Carrito: 2 Bowl de Pollo + 1 Batido Proteico |
| E-RUN04-P06-ESC-02 | P06 (Aprobada) | Captura | `RUN04/P06_escritorio/pedido_confirmado.png` | Pedido PED-3a3b3f4f confirmado |
| E-RUN04-P06-ESC-03 | P06 (Aprobada) | Persistencia | `RUN04/P06_escritorio/orders_db.json` | Pedido PED-3a3b3f4f en orders.db |
| E-RUN04-P06-ESC-04 | P06 (Aprobada) | Persistencia | `RUN04/P06_escritorio/inventory_db.json` | Stock antes y después en inventory.db y reserva del pedido |
| E-RUN04-P06-ESC-05 | P06 (Aprobada) | Captura | `RUN04/P06_escritorio/nueva_sesion.png` | Mis pedidos en una sesión nueva |
| E-RUN04-P06-ESC-06 | P06 (Aprobada) | Solicitudes y respuestas | `RUN04/P06_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P06-ESC-07 | P06 (Aprobada) | Logs | `RUN04/P06_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P07-ESC-01 | P07 (Aprobada) | Captura | `RUN04/P07_escritorio/sin_sesion.png` | Confirmar sin sesión |
| E-RUN04-P07-ESC-02 | P07 (Aprobada) | Captura | `RUN04/P07_escritorio/sin_stock.png` | Pedido con más unidades que el stock |
| E-RUN04-P07-ESC-03 | P07 (Aprobada) | Persistencia | `RUN04/P07_escritorio/persistencia.json` | Pedidos de B y stock de ensalada-fit después del rechazo |
| E-RUN04-P07-ESC-04 | P07 (Aprobada) | Solicitudes y respuestas | `RUN04/P07_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P07-ESC-05 | P07 (Aprobada) | Logs | `RUN04/P07_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P08-ESC-01 | P08 (Aprobada) | Captura | `RUN04/P08_escritorio/respuesta_perdida.png` | Confirmar con la respuesta perdida |
| E-RUN04-P08-ESC-02 | P08 (Aprobada) | Persistencia | `RUN04/P08_escritorio/orders_db.json` | Pedidos de B con esa Idempotency-Key |
| E-RUN04-P08-ESC-03 | P08 (Aprobada) | Captura | `RUN04/P08_escritorio/reintento_ok.png` | Reintento confirmado: PED-0b976af5 |
| E-RUN04-P08-ESC-04 | P08 (Aprobada) | Solicitudes y respuestas | `RUN04/P08_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P08-ESC-05 | P08 (Aprobada) | Logs | `RUN04/P08_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P10-ESC-01 | P10 (Aprobada) | Captura | `RUN04/P10_escritorio/pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN04-P10-ESC-02 | P10 (Aprobada) | Captura | `RUN04/P10_escritorio/pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN04-P10-ESC-03 | P10 (Aprobada) | Captura | `RUN04/P10_escritorio/pedido_pagado.png` | Pedido PED-3a3b3f4f pagado en Mis pedidos |
| E-RUN04-P10-ESC-04 | P10 (Aprobada) | Persistencia | `RUN04/P10_escritorio/payments_db.json` | Pagos del pedido en payments.db |
| E-RUN04-P10-ESC-05 | P10 (Aprobada) | Persistencia | `RUN04/P10_escritorio/orders_db.json` | Pedido e historial en orders.db |
| E-RUN04-P10-ESC-06 | P10 (Aprobada) | Persistencia | `RUN04/P10_escritorio/eventos_proveedor.json` | Aviso del proveedor registrado una vez |
| E-RUN04-P10-ESC-07 | P10 (Aprobada) | Solicitudes y respuestas | `RUN04/P10_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P10-ESC-08 | P10 (Aprobada) | Logs | `RUN04/P10_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P11-ESC-01 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/pago1_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN04-P11-ESC-02 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/pago1_resultado.png` | Resultado mostrado por la pasarela: Pago rechazado |
| E-RUN04-P11-ESC-03 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/pago_rechazado.png` | Tarjeta después del rechazo |
| E-RUN04-P11-ESC-04 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/pago2_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN04-P11-ESC-05 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/pago2_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN04-P11-ESC-06 | P11 (Aprobada) | Persistencia | `RUN04/P11_escritorio/payments_db.json` | Dos pagos: rechazado y aprobado |
| E-RUN04-P11-ESC-07 | P11 (Aprobada) | Captura | `RUN04/P11_escritorio/reintento_pagado.png` | Pedido pagado en el segundo intento |
| E-RUN04-P11-ESC-08 | P11 (Aprobada) | Solicitudes y respuestas | `RUN04/P11_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P11-ESC-09 | P11 (Aprobada) | Logs | `RUN04/P11_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P13-ESC-01 | P13 (Aprobada) | Respuesta API | `RUN04/P13_escritorio/comparacion.json` | GraphQL misPedidos y GET /orders del mismo usuario |
| E-RUN04-P13-ESC-02 | P13 (Aprobada) | Captura | `RUN04/P13_escritorio/mis_pedidos.png` | Mis pedidos de la cuenta A |
| E-RUN04-P13-ESC-03 | P13 (Aprobada) | Solicitudes y respuestas | `RUN04/P13_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P13-ESC-04 | P13 (Aprobada) | Logs | `RUN04/P13_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P14-ESC-01 | P14 (Aprobada) | Captura | `RUN04/P14_escritorio/mis_pedidos_B.png` | Mis pedidos de la cuenta B |
| E-RUN04-P14-ESC-02 | P14 (Aprobada) | Respuesta API | `RUN04/P14_escritorio/intentos_B.json` | Intentos de la cuenta B sobre el pedido de A |
| E-RUN04-P14-ESC-03 | P14 (Aprobada) | Persistencia | `RUN04/P14_escritorio/pedido_A_sin_cambios.json` | Estado del pedido de A después de los intentos de B |
| E-RUN04-P14-ESC-04 | P14 (Aprobada) | Solicitudes y respuestas | `RUN04/P14_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P14-ESC-05 | P14 (Aprobada) | Logs | `RUN04/P14_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P17-ESC-01 | P17 (Aprobada) | Captura | `RUN04/P17_escritorio/anulado.png` | Pedido PED-acb40dc3 anulado |
| E-RUN04-P17-ESC-02 | P17 (Aprobada) | Persistencia | `RUN04/P17_escritorio/orders_db.json` | El pedido anulado sigue en orders.db |
| E-RUN04-P17-ESC-03 | P17 (Aprobada) | Persistencia | `RUN04/P17_escritorio/inventory_db.json` | Stock y reserva después de anular |
| E-RUN04-P17-ESC-04 | P17 (Aprobada) | Solicitudes y respuestas | `RUN04/P17_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P17-ESC-05 | P17 (Aprobada) | Logs | `RUN04/P17_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P18-ESC-01 | P18 (Aprobada) | Captura | `RUN04/P18_escritorio/perfil_invalido.png` | Teléfono inválido |
| E-RUN04-P18-ESC-02 | P18 (Aprobada) | Persistencia | `RUN04/P18_escritorio/clients_db.json` | Perfil de A en clients.db |
| E-RUN04-P18-ESC-03 | P18 (Aprobada) | Captura | `RUN04/P18_escritorio/perfil_guardado.png` | Mi cuenta en una sesión nueva |
| E-RUN04-P18-ESC-04 | P18 (Aprobada) | Solicitudes y respuestas | `RUN04/P18_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P18-ESC-05 | P18 (Aprobada) | Logs | `RUN04/P18_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P19-ESC-01 | P19 (Aprobada) | Captura | `RUN04/P19_escritorio/producto_creado.png` | Panel con Wrap de Atún creado |
| E-RUN04-P19-ESC-02 | P19 (Aprobada) | Captura | `RUN04/P19_escritorio/producto_editado.png` | Tarjeta con precio editado |
| E-RUN04-P19-ESC-03 | P19 (Aprobada) | Persistencia | `RUN04/P19_escritorio/inventory_db.json` | Producto retirado: sigue en la base con activo = 0 |
| E-RUN04-P19-ESC-04 | P19 (Aprobada) | Captura | `RUN04/P19_escritorio/estado_avanzado.png` | Pedido PED-3a3b3f4f marcado en preparación |
| E-RUN04-P19-ESC-05 | P19 (Aprobada) | Respuesta API | `RUN04/P19_escritorio/cliente_sin_permiso.json` | Cliente intenta administrar el menú |
| E-RUN04-P19-ESC-06 | P19 (Aprobada) | Solicitudes y respuestas | `RUN04/P19_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P19-ESC-07 | P19 (Aprobada) | Logs | `RUN04/P19_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P20-ESC-01 | P20 (Aprobada) | Persistencia | `RUN04/P20_escritorio/ventas.json` | Ventas del día en pantalla y cálculo independiente desde orders.db con la fecha de Chile |
| E-RUN04-P20-ESC-02 | P20 (Aprobada) | Captura | `RUN04/P20_escritorio/ventas.png` | Ventas del día en el panel |
| E-RUN04-P20-ESC-03 | P20 (Aprobada) | Solicitudes y respuestas | `RUN04/P20_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P20-ESC-04 | P20 (Aprobada) | Logs | `RUN04/P20_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P09-ESC-01 | P09 (Aprobada) | Captura | `RUN04/P09_escritorio/inventory_caido.png` | Confirmar con inventory detenido |
| E-RUN04-P09-ESC-02 | P09 (Aprobada) | Persistencia | `RUN04/P09_escritorio/persistencia.json` | Conteo de pedidos de A en orders.db |
| E-RUN04-P09-ESC-03 | P09 (Aprobada) | Captura | `RUN04/P09_escritorio/recuperado.png` | Pedido PED-0d2d9c45 confirmado después de la recuperación |
| E-RUN04-P09-ESC-04 | P09 (Aprobada) | Solicitudes y respuestas | `RUN04/P09_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P09-ESC-05 | P09 (Aprobada) | Logs | `RUN04/P09_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P15-ESC-01 | P15 (Aprobada) | Captura | `RUN04/P15_escritorio/payments_caido.png` | Mis pedidos con payments detenido |
| E-RUN04-P15-ESC-02 | P15 (Aprobada) | Captura | `RUN04/P15_escritorio/pagar_sin_payments.png` | Intento de pago con payments detenido |
| E-RUN04-P15-ESC-03 | P15 (Aprobada) | Captura | `RUN04/P15_escritorio/payments_recuperado.png` | Mis pedidos con payments de vuelta |
| E-RUN04-P15-ESC-04 | P15 (Aprobada) | Solicitudes y respuestas | `RUN04/P15_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P15-ESC-05 | P15 (Aprobada) | Logs | `RUN04/P15_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P02-ESC-01 | P02 (Aprobada) | Captura | `RUN04/P02_escritorio/menu_demorado.png` | Menú con inventory demorado |
| E-RUN04-P02-ESC-02 | P02 (Aprobada) | Captura | `RUN04/P02_escritorio/menu_recuperado.png` | Menú después de reintentar |
| E-RUN04-P02-ESC-03 | P02 (Aprobada) | Solicitudes y respuestas | `RUN04/P02_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P02-ESC-04 | P02 (Aprobada) | Logs | `RUN04/P02_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P22-MOV-01 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_menu.png` | Menú en 390x844 |
| E-RUN04-P22-MOV-02 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_nav.png` | Menú hamburguesa abierto |
| E-RUN04-P22-MOV-03 | P22 (Aprobada) | Captura | `RUN04/P22_movil/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN04-P22-MOV-04 | P22 (Aprobada) | Persistencia | `RUN04/P22_movil/clients_db.json` | Perfil creado en clients.db |
| E-RUN04-P22-MOV-05 | P22 (Aprobada) | Persistencia | `RUN04/P22_movil/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN04-P22-MOV-06 | P22 (Aprobada) | Captura | `RUN04/P22_movil/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN04-P22-MOV-07 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_confirmado.png` | Pedido PED-9bd9a6fe confirmado en móvil |
| E-RUN04-P22-MOV-08 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN04-P22-MOV-09 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN04-P22-MOV-10 | P22 (Aprobada) | Captura | `RUN04/P22_movil/movil_pagado.png` | Mis pedidos en móvil con el pedido pagado |
| E-RUN04-P22-MOV-11 | P22 (Aprobada) | Persistencia | `RUN04/P22_movil/orders_db.json` | Pedido hecho desde móvil en orders.db |
| E-RUN04-P22-MOV-12 | P22 (Aprobada) | Solicitudes y respuestas | `RUN04/P22_movil/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN04-P22-MOV-13 | P22 (Aprobada) | Logs | `RUN04/P22_movil/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN04-P12-API-01 | P12 (Aprobada) | Reporte automático | `RUN04/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN04-P16-API-01 | P16 (Aprobada) | Reporte automático | `RUN04/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN04-P21-API-01 | P21 (Aprobada) | Reporte automático | `RUN04/pytest_junit.xml` | Reporte JUnit de la suite pytest |

## RUN-RC1

| Evidencia | Prueba | Tipo | Ruta | Descripción |
|---|---|---|---|---|
| E-RUN-RC1-P01-ESC-01 | P01 (Aprobada) | Respuesta API | `RUN-RC1/P01_escritorio/api_products.json` | Consulta independiente a GET /api/v1/products (sin navegador) |
| E-RUN-RC1-P01-ESC-02 | P01 (Aprobada) | Captura | `RUN-RC1/P01_escritorio/menu.png` | Pantalla Menú cargada desde la API |
| E-RUN-RC1-P01-ESC-03 | P01 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P01_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P01-ESC-04 | P01 (Aprobada) | Logs | `RUN-RC1/P01_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P03-ESC-01 | P03 (Aprobada) | Respuesta API | `RUN-RC1/P03_escritorio/api_detalle.json` | GET /api/v1/products/bowl-pollo |
| E-RUN-RC1-P03-ESC-02 | P03 (Aprobada) | Captura | `RUN-RC1/P03_escritorio/detalle.png` | Pantalla Detalle de Bowl de Pollo |
| E-RUN-RC1-P03-ESC-03 | P03 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P03_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P03-ESC-04 | P03 (Aprobada) | Logs | `RUN-RC1/P03_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P04-ESC-01 | P04 (Fallida) | Captura | `RUN-RC1/P04_escritorio/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN-RC1-P04-ESC-02 | P04 (Fallida) | Persistencia | `RUN-RC1/P04_escritorio/clients_db.json` | Perfil creado en clients.db |
| E-RUN-RC1-P04-ESC-03 | P04 (Fallida) | Persistencia | `RUN-RC1/P04_escritorio/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN-RC1-P04-ESC-04 | P04 (Fallida) | Solicitudes y respuestas | `RUN-RC1/P04_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P04-ESC-05 | P04 (Fallida) | Logs | `RUN-RC1/P04_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P05-ESC-01 | P05 (Fallida) | Captura | `RUN-RC1/P05_escritorio/clave_incorrecta.png` | Entrada con clave incorrecta |
| E-RUN-RC1-P05-ESC-02 | P05 (Fallida) | Respuesta API | `RUN-RC1/P05_escritorio/token_revocado.json` | Uso del token después de cerrar sesión |
| E-RUN-RC1-P05-ESC-03 | P05 (Fallida) | Captura | `RUN-RC1/P05_escritorio/error.png` | Pantalla al momento del error |
| E-RUN-RC1-P05-ESC-04 | P05 (Fallida) | Solicitudes y respuestas | `RUN-RC1/P05_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P05-ESC-05 | P05 (Fallida) | Logs | `RUN-RC1/P05_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P06-ESC-01 | P06 (Aprobada) | Captura | `RUN-RC1/P06_escritorio/carrito.png` | Carrito: 2 Bowl de Pollo + 1 Batido Proteico |
| E-RUN-RC1-P06-ESC-02 | P06 (Aprobada) | Captura | `RUN-RC1/P06_escritorio/pedido_confirmado.png` | Pedido PED-1dd8573e confirmado |
| E-RUN-RC1-P06-ESC-03 | P06 (Aprobada) | Persistencia | `RUN-RC1/P06_escritorio/orders_db.json` | Pedido PED-1dd8573e en orders.db |
| E-RUN-RC1-P06-ESC-04 | P06 (Aprobada) | Persistencia | `RUN-RC1/P06_escritorio/inventory_db.json` | Stock antes y después en inventory.db y reserva del pedido |
| E-RUN-RC1-P06-ESC-05 | P06 (Aprobada) | Captura | `RUN-RC1/P06_escritorio/nueva_sesion.png` | Mis pedidos en una sesión nueva |
| E-RUN-RC1-P06-ESC-06 | P06 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P06_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P06-ESC-07 | P06 (Aprobada) | Logs | `RUN-RC1/P06_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P07-ESC-01 | P07 (Aprobada) | Captura | `RUN-RC1/P07_escritorio/sin_sesion.png` | Confirmar sin sesión |
| E-RUN-RC1-P07-ESC-02 | P07 (Aprobada) | Captura | `RUN-RC1/P07_escritorio/sin_stock.png` | Pedido con más unidades que el stock |
| E-RUN-RC1-P07-ESC-03 | P07 (Aprobada) | Persistencia | `RUN-RC1/P07_escritorio/persistencia.json` | Pedidos de B y stock de ensalada-fit después del rechazo |
| E-RUN-RC1-P07-ESC-04 | P07 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P07_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P07-ESC-05 | P07 (Aprobada) | Logs | `RUN-RC1/P07_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P08-ESC-01 | P08 (Aprobada) | Captura | `RUN-RC1/P08_escritorio/respuesta_perdida.png` | Confirmar con la respuesta perdida |
| E-RUN-RC1-P08-ESC-02 | P08 (Aprobada) | Persistencia | `RUN-RC1/P08_escritorio/orders_db.json` | Pedidos de B con esa Idempotency-Key |
| E-RUN-RC1-P08-ESC-03 | P08 (Aprobada) | Captura | `RUN-RC1/P08_escritorio/reintento_ok.png` | Reintento confirmado: PED-d52ab927 |
| E-RUN-RC1-P08-ESC-04 | P08 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P08_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P08-ESC-05 | P08 (Aprobada) | Logs | `RUN-RC1/P08_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P10-ESC-01 | P10 (Aprobada) | Captura | `RUN-RC1/P10_escritorio/pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN-RC1-P10-ESC-02 | P10 (Aprobada) | Captura | `RUN-RC1/P10_escritorio/pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN-RC1-P10-ESC-03 | P10 (Aprobada) | Captura | `RUN-RC1/P10_escritorio/pedido_pagado.png` | Pedido PED-1dd8573e pagado en Mis pedidos |
| E-RUN-RC1-P10-ESC-04 | P10 (Aprobada) | Persistencia | `RUN-RC1/P10_escritorio/payments_db.json` | Pagos del pedido en payments.db |
| E-RUN-RC1-P10-ESC-05 | P10 (Aprobada) | Persistencia | `RUN-RC1/P10_escritorio/orders_db.json` | Pedido e historial en orders.db |
| E-RUN-RC1-P10-ESC-06 | P10 (Aprobada) | Persistencia | `RUN-RC1/P10_escritorio/eventos_proveedor.json` | Aviso del proveedor registrado una vez |
| E-RUN-RC1-P10-ESC-07 | P10 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P10_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P10-ESC-08 | P10 (Aprobada) | Logs | `RUN-RC1/P10_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P11-ESC-01 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/pago1_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN-RC1-P11-ESC-02 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/pago1_resultado.png` | Resultado mostrado por la pasarela: Pago rechazado |
| E-RUN-RC1-P11-ESC-03 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/pago_rechazado.png` | Tarjeta después del rechazo |
| E-RUN-RC1-P11-ESC-04 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/pago2_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN-RC1-P11-ESC-05 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/pago2_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN-RC1-P11-ESC-06 | P11 (Aprobada) | Persistencia | `RUN-RC1/P11_escritorio/payments_db.json` | Dos pagos: rechazado y aprobado |
| E-RUN-RC1-P11-ESC-07 | P11 (Aprobada) | Captura | `RUN-RC1/P11_escritorio/reintento_pagado.png` | Pedido pagado en el segundo intento |
| E-RUN-RC1-P11-ESC-08 | P11 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P11_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P11-ESC-09 | P11 (Aprobada) | Logs | `RUN-RC1/P11_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P13-ESC-01 | P13 (Aprobada) | Respuesta API | `RUN-RC1/P13_escritorio/comparacion.json` | GraphQL misPedidos y GET /orders del mismo usuario |
| E-RUN-RC1-P13-ESC-02 | P13 (Aprobada) | Captura | `RUN-RC1/P13_escritorio/mis_pedidos.png` | Mis pedidos de la cuenta A |
| E-RUN-RC1-P13-ESC-03 | P13 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P13_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P13-ESC-04 | P13 (Aprobada) | Logs | `RUN-RC1/P13_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P14-ESC-01 | P14 (Aprobada) | Captura | `RUN-RC1/P14_escritorio/mis_pedidos_B.png` | Mis pedidos de la cuenta B |
| E-RUN-RC1-P14-ESC-02 | P14 (Aprobada) | Respuesta API | `RUN-RC1/P14_escritorio/intentos_B.json` | Intentos de la cuenta B sobre el pedido de A |
| E-RUN-RC1-P14-ESC-03 | P14 (Aprobada) | Persistencia | `RUN-RC1/P14_escritorio/pedido_A_sin_cambios.json` | Estado del pedido de A después de los intentos de B |
| E-RUN-RC1-P14-ESC-04 | P14 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P14_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P14-ESC-05 | P14 (Aprobada) | Logs | `RUN-RC1/P14_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P17-ESC-01 | P17 (Aprobada) | Captura | `RUN-RC1/P17_escritorio/anulado.png` | Pedido PED-055ae7ba anulado |
| E-RUN-RC1-P17-ESC-02 | P17 (Aprobada) | Persistencia | `RUN-RC1/P17_escritorio/orders_db.json` | El pedido anulado sigue en orders.db |
| E-RUN-RC1-P17-ESC-03 | P17 (Aprobada) | Persistencia | `RUN-RC1/P17_escritorio/inventory_db.json` | Stock y reserva después de anular |
| E-RUN-RC1-P17-ESC-04 | P17 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P17_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P17-ESC-05 | P17 (Aprobada) | Logs | `RUN-RC1/P17_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P18-ESC-01 | P18 (Fallida) | Solicitudes y respuestas | `RUN-RC1/P18_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P18-ESC-02 | P18 (Fallida) | Logs | `RUN-RC1/P18_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P19-ESC-01 | P19 (Aprobada) | Captura | `RUN-RC1/P19_escritorio/producto_creado.png` | Panel con Wrap de Atún creado |
| E-RUN-RC1-P19-ESC-02 | P19 (Aprobada) | Captura | `RUN-RC1/P19_escritorio/producto_editado.png` | Tarjeta con precio editado |
| E-RUN-RC1-P19-ESC-03 | P19 (Aprobada) | Persistencia | `RUN-RC1/P19_escritorio/inventory_db.json` | Producto retirado: sigue en la base con activo = 0 |
| E-RUN-RC1-P19-ESC-04 | P19 (Aprobada) | Captura | `RUN-RC1/P19_escritorio/estado_avanzado.png` | Pedido PED-1dd8573e marcado en preparación |
| E-RUN-RC1-P19-ESC-05 | P19 (Aprobada) | Respuesta API | `RUN-RC1/P19_escritorio/cliente_sin_permiso.json` | Cliente intenta administrar el menú |
| E-RUN-RC1-P19-ESC-06 | P19 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P19_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P19-ESC-07 | P19 (Aprobada) | Logs | `RUN-RC1/P19_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P20-ESC-01 | P20 (Aprobada) | Persistencia | `RUN-RC1/P20_escritorio/ventas.json` | Ventas del día en pantalla y consulta directa a orders.db |
| E-RUN-RC1-P20-ESC-02 | P20 (Aprobada) | Captura | `RUN-RC1/P20_escritorio/ventas.png` | Ventas del día en el panel |
| E-RUN-RC1-P20-ESC-03 | P20 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P20_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P20-ESC-04 | P20 (Aprobada) | Logs | `RUN-RC1/P20_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P09-ESC-01 | P09 (Aprobada) | Captura | `RUN-RC1/P09_escritorio/inventory_caido.png` | Confirmar con inventory detenido |
| E-RUN-RC1-P09-ESC-02 | P09 (Aprobada) | Persistencia | `RUN-RC1/P09_escritorio/persistencia.json` | Conteo de pedidos de A en orders.db |
| E-RUN-RC1-P09-ESC-03 | P09 (Aprobada) | Captura | `RUN-RC1/P09_escritorio/recuperado.png` | Pedido PED-f5dd6aae confirmado después de la recuperación |
| E-RUN-RC1-P09-ESC-04 | P09 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P09_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P09-ESC-05 | P09 (Aprobada) | Logs | `RUN-RC1/P09_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P15-ESC-01 | P15 (Aprobada) | Captura | `RUN-RC1/P15_escritorio/payments_caido.png` | Mis pedidos con payments detenido |
| E-RUN-RC1-P15-ESC-02 | P15 (Aprobada) | Captura | `RUN-RC1/P15_escritorio/pagar_sin_payments.png` | Intento de pago con payments detenido |
| E-RUN-RC1-P15-ESC-03 | P15 (Aprobada) | Captura | `RUN-RC1/P15_escritorio/payments_recuperado.png` | Mis pedidos con payments de vuelta |
| E-RUN-RC1-P15-ESC-04 | P15 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P15_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P15-ESC-05 | P15 (Aprobada) | Logs | `RUN-RC1/P15_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P02-ESC-01 | P02 (Aprobada) | Captura | `RUN-RC1/P02_escritorio/menu_demorado.png` | Menú con inventory demorado |
| E-RUN-RC1-P02-ESC-02 | P02 (Aprobada) | Captura | `RUN-RC1/P02_escritorio/menu_recuperado.png` | Menú después de reintentar |
| E-RUN-RC1-P02-ESC-03 | P02 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P02_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P02-ESC-04 | P02 (Aprobada) | Logs | `RUN-RC1/P02_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P22-MOV-01 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_menu.png` | Menú en 390x844 |
| E-RUN-RC1-P22-MOV-02 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_nav.png` | Menú hamburguesa abierto |
| E-RUN-RC1-P22-MOV-03 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN-RC1-P22-MOV-04 | P22 (Aprobada) | Persistencia | `RUN-RC1/P22_movil/clients_db.json` | Perfil creado en clients.db |
| E-RUN-RC1-P22-MOV-05 | P22 (Aprobada) | Persistencia | `RUN-RC1/P22_movil/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN-RC1-P22-MOV-06 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN-RC1-P22-MOV-07 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_confirmado.png` | Pedido PED-21843be6 confirmado en móvil |
| E-RUN-RC1-P22-MOV-08 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN-RC1-P22-MOV-09 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN-RC1-P22-MOV-10 | P22 (Aprobada) | Captura | `RUN-RC1/P22_movil/movil_pagado.png` | Mis pedidos en móvil con el pedido pagado |
| E-RUN-RC1-P22-MOV-11 | P22 (Aprobada) | Persistencia | `RUN-RC1/P22_movil/orders_db.json` | Pedido hecho desde móvil en orders.db |
| E-RUN-RC1-P22-MOV-12 | P22 (Aprobada) | Solicitudes y respuestas | `RUN-RC1/P22_movil/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN-RC1-P22-MOV-13 | P22 (Aprobada) | Logs | `RUN-RC1/P22_movil/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN-RC1-P12-API-01 | P12 (Aprobada) | Reporte automático | `RUN-RC1/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN-RC1-P16-API-01 | P16 (Aprobada) | Reporte automático | `RUN-RC1/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN-RC1-P21-API-01 | P21 (Aprobada) | Reporte automático | `RUN-RC1/pytest_junit.xml` | Reporte JUnit de la suite pytest |

## RUN01

| Evidencia | Prueba | Tipo | Ruta | Descripción |
|---|---|---|---|---|
| E-RUN01-P01-ESC-01 | P01 (Aprobada) | Respuesta API | `RUN01/P01_escritorio/api_products.json` | Consulta independiente a GET /api/v1/products (sin navegador) |
| E-RUN01-P01-ESC-02 | P01 (Aprobada) | Captura | `RUN01/P01_escritorio/menu.png` | Pantalla Menú cargada desde la API |
| E-RUN01-P01-ESC-03 | P01 (Aprobada) | Solicitudes y respuestas | `RUN01/P01_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P01-ESC-04 | P01 (Aprobada) | Logs | `RUN01/P01_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P03-ESC-01 | P03 (Aprobada) | Respuesta API | `RUN01/P03_escritorio/api_detalle.json` | GET /api/v1/products/bowl-pollo |
| E-RUN01-P03-ESC-02 | P03 (Aprobada) | Captura | `RUN01/P03_escritorio/detalle.png` | Pantalla Detalle de Bowl de Pollo |
| E-RUN01-P03-ESC-03 | P03 (Aprobada) | Solicitudes y respuestas | `RUN01/P03_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P03-ESC-04 | P03 (Aprobada) | Logs | `RUN01/P03_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P04-ESC-01 | P04 (Aprobada) | Captura | `RUN01/P04_escritorio/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN01-P04-ESC-02 | P04 (Aprobada) | Persistencia | `RUN01/P04_escritorio/clients_db.json` | Perfil creado en clients.db |
| E-RUN01-P04-ESC-03 | P04 (Aprobada) | Persistencia | `RUN01/P04_escritorio/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN01-P04-ESC-04 | P04 (Aprobada) | Captura | `RUN01/P04_escritorio/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN01-P04-ESC-05 | P04 (Aprobada) | Solicitudes y respuestas | `RUN01/P04_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P04-ESC-06 | P04 (Aprobada) | Logs | `RUN01/P04_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P05-ESC-01 | P05 (Aprobada) | Captura | `RUN01/P05_escritorio/clave_incorrecta.png` | Entrada con clave incorrecta |
| E-RUN01-P05-ESC-02 | P05 (Aprobada) | Inspección de página | `RUN01/P05_escritorio/datos_tras_salir.json` | Valores del formulario Mi cuenta en la página después de salir |
| E-RUN01-P05-ESC-03 | P05 (Aprobada) | Respuesta API | `RUN01/P05_escritorio/token_revocado.json` | Uso del token después de cerrar sesión |
| E-RUN01-P05-ESC-04 | P05 (Aprobada) | Captura | `RUN01/P05_escritorio/sesion_cae_al_entrar.png` | La sesión deja de ser válida mientras se entra |
| E-RUN01-P05-ESC-05 | P05 (Aprobada) | Captura | `RUN01/P05_escritorio/sesion_vencida.png` | Acción con sesión vencida: vuelve a pedir entrar |
| E-RUN01-P05-ESC-06 | P05 (Aprobada) | Solicitudes y respuestas | `RUN01/P05_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P05-ESC-07 | P05 (Aprobada) | Logs | `RUN01/P05_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P06-ESC-01 | P06 (Aprobada) | Captura | `RUN01/P06_escritorio/carrito.png` | Carrito: 2 Bowl de Pollo + 1 Batido Proteico |
| E-RUN01-P06-ESC-02 | P06 (Aprobada) | Captura | `RUN01/P06_escritorio/pedido_confirmado.png` | Pedido PED-722f6668 confirmado |
| E-RUN01-P06-ESC-03 | P06 (Aprobada) | Persistencia | `RUN01/P06_escritorio/orders_db.json` | Pedido PED-722f6668 en orders.db |
| E-RUN01-P06-ESC-04 | P06 (Aprobada) | Persistencia | `RUN01/P06_escritorio/inventory_db.json` | Stock antes y después en inventory.db y reserva del pedido |
| E-RUN01-P06-ESC-05 | P06 (Aprobada) | Captura | `RUN01/P06_escritorio/nueva_sesion.png` | Mis pedidos en una sesión nueva |
| E-RUN01-P06-ESC-06 | P06 (Aprobada) | Solicitudes y respuestas | `RUN01/P06_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P06-ESC-07 | P06 (Aprobada) | Logs | `RUN01/P06_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P07-ESC-01 | P07 (Aprobada) | Captura | `RUN01/P07_escritorio/sin_sesion.png` | Confirmar sin sesión |
| E-RUN01-P07-ESC-02 | P07 (Aprobada) | Captura | `RUN01/P07_escritorio/sin_stock.png` | Pedido con más unidades que el stock |
| E-RUN01-P07-ESC-03 | P07 (Aprobada) | Persistencia | `RUN01/P07_escritorio/persistencia.json` | Pedidos de B y stock de ensalada-fit después del rechazo |
| E-RUN01-P07-ESC-04 | P07 (Aprobada) | Solicitudes y respuestas | `RUN01/P07_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P07-ESC-05 | P07 (Aprobada) | Logs | `RUN01/P07_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P08-ESC-01 | P08 (Aprobada) | Captura | `RUN01/P08_escritorio/respuesta_perdida.png` | Confirmar con la respuesta perdida |
| E-RUN01-P08-ESC-02 | P08 (Aprobada) | Persistencia | `RUN01/P08_escritorio/orders_db.json` | Pedidos de B con esa Idempotency-Key |
| E-RUN01-P08-ESC-03 | P08 (Aprobada) | Captura | `RUN01/P08_escritorio/reintento_ok.png` | Reintento confirmado: PED-4516ed0d |
| E-RUN01-P08-ESC-04 | P08 (Aprobada) | Solicitudes y respuestas | `RUN01/P08_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P08-ESC-05 | P08 (Aprobada) | Logs | `RUN01/P08_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P10-ESC-01 | P10 (Aprobada) | Captura | `RUN01/P10_escritorio/pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN01-P10-ESC-02 | P10 (Aprobada) | Captura | `RUN01/P10_escritorio/pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN01-P10-ESC-03 | P10 (Aprobada) | Captura | `RUN01/P10_escritorio/pedido_pagado.png` | Pedido PED-722f6668 pagado en Mis pedidos |
| E-RUN01-P10-ESC-04 | P10 (Aprobada) | Persistencia | `RUN01/P10_escritorio/payments_db.json` | Pagos del pedido en payments.db |
| E-RUN01-P10-ESC-05 | P10 (Aprobada) | Persistencia | `RUN01/P10_escritorio/orders_db.json` | Pedido e historial en orders.db |
| E-RUN01-P10-ESC-06 | P10 (Aprobada) | Persistencia | `RUN01/P10_escritorio/eventos_proveedor.json` | Aviso del proveedor registrado una vez |
| E-RUN01-P10-ESC-07 | P10 (Aprobada) | Solicitudes y respuestas | `RUN01/P10_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P10-ESC-08 | P10 (Aprobada) | Logs | `RUN01/P10_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P11-ESC-01 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/pago1_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN01-P11-ESC-02 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/pago1_resultado.png` | Resultado mostrado por la pasarela: Pago rechazado |
| E-RUN01-P11-ESC-03 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/pago_rechazado.png` | Tarjeta después del rechazo |
| E-RUN01-P11-ESC-04 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/pago2_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN01-P11-ESC-05 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/pago2_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN01-P11-ESC-06 | P11 (Aprobada) | Persistencia | `RUN01/P11_escritorio/payments_db.json` | Dos pagos: rechazado y aprobado |
| E-RUN01-P11-ESC-07 | P11 (Aprobada) | Captura | `RUN01/P11_escritorio/reintento_pagado.png` | Pedido pagado en el segundo intento |
| E-RUN01-P11-ESC-08 | P11 (Aprobada) | Solicitudes y respuestas | `RUN01/P11_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P11-ESC-09 | P11 (Aprobada) | Logs | `RUN01/P11_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P13-ESC-01 | P13 (Aprobada) | Respuesta API | `RUN01/P13_escritorio/comparacion.json` | GraphQL misPedidos y GET /orders del mismo usuario |
| E-RUN01-P13-ESC-02 | P13 (Aprobada) | Captura | `RUN01/P13_escritorio/mis_pedidos.png` | Mis pedidos de la cuenta A |
| E-RUN01-P13-ESC-03 | P13 (Aprobada) | Solicitudes y respuestas | `RUN01/P13_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P13-ESC-04 | P13 (Aprobada) | Logs | `RUN01/P13_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P14-ESC-01 | P14 (Aprobada) | Captura | `RUN01/P14_escritorio/mis_pedidos_B.png` | Mis pedidos de la cuenta B |
| E-RUN01-P14-ESC-02 | P14 (Aprobada) | Respuesta API | `RUN01/P14_escritorio/intentos_B.json` | Intentos de la cuenta B sobre el pedido de A |
| E-RUN01-P14-ESC-03 | P14 (Aprobada) | Persistencia | `RUN01/P14_escritorio/pedido_A_sin_cambios.json` | Estado del pedido de A después de los intentos de B |
| E-RUN01-P14-ESC-04 | P14 (Aprobada) | Solicitudes y respuestas | `RUN01/P14_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P14-ESC-05 | P14 (Aprobada) | Logs | `RUN01/P14_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P17-ESC-01 | P17 (Aprobada) | Captura | `RUN01/P17_escritorio/anulado.png` | Pedido PED-a6ebbc08 anulado |
| E-RUN01-P17-ESC-02 | P17 (Aprobada) | Persistencia | `RUN01/P17_escritorio/orders_db.json` | El pedido anulado sigue en orders.db |
| E-RUN01-P17-ESC-03 | P17 (Aprobada) | Persistencia | `RUN01/P17_escritorio/inventory_db.json` | Stock y reserva después de anular |
| E-RUN01-P17-ESC-04 | P17 (Aprobada) | Solicitudes y respuestas | `RUN01/P17_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P17-ESC-05 | P17 (Aprobada) | Logs | `RUN01/P17_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P18-ESC-01 | P18 (Aprobada) | Captura | `RUN01/P18_escritorio/perfil_invalido.png` | Teléfono inválido |
| E-RUN01-P18-ESC-02 | P18 (Aprobada) | Persistencia | `RUN01/P18_escritorio/clients_db.json` | Perfil de A en clients.db |
| E-RUN01-P18-ESC-03 | P18 (Aprobada) | Captura | `RUN01/P18_escritorio/perfil_guardado.png` | Mi cuenta en una sesión nueva |
| E-RUN01-P18-ESC-04 | P18 (Aprobada) | Solicitudes y respuestas | `RUN01/P18_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P18-ESC-05 | P18 (Aprobada) | Logs | `RUN01/P18_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P19-ESC-01 | P19 (Aprobada) | Captura | `RUN01/P19_escritorio/producto_creado.png` | Panel con Wrap de Atún creado |
| E-RUN01-P19-ESC-02 | P19 (Aprobada) | Captura | `RUN01/P19_escritorio/producto_editado.png` | Tarjeta con precio editado |
| E-RUN01-P19-ESC-03 | P19 (Aprobada) | Persistencia | `RUN01/P19_escritorio/inventory_db.json` | Producto retirado: sigue en la base con activo = 0 |
| E-RUN01-P19-ESC-04 | P19 (Aprobada) | Captura | `RUN01/P19_escritorio/estado_avanzado.png` | Pedido PED-722f6668 marcado en preparación |
| E-RUN01-P19-ESC-05 | P19 (Aprobada) | Respuesta API | `RUN01/P19_escritorio/cliente_sin_permiso.json` | Cliente intenta administrar el menú |
| E-RUN01-P19-ESC-06 | P19 (Aprobada) | Solicitudes y respuestas | `RUN01/P19_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P19-ESC-07 | P19 (Aprobada) | Logs | `RUN01/P19_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P20-ESC-01 | P20 (Aprobada) | Persistencia | `RUN01/P20_escritorio/ventas.json` | Ventas del día en pantalla y consulta directa a orders.db |
| E-RUN01-P20-ESC-02 | P20 (Aprobada) | Captura | `RUN01/P20_escritorio/ventas.png` | Ventas del día en el panel |
| E-RUN01-P20-ESC-03 | P20 (Aprobada) | Solicitudes y respuestas | `RUN01/P20_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P20-ESC-04 | P20 (Aprobada) | Logs | `RUN01/P20_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P09-ESC-01 | P09 (Aprobada) | Captura | `RUN01/P09_escritorio/inventory_caido.png` | Confirmar con inventory detenido |
| E-RUN01-P09-ESC-02 | P09 (Aprobada) | Persistencia | `RUN01/P09_escritorio/persistencia.json` | Conteo de pedidos de A en orders.db |
| E-RUN01-P09-ESC-03 | P09 (Aprobada) | Captura | `RUN01/P09_escritorio/recuperado.png` | Pedido PED-e658b9df confirmado después de la recuperación |
| E-RUN01-P09-ESC-04 | P09 (Aprobada) | Solicitudes y respuestas | `RUN01/P09_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P09-ESC-05 | P09 (Aprobada) | Logs | `RUN01/P09_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P15-ESC-01 | P15 (Aprobada) | Captura | `RUN01/P15_escritorio/payments_caido.png` | Mis pedidos con payments detenido |
| E-RUN01-P15-ESC-02 | P15 (Aprobada) | Captura | `RUN01/P15_escritorio/pagar_sin_payments.png` | Intento de pago con payments detenido |
| E-RUN01-P15-ESC-03 | P15 (Aprobada) | Captura | `RUN01/P15_escritorio/payments_recuperado.png` | Mis pedidos con payments de vuelta |
| E-RUN01-P15-ESC-04 | P15 (Aprobada) | Solicitudes y respuestas | `RUN01/P15_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P15-ESC-05 | P15 (Aprobada) | Logs | `RUN01/P15_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P02-ESC-01 | P02 (Aprobada) | Captura | `RUN01/P02_escritorio/menu_demorado.png` | Menú con inventory demorado |
| E-RUN01-P02-ESC-02 | P02 (Aprobada) | Captura | `RUN01/P02_escritorio/menu_recuperado.png` | Menú después de reintentar |
| E-RUN01-P02-ESC-03 | P02 (Aprobada) | Solicitudes y respuestas | `RUN01/P02_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P02-ESC-04 | P02 (Aprobada) | Logs | `RUN01/P02_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P22-MOV-01 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_menu.png` | Menú en 390x844 |
| E-RUN01-P22-MOV-02 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_nav.png` | Menú hamburguesa abierto |
| E-RUN01-P22-MOV-03 | P22 (Aprobada) | Captura | `RUN01/P22_movil/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN01-P22-MOV-04 | P22 (Aprobada) | Persistencia | `RUN01/P22_movil/clients_db.json` | Perfil creado en clients.db |
| E-RUN01-P22-MOV-05 | P22 (Aprobada) | Persistencia | `RUN01/P22_movil/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN01-P22-MOV-06 | P22 (Aprobada) | Captura | `RUN01/P22_movil/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN01-P22-MOV-07 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_confirmado.png` | Pedido PED-20e06cb3 confirmado en móvil |
| E-RUN01-P22-MOV-08 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN01-P22-MOV-09 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN01-P22-MOV-10 | P22 (Aprobada) | Captura | `RUN01/P22_movil/movil_pagado.png` | Mis pedidos en móvil con el pedido pagado |
| E-RUN01-P22-MOV-11 | P22 (Aprobada) | Persistencia | `RUN01/P22_movil/orders_db.json` | Pedido hecho desde móvil en orders.db |
| E-RUN01-P22-MOV-12 | P22 (Aprobada) | Solicitudes y respuestas | `RUN01/P22_movil/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN01-P22-MOV-13 | P22 (Aprobada) | Logs | `RUN01/P22_movil/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN01-P12-API-01 | P12 (Aprobada) | Reporte automático | `RUN01/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN01-P16-API-01 | P16 (Aprobada) | Reporte automático | `RUN01/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN01-P21-API-01 | P21 (Aprobada) | Reporte automático | `RUN01/pytest_junit.xml` | Reporte JUnit de la suite pytest |

## RUN02

| Evidencia | Prueba | Tipo | Ruta | Descripción |
|---|---|---|---|---|
| E-RUN02-P01-ESC-01 | P01 (Aprobada) | Respuesta API | `RUN02/P01_escritorio/api_products.json` | Consulta independiente a GET /api/v1/products (sin navegador) |
| E-RUN02-P01-ESC-02 | P01 (Aprobada) | Captura | `RUN02/P01_escritorio/menu.png` | Pantalla Menú cargada desde la API |
| E-RUN02-P01-ESC-03 | P01 (Aprobada) | Solicitudes y respuestas | `RUN02/P01_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P01-ESC-04 | P01 (Aprobada) | Logs | `RUN02/P01_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P03-ESC-01 | P03 (Aprobada) | Respuesta API | `RUN02/P03_escritorio/api_detalle.json` | GET /api/v1/products/bowl-pollo |
| E-RUN02-P03-ESC-02 | P03 (Aprobada) | Captura | `RUN02/P03_escritorio/detalle.png` | Pantalla Detalle de Bowl de Pollo |
| E-RUN02-P03-ESC-03 | P03 (Aprobada) | Solicitudes y respuestas | `RUN02/P03_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P03-ESC-04 | P03 (Aprobada) | Logs | `RUN02/P03_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P04-ESC-01 | P04 (Aprobada) | Captura | `RUN02/P04_escritorio/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN02-P04-ESC-02 | P04 (Aprobada) | Persistencia | `RUN02/P04_escritorio/clients_db.json` | Perfil creado en clients.db |
| E-RUN02-P04-ESC-03 | P04 (Aprobada) | Persistencia | `RUN02/P04_escritorio/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN02-P04-ESC-04 | P04 (Aprobada) | Captura | `RUN02/P04_escritorio/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN02-P04-ESC-05 | P04 (Aprobada) | Solicitudes y respuestas | `RUN02/P04_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P04-ESC-06 | P04 (Aprobada) | Logs | `RUN02/P04_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P05-ESC-01 | P05 (Aprobada) | Captura | `RUN02/P05_escritorio/clave_incorrecta.png` | Entrada con clave incorrecta |
| E-RUN02-P05-ESC-02 | P05 (Aprobada) | Inspección de página | `RUN02/P05_escritorio/datos_tras_salir.json` | Valores del formulario Mi cuenta en la página después de salir |
| E-RUN02-P05-ESC-03 | P05 (Aprobada) | Respuesta API | `RUN02/P05_escritorio/token_revocado.json` | Uso del token después de cerrar sesión |
| E-RUN02-P05-ESC-04 | P05 (Aprobada) | Captura | `RUN02/P05_escritorio/sesion_cae_al_entrar.png` | La sesión deja de ser válida mientras se entra |
| E-RUN02-P05-ESC-05 | P05 (Aprobada) | Captura | `RUN02/P05_escritorio/sesion_vencida.png` | Acción con sesión vencida: vuelve a pedir entrar |
| E-RUN02-P05-ESC-06 | P05 (Aprobada) | Solicitudes y respuestas | `RUN02/P05_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P05-ESC-07 | P05 (Aprobada) | Logs | `RUN02/P05_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P06-ESC-01 | P06 (Aprobada) | Captura | `RUN02/P06_escritorio/carrito.png` | Carrito: 2 Bowl de Pollo + 1 Batido Proteico |
| E-RUN02-P06-ESC-02 | P06 (Aprobada) | Captura | `RUN02/P06_escritorio/pedido_confirmado.png` | Pedido PED-c25fe363 confirmado |
| E-RUN02-P06-ESC-03 | P06 (Aprobada) | Persistencia | `RUN02/P06_escritorio/orders_db.json` | Pedido PED-c25fe363 en orders.db |
| E-RUN02-P06-ESC-04 | P06 (Aprobada) | Persistencia | `RUN02/P06_escritorio/inventory_db.json` | Stock antes y después en inventory.db y reserva del pedido |
| E-RUN02-P06-ESC-05 | P06 (Aprobada) | Captura | `RUN02/P06_escritorio/nueva_sesion.png` | Mis pedidos en una sesión nueva |
| E-RUN02-P06-ESC-06 | P06 (Aprobada) | Solicitudes y respuestas | `RUN02/P06_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P06-ESC-07 | P06 (Aprobada) | Logs | `RUN02/P06_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P07-ESC-01 | P07 (Aprobada) | Captura | `RUN02/P07_escritorio/sin_sesion.png` | Confirmar sin sesión |
| E-RUN02-P07-ESC-02 | P07 (Aprobada) | Captura | `RUN02/P07_escritorio/sin_stock.png` | Pedido con más unidades que el stock |
| E-RUN02-P07-ESC-03 | P07 (Aprobada) | Persistencia | `RUN02/P07_escritorio/persistencia.json` | Pedidos de B y stock de ensalada-fit después del rechazo |
| E-RUN02-P07-ESC-04 | P07 (Aprobada) | Solicitudes y respuestas | `RUN02/P07_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P07-ESC-05 | P07 (Aprobada) | Logs | `RUN02/P07_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P08-ESC-01 | P08 (Aprobada) | Captura | `RUN02/P08_escritorio/respuesta_perdida.png` | Confirmar con la respuesta perdida |
| E-RUN02-P08-ESC-02 | P08 (Aprobada) | Persistencia | `RUN02/P08_escritorio/orders_db.json` | Pedidos de B con esa Idempotency-Key |
| E-RUN02-P08-ESC-03 | P08 (Aprobada) | Captura | `RUN02/P08_escritorio/reintento_ok.png` | Reintento confirmado: PED-b85b6aff |
| E-RUN02-P08-ESC-04 | P08 (Aprobada) | Solicitudes y respuestas | `RUN02/P08_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P08-ESC-05 | P08 (Aprobada) | Logs | `RUN02/P08_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P10-ESC-01 | P10 (Aprobada) | Captura | `RUN02/P10_escritorio/pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN02-P10-ESC-02 | P10 (Aprobada) | Captura | `RUN02/P10_escritorio/pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN02-P10-ESC-03 | P10 (Aprobada) | Captura | `RUN02/P10_escritorio/pedido_pagado.png` | Pedido PED-c25fe363 pagado en Mis pedidos |
| E-RUN02-P10-ESC-04 | P10 (Aprobada) | Persistencia | `RUN02/P10_escritorio/payments_db.json` | Pagos del pedido en payments.db |
| E-RUN02-P10-ESC-05 | P10 (Aprobada) | Persistencia | `RUN02/P10_escritorio/orders_db.json` | Pedido e historial en orders.db |
| E-RUN02-P10-ESC-06 | P10 (Aprobada) | Persistencia | `RUN02/P10_escritorio/eventos_proveedor.json` | Aviso del proveedor registrado una vez |
| E-RUN02-P10-ESC-07 | P10 (Aprobada) | Solicitudes y respuestas | `RUN02/P10_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P10-ESC-08 | P10 (Aprobada) | Logs | `RUN02/P10_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P11-ESC-01 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/pago1_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN02-P11-ESC-02 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/pago1_resultado.png` | Resultado mostrado por la pasarela: Pago rechazado |
| E-RUN02-P11-ESC-03 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/pago_rechazado.png` | Tarjeta después del rechazo |
| E-RUN02-P11-ESC-04 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/pago2_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN02-P11-ESC-05 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/pago2_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN02-P11-ESC-06 | P11 (Aprobada) | Persistencia | `RUN02/P11_escritorio/payments_db.json` | Dos pagos: rechazado y aprobado |
| E-RUN02-P11-ESC-07 | P11 (Aprobada) | Captura | `RUN02/P11_escritorio/reintento_pagado.png` | Pedido pagado en el segundo intento |
| E-RUN02-P11-ESC-08 | P11 (Aprobada) | Solicitudes y respuestas | `RUN02/P11_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P11-ESC-09 | P11 (Aprobada) | Logs | `RUN02/P11_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P13-ESC-01 | P13 (Aprobada) | Respuesta API | `RUN02/P13_escritorio/comparacion.json` | GraphQL misPedidos y GET /orders del mismo usuario |
| E-RUN02-P13-ESC-02 | P13 (Aprobada) | Captura | `RUN02/P13_escritorio/mis_pedidos.png` | Mis pedidos de la cuenta A |
| E-RUN02-P13-ESC-03 | P13 (Aprobada) | Solicitudes y respuestas | `RUN02/P13_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P13-ESC-04 | P13 (Aprobada) | Logs | `RUN02/P13_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P14-ESC-01 | P14 (Aprobada) | Captura | `RUN02/P14_escritorio/mis_pedidos_B.png` | Mis pedidos de la cuenta B |
| E-RUN02-P14-ESC-02 | P14 (Aprobada) | Respuesta API | `RUN02/P14_escritorio/intentos_B.json` | Intentos de la cuenta B sobre el pedido de A |
| E-RUN02-P14-ESC-03 | P14 (Aprobada) | Persistencia | `RUN02/P14_escritorio/pedido_A_sin_cambios.json` | Estado del pedido de A después de los intentos de B |
| E-RUN02-P14-ESC-04 | P14 (Aprobada) | Solicitudes y respuestas | `RUN02/P14_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P14-ESC-05 | P14 (Aprobada) | Logs | `RUN02/P14_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P17-ESC-01 | P17 (Aprobada) | Captura | `RUN02/P17_escritorio/anulado.png` | Pedido PED-b6e6574f anulado |
| E-RUN02-P17-ESC-02 | P17 (Aprobada) | Persistencia | `RUN02/P17_escritorio/orders_db.json` | El pedido anulado sigue en orders.db |
| E-RUN02-P17-ESC-03 | P17 (Aprobada) | Persistencia | `RUN02/P17_escritorio/inventory_db.json` | Stock y reserva después de anular |
| E-RUN02-P17-ESC-04 | P17 (Aprobada) | Solicitudes y respuestas | `RUN02/P17_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P17-ESC-05 | P17 (Aprobada) | Logs | `RUN02/P17_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P18-ESC-01 | P18 (Aprobada) | Captura | `RUN02/P18_escritorio/perfil_invalido.png` | Teléfono inválido |
| E-RUN02-P18-ESC-02 | P18 (Aprobada) | Persistencia | `RUN02/P18_escritorio/clients_db.json` | Perfil de A en clients.db |
| E-RUN02-P18-ESC-03 | P18 (Aprobada) | Captura | `RUN02/P18_escritorio/perfil_guardado.png` | Mi cuenta en una sesión nueva |
| E-RUN02-P18-ESC-04 | P18 (Aprobada) | Solicitudes y respuestas | `RUN02/P18_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P18-ESC-05 | P18 (Aprobada) | Logs | `RUN02/P18_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P19-ESC-01 | P19 (Aprobada) | Captura | `RUN02/P19_escritorio/producto_creado.png` | Panel con Wrap de Atún creado |
| E-RUN02-P19-ESC-02 | P19 (Aprobada) | Captura | `RUN02/P19_escritorio/producto_editado.png` | Tarjeta con precio editado |
| E-RUN02-P19-ESC-03 | P19 (Aprobada) | Persistencia | `RUN02/P19_escritorio/inventory_db.json` | Producto retirado: sigue en la base con activo = 0 |
| E-RUN02-P19-ESC-04 | P19 (Aprobada) | Captura | `RUN02/P19_escritorio/estado_avanzado.png` | Pedido PED-c25fe363 marcado en preparación |
| E-RUN02-P19-ESC-05 | P19 (Aprobada) | Respuesta API | `RUN02/P19_escritorio/cliente_sin_permiso.json` | Cliente intenta administrar el menú |
| E-RUN02-P19-ESC-06 | P19 (Aprobada) | Solicitudes y respuestas | `RUN02/P19_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P19-ESC-07 | P19 (Aprobada) | Logs | `RUN02/P19_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P20-ESC-01 | P20 (Aprobada) | Persistencia | `RUN02/P20_escritorio/ventas.json` | Ventas del día en pantalla y consulta directa a orders.db |
| E-RUN02-P20-ESC-02 | P20 (Aprobada) | Captura | `RUN02/P20_escritorio/ventas.png` | Ventas del día en el panel |
| E-RUN02-P20-ESC-03 | P20 (Aprobada) | Solicitudes y respuestas | `RUN02/P20_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P20-ESC-04 | P20 (Aprobada) | Logs | `RUN02/P20_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P09-ESC-01 | P09 (Aprobada) | Captura | `RUN02/P09_escritorio/inventory_caido.png` | Confirmar con inventory detenido |
| E-RUN02-P09-ESC-02 | P09 (Aprobada) | Persistencia | `RUN02/P09_escritorio/persistencia.json` | Conteo de pedidos de A en orders.db |
| E-RUN02-P09-ESC-03 | P09 (Aprobada) | Captura | `RUN02/P09_escritorio/recuperado.png` | Pedido PED-42c03e8b confirmado después de la recuperación |
| E-RUN02-P09-ESC-04 | P09 (Aprobada) | Solicitudes y respuestas | `RUN02/P09_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P09-ESC-05 | P09 (Aprobada) | Logs | `RUN02/P09_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P15-ESC-01 | P15 (Aprobada) | Captura | `RUN02/P15_escritorio/payments_caido.png` | Mis pedidos con payments detenido |
| E-RUN02-P15-ESC-02 | P15 (Aprobada) | Captura | `RUN02/P15_escritorio/pagar_sin_payments.png` | Intento de pago con payments detenido |
| E-RUN02-P15-ESC-03 | P15 (Aprobada) | Captura | `RUN02/P15_escritorio/payments_recuperado.png` | Mis pedidos con payments de vuelta |
| E-RUN02-P15-ESC-04 | P15 (Aprobada) | Solicitudes y respuestas | `RUN02/P15_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P15-ESC-05 | P15 (Aprobada) | Logs | `RUN02/P15_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P02-ESC-01 | P02 (Aprobada) | Captura | `RUN02/P02_escritorio/menu_demorado.png` | Menú con inventory demorado |
| E-RUN02-P02-ESC-02 | P02 (Aprobada) | Captura | `RUN02/P02_escritorio/menu_recuperado.png` | Menú después de reintentar |
| E-RUN02-P02-ESC-03 | P02 (Aprobada) | Solicitudes y respuestas | `RUN02/P02_escritorio/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P02-ESC-04 | P02 (Aprobada) | Logs | `RUN02/P02_escritorio/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P22-MOV-01 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_menu.png` | Menú en 390x844 |
| E-RUN02-P22-MOV-02 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_nav.png` | Menú hamburguesa abierto |
| E-RUN02-P22-MOV-03 | P22 (Aprobada) | Captura | `RUN02/P22_movil/registro_invalido.png` | Registro con datos inválidos: errores por campo |
| E-RUN02-P22-MOV-04 | P22 (Aprobada) | Persistencia | `RUN02/P22_movil/clients_db.json` | Perfil creado en clients.db |
| E-RUN02-P22-MOV-05 | P22 (Aprobada) | Persistencia | `RUN02/P22_movil/auth_db.json` | Credencial guardada como hash con sal en auth.db |
| E-RUN02-P22-MOV-06 | P22 (Aprobada) | Captura | `RUN02/P22_movil/registro_ok.png` | Cuenta creada y sesión iniciada |
| E-RUN02-P22-MOV-07 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_confirmado.png` | Pedido PED-b30e8450 confirmado en móvil |
| E-RUN02-P22-MOV-08 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_pago_pasarela.png` | Pasarela de pago simulada (doble de prueba) con el monto del pedido |
| E-RUN02-P22-MOV-09 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_pago_resultado.png` | Resultado mostrado por la pasarela: Pago aprobado |
| E-RUN02-P22-MOV-10 | P22 (Aprobada) | Captura | `RUN02/P22_movil/movil_pagado.png` | Mis pedidos en móvil con el pedido pagado |
| E-RUN02-P22-MOV-11 | P22 (Aprobada) | Persistencia | `RUN02/P22_movil/orders_db.json` | Pedido hecho desde móvil en orders.db |
| E-RUN02-P22-MOV-12 | P22 (Aprobada) | Solicitudes y respuestas | `RUN02/P22_movil/red.json` | Solicitudes del navegador a la API con sus respuestas (Authorization, contraseñas y tokens ocultos) |
| E-RUN02-P22-MOV-13 | P22 (Aprobada) | Logs | `RUN02/P22_movil/logs.txt` | Líneas de logs del backend con los identificadores de esta ejecución |
| E-RUN02-P12-API-01 | P12 (Aprobada) | Reporte automático | `RUN02/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN02-P16-API-01 | P16 (Aprobada) | Reporte automático | `RUN02/pytest_junit.xml` | Reporte JUnit de la suite pytest |
| E-RUN02-P21-API-01 | P21 (Aprobada) | Reporte automático | `RUN02/pytest_junit.xml` | Reporte JUnit de la suite pytest |

