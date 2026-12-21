import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["Trains have no steering wheel. So how do they turn?",
"The trick is hiding in the wheels.",
"Train wheels aren't flat. They're cones, fatter on the inside.",
"On a curve, the whole train slides outward.",
"So the outer wheel rolls on its fat part, and the inner wheel on its skinny part.",
"Fat goes farther every spin, so the axle steers itself around the bend.",
"Those flanges? Mostly a safety backup.",
"So trains don't need a steering wheel. Just wheels that are wheely smart."]
sr=24000; gap=0.32; t=0.25; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
