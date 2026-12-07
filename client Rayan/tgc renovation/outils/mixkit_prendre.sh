#!/bin/zsh
# téléchargements Mixkit de TGC (licence revérifiée par mixkit.py prendre), jamais en même temps qu'une autre recherche / téléchargement
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
O="client Rayan/tgc renovation/analyse/mixkit"; ST="client Rayan/stock"
prendre() { while pgrep -f "kit_motion/outils/mixkit\.py" >/dev/null; do sleep 5; done
            work/.venv/bin/python "client Rayan/kit_motion/outils/mixkit.py" prendre "$ST" "$O/$1.txt" "${@:2}"; }
prendre chantier 2459
prendre demenager 939
prendre cartons 42137 42119
prendre enfants 4523 4762
echo TOUT_FINI
