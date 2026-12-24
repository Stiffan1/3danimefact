# Audio test A: percussive counting style, music + SFX, no voiceover, 112 BPM, original synthesis
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
sr=48000; T=20; n=sr*T; t=np.arange(n)/sr
rs=np.random.RandomState(24)
def add(buf,s,x):
    i=int(round(s*sr))
    if 0<=i<n: buf[i:i+len(x)]+=x[:n-i]
def filt(x,typ,fc,o=2): return sosfilt(butter(o,fc,typ,fs=sr,output='sos'),x).astype(np.float32)
beat=60/112; bar=4*beat
mus=np.zeros(n,np.float32); drum=np.zeros(n,np.float32); sfx=np.zeros(n,np.float32)
def silent(s): return 12.3<=s<12.95
# soft sine kick on beats 1 and 3
def kick(s,g=1.0):
    tt=np.arange(int(.25*sr))/sr; f=100*np.exp(-tt*6)+55
    add(drum,s,(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt/0.12*2.3)*np.minimum(tt/.003,1)*g).astype(np.float32))
for s in np.arange(0,T,2*beat):
    if not silent(s) and not (12.95<=s<13.6): kick(s, .55 if s>=15.4 else .8)
# marimba-like plucks: sine + 4th harmonic, 150 ms decay, C major pentatonic pattern
pent=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3]
pat=[0,2,4,2,5,4,2,3, 0,2,4,5,7,5,4,2]
def pluck(s,f,g):
    tt=np.arange(int(.5*sr))/sr; e=np.exp(-tt/0.15*2.3)*np.minimum(tt/.004,1)
    add(mus,s,((np.sin(2*np.pi*f*tt)+.22*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*25))*e*g).astype(np.float32))
for i,s in enumerate(np.arange(0,T,beat/2)):
    if silent(s) or 12.95<=s<13.5: continue
    if i%16 in (7,15) and rs.rand()<.5: continue
    pluck(s,pent[pat[i%16]],.16)
# warm pad bed: C - Am - F - G per bar
prog=[[130.8,196.0,261.6,329.6],[110.0,164.8,220.0,261.6],[87.3,130.8,174.6,220.0],[98.0,146.8,196.0,246.9]]
for k,s in enumerate(np.arange(0,T,bar)):
    ch=prog[k%4]; L=bar+1.0; tt=np.arange(int(L*sr))/sr; e=np.minimum(tt/.6,1)*np.clip((L-tt)/1.0,0,1)
    x=sum(np.sin(2*np.pi*f*tt+j)/(1+j*.4) for j,f in enumerate(ch))
    add(mus,s,(x*e*.035).astype(np.float32))
# half-bar silence 12.3-12.95
m=np.ones(n,np.float32); a,b=int(12.3*sr),int(12.95*sr); fade=int(.06*sr)
m[a:b]=0; m[a-fade:a]=np.linspace(1,0,fade); mus*=m; drum*=m
# warm C chord at the reveal
tt=np.arange(int(3.0*sr))/sr; e=np.minimum(tt/.02,1)*np.exp(-tt*1.1)
add(sfx,12.95,(sum(np.sin(2*np.pi*f*tt)/(1+j*.3) for j,f in enumerate([130.8,261.6,329.6,392.0,523.3]))*e*.16).astype(np.float32))
# woodblock tick per doubling, rising a C-major scale step each time
scale=[392.0,440.0,493.9,523.3,587.3,659.3,698.5,784.0,880.0,987.8,1046.5,1174.7,1318.5,1396.9,1568.0,1760.0,1975.5]
ticks=[1.6+.24*j for j in range(1,11)]+[5.3+.275*j for j in range(1,5)]+[8.7,9.0,10.9]
for f,s in zip(scale,ticks):
    tt=np.arange(int(.09*sr))/sr; e=np.exp(-tt*55)*np.minimum(tt/.001,1)
    add(sfx,s,((np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2.6*f*tt)*np.exp(-tt*40))*e*.30).astype(np.float32))
# gentle extras
def whoosh(s,l=.5,g=.25,rev=False):
    x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',1100); env=np.sin(np.pi*np.linspace(0,1,len(x)))**2
    if rev: env=np.linspace(0,1,len(x))**2
    add(sfx,s,x*env*g)
def puff(s,l=.6,g=.6):
    x=filt(rs.randn(int(l*sr)).astype(np.float32),'low',600)*np.exp(-np.arange(int(l*sr))/sr*6); add(sfx,s,x*g)
def chime(s,g=.12):
    for j,f in enumerate([1046.5,1318.5,1568.0]):
        tt=np.arange(int(.9*sr))/sr; add(sfx,s+j*.05,(np.sin(2*np.pi*f*tt)*np.exp(-tt*6)*g).astype(np.float32))
def step(s,g=.10):
    tt=np.arange(int(.07*sr))/sr; add(sfx,s,(np.sin(2*np.pi*700*tt)*np.exp(-tt*70)*g).astype(np.float32))
whoosh(12.95,.5,.18); chime(13.1,.10)
for s in np.arange(15.5,17.4,.22): step(s,.07)
chime(15.9,.06)
whoosh(16.45,.8,.30); puff(17.25,.6,.55); chime(17.35,.12)
whoosh(18.95,.65,.25,rev=True)
music=filt(filt(mus+drum*.9,'high',45),'low',2800)
sfx=filt(filt(sfx,'high',90),'low',4200)
mix=music*1.0+sfx*2.0
mix*=np.minimum(t/.02,1)*np.clip((T-t)/.15,0,1)
import pyloudnorm as pyln
meter=pyln.Meter(sr); st=np.stack([mix,mix],1); lu=meter.integrated_loudness(st); mix=mix*10**((-15-lu)/20)
lim=0.72; k=lim*.8; mix=np.where(np.abs(mix)>k,np.sign(mix)*(k+lim*.2*np.tanh((np.abs(mix)-k)/(lim*.2))),mix)
lu2=meter.integrated_loudness(np.stack([mix,mix],1)); mix*=10**((-15-lu2)/20)
sf.write('mix.wav',np.stack([mix,mix],1).astype(np.float32),sr,subtype='PCM_24')
# measurements
g=10**((-15-lu)/20)
rm=lambda x:np.sqrt((x**2).mean())
print('LUFS %.2f peak %.3f'%(meter.integrated_loudness(np.stack([mix,mix],1)),np.abs(mix).max()))
active=np.abs(filt(np.abs(sfx),'low',8))>.004
print('SFX vs music (sfx-active): %.1f dB'%(20*np.log10(np.percentile(np.abs(sfx*2.0)[active],95)/np.percentile(np.abs(music)[active],95))))
X=np.abs(np.fft.rfft(mix))**2; f=np.fft.rfftfreq(len(mix),1/sr); tot=X.sum()
print('sub<120 %.1f%%  120-1k %.1f%%  >4k %.2f%%'%(100*X[f<120].sum()/tot,100*X[(f>=120)&(f<1000)].sum()/tot,100*X[f>4000].sum()/tot))
