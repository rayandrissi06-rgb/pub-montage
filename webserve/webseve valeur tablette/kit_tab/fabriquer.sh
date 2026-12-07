#!/bin/zsh
# Fabrication finale d'une vidéo « valeur tablette » (voix, mots et sous-titres déjà prêts et relus) :
# contrôles (reprises cachées, coupes, clap) -> 1re écriture -> plans + mixages -> bandes caméra et tablette -> rendu -> export -> suppression
# de l'ancienne version. Une étape lourde à la fois (attendre.sh avant chacune).
# usage : zsh "webseve valeur tablette/kit_tab/fabriquer.sh" v07_cac_speed_to_lead v2 Webserve_Tablette_V07_SpeedToLead [ancienne=v1]
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail"
N=$1; VER=$2; PFX=$3; OLD=$4
V="webseve valeur tablette/videos/$N"
if [ -f "$V/PAUSE" ]; then echo "== $N : en pause (fichier PAUSE) — remettre A_FABRIQUER une fois relue"; exit 0; fi
A="webseve valeur tablette/kit_tab/attendre.sh"; X="webseve valeur tablette/exports/$N"; K="webseve valeur tablette/kit_tab"
if [ ! -f "$V/assets/voice.reprises.txt" ] || [ "$V/assets/voice.wav" -nt "$V/assets/voice.reprises.txt" ]; then
  zsh "$A"; work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" 2>&1 | grep -E ">>>|signalé"
fi
(cd "webseve valeur tablette" && python3 kit_tab/controle_coupes.py "videos/$N" && python3 kit_tab/clap.py --video "videos/$N")
zsh "$A"; work/.venv/bin/python "$K/bake_tab.py" "$V" --apercu 2>&1 | grep "1re encre"
work/.venv/bin/python "$V/plan.py" 2>&1 | grep -E "composition|ATTENTION|musique"
zsh "$A"; work/.venv/bin/python "$K/bake_cam.py" "$V" 2>&1 | grep -v WARN | tail -1
zsh "$A"; work/.venv/bin/python "$K/bake_tab.py" "$V" 2>&1 | tail -1
zsh "$A"; R="renders/${N%%_*}_$VER.mp4"; rm -f "$V/$R"; mkdir -p "$V/renders"
(cd "$V" && cp assets/mix_A_LastMinuteStudy.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "$R" > renders/render.log 2>&1)
if [ -f "$V/$R" ]; then
  work/.venv/bin/python "$K/export_tab.py" "$V" "$R" "${PFX}_$VER" | tail -6
  if [ -n "$OLD" ] && ls "$X/"*_${VER}_D_*.mp4 >/dev/null 2>&1; then rm -f "$X/"*_${OLD}_*.mp4; fi
else echo "RENDU ÉCHOUÉ : voir $V/renders/render.log"; fi
echo "== $N $VER : $(ls "$X" 2>/dev/null | tr '\n' ' ')"
