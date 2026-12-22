import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["This tiny shrew's heart can beat about fifteen hundred times a minute.",
"A mouse? About six hundred.",
"You? Around seventy.",
"An elephant? About thirty.",
"And a diving blue whale? As low as two.",
"Here's the wild part: most mammals get roughly a billion heartbeats in a lifetime.",
"Fast heart, short life. Slow heart, long life.",
"Humans cheat. We get over two billion.",
"So I'm not lazy. I'm saving heartbeats. Un-beat-able logic."]
sr=24000; gap=0.32; t=0.2; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
