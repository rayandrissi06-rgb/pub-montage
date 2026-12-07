#!/bin/zsh
# bande image puis rendu HyperFrames de la pub 01 (lancé avec nohup : plus de 10 min)
cd "${0:A:h}/../../../.."
P="Zhamed rawy/pubs/p01_meet_mustafa"
work/.venv/bin/python "Zhamed rawy/kit_rawi/bake.py" "$P" > "$P/build/bake.log" 2>&1 || { echo "ECHEC bake" > "$P/build/fabriquer.done"; exit 1; }
cd "$P" && cp assets/mix_A_LesArtistes.wav assets/mix.wav
HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -o renders/p01_v2.mp4 > renders/render.log 2>&1 < /dev/null
echo "fini $?" > build/fabriquer.done
