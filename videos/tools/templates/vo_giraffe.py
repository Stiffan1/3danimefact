import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["What if a giraffe had a short neck?",
"The real neck is nearly two metres long, with just seven bones. Same number as you!",
"Squash it to twenty centimetres, and the treetop snack bar closes. Leaves eaten: zero.",
"Its heart, about eleven kilos, pumps at twice your blood pressure. Now it could relax.",
"Twist: the real neck is already too short to reach the ground! Giraffes splay their legs to drink.",
"So our giraffe orders room service. With a very long straw.",
"Neck-st level!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.15,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
