#!/bin/zsh
# Feu vert de la fabrication dès que les mots de la v27 sont refaits (pas deux Whisper à nous en même temps). Mathis est prioritaire
# (Mathis lepoutre/outils/prioritaire.sh gèle nos étapes lourdes pendant les siennes) : les attentes sont donc longues, c'est normal.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+21600)); while pgrep -f "kit/make_words.py webserve/videos/v27" >/dev/null && [ $SECONDS -lt $end ]; do sleep 15; done
touch webserve/travail/GO_FABRICATION; echo "GO $(date)" >> webserve/travail/file_fabrication_1102.log
