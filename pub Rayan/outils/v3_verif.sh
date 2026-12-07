#!/bin/zsh
# Contrôle de chaque pub v3 à la fin de sa DERNIÈRE fabrication : regard sur l'export + blancs aux raccords. Journal : v3_verif.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
verif() {  # $1 = pub, $2 = journal de la file, $3 = export
  until grep -qE "^(OK fabrication|ÉCHEC) $1" "pub Rayan/outils/$2" 2>/dev/null; do sleep 20; done
  echo "===== $1 $(date +%T) : $(grep -E "^(OK fabrication|ÉCHEC) $1" "pub Rayan/outils/$2" | tail -1)"
  $P "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/$1" "pub Rayan/exports/$1/$3" 2>/dev/null
  $P "pub Rayan/outils/blancs_raccords.py" "pub Rayan/ads/$1" | grep -E "<--|^->"
}
verif ad21 v3_ad21b.log Signe_Ad21_Immo_Direct_v3_A_movingup.mp4
verif ad23 v3_ad23b.log Signe_Ad23_Immo_Agressif_v3_A_exile.mp4
verif ad18 v3_ad18b.log Signe_Ad18_Webinaire_Exposition_v3_D_sansmusique.mp4
verif ad19 v3_ad19b.log Signe_Ad19_Webinaire_LaSeuleFois_v3_D_sansmusique.mp4
until grep -q "^FIN" "pub Rayan/outils/v3_fin.log" 2>/dev/null; do sleep 20; done
verif ad20 v3_fin.log Signe_Ad20_Webinaire_PiegeArnaque_v3_D_sansmusique.mp4
verif ad22 v3_fin.log Signe_Ad22_Immo_Educatif_v3_A_fadedinflorence.mp4
echo "FIN contrôles $(date +%T)"
