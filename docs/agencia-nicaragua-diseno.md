# Agencia Nicaragua — Diseño completo (para Poly + Clau)

**Estado:** diseño aprobado por Norlan el 2026-12-07 (video explicativo de 52 s entregado y aprobado: ~/workspace/your_files/agencia-nicaragua-video.mp4).
**Orden de Norlan:** montar TODO esta semana (semana del 2026-12-08) pero **NO activar nada**. Queda armado y en espera hasta que él diga que funcione.
**Importancia:** proyecto grande para Norlan, le representa mucho. Regla CERO ERRORES: doble verificación Poly + Clau antes de dar cualquier paso por listo.

## Qué es
Una oficina de agentes de IA (tipo la Oficina IA que ya funciona) pero como **agencia de ventas para las tiendas NUEVAS de Nicaragua** de Norlan. Él es el director.

## El modelo de negocio (tal como lo definió Norlan)
- **5 tiendas nuevas**, cada una es un **Facebook REAL (perfil, NO página)**, con nombre distinto (el nombre de la tienda). Desde esos perfiles se corren las promociones de Meta.
- **DECISIÓN CONFIRMADA (2026-12-08):** Clau advirtió el riesgo (los perfiles de negocio van contra las reglas de Meta, pueden cerrarlos y los anuncios se pagan desde Páginas) y propuso 5 Páginas bajo un Business Manager. Norlan decidió **mantener los 5 perfiles como lo había pensado**. La decisión es suya y se respeta: se construye con perfiles. Riesgo 2 (WhatsApp): la automatización debe ir por la plataforma oficial de WhatsApp Business (Cloud API) con el número +505 — automatizar el WhatsApp normal arriesga el bloqueo del número; la API oficial cobra por conversación y Norlan lo aprueba antes de activar (por ahora solo se monta la base, sin activar).
- Las 5 tiendas venden **LOS MISMOS productos**, del mismo local y el **mismo inventario compartido** (sin catálogos por tienda).
- Todas las promociones caen a **UN SOLO número de WhatsApp** (para reducir gastos; su negocio actual usa un número por tienda).
- Razón de las 5 vitrinas: si una no agarra clientes, otra sí.
- **Productos rotativos**: no hay producto fijo. Se vende lo que esté funcionando; si rinde, se queda; si no, la semana siguiente es otro. El sistema trabaja con **inventario vivo**, no catálogo cerrado.
- **Volumen de mensajes**: aproximado y variable — pueden ser muchos más o muchos menos según la promoción. Diseñar para escalar en ambas direcciones, sin número fijo.
- **Pago** (de su modelo actual): contra entrega en su mayoría; zonas lejanas por transferencia anticipada. Sin tarjetas.

## Los agentes (equipo definido por Norlan el 2026-12-07)
1. **Vendedoras** (WhatsApp): venden de VERDAD — persuaden, manejan objeciones y cierran. NADA de plantillas ni respuestas de repetidora. Trabajan con el inventario vivo. Cuántas: a criterio de Poly, según volumen. Voz aprobada por Norlan (latina femenina, la misma de la vendedora de las tiendas) cuando aplique nota de voz.
2. **Inventario**: cuánto queda, qué se está acabando, qué se va a necesitar en la semana. Se coordina con Norlan Y con la persona física que él ponga en Nicaragua.
3. **Distribución**: arma cada envío para los drivers con la dirección EXACTA — pregunta al cliente casa, barrio y referencias. (Pendiente: Norlan enseñará cómo se arman las direcciones y qué zonas van con driver propio vs. agencia.)
4. **Contabilidad**: libro completo — gasto en promoción, ganancias por día/semana/mes, producto que más se vende, producto que se quedó, mejor día, mejor semana, mejor mes, mejor año, y todos los gastos internos y de personal. En reportes de costos NO se cuentan los costos de Meta (los paga y maneja Norlan); solo otros costos, diciendo a quién se le paga cada uno.
5. **Publicidad**: promoción y creación de videos **a cada rato** — producción constante, no ocasional.

## LA APLICACIÓN (aclaración de Norlan, 2026-12-07 21:11)
Todo esto vive en una **aplicación privada** (web app, como la Oficina IA), que Norlan abre desde su **teléfono o su computadora**:
- Login privado: solo entra él y **quien él le dé acceso** (accesos por persona, revocables).
- Desde la app ve **absolutamente todo lo que hacen sus agentes en vivo**: cómo va el negocio, cuántas ventas, conversaciones, inventario, envíos y cuentas.
- Él es el director/super admin, igual que en la Oficina IA.

## FORMA DE LA APP (aclaración de Norlan, 2026-12-08 00:44, con 2 TikToks de referencia)
- Los videos que mandó: apps móviles reales construidas con Claude Code (React Native + Expo, un solo código para iOS y Android).
- Lo que él quiere, en sus palabras: **una app REAL instalada en el teléfono** — «no quiero web, no quiero nada, quiero la app» — y también descargable en computadora.
- **Distribución PRIVADA**: nada de Play Store ni App Store públicas. Solo para él y para las personas a las que él se la pase (su personal de trabajo).
- Nota técnica registrada: en Android eso es directo (archivo APK que se comparte e instala sin tienda). En iPhone, sin App Store, la vía oficial privada es TestFlight con cuenta de desarrollador de Apple (las versiones caducan cada 90 días); Clau evalúa y propone la ruta.

## La app debe poder CRECER (requisito de Norlan, 2026-12-08)
- Nada de límites fijos cocidos en el diseño: la app trae opciones para **agregar más** cuando Norlan quiera — más tiendas/perfiles (él ya avisó que más adelante agregará más perfiles), más productos, más usuarios con acceso, más agentes.
- Las 5 tiendas son el arranque, no el techo: el semáforo, el inventario compartido, los códigos de tienda (T1, T2, T3…) y el libro deben funcionar igual con 5 que con 15 tiendas.

## Chat de voz del director dentro de la app (pedido de Norlan, 2026-12-08)
- La app trae un **chat de voz con Poly como voz** dentro de la aplicación: Norlan habla y Poly responde como un chat de voz normal, para manejar la agencia hablando.
- Comandos de voz que debe entender: **agregar un producto nuevo al inventario** (nombre, costo y precio de venta) y **registrar un gasto** (por ejemplo, gasolina pagada al driver), y confirmarle cuando quede listo.
- OJO: los datos del ejemplo que hizo en la llamada (una pelota de costo C$250 y venta C$500, y un gasto de C$350 en gasolina) eran **ejemplo de prueba, NO inventario ni gasto real** — no se registran como datos de la agencia.
- Ve las conversaciones y puede entrar a cualquier chat y tomar control.
- **Opción de precios propia**: ÉL pone y acomoda los precios de cada producto cuando quiera. Los precios llegan junto con el inventario, no antes.
- Solo le llegan alertas delicadas (cliente molesto, pedido grande, algo que la IA no resolvió).
- Norlan maneja TODO el dinero y las publicaciones; el sistema no toca dinero.

## Lo que falta de Norlan (insumos pendientes)
1. El número de WhatsApp y un teléfono en Nicaragua con esa SIM (ahí llegan los códigos de WhatsApp). **Dato sacado el 2026-12-08 a pedido de Norlan** de la sesión de WhatsApp Business que él abrió en su PC: **+505 5808 6987**, perfil «Pgoods» («Tu tienda online de confianza en Nicaragua») — es la línea actual de sus vendedoras. Queda registrado para la app; si la activación va sobre este número o sobre uno nuevo lo decide Norlan al activar.
2. Quién es su persona física en Nicaragua y su WhatsApp.
3. El primer inventario (lista de productos con cantidades; foto sirve).
4. Que enseñe cómo se arman las direcciones/envíos (barrios, referencias, zonas driver propio vs. agencia).
5. 2–3 capturas de conversaciones reales donde sus vendedoras actuales cerraron ventas (para aprender el tono).
6. Los nombres de las 5 tiendas nuevas (los perfiles de Facebook se crean con esos nombres).

## Ajustes de Norlan a las técnicas de cierre (2026-12-08, tras revisarlas)

- **Cierre por alternativa con horarios REALES:** «¿Te lo llevo mañana por la tarde?» solo si el driver de esa zona puede a esa hora. Las opciones de día/hora que la vendedora ofrece dependen del driver, el momento y el lugar — no todos los lugares tienen los mismos horarios. La app debe saber las rutas/ventanas de entrega por zona antes de que la vendedora ofrezca una hora.
- **Cierre sin riesgo con las dos vías:** «No pagas nada ahorita» es el argumento base, PERO si el cliente quiere depositar por adelantado, se le deja y se le facilita — no se le bloquea el depósito.
- **Regateo:** la rebaja de hasta el 20% es el TECHO, y se aplica según el caso (lo define el panel/la casa), no automática.
- **«Gracias» + silencio:** responder en el momento con el apartado sin compromiso queda a criterio de Poly (aprobado por Norlan: «es cosa tuya»).

## Funciones nuevas para la app (pedidas por Norlan, 2026-12-08)

1. **Medio de envío en cada pedido:** cada entrega registra POR DÓNDE se envió — **driver propio** o **Cargotrans** (la agencia de envíos que se usa en Nicaragua). Queda en la ficha del pedido y en las cuentas.
2. **Rechazos registrados y contados:** cuando una entrega es rechazada, se registra el rechazo, se lleva la cuenta de cuántos rechazados van (por día/semana/mes) y el pedido rechazado se puede **volver a agendar**.
3. **Factura adjunta a la venta:** acceso para agregar la factura de cada venta, **en foto o escrita** (subir la foto de la factura o capturarla a mano), y que quede guardada con el pedido.
4. **Chatbot por voz del director:** ya documentado arriba (chat de voz con Poly) — Norlan lo reconfirmó en este mismo mensaje: pedir por voz y que se cree automáticamente (productos, gastos, etc.).

## Corrección y funciones nuevas (2026-12-09, dicho por Norlan)

- **CORRECCIÓN — descuentos:** queda SIN EFECTO lo del «regateo hasta 20%» anotado en los ajustes del 2026-12-08. Norlan: «El veinte por ciento nunca te lo dije; no ofrezcas descuentos si yo no lo pongo.» Regla firme: la vendedora NO ofrece ni concede ningún descuento salvo los que Norlan haya puesto en el panel o en una promoción activa definida por él. (El 20% salió de lo observado en los chats de las vendedoras actuales; no es orden de Norlan.) Manual corregido el mismo día.
- **Chat de voz completo en la app:** Norlan — y la persona que él asigne — puede HABLAR con la aplicación igual que habla con Poly: conversación por voz en los dos sentidos, no solo dictar un formulario. La app responde por voz y ejecuta lo pedido (crear productos, registrar gastos, consultar ventas/cuentas). Es la ampliación del «Pídele al panel» ya implementado en texto.
- **Bots con audio:** las vendedoras deben poder RECIBIR los audios de los clientes (ya estaba en el manual) y también MANDAR audios con la voz aprobada. Pendiente de verificar con Clau en la revisión del viernes: si por la API oficial de WhatsApp pueden recibir/hacer llamadas de voz.
- **Sonido de campana por venta (2026-12-09):** cada vez que entra una venta nueva, la app suena una campanita («clin clin», como caja registradora) en el teléfono del director y de quien tenga el panel abierto.
- **Modo pantalla grande / modo TV (2026-12-09, del reel que mandó Norlan de @arthurandbryan — panel de ventas en vivo en una TV — confirmado por él):** vista a pantalla completa para TV o monitor con el contador de dinero del día/semana SUBIENDO en tiempo real, las ventas apareciendo en vivo en una lista (tienda, producto, ciudad, monto) con su campanita, y el mapa de ventas al lado. El panel del director en versión «sala de control».
- **Panel visual — Mapa de ventas de Nicaragua:** mapa interactivo del país (se puede acercar y alejar). OJO (corrección de Norlan, 2026-12-09): usar el mapa REAL de Nicaragua, con su contorno y departamentos correctos — el mockup generado por IA traía un contorno inventado y Norlan lo detectó. Concepto aprobado por él («es correcto»), acabado «más bonito y más digital». Mockup v2 con el mapa real y estilo neón digital APROBADO por Norlan el 2026-12-09 («Sí»); archivo de referencia: agencia-nicaragua/mapa-ventas-mockup-v2.webp en el repo (copia local en ~/workspace/agencia-nicaragua/). Cada venta pone un punto en su ciudad/municipio con el número de ventas de ese lugar encima (un punto con «2» si van dos en León, «5» si van cinco en Managua, etc.). El punto nace **AMARILLO** cuando la venta se hace y pasa a **VERDE** cuando la entrega se completa. Todo en tiempo real. El mapa visible se reinicia cada semana (lunes a domingo) pero los datos quedan guardados. Botón para **descargar la foto del mapa**. Debajo del mapa: la fecha del día y el total de dinero ganado de lunes a domingo (se reinicia cada lunes). Norlan va a mandar una imagen de cómo quiere el acomodo exacto.

## Orden de trabajo Poly + Clau
1. Poly: este diseño + la estructura de datos (inventario compartido, panel de precios, libro contable).
2. Clau (cuando la PC reviva): construir la app tipo Oficina IA con estos agentes.
3. Todo montado y probado en vacío; **activación solo con la orden de Norlan**.
