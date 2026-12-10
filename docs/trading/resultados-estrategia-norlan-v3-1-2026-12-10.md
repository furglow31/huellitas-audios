# Backtest — Norlan v3.1: tres formas de entrar (2026-12-10)

**Mercado y condiciones:** NQ1!, 1 mini, sin comisión, plan Essential (historial corto). Las mismas zonas y barridos que en la v3. Lo único que cambia es cómo entra cuando el precio llega a la zona:

- **Directo (v3):** entra al tocar la zona.
- **Ruptura + retroceso:** espera que el precio rompa a favor (cierre más allá del mínimo o máximo de las 3 velas previas), luego pone una orden límite en el 50% del movimiento. El stop va detrás del extremo.
- **Rompimiento:** entra al cierre de la vela que rompe a favor, con el stop detrás del extremo.

| TF | Directo | Ruptura + retroceso | Rompimiento |
|---|---|---|---|
| 1m | +2,765 · PF 1.19 · 55 tr | **+12,210 · PF 1.89 · 42 tr · caída 5,120** | −7,325 · PF 0.63 |
| 2m | **+21,340 · PF 1.49 · 104 tr · caída 6,810** | −2,880 · PF 0.93 | −34,350 · PF 0.61 |
| 3m | +7,625 · PF 1.10 | −905 · PF 0.98 | −25,670 · PF 0.71 |
| 5m | +47,575 · PF 1.35 · 171 tr · caída 16,875 | +16,685 · PF 1.34 · 61 tr | **+49,980 · PF 1.73 · 53 tr · caída 22,620** |
| 10m | −19,355 · PF 0.90 | +3,180 · PF 1.05 | **+58,775 · PF 1.73 · 61 tr · caída 29,705** |
| 15m | +20,300 · PF 1.10 | **+22,905 · PF 1.31 · 61 tr** | +10,875 · PF 1.08 |

## Lectura

- **1 minuto:** gana esperar la ruptura y entrar en el retroceso.
- **2 minutos:** gana entrar directo.
- **5 y 10 minutos:** gana entrar en el rompimiento.
- **Pocas muestras:** con espera hay muchos menos trades (40 a 75), así que estos números todavía tienen poca base.
- **Oro:** no se probó todavía.

En TradingView, «Estrategia Norlan v3.1» y «Norlan — Señales v3.1» están en favoritos. El modo se cambia en Ajustes, en «Cómo entrar al llegar a la zona». El indicador trae una alerta extra: «setup en la zona», que avisa cuando el precio llega y empieza a esperar la ruptura.
