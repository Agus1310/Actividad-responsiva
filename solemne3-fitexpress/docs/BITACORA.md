# Bitácora de integración y contribuciones - Fit Express

Integrante: Agustín Llancao (trabajo individual). Todas las tareas, commits y ejecuciones de esta bitácora son de su autoría.

Horas en hora de Chile (America/Santiago, UTC-3). El historial completo está en `git log` del repositorio.

## Incrementos

| Incremento | Fecha | Versión / commit | Flujo | Diferencia de contrato o brecha | Cambio realizado | Prueba asociada | Estado | Siguiente acción |
|---|---|---|---|---|---|---|---|---|
| Línea base | 27-11-2026 21:23 | 2.0 (f333716) | Todos | Estado inicial (RUN00): menú desde API y sesión vencida OK; sin X-Request-Id visible (LB02), sin Mi cuenta (LB03), sin productos en panel (LB04), pago no se completa desde la interfaz (LB05). | - | RUN00: pytest 48/48 y controles LB01-LB06 | Registrado | Exponer X-Request-Id y completar el pago |
| INC01 | 27-11-2026 21:29 | 6b29bee | Transversal, F01 | LB02: el gateway enviaba X-Request-Id pero CORS no lo dejaba leer al navegador, así que no se podía unir una acción de la pantalla con los logs. | expose_headers=['X-Request-Id']; timeout del gateway configurable (TIMEOUT_SERVICIOS, por defecto 8 s); demora de prueba en inventory (DEMORA_INVENTORY_MS, por defecto 0). | P01, P02 y la correlación de todas las pruebas | Integrado | Pago desde la interfaz |
| INC02 | 27-11-2026 21:29 | ae935bb | F06 | LB05: payments no entregaba una URL de pago y el aviso del proveedor solo se podía enviar con un script. | Proveedor de pagos simulado en :9100 (doble de prueba) con página Pagar/Rechazar; payments registra la transacción con X-Api-Key (secreto nuevo provider_api_key en Vault) y devuelve url_pago. | P10, P11, P12 | Integrado con doble de prueba | Restauración de datos |
| INC03 | 27-11-2026 21:29 | 4c999d3 | Entorno | No había forma documentada de volver al estado inicial ni cuentas por rol fijas. | iniciar.py --restaurar borra las bases; cuentas demo A y B desde el .env. | Usado al inicio de RUN-RC1, RUN01 y RUN02 | Integrado | Pantallas faltantes |
| INC04 | 27-11-2026 21:29 | 364bb15 | F07, F08, F09 | LB03 y LB04: faltaban Mi cuenta y la administración de productos en el panel. La consulta misPedidos no pedía ningún dato de inventory. | Mi cuenta (GET/PUT /clients/me); crear, editar y retirar productos; pasos del pedido; errores con código de soporte; Mis pedidos pide disponibleHoy (inventory). | P13, P18, P19. Regresión pytest en consola: 48/48 (salida no guardada; la regresión formal es RUN-RC1) | Integrado | Plan y ejecutor de pruebas |
| INC05 | 27-11-2026 21:36 | 3fddd56 (3.0.0-rc1) | Todos | - | Plan de pruebas v1.0 y ejecutor automático de validación. | RUN-RC1: 19 aprobadas, 3 fallidas | Con incidencias | Diagnóstico DIAG-RC1 |
| Corrección | 27-11-2026 21:41 | c02bc9b | F03, F04, F08 | INC-01, INC-02, INC-03 | Perfil cargado antes de mostrar la sesión; limpieza de datos al salir; PLAN v1.1. | RUN01 y RUN02 | Corregido | Versión final |
| Final | 27-11-2026 21:41 | 36935c2 (3.0.0) | Pruebas | Las pruebas pytest tenían una contraseña fija en el código. | Contraseñas de prueba generadas al azar. | RUN01 y RUN02: 22/22 cada una | Validado (3.0.0) | Revisar resultados y armar expediente |
| Corrección | 27-11-2026 22:01 | 60c7437 (3.0.1) | F10 | INC-04: el reporte diario devolvía días en UTC y el frontend mostraba el último día con ventas. | Día calculado en hora de Chile en orders; frontend filtra por hoy en Chile; P20 con cálculo independiente; PLAN v1.2. | DIAG-INC04; RUN03 y RUN04: 22/22 cada una | Versión final validada | Entrega |

## Incidencias

| ID | Origen | Prioridad | Causa | Corrección | Versión | Nueva ejecución | Regresión | Estado |
|---|---|---|---|---|---|---|---|---|
| INC-01 | RUN-RC1-P05-ESC: la prueba quedó esperando 30 s (TimeoutError) y la captura error.png muestra el mensaje | Media | Confirmada (H3): iniciarSesion mostraba la sesión antes de cargar el perfil; un 401 en ese momento dejaba sesion = null y el formulario de entrada leía sesion.nombre. La prueba además venció las sesiones antes de que terminara la entrada, lo que hizo visible el problema. | El perfil se carga antes de mostrar la sesión; si falla, la sesión se descarta y se muestra el mensaje del error. Se protege el saludo con if (sesion). | 3.0.0 (c02bc9b) | RUN01-P05-ESC y RUN02-P05-ESC: control 'Mensaje entendible y sin sesión a medias' aprobado; se mantiene en RUN03 y RUN04 (3.0.1) | RUN01 y RUN02 completos: 22/22 aprobadas; pytest 48 aprobadas / 3 omitidas | Cerrada |
| INC-02 | RUN-RC1-P04-ESC y RUN-RC1-P18-ESC | Baja | Confirmada (H5): actualizarVistaSesion se llamaba antes de cargarPerfil. | Mismo cambio que INC-01: la vista de sesión se actualiza después de cargar el perfil. | 3.0.0 (c02bc9b) | RUN01 y RUN02: P04 (barra con el nombre) y P18 aprobadas; se mantiene en RUN03 y RUN04 (3.0.1) | RUN01 y RUN02 completos | Cerrada |
| INC-03 | Análisis de RUN-RC1-P18-ESC (DIAG-RC1, H4 y diag_P18_repeticion.txt) | Media | Confirmada (H4): cerrarSesionLocal no limpiaba los formularios ni las listas. | Nueva función limpiarDatosPersonales al cerrar o perder la sesión. Se agregó el control a P05 (PLAN v1.1). | 3.0.0 (c02bc9b) | RUN01-P05-ESC y RUN02-P05-ESC: 'Después de salir no quedan datos del perfil' aprobado; se mantiene en RUN03 y RUN04 (3.0.1) | RUN01 y RUN02 completos | Cerrada |
| INC-04 | Revisión de resultados de RUN01-P20-ESC y RUN02-P20-ESC (la prueba aprobó, el problema salió al analizar cómo se calculaba el día) | Media | Confirmada (H6): orders usaba substr(creado_en, 1, 10) sobre la hora UTC y el frontend tomaba ventas[0].dia. P20 no lo detectó porque repetía la misma consulta del servicio y todas las ventas de RUN01/RUN02 se hicieron después de las 21:00 (H6a: coinciden por casualidad). | orders calcula el día con America/Santiago (variable ZONA_HORARIA, se agrega tzdata a requirements.txt); el frontend filtra por la fecha de hoy en Chile y muestra las fechas en esa zona. P20 calcula lo esperado por su cuenta y prueba un pedido de hoy 23:30 y otro de ayer 23:30 (PLAN v1.2). | 3.0.1 (60c7437) | RUN03-P20-ESC y RUN04-P20-ESC aprobadas con el control nuevo | RUN03 y RUN04 completos: 22/22 cada una; pytest 48 aprobadas / 3 omitidas | Cerrada |

Incidencias abiertas: ninguna. Limitaciones que siguen vigentes: ver la hoja Amenazas de la matriz y el informe.

## Cambios del plan de pruebas

| Versión | Fecha | Cambio | Pruebas a repetir |
|---|---|---|---|
| PLAN v1.0 | 27-11-2026 | Versión inicial, definida antes de RUN-RC1. | - |
| PLAN v1.1 | 27-11-2026 | Se agregan a CA04/P05 dos controles de regresión salidos de INC-01 e INC-03: al salir no deben quedar datos personales en la página, y si la sesión deja de ser válida mientras se entra se debe ver un mensaje entendible. No se quitó ni se relajó ningún criterio. | P05 y todas las pruebas que entran con una cuenta (P04, P06 a P22) en RUN01 y RUN02 |
| PLAN v1.2 | 27-11-2026 | CA19 se hace más exigente por INC-04: el día se cuenta en hora de Chile, un pedido de las 23:30 debe contar en ese día y uno de las 23:30 del día anterior no. P20 ahora calcula lo esperado por su cuenta desde orders.db en vez de repetir la consulta del servicio. | Validación completa (P01 a P22) sobre la versión 3.0.1 en RUN03 y RUN04 |

## Ejecuciones

| Corrida | Versión | Commit | Inicio | Resultado | Uso |
|---|---|---|---|---|---|
| RUN-RC1 | 3.0.0-rc1 | 3fddd56 | 2026-11-27 21:36:38 -03 (UTC-0300) | 19 aprobadas, 3 fallidas | Historial |
| RUN01 | 3.0.0 | 36935c2 | 2026-11-27 21:41:35 -03 (UTC-0300) | 22 aprobadas | Historial |
| RUN02 | 3.0.0 | 36935c2 | 2026-11-27 21:43:05 -03 (UTC-0300) | 22 aprobadas | Historial |
| RUN03 | 3.0.1 | 60c7437 | 2026-11-27 22:01:39 -03 (UTC-0300) | 22 aprobadas | Final |
| RUN04 | 3.0.1 | 60c7437 | 2026-11-27 22:03:09 -03 (UTC-0300) | 22 aprobadas | Final |

## Historial de commits

Los commits del expediente posteriores a 60c7437 solo agregan documentos y evidencias; no cambian frontend/ ni backend/ (la huella de código sigue siendo 676804103613, se puede comprobar con `python herramientas/huella.py`).

| Commit | Fecha | Descripción | Nota |
|---|---|---|---|
| f333716 | 27-11-2026 21:23 | v2.0 linea base: version entregada en Solemne 2 (PR #9) |  |
| 6b29bee | 27-11-2026 21:29 | INC01: gateway expone X-Request-Id al navegador, timeout configurable y demora de prueba en inventory |  |
| ae935bb | 27-11-2026 21:29 | INC02: pago desde la interfaz con pasarela simulada (doble de prueba) registrada por payments |  |
| 4c999d3 | 27-11-2026 21:29 | INC03: restauracion de datos (--restaurar) y cuentas demo por rol |  |
| 364bb15 | 27-11-2026 21:29 | INC04: frontend v3 - Mi cuenta, productos en panel, pago con pasarela, errores con codigo de soporte |  |
| 3fddd56 | 27-11-2026 21:36 | INC05: plan de pruebas y ejecutor de validacion E2E (frontend, fallos controlados, movil, suite API); version 3.0.0-rc1 |  |
| c02bc9b | 27-11-2026 21:41 | v3.0.0: corrige INC-01 (error tecnico si la sesion cae al entrar), INC-02 (sesion visible antes de cargar el perfil) e INC-03 (datos del perfil quedan en la pagina al salir); plan v1.1 |  |
| 36935c2 | 27-11-2026 21:41 | v3.0.0: pruebas usan contraseñas generadas al azar (sin claves fijas en el código) |  |
| 433fdc0 | 27-11-2026 21:53 | Evidencias de validación 3.0.0: línea base, RC1, diagnóstico, RUN01 y RUN02 | Por un error al agregar los archivos, este commit solo trasladó los documentos de la Unidad 2 a docs/unidad2; las evidencias de 3.0.0 quedaron en el commit del expediente. No se reescribió el historial para no cambiar los commits ya citados en las fichas de ejecución. |
| 60c7437 | 27-11-2026 22:01 | v3.0.1: ventas del día en hora de Chile y fechas del frontend en America/Santiago (INC-04); plan v1.2; ejecutor detiene procesos también en Windows |  |

## Contribuciones

| Integrante | Aportes | Respaldo |
|---|---|---|
| Agustín Llancao | Alcance e inventario de flujos; criterios y plan de pruebas; integración incremental frontend-backend; pasarela de pago simulada; ejecutor de validación; ejecuciones RUN00 a RUN04; diagnóstico y corrección de INC-01 a INC-04; matriz, informe y paquete de evidencias | Commits de esta bitácora; carpetas docs/evidencias/RUN*; docs/Matriz_Trazabilidad_FitExpress.xlsx |
