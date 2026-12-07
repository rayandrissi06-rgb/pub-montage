#!/bin/zsh
# Arrête la file du dérush fin dès que 0060 est fini (0018, 0023, 0024, 0066, 0071 attendent la tablette / les reels) -> libère la machine
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/derush/bouts_1102.log
end=$((SECONDS+7200)); until grep -q "0060 fini" $L || grep -q "BOUTS TERMINÉ" $L || [ $SECONDS -gt $end ]; do sleep 5; done
grep -q "BOUTS TERMINÉ" $L && exit 0
pkill -f "bouts_1102.s[h]"; sleep 1; pkill -f "blocs_prise.py 001[8]"; pkill -f "blocs_prise.py 002[34]"
rm -f webserve/travail/derush/bouts_0018.txt
echo "BOUTS TERMINÉ (arrêté après 0060 ; reste 0018 0023 0024 0066 0071 : relancer bouts_1102.sh)" >> $L
