"""Pub 17 : « Avocat, une garantie sans piège, ça existe. » — style des vidéos de réf (kit_agence/style_ref.py).
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s17_garantie_sans_piege"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS, carte


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("une garantie"), T["acc_fin"], "Une garantie sans piège")
    R.titre(c, A.t("Où est"), A.e("le piège") + .25, "Où est le piège ?")
    R.titre(c, A.e("le piège") + .3, A.e("logique") + .2, "Juste une logique")
    R.garantie(c, A.t("Nous nous engageons"), A.e("chaque mois") + .2, "Un nombre défini", "De nouveaux dossiers qualifiés chaque mois")
    R.etats(c, A.t("Et si"), A.e("s'applique") + .3, [
        (A.t("Et si"), carte(R, "non", "Résultats", "non atteints ?", coul="#E8685F", blanc=True, petit=72, bas_style="bl")),
        (A.t("notre garantie"), carte(R, "bouclier", "La garantie", "s'applique", petit=72, bas_style="bl"))], tag="Et si…")
    R.titre(c, A.t("C'est donc nous"), A.e("pas vous") + .15, "Le risque, c'est pour nous")
    T["drop"] = A.t("C'est donc nous")
    R.titre(c, A.t("Si nous prenons"), A.e("Maître Daniel") + .15, "Un système qui a fait ses preuves")
    R.parcours(c, A.t("Génération"), A.e("maîtrisé") + .25, "Tout est maîtrisé", [
        (A.t("Génération"), "Génération des prospects", "cible"), (A.t("contact"), "Prise de contact", "tel"),
        (A.t("qualification"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe")])
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["sans [piège]", "le [piège]", "une [logique]", "nombre [défini]", "[atteints]", "le [risque]", "ses [preuves]",
                      "[maîtrisé]", "5 [avocats]"],
        corrections=CORRECTIONS, scenes=scenes)
