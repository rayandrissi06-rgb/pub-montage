import numpy as np
from lib import *
sr=48000
def f0(x,sr=48000,fr=0.04,hop=0.01,lo=75,hi=400):
    N=int(fr*sr); H=int(hop*sr); out=[]
    for s in range(0,len(x)-N,H):
        w=x[s:s+N]*np.hanning(N); w=w-w.mean()
        if np.sqrt(np.mean(w**2))<1e-3: out.append(np.nan); continue
        c=np.fft.irfft(np.abs(np.fft.rfft(w,2*N))**2)[:N]
        a,b=int(sr/hi),int(sr/lo); k=a+np.argmax(c[a:b])
        if c[k]/c[0]<0.45: out.append(np.nan); continue
        # interp parabolique
        y0,y1,y2=c[k-1],c[k],c[k+1]; d=0.5*(y0-y2)/(y0-2*y1+y2)
        out.append(sr/(k+d))
    return np.array(out)
pairs=[(0.0,2.8,1121.2,1124.8),(5.3,9.9,1127.4,1134.3),(15.5,17.2,1182.5,1184.8),(25.4,28.0,1216.2,1219.2)]
r_all=rd(REF5); fb=mel_fb(sr,2048)
for (a,b,c,d) in pairs:
    r=r_all[int(a*sr):int(b*sr)]; m=rd(MIC,ss=c,t=d-c)
    _,R=spec(r); _,M=spec(m)
    lr=np.log(fb@R+1e-10).T; lm=np.log(fb@M+1e-10).T
    lr-=lr.mean(1,keepdims=True); lm-=lm.mean(1,keepdims=True)
    p=np.array(dtw(lr,lm))
    fr=f0(r); fm=f0(m)
    rat=[]
    for i,j in p:
        if i<len(fr) and j<len(fm) and np.isfinite(fr[i]) and np.isfinite(fm[j]): rat.append(fr[i]/fm[j])
    rat=np.array(rat); rat=rat[(rat>0.8)&(rat<1.25)]
    # pente locale : par fenêtres de 40 trames ref
    sl=[]
    for k in range(0,len(p)-60,30):
        seg=p[k:k+60]; 
        if seg[-1,0]-seg[0,0]>20: sl.append((seg[-1,1]-seg[0,1])/(seg[-1,0]-seg[0,0]))
    print(f"ref {a}-{b}: F0 réf/micro médiane {np.median(rat):.3f} (n={len(rat)}, F0 réf {np.nanmedian(fr):.0f} Hz, micro {np.nanmedian(fm):.0f} Hz) ; pentes locales {np.round(sl,2)}")
