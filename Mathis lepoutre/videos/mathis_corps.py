"""Réglages communs aux 3 pubs de Mathis : corrections d'affichage (Whisper), mots en couleur communs, PREUVE (Lenny, Steve, Ménard :
   les mêmes morceaux dans les trois pubs, mêmes cartes)."""
# texte affiché seulement (les temps ne bougent pas) ; « Toitures_84 » = deux mots dans un seul mot de Whisper
CORRECTIONS = {"Matisse.": "Mathis.", "Matisse": "Mathis", "Toiture84": "Toitures_84", "chez Toiture": "chez Toitures", "Pruvo": "Pruvost",
               "Prue": "Pruvost", "Lény,": "Lenny,", "Léni,": "Lenny,", "Lenni,": "Lenny,", "devises": "devis", "ces 1 mois,": "ces un mois,",
               "audite": "audit", "remmené": "ramené", "emmené": "ramené"}
# « 31 000 » est un seul mot pour Whisper : cherché sans espace (les ancres et les mots-clés ôtent la ponctuation et les espaces)
HL = ["[72] [650]|[72650]|[72]", "[31000]|[31]", "[38000]|[38]", "24 [clients]", "[formulaire]", "[gratuit]|[gratuit.]"]
LENNY = ("pruvost", "Lenny", "Couvreur Pruvost · Marseille")
STEVE = ("toitures84", "Steve", "Toitures 84")


def preuve(c, A, P, T):
    """les deux témoignages (habillage du cadre) et les trois montants (scènes de cartes sur le visage flou de Mathis)"""
    (l0, l1), (s0, s1) = T["temoins"]["lenny"], T["temoins"]["steve"]
    t_l = A.t("Lenny|Lény|Léni|Lenni")
    P.montant(c, t_l, l0, 72650, A.t("72|72650", t_l), legende=[(A.t("chantier", t_l), "de chantiers signés"), (A.t("mois", t_l), "en 1 mois")],
              logo=LENNY[0], nom=LENNY[1], societe=LENNY[2])
    P.temoin(c, l0, l1, *LENNY)
    t_s = A.t("Steve", l1 - .1)
    P.montant(c, t_s, s0, 31000, A.t("31000|31", t_s), legende=[(A.t("chantier", t_s), "de chantiers générés"), (A.t("19", t_s), "en 19 jours")],
              logo=STEVE[0], nom=STEVE[1], societe=STEVE[2])
    P.temoin(c, s0, s1, *STEVE)
    t_m = A.t("Ménard", s1 - .1); fin_m = A.e("mois", t_m) + .25
    P.montant(c, t_m, fin_m, 38000, A.t("38000|38", t_m), avant="Plus de",
              legende=[(A.t("chantier", t_m), "de chantiers signés"), (A.t("premier", t_m), "dès le 1er mois")], nom="Ménard Couverture")
    return fin_m
