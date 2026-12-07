"""Pub 13 : « Avocat, arrêtez de répondre à tout le monde. »
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s13_arretez_de_repondre/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.tag(c, 0.05, T["acc_fin"], CIBLE)
    K.etats(c, A.t("Le jour"), A.t("Avant"), [
        (A.t("Le jour"), '<div class="fin">Maître Daniel</div><div class="moyen">arrête de répondre<br>à <span class="or">tout le monde</span></div>'),
        (A.t("le début"), '<div class="moyen">Le début d’un<br><span class="or">vrai changement</span></div>')], h=130)
    K.liste(c, A.t("Avant"), A.t("Aujourd'hui"), "Avant", [
        (A.t("décrochait"), "Il décroche à chaque demande", A.t("décrochait") + .5, "non"),
        (A.t("perdait"), "Des rendez-vous sans suite", A.t("sans suite"), "non"),
        (A.t("rentrées"), "Épuisé, peu facturé", A.t("facturé"), "non")])
    K.frise(c, A.t("Aujourd'hui"), A.t("Il ne rencontre"), [
        (A.t("génère"), "Prospects"), (A.t("contacts"), "Contact"), (A.t("qualifie"), "Qualification"),
        (A.t("vérifie"), "Besoin & budget")], titre="Aujourd’hui, l’équipe filtre tout")
    K.etats(c, A.t("Il ne rencontre"), A.t("Un nombre"), [
        (A.t("Il ne rencontre"), '<div class="moyen">Un <span class="or">vrai projet</span><br>et les <span class="or">moyens de payer</span></div>'),
        (A.t("Son temps"), '<div class="moyen">Son temps pour<br><span class="or">ce qui rapporte</span></div>')], h=130)
    K.pastille(c, A.t("Un nombre"), A.t("Cliquez"), "Dossiers garantis chaque mois")
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "5 avocats par trimestre")


monter(__file__, accroche_hl=["[arrêtez]"], corps_hl=["vrai [changement]", "chaque [demande]", "sans [suite]", "filtre [tout]", "vrai [projet]", "[rapporte]", "[garanti]", "5 [avocats]"],
       cta=CTA, versions=UNE, corrections=CORRECTIONS | {"premier rendez-vous": "premiers rendez-vous", "les rentrées épuisées": "il rentrait épuisé", "les contacts,": "les contacte,"}, cartes=cartes)
