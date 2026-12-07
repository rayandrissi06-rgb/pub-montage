import numpy as np, json, glob, os
from lib import *
sr=48000; f=np.linspace(0,sr/2,1025)
BANDS=[("grave",80,250),("bas-méd",250,800),("médium",800,2000),("présence",2000,5000),("aigus",5000,10000),("air",10000,16000)]
BM=[(f>=a)&(f<b) for _,a,b in BANDS]
def prof(chunks):
    S=[]
    for c,d in chunks:
        x=rd(MIC,ss=c,t=d); _,P=spec(x); S.append(P)
    P=np.concatenate(S,1); e=10*np.log10(P.sum(0)+1e-14); v=P[:,e>np.percentile(e,99)-15]
    b=np.array([10*np.log10(v[m].sum(0).mean()) for m in BM]); return b-b[2], v.shape[1]
REFZ=[(1121.2,3.6),(1127.4,6.9),(1182.5,2.3),(1216.2,3.0),(1471.2,9.8),(1489.6,7.8),(1562.4,5.9),(1598.3,3.7)]
r0,n0=prof(REFZ); print("zone de calage (scripts 5 et 7) :", " ".join(f"{x:+.1f}" for x in r0), n0)
print(f"{'pub':34s}"+"".join(f"{b[0]:>9s}" for b in BANDS))
for V in sorted(glob.glob(f"{J}/videos/s*_*/edl.json")):
    e=json.load(open(V)); ch=[(s["in"],s["frames"]/e["fps"]) for s in e["segments"]]
    p,n=prof(ch); d=p-r0
    print(f"{os.path.basename(os.path.dirname(V)):34s}"+"".join(f"{x:+9.1f}" for x in d)+("   <-- écart" if np.max(np.abs(d[[0,1,3,4]]))>1.5 else ""))
