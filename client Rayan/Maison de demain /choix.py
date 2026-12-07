"""Choix propres aux pubs Les Maisons de Demain : plans libres de droits (Mixkit, licence « Free » vérifiée plan par plan, dans
   client Rayan/stock/) et musiques (une version par morceau, kit_motion/musique.py). Recherche : client Rayan/stock/candidats_1.jpg (173 plans « Free »)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import MK

S = {
    "reno": MK(39692), "reno_in": 0.4, "reno_c0": (0.5, 0.5, 1.0),        # visseuse qui fixe une planche (vertical, en action) : l'accroche
    "artisan": MK(1440), "artisan_in": 1.0, "artisan_c0": (0.56, 0.45, 1.0),  # l'artisan qui met son casque
    "chantier": MK(4648), "chantier_in": 2.0, "chantier_c0": (0.5, 0.5, 1.0),  # « la plupart des entreprises promettent » : la visite en costume et casque
    "timelapse": MK(600), "timelapse_in": 3.0, "timelapse_c0": (0.45, 0.5, 1.0),  # le chef de chantier qui surveille l'immeuble en construction
}
# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
_M = [("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0),   # la musique de Diagonales (hors Epidemic : licence à obtenir)
      ("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0)]
MUSIQUES = {"p01": _M, "p02": _M}
