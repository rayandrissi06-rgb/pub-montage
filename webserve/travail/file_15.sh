#!/bin/zsh
# File 15 (21/10, nuit) : après la passe « fins de mots » (kit/fins_de_mots.py, retour de l'utilisateur : fins de mots coupées) ->
# refabrication des 5 vidéos retouchées (la v08, une seule prise, était propre) : v07 v2, v10 v3, v11 v3, v06 v4, v09 v4.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
echo "### v07_camembert_argent fabrication v2 $(date +%T)"; zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v2 Webserve_V07_CamembertArgent v1
for spec in "v10_esclave_liberte v3 Webserve_V10_EsclaveLiberte v2" "v11_react_keo_classe_sociale v3 Webserve_V11_ReactKeoClasseSociale v2" \
            "v06_react_fais_toi_plaisir v4 Webserve_V06_ReactFaisToiPlaisir v3" "v09_argent_heureux v4 Webserve_V09_ArgentRendHeureux v3"; do
  set -- ${=spec}; echo "### $1 fabrication $2 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh $@
done
echo "### FILE 15 FINIE $(date +%T)"
