"""Jordan — script 6, accroche C « Tu passes tes journées à travailler pour une entreprise… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s06c_construire_la_tienne/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_HISTOIRE
from s06_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['la [tienne]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_HISTOIRE)
