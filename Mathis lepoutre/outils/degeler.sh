#!/bin/zsh
# Secours : relance tout processus resté en pause (si prioritaire.sh a été tué avant d'avoir relancé les autres projets).
# Pour arrêter une étape prioritaire, tuer le processus ENFANT seulement (pkill -f "Python.*outils/bouts.py"), jamais le motif
# entier qui touche aussi prioritaire.sh (2026-11-04 : les étapes des autres projets étaient restées gelées).
for pid in $(ps -Ao pid=,stat= | awk '$2 ~ /T/ {print $1}'); do kill -CONT $pid && echo "▶ relancé : $pid $(ps -o command= -p $pid | cut -c1-120)"; done
echo "gelés restants : $(ps -Ao stat= | grep -c T)"
