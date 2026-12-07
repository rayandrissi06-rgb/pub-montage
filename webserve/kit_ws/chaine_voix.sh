#!/bin/zsh
# Préparation complète de la VOIX d'une vidéo webserve, étapes lourdes l'une après l'autre (machine de 16 Go) — même chaîne que
# « webseve valeur tablette/kit_tab/chaine_voix.sh » : coupes -> voix -> mots (grand modèle) -> resserrage -> voix -> reprises cachées
# (kit/reprises_fines.py) -> contrôle des coupes au vrai silence (kit_ws/controle_coupes.py) -> texte complet (kit/texte_attendu.py).
# Attend d'abord qu'aucun rendu (de n'importe quelle session) ne tourne.
# usage (n'importe où) : zsh webserve/kit_ws/chaine_voix.sh v06_react_fais_toi_plaisir [fin_tenue=0.65] [seuil_resserrage=-24]
# seuil_resserrage : KIT_VAD_DB du resserrage, à mi-chemin entre le fond et la voix du rush (dehors -24 ; hall du Fairmont -14 à -17 :
# avec -24 le resserrage ne voyait aucune pause dans le hall, vidéos 06 et 11 du 2026-10-21)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
V="webserve/videos/$1"; TAIL=${2:-0.65}; VAD_T=${3:--24}
end=$((SECONDS+2700))
while { pgrep -f "hyperframes rende[r]" || pgrep -f "image2pip[e]" ; } >/dev/null && [ $SECONDS -lt $end ]; do sleep 20; done
echo "== $1 : coupes"; work/.venv/bin/python "$V/coupes.py" </dev/null || exit 1
work/.venv/bin/python kit/bake_voice.py "$V" </dev/null
echo "== $1 : mots"; KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py "$V" </dev/null 2>&1 | grep -v -e Malloc -e Fetching | tail -3
cp "$V/edl.json" "$V/edl_avant_resserrage.json"; cp "$V/words.json" "$V/words_avant_resserrage.json"
echo "== $1 : resserrage"; KIT_VAD_DB=$VAD_T KIT_END_TAIL=$TAIL work/.venv/bin/python kit/tighten.py "$V" </dev/null 2>&1 | tail -25
if [ ${pipestatus[1]} -ne 0 ]; then echo "ÉCHEC resserrage : $1 (vidéo réagie ? créer webserve/travail/audio/<reel>.wav, 05/11)"; exit 1; fi
work/.venv/bin/python kit/bake_voice.py "$V" </dev/null
echo "== $1 : reprises"; work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" </dev/null 2>&1 | grep -E ">>>|signalé"
work/.venv/bin/python -c "import json; W=json.load(open('$V/words.json')); print(' '.join(w['w'] for w in W))" > "$V/build/texte_monte.txt"
echo "== $1 : coupes au vrai silence"; work/.venv/bin/python webserve/kit_ws/controle_coupes.py "$V" </dev/null 2>&1 | tail -15
echo "== $1 : texte complet"; work/.venv/bin/python kit/texte_attendu.py "$V" </dev/null 2>&1 | grep -v -e Fetching -e "it/s" | tail -25
echo "== $1 : fini ($(work/.venv/bin/python -c "import json; e=json.load(open('$V/edl.json')); print(round(sum(s['frames'] for s in e['segments'])/30,1))") s)"
