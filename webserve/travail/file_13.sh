#!/bin/zsh
# File 13 : après la file 12 -> v09 refaite en v3 (rendu v2 arrêté : coupe « de l'eau » sans marge, premiers mots des morceaux en
# avance ; voix débruitée ; musique de valeur RETENUE). Remplace la v1 exportée.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
end=$((SECONDS+21600)); until grep -q "FILE 12 FINIE" webserve/travail/file_12.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
echo "### v09_argent_heureux fabrication v3 $(date +%T)"
zsh webserve/kit_ws/fabriquer.sh v09_argent_heureux v3 Webserve_V09_ArgentRendHeureux v1
echo "### FILE 13 FINIE $(date +%T)"
