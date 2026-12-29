import numpy as np, soundfile as sf, json
sr=48000; T=28.3; n=int(sr*T); t=np.arange(n)/sr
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
prog=[[174.6,220,261.6,349.2],[146.8,220,293.7,349.2],[116.5,174.6,233.1,293.7],[130.8,196,261.6,329.6]]
L=4.0
for k in range(int(T/L)+1):
    ch=prog[k%4]; tt=np.arange(int((L+1.5)*sr))/sr
    e=np.minimum(tt/1.2,1)*np.clip((L+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))*(1/(1+i*.4)) for i,f in enumerate(ch))
    x*= (1+.15*np.sin(2*np.pi*.3*tt))
    add(m,k*L,(x*e*.09).astype(np.float32))
# soft plucked melody (sine with fast decay), pentatonic, sparse
mel=[698.5,784,880,1046.5,1174.7]; rs=np.random.RandomState(4)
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
ST=[x['start'] for x in json.load(open('timings.json'))]
def glide(s,f0=380,f1=520,l=.35,g=.18):  # soft sine "cry" glide, no recording
    tt=np.arange(int(l*sr))/sr; f=np.linspace(f0,f1,len(tt)); ph=2*np.pi*np.cumsum(f)/sr
    add(sfx,s,(np.sin(ph)*np.sin(np.pi*tt/l)**2*g).astype(np.float32))
def blip(s,f=880,g=.2):
    tt=np.arange(int(.15*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*25)*g).astype(np.float32))
thump(.1,140,.5);puff(.2,.5,.2);glide(1.0,380,460,.3,.12)
for k in range(1,8): whoosh(ST[k]-.15,.5,.15); thump(ST[k]+.05,165,.35)
glide(4.4,380,520,.35,.16);glide(7.6,380,540,.4,.16)
for i,e in enumerate([5.4,5.6,5.8,6.0]): blip(e,600+i*80,.12)   # dial
for i,e in enumerate([9.2,14.9,20.6,21.7,25.2]): blip(e,700+i*60,.22);chime(e+.02,.1)   # breakfast counter
for i in range(8): blip(12.3+i*.12,500+i*60,.1)   # meter rising
for e in [16.2,16.4,16.6]: thump(e,260,.18)       # snip
for i in range(6): blip(17.6+i*.12,900-i*70,.1)   # urgency down
chime(19.9,.15)
for e in np.arange(22.6,25.8,.5): thump(e,120,.25)   # DJ beat, soft
thump(25.9,170,.6);chime(25.95,.28);chime(26.4,.2);chime(26.9,.15)
mix=hp(vo,80)*1.0+m*0.42+sfx*.45
mix=lp(mix,9000)
import pyloudnorm as pyl
st=np.stack([mix,mix],1);meter=pyl.Meter(sr);lu=meter.integrated_loudness(st);g=10**((-15.0-lu)/20);st=st*g
st=0.72*np.tanh(st/0.72)
print('LUFS before',lu,'after',meter.integrated_loudness(st),'peak dB',20*np.log10(np.abs(st).max()))
sf.write('mix.wav',st,sr)
vm=np.abs(lp(np.abs(vo),6))>0.01
print('voice rms %.3f music rms under voice %.3f sfx peak %.3f -> voice/music %.1f dB'%(np.sqrt((vo[vm]**2).mean()),np.sqrt(((m*0.42)[vm]**2).mean()),np.abs(sfx*.45).max(),20*np.log10(np.sqrt((vo[vm]**2).mean())/np.sqrt(((m*0.42)[vm]**2).mean()))))
