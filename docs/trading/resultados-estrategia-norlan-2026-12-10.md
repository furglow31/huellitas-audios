# Backtest — Estrategia Norlan v1 (2026-12-10)

Archivos: docs/trading/estrategia-norlan.pine (backtest) y docs/trading/indicador-norlan.pine (señales).
Reglas (respuestas de Norlan): tendencia alineada en todas las temporalidades (EMA50 en la del gráfico, 15m, 1H, 4H y D) → BOS → FVG dentro de la zona Fibo 0.5–0.705 del impulso (el más cercano al 61.8) → entrada al regresar el precio a esa zona → SL detrás del origen del impulso (100%) → TP = segundo movimiento (mismo tamaño del impulso). 24 horas, máx. 2 trades/día, 1 contrato, sin break-even. Fuera: 3 movimientos (contexto) y order flow (no existe en Pine).
Plan Essential: historial limitado. Sin comisión, slippage 2 ticks.

| TF | Rango | NQ1! (1 mini, $20/pt): trades / aciertos / PF / resultado / caída máx. | ORO XAUUSD (≈1 GC, ×100): trades / aciertos / PF / resultado |
|---|---|---|---|
| 1m | 29 nov–10 dic | 12 / 75% / 3.17 / +5,200 / 1,135 | 7 / 71% / 1.73 / +1,283 |
| 2m | 15 nov–10 dic | 22 / 59% / 1.52 / +8,430 / 7,200 | 21 / 48% / 1.05 / +524 |
| 3m | 8 nov–10 dic | 24 / 54% / 1.17 / +5,120 / 11,620 | 23 / 57% / 2.76 / +15,446 |
| 5m | 18 oct–10 dic | 35 / 43% / 0.72 / −18,575 / 29,615 | 39 / 56% / 1.40 / +11,475 |
| 10m | 30 ago–10 dic | 31 / 58% / 1.89 / +46,450 / 30,990 | 47 / 40% / 0.63 / −23,781 |
| 15m | 30 jun–10 dic | 44 / 57% / 1.84 / +68,145 / 27,030 | 63 / 44% / 0.75 / −25,522 |

Ojo: con 1 mini las caídas máximas (hasta ~$31K) superan una cuenta de 25K/50K. En micro (MNQ) todo se divide entre 10.
