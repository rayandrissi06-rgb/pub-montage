#!/bin/zsh
# téléchargements Mixkit de TGC JF Toiture dans le stock commun (licence revérifiée par mixkit.py prendre), jamais en même temps
# qu'une autre recherche / un autre téléchargement ; usage (racine) : zsh ".../mixkit_prendre.sh" <liste.txt de chercher> id1 id2 …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while pgrep -f "kit_motion/outils/mixkit\.py" >/dev/null; do sleep 5; done
work/.venv/bin/python "client Rayan/kit_motion/outils/mixkit.py" prendre "client Rayan/stock" "$@"
