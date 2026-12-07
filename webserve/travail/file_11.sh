#!/bin/zsh
# File 11 (remplace les files 10 et 11 du 21/10) : après la fabrication de la v08 (file 9) ->
#   v10 : mots refaits sur la voix corrigée (faux départs « J'ai alors… » et « Mais… » retirés, « fais » rendu) + contrôles
#   v07 : mots refaits sur la voix finale + contrôles (tablette)
#   v09 : refaite en v2 (plan 0011 à 518 s où il écoute, muet ; IMG_7455 coupé sur « etc. » ; « ne » non dits retirés)
#   puis v10 et v07 dès que leur fichier PRET_F11 existe (pas PRET : la file 9 les prendrait en même temps). Une étape lourde à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
W=webserve/videos; A="client jordan webserve/outils/attendre_machine.sh"
mots() { zsh "$A" >/dev/null; KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py $W/$1 </dev/null 2>&1 | grep -v -e Malloc -e Fetching -e "^[0-9]*:" | tail -3; }
end=$((SECONDS+7200)); until grep -q "== v08_croyances_argent v1" webserve/travail/file_9.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
echo "### v10 mots + contrôles $(date +%T)"; mots v10_esclave_liberte; zsh webserve/kit_ws/controles_voix.sh v10_esclave_liberte
echo "### v07 mots + contrôles $(date +%T)"; mots v07_camembert_argent; zsh webserve/kit_ws/controles_voix.sh v07_camembert_argent
echo "### contrôles finis $(date +%T)"
echo "### v09_argent_heureux fabrication v2 $(date +%T)"
zsh webserve/kit_ws/fabriquer.sh v09_argent_heureux v2 Webserve_V09_ArgentRendHeureux v1
f10=0; f07=0; end=$((SECONDS+10800))
while [ $SECONDS -lt $end ] && [ $((f10 + f07)) -lt 2 ]; do
  if [ $f10 = 0 ] && [ -f $W/v10_esclave_liberte/PRET_F11 ]; then
    echo "### v10_esclave_liberte fabrication v1 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh v10_esclave_liberte v1 Webserve_V10_EsclaveLiberte; f10=1
  elif [ $f07 = 0 ] && [ -f $W/v07_camembert_argent/PRET_F11 ]; then
    echo "### v07_camembert_argent fabrication v1 $(date +%T)"; zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v1 Webserve_V07_CamembertArgent; f07=1
  else sleep 10; fi
done
echo "### FILE 11 FINIE $(date +%T)"
