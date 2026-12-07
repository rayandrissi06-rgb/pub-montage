"""Pub 14 : « Avocat indépendant, votre agenda vide coûte bien plus que vous ne pensez. » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s14_agenda_vide"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("agenda vide"), T["acc_fin"], "Agenda vide")
    R.titre(c, A.t("un coût"), A.e("silence") + .2, "Le coût du silence")
    R.liste(c, A.t("Les mois"), A.e("refuser") + .3, "Les mois vides", [
        (A.t("chiffre"), "Du chiffre d'affaires en moins", "non"), (A.t("l'angoisse"), "De l'angoisse en plus", "non"),
        (A.t("décisions"), "Des décisions dans l'urgence", "non"), (A.t("dossiers acceptés"), "Des dossiers qu'il fallait refuser", "non")],
        icone="agenda")
    R.titre(c, A.t("Maître Daniel"), A.e("vécu ça") + .1, "Il a vécu ça")
    R.titre(c, A.t("transformer"), A.e("en système") + .25, "En système")
    T["drop"] = A.t("Génération")
    R.parcours(c, A.t("Génération"), A.t("avec un engagement") - .05, "Notre équipe", [
        (A.t("Génération"), "Génération des prospects", "cible"), (A.t("prise de contact"), "Prise de contact", "tel"),
        (A.t("qualification"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmission"), "Transmission des dossiers", "envoi")])
    R.garantie(c, A.t("avec un engagement"), A.e("une garantie") + .25, "Garantie", "Un engagement sur le nombre de dossiers")
    R.titre(c, A.t("le luxe"), A.e("de choisir") + .15, "Le luxe de choisir")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 places"), texte="places par trimestre")


monter2(__file__, hl=["agenda [vide]", "du [silence]", "en [moins]", "en [plus]", "l'urgence", "[refuser]", "en [système]", "une [garantie]", "le [luxe]", "5 [places]"],
        corrections=CORRECTIONS, scenes=scenes)
