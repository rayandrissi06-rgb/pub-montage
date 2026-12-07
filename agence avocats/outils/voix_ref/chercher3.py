import numpy as np, itertools, time, json
from banc2 import *
def EQ(hf,lm=0,lo=0): return ("highpass=f=55,firequalizer=gain_entry='entry(0,0);entry(55,0);"+f"entry(100,{7+lo});entry(160,{3+lo/2});entry(250,{-1.4+lm});entry(400,{-0.3+lm});entry(630,{-1.1+lm/2});"
   f"entry(1000,0);entry(1600,{2.2+hf/2:.1f});entry(2500,{5.2+hf:.1f});entry(4000,{4.4+hf:.1f});entry(6300,{3.9+hf:.1f});entry(10000,{4.6+hf:.1f});entry(14000,{4.4+hf:.1f});entry(20000,3)'")
DSS={"sans":"","léger":",deesser=i=0.4:m=0.5:f=0.5","actuel":",deesser=i=0.6:m=0.6:f=0.5"}
t0=time.time(); res=[]
for hf,lm,lo,ds,T,R,A,Rl in itertools.product([-1,-2,-3],[0,-1.5],[0,-2],DSS,[-45,-42,-38],[3,4,5],[8],[300,450]):
    ch=EQ(hf,lm,lo)+DSS[ds]+f",acompressor=threshold={T}dB:ratio={R}:attack={A}:release={Rl}:knee=6:makeup=4dB"
    sc,out,(DN,DR)=evalue(ch); res.append((sc,f"aigus {hf} bas-méd {lm} grave {lo} dé-esseur {ds} | seuil {T} ratio {R} att {A} rel {Rl}",DN.tolist(),ch))
res.sort(key=lambda r:r[0])
for r in res[:10]: print(f"score {r[0]:.2f}  {r[1]}  dyn {r[2][0]:.1f}/{r[2][1]:.1f}")
json.dump(res,open("grille3.json","w"))
print("\nDétail du meilleur :"); evalue(res[0][3],verbose=True)
print(f"{time.time()-t0:.0f} s")
