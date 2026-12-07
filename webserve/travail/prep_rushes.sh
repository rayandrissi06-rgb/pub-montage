#!/bin/zsh
# Préparation commune des nouveaux rushes webserve : son 16 kHz + transcription complète (inventaire des prises)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for n in 0007 0014 0002 0008 0004 0011; do
  f=$(ls webserve/rush/*_${n}_D*.MP4 | head -1)
  [ -f webserve/travail/audio/$n.wav ] || ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 -c:a pcm_s16le webserve/travail/audio/$n.wav < /dev/null
  echo "audio $n ok"
done
work/.venv/bin/python work/mlx_tr.py webserve/travail/tr webserve/travail/audio/0007.wav webserve/travail/audio/0014.wav webserve/travail/audio/0002.wav webserve/travail/audio/0008.wav webserve/travail/audio/0004.wav webserve/travail/audio/0011.wav
echo "PREP TERMINÉE"
