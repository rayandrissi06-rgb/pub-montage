#!/bin/zsh
# Avant une écoute Whisper courte (ecoute_montage, raccord, texte_attendu) : attend seulement les étapes GOURMANDES en mémoire
# (rendu HyperFrames, autre Whisper). Les bandes caméra / tablette (bake_cam, bake_tab : ~1 Go) peuvent tourner en même temps.
P="hyperframes render|make_words.py|reprises_fines.py|reentendre.py|mlx_tr.py|ecoute_montage.py|ecoute.py|raccord.py|texte_attendu.py|transcrire.py"
lourd() { ps -axo comm=,args= | grep -E "$P" | grep -vE "^(/bin/)?(zsh|bash|sh|-zsh|grep)[[:space:]]" | grep -qv "grep -E" }
while lourd; do sleep 15; done
