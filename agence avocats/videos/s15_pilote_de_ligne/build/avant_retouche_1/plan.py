"""Pub 15 : « Avocat, votre valeur n'est pas dans la prospection. » — style des vidéos de réf (kit_agence/style_ref.py).
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s15_pilote_de_ligne"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS, carte


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("votre valeur"), T["acc_fin"], "Pas dans la prospection")
    R.liste(c, A.t("Un pilote"), A.e("plus haute") + .3, "Un pilote de ligne", [
        (A.t("billets"), "Vendre les billets", "non"), (A.t("valises"), "Contrôler les valises", "non"),
        (A.t("l'embarquement"), "Gérer l'embarquement", "non"), (A.t("Il pilote"), "Piloter", "oui")], icone="avion")
    v = A.t("Votre cabinet")
    R.titre(c, v, A.t("votre valeur", v) - .05, "Votre cabinet : pareil")
    R.etats(c, A.t("votre valeur", v), A.e("prospection", v) + .3, [
        (A.t("le conseil"), carte(R, "balance", "Le conseil", "et la défense", petit=72, bas_style="bl")),
        (A.t("pas la prospection"), carte(R, "balance", "Conseil et défense", R.barre("Prospection"), grand=70, petit=96, bas_style="bl"))],
        tag="Votre valeur")
    T["drop"] = A.t("Nous avons construit")
    R.titre(c, A.t("Nous avons construit"), A.e("pilotage") + .15, "Au poste de pilotage")
    R.parcours(c, A.t("Nous générons"), A.e("traités") + .25, "Notre système", [
        (A.t("Nous générons"), "Génération des prospects", "cible"), (A.t("contactons"), "Prise de contact", "tel"),
        (A.t("qualifions"), "Qualification", "filtre"), (A.t("vérifions"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmettons"), "Dossiers prêts à être traités", "envoi")])
    R.garantie(c, A.t("garanti|garantie"), A.e("chaque mois") + .2, "Garanti", "Un volume défini chaque mois")
    R.titre(c, A.t("Maître Daniel"), A.e("commandes") + .15, "Il a repris les commandes")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["la [prospection]", "les [billets]", "les [valises]", "plus [haute]", "le [conseil]", "la [défense]", "de [pilotage]",
                      "[garanti]|[garantie]", "les [commandes]", "5 [avocats]"],
        corrections=CORRECTIONS | {"garantie par": "Garanti par", "Garantis par": "Garanti par"}, scenes=scenes)
