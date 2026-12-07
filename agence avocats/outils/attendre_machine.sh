#!/bin/zsh
# Attend qu'aucune étape lourde (d'une autre session ou de celle-ci) ne tourne : fabrication de bande, rendu HyperFrames,
# transcription Whisper, relecture des reprises. Ne regarde que les vrais processus (Python, ffmpeg, node, Chrome de rendu) :
# les boucles d'attente des autres sessions (zsh -c « … bake_band.py … ») ne comptent pas.
# Machine de 16 Go : une seule étape lourde à la fois (mémoire « machine-memoire-limitee »).
# Les processus EN PAUSE (gelés par le gardien de priorités kit/priorites.py, état T) ne comptent pas : sinon un projet prioritaire
# attendrait sans fin un projet moins prioritaire qu'on a justement mis en pause pour lui (ordre du 2026-11-04).
lourd() {
  ps -Ao stat=,command= | awk '$1 !~ /T/ { $1 = ""; sub(/^ +/, ""); print }' | grep -v -E "^(/bin/)?zsh|^grep|attendre_machine" | grep -E \
    "bake_(cam|band|tab)|bake\.py|hyperframes(@[0-9.]+)? render|chrome-headless|image2pipe|mlx_whisper|transcri|reprises|make_words|mots\.py|ecoute" \
    >/dev/null
}
"/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/work/.venv/bin/python" \
  "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/kit/priorites.py" --demon >/dev/null 2>&1   # gardien (s'il ne tourne pas)
# au plus 45 min : au-delà, quelque chose est bloqué -> on le dit et on continue (blocage du 2026-10-20 en valeur tablette)
k=0; while lourd; do sleep 5; k=$((k + 1)); [ $k -ge 540 ] && { echo "⚠ attendre_machine : 45 min d'attente, on continue"; break; }; done
echo "machine libre $(date +%T)"
