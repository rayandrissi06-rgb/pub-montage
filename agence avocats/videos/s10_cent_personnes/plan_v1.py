"""Pub 10 : « Avocat, sur 100 personnes qui recherchent un avocat, combien signeront vraiment ? »
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s10_cent_personnes/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.points(c, A.t("100"), A.t("Notre travail"), 100, [
        (A.t("100"), 100, "100 personnes cherchent un avocat"),
        (A.t("projet concret"), 34, "Un projet concret ?"),
        (A.t("le budget"), 9, "Le budget pour vos honoraires ?"),
        (A.t("Très peu"), 9, "Très peu.", True)], cols=20, d=22)
    K.frise(c, A.t("Notre travail"), A.t("Maître Daniel"), [
        (A.t("générons"), "Prospects"), (A.t("contactons"), "Contact"), (A.t("qualifions"), "Qualification"),
        (A.t("vérifions"), "Besoin & budget"), (A.t("transmettons"), "Dossiers prêts")], titre="Le tri, avant vous")
    K.etats(c, A.t("Maître Daniel"), A.t("Le volume"), [
        (A.t("Maître Daniel"), '<div class="moyen">Des soirées <span class="or">retrouvées</span></div><div class="fin">plus de temps perdu avec les curieux</div>')], h=130)
    K.pastille(c, A.t("Le volume"), A.t("Cliquez"), "Volume garanti chaque mois")
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "Seulement 5 places par trimestre")


monter(__file__, accroche_hl=["100"], corps_hl=["projet [concret]", "le [budget]", "très [peu]", "le [tri]", "[réellement]", "soirées [entières]", "[garanti]", "5 [places]"],
       cta=CTA, versions=UNE, corrections=CORRECTIONS, cartes=cartes)
