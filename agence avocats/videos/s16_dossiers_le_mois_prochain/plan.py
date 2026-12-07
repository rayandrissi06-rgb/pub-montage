"""Pub 16 : « Avocat indépendant, et si vous receviez 27 nouveaux dossiers qualifiés le mois prochain ? » — style des vidéos de réf.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s16_dossiers_le_mois_prochain"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS, carte


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("27"), T["acc_fin"], "27 dossiers qualifiés ?")
    R.liste(c, A.t("Tous avec"), A.e("vérifié") + .3, "Chaque dossier", [
        (A.t("besoin réel"), "Un besoin réel", "oui"), (A.t("projet concret"), "Un projet concret", "oui"),
        (A.t("budget vérifié"), "Un budget vérifié", "oui")], icone="liste")
    R.etats(c, A.t("Pas des curieux"), A.e("des dossiers qualifiés") + .3, [
        (A.t("Pas des curieux"), carte(R, "non", R.barre("Curieux"), "", coul="#E8685F", grand=110, blanc=True)),
        (A.t("pas des dossiers flous"), carte(R, "non", R.barre("Dossiers flous"), "", coul="#E8685F", grand=96, blanc=True)),
        (A.t("des dossiers qualifiés"), carte(R, "oui", "Dossiers qualifiés", "", grand=92))], tag="Ce que vous recevez")
    R.titre(c, A.t("C'est ce que"), A.e("Maître Daniel") + .15, "Comme Maître Daniel")
    T["drop"] = A.t("Notre équipe")
    R.parcours(c, A.t("Notre équipe"), A.e("transmission") + .3, "Notre équipe s'occupe de tout", [
        (A.t("Génération"), "Génération des prospects", "cible"), (A.t("prise de contact"), "Prise de contact", "tel"),
        (A.t("qualification"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe"),
        (A.t("transmission"), "Transmission des dossiers", "envoi")])
    R.titre(c, A.t("Vous vous concentrez"), A.e("métier") + .15, "Votre métier")
    R.garantie(c, A.t("Et comme nous"), A.e("attendre") + .25, "Garanti", "Un nombre défini de dossiers chaque mois")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 places"), texte="places par trimestre")


monter2(__file__, hl=["27", "[qualifiés]", "besoin [réel]", "projet [concret]", "budget [vérifié]", "[curieux]", "dossiers [flous]",
                      "votre [métier]", "nombre [défini]", "5 [places]"],
        corrections=CORRECTIONS | {"Avocats indépendants, et": "Avocat indépendant, et"},   # l'accroche seule (plus loin : « des avocats indépendants »)
        scenes=scenes)
