#!/bin/zsh
# Retouches du 07/11 (colorimétrie normale, noms floutés, petits blancs, mot coupé à 49 s de la 16) : voix rebâties puis contrôles.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
for a in ad15 ad15b ad16 ad17; do
  "pub Rayan/outils/poli.sh" $P kit/bake_voice.py "pub Rayan/ads/$a" < /dev/null > "pub Rayan/ads/$a/bake_voice_0711.log" 2>&1 && echo "OK voix $a $(date +%T)" || echo "ÉCHEC voix $a"
done
"pub Rayan/outils/controles.sh" ad15 ad15b ad16 ad17
