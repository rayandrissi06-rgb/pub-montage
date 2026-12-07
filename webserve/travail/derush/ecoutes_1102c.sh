#!/bin/zsh
# Écoutes isolées v20 (0063)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+7200)); until grep -q "ECOUTES B FINIES" webserve/travail/derush/ecoutes_1102b.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E=webserve/kit_ws/ecoute.py; P=work/.venv/bin/python
{
$P $E 0063 36.80 38.60  0063 48.77 52.88  0063 177.80 180.40  0063 173.21 180.40  0063 243.70 246.20  0063 146.39 148.90  0063 207.85 213.58  0063 239.78 243.20
} < /dev/null > webserve/travail/derush/ecoutes_1102c.txt 2>&1
echo "ECOUTES C FINIES" >> webserve/travail/derush/ecoutes_1102c.txt
