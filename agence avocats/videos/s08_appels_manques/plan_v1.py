"""Pub 8 : « Avocat, combien d'appels manquez-vous pendant vos rendez-vous ? » — 4 musiques (pour choisir).
   Lancer depuis la racine : work/.venv/bin/python "agence avocats/videos/s08_appels_manques/plan.py" puis kit_agence/bake.py, puis le rendu."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_agence")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter, MUSIQUES
from agence_corps import CTA, CORRECTIONS, CIBLE, FIN


def cartes(c, A, K, T):
    K.tag(c, 0.05, T["acc_fin"], CIBLE)
    tel = lambda h, txt, coul="rgba(255,255,255,.78)": (f'<div style="display:flex;align-items:center;gap:26px"><span style="width:84px;height:84px;border-radius:50%;'
                                                       f'background:{K.OR};display:flex;align-items:center;justify-content:center">{K.icone("tel", 46)}</span>'
                                                       f'<span class="gros">{h}</span></div><div class="fin" style="color:{coul}">{txt}</div>')
    K.etats(c, A.t("18h47"), A.t("Dans notre système"), [
        (A.t("18h47"), tel("18:47", "Appel entrant pendant votre rendez-vous")),
        (A.t("Vous ne décrochez"), tel("18:47", "Appel manqué", "#F07A72")),
        (A.t("18h52"), tel("18:52", "Un autre cabinet a répondu", "#fff")),
        (A.t("Voilà comment"), '<div class="moyen"><span class="barre">Dossier perdu<i></i></span></div>'),
    ], h=170)
    c.sfx("notif", A.t("18h47") + .1, -8)
    K.frise(c, A.t("Dans notre système"), A.t("Maître Daniel"), [
        (A.t("contacté rapidement"), "Contact rapide"), (A.t("qualifiée"), "Demande qualifiée"),
        (A.t("besoin et le budget"), "Besoin & budget vérifiés"), (A.t("vous ne recevez"), "Dossiers transmis")], titre="Notre système")
    K.etats(c, A.t("Maître Daniel"), A.t("Le volume"), [
        (A.t("Maître Daniel"), '<div class="gros or">0</div><div class="fin">appel manqué pour Maître Daniel</div>')], h=150)
    K.pastille(c, A.t("Le volume"), A.t("Cliquez"), "Volume garanti chaque mois")
    K.bouton(c, A.t("Cliquez"), T["fin"], FIN["bouton"], "5 avocats par trimestre")


monter(__file__, accroche_hl=["[d'appels]"], corps_hl=["18h47", "18h52", "autre [cabinet]", "[disparaît]", "[rapidement]", "[garanti]", "5 [avocats]"],
       cta=CTA, versions=MUSIQUES, corrections=CORRECTIONS, cartes=cartes)
