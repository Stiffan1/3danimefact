"""Royal hall, used for King Paushya's palace and Hastinapur court. Fixed: red stone, carved pillars, throne."""
from locations._base import *
def static_layer(tint='#7a2a1e', throne=True):
    s, ctx = new(); vgrad(ctx, 0, 1300, tint, '#d98a4a')
    vgrad(ctx, 1300, H, '#8a5a3a', '#4a2e1c')
    for px in (90, 330, 750, 990):
        ctx.rectangle(px - 40, 200, 80, 1100); fill_stroke(ctx, '#e8c890')
        for k in range(6):
            ctx.rectangle(px - 46, 220 + k * 180, 92, 14); fill_stroke(ctx, '#e0b23a', 2)
    ctx.move_to(0, 200); ctx.curve_to(300, 60, 780, 60, W, 200); ctx.line_to(W, 0); ctx.line_to(0, 0); ctx.close_path(); fill_stroke(ctx, '#5a1e16')
    if throne:
        ctx.rectangle(420, 980, 240, 340); fill_stroke(ctx, '#e0b23a'); ctx.rectangle(450, 1010, 180, 200); fill_stroke(ctx, '#b01e2e')
    for k in range(9):  # floor tiles
        ctx.move_to(k * 135 - 300, H); ctx.line_to(540 + (k - 4) * 60, 1300); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3); ctx.stroke()
    return s
