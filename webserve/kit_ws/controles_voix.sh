#!/bin/zsh
# Contrôles d'une voix déjà montée et RETOUCHÉE (ajuster_bornes / retoucher), sans refaire la chaîne : reprises cachées
# (kit/reprises_fines.py), coupes au vrai silence (kit_ws/controle_coupes.py), texte complet (kit/texte_attendu.py).
# usage : zsh webserve/kit_ws/controles_voix.sh <vidéo>
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail; V="webserve/videos/$1"
echo "== $1 : reprises"; work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" </dev/null 2>&1 | grep -E ">>>|signalé"
work/.venv/bin/python -c "import json; W=json.load(open('$V/words.json')); print(' '.join(w['w'] for w in W))" > "$V/build/texte_monte.txt"
echo "== $1 : coupes au vrai silence"; work/.venv/bin/python webserve/kit_ws/controle_coupes.py "$V" </dev/null 2>&1 | tail -15
echo "== $1 : texte complet"; work/.venv/bin/python kit/texte_attendu.py "$V" </dev/null 2>&1 | grep -v -e Fetching -e "it/s" | tail -25
echo "== $1 : contrôles finis ($(work/.venv/bin/python -c "import json; e=json.load(open('$V/edl.json')); print(round(sum(s['frames'] for s in e['segments'])/30,1))") s)"
