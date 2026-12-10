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

## CFD (OANDA), plan Essential (historial limitado), sin comisión, 1 unidad
Escala: NAS100 ×20 ≈ 1 NQ; XAUUSD ×100 ≈ 1 GC. Valores ya escalados.

| TF | Rango | NAS100: trades / aciertos / PF / resultado | ORO: trades / aciertos / PF / resultado |
|---|---|---|---|
| 1m | 29 nov–10 dic | 13 / 23% / 0.87 / −1,028 | 6 / 33% / 2.06 / +1,520 |
| 2m | 15 nov–10 dic | 13 / 31% / 1.10 / +852 | 14 / 21% / 1.77 / +1,612 |
| 3m | 8 nov–10 dic | 11 / 27% / 0.41 / −8,460 | 9 / 33% / 1.95 / +1,623 |
| 5m | 18 oct–10 dic | 16 / 31% / 0.73 / −7,006 | 12 / 25% / 1.48 / +2,459 |
| 10m | 30 ago–10 dic | 18 / 33% / 0.95 / −1,378 | 18 / 28% / 0.73 / −4,401 |
| 15m | 30 jun–10 dic | 14 / 7% / 0.08 / −28,454 | 20 / 40% / 2.17 / +18,189 |
