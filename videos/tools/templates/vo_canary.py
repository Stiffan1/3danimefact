import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["If a canary ate red peppers, would it turn red?",
"Sounds silly. But Victorian bird keepers really tried it!",
"Cayenne pepper went into the food, right before the moult.",
"About six ounces of pepper per bird!",
"And the new feathers grew in... orange! Not quite red.",
"They wowed a Crystal Palace bird show in 1876.",
"But it only lasted until the next moult. Poof. Yellow again.",
"Truly red canaries came later, from crossing with a red finch.",
"So our orange canary got a job. Traffic light. Stuck on amber.",
"Pepper-fect!"]
sr=24000; gap=0.2; t=0.12; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.2,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
