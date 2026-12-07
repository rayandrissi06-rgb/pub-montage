"""Pub 9 : « Avocat indépendant, voici exactement comment nous vous apportons des dossiers. » (les 5 étapes)
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s09_comment_ca_marche/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.tag(c, 0.05, T["acc_fin"], CIBLE)
    K.frise(c, A.t("Vous voulez"), A.t("Vous n'intervenez"), [
        (A.t("Étape 1"), "Prospects ciblés"), (A.t("Étape 2"), "Contact direct"), (A.t("Étape 3"), "Les bonnes questions"),
        (A.t("Étape 4"), "Besoin & budget vérifiés"), (A.t("Étape 5"), "Dossiers qualifiés transmis")],
        titre="Concrètement, avec nous", detail=True)
    K.etats(c, A.t("Vous n'intervenez"), A.t("Nous nous engageons"), [
        (A.t("Vous n'intervenez"), '<div class="fin">Vous n’intervenez</div><div class="moyen"><span class="or">qu’à la fin</span></div>')], h=130)
    K.pastille(c, A.t("Nous nous engageons"), A.t("Donc"), "Dossiers garantis chaque mois")
    K.bouton(c, A.t("Donc"), T["fin"], FIN["bouton"], "5 avocats par trimestre")


monter(__file__, accroche_hl=["[exactement]"], corps_hl=["[concrètement]", "votre [zone]", "[directement]", "bonnes [questions]", "besoin [réel]", "[uniquement]", "la [fin]", "une [garantie]", "5 [avocats]"],
       cta="donc cliquez ci-dessous|" + CTA, versions=UNE, corrections=CORRECTIONS | {"Avocats indépendants,": "Avocat indépendant,"}, cartes=cartes)
