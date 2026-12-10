# Estudio de capturas de Norlan — lote 1 (2026-12-10)

10 capturas mandadas por Norlan. Lecturas aproximadas desde las imágenes
(entrada/stop/target según las cajas de posición visibles).

## Operaciones visibles

1. **MNQ 1m LONG** — entrada ~26,887 (flecha azul, zona de demanda/VI tras
   MSS), stop 26,876.50, target 27,105. Riesgo ~11 pts, beneficio ~218.
   RR enorme. FVG marcados en el camino.
2. **MNQ 5m LONG** — entrada ~28,079, stop 28,017, target 28,398. BOS tras
   BOS en la subida. Riesgo ~62, beneficio ~319 → RR ~5.1.
3. **BTC 1D análisis** — EQH y «Weak High» arriba, oferta 85–87.5K, demanda
   +OB ~73–76K, proyección dibujada (bajar a demanda y subir al weak high).
4. **BTC 1H LONG** — entrada ~77,800, stop 76,521, target 81,035 (hacia
   -OB/Strong High). Riesgo ~1,280, beneficio ~3,235 → RR ~2.5.
5. **MNQ 5m SHORT** — entrada ~29,545 en zona de oferta tras caída (CMSSH),
   stop 29,632, target 29,340. Riesgo ~87, beneficio ~205 → RR ~2.4.
6. **BTC 1D análisis** — misma lectura que la 3 (oferta 85–87K, demanda
   73–76K, CHoCH, buyside liquidity).
7. **NQ 1m SHORT** — entrada ~29,420 tras MSS/CHoCH y barrido de sellside
   liquidity, stop 29,437.50, target 29,348. Riesgo ~17.5, beneficio ~72
   → RR ~4.1. Precio llegó al target.
8. **NQ 1m SHORT** — zoom de la misma operación de la 7.
9. **MNQ 15m LONG** — entrada ~29,825, stop 29,799, target 29,916.
   Riesgo ~26, beneficio ~90 → RR ~3.5.
10. **MNQ 5m posición** — entrada ~30,795, stop 30,760, target 30,862.
    Riesgo ~35, beneficio ~67 → RR ~1.9. BOS y buyside liquidity arriba,
    FVG marcado.

## Patrones que se confirman / se agregan

- **Compra y vende**: el modelo de dos formas aplica en espejo (barrido a
  demanda + rechazo = long; barrido a oferta + rechazo = short).
- **Ejecución en minutos** (1m/5m) con confirmación MSS/CHoCH/BOS en la
  zona; contexto en temporalidades grandes (BTC 1D/1H con zonas, EQH,
  Weak/Strong High, +OB/-OB).
- **Stops cortos, pegados detrás de la zona/swing**: 11–87 pts en MNQ.
  El riesgo en puntos es chico porque la entrada es en el borde de la zona.
- **Targets en la liquidez/zona contraria**; RR típico 2.4–5+, una ~1.9
  (preguntar si fue excepción o parcial) y una enorme por stop de 11 pts.
- Indicadores en pantalla: SMC tipo LuxAlgo (BOS/CHoCH/MSS, FVG, liquidez,
  Weak/Strong High-Low, order blocks) + volumen abajo.
- Horarios variados (Asia/Londres/NY), consistente con «las tres sesiones».
- También analiza **BTC** con el mismo marco (preguntar si lo opera o solo
  lo usa de contexto).

## Preguntas para Norlan

- La de RR ~1.9 (MNQ 5m, 30,795): ¿excepción, parcial, o a veces aceptas
  menos de 3?
- BTC: ¿lo operas o solo lo miras de contexto?
- En los longs de minutos, ¿el gatillo es el MSS/CHoCH dentro de la zona
  o entras al tocar la zona?

## Lote 2 (2026-12-10, 10 capturas más)

11. **MNQ 5m LONG** — entrada ~30,845, stop 30,788, target 30,960.
    Riesgo ~57, beneficio ~115 → RR ~2. BOS, buyside liquidity, +OB, FVG.
12. **MNQ 15m SHORT abierto** (−1, +21 USD flotante) — entrada ~30,684 en
    oferta tras MSS/barrido de buyside liquidity, stop 30,746 (Comprar STP),
    target 30,509 (Comprar LMT). Riesgo ~62, beneficio ~175 → RR ~2.8.
13. **MNQ 5m LONG abierto** (+1, +50.50 USD) — entrada 30,583 en +OB tras
    barrido de sellside liquidity, stop 30,519, target 30,738.
    Riesgo 64, beneficio 155 → RR ~2.4.
14. **NQ 2m LONG abierto** (+315 USD, mini) — entrada 29,374, stop 29,362,
    target 29,405. Riesgo 12, beneficio 30 → RR 2.5.
15. **MNQ 5m LONG** — entrada ~29,513, stop 29,494, target ~29,620.
    Riesgo ~19, beneficio ~107 → RR ~5.6. Medias móviles + métrica
    % Compra 46 / % Venta 54 en pantalla (confluencia tipo order flow).
16. **NQ 5m LONG** — entrada 29,684, stop 29,663, target 29,762.
    Riesgo 21, beneficio 78 → RR ~3.7.
17. **NQ 5m** — la misma de la 16 después: el precio pasó el target y llegó
    a ~29,864. Ganadora más allá del objetivo.
18. **MGC (oro micro) 15m LONG abierto** (−4 USD) — entrada ~4,076, stop
    4,052, target 4,181. Riesgo ~24, beneficio ~105 → RR ~4.4. Zona morada
    dibujada por él.
19. **MGC 5m** — canal bajista con líneas de tendencia, zonas moradas,
    flechas en la zona ~4,045–4,061. Análisis.
20. **GC 1m con su indicador de Ondas de Elliott** — etiquetas Onda 1/3/4/5,
    «Zona Onda 3 (Compra)» ~4,200–4,220 y «Target Onda 3» ~4,281; el precio
    corrió a 4,244+. Usa Elliott como contexto/target en oro.

### Aprendizajes nuevos del lote 2

- **Órdenes bracket reales**: entra con stop (STP) y target (LMT) puestos
  desde el inicio, 1 contrato (etiquetas «1» en las órdenes).
- **RR real**: 2.0–5.6 en este lote (2, 2.8, 2.4, 2.5, 5.6, 3.7, 4.4).
  Su «3 a 5» es la meta; acepta ~2–2.8 cuando el setup es limpio.
  Piso duro: nunca < 1 (la de 0.25 jamás).
- **Opera oro micro (MGC)** con el mismo modelo de zonas; en oro usa su
  indicador propio de **Ondas de Elliott** para contexto y target.
- Zonas moradas = dibujadas a mano por él en algunos gráficos.
- Confluencia extra en una captura: medias móviles + % compra/venta.

### Preguntas abiertas

- BTC: ¿lo operas o solo contexto? (lote 1)
- Gatillo en minutos: ¿al tocar la zona o con MSS/CHoCH adentro?
- Ondas de Elliott: ¿cuánto peso tienen frente a las zonas? ¿Solo en oro?

## Lote 3 (2026-12-10, 6 fotos de su laptop, operaciones anteriores)

21. **MNQ 1m** — caja long grande, entrada ~26,440, objetivo ~26,870;
    el precio corrió. TradingView conectado a Tradovate.
22. **MGC 5m LONG abierto, 2 contratos** (+4 USD) — entrada ~4,544.5, stop
    4,529.5, target 4,589.5. Riesgo 15, beneficio 45 → RR 3.
    **Indicadores visibles en pantalla**: «FVG Order Blocks [BigBeluga]» y
    «FVG/iFVG (Nephew_Sam_)» multi-temporalidad (15m/1h/4h/D FVG e iFVG).
23. **MNQ 5m LONG abierto, 3 contratos** (+433.50 USD) — entrada 28,725,
    target 28,823.5 y el **stop ya movido a 28,759, por encima de la
    entrada**: asegura ganancia cuando la operación corre.
24. **MNQ 15m LONG abierto, 1 contrato** (+2.50 USD) — entrada ~26,835,
    TP 27,085.75, SL 26,771.50. Riesgo ~63.5, beneficio ~251 → RR ~3.95.
    Canal dibujado (líneas moradas) + FVG.
25. **MNQ 15m SHORT abierto, −1** (+80 USD) — entrada ~27,120, stop
    27,214, target 26,821. Riesgo ~94, beneficio ~299 → RR ~3.2.
26. **Plan short antiguo** (mar 2026) — caja de posición con stop arriba y
    target abajo, línea de tendencia. Estilo de planificación.

### Aprendizajes nuevos del lote 3

- **El tamaño varía: 1, 2 y 3 micros** según la operación/cuenta (no
  siempre 1). Preguntar criterio: ¿confianza del setup o cuenta?
- **Mueve el stop a break-even/ganancia** cuando el precio corre a favor.
- **Su stack de indicadores**: FVG Order Blocks [BigBeluga] + FVG/iFVG
  (Nephew_Sam_) multi-TF 15m/1h/4h/D — clave para reconstruir el suyo.
- Opera desde TradingView conectado a Tradovate (laptop) y desde el móvil.
- Dibuja canales/líneas de tendencia como contexto.

### Preguntas abiertas (acumuladas)

- BTC: ¿lo operas o solo contexto?
- Gatillo en minutos: ¿al tocar la zona o con MSS/CHoCH adentro?
- Ondas de Elliott: ¿peso frente a zonas? ¿Solo en oro?
- Tamaño 1/2/3 micros: ¿qué decide?
- ¿Dejas correr más allá del target o cierras en el target?
