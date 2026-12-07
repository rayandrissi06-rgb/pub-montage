#!/bin/zsh
# (</dev/null : sinon ffmpeg lit la liste ci-dessous et la boucle saute des vidéos)
# Export des 7 vidéos avec les 4 musiques « vidéo de valeur TikTok », style Feeling Blue (2026-10-21) — image inchangée, seules les bandes-son changent.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
ONLY="A_FeelingBlue,B_RiseInLight,C_BreatheAndBegin,D_QuietlyBecoming"
while IFS='|' read v r p; do
  echo "=== $v $(date +%T)"
  work/.venv/bin/python "webseve valeur tablette/kit_tab/export_tab.py" "webseve valeur tablette/videos/$v" "renders/$r" "$p" --only "$ONLY" </dev/null || echo "!! ÉCHEC $v"
done <<'L'
v01_ads_funnel_profil|v01_v1.mp4|Webserve_Tablette_V01_AdsFunnelProfil_v1
v02_pied_dans_la_porte|v02_v1.mp4|Webserve_Tablette_V02_PiedDansLaPorte_v1
v03_upsell_onboarding|v03_v3.mp4|Webserve_Tablette_V03_Upsell_v3
v04_offre_irresistible|v04_v1.mp4|Webserve_Tablette_V04_OffreIrresistible_v1
v05_h2h_human_to_human|v05_v1.mp4|Webserve_Tablette_V05_H2H_v1
v06_cout_inaction|v06_v1.mp4|Webserve_Tablette_V06_CoutInaction_v1
v07_cac_speed_to_lead|v07_v2.mp4|Webserve_Tablette_V07_SpeedToLead_v2
L
echo "FIN $(date +%T)"
