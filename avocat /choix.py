"""Choix propres aux pubs de Maître Sihem Chaib Hidouci (SCH Avocat) : plans libres de droits (Mixkit, licence « Free » vérifiée plan par
   plan au téléchargement, avocat /broll/mixkit_<id>.mp4 ; repérage : analyse/stock/c_*.jpg) et musiques (une version par morceau,
   kit_motion/musique.py, temps fort sur l'arrivée du logo, mesuré par kit/music_fit.py).
   Règle : aucun plan ne montre une « avocate » (ce ne serait pas elle) — la consultation se montre par des mains, des documents, des cartes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "client Rayan", "kit_motion"))
from compose import A


def MK(i, look="stock"):
    """un plan Mixkit du client (avocat /broll/)"""
    return A(f"broll/mixkit_{i}.mp4", look=look, key=f"mk{i}")


# musiques : (version, fichier dans musique/, temps fort du morceau en s, dB sous la voix), kit/music_fit.py --target 15 --peaks 12 le 2026-10-28.
# Morceaux Epidemic « récit émotionnel qui s'ouvre » (piano / cordes, montée) : la partie calme porte le problème, l'entrée de la
# rythmique tombe sur l'arrivée de l'avocate (le logo).
H, B, F, G = ("ES_Horizons - Hampus Naeselius.wav", "ES_Blending Spaces - Helmut Schenker.wav", "ES_Fighting for You - Trevor Kowalski.wav",
              "ES_Getting Good at Letting Go (Instrumental Version) - Vicki Vox.wav")
def _m(uh, ub, uf, ug):
    return [("horizons", H, 82.35, uh), ("blendingspaces", B, 133.65, ub), ("fightingforyou", F, 118.00, uf), ("lettinggo", G, 144.10, ug)]
MUSIQUES = {"p01": _m(10.5, 10.0, 9.0, 9.0), "p02": _m(10.0, 10.0, 8.5, 9.0), "p03": _m(10.0, 10.0, 9.0, 9.0), "p04": _m(11.5, 9.5, 9.0, 9.0)}
