#!/bin/zsh
# Voix ENREGISTRÉE des pubs PRO&TOIT (Cameron) (copie de tgc jf toiture/outils/voix_complete.sh, 12/11), de bout en bout (même chaîne que BT Services, 06/11) — chaque étape lourde attend la machine :
#   1. rush débruité (DeepFilterNet, cache travail/<voix>_debruite.wav)   2. bornes au vrai silence (BT services/outils/bornes_fines.py)
#   3. par pub : voix.py (montage + relecture), mots.py, fin tenue 1,1 s, reprises_fines, doublons, texte_attendu
#   4. fins de mots (fins_morceaux.py)   5. écoute isolée des alertes reprises_fines (ecoute_alertes.py)
# usage (racine) : zsh "Client Mathis/Cameron/outils/voix_complete.sh" p01_eau_de_javel p02_prix_trop_bas p03_rappel_personnel
export HF_HUB_OFFLINE=1; setopt pipefail
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"; J="Client Mathis/Cameron"; BT="client Rayan/BT services/outils"
tour() { zsh "client jordan webserve/outils/attendre_machine.sh" </dev/null >/dev/null; }
P=("$J/pubs/"${^@})
SRC=$($PY -c "import json,sys; print(json.load(open(sys.argv[1]))['src'])" "$J/travail/voix_$(basename $P[1]).avant_bornes.json")   # la source des listes AVANT bornes (06/11 : voix_AB)
DEN="$J/travail/$(basename "${SRC%.*}")_debruite.wav"
if [ ! -f "$DEN" ]; then
  tour; echo "=== débruitage $(date +%T)"; TMP=$(mktemp -d)
  ffmpeg -v error -y -i "$SRC" -ac 1 -ar 48000 -af volume=-3dB -c:a pcm_s16le "$TMP/w.wav" && work/outils/deepfilter/deep-filter -D -o "$TMP/o" "$TMP/w.wav" >/dev/null 2>&1 && mv "$TMP/o/w.wav" "$DEN"
  rm -rf "$TMP"; [ -f "$DEN" ] || { echo "⚠ débruitage raté : on s'arrête"; exit 1; }
fi
for p in $P; do rm -f "$p/MAQUETTE.txt" "$p/words.json" "$p/build/voix_segments.json" "$p/assets/voice.wav"; done   # la voix MAQUETTE (outils/maquette.py) disparaît
echo "=== bornes $(date +%T)"
for p in $P; do cp "$J/travail/voix_$(basename $p).avant_bornes.json" "$p/voix.json"; done   # bornes_fines repart toujours des bornes brutes
$PY "$BT/bornes_fines.py" $P </dev/null || exit 1
for p in $P; do
  echo "=== $(basename $p) $(date +%T)"
  $PY -c "import json,sys,os; p=sys.argv[1]; c=json.load(open(p+'/voix.json')); os.makedirs(p+'/build',exist_ok=True); open(p+'/build/attendu.txt','w').write(' '.join(k[1] for k in c['keep'])+'\n')" "$p"
  tour; $PY "$KD/voix.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" || exit 1
  tour; $PY "$KD/mots.py" "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -3
  $PY "$BT/fin_tenue.py" "$p" </dev/null
  tour; $PY kit/reprises_fines.py --pub "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  tour; $PY kit/doublons.py "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -8
  tour; $PY kit/texte_attendu.py "$p" --attendu "$p/build/attendu.txt" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | tail -14
  tour; $PY kit/fins_avalees.py "$p" </dev/null 2>&1 | grep -v "Malloc\|Fetching" | grep -E "AVALÉ|^->"   # 16/11 : « glissé » avalé dans la prise (témoin obligatoire)
done
echo "=== fins de mots $(date +%T)"; tour
$PY "$BT/fins_morceaux.py" "$SRC" $P </dev/null 2>&1
for p in $P; do $PY kit/garde_coupes.py --auto "$p" </dev/null 2>&1 | grep -v Fetching; done   # garde-fou (07/11) : BLOQUANT = export refusé
echo "=== écoute des alertes $(date +%T)"; tour
$PY "$BT/ecoute_alertes.py" $P </dev/null 2>&1 | grep -v "Malloc\|Fetching"
echo "=== TOUT FINI $(date +%T)"
