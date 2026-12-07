#!/bin/zsh
# Pubs 11 B à 14 B (28/10) : pour chacune, l'image (bake_video) puis le rendu, une étape lourde à la fois (motifs à crochets :
# l'attente ne se reconnaît pas elle-même). Délai max d'attente : 45 min par étape.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
attendre() { local n=0; while pgrep -f "bake_vide[o]|hyperframes rende[r]|kit/gaz[e]" >/dev/null && [ $n -lt 900 ]; do sleep 3; n=$((n+1)); done; }
for a in ad11b ad12b ad13b ad14b; do
  attendre; work/.venv/bin/python kit/bake_video.py "pub Rayan/ads/$a" > "pub Rayan/ads/$a/build_video.log" 2>&1 < /dev/null
  work/.venv/bin/python -c "import json;p='pub Rayan/ads/$a/edl.json';e=json.load(open(p));print('$a cut_eps', e.get('cut_eps'))"
  work/.venv/bin/python "pub Rayan/ads/$a/plan.py" > "pub Rayan/ads/$a/plan.log" 2>&1 < /dev/null
  mkdir -p "pub Rayan/ads/$a/renders"; attendre
  ( cd "pub Rayan/ads/$a" && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "renders/${a}_v1.mp4" > renders/render.log 2>&1 < /dev/null )
  echo "$a : $(tail -c 100 "pub Rayan/ads/$a/renders/render.log" | tr -d '\r' | tail -1) ; erreurs page : $(grep -c PAGEERROR "pub Rayan/ads/$a/renders/render.log")"
done
echo FIN
