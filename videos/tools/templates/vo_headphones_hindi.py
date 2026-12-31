import json, numpy as np, soundfile as sf, sys
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["हेडफ़ोन कैसे बनता है? बिल्ली के कानों पर दो कटोरियाँ रखो।",
"शोर बंद! पर गाना भी बंद। बिल्ली नाराज़।",
"तो अंदर एक पतला पर्दा लगाओ। पर्दा हिला, हवा हिली, आवाज़ बनी!",
"पर पर्दा हिलेगा कैसे? पीछे चुंबक, पर्दे पर तार की कॉइल। बिजली आई, कॉइल नाची!",
"अब कटोरियाँ गिर रही हैं! तो ऊपर एक पट्टी।",
"कान दुखे? नरम गद्दी।",
"बस में शोर? छोटा माइक शोर सुनकर, उसकी उल्टी लहर बजाता है। शोर गायब!",
"अब बिल्ली को मालिक की आवाज़ भी सुनाई नहीं देती।",
"म्याऊ-ज़िक!"]
V=sys.argv[1] if len(sys.argv)>1 else 'hf_alpha'; SP=float(sys.argv[2]) if len(sys.argv)>2 else 1.15
sr=24000; gap=0.16; t=0.1; out=[np.zeros(int(t*sr))]; tm=[]
for s in L:
    a,sr=k.create(s,voice=V,speed=SP,lang='hi')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out+= [a, np.zeros(int(gap*sr))]; t+=len(a)/sr+gap
sf.write('voice.wav',np.concatenate(out),sr); json.dump(tm,open('timings.json','w'),indent=1,ensure_ascii=False)
print(V,SP,round(t,2)); [print(x['start'],x['end']) for x in tm]
