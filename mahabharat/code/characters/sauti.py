"""Ugrashrava Sauti, storyteller. Book: Adi Parva 1, PDF p.27 (no looks given).
Fixed: ~35 yrs, lean, wheatish-brown skin, short black beard, top knot, white dhoti, tulsi mala."""
import math
from puppet import draw as _draw, ellipse, fill_stroke

def _hair_back(ctx):
    ellipse(ctx, -6, -40, 66, 50); fill_stroke(ctx, '#1c130d')
    ellipse(ctx, -10, -112, 24, 22); fill_stroke(ctx, '#1c130d')   # top knot

def _beard(ctx, talk):
    ctx.move_to(-46, 18); ctx.curve_to(-40, 70, 0, 92, 14, 92 + talk * 8)
    ctx.curve_to(40, 90, 58, 60, 58, 20)
    ctx.curve_to(40, 46, 30, 30 + talk * 12, 12, 52 + talk * 10)
    ctx.curve_to(-6, 36, -26, 44, -46, 18); ctx.close_path()
    fill_stroke(ctx, '#1c130d', 3)

LOOK = dict(skin='#c68a5a', chest='#c68a5a', cloth='#f3eee2', cloth2='#e9dcc0',
            hair='#1c130d', mala='#9c7a3c', tilak='#d9a441', eye_h=12,
            hair_back=_hair_back, beard=_beard)

def draw(ctx, x, y, s=1.0, t=0.0, **kw):
    _draw(ctx, LOOK, x, y, s, t, blink_offset=0.4, **kw)
