"""Jordan — pub CEE 1 : « Votre entreprise pose des solutions éligibles au CEE… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/c01_solutions_eligibles/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from cee_corps import CORPS_HL, CTA, CORRECTIONS
monter(__file__, accroche_hl=['bouche à oreille'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR, corrections=CORRECTIONS)
