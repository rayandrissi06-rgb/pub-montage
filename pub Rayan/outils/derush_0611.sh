#!/bin/zsh
# Tournage du 06/11 : son des 10 rushes (16 kHz mono, pour l'analyse) puis dérush bloc par bloc.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for n in 0010 0011 0012 0013 0014 0015 0016 0017 0018 0019; do
  src=$(ls "pub Rayan/Rush/"*_${n}_D.MP4)
  [ -f work/audio/$n.wav ] || ffmpeg -nostdin -v error -y -i "$src" -vn -ac 1 -ar 16000 -c:a pcm_s16le work/audio/$n.wav < /dev/null
done
echo "son extrait $(date +%T)"
KIT_WHISPER=mlx-community/whisper-medium-mlx "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/derush.py 0010 0011 0012 0013 0014 0015 0016 0017 0018 0019 < /dev/null
echo "FIN dérush $(date +%T)"
