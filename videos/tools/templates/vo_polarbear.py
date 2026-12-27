import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["What if a polar bear ate only carrots?",
"Would it turn orange? Probably not. Mammals can't put food colour into hair.",
"And polar bear hair isn't even white. Each hair is clear and hollow.",
"It just scatters light. And the skin underneath is black!",
"So, orange meter: zero.",
"But in 1978, three zoo polar bears really did change colour.",
"Tiny algae grew inside their hollow hairs. They turned green, and stayed healthy!",
"So our carrot bear goes green, and hides in the salad bar.",
"Un-bear-leaf-able!"]
sr=24000; gap=0.22; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.15,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
