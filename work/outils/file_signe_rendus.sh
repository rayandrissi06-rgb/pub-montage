#!/bin/zsh
# File de rendus Signé (2026-10-27) : attend qu'aucune fabrication lourde ne tourne (vrais processus seulement, motifs à crochets),
# puis rend chaque pub donnée « adNN:vX » l'une après l'autre. Délai max d'attente : 45 min.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
attendre() { local n=0; while pgrep -f "bake_vide[o]|hyperframes rende[r]" >/dev/null && [ $n -lt 900 ]; do sleep 3; n=$((n+1)); done; }
for spec in "$@"; do
  a=${spec%%:*}; v=${spec#*:}; attendre
  ( cd "pub Rayan/ads/$a" && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "renders/${a}_${v}.mp4" > "renders/render_${v}.log" 2>&1 < /dev/null )
  echo "$a $v : $(tail -c 120 "pub Rayan/ads/$a/renders/render_${v}.log" | tr -d '\r' | tail -1)"
done
echo FIN
