import numpy as np, glob, os, subprocess
from lib import *
sr=48000; f=np.linspace(0,sr/2,1025)
BANDS=[("grave",80,250),("bas-méd",250,800),("médium",800,2000),("présence",2000,5000),("aigus",5000,10000),("air",10000,16000)]
BM=[(f>=a)&(f<b) for _,a,b in BANDS]
REFZ=[(1121.2,3.6),(1127.4,6.9),(1182.5,2.3),(1216.2,3.0),(1471.2,9.8),(1489.6,7.8),(1562.4,5.9),(1598.3,3.7)]
chain="".join(l.strip() for l in open(f"{J}/voix_chaine.txt") if l.strip() and not l.startswith("#"))
def prof(raw,pro):
    L=min(raw.shape[1],pro.shape[1]); raw,pro=raw[:,:L],pro[:,:L]
    e=10*np.log10(raw.sum(0)+1e-14); s=e>np.percentile(e,99)-15
    hf=raw[f>=4000].sum(0)/(raw.sum(0)+1e-14); s&=hf<0.3          # voyelles seulement (pas de sifflantes)
    b=np.array([10*np.log10(pro[m][:,s].sum(0).mean()) for m in BM]); return b-b[2]
R=[];P=[]
for c,d in REFZ:
    r=rd(MIC,ss=c-3,t=d+3)[3*sr:]
    p=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(c-3),"-t",str(d+3),"-i",MIC,"-af",chain,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)[3*sr:]
    _,a=spec(r); _,b=spec(p); L=min(a.shape[1],b.shape[1]); R.append(a[:,:L]); P.append(b[:,:L])
cib=prof(np.concatenate(R,1),np.concatenate(P,1))
if __name__=="__main__": print(f"{"(voyelles choisies sur le brut)":34s}"+"".join(f"{b[0]:>9s}" for b in BANDS))
for V in sorted(glob.glob(f"{J}/videos/s*_*/assets/voice.wav")):
    D=os.path.dirname(os.path.dirname(V)); n=os.path.basename(D)
    for nom,fic in [("05/11",f"{D}/build/voice_chaine_0511.wav"),("v3",V)]:
        if nom=="v3" and os.path.getmtime(V)<os.path.getmtime(f"{J}/voix_chaine.txt"): continue
        if not os.path.exists(fic): continue
        _,a=spec(rd(f"{D}/build/voice_raw.wav")); _,b=spec(rd(fic)); d=prof(a,b)-cib
        print(f"{n[:26]:26s} {nom:6s}"+"".join(f"{x:+9.1f}" for x in d)+("   <-- à revoir" if nom=="v3" and np.max(np.abs(d[[1,3,4]]))>2 else ""))
