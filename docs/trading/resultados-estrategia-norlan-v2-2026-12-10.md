# Backtest — Estrategia Norlan v2 (2026-12-10)
Lógica de sus indicadores: CHoCH/BOS interno (pivote 5, como LuxAlgo SMC) → entrada al retroceso al FVG del impulso (o al OB) → SL detrás del OB → TP en la liquidez contraria (pivote más cercano con RR ≥ 1.5; si no hay, RR 3). Volumen del impulso ≥ 1.2× promedio 20. 24 h, máx. 5 trades/día, 1 contrato, sin comisión. Plan Essential (historial limitado).

| TF | Rango | NQ1! (1 mini): trades / aciertos / PF / resultado / caída | ORO (≈1 GC): trades / aciertos / PF / resultado |
|---|---|---|---|
| 1m | 29 nov–10 dic | 54 / 31% / 0.63 / −8,320 / 10,800 | 54 / 24% / 0.70 / −7,219 |
| 2m | 15 nov–10 dic | 105 / 37% / 1.36 / +23,025 / 12,415 | 105 / 25% / 0.83 / −8,420 |
| 3m | 8 nov–10 dic | 120 / 38% / 1.27 / +26,195 / 20,990 | 134 / 34% / 1.16 / +10,115 |
| 5m | 18 oct–10 dic | 169 / 30% / 0.88 / −24,995 / 42,480 | 172 / 29% / 1.17 / +22,155 |
| 10m | 30 ago–10 dic | 142 / 25% / 1.09 / +18,485 / 56,665 | 174 / 34% / 1.14 / +21,493 |
| 15m | 30 jun–10 dic | 165 / 33% / 1.07 / +21,080 / 59,740 | 189 / 30% / 1.01 / +2,930 |
