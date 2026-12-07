#!/bin/zsh
# Contrôles AVANT fabrication de chaque vidéo du 02/11 (après la v22) — mêmes étapes et mêmes verrous que kit_ws/fabriquer.sh, sans rendu :
# fins de mots (rush débruité, corrige ce qui est sûr, --ecoute) -> doublements -> 1ers mots accrochés -> relecture reprises.py -> verrou reprises.
# Résultats : <vidéo>/build/controles.log ; résumé ici. Une étape lourde à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
end=$((SECONDS+18000)); until grep -q "H FINI" webserve/travail/file_h_1102.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
P=work/.venv/bin/python
for N in v13_top_0001_hommes v14_faire_la_tache v15_productivite_semaine v17_bien_rapide_pas_cher v18_3_points_elite v20_retourne_a_l_interim \
         v23_3_signes_associe v24_reve_associe v25_associe_argent v28_92k_carrefour v27_investis_cerveau v29_vingtaine v22_entourage_cheat_code; do
  V=webserve/videos/$N; [ -f $V/ATTENTE ] && continue
  {
  echo "== fins de mots (--appliquer --ecoute)"; $P kit/fins_de_mots.py $V --appliquer --ecoute
  echo "== fins de mots (contrôle)"; $P kit/fins_de_mots.py $V; echo "code $?"
  echo "== doublements"; $P kit/doublons.py $V; echo "code $?"
  echo "== premiers mots"; $P webserve/kit_ws/accrocher_mots.py $V | tail -3
  echo "== relecture reprises.py"; $P webserve/kit_ws/reprises.py $V | grep -E ">>>|alerte|->"
  echo "== verrou reprises"; $P webserve/kit_ws/reprises_verifiees.py $V; echo "code $?"
  } < /dev/null > $V/build/controles.log 2>&1
  echo "$N : fins $(grep -A30 'contrôle)' $V/build/controles.log | grep -m1 '^code')  doublons $(grep -A200 '== doublements' $V/build/controles.log | grep -m1 '^code')  reprises $(tail -1 $V/build/controles.log)"
done
echo "CONTROLES FINIS"
