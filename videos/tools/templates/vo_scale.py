import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=[(0.1,"What if you took your bathroom scale to space?"),
(2.6,"On Earth, it says seventy kilos."),
(4.9,"The Moon? About twelve."),
(6.75,"Mars? About twenty-six."),
(8.65,"Pluto? Just five!"),
(10.4,"Jupiter? About one hundred sixty-five."),
(13.3,"And the Sun? About two tonnes!"),
(16.6,"Same you. The scale just gave up.")]
sr=24000; buf=np.zeros(int(20*sr),np.float32); tm=[]
for st,s in L:
    a,sr=k.create(s,voice='af_heart',speed=1.12,lang='en-us'); i=int(st*sr)
    assert not tm or st>tm[-1]['end']+0.1, s
    buf[i:i+len(a)]+=a; tm.append({"text":s,"start":st,"end":round(st+len(a)/sr,3)})
sf.write('voice.wav',buf,sr); json.dump(tm,open('timings.json','w'),indent=1)
[print(x['start'],x['end'],x['text']) for x in tm]
