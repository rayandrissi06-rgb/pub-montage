#!/bin/zsh
# après la chaîne voix : remonte la voix + les mots de p03 (texte de m104 sans « et », 06/11), puis texte_attendu
export HF_HUB_OFFLINE=1; setopt pipefail
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
PY=work/.venv/bin/python; KD="client Rayan/diag renov /kit_diag"; P="client Rayan/alpes tcr/pubs/p03_pierre_pise"
while pgrep -f "alpes tcr/outils/voix_complete.s[h]" >/dev/null; do sleep 5; done
$PY -c "import json,sys; p=sys.argv[1]; c=json.load(open(p+'/voix.json')); open(p+'/build/attendu.txt','w').write(' '.join(k[1] for k in c['keep'])+'\n')" "$P"
zsh "client jordan webserve/outils/attendre_machine.sh" >/dev/null; $PY "$KD/voix.py" "$P" --no-check 2>&1 | grep -v "Malloc\|Fetching" | tail -2
zsh "client jordan webserve/outils/attendre_machine.sh" >/dev/null; $PY "$KD/mots.py" "$P" 2>&1 | grep -v "Malloc\|Fetching" | tail -2
$PY "client Rayan/BT services/outils/fin_tenue.py" "$P"
zsh "client jordan webserve/outils/attendre_machine.sh" >/dev/null; $PY kit/texte_attendu.py "$P" --attendu "$P/build/attendu.txt" 2>&1 | grep -v "Malloc\|Fetching" | tail -8
echo REFAIT
