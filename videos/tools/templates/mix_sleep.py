# Audio test A (reel 2/3): percussive counting style, music + SFX, no voiceover, 112 BPM, original synthesis
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt
sr=48000; T=22; n=sr*T; t=np.arange(n)/sr
rs=np.random.RandomState(1225)
def add(buf,s,x):
    i=int(round(s*sr))
    if 0<=i<n: buf[i:i+len(x)]+=x[:n-i]
def filt(x,typ,fc,o=2): return sosfilt(butter(o,fc,typ,fs=sr,output='sos'),x).astype(np.float32)
beat=60/112; bar=4*beat
mus=np.zeros(n,np.float32); drum=np.zeros(n,np.float32); sfx=np.zeros(n,np.float32)
SIL=(13.4,14.0)
sil=lambda s: SIL[0]-0.05<=s<SIL[1]
def kick(s,g=1.0):
    tt=np.arange(int(.25*sr))/sr; f=100*np.exp(-tt*6)+55
    add(drum,s,(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt/0.12*2.3)*np.minimum(tt/.003,1)*g).astype(np.float32))
for s in np.arange(0,T,2*beat):
    if not sil(s): kick(s, .55 if s>=17.0 else .8)
pent=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3]
pat=[0,2,4,2,5,4,2,3, 0,2,4,5,7,5,4,2]
def pluck(s,f,g):
    tt=np.arange(int(.5*sr))/sr; e=np.exp(-tt/0.15*2.3)*np.minimum(tt/.004,1)
    add(mus,s,((np.sin(2*np.pi*f*tt)+.22*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*25))*e*g).astype(np.float32))
for i,s in enumerate(np.arange(0,T,beat/2)):
    if sil(s): continue
    if i%16 in (7,15) and rs.rand()<.5: continue
    pluck(s,pent[pat[i%16]],.15)
prog=[[130.8,196.0,261.6,329.6],[110.0,164.8,220.0,261.6],[87.3,130.8,174.6,220.0],[98.0,146.8,196.0,246.9]]
for k,s in enumerate(np.arange(0,T,bar)):
    ch=prog[k%4]; L=bar+1.0; tt=np.arange(int(L*sr))/sr; e=np.minimum(tt/.6,1)*np.clip((L-tt)/1.0,0,1)
    add(mus,s,(sum(np.sin(2*np.pi*f*tt+j)/(1+j*.4) for j,f in enumerate(ch))*e*.035).astype(np.float32))
m=np.ones(n,np.float32); a,b=int(SIL[0]*sr),int(SIL[1]*sr); fd=int(.06*sr); m[a:b]=0; m[a-fd:a]=np.linspace(1,0,fd)
mus*=m; drum*=m
# warm C chord at the bat reveal
tt=np.arange(int(3.0*sr))/sr; e=np.minimum(tt/.02,1)*np.exp(-tt*1.1)
add(sfx,14.0,(sum(np.sin(2*np.pi*f*tt)/(1+j*.3) for j,f in enumerate([130.8,261.6,329.6,392.0,523.3]))*e*.16).astype(np.float32))
# --- counter replica (same as page) -> one soft rising blip per whole hour crossed
S=[(2.1,0.0),(2.9,2.4),(8.0,4.6),(10.6,6.8),(12.1,9.0),(15.8,11.2),(19.9,14.0)]
def hours(x):
    if x<2.4: return 2.1
    if 13.4<=x<14.0: return 15.8
    i=max(j for j in range(7) if x>=S[j][1]); h,st=S[i]; prev=S[i-1][0]; dur=1.5 if i==6 else 1.1
    u=min(max((x-st-.15)/dur,0),1); return prev+(h-prev)*(u*(2-u) if u<1 else 1)
xs=np.arange(0,20,0.002); hs=np.array([hours(x) for x in xs])
cross=[(xs[k],int(np.floor(hs[k]))) for k in range(1,len(xs)) if np.floor(hs[k])>np.floor(hs[k-1])]
scale=[392.0,440.0,493.9,523.3,587.3,659.3,698.5,784.0,880.0,987.8,1046.5,1174.7,1318.5,1396.9,1568.0,1760.0,1975.5,2093.0,2349.3,2637.0]
def blip(s,f,g):
    tt=np.arange(int(.09*sr))/sr; e=np.exp(-tt*55)*np.minimum(tt/.001,1)
    add(sfx,s,((np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2.6*f*tt)*np.exp(-tt*40))*e*g).astype(np.float32))
for s,hh in cross: blip(s,scale[min(max(hh-3,0),19)],.24)
# woodblock tick per animal, rising one scale step each
for j,(h,st) in enumerate(S[1:]): blip(st+.05,[523.3,587.3,659.3,784.0,880.0,1046.5][j],.32)
def whoosh(s,l=.5,g=.25,rev=False):
    x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',1100); env=np.sin(np.pi*np.linspace(0,1,len(x)))**2
    if rev: env=np.linspace(0,1,len(x))**2
    add(sfx,s,x*env*g)
def snore(s,g=.5):  # soft low-passed puff with a slow swell
    l=.7; x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',450); e=np.sin(np.pi*np.linspace(0,1,len(x)))**1.5; add(sfx,s,x*e*g)
def chime(s,g=.12):
    for j,f in enumerate([1046.5,1318.5,1568.0]):
        tt=np.arange(int(.9*sr))/sr; add(sfx,s+j*.05,(np.sin(2*np.pi*f*tt)*np.exp(-tt*6)*g).astype(np.float32))
def thump(s,f=180,g=.35):
    tt=np.arange(int(.3*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt*np.exp(-tt*4))*np.exp(-tt*14)*g).astype(np.float32))
for h,st in S[1:]:
    whoosh(st-.15,.4,.14); snore(st+.75,.55)
for h,st in S[1:6]: thump(st+.95,260,.22)   # elephant bubble pop
thump(14.95,260,.22)
chime(15.5,.11)                 # WINNER
pluck(17.0,784.0,.10); pluck(17.12,987.8,.10)  # bat peeks
snore(18.1,.6); chime(18.15,.10)               # back to sleep + punchline
whoosh(20.0,1.0,.25,rev=True)
music=filt(filt(mus+drum*.9,'high',45),'low',2800)
sfx=filt(filt(sfx,'high',90),'low',4200)
mix=music*1.0+sfx*1.6
mix*=np.minimum(t/.02,1)*np.clip((T-t)/.15,0,1)
meter=pyln.Meter(sr); lu=meter.integrated_loudness(np.stack([mix,mix],1)); mix=mix*10**((-15-lu)/20)
lim=0.72; k=lim*.8; mix=np.where(np.abs(mix)>k,np.sign(mix)*(k+lim*.2*np.tanh((np.abs(mix)-k)/(lim*.2))),mix)
lu2=meter.integrated_loudness(np.stack([mix,mix],1)); mix*=10**((-15-lu2)/20)
sf.write('mix.wav',np.stack([mix,mix],1).astype(np.float32),sr,subtype='PCM_24')
print('LUFS %.2f peak %.3f'%(meter.integrated_loudness(np.stack([mix,mix],1)),np.abs(mix).max()))
active=np.abs(filt(np.abs(sfx),'low',8))>.004
print('SFX vs music (sfx-active): %.1f dB'%(20*np.log10(np.percentile(np.abs(sfx*1.6)[active],95)/np.percentile(np.abs(music)[active],95))))
X=np.abs(np.fft.rfft(mix))**2; f=np.fft.rfftfreq(len(mix),1/sr); tot=X.sum()
print('sub<120 %.1f%%  120-1k %.1f%%  >4k %.2f%%'%(100*X[f<120].sum()/tot,100*X[(f>=120)&(f<1000)].sum()/tot,100*X[f>4000].sum()/tot))
print('hour blips',len(cross))
