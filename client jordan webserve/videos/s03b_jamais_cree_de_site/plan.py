"""Jordan — script 3, accroche B « Je n'ai jamais créé de site… je pars de trop loin ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/s03b_jamais_cree_de_site/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_HISTOIRE
from s03_corps import CORPS_HL, CTA
monter(__file__, accroche_hl=['quoi vendre', 'trop loin'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_HISTOIRE, corrections={"Sans doute,": "Son doute,"})
