# Estrategia IFVG de Fede Esses — LEEME

Archivo: `estrategia-ifvg-fede.pine` (Pine Script v6, estrategia para el Strategy Tester).
Implementa el núcleo mecánico del modelo documentado en `reglas-estrategia.md` (§3 y §4).
NO es consejo financiero: es una herramienta para medir si el modelo tiene ventaja o no.

## Cómo pegarla en TradingView

1. Abre TradingView → panel inferior **Pine Editor** → borra lo que haya.
2. Pega todo el contenido de `estrategia-ifvg-fede.pine`.
3. Botón **«Add to chart» / «Añadir al gráfico»**.
4. Abre el **Strategy Tester** (panel inferior) para ver resultados: trades, winrate,
   profit factor, drawdown. Revisa también la pestaña de lista de trades para verificar
   que las entradas tengan sentido (barrido → IFVG → entrada en ventana).

## En qué gráfico correrla

- Símbolo: futuros del Nasdaq — `CME_MINI:NQ1!` (o `MNQ1!` si quieres el micro).
- Temporalidad del gráfico: **1M, 2M o 3M** (la TF del gráfico ES la TF de ejecución:
  ahí se detectan el FVG único y el IFVG; cambia el gráfico y cambia la TF, como hace
  Fede a mano cuando en 1M hay dos FVG).
- Ojo: el historial de 1M en TradingView es limitado según el plan (meses en planes
  básicos; el «deep backtesting» de años requiere plan superior). Si no te alcanza el
  historial en 1M, prueba en 3M, que suele tener más historia disponible.

## Defaults elegidos para las ambigüedades del §6 del documento de reglas

1. **Bias (ambigüedad 1):** proxy mecánico PDCC simétrico — compras solo si la vela
   diaria de ayer cerró **sobre el máximo del día anterior**; ventas solo si cerró
   **bajo el mínimo del día anterior**; si no, no hay bias y no se opera. Filtro extra
   opcional de estructura 4H (cierre 4H sobre/bajo el último swing 4H), **apagado**
   por defecto.
2. **SMT y CISD (ambigüedad 2):** NO obligatorios en la v1. Los inputs existen en el
   grupo «A+ (pendiente)» pero **no tienen efecto** (TODO v2).
3. **Liquidez «relevante» (ambigüedad 3):** piscinas mecánicas = último swing 15M
   confirmado (pivot 5/5), PDH/PDL, extremos de sesión Asia (18:00–00:00 NY) y Londres
   (02:00–05:00 NY), y EQH/EQL de swings 15M consecutivos con tolerancia de
   **10 ticks** (input).
4. **Barrido (ambigüedad 4):** mecha que perfora la piscina y **cierre de vuelta
   dentro** en la misma vela. El FVG único se busca en las **15 velas** anteriores al
   barrido (input) y no debe haber sido invalidado antes del barrido. Espera máxima
   del IFVG tras el barrido: **3 velas** (input ampliable), contando la del barrido.
   Gatillo IFVG = cierre de la vela **más allá del borde lejano** del FVG (no se
   exige que la apertura esté dentro del gap).
5. **RR mínimo (ambigüedad 5):** Fede no fija uno → la v1 **no filtra por RR**; si no
   existe piscina contraria válida, el TP cae al respaldo de **RR 1.5** (input).
6. **SL (ambigüedad 6):** default **«Swing»** = el más profundo entre el último swing
   confirmado de la TF de ejecución y el extremo del barrido (en compras, el mínimo
   de ambos), más buffer de 2 ticks. Alternativa por input: extremo de la vela que
   crea el IFVG. Si el SL «Swing» quedara del lado equivocado de la entrada, la
   estrategia cae sola a la vela del IFVG.
7. **TP (ambigüedad 7):** la piscina contraria **más cercana por precio** entre
   {swing 15M contrario, EQH/EQL, PDH/PDL, extremo Asia, extremo Londres}.
8. **Excepción del lunch (ambigüedad 8):** desactivada. Entradas **solo 09:30–11:00**
   (hora NY, input de sesión y de zona horaria).
9. **Noticias (ambigüedad 9):** NO implementado — Pine no trae calendario económico.
   Los días de CPI/FOMC quedan dentro del backtest (sesgo a tener en cuenta al
   leer los resultados).
10. **Break-even (ambigüedad 10):** versión del curso escrito — mover el SL a la
    entrada al llegar a **1:1** (input desactivable).
11. **Gestión (ambigüedad 11):** manda el plan del video 2026 — **máx. 2 trades/día**,
    1 posición a la vez. El 0.5% de riesgo NO se calcula dinámicamente: el tamaño es
    **contratos fijos** por input (default 1). Comisión por defecto 2.5 USD por
    contrato por lado y slippage 2 ticks (ambos editables en los inputs de la
    estrategia).
12. **MMXM / Quarterly Theory (ambigüedad 12):** fuera de la v1.

## Qué quedó fuera de la v1

- **SMT** (divergencia NQ/ES) y **CISD** como filtros del setup A+.
- **Filtro de noticias** rojas (CPI, PPI, FOMC).
- **Entrada alternativa por retesteo** (segundo IFVG, §3.15) y **parciales**.
- **Escalado automático de temporalidad** si hay 2 FVG: en la v1, si en tu TF hay
  dos FVG en el desplazamiento, simplemente no hay setup; prueba 2M/3M a mano.
- **POI / Order Blocks** como paso separado: en el núcleo mecánico, el propio FVG
  único hace de POI.

## Limitaciones importantes del backtest

- `process_orders_on_close=true`: entradas y salidas se procesan **al cierre de la
  vela** (así la entrada coincide con el cierre que crea el IFVG, como manda el
  modelo). En 1M la aproximación es razonable, pero un stop «tocado» intravela se
  refleja al cierre de esa vela, no tick a tick.
- El bias PDCC es una simplificación mecánica del análisis multi-temporalidad de
  Fede: los resultados miden **esta versión codificada**, no su operativa discrecional.
- Sin filtro de noticias, algunos trades caen en días/horas que él no operaría.
