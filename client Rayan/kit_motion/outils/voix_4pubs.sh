#!/bin/zsh
# voix des 4 pubs (Maisons de Demain 01-02, T&T 01-02) puis contrôles communs (reprises fines, doublons, texte attendu), à la suite
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python
for C P in "client Rayan/Maison de demain " p01_date_ferme "client Rayan/Maison de demain " p02_un_seul_pilote "client Rayan/T&T" p01_investissement "client Rayan/T&T" p02_trois_entreprises; do
  D="$C/pubs/$P"; echo "################ $D"
  $PY "client Rayan/kit_motion/voix_ia.py" "$D" "$C/voix/$P.Edward.mp3" "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning"
  $PY kit/reprises_fines.py --pub "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -15
  $PY kit/doublons.py "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -15
  $PY kit/texte_attendu.py "$D" --attendu "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -15
done
echo FIN
