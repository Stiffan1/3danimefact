import numpy as np, soundfile as sf, json
sr=48000; T=20; n=sr*T; t=np.arange(n)/sr
v,vsr=sf.read('voice.wav'); 
v=np.interp(np.arange(int(len(v)*sr/vsr))/sr, np.arange(len(v))/vsr, v).astype(np.float32)
vo=np.zeros(n,np.float32); vo[:min(n,len(v))]=v[:n]
def lp(x,fc):  # one-pole lowpass x2
    a=np.exp(-2*np.pi*fc/sr); y=np.zeros_like(x); s=0.
    for _ in range(2):
        from scipy.signal import lfilter
        x=lfilter([1-a],[1,-a],x)
    return x.astype(np.float32)
def hp(x,fc):
    return (x-lp(x,fc)).astype(np.float32)
m=np.zeros(n,np.float32)
def add(buf,s,x):
    i=int(s*sr)
    if i<n: buf[i:i+len(x)]+=x[:n-i]
# warm pad: C - Am - F - G, 4 s each, sine + soft 2nd harmonic, slow attack/release
prog=[[164.8,246.9,329.6,415.3],[138.6,207.7,277.2,329.6],[110,164.8,220,277.2],[123.5,185,246.9,311.1]]
L=4.0
for k in range(int(T/L)+1):
    ch=prog[k%4]; tt=np.arange(int((L+1.5)*sr))/sr
    e=np.minimum(tt/1.2,1)*np.clip((L+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))*(1/(1+i*.4)) for i,f in enumerate(ch))
    x*= (1+.15*np.sin(2*np.pi*.3*tt))
    add(m,k*L,(x*e*.09).astype(np.float32))
# soft plucked melody (sine with fast decay), pentatonic, sparse
mel=[659.3,740,830.6,987.8,1108.7]; rs=np.random.RandomState(11)
for s in np.arange(0.5,T-1,0.5):
    if rs.rand()<.55:
        f=mel[rs.randint(5)]; tt=np.arange(int(.9*sr))/sr
        add(m,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*5)*np.minimum(tt/.01,1)*.07).astype(np.float32))
# soft brush-like pulse on beats (lowpassed noise, very quiet)
for s in np.arange(0,T,0.5):
    x=rs.randn(int(.08*sr)).astype(np.float32)*np.exp(-np.arange(int(.08*sr))/sr*40)
    add(m,s,x*.015)
m=lp(m,2800); m=hp(m,130)
m*=np.minimum(t/1.5,1)*np.clip((T-t)/2,0,1)
vs=lp(np.abs(vo),6); duck=1-0.35*np.clip(vs/0.04,0,1); m*=duck
# gentle SFX
sfx=np.zeros(n,np.float32)
def thump(s,f=150,g=.5):
    tt=np.arange(int(.3*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt*np.exp(-tt*4))*np.exp(-tt*14)*g).astype(np.float32))
def whoosh(s,l=.5,g=.25):
    x=rs.randn(int(l*sr)).astype(np.float32); x=lp(x,1200); e=np.sin(np.pi*np.linspace(0,1,len(x)))**2; add(sfx,s,x*e*g*3)
def chime(s,g=.25):  # glassy tinkle, soft
    for j,f in enumerate([1568,2093,2637]):
        tt=np.arange(int(.8*sr))/sr; add(sfx,s+j*.04,(np.sin(2*np.pi*f*tt)*np.exp(-tt*7)*g/3).astype(np.float32))
def puff(s,l=.6,g=.6):
    x=lp(rs.randn(int(l*sr)).astype(np.float32),700)*np.exp(-np.arange(int(l*sr))/sr*6); add(sfx,s,x*g*4)
def blip(s,f0=520,g=.12):
    tt=np.arange(int(.18*sr))/sr; f=f0*(1+tt*2.5); add(sfx,s,(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*16)*np.minimum(tt/.005,1)*g).astype(np.float32))
def boing(s,g=.3):
    tt=np.arange(int(.7*sr))/sr; f=220*(1+.35*np.sin(2*np.pi*11*tt)*np.exp(-tt*4)); add(sfx,s,(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*5)*g).astype(np.float32))
thump(0.05,150,.35)
for st in [4.9,6.75,8.65,10.4,13.3]:
    whoosh(st-.3,.5,.10); thump(st+.1,150,.3)
    for k in range(4): blip(st+.25+k*.13,480+k*60,.09)
for k in range(10): blip(13.5+k*.14,420+k*45,.08)   # sun counter climbing
boing(15.1,.32); puff(15.15,.5,.15)
chime(16.6,.26);thump(16.6,170,.45)
whoosh(19.2,.7,.10)
mix=hp(vo,80)*1.0+m*0.36+sfx*.45
mix=lp(mix,9000)
import pyloudnorm as pyln
meter=pyln.Meter(sr); lu=meter.integrated_loudness(np.stack([mix,mix],1)); mix=mix*10**((-15-lu)/20)
lim=0.72; mix=np.where(np.abs(mix)>lim*0.8, np.sign(mix)*(lim*0.8+lim*0.2*np.tanh((np.abs(mix)-lim*0.8)/(lim*0.2))), mix)
print('LUFS before %.2f after %.2f peak %.3f'%(lu,meter.integrated_loudness(np.stack([mix,mix],1)),np.abs(mix).max()))
sf.write('mix.wav',np.stack([mix,mix],1).astype(np.float32),sr,subtype='PCM_24')
vm=np.abs(lp(np.abs(vo),6))>0.01
print('voice rms %.3f music rms under voice %.3f sfx peak %.3f -> voice/music %.1f dB'%(np.sqrt((vo[vm]**2).mean()),np.sqrt(((m*0.36)[vm]**2).mean()),np.abs(sfx*.45).max(),20*np.log10(np.sqrt((vo[vm]**2).mean())/np.sqrt(((m*0.36)[vm]**2).mean()))))
