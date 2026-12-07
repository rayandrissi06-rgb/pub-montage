import numpy as np, subprocess
from scipy.signal import fftconvolve, csd, welch
from lib import *
sr=48000
MUS=f"{J}/musique/REF_Le Monde - Richard Carter.wav"
mu=rd(MUS,sr=sr)
def ecrire(x,p): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-c:a","pcm_f32le",p],input=x.astype("<f4").tobytes(),check=True)
for nom,REF,o in [("p5",REF5,14.694),("p7",REF7,12.688)]:
    r=rd(REF,sr=sr)
    a=r[2*sr:30*sr]; a=a-a.mean(); base=int((o+2)*sr)
    seg=mu[base-2000:base+len(a)+2000]
    c=fftconvolve(seg,a[::-1],mode="valid"); k=int(np.argmax(c)); off=(base-2000+k)-2*sr
    m=mu[off:off+len(r)]; m=np.pad(m,(0,len(r)-len(m)))
    # filtre de Wiener musique -> réf (la voix n'est pas corrélée à la musique)
    N=8192
    f,Smm=welch(m,sr,nperseg=N); _,Srm=csd(m,r,sr,nperseg=N)
    Hf=np.conj(Srm)/(Smm+1e-12)   # csd(x,y)=conj(X)Y -> H = Sxy/Sxx
    Hf=Srm/(Smm+1e-12)
    h=np.fft.irfft(Hf,N); h=np.roll(h,N//2)*np.hanning(N)
    me=fftconvolve(m,h,mode="full")[N//2:N//2+len(r)]
    v=r-me
    ecrire(v,f"voix_ref_{nom}.wav"); ecrire(me,f"musique_ref_{nom}.wav")
    g=20*np.log10(np.abs(Hf[(f>100)&(f<8000)]).mean())
    # contrôle : dernières 0,8 s (écran de fin, musique seule ?)
    t=lambda x,a,b:10*np.log10(np.mean(x[int(a*sr):int(b*sr)]**2)+1e-14)
    L=len(r)/sr
    print(f"{nom}: décalage musique {off/sr:.4f} s, gain moyen {g:.1f} dB ; fin {L-0.8:.1f}-{L:.1f} s : réf {t(r,L-0.8,L-0.05):.1f} dB -> résidu {t(v,L-0.8,L-0.05):.1f} dB ; ensemble réf {t(r,0,L):.1f} / voix {t(v,0,L):.1f} / musique {t(me,0,L):.1f}")
