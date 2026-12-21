import math, random
import cairocffi as cairo
from puppet import rgb, ellipse, fill_stroke
W, H = 1080, 1920
def new(): s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); return s, cairo.Context(s)
def vgrad(ctx, y0, y1, c0, c1, x=0, w=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *rgb(c0)); g.add_color_stop_rgb(1, *rgb(c1))
    ctx.rectangle(x, y0, w, y1 - y0); ctx.set_source(g); ctx.fill()
def glow(ctx, x, y, r, rgba):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *rgba); g.add_color_stop_rgba(1, rgba[0], rgba[1], rgba[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()
def trees(ctx, rnd, n, y0, y1, skip=None, sc=(0.8, 1.4)):
    for i in range(n):
        tx = rnd.uniform(-40, W + 40); ty = rnd.uniform(y0, y1); s = rnd.uniform(*sc)
        if skip and skip[0] < tx < skip[1]: continue
        ctx.rectangle(tx - 12 * s, ty - 160 * s, 24 * s, 170 * s); fill_stroke(ctx, '#5b3a22', 3)
        for j in range(5):
            ellipse(ctx, tx + rnd.uniform(-70, 70) * s, ty - 200 * s + rnd.uniform(-60, 30) * s, rnd.uniform(60, 95) * s, rnd.uniform(50, 75) * s)
            fill_stroke(ctx, rnd.choice(['#3f6b2f', '#4f7d35', '#355c28']), 3)
def pad(surf):
    p = cairo.SurfacePattern(surf); p.set_extend(cairo.EXTEND_PAD); return p
