"""Maharshi Shaunaka, kulapati of Naimisharanya. Book: Adi Parva 1, PDF p.27.
Fixed: ~70 yrs, thin, deep tan, long white beard, white jata bun, saffron bark cloth, rudraksha."""
from puppet import draw as _draw, ellipse, fill_stroke

def _hair_back(ctx):
    ellipse(ctx, -4, -36, 68, 52); fill_stroke(ctx, '#ece8df')
    ellipse(ctx, -4, -118, 34, 30); fill_stroke(ctx, '#ece8df')   # jata bun

def _beard(ctx, talk):
    ctx.move_to(-52, 10); ctx.curve_to(-60, 120, -10, 190, 16, 200 + talk * 6)
    ctx.curve_to(46, 186, 72, 120, 60, 10)
    ctx.curve_to(44, 44, 30, 28 + talk * 12, 12, 50 + talk * 10)
    ctx.curve_to(-6, 30, -30, 40, -52, 10); ctx.close_path()
    fill_stroke(ctx, '#f1eee8', 3)

LOOK = dict(skin='#a86a3e', chest='#a86a3e', cloth='#d9782d', cloth2='#c4621f',
            hair='#ece8df', brow='#f1eee8', brow_w=8, brow_tilt=4, mala='#6b3b1f',
            tilak='#f4ecd8', eye_h=9, hair_back=_hair_back, beard=_beard)

def draw(ctx, x, y, s=1.0, t=0.0, **kw):
    _draw(ctx, LOOK, x, y, s, t, blink_offset=1.7, **kw)
