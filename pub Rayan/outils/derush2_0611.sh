#!/bin/zsh
# Dérush bloc par bloc au seuil du rush (fond -34 dB -> -21 ; accroches -17/-18), chaque bloc transcrit seul.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_WHISPER=mlx-community/whisper-medium-mlx
KIT_VAD_DB=-21 "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/derush.py 0012 0010 0011 < /dev/null
KIT_VAD_DB=-17 "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/derush.py 0013 0014 0015 0016 0017 0019 < /dev/null
echo "FIN dérush2 $(date +%T)"
