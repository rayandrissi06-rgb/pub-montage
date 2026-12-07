#!/bin/zsh
# 17/11 : voix des 3 pubs refaites SANS RÉVERB (clé « son ») + « cent » de la p02 remis entier. Journal : travail/sans_reverb_1711.log
export HF_HUB_OFFLINE=1
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; J="client Rayan/tgc jf toiture"; P=("$J/pubs/p02_prix_transparent" "$J/pubs/p03_mauvais_artisan" "$J/pubs/p04_entretien_preventif")
echo "=== fins_avalees AVANT (anciennes voix) $(date +%T)"
$PY kit/fins_avalees.py $P </dev/null > "$J/travail/fins_avalees_avant_1711.txt" 2>&1; tail -4 "$J/travail/fins_avalees_avant_1711.txt"
echo "=== chaîne p02 + p04 $(date +%T)"
zsh "$J/outils/voix_complete.sh" p02_prix_transparent p04_entretien_preventif > "$J/travail/voix_complete_1711_p02p04.log" 2>&1; tail -3 "$J/travail/voix_complete_1711_p02p04.log"
echo "=== chaîne p03 $(date +%T)"
zsh "$J/outils/voix_complete.sh" p03_mauvais_artisan > "$J/travail/voix_complete_1711_p03.log" 2>&1; tail -3 "$J/travail/voix_complete_1711_p03.log"
echo "=== fins_avalees APRÈS (voix sans réverb) $(date +%T)"
$PY kit/fins_avalees.py $P </dev/null > "$J/travail/fins_avalees_apres_1711.txt" 2>&1; tail -4 "$J/travail/fins_avalees_apres_1711.txt"
echo "=== FINI $(date +%T)"
