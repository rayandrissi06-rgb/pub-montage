"""Dossiers communs aux outils du kit. Chaque client garde ses données à part :
   - Signé (par défaut) : rushes dans « pub Rayan/Rush/ », travail dans work/ (commun) ;
   - webserve : lancer les outils avec  KIT_WORK=webserve/travail KIT_RUSH=webserve/rush  (depuis la racine du projet).
   Le modèle Whisper et le détecteur de visage restent dans work/models (partagés)."""
import glob, json, os, re, subprocess

WORK = os.environ.get("KIT_WORK", "work")
RUSH = os.environ.get("KIT_RUSH", "pub Rayan/Rush")   # Signé : rangé dans « pub Rayan/ » le 2026-10-20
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
    # d'abord à la racine du dossier de rushes, sinon dans ses sous-dossiers (webserve : « rush/Déjà montés/ », 2026-10-19)
    hits = sorted(glob.glob(f"{RUSH}/*_{n}_D*.MP4")) or sorted(glob.glob(f"{RUSH}/**/*_{n}_D*.MP4", recursive=True))
    # à défaut d'original, la copie basse définition du DJI (.LRF, 720×1280) : Signé 0237, seule version reçue (2026-10-27)
    hits = hits or sorted(glob.glob(f"{RUSH}/**/*_{n}_D*.LRF", recursive=True))
    if not hits: raise SystemExit(f"rush {n} introuvable dans {RUSH}/")
    return hits[0]


def audio(n): return f"{WORK}/audio/{n}.wav"


_dims = {}
def dims(src):
    """(largeur, hauteur) de l'image DÉCODÉE (vertical 1728×3072, paysage 3840×2160 ; iPhone 3840×2160 tourné de -90° -> 2160×3840 :
       ffmpeg applique la rotation au décodage, donc on l'applique aussi ici)"""
    if src not in _dims:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation",
                            "-of", "json", src], capture_output=True, text=True)
        st = json.loads(r.stdout)["streams"][0]; w, h = int(st["width"]), int(st["height"])
        rot = next((int(d["rotation"]) for d in st.get("side_data_list", []) if "rotation" in d), 0)
        _dims[src] = (h, w) if abs(rot) % 180 == 90 else (w, h)
    return _dims[src]
