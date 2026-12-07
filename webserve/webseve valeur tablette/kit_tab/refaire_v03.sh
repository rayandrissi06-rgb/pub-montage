#!/bin/zsh
# V3 v3 (2026-10-20) : coupes au vrai silence (voix, mots, reprises déjà refaits et relus) -> plans + mixages, bandes, rendu, export ;
# les fichiers v2 (refusés : reprise à 0:58, fins de mots coupées) sont supprimés une fois la v3 exportée.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail"
V="webseve valeur tablette/videos/v03_upsell_onboarding"; A="webseve valeur tablette/kit_tab/attendre.sh"; X="webseve valeur tablette/exports/v03_upsell_onboarding"
work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" "$V" --apercu 2>&1 | grep "1re encre"
work/.venv/bin/python "$V/plan.py" 2>&1 | grep -E "composition|ATTENTION"
zsh "$A"; work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_cam.py" "$V" 2>&1 | grep -v WARN | tail -1
zsh "$A"; work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" "$V" 2>&1 | tail -1
zsh "$A"; rm -f "$V/renders/v03_v3.mp4"; (cd "$V" && cp assets/mix_A_LastMinuteStudy.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v03_v3.mp4 > renders/render.log 2>&1)
if [ -f "$V/renders/v03_v3.mp4" ]; then
  work/.venv/bin/python "webseve valeur tablette/kit_tab/export_tab.py" "$V" renders/v03_v3.mp4 Webserve_Tablette_V03_Upsell_v3 | tail -6
  ls "$X/"*_v3_D_*.mp4 >/dev/null 2>&1 && rm -f "$X/"*_v2_*.mp4
fi
echo "== v03 v3 : $(ls "$X")"
