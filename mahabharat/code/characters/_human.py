"""Builds a fixed LOOK for a human puppet from a few named traits.
Each character file calls make() once, so its face never changes."""
import math
from puppet import draw as _draw, ellipse, fill_stroke, rgb, INK

def _hair(style, col):
    def back(ctx):
        if style in ('bun', 'jata'):
            ellipse(ctx, -4, -36, 68, 52); fill_stroke(ctx, col)
            ellipse(ctx, -4, -116, 32, 28); fill_stroke(ctx, col)
        if style == 'jata':  # long matted locks down the back
            for k in range(5):
                ctx.move_to(-58 + k * 6, -20); ctx.curve_to(-90 + k * 8, 60, -70 + k * 6, 140, -86 + k * 10, 210)
                ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke_preserve()
                ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(15); ctx.stroke()
        if style == 'topknot':
            ellipse(ctx, -6, -40, 66, 50); fill_stroke(ctx, col)
            ellipse(ctx, -10, -112, 24, 22); fill_stroke(ctx, col)
        if style == 'shikha':  # shaved head with tuft
            ctx.move_to(-20, -72); ctx.curve_to(-30, -110, -60, -100, -66, -80)
            ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(10); ctx.stroke()
        if style in ('crown', 'short'):
            ellipse(ctx, -6, -30, 66, 54); fill_stroke(ctx, col)
        if style in ('f_bun', 'f_crown'):
            ellipse(ctx, -8, -26, 70, 60); fill_stroke(ctx, col)
            ellipse(ctx, -58, -10, 30, 30); fill_stroke(ctx, col)
            ctx.move_to(-60, 10); ctx.curve_to(-80, 90, -60, 160, -74, 220)
            ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke_preserve()
            ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(17); ctx.stroke()
    return back

def _crown(col, gem, small=False):
    k = 0.7 if small else 1.0
    def front(ctx):
        ctx.move_to(-58, -52); ctx.line_to(-50, -52 - 68 * k); ctx.line_to(-24, -52 - 40 * k)
        ctx.line_to(0, -52 - 86 * k); ctx.line_to(24, -52 - 40 * k); ctx.line_to(50, -52 - 68 * k)
        ctx.line_to(58, -52); ctx.close_path(); fill_stroke(ctx, col, 4)
        ellipse(ctx, 0, -52 - 26 * k, 9, 9); fill_stroke(ctx, gem, 3)
    return front

def _beard(kind, col):
    L = {'short': 0, 'medium': 40, 'long': 110, 'xlong': 170}.get(kind)
    def bd(ctx, talk):
        if kind == 'moustache' or kind == 'm_short':
            ctx.move_to(-10, 30); ctx.curve_to(0, 22, 24, 22, 34, 30)
            ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(7); ctx.stroke()
            if kind == 'moustache': return
            L2 = 0
        else:
            L2 = L
        ctx.move_to(-48, 14); ctx.curve_to(-52, 70 + L2, -6, 92 + L2, 14, 96 + L2 + talk * 6)
        ctx.curve_to(44, 90 + L2, 62, 62 + L2 * 0.6, 58, 16)
        ctx.curve_to(42, 46, 28, 30 + talk * 12, 12, 52 + talk * 10)
        ctx.curve_to(-6, 34, -28, 42, -48, 14); ctx.close_path(); fill_stroke(ctx, col, 3)
    return bd if kind and kind != 'none' else None

def make(skin, cloth, cloth2, hair_col, hair='bun', beard='none', beard_col=None,
         crown=None, female=False, **extra):
    look = dict(skin=skin, chest=skin, cloth=cloth, cloth2=cloth2, hair=hair_col,
                hair_back=_hair(hair, hair_col), female=female)
    bd = _beard(beard, beard_col or hair_col)
    if bd: look['beard'] = bd
    if crown: look['hair_front'] = _crown(*crown)
    if female: look.update(thread=False, eye_h=13)
    look.update(extra)
    return look

def drawer(look, blink):
    def draw(ctx, x, y, s=1.0, t=0.0, kundal=False, **kw):
        _draw(ctx, look, x, y, s, t, blink_offset=blink, **kw)
        if kundal:  # divine earrings (Paushya's queen), drawn on top at ear
            face = kw.get('face', 1); pose = kw.get('pose', 'stand')
            hip_y = -120 if pose == 'sit' else -230
            ex, ey = x + (-62 * s * face), y + (hip_y - 170 - 70 + 40) * s
            ellipse(ctx, ex, ey, 14 * s, 14 * s)
            ctx.set_source_rgb(*rgb('#f5c542')); ctx.set_line_width(6 * s); ctx.stroke()
    return draw
