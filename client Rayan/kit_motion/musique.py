"""Musique des pubs motion design (kit_motion) : une version par morceau, chacune calée pour que son temps fort (entrée de la
   rythmique, ou retour après un passage calme) tombe sur l'arrivée du logo (« Chez <client> », le pivot de la pub) — règle du SOP
   (« drop sur l'arrivée du nom du client ») et des pubs Diagonales.
   Morceaux (retours de l'utilisateur sur Diagonales, 2026-10-19/20) : entraînants, pulsation nette, clairs (piano, synthé pincé,
   saxo), en rythme dès l'accroche ; « Feeling Blue » (Caleb Arredondo) = la musique finale de Diagonales, HORS Epidemic : licence
   à obtenir avant une diffusion payante. Les entrées de chaque morceau sont mesurées par kit/music_fit.py.
   Niveau : ≈ 14-16 dB sous la voix (pics au moins 12 dB sous la voix), vérifié au logo."""
import os


def versions(client, pivot, choix, respiration=0.0, fin=None):
    """choix = [(tag, fichier dans <client>/musique/, instant du temps fort dans le morceau (s), dB sous la voix)] ;
       respiration = durée (s) d'une coupure filtrée juste avant le logo (0 = aucune) ;
       fin = fin du dernier mot (s) : musique PLEINE jusqu'à fin + 0,4 s puis extinction en cosinus jusqu'à zéro pile à la fin
       (règle « pas de fondu sonore moche », 2026-11-04) ; None = ancien fondu de 1,2 s (pubs déjà livrées)"""
    v = {}
    for tag, f, entree, u in choix:
        v[tag] = dict(track=os.path.join(client, "musique", f), start=round(entree - pivot, 3), under_voice_db=u, duck_db=4.0, fade_out=1.2,
                      breaks=[(round(pivot - respiration, 3), round(pivot, 3))] if respiration else [])
        if fin is not None: v[tag].update(fade_from=round(fin + 0.4, 3), fade_in=0.06)
    return v
