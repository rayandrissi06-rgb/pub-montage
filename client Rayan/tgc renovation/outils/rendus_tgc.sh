#!/bin/zsh
# File de rendus TGC (rang 6 : passe après webserve, BT Services et tous les autres) = kit_motion/outils/file_rendus.sh, mais chaque
# étape lourde attend son tour (outils/attendre_tour.py) au lieu d'attendre_machine.sh.
#   pour chaque pub : plan.py (bandes-son), bake.py (bande image), lint, rendu HyperFrames (-w 2), export.py (une version par musique)
# usage (racine) : zsh "client Rayan/tgc renovation/outils/rendus_tgc.sh" "<dossier pub>|<nom d'export>" …   (journal : travail/rendus.log)
export HF_HUB_OFFLINE=1
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; T="client Rayan/tgc renovation"
tour() { $PY "$T/outils/attendre_tour.py" </dev/null || exit 1; }
for arg in "$@"; do
  P="${arg%%|*}"; N="${arg##*|}"; echo "################ $P -> $N $(date +%T)"
  $PY "$P/plan.py" </dev/null 2>&1 | grep -v "Warning\|bande-son" | tail -3
  tour; $PY "client Rayan/kit_motion/bake.py" "$P" </dev/null 2>&1 | tail -2
  ( cd "$P" && npx --yes hyperframes@0.6.81 lint </dev/null 2>&1 | tail -1 )
  tour; echo "rendu $(date +%T)"
  ( cd "$P" && mkdir -p renders && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v1.mp4 </dev/null > renders/render.log 2>&1; tail -2 renders/render.log )
  tour; $PY "client Rayan/kit_motion/export.py" "$P" renders/v1.mp4 "$N" </dev/null 2>&1 | tail -8
done
echo "FIN $(date +%T)"
