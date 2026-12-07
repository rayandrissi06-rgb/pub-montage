#!/bin/zsh
# File principale (remplace la file 6) — une étape lourde à la fois :
#  v06, v11 : mots refaits sur la voix FINALE (après retouches des bornes) -> contrôles -> fabrication (v06 : v2 ; v11 : quand PRET)
#  v09 / v10 : raccords montés -> chaînes voix v09, v10, v08, v07 -> aperçu tablette v07
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
W=webserve/videos
mots() { KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py $W/$1 </dev/null 2>&1 | grep -v -e Malloc -e Fetching -e "^[0-9]*:" | tail -3; }
echo "### v06 mots + contrôles $(date +%T)"; mots v06_react_fais_toi_plaisir; zsh webserve/kit_ws/controles_voix.sh v06_react_fais_toi_plaisir
echo "### v11 mots + contrôles $(date +%T)"; mots v11_react_keo_classe_sociale; zsh webserve/kit_ws/controles_voix.sh v11_react_keo_classe_sociale
echo "### v06 fabrication v2 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh v06_react_fais_toi_plaisir v2 Webserve_V06_ReactFaisToiPlaisir v1
end=$((SECONDS+1800)); until [ -f $W/v11_react_keo_classe_sociale/PRET ] || [ $SECONDS -gt $end ]; do sleep 10; done
if [ -f $W/v11_react_keo_classe_sociale/PRET ]; then
  echo "### v11 fabrication v1 $(date +%T)"; zsh webserve/kit_ws/fabriquer.sh v11_react_keo_classe_sociale v1 Webserve_V11_ReactKeoClasseSociale
else echo "### v11 pas prête : reportée"; fi
(cd webserve && R="../webseve valeur tablette/kit_tab/raccord.py"; P=../work/.venv/bin/python
 echo "### raccords v09/v10 $(date +%T)"
 echo "# v09 de l'eau | c'est tout ce qu'il me faut"; $P "$R" 0049 43.0 45.79 54.0 51.65
 echo "# v10 c'est normal | parce qu'après tout"; $P "$R" 0050 307.35 309.32 313.2 311.15 311.05 311.25
 echo "# v10 un peu de sous | parfois même pas"; $P "$R" 0050 91.5 94.85 109.30 107.55
 echo "# v10 au bord de mer | sans que rien"; $P "$R" 0050 334.0 337.80 348.20 346.20
 echo "# v10 demi-heure | en message privé"; $P "$R" 0050 491.0 495.10 504.70 503.20) </dev/null 2>&1 | grep -v "Fetching\|it/s"
for spec in "v09_argent_heureux 0.65 -13" "v10_esclave_liberte 0.65 -15" "v08_croyances_argent 0.65 -60" "v07_camembert_argent 0.65 -14.5"; do
  set -- ${=spec}; echo "### $1 voix $(date +%T)"; mkdir -p $W/$1/build
  zsh webserve/kit_ws/chaine_voix.sh $1 $2 $3 > $W/$1/build/chaine_voix.log 2>&1
  grep -v "Fetching\|it/s\|^[0-9]*:" $W/$1/build/chaine_voix.log | sed -n '/resserrage/,$p'
done
echo "### v07 tablette (aperçu) $(date +%T)"
work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" $W/v07_camembert_argent --apercu </dev/null 2>&1 | tail -4
echo "### FILE 7 FINIE $(date +%T)"
