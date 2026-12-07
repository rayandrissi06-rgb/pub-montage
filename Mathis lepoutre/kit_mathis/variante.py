"""Fabrique les coupes (edl.json) d'une vidéo = une accroche + le corps du script.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/kit_mathis/variante.py" <dossier vidéo> <module commun> <clé>
   ex. … videos/p1_couvreur_soyons_honnetes videos/mathis_commun.py p1"""
import importlib.util, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coupes import mkedl
from etalonnage import RETENU

vid, mod, lettre = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location("commun", mod); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import json
if hasattr(m, "PUBS"):              # pubs d'un seul tenant : l'accroche est la 1re phrase, repérée dans les mots par plan_pub
    morceaux = []                   # « PREUVE » : bloc commun (Lenny, Steve, Ménard) inséré tel quel
    for x in m.PUBS[lettre]: morceaux += list(getattr(m, x)) if isinstance(x, str) else [x]
    info = {"accroche": lettre, "texte": m.PUBS[lettre][0][2], "morceaux_accroche": 0}
else:
    morceaux = [m.ACCROCHES[lettre]] + list(m.CORPS); info = {"accroche": lettre, "texte": m.ACCROCHES[lettre][2], "morceaux_accroche": 1}
mkedl(vid, morceaux, grade=RETENU)
json.dump(info, open(f"{vid}/accroche.json", "w"), ensure_ascii=False, indent=1)
