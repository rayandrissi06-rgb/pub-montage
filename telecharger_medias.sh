#!/bin/zsh
# Télécharge les médias trop lourds pour git, rangés dans les « releases » GitHub du repo :
#   broll/                    97 vidéos B-roll Mixkit (5,7 Go)
#   pub Rayan/reference /     les 5 pubs de référence R1 à R5 (0,9 Go)
# Se relance sans risque : les fichiers déjà là sont gardés.
set -e
cd "$(dirname "$0")"
REPO=rayandrissi06-rgb/pub-montage

if ! command -v gh >/dev/null; then
  echo "Installe gh (brew install gh) puis connecte-toi : gh auth login"; exit 1
fi

what=${1:-tout}
if [[ $what == tout || $what == broll ]]; then
  echo "== B-roll -> broll/"
  mkdir -p broll
  gh release download broll -R $REPO -D broll --skip-existing
fi
if [[ $what == tout || $what == references ]]; then
  echo "== Pubs de référence -> pub Rayan/reference /"
  mkdir -p "pub Rayan/reference "
  gh release download references -R $REPO -D "pub Rayan/reference " --skip-existing
fi
echo "Terminé."
