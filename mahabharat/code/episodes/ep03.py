"""Episode 3: सरमा का शाप. Paushya Parva, adhyaya 3, PDF pp.135-137.
Usage: python3 episodes/ep03.py <narration.wav> <out.mp4> [still times...]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import Episode, ease, camera, talk
from locations import kurukshetra_yajnashala as kys, palace_hall, forest_road, naimisharanya
from locations._base import pad, glow
from characters import janamejaya, shrutasena, ugrasena, bhimasena, sarama, shrutashrava, somashrava

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ep = Episode(3, 'सरमा का शाप', os.path.join(HERE, 'scripts/ep03.txt'), sys.argv[1], '/home/claude/work/ep03')
YAJ, PAL, FOR = pad(kys.static_layer()), pad(palace_hall.static_layer(tint='#4a1e3a')), pad(forest_road.static_layer())
ASH = pad(naimisharanya.static_layer())

def bg(ctx, pat, z=1.0, cx=540, cy=960):
    ctx.save(); camera(ctx, z, cx, cy); ctx.set_source(pat); ctx.paint(); ctx.restore()

def brothers(ctx, t, ci, stand=False, ashamed=0.0):
    pose = 'stand' if stand else 'sit'
    shrutasena.draw(ctx, 170, 1640, 0.5, t, pose=pose, face=1)
    ugrasena.draw(ctx, 910, 1640, 0.5, t, pose=pose, face=-1)
    bhimasena.draw(ctx, 300, 1820, 0.56, t, pose=pose, face=1)

def s_yajna(ctx, t, p, ep, ci):                       # 0-5: the long sacrifice
    bg(ctx, YAJ, 1.05 + 0.08 * ease(p), 540, 1150)
    naimisharanya.altar(ctx, 540, 1600, t, 0.8)
    brothers(ctx, t, ci)
    janamejaya.draw(ctx, 790, 1840, 0.6, t, pose='sit', face=-1, talk=0)

def s_pup_arrives(ctx, t, p, ep, ci):                 # 6-7
    bg(ctx, YAJ, 1.15, 540, 1250)
    naimisharanya.altar(ctx, 540, 1600, t, 0.8)
    brothers(ctx, t, ci); janamejaya.draw(ctx, 790, 1840, 0.6, t, pose='sit', face=-1)
    x = 1250 - 560 * ease(min(p / 0.8, 1))
    sarama.draw(ctx, x, 1880, 0.45, t, pup=True, run=t * 2.2, face=-1)

def s_beaten(ctx, t, p, ep, ci):                      # 8-9: brothers chase the pup away
    bg(ctx, YAJ, 1.3, 600, 1350)
    naimisharanya.altar(ctx, 540, 1600, t, 0.8)
    shrutasena.draw(ctx, 300, 1800, 0.62, t, pose='walk' if p > 0.3 else 'stand', walk=t, face=1)
    bhimasena.draw(ctx, 460, 1860, 0.66, t, pose='stand', face=1)
    stick = math.sin(t * 9) * 0.5 if p > 0.3 else 0
    ctx.save(); ctx.translate(520, 1500); ctx.rotate(-0.6 + stick); ctx.rectangle(0, -8, 170, 16)
    ctx.set_source_rgb(0.42, 0.27, 0.13); ctx.fill(); ctx.restore()
    x = 700 + 600 * ease(max(p - 0.35, 0) / 0.65)
    sarama.draw(ctx, x, 1900, 0.45, t, pup=True, run=t * 3 if p > 0.35 else 0, face=1, cry=p > 0.35)

def s_mother(ctx, t, p, ep, ci):                      # 10-16: the pup cries to Sarama
    bg(ctx, FOR, 1.2, 540, 1300)
    glow(ctx, 380, 1500, 380, (1, 0.9, 0.6, 0.35))
    sarama.draw(ctx, 360, 1860, 0.9, t, face=1, talk=talk(ep, t, ci, {11, 12, 14}))
    pt = talk(ep, t, ci, {13, 15, 16})
    run = t * 2.5 if ci == 10 else 0
    x = 1100 - 300 * ease(min(p * 6, 1))
    sarama.draw(ctx, x, 1900, 0.55, t, pup=True, face=-1, talk=pt, run=run, cry=True)

def s_rush(ctx, t, p, ep, ci):                        # 17-18: Sarama storms to the yajnashala
    bg(ctx, FOR, 1.15, 540 + 200 * p, 1300)
    sarama.draw(ctx, -200 + 1500 * ease(p), 1880, 0.8, t, run=t * 3, face=1, angry=1)

def s_confront(ctx, t, p, ep, ci):                    # 19-26: questions, silence, the curse
    bg(ctx, YAJ, 1.25, 540, 1300)
    naimisharanya.altar(ctx, 540, 1580, t, 0.7)
    janamejaya.draw(ctx, 820, 1880, 0.7, t, pose='stand', face=-1)
    shrutasena.draw(ctx, 980, 1800, 0.55, t, pose='stand', face=-1)
    curse = ci >= 23
    if curse:
        pulse = 0.5 + 0.5 * math.sin(t * 6)
        ctx.set_source_rgba(0.7, 0.05, 0.02, 0.18 + 0.15 * pulse); ctx.paint()
    sarama.draw(ctx, 260, 1900, 0.95, t, face=1, angry=1 if curse or ci in (19, 20) else 0.4,
                talk=talk(ep, t, ci, {19, 20, 24, 25, 26}))
    sarama.draw(ctx, 80, 1910, 0.4, t, pup=True, face=1)

def s_worry(ctx, t, p, ep, ci):                       # 27-30: Janamejaya returns, anxious
    bg(ctx, PAL, 1.1, 540, 1150)
    walk = 0.5 + 0.5 * math.sin(p * math.pi * 2)
    janamejaya.draw(ctx, 300 + 480 * walk, 1860, 0.85, t, pose='walk', walk=t * 0.9,
                    face=1 if math.cos(p * math.pi * 2) > 0 else -1)

def s_ashram(ctx, t, p, ep, ci):                      # 31-39: Shrutashrava, Somashrava
    bg(ctx, ASH, 1.35, 540, 1500)
    ja = 'namaste' if ci in (33, 34, 38) else 'stand'
    janamejaya.draw(ctx, 820, 1900, 0.8, t, pose=ja, face=-1, talk=talk(ep, t, ci, {33, 34}))
    shrutashrava.draw(ctx, 240, 1860, 0.75, t, pose='sit', face=1, talk=talk(ep, t, ci, {35, 36, 37}))
    sx = 480 if ci < 38 else 480 + 160 * ease((t - ep.starts[38]) / 3)
    somashrava.draw(ctx, sx, 1900, 0.72, t, pose='namaste' if ci >= 38 else 'stand', face=1 if ci < 38 else -1)

SCENES = [(0, s_yajna), (6, s_pup_arrives), (8, s_beaten), (10, s_mother), (17, s_rush),
          (19, s_confront), (27, s_worry), (31, s_ashram)]

if __name__ == '__main__':
    stills = [float(x) for x in sys.argv[3:]] or None
    ep.render(SCENES, sys.argv[2], stills=stills)
