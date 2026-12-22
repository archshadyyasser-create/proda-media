"""Which pronunciation did Lama actually say? (added 22 Dec 2026 after Shady heard «شركتك» said wrong: sharkatak instead of sharikatak)
usage: python3 say_check.py clip.mp4 "<romanized words before the word>" <correct> <wrong1> <wrong2> ...
Prints the CTC alignment log-probability of the whole line with each variant of the word. The highest score is what was spoken.
The correct variant must win; if a wrong one wins by more than ~2 points, regenerate the shot."""
import sys, subprocess, numpy as np, torch
from transformers import AutoModelForCTC, AutoTokenizer
m='MahmoudAshraf/mms-300m-1130-forced-aligner'
tok=AutoTokenizer.from_pretrained(m).get_vocab(); net=AutoModelForCTC.from_pretrained(m).eval()
clip=sys.argv[1]; prefix=sys.argv[2]; variants=sys.argv[3:]
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',clip,'-ac','1','-ar','16000','-f','s16le','-']),np.int16).astype(np.float32)/32768
a=np.concatenate([np.zeros(8000,np.float32),a,np.zeros(8000,np.float32)])
x=torch.tensor((a-a.mean())/(a.std()+1e-7))[None]
with torch.no_grad(): lp=torch.log_softmax(net(x).logits[0],-1).numpy()
def score(text):
    ids=[tok[c] for c in text.lower() if c in tok and c!=' ']; T=len(lp); S=2*len(ids)+1
    lab=[0]*S; lab[1::2]=ids; V=np.full((T,S),-1e9); V[0,0]=lp[0,0]; V[0,1]=lp[0,lab[1]]
    for t in range(1,T):
        prev=V[t-1]; c1=np.concatenate([[-1e9],prev[:-1]]); c2=np.concatenate([[-1e9,-1e9],prev[:-2]])
        ok2=np.array([s>1 and lab[s]!=0 and lab[s]!=lab[s-2] for s in range(S)])
        V[t]=np.maximum(np.maximum(prev,c1),np.where(ok2,c2,-1e9))+lp[t,lab]
    return max(V[-1,S-1],V[-1,S-2])
base=None
for v in variants:
    s=score(prefix+' '+v); print(f'{v:14s} {s:9.2f}')
