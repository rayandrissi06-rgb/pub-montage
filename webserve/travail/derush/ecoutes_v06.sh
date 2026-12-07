#!/bin/zsh
# Écoutes isolées (large-v3, « avec les répétitions ») des passages douteux du 0044 — après le dérush fin (une étape lourde à la fois)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+2700)); until grep -q "BOUTS TERMIN" travail/derush/bouts_1019.log || [ $SECONDS -gt $end ]; do sleep 5; done
E="../webseve valeur tablette/kit_tab/ecoute.py"; P=../work/.venv/bin/python
{
echo "# phrase 1"; $P "$E" 0044 52.70 56.40
echo "# phrase 2 (fin variable)"; $P "$E" 0044 69.60 72.10 73.10 74.30
echo "# phrase 3-4"; $P "$E" 0044 74.60 76.70 79.60 80.20 81.35
echo "# 'à ta' : début variable"; $P "$E" 0044 -81.35 79.55 80.25 80.40
echo "# phrase 5"; $P "$E" 0044 87.95 90.35
echo "# phrase 6 + Parce qu'en fait (début variable)"; $P "$E" 0044 109.55 112.12 112.32 115.0
$P "$E" 0044 -115.0 112.12 112.32 112.55 112.75
echo "# ressource rare pour toi (fin variable)"; $P "$E" 0044 114.6 117.30 117.50 117.80 118.30 119.20
echo "# c'est facile pour toi dans ton esprit"; $P "$E" 0044 120.85 124.0 125.9 128.75
echo "# derniere phrase"; $P "$E" 0044 146.25 148.30 151.30
} < /dev/null
echo "ECOUTES V06 FINIES"
