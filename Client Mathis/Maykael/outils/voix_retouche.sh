#!/bin/zsh
# Retouche des bornes d'une voix DÉJÀ passée par voix_complete.sh (rush débruité en cache) : pour chaque pub, liste avant_bornes ->
# voix.json, bornes_fines, voix.py (+ relecture), mots.py, fin tenue, doublons, texte_attendu ; puis fins de mots et garde-fou.
# (Pas de reprises_fines ni d'écoute des alertes : déjà faites sur les mêmes prises ; seules des bornes ont bougé.)
# usage (racine) : zsh "Client Mathis/Maykael/outils/voix_retouche.sh" p01_eau_de_javel …
export HF_HUB_OFFLINE=1; setopt pipefail
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"; J="Client Mathis/Maykael"; BT="client Rayan/BT services/outils"
tour() { zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null; }
P=("$J/pubs/"${^@})
SRC=$($PY -c "import json,sys; print(json.load(open(sys.argv[1]))['src'])" "$J/travail/voix_$(basename $P[1]).avant_bornes.json")
for p in $P; do cp "$J/travail/voix_$(basename $p).avant_bornes.json" "$p/voix.json"; done
echo "=== bornes $(date +%T)"; $PY "$BT/bornes_fines.py" $P </dev/null || exit 1
for p in $P; do
  echo "=== $(basename $p) $(date +%T)"
  $PY -c "import json,sys,os; p=sys.argv[1]; c=json.load(open(p+'/voix.json')); open(p+'/build/attendu.txt','w').write(' '.join(k[1] for k in c['keep'])+'\n')" "$p"
  tour; $PY "$KD/voix.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" || exit 1
  tour; $PY "$KD/mots.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -2
  $PY "$BT/fin_tenue.py" "$p" </dev/null
  tour; $PY kit/doublons.py "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -4
  tour; $PY kit/texte_attendu.py "$p" --attendu "$p/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -10
done
echo "=== fins de mots $(date +%T)"; tour
$PY "$BT/fins_morceaux.py" "$SRC" $P </dev/null 2>&1
for p in $P; do $PY kit/garde_coupes.py --auto "$p" </dev/null 2>&1 | grep -v Fetching; done
echo "=== TOUT FINI $(date +%T)"
