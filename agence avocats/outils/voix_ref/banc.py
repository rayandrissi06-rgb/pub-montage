"""banc d'essai : chaîne candidate vs voix isolée de la réf (mêmes phrases). usage: banc.py <fichier_chaine|actuelle> [--brut]"""
import numpy as np, subprocess, sys, os
from lib import *
sr=48000
PAIRS=[("p5",0.0,2.8,1121.2,1124.8),("p5",5.3,9.9,1127.4,1134.3),("p5",15.5,17.2,1182.5,1184.8),("p5",25.4,28.0,1216.2,1219.2),
       ("p7",1.5,8.4,1471.2,1481.0),("p7",10.5,16.0,1489.6,1497.4),("p7",18.0,22.5,1562.4,1568.3),("p7",24.0,27.0,1598.3,1602.0)]
BANDS=[("grave",80,250),("bas-méd",250,800),("médium",800,2000),("présence",2000,5000),("aigus",5000,10000),("air",10000,16000)]
f=np.linspace(0,sr/2,1025); BM=[(f>=a)&(f<b) for _,a,b in BANDS]; fb=mel_fb(sr,2048)
VREF={k:rd(f"voix_ref_{k}.wav") for k in ("p5","p7")}
def proc(chain,c,d,tempo=1.09):
    af=(chain+"," if chain else "")+f"atempo={tempo}"
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(c-3),"-t",str(d-c+3),"-i",MIC,"-af",af,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    return x[int(3/tempo*sr):]
def evalue(chain, verbose=True):
    rows={"voyelles":[],"moyens":[],"faibles":[],"sifflantes":[]}; lv_ref=[]; lv_nous=[]; pauses=[]
    raws=[];
    for k,a,b,c,d in PAIRS:
        v=VREF[k][int(a*sr):int(b*sr)]; n=proc(chain,c,d); w=proc("",c,d)
        _,V=spec(v); _,N=spec(n); _,W=spec(w); L=min(N.shape[1],W.shape[1]); N=N[:,:L]; W=W[:,:L]
        lv=np.log(fb@V+1e-10).T; ln=np.log(fb@N+1e-10).T; lv-=lv.mean(1,keepdims=True); ln-=ln.mean(1,keepdims=True)
        p=np.array(dtw(lv,ln)); raws.append((V,N,W,p))
    wmax=max(10*np.log10(W.sum(0).max()) for V,N,W,p in raws)
    for V,N,W,p in raws:
        ew=10*np.log10(W.sum(0)+1e-14)-wmax; hf=W[f>=4000].sum(0)/(W.sum(0)+1e-14)
        for i,j in p:
            d=[10*np.log10(V[m,i].sum()+1e-14)-10*np.log10(N[m,j].sum()+1e-14) for m in BM]
            if hf[j]>0.5 and ew[j]>-40: rows["sifflantes"].append(d)
            elif ew[j]>-12: rows["voyelles"].append(d)
            elif ew[j]>-25: rows["moyens"].append(d)
            elif ew[j]>-40: rows["faibles"].append(d)
        lv_ref+=list(10*np.log10(V.sum(0)+1e-14)); lv_nous+=list(10*np.log10(N.sum(0)+1e-14))
    z=np.median(np.array(rows["voyelles"])[:,2]); out={}
    if verbose:
        print("écart RÉF - NOUS (dB) ; 0 = voyelles médium")
        print(" "*12+"".join(f"{b[0]:>10s}" for b in BANDS))
    for t,v in rows.items():
        med=np.median(np.array(v)-z,0); out[t]=med
        if verbose: print(f"{t:12s}"+"".join(f"{x:+10.1f}" for x in med)+f"   n={len(v)}")
    # dynamique : écart entre P95 et P30/P10 des trames de parole
    def dyn(x):
        x=np.array(x); x=x[x>np.percentile(x,99)-45]; return np.percentile(x,95)-np.percentile(x,50), np.percentile(x,95)-np.percentile(x,20)
    dr,dn=dyn(lv_ref),dyn(lv_nous); out["dyn"]=(dr,dn)
    if verbose: print(f"dynamique (P95-P50 / P95-P20) : réf {dr[0]:.1f} / {dr[1]:.1f} dB ; nous {dn[0]:.1f} / {dn[1]:.1f} dB")
    w={"voyelles":[0.5,1,0,1,1,0.5],"moyens":[0.5,1,1,1,1,0.5],"faibles":[0.3,1,1,1,0.5,0.3],"sifflantes":[0,0,0,1,1,0.5]}
    sc=sum(np.sum(np.array(w[t])*np.abs(out[t]))/sum(w[t]) for t in w)/4 + 0.5*abs(dr[0]-dn[0])+0.3*abs(dr[1]-dn[1])
    if verbose: print(f"score (plus bas = plus proche de la réf) : {sc:.2f}")
    return sc,out
if __name__=="__main__":
    a=sys.argv[1]
    chain="".join(l.strip() for l in open(f"{J}/voix_chaine.txt") if l.strip() and not l.startswith("#")) if a=="actuelle" else ("" if a=="brut" else open(a).read().strip())
    evalue(chain)
