"""Jordan — script 2, accroche A « J'ai généré plusieurs millions… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s02a_plusieurs_millions/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s02_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['plusieurs millions', '[recommencer]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR)
