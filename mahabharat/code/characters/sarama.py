"""Sarama, the dog of the devas, and her pup Sarameya (PDF p.135). Fixed: golden-white coat,
divine glow for Sarama; small sandy pup with a white chest."""
import math
from puppet import ellipse, fill_stroke, rgb, INK

def draw(ctx, x, y, s=1.0, t=0.0, pup=False, talk=0.0, run=0.0, face=1, angry=0.0, **kw):
    coat, dark = ('#e9c98a', '#c79a52') if pup else ('#f3e6c4', '#d8b878')
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    if not pup:  # divine glow
        for r in (260, 200):
            ellipse(ctx, 0, -170, r * 1.3, r); ctx.set_source_rgba(1, 0.85 - 0.4 * angry, 0.4 - 0.3 * angry, 0.12); ctx.fill()
    g = math.sin(run * 2 * math.pi)
    for lx, ph in ((-90, 0), (-60, 1), (70, 1), (100, 0)):                # legs
        sw = (g if ph else -g) * 22
        ctx.move_to(lx, -120); ctx.line_to(lx + sw, -8)
        ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke_preserve()
        ctx.set_source_rgb(*rgb(dark)); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(-150, -170); ctx.curve_to(-220, -230 + g * 10, -230, -300, -200, -320)   # tail
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb(coat)); ctx.set_line_width(18); ctx.stroke()
    ellipse(ctx, 0, -160, 150, 70); fill_stroke(ctx, coat)                  # body
    ellipse(ctx, 110, -150, 40, 50); fill_stroke(ctx, '#fbf6ea', 3)        # chest
    ctx.save(); ctx.translate(150, -250 + math.sin(t * 2) * 3)             # head
    ctx.move_to(-30, -50); ctx.line_to(-50, -120); ctx.line_to(0, -70); ctx.close_path(); fill_stroke(ctx, dark)
    ellipse(ctx, 0, 0, 70, 62); fill_stroke(ctx, coat)
    ellipse(ctx, 60, 22, 50, 30 + talk * 10); fill_stroke(ctx, coat)       # snout
    ellipse(ctx, 104, 10, 12, 10); ctx.set_source_rgb(*INK); ctx.fill()
    if talk > 0.15:
        ctx.move_to(40, 40); ctx.line_to(100, 36 + talk * 18); ctx.set_source_rgb(*rgb('#7a2e22')); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-40, -10); ctx.line_to(-70, 50); ctx.line_to(-20, 20); ctx.close_path(); fill_stroke(ctx, dark)  # ear
    ellipse(ctx, 22, -14, 11, 12); fill_stroke(ctx, '#fbf6ea', 3)
    ellipse(ctx, 25, -12, 6, 7); ctx.set_source_rgb(*INK); ctx.fill()
    if angry:
        ctx.move_to(6, -36); ctx.line_to(42, -22); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    if pup and kw.get('cry'):
        ellipse(ctx, 26, 8 + (t * 60 % 40), 5, 8); ctx.set_source_rgba(0.5, 0.75, 1, 0.9); ctx.fill()
    ctx.restore(); ctx.restore()
