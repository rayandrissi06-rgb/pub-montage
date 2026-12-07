#!/bin/zsh
# File 16 (22/10) : retours de l'utilisateur — sous-titres plus bas (pas sur sa tête : compose_ws CAP_Y), minuteur permanent sous la
# bande (v08), ressauts recollés (v07, v09, v10, v11 : kit_ws/recoller.py), nombres recollés (v07). Toutes les vidéos de la série.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
for spec in "v08_croyances_argent v3 Webserve_V08_CroyancesArgent v2" "v09_argent_heureux v5 Webserve_V09_ArgentRendHeureux v4" \
            "v10_esclave_liberte v4 Webserve_V10_EsclaveLiberte v3" "v06_react_fais_toi_plaisir v5 Webserve_V06_ReactFaisToiPlaisir v4" \
            "v11_react_keo_classe_sociale v4 Webserve_V11_ReactKeoClasseSociale v3"; do
  set -- ${=spec}; echo "### $1 fabrication $2 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh $@
done
echo "### v07_camembert_argent fabrication v4 $(date +%T)"; zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v4 Webserve_V07_CamembertArgent v3
echo "### FILE 16 FINIE $(date +%T)"
