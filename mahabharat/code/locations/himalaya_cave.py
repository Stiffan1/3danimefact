"""Vyasa's Himalayan cave (PDF p.36-38). Fixed: snow peaks at dusk, cave mouth, oil lamps, palm-leaf stacks."""
import math, random
from locations._base import *
def static_layer():
    s, ctx = new(); vgrad(ctx, 0, 1100, '#2a3a6a', '#e8a070')
    rnd = random.Random(2)
    for i, (c, yb, amp) in enumerate([('#9aa6c8', 900, 260), ('#6e7aa0', 1050, 200)]):
        ctx.move_to(0, H); x = 0
        while x <= W + 200:
            ctx.line_to(x, yb - amp * abs(math.sin(x / 210 + i))); x += 105
        ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgb(*rgb(c)); ctx.fill()
    for px in (210, 640, 900):  # snow caps
        ctx.move_to(px - 70, 700); ctx.line_to(px, 610); ctx.line_to(px + 70, 700); ctx.close_path(); ctx.set_source_rgb(0.97, 0.97, 1); ctx.fill()
    ctx.rectangle(0, 0, W, H)                                        # rock frame around the cave mouth
    ctx.move_to(60, 1350); ctx.curve_to(60, 700, 300, 480, 540, 480); ctx.curve_to(780, 480, 1020, 700, 1020, 1350); ctx.close_path()
    ctx.set_fill_rule(1); ctx.set_source_rgb(*rgb('#4a382c')); ctx.fill(); ctx.set_fill_rule(0)
    for k in range(50):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        if 60 < x < 1020 and 480 < y < 1350: continue
        ellipse(ctx, x, y, rnd.uniform(20, 80), rnd.uniform(10, 40)); ctx.set_source_rgba(0.18, 0.13, 0.1, 0.5); ctx.fill()
    vgrad(ctx, 1300, H, '#5a4636', '#2e231b')                         # cave floor
    for k in range(4):  # palm-leaf stacks
        ctx.rectangle(760 + k * 6, 1500 - k * 26, 200, 24); fill_stroke(ctx, '#d9b878', 3)
    return s
def lamps(ctx, t):
    for lx, ly in ((180, 1440), (900, 1360)):
        ellipse(ctx, lx, ly, 34, 12); fill_stroke(ctx, '#b06a2a', 3)
        f = 1 + 0.15 * math.sin(t * 11 + lx)
        glow(ctx, lx, ly - 30, 120, (1, 0.8, 0.4, 0.35))
        ellipse(ctx, lx, ly - 28 * f, 9, 22 * f); ctx.set_source_rgb(1, 0.75, 0.2); ctx.fill()
