"""Pub 18 : « Avocat indépendant, votre vendredi 17h ressemble à quoi ? » — style des vidéos de réf (kit_agence/style_ref.py).
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s18_vendredi_17h"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS, carte


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("votre vendredi"), T["acc_fin"], "Votre vendredi 17h ?")
    v = T["acc_fin"] - .1
    R.etats(c, A.t("Vendredi", v), A.e("creuse") + .3, [
        (A.t("Vendredi", v), carte(R, "horloge", "Vendredi", "17h00", grand=74, petit=150, blanc=True, bas_style="or")),
        (A.t("aussi chargée"), carte(R, "agenda", "La semaine suivante", "chargée ?", grand=56, petit=120, blanc=True, bas_style="or")),
        (A.t("ou si elle"), carte(R, "agenda", "La semaine suivante", "… ou creuse ?", grand=56, petit=96, blanc=True, bas_style="bl"))],   # 120 : le « ? » passait à la ligne
        tag="La plupart des avocats")
    R.titre(c, A.t("Maître Daniel"), A.e("autre vendredi") + .15, "Un autre vendredi")
    T["drop"] = A.t("Maître Daniel")
    R.titre(c, A.t("Il sait"), A.e("en continu") + .15, "Des dossiers qui arrivent")
    R.parcours(c, A.t("Elle génère"), A.e("prêt") + .25, "Notre équipe, en continu", [
        (A.t("Elle génère"), "Génération des prospects", "cible"), (A.t("les contacte|les contacts"), "Prise de contact", "tel"),
        (A.t("qualifie"), "Qualification", "filtre"), (A.t("vérifie"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmet|transmets"), "Seulement ce qui est prêt", "envoi")])
    R.titre(c, A.t("Un week-end"), A.e("système") + .15, "Un week-end sans arrière-pensée")
    R.garantie(c, A.t("Tout est garanti"), A.e("chaque mois") + .2, "Garanti", "Un volume défini chaque mois")
    R.fin(c, A.t("Donc cliquez"), T["fin"], t_places=A.t("5 places"), texte="places par trimestre")


monter2(__file__, hl=["[17h]", "[chargée]", "[creuse]", "autre [vendredi]", "en [continu]", "[prêt]", "[arrière-pensée]", "[garanti]",
                      "5 [places]"],
        corrections=CORRECTIONS | {"les contacts,": "les contacte,", "transmets": "transmet"}, scenes=scenes)
