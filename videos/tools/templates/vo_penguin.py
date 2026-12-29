import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["What if a penguin could fly?",
"Murres, seabirds that fly and dive, burn thirty-one times more energy flying than sitting still.",
"Penguin flippers are tiny wings. Nonstop flapping. Snack breaks!",
"Its bones got heavier over time. Great for diving, bad for take-off.",
"Upside: the long march to the colony might take a few easy hours.",
"Twist: they already fly, underwater! Emperors dive over five hundred metres and stay down over twenty minutes.",
"So ours flies economy. Fish as hand luggage.",
"Flipper class!"]
sr=24000; gap=0.18; t=0.15; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice='af_bella',speed=1.25,lang='en-us')
    tm.append([round(t,3),round(t+len(a)/sr,3),s])
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1)
print(round(t,2)); [print(x[0],x[1],x[2][:40]) for x in tm]
