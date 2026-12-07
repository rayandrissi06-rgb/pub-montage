import numpy as np, glob, os, subprocess
from lib import *
sr=48000; f=np.linspace(0,sr/2,1025)
BANDS=[("grave",80,250),("bas-méd",250,800),("médium",800,2000),("présence",2000,5000),("aigus",5000,10000),("air",10000,16000)]
BM=[(f>=a)&(f<b) for _,a,b in BANDS]
def prof(P):
    e=10*np.log10(P.sum(0)+1e-14); s=e>np.percentile(e,99)-12; hf=P[f>=4000].sum(0)/(P.sum(0)+1e-14); s&=hf<0.3
    b=np.array([10*np.log10(P[m][:,s].sum(0).mean()) for m in BM]); return b-b[2]
refs=[prof(spec(rd(f"voix_ref_{k}.wav"))[1]) for k in ("p5","p7")]
r=np.mean(refs,0)
print("voix isolée réf p5 vs p7 :", " ".join(f"{x:+.1f}" for x in refs[0]-refs[1]), "(dispersion entre deux textes)")
print(f"{'nous - réf (voyelles)':26s}"+"".join(f"{b[0]:>9s}" for b in BANDS))
rows=[]
for D in sorted(glob.glob(f"{J}/videos/s*_*")):
    n=os.path.basename(D); fc=f"{D}/voix_chaine.txt" if os.path.exists(f"{D}/voix_chaine.txt") else f"{J}/voix_chaine.txt"
    ch="".join(l.strip() for l in open(fc) if l.strip() and not l.startswith("#"))
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{D}/build/voice_raw.wav","-af",ch,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    d=prof(spec(x)[1])-r
    o=f"{D}/build/voice_chaine_0511.wav" if os.path.exists(f"{D}/build/voice_chaine_0511.wav") else f"{D}/assets/voice.wav"
    do=prof(spec(rd(o))[1])-r; rows.append((d,do))
    print(f"{n[:26]:26s}"+"".join(f"{v:+9.1f}" for v in d)+f"   (05/11 : {' '.join(f'{v:+.1f}' for v in do)})")
d=np.array([a for a,b in rows]); do=np.array([b for a,b in rows])
print(f"{'moyenne v3':26s}"+"".join(f"{v:+9.1f}" for v in d.mean(0))+f"   écart moyen absolu {np.abs(d[:,[0,1,3,4,5]]).mean():.2f} dB")
print(f"{'moyenne 05/11':26s}"+"".join(f"{v:+9.1f}" for v in do.mean(0))+f"   écart moyen absolu {np.abs(do[:,[0,1,3,4,5]]).mean():.2f} dB")
