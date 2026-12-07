"""Réglages communs aux 7 pubs de l'agence d'avocats : appel final en gros et en or, corrections d'affichage, textes des cartes."""
CTA = "cliquez ci-dessous|cliquez ci-dessus"            # « ci-dessus » : Whisper (voix du script 11 vérifiée : elle dit « ci-dessous »)
CORRECTIONS = {"rappelerez": "rappellerez", "ci-dessus": "ci-dessous", "Ci-dessus": "ci-dessous"}
CIBLE = "Avocats indépendants"
FIN = {"bouton": "Voir si vous êtes éligible"}


def carte(R, icone, haut, bas="", grand=100, petit=42, coul=None, blanc=False, bas_style="sb"):
    """contenu d'un état de R.etats (panneau 920 × 420) : icône, grande ligne (or, ou blanche si blanc=True), puis une 2e ligne —
       bas_style « sb » (petite, Inter), « bl » (grande blanche) ou « or » (grande or)"""
    col = coul or ("#fff" if blanc else R.OR)
    h = (f'<div style="position:absolute;left:0;right:0;top:44px;display:flex;justify-content:center">{R.ic(icone, 80, col, 1.7)}</div>'
         f'<div class="gt {"bl" if blanc else "or"}" style="top:150px;width:920px;font-size:{grand}px">{haut}</div>')
    if bas and bas_style == "sb":
        h += f'<div class="sb" style="top:{150 + grand + 26}px;width:920px;font-size:{petit}px;font-weight:600">{bas}</div>'
    elif bas:
        h += f'<div class="gt {bas_style}" style="top:{150 + grand + 12}px;width:920px;font-size:{petit}px">{bas}</div>'
    return h
