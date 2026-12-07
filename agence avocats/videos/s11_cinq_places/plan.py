"""Pub 11 : « Avocat indépendant, il ne reste plus que 5 places ce trimestre. » — v2 au style des vidéos de réf (kit_agence/style_ref.py). v1 : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s11_cinq_places"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("5 places"), T["acc_fin"], "5 places")
    deb = A.t("Ce trimestre", T["acc_fin"] - .1)              # la phrase qui suit l'accroche (l'accroche finit déjà par « ce trimestre »)
    R.places(c, deb, A.e("5", 5.0) + .35, 5, [
        (deb, 0, "Nous ouvrons 5 places"), (A.t("Pas 6"), 0, "Pas 6. Pas 10. Cinq.")], gros="5", texte="places ce trimestre")
    R.titre(c, A.t("argument marketing"), A.t("calibré") - .05, "Pas un argument marketing")
    R.liste(c, A.t("calibré"), A.e("idéaux") + .3, "Un système calibré sur", [
        (A.t("spécialité"), "Votre spécialité", "oui"), (A.t("zone"), "Votre zone", "oui"), (A.t("dossiers idéaux"), "Vos dossiers idéaux", "oui")],
        icone="cible")
    R.titre(c, A.t("Maître Daniel"), A.e("ces places") + .15, "Une place prise")
    T["drop"] = A.t("Aujourd'hui")
    R.parcours(c, A.t("Aujourd'hui"), A.e("des dossiers", 20) + .25, "Notre équipe gère", [
        (A.t("génération"), "Génération des prospects", "cible"), (A.t("compte-taxe"), "Prise de contact", "tel"),
        (A.t("qualification"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmission"), "Transmission des dossiers", "envoi")])
    R.titre(c, A.t("Et tout est"), A.e("garanti") + .3, "Tout est garanti")
    R.titre(c, A.t("la liste"), A.e("trimestre suivant") + .2, "La liste se ferme")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("trop tard"), texte="places ce trimestre")


monter2(__file__, hl=["5 [places]", "[marketing]", "vraiment [calibré]", "dossiers [idéaux]", "[l'une]", "[garanti]", "se [ferme]", "trop [tard]"],
        corrections=CORRECTIONS | {"le compte-taxe,": "le contact,"}, scenes=scenes)
