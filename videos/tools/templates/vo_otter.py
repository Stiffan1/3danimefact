import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["One square inch of sea otter has more hair than your entire head.",
"Up to about a million hairs. The densest fur on Earth.",
"Your head? About a hundred thousand. Rookie numbers.",
"Otters have no blubber, so that fur traps air like a puffy jacket.",
"So Steve tried to count one square inch. One hair per second.",
"No sleep, no snacks. About eleven and a half days.",
"On day twelve, the otter woke up and shook itself dry.",
"The counter went back to zero. Fur-get it."]
sr=24000; gap=0.32; t=0.25; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
