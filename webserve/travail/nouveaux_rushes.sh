#!/bin/zsh
# Nouveaux rushes webserve (b-rolls ou scripts) : pour chaque rush de webserve/rush pas encore traité
#   son 16 kHz (travail/audio/NNNN.wav) + transcription complète (work/mlx_tr.py, modèle moyen ; travail/tr/) + catalogue d'images (travail/broll/cat_NNNN.jpg :
#   une image toutes les 3 s (images clés seulement : 4K DJI ×20 plus rapide), 8 par ligne, de gauche à droite : case k = seconde 3k ; ffmpeg n'a pas drawtext, d'où cette règle).
# Lancer depuis n'importe où :  zsh webserve/travail/nouveaux_rushes.sh
setopt nullglob
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
T=webserve/travail; nouveaux=()
for f in webserve/rush/*.MP4 webserve/rush/*.mp4 webserve/rush/*.MOV webserve/rush/*.mov; do
  [ -f "$f" ] || continue
  n=$(work/.venv/bin/python -c "import sys; sys.path.insert(0,'kit'); import paths; print(paths.rush_num(sys.argv[1]))" "$f")
  [ -f $T/audio/$n.wav ] && continue
  ffmpeg -v error -y -i "$f" -vn -ac 1 -ar 16000 -c:a pcm_s16le $T/audio/$n.wav < /dev/null
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); rows=$(( (${d%.*} / 3) / 8 + 1 ))
  ffmpeg -v error -y -skip_frame nokey -i "$f" -vf "fps=1/3,scale=320:320:force_original_aspect_ratio=decrease,pad=320:320:(ow-iw)/2:(oh-ih)/2,tile=8x${rows}" \
         -frames:v 1 -update 1 $T/broll/cat_$n.jpg < /dev/null
  echo "$n : ${d%.*} s, son + catalogue ok"; nouveaux+=$T/audio/$n.wav
done
(( ${#nouveaux} )) && work/.venv/bin/python work/mlx_tr.py $T/tr $nouveaux
echo "TERMINÉ (${#nouveaux} nouveaux rushes)"
