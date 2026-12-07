"""Musique des pubs Diagonales.

   v3 (2026-10-20, retour : « mettre la même musique que la musique de la pub de référence ») : la musique de VialHabitat_Ad6,
   reconnue avec Shazam sur 5 extraits isolés de la voix (Demucs), est « Feeling Blue » (« Echo Sax ») de Caleb Arredondo,
   single « Trinity », label College Music Records, 2024, ISRC QZFYZ2433053. Elle N'EST PAS dans Epidemic (recherche par
   artiste et par référence Spotify 1caFLbPWWm4drp8E3KduOu : rien) : fichier = la boucle officielle de 3 min publiée par
   l'artiste, musique/REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav (vérifiée : même morceau que la réf).
   Pour une pub payante, la licence est à obtenir auprès du label (pas couverte par l'abonnement Epidemic).
   Structure : cycle de ≈ 34,7 s = 26 s de rythmique, ≈ 8 s de saxo seul (l'écho), puis la rythmique repart d'un coup
   (35,59 / 70,05 / 104,99 / 139,65 / 174,59 s). Le retour de 70,05 s tombe sur l'arrivée du logo (SOP : « drop sur l'arrivée
   du nom du client ») : le saxo seul fait la respiration avant le logo, sans coupure ajoutée ; le retour suivant tombe
   ≈ 34,7 s plus loin, dans la partie preuve (réalisations).
   v2 (Epidemic : Penthouse View, A Step Ahead, Five-Thirty AM, Lighting Up My Space) : remplacées en v3, fichiers gardés
   dans musique/ si la licence de « Feeling Blue » n'est pas obtenue (changement de musique = export seul, sans rendu).
   Niveau : musique ≈ 15 dB sous la voix en moyenne (même règle que les versions précédentes)."""
import os
M = lambda f: os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "musique", f)
#              fichier                                                          entrée (s) sur le logo   respiration (s)
TRACKS = {"feelingblue": ("REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", {"*": 70.051}, 0.0)}
U = {"feelingblue": 11.0}


def versions(pub, pivot):
    """pivot = instant (s) de l'arrivée du logo (« Chez Diagonales Rénovation ») : l'entrée choisie de chaque morceau y tombe"""
    pick = lambda d: d.get(pub, d["*"]) if isinstance(d, dict) else d
    v = {}
    for name, (f, entry, br) in TRACKS.items():
        v[name] = dict(track=M(f), start=round(pick(entry) - pivot, 3), under_voice_db=pick(U[name]), duck_db=4.0, fade_out=1.2,
                       breaks=[(round(pivot - br, 3), round(pivot, 3))] if br else [])
    return v
