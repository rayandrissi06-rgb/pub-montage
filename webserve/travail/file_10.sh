#!/bin/zsh
# File 10 : après les fabrications v09, v10, v08 (file 9) -> mots refaits sur la voix finale + contrôles de la v07 (tablette)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
L=webserve/travail/file_9.log
end=$((SECONDS+7200)); until { grep -q "== v09_argent_heureux v1" $L && grep -q "== v10_esclave_liberte v1" $L && grep -q "== v08_croyances_argent v1" $L; } 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
zsh "client jordan webserve/outils/attendre_machine.sh"
echo "### v07 mots + contrôles $(date +%T)"
KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py webserve/videos/v07_camembert_argent </dev/null 2>&1 | grep -v -e Malloc -e Fetching -e "^[0-9]*:" | tail -3
zsh webserve/kit_ws/controles_voix.sh v07_camembert_argent
echo "### FILE 10 FINIE $(date +%T)"
