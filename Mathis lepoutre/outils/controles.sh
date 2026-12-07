#!/bin/zsh
# Contrôles obligatoires avant rendu (règles communes) sur les vidéos données, l'un après l'autre (une étape lourde à la fois) :
# doublons (kit/doublons.py), fins de mots (kit/fins_de_mots.py, rush débruité), texte complet (kit/texte_attendu.py).
# usage (racine) : "Mathis lepoutre/outils/controles.sh" s08_appels_manques s09_… > "Mathis lepoutre/travail/controles.log"
cd "${0:A:h}/../.."
export KIT_WORK="Mathis lepoutre/travail" KIT_RUSH="Mathis lepoutre/ressource" KIT_WHISPER=mlx-community/whisper-large-v3-mlx HF_HUB_OFFLINE=1
for d in "$@"; do
  V="Mathis lepoutre/videos/$d"
  echo "################ $d"
  echo "== doublons";      work/.venv/bin/python kit/doublons.py "$V" 2>&1 | grep -v "Fetching\|WARN"
  echo "== fins de mots";  work/.venv/bin/python kit/fins_de_mots.py "$V" 2>&1 | grep -v "Fetching\|WARN"
  echo "== texte attendu"; work/.venv/bin/python kit/texte_attendu.py "$V" 2>&1 | grep -v "Fetching\|WARN"
done
echo "contrôles finis $(date +%T)"
