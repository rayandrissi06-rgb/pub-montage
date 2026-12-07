#!/bin/zsh
# Envoi Drive de la pub 22 (dossier « imo ») après l'envoi des 21 et 23. Journal : immo_envoi_2.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 92539 2>/dev/null; do sleep 10; done
"pub Rayan/outils/envoi_drive.sh" 1UTKWNXbb6_rwLBtTD20Ob8cTq0uzWtVj "pub Rayan/exports/ad22"
