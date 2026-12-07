#!/bin/zsh
# Écoutes isolées v22 (0067, méthode improvisée, fenêtres calées sur les pauses) + v18 (0063 « vulnérable »)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+7200)); until grep -q "ECOUTES D FINIES" webserve/travail/derush/ecoutes_1102d.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E=webserve/kit_ws/ecoute.py; P=work/.venv/bin/python
{
$P $E 0063 61.02 64.85  0063 63.50 64.85
$P $E 0067 30.80 39.95  0067 30.80 35.80  0067 55.10 60.10  0067 66.10 70.50
$P $E 0067 79.70 87.70  0067 87.75 91.60  0067 91.60 93.40  0067 93.40 95.45  0067 95.50 98.70  0067 98.90 102.70  0067 102.90 107.75
$P $E 0067 108.90 114.70  0067 114.90 118.95  0067 119.05 124.85  0067 124.90 130.00  0067 130.30 135.60  0067 138.80 145.50
$P $E 0067 145.90 150.80  0067 151.10 156.70  0067 156.75 160.05  0067 160.50 164.45  0067 164.50 172.95  0067 173.10 180.35
$P $E 0067 180.40 186.05  0067 187.30 192.60  0067 192.80 198.80  0067 199.95 206.80  0067 207.00 213.20  0067 213.30 216.00
} < /dev/null > webserve/travail/derush/ecoutes_1102e.txt 2>&1
echo "ECOUTES E FINIES" >> webserve/travail/derush/ecoutes_1102e.txt
