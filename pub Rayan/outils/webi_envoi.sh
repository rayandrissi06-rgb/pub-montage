#!/bin/zsh
# Après le contrôle de masquage (file 6) : envoi des pubs webinaire 18-20 dans le dossier Drive « webi ».
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 68041 2>/dev/null; do sleep 15; done
grep -q "masqu" "pub Rayan/outils/webi_file_6.log" && grep -E "[1-9][0-9]* écart|masqué " "pub Rayan/outils/webi_file_6.log" | grep -v "0 écart" && { echo "MASQUAGE signalé : envoi suspendu"; exit 1; }
"pub Rayan/outils/envoi_drive.sh" 1kQm410ovpNpjv5hWSWNDhviB2X9DFuEP "pub Rayan/exports/ad18" "pub Rayan/exports/ad19" "pub Rayan/exports/ad20"
