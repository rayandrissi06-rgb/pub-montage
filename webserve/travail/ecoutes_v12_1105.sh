#!/bin/zsh
# Écoutes isolées des passages « étirés » de la v12 (rush 0018) : 2 fenêtres (la 2e part du milieu : si elle redonne le début = reprise).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
work/.venv/bin/python webserve/kit_ws/ecoute.py \
  0018 135.05 138.95  0018 136.40 138.95  0018 157.70 164.25  0018 160.20 164.25  0018 330.25 334.55  0018 332.10 334.55 \
  0018 309.55 312.40  0018 312.25 316.05  0018 316.00 321.00  0018 318.00 321.00  0018 337.90 340.40  0018 373.45 377.25 \
  0018 389.75 398.45  0018 394.60 398.45  0018 342.10 346.40  0018 286.95 290.30  0018 290.55 301.55  0018 296.10 301.55 \
  0018 363.80 370.70  0018 366.00 370.70  0018 405.70 409.25 \
  < /dev/null > webserve/travail/derush/ecoutes_v12_1105.txt 2>&1
echo FINI >> webserve/travail/derush/ecoutes_v12_1105.txt
