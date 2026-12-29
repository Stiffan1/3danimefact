import numpy as np, soundfile as sf, json
sr=48000; T=29.5; n=int(sr*T); t=np.arange(n)/sr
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
prog=[[116.5,174.6,233.1,293.7],[98,146.8,196,233.1],[155.6,196,233.1,311.1],[130.8,174.6,220,261.6]]
L=4.0
for k in range(int(T/L)+1):
    ch=prog[k%4]; tt=np.arange(int((L+1.5)*sr))/sr
    e=np.minimum(tt/1.2,1)*np.clip((L+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))*(1/(1+i*.4)) for i,f in enumerate(ch))
    x*= (1+.15*np.sin(2*np.pi*.3*tt))
    add(m,k*L,(x*e*.09).astype(np.float32))
# soft plucked melody (sine with fast decay), pentatonic, sparse
mel=[466.2,523.3,587.3,698.5,784]; rs=np.random.RandomState(4)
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
def glide(s,f0,f1,l=.45,g=.25):
    tt=np.arange(int(l*sr))/sr; f=f0*(f1/f0)**(tt/l); ph=2*np.pi*np.cumsum(f)/sr
    add(sfx,s,(np.sin(ph)*np.sin(np.pi*tt/l)**1.5*(1+.3*np.sin(2*np.pi*14*tt))*g).astype(np.float32))
def blip(s,f,g=.18):
    tt=np.arange(int(.18*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*22)*np.minimum(tt/.004,1)*g).astype(np.float32))
thump(.05,140,.45)
for k in range(6): puff(.1+k*.22,.18,.08)
whoosh(1.45,.5,.15); thump(1.6,165,.3)
for i in range(8): blip(2.6+.19*i,392*2**(i*2/12),.18)
chime(4.2,.18); puff(5.8,.5,.15); thump(5.85,120,.3)
whoosh(6.8,.5,.15); thump(6.95,165,.3); thump(7.2,150,.25); thump(7.6,150,.25)
for k in range(8): puff(8.5+k*.13,.12,.07)
for i,tk in enumerate([9.6,10.05,10.5]): blip(tk,523*2**(i*2/12),.2)
chime(9.65,.12)
whoosh(10.75,.5,.15); glide(11.05,240,520,.6,.16); chime(12.7,.15)
for k in range(5): puff(13.6+k*.13,.12,.07)
thump(14.2,120,.4)
whoosh(14.88,.5,.15); glide(16.1,260,700,1.3,.14); chime(17.25,.18)
whoosh(18.5,.9,.2); puff(18.9,.7,.25)
for i in range(8): blip(20.4+.18*i,587*2**(-i*2/12),.16)
chime(21.9,.12)
for j,f in enumerate([1318.5,1046.5]):
    tt=np.arange(int(1.2*sr))/sr; add(sfx,23.3+j*.18,(np.sin(2*np.pi*f*tt)*np.exp(-tt*4)*.06).astype(np.float32))
whoosh(24.6,.6,.15); thump(24.75,170,.3); chime(25.1,.15); thump(25.9,150,.35)
thump(27.4,170,.55); chime(27.45,.25); chime(27.9,.15)
glide(28.8,220,620,.6,.18)
mix=hp(vo,80)*1.0+m*0.42+sfx*.45
mix=lp(mix,9000)
import pyloudnorm as pyl
st=np.stack([mix,mix],1);meter=pyl.Meter(sr);lu=meter.integrated_loudness(st);g=10**((-14.4-lu)/20);st=st*g
st=0.72*np.tanh(st/0.72)
print('LUFS before',lu,'after',meter.integrated_loudness(st),'peak dB',20*np.log10(np.abs(st).max()))
sf.write('mix.wav',st,sr)
vm=np.abs(lp(np.abs(vo),6))>0.01
print('voice rms %.3f music rms under voice %.3f sfx peak %.3f -> voice/music %.1f dB'%(np.sqrt((vo[vm]**2).mean()),np.sqrt(((m*0.42)[vm]**2).mean()),np.abs(sfx*.45).max(),20*np.log10(np.sqrt((vo[vm]**2).mean())/np.sqrt(((m*0.42)[vm]**2).mean()))))
