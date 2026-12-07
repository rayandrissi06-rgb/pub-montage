#!/bin/zsh
# Envoi des v2 (19/11) sur le Drive : dans chaque dossier, les v1 sont RANGÉES (déplacées, pas supprimées) dans « v1 (ancienne version) »,
# puis les v2 sont copiées ; contrôle final des tailles. usage : envoi_v2.sh <id dossier Drive> <dossier d'export> …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
DEST=$1; shift
echo "===== rangement des v1 $(date +%T)"
rclone move gdrive: "gdrive:v1 (ancienne version)" --drive-root-folder-id "$DEST" --filter "- v1 (ancienne version)/**" --filter "+ *_v1_*.mp4" --filter "- **" --stats 0 < /dev/null 2>&1 | grep -v "client_id" | tail -3
for d in "$@"; do
  echo "===== envoi $d $(date +%T)"
  rclone copy "$d" gdrive: --drive-root-folder-id "$DEST" --include "*_v2_*.mp4" --transfers 2 --stats 0 < /dev/null 2>&1 | grep -v "client_id" | tail -3
done
echo "===== contrôle $(date +%T)"
rclone lsl gdrive: --drive-root-folder-id "$DEST" --max-depth 1 < /dev/null 2>/dev/null | sort -k4
echo "--- rangées :"; rclone lsl "gdrive:v1 (ancienne version)" --drive-root-folder-id "$DEST" < /dev/null 2>/dev/null | wc -l
echo "FIN envoi $(date +%T)"
