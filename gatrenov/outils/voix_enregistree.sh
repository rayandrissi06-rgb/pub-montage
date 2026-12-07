#!/bin/zsh
# Voix ENREGISTRÉE (avec reprises) d'une ou plusieurs pubs GhattRenov, une pub après l'autre (une étape lourde à la fois, 16 Go) :
# montage + relecture (kit_diag/voix.py d'après pubs/<pub>/voix.json), mots (kit_diag/mots.py), puis contrôles communs
# (reprises_fines, doublons, texte_attendu). Morceaux du brut : client Rayan/diag renov /outils/morceaux_brut.py.
# usage (n'importe où) : gatrenov/outils/voix_enregistree.sh s1_interlocuteur s2_devis …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"
for p in "$@"; do
  P="gatrenov/pubs/$p"
  echo "=== $p $(date +%H:%M:%S)"
  $PY - "$P" <<'PY' </dev/null
import json, sys, os
p = sys.argv[1]; cfg = json.load(open(f"{p}/voix.json")); os.makedirs(f"{p}/build", exist_ok=True)
open(f"{p}/build/attendu.txt", "w").write(" ".join(k[1] for k in cfg["keep"]) + "\n")
PY
  $PY "$KD/voix.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching"
  $PY "$KD/mots.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  $PY kit/reprises_fines.py --pub "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  $PY kit/doublons.py "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  $PY kit/texte_attendu.py "$P" --attendu "$P/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -14
done
echo "=== FINI $(date +%H:%M:%S)"
