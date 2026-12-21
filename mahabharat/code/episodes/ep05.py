"""Episode 5: तक्षक और नागलोक. Paushya Parva, adhyaya 3, PDF pp.151-155.
Usage: python3 episodes/ep05.py <narration.wav> <out.mp4> [still times...]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import Episode, ease, camera, talk
from locations import naimisharanya, forest_road, palace_hall, nagaloka
from locations._base import pad, glow
from puppet import ellipse, fill_stroke, rgb
from characters import (uttanka, paushya, mendicant, takshaka, indra, agni_horse, gurupatni,
                        acharya_veda, janamejaya)

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ep = Episode(5, 'तक्षक और नागलोक', os.path.join(HERE, 'scripts/ep05.txt'), sys.argv[1], '/home/claude/work/ep05')
HALL, ROAD, LAKE = pad(palace_hall.static_layer()), pad(forest_road.static_layer()), pad(forest_road.static_layer(lake=True))
NAGA, ASH = pad(nagaloka.static_layer()), pad(naimisharanya.static_layer())
COURT = pad(palace_hall.static_layer(tint='#3a1e4a'))

def bg(ctx, pat, z=1.0, cx=540, cy=960):
    ctx.save(); camera(ctx, z, cx, cy); ctx.set_source(pat); ctx.paint(); ctx.restore()

def kundals(ctx, x, y, s, t, a=1.0):
    glow(ctx, x, y, 120 * s, (1, 0.85, 0.3, 0.5 * a))
    for dx in (-40, 40):
        ellipse(ctx, x + dx * s, y + math.sin(t * 3 + dx) * 5, 24 * s, 24 * s)
        ctx.set_source_rgba(0.96, 0.77, 0.26, a); ctx.set_line_width(9 * s); ctx.stroke()

def T(ci, t, s): return (t - ep.starts[ci]) / s

def s_meal(ctx, t, p, ep, ci):                        # 0-17: the impure food and the two curses
    bg(ctx, HALL, 1.0, 540, 1060)
    ellipse(ctx, 330, 1850, 140, 34); fill_stroke(ctx, '#3f7a2a', 3)          # leaf plate
    if ci in (2, 3):
        ctx.move_to(330, 1810); ctx.curve_to(360, 1790, 380, 1830, 410, 1806)
        ctx.set_source_rgb(0.1, 0.07, 0.05); ctx.set_line_width(4); ctx.stroke()
    angry_u, angry_p = ci in (4, 5), ci in (6, 7)
    uttanka.draw(ctx, 250, 1880, 1.12, t, pose='sit' if ci < 4 else 'stand', face=1,
                 talk=talk(ep, t, ci, {4, 5, 10, 11, 12, 16, 17}))
    paushya.draw(ctx, 790, 1900, 1.12, t, pose='namaste' if ci in (8, 9) else 'stand', face=-1,
                 talk=talk(ep, t, ci, {6, 7, 13, 14, 15}))
    if angry_u or angry_p: ctx.set_source_rgba(0.75, 0.08, 0.02, 0.15 + 0.1 * math.sin(t * 7)); ctx.paint()
    if ci in (13, 14):  # butter heart vs razor heart
        ellipse(ctx, 380, 850, 70, 50); fill_stroke(ctx, '#fff3b0', 4)
        if ci == 14:
            ctx.move_to(640, 900); ctx.line_to(820, 780); ctx.line_to(840, 800); ctx.line_to(660, 920); ctx.close_path()
            fill_stroke(ctx, '#c8ccd4', 4)

def s_follow(ctx, t, p, ep, ci):                      # 18-20: a naked mendicant keeps appearing
    bg(ctx, ROAD, 1.0, 540, 1060)
    uttanka.draw(ctx, 650, 1900, 1.09, t, pose='walk', walk=t, face=1)
    kundals(ctx, 700, 1300, 0.5, t)
    vis = 0.5 + 0.5 * math.sin(t * 2.5)
    ctx.push_group(); mendicant.draw(ctx, 200, 1880, 0.98, t, pose='walk', walk=t * 0.8, face=1)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(vis if ci >= 19 else 0)

def s_lake(ctx, t, p, ep, ci):                        # 21-24: bathing, the theft, the chase
    bg(ctx, LAKE, 1.0, 540, 1060)
    if ci in (21, 22):
        kundals(ctx, 860, 1720, 0.6, t)
        uttanka.draw(ctx, 520, 1800 + (60 if ci == 22 else 0), 1.05, t, pose='namaste', face=1)
        ellipse(ctx, 520, 1720, 170, 40); ctx.set_source_rgba(0.31, 0.6, 0.78, 0.9); ctx.fill()  # water line
        return
    k = ease(T(23, t, 2.5)) if ci == 23 else 1
    mx = 820 + 140 * k if ci == 23 else 960 - 180 * ease(T(24, t, 1.5))
    mendicant.draw(ctx, mx, 1880, 1.05, t, pose='walk', walk=t * 2.5, face=1)
    kundals(ctx, mx + 30, 1420, 0.5, t)
    ux = 300 + (500 * ease(T(24, t, 1.5)) if ci == 24 else 0)
    uttanka.draw(ctx, ux, 1900, 1.09, t, pose='walk' if ci == 24 else 'stand', walk=t * 2.5, face=1)

def s_takshaka(ctx, t, p, ep, ci):                    # 25-28: the mendicant becomes Takshaka and vanishes
    bg(ctx, ROAD, 1.0, 540, 1060)
    ellipse(ctx, 700, 1900, 220, 50); ctx.set_source_rgb(0.08, 0.05, 0.03); ctx.fill()   # the hole
    if ci == 25:
        a = ease(T(25, t, 1.5))
        ctx.push_group(); mendicant.draw(ctx, 700, 1890, 1.05, t, face=-1); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - a)
        glow(ctx, 700, 1500, 300 * a, (0.4, 1, 0.5, 0.5))
    if ci == 26:
        takshaka.draw(ctx, 640, 1880, 1.26, t, rise=ease(T(26, t, 1.0)), face=-1)
    if ci == 27:
        takshaka.draw(ctx, 640, 1880, 1.26, t, rise=1 - ease(T(27, t, 2.0)), face=-1)
    if ci == 28:
        ctx.save(); ctx.translate(520, 1700); ctx.rotate(0.6 + 0.2 * math.sin(t * 8)); ctx.rectangle(0, -8, 220, 16)
        ctx.set_source_rgb(0.42, 0.27, 0.13); ctx.fill(); ctx.restore()
    uttanka.draw(ctx, 330, 1900, 1.12, t, pose='stand', face=1)

def s_vajra(ctx, t, p, ep, ci):                       # 29-31: Indra's vajra splits the earth
    bg(ctx, ROAD, 1.0, 540, 1060)
    if ci >= 29:
        k = ease(T(29, t, 1.2))
        ctx.move_to(700, 0)
        for j, (x, y) in enumerate([(640, 300), (760, 600), (660, 900), (780, 1200), (690, 1500), (700, 1880)]):
            if y / 1880 <= k: ctx.line_to(x, y)
        ctx.set_source_rgba(1, 1, 0.75, 0.95); ctx.set_line_width(26); ctx.stroke()
        glow(ctx, 700, 1880 * k, 260, (1, 1, 0.7, 0.7))
    if ci >= 30:
        o = ease(T(30, t, 1.5)); ellipse(ctx, 700, 1900, 220 + 260 * o, 50 + 120 * o)
        ctx.set_source_rgb(0.05, 0.2, 0.18); ctx.fill(); glow(ctx, 700, 1900, 300 * o, (0.3, 1, 0.8, 0.5))
    uttanka.draw(ctx, 300, 1900, 1.12, t, pose='stand', face=1)

def s_nagaloka(ctx, t, p, ep, ci):                    # 32-39: praise, the horse, fire and smoke
    bg(ctx, NAGA, 1.0, 540, 1060)
    smoke = ease(T(37, t, 4)) if ci >= 37 else 0
    uttanka.draw(ctx, 230, 1900, 1.09, t, pose='namaste' if ci in (32, 33) else 'stand', face=1)
    if ci >= 34:
        agni_horse.draw(ctx, 760, 1900, 1.05, t, fire=smoke if ci >= 37 else 0, face=-1)
        if ci in (34, 35): indra.draw(ctx, 930, 1900, 0.98, t, face=-1, talk=talk(ep, t, ci, {35}))
    if smoke: ctx.set_source_rgba(0.35, 0.33, 0.3, 0.55 * smoke); ctx.paint()
    if ci == 39:
        takshaka.draw(ctx, 380, 1900, 1.05, t, rise=ease(T(39, t, 1)), face=1, talk=talk(ep, t, ci, {39}))
        kundals(ctx, 600, 1300, 0.8, t)

def s_return(ctx, t, p, ep, ci):                      # 40-47: home in time; the guru explains; anger burns
    if ci == 40:  # flying ride across the sky
        ctx.set_source_rgb(*rgb('#f6b26b')); ctx.paint(); glow(ctx, 540, 900, 700, (1, 1, 0.8, 0.5))
        x = -300 + 1700 * ease(T(40, t, 3))
        agni_horse.draw(ctx, x, 1300, 0.98, t, run=t * 2, face=1)
        uttanka.draw(ctx, x + 10, 1130, 0.5, t, pose='sit', face=1)
        return
    bg(ctx, ASH, 1.0, 540, 1060)
    if ci in (41, 42):
        gurupatni.draw(ctx, 280, 1880, 1.12, t, face=1)
        uttanka.draw(ctx, 780, 1900, 1.09, t, pose='namaste', face=-1)
        kundals(ctx, 520 - 120 * ease(T(41, t, 2)), 1250, 0.8, t)
        if ci == 42: glow(ctx, 280, 1300, 300, (1, 0.9, 0.5, 0.4))
        return
    acharya_veda.draw(ctx, 280, 1880, 1.12, t, face=1, talk=talk(ep, t, ci, {43, 44, 45, 46}))
    uttanka.draw(ctx, 780, 1900, 1.09, t, pose='stand', face=-1)
    if ci == 47: ctx.set_source_rgba(0.75, 0.1, 0.0, 0.2 + 0.1 * math.sin(t * 5)); ctx.paint()

def s_court(ctx, t, p, ep, ci):                       # 48-54: Uttanka urges Janamejaya to the snake sacrifice
    bg(ctx, COURT, 1.0, 540, 1060)
    janamejaya.draw(ctx, 540, 1300, 0.62, t, pose='sit', face=-1)
    ux = 120 + (220 * ease(T(48, t, 2)) if ci == 48 else 220)
    uttanka.draw(ctx, ux, 1900, 1.15, t, pose='walk' if ci == 48 else 'stand', walk=t, face=1,
                 talk=talk(ep, t, ci, {49, 50, 51, 52, 53, 54}))
    if ci >= 53:
        a = ease(T(53, t, 1.5)); glow(ctx, 760, 1500, 420 * a, (1, 0.45, 0.1, 0.55))
        naimisharanya.altar(ctx, 800, 1820, t, 0.9 * a + 0.01)

SCENES = [(0, s_meal), (18, s_follow), (21, s_lake), (25, s_takshaka), (29, s_vajra),
          (32, s_nagaloka), (40, s_return), (48, s_court)]

if __name__ == '__main__':
    stills = [float(x) for x in sys.argv[3:]] or None
    ep.render(SCENES, sys.argv[2], stills=stills)
