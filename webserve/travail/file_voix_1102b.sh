#!/bin/zsh
# File autonome (02/11, 2e essai : la 1re a échoué, python3 système sans numpy -> scripts passés sur work/.venv) : chaîne voix de
# chaque vidéo, l'une après l'autre, après les écoutes F. Une vidéo dont le dossier contient ATTENTE est sautée.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+9000)); until grep -q "ECOUTES F FINIES" webserve/travail/derush/ecoutes_1102f.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
for spec in "v13_top_0001_hommes -34" "v14_faire_la_tache -36.5" "v15_productivite_semaine -34" "v18_3_points_elite -22" "v20_retourne_a_l_interim -20" \
            "v23_3_signes_associe -22" "v17_bien_rapide_pas_cher -22" "v22_entourage_cheat_code -23" "v24_reve_associe -24" "v25_associe_argent -23.5" "v28_92k_carrefour -21"; do
  set -- ${=spec}; V=webserve/videos/$1
  [ -f $V/ATTENTE ] && { echo "$1 en attente"; continue; }
  mkdir -p $V/build; zsh webserve/kit_ws/chaine_voix.sh $1 0.65 $2 > $V/build/chaine_voix.log 2>&1 < /dev/null
  echo "$1 : $(tail -1 $V/build/chaine_voix.log) ; erreurs : $(grep -c -e Traceback -e Error $V/build/chaine_voix.log)"
done
echo "FILE VOIX 2 FINIE"
