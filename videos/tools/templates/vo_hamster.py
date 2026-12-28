import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["What if a hamster were as big as a bear?",
"Picture a 300 kilo hamster.",
"Hamsters can stuff about a fifth of their weight into their cheeks.",
"The pouches reach back to the hips!",
"So ours could carry about sixty kilos of snacks. In its face.",
"In one night, a hamster can run about nine kilometres.",
"Now picture its wheel. The whole street is awake.",
"One trip to the shop: every shelf, empty.",
"What food? Ham-stuffed!"]
sr=24000; gap=0.42; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
