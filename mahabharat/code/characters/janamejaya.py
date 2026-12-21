"""King Janamejaya (snake sacrifice, told by Sauti). Fixed: ~30 yrs, fair-wheatish,
black moustache, gold crown, maroon and gold silk."""
from puppet import draw as _draw, ellipse, fill_stroke

def _hair_back(ctx):
    ellipse(ctx, -6, -30, 66, 54); fill_stroke(ctx, '#1c130d')

def _front(ctx):  # crown
    ctx.move_to(-58, -52); ctx.line_to(-50, -120); ctx.line_to(-24, -92); ctx.line_to(0, -138)
    ctx.line_to(24, -92); ctx.line_to(50, -120); ctx.line_to(58, -52); ctx.close_path()
    fill_stroke(ctx, '#e0b23a', 4)
    ellipse(ctx, 0, -78, 10, 10); fill_stroke(ctx, '#c0262c', 3)

def _beard(ctx, talk):  # moustache only
    ctx.move_to(-10, 30); ctx.curve_to(0, 22, 24, 22, 34, 30)
    ctx.set_source_rgb(0.11, 0.07, 0.05); ctx.set_line_width(7); ctx.stroke()

LOOK = dict(skin='#d49a6a', chest='#d49a6a', cloth='#7a1f2b', cloth2='#e0b23a', hair='#1c130d',
            mala='#e0b23a', tilak='#c0262c', hair_back=_hair_back, hair_front=_front, beard=_beard)

def draw(ctx, x, y, s=1.0, t=0.0, **kw):
    _draw(ctx, LOOK, x, y, s, t, blink_offset=2.3, **kw)
