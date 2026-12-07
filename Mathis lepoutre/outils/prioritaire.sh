#!/bin/zsh
# 2026-11-04 (soir) : Mathis N'EST PLUS prioritaire. Nouvel ordre demandé par l'utilisateur : avocats > Diagonales > Mathis > organique.
# Ce script ne gèle plus rien lui-même (l'ancien : prioritaire_ancien.sh) : il s'assure que le gardien commun kit/priorites.py tourne
# (c'est lui qui met en pause les étapes lourdes des projets moins prioritaires), puis lance la commande.
# usage inchangé : outils/prioritaire.sh <commande …>
R="/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
"$R/work/.venv/bin/python" "$R/kit/priorites.py" --demon >/dev/null 2>&1
exec "$@"
