"""Naimisharanya ashram. Book: Adi Parva 1, PDF p.27 (Shaunaka's 12-year sacrifice).
Fixed: sacred forest clearing at dawn, thatched huts, square yajna altar, deer, mist."""
import math, random
import cairocffi as cairo
from puppet import rgb, ellipse, fill_stroke, INK

W, H = 1080, 1920
GROUND_Y = 1380

def static_layer(sepia=False):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    top, mid = ('#3e2a1e', '#a0703e') if sepia else ('#f6b26b', '#fde3b0')
    g.add_color_stop_rgb(0, *rgb(top)); g.add_color_stop_rgb(1, *rgb(mid))
    ctx.set_source(g); ctx.paint()
    if not sepia:  # rising sun
        rg = cairo.RadialGradient(760, 820, 10, 760, 820, 420)
        rg.add_color_stop_rgba(0, 1, 0.95, 0.7, 1); rg.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
        ctx.set_source(rg); ctx.paint()
        ellipse(ctx, 760, 820, 90, 90); ctx.set_source_rgb(*rgb('#fff1c9')); ctx.fill()
    # hills
    for i, (c, yb) in enumerate([('#c98d5e', 1040), ('#9c6a48', 1120)]):
        ctx.move_to(0, H)
        for x in range(0, W + 60, 60):
            ctx.line_to(x, yb - 60 * math.sin(x / 170 + i * 2) - 30 * math.sin(x / 61))
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgb(*rgb(c)); ctx.fill()
    # trees
    rnd = random.Random(7)
    for i in range(14):
        tx = rnd.uniform(-40, W + 40); ty = rnd.uniform(1120, 1260); sc = rnd.uniform(0.8, 1.4)
        if 380 < tx < 700: continue
        ctx.rectangle(tx - 12 * sc, ty - 160 * sc, 24 * sc, 170 * sc); fill_stroke(ctx, '#5b3a22', 3)
        for j in range(5):
            ellipse(ctx, tx + rnd.uniform(-70, 70) * sc, ty - 200 * sc + rnd.uniform(-60, 30) * sc,
                    rnd.uniform(60, 95) * sc, rnd.uniform(50, 75) * sc)
            fill_stroke(ctx, rnd.choice(['#3f6b2f', '#4f7d35', '#355c28']), 3)
    # huts
    for hx, hs in ((130, 1.0), (930, 0.85)):
        ctx.rectangle(hx - 90 * hs, 1260 - 120 * hs, 180 * hs, 120 * hs); fill_stroke(ctx, '#b88a55')
        ctx.move_to(hx - 130 * hs, 1260 - 110 * hs); ctx.line_to(hx, 1260 - 230 * hs)
        ctx.line_to(hx + 130 * hs, 1260 - 110 * hs); ctx.close_path(); fill_stroke(ctx, '#c9a25c')
        ctx.rectangle(hx - 26 * hs, 1260 - 80 * hs, 52 * hs, 80 * hs); fill_stroke(ctx, '#4a3020', 3)
    # ground
    g2 = cairo.LinearGradient(0, GROUND_Y - 140, 0, H)
    g2.add_color_stop_rgb(0, *rgb('#8f6b3a' if not sepia else '#5a3f26'))
    g2.add_color_stop_rgb(1, *rgb('#5e4426' if not sepia else '#2e1f14'))
    ctx.rectangle(0, 1250, W, H); ctx.set_source(g2); ctx.fill()
    for i in range(160):  # grass tufts
        gx, gy = rnd.uniform(0, W), rnd.uniform(1270, H)
        ctx.move_to(gx, gy); ctx.line_to(gx - 6, gy - 18); ctx.move_to(gx, gy); ctx.line_to(gx + 7, gy - 16)
        ctx.set_source_rgba(0.25, 0.4, 0.15, 0.7); ctx.set_line_width(3); ctx.stroke()
    # deer silhouette (far right)
    ctx.save(); ctx.translate(880, 1300); ctx.scale(0.7, 0.7)
    ellipse(ctx, 0, 0, 60, 26); ctx.move_to(40, -10); ctx.line_to(70, -60); ctx.line_to(84, -54)
    ctx.line_to(60, -6); ctx.close_path()
    for lx in (-40, -24, 30, 44):
        ctx.rectangle(lx, 10, 7, 50)
    ctx.set_source_rgb(*rgb('#6e4527')); ctx.fill(); ctx.restore()
    if sepia:  # vignette
        vg = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1200)
        vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.7)
        ctx.set_source(vg); ctx.paint()
    return surf

def altar(ctx, x, y, t, s=1.0):
    """Square yajna altar with flickering fire and smoke."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.line_to(150, 0); ctx.line_to(120, -60); ctx.line_to(-120, -60)
    ctx.close_path(); fill_stroke(ctx, '#a0522d')
    for i in range(5):
        ctx.rectangle(-140 + i * 58, -30, 50, 26); fill_stroke(ctx, '#b5653a', 2)
    for k, (c, sc) in enumerate((('#e8461e', 1.0), ('#f59a1f', 0.72), ('#ffe27a', 0.42))):
        ctx.move_to(-100 * sc, -60)
        n = 6
        for i in range(n + 1):
            fx = -100 * sc + i * 200 * sc / n
            h = (170 + 60 * math.sin(t * 9 + i * 1.7 + k)) * sc * (1 - abs(i - n / 2) / (n / 1.4))
            ctx.line_to(fx, -60 - max(h, 20 * sc))
        ctx.line_to(100 * sc, -60); ctx.close_path()
        ctx.set_source_rgb(*rgb(c)); ctx.fill()
    for i in range(6):  # smoke puffs
        ph = (t * 0.25 + i / 6) % 1
        ellipse(ctx, math.sin(ph * 6 + i) * 40, -260 - ph * 700, 40 + ph * 120, 30 + ph * 90)
        ctx.set_source_rgba(0.95, 0.93, 0.9, 0.28 * (1 - ph)); ctx.fill()
    ctx.restore()
