"""Nagaraja Takshaka (PDF p.152-153). Fixed: huge dark-green cobra, golden hood pattern, ruby crown."""
import math
from puppet import ellipse, fill_stroke, rgb, INK

def draw(ctx, x, y, s=1.0, t=0.0, rise=1.0, talk=0.0, face=1, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    ctx.move_to(-260, 0)
    for k in range(12):
        ctx.line_to(-260 + k * 40, -20 * math.sin(k * 0.9 + t * 3))
    ctx.set_source_rgb(*INK); ctx.set_line_width(70); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb('#2f5a2a')); ctx.set_line_width(58); ctx.stroke()
    h = 420 * rise
    sw = math.sin(t * 2) * 20
    ctx.move_to(200, 0); ctx.curve_to(260, -h * 0.3, 140 + sw, -h * 0.7, 180 + sw, -h)
    ctx.set_source_rgb(*INK); ctx.set_line_width(80); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb('#2f5a2a')); ctx.set_line_width(68); ctx.stroke()
    ctx.save(); ctx.translate(180 + sw, -h)
    ellipse(ctx, 0, 0, 120, 140); fill_stroke(ctx, '#2f5a2a')                # hood
    ellipse(ctx, 0, 20, 70, 90); fill_stroke(ctx, '#d9b440', 3)
    for k in (-1, 1):
        ellipse(ctx, k * 30, 10, 14, 18); fill_stroke(ctx, '#1e2a12', 2)
    ellipse(ctx, 0, -60, 50, 40); fill_stroke(ctx, '#3a6a30')                 # head
    for k in (-1, 1):
        ellipse(ctx, k * 20, -66, 8, 6); ctx.set_source_rgb(*rgb('#ffd34a')); ctx.fill()
    if talk > 0.15:
        ctx.move_to(0, -30); ctx.line_to(0, -30 + 30 * talk); ctx.set_source_rgb(*rgb('#c0262c')); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-36, -90); ctx.line_to(-28, -140); ctx.line_to(0, -112); ctx.line_to(28, -140); ctx.line_to(36, -90)
    ctx.close_path(); fill_stroke(ctx, '#f0c040', 3)
    ellipse(ctx, 0, -110, 8, 8); ctx.set_source_rgb(*rgb('#c0262c')); ctx.fill()
    ctx.restore(); ctx.restore()
