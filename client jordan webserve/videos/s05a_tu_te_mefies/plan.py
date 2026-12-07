"""Jordan — script 5, accroche A « Tu te méfies des gens qui te promettent… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s05a_tu_te_mefies/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s05_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=["l'argent facilement", 'tu as [raison]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR, corrections={"ça n'est une autre.": "c'en est une autre."})
