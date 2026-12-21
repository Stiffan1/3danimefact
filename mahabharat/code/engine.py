"""Shared episode engine: script -> caption chunks, Whisper alignment to the narration,
lip-sync loudness, tanpura music, ASS captions (libass shapes Devanagari), render via ffmpeg.
An episode file only defines its scenes."""
import os, re, json, math, wave, random, subprocess
import numpy as np
import cairocffi as cairo
from puppet import rgb, ellipse

W, H, FPS = 1080, 1920, 30
END_CARD = 3.0
CAP_BAND = 250   # bottom strip reserved for captions

def chunks_of(script, maxlen=46):
    parts = [p.strip() for p in re.split(r'(?<=[।!?])\s+', script.strip()) if p.strip()]
    out = []
    for p in parts:
        while len(p) > maxlen:
            cands = [m.end() for m in re.finditer(r'[,—]\s*', p) if 12 < m.end() < len(p) - 8]
            if not cands: break
            cut = min(cands, key=lambda c: abs(c - len(p) / 2))
            out.append(p[:cut].strip()); p = p[cut:].strip()
        out.append(p)
    return out

def _letters(s): return len(re.sub(r'[\s\W_]', '', s))

class Episode:
    def __init__(self, num, title, script_path, wav, work):
        self.num, self.title, self.wav, self.work = num, title, wav, work
        os.makedirs(work, exist_ok=True)
        self.chunks = chunks_of(open(script_path).read())
        with wave.open(wav) as wf:
            sr, nch, sw = wf.getframerate(), wf.getnchannels(), wf.getsampwidth()
            a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16 if sw == 2 else np.int32).astype(np.float32)
        if nch > 1: a = a.reshape(-1, nch).mean(1)
        a /= np.abs(a).max() + 1e-9
        self.DUR = len(a) / sr; self.TOTAL = self.DUR + END_CARD
        self.NF = int(self.TOTAL * FPS) + 1
        hop = sr // FPS
        r = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop] ** 2)) if (i+1)*hop <= len(a) else 0 for i in range(self.NF)])
        self.rms = np.clip(r / (np.percentile(r[r > 0], 90) + 1e-9), 0, 1)
        self._align()

    def _align(self):
        cache = os.path.join(self.work, 'words.json')
        if not os.path.exists(cache):
            raw = os.path.join(self.work, 'a16k.raw')
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', self.wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', raw], check=True)
            os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
            from faster_whisper import WhisperModel
            m = WhisperModel('small', device='cpu', compute_type='int8')
            audio = np.fromfile(raw, dtype=np.float32); words = []; N = len(audio) / 16000
            # two passes of 20 s windows, offset by 10 s; keep only words from the middle of each window,
            # because Whisper skips or invents words near a window's edges
            for start in range(0, int(N) + 1, 10):
                segs, _ = m.transcribe(audio[start * 16000:(start + 20) * 16000], language='hi', word_timestamps=True,
                                       beam_size=1, condition_on_previous_text=False, vad_filter=False)
                lo = 0 if start == 0 else 5; hi = 15 if start + 20 < N else 20
                words += [(w.start + start, w.end + start, w.word) for sg in segs for w in sg.words if lo <= w.start < hi]
            words.sort()
            from collections import Counter
            dup = Counter(round(w[0], 1) for w in words)
            words = [w for w in words if dup[round(w[0], 1)] <= 2]  # drop hallucinated bursts
            json.dump(words, open(cache, 'w'), ensure_ascii=False)
        words = json.load(open(cache))
        wl = np.array([max(_letters(w[2]), 1) for w in words], float); wc = np.concatenate([[0], np.cumsum(wl)]) / wl.sum()
        cl = np.array([max(_letters(c), 1) for c in self.chunks], float); cc = np.concatenate([[0], np.cumsum(cl)]) / cl.sum()
        starts = []
        for f in cc[:-1]:
            i = int(np.clip(np.searchsorted(wc, f, side='right') - 1, 0, len(words) - 1))
            if i + 1 < len(words) and (f - wc[i]) > (wc[i+1] - f): i += 1
            starts.append(words[i][0])
        starts[0] = 0.0
        for i in range(1, len(starts)): starts[i] = max(starts[i], starts[i-1] + 0.4)
        self.starts = starts; self.ends = starts[1:] + [self.DUR]

    def ci_at(self, t):
        i = 0
        for k, s in enumerate(self.starts):
            if t >= s: i = k
        return i

    def print_chunks(self):
        for i, (c, s) in enumerate(zip(self.chunks, self.starts)): print(f"{i:2d} {s:6.2f} {c}")

    # ---------- captions + music
    def write_ass(self, path):
        def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
        L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "", "[V4+ Styles]",
             "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
             "Style: Cap,Noto Sans Devanagari,58,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3,0,5,60,60,0,1",
             "Style: Title,Noto Sans Devanagari,132,&H0036C8F5,&H0036C8F5,&H00102040,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,8,40,40,170,1",
             "Style: Sub,Noto Sans Devanagari,56,&H00F0F0F0,&H00F0F0F0,&H00102040,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,8,40,40,330,1",
             "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
        for c, s, e in zip(self.chunks, self.starts, self.ends):
            L.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\an5\\pos(540,{H - CAP_BAND // 2 + 4})\\fad(120,80)}}{c}")
        t1 = min(self.starts[2] if len(self.starts) > 2 else 6, 7)
        L.append(f"Dialogue: 1,{ts(0.2)},{ts(t1)},Title,,0,0,0,,{{\\fad(400,300)}}महाभारत")
        L.append(f"Dialogue: 1,{ts(0.6)},{ts(t1)},Sub,,0,0,0,,{{\\fad(400,300)}}एपिसोड {self.num} · {self.title}")
        L.append(f"Dialogue: 1,{ts(self.DUR + 0.2)},{ts(self.TOTAL)},Title,,0,0,0,,{{\\an5\\pos(540,820)\\fad(300,0)\\t(0,1500,\\fscx115\\fscy115)}}महाभारत")
        L.append(f"Dialogue: 1,{ts(self.DUR + 0.5)},{ts(self.TOTAL)},Sub,,0,0,0,,{{\\an5\\pos(540,1010)\\fad(300,0)}}एपिसोड {self.num} · {self.title}")
        open(path, 'w').write("\n".join(L) + "\n")

    def write_music(self, path):
        msr = 44100; tt = np.arange(int(self.TOTAL * msr)) / msr; mus = np.zeros_like(tt)
        for f, t0 in [(82.5, 0), (110.0, 0.5), (110.0, 1.0), (55.0, 1.5)]:
            for st in np.arange(t0, self.TOTAL, 2.0):
                i0 = int(st * msr); i1 = min(len(tt), int((st + 2.4) * msr)); d = tt[i0:i1] - st
                mus[i0:i1] += 0.12 * np.exp(-d * 1.2) * sum(np.sin(2 * np.pi * f * h * d) / h ** 1.3 for h in range(1, 7))
        cs = self.DUR; m = tt >= cs; d = tt[m] - cs   # conch at the end card
        mus[m] += 0.3 * np.minimum(d / 0.6, 1) * np.exp(-np.maximum(d - 1.8, 0) * 2) * (np.sin(2*np.pi*233*d) + 0.4*np.sin(2*np.pi*466*d) + 0.2*np.sin(2*np.pi*699*d))
        mus /= np.abs(mus).max() + 1e-9
        with wave.open(path, 'w') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(msr); wf.writeframes((mus * 0.5 * 32767).astype(np.int16).tobytes())

    # ---------- picture
    def end_card(self, ctx, t):
        p = (t - self.DUR) / END_CARD
        g = cairo.RadialGradient(540, 860, 20, 540, 860, 1100)
        g.add_color_stop_rgb(0, *rgb('#7a2a10')); g.add_color_stop_rgb(1, *rgb('#14070a')); ctx.set_source(g); ctx.paint()
        ctx.save(); ctx.translate(540, 860); ctx.rotate(t * 0.15)
        for r in (260, 330, 400):
            for k in range(24):
                a0 = k * 2 * math.pi / 24; ellipse(ctx, math.cos(a0) * r, math.sin(a0) * r, 10, 10)
                ctx.set_source_rgba(0.96, 0.78, 0.25, 0.5 * min(p * 3, 1)); ctx.fill()
        ctx.restore()

    def render(self, scenes, out, stills=None):
        """scenes: list of (start_chunk_index, fn). fn(ctx, t, p, ep, ci) draws one frame."""
        bounds = [self.starts[s] for s, _ in scenes] + [self.DUR]
        def frame(f):
            t = f / FPS
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
            if t >= self.DUR:
                self.end_card(ctx, t)
            else:
                k = max(i for i in range(len(scenes)) if bounds[i] <= t)
                p = (t - bounds[k]) / max(bounds[k + 1] - bounds[k], 0.01)
                ctx.save(); ctx.translate(0, -CAP_BAND); ctx.translate(W / 2, H); ctx.scale(1.15, 1.15); ctx.translate(-W / 2, -H); scenes[k][1](ctx, t, p, self, self.ci_at(t)); ctx.restore()
                g = cairo.LinearGradient(0, H - CAP_BAND - 60, 0, H)          # caption band, clear of characters
                g.add_color_stop_rgba(0, 0.05, 0.03, 0.02, 0); g.add_color_stop_rgba(0.25, 0.05, 0.03, 0.02, 0.9)
                g.add_color_stop_rgba(1, 0.05, 0.03, 0.02, 0.95)
                ctx.rectangle(0, H - CAP_BAND - 60, W, CAP_BAND + 60); ctx.set_source(g); ctx.fill()
                ctx.rectangle(0, H - CAP_BAND, W, 4); ctx.set_source_rgba(0.96, 0.77, 0.26, 0.7); ctx.fill()
            for b in bounds[1:]:
                d = abs(t - b)
                if d < 0.2: ctx.set_source_rgba(0, 0, 0, 1 - d / 0.2); ctx.paint()
            if t > self.TOTAL - 0.4: ctx.set_source_rgba(0, 0, 0, min((t - (self.TOTAL - 0.4)) / 0.4, 1)); ctx.paint()
            return surf
        if stills:
            for s in stills: frame(int(s * FPS)).write_to_png(os.path.join(self.work, f'still_{s}.png'))
            return
        ass = os.path.join(self.work, 'caps.ass'); mus = os.path.join(self.work, 'music.wav')
        self.write_ass(ass); self.write_music(mus)
        cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-i', self.wav, '-i', mus, '-filter_complex',
               f"[0:v]ass={ass}[v];[1:a]apad[a1];[2:a]volume=0.22[a2];[a1][a2]amix=inputs=2:duration=longest:normalize=0[a]",
               '-map', '[v]', '-map', '[a]', '-t', f'{self.TOTAL:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(self.NF):
            s = frame(f); s.flush(); p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); p.wait(); print('done', out, p.returncode)

# ---------- small helpers for scene files
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def camera(ctx, zoom, cx, cy): ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)
def talk(ep, t, ci, mine):
    """mouth openness for a character who speaks during caption indices `mine`."""
    return float(ep.rms[min(int(t * FPS), len(ep.rms) - 1)]) if ci in mine else 0.0
