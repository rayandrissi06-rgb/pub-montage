#!/bin/zsh
# File 5 du 18/11 : (1) la 18 (rendu en cours, fabriquer.sh arrêté) : bandes-son refaites avec la fin muette recalée, garde-fou, export,
# planche ; (2) la 20 refabriquée sans refaire l'image (garde-fou corrigé : fin contrôlée au début du silence final).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"; A="pub Rayan/ads/ad18"; NAME=Signe_Ad18_Webinaire_Exposition_v1
while kill -0 67350 2>/dev/null; do sleep 10; done
echo "===== ad18 rendu fini $(date +%T)"
[ -s "$A/renders/ad18_v1.mp4" ] && [ "$(grep -c PAGEERROR "$A/renders/render.log")" = "0" ] || { echo "ÉCHEC rendu ad18"; exit 1; }
"$POLI" $P kit/garde_coupes.py "$A" < /dev/null || { echo "ÉCHEC garde ad18"; exit 1; }
$P "$A/plan.py" > "$A/plan.log" 2>&1; grep -q "ATTENTION" "$A/plan.log" && { echo "ÉCHEC plan ad18"; exit 1; }
"$POLI" $P kit/export.py "$A" renders/ad18_v1.mp4 "$NAME" < /dev/null 2>&1 | tail -6
f=$(ls "pub Rayan/exports/ad18/${NAME}"_A_*.mp4 | head -1); nice -n 15 ffmpeg -nostdin -v error -y -i "$f" -vf "fps=1,scale=216:384,tile=10x10" -frames:v 1 "$A/renders/planche_export.jpg"
echo "OK export ad18 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad20 Signe_Ad20_Webinaire_PiegeArnaque_v1 --sans-image
echo "FIN file 5 $(date +%T)"
