"""Jordan — pub CEE 6 : « Des leads CEE qui ne décrochent jamais… ».
   Lancer depuis la racine : work/.venv/bin/python "client jordan webserve/videos/c06_leads_revendus/plan.py" puis kit_jordan/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_jordan")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES_VALEUR
from cee_corps import CORPS_HL, CTA, CORRECTIONS
monter(__file__, accroche_hl=['[revendus]'], corps_hl=CORPS_HL, cta=CTA, versions=MUSIQUES_VALEUR, corrections={**CORRECTIONS, "arrêtés.": "Arrêtez."})
