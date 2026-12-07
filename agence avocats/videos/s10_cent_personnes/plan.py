"""Pub 10 : « Avocat, sur 100 personnes qui recherchent un avocat, combien signeront vraiment ? » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s10_cent_personnes"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("100"), T["acc_fin"], "100 personnes")
    R.points(c, A.t("Sur 100", 4), A.e("Très peu") + .3, 100, [
        (A.t("Sur 100", 4), 100, "100 personnes cherchent un avocat"),
        (A.t("projet concret"), 34, "Un projet concret ?"),
        (A.t("le budget"), 9, "Le budget pour vos honoraires ?"),
        (A.t("Très peu"), 9, "Très peu.", True)], tag="Sur 100 personnes")
    R.titre(c, A.t("répondre à tout"), A.t("Notre travail") - .05, "À tout le monde")
    R.titre(c, A.t("Notre travail"), A.e("avant tout") + .15, "Le tri, avant tout")
    T["drop"] = A.t("Nous générons")
    R.parcours(c, A.t("Nous générons"), A.e("prêts à avancer") + .25, "Notre travail", [
        (A.t("générons"), "Prospects générés", "cible"), (A.t("contactons"), "Prise de contact", "tel"),
        (A.t("qualifions"), "Demandes qualifiées", "filtre"), (A.t("vérifions"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmettons"), "Seulement les dossiers prêts", "envoi")])
    R.titre(c, A.t("soirées"), A.e("curieux") + .15, "Des soirées entières")
    R.garantie(c, A.t("Le volume"), A.e("chaque mois", 29) + .25, "Garanti", "Des dossiers qualifiés chaque mois")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 places"), texte="places par trimestre")


monter2(__file__, hl=["100", "projet [concret]", "le [budget]", "très [peu]", "le [tri]", "[réellement]", "soirées [entières]", "[garanti]", "5 [places]"],
        corrections=CORRECTIONS, scenes=scenes)
