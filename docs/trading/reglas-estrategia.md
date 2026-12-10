# Estrategia de Ema Trader (Emanuel Pérez, @ematrader_) — reglas extraídas

Investigación hecha el 2026-12-10. Prioridad: fuentes primarias donde ÉL explica
su método (sus reels/carruseles de Instagram, clips y episodios del podcast
TradersHub donde es invitado). Lo que viene de resúmenes automáticos de terceros
va marcado como tal. Lo que ninguna fuente dice va como «no especificado».

## Quién es

Emanuel Pérez, trader argentino de futuros (vive en Buenos Aires), ~91–95K
seguidores en Instagram, cuenta verificada. Bio: «Trader de futuros · Nasdaq.
Trading sin Velas: opciones + order flow. Sin señales. Con proceso.» Creador de
la comunidad The Trading Game y de la plataforma TTG Trader. Opera cuentas de
fondeo (llegó a gestionar 23; el episodio de TradersHub de oct-2026 trata de
eso) y cuenta personal. Antes operaba con precio/velas (etapa ICT, ver su reel
«Cómo se siente cambiarse de ICT a Order Flow & Gamma»); su modelo actual es
order flow + data de opciones. Track record público en Darwinex según él mismo.

## Resumen del modelo en 5 líneas

1. No opera velas: opera order flow con contexto de data de opciones (GEX/gamma)
   en futuros del Nasdaq (NQ; también mira niveles de ES).
2. Antes de operar analiza el posicionamiento en opciones: la gamma dice CÓMO
   se puede mover el precio (acelerar/frenar en niveles), nunca la dirección.
3. La dirección sale del precio y el flujo: cierre de vela de 5 minutos sobre
   el VWAP = buscar compras; bajo el VWAP = buscar ventas.
4. La entrada exige confirmación del delta en 1 minuto a favor, y que la data
   de derivados no contradiga (no vende «a ciegas» si la data es alcista).
5. Una sola operación al día, con plan cerrado de antemano: stop fijo sin
   moverlo por impulso, objetivo 1 mueve el stop a break-even y el objetivo 2
   es el take profit.

## Reglas numeradas

### Instrumentos y mercado
1. Instrumento principal: futuros del **Nasdaq (NQ)**. También mira niveles en
   **ES** (su sesión de Prop Trader Fest: «qué niveles mira en ES y NQ»).
   Además opera fondeo en CFD (tendencia que comenta en el episodio), pero su
   operativa pública y sus vivos son futuros. [primaria: bio, posts y promos
   de sus sesiones]
2. Opera en vivo de lunes a viernes con su comunidad privada de Discord; sus
   participaciones en sesiones en vivo son en la **sesión de Nueva York**
   (p. ej. Especial Latam a las 14:30 UTC). Ventana horaria exacta de entrada:
   **no especificada**. [primaria]

### Contexto / bias (la «capa oculta»)
3. Antes de tocar una operación lee el contexto: order flow + data de opciones
   (GEX) + contexto de mercado. «Operar sin contexto es jugar con los ojos
   cerrados.» [primaria: caption de su post]
4. El GEX/gamma NO da dirección: estima cómo tendrían que cubrirse los dealers;
   con GEX negativo la cobertura tiende a ir en la misma dirección del precio
   (acelera caídas Y subidas). «La gamma te dice cómo se podría mover el
   precio, no hacia dónde. La dirección la buscas en el flujo y en el precio.»
   [primaria: caption de su reel sobre GEX negativo]
5. Error #1 según él: ir directo al GEX y concluir «muchas calls → sube». Antes
   hay que entender qué parte del volumen de opciones es cobertura real y cómo
   se conecta con el precio del futuro. No opera opciones: usa su data para
   decidir en futuros. [primaria: caption de su reel «error #1»]
6. La data de opciones aporta niveles de reacción (donde el precio puede
   frenar o acelerar por el posicionamiento) y permite trabajar con stops más
   ajustados. [primaria: captions de sus reels del intensivo]
7. Filtro de alineación: no entra contra la data. En el clip de TradersHub lo
   dice así: tras analizar la data de derivados, no vendería «a ciegas» si la
   data es alcista. [primaria: él hablando en el clip; texto vía resumen
   automático del reel]

### Señal de entrada (la parte mecánica que él mismo enunció)
8. Indicador central: **VWAP** (de sesión; anclaje exacto no especificado).
   Herramientas que él mismo declara usar: volumen, **CVD**, VWAP y delta.
   [primaria: su reel de preguntas sobre indicadores, 2026-01-10]
9. Dirección por el precio vs. VWAP en **5 minutos**: si el precio **cierra por
   encima del VWAP** en el gráfico de 5 minutos → buscar compras; si **cierra
   por debajo** → buscar ventas. [primaria: él en clip de TradersHub ep. #79]
10. Confirmación obligatoria: el **delta en 1 minuto** debe confirmar a favor
    (delta comprador para compras, vendedor para ventas) en el momento del
    cierre de 5 minutos. Sin confirmación del delta, no hay entrada.
    [primaria: él en el mismo clip]
11. Resumen de su señal en sus palabras (vía resumen del clip): «Si el precio
    cierra por encima del VWAP en 5 minutos y el delta de 1 minuto confirma a
    favor, compro; si cierra por debajo y el delta confirma, vendo.»
12. Filtro de noticias: **no especificado** en las fuentes revisadas.

### Stop loss
13. El stop se define ANTES de entrar y **no se mueve por impulso** ni se cierra
    la operación por miedo: la operación es un «ticket sellado» cuyas
    condiciones se fijan al entrar. [primaria: su carrusel «parley», 2026-06-23]
14. Ubicación/distancia exacta del stop inicial: **no especificada**. Lo único
    dicho: la data de opciones le permite «trabajar con un stop más ajustado»
    (stops apoyados en niveles de la data). [primaria: caption]
15. En el episodio #79 hay una sección «Cómo calcula el riesgo para sobrevivir
    a las pérdidas» (min. 32:10), pero su contenido no está disponible en
    texto; el % de riesgo por trade queda **no especificado**.

### Take profit y gestión de la posición
16. Estructura de **dos objetivos**: al llegar al **objetivo 1**, mueve el stop
    a **break-even** (en su metáfora, «recuperas tu apuesta»); el **objetivo 2
    es el take profit**, donde cobra la ganancia. Si tras el objetivo 1 el
    precio se devuelve, no pierde: estaba en el plan. [primaria: carrusel
    «parley», confirmado leyendo el propio carrusel]
17. Dónde se colocan el objetivo 1 y el objetivo 2 (niveles gamma, liquidez,
    ratio fijo): **no especificado**.
18. Cierres parciales en el objetivo 1: **no especificado** (el carrusel habla
    de mover el stop a break-even en el objetivo 1, no de vender una parte).
19. **Una sola operación al día.** Es un rasgo central de su operativa: el
    episodio #79 le dedica una sección («Por qué realiza una sola operación al
    día», min. 5:26) y su filosofía pública es «menos entradas, más intención».
    Máximo de trades/día = 1. [primaria: títulos de sección del episodio +
    sus posts]
20. Gestión del riesgo consistente y basada en estadísticas/journal: decide con
    sus números y no cambia la estrategia en rachas malas. % diario máximo,
    límite de pérdida diaria y tamaño de posición: **no especificados**.
    [primaria: descripción del episodio #79, redactada por TradersHub]

### Lo que NO es su estrategia (para no contaminar la extracción)
- El clip viral de TradersHub «la estrategia más fácil» (marcar dos máximos y
  dos mínimos de 15M en el Nasdaq + VWAP + sesión de Londres) es de **Franklin
  Araujo** (episodio #72), NO de Ema. No usar.
- Los capítulos «Power of 3 / las 3 confirmaciones / entradas en Forex» que un
  listado de Audible muestra junto a sus hashtags pertenecen a otro episodio
  del mismo podcast (la mezcla del listado los yuxtapone); no hay evidencia de
  que sean suyos. No usar.
- Su intensivo gratuito «La capa oculta» (YouTube/TTG Trader, desde
  2026-11-30, 2 clases por día) enseña a INTERPRETAR la data de opciones
  (GEX/gamma, griegas, vencimientos, footprint); él mismo aclara que **no** es
  un curso para copiar su estrategia de order flow. Es la capa de contexto de
  la regla 3–7, no la señal de entrada.

## Fuentes

Primarias (él hablando/escribiendo):
- Su perfil de Instagram: https://www.instagram.com/ematrader_
- Clip de TradersHub con su estrategia VWAP + delta (reel del podcast,
  2026-11-07): https://www.instagram.com/reel/Dfc1DNIEiBp/
- Episodio TradersHub #79 «Entré en mi Peor Racha de Trading (Y Seguí con la
  misma Estrategia)», 2026-10-27 — timestamps: 05:26 una operación al día,
  11:35 su estrategia y cómo ejecuta las entradas, 32:10 cómo calcula el
  riesgo, 42:32 cómo analiza el mercado antes de operar, 46:17 order flow,
  delta y gamma: https://www.audible.com/podcast/Entre-en-mi-Peor-Racha-de-Trading-Y-Segui-con-la-misma-Estrategia-Emanuel-Perez/B0HNT6W9JJ
- Carrusel «operar es como sellar un parley» (gestión: stop fijo, BE en
  objetivo 1, TP en objetivo 2), 2025-06-23:
  https://www.instagram.com/p/DLQulULxm3B/
- Su reel sobre indicadores (usa CVD, VWAP, delta, volumen), 2026-01-10:
  https://www.instagram.com/reel/DTV9CackcqE/
- Su reel «GEX negativo NO significa que el mercado vaya a caer»:
  https://www.instagram.com/reel/DgN8uhdSLAA/
- Su reel «El error #1 al empezar a usar la data de opciones: ir directo al
  GEX»: https://www.instagram.com/reel/DgQa-BdyNpM/
- Sus reels del intensivo «La capa oculta» (contexto, niveles de reacción,
  stop más ajustado): https://www.instagram.com/reel/DgYbZBZSdf9/ y
  https://www.instagram.com/reel/DgX53DuRsyJ/ y
  https://www.instagram.com/reel/DgYarueSPt1/
- Su reel «Cómo se siente cambiarse de ICT a Order Flow & Gamma»:
  https://www.instagram.com/reel/Dgur0XByQRc/
- Su post «Operar sin contexto es jugar con los ojos cerrados» (order flow +
  GEX antes de operar): https://www.instagram.com/p/DgihmZGoF6a/

De terceros (promos/resúmenes, solo como apoyo):
- Promo de su sesión en Prop Trader Fest (gamma y niveles en ES y NQ):
  https://www.facebook.com/proptraderedge.es/posts/pfbid02oNwkQyvYCC1Hs6eLv679gMwTVY3Sm2Qm5Ps1QuXydPbFTiroXfU53CvPmYJV5h4gl
- Especial Latam / sesión de Nueva York (él con order flow y option flow en
  futuros del Nasdaq, 14:30 UTC): https://www.instagram.com/p/Df1wbYZCEpO/
- Listado de episodios de TradersHub en Audible:
  https://www.audible.com/podcast/TradersHub/episodes/B0GRD9866Z

Nota: su canal de YouTube se llama «Ema Trader» (él lo muestra en pantalla en
sus reels del 2026-11-30); las clases del intensivo también viven en la
plataforma TTG Trader. La transcripción completa del episodio #79 no está
disponible en texto abierto; de ahí varios «no especificado».

## Nota de codificabilidad (para el Pine Script)

Estimación: **~40% mecánico codificable** tal cual; el resto es contexto
discrecional o datos que Pine no tiene.

Codificable directo en Pine:
- VWAP de sesión y el cierre de la vela de 5M por encima/debajo (reglas 8–9).
- La confirmación de delta de 1M SOLO como aproximación: Pine no accede al
  delta real de order flow (bid/ask) como ATAS/DeepCharts; se puede aproximar
  con delta por vela usando volumen y dirección de la vela de 1M, o con CVD
  aproximado por volumen alcista/bajista intrabara. El resultado del backtest
  dependerá de esa aproximación — hay que declararlo en el LEEME.
- Máximo 1 trade/día (regla 19) y break-even al tocar objetivo 1 (regla 16),
  una vez se definan los objetivos.

NO codificable en Pine (sin fuente de datos externa):
- El filtro de data de opciones/GEX (reglas 3–7): TradingView no trae
  posicionamiento de opciones ni GEX del NQ/ES en Pine. Sin ese filtro, el
  backtest prueba solo el esqueleto VWAP+delta, no su estrategia completa.

Ambigüedades que hay que resolver antes o asumir con un default declarado:
1. VWAP: ¿anclado a la sesión de NY (9:30 ET) o al día completo (globex)?
2. «Delta de 1 minuto confirma»: ¿signo del delta de la última vela de 1M,
   delta acumulado de la vela de 5M, o pendiente del CVD?
3. ¿Umbral mínimo de delta o basta el signo?
4. Entrada: ¿al cierre de la vela de 5M (mercado) o en la apertura siguiente?
5. ¿Se exige que el cierre de 5M sea el PRIMERO sobre/bajo el VWAP (cruce) o
   vale cualquier cierre del lado correcto?
6. Stop inicial: sin regla pública. Default posible: extremo de la vela de
   señal de 5M o un nivel gamma (no disponible) — hay que elegir proxy.
7. Objetivos 1 y 2: sin regla pública. Proxies posibles: ratio R fijo (1:1 y
   1:2), bandas del VWAP, o liquidez opuesta — ninguno es «su» regla.
8. ¿En el objetivo 1 se cierra parcial además de mover a break-even? No dicho.
9. Riesgo por trade y tamaño: no especificados (para el backtest se puede
   usar contratos fijos, como se hizo con Fede).
10. Ventana horaria: opera la sesión de NY, pero la hora de corte exacta no
    está publicada.
11. Filtro de noticias (CPI/FOMC): no especificado; Pine no tiene calendario,
    igual que pasó con Fede.
12. Instrumento del backtest: NQ es su mercado; ES aparece como mercado de
    niveles, no confirmado como instrumento operado con esta señal.
