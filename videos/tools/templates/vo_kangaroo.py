import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["What if a kangaroo had no tail?",
"Big problem. In a slow walk, its tail pushes as hard as the front and back legs combined.",
"Scientists tested five red kangaroos. For its size, the tail works as hard as your leg on a stroll.",
"It has more than twenty bones. It's basically a secret fifth leg.",
"And when it hops, the tail is the counterbalance.",
"So, with no tail? Probably... face-plant. Again, and again.",
"So our kangaroo tries replacements. A broom. A baguette. An office chair!",
"Tail-ored solution!"]
sr=24000; gap=0.28; t=0.12; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.2,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
