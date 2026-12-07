#!/bin/zsh
# 09/11 23h10 : aigus de Winning -9 dB sous la parole (caisse claire / charleston sur les consonnes ; musicbed aigus_sous_voix_db) -> bandes-son
# refaites et recollées sur le rendu des vidéos qui ont Winning (hors réactions, où la musique est muette avant le temps fort)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
for spec in "v28_92k_carrefour v28_v2 Webserve_V28_92kCarrefour v5 v4" "v13_top_0001_hommes v13_v2 Webserve_V13_TopHommes v5 v4" "v15_productivite_semaine v15_v3 Webserve_V15_Productivite v5 v4" "v20_retourne_a_l_interim v20_v2 Webserve_V20_RetourneInterim v5 v4" "v14_faire_la_tache v14_v4 Webserve_V14_FaireLaTache v7 v6" "v23_3_signes_associe v23_v3 Webserve_V23_3SignesAssocie v6 v5"; do
  set -- ${=spec}; V=webserve/videos/$1; X=webserve/exports/$1
  echo "######## $1 $(date +%H:%M)"
  rm -f $V/assets/mix_[A-D]_*.wav
  work/.venv/bin/python $V/plan.py </dev/null 2>&1 | grep -c "bande-son"
  work/.venv/bin/python webserve/kit_ws/export_ws.py $V renders/$2.mp4 ${3}_$4 </dev/null 2>&1 | grep -E "LUFS|refus|ÉCHEC|Error" | cut -c1-150
  if ls $X/*_${4}_*.mp4 >/dev/null 2>&1; then rm -f $X/*_${5}_*.mp4; fi
  ls $X | tr '\n' ' '; echo
done
work/.venv/bin/python kit/masquage_mix.py webserve/videos/v28_92k_carrefour webserve/videos/v13_top_0001_hommes webserve/videos/v15_productivite_semaine webserve/videos/v20_retourne_a_l_interim webserve/videos/v14_faire_la_tache webserve/videos/v23_3_signes_associe 2>&1 | grep -v -E "Warning|Fetching" | grep -E "^==|Winning|->"
echo FINI $(date +%H:%M)
