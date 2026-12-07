#!/bin/zsh
# Écoutes isolées (v13 = 0019, v16 = 0020) après le dérush fin (une seule étape Whisper à la fois)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+5400)); until grep -q "BOUTS TERMINÉ" webserve/travail/derush/bouts_1102.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E=webserve/kit_ws/ecoute.py; P=work/.venv/bin/python
{
echo "# v13 : 0,0001 % ? / « Non » / départ « Ça, c'est » / fin de S3 / dernière phrase"
$P $E 0019 8.10 11.30  0019 63.75 64.12  0019 64.08 66.00  0019 64.10 68.32  0019 56.80 58.25  0019 157.87 162.45  0019 18.40 19.25
echo "# v16 : prise B+C / B seule / C seule / A / fin / avant S1"
$P $E 0020 41.26 47.62  0020 41.26 45.30  0020 45.31 47.62  0020 34.95 37.50  0020 84.20 85.70  0020 17.85 18.60  0020 81.42 85.10
} < /dev/null > webserve/travail/derush/ecoutes_1102a.txt 2>&1
echo "ECOUTES A FINIES" >> webserve/travail/derush/ecoutes_1102a.txt
