#!/bin/zsh
# File 12 (remplace la file 11, 21/10 au soir) : toutes les voix sont débruitées (DeepFilterNet, debruitage.json) ->
#   v07 : mots + contrôles sur la voix retouchée (« en suivant » redit retiré, « et » rendu, « inspirant » et « correspond » entiers)
#   puis les rendus : v09 v2, v10 v1, v06 v3, v11 v2, v08 v2 (sous-titres relus, voix débruitée), et v07 v1 dès que PRET_F12 existe.
#   Une étape lourde à la fois (attendre_machine.sh dans chaque outil).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
W=webserve/videos; A="client jordan webserve/outils/attendre_machine.sh"
echo "### v07 mots + contrôles $(date +%T)"; zsh "$A" >/dev/null
KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py $W/v07_camembert_argent </dev/null 2>&1 | grep -v -e Malloc -e Fetching -e "^[0-9]*:" | tail -3
zsh webserve/kit_ws/controles_voix.sh v07_camembert_argent
python3 webserve/kit_ws/sous_titres_vs_texte.py $W/v07_camembert_argent
echo "### contrôles finis $(date +%T)"
for spec in "v09_argent_heureux v2 Webserve_V09_ArgentRendHeureux v1" "v10_esclave_liberte v1 Webserve_V10_EsclaveLiberte" \
            "v06_react_fais_toi_plaisir v3 Webserve_V06_ReactFaisToiPlaisir v2" "v11_react_keo_classe_sociale v2 Webserve_V11_ReactKeoClasseSociale v1" \
            "v08_croyances_argent v2 Webserve_V08_CroyancesArgent v1"; do
  set -- ${=spec}; echo "### $1 fabrication $2 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh $@
done
end=$((SECONDS+14400)); until [ -f $W/v07_camembert_argent/PRET_F12 ] || [ $SECONDS -gt $end ]; do sleep 10; done
if [ -f $W/v07_camembert_argent/PRET_F12 ]; then
  echo "### v07_camembert_argent fabrication v1 $(date +%T)"; zsh webserve/kit_ws/fabriquer_tab.sh v07_camembert_argent v1 Webserve_V07_CamembertArgent
fi
echo "### FILE 12 FINIE $(date +%T)"
