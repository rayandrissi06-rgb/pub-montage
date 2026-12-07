import numpy as np, glob, os, json
from lib import *
sr=48000; f=np.linspace(0,sr/2,1025)
BANDS=[("grave",80,250),("bas-méd",250,800),("médium",800,2000),("présence",2000,5000),("aigus",5000,10000),("air",10000,16000)]
BM=[(f>=a)&(f<b) for _,a,b in BANDS]
REFZ=[(1121.2,3.6),(1127.4,6.9),(1182.5,2.3),(1216.2,3.0),(1471.2,9.8),(1489.6,7.8),(1562.4,5.9),(1598.3,3.7)]
def prof(P):
    e=10*np.log10(P.sum(0)+1e-14); s=e>np.percentile(e,99)-15; hf=P[f>=4000].sum(0)/(P.sum(0)+1e-14); s&=hf<0.3
    b=np.array([10*np.log10(P[m][:,s].sum(0).mean()) for m in BM]); return b-b[2], s.sum()
r0,n0=prof(np.concatenate([spec(rd(MIC,ss=c,t=d))[1] for c,d in REFZ],1))
old={}
for l in []: 
    p=l.split(); old[p[0]]=[float(p[i]) for i in (3,5,7,9,11)]
print(f"{'pub':26s}"+"".join(f"{b[0]:>9s}" for b in BANDS)+"  | correction voyelles (g bm pr ai air)  | appliquée")
out={}
for V in sorted(glob.glob(f"{J}/videos/s*_*/build/voice_raw.wav")):
    n=V.split('/')[-3]; d,_=prof(spec(rd(V))[1]); d=d-r0
    c=[0 if abs(x)<=1 else float(np.clip(-0.75*x,-hi,lim)) for x,lim,hi in zip(d[[0,1,3,4,5]],[3,3,3,3,2],[3.5,3.5,4.5,4.5,4.5])]; out[n]=(d.tolist(),c)
    print(f"{n[:26]:26s}"+"".join(f"{x:+9.1f}" for x in d)+"  | "+" ".join(f"{x:+.1f}" for x in c)+"  | "+" ".join(f"{x:+.1f}" for x in old.get(n,[])))
json.dump(out,open("corrections_voyelles.json","w"))
