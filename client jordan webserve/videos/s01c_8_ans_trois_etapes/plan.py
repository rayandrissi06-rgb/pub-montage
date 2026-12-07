"""Jordan — script 1, accroche C « Plus de 8 ans d'expérience… ces trois étapes ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s01c_8_ans_trois_etapes/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s01_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=["8 ans", "un [plan]", "3 étapes"], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR)
