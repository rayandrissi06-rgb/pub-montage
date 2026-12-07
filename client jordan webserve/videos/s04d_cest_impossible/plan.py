"""Jordan — script 4, accroche D « Réussir un e-commerce quand tu pars de zéro, c'est impossible ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s04d_cest_impossible/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from s04_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['[impossible]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR, corrections={"marques assurées.": "marques à_succès.", "Matisse": "Mathis", "lien en regardant ton": "lien, on regarde ton"})
