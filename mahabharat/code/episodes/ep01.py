"""Episode 1: नैमिषारण्य में कथा का आरंभ. Adi Parva 1, PDF pp.27-30.
Usage: python3 episodes/ep01.py <narration.wav> <out.mp4>"""
import sys, os, math, wave, subprocess, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as cairo
from puppet import rgb, ellipse
from characters import sauti, shaunaka, rishi, janamejaya
from locations import naimisharanya as loc

W, H, FPS = 1080, 1920, 30
WAV, OUT = sys.argv[1], sys.argv[2]
WORK = os.path.join(os.path.dirname(OUT) or '.', 'ep01_work'); os.makedirs(WORK, exist_ok=True)

CAPTIONS = ["एक समय की बात है...", "नैमिषारण्य के पवित्र वन में",
    "महर्षि शौनक बारह वर्षों का महायज्ञ कर रहे थे।", "यज्ञ के विश्राम में ऋषि बैठे थे,",
    "तभी पुराणों के ज्ञाता, कथावाचक", "उग्रश्रवा सौति वहाँ पधारे।", "ऋषियों ने उन्हें घेर लिया।",
    "सौति ने हाथ जोड़कर सबको प्रणाम किया।", "तब शौनक ने पूछा —", "\"सौति! आप कहाँ से आ रहे हैं?\"",
    "सौति मुस्कुराए और बोले —", "\"मैं राजा जनमेजय के सर्पयज्ञ से आ रहा हूँ,",
    "जहाँ मैंने वैशम्पायन जी के मुख से वह कथा सुनी,", "जो धर्म, युद्ध और भाग्य की सबसे बड़ी कथा है...\"",
    "महाभारत!", "कल देखिए — यह महाकथा लिखी कैसे गई?"]

# ---- audio analysis
with wave.open(WAV) as wf:
    sr, nch, sw = wf.getframerate(), wf.getnchannels(), wf.getsampwidth()
    raw = wf.readframes(wf.getnframes())
a = np.frombuffer(raw, dtype=np.int16 if sw == 2 else np.int32).astype(np.float32)
if nch > 1: a = a.reshape(-1, nch).mean(1)
a /= np.abs(a).max() + 1e-9
DUR = len(a) / sr
NF = int(DUR * FPS) + 1
hop = sr // FPS
rms = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop] ** 2)) if i*hop < len(a) else 0 for i in range(NF)])
rms = np.clip(rms / (np.percentile(rms, 95) + 1e-9), 0, 1)

# speech intervals from silences
out = subprocess.run(['ffmpeg', '-hide_banner', '-i', WAV, '-af', 'silencedetect=n=-35dB:d=0.35',
                      '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(l.split('silence_start: ')[1].split()[0]) for l in out.splitlines() if 'silence_start' in l]
se = [float(l.split('silence_end: ')[1].split()[0]) for l in out.splitlines() if 'silence_end' in l]
speech, cur = [], 0.0
for s0, e0 in zip(ss, se):
    if s0 > cur: speech.append((cur, s0))
    cur = e0
if cur < DUR: speech.append((cur, DUR))
tot = sum(b - a_ for a_, b in speech)

def speech_time_to_clock(x):
    for a_, b in speech:
        if x <= b - a_: return a_ + x
        x -= b - a_
    return DUR

# caption starts, aligned to this narration with a Whisper transcript
starts = [0.0, 1.93, 4.30, 8.30, 12.59, 14.00, 15.88, 18.22, 21.51, 23.09,
          26.03, 28.11, 31.40, 34.86, 39.56, 41.42]
ends = starts[1:] + [DUR]
# scene boundaries come from caption starts
B = dict(s2=starts[3], s3=starts[6], s4=starts[8], s5=starts[11], s6=starts[14])
SHAUNAKA_TALK = (starts[9], starts[10]); SAUTI_TALK = (starts[10], starts[14])

# ---- captions (ASS, rendered by libass with proper Devanagari shaping)
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Noto Sans Devanagari,68,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,70,70,250,1",
       "Style: Title,Noto Sans Devanagari,132,&H0036C8F5,&H0036C8F5,&H00102040,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,8,40,40,170,1",
       "Style: Sub,Noto Sans Devanagari,56,&H00F0F0F0,&H00F0F0F0,&H00102040,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,8,40,40,330,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for i, c in enumerate(CAPTIONS):
    if i == 14: continue  # shown as the big end title instead
    ass.append(f"Dialogue: 0,{ts(starts[i])},{ts(ends[i])},Cap,,0,0,0,,{{\\fad(120,80)}}{c}")
ass.append(f"Dialogue: 1,{ts(0.2)},{ts(B['s2'] - 0.2)},Title,,0,0,0,,{{\\fad(400,300)}}महाभारत")
ass.append(f"Dialogue: 1,{ts(0.6)},{ts(B['s2'] - 0.2)},Sub,,0,0,0,,{{\\fad(400,300)}}एपिसोड 1 · कथा का आरंभ")
ass.append(f"Dialogue: 1,{ts(B['s6'])},{ts(DUR)},Title,,0,0,0,,{{\\an5\\pos(540,820)\\fad(300,0)\\t(0,1200,\\fscx115\\fscy115)}}महाभारत")
ass.append(f"Dialogue: 1,{ts(starts[15])},{ts(DUR)},Sub,,0,0,0,,{{\\an5\\pos(540,1010)\\fad(300,0)}}एपिसोड 2 · कल")
open(os.path.join(WORK, 'ep01.ass'), 'w').write("\n".join(ass) + "\n")

# ---- background music: tanpura-like drone + conch swell at the end (generated, free)
msr = 44100; tt = np.arange(int(DUR * msr)) / msr; mus = np.zeros_like(tt)
for k, (f, t0) in enumerate([(110.0 * 1.5 / 2, 0), (110.0, 0.5), (110.0, 1.0), (55.0, 1.5)]):  # Pa Sa Sa Sa
    for start in np.arange(t0, DUR, 2.0):
        m = tt >= start; d = tt[m] - start
        env = np.exp(-d * 1.2) * (d < 2.4)
        tone = sum(np.sin(2 * np.pi * f * h * d) / h ** 1.3 for h in range(1, 7))
        mus[m] += 0.12 * env * tone
cs = B['s6']; m = tt >= cs; d = tt[m] - cs
mus[m] += 0.25 * np.minimum(d / 0.8, 1) * np.exp(-np.maximum(d - 2, 0)) * (np.sin(2*np.pi*233*d) + 0.4*np.sin(2*np.pi*466*d) + 0.2*np.sin(2*np.pi*699*d))
mus /= np.abs(mus).max() + 1e-9
with wave.open(os.path.join(WORK, 'music.wav'), 'w') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(msr)
    wf.writeframes((mus * 0.5 * 32767).astype(np.int16).tobytes())

# ---- picture
BG = loc.static_layer(); BG_SEPIA = loc.static_layer(sepia=True)
def _pad(surf):
    pat = cairo.SurfacePattern(surf); pat.set_extend(cairo.EXTEND_PAD); return pat
BGP, BG_SEPIAP = _pad(BG), _pad(BG_SEPIA)

def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

def camera(ctx, zoom, cx, cy):
    ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)

def talk_at(f, rng):
    t = f / FPS
    return float(rms[f]) if rng[0] <= t < rng[1] else 0.0

RISHI_POS = [(200, 1560, 1, 0), (880, 1560, -1, 1), (200, 1760, 1, 2), (880, 1760, -1, 3)]

def circle_scene(ctx, f, t, z, cx, cy, sauti_x=None, sauti_pose='stand', walk=0.0, sauti_face=1):
    ctx.save(); camera(ctx, z, cx, cy); ctx.set_source(BGP); ctx.paint()
    for (x, y, fc, v) in RISHI_POS[:2]: rishi.draw(ctx, x, y, 0.55, t, v=v, pose='sit', face=fc)
    loc.altar(ctx, 540, 1600, t, 0.8)
    for (x, y, fc, v) in RISHI_POS[2:]: rishi.draw(ctx, x, y, 0.62, t, v=v, pose='sit', face=fc)
    if sauti_x is not None: sauti.draw(ctx, sauti_x, 1840, 0.66, t, pose=sauti_pose, walk=walk, face=sauti_face)
    ctx.restore()

snake_rnd = random.Random(3); SNAKES = [(snake_rnd.uniform(220, 860), snake_rnd.uniform(0, 1), snake_rnd.uniform(0.6, 1.1)) for _ in range(9)]

def frame(f):
    t = f / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    if t < B['s2']:                                   # S1: wide establishing shot
        p = t / B['s2']; circle_scene(ctx, f, t, 1.12 + 0.12 * ease(p), 540, 1420)
    elif t < B['s3']:                                 # S2: Sauti walks in
        p = (t - B['s2']) / (B['s3'] - B['s2'])
        wp = ease(min(p / 0.75, 1)); sx = -150 + wp * 580
        circle_scene(ctx, f, t, 1.3, 500, 1520, sx, 'walk' if p < 0.75 else 'stand', walk=t * 1.1)
    elif t < B['s4']:                                 # S3: greeting, namaste
        p = (t - B['s3']) / (B['s4'] - B['s3'])
        circle_scene(ctx, f, t, 1.5 + 0.12 * ease(p), 470, 1580, 430, 'namaste' if 0.35 < p < 0.92 else 'stand')
    elif t < B['s5']:                                 # S4: Shaunaka asks, Sauti answers
        p = (t - B['s4']) / (B['s5'] - B['s4'])
        ctx.save(); camera(ctx, 1.9, 540, 1150); ctx.set_source(BGP); ctx.paint(); ctx.restore()
        ctx.set_source_rgba(1, 0.85, 0.6, 0.18); ctx.paint()
        ctx.save(); camera(ctx, 1.0 + 0.05 * ease(p), 540, 1300)
        shaunaka.draw(ctx, 300, 1820, 1.25, t, pose='sit', talk=talk_at(f, SHAUNAKA_TALK), face=1)
        sauti.draw(ctx, 790, 1900, 1.15, t, pose='stand', talk=talk_at(f, SAUTI_TALK), face=-1)
        ctx.restore()
    elif t < B['s6']:                                 # S5: flashback, Janamejaya's snake sacrifice
        p = (t - B['s5']) / (B['s6'] - B['s5'])
        ctx.save(); camera(ctx, 1.05 + 0.1 * p, 540, 1150); ctx.set_source(BG_SEPIAP); ctx.paint()
        loc.altar(ctx, 600, 1640, t, 1.5)
        for (sx, ph, sp) in SNAKES:
            y = ((t * sp * 0.35 + ph) % 1) * 1400 + 150
            if y > 1500: continue
            ctx.move_to(sx, y)
            for k in range(12): ctx.line_to(sx + 22 * math.sin(k * 0.9 + t * 6 + ph * 9), y - k * 16)
            ctx.set_source_rgb(*rgb('#1e2a12')); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
        janamejaya.draw(ctx, 210, 1860, 0.95, t, pose='sit', face=1)
        ctx.restore()
        ctx.set_source_rgba(0.45, 0.25, 0.08, 0.25); ctx.paint()   # warm memory tint
    else:                                             # S6: title card
        p = (t - B['s6']) / max(DUR - B['s6'], 0.1)
        g = cairo.RadialGradient(540, 860, 20, 540, 860, 1100)
        g.add_color_stop_rgb(0, *rgb('#7a2a10')); g.add_color_stop_rgb(1, *rgb('#14070a'))
        ctx.set_source(g); ctx.paint()
        ctx.save(); ctx.translate(540, 860); ctx.rotate(t * 0.15)
        for r in (260, 330, 400):
            for k in range(24):
                a0 = k * 2 * math.pi / 24
                ellipse(ctx, math.cos(a0) * r, math.sin(a0) * r, 10, 10)
                ctx.set_source_rgba(0.96, 0.78, 0.25, 0.5 * ease(p * 2)); ctx.fill()
        ctx.restore()
        rr = random.Random(11)
        for k in range(60):
            px = rr.uniform(0, W); py = (rr.uniform(0, H) - t * rr.uniform(40, 120)) % H
            ellipse(ctx, px, py, 3, 3); ctx.set_source_rgba(1, 0.85, 0.4, 0.6); ctx.fill()
    # fade through black at cuts
    for b in B.values():
        dd = abs(t - b)
        if dd < 0.25: ctx.set_source_rgba(0, 0, 0, 1 - dd / 0.25); ctx.paint()
    if t > DUR - 0.4: ctx.set_source_rgba(0, 0, 0, (t - (DUR - 0.4)) / 0.4); ctx.paint()
    return surf

if __name__ == '__main__':
    only = os.environ.get('STILL')
    if only:  # render a few stills for checking
        for s in only.split(','):
            frame(int(float(s) * FPS)).write_to_png(os.path.join(WORK, f'still_{s}.png'))
        print('scenes', {k: round(v, 2) for k, v in B.items()}); sys.exit()
    ass_path = os.path.join(WORK, 'ep01.ass')
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-i', WAV, '-i', os.path.join(WORK, 'music.wav'),
           '-filter_complex', f"[0:v]ass={ass_path}[v];[1:a]volume=1.0[a1];[2:a]volume=0.22[a2];[a1][a2]amix=inputs=2:duration=first:normalize=0[a]",
           '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(NF):
        s = frame(f); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait(); print('done', OUT, p.returncode)
