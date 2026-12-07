#!/bin/zsh
# 05/11 : réaction 26 — tous les contrôles tranchés. Après le rendu seul de la v12.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V12 RENDU FINI" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v26_react_odoo
zsh webserve/kit_ws/fabriquer.sh v26_react_odoo v1 Webserve_V26_ReactOdoo > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v26_react_odoo/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v26_react_odoo (final) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V26 FINI" >> $L
