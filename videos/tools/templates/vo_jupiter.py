import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["Can every other planet, all together, outweigh Jupiter?",
"Earth hops on first. Jupiter weighs about three hundred eighteen Earths.",
"Mercury, Venus, Mars? Crumbs.",
"Uranus and Neptune add about thirty-two Earths.",
"Even Saturn, about ninety-five Earths, can't budge it.",
"Jupiter is about two and a half times heavier than all of them combined.",
"Then the Sun sits down. It weighs about a thousand Jupiters.",
"Jupiter goes flying. Jupiter just got... sun-burned!"]
sr=24000; gap=0.3; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
