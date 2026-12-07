#!/bin/zsh
# Rendu d'une variante d'étalonnage sans toucher au projet : dossier build/rendu_<look>/ = index.html copié + assets en liens durs,
# avec cam.mp4 -> cam_<look>.mp4 (fait par bake_band.py --look <look>), musique A par défaut.
#   zsh webserve/kit_ws/rendu_variante.sh webserve/videos/v01_react_cold_calling naturel renders/v01_v3_naturel.mp4 [mix_B_Winning.wav]
set -e
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=$1; LOOK=$2; OUT=$3; MIX=${4:-$(ls $V/assets/mix_A_*.wav | head -1 | xargs basename)}
[ -f $V/assets/cam_$LOOK.mp4 ] || { echo "manque $V/assets/cam_$LOOK.mp4 (bake_band.py $V --look $LOOK)"; exit 1; }
R=$V/build/rendu_$LOOK; rm -rf $R; mkdir -p $R/assets
cp $V/index.html $R/
for f in $V/assets/*; do b=$(basename $f); case $b in cam*.mp4|mix.wav) ;; *) ln $f $R/assets/$b ;; esac; done
ln $V/assets/cam_$LOOK.mp4 $R/assets/cam.mp4; ln $V/assets/$MIX $R/assets/mix.wav
mkdir -p $V/renders
cd $R && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -o ../../$OUT > ../../renders/render_$LOOK.log 2>&1
cd - > /dev/null; ls -la $V/$OUT; echo "PAGEERROR: $(LC_ALL=C grep -ac PAGEERROR $V/renders/render_$LOOK.log)"
