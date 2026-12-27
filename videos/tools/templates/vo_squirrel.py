import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kokoro/kokoro-v1.0.onnx','/home/claude/kokoro/voices-v1.0.bin')
L=["This squirrel is faking it. Look closer: the nut never left its mouth.",
"Grey squirrels dig a hole, pretend to drop the nut in, and pat it down. Empty!",
"In two studied groups, about thirteen percent of burials were fake. More of them when rivals were watching.",
"Because thieves are real. Some squirrels may lose up to a quarter of their stash.",
"So the thief digs. Nothing. Digs again. Nothing!",
"Our squirrel faked so many holes, the park reopened as a golf course.",
"That's nuts!"]
sr=24000; gap=0.25; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.1,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:40]) for x in tm]
