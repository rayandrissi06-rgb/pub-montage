"""Choix propres aux pubs T&T Construction : plans libres de droits (Mixkit, licence « Free » vérifiée plan par plan, dans
   client Rayan/stock/) et musiques. Recherche : client Rayan/stock/candidats_1.jpg (173 plans « Free »)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import MK

S = {
    "decide": MK(4904), "decide_in": 1.0,                                   # le couple qui prépare son projet (accroche, en mouvement)
    "travaux": MK(1436), "travaux_in": 2.0,                                 # deux ouvriers : « commence les travaux »
    "honte": MK(4737), "honte_in": 1.0,                                     # le couple soucieux, chacun de son côté : « que vous n'osez plus montrer à personne »
    "hopital": MK(4745), "hopital_in": 2.0, "hopital_c0": (0.28, 0.5, 1.0), "hopital_c1": (0.38, 0.5, 1.02),   # le couloir d'hôpital, le médecin qui avance (cadre qui le suit)
}
# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
_M = [("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0),   # la musique de Diagonales (hors Epidemic : licence à obtenir)
      ("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0)]
MUSIQUES = {"p01": _M, "p02": _M}
