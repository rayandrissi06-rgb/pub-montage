#!/bin/zsh
# 05/11 : v22 / v17 -> voix, fins de mots avec écoute auto (--appliquer --ecoute), doublements ; puis écoutes isolées de la v12.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
O=webserve/travail/derush/controles_tab_1105.txt; : > $O
for v in v22_entourage_cheat_code v17_bien_rapide_pas_cher; do V=webserve/videos/$v
  echo "===== $v" >> $O
  work/.venv/bin/python kit/bake_voice.py $V < /dev/null >> $O 2>&1
  work/.venv/bin/python kit/fins_de_mots.py $V --appliquer --ecoute < /dev/null 2>&1 | grep -E "!!|->|propre|écoute" >> $O
  work/.venv/bin/python kit/fins_de_mots.py $V < /dev/null 2>&1 | grep -E "!!|propre" >> $O
  work/.venv/bin/python kit/doublons.py $V < /dev/null 2>&1 | grep -E "^==|!!" >> $O
done
A=voix:webserve/videos/v22_entourage_cheat_code
work/.venv/bin/python webserve/kit_ws/ecoute.py $A 31.5 35.8 $A 33.5 35.8 $A 64.5 70.0 $A 66.8 70.0 < /dev/null >> $O 2>&1
echo "CONTRÔLES TABLETTES FINIS" >> $O
zsh webserve/travail/ecoutes_v12_1105.sh
