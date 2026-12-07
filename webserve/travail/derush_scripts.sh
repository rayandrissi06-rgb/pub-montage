#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
# attendre la fin de la transcription générale (0011) pour ne pas charger deux modèles à la fois
while pgrep -f "mlx_tr.py webserve/travail/tr" > /dev/null; do sleep 5; done
work/.venv/bin/python kit/derush.py 0002 0004 0008 < /dev/null
echo "DERUSH TERMINÉ"
