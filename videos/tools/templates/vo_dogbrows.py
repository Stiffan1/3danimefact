import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["Your dog has a secret weapon: its eyebrows!",
"Dogs have a muscle that lifts the inner brow. Instant sad, huge eyes.",
"Wolves? Barely any. Scientists compared six dogs and four wolves.",
"Then they filmed twenty-seven dogs and nine wolves. Dogs raised their brows way more.",
"All in about twenty thousand years with us.",
"Do they do it on purpose? There's no evidence they do.",
"But imagine they did. Puppy eyes, one hundred percent! Take the fridge!",
"Eye-resistible!"]
sr=24000; gap=0.25; t=0.1; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
