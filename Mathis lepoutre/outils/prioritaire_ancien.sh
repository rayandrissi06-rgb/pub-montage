#!/bin/zsh
# Mathis passe AVANT tous les autres projets (demandé le 2026-11-04) : le temps d'une étape lourde de Mathis, les étapes lourdes
# des autres projets (Whisper, reprises, bandes, rendus, ffmpeg) sont mises en pause (SIGSTOP), puis relancées (SIGCONT) à la fin,
# même en cas d'erreur ou d'interruption. Les nouvelles qui démarrent pendant ce temps sont gelées aussi (contrôle toutes les 10 s).
# Les boucles d'attente des autres sessions (attendre_machine.sh) voient nos processus et attendent d'elles-mêmes.
# usage (depuis « Mathis lepoutre/ ») : outils/prioritaire.sh <commande …>
motif='bake_(cam|band|tab)|bake\.py|hyperframes(@[0-9.]+)? render|chrome-headless|image2pipe|mlx_whisper|transcri|reprises|make_words|mots\.py|ecoute|ffmpeg|demucs|deepfilter'
typeset -a gel
moi=$$

descendants() {   # notre arbre de processus : jamais gelé
  local -a todo=($1) tous=($1); local p
  while (( ${#todo} )); do
    p=${todo[1]}; todo=(${todo[2,-1]})
    for c in $(ps -Ao pid=,ppid= | awk -v p=$p '$2 == p {print $1}'); do todo+=$c; tous+=$c; done
  done
  print -l $tous
}

dossier_mathis() {   # processus lancé depuis « Mathis lepoutre/ » (chemins relatifs : rien dans sa ligne de commande) : jamais gelé
  [[ "$(lsof -a -p $1 -d cwd -Fn 2>/dev/null | sed -n 's/^n//p')" == *"Mathis lepoutre"* ]]
}

geler() {
  local -a nous=($(descendants $moi)); local pid cmd
  ps -Ao pid=,command= | grep -v -E "^ *[0-9]+ (/bin/)?(zsh|bash|sh) |Mathis lepoutre|prioritaire\.sh|grep " | grep -E "$motif" |
  while read pid cmd; do
    (( ${nous[(Ie)$pid]} )) && continue
    if (( ${gel[(Ie)$pid]} )); then kill -STOP $pid 2>/dev/null; continue; fi   # déjà à nous : re-geler (une autre instance a pu le relancer)
    dossier_mathis $pid && continue
    kill -STOP $pid 2>/dev/null && gel+=$pid && echo "⏸ en pause : $pid ${cmd[1,140]}"
  done
}

relancer() {
  local pid
  for pid in $gel; do kill -CONT $pid 2>/dev/null && echo "▶ relancé : $pid"; done
  gel=()
}
trap 'relancer' EXIT INT TERM HUP

geler
"$@" &
cmdpid=$!
while kill -0 $cmdpid 2>/dev/null; do
  sleep 10
  geler
done
wait $cmdpid
code=$?
relancer
exit $code
