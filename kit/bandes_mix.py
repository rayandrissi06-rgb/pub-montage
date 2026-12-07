#!/usr/bin/env python3
"""ÉCART VOIX / MUSIQUE PAR BANDE — TOUS LES PROJETS (09/11, webserve v28 : Winning masquait « travaillais à Carrefour » par sa caisse claire
   alors que la musique était 14 dB sous la voix en moyenne). La voix (assets/voice.wav) est recalée sur le mixage (corrélation), la musique =
   mixage - voix ; écart en dB par tranche de 0,25 s dans 4 bandes (80-250, 250-1k, 1-3k, 3-8k). Une marge < ~8 dB en 1-3k / 3-8k sur un mot
   = la batterie couvre les consonnes -> aigus_sous_voix_db (kit/musicbed.py) ; dans les graves -> under_voice_db / intro.
   usage (racine) : work/.venv/bin/python kit/bandes_mix.py <dossier vidéo> mix_A_<nom>.wav <t0> <t1>"""
import sys, numpy as np, subprocess, os
def rd(f):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).astype(np.float64)
sr=48000; V=sys.argv[1]; t0,t1=float(sys.argv[3]),float(sys.argv[4])
v=rd(f"{V}/assets/voice.wav"); x=rd(f"{V}/assets/{sys.argv[2]}")
a0=x[sr*2:sr*8]; b0=v[sr*2:sr*8]; L=600
cc=[np.dot(a0[L:-L],b0[L-k:len(b0)-L-k]) for k in range(-L,L)]; lag=int(np.argmax(np.abs(cc)))-L
v=np.roll(v,lag); n=min(len(x),len(v)); x=x[:n]; v=v[:n]; g=np.dot(x,v)/np.dot(v,v); v=g*v; m=x-v
B=[(80,250),(250,1000),(1000,3000),(3000,8000)]
def bands(s):
    F=np.fft.rfft(s*np.hanning(len(s))); f=np.fft.rfftfreq(len(s),1/sr)
    return [10*np.log10(np.sum(np.abs(F[(f>=a)&(f<b)])**2)+1e-12) for a,b in B]
print(sys.argv[2], "écart voix-musique par bande (dB)  80-250 | 250-1k | 1-3k | 3-8k")
t=t0
while t<t1-0.01:
    s=slice(int(t*sr),int((t+0.25)*sr)); bv=bands(v[s]); bm=bands(m[s])
    print(f"  {t:5.2f}  "+"  ".join(f"{a-b:+6.1f}" for a,b in zip(bv,bm)), f"  voix {10*np.log10(np.mean(v[s]**2)+1e-12):6.1f}")
    t+=0.25
