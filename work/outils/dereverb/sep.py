"""sep.py <entrée.wav> <modèle> <dossier sortie> [--cpu]  — audio-separator (venv séparé work/outils/dereverb/venv), MPS par défaut."""
import sys, torch
if "--cpu" in sys.argv:
    torch.backends.mps.is_available = lambda: False
from audio_separator.separator import Separator
s = Separator(model_file_dir=sys.argv[0].rsplit("/", 1)[0] + "/models", output_dir=sys.argv[3], output_format="WAV")
s.load_model(model_filename=sys.argv[2])
print(s.separate(sys.argv[1]))
