#!/bin/zsh
# File de FABRICATION (série du 02/11) : démarre quand webserve/travail/GO_FABRICATION existe (posé après les contrôles et les verdicts),
# puis kit_ws/fabriquer.sh pour chaque vidéo (verrous fins de mots / doublements / reprises, plan, bande, audit, rendu -w 2, export
# des 4 musiques). Vidéo avec ATTENTE sautée ; une vidéo arrêtée par un verrou n'empêche pas les suivantes.
# Disque presque plein (04/11 : 6 Go libres) : pause tant qu'il reste moins de 3 Go ; après chaque export, les morceaux de bande
# intermédiaires (build/band_NN.mp4, refabricables par bake_band.py) sont supprimés.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
end=$((SECONDS+36000)); until [ -f webserve/travail/GO_FABRICATION ] || [ $SECONDS -gt $end ]; do sleep 20; done
for spec in "v14_faire_la_tache Webserve_V14_FaireLaTache" "v24_reve_associe Webserve_V24_ReveAssocie" "v17_bien_rapide_pas_cher Webserve_V17_BienRapidePasCher" \
            "v28_92k_carrefour Webserve_V28_92kCarrefour" "v23_3_signes_associe Webserve_V23_3SignesAssocie" "v27_investis_cerveau Webserve_V27_InvestisCerveau" \
            "v20_retourne_a_l_interim Webserve_V20_RetourneInterim" "v15_productivite_semaine Webserve_V15_Productivite" "v13_top_0001_hommes Webserve_V13_TopHommes" \
            "v29_vingtaine Webserve_V29_Vingtaine" "v25_associe_argent Webserve_V25_AssocieArgent" "v18_3_points_elite Webserve_V18_3PointsElite" \
            "v22_entourage_cheat_code Webserve_V22_EntourageCheatCode"; do
  set -- ${=spec}; V=webserve/videos/$1
  [ -f $V/ATTENTE ] && { echo "$1 en attente"; continue; }
  w=0; while [ $(libre) -lt 3 ] && [ $w -lt 7200 ]; do [ $w -eq 0 ] && echo "PAUSE : disque presque plein ($(libre) Go libres)"; sleep 30; w=$((w+30)); done
  zsh webserve/kit_ws/fabriquer.sh $1 v1 $2 > $V/build/fabrication_v1.log 2>&1 < /dev/null
  ls webserve/exports/$1/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
  echo "$1 : $(tail -1 $V/build/fabrication_v1.log) ; $(libre) Go libres"
done
echo "FABRICATION FINIE"
