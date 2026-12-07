"""Dossiers communs aux outils du kit. Chaque client garde ses données à part :
   - Signé (par défaut) : rushes dans Rush/, travail dans work/ ;
   - webserve : lancer les outils avec  KIT_WORK=webserve/travail KIT_RUSH=webserve/rush  (depuis la racine du projet).
   Le modèle Whisper et le détecteur de visage restent dans work/models (partagés)."""
import glob, os, re, subprocess

WORK = os.environ.get("KIT_WORK", "work")
RUSH = os.environ.get("KIT_RUSH", "Rush")
MODELS = "work/models"
WHISPER = os.environ.get("KIT_WHISPER", f"{MODELS}/medium-mlx")   # webserve : KIT_WHISPER=mlx-community/whisper-large-v3-mlx pour comparer


def rush_num(path):
    """« DJI_20261013211850_0013_D-010.MP4 » -> « 0013 » (le suffixe ajouté par la copie est ignoré)"""
    m = re.search(r"_(\d{4})_D", os.path.basename(path))
    if m: return m.group(1)
    if not os.path.basename(path).startswith("DJI_"):          # autre source (ex. webserve : le reel « réagi », evan_reel.mp4)
        return re.sub(r"[^a-z0-9_]", "", os.path.splitext(os.path.basename(path))[0].lower())
    return os.path.basename(path)[-10:-6]


def rush_file(n):
    hits = sorted(glob.glob(f"{RUSH}/*_{n}_D*.MP4"))
    if not hits: raise SystemExit(f"rush {n} introuvable dans {RUSH}/")
    return hits[0]


def audio(n): return f"{WORK}/audio/{n}.wav"


_dims = {}
def dims(src):
    """(largeur, hauteur) d'un rush (vertical 1728×3072 ou paysage 3840×2160)"""
    if src not in _dims:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", src], capture_output=True, text=True)
        w, h = r.stdout.strip().split("\n")[0].split(",")[:2]; _dims[src] = (int(w), int(h))
    return _dims[src]
