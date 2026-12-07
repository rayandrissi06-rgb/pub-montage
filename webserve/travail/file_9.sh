#!/bin/zsh
# File 9 (après la file 8) : mots refaits sur la voix finale + contrôles (v09 ; v10 quand CORRIGE existe), puis fabrication de chaque
# vidéo dès que son fichier PRET existe (v09, v10, v08 : fabriquer.sh ; v07 : fabriquer_tab.sh). Une étape lourde à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
W=webserve/videos
mots() { KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py $W/$1 </dev/null 2>&1 | grep -v -e Malloc -e Fetching -e "^[0-9]*:" | tail -3; }
end=$((SECONDS+7200)); until grep -q "FILE 8 FINIE" webserve/travail/file_8.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
echo "### v09 mots + contrôles $(date +%T)"; mots v09_argent_heureux; zsh webserve/kit_ws/controles_voix.sh v09_argent_heureux
typeset -A FAIT; ctrl10=0
end=$((SECONDS+10800))
while [ $SECONDS -lt $end ]; do
  if [ $ctrl10 = 0 ] && [ -f $W/v10_esclave_liberte/CORRIGE ]; then
    echo "### v10 mots + contrôles $(date +%T)"; mots v10_esclave_liberte; zsh webserve/kit_ws/controles_voix.sh v10_esclave_liberte; ctrl10=1; fi
  for spec in "v09_argent_heureux Webserve_V09_ArgentRendHeureux" "v10_esclave_liberte Webserve_V10_EsclaveLiberte" "v08_croyances_argent Webserve_V08_CroyancesArgent" "v07_camembert_argent Webserve_V07_CamembertArgent"; do
    set -- ${=spec}
    if [ -z "${FAIT[$1]}" ] && [ -f $W/$1/PRET ]; then
      echo "### $1 fabrication v1 $(date +%T)"
      if [ $1 = v07_camembert_argent ]; then zsh webserve/kit_ws/fabriquer_tab.sh $1 v1 $2; else zsh webserve/kit_ws/fabriquer.sh $1 v1 $2; fi
      FAIT[$1]=1
    fi
  done
  [ ${#FAIT} -ge 4 ] && break
  sleep 10
done
echo "### FILE 9 FINIE $(date +%T)"
