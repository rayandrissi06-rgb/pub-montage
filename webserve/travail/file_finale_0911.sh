#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for spec in "fabriquer v28_92k_carrefour v2 Webserve_V28_92kCarrefour v1" "fabriquer v20_retourne_a_l_interim v2 Webserve_V20_RetourneInterim v1" "fabriquer v16_react_gratitude v3 Webserve_V16_ReactGratitude v2" "fabriquer v21_react_entourage v2 Webserve_V21_ReactEntourage v1" "fabriquer_tab v12_organiser_mon_temps v2 Webserve_V12_OrganiserMonTemps v1" "fabriquer v15_productivite_semaine v3 Webserve_V15_Productivite v2" "fabriquer v25_associe_argent v4 Webserve_V25_AssocieArgent v3" "fabriquer v26_react_odoo v2 Webserve_V26_ReactOdoo v1" "fabriquer_tab v22_entourage_cheat_code v2 Webserve_V22_EntourageCheatCode v1" "fabriquer_tab v17_bien_rapide_pas_cher v2 Webserve_V17_BienRapidePasCher v1" "fabriquer v18_3_points_elite v2 Webserve_V18_3PointsElite v1" "fabriquer v24_reve_associe v2 Webserve_V24_ReveAssocie v1" "fabriquer v27_investis_cerveau v2 Webserve_V27_InvestisCerveau v1"; do
  set -- ${=spec}; echo "######## $2 $(date +%H:%M)"
  zsh webserve/kit_ws/$1.sh $2 $3 $4 $5 2>&1 | grep -E "LUFS|ÉCHEC|ÉCHOUÉ|refus|== v|BLOQUANT" | cut -c1-170
done
echo "FINI $(date +%H:%M)"
