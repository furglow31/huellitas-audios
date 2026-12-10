#!/usr/bin/env python3
"""Norlan v3.1: v3 + modo de entrada (Directo / Ruptura + retroceso / Rompimiento)."""
import pathlib

d = pathlib.Path(__file__).parent
ns = {}
exec((d / "gen_v3.py").read_text().split("d = pathlib")[0], ns)

HEAD_STRAT = ns["HEAD_STRAT"].replace('strategy("Estrategia Norlan v3", shorttitle="Norlan v3"', 'strategy("Estrategia Norlan v3.1", shorttitle="Norlan v3.1"').replace(
    "// Nunca persigue el precio.", "// v3.1: modo de entrada — Directo, Ruptura + retroceso, o Rompimiento.\n// Nunca persigue el precio.")
HEAD_IND = ns["HEAD_IND"].replace('indicator("Norlan — Señales v3", shorttitle="Norlan v3"', 'indicator("Norlan — Señales v3.1", shorttitle="Norlan v3.1"').replace(
    "// Dibuja la posición", "// v3.1: modo de entrada — Directo, Ruptura + retroceso, o Rompimiento.\n// Dibuja la posición")

CORE = ns["CORE"].replace(
    '// ---------------- Ajustes ----------------\n',
    '''// ---------------- Ajustes ----------------
string modo    = input.string("Ruptura + retroceso", "Cómo entrar al llegar a la zona", options=["Directo", "Ruptura + retroceso", "Rompimiento"], display=display.none)
float  retPct  = input.float(0.5, "Retroceso para entrar (0.5 = 50%)", step=0.1, minval=0.1, maxval=0.9, display=display.none)
int    wait2   = input.int(20, "Velas máx. esperando la ruptura / el retroceso", minval=3, display=display.none)
''') + '''
// setup esperando ruptura a favor (modos Ruptura + retroceso y Rompimiento)
var int    sDir = 0
var float  sExt = na
var float  sInv = na
var float  sTrig = na
var int    sBar = na
var string sTag = ""
// zona armada esperando que el precio regrese (continuación, modos con espera)
var int    zA = 0
var float  zTopA = na
var float  zBotA = na
var int    zBarA = na
var string zTagA = ""
float lo3 = ta.lowest(low, 3)[1]
float hi3 = ta.highest(high, 3)[1]
bool directo = modo == "Directo"
bool rompe = modo == "Rompimiento"
'''

# ---------- bloque común de detección (se usa en ambos) ----------
# DETECT recibe: FLATCOND (condición de "sin trade"), y macros de acción
DETECT = '''
// zona armada: se cae por tiempo o si cierra del otro lado
if zA == -1 and (bar_index - zBarA > maxWait or close > zTopA)
    zA := 0
if zA == 1 and (bar_index - zBarA > maxWait or close < zBotA)
    zA := 0
// el precio regresó a la zona -> esperar la ruptura a favor
if FLATCOND and not directo and sDir == 0
    if zA == -1 and bar_index > zBarA and high >= zBotA and close <= zTopA
        sDir := -1
        sExt := high
        sInv := zTopA
        sTrig := math.min(lo3, low)
        sBar := bar_index
        sTag := zTagA
        zA := 0
    else if zA == 1 and bar_index > zBarA and low <= zTopA and close >= zBotA
        sDir := 1
        sExt := low
        sInv := zBotA
        sTrig := math.max(hi3, high)
        sBar := bar_index
        sTag := zTagA
        zA := 0
'''


def tail(strat: bool) -> str:
    flat = "strategy.position_size == 0" if strat else "tDir == 0"
    # acciones según el script
    if strat:
        mkt = """strategy.cancel("L")
strategy.cancel("S")
pDir := 0
strategy.entry(@ID@, @SIDE@)
tSL := @SL@
tTP := @TP@
tTag := @TAG@"""
        lim = """strategy.cancel("L")
strategy.cancel("S")
pDir := @DIR@
pEn := @EN@
pSL := @SL@
pTP := @TP@
pBar := bar_index
pTag := @TAG@
strategy.entry(@PID@, @SIDE@, limit=@EN@)"""
    else:
        mkt = """f_draw(@DIR@ == 1, close, @SL@, @TP@, @TAG@)
tDir := @DIR@
tSL := @SL@
tTP := @TP@
tradesToday += 1
pDir := 0"""
        lim = """pDir := @DIR@
pEn := @EN@
pSL := @SL@
pTP := @TP@
pBar := bar_index
pTag := @TAG@"""

    def sub(t, dirv, en, sl, tp, tag, lvl):
        t = (t.replace("@ID@", '"SR"' if dirv == -1 else '"LR"').replace("@PID@", '"S"' if dirv == -1 else '"L"')
             .replace("@SIDE@", "strategy.short" if dirv == -1 else "strategy.long").replace("@DIR@", str(dirv))
             .replace("@EN@", en).replace("@SL@", sl).replace("@TP@", tp).replace("@TAG@", tag))
        return "\n".join(" " * (4 * lvl) + x for x in t.split("\n"))

    m = lambda dirv, sl, tp, tag, lvl=3: sub(mkt, dirv, "close", sl, tp, tag, lvl)
    l = lambda dirv, en, sl, tp, tag, lvl=3: sub(lim, dirv, en, sl, tp, tag, lvl)

    out = []
    if strat:
        out.append('''
int totTrades = strategy.closedtrades + strategy.opentrades
if totTrades > totTrades[1]
    tradesToday += totTrades - totTrades[1]
if strategy.position_size != 0 and strategy.position_size[1] == 0
    f_draw(strategy.position_size > 0, strategy.position_avg_price, tSL, tTP, tTag)
// orden límite pendiente: se cae
if pDir == 1 and (bar_index - pBar > (directo ? maxWait : wait2) or close < pSL or high >= pTP or brkDn or strategy.position_size != 0)
    strategy.cancel("L")
    pDir := 0
if pDir == -1 and (bar_index - pBar > (directo ? maxWait : wait2) or close > pSL or low <= pTP or brkUp or strategy.position_size != 0)
    strategy.cancel("S")
    pDir := 0
''')
    else:
        out.append('''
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
if pDir == 1 and (bar_index - pBar > (directo ? maxWait : wait2) or close < pSL or high >= pTP or brkDn)
    pDir := 0
if pDir == -1 and (bar_index - pBar > (directo ? maxWait : wait2) or close > pSL or low <= pTP or brkUp)
    pDir := 0
''')
    out.append(DETECT.replace("FLATCOND", flat))
    # progreso del setup: ruptura a favor
    out.append(f'''
// setup: esperando la ruptura a favor
if sDir == -1
    sExt := math.max(sExt, high)
    if close > sInv or bar_index - sBar > wait2 or not ({flat})
        sDir := 0
if sDir == 1
    sExt := math.min(sExt, low)
    if close < sInv or bar_index - sBar > wait2 or not ({flat})
        sDir := 0
if sDir == -1 and close < sTrig and tradesToday < maxDay
    float sl = sExt + slBuf * tick
    float en = rompe ? close : low + retPct * (sExt - low)
    float tp = f_tgtDn(en, sl, na)
    if sl - en > 0 and sl - en <= maxStop * atr
        if rompe
{m(-1, "sl", "tp", 'sTag + " · Rompe"')}
        else
{l(-1, "en", "sl", "tp", 'sTag + " · Retroceso"')}
    sDir := 0
if sDir == 1 and close > sTrig and tradesToday < maxDay
    float sl = sExt - slBuf * tick
    float en = rompe ? close : high - retPct * (high - sExt)
    float tp = f_tgtUp(en, sl, na)
    if en - sl > 0 and en - sl <= maxStop * atr
        if rompe
{m(1, "sl", "tp", 'sTag + " · Rompe"')}
        else
{l(1, "en", "sl", "tp", 'sTag + " · Retroceso"')}
    sDir := 0
''')
    # nuevas señales
    ind = lambda s: "\n".join(("    " + x) if x.strip() else x for x in s.split("\n"))
    out.append(f'''
// nuevas señales (sin trade abierto)
if {flat} and tradesToday < maxDay
    bool revS = useRev and sweepHi and close < open and (high - math.max(open, close)) >= wickPct * (high - low) and (not needZn or inSup)
    bool revL = useRev and sweepLo and close > open and (math.min(open, close) - low) >= wickPct * (high - low) and (not needZn or inDem)
    bool done = false
    if revS
        if directo
            float sl = high + slBuf * tick
            float tp = f_tgtDn(close, sl, na)
            if sl - close > 0 and sl - close <= maxStop * atr
{m(-1, "sl", "tp", '"Barrido"', 4)}
                done := true
        else
            sDir := -1
            sExt := high
            sInv := high
            sTrig := low
            sBar := bar_index
            sTag := "Barrido"
            done := true
    else if revL
        if directo
            float sl = low - slBuf * tick
            float tp = f_tgtUp(close, sl, na)
            if close - sl > 0 and close - sl <= maxStop * atr
{m(1, "sl", "tp", '"Barrido"', 4)}
                done := true
        else
            sDir := 1
            sExt := low
            sInv := low
            sTrig := high
            sBar := bar_index
            sTag := "Barrido"
            done := true
    if not done and useCont and brkDn
        if directo
            float en = bearObL
            float sl = bearObH + slBuf * tick
            if en > close and sl - en > 0 and sl - en <= maxStop * atr
                float tp = f_tgtDn(en, sl, legLow)
{l(-1, "en", "sl", "tp", 'isChDn ? "Zona · CHoCH" : "Zona · BOS"', 4)}
        else
            zA := -1
            zTopA := bearObH
            zBotA := bearObL
            zBarA := bar_index
            zTagA := isChDn ? "Zona · CHoCH" : "Zona · BOS"
    if not done and useCont and brkUp
        if directo
            float en = bullObH
            float sl = bullObL - slBuf * tick
            if en < close and en - sl > 0 and en - sl <= maxStop * atr
                float tp = f_tgtUp(en, sl, legHigh)
{l(1, "en", "sl", "tp", 'isChUp ? "Zona · CHoCH" : "Zona · BOS"', 4)}
        else
            zA := 1
            zTopA := bullObH
            zBotA := bullObL
            zBarA := bar_index
            zTagA := isChUp ? "Zona · CHoCH" : "Zona · BOS"
''')
    if strat:
        out.append('''
// salidas: stop y target fijos
if pDir != 0
    tSL := pSL
    tTP := pTP
    tTag := pTag
if pDir == -1
    strategy.exit("xS", "S", stop=pSL, limit=pTP)
if pDir == 1
    strategy.exit("xL", "L", stop=pSL, limit=pTP)
if strategy.position_size < 0
    strategy.exit("xS", "S", stop=tSL, limit=tTP)
    strategy.exit("xSR", "SR", stop=tSL, limit=tTP)
if strategy.position_size > 0
    strategy.exit("xL", "L", stop=tSL, limit=tTP)
    strategy.exit("xLR", "LR", stop=tSL, limit=tTP)
''')
    else:
        out.append('''
plot(pDir != 0 ? pEn : na, "Orden pendiente", color=color.orange, style=plot.style_linebr, linewidth=1)
plot(sDir != 0 ? sTrig : na, "Nivel de ruptura", color=color.yellow, style=plot.style_linebr, linewidth=1)
alertcondition(tDir != 0 and tDir[1] == 0, "Norlan v3.1: nueva entrada", "Norlan v3.1: nueva entrada en {{ticker}}")
alertcondition(sDir != 0 and sDir[1] == 0, "Norlan v3.1: setup en la zona", "Norlan v3.1: el precio llegó a la zona en {{ticker}}, esperando ruptura")
''')
    return "".join(out)


(d / "estrategia-norlan-v3-1.pine").write_text(HEAD_STRAT + CORE + tail(True))
(d / "indicador-norlan-v3-1.pine").write_text(HEAD_IND + CORE + tail(False))
print("ok")
