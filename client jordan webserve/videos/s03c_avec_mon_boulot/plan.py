"""Jordan — script 3, accroche C « J'aimerais me lancer mais avec mon boulot… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s03c_avec_mon_boulot/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_HISTOIRE
from s03_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['mon [boulot]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_HISTOIRE, corrections={"Sans doute,": "Son doute,"})
