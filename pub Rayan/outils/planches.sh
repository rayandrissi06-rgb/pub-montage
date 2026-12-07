#!/bin/zsh
# Planches d'aperçu hyperframes par paquets de 20 instants (chaque appel vide snapshots/ : on range chaque planche à part).
# usage : planches.sh <ad> <t1,t2,…>   -> <pub>/apercus/planche_<k>.jpg
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
A="pub Rayan/ads/$1"; mkdir -p "$A/apercus"; rm -f "$A/apercus/"planche_*.jpg
TS=("${(@s:,:)2}"); k=1
for ((i = 1; i <= ${#TS}; i += 20)); do
  X="${(j:,:)TS[i,i+19]}"
  "pub Rayan/outils/poli.sh" zsh -c "cd '$A' && rm -rf snapshots && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 snapshot --describe false --at $X" < /dev/null > /dev/null 2>&1
  for f in "$A"/snapshots/contact-sheet*.jpg(N); do cp "$f" "$A/apercus/planche_${k}_$(basename $f)"; done; k=$((k + 1))
done
ls "$A/apercus"
