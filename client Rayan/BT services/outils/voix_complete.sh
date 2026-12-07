#!/bin/zsh
# voix des 3 pubs BT de bout en bout : montage + contrôles (voix_enregistree.sh), fins de mots (fins_morceaux.py), écoute isolée des
# alertes reprises_fines (ecoute_alertes.py) ; chaque étape lourde attend la machine (rang 5 : derrière webserve)
export HF_HUB_OFFLINE=1
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
B="client Rayan/BT services"; P=(p01_delais_tenus p02_zero_arret p03_direct_selectif)
zsh "$B/outils/voix_enregistree.sh" $P
echo "=== fins de mots $(date +%T)"
zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null
work/.venv/bin/python "$B/outils/fins_morceaux.py" "$B/voix off/bt_voix.m4a" "$B/pubs/"${^P} </dev/null 2>&1
for p in "$B/pubs/"${^P}; do work/.venv/bin/python kit/garde_coupes.py --auto "$p" </dev/null 2>&1 | grep -v Fetching; done   # garde-fou (07/11) : BLOQUANT = export refusé
echo "=== écoute des alertes $(date +%T)"
zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null
work/.venv/bin/python "$B/outils/ecoute_alertes.py" "$B/pubs/"${^P} </dev/null 2>&1 | grep -v "Malloc\|Fetching"
echo "=== TOUT FINI $(date +%T)"
