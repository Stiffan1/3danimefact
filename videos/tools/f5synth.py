import os,sys,json,time
os.environ['HF_HUB_DISABLE_XET']='1'
import torch,numpy as np,soundfile as sf,torchaudio
def _ld(p,*a,**k):
    x,sr=sf.read(p,dtype='float32',always_2d=True);return torch.from_numpy(x.T.copy()),sr
torchaudio.load=_ld
from safetensors.torch import load_file
from f5_tts.infer.utils_infer import load_model,load_vocoder,preprocess_ref_audio_text,infer_process
from f5_tts.model import DiT
D='/home/claude/tts/indicf5'
torch.set_num_threads(2)
voc=load_vocoder(vocoder_name='vocos',is_local=False,device='cpu')
em=load_model(DiT,dict(dim=1024,depth=22,heads=16,ff_mult=2,text_dim=512,conv_layers=4),mel_spec_type='vocos',vocab_file=D+'/checkpoints/vocab.txt',device='cpu')
sd=load_file(D+'/model.safetensors')
e={k.replace('ema_model._orig_mod.',''):v for k,v in sd.items() if k.startswith('ema_model.')}
v={k.replace('vocoder._orig_mod.',''):v for k,v in sd.items() if k.startswith('vocoder.')}
print(em.load_state_dict(e,strict=False));print(voc.load_state_dict(v,strict=False))
REF=os.environ.get('REF',D+'/prompts/PAN_F_HAPPY_00001.wav')
RT=os.environ.get('RT',"ਭਹੰਪੀ ਵਿੱਚ ਸਮਾਰਕਾਂ ਦੇ ਭਵਨ ਨਿਰਮਾਣ ਕਲਾ ਦੇ ਵੇਰਵੇ ਗੁੰਝਲਦਾਰ ਅਤੇ ਹੈਰਾਨ ਕਰਨ ਵਾਲੇ ਹਨ, ਜੋ ਮੈਨੂੰ ਖੁਸ਼ ਕਰਦੇ  ਹਨ।")
ra,rt=preprocess_ref_audio_text(REF,RT)
L=json.load(open(sys.argv[1]));out=sys.argv[2];SP=float(os.environ.get('SPEED','1.0'));NFE=int(os.environ.get('NFE','32'))
os.makedirs(out,exist_ok=True)
for i,s in enumerate(L):
    t0=time.time();a,sr,_=infer_process(ra,rt,s,em,voc,mel_spec_type='vocos',speed=SP,nfe_step=NFE,device='cpu',show_info=lambda *x:None)
    sf.write(f'{out}/l{i}.wav',np.asarray(a,dtype=np.float32),sr);print(i,round(len(a)/sr,2),'s gen',round(time.time()-t0,1),flush=True)
