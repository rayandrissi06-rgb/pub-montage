#!/bin/zsh
# voix d'une pub GhattRenov puis contrôles communs (reprises fines, doublons, texte attendu), à la suite (une étape lourde à la fois)
# usage (n'importe où) : gatrenov/outils/voix.sh p01_calcul [Voix]
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; C=gatrenov; P=$1; V=${2:-Edward}; D="$C/pubs/$P"
$PY "client Rayan/kit_motion/voix_ia.py" "$D" "$C/voix/$P.$V.mp3" "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning"
$PY kit/reprises_fines.py --pub "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -20
$PY kit/doublons.py "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -20
$PY kit/texte_attendu.py "$D" --attendu "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -20
echo FIN
