"""Background rishis of Naimisharanya. Fixed variants v=0..3 (same face per variant)."""
from puppet import draw as _draw, ellipse, fill_stroke

def _mk(hair, beard_len, skin, cloth):
    def hb(ctx):
        ellipse(ctx, -4, -36, 66, 50); fill_stroke(ctx, hair)
        ellipse(ctx, -4, -112, 28, 24); fill_stroke(ctx, hair)
    def bd(ctx, talk):
        ctx.move_to(-50, 12); ctx.curve_to(-54, 60 + beard_len, 0, 90 + beard_len, 16, 96 + beard_len)
        ctx.curve_to(44, 90 + beard_len, 66, 60 + beard_len, 58, 12)
        ctx.curve_to(40, 46, 26, 32, 12, 50); ctx.curve_to(-6, 32, -30, 40, -50, 12)
        ctx.close_path(); fill_stroke(ctx, hair, 3)
    return dict(skin=skin, chest=skin, cloth=cloth, cloth2=cloth, hair=hair,
                mala='#6b3b1f', tilak='#f4ecd8', eye_h=10, hair_back=hb, beard=bd)

VARIANTS = [_mk('#8d8579', 40, '#b07443', '#e0a35a'), _mk('#d8d2c6', 70, '#9b6238', '#c98a4a'),
            _mk('#7a6e62', 50, '#c08250', '#e6c890'), _mk('#bdb4a6', 55, '#a96d40', '#d58d3c')]

def draw(ctx, x, y, s=1.0, t=0.0, v=0, **kw):
    _draw(ctx, VARIANTS[v % 4], x, y, s, t, blink_offset=v * 0.9, **kw)
