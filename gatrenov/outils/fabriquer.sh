#!/bin/zsh
# Fabrication autonome d'une pub GhattRenov (une étape lourde à la fois, machine de 16 Go) :
#   plan.py --musique (bandes-son), bake.py (bande image), lint, rendu HyperFrames (-w 2), export.py (contrôles + une version par musique)
# usage (racine) : gatrenov/outils/fabriquer.sh "<dossier pub>|<nom d'export>" [--sans-bande]   (journal : gatrenov/rendus.log)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; ATT="client jordan webserve/outils/attendre_machine.sh"
P="${1%%|*}"; N="${1##*|}"; echo "################ $P -> $N $(date +%T)"
$PY "$P/plan.py" --musique </dev/null 2>&1 | grep -v "Warning" | tail -8
if [[ "$2" != "--sans-bande" ]]; then zsh "$ATT"; $PY gatrenov/kit_gat/bake.py "$P" </dev/null 2>&1 | tail -2; fi
( cd "$P" && npx --yes hyperframes@0.6.81 lint </dev/null 2>&1 | tail -1 )
zsh "$ATT"
( cd "$P" && mkdir -p renders && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v1.mp4 </dev/null > renders/render.log 2>&1; tail -2 renders/render.log )
$PY gatrenov/kit_gat/export.py "$P" renders/v1.mp4 "$N" </dev/null 2>&1 | tail -8
echo "FIN $(date +%T)"
