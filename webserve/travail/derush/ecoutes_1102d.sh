#!/bin/zsh
# Écoutes isolées v21 (0064)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+7200)); until grep -q "ECOUTES C FINIES" webserve/travail/derush/ecoutes_1102c.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E=webserve/kit_ws/ecoute.py; P=work/.venv/bin/python
{
$P $E 0064 3.93 7.55  0064 35.61 38.35  0064 92.04 95.80  0064 95.80 98.79  0064 100.45 102.50  0064 67.99 71.13  0064 73.00 75.14  0064 59.50 61.60
} < /dev/null > webserve/travail/derush/ecoutes_1102d.txt 2>&1
echo "ECOUTES D FINIES" >> webserve/travail/derush/ecoutes_1102d.txt
