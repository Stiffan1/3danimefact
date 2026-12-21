"""Episode 2: महाभारत का लेखन. Adi Parva 1, PDF pp.36-39 (Brahma's visit, Ganesha's condition, 8,800 gudha shlokas).
Usage: python3 episodes/ep02.py <narration.wav> <out.mp4> [still times...]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as cairo
from engine import Episode, ease, camera, talk
from locations import himalaya_cave as cave
from locations._base import pad, glow
from puppet import fill_stroke, rgb
from characters import vyasa, brahma, ganesha

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ep = Episode(2, 'महाभारत का लेखन', os.path.join(HERE, 'scripts/ep02.txt'), sys.argv[1], '/home/claude/work/ep02')
CAVE = pad(cave.static_layer())

def bg(ctx, t, z=1.0, cx=540, cy=960):
    ctx.save(); camera(ctx, z, cx, cy); ctx.set_source(CAVE); ctx.paint(); cave.lamps(ctx, t); ctx.restore()

def om(ctx, x, y, size, alpha):
    glow(ctx, x, y, size * 1.6, (1, 0.8, 0.3, 0.5 * alpha))
    ctx.select_font_face('Noto Sans Devanagari', 0, 1); ctx.set_font_size(size)
    ext = ctx.text_extents('ॐ'); ctx.move_to(x - ext.width / 2 - ext.x_bearing, y + ext.height / 2)
    ctx.set_source_rgba(1, 0.85, 0.3, alpha); ctx.show_text('ॐ')

def leaves(ctx, n, x=740, y=1880):
    for k in range(min(n, 26)):
        ctx.rectangle(x + (k % 2) * 6, y - k * 20, 260, 18); fill_stroke(ctx, '#d9b878', 2)

def s_cave(ctx, t, p, ep, ci):                        # 0-4: Vyasa has composed it all, but who will write?
    bg(ctx, t, 1.0 + 0.25 * ease(p), 540, 1300)
    vyasa.draw(ctx, 420, 1800, 0.8, t, pose='sit', face=1)
    if ci == 4:  # the worry: a question mark of light
        ctx.select_font_face('Noto Sans', 0, 1); ctx.set_font_size(180); ctx.move_to(600, 1050)
        ctx.set_source_rgba(1, 0.9, 0.6, 0.8 * ease((t - ep.starts[4]) / 0.8)); ctx.show_text('?')

def s_brahma(ctx, t, p, ep, ci):                      # 5-12: Brahma appears and advises
    bg(ctx, t, 1.25, 540, 1400)
    a = ease((t - ep.starts[5]) / 1.5)
    glow(ctx, 790, 1350, 520 * a, (1, 0.85, 0.4, 0.55))
    ctx.push_group(); brahma.draw(ctx, 790, 1900, 0.82, t, pose='stand', face=-1, talk=talk(ep, t, ci, {9, 10, 11, 12}))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    vyasa.draw(ctx, 300, 1880, 0.8, t, pose='namaste' if ci in (6, 7, 8) else 'stand', face=1,
               talk=talk(ep, t, ci, {6, 7, 8}))

def s_ganesha(ctx, t, p, ep, ci):                     # 13-21: remembrance, Ganesha appears, the two conditions
    bg(ctx, t, 1.2, 540, 1400)
    vyasa.draw(ctx, 280, 1880, 0.8, t, pose='sit' if ci <= 14 else 'stand', face=1, talk=talk(ep, t, ci, {15, 16, 19, 20}))
    if ci >= 14:
        a = ease((t - ep.starts[14]) / 2.0)
        glow(ctx, 760, 1450, 600 * a, (1, 0.75, 0.3, 0.6))
        ctx.push_group(); ganesha.draw(ctx, 760, 1880, 0.95 * (0.7 + 0.3 * a), t, face=-1, talk=talk(ep, t, ci, {17, 18, 21}))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if ci == 21: om(ctx, 540, 760, 260, ease((t - ep.starts[21]) / 0.8))

def s_writing(ctx, t, p, ep, ci):                     # 22-28: dictation, gudha shlokas, Ganesha pauses to think
    bg(ctx, t, 1.15 + 0.1 * p, 540, 1420)
    n = int(4 + p * 22); leaves(ctx, n)
    thinking = ci == 27
    vyasa.draw(ctx, 230, 1880, 0.78, t, pose='stand', face=1, talk=float(ep.rms[min(int(t * 30), len(ep.rms) - 1)]))
    ganesha.draw(ctx, 640, 1880, 0.85, t, face=-1, write=0 if thinking else 1)
    if thinking:
        for k in range(3): glow(ctx, 760 + k * 50, 980 - k * 60, 30 + k * 10, (1, 1, 1, 0.6))
    if ci in (23, 24, 25, 26):  # glowing verse marks drifting up
        rnd = random.Random(int(t * 3))
        for k in range(6):
            ctx.select_font_face('Noto Sans Devanagari', 0, 0); ctx.set_font_size(60)
            ctx.move_to(200 + k * 130, 1100 - ((t * 80 + k * 90) % 500)); ctx.set_source_rgba(1, 0.9, 0.5, 0.7)
            ctx.show_text('॥')
    if ci == 25:
        ctx.select_font_face('Noto Sans', 0, 1); ctx.set_font_size(150)
        ctx.move_to(330, 700); ctx.set_source_rgba(1, 0.85, 0.3, ease((t - ep.starts[25]) / 0.6)); ctx.show_text('8800')

def s_final(ctx, t, p, ep, ci):                       # 29: and so the Mahabharata was written
    bg(ctx, t, 1.3 - 0.2 * ease(p), 540, 1400)
    glow(ctx, 540, 1300, 700, (1, 0.8, 0.35, 0.45 * ease(p * 2)))
    leaves(ctx, 26)
    vyasa.draw(ctx, 230, 1880, 0.78, t, pose='namaste', face=1)
    ganesha.draw(ctx, 640, 1880, 0.85, t, face=-1, write=1)

SCENES = [(0, s_cave), (5, s_brahma), (13, s_ganesha), (22, s_writing), (29, s_final)]

if __name__ == '__main__':
    stills = [float(x) for x in sys.argv[3:]] or None
    ep.render(SCENES, sys.argv[2], stills=stills)
