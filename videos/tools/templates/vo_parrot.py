import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["This chili burns you. A parrot? Barely notices.",
"Chilis are full of capsaicin. It sets off your heat sensor.",
"A bird's heat sensor is far less sensitive to it.",
"And that's the pepper's plan. Mammals chew the seeds up.",
"Birds swallow them whole, fly off, and plant them.",
"So, logically: parrot chili delivery. Now in your town.",
"Polly wants a pepper!"]
sr=24000; gap=0.25; t=0.2; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
