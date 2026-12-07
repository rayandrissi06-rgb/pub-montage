"""Jordan — script 1, accroche B « Tu ne sais pas quoi vendre… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s01b_tu_ne_sais_pas_quoi_vendre/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s01_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['quoi vendre', 'la [publicité]', 'ton [démarrage]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR)
