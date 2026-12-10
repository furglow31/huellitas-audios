# Agencia Nicaragua: panel del director (versión de prueba de Clau, 2026-12-08)

- App publicada como artifact privado de Norlan: https://claude.ai/artifact/NWJWz9pTTLLxH3MYN8mou9. Base de datos propia del artifact. Solo Norlan escribe; quien él invite puede ver.
- Pantallas:
  - Inicio: indicadores de hoy, semáforo de las 5 tiendas y alertas (stock bajo, pedidos sin confirmar, pedidos grandes).
  - Inventario y precios: Norlan los edita; muestra en cuántos días se acaba cada producto, según las ventas de los últimos 7 días.
  - Pedidos: cambiar el estado, la ficha del driver y el mensaje de confirmación del día anterior.
  - Cuentas: ventas, costo, gastos y ganancia por periodo; producto top, producto que se quedó, mejor día y ventas por tienda. Sin costos de Meta.
  - Ajustes: nombres de las tiendas T1 a T5 y lo que falta para activar.
- Los datos actuales son de EJEMPLO (llevan "(ejemplo)" en el nombre). Se borran antes de activar.
- Nada está conectado a WhatsApp ni a Facebook. Las vendedoras de IA y los demás agentes se conectan solo con la orden de Norlan.

## Cambios del 2026-12-08 (noche, de Clau, con el briefing de Poly)
- Cada pedido registra el envío: **Driver propio** o **Cargotrans** (al crearlo y en la tarjeta). Sale en la ficha del driver y en Cuentas (entregas por driver / por Cargotrans).
- **Rechazos**: al marcar un pedido como rechazado se suma al conteo del pedido, se pregunta el motivo (opcional) y aparece el botón **Reagendar** (nuevo día/hora y medio de envío; vuelve a «confirmado»). Inicio muestra «Rechazados por reagendar»; Cuentas, «Rechazos en el periodo».
- **Factura por venta**: botón Factura en cada pedido, escrita y/o foto (la foto se achica antes de guardarse).
- **Pídele al panel** (Inicio): escribir o dictar «producto … costo … precio … stock …» o «gasto … monto … a …»; abre el formulario lleno para que Norlan confirme. El chat de voz con Poly como voz queda para la activación.
- Si un pedido entregado se regresa a otro estado, el stock se devuelve.
- «Lo que falta para activar»: decidir si se usa la línea Pgoods (+505 5808 6987) o un número nuevo.

## Cambios del 2026-12-10 (mañana, de Clau)
- **Mapa** (pestaña nueva): mapa real de Nicaragua por departamentos (geoBoundaries, CC BY 4.0), pin con el conteo por departamento: amarillo = vendido, verde = todo entregado. Semana lunes–domingo (se reinicia sola cada lunes; los datos quedan). Debajo: fecha y «Ganado esta semana (lun–dom)». Botón **Descargar foto del mapa** (PNG 1080×1350) y **Pantalla grande** para TV (mapa + total + últimas ventas en vivo).
- **Campanita**: «clin clin» y aviso cada vez que entra un pedido nuevo (se puede silenciar).
- **Descuentos**: columna «Descuento %» en Inventario, que solo pone el director; el pedido nuevo toma el precio con ese descuento. Sin descuento = precio completo.
- Cada pedido tiene **Departamento** (para el mapa y la ficha del driver).
