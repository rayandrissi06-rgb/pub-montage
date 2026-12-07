"""Pub 9 : « Avocat indépendant, voici exactement comment nous vous apportons des dossiers. » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s09_comment_ca_marche"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("exactement"), T["acc_fin"], "5 étapes")
    R.titre(c, A.t("concrètement"), A.t("Étape 1") - .05, "Concrètement ?")
    E = [(A.t("Étape 1"), "Prospects ciblés", "cible"), (A.t("Étape 2"), "Contact direct", "tel"),
         (A.t("Étape 3"), "Les bonnes questions", "filtre"), (A.t("Étape 4"), "Besoin et budget vérifiés", "loupe"),
         (A.t("Étape 5"), "Dossiers qualifiés transmis", "envoi")]
    T["drop"] = A.t("Étape 1")
    R.parcours(c, A.t("Étape 1"), A.e("directement") + .25, "Concrètement, avec nous", E)
    R.titre(c, A.t("Étape 3"), A.e("bonnes questions") + .2, "Les bonnes questions")
    R.parcours(c, A.t("Étape 4"), A.e("ces filtres") + .25, "Concrètement, avec nous", E, deja=3)
    R.titre(c, A.t("Vous n'intervenez"), A.e("le mieux") + .2, "Qu'à la fin")
    R.garantie(c, A.t("Nous nous engageons"), A.e("une garantie") + .25, "Garantie", "Un nombre défini de dossiers chaque mois")
    R.titre(c, A.t("C'est ce que"), A.e("aujourd'hui") + .15, "Maître Daniel")
    R.fin(c, A.t("Donc"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["[exactement]", "[concrètement]", "votre [zone]", "[directement]", "bonnes [questions]", "besoin [réel]", "[uniquement]",
                      "la [fin]", "une [garantie]", "5 [avocats]"],
        corrections=CORRECTIONS | {"Avocats indépendants,": "Avocat indépendant,"}, scenes=scenes)
