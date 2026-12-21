"""The great bull on Uttanka's road (Nagaraja Airavata in disguise, PDF p.149, 153). Fixed: huge white bull."""
import math
from puppet import ellipse, fill_stroke, rgb, INK

def draw(ctx, x, y, s=1.0, t=0.0, face=1, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    for lx in (-150, -100, 110, 160):
        ctx.rectangle(lx - 18, -200, 36, 200); fill_stroke(ctx, '#e8e2d4')
        ctx.rectangle(lx - 20, -20, 40, 20); fill_stroke(ctx, '#3a2a1c', 3)
    ellipse(ctx, 0, -260, 230, 110); fill_stroke(ctx, '#f2ede2')
    ellipse(ctx, 40, -360, 70, 50); fill_stroke(ctx, '#f2ede2')            # hump
    ctx.save(); ctx.translate(250, -300 + math.sin(t) * 4)
    ellipse(ctx, 0, 0, 80, 70); fill_stroke(ctx, '#f2ede2')
    for sgn in (-1, 1):
        ctx.move_to(-10 * sgn, -50); ctx.curve_to(-40 * sgn, -120, 20 * sgn, -150, 10 * sgn, -110)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke_preserve()
        ctx.set_source_rgb(*rgb('#c9a46a')); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, 50, 30, 40, 30); fill_stroke(ctx, '#e8b8a8')
    ellipse(ctx, 10, -14, 9, 10); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore(); ctx.restore()
