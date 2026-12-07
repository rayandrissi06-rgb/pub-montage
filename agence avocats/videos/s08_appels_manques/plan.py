"""Pub 8 : « Avocat, combien d'appels manquez-vous pendant vos rendez-vous ? » — v2 au style des vidéos de réf (kit_agence/style_ref.py).
   v1 (cartes au-dessus de la tête, 4 musiques) : plan_v1.py.
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/kit_agence/chaine.py" fabriquer s08_appels_manques"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
from agence_corps import CORRECTIONS


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"])
    R.titre(c, A.t("d'appels"), T["acc_fin"], "Appels manqués ?")
    tel = lambda h, icn, coul, txt: (f'<div style="position:absolute;left:0;right:0;top:56px;display:flex;justify-content:center">{R.ic(icn, 78, coul, 1.7)}</div>'
                                     f'<div class="gt bl" style="top:160px;width:920px;font-size:150px">{h}</div>'
                                     f'<div class="sb" style="top:330px;width:920px;font-size:42px;font-weight:600;color:{coul}">{txt}</div>')
    R.etats(c, A.t("18h47"), A.e("demain matin") + .3, [
        (A.t("18h47"), tel("18:47", "tel", "#fff", "Appel entrant")),
        (A.t("Vous ne décrochez"), tel("18:47", "manque", "#E8685F", "Appel manqué")),
        (A.t("vous vous dites"), tel("18:47", "horloge", "rgba(255,255,255,.85)", "« Je rappellerai demain matin »"))],
        tag="Pendant votre rendez-vous")
    R.titre(c, A.t("18h52"), A.t("Voilà comment") - .05, "18h52 : un autre cabinet")
    R.titre(c, A.t("Voilà comment"), A.e("disparaît") + .2, "Dossier perdu")
    T["drop"] = A.t("Dans notre système")
    R.parcours(c, A.t("Dans notre système"), A.e("votre temps") + .25, "Notre système", [
        (A.t("contacté rapidement"), "Contact rapide", "tel"), (A.t("qualifiée"), "Demande qualifiée", "filtre"),
        (A.t("le besoin"), "Besoin et budget vérifiés", "loupe"), (A.t("vous ne recevez"), "Dossiers qui valent votre temps", "envoi")])
    R.titre(c, A.t("ne rate plus"), A.e("lui-même") + .15, "0 appel manqué")
    R.garantie(c, A.t("Le volume"), A.e("chaque mois", 28) + .25, "Garanti", "Un volume de dossiers chaque mois")
    R.fin(c, A.t("Cliquez"), T["fin"], t_places=A.t("5 avocats"), texte="avocats par trimestre")


monter2(__file__, hl=["[d'appels]", "18h47", "18h52", "autre [cabinet]", "[disparaît]", "[rapidement]", "[garanti]", "5 [avocats]"],
        corrections=CORRECTIONS, scenes=scenes)
