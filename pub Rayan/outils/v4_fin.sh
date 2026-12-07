#!/bin/zsh
# v4 (20/11) : fin du dernier mot recalée (musique) -> export seul des 19 et 22 (image identique) ; tenue finale rendue -> 18 et 20 refaites.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
for x in "ad19 Signe_Ad19_Webinaire_LaSeuleFois_v4" "ad22 Signe_Ad22_Immo_Educatif_v4"; do
  set -- ${=x}; echo "===== export $1 $(date +%T)"
  "$POLI" $P kit/export.py "pub Rayan/ads/$1" "renders/$1_v4.mp4" $2 < /dev/null > "pub Rayan/ads/$1/export_v4b.log" 2>&1 && grep -q "OK" "pub Rayan/ads/$1/export_v4b.log" && ! grep -q "HORS CIBLE\|ERREUR" "pub Rayan/ads/$1/export_v4b.log" && echo "OK export $1" || echo "ÉCHEC export $1"
done
"pub Rayan/outils/v4_file.sh" ad18 ad20
for a in ad18 ad20; do
  f=( "pub Rayan/exports/$a"/*_v4_D_sansmusique.mp4(N) ); [ -n "$f" ] || continue
  "$POLI" $P "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/$a" "$f[1]" --refaire < /dev/null 2>&1 | grep -v "machine libre"
done
echo "FIN TOUT $(date +%T)"
