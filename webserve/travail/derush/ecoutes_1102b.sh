#!/bin/zsh
# Écoutes isolées v17 (0022) : mots « étirés » par Whisper (reprise cachée ?) et fin « en travaillant (moins) »
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+7200)); until grep -q "ECOUTES A FINIES" webserve/travail/derush/ecoutes_1102a.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E=webserve/kit_ws/ecoute.py; P=work/.venv/bin/python
{
$P $E 0022 349.77 351.40  0022 351.40 354.85  0022 282.97 285.15  0022 285.15 287.65  0022 329.82 333.28  0022 317.92 321.55  0022 84.20 93.70  0022 379.47 384.40
} < /dev/null > webserve/travail/derush/ecoutes_1102b.txt 2>&1
echo "ECOUTES B FINIES" >> webserve/travail/derush/ecoutes_1102b.txt
