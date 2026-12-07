"""Pub 11 : « Avocat indépendant, il ne reste plus que 5 places ce trimestre. »
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s11_cinq_places/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.tag(c, 0.05, A.t("5 places"), CIBLE)
    K.places(c, A.t("5 places"), A.t("Et ce n'est"), 5, [
        (A.t("5 places"), 0, "5 places ce trimestre"), (A.t("Pas 6"), 0, "Pas 6. Pas 10. Cinq.")])
    K.etats(c, A.t("Et ce n'est"), A.t("calibré"), [
        (A.t("Et ce n'est"), '<div class="moyen"><span class="barre">Argument marketing<i></i></span></div><div class="fin">une vraie limite</div>')], h=130)
    K.liste(c, A.t("calibré"), A.t("Maître Daniel"), "Un système calibré sur", [
        (A.t("spécialité"), "Votre spécialité", A.t("spécialité") + .3, "oui"),
        (A.t("zone"), "Votre zone", A.t("zone") + .2, "oui"),
        (A.t("dossiers idéaux"), "Vos dossiers idéaux", A.t("idéaux"), "oui")])
    K.places(c, A.t("Maître Daniel"), A.t("Aujourd'hui"), 5, [(A.t("pris"), 1, "Maître Daniel a pris l’une d’elles")])
    K.frise(c, A.t("Aujourd'hui"), A.t("Et tout est"), [
        (A.t("génération"), "Génération"), (A.e("prospects") + .15, "Contact"), (A.t("qualification"), "Qualification"),
        (A.t("vérification"), "Besoin & budget"), (A.t("transmission"), "Transmission")], titre="Pour lui, notre équipe gère")
    K.pastille(c, A.t("Et tout est"), A.t("Quand"), "Tout est garanti")
    K.places(c, A.t("Quand"), A.t("Cliquez"), 5, [(A.t("Quand"), 0, "Quand les 5 sont prises…"), (A.t("la liste"), 5, "… la liste se ferme")])
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "Avant qu’il soit trop tard")


monter(__file__, accroche_hl=["5 [places]"], corps_hl=["[marketing]", "vraiment [calibré]", "dossiers [idéaux]", "[l'une]", "[garanti]", "se [ferme]", "trop [tard]"],
       cta=CTA, versions=UNE, corrections=CORRECTIONS | {"le compte-taxe,": "le contact,"}, cartes=cartes)
