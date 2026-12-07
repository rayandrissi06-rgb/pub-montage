#!/bin/zsh
# 08/11 : garde-fou des coupes (créé le 07/11) sur toute la série du 02/11 — jamais passé dessus
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for v in v13_top_0001_hommes v20_retourne_a_l_interim v28_92k_carrefour v21_react_entourage v14_faire_la_tache v15_productivite_semaine v16_react_gratitude v18_3_points_elite v23_3_signes_associe v24_reve_associe v25_associe_argent v26_react_odoo v27_investis_cerveau v29_vingtaine v12_organiser_mon_temps v17_bien_rapide_pas_cher v22_entourage_cheat_code; do
  echo "===== $v $(date +%H:%M)"
  nice -n 10 work/.venv/bin/python kit/garde_coupes.py webserve/videos/$v 2>&1 | grep -v -E "Warning|Fetching"
  echo "code $?"
done
echo FINI $(date +%H:%M)
