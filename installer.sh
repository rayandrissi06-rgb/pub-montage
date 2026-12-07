#!/bin/zsh
# Installe ce qu'il faut pour le kit. Se relance sans risque.
#   ./installer.sh              le cœur (ffmpeg, Python, Node, environnement Python, modèle Whisper)
#   ./installer.sh --regard     en plus : l'outil de suivi du regard
#   ./installer.sh --dereverb   en plus : l'outil anti-réverbération
set -e
cd "$(dirname "$0")"

if [[ $(uname -m) != arm64 ]]; then
  echo "Il faut un Mac Apple Silicon (M1, M2, M3, M4…) : mlx-whisper ne tourne pas ailleurs."; exit 1
fi
if ! command -v brew >/dev/null; then
  echo "Installe Homebrew d'abord : https://brew.sh"; exit 1
fi

echo "== Outils système (Homebrew)"
for f in ffmpeg python@3.14 node@24 gh; do
  brew list --versions $f >/dev/null || brew install $f
done
PY="$(brew --prefix python@3.14)/bin/python3.14"
NODE_BIN="$(brew --prefix node@24)/bin"
if ! command -v npx >/dev/null; then
  echo "Node 24 est installé mais pas dans le PATH. Ajoute ceci à ton ~/.zshrc puis rouvre le terminal :"
  echo "  export PATH=\"$NODE_BIN:\$PATH\""
fi

echo "== Environnement Python (work/.venv)"
[[ -x work/.venv/bin/python ]] || "$PY" -m venv work/.venv
work/.venv/bin/python -m pip install --upgrade pip -q
work/.venv/bin/python -m pip install -r requirements.txt

echo "== Modèle Whisper (work/models/medium-mlx, ~1,5 Go)"
if [[ ! -f work/models/medium-mlx/weights.npz ]]; then
  work/.venv/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('mlx-community/whisper-medium-mlx', local_dir='work/models/medium-mlx')"
fi

echo "== Débruiteur deep-filter"
chmod +x work/outils/deepfilter/deep-filter
xattr -d com.apple.quarantine work/outils/deepfilter/deep-filter 2>/dev/null || true

for opt in "$@"; do
  case $opt in
    --regard|--dereverb)
      d=work/outils/${opt#--}
      echo "== Outil ${opt#--} ($d/venv)"
      [[ -x $d/venv/bin/python ]] || "$PY" -m venv $d/venv
      $d/venv/bin/python -m pip install -r $d/requirements.txt ;;
    *) echo "Option inconnue : $opt" ;;
  esac
done

echo
echo "Installation terminée. Ouvre ce dossier dans Claude Code et demande « monte la pub 1 »."
echo "Pour les B-roll et les vidéos de référence : ./telecharger_medias.sh"
