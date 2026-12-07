#!/bin/zsh
# File de fabrication autonome des pubs Diagonales v4 (« plus de vidéos de chantier », 2026-11-04), une étape lourde à la fois
# (machine de 16 Go) ; les avocats passent avant (gardien kit/priorites.py : nos étapes se mettent en pause quand ils travaillent).
# Pour chaque pub : plan.py (bandes-son), bake.py (bande image), lint, attente de la machine, rendu HyperFrames (-w 2), export.
# usage (racine) : zsh "client Rayan/diag renov /outils/file_v4.sh" "p01_pilotage|Diagonales_P01_Pilotage_v4" …
#   VER=v4b (nom du rendu, défaut v4) ; SANS_BAKE=1 quand edl.json n'a pas changé (bande image déjà faite)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; D="client Rayan/diag renov "; ATT="client jordan webserve/outils/attendre_machine.sh"
for arg in "$@"; do
  P="$D/pubs/${arg%%|*}"; N="${arg##*|}"; R="renders/${arg%%_*}_${VER:-v4}.mp4"; echo "################ $P -> $N $(date +%T)"
  $PY "$P/plan.py" </dev/null 2>&1 | grep -E "ATTENTION|composition" | cut -c1-160
  [ -z "$SANS_BAKE" ] && { zsh "$ATT"; $PY "$D/kit_diag/bake.py" "$P" </dev/null 2>&1 | tail -1; }
  ( cd "$P" && npx --yes hyperframes@0.6.81 lint </dev/null 2>&1 | tail -1 )
  zsh "$ATT"
  ( cd "$P" && mkdir -p renders && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "$R" </dev/null > renders/render_${VER:-v4}.log 2>&1; tail -2 renders/render_${VER:-v4}.log )
  $PY "$D/kit_diag/export.py" "$P" "$R" "$N" </dev/null 2>&1 | tail -6
done
echo "FIN $(date +%T)"
