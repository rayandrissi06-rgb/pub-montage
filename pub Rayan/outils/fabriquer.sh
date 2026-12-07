#!/bin/zsh
# Fabrication d'une pub Signé dont la voix, les mots et les contrôles sont tranchés : plans -> image (bake_video) -> plan.py (zéro alerte)
# -> lint (0 erreur, 0 avertissement) -> rendu -> export -> planche du fichier exporté (1 image / s). Étapes lourdes via poli.sh.
# S'arrête et le dit à la première erreur. usage : fabriquer.sh <ad> <préfixe d'export> [--sans-image]
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; a=$1; A="pub Rayan/ads/$a"; NAME=$2; L="$A/fabrication.log"; : > "$L"
POLI="pub Rayan/outils/poli.sh"
step() { echo "===== $1 $(date +%T)" >> "$L"; }
fail() { echo "ÉCHEC $a : $1 (voir $L)"; echo "ÉCHEC $1" >> "$L"; exit 1; }
step plans; $P "$A/plans.py" "$A" >> "$L" 2>&1 || fail plans
if [[ "$3" != "--sans-image" ]]; then
  step image; "$POLI" $P kit/bake_video.py "$A" < /dev/null >> "$L" 2>&1 || fail image
fi
# regard (19/11) : pour les pubs à voiles (plan.py appelle voiles_auto), les regards hors caméra sont mesurés sur la bande caméra
# qui vient d'être faite (MediaPipe, work/outils/regard) -> regards_detail.json, lu par plan.py
if grep -q "voiles_auto" "$A/plan.py"; then
  step regard; work/outils/regard/venv/bin/python work/outils/regard/regard_mp.py "$A/assets/cam.mp4" --fps 10 --json "$A/regard_mp.json" >> "$L" 2>&1 || fail "mesure du regard"
  $P "pub Rayan/outils/regards_detail.py" "$A" >> "$L" 2>&1 || fail "regards_detail"
fi
# garde-fou des coupes (07/11, tous projets) : aucune coupe qui tranche un mot — avant de perdre un rendu (l'export le revérifie)
step garde; "$POLI" $P kit/garde_coupes.py "$A" < /dev/null >> "$L" 2>&1 || fail "coupe BLOQUANTE (kit/garde_coupes.py, voir $L)"
step plan; $P "$A/plan.py" > "$A/plan.log" 2>&1 || fail plan.py
grep -q "contrôles : aucun élément parasite, aucun sous-titre trop bref" "$A/plan.log" || fail "alertes plan.py"
grep -q "ATTENTION" "$A/plan.log" && fail "ATTENTION dans plan.py"
# coupes calées sur les cartes (20/11, règle tous projets) : aucun changement de plan 0-0,6 s avant l'entrée / après la sortie d'une carte
step cartes; $P "pub Rayan/outils/coupes_cartes.py" "$A" > "$A/coupes_cartes.log" 2>&1; cat "$A/coupes_cartes.log" >> "$L"
grep -q " 0 coupe(s) mal calée(s)" "$A/coupes_cartes.log" || fail "coupe mal calée sur une carte (coupes_cartes.py)"
step lint; (cd "$A" && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 lint < /dev/null) > "$A/lint.txt" 2>&1
grep -q "0 errors, 0 warnings" "$A/lint.txt" || fail lint
step rendu; mkdir -p "$A/renders"; rm -f "$A/renders/${a}_${NAME##*_}.mp4"
"$POLI" zsh -c "cd '$A' && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/${a}_${NAME##*_}.mp4" < /dev/null > "$A/renders/render.log" 2>&1
[ -s "$A/renders/${a}_${NAME##*_}.mp4" ] || fail rendu
[ "$(grep -c PAGEERROR "$A/renders/render.log")" = "0" ] || fail "PAGEERROR au rendu"
step export; "$POLI" $P kit/export.py "$A" "renders/${a}_${NAME##*_}.mp4" "$NAME" < /dev/null >> "$L" 2>&1 || fail export
grep -q "HORS CIBLE\|ERREUR" "$L" && fail "export hors cible"
step planche; for f in "pub Rayan/exports/$a/${NAME}"_*.mp4(N[1]); do
  nice -n 15 ffmpeg -nostdin -v error -y -i "$f" -vf "fps=1,scale=216:384,tile=10x7" -frames:v 1 "$A/renders/planche_export.jpg"
done
echo "OK fabrication $a $(date +%T)"; echo "OK $(date +%T)" >> "$L"
