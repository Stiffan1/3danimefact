"""Shri Ganesha, scribe of the Mahabharata (PDF p.38). Fixed: elephant head, one broken tusk,
warm golden-red skin, four arms, red silk dhoti, gold crown, writing stylus. Shown with reverence."""
import math
from puppet import ellipse, fill_stroke, limb, rgb, INK
SKIN, CLOTH, GOLD = '#e08850', '#c0262c', '#f0c040'

def draw(ctx, x, y, s=1.0, t=0.0, write=0.0, talk=0.0, face=1, **kw):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    ellipse(ctx, 0, -60, 190, 70); fill_stroke(ctx, CLOTH)                 # seated legs
    ctx.rectangle(-190, -40, 380, 20); fill_stroke(ctx, GOLD, 3)
    ellipse(ctx, 0, -230, 120, 140); fill_stroke(ctx, SKIN)                 # belly/torso
    ctx.move_to(-60, -340); ctx.line_to(80, -120); ctx.set_source_rgb(*rgb('#f4ecd8')); ctx.set_line_width(6); ctx.stroke()
    w = math.sin(t * 14) * 14 * write
    limb(ctx, [(-100, -300), (-170, -380), (-150, -440)], 30, SKIN)        # back arms
    limb(ctx, [(100, -300), (170, -380), (150, -440)], 30, SKIN)
    ellipse(ctx, -150, -456, 18, 18); fill_stroke(ctx, '#f39c34', 3)        # modak / lotus
    ellipse(ctx, 150, -456, 22, 14); fill_stroke(ctx, '#f4a0b4', 3)
    limb(ctx, [(-100, -290), (-140, -200), (-80, -150)], 32, SKIN)         # front arms
    limb(ctx, [(100, -290), (150 + w, -200), (190 + w, -150)], 32, SKIN)
    if write:  # stylus
        ctx.move_to(190 + w, -150); ctx.line_to(230 + w, -210)
        ctx.set_source_rgb(*rgb('#6b4a2a')); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); ctx.translate(0, -420)                                    # head
    for sgn in (-1, 1):                                                   # ears
        ctx.move_to(sgn * 60, -60); ctx.curve_to(sgn * 190, -120, sgn * 200, 40, sgn * 70, 50)
        ctx.close_path(); fill_stroke(ctx, '#d87848')
        ctx.move_to(sgn * 70, -40); ctx.curve_to(sgn * 160, -80, sgn * 160, 20, sgn * 80, 30)
        ctx.set_source_rgba(0.9, 0.5, 0.5, 0.5); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 0, -20, 90, 96); fill_stroke(ctx, SKIN)
    sw = math.sin(t * 1.3) * 18 + talk * 10                               # trunk sway
    ctx.move_to(-22, 20); ctx.curve_to(-30, 120, 30 + sw, 170, 60 + sw, 150)
    ctx.curve_to(70 + sw, 140, 60 + sw, 120, 46 + sw, 130); ctx.curve_to(20, 140, 22, 90, 22, 20)
    ctx.close_path(); fill_stroke(ctx, SKIN)
    ctx.move_to(-40, 40); ctx.curve_to(-60, 70, -64, 90, -50, 96); ctx.line_to(-36, 50)  # whole tusk
    ctx.close_path(); fill_stroke(ctx, '#fbf6ea', 3)
    ctx.move_to(40, 40); ctx.line_to(50, 64); ctx.line_to(36, 60); ctx.close_path(); fill_stroke(ctx, '#fbf6ea', 3)  # broken tusk
    for ex in (-34, 34):
        ellipse(ctx, ex, -24, 9, 11); fill_stroke(ctx, '#fbf6ea', 3)
        ellipse(ctx, ex + 2, -22, 4, 5); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-14, -80); ctx.line_to(0, -54); ctx.line_to(14, -80)     # tilak
    ctx.set_source_rgb(*rgb('#c0262c')); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-70, -90); ctx.line_to(-56, -190); ctx.line_to(-24, -150); ctx.line_to(0, -220)
    ctx.line_to(24, -150); ctx.line_to(56, -190); ctx.line_to(70, -90); ctx.close_path(); fill_stroke(ctx, GOLD, 4)
    ellipse(ctx, 0, -130, 10, 10); fill_stroke(ctx, '#2fa84f', 3)
    ctx.restore(); ctx.restore()
