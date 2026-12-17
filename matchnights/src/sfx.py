import numpy as np, wave, subprocess
sr=48000; N=int(15.75*sr); fps=24; rng=np.random.default_rng(5)
mix=np.zeros((N,2)); T=lambda f:f/fps
def add(sig,t,g=1,pan=0):
    i=int(t*sr); n=min(len(sig),N-i)
    if n<=0: return
    mix[i:i+n,0]+=sig[:n]*g*np.sqrt((1-pan)/2)*1.2; mix[i:i+n,1]+=sig[:n]*g*np.sqrt((1+pan)/2)*1.2
tt=lambda d:np.arange(int(d*sr))/sr
from scipy.signal import butter,sosfilt
def bp(x,a,b): return sosfilt(butter(3,[a,b],'band',fs=sr,output='sos'),x)
def thud(f0=95,d=.35): t=tt(d); return np.sin(2*np.pi*(f0*t+30*(1-np.exp(-t*25))/25*2))*np.exp(-t*13)+.25*bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*45)
def jump(d=.34,up=True): t=tt(d); f=260+(520 if up else -120)*(t/d)**.8; return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*t/d)**.7*.5
def pop(f=620): t=tt(.11); return np.sin(2*np.pi*np.cumsum(f*(1+1.3*np.exp(-t*60)))/sr)*np.exp(-t*38)
def whoosh(d=.45,a=300,b=2600): t=tt(d); x=rng.normal(size=len(t)); return bp(x,a,b)*np.sin(np.pi*t/d)**2
def kick(): t=tt(.12); return thud(150,.12)+.6*bp(rng.normal(size=len(t)),900,5000)*np.exp(-t*90)
def bell(f): t=tt(.6); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6))*np.exp(-t*7)
def crowd(d=2.6):
    t=tt(d); x=np.zeros(len(t))
    for k in range(26):
        f=rng.uniform(220,620); vib=1+.03*np.sin(2*np.pi*rng.uniform(3,6)*t+rng.uniform(0,6)); ph=np.cumsum(f*vib*(1+.12*np.minimum(t/.4,1)))/sr; v=np.sign(np.sin(2*np.pi*ph))*.5+np.sin(2*np.pi*ph); o=rng.uniform(0,.18); x+=bp(v,500,1500)*np.clip((t-o)/.12,0,1)
    x+=3.2*bp(rng.normal(size=len(t)),700,3800); return x/np.abs(x).max()*np.clip(t/.1,0,1)*np.clip((d-t)/1.4,0,1)**1.2
for a,b in((50,62),(96,108),(140,152)): add(jump(),T(a),.35); add(thud(),T(b),.8)
for f in(194,206,218): add(jump(.28),T(f),.22); add(thud(110,.25),T(f+11),.4)
for k,f in enumerate((66,71,76,79,82,84)): add(pop(480+70*k),T(f+3),.4,(-.5,.5)[k%2])
for k,f in enumerate((74,78,80,88)): add(pop(880+60*k),T(f+3),.22,(-.5,.2,-.4,.5)[k])
add(whoosh(.5,200,1800),T(102),.5); add(thud(60,.6),T(112),1.0); add(thud(75,.3),T(118),.35)
for k in range(10): add(bell(1180*2**([0,2,4,7,9,12,14,16,19,21][k]/12)/1.5),T(153)+k*.045,.07,(k-4.5)/6)
for f in(140,156,168,180): add(kick(),T(f),.25)
add(crowd(),T(192),.55); add(whoosh(.5),T(246),.6); add(jump(.4),T(246),.35)
CUT=255/24; EP=10.22
m=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','/home/claude/proda-media/tools/lama/music/PRODA_Andalus_02_Reels_15s.mp3','-ac','2','-ar',str(sr),'-f','f32le','-']),np.float32).reshape(-1,2).astype(float)
e=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(EP),'-i','/home/claude/proda-media/dal/dal_ep6_furniture_9x16.mp4','-ac','2','-ar',str(sr),'-f','f32le','-']),np.float32).reshape(-1,2).astype(float)
rms=lambda x:np.sqrt((x**2).mean()); print('rms music',rms(m[:sr*10]),'ep end',rms(e),len(e)/sr)
n=int(CUT*sr); g=np.ones(n+int(.25*sr)); g[-int(.6*sr):]=np.linspace(1,0,int(.6*sr))**1.5; L=len(g); mus=m[:L]*g[:,None]*(.115/rms(m[:sr*10]))
out=mix*.34; out[:L]+=mus; k=min(len(e),N-n); fi=np.clip(np.arange(k)/(.04*sr),0,1)[:,None]; out[n:n+k]+=e[:k]*fi*(.12/max(rms(e),1e-6))*.9
end=n+k; out=out[:end]; pk=np.abs(out).max(); out=np.tanh(out*1.05)
w=wave.open('/home/claude/w/out/dal_audio_raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(out,-1,1)*32000).astype('<i2').tobytes()); w.close(); print('len',end/sr,'peak',pk)
