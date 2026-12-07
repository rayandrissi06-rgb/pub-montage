#!/bin/zsh
# File 14 : après la file 13 -> v10 refaite en v2 (début de « parce qu'après tout » avancé de 2 images : le « p » était rogné, audit
# du 21/10 à 40,13 s). Remplace la v1.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
end=$((SECONDS+25200)); until grep -q "FILE 13 FINIE" webserve/travail/file_13.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
echo "### v10_esclave_liberte fabrication v2 $(date +%T)"
zsh webserve/kit_ws/fabriquer.sh v10_esclave_liberte v2 Webserve_V10_EsclaveLiberte v1
echo "### FILE 14 FINIE $(date +%T)"
