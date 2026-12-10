# Backtest — Norlan v3.2 (2026-12-10, parcial)

La v3.2 es la v3.1 con dos cambios que salen de las capturas: RR mínimo 3 y stop a break-even al llegar a 1R. NQ1!, 1 mini, sin comisión.

## Con break-even a 1R y RR 3 (modo Ruptura + retroceso)

| TF | v3.2 | v3.1 (RR 2, sin break-even) |
|---|---|---|
| 1m | +3,425 · PF 1.34 · 18% · 44 tr | +12,210 · PF 1.89 |
| 2m | −4,485 · PF 0.85 · 13% | −2,880 · PF 0.93 |
| 5m | −5,655 · PF 0.83 · 7% · 70 tr | +16,685 · PF 1.34 |
| 15m | +8,490 · PF 1.14 · 16% | +22,905 · PF 1.31 |

El break-even a 1R empeora todo. Muchas operaciones vuelven a la entrada, se cierran en cero y no llegan al target.

## Solo RR 3, sin break-even (modo Ruptura + retroceso)

| TF | v3.2 sin BE | v3.1 |
|---|---|---|
| 15m | **+27,630 · PF 1.36 · 27% · 62 tr** (caída 22,695) | +22,905 · PF 1.31 |

Con RR 3 mejora frente a RR 2.

## Pendiente

Se cerró el navegador antes de terminar. Faltan:
- RR 3 sin break-even en el resto de temporalidades y modos.
- Probar el break-even más lejos (2R) o moverlo a +0.5R en vez de dejarlo en cero.
- La v3.1 en oro.
