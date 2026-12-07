#!/bin/zsh
# File 18 (22/10) : doublements retirés — v07 (« je te… je te préviens ») et v10 (« et tu… et tu penses ») ; verrous fins de mots,
# doublements, reprises tranchées et lint dans fabriquer*.sh.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
echo "### v10_esclave_liberte fabrication v6 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh v10_esclave_liberte v6 Webserve_V10_EsclaveLiberte v5
echo "### v07_camembert_argent fabrication v5 $(date +%T)"; zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v5 Webserve_V07_CamembertArgent v4
echo "### FILE 18 FINIE $(date +%T)"
