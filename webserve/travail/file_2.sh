#!/bin/zsh
# File autonome : fabrication de la vidéo 06, puis chaîne voix de la vidéo 11 (une étape lourde à la fois)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
echo "### v06 fabrication $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh v06_react_fais_toi_plaisir v1 Webserve_V06_ReactFaisToiPlaisir
echo "### v11 voix $(date +%T)"; zsh webserve/kit_ws/chaine_voix.sh v11_react_keo_classe_sociale 0.65 > webserve/videos/v11_react_keo_classe_sociale/build/chaine_voix.log 2>&1
grep -v "Fetching\|it/s\|^[0-9]*:" webserve/videos/v11_react_keo_classe_sociale/build/chaine_voix.log | tail -30
echo "### FILE 2 FINIE $(date +%T)"
