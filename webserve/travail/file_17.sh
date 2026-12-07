#!/bin/zsh
# File 17 (22/10) : après la file 16 -> contour plus sombre des sous-titres (lisibles sur fond clair depuis qu'ils sont plus bas) pour
# les vidéos rendues avant ce changement : v06 (pull crème du reel), v08, v09, v10.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
end=$((SECONDS+14400)); until grep -q "FILE 16 FINIE" webserve/travail/file_16.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
for spec in "v06_react_fais_toi_plaisir v6 Webserve_V06_ReactFaisToiPlaisir v5" "v10_esclave_liberte v5 Webserve_V10_EsclaveLiberte v4" \
            "v09_argent_heureux v6 Webserve_V09_ArgentRendHeureux v5" "v08_croyances_argent v4 Webserve_V08_CroyancesArgent v3"; do
  set -- ${=spec}; echo "### $1 fabrication $2 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh $@
done
echo "### FILE 17 FINIE $(date +%T)"
