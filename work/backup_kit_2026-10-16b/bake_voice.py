#!/usr/bin/env python3
"""Coupe la voix d'après un EDL (segments en images à 30 i/s) et la traite (nettoyage + niveau).
   usage: bake_voice.py <ad_dir>     -> <ad_dir>/build/voice_raw.wav, <ad_dir>/assets/voice.wav"""
import json, subprocess, sys, os
ad = sys.argv[1]; edl = json.load(open(f"{ad}/edl.json")); fps = edl["fps"]
os.makedirs(f"{ad}/build", exist_ok=True)
parts = []; filt = []
srcs = []                                                   # plusieurs rushes possibles : segment["src"] sinon edl["source"]
for s in edl["segments"]:
    src = s.get("src", edl.get("source"))
    if src not in srcs: srcs.append(src)
for i, s in enumerate(edl["segments"]):
    d = s["frames"] / fps; k = srcs.index(s.get("src", edl.get("source")))
    fo = max(0.0, d - 0.012)
    pre = (s["pre"] + ",") if s.get("pre") else ""          # traitement propre à ce morceau (ex. webserve : vidéo jouée par un téléphone)
    filt.append(f"[{k}:a]atrim=start={s['in']}:duration={d},asetpts=PTS-STARTPTS,{pre}"
                f"afade=t=in:d=0.010,afade=t=out:st={fo:.4f}:d=0.012,aresample=48000,pan=mono|c0=c0[a{i}]")
    parts.append(f"[a{i}]")
fc = ";".join(filt) + ";" + "".join(parts) + f"concat=n={len(parts)}:v=0:a=1[out]"
raw = f"{ad}/build/voice_raw.wav"
inputs = sum((["-i", p] for p in srcs), [])
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",fc,"-map","[out]",
                "-ar","48000","-c:a","pcm_s24le",raw], check=True)
# traitement voix : coupe-bas, léger débruitage, présence, compression douce, limiteur, niveau
chain = ("highpass=f=85,afftdn=nr=8:nf=-52:tn=0,"
         "equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.0:g=2.5,equalizer=f=9000:t=h:w=6000:g=1.5,"
         "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3dB,"
         "loudnorm=I=-15.5:TP=-1.5:LRA=7:linear=true,alimiter=limit=0.84:attack=3:release=60:level=disabled")
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",chain,"-ar","48000","-c:a","pcm_s16le",
                f"{ad}/assets/voice.wav"], check=True)
tot = sum(s["frames"] for s in edl["segments"])
print(f"voix montée : {tot} images = {tot/fps:.2f}s")
