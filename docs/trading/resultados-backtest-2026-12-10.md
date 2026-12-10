# Backtest IFVG (Fede) — versión Clau v2 — 2026-12-10

Archivo: docs/trading/estrategia-ifvg-clau.pine (commit 44a67cc). NQ1! (CME_MINI), 1 contrato, capital 25K, comisión 2.5 USD/lado, slippage 2 ticks, sin filtro de bias, ventana 9:30–11:00 NY, máx. 2 trades/día.

Causa de los 0 trades de las versiones anteriores: margen 100% (25K no alcanza para 1 NQ). Se puso margin_long/short = 0.

| TF | Historial disponible (plan actual) | Trades | Aciertos | Profit factor | Resultado | Caída máx. |
|---|---|---|---|---|---|---|
| 1m | 29 nov – 10 dic | 13 | 23% (3/13) | 1.04 | +295 | 6,112 |
| 2m | 15 nov – 10 dic | 12 | 25% (3/12) | 0.72 | −2,650 | 4,698 |
| 3m | 8 nov – 10 dic | 13 | 23% (3/13) | 0.34 | −11,370 | 12,552 |
| 5m | 18 oct – 10 dic | 18 | 28% (5/18) | 0.56 | −14,585 | 22,703 |
| 10m | 30 ago – 10 dic | 17 | 41% (7/17) | 2.07 | +22,055 | 14,972 |
| 15m | 30 jun – 10 dic | 15 | 13% (2/15) | 0.72 | −6,865 | 32,388 |

Ojo: 12–18 trades por temporalidad es muy poca muestra para concluir. 5 años no se pueden con el plan actual de TradingView (limita las velas); requiere Deep Backtesting (plan Premium, de pago) o datos históricos de NQ intradía.
