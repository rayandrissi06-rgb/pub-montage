#!/bin/zsh
# File 5 : après la file 4 -> chaîne voix de la vidéo 07 (tablette) puis aperçu de la tablette (1re encre, cadres)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+9000)); until grep -q "FILE 4 FINIE" webserve/travail/file_4.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
echo "### v07 voix $(date +%T)"
zsh webserve/kit_ws/chaine_voix.sh v07_camembert_argent 0.65 -14.5 > webserve/videos/v07_camembert_argent/build/chaine_voix.log 2>&1
grep -v "Fetching\|it/s\|^[0-9]*:" webserve/videos/v07_camembert_argent/build/chaine_voix.log | sed -n '/resserrage/,$p'
echo "### v07 tablette (aperçu) $(date +%T)"
KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" webserve/videos/v07_camembert_argent --apercu </dev/null 2>&1 | tail -4
echo "### FILE 5 FINIE $(date +%T)"
