#!/bin/zsh
# Voltancre, 07/11 : logo détouré proprement (outils/logo_voltancre.py v2) + voix redécoupée au temps EXACT (kit_diag/voix.py : avant,
# « -ss » sur le .m4a tombait 40 ms trop tard -> fins qui mordaient sur l'attaque suivante, garde-fou kit/garde_coupes.py).
# Par pub : voix.py -> mots.py -> fin tenue -> contrôles -> garde-fou ; puis rendu + export (file_rendus.sh : l'export refuse si garde-fou bloquant).
# usage (racine) : zsh "client Rayan/Voltancre/outils/file_logo_0711.sh" p01_borne_2_jours p03_expertise
export HF_HUB_OFFLINE=1; setopt pipefail      # sinon le code du garde-fou se perd dans grep (07/11 : rendu lancé malgré un BLOQUANT)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"; J="client Rayan/Voltancre"; BT="client Rayan/BT services/outils"
tour() { zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null; }
typeset -A NOMS; NOMS=(p01_borne_2_jours Voltancre_P01_Borne_2_Jours p02_parc_bornes Voltancre_P02_Parc_Bornes p03_expertise Voltancre_P03_Expertise)
for n in $@; do
  p="$J/pubs/$n"; echo "=== $n voix $(date +%T)"
  tour; $PY "$KD/voix.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -4 || exit 1
  echo "=== $n mots $(date +%T)"; tour; $PY "$KD/mots.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  $PY "$BT/fin_tenue.py" "$p" </dev/null | tail -2
  echo "=== $n contrôles $(date +%T)"
  tour; $PY kit/reprises_fines.py --pub "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -6
  tour; $PY kit/doublons.py "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -6
  tour; $PY kit/texte_attendu.py "$p" --attendu "$p/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -6
  echo "=== $n garde-fou $(date +%T)"
  tour; $PY kit/garde_coupes.py --auto "$p" </dev/null 2>&1 | grep -v Fetching || { echo "ÉCHEC garde-fou $n : pas de rendu"; continue; }
  echo "=== $n rendu + export $(date +%T)"
  zsh "client Rayan/kit_motion/outils/file_rendus.sh" "$p|${NOMS[$n]}"
done
echo "=== FIN file logo $(date +%T)"
