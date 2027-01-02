import numpy as np, soundfile as sf, subprocess, json
from scipy.signal import lfilter, butter, sosfilt
import pyloudnorm as pyln
sr=48000;T=28.5;n=int(sr*T);t=np.arange(n)/sr;rs=np.random.RandomState(7)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr)
    for _ in range(2): x=lfilter([1-a],[1,-a],x)
    return x.astype(np.float32)
def add(buf,s,x):
    i=int(s*sr)
    if i<n: buf[i:i+len(x)]+=x[:n-i]
# physics copy
PY,L,G,P=470,420,9.81,5.5;OM=2*np.pi/P;TB,TL=18.75,24.25;DEG=np.pi/180;PH=0.5
ease=lambda x:np.where(x<.5,4*x**3,1-(-2*x+2)**3/2)
cl=lambda x:np.clip(x,0,1)
def amp(tt):return 62+(150-62)*ease(cl(tt/TB))
def theta(tt):
    a=amp(tt)*DEG*np.cos(OM*(tt+PH));b=(-150+360*ease(cl((tt-TB)/(TL-TB))))*DEG;u=tt-TL;c=(-150*np.cos(OM*u)*np.exp(-0.33*u))*DEG
    return np.where(tt<TB,a,np.where(tt<TL,b,c))
def hmax(tt):
    u=tt-TL;return np.where(tt<TB,PY-L*np.cos(amp(tt)*DEG),np.where(tt<TL,PY+L+12,PY-L*np.cos(150*np.exp(-0.33*u)*DEG)))
tc=np.arange(0,T,0.01);h=PY-L*np.cos(theta(tc));v=np.sqrt(np.maximum(0,2*G*(hmax(tc)-h)));vn=np.interp(t,tc,v)/110
# music: warm pad (C - G - Am - F) + soft pulse that builds
prog=[[130.8,196,261.6,329.6],[98,146.8,196,246.9],[110,164.8,220,261.6],[87.3,130.8,174.6,220]]
m=np.zeros(n,np.float32);Lc=4.0
for k in range(int(T/Lc)+1):
    ch=prog[k%4];tt=np.arange(int((Lc+1.5)*sr))/sr;e=np.minimum(tt/1.0,1)*np.clip((Lc+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))/(1+i*.4) for i,f in enumerate(ch));add(m,k*Lc,(x*e*.08).astype(np.float32))
mel=[523.3,587.3,659.3,784,880]
for s in np.arange(0.5,T-1,0.25):
    if rs.rand()<(0.25+0.5*min(1,s/18)):
        f=mel[rs.randint(5)];tt=np.arange(int(.6*sr))/sr;add(m,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*np.minimum(tt/.01,1)*.06).astype(np.float32))
for s in np.arange(0,T,0.5):  # soft pulse, gains with time
    tt=np.arange(int(.25*sr))/sr;g=0.05+0.12*min(1,s/18);add(m,s,(np.sin(2*np.pi*175*tt*np.exp(-tt*6))*np.exp(-tt*16)*g).astype(np.float32))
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
chime(10.1);chime(15.6,.2);chime(24.5,.22);chime(25.0,.16)
# NO VOICE (Ayu 2026-12-31): music + wind + SFX only
def whoosh(s0,l=.9,g=.3):
    x=lp(rs.randn(int(l*sr)).astype(np.float32),1400);x=x-lp(x,200);e=np.sin(np.pi*np.linspace(0,1,len(x)))**2;add(sfx,s0,x*e*g)
for s0 in [19.0,20.9,22.6]: whoosh(s0,1.0,.5)
whoosh(0.05,.6,.25)
mix=m*0.8+wind*0.42+sfx*0.6
mix=sosfilt(butter(4,4800,'low',fs=sr,output='sos'),mix).astype(np.float32)
st=np.stack([mix,mix],1);Lu=pyln.Meter(sr).integrated_loudness(st);mix=mix*10**((-14.6-Lu)/20)
mix=np.where(np.abs(mix)>0.5,np.sign(mix)*(0.5+0.1*np.tanh((np.abs(mix)-0.5)/0.1)),mix)
F=np.abs(np.fft.rfft(mix))**2;fr=np.fft.rfftfreq(len(mix),1/sr)
print('LUFS',round(pyln.Meter(sr).integrated_loudness(np.stack([mix,mix],1)),2),'peak',round(20*np.log10(np.abs(mix).max()),2),'sub%',round(100*F[fr<120].sum()/F.sum(),2),'>4k%',round(100*F[fr>4000].sum()/F.sum(),2))
sf.write('mix.wav',np.stack([mix,mix],1),sr)
