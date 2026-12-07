#!/bin/zsh
# File 7 du 18/11 : après la file 6 (masquage 19/18/20) : ré-export de la 18 (tics du compteur retirés), masquage de la 18 refait, puis
# envoi des pubs webinaire dans le dossier Drive « webi » si aucun mot n'est masqué.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"; A="pub Rayan/ads/ad18"
while kill -0 68041 2>/dev/null; do sleep 15; done
"$POLI" $P kit/export.py "$A" renders/ad18_v1.mp4 Signe_Ad18_Webinaire_Exposition_v1 < /dev/null 2>&1 | tail -5
echo "===== masquage ad18 (2) $(date +%T)"
"$POLI" $P kit/masquage_mix.py "$A" < /dev/null 2>&1 | grep -v -E "Fetching|machine libre" | tee "$A/masquage_2.log"
grep -q "MASQUÉ" "$A/masquage_2.log" && { echo "MASQUAGE encore sur la 18 : envoi suspendu"; exit 1; }
grep -q "MASQUÉ" "pub Rayan/outils/webi_file_6.log" && grep "MASQUÉ" "pub Rayan/outils/webi_file_6.log" | grep -v "A_exile          40.0- 52.0" && { echo "MASQUAGE sur une autre pub : envoi suspendu"; exit 1; }
"pub Rayan/outils/envoi_drive.sh" 1kQm410ovpNpjv5hWSWNDhviB2X9DFuEP "pub Rayan/exports/ad18" "pub Rayan/exports/ad19" "pub Rayan/exports/ad20"
echo "FIN file 7 $(date +%T)"
