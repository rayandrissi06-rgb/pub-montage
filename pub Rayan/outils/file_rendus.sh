#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
F="pub Rayan/outils/fabriquer.sh"
"$F" ad15 Signe_Ad15_RouvreSesPortes_v1 --sans-image
"$F" ad15b Signe_Ad15B_RouvreSesPortes_DeuxSemaines_v1 --sans-image
"$F" ad16 Signe_Ad16_TemoignageBenjamin_v1 --sans-image
"$F" ad17 Signe_Ad17_BonjourJeSuisRayan_v1 --sans-image
echo "FIN rendus $(date +%T)"
