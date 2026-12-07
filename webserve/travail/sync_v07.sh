#!/bin/zsh
# Synchro caméra 0046 <-> écran de l'iPad (muet) pour la vidéo 07 : luminosités caméra, encre de la tablette, calage par la lueur de
# la main et par son mouvement (outils de « webseve valeur tablette/kit_tab », méthode validée : ±0,25 s). Après les écoutes v09/v10.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+3600)); until grep -q "ECOUTES V09 V10 FINIES" travail/derush/ecoutes_v09_v10.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
mkdir -p travail/sync; K="../webseve valeur tablette/kit_tab"; P=../work/.venv/bin/python
TAB="rush/ScreenRecording_10-19-2026 17-40-02_1.MP4"
[ -f travail/sync/L_0046.npy ] || $P "$K/lum.py" rush/DJI_20261019174113_0046_D.MP4 travail/sync/L_0046.npy </dev/null
[ -f travail/sync/E_sr174002.npy ] || $P "$K/encre.py" "$TAB" travail/sync/E_sr174002.npy </dev/null
$P "$K/caler_lueur.py" 0046 sr174002 -15 15 </dev/null
$P "$K/caler_main.py" 0046 sr174002 -15 15 </dev/null
echo "SYNC V07 FINIE"
