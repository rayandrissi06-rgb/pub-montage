#!/bin/zsh
# Passe de corrections des coupes d'une vidéo après kit/fins_de_mots.py (règles communes) :
#   1. recolle les RESSAUTS (webserve/kit_ws/recoller.py : bout < 1,3 s entre deux coupes dont une ne retire qu'une pause)
#   2. voix, puis fins de mots --appliquer --ecoute (bornes rendues, coupes douteuses vérifiées par transcription avec / sans)
#   3. doublons (la pause rendue peut contenir un faux départ), reprises fines sur la voix finale, texte complet
# usage (racine) : "Mathis lepoutre/outils/passe_coupes.sh" <vidéo> [t_ressaut …]
cd "${0:A:h}/../.."
export KIT_WORK="Mathis lepoutre/travail" KIT_RUSH="Mathis lepoutre/ressource" KIT_WHISPER=mlx-community/whisper-large-v3-mlx HF_HUB_OFFLINE=1
d=$1; shift; V="Mathis lepoutre/videos/$d"
echo "################ $d"
if (( $# )); then echo "== recollage $*"; work/.venv/bin/python webserve/kit_ws/recoller.py "$V" "$@" 2>&1 | tail -3; fi
python3 kit/bake_voice.py "$V" | tail -1
echo "== fins de mots";  work/.venv/bin/python kit/fins_de_mots.py "$V" --appliquer --ecoute 2>&1 | grep -v "Fetching\|WARN" | tail -25
echo "== doublons";      work/.venv/bin/python kit/doublons.py "$V" 2>&1 | grep -v "Fetching\|WARN"
echo "== reprises";      work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" 2>&1 | grep ">>>\|signalé"
echo "== texte attendu"; work/.venv/bin/python kit/texte_attendu.py "$V" 2>&1 | grep -v "Fetching\|WARN"
