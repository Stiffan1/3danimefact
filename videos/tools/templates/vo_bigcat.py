import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["What if a cat were ten times bigger?",
"Ten times taller, longer and wider means a thousand times heavier.",
"Our four kilo cat now weighs about four tonnes. Elephant size.",
"But its leg bones only get about a hundred times stronger.",
"So every bit of bone carries ten times the load.",
"That's the square-cube law. It would need legs like an elephant.",
"So it does what cats do best: flops down and refuses to move.",
"Then pushes your car off the table. Like a mug.",
"Cat-astrophic!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
