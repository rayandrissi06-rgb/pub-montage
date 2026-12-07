"""Pub 20 (retargeting) : « Avocat, vous avez déjà vu cette annonce plusieurs fois. Voici pourquoi. » — style des vidéos de réf.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s20_deja_vu_cette_annonce"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS, carte


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("déjà vu"), T["acc_fin"], "Déjà vue plusieurs fois ?")
    R.titre(c, A.t("Voici pourquoi"), A.e("trois questions") + .2, "3 questions")
    q1, q2, q3 = A.t("ça marche"), A.t("c'est risqué"), A.t("me prendre")
    R.etats(c, q1 - .45, q2 - .5, [
        (q1 - .45, carte(R, "liste", "Ça marche", "vraiment ?", grand=96, petit=80, blanc=True, bas_style="bl")),
        (A.t("Maître Daniel"), carte(R, "perso", "Maître Daniel", "des dossiers qualifiés chaque mois", grand=88))], tag="Question 1")
    R.etats(c, q2 - .45, A.e("une garantie") + .3, [
        (q2 - .45, carte(R, "liste", "C'est risqué ?", "", grand=104, blanc=True)),
        (A.t("Non", q2), carte(R, "bouclier", "Non", "nombre défini de dossiers + garantie", grand=150))], tag="Question 2")
    R.etats(c, q3 - .6, A.t("Génération") - .05, [
        (q3 - .6, carte(R, "horloge", "Ça me prend", "du temps ?", grand=96, petit=80, blanc=True, bas_style="bl")),
        (A.t("Non", q3), carte(R, "horloge", "Non", "notre équipe s'occupe de tout", grand=150))], tag="Question 3")
    T["drop"] = A.t("Non", q2)                 # sur la réponse « Non, » (q2 − 0,45 tombe avant 12,4 s, la borne du départ de la musique)
    R.parcours(c, A.t("Génération"), A.e("budget") + .3, "Notre équipe s'occupe de tout", [
        (A.t("Génération"), "Génération des prospects", "cible"), (A.t("contact|contacts"), "Prise de contact", "tel"),
        (A.t("qualification|qualifications"), "Qualification", "filtre"), (A.t("vérification"), "Besoin et budget vérifiés", "loupe")])
    R.titre(c, A.t("Il ne reste"), A.e("qu'une question") + .15, "Une dernière question")
    R.titre(c, A.t("Y a-t-il"), A.t("Donc cliquez") - .05, "Encore une place pour vous ?")
    R.fin(c, A.t("Donc cliquez"), T["fin"], t_places=A.t("vous contactera") - .3, texte="places ce trimestre")


monter2(__file__, hl=["[plusieurs] fois", "trois [questions]", "[vraiment]", "[risqué]", "une [garantie]", "du [temps]", "de [tout]",
                      "[question]", "une [place]", "que [5]"],
        corrections=CORRECTIONS | {"contacts,": "contact,", "qualifications,": "qualification,"}, scenes=scenes)
