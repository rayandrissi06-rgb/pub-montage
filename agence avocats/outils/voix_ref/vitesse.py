import numpy as np, sys
from lib import *
sr=48000
# phrase 1 de la réf 5 : ref 0-2.8 ; micro autour 1121.2-1124.6
pairs=[(0.0,2.8,1121.2,1124.8),(5.3,9.9,1127.4,1134.3),(15.5,17.2,1182.5,1184.8),(25.4,28.0,1216.2,1219.2)]
r_all=rd(REF5)
fb=mel_fb(sr,2048)
for (a,b,c,d) in pairs:
    r=r_all[int(a*sr):int(b*sr)]; m=rd(MIC,ss=c,t=d-c)
    _,R=spec(r); _,M=spec(m)
    lr=np.log(fb@R+1e-10).T; lm=np.log(fb@M+1e-10).T
    lr-=lr.mean(1,keepdims=True); lm-=lm.mean(1,keepdims=True)
    p=np.array(dtw(lr,lm))
    # pente sur les trames de voix de la réf
    e=10*np.log10((fb@R).sum(0)+1e-12); v=e>e.max()-30
    idx=[k for k,(i,j) in enumerate(p) if v[i]]
    pi=p[idx]
    sl=np.polyfit(pi[:,0],pi[:,1],1)[0]
    print(f"ref {a}-{b}: pente micro/ref = {sl:.3f} ; début micro {c+pi[0,1]*0.01:.3f} pour ref {a+pi[0,0]*0.01:.3f}, fin micro {c+pi[-1,1]*0.01:.3f} pour ref {a+pi[-1,0]*0.01:.3f}")
