"""Pub 12 : « Avocat, voici ce que les agences classiques ne vous diront jamais. » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s12_agences_classiques"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("agences classiques"), A.e("diront pas") + .2, "Agences classiques")
    R.titre(c, A.t("Elles vendent"), A.t("ce n'est plus") - .05, "Elles vendent les leads")
    R.titre(c, A.t("ce n'est plus"), A.e("leur problème") + .2, "Plus leur problème")
    R.liste(c, A.t("Vous recevez"), A.e("qu'ils veulent") + .3, "Votre liste de leads", [
        (A.t("Certains"), "Ne répond pas", "non"), (A.t("d'autres n'ont"), "Aucun budget", "non"),
        (A.t("d'autres ne savent"), "Ne sait pas ce qu'il veut", "non")], tag="Agences classiques")
    R.titre(c, A.t("Notre approche"), A.e("l'opposé") + .1, "À l'opposé")
    T["drop"] = A.t("Nous prenons")
    R.parcours(c, A.t("Nous prenons"), A.e("simple contact") + .2, "Tout le parcours", [
        (A.t("génération"), "Génération", "cible"), (A.t("qualification"), "Qualification", "filtre"),
        (A.t("vérification"), "Besoin et budget vérifiés", "loupe"), (A.t("dossiers qualifiés"), "Dossiers qualifiés, pas de simples contacts", "envoi")])
    R.garantie(c, A.t("Si ce n'est"), A.e("s'applique") + .25, "Garantie", "Si l'objectif n'est pas atteint")
    R.titre(c, A.t("l'autre modèle"), A.e("nous voir") + .15, "L'autre modèle")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["agences [classiques]", "les [leads]", "leur [problème]", "aucun [budget]", "[l'opposé]", "dossiers [qualifiés]", "[garantie]", "5 [avocats]"],
        corrections=CORRECTIONS | {"Avocats, voici": "Avocat, voici", "simple contact.": "simples contacts."}, scenes=scenes)
