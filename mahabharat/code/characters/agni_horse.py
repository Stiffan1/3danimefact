"""The divine horse in Nagaloka (Agni, PDF p.153). Fixed: white-gold horse; fire=1 breathes flame from every hair."""
import math
from puppet import ellipse, fill_stroke, rgb, INK

def draw(ctx, x, y, s=1.0, t=0.0, fire=0.0, run=0.0, face=1, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    if fire:
        for k in range(40):
            a = k / 40 * 2 * math.pi; r = 200 + 120 * fire * (0.6 + 0.4 * math.sin(t * 12 + k))
            ellipse(ctx, math.cos(a) * r * 1.3, -260 + math.sin(a) * r * 0.8, 40 * fire, 60 * fire)
            ctx.set_source_rgba(1, 0.45 + 0.3 * math.sin(k), 0.1, 0.55 * fire); ctx.fill()
    g = math.sin(run * 2 * math.pi)
    for lx, ph in ((-130, 0), (-90, 1), (100, 1), (140, 0)):
        sw = (g if ph else -g) * 30
        ctx.move_to(lx, -220); ctx.line_to(lx + sw, -10)
        ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.stroke_preserve()
        ctx.set_source_rgb(*rgb('#f4efe2')); ctx.set_line_width(26); ctx.stroke()
    ellipse(ctx, 0, -270, 200, 90); fill_stroke(ctx, '#f8f4ea')
    ctx.move_to(-190, -290); ctx.curve_to(-280, -250, -270, -160, -240, -120)  # tail
    ctx.set_source_rgb(*rgb('#f0c040')); ctx.set_line_width(26); ctx.stroke()
    ctx.move_to(150, -320); ctx.line_to(250, -470); ctx.line_to(310, -440); ctx.line_to(220, -280); ctx.close_path()
    fill_stroke(ctx, '#f8f4ea')
    ellipse(ctx, 300, -440, 70, 40); fill_stroke(ctx, '#f8f4ea')
    ctx.move_to(170, -320); ctx.curve_to(200, -420, 240, -470, 260, -480)  # mane
    ctx.set_source_rgb(*rgb('#f0c040')); ctx.set_line_width(24); ctx.stroke()
    ellipse(ctx, 296, -452, 8, 9); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
