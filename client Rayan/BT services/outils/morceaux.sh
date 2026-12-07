#!/bin/zsh
# 1re étape de la voix ENREGISTRÉE par l'utilisateur (« voix off/*.m4a ») : découpée en morceaux aux vrais silences, chaque morceau
# transcrit SEUL (une reprise = deux morceaux qui commencent pareil) -> travail/voix/<fichier>.txt / .json (même outil que TGC / GhattRenov).
# BT Services est au rang 5 : attend la machine (attendre_machine.sh), gelé par le gardien dès que webserve travaille.
export HF_HUB_OFFLINE=1   # modèles Whisper en cache : sans ça une vérification réseau peut bloquer (05/11)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; B="client Rayan/BT services"; mkdir -p "$B/travail/voix"
for f in "$B/voix off"/*.(m4a|wav|mp3)(N); do
  b=$(basename "${f%.*}"); [ -f "$B/travail/voix/$b.json" ] && { echo "déjà fait : $b"; continue; }
  zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null
  echo "=== $b $(date +%T)"; $PY "client Rayan/diag renov /outils/morceaux_brut.py" "$f" "$B/travail/voix/$b" </dev/null 2>&1 | grep -v "Fetching\|Malloc" | tail -4
done
echo "=== FINI $(date +%T)"
