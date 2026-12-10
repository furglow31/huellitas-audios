#!/usr/bin/env python3
"""Norlan v3.2 = v3.1 + stop a break-even al llegar a 1R + RR mínimo 3 (de sus capturas)."""
import pathlib, re

d = pathlib.Path(__file__).parent
src_s = (d / "estrategia-norlan-v3-1.pine").read_text()
src_i = (d / "indicador-norlan-v3-1.pine").read_text()


def common(s: str) -> str:
    s = s.replace("Norlan v3.1", "Norlan v3.2").replace("Señales v3.1", "Señales v3.2")
    s = s.replace("// v3.1: modo de entrada", "// v3.2: + stop a break-even al llegar a 1R y RR mínimo 3 (de sus capturas).\n// v3.1: modo de entrada")
    s = s.replace('float  minRR   = input.float(2.0, "RR mínimo"', 'float  minRR   = input.float(3.0, "RR mínimo"')
    s = s.replace('string modo    = input.string(',
                  'bool   useBE   = input.bool(true, "Mover el stop a break-even", display=display.none)\n'
                  'float  beAt    = input.float(1.0, "Break-even al llegar a (R)", step=0.25, display=display.none)\n'
                  'string modo    = input.string(', 1)
    s = s.replace("// setup esperando ruptura a favor", "var float tEn = na\nvar bool  beD = false\n// setup esperando ruptura a favor", 1)
    return s


# ---- estrategia ----
s = common(src_s)
s = s.replace(
    "if strategy.position_size != 0 and strategy.position_size[1] == 0\n    f_draw(",
    "if strategy.position_size != 0 and strategy.position_size[1] == 0\n    tEn := strategy.position_avg_price\n    beD := false\n    f_draw(", 1)
s = s.replace(
    "// salidas: stop y target fijos",
    """// break-even: al llegar a beAt R a favor, el stop pasa a la entrada
if useBE and not beD and strategy.position_size > 0 and high >= tEn + beAt * (tEn - tSL)
    tSL := tEn
    beD := true
if useBE and not beD and strategy.position_size < 0 and low <= tEn - beAt * (tSL - tEn)
    tSL := tEn
    beD := true
// salidas: stop y target fijos""", 1)
assert "tEn := strategy.position_avg_price" in s and "break-even: al llegar" in s

# ---- indicador ----
i = common(src_i)
i = re.sub(r"^(\s*)tDir := (pDir|-1|1)$", lambda m: f"{m.group(0)}\n{m.group(1)}tEn := {'pEn' if m.group(2) == 'pDir' else 'close'}\n{m.group(1)}beD := false", i, flags=re.M)
i = i.replace(
    "// 2) ¿se llenó la orden límite pendiente?",
    """// break-even
if useBE and not beD and tDir == 1 and high >= tEn + beAt * (tEn - tSL)
    tSL := tEn
    beD := true
if useBE and not beD and tDir == -1 and low <= tEn - beAt * (tSL - tEn)
    tSL := tEn
    beD := true
// 2) ¿se llenó la orden límite pendiente?""", 1)
assert i.count("beD := false") >= 4, i.count("beD := false")

(d / "estrategia-norlan-v3-2.pine").write_text(s)
(d / "indicador-norlan-v3-2.pine").write_text(i)
print("ok", i.count("beD := false"))
