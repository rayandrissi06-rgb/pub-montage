"""Jordan — pub CEE 2 : « Un dossier CEE ne se signe pas tout seul… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/c02_dossier_cee/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from cee_corps import CORPS_HL, CTA, CORRECTIONS
monter(__file__, accroche_hl=['pas tout [seul]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR, corrections=CORRECTIONS)
