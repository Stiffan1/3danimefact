import numpy as np, soundfile as sf, json, pyloudnorm as pyln
from scipy.signal import lfilter, butter, sosfilt
sr=48000; T=27.5; n=int(sr*T); t=np.arange(n)/sr
v,vsr=sf.read('voice.wav')
v=np.interp(np.arange(int(len(v)*sr/vsr))/sr, np.arange(len(v))/vsr, v).astype(np.float32)
vo=np.zeros(n,np.float32); vo[:min(n,len(v))]=v[:n]
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr)
    for _ in range(2): x=lfilter([1-a],[1,-a],x)
    return x.astype(np.float32)
def hp(x,fc): return (x-lp(x,fc)).astype(np.float32)
m=np.zeros(n,np.float32)
def add(buf,s,x):
    i=int(s*sr)
    if i<n: buf[i:i+len(x)]+=x[:n-i]
# warm pad G - Em - C - D
prog=[[98,146.8,196,246.9],[82.4,123.5,164.8,246.9],[130.8,196,261.6,329.6],[146.8,220,293.7,370]]
L=4.0
for k in range(int(T/L)+1):
    ch=prog[k%4]; tt=np.arange(int((L+1.5)*sr))/sr
    e=np.minimum(tt/1.2,1)*np.clip((L+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))*(1/(1+i*.4)) for i,f in enumerate(ch))
    x*=(1+.15*np.sin(2*np.pi*.3*tt)); add(m,k*L,(x*e*.09).astype(np.float32))
mel=[392,440,493.9,587.3,659.3]; rs=np.random.RandomState(27)
for s in np.arange(0.5,T-1,0.5):
    if rs.rand()<.5:
        f=mel[rs.randint(5)]; tt=np.arange(int(.9*sr))/sr
        add(m,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*5)*np.minimum(tt/.01,1)*.07).astype(np.float32))
m=lp(m,2800); m=hp(m,130)
m*=np.minimum(t/1.0,1)*np.clip((T-t)/1.2,0,1)
vs=lp(np.abs(vo),6); m*=1-0.3*np.clip(vs/0.04,0,1)
sfx=np.zeros(n,np.float32)
def thump(s,f=150,g=.5):
    tt=np.arange(int(.3*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt*np.exp(-tt*4))*np.exp(-tt*14)*g).astype(np.float32))
def whoosh(s,l=.5,g=.15):
    x=rs.randn(int(l*sr)).astype(np.float32); x=lp(x,1000); e=np.sin(np.pi*np.linspace(0,1,len(x)))**2; add(sfx,s,x*e*g*3)
def chime(s,g=.2):
    for j,f in enumerate([1568,2093,2637]):
        tt=np.arange(int(.8*sr))/sr; add(sfx,s+j*.04,(np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*g/3).astype(np.float32))
def puff(s,l=.5,g=.3):
    x=lp(rs.randn(int(l*sr)).astype(np.float32),600)*np.exp(-np.arange(int(l*sr))/sr*6); add(sfx,s,x*g*4)
def blip(s,f,g=.12):
    tt=np.arange(int(.18*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*22)*np.minimum(tt/.004,1)*g).astype(np.float32))
S=[x['start'] for x in json.load(open('timings.json'))]
REC=17.98; HEART=9.76; PUN=24.48
for x in [0.9,1.9,2.9]: blip(x,520,.06)   # stopwatch ticks at frame 0
for i in range(5):
    st=S[i+1]-.1; cd=REC-st+1.2 if i==4 else 1.4; nb=14 if i==4 else 8
    whoosh(st,.5,.12)
    for k in range(nb):
        u=k/(nb-1); tk=st+.25+cd*(1-np.sqrt(1-u))*.95
        blip(tk,500*2**(u*(1.0 if i<4 else 1.2)),.10)
    thump(st+.25+cd,170,.35)
puff(S[1]-.1+1.55,.4,.3)
chime(S[3]-.1+.25+1.4*.45,.18)
for k in range(3): thump(HEART+k/0.55,140,.3)
chime(15.0,.15); chime(REC+.1,.2)
chime(S[6]+.45,.22); whoosh(21.2,.8,.15)
puff(S[7]+1.6,.4,.25); thump(PUN,160,.45); chime(PUN+.05,.22)
voice=hp(vo,90)*1.15; mus=m*0.42; fx=sfx*0.45
mix=voice+mus+fx
sos=butter(2,100,'hp',fs=sr,output='sos'); mix=sosfilt(sos,mix); sos=butter(4,4200,'lp',fs=sr,output='sos'); mix=sosfilt(sos,mix).astype(np.float32)
st2=np.stack([mix,mix],1); meter=pyln.Meter(sr)
g=10**((-15-meter.integrated_loudness(st2))/20); st2=st2*g
c=0.72; st2=np.where(np.abs(st2)>c*.8, np.sign(st2)*(c*.8+c*.2*np.tanh((np.abs(st2)-c*.8)/(c*.2))), st2)
print('LUFS',round(meter.integrated_loudness(st2),2),'peak dB',round(20*np.log10(np.abs(st2).max()),2))
sf.write('mix.wav',st2.astype(np.float32),sr,subtype='PCM_16')
vm=lp(np.abs(vo),6)>0.01
vr=np.sqrt((voice[vm]**2).mean()); mr=np.sqrt((mus[vm]**2).mean())
print('voice/music dB %.1f'%(20*np.log10(vr/mr)))
X=np.abs(np.fft.rfft(st2[:,0]))**2; f=np.fft.rfftfreq(len(st2),1/sr); tot=X.sum()
print('sub<120 %.1f%%  120-1k %.1f%%  >4k %.2f%%'%(100*X[f<120].sum()/tot,100*X[(f>=120)&(f<1000)].sum()/tot,100*X[f>4000].sum()/tot))
