import numpy as np, soundfile as sf, json
sr=48000; T=31.0; n=int(sr*T); t=np.arange(n)/sr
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
prog=[[116.5,146.8,174.6,233.1],[98,116.5,146.8,196],[155.6,196,233.1,311.1],[87.3,130.8,174.6,220]]
L=4.0
for k in range(int(T/L)+1):
    ch=prog[k%4]; tt=np.arange(int((L+1.5)*sr))/sr
    e=np.minimum(tt/1.2,1)*np.clip((L+1.5-tt)/1.5,0,1)
    x=sum((np.sin(2*np.pi*f*tt+i)+.25*np.sin(4*np.pi*f*tt))*(1/(1+i*.4)) for i,f in enumerate(ch))
    x*= (1+.15*np.sin(2*np.pi*.3*tt))
    add(m,k*L,(x*e*.09).astype(np.float32))
# soft plucked melody (sine with fast decay), pentatonic, sparse
mel=[466.2,523.3,587.3,698.5,784]; rs=np.random.RandomState(32)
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
S=ST
def blip(s,f,g=.14):
    tt=np.arange(int(.18*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt)*np.exp(-tt*22)*np.minimum(tt/.004,1)*g).astype(np.float32))
# cooker cues
for k in range(12): blip(0.4+k*0.25,300+k*30,.04)              # bubbling / temp rise
for k in range(4): puff(S[1]+.3+k*.6,.3,.08)                   # tummy grumbles (soft)
for k in range(6): puff(S[2]+.4+k*.5,.5,.12)                   # steam escaping
thump(S[3]+.35,130,.5); chime(S[3]+.9,.14)                     # lid lands + twist
for k in range(10): blip(S[3]+1.4+k*.3,450+k*35,.06)           # pressure gauge up
for k in range(8): thump(S[4]+.3+k*.25,90,.15)                 # cooker swelling wobble
thump(S[5]+.45,170,.4)                                         # whistle drops on
for k in range(3): whoosh(S[5]+1.2+k*.55,.45,.12)              # steam hiss (soft, lowpassed)
thump(S[6]+.2,110,.3); blip(S[6]+.25,300,.08)                  # stuck
puff(S[6]+1.0,.9,.35); chime(S[6]+1.1,.12)                     # safety valve
for k in range(3): blip(S[7]+1.0+k*.8,700+k*120,.09)           # seeti count 1,2,3
thump(S[8]+.05,160,.45); chime(S[8]+.15,.22); chime(S[8]+.6,.16)
mix=hp(vo,110)*1.0+m*0.3+sfx*.45
from scipy.signal import butter,sosfilt
mix=sosfilt(butter(4,4800,"low",fs=sr,output="sos"),mix).astype(np.float32)
import pyloudnorm as pyln
st=np.stack([mix,mix],1); L_=pyln.Meter(sr).integrated_loudness(st); mix=mix*10**((-15-L_)/20)
mix=np.where(np.abs(mix)>0.6,np.sign(mix)*(0.6+0.12*np.tanh((np.abs(mix)-0.6)/0.12)),mix)
print('LUFS',pyln.Meter(sr).integrated_loudness(np.stack([mix,mix],1)),'peak',20*np.log10(np.abs(mix).max()))
F=np.abs(np.fft.rfft(mix))**2; fr=np.fft.rfftfreq(len(mix),1/sr); print('sub%% %.2f  >4k%% %.2f'%(100*F[fr<120].sum()/F.sum(),100*F[fr>4000].sum()/F.sum()))
sf.write('mix.wav',np.stack([mix,mix],1),sr)
vm=np.abs(lp(np.abs(vo),6))>0.01
print('voice rms %.3f music rms under voice %.3f sfx peak %.3f -> voice/music %.1f dB'%(np.sqrt((vo[vm]**2).mean()),np.sqrt(((m*0.3)[vm]**2).mean()),np.abs(sfx*.45).max(),20*np.log10(np.sqrt((vo[vm]**2).mean())/np.sqrt(((m*0.3)[vm]**2).mean()))))
