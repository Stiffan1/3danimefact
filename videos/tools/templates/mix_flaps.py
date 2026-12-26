# Audio test A (reel 3/3): percussive counting style, music + SFX, no voiceover, 112 BPM, original synthesis
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt
sr=48000; T=22; n=sr*T; t=np.arange(n)/sr
rs=np.random.RandomState(1226)
def add(buf,s,x):
    i=int(round(s*sr))
    if 0<=i<n: buf[i:i+len(x)]+=x[:n-i]
def filt(x,typ,fc,o=2): return sosfilt(butter(o,fc,typ,fs=sr,output='sos'),x).astype(np.float32)
beat=60/112; bar=4*beat
mus=np.zeros(n,np.float32); drum=np.zeros(n,np.float32); sfx=np.zeros(n,np.float32)
SIL=(14.55,15.6)
sil=lambda s: SIL[0]-0.05<=s<SIL[1]
def kick(s,g=1.0):
    tt=np.arange(int(.25*sr))/sr; f=100*np.exp(-tt*6)+55
    add(drum,s,(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt/0.12*2.3)*np.minimum(tt/.003,1)*g).astype(np.float32))
for s in np.arange(0,T,2*beat):
    if not sil(s): kick(s, .55 if s>=18.6 else .8)
pent=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3]
pat=[0,2,4,2,5,4,2,3, 0,2,4,5,7,5,4,2]
def pluck(s,f,g,buf=None):
    tt=np.arange(int(.5*sr))/sr; e=np.exp(-tt/0.15*2.3)*np.minimum(tt/.004,1)
    add(mus if buf is None else buf,s,((np.sin(2*np.pi*f*tt)+.22*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*25))*e*g).astype(np.float32))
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
# warm C chord at the midge reveal
tt=np.arange(int(3.0*sr))/sr; e=np.minimum(tt/.02,1)*np.exp(-tt*1.1)
add(sfx,SIL[1],(sum(np.sin(2*np.pi*f*tt)/(1+j*.3) for j,f in enumerate([130.8,261.6,329.6,392.0,523.3]))*e*.16).astype(np.float32))
# contestants (same as page)
S=[(2.5,2.3),(3.6,4.4),(5,6.4),(35,8.4),(43,10.6),(230,12.8),(1046,15.6)]
cdur=lambda i:1.8 if i==6 else 1.1
scale=[392.0,440.0,493.9,523.3,587.3,659.3,698.5,784.0,880.0,987.8,1046.5,1174.7,1318.5,1396.9,1568.0,1760.0,1975.5,2093.0,2349.3,2637.0]
def blip(s,f,g):
    tt=np.arange(int(.09*sr))/sr; e=np.exp(-tt*55)*np.minimum(tt/.001,1)
    add(sfx,s,((np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2.6*f*tt)*np.exp(-tt*40))*e*g).astype(np.float32))
ticks=[3,3,3,4,4,5,8]; step=0; nblips=0
for i,(v,st) in enumerate(S):
    for k in range(1,ticks[i]+1):
        frac=k/ticks[i]; u=1-np.sqrt(1-frac)   # inverse of u*(2-u): even in value
        blip(st+.25+u*cdur(i),scale[min(step,19)],.22); step+=1; nblips+=1
    step=max(step-1,0)
# woodblock per animal, rising one step each
for j,(v,st) in enumerate(S): blip(st+.05,[440.0,523.3,587.3,659.3,784.0,880.0,1046.5][j],.30)
def whoosh(s,l=.5,g=.25,rev=False):
    x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',1100); env=np.sin(np.pi*np.linspace(0,1,len(x)))**2
    if rev: env=np.linspace(0,1,len(x))**2
    add(sfx,s,x*env*g)
def puff(s,g=.3):
    l=.16; x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',380); e=np.sin(np.pi*np.linspace(0,1,len(x)))**2; add(sfx,s,x*e*g)
def chime(s,g=.12):
    for j,f in enumerate([1046.5,1318.5,1568.0]):
        tt=np.arange(int(.9*sr))/sr; add(sfx,s+j*.05,(np.sin(2*np.pi*f*tt)*np.exp(-tt*6)*g).astype(np.float32))
def thump(s,f=180,g=.35):
    tt=np.arange(int(.3*sr))/sr; add(sfx,s,(np.sin(2*np.pi*f*tt*np.exp(-tt*4))*np.exp(-tt*14)*g).astype(np.float32))
def hum(s0,s1,rate,g):  # gentle flutter: low-passed noise amplitude-modulated at the wingbeat rate (no buzz)
    L=int((s1-s0)*sr); tt=np.arange(L)/sr
    x=filt(rs.randn(L).astype(np.float32),'low',600)*(0.6+0.4*np.sin(2*np.pi*min(rate,45)*tt))
    env=np.minimum(tt/.25,1)*np.clip((s1-s0-tt)/.25,0,1); add(sfx,s0,(x*env*g).astype(np.float32))
def tone(s0,s1,f,g):
    L=int((s1-s0)*sr); tt=np.arange(L)/sr
    x=np.sin(2*np.pi*f*tt)*(0.75+0.25*np.sin(2*np.pi*6*tt)); env=np.minimum(tt/.3,1)*np.clip((s1-s0-tt)/.3,0,1)
    add(sfx,s0,(x*env*g).astype(np.float32))
# slow wings: soft puffs at real rate while on stage
for (v,st),ex in zip(S[:3],[4.05,6.05,8.05]):
    for s in np.arange(st+.3,ex,1/v): puff(s,.5)
hum(8.4,10.1,35,.10); hum(10.6,12.7,43,.11); hum(0,2.1,43,.11); hum(21.0,22.2,43,.11)
tone(12.9,14.4,230,.028); hum(12.9,14.4,45,.06)
tone(15.8,17.6,523.3,.012)
for (v,st) in S: whoosh(st-.12,.45,.16)
for s in [4.05,6.05,8.05,10.05,14.2]: whoosh(s,.4,.12)
whoosh(1.7,.55,.18); whoosh(10.25,.4,.15); whoosh(12.65,.4,.15)
for s in [2.4,6.6,8.9,11.2,13.6,16.5]: thump(s,300,.18)   # bubble pops
chime(17.5,.11)                       # WINNER
thump(18.6,170,.4)                    # sash falls to the floor
pluck(18.7,784.0,.10,sfx); pluck(18.82,987.8,.10,sfx); pluck(18.94,1174.7,.10,sfx)  # punchline
whoosh(20.1,.6,.2); chime(21.0,.09)   # swoop + picks the sash back up
music=filt(filt(mus+drum*.9,'high',45),'low',2800)
sfx=filt(filt(sfx,'high',90),'low',4200)
mix=music*1.0+sfx*2.6
mix*=np.minimum(t/.02,1)*np.clip((T-t)/.15,0,1)
meter=pyln.Meter(sr); lu=meter.integrated_loudness(np.stack([mix,mix],1)); mix=mix*10**((-15-lu)/20)
lim=0.72; k=lim*.8; mix=np.where(np.abs(mix)>k,np.sign(mix)*(k+lim*.2*np.tanh((np.abs(mix)-k)/(lim*.2))),mix)
lu2=meter.integrated_loudness(np.stack([mix,mix],1)); mix*=10**((-15-lu2)/20)
sf.write('mix.wav',np.stack([mix,mix],1).astype(np.float32),sr,subtype='PCM_24')
print('LUFS %.2f peak %.3f'%(meter.integrated_loudness(np.stack([mix,mix],1)),np.abs(mix).max()))
active=np.abs(filt(np.abs(sfx),'low',8))>.004
print('SFX vs music (sfx-active): %.1f dB'%(20*np.log10(np.percentile(np.abs(sfx*2.6)[active],95)/np.percentile(np.abs(music)[active],95))))
X=np.abs(np.fft.rfft(mix))**2; f=np.fft.rfftfreq(len(mix),1/sr); tot=X.sum()
print('sub<120 %.1f%%  120-1k %.1f%%  >4k %.2f%%'%(100*X[f<120].sum()/tot,100*X[(f>=120)&(f<1000)].sum()/tot,100*X[f>4000].sum()/tot))
print('count blips',nblips)
