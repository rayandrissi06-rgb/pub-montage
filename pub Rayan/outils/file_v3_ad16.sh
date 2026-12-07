#!/bin/zsh
# Pub 16 v3 (07/11, retour « y a toujours l'erreur de la pub 16 ») : « entreprise » rogné à 49 s -> S9 prolongé (fin 119,597).
# voix -> contrôles -> plans -> image des seuls plans changés -> rendu + export v3 -> planche. Étapes lourdes via poli.sh.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"; A="pub Rayan/ads/ad16"
echo "== voix $(date +%T)"
"$POLI" $P kit/bake_voice.py "$A" < /dev/null > "$A/bake_voice_v3.log" 2>&1 || { echo "ÉCHEC voix"; exit 1; }
echo "== contrôles $(date +%T)"
"pub Rayan/outils/controles.sh" ad16
grep -E "^=====|\(code|MANQUANT|REPRISE|DOUBLON|EN PLUS|coupée|au ras|entamé|!!|OK|aucun|tout" "$A/controles.log" | tail -40
echo "== plans $(date +%T)"
$P "$A/plans.py" "$A" || { echo "ÉCHEC plans"; exit 1; }
ONLY=$($P - "$A" <<'EOF'
import json, sys
A = sys.argv[1]
def sig(e):
    st = []; f0 = 0
    for s in e["segments"]: st.append((f0, f0 + s["frames"], s["in"], s.get("src", e.get("source")))); f0 += s["frames"]
    def src_time(f):
        for a, b, tin, src in st:
            if a <= f < b: return src, round(tin + (f - a) / 30, 3)
    out = []
    for sh in e["shots"]:
        a, b = sh["f"]
        k = (sh["type"], sh.get("src"), sh.get("in"), str(sh.get("broll_crop"))) if sh["type"] == "broll" else ("cam", src_time(a), src_time(b - 1), sh["zoom"])
        out.append((k, b - a, sh.get("gel", 0)))
    return out
o = sig(json.load(open(f"{A}/build/avant_mot49_1/edl.json"))); n = sig(json.load(open(f"{A}/edl.json")))
print(",".join(str(i) for i in range(len(n)) if i >= len(o) or n[i] != o[i]))
EOF
)
echo "plans à refaire : $ONLY"
if [[ -n "$ONLY" ]]; then
  "$POLI" $P kit/bake_video.py "$A" --only "$ONLY" < /dev/null > "$A/build_video_v3.log" 2>&1 && echo "image OK" || { echo "ÉCHEC image"; exit 1; }
fi
echo "== rendu + export $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad16 Signe_Ad16_TemoignageBenjamin_v3 --sans-image
echo "FIN file v3 ad16 $(date +%T)"
