#!/bin/zsh
# Chaîne de la voix des pubs de l'avocate, une pub après l'autre (une étape lourde à la fois, 16 Go) :
# montage + relecture (kit_diag/voix.py), mots (kit_diag/mots.py), puis contrôles communs (reprises_fines, doublons, texte_attendu).
# usage (racine) : "avocat /outils/voix_4pubs.sh" p01_courrier p02_samira …
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"
for p in "$@"; do
  P="avocat /pubs/$p"
  echo "=== $p $(date +%H:%M:%S)"
  $PY - "$P" <<'PY' </dev/null
import json, sys
p = sys.argv[1]; cfg = json.load(open(f"{p}/voix.json"))
import os; os.makedirs(f"{p}/build", exist_ok=True)
open(f"{p}/build/attendu.txt", "w").write(" ".join(k[1] for k in cfg["keep"]) + "\n")
PY
  $PY "$KD/voix.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  $PY "$KD/mots.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  $PY kit/reprises_fines.py --pub "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -4
  $PY kit/doublons.py "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -6
  $PY kit/texte_attendu.py "$P" --attendu "$P/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -12
done
echo "=== FINI $(date +%H:%M:%S)"
