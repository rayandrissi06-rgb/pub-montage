#!/bin/zsh
# Préparation complète de la voix d'une vidéo « valeur tablette », étapes lourdes l'une après l'autre (machine de 16 Go) :
# coupes -> voix -> mots (grand modèle) -> resserrage -> voix -> reprises cachées -> aperçu de la tablette (1re écriture).
# Attend d'abord qu'aucun rendu (de n'importe quelle session) ne tourne.
# usage (n'importe où) : zsh "webseve valeur tablette/kit_tab/chaine_voix.sh" v02_pied_dans_la_porte
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail"
V="webseve valeur tablette/videos/$1"
# fabrications en attente (fichier videos/<vidéo>/A_FABRIQUER : « version préfixe ancienne »), glissées dans la file
for F in "webseve valeur tablette"/videos/*/A_FABRIQUER(N); do
  D=${F:h:t}; ARGS=$(cat "$F"); rm -f "$F"
  zsh "webseve valeur tablette/kit_tab/attendre.sh"; zsh "webseve valeur tablette/kit_tab/fabriquer.sh" $D ${=ARGS}
done
# reprise unique de la V3 (clap du début) glissée dans la file, avant la vidéo suivante
F="webseve valeur tablette/videos/v03_upsell_onboarding/A_REFAIRE"
if [ -f "$F" ]; then rm -f "$F"; zsh "webseve valeur tablette/kit_tab/attendre.sh"; zsh "webseve valeur tablette/kit_tab/refaire_v03.sh"; fi
while pgrep -f "hyperframes render" >/dev/null || pgrep -f image2pipe >/dev/null || pgrep -f "rawvideo -pix_fmt bgr24 -s 1080x1920" >/dev/null; do sleep 20; done
echo "== $1 : coupes"; work/.venv/bin/python "$V/coupes.py" || exit 1
python3 kit/bake_voice.py "$V"
echo "== $1 : mots"; KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py "$V" 2>&1 | grep -v -e Malloc -e Fetching | tail -3
echo "== $1 : resserrage"; KIT_END_TAIL=0.6 work/.venv/bin/python kit/tighten.py "$V" 2>&1 | tail -2
python3 kit/bake_voice.py "$V"
echo "== $1 : reprises"; work/.venv/bin/python kit/reprises_fines.py "$V/assets/voice.wav" 2>&1 | grep -E ">>>|signalé"
echo "== $1 : tablette"; work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" "$V" --apercu 2>&1 | grep -E "parasites, [1-9]|1re encre"
python3 -c "import json; W=json.load(open('$V/words.json')); print(' '.join(w['w'] for w in W))" > "$V/build/texte_monte.txt"
(cd "webseve valeur tablette" && python3 kit_tab/clap.py --video "videos/$1" && python3 kit_tab/controle_coupes.py "videos/$1" && ../work/.venv/bin/python kit_tab/texte_attendu.py "videos/$1")   # règle : aucun clap au début
echo "== $1 : fini"
