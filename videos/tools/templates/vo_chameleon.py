import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["What if you had a chameleon's tongue?",
"This tiny chameleon fits on your thumb.",
"Its tongue shoots out two and a half times its body length.",
"Zero to sixty miles per hour in a hundredth of a second!",
"Scale that to you: over four metres. Sofa to fridge.",
"So: snacks without standing up. Until the freezer.",
"Tongue tied!"]
sr=24000; gap=0.2; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_nicole',speed=1.2,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
