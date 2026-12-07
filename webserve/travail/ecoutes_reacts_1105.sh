#!/bin/zsh
# 05/11 : écoutes isolées des réactions 16 / 21 / 26 (passages douteux, 2 fenêtres) + transcription des reels d'Evan et de Hamza.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
until grep -q "^FINI" webserve/travail/derush/ecoutes_v12_1105.txt 2>/dev/null; do sleep 30; done
O=webserve/travail/derush/ecoutes_reacts_1105.txt
work/.venv/bin/python webserve/kit_ws/ecoute.py 0023 103.30 108.50 0023 105.00 108.50 0066 72.30 76.80 0066 73.50 76.80 \
  0066 77.00 84.80 0066 80.30 84.80 0066 132.10 136.50 0066 134.00 136.50 0071 69.90 72.60 0071 92.40 98.10 0071 94.50 98.10 \
  0071 101.60 106.70 0071 78.90 86.80 < /dev/null > $O 2>&1
work/.venv/bin/python - >> $O 2>&1 <<'PY'
import mlx_whisper, subprocess
for n in ("evan_gratitude","hamza_pourquoi_tu_te_bats","odoo_fondateur"):
    w="/tmp/reel_tr.wav"; subprocess.run(["ffmpeg","-v","error","-y","-i",f"webserve/travail/react_sources/{n}.mp4","-ac","1","-ar","16000",w],check=True)
    r=mlx_whisper.transcribe(w,path_or_hf_repo="mlx-community/whisper-large-v3-mlx",language="fr",word_timestamps=True)
    print("=== REEL",n); [print(f"{s['start']:6.2f}-{s['end']:6.2f} {s['text'].strip()}") for s in r["segments"]]
PY
echo "FINI" >> $O
