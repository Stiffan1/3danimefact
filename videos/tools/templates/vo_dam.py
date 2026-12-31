import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["How does a river become electricity? Put a wall across it.",
"Water piles up into a lake, and pushes hardest at the bottom.",
"So build it thick at the bottom. Hoover Dam: about 200 metres at the base, 14 at the top.",
"Now cut a pipe low in the wall. Water rushes through.",
"Put a wheel with blades in the way. It spins!",
"Link the wheel to a magnet spinning in copper coils, and out comes electricity!",
"Run the wires to the city. Hoover Dam powers about 1.3 million people.",
"And the fish? Many dams build them a staircase.",
"Watt a river!"]
sr=24000; gap=0.18; t=0.12; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.22,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
