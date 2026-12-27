import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["Who can hold their breath the longest? This sloth says: me.",
"You? About one minute.",
"A dolphin? Up to about fifteen.",
"The sloth? Up to about forty! It slows its heart right down.",
"An elephant seal? About two hours.",
"But the champion is Cuvier's beaked whale. One record dive: three hours, forty-two minutes!",
"Trophy to the whale. Everyone goes home.",
"And the sloth just noticed it started. Slow-ly losing it!"]
sr=24000; gap=0.35; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
