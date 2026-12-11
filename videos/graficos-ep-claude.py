import sys, math, json, random, cairo
sys.path.insert(0, "/tmp/tb")
import top as T
from top import W, H, FPS, TAU, ease, clamp, PAL, text, rrect, card, paw, star, bubble, dog, compass

def head(c, x, y, s, tilt=0.0, col=(.95, .7, .4), tear=0.0, blink=False):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    ear = tuple(v * .7 for v in col)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 78, -10); c.rotate(sx * .35); c.scale(.55, 1.15); c.arc(0, 0, 50, 0, TAU); c.restore()
        c.set_source_rgb(*ear); c.fill()
    c.set_source_rgb(*col); c.arc(0, 0, 100, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()
    c.set_source_rgb(1, .95, .9); c.save(); c.translate(0, 45); c.scale(1.2, .8); c.arc(0, 0, 45, 0, TAU); c.restore(); c.fill()
    for sx in (-1, 1):
        if blink:
            c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.arc(sx * 38, -12, 14, .2, math.pi - .2); c.stroke()
        else:
            c.set_source_rgb(.12, .05, .2); c.arc(sx * 38, -15, 17, 0, TAU); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(sx * 38 + 6, -21, 6, 0, TAU); c.fill()
    c.set_source_rgb(.12, .05, .2); c.save(); c.translate(0, 22); c.scale(1.3, 1); c.arc(0, 0, 14, 0, TAU); c.restore(); c.fill()
    c.set_line_width(5); c.arc(-12, 48, 12, 0, math.pi); c.stroke(); c.arc(12, 48, 12, 0, math.pi); c.stroke()
    if tear > 0:
        for sx in (-1, 1):
            drop(c, sx * 44, 10 + 40 * tear, 14 * min(1, tear * 2))
    c.restore()

def drop(c, x, y, r, col=(.45, .8, 1)):
    if r <= 0: return
    c.move_to(x, y - r * 2.1); c.curve_to(x + r * .9, y - r * .8, x + r, y - r * .2, x + r, y + r * .1)
    c.arc(x, y + r * .1, r, 0, math.pi); c.curve_to(x - r, y - r * .2, x - r * .9, y - r * .8, x, y - r * 2.1)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(max(2, r * .15)); c.stroke()
    c.set_source_rgba(1, 1, 1, .7); c.arc(x - r * .35, y - r * .1, r * .22, 0, TAU); c.fill()

def heart(c, x, y, s, col=(1, .25, .45)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path()
    c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()

def person(c, x, y, s, col=(.3, .55, 1)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(1, .82, .66); c.arc(0, -70, 34, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*col); rrect(c, -45, -30, 90, 110, 30); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.stroke()
    c.restore()

def flag_jp(c, x, y, w, h):
    c.set_source_rgb(1, 1, 1); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(.74, 0, .18); c.arc(x + w / 2, y + h / 2, h * .3, 0, TAU); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def flag_hu(c, x, y, w, h):
    for i, col in enumerate([(.8, .16, .2), (1, 1, 1), (.28, .44, .27)]):
        c.set_source_rgb(*col); c.rectangle(x, y + i * h / 3, w, h / 3); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def ball(c, x, y, r, col=(1, .4, .2)):
    c.set_source_rgb(*col); c.arc(x, y, r, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(5); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(r * .15); c.arc(x, y, r * .7, -.6, .6); c.stroke(); c.arc(x, y, r * .7, math.pi - .6, math.pi + .6); c.stroke()

def bar(c, x, y, w, h, frac, col, label):
    c.set_source_rgba(1, 1, 1, .35); rrect(c, x, y, w, h, h / 2); c.fill()
    if frac > 0:
        c.set_source_rgb(*col); rrect(c, x, y, max(h, w * frac), h, h / 2); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); rrect(c, x, y, w, h, h / 2); c.stroke()
    text(c, label, x + w / 2, y - 50, 56)

def reuse(c, name, lt):
    T.S = [(0.0, name)]; T.DUR = 999
    T.draw(c, lt)

BG = {}
def bgfor(c, t, k):
    T.bg(c, t, *BG.get(k, ((1, .4, .6), (1, .75, .3))))

def comments(c, lt, msgs):
    for i, (m, col) in enumerate(msgs):
        p = ease((lt - i * .7) / .4)
        if p <= 0: continue
        c.save(); c.translate(110 + (i % 2) * 120, 110 + i * 250); c.scale(p, p)
        bubble(c, 0, 0, 760, 170, (1, 1, 1))
        c.set_source_rgb(*col); c.arc(90, 85, 55, 0, TAU); c.fill(); paw(c, 90, 85, .9, (1, 1, 1))
        text(c, m, 460, 85, 56, col=(.2, .1, .3), outline=(1, 1, 1), ow=2)
        c.restore()

# ---------------- LÁGRIMAS ----------------
def lag(c, k, t, lt):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    pal = [((1, .4, .6), (.6, .45, 1)), ((.35, .75, 1), (.6, .45, 1)), ((1, .5, .3), (1, .35, .6)), ((1, .85, .9), (1, .55, .65))]
    if k in (1, 2, 13, 16, 18, 19):
        name = {1: "study", 2: "logo", 13: None, 16: None, 18: None, 19: "follow"}[k]
        if name: return reuse(c, name, lt)
    T.bg(c, t, *pal[k % 4] if k != 0 else ((1, .35, .55), (1, .7, .3)))
    if k == 0:
        head(c, cx, cy + 60, 2.6 * pop, tilt=math.sin(lt * 2) * .08, tear=clamp(lt / 1.5))
        for i in range(5): heart(c, 150 + i * 195, 130 + 15 * math.sin(lt * 4 + i), .9 * ease((lt - .2 * i) / .4))
        text(c, "¡LLORA DE ALEGRÍA!", cx, H - 160, 92, col=(1, 1, 1), scale=ease((lt - .3) / .4))
    elif k == 3:
        text(c, "JAPÓN", cx, 100, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -300, -220, 600, 440); flag_jp(c, -220, -170, 440, 260)
        text(c, "Universidad Azabu", 0, 160, 60, col=(.74, 0, .18), outline=(1, 1, 1), ow=4); c.restore()
    elif k == 4:
        head(c, cx - 170, cy + 20, 1.9 * pop, tear=clamp(lt / 1.2))
        for i in range(3):
            head(c, cx + 150 + i * 110, cy + 230, .55 * ease((lt - .3 - .2 * i) / .4), tilt=math.sin(lt * 3 + i) * .15, col=(1, .8, .55))
        text(c, "Mamá con lagrimitas", cx, 90, 80, col=(1, 1, 1), scale=ease((lt - .2) / .4))
    elif k == 5:
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop)
        c.set_source_rgba(.8, .95, 1, .7); c.move_to(-110, -220); c.line_to(110, -220); c.line_to(200, 200); c.line_to(-200, 200); c.close_path(); c.fill_preserve()
        c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        for i in range(6):
            drop(c, -120 + i * 48, 150 - ((lt * 120 + i * 60) % 300), 20)
        c.restore()
        text(c, "¡EXPERIMENTO!", cx, 90, 100, col=(1, .9, .3), scale=pop)
    elif k == 6:
        p2 = ease((lt - 1.5) / .4)
        c.save(); c.translate(280, cy + 40); c.scale(pop, pop); card(c, -210, -250, 420, 500, fill=(.9, .95, 1))
        text(c, "ANTES", 0, -180, 64, col=(.2, .5, .95), outline=(1, 1, 1), ow=4); drop(c, 0, 40, 40); c.restore()
        if p2 > 0:
            c.save(); c.translate(W - 280, cy + 40); c.scale(p2, p2); card(c, -210, -250, 420, 500, fill=(1, .92, .95))
            text(c, "DESPUÉS", 0, -180, 64, col=(1, .25, .45), outline=(1, 1, 1), ow=4); drop(c, 0, 70, 90 + 6 * math.sin(lt * 5)); c.restore()
        text(c, "Midieron sus lágrimas", cx, 70, 70, col=(1, 1, 1), scale=ease((lt - .2) / .4))
    elif k == 7:
        c.save(); c.translate(cx, cy + 30); c.scale(pop, pop)
        c.set_source_rgb(1, 1, 1); c.arc(0, 0, 260, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(14); c.stroke()
        for i in range(12):
            a = i * TAU / 12; c.move_to(math.sin(a) * 220, -math.cos(a) * 220); c.line_to(math.sin(a) * 245, -math.cos(a) * 245); c.set_line_width(8); c.stroke()
        a1 = lt * 2.5; a2 = lt * .3
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(14); c.move_to(0, 0); c.line_to(math.sin(a2) * 130, -math.cos(a2) * 130); c.stroke()
        c.set_line_width(9); c.move_to(0, 0); c.line_to(math.sin(a1) * 200, -math.cos(a1) * 200); c.stroke()
        c.restore()
        text(c, "5 – 7 HORAS", cx, cy + 30, 120, family="Anton", col=(1, .3, .5), ow=10, scale=ease((lt - .4) / .4))
        text(c, "sin su dueño", cx, 90, 80, col=(1, .9, .3), scale=pop)
    elif k == 8:
        c.save(); c.translate(cx, cy + 60); c.scale(pop, pop)
        c.set_source_rgb(.55, .33, .2); rrect(c, -190, -330, 380, 620, 20); c.fill()
        op = clamp(lt / 1.2)
        c.set_source_rgb(1, .95, .7); rrect(c, -170, -310, 340, 580, 14); c.fill()
        c.set_source_rgb(.8, .5, .3); c.move_to(-170, -310); c.line_to(-170 + 340 * (1 - op * .7), -290); c.line_to(-170 + 340 * (1 - op * .7), 250); c.line_to(-170, 270); c.close_path(); c.fill()
        if op > .5: person(c, 40, 120, 2.0 * ease((op - .5) / .3))
        c.restore()
        text(c, "¿Y qué pasó?", cx, 80, 96, col=(1, 1, 1), scale=pop)
    elif k == 9:
        rnd = random.Random(3)
        for i in range(30):
            x = rnd.uniform(40, W - 40); sp = rnd.uniform(200, 420)
            drop(c, x, (rnd.uniform(0, H) + lt * sp) % (H + 120) - 60, rnd.uniform(14, 30))
        head(c, cx, cy + 40, 2.2 * pop, tear=1.0)
        text(c, "¡MÁS LÁGRIMAS!", cx, 90, 100, col=(1, .9, .3), scale=pop)
    elif k == 10:
        p2 = ease((lt - .9) / .4)
        c.save(); c.translate(280, cy + 40); c.scale(pop, pop); card(c, -210, -260, 420, 520, fill=(.85, 1, .88))
        person(c, 0, 20, 1.6, (1, .3, .5)); text(c, "Su dueño", 0, -200, 60, col=(.1, .6, .25), outline=(1, 1, 1), ow=4)
        c.set_source_rgb(.1, .7, .3); c.set_line_width(24); c.move_to(80, 170); c.line_to(120, 210); c.line_to(190, 120); c.stroke(); c.restore()
        if p2 > 0:
            c.save(); c.translate(W - 280, cy + 40); c.scale(p2, p2); card(c, -210, -260, 420, 520, fill=(1, .88, .88))
            person(c, 0, 20, 1.6, (.6, .6, .7)); text(c, "Un conocido", 0, -200, 56, col=(.8, .1, .2), outline=(1, 1, 1), ow=4)
            c.set_source_rgb(.85, .1, .2); c.set_line_width(24); c.move_to(100, 120); c.line_to(190, 210); c.move_to(190, 120); c.line_to(100, 210); c.stroke(); c.restore()
    elif k == 11:
        heart(c, cx, cy + 40, 6.5 * pop * (1 + .05 * math.sin(lt * 6)))
        text(c, "Tu humano", cx, cy + 0, 84, scale=pop); text(c, "favorito", cx, cy + 90, 84, scale=pop)
    elif k == 12:
        for i in range(8):
            a = i * TAU / 8 + lt * .5
            heart(c, cx + math.cos(a) * 340, cy + 40 + math.sin(a) * 300, .8)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop)
        c.set_source_rgb(1, .3, .55); c.arc(0, 0, 200, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        c.restore()
        text(c, "OXITOCINA", cx, cy + 10, 96, family="Anton", col=(1, 1, 1), ow=10, scale=pop)
        text(c, "la hormona del amor", cx, H - 160, 72, col=(1, .9, .3), scale=ease((lt - 1.2) / .4))
    elif k == 14:
        reuse(c, "wow", lt)
    elif k == 15:
        for i in range(3):
            p = ease((lt - i * .4) / .4)
            person(c, 250 + i * 290, cy + 120, 2.0 * p, PAL[i])
            heart(c, 250 + i * 290, cy - 160 - 20 * math.sin(lt * 4 + i), 1.0 * p)
        text(c, "¡Queremos cuidarlo!", cx, 80, 84, col=(1, 1, 1), scale=ease((lt - .6) / .4))
    elif k == 17:
        c.save(); c.translate(cx, cy + 80); c.scale(pop, pop)
        c.set_source_rgb(1, .95, .85); c.rectangle(-260, -120, 520, 330); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        c.set_source_rgb(.9, .3, .35); c.move_to(-320, -110); c.line_to(0, -330); c.line_to(320, -110); c.close_path(); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.stroke()
        heart(c, 0, 40, 2.2 * (1 + .06 * math.sin(lt * 6))); c.restore()
        text(c, "Mírale los ojitos", cx, 80, 84, col=(1, 1, 1), scale=ease((lt - .3) / .4))

def lag_draw(c, t, lt, k):
    if k == 13:
        T.bg(c, t, (.4, .7, 1), (.6, .45, 1))
        pop = ease(lt / .45); cx, cy = W / 2, H / 2
        c.save(); c.translate(cx + 120, cy - 120); c.rotate(.6); c.scale(pop, pop)
        c.set_source_rgb(.9, .95, 1); rrect(c, -40, -200, 80, 260, 30); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(8); c.stroke()
        c.set_source_rgb(1, .3, .55); rrect(c, -55, -290, 110, 100, 40); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.stroke()
        c.restore()
        drop(c, cx - 30, cy + ((lt * 200) % 220), 26, (1, .55, .75))
        head(c, cx - 120, cy + 280, 1.1 * pop, tear=clamp((lt - 1) / 1))
        text(c, "+ oxitocina = + lágrimas", cx, 80, 74, col=(1, .9, .3), scale=pop)
    elif k == 16:
        T.bg(c, t, (1, .5, .6), (1, .7, .3))
        pop = ease(lt / .45); cx, cy = W / 2, H / 2
        person(c, cx - 200, cy + 120, 2.4 * pop, (.3, .55, 1)); dog(c, cx + 140, cy + 230, 1.8 * pop)
        heart(c, cx, cy - 120 - 20 * math.sin(lt * 4), 3.0 * ease((lt - .4) / .4))
        text(c, "Más amor", cx, 80, 96, col=(1, 1, 1), scale=pop)
    elif k == 18:
        T.bg(c, t, (.35, .65, 1), (.4, .9, .7))
        comments(c, lt, [("¡El mío llora al verme!", PAL[2]), ("Ahora entiendo todo", PAL[1]), ("Me hiciste llorar a mí", PAL[0])])
    else:
        lag(c, k, t, lt)

# ---------------- CABEZA ----------------
def cab_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 1: return reuse(c, "logo", lt)
    if k == 7: return reuse(c, "wow", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((.55, .4, 1), (1, .4, .7)), ((.3, .85, .75), (.3, .55, 1)), ((1, .75, .2), (1, .45, .45)), ((.4, .85, .9), (.5, .5, 1))]
    T.bg(c, t, *pals[k % 4])
    if k == 0:
        head(c, cx, cy + 60, 2.6 * pop, tilt=.35 * math.sin(clamp(lt / .8) * math.pi / 2) + .05 * math.sin(lt * 3))
        text(c, "?", cx + 330, cy - 160 - 15 * math.sin(lt * 4), 220, family="Anton", col=(1, .9, .3), ow=12, scale=ease((lt - .4) / .4))
        text(c, "¿ES UN GENIO?", cx, 90, 100, col=(1, 1, 1), scale=ease((lt - .6) / .4))
    elif k == 2:
        text(c, "HUNGRÍA", cx, 90, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 60); c.scale(pop, pop); card(c, -300, -230, 600, 460); flag_hu(c, -220, -180, 440, 270)
        text(c, "Budapest", 0, 150, 70, col=(.8, .16, .2), outline=(1, 1, 1), ow=4); c.restore()
        if lt > 2: text(c, "40 perros", cx, H - 160, 76, col=(1, 1, 1), scale=ease((lt - 2) / .4))
    elif k == 3:
        c.save(); c.translate(cx - 170, cy + 40); c.scale(pop, pop); card(c, -180, -200, 360, 400)
        c.set_source_rgb(1, .3, .4); rrect(c, -180, -200, 360, 100, 40); c.fill()
        text(c, "3", 0, 40, 200, family="Anton", col=(.2, .1, .3), outline=(1, 1, 1), ow=2); text(c, "MESES", 0, 150, 56, col=(.2, .1, .3), outline=(1, 1, 1), ow=2)
        c.restore()
        ball(c, cx + 230, cy - 60, 80 * pop)
        c.save(); c.translate(cx + 230, cy + 160); c.rotate(math.sin(lt * 3) * .2); c.scale(pop, pop)
        c.set_source_rgb(.3, .7, 1); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-110, 0); c.curve_to(-40, -60, 40, 60, 110, 0); c.stroke(); c.restore()
        text(c, "Aprender nombres", cx, 80, 80, col=(1, 1, 1), scale=pop)
    elif k == 4:
        for i, s in enumerate(["0", "1", "¿2?"]):
            text(c, s, 230 + i * 310, cy, 200, family="Anton", col=(1, .9, .3), ow=10, scale=ease((lt - i * .5) / .4))
        if lt > 1.8:
            p = ease((lt - 1.8) / .3)
            c.set_source_rgba(.9, .1, .2, .9); c.set_line_width(40 * p); c.move_to(160, 200); c.line_to(W - 160, H - 200); c.move_to(W - 160, 200); c.line_to(160, H - 200); c.stroke()
        text(c, "La mayoría... no", cx, 90, 84, col=(1, 1, 1), scale=pop)
    elif k == 5:
        for i in range(7):
            a = -math.pi / 2 + (i - 3) * .32
            star(c, cx + math.cos(a) * 380, cy + 420 + math.sin(a) * 380, 60 * ease((lt - i * .15) / .4), PAL[i % 6])
        text(c, "7 GENIOS", cx, cy + 40, 150, family="Anton", col=(1, .9, .3), ow=12, scale=pop)
        text(c, "+10 nombres", cx, cy + 200, 90, scale=ease((lt - 1) / .4))
    elif k == 6:
        n = int(54 * clamp((lt - .3) / 2.2))
        text(c, str(n), cx, cy - 20, 300, family="Anton", col=(1, .9, .3), ow=14, scale=pop)
        text(c, "juguetes", cx, cy + 170, 90, scale=pop)
        text(c, "WHISKY", cx, 90, 100, col=(1, 1, 1), scale=pop)
        rnd = random.Random(5)
        for i in range(min(n, 18)):
            ball(c, rnd.uniform(80, W - 80), H - 60 - rnd.uniform(0, 80), 34, PAL[i % 6])
    elif k == 8:
        bubble(c, 100, 120, 720, 200, (1, 1, 1))
        text(c, "¡Trae la pelota!", 460, 220, 80, col=(.2, .1, .3), outline=(1, 1, 1), ow=2, scale=pop)
        head(c, cx + 220, cy + 250, 1.5 * pop, tilt=.3 * clamp((lt - .8) / .6))
        ball(c, 220, cy + 260, 90 * pop)
    elif k == 9:
        bar(c, 140, cy - 90, W - 280, 110, .43 * clamp(lt / 1.4), (1, .3, .5), "Perros genios")
        text(c, f"{int(43 * clamp(lt / 1.4))} de cada 100", cx, cy + 150, 110, family="Anton", col=(1, .9, .3), ow=10)
    elif k == 10:
        bar(c, 140, 230, W - 280, 100, .43, (1, .3, .5), "Genios: 43")
        bar(c, 140, 560, W - 280, 100, .02 * clamp(lt / .8), (.6, .6, .7), "Los demás: 2")
    elif k in (11, 12):
        c.save(); c.translate(cx - 160, cy + 120); c.scale(pop, pop)
        c.set_source_rgb(1, .65, .75)
        for (bx, by, br) in [(-70, -30, 90), (40, -60, 100), (120, 10, 80), (-10, 40, 95), (-110, 50, 70)]:
            c.arc(bx, by, br, 0, TAU); c.fill()
        c.set_source_rgb(.85, .4, .55); c.set_line_width(8)
        for i in range(5):
            c.move_to(-150 + i * 60, -40); c.curve_to(-120 + i * 60, 0, -170 + i * 60, 40, -140 + i * 60, 80); c.stroke()
        c.restore()
        for i, r in enumerate([30, 45, 60]):
            c.set_source_rgb(1, 1, 1); c.arc(cx + 40 + i * 60, cy - 30 - i * 70, r * pop, 0, TAU); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(cx + 250, cy - 230, 160 * pop, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(8); c.stroke()
        if k == 12 or lt > 1.5: ball(c, cx + 250, cy - 230, 80 * ease((lt - (0 if k == 12 else 1.5)) / .4))
        text(c, "Está recordando", cx, H - 160, 84, col=(1, .9, .3), scale=pop)
    elif k == 13:
        person(c, cx - 180, cy + 160, 2.8 * pop, (.3, .55, 1))
        c.set_source_rgb(1, 1, 1); c.arc(cx + 220, cy - 160, 150 * pop, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(8); c.stroke()
        text(c, "...", cx + 220, cy - 170, 140, col=(.2, .1, .3), outline=(1, 1, 1), ow=2, scale=pop)
        text(c, "¡Como tú!", cx, 80, 100, col=(1, .9, .3), scale=pop)
    elif k in (14, 15):
        head(c, 300, cy + 80, 1.6 * pop, tilt=-.35 * clamp(lt / .6))
        head(c, W - 300, cy + 80, 1.6 * ease((lt - .4) / .4), tilt=.35 * clamp((lt - .4) / .6), col=(.85, .6, .35))
        text(c, "IZQUIERDA", 300, H - 160, 66, col=(1, .9, .3), scale=pop); text(c, "DERECHA", W - 300, H - 160, 66, col=(1, .9, .3), scale=ease((lt - .4) / .4))
        text(c, "Siempre el mismo lado", cx, 80, 76, scale=pop)
    elif k == 16:
        ball(c, cx - 200, cy + 60, 130 * pop)
        c.save(); c.translate(cx + 160, cy + 40); c.scale(pop, pop); card(c, -160, -60, 320, 120, fill=(1, .9, .3)); text(c, "«Pelota»", 0, 0, 70, col=(.2, .1, .3), outline=(1, 1, 1), ow=2); c.restore()
        text(c, "¡HAZ LA PRUEBA!", cx, 90, 100, col=(1, 1, 1), scale=pop)
    elif k == 17:
        comments(c, lt, [("¡La inclina a la derecha!", PAL[2]), ("El mío es un genio", PAL[1]), ("Voy a probar ya", PAL[0])])


# ---------------- NARIZ ----------------
def nose(c, x, y, s, seed=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -70); c.curve_to(90, -75, 120, -20, 95, 20); c.curve_to(70, 60, 20, 70, 0, 75)
    c.curve_to(-20, 70, -70, 60, -95, 20); c.curve_to(-120, -20, -90, -75, 0, -70); c.close_path()
    c.set_source_rgb(.18, .12, .16); c.fill_preserve(); c.save(); c.clip()
    rnd = random.Random(seed)
    for i in range(90):
        px, py = rnd.uniform(-110, 110), rnd.uniform(-75, 75)
        c.set_source_rgba(.32, .24, .3, 1); c.arc(px, py, rnd.uniform(4, 9), 0, TAU); c.fill()
    c.restore()
    c.set_source_rgb(.05, .03, .05)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 45, 5); c.rotate(sx * .5); c.scale(1, .55); c.arc(0, 0, 26, 0, TAU); c.restore(); c.fill()
    c.set_source_rgba(1, 1, 1, .35); c.save(); c.translate(-30, -45); c.scale(1.6, .6); c.arc(0, 0, 14, 0, TAU); c.restore(); c.fill()
    c.restore()

def fprint(c, x, y, s, col=(.2, .5, .95)):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*col); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(1, 9):
        c.save(); c.scale(.75, 1); c.arc(0, 10, i * 13, math.pi * (1.05 + .02 * i), math.pi * (1.95 - .02 * i)); c.restore(); c.stroke()
        c.save(); c.scale(.75, 1); c.arc(0, 10, i * 13, .15, math.pi - .15 - .02 * i); c.restore(); c.stroke()
    c.restore()

def phone(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(.15, .15, .2); rrect(c, -90, -170, 180, 340, 30); c.fill()
    c.set_source_rgb(.85, .95, 1); rrect(c, -78, -150, 156, 290, 18); c.fill()
    c.restore()

def nar_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 5: return reuse(c, "study", lt)
    if k == 17: return reuse(c, "follow", lt)
    pals = [((.35, .75, 1), (.6, .45, 1)), ((1, .5, .3), (1, .35, .6)), ((.3, .85, .75), (.3, .55, 1)), ((1, .75, .2), (1, .45, .45))]
    T.bg(c, t, *pals[k % 4])
    if k == 0:
        nose(c, cx - 190, cy + 40, 1.9 * pop); fprint(c, cx + 220, cy + 40, 1.6 * ease((lt - .5) / .4))
        text(c, "=", cx + 20, cy + 40, 160, family="Anton", col=(1, .9, .3), scale=ease((lt - .3) / .4))
        text(c, "¡HUELLA DIGITAL!", cx, 90, 100, col=(1, 1, 1), scale=pop)
    elif k == 1:
        c.save(); c.translate(cx, cy + 30); c.rotate(lt * .3); c.set_source_rgb(.3, .6, 1); c.arc(0, 0, 250 * pop, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        c.set_source_rgb(.3, .85, .4)
        for (px, py, r) in [(-80, -60, 90), (90, 40, 110), (-40, 130, 60)]: c.arc(px * pop, py * pop, r * pop, 0, TAU); c.fill()
        c.restore(); nose(c, cx, cy + 30, 1.1 * ease((lt - .4) / .4))
        text(c, "1 en el mundo", cx, 90, 96, col=(1, .9, .3), scale=pop)
    elif k == 3:
        nose(c, cx, cy + 30, 3.3 * pop)
        mx = cx - 120 + 150 * math.sin(lt * 1.6); my = cy - 20 + 80 * math.cos(lt * 1.3)
        c.set_source_rgba(.8, .95, 1, .35); c.arc(mx, my, 110, 0, TAU); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.arc(mx, my, 110, 0, TAU); c.stroke()
        c.set_line_width(28); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(mx + 80, my + 80); c.line_to(mx + 170, my + 170); c.stroke()
        text(c, "rayitas · bolitas · surcos", cx, 80, 70, scale=pop)
    elif k == 4:
        for i in range(3):
            p = ease((lt - i * .35) / .4); nose(c, 200 + i * 340, cy + 30, .95 * p, seed=i + 3)
            text(c, ["A", "B", "C"][i], 200 + i * 340, cy + 200, 80, col=(1, .9, .3), scale=p)
        text(c, "¡Todas distintas!", cx, 90, 96, scale=pop)
    elif k == 6:
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -330, -230, 660, 430, fill=(.15, .18, .3))
        nose(c, -140, -10, 1.0); fprint(c, 160, -10, 1.0, (.4, 1, .6))
        c.set_source_rgba(.4, 1, .6, .8); c.set_line_width(8); y = -200 + (lt * 260) % 400; c.move_to(-300, y); c.line_to(300, y); c.stroke()
        text(c, "¡COINCIDE!", 0, 160, 64, col=(.4, 1, .6), outline=(.1, .1, .2), ow=4); c.restore()
        text(c, "Reconoce a cada perro", cx, 80, 76, scale=pop)
    elif k == 7:
        for i, (lbl, xx) in enumerate([("Cachorro", 260), ("Adulto", W - 260)]):
            p = ease((lt - i * .6) / .4); nose(c, xx, cy + 30, 1.3 * p, seed=7)
            text(c, lbl, xx, cy + 220, 64, col=(1, .9, .3), scale=p)
        text(c, "=", cx, cy + 30, 160, family="Anton", scale=ease((lt - 1) / .4))
        text(c, "¡No cambia!", cx, 80, 96, scale=pop)
    elif k in (8, 9):
        phone(c, cx, cy + 40, 2.2 * pop); nose(c, cx, cy + 20, .9 * pop)
        c.set_source_rgba(.2, .9, .5, .9); c.set_line_width(6); y = cy - 140 + (lt * 200) % 300; c.move_to(cx - 150, y); c.line_to(cx + 150, y); c.stroke()
        text(c, "Escanea la nariz" if k == 8 else "¡Encuentra perritos!", cx, 80, 84, scale=pop)
    elif k in (10, 11, 12):
        person(c, 230, cy + 160, 2.0, (.25, .7, .9))
        dog(c, cx + 40, cy + 230, 1.6 * pop)
        if k >= 11: phone(c, W - 250, cy - 40, 1.2 * ease(lt / .4))
        if k == 12:
            for i in range(3): person(c, W - 300 + i * 110, cy + 200, 1.2 * ease((lt - i * .2) / .4), PAL[i])
            heart(c, W - 190, cy - 180, 1.4 * pop)
        text(c, ["Llega perdido...", "Foto a la nariz", "¡Aparece su familia!"][k - 10], cx, 80, 84, col=(1, .9, .3), scale=pop)
    elif k == 13:
        labels = ["gato", "vaca", "lobo"]
        for i in range(3):
            p = ease((lt - i * .5) / .4); x = 200 + i * 340
            c.save(); c.translate(x, cy + 40); c.scale(p, p); card(c, -150, -170, 300, 340); nose(c, 0, -20, .9, seed=11 + i); text(c, labels[i], 0, 120, 64, col=(.3, .2, .4), outline=(1, 1, 1), ow=3); c.restore()
        text(c, "¡Ellos también!", cx, 80, 96, scale=pop)
    elif k in (14, 15):
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop)
        c.set_source_rgba(.8, .93, 1, .85); rrect(c, -330, -250, 660, 460, 20); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(24); c.stroke()
        c.set_line_width(12); c.move_to(0, -250); c.line_to(0, 210); c.move_to(-330, -20); c.line_to(330, -20); c.stroke()
        c.set_source_rgba(.5, .55, .7, .55); c.save(); c.translate(-120, 60); c.scale(1.4, 1); c.arc(0, 0, 70, 0, TAU); c.restore(); c.fill()
        if k == 15:
            c.set_source_rgb(1, .3, .5); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(80, 120); c.curve_to(120, 40, 160, 160, 200, 80); c.curve_to(230, 30, 250, 140, 290, 100); c.stroke()
        c.restore()
        text(c, "¡Su firma!" if k == 15 else "La ventana...", cx, 80, 100, col=(1, .9, .3), scale=pop)
    elif k == 16:
        comments(c, lt, [("¡Mi ventana está llena!", PAL[2]), ("No sabía que era única", PAL[1]), ("Mi perro firma todo jaja", PAL[0])])

# ---------------- GENÉRICO ----------------
def wave(c, x, y, w, amp, col, lt, freq=3):
    c.set_source_rgb(*col); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(0, int(w) + 1, 10):
        yy = y + amp * math.sin(i / w * TAU * freq + lt * 6)
        (c.move_to if i == 0 else c.line_to)(x + i, yy)
    c.stroke()

def brain(c, x, y, s, left=(1, .65, .75), right=(1, .65, .75)):
    c.save(); c.translate(x, y); c.scale(s, s)
    for side, col in ((-1, left), (1, right)):
        c.set_source_rgb(*col)
        for (bx, by, br) in [(60, -40, 70), (90, 30, 60), (40, 60, 55), (30, -10, 60)]:
            c.arc(side * bx, by, br, 0, TAU); c.fill()
    c.set_source_rgb(.85, .4, .55); c.set_line_width(8); c.move_to(0, -110); c.line_to(0, 110); c.stroke()
    c.restore()

def check(c, x, y, s, ok=True):
    c.set_line_width(26 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok:
        c.set_source_rgb(.1, .75, .3); c.move_to(x - 40 * s, y); c.line_to(x - 10 * s, y + 35 * s); c.line_to(x + 50 * s, y - 40 * s)
    else:
        c.set_source_rgb(.9, .1, .2); c.move_to(x - 40 * s, y - 40 * s); c.line_to(x + 40 * s, y + 40 * s); c.move_to(x + 40 * s, y - 40 * s); c.line_to(x - 40 * s, y + 40 * s)
    c.stroke()

def jar(c, x, y, s, col=(.8, .95, 1), lbl=""):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, .9); rrect(c, -70, -90, 140, 180, 25); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(7); c.stroke()
    c.set_source_rgb(.55, .35, .9); rrect(c, -80, -120, 160, 40, 12); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.stroke()
    if lbl: text(c, lbl, 0, 10, 40, col=(.2, .1, .3), outline=(1, 1, 1), ow=2)
    c.restore()

def bigtext(c, s, lt, y=None, size=150, col=(1, .9, .3)):
    text(c, s, W / 2, y or H / 2, size, family="Anton", col=col, ow=12, scale=ease(lt / .4))

def scanner(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(.92, .94, 1); c.arc(0, 0, 230, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
    c.set_source_rgb(.2, .25, .4); c.arc(0, 0, 130, 0, TAU); c.fill()
    c.set_source_rgba(.3, .9, 1, .5 + .4 * math.sin(lt * 6)); c.set_line_width(14); c.arc(0, 0, 180, 0, TAU); c.stroke()
    c.restore()

def pal_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 9: return reuse(c, "wow", lt)
    if k == 19: return reuse(c, "follow", lt)
    pals = [((.55, .4, 1), (1, .4, .7)), ((.35, .75, 1), (.6, .45, 1)), ((1, .5, .3), (1, .35, .6)), ((.3, .85, .75), (.3, .55, 1))]
    T.bg(c, t, *pals[k % 4])
    if k == 0:
        head(c, cx + 200, cy + 120, 1.7 * pop, tilt=.25 * math.sin(lt * 2))
        bubble(c, 60, 140, 560, 190, (1, 1, 1)); text(c, "¡Muy bien!", 340, 235, 90, col=(1, .3, .5), outline=(1, 1, 1), ow=2, scale=pop)
        text(c, "¡TE ENTIENDE!", cx, H - 160, 96, col=(1, .9, .3), scale=ease((lt - .4) / .4))
    elif k == 1:
        wave(c, 120, cy - 60, 840, 60 * pop, (1, .9, .3), lt); wave(c, 120, cy + 120, 840, 25 * pop, (1, 1, 1), lt, 5)
        text(c, "¿Y el tono?", cx, 90, 100, scale=pop)
    elif k == 3:
        text(c, "HUNGRÍA", cx, 80, 96, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -280, -200, 560, 400); flag_hu(c, -200, -150, 400, 240); text(c, "13 perros", 0, 140, 66, col=(.8, .16, .2), outline=(1, 1, 1), ow=4); c.restore()
    elif k in (4, 5):
        scanner(c, cx, cy + 40, 1.6 * pop, lt); head(c, cx, cy + 40, .9 * pop, blink=(k == 5))
        text(c, "Máquina que mira el cerebro" if k == 4 else "¡Ni un poquito!", cx, 80, 70 if k == 4 else 96, scale=pop)
    elif k == 6:
        for i, w in enumerate(["¡Muy bien!", "¡Qué listo!"]):
            p = ease((lt - i * .6) / .4); bubble(c, 80 + i * 260, 150 + i * 330, 620, 170, (1, 1, 1))
            text(c, w, 390 + i * 260, 235 + i * 330, 80, col=(1, .3, .5), outline=(1, 1, 1), ow=2, scale=p)
    elif k == 7:
        for i, w in enumerate(["«tal»", "«como si»", "«aún»"]):
            p = ease((lt - i * .4) / .4); text(c, w, 220 + i * 320, cy, 90, col=(.85, .85, .95), scale=p)
        text(c, "Palabras sin sentido", cx, 80, 80, scale=pop)
    elif k == 8:
        c.save(); c.translate(280, cy + 40); c.scale(pop, pop); card(c, -220, -220, 440, 440, fill=(1, .95, .7)); text(c, "Alegre", 0, -150, 60, col=(1, .5, .1), outline=(1, 1, 1), ow=3); c.restore()
        wave(c, 120, cy + 60, 320, 70 * pop, (1, .5, .1), lt, 4)
        c.save(); c.translate(W - 280, cy + 40); c.scale(ease((lt - .8) / .4), ease((lt - .8) / .4)); card(c, -220, -220, 440, 440, fill=(.85, .88, .95)); text(c, "Seria", 0, -150, 60, col=(.3, .35, .5), outline=(1, 1, 1), ow=3); c.restore()
        if lt > .8: wave(c, W - 440, cy + 60, 320, 10, (.3, .35, .5), lt, 2)
    elif k in (10, 11):
        brain(c, cx, cy + 40, 2.2 * pop, left=(1, .4, .6) if k == 10 else (1, .75, .8), right=(.4, .7, 1) if k == 11 else (.75, .85, 1))
        text(c, "PALABRA" if k == 10 else "TONO", cx + (-220 if k == 10 else 220), H - 160, 80, col=(1, .9, .3), scale=pop)
        text(c, "Un lado entiende..." if k == 10 else "...el otro escucha", cx, 80, 80, scale=pop)
    elif k == 12:
        brain(c, 280, cy + 40, 1.4 * pop); person(c, W - 280, cy + 150, 2.2 * pop)
        text(c, "=", cx, cy + 40, 160, family="Anton", scale=pop); text(c, "¡Como nosotros!", cx, 80, 96, scale=pop)
    elif k == 13:
        reuse(c, "mystery", lt)
    elif k == 14:
        brain(c, cx, cy + 40, 2.0 * pop, left=(1, .4, .6), right=(.4, .7, 1))
        for i in range(10):
            a = i * TAU / 10 + lt; r = 260 + 30 * math.sin(lt * 5 + i)
            star(c, cx + math.cos(a) * r, cy + 40 + math.sin(a) * r * .8, 28, PAL[i % 6])
        text(c, "¡FELIZ DE VERDAD!", cx, 80, 90, col=(1, .9, .3), scale=pop)
    elif k == 15:
        text(c, "Palabra bonita", cx, cy - 120, 84, scale=pop); text(c, "+", cx, cy, 110, family="Anton", scale=pop)
        text(c, "Voz alegre", cx, cy + 120, 84, col=(1, .9, .3), scale=ease((lt - .6) / .4))
    elif k == 16:
        c.save(); c.translate(280, cy + 40); c.scale(pop, pop); card(c, -220, -230, 440, 460, fill=(.88, .9, .95)); text(c, "«muy bien...»", 0, -100, 56, col=(.3, .35, .5), outline=(1, 1, 1), ow=3); c.restore()
        check(c, 280, cy + 140, 1.2 * pop, False)
        p = ease((lt - 1) / .4); c.save(); c.translate(W - 280, cy + 40); c.scale(p, p); card(c, -220, -230, 440, 460, fill=(1, .95, .7)); text(c, "«¡MUY BIEN!»", 0, -100, 56, col=(1, .4, .1), outline=(1, 1, 1), ow=3); c.restore()
        if p > 0: check(c, W - 280, cy + 140, 1.2 * p, True)
    elif k == 17:
        for i in range(6): heart(c, 150 + i * 155, cy + 200 - 20 * math.sin(lt * 5 + i), .9 * pop)
        text(c, "¡Con alegría!", cx, cy - 40, 120, family="Anton", col=(1, .9, .3), ow=12, scale=pop)
    elif k == 18:
        comments(c, lt, [("¡Entiende «paseo»!", PAL[2]), ("El mío sabe su nombre", PAL[1]), ("Y «galleta» jaja", PAL[0])])

def est_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 8: return reuse(c, "mystery", lt)
    if k == 19: return reuse(c, "follow", lt)
    pals = [((.3, .85, .75), (.3, .55, 1)), ((1, .75, .2), (1, .45, .45)), ((.55, .4, 1), (1, .4, .7)), ((.35, .75, 1), (.6, .45, 1))]
    T.bg(c, t, *pals[k % 4])
    if k == 0:
        person(c, cx + 220, cy + 160, 2.6 * pop, (.5, .5, .7))
        for i in range(4):
            c.set_source_rgba(.6, .9, .6, .6); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            yy = cy - 40 + i * 50; c.move_to(cx + 80, yy)
            for j in range(1, 8): c.line_to(cx + 80 - j * 40, yy + 15 * math.sin(j + lt * 6))
            c.stroke()
        nose(c, 200, cy + 40, 1.0 * pop)
        text(c, "¡HUELE TU ESTRÉS!", cx, 80, 96, col=(1, .9, .3), scale=pop)
    elif k == 1:
        c.save(); c.translate(cx - 200, cy + 40); c.scale(pop, pop); card(c, -180, -200, 360, 400); person(c, 0, 80, 1.5, (.5, .5, .7)); check(c, 0, -150, .8, False); c.restore()
        nose(c, cx + 220, cy + 40, 1.4 * ease((lt - .5) / .4)); check(c, cx + 220, cy - 150, .9 * ease((lt - .7) / .4), True)
        text(c, "No lo ve... ¡lo huele!", cx, 80, 84, scale=pop)
    elif k == 3:
        text(c, "IRLANDA DEL NORTE", cx, 80, 84, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 50); c.scale(pop, pop); card(c, -300, -210, 600, 420)
        c.set_source_rgb(.3, .7, .4); c.save(); c.translate(0, -10); c.scale(1.3, 1); c.arc(0, 0, 120, 0, TAU); c.restore(); c.fill()
        text(c, "Belfast", 0, 150, 60, col=(.2, .5, .3), outline=(1, 1, 1), ow=3); c.restore()
    elif k == 4:
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -360, -170, 720, 340, fill=(1, 1, 1))
        text(c, "37 × 48 = ?", 0, 0, 120, family="Anton", col=(.2, .1, .3), outline=(1, 1, 1), ow=2); c.restore()
        for i in range(3): drop(c, 160 + i * 380, 180 + 30 * math.sin(lt * 4 + i), 22)
        text(c, "¡Problema difícil!", cx, 80, 90, scale=pop)
    elif k == 5:
        for i, l in enumerate(["ANTES", "DESPUÉS"]):
            p = ease((lt - i * .6) / .4); jar(c, 330 + i * 420, cy + 60, 1.4 * p, (.8, .95, 1) if i == 0 else (1, .85, .85), l)
        text(c, "Aliento y sudor", cx, 80, 90, scale=pop)
    elif k in (6, 7):
        for i in range(3):
            jar(c, 220 + i * 320, cy - 20, 1.0 * ease((lt - i * .2) / .4), (1, .85, .85) if i == 1 else (.8, .95, 1))
        dx = 220 + min(2, int(lt * 1.2) % 3) * 320 if k == 6 else 540
        dog(c, dx - 60, cy + 260, 1.4)
        if k == 7: check(c, 540, cy - 200, 1.0 * pop, True)
        text(c, "¿Cuál es el de estrés?" if k == 6 else "¡Encontrarlo!", cx, 80, 84, scale=pop)
    elif k == 9:
        check(c, cx, cy + 40, 3.5 * pop, True); text(c, "¡ACERTARON!", cx, 80, 100, col=(1, .9, .3), scale=pop)
    elif k == 10:
        n = int(675 * clamp(lt / 1.8)); bigtext(c, f"{n} / 720", lt, size=170)
        text(c, "pruebas", cx, cy + 150, 80, scale=pop)
    elif k == 11:
        bar(c, 140, cy - 40, W - 280, 120, .9375 * clamp(lt / 1.2), (.1, .75, .3), "")
        bigtext(c, "93%", lt, y=cy + 190, size=170)
        text(c, "¡Casi siempre!", cx, 80, 96, scale=pop)
    elif k == 12:
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop)
        c.set_source_rgb(1, 1, 1); c.arc(0, 0, 230, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(12); c.stroke()
        c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(0, 0); c.line_to(0, -150); c.stroke()
        a = lt * 4; c.set_line_width(9); c.move_to(0, 0); c.line_to(math.sin(a) * 190, -math.cos(a) * 190); c.stroke(); c.restore()
        text(c, "¡Pocos minutos!", cx, 80, 96, col=(1, .9, .3), scale=pop)
    elif k in (13, 14):
        person(c, 280, cy + 160, 2.4 * pop, (.5, .5, .7))
        for i in range(5):
            r = 60 + ((lt * 80 + i * 50) % 250)
            c.set_source_rgba(.6, .9, .6, max(0, .7 - r / 400)); c.arc(280, cy - 20, r, 0, TAU); c.fill()
        if k == 14: nose(c, W - 260, cy + 40, 1.3 * pop)
        text(c, "Tu olor cambia" if k == 13 else "¡Y tu perro lo nota!", cx, 80, 90, scale=pop)
    elif k == 15:
        person(c, 330, cy + 160, 2.4 * pop, (.5, .5, .7)); dog(c, cx + 200, cy + 250, 1.8 * pop)
        heart(c, cx, cy - 150 - 15 * math.sin(lt * 4), 2.0 * ease((lt - .4) / .4))
        text(c, "Llega a cuidarte", cx, 80, 90, scale=pop)
    elif k in (16, 17):
        heart(c, cx, cy + 40, 6.0 * pop * (1 + .05 * math.sin(lt * 6)))
        text(c, "¡No es casualidad!" if k == 17 else "Viene a buscarte", cx, cy + 30, 80, scale=pop)
    elif k == 18:
        comments(c, lt, [("¡El mío me abraza!", PAL[2]), ("Sabe cuando estoy mal", PAL[1]), ("Por eso lo amo", PAL[0])])

def yawn_face(c, x, y, s, open_=1.0, col=(1, .82, .66)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col); c.arc(0, 0, 100, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()
    c.set_line_width(6)
    for sx in (-1, 1): c.arc(sx * 38, -20, 14, .2, math.pi - .2); c.stroke()
    c.set_source_rgb(.5, .1, .2); c.save(); c.translate(0, 45); c.scale(1, max(.15, open_)); c.arc(0, 0, 35, 0, TAU); c.restore(); c.fill()
    c.restore()

def eye(c, x, y, s, look=0.0, heart_=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(1, 1, 1); c.save(); c.scale(1.4, 1); c.arc(0, 0, 60, 0, TAU); c.restore(); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()
    if heart_: heart(c, look * 20, 5, .7)
    else:
        c.set_source_rgb(.35, .2, .1); c.arc(look * 20, 0, 34, 0, TAU); c.fill(); c.set_source_rgb(.05, .02, .05); c.arc(look * 20, 0, 18, 0, TAU); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(look * 20 + 10, -12, 8, 0, TAU); c.fill()
    c.restore()

def flag_uk(c, x, y, w, h):
    c.set_source_rgb(.0, .14, .49); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(h * .2); c.move_to(x, y); c.line_to(x + w, y + h); c.move_to(x + w, y); c.line_to(x, y + h); c.stroke()
    c.set_source_rgb(.8, .07, .18); c.set_line_width(h * .07); c.move_to(x, y); c.line_to(x + w, y + h); c.move_to(x + w, y); c.line_to(x, y + h); c.stroke()
    c.set_source_rgb(1, 1, 1); c.rectangle(x + w * .42, y, w * .16, h); c.fill(); c.rectangle(x, y + h * .38, w, h * .24); c.fill()
    c.set_source_rgb(.8, .07, .18); c.rectangle(x + w * .45, y, w * .1, h); c.fill(); c.rectangle(x, y + h * .42, w, h * .16); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def bos_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k in (5, 8): return reuse(c, "wow" if k == 5 else "mystery", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((.35, .75, 1), (.6, .45, 1)), ((1, .5, .3), (1, .35, .6)), ((.3, .85, .75), (.3, .55, 1)), ((1, .75, .2), (1, .45, .45))]
    T.bg(c, t, *pals[k % 4])
    op = .5 + .5 * math.sin(lt * 2.5)
    if k in (0, 14, 15):
        yawn_face(c, 290, cy + 40, 1.8 * pop, op); head(c, W - 290, cy + 40, 1.8 * ease((lt - .4) / .4), blink=op > .6)
        text(c, ["¡Bostezo contagioso!", "Igual que tú", "¡Se contagia!"][[0, 14, 15].index(k)], cx, 80, 90, col=(1, .9, .3), scale=pop)
        if k == 15:
            c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.move_to(450, cy + 40); c.line_to(630, cy + 40); c.stroke()
    elif k in (1, 16):
        c.save(); c.translate(cx, cy + 40); s2 = pop * (1 + .05 * math.sin(lt * 6)); c.scale(s2, s2)
        c.set_source_rgb(1, .3, .5); rrect(c, -340, -110, 680, 220, 110); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
        text(c, "¡HAZ LA PRUEBA!", 0, 0, 96, family="Anton", ow=8); c.restore()
        if k == 16: eye(c, cx - 140, 160, .9, 0); eye(c, cx + 140, 160, .9, 0)
    elif k == 3:
        text(c, "LONDRES", cx, 80, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -280, -210, 560, 420); flag_uk(c, -200, -160, 400, 240)
        text(c, "29 perros", 0, 140, 66, col=(.0, .14, .49), outline=(1, 1, 1), ow=4); c.restore()
    elif k == 4:
        yawn_face(c, cx, cy + 40, 2.4 * pop, op)
        text(c, "Bosteza... y bosteza", cx, 80, 90, scale=pop)
    elif k in (6, 7):
        n = int(21 * clamp(lt / 1.4)) if k == 6 else 21
        bigtext(c, f"{n} de 29" if k == 6 else "+7 de cada 10", lt, size=170)
        for i in range(10): head(c, 100 + i * 98, H - 150, .38, blink=(i < 7 and k == 7))
    elif k in (9, 10):
        yawn_face(c, 290, cy + 40, 1.8 * pop, .3)
        head(c, W - 290, cy + 40, 1.8 * pop)
        check(c, W - 290, cy - 200, 1.0 * ease((lt - .6) / .4), False)
        text(c, "Solo abre la boca" if k == 9 else "¡Ninguno bostezó!", cx, 80, 90, scale=pop)
    elif k == 11:
        head(c, cx, cy + 40, 2.2 * pop, tilt=.3 * math.sin(lt * 2)); text(c, "¡Notan la diferencia!", cx, 80, 88, col=(1, .9, .3), scale=pop)
    elif k in (12, 13):
        person(c, 290, cy + 160, 2.2 * pop, (.3, .55, 1)); dog(c, W - 380, cy + 240, 1.8 * pop)
        for i in range(5): heart(c, 400 + i * 70, cy - 40 - 30 * math.sin(lt * 4 + i), .6 * pop)
        text(c, "EMPATÍA", cx, 80, 110, family="Anton", col=(1, .9, .3), ow=10, scale=pop)
    elif k == 17:
        comments(c, lt, [("¡Sí bostezó!", PAL[2]), ("El mío me ignoró jaja", PAL[1]), ("Ahora yo bostezo", PAL[0])])

def mir_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k in (6, 11): return reuse(c, "mystery" if k == 6 else "wow", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((1, .45, .6), (.6, .45, 1)), ((1, .6, .4), (1, .35, .6)), ((.5, .45, 1), (1, .45, .7)), ((.35, .7, 1), (.6, .5, 1))]
    T.bg(c, t, *pals[k % 4])
    if k in (0, 16, 15):
        eye(c, 260, cy - 60, 1.1 * pop, .8); eye(c, 460, cy - 60, 1.1 * pop, .8)
        eye(c, W - 460, cy + 160, 1.1 * pop, -.8, heart_=lt > 1); eye(c, W - 260, cy + 160, 1.1 * pop, -.8, heart_=lt > 1)
        text(c, ["¡Se enamoran!", "Míralo un ratito", "Que el amor haga lo suyo"][[0, 15, 16].index(k)], cx, 80, 84, col=(1, .9, .3), scale=pop)
    elif k == 1:
        person(c, 330, cy + 160, 2.6 * pop, (1, .4, .6)); person(c, 560, cy + 250, 1.2 * pop, (1, .85, .4))
        heart(c, 450, cy - 140 - 15 * math.sin(lt * 4), 1.6 * pop); dog(c, W - 260, cy + 240, 1.6 * pop)
        text(c, "Como mamá y bebé", cx, 80, 90, scale=pop)
    elif k == 3:
        text(c, "JAPÓN", cx, 80, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -280, -210, 560, 420); flag_jp(c, -200, -160, 400, 240)
        text(c, "30 dueños y perros", 0, 140, 56, col=(.74, 0, .18), outline=(1, 1, 1), ow=4); c.restore()
    elif k == 4:
        for i in range(3):
            p = ease((lt - i * .3) / .4); person(c, 180 + i * 360, cy + 140, 1.4 * p, PAL[i]); dog(c, 260 + i * 360, cy + 260, .9 * p)
        text(c, "Juntos un rato", cx, 80, 90, scale=pop)
    elif k == 5:
        c.set_source_rgb(1, .3, .55); c.arc(cx, cy + 40, 200 * pop, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        text(c, "OXITOCINA", cx, cy + 30, 96, family="Anton", ow=10, scale=pop); text(c, "la hormona del amor", cx, H - 160, 70, col=(1, .9, .3), scale=pop)
    elif k in (7, 8, 9):
        dog(c, 260, cy + 220, 1.6 * pop); person(c, W - 260, cy + 140, 2.2 * pop, (.3, .55, 1))
        c.set_source_rgb(1, .9, .3); c.set_line_width(10); c.set_dash([24, 18], (lt * 80) % 42); c.move_to(380, cy + 60); c.line_to(W - 330, cy - 20); c.stroke(); c.set_dash([])
        fill = clamp(lt / 2)
        bx = W - 140 if k in (7, 8) else 140
        c.set_source_rgb(1, 1, 1); rrect(c, bx - 30, 160, 60, 320, 30); c.fill(); c.set_source_rgb(1, .3, .5); rrect(c, bx - 30, 480 - 320 * fill, 60, 320 * fill, 30); c.fill()
        text(c, ["Mirada larga...", "¡Sube en el dueño!", "¡Y sube en el perro!"][k - 7], cx, 80, 88, col=(1, .9, .3), scale=pop)
    elif k == 10:
        for i in range(10):
            a = i * TAU / 10 + lt * 1.2; heart(c, cx + math.cos(a) * 280, cy + 40 + math.sin(a) * 280, .9)
        dog(c, cx - 140, cy + 110, 1.2 * pop); person(c, cx + 100, cy + 90, 1.4 * pop, (.3, .55, 1))
        text(c, "¡Círculo de amor!", cx, 80, 96, col=(1, .9, .3), scale=pop)
    elif k in (12, 13):
        person(c, 300, cy + 160, 2.2 * pop, (.4, .7, .4)); dog(c, W - 330, cy + 240, 1.8 * pop, col=(.55, .55, .6))
        if k == 13: check(c, W - 300, cy - 180, 1.0 * pop, False)
        text(c, "Lobos criados por personas" if k == 12 else "Casi no miran", cx, 80, 80, scale=pop)
    elif k == 14:
        for i in range(8): star(c, cx + math.cos(i * TAU / 8 + lt) * 330, cy + 40 + math.sin(i * TAU / 8 + lt) * 300, 34, PAL[i % 6])
        text(c, "¡SOLO LOS PERROS!", cx, cy + 40, 110, family="Anton", col=(1, .9, .3), ow=12, scale=pop)
    elif k == 17:
        comments(c, lt, [("¡Me mira todo el día!", PAL[2]), ("Ya entiendo por qué", PAL[1]), ("Lo voy a mirar ya", PAL[0])])

def col_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 11: return reuse(c, "wow", lt)
    if k == 17: return reuse(c, "follow", lt)
    pals = [((.35, .75, 1), (1, .8, .3)), ((.3, .6, 1), (.6, .45, 1)), ((1, .75, .2), (1, .45, .45)), ((.3, .85, .75), (.3, .55, 1))]
    T.bg(c, t, *pals[k % 4])
    if k == 0:
        c.set_source_rgb(.2, .2, .2); rrect(c, 120, 200, 360, 440, 30); c.fill(); c.set_source_rgb(.9, .9, .9); rrect(c, 160, 240, 280, 360, 20); c.fill()
        check(c, 300, 420, 2.0 * pop, False)
        for i, col in enumerate([(1, .2, .2), (1, .6, .1), (1, .9, .2), (.2, .8, .3), (.2, .5, 1), (.5, .3, .9)]):
            c.set_source_rgb(*col); c.set_line_width(34); c.arc(W - 280, cy + 260, 300 - i * 34, math.pi, math.pi + math.pi * pop); c.stroke()
        text(c, "¡NO ve en blanco y negro!", cx, 80, 76, col=(1, 1, 1), scale=pop)
    elif k == 1:
        for i, col in enumerate([(.2, .5, 1), (1, .85, .2), (.55, .5, .4), (.6, .6, .6)]):
            c.set_source_rgb(*col); c.arc(200 + i * 230, cy + 40, 90 * ease((lt - i * .2) / .4), 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()
        text(c, "Colores... pero no todos", cx, 80, 84, scale=pop)
    elif k == 3:
        eye(c, cx, cy + 40, 2.6 * pop)
        for i in range(6):
            c.set_source_rgb(*[(1, .3, .3), (.3, .8, .3), (.3, .5, 1)][i % 3]); c.arc(cx - 250 + i * 100, H - 160, 26 * pop, 0, TAU); c.fill()
        text(c, "Conos = colores", cx, 80, 90, scale=pop)
    elif k in (4, 5):
        cols = [(1, .25, .25), (.25, .8, .3), (.3, .5, 1)] if k == 4 else [(.3, .5, 1), (1, .85, .2)]
        n = len(cols)
        for i, col in enumerate(cols):
            x = cx + (i - (n - 1) / 2) * 260; p = ease((lt - i * .25) / .4)
            c.set_source_rgb(*col); c.move_to(x, cy - 120 * p); c.line_to(x + 90 * p, cy + 160 * p); c.line_to(x - 90 * p, cy + 160 * p); c.close_path(); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.stroke()
        text(c, "Tú: 3 conos" if k == 4 else "Tu perro: 2", cx, 80, 100, col=(1, .9, .3), scale=pop)
    elif k == 6:
        c.set_source_rgb(.2, .45, 1); rrect(c, 120, 200, 400, 500, 40); c.fill(); c.set_source_rgb(1, .85, .2); rrect(c, W - 520, 200, 400, 500, 40); c.fill()
        text(c, "AZUL", 320, cy + 0, 100, family="Anton", scale=pop); text(c, "AMARILLO", W - 320, cy + 0, 84, family="Anton", scale=ease((lt - .5) / .4))
    elif k == 7:
        f = clamp((lt - 1) / 1.5)
        def mix(a, b): return tuple(a[i] * (1 - f) + b[i] * f for i in range(3))
        c.set_source_rgb(*mix((1, .2, .2), (.55, .5, .35))); c.arc(330, cy + 40, 170 * pop, 0, TAU); c.fill()
        c.set_source_rgb(*mix((.2, .8, .3), (.6, .55, .38))); c.arc(W - 330, cy + 40, 170 * pop, 0, TAU); c.fill()
        text(c, "Rojo y verde = casi iguales", cx, 80, 76, scale=pop)
    elif k in (8, 9, 10):
        f = clamp((lt - .8) / 1.2) if k == 9 else (1 if k == 10 else 0)
        grass = (.25, .7, .3) if f == 0 else tuple((.25, .7, .3)[i] * (1 - f) + (.6, .58, .4)[i] * f for i in range(3))
        c.set_source_rgb(*grass); c.rectangle(0, cy - 40, W, H); c.fill()
        bcol = (1, .2, .2) if k != 10 else (.2, .45, 1)
        if k == 9: bcol = tuple((1, .2, .2)[i] * (1 - f) + (.62, .58, .4)[i] * f for i in range(3))
        ball(c, cx, cy + 180, 90 * pop, bcol)
        if k == 10: check(c, cx + 200, cy, 1.2 * ease((lt - .6) / .4), True)
        text(c, ["La pelota roja en el pasto...", "¡Casi desaparece!", "¡Azul: la encuentra!"][k - 8], cx, 80, 76, scale=pop)
    elif k in (12, 13):
        c.set_source_rgb(.08, .08, .2); c.rectangle(0, 0, W, H); c.fill()
        for i in range(30):
            rnd = random.Random(i); c.set_source_rgba(1, 1, .8, .5 + .5 * math.sin(lt * 3 + i)); c.arc(rnd.uniform(0, W), rnd.uniform(0, H), 3, 0, TAU); c.fill()
        c.set_source_rgb(1, .95, .7); c.arc(W - 200, 200, 90, 0, TAU); c.fill()
        eye(c, cx - 130, cy + 40, 1.3 * pop); eye(c, cx + 130, cy + 40, 1.3 * pop)
        text(c, "De noche ve mejor" if k == 12 else "¡Nota cualquier movimiento!", cx, H - 160, 76, col=(1, .9, .3), scale=pop)
    elif k in (14, 15):
        ball(c, 330, cy + 60, 130 * pop, (.2, .45, 1)); ball(c, W - 330, cy + 60, 130 * ease((lt - .3) / .4), (1, .85, .2))
        text(c, "Juguete nuevo" if k == 14 else "¡Azul o amarillo!", cx, 80, 96, col=(1, 1, 1), scale=pop)
    elif k == 16:
        comments(c, lt, [("¡El suyo es rojo!", PAL[2]), ("Ahora entiendo todo", PAL[1]), ("Le compro uno azul", PAL[0])])

def olf_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k in (4, 11): return reuse(c, "mystery" if k == 4 else "wow", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((1, .5, .3), (1, .35, .6)), ((.35, .75, 1), (.6, .45, 1)), ((.3, .85, .75), (.3, .55, 1)), ((.55, .4, 1), (1, .4, .7))]
    T.bg(c, t, *pals[k % 4])
    if k in (0, 1):
        for i in range(12):
            a = i * TAU / 12 + lt * .7; c.set_source_rgba(1, .95, .4, .8); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(cx + math.cos(a) * 260, cy + 40 + math.sin(a) * 230); c.line_to(cx + math.cos(a) * (330 + 20 * math.sin(lt * 6 + i)), cy + 40 + math.sin(a) * (300 + 20 * math.sin(lt * 6 + i))); c.stroke()
        nose(c, cx, cy + 40, 2.0 * pop)
        text(c, "¡SUPERPODER!" if k == 0 else "Miles de veces mejor", cx, 80, 96, col=(1, .9, .3), scale=pop)
    elif k == 3:
        person(c, 170, cy + 180, 1.6 * pop, (.3, .55, 1)); bigtext(c, "6 millones", lt, y=cy - 20, size=130, col=(1, 1, 1))
        text(c, "detectores de olor", cx + 60, cy + 120, 64, scale=pop)
    elif k == 5:
        n = int(300 * clamp(lt / 1.4)); nose(c, cx, cy + 210, 1.1 * pop); bigtext(c, f"{n} millones", lt, y=cy - 60, size=130)
    elif k in (6, 7):
        brain(c, cx, cy + 40, 2.0 * pop, left=(1, .75, .3), right=(1, .75, .3)); text(c, "×40", cx, cy + 40, 160, family="Anton", col=(1, 1, 1), ow=12, scale=ease((lt - .5) / .4))
        text(c, "Cerebro de olores", cx, 80, 90, scale=pop)
    elif k == 8:
        bar(c, 140, cy + 20, W - 280, 120, clamp(lt / 1.5), (1, .3, .5), "")
        bigtext(c, "10.000 – 100.000×", lt, y=cy - 130, size=110)
    elif k == 9:
        c.save(); c.translate(cx, cy + 60); c.scale(pop, pop)
        c.set_source_rgb(1, 1, 1); rrect(c, -160, -140, 320, 260, 40); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        c.set_source_rgb(.45, .25, .1); rrect(c, -140, -120, 280, 70, 20); c.fill()
        c.set_source_rgb(1, 1, 1); c.set_line_width(22); c.arc(190, -20, 70, -1.2, 1.2); c.stroke(); c.restore()
        text(c, "Tu café con azúcar...", cx, 80, 86, scale=pop)
    elif k == 10:
        c.set_source_rgb(.3, .75, 1); rrect(c, 80, cy - 40, W - 160, 380, 40); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
        wave(c, 100, cy - 20, W - 200, 12, (1, 1, 1), lt, 6)
        c.set_source_rgb(.85, .85, .85); c.save(); c.translate(cx, cy + 140); c.rotate(-.5); rrect(c, -10, -90, 20, 120, 10); c.fill(); c.arc(0, 40, 30, 0, TAU); c.fill(); c.restore()
        text(c, "Una cucharadita en una piscina", cx, 80, 70, col=(1, .9, .3), scale=pop)
    elif k in (12, 13, 14):
        nose(c, cx, cy + 40, 2.4 * pop)
        for i in range(4):
            d = ((lt * 160 + i * 70) % 280)
            for sx in (-1, 1):
                c.set_source_rgba(1, 1, 1, max(0, .9 - d / 300)); c.arc(cx + sx * (260 + d), cy + 80 + d * .3, 18, 0, TAU); c.fill()
            c.set_source_rgba(1, .9, .3, max(0, .9 - d / 300)); c.arc(cx, cy - 200 - d * .2 + 280, 14, 0, TAU); c.fill()
        text(c, ["El aire sale por los lados", "Entra aire nuevo", "¡No pierde el rastro!"][k - 12], cx, 80, 82, scale=pop)
    elif k in (15, 16):
        for i, lbl in enumerate(["Buscar personas", "Encontrar cosas", "Detectar enfermedades"]):
            p = ease((lt - i * .4) / .4) if k == 15 else 1
            if k == 15 and i == 2: continue
            c.save(); c.translate(cx, 200 + i * 230); c.scale(p, p); card(c, -380, -80, 760, 160, fill=(1, 1, 1)); paw(c, -300, 0, .9, PAL[i]); text(c, lbl, 40, 0, 54, col=(.2, .1, .3), outline=(1, 1, 1), ow=2); c.restore()
    elif k == 17:
        comments(c, lt, [("¡Huele mis zapatos!", PAL[2]), ("¡Le encanta la comida!", PAL[1]), ("Huele todo el parque", PAL[0])])

def flag_it(c, x, y, w, h):
    for i, col in enumerate([(0, .57, .27), (1, 1, 1), (.81, .17, .21)]):
        c.set_source_rgb(*col); c.rectangle(x + i * w / 3, y, w / 3, h); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def tail_dog(c, x, y, s, lt, side=1, col=(.85, .55, .3)):
    # dog seen from behind with wagging tail biased to side (1 = dog's right = viewer's right)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col); c.save(); c.scale(1, 1.2); c.arc(0, 0, 80, 0, TAU); c.restore(); c.fill()
    c.arc(0, -120, 55, 0, TAU); c.fill()
    for sx in (-1, 1): c.save(); c.translate(sx * 45, -150); c.rotate(sx * .4); c.scale(.5, 1); c.arc(0, 0, 30, 0, TAU); c.restore(); c.fill()
    for sx in (-1, 1): c.rectangle(sx * 45 - 14, 70, 28, 60); c.fill()
    a = side * .55 + .35 * math.sin(lt * 10)
    c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(0, 40); c.curve_to(math.sin(a) * 60, 0, math.sin(a) * 120, -40, math.sin(a) * 150, -80); c.stroke()
    c.restore()

def camera(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(.2, .2, .28); rrect(c, -110, -70, 220, 140, 20); c.fill(); c.set_source_rgb(.5, .8, 1); c.arc(0, 0, 45, 0, TAU); c.fill()
    c.set_source_rgb(1, .2, .3); c.arc(80, -45, 12, 0, TAU); c.fill(); c.restore()

def cola_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 8: return reuse(c, "mystery", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((1, .75, .2), (1, .45, .45)), ((.3, .85, .75), (.3, .55, 1)), ((.55, .4, 1), (1, .4, .7)), ((.35, .75, 1), (.6, .45, 1))]
    T.bg(c, t, *pals[k % 4])
    if k in (0, 1):
        tail_dog(c, cx, cy + 90, 1.6 * pop, lt, side=0)
        text(c, "←  ?  →", cx, cy - 250, 110, family="Anton", col=(1, .9, .3), ow=10, scale=pop)
        text(c, "¿Para qué lado?" if k == 0 else "¡Dice cómo se siente!", cx, H - 160, 84, scale=pop)
    elif k == 3:
        text(c, "ITALIA", cx, 80, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -280, -210, 560, 420); flag_it(c, -200, -160, 400, 240)
        text(c, "Universidad de Bari", 0, 140, 52, col=(0, .5, .25), outline=(1, 1, 1), ow=3); c.restore()
        camera(c, W - 150, H - 170, .9 * ease((lt - .8) / .4))
    elif k == 4:
        camera(c, 230, cy - 80, 1.2 * pop); tail_dog(c, cx + 150, cy + 100, 1.3 * pop, lt, side=0)
        bigtext(c, "30 perros", lt, y=H - 150, size=110)
    elif k in (5, 6, 7):
        items = [("Dueño", lambda x, y, p: person(c, x, y, 1.3 * p, (.3, .55, 1))), ("Desconocido", lambda x, y, p: person(c, x, y, 1.3 * p, (.6, .6, .7))),
                 ("Gato", lambda x, y, p: head(c, x, y - 40, .8 * p, col=(.7, .7, .75))), ("Perro grande", lambda x, y, p: dog(c, x - 60, y, 1.4 * p, col=(.35, .3, .3)))]
        show = 4 if k == 7 else (3 if k == 6 else 0)
        for i in range(4):
            if i >= show and k != 5: continue
            p = ease((lt - (i if k == 6 else (3 if i == 3 else 0)) * .5) / .4) if k != 5 else ease((lt - i * .3) / .4)
            x = 150 + i * 260; c.save(); card(c, x - 120, cy - 170, 240, 380, fill=(1, 1, 1)); c.restore()
            items[i][1](x, cy + 60, p); text(c, items[i][0], x, cy + 170, 40 if i in (1, 3) else 48, col=(.2, .1, .3), outline=(1, 1, 1), ow=2)
        text(c, "Les mostraron...", cx, 80, 90, scale=pop)
    elif k == 9:
        person(c, 230, cy + 140, 2.0 * pop, (.3, .55, 1)); tail_dog(c, cx + 180, cy + 100, 1.4 * pop, lt, side=1)
        heart(c, cx + 180, cy - 230, 1.6 * pop); text(c, "DERECHA →", cx, H - 150, 100, family="Anton", col=(1, .9, .3), ow=10, scale=pop)
    elif k in (10, 11):
        dog(c, 120, cy + 230, 2.2 * pop, col=(.35, .3, .3)); tail_dog(c, W - 280, cy + 100, 1.4 * pop, lt, side=-1 if k == 11 else 0)
        if k == 11: text(c, "← IZQUIERDA", cx, H - 150, 100, family="Anton", col=(1, .4, .4), ow=10, scale=pop)
        else: text(c, "Perro grande y desconocido", cx, 80, 76, scale=pop)
    elif k == 12:
        tail_dog(c, cx, cy + 90, 1.6 * pop, lt, side=1)
        text(c, "IZQ", cx - 300, cy + 40, 90, family="Anton", col=(1, .4, .4), ow=10, scale=pop); text(c, "DER", cx + 300, cy + 40, 90, family="Anton", col=(.4, 1, .5), ow=10, scale=pop)
        text(c, "Visto desde atrás", cx, 80, 90, scale=pop)
    elif k in (13, 14, 15):
        brain(c, cx, cy + 40, 2.0 * pop, left=(.4, .8, .5), right=(1, .5, .5))
        if k == 15:
            bubble(c, 40, 120, 440, 140, (1, 1, 1)); text(c, "¡Me acerco!", 260, 190, 60, col=(.1, .6, .25), outline=(1, 1, 1), ow=2)
            bubble(c, W - 480, 120, 440, 140, (1, 1, 1)); text(c, "¡Cuidado!", W - 260, 190, 60, col=(.85, .15, .2), outline=(1, 1, 1), ow=2)
        else: text(c, "Cada lado del cerebro...", cx, 80, 84, scale=pop)
    elif k == 16:
        tail_dog(c, cx, cy + 90, 1.8 * pop, lt, side=1)
        mx = cx + 200 + 30 * math.sin(lt * 2); my = cy
        c.set_source_rgba(.8, .95, 1, .35); c.arc(mx, my, 110, 0, TAU); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.arc(mx, my, 110, 0, TAU); c.stroke()
        text(c, "Fíjate en la colita", cx, 80, 90, scale=pop)
    elif k == 17:
        comments(c, lt, [("¡A la derecha siempre!", PAL[2]), ("¡La mueve en círculos!", PAL[1]), ("Voy a fijarme hoy", PAL[0])])

def brow_face(c, x, y, s, raise_=0.0, col=(.9, .65, .4)):
    head(c, x, y, s, col=col)
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(.3, .18, .1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        c.move_to(sx * 15, -50 - 22 * raise_); c.line_to(sx * 58, -45); c.stroke()
    c.restore()

def ojo_draw(c, t, lt, k):
    cx, cy = W / 2, H / 2; pop = ease(lt / .45)
    if k == 2: return reuse(c, "logo", lt)
    if k == 11: return reuse(c, "mystery", lt)
    if k == 18: return reuse(c, "follow", lt)
    pals = [((1, .5, .65), (.6, .45, 1)), ((.35, .75, 1), (.6, .45, 1)), ((1, .6, .35), (1, .4, .6)), ((.3, .85, .75), (.3, .55, 1))]
    T.bg(c, t, *pals[k % 4])
    r = .5 + .5 * math.sin(lt * 3)
    if k in (0, 1, 9):
        brow_face(c, cx, cy + 60, 2.6 * pop, raise_=r)
        for i in range(6): star(c, cx + math.cos(i + lt) * 330, cy + 40 + math.sin(i + lt) * 300, 22, PAL[i])
        text(c, ["¡Ojitos de cachorro!", "Un músculo especial", "Ojos más grandes"][[0, 1, 9].index(k)], cx, 80, 90, col=(1, .9, .3), scale=pop)
    elif k == 3:
        text(c, "INGLATERRA", cx, 80, 100, col=(1, .9, .3), scale=pop)
        c.save(); c.translate(cx, cy + 40); c.scale(pop, pop); card(c, -280, -210, 560, 420); flag_uk(c, -200, -160, 400, 240)
        text(c, "Universidad de Portsmouth", 0, 140, 44, col=(.0, .14, .49), outline=(1, 1, 1), ow=3); c.restore()
    elif k == 4:
        brow_face(c, 280, cy + 60, 1.6 * pop, raise_=r); text(c, "vs", cx, cy + 40, 110, family="Anton", scale=pop)
        brow_face(c, W - 280, cy + 60, 1.6 * pop, raise_=0, col=(.6, .6, .65)); text(c, "Perro", 280, H - 150, 70, col=(1, .9, .3)); text(c, "Lobo", W - 280, H - 150, 70, col=(1, .9, .3))
    elif k in (5, 6, 7):
        brow_face(c, cx, cy + 80, 2.4 * pop, raise_=r if k == 7 else .3)
        mx, my = cx - 70, cy - 60
        c.set_source_rgba(.8, .95, 1, .35); c.arc(mx, my, 100, 0, TAU); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.arc(mx, my, 100, 0, TAU); c.stroke()
        text(c, ["Diferencia pequeña", "Músculo encima de los ojos", "¡Sube la cejita!"][k - 5], cx, 80, 84, scale=pop)
    elif k == 8:
        brow_face(c, cx, cy + 60, 2.4 * pop, col=(.6, .6, .65)); check(c, cx + 250, cy - 180, 1.0 * pop, False)
        text(c, "El lobo casi no lo tiene", cx, 80, 84, scale=pop)
    elif k == 10:
        brow_face(c, 280, cy + 60, 1.6 * pop, raise_=1); text(c, "=", cx, cy + 40, 140, family="Anton", scale=pop)
        yawn_face(c, W - 280, cy + 60, 1.6 * pop, .2); text(c, "Como un bebé", cx, 80, 90, scale=pop)
    elif k == 12:
        heart(c, cx, cy + 40, 6.0 * pop * (1 + .05 * math.sin(lt * 6))); text(c, "¡Queremos cuidarlo!", cx, cy + 20, 70, scale=pop)
    elif k in (13, 14):
        for i in range(5):
            p = ease((lt - i * .25) / .4); brow_face(c, 150 + i * 195, cy + 60 - (40 if i == 4 else 0), (.5 + i * .1) * p, raise_=i / 4)
        c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.move_to(80, H - 170); c.line_to(W - 80, H - 170); c.stroke()
        text(c, "Miles de años", cx, 80, 96, col=(1, .9, .3), scale=pop)
    elif k in (15, 16):
        person(c, 260, cy + 160, 2.2 * pop, (.3, .55, 1)); brow_face(c, W - 280, cy + 80, 1.5 * pop, raise_=r)
        c.set_source_rgb(1, .9, .3); c.set_line_width(10); c.set_dash([24, 18], (lt * 80) % 42); c.move_to(350, cy - 40); c.line_to(W - 420, cy + 40); c.stroke(); c.set_dash([])
        text(c, "Cuando lo miras..." if k == 15 else "¡Saben lo que hacen!", cx, 80, 88, scale=pop)
    elif k == 17:
        comments(c, lt, [("¡Cuando como algo!", PAL[2]), ("Me los pone todo el día", PAL[1]), ("Con esos ojitos gana", PAL[0])])

EPS = {"cola": cola_draw, "ojitos": ojo_draw, "bostezo": bos_draw, "mirada": mir_draw, "colores": col_draw, "olfato": olf_draw, "palabras": pal_draw, "estres": est_draw, "lagrimas": lag_draw, "cabeza": cab_draw, "nariz": nar_draw}

def render(ep, starts, dur, only=None):
    fn = EPS[ep]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    def frame(t):
        k = max(i for i, s in enumerate(starts) if t >= s or i == 0)
        lt = t - starts[k]
        c = cairo.Context(surf); fn(c, t, lt, k); surf.flush()
    if only:
        for j, tt in enumerate(only):
            frame(tt); surf.write_to_png(f"/tmp/ep/{ep}_{j}.png")
        return
    out = sys.stdout.buffer
    for i in range(int(dur * FPS)):
        frame(i / FPS); out.write(bytes(surf.get_data()))

if __name__ == "__main__":
    ep = sys.argv[1]; al = json.load(open(f"/tmp/ep/{ep}.json"))
    starts = [a[0] for a in al]; dur = al[-1][1] + 0.4
    only = [float(x) for x in sys.argv[2:]]
    render(ep, starts, dur, only or None)
