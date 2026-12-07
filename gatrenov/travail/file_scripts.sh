#!/bin/zsh
# file autonome des 3 vidéos du nouveau script (2026-11-02) : une fabrication après l'autre
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for j in "gatrenov/pubs/s1_interlocuteur|GhattRenov_Script1_Interlocuteur" "gatrenov/pubs/s2_devis|GhattRenov_Script2_Devis" "gatrenov/pubs/s3_acheteurs|GhattRenov_Script3_Acheteurs"; do
  zsh gatrenov/outils/fabriquer.sh "$j" --sans-bande
done
