import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["This cat is hacking its human. Listen to that purr.",
"Some cats hide a cry inside their food purr, at about three hundred and eighty hertz.",
"A bit like a baby crying. Hard to ignore!",
"Fifty people heard ten cats. Food purrs sounded more urgent, even to people with no cat.",
"Scientists cut the hidden cry out, and the urgency went away.",
"It shows up most in cats living one on one with their human.",
"So this one went pro. Three A M, breakfast number six.",
"Purr-suasion!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.15,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
