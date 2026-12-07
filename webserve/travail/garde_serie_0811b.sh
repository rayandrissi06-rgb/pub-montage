#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
for v in v18_3_points_elite v22_entourage_cheat_code v23_3_signes_associe v24_reve_associe v25_associe_argent v27_investis_cerveau v29_vingtaine; do
  echo "===== $v $(date +%H:%M)"; nice -n 10 work/.venv/bin/python kit/garde_coupes.py webserve/videos/$v 2>&1 | grep -E "BLOQUANT|== garde" | cut -c1-260
done
echo FINI $(date +%H:%M)
