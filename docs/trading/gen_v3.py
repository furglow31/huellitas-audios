#!/usr/bin/env python3
"""Genera estrategia-norlan-v3.pine e indicador-norlan-v3.pine desde un núcleo común."""
import pathlib

HEAD_STRAT = '''//@version=6
// ============================================================================
// Estrategia de NORLAN — v3 (backtest). Sus dos formas de entrar:
//  1) REVERSIÓN: el precio barre un máximo/mínimo y entra a una zona de
//     oferta/demanda (order block); vela de rechazo -> entrada. Stop detrás de
//     la mecha, target la liquidez del otro lado.
//  2) CONTINUACIÓN: tendencia con BOS; se espera que el precio regrese a la
//     zona (order block) que dejó el impulso; orden límite en el borde de la
//     zona, stop justo detrás de la zona, target el siguiente mínimo/máximo.
// Nunca persigue el precio. RR mínimo 2. 24 horas, cualquier mercado.
// Herramienta de backtest. NO es consejo financiero.
// ============================================================================
strategy("Estrategia Norlan v3", shorttitle="Norlan v3", overlay=true,
     initial_capital=25000, currency=currency.USD,
     default_qty_type=strategy.fixed, default_qty_value=1,
     commission_type=strategy.commission.cash_per_contract, commission_value=0,
     slippage=2, pyramiding=0, process_orders_on_close=true,
     margin_long=0, margin_short=0,
     max_lines_count=500, max_labels_count=500, max_boxes_count=500)
'''

HEAD_IND = '''//@version=6
// ============================================================================
// NORLAN — Señales v3. Sus dos formas de entrar:
//  1) REVERSIÓN: barrido de liquidez hacia una zona de oferta/demanda + rechazo.
//  2) CONTINUACIÓN: después de un BOS, regreso a la zona (order block) que
//     dejó el impulso; entrada en el borde de la zona.
// Dibuja la posición como la herramienta Posición larga/corta: entrada, stop,
// target, puntos, % y RR (mínimo 2). Cualquier mercado y temporalidad, 24 h.
// NO es consejo financiero.
// ============================================================================
indicator("Norlan — Señales v3", shorttitle="Norlan v3", overlay=true,
     max_lines_count=500, max_labels_count=500, max_boxes_count=500)
'''

CORE = '''
// ---------------- Ajustes ----------------
int    pivLen  = input.int(5, "Estructura (velas por lado)", minval=2, display=display.none)
bool   useRev  = input.bool(true, "Forma 1: reversión (barrido + rechazo en zona)", display=display.none)
bool   needZn  = input.bool(true, "Reversión solo si el barrido entra a una zona", display=display.none)
float  wickPct = input.float(0.35, "Mecha mínima de rechazo (% de la vela)", step=0.05, display=display.none)
bool   useCont = input.bool(true, "Forma 2: continuación (regreso a la zona tras BOS)", display=display.none)
int    slBuf   = input.int(2, "Ticks extra detrás del stop", minval=0, display=display.none)
float  minRR   = input.float(2.0, "RR mínimo", step=0.25, display=display.none)
float  fbRR    = input.float(3.0, "RR si no hay liquidez marcada", step=0.25, display=display.none)
float  maxStop = input.float(4.0, "Stop máximo (en ATR 14)", step=0.5, display=display.none)
int    maxWait = input.int(60, "Velas máx. esperando el regreso a la zona", minval=5, display=display.none)
int    maxDay  = input.int(5, "Máx. trades por día", minval=1, display=display.none)
int    extBars = input.int(20, "Largo de las cajas (velas)", minval=3, display=display.none)
string TZ      = input.string("America/New_York", "Reloj para el cambio de día", display=display.none)

float tick = syminfo.mintick
float atr  = ta.atr(14)

// ---------------- Estructura y liquidez ----------------
float ph = ta.pivothigh(high, pivLen, pivLen)
float pl = ta.pivotlow(low, pivLen, pivLen)
var float lastPH = na
var int   lastPHBar = na
var bool  phUsed = true
var bool  phSwept = true
var float lastPL = na
var int   lastPLBar = na
var bool  plUsed = true
var bool  plSwept = true
var array<float> highsArr = array.new<float>()   // máximos sin barrer (liquidez arriba)
var array<float> lowsArr = array.new<float>()    // mínimos sin barrer (liquidez abajo)
if not na(ph)
    lastPH := ph
    lastPHBar := bar_index - pivLen
    phUsed := false
    phSwept := false
    array.push(highsArr, ph)
    if array.size(highsArr) > 20
        array.shift(highsArr)
if not na(pl)
    lastPL := pl
    lastPLBar := bar_index - pivLen
    plUsed := false
    plSwept := false
    array.push(lowsArr, pl)
    if array.size(lowsArr) > 20
        array.shift(lowsArr)

// zonas: oferta (roja) y demanda (verde) = order blocks de cada ruptura
var array<float> supTop = array.new<float>()
var array<float> supBot = array.new<float>()
var array<float> demTop = array.new<float>()
var array<float> demBot = array.new<float>()

var int trend = 0
bool brkUp = not phUsed and close > lastPH
bool brkDn = not plUsed and close < lastPL
bool isChUp = brkUp and trend <= 0
bool isChDn = brkDn and trend >= 0

// barrido (sweep): la mecha pasa el nivel pero cierra de regreso
bool sweepHi = not na(lastPH) and not phSwept and not phUsed and high > lastPH and close < lastPH
bool sweepLo = not na(lastPL) and not plSwept and not plUsed and low < lastPL and close > lastPL
if sweepHi
    phSwept := true
if sweepLo
    plSwept := true

float bullObH = na
float bullObL = na
float bearObH = na
float bearObL = na
float legLow = na
float legHigh = na
if brkUp
    phUsed := true
    int n = math.max(1, math.min(bar_index - lastPHBar, 200))
    float obL = low
    float obH = high
    for i = 0 to n
        if low[i] < obL
            obL := low[i]
            obH := high[i]
    bullObH := obH
    bullObL := obL
    legHigh := ta.highest(high, 1)
    array.push(demTop, obH)
    array.push(demBot, obL)
    if array.size(demTop) > 12
        array.shift(demTop)
        array.shift(demBot)
    trend := 1
if brkDn
    plUsed := true
    int n = math.max(1, math.min(bar_index - lastPLBar, 200))
    float obH = high
    float obL = low
    for i = 0 to n
        if high[i] > obH
            obH := high[i]
            obL := low[i]
    bearObH := obH
    bearObL := obL
    legLow := low
    array.push(supTop, obH)
    array.push(supBot, obL)
    if array.size(supTop) > 12
        array.shift(supTop)
        array.shift(supBot)
    trend := -1

// liquidez barrida o zonas rotas se borran
if array.size(highsArr) > 0
    for i = array.size(highsArr) - 1 to 0
        if high > array.get(highsArr, i)
            array.remove(highsArr, i)
if array.size(lowsArr) > 0
    for i = array.size(lowsArr) - 1 to 0
        if low < array.get(lowsArr, i)
            array.remove(lowsArr, i)
if array.size(supTop) > 0
    for i = array.size(supTop) - 1 to 0
        if close > array.get(supTop, i)
            array.remove(supTop, i)
            array.remove(supBot, i)
if array.size(demTop) > 0
    for i = array.size(demTop) - 1 to 0
        if close < array.get(demBot, i)
            array.remove(demTop, i)
            array.remove(demBot, i)

// ¿la mecha entró a una zona?
bool inSup = false
if array.size(supTop) > 0
    for i = 0 to array.size(supTop) - 1
        if high >= array.get(supBot, i) and close < array.get(supTop, i)
            inSup := true
bool inDem = false
if array.size(demTop) > 0
    for i = 0 to array.size(demTop) - 1
        if low <= array.get(demTop, i) and close > array.get(demBot, i)
            inDem := true

// target: la liquidez más cercana del otro lado que dé el RR mínimo
f_tgtDn(float en, float sl, float extra) =>
    float risk = sl - en
    float best = na
    if not na(extra) and extra < en and (en - extra) / risk >= minRR
        best := extra
    if array.size(lowsArr) > 0
        for i = 0 to array.size(lowsArr) - 1
            float l = array.get(lowsArr, i)
            if l < en and (en - l) / risk >= minRR
                best := na(best) ? l : math.max(best, l)
    if array.size(demTop) > 0
        for i = 0 to array.size(demTop) - 1
            float l = array.get(demTop, i)
            if l < en and (en - l) / risk >= minRR
                best := na(best) ? l : math.max(best, l)
    na(best) ? en - fbRR * risk : best
f_tgtUp(float en, float sl, float extra) =>
    float risk = en - sl
    float best = na
    if not na(extra) and extra > en and (extra - en) / risk >= minRR
        best := extra
    if array.size(highsArr) > 0
        for i = 0 to array.size(highsArr) - 1
            float h = array.get(highsArr, i)
            if h > en and (h - en) / risk >= minRR
                best := na(best) ? h : math.min(best, h)
    if array.size(supBot) > 0
        for i = 0 to array.size(supBot) - 1
            float h = array.get(supBot, i)
            if h > en and (h - en) / risk >= minRR
                best := na(best) ? h : math.min(best, h)
    na(best) ? en + fbRR * risk : best

// ---------------- Día ----------------
int  dayKey = year(time, TZ) * 10000 + month(time, TZ) * 100 + dayofmonth(time, TZ)
bool newDay = dayKey != dayKey[1]
var int tradesToday = 0
if newDay
    tradesToday := 0

f_draw(bool isL, float en, float sl, float tp, string tag) =>
    int x2 = bar_index + extBars
    float ptsTP = math.abs(tp - en)
    float ptsSL = math.abs(en - sl)
    string txTP = "Target: " + str.tostring(tp, format.mintick) + "  (" + str.tostring(ptsTP, format.mintick) + " pts · " + str.tostring(ptsTP / en * 100, "#.##") + "%)\\nRR " + str.tostring(ptsTP / ptsSL, "#.##")
    string txSL = "Stop: " + str.tostring(sl, format.mintick) + "  (" + str.tostring(ptsSL, format.mintick) + " pts · " + str.tostring(ptsSL / en * 100, "#.##") + "%)"
    box.new(bar_index, math.max(en, tp), x2, math.min(en, tp), border_color=color.green, bgcolor=color.new(color.green, 75), text=txTP, text_color=color.rgb(0, 160, 90), text_size=size.small, text_valign=isL ? text.align_bottom : text.align_top)
    box.new(bar_index, math.max(en, sl), x2, math.min(en, sl), border_color=color.red, bgcolor=color.new(color.red, 75), text=txSL, text_color=color.rgb(225, 45, 45), text_size=size.small, text_valign=isL ? text.align_top : text.align_bottom)
    line.new(bar_index, en, x2, en, color=color.orange, width=2)
    label.new(bar_index, sl, (isL ? "COMPRA · " : "VENTA · ") + tag, style=isL ? label.style_label_up : label.style_label_down, color=isL ? color.teal : color.maroon, textcolor=color.white, size=size.small)

// ---------------- Señales ----------------
// orden pendiente (continuación) y trade abierto
var int    pDir = 0
var float  pEn = na
var float  pSL = na
var float  pTP = na
var int    pBar = na
var string pTag = ""
var int    tDir = 0
var float  tSL = na
var float  tTP = na
var string tTag = ""
'''

TAIL_IND = '''
// 1) ¿cerró el trade abierto?
if tDir == 1 and (low <= tSL or high >= tTP)
    tDir := 0
if tDir == -1 and (high >= tSL or low <= tTP)
    tDir := 0
// 2) ¿se llenó la orden límite pendiente?
if tDir == 0 and pDir != 0 and bar_index > pBar
    bool fl = pDir == 1 ? low <= pEn : high >= pEn
    if fl and tradesToday < maxDay
        f_draw(pDir == 1, pEn, pSL, pTP, pTag)
        tDir := pDir
        tSL := pSL
        tTP := pTP
        tradesToday += 1
        pDir := 0
// 3) la pendiente se cae
if pDir == 1 and (bar_index - pBar > maxWait or close < pSL or brkDn)
    pDir := 0
if pDir == -1 and (bar_index - pBar > maxWait or close > pSL or brkUp)
    pDir := 0
// 4) nuevas entradas (solo si no hay trade abierto)
if tDir == 0 and tradesToday < maxDay
    bool revS = useRev and sweepHi and close < open and (high - math.max(open, close)) >= wickPct * (high - low) and (not needZn or inSup)
    bool revL = useRev and sweepLo and close > open and (math.min(open, close) - low) >= wickPct * (high - low) and (not needZn or inDem)
    if revS
        float sl = high + slBuf * tick
        float tp = f_tgtDn(close, sl, na)
        if sl - close > 0 and sl - close <= maxStop * atr
            f_draw(false, close, sl, tp, "Barrido")
            tDir := -1
            tSL := sl
            tTP := tp
            tradesToday += 1
            pDir := 0
    else if revL
        float sl = low - slBuf * tick
        float tp = f_tgtUp(close, sl, na)
        if close - sl > 0 and close - sl <= maxStop * atr
            f_draw(true, close, sl, tp, "Barrido")
            tDir := 1
            tSL := sl
            tTP := tp
            tradesToday += 1
            pDir := 0
    if tDir == 0 and useCont and brkDn
        float en = bearObL
        float sl = bearObH + slBuf * tick
        if en > close and sl - en > 0 and sl - en <= maxStop * atr
            pDir := -1
            pEn := en
            pSL := sl
            pTP := f_tgtDn(en, sl, legLow)
            pBar := bar_index
            pTag := isChDn ? "Zona · CHoCH" : "Zona · BOS"
    if tDir == 0 and useCont and brkUp
        float en = bullObH
        float sl = bullObL - slBuf * tick
        if en < close and en - sl > 0 and en - sl <= maxStop * atr
            pDir := 1
            pEn := en
            pSL := sl
            pTP := f_tgtUp(en, sl, legHigh)
            pBar := bar_index
            pTag := isChUp ? "Zona · CHoCH" : "Zona · BOS"

plot(pDir != 0 ? pEn : na, "Orden pendiente", color=color.orange, style=plot.style_linebr, linewidth=1)
alertcondition(tDir != 0 and tDir[1] == 0, "Norlan v3: nueva entrada", "Norlan v3: nueva entrada en {{ticker}}")
'''

TAIL_STRAT = '''
int totTrades = strategy.closedtrades + strategy.opentrades
if totTrades > totTrades[1]
    tradesToday += totTrades - totTrades[1]
// dibujar cuando se llena una entrada
if strategy.position_size != 0 and strategy.position_size[1] == 0
    f_draw(strategy.position_size > 0, strategy.position_avg_price, tSL, tTP, tTag)

bool flat = strategy.position_size == 0
// la pendiente se cae
if pDir == 1 and (bar_index - pBar > maxWait or close < pSL or brkDn or not flat)
    strategy.cancel("L")
    pDir := 0
if pDir == -1 and (bar_index - pBar > maxWait or close > pSL or brkUp or not flat)
    strategy.cancel("S")
    pDir := 0

if flat and tradesToday < maxDay
    bool revS = useRev and sweepHi and close < open and (high - math.max(open, close)) >= wickPct * (high - low) and (not needZn or inSup)
    bool revL = useRev and sweepLo and close > open and (math.min(open, close) - low) >= wickPct * (high - low) and (not needZn or inDem)
    bool done = false
    if revS
        float sl = high + slBuf * tick
        float tp = f_tgtDn(close, sl, na)
        if sl - close > 0 and sl - close <= maxStop * atr
            strategy.cancel("L")
            strategy.cancel("S")
            pDir := 0
            strategy.entry("SR", strategy.short)
            tSL := sl
            tTP := tp
            tTag := "Barrido"
            done := true
    else if revL
        float sl = low - slBuf * tick
        float tp = f_tgtUp(close, sl, na)
        if close - sl > 0 and close - sl <= maxStop * atr
            strategy.cancel("L")
            strategy.cancel("S")
            pDir := 0
            strategy.entry("LR", strategy.long)
            tSL := sl
            tTP := tp
            tTag := "Barrido"
            done := true
    if not done and useCont and brkDn
        float en = bearObL
        float sl = bearObH + slBuf * tick
        if en > close and sl - en > 0 and sl - en <= maxStop * atr
            strategy.cancel("L")
            pDir := -1
            pEn := en
            pSL := sl
            pTP := f_tgtDn(en, sl, legLow)
            pBar := bar_index
            pTag := isChDn ? "Zona · CHoCH" : "Zona · BOS"
            strategy.entry("S", strategy.short, limit=pEn)
    if not done and useCont and brkUp
        float en = bullObH
        float sl = bullObL - slBuf * tick
        if en < close and en - sl > 0 and en - sl <= maxStop * atr
            strategy.cancel("S")
            pDir := 1
            pEn := en
            pSL := sl
            pTP := f_tgtUp(en, sl, legHigh)
            pBar := bar_index
            pTag := isChUp ? "Zona · CHoCH" : "Zona · BOS"
            strategy.entry("L", strategy.long, limit=pEn)

// salidas: stop y target fijos de la orden
if pDir == -1
    tSL := pSL
    tTP := pTP
    tTag := pTag
    strategy.exit("xS", "S", stop=pSL, limit=pTP)
if pDir == 1
    tSL := pSL
    tTP := pTP
    tTag := pTag
    strategy.exit("xL", "L", stop=pSL, limit=pTP)
if strategy.position_size < 0
    strategy.exit("xS", "S", stop=tSL, limit=tTP)
    strategy.exit("xSR", "SR", stop=tSL, limit=tTP)
if strategy.position_size > 0
    strategy.exit("xL", "L", stop=tSL, limit=tTP)
    strategy.exit("xLR", "LR", stop=tSL, limit=tTP)
'''

d = pathlib.Path(__file__).parent
(d / "estrategia-norlan-v3.pine").write_text(HEAD_STRAT + CORE + TAIL_STRAT)
(d / "indicador-norlan-v3.pine").write_text(HEAD_IND + CORE + TAIL_IND)
print("ok")
