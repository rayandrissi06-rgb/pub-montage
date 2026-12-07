"""Pub 19 : « Avocat, nous refusons plus de cabinets que nous n'en acceptons. » — style des vidéos de réf (kit_agence/style_ref.py).
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s19_nous_refusons"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("nous refusons"), T["acc_fin"], "Plus de refus")
    R.titre(c, A.t("Pourquoi"), A.t("Parce qu'un") + .5, "Pourquoi ?")          # 0,5 s de plus : entrée et sortie ne se chevauchent pas
    R.titre(c, A.t("calibré"), A.t("spécialité") - .3, "Calibré avec soin")      # son visage sur l'explication : cartes ≈ 70 % (réf ≈ 60 %)
    R.liste(c, A.t("spécialité") - .3, A.e("honoraires") + .3, "Un système calibré sur", [
        (A.t("spécialité"), "Votre spécialité", "oui"), (A.t("zone"), "Votre zone", "oui"),
        (A.t("type de"), "Votre type de clients", "oui"), (A.t("honoraires"), "Vos honoraires", "oui")], icone="cible")
    al = A.t("Alors nous limitons")
    R.places(c, al, A.e("trimestre", al) + .4, 5, [(al, 0, "Accompagnement limité")], gros="5", texte="avocats par trimestre")
    R.titre(c, A.t("Maître Daniel"), A.e("sélectionné") + .15, "Sélectionné")
    T["drop"] = A.t("Maître Daniel")
    R.parcours(c, A.t("et reçoit"), A.t("avec un engagement") - .05, "Chaque mois", [
        (A.t("génération"), "Génération des prospects", "cible"), (A.t("contact|contacts"), "Prise de contact", "tel"),
        (A.t("qualification|qualifications"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmission"), "Transmission des dossiers", "envoi")])
    R.garantie(c, A.t("avec un engagement"), A.e("une garantie") + .25, "Garantie", "Un engagement sur le volume")
    R.fin(c, A.t("Voyons"), T["fin"], texte="places par trimestre")


monter2(__file__, hl=["[refusons]", "avec [soin]", "votre [spécialité]", "votre [zone]", "type de [client]", "vos [honoraires]",
                      "5 avocats [indépendants]", "[sélectionné]", "une [garantie]"],
        corrections=CORRECTIONS | {"Avocats,": "Avocat,", "cabinet": "cabinets", "client,": "clients,", "indépendant": "indépendants", "contacts,": "contact,",
                                   "qualifications,": "qualification,"}, scenes=scenes)
