"""Janamejaya's long sacrifice at Kurukshetra (PDF p.135). Fixed: open plain, pillared mandapa, saffron banners."""
import random
from locations._base import *
def static_layer():
    s, ctx = new(); vgrad(ctx, 0, 1200, '#f2a65a', '#fbe0a8')
    vgrad(ctx, 1150, H, '#b88a4c', '#7a5530')
    rnd = random.Random(5); trees(ctx, rnd, 8, 1150, 1200, skip=(200, 880), sc=(0.6, 0.9))
    ctx.move_to(120, 600); ctx.line_to(540, 420); ctx.line_to(960, 600); ctx.close_path(); fill_stroke(ctx, '#c0502a')  # mandapa roof
    ctx.rectangle(100, 600, 880, 40); fill_stroke(ctx, '#e0b23a')
    for px in (150, 400, 680, 930):
        ctx.rectangle(px - 18, 640, 36, 640); fill_stroke(ctx, '#d9b878')
    for px in (60, 1020):  # banners
        ctx.rectangle(px - 4, 500, 8, 760); fill_stroke(ctx, '#6b4a2a', 2)
        ctx.move_to(px, 510); ctx.line_to(px + (90 if px < 500 else -90), 550); ctx.line_to(px, 590); ctx.close_path(); fill_stroke(ctx, '#ff8a1e', 3)
    return s
