"""Jordan — script 1, accroche A « Si je devais lancer ma première boutique aujourd'hui… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s01a_si_je_devais_lancer/plan.py"
   puis kit_jordan/bake.py (image), puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s01_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=["première boutique", "quel ordre"], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR)
