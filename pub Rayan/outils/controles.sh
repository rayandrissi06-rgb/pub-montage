#!/bin/zsh
# Contrôles avant rendu (règles communes) pour chaque pub : texte complet vs attendu, doublements, reprises cachées, fins de mots.
# Chaque étape lourde passe par poli.sh. usage : controles.sh ad15 ad16 …   (logs : <pub>/controles.log)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
for a in "$@"; do
  A="pub Rayan/ads/$a"; L="$A/controles.log"; : > "$L"
  $P -c "import json; e=json.load(open('$A/edl.json')); ids=[s['id'].rstrip(chr(39)) for s in e['segments']]; open('$A/attendu.txt','w').write(' '.join(s['text'] for k, s in enumerate(e['segments']) if k == 0 or ids[k] != ids[k-1]))"   # 07/11 : S7, S7', S7''… = un seul texte
  for cmd in "kit/texte_attendu.py|$A|--attendu|$A/attendu.txt" "kit/doublons.py|$A" "kit/reprises_fines.py|$A/assets/voice.wav|$A/attendu.txt" "kit/fins_de_mots.py|$A"; do
    args=("${(@s:|:)cmd}")
    echo "===== ${args[1]} $(date +%T)" >> "$L"
    "pub Rayan/outils/poli.sh" $P "${args[@]}" < /dev/null >> "$L" 2>&1
    echo "(code $?)" >> "$L"
  done
  echo "OK contrôles $a $(date +%T)"
done
echo "FIN contrôles $(date +%T)"
