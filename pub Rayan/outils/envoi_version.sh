#!/bin/zsh
# Envoi d'une nouvelle version sur le Drive : dans le dossier, l'ancienne version est RANGÉE (déplacée, pas supprimée) dans
# « <ancienne> (ancienne version) », puis la nouvelle est copiée ; contrôle par empreinte. usage : envoi_version.sh <id> v2 v3 <exports…>
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
DEST=$1; OLD=$2; NEW=$3; shift 3
echo "===== rangement des $OLD $(date +%T)"
rclone move gdrive: "gdrive:$OLD (ancienne version)" --drive-root-folder-id "$DEST" --filter "- * (ancienne version)/**" --filter "+ *_${OLD}_*.mp4" --filter "- **" --stats 0 < /dev/null 2>&1 | grep -v client_id | tail -3
for d in "$@"; do
  echo "===== envoi $d $(date +%T)"
  rclone copy "$d" gdrive: --drive-root-folder-id "$DEST" --include "*_${NEW}_*.mp4" --transfers 2 --stats 0 < /dev/null 2>&1 | grep -v client_id | tail -3
  rclone check "$d" gdrive: --drive-root-folder-id "$DEST" --include "*_${NEW}_*.mp4" --one-way < /dev/null 2>&1 | grep -v client_id | grep -E "differences|matching|ERROR"
done
echo "===== contenu $(date +%T)"; rclone lsl gdrive: --drive-root-folder-id "$DEST" --max-depth 1 < /dev/null 2>/dev/null | sort -k4 | awk '{print $1, $4}'
echo "FIN envoi $(date +%T)"
