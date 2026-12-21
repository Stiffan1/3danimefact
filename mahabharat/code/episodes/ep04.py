"""Episode 4: उत्तंक की गुरुदक्षिणा. Paushya Parva, adhyaya 3, PDF pp.148-151.
Usage: python3 episodes/ep04.py <narration.wav> <out.mp4> [still times...]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import Episode, ease, camera, talk
from locations import naimisharanya, forest_road, palace_hall
from locations._base import pad, glow
from puppet import ellipse, rgb
from characters import uttanka, acharya_veda, gurupatni, indra, airavata_bull, paushya, paushya_rani

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ep = Episode(4, 'उत्तंक की गुरुदक्षिणा', os.path.join(HERE, 'scripts/ep04.txt'), sys.argv[1], '/home/claude/work/ep04')
ASH, ROAD = pad(naimisharanya.static_layer()), pad(forest_road.static_layer())
HALL, INNER = pad(palace_hall.static_layer()), pad(palace_hall.static_layer(tint='#5a2a4a', throne=False))

def bg(ctx, pat, z=1.0, cx=540, cy=960):
    ctx.save(); camera(ctx, z, cx, cy); ctx.set_source(pat); ctx.paint(); ctx.restore()

def kundals(ctx, x, y, s, t, a=1.0):
    glow(ctx, x, y, 140 * s, (1, 0.85, 0.3, 0.5 * a))
    for dx in (-40, 40):
        ellipse(ctx, x + dx * s, y + math.sin(t * 3 + dx) * 6, 26 * s, 26 * s)
        ctx.set_source_rgba(0.96, 0.77, 0.26, a); ctx.set_line_width(10 * s); ctx.stroke()

def s_ashram(ctx, t, p, ep, ci):                      # 0-11: service and the question of gurudakshina
    bg(ctx, ASH, 1.4, 540, 1560)
    if ci == 4:  # service montage: carrying water across the ashram
        uttanka.draw(ctx, 200 + 680 * ((t - ep.starts[4]) / 3.6 % 1), 1900, 0.8, t, pose='walk', walk=t)
        return
    away = ci in (2, 3)
    acharya_veda.draw(ctx, 300 - (600 * ease((t - ep.starts[3]) / 1.2) if ci == 3 else 0), 1880, 0.8, t,
                      pose='walk' if ci == 3 else 'stand', walk=t, face=1 if ci != 3 else -1,
                      talk=talk(ep, t, ci, {1, 2, 3, 5, 6, 7, 11}))
    uttanka.draw(ctx, 780, 1900, 0.78, t, pose='namaste' if ci in (1, 2, 3, 8, 9, 10) else 'stand', face=-1,
                 talk=talk(ep, t, ci, {8, 9, 10}))

def s_gurupatni(ctx, t, p, ep, ci):                   # 12-17: "bring the queen's kundals"
    bg(ctx, ASH, 1.5, 560, 1580)
    gurupatni.draw(ctx, 300, 1880, 0.8, t, face=1, talk=talk(ep, t, ci, {12, 13, 14, 15, 16, 17}))
    uttanka.draw(ctx, 790, 1900, 0.78, t, pose='namaste', face=-1)
    if ci in (13, 14, 16): kundals(ctx, 540, 900, 1.4, t, ease((t - ep.starts[13]) / 0.8))
    if ci == 17: ctx.set_source_rgba(0.6, 0.05, 0.02, 0.15 + 0.1 * math.sin(t * 6)); ctx.paint()

def s_road(ctx, t, p, ep, ci):                        # 18-23: the bull and the giant rider
    bg(ctx, ROAD, 1.25, 540, 1400)
    if ci == 18:
        uttanka.draw(ctx, 300 + 300 * p * 3, 1900, 0.75, t, pose='walk', walk=t); return
    airavata_bull.draw(ctx, 700, 1880, 0.9, t, face=-1)
    indra.draw(ctx, 700, 1560, 0.75, t, pose='sit', face=-1, talk=talk(ep, t, ci, {20, 21}))
    pose = 'walk' if ci == 23 else ('namaste' if ci == 22 else 'stand')
    x = 230 - (500 * ease((t - ep.starts[23]) / 3) if ci == 23 else 0)
    uttanka.draw(ctx, x, 1900, 0.72, t, pose=pose, walk=t, face=1 if ci != 23 else -1)

def s_palace(ctx, t, p, ep, ci):                      # 24-30: the queen cannot be seen
    if ci == 26:  # empty inner chambers
        bg(ctx, INNER, 1.2, 540, 1300)
        uttanka.draw(ctx, 540, 1900, 0.78, t, face=1 if math.sin(t * 2.2) > 0 else -1)
        return
    bg(ctx, HALL, 1.25, 540, 1400)
    paushya.draw(ctx, 540, 1700, 0.62, t, pose='sit', face=-1, talk=talk(ep, t, ci, {25, 29, 30}))
    uttanka.draw(ctx, 220, 1900, 0.78, t, pose='stand', face=1, talk=talk(ep, t, ci, {24, 27, 28}))
    if ci in (27, 28): ctx.set_source_rgba(0.7, 0.1, 0.0, 0.12); ctx.paint()

def s_achaman(ctx, t, p, ep, ci):                     # 31-33: proper achaman facing east
    bg(ctx, HALL, 1.4, 360, 1500)
    glow(ctx, 400, 1600, 300, (0.6, 0.85, 1, 0.35))
    uttanka.draw(ctx, 400, 1880, 0.95, t, pose='sit' if ci >= 32 else 'stand', face=1)
    if ci == 31:
        ctx.select_font_face('Noto Sans', 0, 1); ctx.set_font_size(170); ctx.move_to(600, 1000)
        ctx.set_source_rgba(1, 0.95, 0.6, 0.85); ctx.show_text('!')

def s_queen(ctx, t, p, ep, ci):                       # 34-39: the queen gives the kundals and warns of Takshaka
    bg(ctx, INNER, 1.25, 540, 1400)
    a = ease((t - ep.starts[34]) / 1.2)
    glow(ctx, 780, 1500, 420 * a, (1, 0.8, 0.6, 0.4))
    given = ci >= 35 and t > ep.starts[35] + 2.0
    ctx.push_group()
    paushya_rani.draw(ctx, 780, 1900, 0.85, t, face=-1, kundal=not given, talk=talk(ep, t, ci, {36, 37, 38}))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    uttanka.draw(ctx, 260, 1900, 0.8, t, pose='namaste' if ci < 39 else 'stand', face=1, talk=talk(ep, t, ci, {39, 40}))
    if ci >= 35:
        k = ease((t - ep.starts[35] - 1.0) / 2.0)
        kundals(ctx, 760 - 400 * k, 1150 + 100 * k, 0.9, t)
    if ci in (37, 38):
        ctx.set_source_rgba(0.1, 0.3, 0.1, 0.15 + 0.1 * math.sin(t * 5)); ctx.paint()

SCENES = [(0, s_ashram), (12, s_gurupatni), (18, s_road), (24, s_palace), (31, s_achaman), (34, s_queen)]

if __name__ == '__main__':
    stills = [float(x) for x in sys.argv[3:]] or None
    ep.render(SCENES, sys.argv[2], stills=stills)
