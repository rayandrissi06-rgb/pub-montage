#!/bin/zsh
# Écoutes isolées (large-v3) des morceaux candidats de la vidéo 07 (rush 0046, camembert) — après la synchro tablette
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+3600)); until grep -q "SYNC V07 FINIE" travail/sync_v07.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E="../webseve valeur tablette/kit_tab/ecoute.py"; P=../work/.venv/bin/python
{
echo "# pendant trois ans"; $P "$E" 0046 19.45 25.35
echo "# puis un jour (b)"; $P "$E" 0046 34.65 37.50 38.20 40.70
echo "# puis un jour (c)"; $P "$E" 0046 41.40 43.10 43.60 47.30
echo "# je te préviens"; $P "$E" 0046 53.95 58.00
echo "# camembert / 50 %"; $P "$E" 0046 64.85 66.58; $P "$E" 0046 67.05 71.25
echo "# que ce soit en ads"; $P "$E" 0046 71.60 77.50 80.40 83.60
echo "# head of content … attention"; $P "$E" 0046 87.10 95.60 104.95
echo "# ensuite 30 % (début variable)"; $P "$E" 0046 -117.70 113.30 114.30
echo "# si vraiment … ça se paye"; $P "$E" 0046 118.30 124.90 135.10
echo "# chouchouter"; $P "$E" 0046 139.60 146.40
echo "# 15 % lifestyle"; $P "$E" 0046 154.70 158.50 162.90
echo "# je suis / très gros / très beaux hôtels"; $P "$E" 0046 162.30 163.10 164.40; $P "$E" 0046 164.80 167.50
echo "# restaurant … inspirant"; $P "$E" 0046 168.90 174.90 178.20; $P "$E" 0046 179.40 181.20; $P "$E" 0046 182.60 185.60
echo "# 5 % / amende"; $P "$E" 0046 188.30 192.10; $P "$E" 0046 194.30 196.95 198.50
echo "# tu vas me dire … 6 chiffres"; $P "$E" 0046 198.80 203.50 211.10
echo "# tant que ton agence"; $P "$E" 0046 217.40 223.50
echo "# et donc (début variable)"; $P "$E" 0046 -233.70 223.50 225.00 226.00
echo "# parce que si tu fais pas ça"; $P "$E" 0046 239.70 242.30 243.40; $P "$E" 0046 244.20 247.30 252.10
} < /dev/null
echo "ECOUTES V07 FINIES"
