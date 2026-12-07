#!/bin/zsh
# Voix montée (débruitée) puis mots (Whisper large) pour chaque pub donnée ; chaque étape lourde passe par poli.sh (derrière les autres
# sessions, priorité basse). S'arrête à la première erreur. usage : chaine_voix.sh ad15 ad16 …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_WHISPER=mlx-community/whisper-large-v3-mlx
for a in "$@"; do
  A="pub Rayan/ads/$a"
  "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/bake_voice.py "$A" < /dev/null || { echo "ÉCHEC bake_voice $a"; exit 1; }
  "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/make_words.py "$A" < /dev/null > "$A/make_words.log" 2>&1 || { echo "ÉCHEC make_words $a"; tail -5 "$A/make_words.log"; exit 1; }
  echo "OK voix + mots $a $(date +%T)"
done
echo "FIN chaîne voix $(date +%T)"
