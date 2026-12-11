# Backtest en MNQ (Micro E-mini Nasdaq, $2 por punto) — 10 dic 2026

Estrategia: Norlan v3.2 con break-even apagado y RR mínimo 2 (= v3.1). 1 contrato micro. Cuenta 25K.
Historia máxima del plan Essential para cada temporalidad.

## 5 minutos (Oct 18 – Dic 10)
| Modo | Resultado | Profit factor | Caída máx. | Trades | % ganadores |
|---|---|---|---|---|---|
| Rompimiento | +$4,263 | 1.50 | $3,043 | 56 | 23% |
| Directo | +$2,248 | 1.18 | $2,532 | 128 | 21% |
| Ruptura + retroceso | +$1,195 | 1.26 | $1,368 | 59 | 22% |
| Ruptura + retroceso con RR 3 | +$622 | 1.12 | $1,712 | 61 | 16% |

## Modo Rompimiento en otras temporalidades
| TF | Periodo | Resultado | PF | Caída máx. | Trades |
|---|---|---|---|---|---|
| 1m | Nov 29 – Dic 10 | −$849 | 0.74 | $1,702 | 44 |
| 2m | Nov 15 – Dic 10 | −$3,088 | 0.70 | $5,554 | 80 |
| 3m | Nov 8 – Dic 10 | −$1,341 | 0.87 | $4,057 | 71 |
| 5m | Oct 18 – Dic 10 | +$4,263 | 1.50 | $3,043 | 56 |
| 10m | Ago 30 – Dic 10 | +$4,805 | 1.51 | $2,763 | 68 |
| 15m | Jun 30 – Dic 10 | +$152 | 1.01 | $3,980 | 68 |

Conclusión: igual que en NQ. Lo mejor es Rompimiento en 5m y 10m. En 1–3m pierde.
Ojo: la caída máxima en 5m ($3,043) es más grande que el colchón de una cuenta de evaluación chica.

Alertas nuevas en MNQ1! 5m (cada cierre de vela): «Norlan v3.1: nueva entrada» y «Norlan v3.1: setup en la zona». Las de NQ1! siguen activas.
