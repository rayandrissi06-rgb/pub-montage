#!/bin/zsh
# Lanceur « poli » des étapes lourdes Signé (demande du 06/11 : « ne gêne pas l'autre Claude, tu n'es pas prioritaire ») :
#  1. attend qu'AUCUNE étape lourde ne tourne (vrais processus seulement ; ceux qu'un gardien a mis en pause ne comptent pas, SAUF les
#     miens — « pub Rayan » — qui reprendront : sinon deux de mes étapes lourdes finissaient par tourner ensemble) ;
#  2. au-delà de 45 min d'attente, on avance quand même, MAIS seulement si au moins 3 Go de mémoire sont disponibles (07/11 : l'autre
#     session enchaînait 4 Whisper large à la fois, 170 Mo libres — lancer un rendu là faisait tomber les deux sessions) ;
#  3. lance la commande en priorité abaissée (nice 15 : les autres sessions passent devant ; « taskpolicy -b » ne donnait que les
#     cœurs lents : image de la pub 15 à 2 min par plan, 06/11).
# usage : pub\ Rayan/outils/poli.sh <commande> [args…]     (depuis la racine du projet)
lourd() {
  ps -Ao stat=,command= | awk '$1 !~ /T/ || /pub Rayan/ { $1 = ""; sub(/^ +/, ""); print }' | grep -v -E "^(/bin/)?zsh|^grep|poli\.sh|attendre_machine|priorites\.py" | grep -E \
    "bake_(cam|band|tab|voice|video)|bake\.py|hyperframes(@[0-9.]+)? render|chrome-headless|image2pipe|mlx_whisper|whisper|transcri|reprises|make_words|mots\.py|ecoute|derush|demucs|deep-?filter|fins_de_mots|doublons|texte_attendu|choix_force" \
    >/dev/null
}
dispo_go() {   # mémoire disponible (libre + inactive + spéculative), en Go entiers
  vm_stat | awk '/page size of/ { ps = $8 } /Pages (free|inactive|speculative):/ { gsub(/\./, "", $NF); n += $NF } END { print int(n * ps / 1073741824) }'
}
k=0
while lourd; do
  sleep 5; k=$((k + 1))
  if [ $k -ge 540 ] && [ "$(dispo_go)" -ge 3 ]; then echo "⚠ poli : 45 min d'attente, $(dispo_go) Go disponibles : on lance" >&2; break; fi
done
echo "machine libre $(date +%T) -> $*" >&2
exec nice -n 15 "$@"
