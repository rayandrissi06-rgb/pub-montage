#!/bin/zsh
# Écoutes isolées (large-v3) des passages douteux du 0051 (vidéo 11) — après la chaîne voix de la vidéo 06
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+2700)); until grep -q "== v06_react_fais_toi_plaisir : fini" videos/v06_react_fais_toi_plaisir/build/chaine_voix.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 5; done
E="../webseve valeur tablette/kit_tab/ecoute.py"; P=../work/.venv/bin/python
{
echo "# Kéo… génération d'entrepreneurs en ligne (fin variable)"; $P "$E" 0051 79.80 82.70 87.10 88.30 90.00 91.50 93.60
echo "# en ligne seul (début variable)"; $P "$E" 0051 -93.60 87.80 89.05 90.55 91.90 93.05
echo "# phrase 3"; $P "$E" 0051 100.15 104.20 105.30 109.15
echo "# phrase 4"; $P "$E" 0051 109.15 114.30
echo "# tous ceux que je vois… surtout"; $P "$E" 0051 114.30 116.70 121.35 124.85
echo "# en fait c'est que les entre- (fin variable)"; $P "$E" 0051 124.20 125.50 125.70 125.95 126.30 126.80
echo "# les mecs… tout arraché / sur les 40"; $P "$E" 0051 126.80 132.85 133.30
$P "$E" 0051 -135.40 132.85 133.95
echo "# la plupart… en ligne, ils ont (fin variable)"; $P "$E" 0051 144.22 146.20 146.32 146.55 148.10
echo "# ils ont 10, 15 fois (début variable)"; $P "$E" 0051 -152.85 149.20 149.85 150.60
echo "# médecin… pendant une semaine (fin variable)"; $P "$E" 0051 159.70 165.40 165.50 165.56 166.70
echo "# sans que ça le mette"; $P "$E" 0051 170.75 172.50
} < /dev/null
echo "ECOUTES V11 FINIES"
