# Backtest — Estrategia Norlan v3 (2026-12-10)

Hecha con las capturas de Norlan (NAS100 1H y 2m):
- **Forma 1, reversión:** barrido de un máximo o mínimo (la mecha pasa y cierra de regreso) dentro de una zona de oferta o demanda (order block de una ruptura anterior). Vela de rechazo con mecha ≥ 35%. Entrada al cierre, stop detrás de la mecha, target en la liquidez del otro lado.
- **Forma 2, continuación:** después de un BOS o CHoCH, orden límite en el borde del order block que dejó el impulso. Stop justo detrás de la zona, target en el siguiente mínimo o máximo, o en la zona contraria.
- **Reglas:** RR mínimo 2 (si no hay liquidez marcada, RR 3). Stop máximo de 4 ATR. Máximo 5 trades por día, 24 horas, 1 contrato, sin comisión, slippage de 2 ticks.
- **Plan Essential:** historial limitado. Oro en XAUUSD CFD, con resultados ×100 (≈ 1 GC).
- **Corrección:** se arregló el fallo de la v2 que entraba al cierre lejos de la zona (de ahí salía el RR 0.25 de la captura). Ahora entra en el precio exacto de la zona.

| TF | Rango | NQ1! (1 mini): trades / aciertos / PF / resultado / caída | ORO (≈1 GC): trades / aciertos / PF / resultado / caída |
|---|---|---|---|
| 1m | 29 nov–10 dic | 55 / 31% / 1.19 / +2,765 / 5,185 | 55 / 20% / 0.66 / −5,255 / 7,724 |
| 2m | 15 nov–10 dic | 104 / 34% / 1.49 / **+21,340** / 6,810 | 106 / 21% / 0.62 / −15,397 / 15,397 |
| 3m | 8 nov–10 dic | 125 / 28% / 1.10 / +7,625 / 26,030 | 124 / 23% / 1.02 / +938 / 11,342 |
| 5m | 18 oct–10 dic | 171 / 25% / 1.35 / **+47,575** / 16,875 | 172 / 26% / 1.01 / +654 / 14,910 |
| 10m | 30 ago–10 dic | 194 / 20% / 0.90 / −19,355 / 38,380 | 192 / 23% / 1.08 / +10,599 / 36,330 |
| 15m | 30 jun–10 dic | 201 / 27% / 1.10 / +20,300 / 39,570 | 214 / 19% / 0.60 / −76,748 / 87,546 |

Comparado con la v2 en el Nasdaq:
- 1m pasó de −8,320 a +2,765.
- 2m mejoró el PF de 1.36 a 1.49 y la caída bajó de 12,415 a 6,810.
- 5m pasó de −24,995 a +47,575.

En el oro la v3 salió peor que la v2. Todavía no sirve para el oro.

En TradingView: «Estrategia Norlan v3» (backtest, en el gráfico «Análisis de norlan») y «Norlan — Señales v3» (cajas de posición). Las dos están en favoritos.
