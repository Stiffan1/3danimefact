import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["This bird lies to steal lunch.",
"Meet the fork-tailed drongo. It warns meerkats when a real hawk comes, so they trust it.",
"But when a meerkat digs up a juicy snack...",
"Hawk! There's no hawk. Everyone runs, and the drongo eats.",
"It can fake more than fifty alarm calls, most of them copied from other animals.",
"And when the meerkats stop falling for one, it just switches voices.",
"Stolen snacks bring in nearly a quarter of its food.",
"Next level: it calls the pizza shop. Hawk! Everybody out!",
"Hawk-ward."]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
