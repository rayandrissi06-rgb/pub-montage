#!/bin/zsh
# 09/11 : nouveau mixage (intros Winning / Exile -4 dB, creux d'aigus en fin de phrase) sur les vidéos déjà exportées : on refait les
# bandes-son (plan.py) et on les recolle sur le rendu existant (export_ws.py) — pas de nouveau rendu d'image
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
echo "######## v12 (fabrication, refusée dans la file pour 3 « merci » inventés, tranchés le 09/11) $(date +%H:%M)"
zsh webserve/kit_ws/fabriquer_tab.sh v12_organiser_mon_temps v2 Webserve_V12_OrganiserMonTemps v1 2>&1 | grep -E "LUFS|ÉCHEC|ÉCHOUÉ|refus|== v|BLOQUANT" | cut -c1-170
echo "######## v25 (redite « Donc je sais » retirée le 09/11) $(date +%H:%M)"
zsh webserve/kit_ws/fabriquer.sh v25_associe_argent v4 Webserve_V25_AssocieArgent v3 2>&1 | grep -E "LUFS|ÉCHEC|ÉCHOUÉ|refus|== v|BLOQUANT" | cut -c1-170
for spec in "v28_92k_carrefour v28_v2 Webserve_V28_92kCarrefour v3 v2" "v20_retourne_a_l_interim v20_v2 Webserve_V20_RetourneInterim v3 v2" "v13_top_0001_hommes v13_v2 Webserve_V13_TopHommes v3 v2" "v14_faire_la_tache v14_v4 Webserve_V14_FaireLaTache v5 v4" "v23_3_signes_associe v23_v3 Webserve_V23_3SignesAssocie v4 v3" "v29_vingtaine v29_v4 Webserve_V29_Vingtaine v5 v4"; do
  set -- ${=spec}; V=webserve/videos/$1; X=webserve/exports/$1
  echo "######## $1 $(date +%H:%M)"
  rm -f $V/assets/mix_[A-D]_*.wav
  work/.venv/bin/python $V/plan.py </dev/null 2>&1 | grep -c "bande-son"
  work/.venv/bin/python webserve/kit_ws/export_ws.py $V renders/$2.mp4 ${3}_$4 </dev/null 2>&1 | grep -E "LUFS|refus|ÉCHEC|Error" | cut -c1-150
  if ls $X/*_${4}_*.mp4 >/dev/null 2>&1; then rm -f $X/*_${5}_*.mp4; fi
  ls $X | tr '\n' ' '; echo
done
echo "######## v27 $(date +%H:%M)"
zsh webserve/kit_ws/fabriquer.sh v27_investis_cerveau v2 Webserve_V27_InvestisCerveau v1 2>&1 | grep -E "LUFS|ÉCHEC|ÉCHOUÉ|refus|== v|BLOQUANT" | cut -c1-170
echo FINI $(date +%H:%M)
