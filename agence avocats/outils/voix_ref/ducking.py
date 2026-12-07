import numpy as np
from scipy.signal import butter, sosfiltfilt
from lib import *
sr=48000
for nom,REF in [("p5",REF5),("p7",REF7)]:
    r=rd(REF); me=rd(f"musique_ref_{nom}.wav"); v=rd(f"voix_ref_{nom}.wav")
    W=int(0.5*sr); out=[]
    for s in range(0,len(r)-W,W):
        a=me[s:s+W]; b=r[s:s+W]
        g=np.dot(a,b)/np.dot(a,a); ev=10*np.log10(np.mean(v[s:s+W]**2)+1e-14)
        out.append(f"{s/sr:4.1f}:{g:4.2f}({ev:4.0f})")
    print(nom," ".join(out))
