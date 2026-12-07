"""Pub 12 : « Avocat, voici ce que les agences classiques ne vous diront jamais. »
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s12_agences_classiques/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.tag(c, 0.05, T["acc_fin"], CIBLE)
    K.etats(c, A.t("Elles vendent"), A.t("Vous recevez"), [
        (A.t("Elles vendent"), '<div class="moyen">Elles vendent des <span class="or">leads</span></div><div class="fin">et après, ce n’est plus leur problème</div>')], h=130)
    K.liste(c, A.t("Vous recevez"), A.t("Notre approche"), "Votre liste de leads", [
        (A.t("Certains"), "Ne répond pas", A.t("répondent"), "non"),
        (A.t("d'autres n'ont"), "Aucun budget", A.t("aucun budget"), "non"),
        (A.t("d'autres ne savent"), "Ne sait pas ce qu’il veut", A.t("savent"), "non")])
    K.frise(c, A.t("Notre approche"), A.t("Si ce n'est"), [
        (A.t("génération"), "Génération"), (A.t("qualification"), "Qualification"), (A.t("vérification"), "Besoin & budget"),
        (A.t("dossiers qualifiés"), "Dossiers qualifiés")], titre="Notre approche : tout le parcours")
    K.pastille(c, A.t("Si ce n'est"), A.t("Maître Daniel"), "Notre garantie s’applique")
    K.etats(c, A.t("Maître Daniel"), A.t("Cliquez"), [
        (A.t("Maître Daniel"), '<div class="fin">Maître Daniel a connu</div><div class="moyen"><span class="barre">l’autre modèle<i></i></span></div>')], h=130)
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "5 avocats par trimestre")


monter(__file__, accroche_hl=["agences [classiques]"], corps_hl=["les [leads]", "leur [problème]", "aucun [budget]", "[l'opposé]", "dossiers [qualifiés]", "[garantie]", "5 [avocats]"],
       cta=CTA, versions=UNE, corrections=CORRECTIONS | {"Avocats, voici": "Avocat, voici", "simple contact.": "simples contacts."}, cartes=cartes)
