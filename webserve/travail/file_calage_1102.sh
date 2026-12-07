#!/bin/zsh
# Calage caméra <-> tablette (enregistrements d'écran iPad du 02/11, MUETS) : scripts 12 (0018), 17 (0060), 22 (0067). Même méthode que la
# vidéo 07 : luminosités de la caméra (kit_tab/lum.py), encre (kit_tab/encre.py), corrélation main / encre (caler_main.py), planche de contrôle
# aux débuts d'écriture (verifier.py --debuts). Après les contrôles avant fabrication. Lancé depuis webserve/ (chemins relatifs des outils).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+21600)); until grep -q "FABRICATION FINIE" travail/file_fabrication_1102.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 20; done
K="../webseve valeur tablette/kit_tab"; P=../work/.venv/bin/python
for spec in "0018 221314 22-13-14 -20 300" "0060 231535 23-15-35 -30 60" "0067 233954 23-39-54 -30 80"; do
  set -- ${=spec}; cam=$1; tab=sr$2
  src=$(ls rush/DJI_*_${cam}_D*.MP4 | grep -v " 2.MP4" | head -1)
  [ -f travail/sync/L_$cam.npy ] || $P "$K/lum.py" "$src" travail/sync/L_$cam.npy < /dev/null
  [ -f travail/sync/E_$tab.npy ] || $P "$K/encre.py" "rush/ScreenRecording_11-02-2026 $3_1.mp4" travail/sync/E_$tab.npy < /dev/null
  echo "== $cam / $tab"; $P "$K/caler_main.py" $cam $tab $4 $5 < /dev/null 2>&1 | tail -6
done > travail/sync/calage_1102.txt 2>&1
echo "CALAGE FINI" >> travail/sync/calage_1102.txt
