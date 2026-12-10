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

## 10 dic (tarde) — revisión de Clau, punto por punto (versión 1796936762-a4b7)
Arreglos:
1. **Departamento real.** Si un pedido no trae departamento, ya no se le asigna uno inventado (antes salía uno "de ejemplo" en el mapa, la ficha y la pantalla grande). Ahora dice «Sin departamento», no pone pin, y en cada pedido hay un selector para corregirlo.
2. **Precio final en Inventario.** Nueva columna que muestra el precio ya con el descuento. El descuento sigue con tope de 90%.
3. **Descuento y cambios solo de Norlan.** La base de datos ya solo dejaba escribir al administrador. Ahora además quien entre sin permiso ve la nota «Solo lectura» y tiene los botones y campos bloqueados.
4. **Validación.** Un pedido no se guarda con cantidad menor a 1 y los números no pueden ser negativos.

Probado en Chrome sin interfaz con datos de prueba, sin errores de página: mapa, pines, total de la semana, campanita con aviso, pantalla grande, foto del mapa, entregar y revertir stock, rechazo con motivo, modo solo lectura.
Falta la segunda revisión de Poly. No se activa nada ni se sube a Firebase sin el «listo» de Norlan.

## 10 dic (tarde): Firebase creado con Norlan presente
- Proyecto **agencia-nicaragua** en plan **Spark (gratis, sin tarjeta)**. Gemini y Google Analytics apagados.
- **Authentication:** acceso con Google habilitado. Nombre público «Agencia Nicaragua», correo de asistencia el de Norlan. Dominio autorizado agregado: furglow31.github.io.
- **Firestore:** edición Standard, ubicación nam5 (EE. UU., no se puede cambiar), **modo producción**: todo bloqueado hasta que se pongan las reglas. Sin copias de seguridad, porque son de pago.
- **App web registrada** («Panel Agencia Nicaragua»). La configuración pública está en pwa/firebase-config.js. No es secreta: la protegen las reglas.
- Siguiente:
  1. Construir la PWA, que sería este mismo panel con login de Google y datos en Firestore.
  2. Poner reglas que solo dejen leer y escribir a la cuenta de Norlan.
  3. Publicarla en GitHub Pages.
  4. Hacer la doble revisión con Poly.
  5. Entregarla a mediados de la otra semana.

## 10 dic (tarde): app fuera de Claude
- **Dirección:** https://norwebstudio.com/agencia/. Está en el repo norweb-studio-site, carpeta agencia/, con «noindex» y bloqueada en robots.txt para que Google no la muestre.
- **Login:** pantalla de entrada con «Entrar con Google». Solo entra norlanp934@gmail.com (con correo verificado). Cualquier otra cuenta ve «no tiene acceso».
- **Reglas de Firestore publicadas:** solo esa cuenta puede leer y escribir.
- **Se puede instalar** en teléfono y PC (manifest + service worker; sin internet abre lo que tenga guardado).
- **shim.js** conecta el panel con Firebase sin cambiar su lógica (claude.use → Firebase).
- **Probado** con Firebase simulado:
  1. Entra Norlan: guarda productos y pedidos, suena la campanita.
  2. Otra cuenta: queda bloqueada.
  3. El service worker queda activo.
- En la vista del navegador de la app de Claude el service worker no se registra; en Chrome sí.
- **Datos:** empieza vacía. Los datos de ensayo del panel en Claude no se pasaron.
