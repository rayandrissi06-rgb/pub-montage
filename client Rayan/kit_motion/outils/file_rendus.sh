#!/bin/zsh
# File de fabrication autonome des pubs kit_motion (une étape lourde à la fois, machine de 16 Go) :
#   pour chaque pub : plan.py (bandes-son), bake.py (bande image), lint, rendu HyperFrames (-w 2), export.py (contrôles + une version par musique)
# usage (racine) : "client Rayan/kit_motion/outils/file_rendus.sh" "<dossier pub>|<nom d'export>" …   (journal : client Rayan/rendus.log)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; ATT="client jordan webserve/outils/attendre_machine.sh"
for arg in "$@"; do
  P="${arg%%|*}"; N="${arg##*|}"; echo "################ $P -> $N $(date +%T)"
  $PY "$P/plan.py" </dev/null 2>&1 | grep -v "Warning\|bande-son" | tail -3
  zsh "$ATT"; $PY "client Rayan/kit_motion/bake.py" "$P" </dev/null 2>&1 | tail -2
  ( cd "$P" && npx --yes hyperframes@0.6.81 lint </dev/null 2>&1 | tail -1 )
  zsh "$ATT"
  ( cd "$P" && mkdir -p renders && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v1.mp4 </dev/null > renders/render.log 2>&1; tail -2 renders/render.log )
  $PY "client Rayan/kit_motion/export.py" "$P" renders/v1.mp4 "$N" </dev/null 2>&1 | tail -8
done
echo "FIN $(date +%T)"
