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

EPS = {"lagrimas": lag_draw, "cabeza": cab_draw, "nariz": nar_draw}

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
