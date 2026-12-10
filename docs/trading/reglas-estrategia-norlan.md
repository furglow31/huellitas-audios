# Especificación de reglas — Estrategia propia de Norlan Padilla

**Propósito:** codificar su operativa en Pine Script (estrategia, no bot en vivo) y backtestearla en TradingView igual que se hizo con la de Fede Esses (NQ/ES/XAUUSD, varios años, % de aciertos, profit neto y drawdown máximo deciden).

**Estado:** BORRADOR INCOMPLETO. Las fuentes documentan el *qué* (conceptos y contexto) pero no el *cómo mecánico* (gatillo exacto, stop, target, temporalidades de ejecución). Lo que no está en las fuentes NO se inventó: va a la lista de preguntas al final.

**Marcas usadas:**
- **[DOCUMENTADA]** — está en una fuente escrita, citada.
- **[DICHO POR NORLAN 2026-12-10]** — fuente primaria, dicho por él en el chat.
- **[INFERIDA]** — deducción razonable de las fuentes, NO confirmada por él.
- **[SIN DOCUMENTAR]** — necesario para codificar y ausente de toda fuente.

## Fuentes revisadas

1. Documento «Todo sobre mí» (2026-12-04), confirmado por Norlan — copia local: `~/workspace/your_files/resumen-completo-norlan-para-claude.md`, sección 4 (Trading).
2. `MEMORY.md` L6 y L48 (perfil promovido del mismo documento + corrección de sesiones del 2026-11-30).
3. Notas diarias `~/memory/2026-11-30.md`, `2026-12-04.md`, `2026-12-09.md`, `2026-12-10.md`.
4. Workspace: no existe ningún Pine Script propio de Norlan guardado (solo el de Fede en `~/workspace/trading-estrategia-fede-esses/`); su guion de video guía de fondeo (9 partes) no está como archivo en el workspace. Su journal web solo registra «Setup / Estrategia» como campo libre (ejemplos: «Ruptura, Pullback, Liquidez…»), sin reglas escritas.

---

## 1. Contexto operativo

| # | Regla / dato | Marca | Fuente |
|---|---|---|---|
| C1 | Opera futuros desde el 2025-11-05. | DOCUMENTADA | «Todo sobre mí» §4 |
| C2 | Instrumentos: NQ (Nasdaq), ES, XAUUSD (oro) y también Dow Jones. | DOCUMENTADA | «Todo sobre mí» §4; MEMORY.md L48 |
| C3 | Cuentas: 7 fondeadas (Apex 2×25K + 3×50K; Lucid 1×25K LucidFlex + 1×50K) + 1 personal. | DOCUMENTADA | «Todo sobre mí» §4 |
| C4 | Opera con copy trading en Tradovate, grupo «Dinero», para replicar en varias cuentas a la vez. | DOCUMENTADA | «Todo sobre mí» §4 |
| C5 | Ciclo de lunes a viernes buscando el umbral de retiro y payout semanal. | DOCUMENTADA | «Todo sobre mí» §4 |
| C6 | Herramientas propias ya hechas por él: indicadores Pine Script v6 (Ondas de Elliott, backtesting BOS/FVG/Fibonacci) y PDF «Gestión de Riesgo y Operaciones» para XAUUSD, NAS100 y otros (el PDF no está en el workspace). | DOCUMENTADA | «Todo sobre mí» §4 |
| C7 | Formación: JIFU (inicios), «Aprendamos a Analizar» (análisis en temporalidades grandes) y Fede S. en YouTube (IFVG/ICT). | DOCUMENTADA | «Todo sobre mí» §4 |

## 2. Sesiones y horarios

| # | Regla | Marca | Fuente |
|---|---|---|---|
| S1 | Opera las **tres sesiones**: Asia, Londres y Nueva York. | DOCUMENTADA | Corrección suya del 2026-11-30 (MEMORY.md L48) |
| S2 | Mayormente **Asia**; Londres lo opera cuando está desocupado a medianoche; Nueva York también. | DOCUMENTADA | MEMORY.md L48 |
| S3 | Ventana horaria exacta por sesión (hora de inicio/fin de búsqueda de entradas, killzones) | **SIN DOCUMENTAR** | — |
| S4 | Filtro de noticias (CPI/FOMC/NFP: ¿no opera, opera antes/después?) | **SIN DOCUMENTAR** | — |

## 3. Temporalidades

| # | Regla | Marca | Fuente |
|---|---|---|---|
| T1 | Fibonacci se usa **solo en temporalidades altas**, según la estructura. | DOCUMENTADA | «Todo sobre mí» §4 |
| T2 | Su formación de análisis («Aprendamos a Analizar») es en temporalidades grandes. | DOCUMENTADA | «Todo sobre mí» §4 |
| T3 | Temporalidad(es) concreta(s) de análisis (W/D/4H/1H…) | **SIN DOCUMENTAR** | — |
| T4 | Temporalidad de ejecución (1M/2M/3M/5M/15M) | **SIN DOCUMENTAR** | — |

## 4. Bias / dirección

| # | Regla | Marca | Fuente |
|---|---|---|---|
| B1 | La dirección se define por **estructura de mercado** (BOS: ruptura de estructura). | DOCUMENTADA (concepto) | «Todo sobre mí» §4 |
| B2 | Definición mecánica del BOS que él usa (¿cierre de vela o mecha? ¿swing de qué tamaño? ¿en qué temporalidad manda el bias?) | **SIN DOCUMENTAR** | — |
| B3 | No operar contra el bias | **INFERIDA** (es la lectura estándar de «estructura de mercado» + ICT; él no lo ha dicho con esas palabras) | — |

## 5. Zona clave y señal de entrada

| # | Regla | Marca | Fuente |
|---|---|---|---|
| E1 | Las entradas usan conceptos **IFVG e ICT** sobre la estructura (BOS/FVG). | DOCUMENTADA (concepto) | «Todo sobre mí» §4 |
| E2 | **Su zona clave es el FVG que coincide con el nivel Fibonacci 61.8** («FVG al 61.8»). | **DICHO POR NORLAN 2026-12-10 01:15** | Chat, fuente primaria |
| E3 | Relación con las fuentes previas: el Fibonacci ya estaba documentado en su operativa («solo en temporalidades altas», T1); lo nuevo es la **confluencia exacta FVG + 61.8** como zona de entrada, que no aparecía escrita en ninguna fuente anterior. | DOCUMENTADA + DICHO POR NORLAN | «Todo sobre mí» §4 + chat 2026-12-10 |
| E4 | Mira **ICT y también order flow** como parte de su operativa. | **DICHO POR NORLAN 2026-12-10 01:15** | Chat, fuente primaria |
| E5 | Explora CVD y Volume Profile (en exploración, no confirmado como filtro fijo). | DOCUMENTADA | «Todo sobre mí» §4 |
| E6 | «Regla de los 3 movimientos»: la usa y la nombra como parte de su estrategia. **Su definición mecánica NO está en ninguna fuente.** | DOCUMENTADA (que existe) / **SIN DOCUMENTAR** (qué significa) | «Todo sobre mí» §4 |
| E7 | Gatillo exacto de entrada (¿al llegar el precio al FVG en el 61.8? ¿espera IFVG/confirmación en temporalidad menor? ¿orden límite en la zona o entrada a mercado?) | **SIN DOCUMENTAR** | — |
| E8 | Papel mecánico del order flow en la entrada (¿confirma, filtra o solo contexto?) — ojo: Pine Script no tiene order flow real; a lo sumo se aproxima con CVD | **SIN DOCUMENTAR** | — |

## 6. Stop loss

| # | Regla | Marca | Fuente |
|---|---|---|---|
| SL1 | **Nunca dejar un trade sin stop loss.** Lección del 2026-09-16: un día cayó de $1,285 a ~$262 por un trade sin stop. | DOCUMENTADA | «Todo sobre mí» §4 |
| SL2 | Ubicación exacta del stop (¿detrás del swing? ¿detrás del FVG? ¿puntos fijos por instrumento?) | **SIN DOCUMENTAR** | — |
| SL3 | Break-even (¿mueve el stop a entrada? ¿a qué distancia o tras qué objetivo?) | **SIN DOCUMENTAR** | — |
| SL4 | Freno de plataforma acordado en principio el 2026-12-09: límite de pérdida diaria personal de **−$300 en Tradovate** por cuenta (mitad del DLL de $600 de la Lucid 25K). Acordado en principio, **aún no configurado**; es gestión de cuenta, no parte del setup. | DOCUMENTADA (conversación 2026-12-09) | Memoria 2026-12-09/10 |

## 7. Target / salida

| # | Regla | Marca | Fuente |
|---|---|---|---|
| TP1 | Objetivo de la operación (¿liquidez opuesta? ¿siguiente nivel de Fibonacci? ¿RR fijo?) | **SIN DOCUMENTAR** | — |
| TP2 | Parciales (¿cierra por partes o todo de una?) | **SIN DOCUMENTAR** | — |
| TP3 | Meta diaria de retiro corto plazo conversada el 2026-12-10: +$100 a +$150 y cerrar (es el mínimo de «día rentable» de LucidFlex 25K: $100). Es meta de gestión para payout, no target del setup. | DOCUMENTADA (conversación 2026-12-10) | Memoria 2026-12-10 |

## 8. Gestión y riesgo

| # | Regla | Marca | Fuente |
|---|---|---|---|
| G1 | Riesgo por trade (% de la cuenta o $ fijos) | **SIN DOCUMENTAR** | — |
| G2 | Tamaño de posición (n.º de contratos/minis/micros por instrumento y por tamaño de cuenta) | **SIN DOCUMENTAR** | — |
| G3 | Máximo de trades por día de su estrategia (el «1 bueno, máx. 2» del 2026-12-10 fue propuesta de Poly dentro del plan de retiro, no una regla suya documentada) | **SIN DOCUMENTAR** | — |
| G4 | Regla de consistencia de las fondeadoras que él respeta: ningún día puede ser más del 50% de la ganancia total (condiciona cómo reparte las ganancias entre días). | DOCUMENTADA | «Todo sobre mí» §4 |
| G5 | Conoce y respeta trailing drawdown, umbral de seguridad y reglas de payout de cada firma antes de operar. | DOCUMENTADA | «Todo sobre mí» §4 |
| G6 | Contexto LucidFlex (reglas de la firma, no de su estrategia): DLL $600 en la 25K; payout exige 5 días rentables por ciclo (mín. $100/día en 25K, $150 en 50K). | DOCUMENTADA | Memoria 2026-12-09 |

---

## 9. Qué NO se puede codificar tal cual (límites honestos)

- **Order flow real (E4):** TradingView/Pine no tiene order flow de futuros en tiempo real comparable al que él mira; solo cabe una aproximación (CVD), y hay que decidir con él si entra como filtro o se omite en la v1 (igual que SMT/CISD se omitieron en la v1 de Fede).
- **Copy trading «Dinero» (C4):** es ejecución/replicación entre cuentas, no parte de la señal; el backtest se hace sobre una sola cuenta.
- **Ondas de Elliott (C6):** las usa en sus indicadores, pero ninguna fuente lo pone como parte del setup de entrada; no se incluye sin que él lo confirme.

## 9.5 ✅ Respuestas de Norlan (2026-12-10 01:31, fuente primaria — cierran la especificación)

1. **Regla de los 3 movimientos = CONTEXTO** (no es condición de entrada).
2. **El Fibonacci del 61.8 se mide sobre EL IMPULSO** (el tramo impulsivo).
3. **Entrada:** entra cuando el precio llega a la zona (FVG en el 61.8) y lo trabaja
   también en minutos (temporalidades de minutos). [Interpretación de Poly de su
   dictado «Entro pero también lo hago en minutos»; corregible al ver resultados.]
4. **Stop: DETRÁS** — detrás del swing/FVG que originó el movimiento.
5. **Target: la siguiente onda, o sea el SEGUNDO MOVIMIENTO** de la estructura.
6. **Temporalidades:** análisis en todas; para el backtest, todas las de la corrida
   de Fede (1, 2, 3, 5, 10 y 15 min).
7. **Tamaño: 1 contrato** — 1 en micro (MNQ) y 1 en mini (NQ), según la cuenta.
8. **Tendencia: la mira en TODAS las temporalidades** (alineación de tendencia 
   multi-temporalidad como parte del contexto/bias). [DICHO POR NORLAN 2026-12-10 01:32]

## 10. ❓ Preguntas que SOLO Norlan puede responder (para cerrar la especificación)

1. **La «regla de los 3 movimientos»:** ¿qué significa exactamente en mecánica? (¿contar 3 impulsos/retrocesos, 3 velas, 3 barridos…?) ¿Es condición de entrada, de contexto o de salida?
2. **El Fibonacci del 61.8:** ¿sobre qué tramo se mide? (¿el swing/impulso del día, el rango de la sesión anterior, un swing de temporalidad alta?) ¿Y en qué temporalidad se traza, si el Fibo es «solo en temporalidades altas» pero el FVG de entrada suele ser de temporalidad baja?
3. **El FVG válido:** ¿qué FVG cuenta? (¿el que se forma tras el BOS? ¿de qué temporalidad? ¿tiene que estar sin mitigar?)
4. **El gatillo:** cuando el precio llega al FVG en el 61.8, ¿entras de una (orden límite) o esperas confirmación (IFVG, ruptura menor, order flow) y en qué temporalidad la buscas?
5. **El stop:** ¿dónde va exactamente? (¿detrás del swing que originó el movimiento, detrás del FVG, o X puntos según el instrumento?)
6. **El target:** ¿a qué apuntas? (¿la liquidez del otro lado, el siguiente nivel Fibo, un RR fijo como 1:2?) ¿Cierras todo ahí o por parciales? ¿Mueves a break-even en algún punto?
7. **Temporalidad de ejecución:** ¿en cuál ejecutas (1M, 2M, 3M, 5M, 15M)? ¿Y en cuáles haces el análisis/bias?
8. **Horarios:** dentro de Asia/Londres/Nueva York, ¿en qué ventanas buscas entradas y en cuáles no (noticias, apertura)?
9. **Riesgo:** ¿cuánto arriesgas por trade (en $ o %) y cuántos contratos usas por instrumento/cuenta?
10. **Order flow:** en tu entrada, ¿el order flow confirma o solo lo miras de contexto? Si confirma, ¿qué tiene que mostrar para que entres o te quedes fuera?
11. **Instrumento principal del backtest:** ¿probamos primero en NQ (como con Fede) o tu setup rinde distinto por instrumento (oro/Dow)?

---
*Preparado por Poly — 2026-12-10. Nada de lo marcado SIN DOCUMENTAR fue rellenado por inferencia: la especificación se cierra con las respuestas de Norlan a la sección 10.*
