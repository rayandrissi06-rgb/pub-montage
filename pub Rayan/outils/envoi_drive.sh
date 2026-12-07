#!/bin/zsh
# Envoi des exports finaux sur le Drive (rclone, remote « gdrive ») : envoi_drive.sh <id du dossier Drive> <dossier d'export> …
# Copie (sans rien supprimer côté Drive), vérifie ensuite la présence et la taille de chaque fichier.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
DEST=$1; shift
for d in "$@"; do
  echo "===== envoi $d $(date +%T)"
  rclone copy "$d" gdrive: --drive-root-folder-id "$DEST" --include "*.mp4" --transfers 2 --stats 0 < /dev/null 2>&1 | grep -v "client_id" | tail -3
done
echo "===== contrôle $(date +%T)"
rclone lsl gdrive: --drive-root-folder-id "$DEST" < /dev/null 2>/dev/null | sort -k4
echo "FIN envoi $(date +%T)"
