"""Nagaloka, the underworld of the nagas (PDF p.152-153). Fixed: deep teal cavern, glowing jewel palaces, many arches."""
import math, random
from locations._base import *
def static_layer():
    s, ctx = new(); vgrad(ctx, 0, H, '#0b2a2e', '#1e4a3a')
    rnd = random.Random(4)
    for k in range(7):
        px = 80 + k * 160; ph = rnd.uniform(500, 800)
        ctx.rectangle(px - 60, 1400 - ph, 120, ph); fill_stroke(ctx, '#2f6a5a')
        ctx.arc(px, 1400 - ph, 60, math.pi, 0); fill_stroke(ctx, '#3f8a6a')
        for j in range(3): ctx.rectangle(px - 20, 1400 - ph + 80 + j * 160, 40, 70); fill_stroke(ctx, '#f0d060', 2)
    for k in range(60):
        ellipse(ctx, rnd.uniform(0, W), rnd.uniform(0, 1400), 4, 4); ctx.set_source_rgba(0.6, 1, 0.8, 0.6); ctx.fill()
    vgrad(ctx, 1400, H, '#1a3a2a', '#0a1a12')
    return s
