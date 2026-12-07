#!/usr/bin/env python3
"""Télécharge dans musique/ les morceaux Epidemic dont on colle les URL signées (une par ligne, sur l'entrée standard).
   Le nom du fichier vient de l'URL (« ES_<Titre> - <Artiste>.mp3 »).   usage: fetch_music.py < urls.txt"""
import sys, re, os, subprocess, urllib.parse
for url in sys.stdin.read().split():
    m = re.search(r"filename%3D%22(.+?)%22", url)
    name = urllib.parse.unquote(m.group(1)) if m else os.path.basename(url.split("?")[0])
    out = os.path.join("pub Rayan", "musique", name)
    if not os.path.exists(out) or os.path.getsize(out) < 100000:
        subprocess.run(["curl", "-sSL", "-o", out, url], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
    print(f"{name}  ({float(d):.0f} s)" if d else f"{name}  ÉCHEC")
