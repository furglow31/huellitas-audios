import cairo, math, sys, random
W, H, FPS, DUR = 1080, 960, 30, 80.4
TAU = math.pi * 2

def ease(x):  # ease out back
    x = max(0, min(1, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def clamp(x): return max(0.0, min(1.0, x))

PAL = [(1.0, .33, .55), (1.0, .78, .15), (.2, .8, .95), (.55, .4, 1.0), (.25, .85, .45), (1.0, .55, .2)]

def bg(c, t, c1, c2):
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2)
    c.set_source(g); c.paint()
    # floating confetti dots
    rnd = random.Random(7)
    for i in range(26):
        x = rnd.uniform(0, W); y0 = rnd.uniform(0, H); r = rnd.uniform(6, 16)
        y = (y0 - t * rnd.uniform(20, 60)) % (H + 40) - 20
        col = PAL[i % len(PAL)]
        c.set_source_rgba(*col, .55); c.arc(x + 12 * math.sin(t * 1.3 + i), y, r, 0, TAU); c.fill()
    # rays
    c.save(); c.translate(W / 2, H / 2); c.rotate(t * .15)
    for i in range(16):
        c.set_source_rgba(1, 1, 1, .07)
        c.move_to(0, 0); c.arc(0, 0, 1400, i * TAU / 16, i * TAU / 16 + TAU / 32); c.close_path(); c.fill()
    c.restore()

def text(c, s, x, y, size, col=(1, 1, 1), outline=(0.12, 0.05, 0.2), ow=10, family="Baloo 2", center=True, scale=1.0):
    c.save()
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    ext = c.text_extents(s)
    c.translate(x, y); c.scale(scale, scale)
    dx = -ext.width / 2 - ext.x_bearing if center else 0
    dy = -ext.height / 2 - ext.y_bearing
    c.move_to(dx, dy); c.text_path(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgb(*outline); c.set_line_width(ow); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
    c.restore()

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -TAU / 4, 0); c.arc(x + w - r, y + h - r, r, 0, TAU / 4)
    c.arc(x + r, y + h - r, r, TAU / 4, TAU / 2); c.arc(x + r, y + r, r, TAU / 2, TAU * .75); c.close_path()

def card(c, x, y, w, h, fill=(1, 1, 1), r=40):
    c.set_source_rgba(0, 0, 0, .25); rrect(c, x + 10, y + 14, w, h, r); c.fill()
    c.set_source_rgb(*fill); rrect(c, x, y, w, h, r); c.fill_preserve()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(8); c.stroke()

def paw(c, x, y, s, col=(1, .33, .55)):
    c.set_source_rgb(*col)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1.2, 1); c.arc(0, 18, 26, 0, TAU); c.restore(); c.fill()
    for ax, ay in [(-34, -14), (-12, -34), (12, -34), (34, -14)]:
        c.save(); c.translate(ax, ay); c.scale(1, 1.25); c.arc(0, 0, 11, 0, TAU); c.restore(); c.fill()
    c.restore()

def compass(c, x, y, R, ang, glow=0):
    if glow:
        g = cairo.RadialGradient(x, y, R * .5, x, y, R * 1.6)
        g.add_color_stop_rgba(0, 1, .9, .3, .7 * glow); g.add_color_stop_rgba(1, 1, .9, .3, 0)
        c.set_source(g); c.arc(x, y, R * 1.6, 0, TAU); c.fill()
    c.set_source_rgba(0, 0, 0, .25); c.arc(x + 10, y + 14, R, 0, TAU); c.fill()
    c.set_source_rgb(1, .78, .15); c.arc(x, y, R, 0, TAU); c.fill_preserve()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
    c.set_source_rgb(1, .98, .9); c.arc(x, y, R * .84, 0, TAU); c.fill()
    for i in range(16):
        a = i * TAU / 16; l = .1 if i % 4 else .18
        c.move_to(x + math.sin(a) * R * .82, y - math.cos(a) * R * .82)
        c.line_to(x + math.sin(a) * R * (.82 - l), y - math.cos(a) * R * (.82 - l))
        c.set_source_rgb(.3, .2, .4); c.set_line_width(5 if i % 4 == 0 else 3); c.stroke()
    for s, a in [("N", 0), ("E", TAU / 4), ("S", TAU / 2), ("O", TAU * .75)]:
        text(c, s, x + math.sin(a) * R * .55, y - math.cos(a) * R * .55, R * .22,
             col=(1, .2, .35) if s == "N" else (.2, .5, .95), ow=6)
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(0, -R * .7); c.line_to(R * .12, 0); c.line_to(-R * .12, 0); c.close_path()
    c.set_source_rgb(1, .2, .35); c.fill()
    c.move_to(0, R * .7); c.line_to(R * .12, 0); c.line_to(-R * .12, 0); c.close_path()
    c.set_source_rgb(.3, .35, .5); c.fill()
    c.restore()
    c.set_source_rgb(.12, .05, .2); c.arc(x, y, R * .07, 0, TAU); c.fill()

def earth(c, x, y, R, t, wobble=0.0):
    # field lines
    for k in range(1, 5):
        a = R * (1.15 + k * .35); b = R * (.45 + k * .22)
        for side in (-1, 1):
            c.save(); c.translate(x, y)
            if wobble: c.rotate(math.sin(t * 9 + k) * .12 * wobble)
            c.translate(side * a * .62, 0); c.scale(a * .62, b + R * .55)
            c.arc(0, 0, 1, 0, TAU); c.restore()
            pulse = .45 + .4 * math.sin(t * 4 - k)
            c.set_source_rgba(1, .9, .3, pulse); c.set_line_width(6); c.stroke()
    g = cairo.RadialGradient(x - R * .3, y - R * .3, R * .1, x, y, R)
    g.add_color_stop_rgb(0, .4, .8, 1); g.add_color_stop_rgb(1, .1, .35, .85)
    c.set_source(g); c.arc(x, y, R, 0, TAU); c.fill_preserve()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(9); c.stroke()
    c.save(); c.arc(x, y, R - 4, 0, TAU); c.clip()
    c.set_source_rgb(.25, .8, .4)
    for (px, py, rx, ry) in [(-.35, -.25, .35, .25), (.25, .05, .3, .4), (-.15, .45, .25, .15), (.45, -.45, .2, .12)]:
        c.save(); c.translate(x + (px + (t * .05) % 2 - .0) * R, y + py * R); c.scale(rx * R, ry * R); c.arc(0, 0, 1, 0, TAU); c.restore(); c.fill()
    c.restore()
    text(c, "N", x, y - R - 50, 70, col=(1, .2, .35))
    text(c, "S", x, y + R + 50, 70, col=(.2, .6, 1))

def flag_cz(c, x, y, w, h):
    c.set_source_rgb(1, 1, 1); c.rectangle(x, y, w, h / 2); c.fill()
    c.set_source_rgb(.84, .08, .15); c.rectangle(x, y + h / 2, w, h / 2); c.fill()
    c.set_source_rgb(.07, .27, .6); c.move_to(x, y); c.line_to(x + w * .5, y + h / 2); c.line_to(x, y + h); c.close_path(); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def flag_de(c, x, y, w, h):
    for i, col in enumerate([(0.05, 0.05, 0.05), (.87, 0, 0), (1, .8, 0)]):
        c.set_source_rgb(*col); c.rectangle(x, y + i * h / 3, w, h / 3); c.fill()
    c.set_source_rgb(.12, .05, .2); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()

def dog(c, x, y, s, col=(.85, .55, .3)):
    # simple cute dog silhouette (side), facing right
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*col)
    c.save(); c.scale(1.5, .9); c.arc(0, 0, 40, 0, TAU); c.restore(); c.fill()  # body
    c.arc(62, -40, 30, 0, TAU); c.fill()  # head
    c.save(); c.translate(86, -30); c.scale(1.4, 1); c.arc(0, 0, 13, 0, TAU); c.restore(); c.fill()  # snout
    c.set_source_rgb(.12, .05, .2); c.arc(100, -32, 6, 0, TAU); c.fill(); c.arc(68, -48, 5, 0, TAU); c.fill()
    c.set_source_rgb(*[v * .75 for v in col]); c.save(); c.translate(48, -50); c.rotate(.5); c.scale(.6, 1.2); c.arc(0, 0, 16, 0, TAU); c.restore(); c.fill()
    c.set_source_rgb(*col)
    for lx in (-38, -15, 18, 40): c.rectangle(lx - 7, 20, 14, 38); c.fill()
    c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-58, -8); c.curve_to(-80, -30, -78, -50, -70, -60); c.stroke()
    c.restore()

def star(c, x, y, r, col):
    c.move_to(x, y - r)
    for i in range(1, 10):
        a = i * TAU / 10; rr = r if i % 2 == 0 else r * .45
        c.line_to(x + math.sin(a) * rr, y - math.cos(a) * rr)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(5); c.stroke()

def bubble(c, x, y, w, h, col):
    card(c, x, y, w, h, fill=col, r=30)
    c.set_source_rgb(*col); c.move_to(x + 40, y + h - 4); c.line_to(x + 30, y + h + 40); c.line_to(x + 90, y + h - 4); c.close_path(); c.fill()

S = [  # (start, scene)
    (0.0, "hook"), (4.24, "study"), (7.04, "logo"), (13.55, "map"), (17.25, "count"), (22.09, "scientist"),
    (28.53, "roll"), (31.01, "wow"), (33.87, "earth"), (39.77, "inner"), (42.99, "sun"), (47.54, "dizzy"),
    (51.33, "leash"), (57.20, "spin"), (63.40, "mystery"), (69.55, "walk"), (73.54, "comments"), (77.38, "follow")]

def scene_at(t):
    cur = S[0]
    for s in S:
        if t >= s[0]: cur = s
    nxt = [s[0] for s in S if s[0] > cur[0]]
    return cur[1], t - cur[0], (nxt[0] if nxt else DUR) - cur[0]

BGS = {"hook": ((1, .4, .6), (1, .75, .3)), "study": ((.35, .75, 1), (.6, .45, 1)), "logo": ((1, .5, .3), (1, .35, .6)),
       "map": ((.3, .85, .75), (.3, .55, 1)), "count": ((.6, .4, 1), (1, .4, .7)), "scientist": ((1, .75, .2), (1, .45, .45)),
       "roll": ((.3, .55, 1), (.65, .35, 1)), "wow": ((1, .3, .5), (1, .7, .2)), "earth": ((.1, .15, .45), (.35, .2, .6)),
       "inner": ((.55, .3, .9), (1, .4, .6)), "sun": ((1, .55, .15), (.9, .2, .35)), "dizzy": ((.45, .85, .5), (.3, .6, 1)),
       "leash": ((.4, .85, .9), (.5, .5, 1)), "spin": ((1, .45, .65), (.6, .4, 1)), "mystery": ((.2, .1, .4), (.5, .2, .7)),
       "walk": ((1, .7, .4), (1, .45, .55)), "comments": ((.35, .65, 1), (.4, .9, .7)), "follow": ((1, .35, .55), (1, .7, .25))}

def draw(c, t):
    name, lt, dur = scene_at(t)
    bg(c, t, *BGS[name])
    pop = ease(lt / .45)
    cx, cy = W / 2, H / 2
    if name == "hook":
        ang = math.sin(lt * 6) * 1.6 * math.exp(-lt * 1.1)
        compass(c, cx, cy + 40, 300 * pop, ang, glow=.6)
        text(c, "¡HACIA EL NORTE!", cx, 110, 96, col=(1, 1, 1), scale=ease(lt / .4))
    elif name == "study":
        c.save(); c.translate(cx, cy + 30); c.rotate(-.06); card(c, -260 * pop, -300 * pop, 520 * pop, 600 * pop); c.restore()
        if pop > .9:
            for i in range(6):
                c.set_source_rgb(.75, .75, .85); rrect(c, cx - 200, cy - 180 + i * 70, 400 - (i % 3) * 60, 26, 13); c.fill()
            text(c, "ESTUDIO", cx, cy - 250, 64, col=(.2, .5, .95), ow=6)
        sp = ease((lt - .9) / .35)
        if sp > 0:
            c.save(); c.translate(cx + 140, cy + 200); c.rotate(-.25); c.scale(sp, sp)
            c.set_source_rgba(.9, .1, .25, .9); rrect(c, -190, -60, 380, 120, 20); c.set_line_width(12); c.stroke()
            text(c, "¡ES REAL!", 0, 0, 80, col=(.9, .1, .25), outline=(1, 1, 1), ow=4)
            c.restore()
        mx = cx - 120 + 80 * math.sin(lt * 2.5); my = cy - 40 + 40 * math.cos(lt * 2)
        c.set_source_rgba(.8, .95, 1, .5); c.arc(mx, my, 90, 0, TAU); c.fill()
        c.set_source_rgb(.12, .05, .2); c.set_line_width(16); c.arc(mx, my, 90, 0, TAU); c.stroke()
        c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(mx + 64, my + 64); c.line_to(mx + 150, my + 150); c.stroke()
    elif name == "logo":
        for i in range(7):
            a = i * TAU / 7 + lt * .6
            star(c, cx + math.cos(a) * 360, cy + 20 + math.sin(a) * 300, 34 + 8 * math.sin(lt * 3 + i), PAL[i % 6])
        s = pop * (1 + .05 * math.sin(lt * 4))
        c.save(); c.translate(cx, cy - 40); c.scale(s, s)
        c.set_source_rgb(1, 1, 1); c.arc(0, 0, 190, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        paw(c, 0, 0, 2.6); c.restore()
        text(c, "Huellitas Curiosas", cx, cy + 260, 92, col=(1, .9, .3), scale=ease((lt - .3) / .4))
        text(c, "con Toby", cx, cy + 360, 60, scale=ease((lt - .6) / .4))
    elif name == "map":
        p1 = ease(lt / .4); p2 = ease((lt - 1.4) / .4)
        text(c, "LOS CIENTÍFICOS", cx, 90, 80, col=(1, .9, .3))
        if p1 > 0:
            c.save(); c.translate(290, cy + 20); c.scale(p1, p1)
            card(c, -220, -230, 440, 460, fill=(1, 1, 1)); flag_cz(c, -170, -180, 340, 220)
            text(c, "Praga", 0, 110, 72, col=(.2, .5, .95), ow=6); text(c, "República Checa", 0, 175, 40, col=(.3, .2, .4), outline=(1, 1, 1), ow=2)
            c.restore()
        if p2 > 0:
            c.save(); c.translate(W - 290, cy + 20); c.scale(p2, p2)
            card(c, -220, -230, 440, 460, fill=(1, 1, 1)); flag_de(c, -170, -180, 340, 220)
            text(c, "Alemania", 0, 120, 72, col=(.9, .1, .25), ow=6)
            c.restore()
        text(c, "+", cx, cy + 20, 120, col=(1, .9, .3), scale=p2)
    elif name == "count":
        items = [("70", "perros"), ("37", "razas"), ("2", "años")]
        for i, (n, l) in enumerate(items):
            p = ease((lt - i * 1.1) / .4)
            if p <= 0: continue
            x = 200 + i * 340; y = cy + 30
            c.save(); c.translate(x, y); c.scale(p, p)
            card(c, -150, -200, 300, 400, fill=PAL[i + 1])
            val = n if lt - i * 1.1 > .9 else str(int(int(n) * clamp((lt - i * 1.1) / .9)))
            text(c, val, 0, -50, 150, family="Anton", ow=10)
            text(c, l, 0, 110, 70, ow=8)
            c.restore()
        text(c, "¡DURANTE 2 AÑOS!", cx, 100, 80, col=(1, .9, .3), scale=ease((lt - 3.2) / .4))
    elif name == "scientist":
        # clipboard + compass + dog with privacy bush
        c.save(); c.translate(260, cy + 40); c.rotate(-.08); c.scale(pop, pop)
        card(c, -170, -230, 340, 460, fill=(1, .97, .85))
        c.set_source_rgb(.55, .35, .2); rrect(c, -70, -260, 140, 60, 15); c.fill()
        for i in range(5):
            c.set_source_rgb(.2, .5, .95); text(c, ["N", "N", "S", "N", "S"][i], -110, -150 + i * 75, 48, col=(.2, .5, .95), ow=4)
            c.set_source_rgb(.7, .7, .8); rrect(c, -70, -165 + i * 75, 190, 26, 13); c.fill()
        c.restore()
        compass(c, W - 260, cy - 120, 140 * pop, math.sin(lt * 3) * .3)
        dog(c, W - 330, cy + 250, 1.3 * pop)
        # bush for privacy
        for i, (bx, by, br) in enumerate([(-60, 0, 70), (0, -30, 80), (60, 0, 70)]):
            c.set_source_rgb(.2, .7, .35); c.arc(W - 330 + bx + 80, cy + 260 + by, br * pop, 0, TAU); c.fill()
        text(c, "¿HACIA DÓNDE MIRA?", cx, 90, 80, col=(1, 1, 1), scale=ease((lt - .3) / .4))
        if lt > 4.6:
            text(c, "¡mientras hace popó!", cx, H - 160, 70, col=(1, .9, .3), scale=ease((lt - 4.6) / .35))
    elif name == "roll":
        n = int(1893 * clamp(lt / 1.6) ** .6)
        text(c, f"{n:,}", cx, cy - 10, 260, family="Anton", col=(1, .9, .3), ow=14, scale=pop * (1 + .04 * math.sin(lt * 12) * (lt < 1.6)))
        text(c, "observaciones", cx, cy + 180, 80, scale=pop)
        for i in range(6): paw(c, 120 + i * 170, 120 + 20 * math.sin(lt * 5 + i), .9, PAL[i])
    elif name == "wow":
        s = ease(lt / .35)
        c.save(); c.translate(cx, cy); c.rotate(lt * .5); c.scale(s, s)
        c.move_to(0, -380)
        for i in range(1, 24):
            a = i * TAU / 24; r = 380 if i % 2 == 0 else 250
            c.line_to(math.sin(a) * r, -math.cos(a) * r)
        c.close_path(); c.set_source_rgb(1, .9, .3); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(10); c.stroke()
        c.restore()
        text(c, "¡WOW!", cx, cy, 200, family="Anton", col=(1, .3, .5), ow=12, scale=s * (1 + .06 * math.sin(lt * 10)))
    elif name == "earth":
        earth(c, cx, cy + 20, 220 * pop, lt)
        if lt > 2.9:
            p = ease((lt - 2.9) / .4)
            c.set_source_rgba(1, .2, .35, .95); c.set_line_width(18 * p); c.move_to(cx, cy - 380); c.line_to(cx, cy + 420); c.stroke()
            text(c, "NORTE  –  SUR", cx, cy + 20, 84, col=(1, 1, 1), scale=p)
        text(c, "CAMPO MAGNÉTICO", cx, 70, 70, col=(1, .9, .3), scale=ease(lt / .4))
    elif name == "inner":
        dog(c, cx - 120, cy + 90, 4.2 * pop, col=(.95, .65, .35))
        compass(c, cx - 60, cy + 70, 120 * pop, math.sin(lt * 2) * .1, glow=.8 + .2 * math.sin(lt * 5))
        text(c, "¡BRÚJULA INTERNA!", cx, 100, 90, col=(1, .9, .3), scale=ease((lt - .2) / .4))
    elif name == "sun":
        sx, sy = 250, 260
        for i in range(14):
            a = i * TAU / 14 + lt * .8; r1 = 170; r2 = 230 + 50 * math.sin(lt * 7 + i * 2)
            c.move_to(sx + math.cos(a) * r1, sy + math.sin(a) * r1); c.line_to(sx + math.cos(a) * r2, sy + math.sin(a) * r2)
            c.set_source_rgb(1, .85, .2); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.set_source_rgb(1, .75, .1); c.arc(sx, sy, 160 * pop, 0, TAU); c.fill_preserve(); c.set_source_rgb(.12, .05, .2); c.set_line_width(9); c.stroke()
        earth(c, W - 300, cy + 140, 150 * pop, lt, wobble=1.0)
        text(c, "¡TORMENTA SOLAR!", 340, H - 120, 62, col=(1, 1, 1), scale=ease((lt - .4) / .4))
    elif name == "dizzy":
        compass(c, cx, cy + 30, 280 * pop, lt * 11 + math.sin(lt * 5) * 2)
        for i in range(3):
            a = lt * 4 + i * TAU / 3
            star(c, cx + math.cos(a) * 340, cy - 260 + math.sin(a) * 60, 40, PAL[i])
        text(c, "¡SE CONFUNDEN!", cx, 90, 90, col=(1, .9, .3), scale=ease(lt / .4))
    elif name == "leash":
        p1 = ease(lt / .4); p2 = ease((lt - 1.2) / .4)
        c.save(); c.translate(280, cy + 40); c.scale(p1, p1)
        card(c, -220, -280, 440, 560, fill=(1, .85, .85)); dog(c, -40, 40, 1.5)
        c.set_source_rgb(.8, .1, .2); c.set_line_width(10); c.move_to(70, -30); c.curve_to(120, -150, 160, -200, 180, -260); c.stroke()
        text(c, "Con correa", 0, -210, 54, col=(.8, .1, .2), outline=(1, 1, 1), ow=4)
        c.set_source_rgb(.85, .1, .2); c.set_line_width(26); c.move_to(110, 120); c.line_to(190, 200); c.move_to(190, 120); c.line_to(110, 200); c.stroke()
        c.restore()
        if p2 > 0:
            c.save(); c.translate(W - 280, cy + 40); c.scale(p2, p2)
            card(c, -220, -280, 440, 560, fill=(.85, 1, .85)); dog(c, -40 + 20 * math.sin(lt * 6), 40 - abs(30 * math.sin(lt * 6)), 1.5)
            text(c, "¡Libre!", 0, -210, 64, col=(.1, .6, .25), outline=(1, 1, 1), ow=4)
            c.set_source_rgb(.1, .7, .3); c.set_line_width(26); c.move_to(105, 160); c.line_to(140, 200); c.line_to(205, 110); c.stroke()
            c.restore()
        text(c, "LIBERTAD", cx, 70, 80, col=(1, .9, .3), scale=ease((lt - 2.5) / .4))
    elif name == "spin":
        c.save(); c.translate(cx, cy + 40); c.rotate(lt * 3)
        c.set_source_rgb(1, 1, 1); c.set_line_width(28); c.arc(0, 0, 300, 0, TAU * .8); c.stroke()
        c.move_to(300 + 50, 0); c.line_to(300 - 50, 0); c.line_to(300, 70); c.close_path(); c.fill()
        c.restore()
        c.save(); c.translate(cx, cy + 40); c.rotate(-lt * 3); dog(c, 0, 0, 1.6 * pop); c.restore()
        text(c, "¿DÓNDE ESTÁ MI NORTE?", cx, 80, 76, col=(1, .9, .3), scale=ease(lt / .4))
    elif name == "mystery":
        b = abs(math.sin(lt * 4)) * 40
        text(c, "?", cx, cy - b, 520, family="Anton", col=(1, .9, .3), ow=16, scale=pop)
        text(c, "?", 170, cy + 120, 200, family="Anton", col=(.6, .8, 1), ow=10, scale=ease((lt - .5) / .4))
        text(c, "?", W - 170, cy - 140, 200, family="Anton", col=(1, .5, .7), ow=10, scale=ease((lt - .8) / .4))
        if lt > 4.6: text(c, "¡MISTERIO!", cx, H - 170, 110, col=(1, 1, 1), scale=ease((lt - 4.6) / .35))
    elif name == "walk":
        # sunrise + walking dog + compass
        c.set_source_rgb(1, .85, .3); c.arc(cx, H - 120, 260, TAU / 2, TAU); c.fill()
        c.set_source_rgb(.3, .75, .4); c.rectangle(0, H - 160, W, 160); c.fill()
        dx = -200 + (lt * 120) % (W + 400)
        dog(c, dx, H - 230 - abs(10 * math.sin(lt * 8)), 1.6)
        compass(c, W - 200, 230, 140 * pop, math.sin(lt * 2) * .2)
        text(c, "¡FÍJATE!", 260, 200, 110, col=(1, 1, 1), scale=ease(lt / .4))
    elif name == "comments":
        msgs = [("¡Mi perro sí lo hace!", PAL[2]), ("Siempre mira al norte", PAL[1]), ("¡No lo sabía!", PAL[0])]
        for i, (m, col) in enumerate(msgs):
            p = ease((lt - i * .7) / .4)
            if p <= 0: continue
            c.save(); c.translate(110 + (i % 2) * 120, 110 + i * 250); c.scale(p, p)
            bubble(c, 0, 0, 760, 170, (1, 1, 1))
            c.set_source_rgb(*col); c.arc(90, 85, 55, 0, TAU); c.fill(); paw(c, 90, 85, .9, (1, 1, 1))
            text(c, m, 460, 85, 58, col=(.2, .1, .3), outline=(1, 1, 1), ow=2)
            c.restore()
    elif name == "follow":
        s = pop * (1 + .06 * math.sin(lt * 7))
        c.save(); c.translate(cx, cy + 40); c.scale(s, s)
        c.set_source_rgba(0, 0, 0, .3); rrect(c, -330 + 10, -110 + 14, 660, 220, 110); c.fill()
        c.set_source_rgb(1, .17, .33); rrect(c, -330, -110, 660, 220, 110); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
        text(c, "+ SEGUIR", 0, 0, 120, family="Anton", ow=8)
        c.restore()
        text(c, "¡Más secretos de perros!", cx, 110, 76, col=(1, .9, .3), scale=ease((lt - .2) / .4))
        for i in range(5): paw(c, 150 + i * 195, H - 110 - abs(30 * math.sin(lt * 6 + i)), .9, PAL[i])

if __name__ == "__main__":
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    n = int(DUR * FPS)
    only = [float(a) for a in sys.argv[1:]]
    if only:
        for k, tt in enumerate(only):
            c = cairo.Context(surf); draw(c, tt); surf.write_to_png(f"/tmp/tb/test{k}.png")
    else:
        out = sys.stdout.buffer
        for i in range(n):
            c = cairo.Context(surf); draw(c, i / FPS); surf.flush()
            out.write(bytes(surf.get_data()))
