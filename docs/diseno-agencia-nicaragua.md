# Agencia Nicaragua — Diseño completo (para Poly + Clau)

**Estado:** diseño aprobado por Norlan el 2026-12-07 (video explicativo de 52 s entregado y aprobado: ~/workspace/your_files/agencia-nicaragua-video.mp4).
**Orden de Norlan:** montar TODO esta semana (semana del 2026-12-08) pero **NO activar nada**. Queda armado y en espera hasta que él diga que funcione.
**Importancia:** proyecto grande para Norlan, le representa mucho. Regla CERO ERRORES: doble verificación Poly + Clau antes de dar cualquier paso por listo.

## Qué es
Una oficina de agentes de IA (tipo la Oficina IA que ya funciona) pero como **agencia de ventas para las tiendas NUEVAS de Nicaragua** de Norlan. Él es el director.

## El modelo de negocio (tal como lo definió Norlan)
- **5 tiendas nuevas**, cada una es un **Facebook REAL (perfil, NO página)**, con nombre distinto (el nombre de la tienda). Desde esos perfiles se corren las promociones de Meta.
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

## Panel del director (Norlan)
- Ve las conversaciones y puede entrar a cualquier chat y tomar control.
- **Opción de precios propia**: ÉL pone y acomoda los precios de cada producto cuando quiera. Los precios llegan junto con el inventario, no antes.
- Solo le llegan alertas delicadas (cliente molesto, pedido grande, algo que la IA no resolvió).
- Norlan maneja TODO el dinero y las publicaciones; el sistema no toca dinero.

## Lo que falta de Norlan (insumos pendientes)
1. El número nuevo (+505 sugerido) y un teléfono en Nicaragua con esa SIM (ahí llegan los códigos de WhatsApp).
2. Quién es su persona física en Nicaragua y su WhatsApp.
3. El primer inventario (lista de productos con cantidades; foto sirve).
4. Que enseñe cómo se arman las direcciones/envíos (barrios, referencias, zonas driver propio vs. agencia).
5. 2–3 capturas de conversaciones reales donde sus vendedoras actuales cerraron ventas (para aprender el tono).
6. Los nombres de las 5 tiendas nuevas (los perfiles de Facebook se crean con esos nombres).

## Orden de trabajo Poly + Clau
1. Poly: este diseño + la estructura de datos (inventario compartido, panel de precios, libro contable).
2. Clau (cuando la PC reviva): construir la app tipo Oficina IA con estos agentes.
3. Todo montado y probado en vacío; **activación solo con la orden de Norlan**.
