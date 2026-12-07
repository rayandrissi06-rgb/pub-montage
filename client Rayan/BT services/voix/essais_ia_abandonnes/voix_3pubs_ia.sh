#!/bin/zsh
# voix des 3 pubs BT Services (Edward, Epidemic) -> voix montée + mots calés, puis contrôles communs (reprises fines, doublons,
# texte attendu), à la suite, une étape lourde à la fois, après les autres sessions (attendre_machine).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; C="client Rayan/BT services"; ATT="client jordan webserve/outils/attendre_machine.sh"
for P in p01_delais_tenus p02_zero_arret p03_direct_selectif; do
  D="$C/pubs/$P"; echo "################ $D"
  zsh "$ATT" </dev/null
  $PY "client Rayan/kit_motion/voix_ia.py" "$D" "$C/voix/$P.Edward.mp3" "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning"
  zsh "$ATT" </dev/null
  $PY kit/reprises_fines.py --pub "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -20
  $PY kit/doublons.py "$D" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -15
  $PY kit/texte_attendu.py "$D" --attendu "$C/voix/$P.affiche.txt" </dev/null 2>&1 | grep -v "Fetching\|Warning" | tail -15
done
echo FIN
