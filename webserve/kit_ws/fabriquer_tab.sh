#!/bin/zsh
# Fabrication d'une vidéo webserve au FORMAT TABLETTE (caméra + écran de l'iPad), rushes dans webserve/rush — même déroulé que
# « webseve valeur tablette/kit_tab/fabriquer.sh » (dont elle reprend les outils kit_tab) : 1re écriture -> plans + mixages -> bandes
# caméra et tablette -> rendu -> export (webserve/exports/<vidéo>/, accéléré au minimum si > 3 min) -> suppression de l'ancienne version.
# Voix, mots et contrôles déjà faits (webserve/kit_ws/chaine_voix.sh). Une étape lourde à la fois (attendre_machine.sh).
# usage : zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v1 Webserve_V07_CamembertArgent [ancienne]
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
N=$1; VER=$2; PFX=$3; OLD=$4
while [ -f webserve/travail/PAUSE_FABRICATION ]; do sleep 10; done   # verrou posé à la main (ex. 21/10 : débruitage à mettre en place)
V="webserve/videos/$N"; X="webserve/exports/$N"; K="webserve/webseve valeur tablette/kit_tab"; A="client jordan webserve/outils/attendre_machine.sh"   # kit_tab rangé dans webserve/ le 05/11
# fins de mots coupées / débuts entamés / blancs (kit/fins_de_mots.py, 2026-10-21 : « souvent tu coupes des fins de mots ») : corrige ce
# qui est sûr, puis REFUSE de fabriquer s'il reste une coupe douteuse non tranchée (à écouter, puis <vidéo>/coupes_verifiees.json)
zsh "$A"; work/.venv/bin/python kit/fins_de_mots.py "$V" --appliquer --ecoute </dev/null 2>&1 | grep -E "!!|->|propre" | tail -6
if ! work/.venv/bin/python kit/fins_de_mots.py "$V" </dev/null >/dev/null 2>&1; then
  echo "ÉCHEC fins de mots : $N non fabriquée (lancer python3 kit/fins_de_mots.py $V)"; exit 1; fi
# doublements (kit/doublons.py, 2026-10-22 : « toutes ces erreurs de doublement, faut arrêter ») : refus s'il en reste un non tranché
zsh "$A"; work/.venv/bin/python kit/doublons.py "$V" </dev/null 2>&1 | grep -E "^==|!!"
if [ ${pipestatus[1]} -ne 0 ]; then echo "ÉCHEC doublements : $N non fabriquée (écouter, corriger, ou noter dans $V/reprises_verifiees.json)"; exit 1; fi
work/.venv/bin/python webserve/kit_ws/accrocher_mots.py "$V" </dev/null 2>&1 | tail -1   # 1er mot de chaque morceau sur la reprise de la voix
[ -f "$V/tablette_masques.txt" ] && export TAB_UI_EXTRA="$(cat "$V/tablette_masques.txt")"   # interface Miro différente (kit_tab/tablette.py)
if [ ! -f "$V/assets/voice.reprises.txt" ] || [ "$V/assets/voice.wav" -nt "$V/assets/voice.reprises.txt" ]; then
  zsh "$A"; work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" </dev/null 2>&1 | grep -E ">>>|signalé"
fi
if ! python3 webserve/kit_ws/reprises_verifiees.py "$V"; then echo "ÉCHEC reprises : $N non fabriquée (écouter chaque alerte, noter le verdict dans $V/reprises_verifiees.json)"; exit 1; fi
zsh "$A"; work/.venv/bin/python "$K/bake_tab.py" "$V" --apercu </dev/null 2>&1 | grep "1re encre"
rm -f "$V"/assets/mix_[A-D]_*.wav   # anciens mixages (autre jeu de musiques, voix d'avant retouche) : export_ws / export_tab exportent TOUS les mix_*.wav
touch "$V/build/.avant_plan"; work/.venv/bin/python "$V/plan.py" </dev/null > "$V/build/plan.log" 2>&1; grep -E "composition|ATTENTION|musique|plans modifi" "$V/build/plan.log"
[ "$V/index.html" -nt "$V/build/.avant_plan" ] || { echo "ÉCHEC plan : $N non fabriquée (plan.py a planté, 05/11 : v22 était partie sans plan)"; tail -4 "$V/build/plan.log"; exit 1; }
zsh "$A"; work/.venv/bin/python "$K/bake_cam.py" "$V" </dev/null 2>&1 | grep -v WARN | tail -1
zsh "$A"; work/.venv/bin/python "$K/bake_tab.py" "$V" </dev/null 2>&1 | tail -1
_LINT=$(cd "$V" && npx --yes hyperframes@0.6.81 lint </dev/null 2>&1 | grep -v "npm notice" | tail -3); echo "$_LINT" | grep -q " 0 error" || { echo "ÉCHEC lint : $N non rendue"; echo "$_LINT"; exit 1; }   # ex. vidéo sans id = figée au rendu   # 11/11 : sans le grep, l'avis « nouvelle version de npm » prenait les 3 dernières lignes -> faux ÉCHEC lint
zsh "$A"; R="renders/${N%%_*}_$VER.mp4"; rm -f "$V/$R"; mkdir -p "$V/renders"
(cd "$V" && cp "$(ls assets/mix_[A-D]_*.wav | head -1)" assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "$R" </dev/null > renders/render.log 2>&1)
if [ -f "$V/$R" ]; then
  work/.venv/bin/python "$K/export_tab.py" "$V" "$R" "${PFX}_$VER" </dev/null | tail -7
  if [ -n "$OLD" ] && ls "$X/"*_${VER}_*.mp4 >/dev/null 2>&1; then rm -f "$X/"*_${OLD}_*.mp4; fi
else echo "RENDU ÉCHOUÉ : voir $V/renders/render.log"; tail -5 "$V/renders/render.log"; fi
echo "== $N $VER : $(ls "$X" 2>/dev/null | tr '\n' ' ')"
