#!/bin/zsh
# 10/11 : retours de l'utilisateur — 21 (« il a… peut-être 19 ans » : faux départ + redite retirés, « là, il doit avoir » rendu),
# 20 (faux départ « là où il y a… » après « l'école »), 16 (reel en 2 parties + aparté de Reis entendu, D 37,951 / 41,742, reel entier
# à 940 px, « heu…reux » rendu), 15 (plan de coupe où il parlait remplacé par IMG_0829). Une vidéo à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
F=webserve/kit_ws/fabriquer.sh
for spec in "v21_react_entourage v4 Webserve_V21_ReactEntourage v3" "v20_retourne_a_l_interim v7 Webserve_V20_RetourneInterim v6" "v16_react_gratitude v5 Webserve_V16_ReactGratitude v4" "v15_productivite_semaine v7 Webserve_V15_Productivite v6"; do
  set -- ${=spec}; echo "######## $1 $(date +%H:%M)"; zsh $F $1 $2 $3 $4
done
echo "######## masquage $(date +%H:%M)"
work/.venv/bin/python kit/masquage_mix.py webserve/videos/v21_react_entourage webserve/videos/v20_retourne_a_l_interim webserve/videos/v16_react_gratitude webserve/videos/v15_productivite_semaine 2>&1 | grep -v -E "Warning|Fetching" | grep -E "^==|Winning|->"
echo FINI $(date +%H:%M)
