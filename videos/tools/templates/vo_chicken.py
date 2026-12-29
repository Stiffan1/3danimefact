import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["What if a chicken had a dinosaur tail?",
"Sounds silly. But in 2014, scientists actually tried it!",
"Young chicks got a wooden tail on a Velcro jacket, from a few days old.",
"About fifteen percent of their body weight, swapped every few days as they grew.",
"And the chickens changed. Weight forward, thigh bone more upright.",
"They walked more from the hip, less from the knee. Like scientists think dinosaurs walked.",
"So the farmer's coffee starts to ripple... and out comes a tiny cluck.",
"Cluck-a-saurus!"]
sr=24000; gap=0.22; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.15,lang='en-us')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x['start'],x['end'],x['text'][:30]) for x in tm]
