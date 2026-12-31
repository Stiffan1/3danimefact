import numpy as np, soundfile as sf, subprocess, json
from scipy.signal import lfilter, butter, sosfilt
import pyloudnorm as pyln
sr=48000;T=36.0;n=int(sr*T);t=np.arange(n)/sr;rs=np.random.RandomState(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr)
    for _ in range(2): x=lfilter([1-a],[1,-a],x)
    return x.astype(np.float32)
def add(buf,s,x):
    i=int(s*sr)
    if i<n: buf[i:i+len(x)]+=x[:n-i]
# physics copy
PY,L,G,P=160,150,9.81,5.0;OM=2*np.pi/P;TB,TL=23.75,30.25;DEG=np.pi/180
ease=lambda x:np.where(x<.5,4*x**3,1-(-2*x+2)**3/2)
cl=lambda x:np.clip(x,0,1)
def amp(tt):return 18+(150-18)*ease(cl((tt-0.5)/21))
def theta(tt):
    a=amp(tt)*DEG*np.sin(OM*tt);b=(-150+360*ease(cl((tt-TB)/(TL-TB))))*DEG;u=tt-TL;c=(-150*np.cos(OM*u)*np.exp(-0.33*u))*DEG
    return np.where(tt<TB,a,np.where(tt<TL,b,c))
def hmax(tt):
    u=tt-TL;return np.where(tt<TB,PY-L*np.cos(amp(tt)*DEG),np.where(tt<TL,PY+L+12,PY-L*np.cos(150*np.exp(-0.33*u)*DEG)))
tc=np.arange(0,T,0.01);h=PY-L*np.cos(theta(tc));v=np.sqrt(np.maximum(0,2*G*(hmax(tc)-h)));vn=np.interp(t,tc,v)/80
# music: warm pad (C - G - Am - F) + soft pulse that builds
prog=[[130.8,196,261.6,329.6],[98,146.8,196,246.9],[110,164.8,220,261.6],[87.3,130.8,174.6,220]]
m=np.zeros(n,np.float32);Lc=4.0
for k in range(int(T/Lc)+1):
    ch=prog[k%4];tt=np.arange(int((Lc+1.5)*sr))/sr;e=np.minimum(tt/1.0,1)*np.clip((Lc+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))/(1+i*.4) for i,f in enumerate(ch));add(m,k*Lc,(x*e*.08).astype(np.float32))
mel=[523.3,587.3,659.3,784,880]
for s in np.arange(0.5,T-1,0.25):
    if rs.rand()<(0.25+0.5*min(1,s/24)):
        f=mel[rs.randint(5)];tt=np.arange(int(.6*sr))/sr;add(m,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*np.minimum(tt/.01,1)*.06).astype(np.float32))
for s in np.arange(0,T,0.5):  # soft pulse, gains with time
    tt=np.arange(int(.25*sr))/sr;g=0.05+0.12*min(1,s/24);add(m,s,(np.sin(2*np.pi*175*tt*np.exp(-tt*6))*np.exp(-tt*16)*g).astype(np.float32))
m=lp(m,2800);m=sosfilt(butter(2,150,'high',fs=sr,output='sos'),m).astype(np.float32);m*=np.minimum(t/1.0,1)*np.clip((T-t)/1.5,0,1)
# wind with speed
wn=lp(rs.randn(n).astype(np.float32),700);wn=wn-lp(wn,150);wind=wn*np.clip(vn,0,1.6)*0.9
# creaks at turnarounds (speed minima) + loop whoosh
sfx=np.zeros(n,np.float32)
vv=np.interp(np.arange(0,T,0.05),tc,v)
for i in range(1,len(vv)-1):
    s=i*0.05
    if vv[i]<vv[i-1] and vv[i]<vv[i+1] and s>2:
        tt=np.arange(int(.35*sr))/sr;add(sfx,s,(np.sin(2*np.pi*(320+80*np.sin(tt*30))*tt)*np.exp(-tt*9)*.05).astype(np.float32))
def chime(s,g=.18):
    for j,f in enumerate([1568,2093,2637]):
        tt=np.arange(int(.8*sr))/sr;add(sfx,s+j*.05,(np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*g/3).astype(np.float32))
chime(10.4);chime(24.3,.22);chime(30.4,.22);chime(30.9,.16)
# voice
vo=np.zeros(n,np.float32)
for i,s in enumerate([0.35,30.6]):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'f5/l{i}.wav','-af','silenceremove=start_periods=1:start_threshold=-40dB:stop_periods=-1:stop_threshold=-40dB:stop_duration=0.15,atempo=1.08','-ar','48000','-ac','1',f'f5/v{i}.wav'])
    a,_=sf.read(f'f5/v{i}.wav',dtype='float32');a=a/np.abs(a).max()*0.9;add(vo,s,a)
vs=lp(np.abs(vo),6);duck=1-0.4*np.clip(vs/0.04,0,1)
mix=(vo-lp(vo,110))+m*duck*0.55+wind*duck*0.35+sfx*0.5
mix=sosfilt(butter(4,4800,'low',fs=sr,output='sos'),mix).astype(np.float32)
st=np.stack([mix,mix],1);Lu=pyln.Meter(sr).integrated_loudness(st);mix=mix*10**((-14.1-Lu)/20)
mix=np.where(np.abs(mix)>0.5,np.sign(mix)*(0.5+0.1*np.tanh((np.abs(mix)-0.5)/0.1)),mix)
F=np.abs(np.fft.rfft(mix))**2;fr=np.fft.rfftfreq(len(mix),1/sr)
vm=vs>0.01;vr=np.sqrt((vo[vm]**2).mean());mr=np.sqrt(((m*duck*0.55+wind*duck*0.35)[vm]**2).mean())
print('LUFS',round(pyln.Meter(sr).integrated_loudness(np.stack([mix,mix],1)),2),'peak',round(20*np.log10(np.abs(mix).max()),2),'sub%',round(100*F[fr<120].sum()/F.sum(),2),'>4k%',round(100*F[fr>4000].sum()/F.sum(),2),'voice/bed dB',round(20*np.log10(vr/mr),1))
sf.write('mix.wav',np.stack([mix,mix],1),sr)
