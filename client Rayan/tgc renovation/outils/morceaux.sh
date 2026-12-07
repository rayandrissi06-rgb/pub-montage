#!/bin/zsh
# 1re étape de la voix ENREGISTRÉE par l'utilisateur (« voix off/*.m4a|*.wav|*.mp3 ») : chaque fichier découpé en morceaux aux vrais
# silences, chaque morceau transcrit SEUL (une reprise = deux morceaux qui commencent pareil) -> travail/voix/<fichier>.txt / .json.
# Chaque transcription attend son tour (outils/attendre_tour.py : TGC passe après webserve, BT Services et tous les autres).
export HF_HUB_OFFLINE=1   # modèles Whisper déjà en cache : sans ça, une vérification réseau peut bloquer (doublons.py figé 14 min le 05/11)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; T="client Rayan/tgc renovation"; mkdir -p "$T/travail/voix"
for f in "$T/voix off"/*.(m4a|wav|mp3|aac|M4A|WAV|MP3)(N); do
  b=$(basename "${f%.*}"); [ -f "$T/travail/voix/$b.json" ] && { echo "déjà fait : $b"; continue; }
  $PY "$T/outils/attendre_tour.py" </dev/null || exit 1
  echo "=== $b $(date +%T)"; $PY "client Rayan/diag renov /outils/morceaux_brut.py" "$f" "$T/travail/voix/$b" </dev/null 2>&1 | grep -v "Fetching\|Malloc" | tail -4
done
echo "=== FINI $(date +%T)"
