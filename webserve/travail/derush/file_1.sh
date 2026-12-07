#!/bin/zsh
# File : après les écoutes v11 -> écoutes fines v11 -> chaîne voix v06 (bornes corrigées) -> écoute du montage v06 autour de 64 s
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+2700)); until grep -q "ECOUTES V11 FINIES" travail/derush/ecoutes_v11.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 5; done
E="../webseve valeur tablette/kit_tab/ecoute.py"; P=../work/.venv/bin/python
{
echo "# génération : début variable (fin 93.60)"; $P "$E" 0051 -93.60 90.80 91.25 91.60 91.85
echo "# avancés : fin variable"; $P "$E" 0051 82.70 85.25 85.45 85.85 86.98
echo "# reprise de 'de notre génération' : (de 85.3 à fin variable)"; $P "$E" 0051 85.30 86.98 88.40 89.95 90.80
} < /dev/null > travail/derush/ecoutes_v11b.txt 2>&1
cd .. && zsh webserve/kit_ws/chaine_voix.sh v06_react_fais_toi_plaisir 0.65 > webserve/videos/v06_react_fais_toi_plaisir/build/chaine_voix.log 2>&1
cd webserve && $P "../webseve valeur tablette/kit_tab/ecoute_montage.py" videos/v06_react_fais_toi_plaisir 41.2 62.0 64.3 a=1.5 b=1.5 < /dev/null > videos/v06_react_fais_toi_plaisir/build/ecoute_montage.txt 2>&1
echo "FILE 1 FINIE"
