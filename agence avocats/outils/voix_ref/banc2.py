"""banc rapide : alignement calculé une fois sur le micro brut accéléré ; chaque chaîne = 8 passes ffmpeg."""
import numpy as np, subprocess, sys, json, itertools, time
from lib import *
from banc import PAIRS, BANDS, BM, fb, VREF, proc, f
sr=48000
CACHE=[]
for k,a,b,c,d in PAIRS:
    v=VREF[k][int(a*sr):int(b*sr)]; w=proc("",c,d); _,V=spec(v); _,W=spec(w)
    lv=np.log(fb@V+1e-10).T; lw=np.log(fb@W+1e-10).T; lv-=lv.mean(1,keepdims=True); lw-=lw.mean(1,keepdims=True)
    CACHE.append((V,W,np.array(dtw(lv,lw)),c,d))
wmax=max(10*np.log10(W.sum(0).max()) for V,W,p,c,d in CACHE)
VB=[np.array([10*np.log10(V[m].sum(0)+1e-14) for m in BM]) for V,W,p,c,d in CACHE]
lvr=np.concatenate([10*np.log10(V.sum(0)+1e-14) for V,W,p,c,d in CACHE])
def dyn(x):
    x=np.array(x); return np.array([np.percentile(x,95)-np.percentile(x,50), np.percentile(x,95)-np.percentile(x,20)])
CV={id(V):V.sum(0) for V,W,p,c,d in CACHE}
WT={"voyelles":[0.5,1,0,1,1,0.5],"moyens":[0.5,1,1,1,1,0.5],"faibles":[0.3,1,1,1,0.5,0.3],"sifflantes":[0,0,0,1,1,0.5]}
def evalue(chain, verbose=False):
    rows={t:[] for t in WT}; lvn=[]; lvr_al=[]
    for (V,W,p,c,d),vb in zip(CACHE,VB):
        n=proc(chain,c,d); _,N=spec(n); L=min(N.shape[1],W.shape[1]); N=N[:,:L]
        nb=np.array([10*np.log10(N[m].sum(0)+1e-14) for m in BM])
        ew=10*np.log10(W.sum(0)+1e-14)-wmax; hf=W[f>=4000].sum(0)/(W.sum(0)+1e-14)
        for i,j in p:
            if j>=L: continue
            dd=vb[:,i]-nb[:,j]
            if hf[j]>0.5 and ew[j]>-40: rows["sifflantes"].append(dd)
            elif ew[j]>-12: rows["voyelles"].append(dd)
            elif ew[j]>-25: rows["moyens"].append(dd)
            elif ew[j]>-40: rows["faibles"].append(dd)
        en=10*np.log10(N.sum(0)+1e-14); ev=10*np.log10(CV[id(V)]+1e-14); seen=set()
        for i,j in p:
            if j<L and ew[j]>-45 and j not in seen: seen.add(j); lvn.append(en[j]); lvr_al.append(ev[i])
    z=np.median(np.array(rows["voyelles"])[:,2]); out={t:np.median(np.array(v)-z,0) for t,v in rows.items()}
    DN=dyn(lvn); DR=dyn(lvr_al)
    sc=sum(np.sum(np.array(WT[t])*np.abs(out[t]))/sum(WT[t]) for t in WT)/4 + 0.5*abs(DR[0]-DN[0])+0.3*abs(DR[1]-DN[1])
    if verbose:
        print(" "*12+"".join(f"{b[0]:>10s}" for b in BANDS))
        for t in WT: print(f"{t:12s}"+"".join(f"{x:+10.1f}" for x in out[t]))
        print(f"dynamique P95-P50 / P95-P20 : réf {DR[0]:.1f} / {DR[1]:.1f} ; nous {DN[0]:.1f} / {DN[1]:.1f}   score {sc:.2f}")
    return sc,out,(DN,DR)
