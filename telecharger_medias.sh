#!/bin/zsh
# Télécharge les médias trop lourds pour git, rangés dans les « releases » GitHub du repo :
#   broll/                    97 vidéos B-roll Mixkit (5,7 Go)
#   pub Rayan/reference /     les 5 pubs de référence R1 à R5 (0,9 Go)
# Pas besoin de compte GitHub. Se relance sans risque : les fichiers déjà là sont gardés.
#   ./telecharger_medias.sh               tout
#   ./telecharger_medias.sh broll         seulement les B-roll
#   ./telecharger_medias.sh references    seulement les pubs de référence
set -e
cd "$(dirname "$0")"
REPO=rayandrissi06-rgb/pub-montage
PY=work/.venv/bin/python; [[ -x $PY ]] || PY=python3

# télécharge tous les fichiers de la release $1 dans le dossier $2
release() {
  mkdir -p "$2"
  curl -fsSL "https://api.github.com/repos/$REPO/releases/tags/$1" |
    "$PY" -c 'import json,sys; [print(a["name"], a["browser_download_url"]) for a in json.load(sys.stdin)["assets"]]' |
    while read -r name url; do
      if [[ -f "$2/$name" ]]; then echo "déjà là : $name"; continue; fi
      echo "téléchargement : $name"
      curl -fL --retry 3 -o "$2/$name.part" "$url" && mv "$2/$name.part" "$2/$name"
    done
}

what=${1:-tout}
[[ $what == tout || $what == broll ]] && { echo "== B-roll -> broll/"; release broll broll; }
[[ $what == tout || $what == references ]] && { echo "== Pubs de référence -> pub Rayan/reference /"; release references "pub Rayan/reference "; }
echo "Terminé."
