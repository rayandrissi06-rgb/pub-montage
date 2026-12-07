#!/bin/zsh
# attend la fin de la chaîne voix (voix_enregistree.sh), puis écoute isolée des alertes reprises_fines des 3 pubs (une étape lourde à la fois)
export HF_HUB_OFFLINE=1
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while pgrep -f "BT services/outils/voix_enregistree.sh" >/dev/null; do sleep 5; done
zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null
B="client Rayan/BT services/pubs"
work/.venv/bin/python "client Rayan/BT services/outils/ecoute_alertes.py" "$B/p01_delais_tenus" "$B/p02_zero_arret" "$B/p03_direct_selectif" </dev/null 2>&1 | grep -v "Malloc\|Fetching"
echo "=== FINI $(date +%T)"
