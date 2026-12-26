import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
L=["What if an elephant shrank to mouse size?",
"A hundred times smaller. Three metres tall becomes three centimetres.",
"A million times lighter. Four tonnes becomes four grams.",
"But its skin only shrinks ten thousand times.",
"So each gram has a hundred times more skin. Body heat leaks out fast.",
"Tiny shrews survive by eating more than their own weight a day.",
"Up to twenty-five meals!",
"So it empties the fridge, naps in the cheese, and the mouse moves out.",
"Irr-elephant!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.15,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
