# Protocolo manual de interfaz responsiva - Fit Express 3.0.1

Sirve para repetir a mano, en un navegador, lo que la prueba automática P22 hace en móvil emulado. Las ejecuciones registradas en `docs/evidencias` son las automáticas (RUN03-P22-MOV y RUN04-P22-MOV); este protocolo es para que otra persona lo compruebe por su cuenta o para la defensa.

## Preparación

1. Backend iniciado desde datos limpios: `python iniciar.py --restaurar` (dentro de `backend`, con Vault y secretos cargados).
2. Abrir Chrome en `http://127.0.0.1:5500`.
3. Abrir DevTools (F12) → botón de dispositivos (Ctrl+Shift+M).
4. Tamaños a probar:
   - Escritorio: Responsive 1366 x 768.
   - Móvil: Responsive 390 x 844 (o "iPhone 12 Pro"). Es emulación, no un teléfono real.
5. En la pestaña Network marcar "Preserve log" para ver las solicitudes y el encabezado `X-Request-Id`.

## Pasos (repetir en cada tamaño)

| N° | Acción | Qué se debe ver | Cumple (Sí/No) | Nota |
|---|---|---|---|---|
| 1 | Cargar la página | Menú con 6 productos, sin texto cortado ni scroll horizontal | | |
| 2 | Abrir el menú de navegación (en móvil, botón ☰) | Se ven Menú, Mi pedido y Entrar; al tocar una opción el menú se cierra | | |
| 3 | Ir a Entrar → Registrarme y enviar el formulario vacío | Errores bajo cada campo, no se envía nada (Network sin POST) | | |
| 4 | Registrarse con datos ficticios válidos (email nuevo) | La barra muestra el nombre; aparecen Mis pedidos y Mi cuenta | | |
| 5 | Agregar 2 productos desde el Menú | El contador de Mi pedido sube a 2 | | |
| 6 | Confirmar el pedido | Aparece el número PED-... y el total del servidor | | |
| 7 | Apretar Pagar | Se abre la pasarela simulada en otra pestaña con el monto | | |
| 8 | Aprobar en la pasarela y volver | En Mis pedidos el pedido queda "Pagado" (puede tardar hasta 3 s) | | |
| 9 | Mi cuenta: poner teléfono "abc" y guardar | Error en el campo; no hay PUT en Network | | |
| 10 | Salir | Vuelve a Entrar; Mi cuenta y Mis pedidos ya no se ven | | |

## Registro

Anotar: fecha y hora, navegador y versión, tamaño usado, nombre de quien prueba, resultado de cada paso y una captura de los pasos 1, 6 y 8. Si un paso falla, anotar el `X-Request-Id` de la solicitud (Network → Headers) para buscarlo en los logs del backend.

## Restauración

Cerrar `iniciar.py` (Ctrl+C) y volver a iniciar con `python iniciar.py --restaurar`.
