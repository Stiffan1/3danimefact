import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["This owl pretends to be a rattlesnake.",
"Burrowing owls barely dig. They move into empty burrows, often old prairie dog homes.",
"But a cozy home gets visitors.",
"So the owl hisses. It sounds like a cornered rattlesnake.",
"When scientists played the hiss to ground squirrels, they were nearly as alarmed as by a real rattlesnake.",
"So the hiss may have evolved to scare guests away.",
"Then a real rattlesnake shows up, hears the hiss, and says: sorry, it's occupied!",
"Hiss-terical!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
