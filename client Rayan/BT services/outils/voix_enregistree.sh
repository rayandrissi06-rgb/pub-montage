#!/bin/zsh
# Voix ENREGISTRÉE (avec reprises) d'une ou plusieurs pubs BT Services, une pub après l'autre, chaque étape lourde à son tour
# (attendre_machine.sh : BT est au rang 5, gelé tant que webserve travaille) : montage + relecture (kit_diag/voix.py d'après pubs/<pub>/voix.json), mots (kit_diag/mots.py), puis
# contrôles communs (reprises_fines, doublons, texte_attendu). Même chaîne que GhattRenov (voix enregistrée, 2026-11-02).
# usage (racine) : zsh "client Rayan/BT services/outils/voix_enregistree.sh" p01_delais_tenus p02_zero_arret p03_direct_selectif
export HF_HUB_OFFLINE=1   # modèles Whisper déjà en cache : sans ça, une vérification réseau peut bloquer (doublons.py figé 14 min le 05/11)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"; T="client Rayan/BT services"
tour() { zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null; }
for p in "$@"; do
  P="$T/pubs/$p"; echo "=== $p $(date +%H:%M:%S)"
  $PY - "$P" <<'PY' </dev/null
import json, sys, os
p = sys.argv[1]; cfg = json.load(open(f"{p}/voix.json")); os.makedirs(f"{p}/build", exist_ok=True)
open(f"{p}/build/attendu.txt", "w").write(" ".join(k[1] for k in cfg["keep"]) + "\n")
PY
  tour; $PY "$KD/voix.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching"
  tour; $PY "$KD/mots.py" "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  tour; $PY kit/reprises_fines.py --pub "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  tour; $PY kit/doublons.py "$P" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  tour; $PY kit/texte_attendu.py "$P" --attendu "$P/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -14
done
echo "=== FINI $(date +%H:%M:%S)"
