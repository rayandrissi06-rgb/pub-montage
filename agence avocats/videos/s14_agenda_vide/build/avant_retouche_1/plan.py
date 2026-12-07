"""Pub 14 : « Avocat indépendant, votre agenda vide coûte bien plus que vous ne pensez. »
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s14_agenda_vide/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN
UNE = dict(list(MUSIQUES.items())[:1])          # la 1re musique ; les 4 sont sur la pub 8 (pour choisir)


def cartes(c, A, K, T):
    K.agenda(c, A.t("votre agenda"), A.t("Il y a"), [(A.t("votre agenda"), "vide", "Semaine prochaine : rien")])
    K.liste(c, A.t("Il y a"), A.t("Maître Daniel"), "Le coût du silence", [
        (A.t("chiffre"), "Moins de chiffre d’affaires", A.t("chiffre") + .4, "non"),
        (A.t("l'angoisse"), "Plus d’angoisse", A.t("l'angoisse") + .3, "non"),
        (A.t("décisions"), "Des décisions dans l’urgence", A.t("l'urgence"), "non"),
        (A.t("dossiers acceptés"), "Des dossiers à refuser", A.t("refuser"), "non")])
    K.etats(c, A.t("Maître Daniel"), A.t("Génération"), [
        (A.t("Maître Daniel"), '<div class="moyen">Maître Daniel a vécu ça</div>'),
        (A.t("transformer"), '<div class="fin">l’incertitude</div><div class="moyen">transformée en <span class="or">système</span></div>')], h=130)
    K.frise(c, A.t("Génération"), A.t("Vous retrouverez"), [
        (A.t("Génération"), "Génération"), (A.t("prise de contact"), "Contact"), (A.t("qualification"), "Qualification"),
        (A.t("vérification"), "Besoin & budget"), (A.t("transmission"), "Transmission")], titre="Tout est pris en charge")
    K.agenda(c, A.t("Vous retrouverez"), A.t("Cliquez"), [(A.t("Vous retrouverez"), "plein", "Le luxe de choisir")])
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "5 places par trimestre")


monter(__file__, accroche_hl=["agenda [vide]"], corps_hl=["du [silence]", "en [moins]", "en [plus]", "l'urgence", "[refuser]", "en [système]", "une [garantie]", "le [luxe]", "5 [places]"],
       cta=CTA, versions=UNE, corrections=CORRECTIONS, cartes=cartes)
