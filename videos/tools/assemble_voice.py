import json,numpy as np,soundfile as sf,subprocess,sys
TEMPO=float(sys.argv[1]);GAP=0.14
L=json.load(open('lines.json'));t=0.1;sr=24000;out=[np.zeros(int(t*sr),np.float32)];tm=[]
for i,s in enumerate(L):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'f5/l{i}.wav','-af',f'silenceremove=start_periods=1:start_threshold=-40dB:stop_periods=-1:stop_threshold=-40dB:stop_duration=0.15,atempo={TEMPO}','-ar','24000','-ac','1',f'f5/t{i}.wav'])
    a,_=sf.read(f'f5/t{i}.wav',dtype='float32')
    tm.append({"text":s,"start":round(t,3),"end":round(t+len(a)/sr,3)});out+=[a,np.zeros(int(GAP*sr),np.float32)];t+=len(a)/sr+GAP
v=np.concatenate(out);v=v/np.abs(v).max()*0.9
sf.write('voice.wav',v,sr);json.dump(tm,open('timings.json','w'),ensure_ascii=False,indent=1)
print(round(t,2),[x['start'] for x in tm],[round(x['end']-x['start'],2) for x in tm])
