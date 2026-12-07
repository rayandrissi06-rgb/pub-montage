#!/bin/zsh
# Attend qu'aucune étape lourde ne tourne sur la machine (16 Go, plusieurs sessions de montage possibles) : rendus HyperFrames,
# Whisper (mots, reprises, réécoutes), fabrication de bandes. À appeler AVANT chaque étape lourde, jamais pendant.
# Seuls les VRAIS processus comptent (python, node, ffmpeg) : un shell dont la ligne de commande cite « raccord.py » n'est pas une
# étape lourde (sinon deux tâches en file s'attendent l'une l'autre sans fin — blocage du 2026-10-20).
P="hyperframes render|image2pipe|rawvideo -pix_fmt bgr24 -s 1080x1920|make_words.py|reprises_fines.py|reentendre.py|mlx_tr.py|blocs_prise.py|ecoute_lot.py|bake_band.py|bake_cam.py|bake_tab.py|transcrire.py|ecoute_montage.py|ecoute.py|kit_tab/mots.py|raccord.py|texte_attendu.py"
lourd() { ps -axo comm=,args= | grep -E "$P" | grep -vE "^(/bin/)?(zsh|bash|sh|-zsh|grep)[[:space:]]" | grep -qv "grep -E" }
# au plus 45 min d'attente : au-delà, quelque chose est bloqué -> on le dit et on continue (avant : attente sans fin)
k=0; while lourd; do sleep 20; k=$((k + 1)); [ $k -ge 135 ] && { echo "⚠ attendre.sh : 45 min d'attente, on continue"; break; }; done
sleep 5
