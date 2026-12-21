"""Forest road and lake on Uttanka's journey (PDF p.149, 152). Fixed: day forest, dirt road; lake=True adds the sarovar."""
import random
from locations._base import *
def static_layer(lake=False):
    s, ctx = new(); vgrad(ctx, 0, 1260, '#7ec4e8', '#e8f2d8')
    rnd = random.Random(9); trees(ctx, rnd, 18, 1050, 1250)
    vgrad(ctx, 1200, H, '#6f9a3e', '#3e5e22')
    if lake:
        ellipse(ctx, 540, 1560, 620, 220); fill_stroke(ctx, '#4f9ac8')
        for k in range(8): ellipse(ctx, 300 + k * 70, 1520 + (k % 3) * 40, 40, 6); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        for lx in (180, 900): ellipse(ctx, lx, 1600, 40, 18); fill_stroke(ctx, '#f4a0b4', 2)
    else:
        ctx.move_to(380, 1200); ctx.line_to(700, 1200); ctx.line_to(1000, H); ctx.line_to(80, H); ctx.close_path(); ctx.set_source_rgb(*rgb('#b8915a')); ctx.fill()
    return s
