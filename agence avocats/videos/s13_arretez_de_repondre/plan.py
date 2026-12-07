"""Pub 13 : « Avocat, arrêtez de répondre à tout le monde. » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s13_arretez_de_repondre"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("arrêtez"), T["acc_fin"], "Arrêtez de répondre")
    R.titre(c, A.t("le début"), A.t("Avant") - .05, "Un vrai changement")
    R.liste(c, A.t("Avant"), A.e("grand-chose") + .3, "Avant", [
        (A.t("décrochait"), "Il décroche à chaque demande", "non"), (A.t("perdait"), "Des heures en rendez-vous sans suite", "non"),
        (A.t("rentrées"), "Épuisé, peu facturé", "non")], icone="horloge")
    R.titre(c, A.t("Aujourd'hui"), A.e("filtre tout") + .2, "L'équipe filtre tout")
    T["drop"] = A.t("Elle génère")
    R.parcours(c, A.t("Elle génère"), A.e("le budget", 16) + .25, "Notre équipe", [
        (A.t("génère"), "Génération des prospects", "cible"), (A.t("contacts"), "Prise de contact", "tel"),
        (A.t("qualifie"), "Qualification des demandes", "filtre"), (A.t("vérifie"), "Besoin et budget vérifiés", "loupe")])
    R.titre(c, A.t("vrai projet"), A.e("moyens de payer") + .2, "Un vrai projet")
    R.titre(c, A.t("Son temps"), A.e("ce qui compte") + .15, "Ce qui rapporte")
    R.garantie(c, A.t("Un nombre"), A.e("garanti") + .3, "Garanti", "Un nombre défini de dossiers chaque mois")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["[arrêtez]", "vrai [changement]", "chaque [demande]", "sans [suite]", "filtre [tout]", "vrai [projet]", "[rapporte]", "[garanti]", "5 [avocats]"],
        corrections=CORRECTIONS | {"premier rendez-vous": "premiers rendez-vous", "les rentrées épuisées": "il rentrait épuisé", "les contacts,": "les contacte,"},
        scenes=scenes)
