"""Pub 2 de Mathis : « Votre carnet de devis est plein ? » (dernière reprise du tournage, faite après les réels, « bien faite »
   selon lui). Il ne regarde jamais la caméra 1 dans cette prise : plans de face et trois-quarts en alternance.
   Lancer depuis la racine : work/.venv/bin/python "Mathis lepoutre/kit_mathis/chaine.py" fabriquer p2_carnet_de_devis_plein"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_mathis")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
import preuve as P
import etalonnage as G
from mathis_corps import CORRECTIONS, HL, preuve


def scenes(c, A, R, T):
    t_alors = A.t("Alors")
    R.pilule(c, 0.05, t_alors - .05, "Couvreurs")
    # (fin à « Beaucoup », pas à T["acc_fin"] : l'accroche finit avant « Alors », la carte n'aurait jamais paru)
    R.liste(c, t_alors, A.t("Beaucoup") - .02, "Votre activité", [(A.t("Alors") + .1, "Carnet de devis plein", "oui"),
                                                                    (A.t("trésorerie"), "Trésorerie pleine", "non")], icone="devis")
    P.illustration(c, A.t("Beaucoup"), A.t("des devis"), "pexels_2675565.mp4", 3.7, cx=0.12, grade=G.BROLL_PLAT)   # vrai couvreur (Pexels 2675565, demandé le 04/11 au lieu du maçon Mixkit 1436)
    R.etats(c, A.t("des devis"), A.t("et un chiffre") - .02, [
        (A.t("des devis"), '<div style="position:absolute;left:0;right:0;top:46px;display:flex;justify-content:center">' + R.ic("envoi", 84, R.OR, 1.6) + '</div>'
                           '<div class="gt bl" style="top:160px;width:920px;font-size:92px">Devis envoyés</div>'
                           '<div class="sb" style="top:280px;width:920px;font-size:46px;font-weight:600">partout</div>'),
        (A.t("des clients"), '<div style="position:absolute;left:0;right:0;top:46px;display:flex;justify-content:center">' + R.ic("tel", 84, "rgba(255,255,255,.85)", 1.6) + '</div>'
                             '<div class="gt bl" style="top:165px;width:920px;font-size:80px">« On vous rappelle »</div>')])
    P.courbe(c, A.t("et un chiffre"), A.e("oreille") + .25, "Chiffre d'affaires",
             legende=[(A.t("selon"), "Selon la météo…"), (A.t("et le bouche"), "… et le bouche-à-oreille")])
    R.titre(c, A.t("C'est un problème"), A.e("système") + .1, "Un problème de système")
    R.liste(c, A.t("Sans méthode"), A.e("convertir") + .3, "Sans méthode", [(A.t("capter"), "Capter la demande locale", "non"),
            (A.t("la relancer"), "La relancer", "non"), (A.t("et la convertir"), "La convertir", "non")], icone="cible")
    R.titre(c, A.t("on subit"), A.e("piloter") + .2, "Piloter, pas subir")
    t_ex = A.t("C'est exactement"); T["drop"] = t_ex
    R.parcours(c, t_ex, A.e("l'organisation") + .3, "Ce qu'on met en place", [
        (A.t("publicité"), "La publicité", "megaphone"), (A.t("relances"), "Les relances", "relance"),
        (A.t("prise"), "La prise de rendez-vous", "agenda"), (A.t("l'organisation"), "L'organisation", "liste")])
    R.points(c, A.t("Vous n'avez plus"), A.e("calendrier") + .25, 21, [(A.t("Vous n'avez plus") + .05, 21, "Plus besoin de courir"),
             (A.t("qualifiées"), 21, "Des demandes déjà qualifiées", True)], cols=7, d=64, gap=24, tag="Votre calendrier")
    R.titre(c, A.t("Ce que ça donne"), A.e("fait", A.t("Ce que ça donne")) + .15, "Ce que ça donne")
    preuve(c, A, P, T)
    R.titre(c, A.t("je ne travaille"), A.e("monde") + .2, "Pas avec tout le monde")
    R.liste(c, A.t("Je cherche"), A.e("demande", A.t("Je cherche")) + .3, "Profil recherché", [
        (A.t("solides"), "Entreprise déjà solide", "oui"), (A.t("expertise"), "Expertise commerciale", "oui"),
        (A.t("d'absorber"), "Service capable d'absorber", "oui")], icone="toit")
    t_3 = A.t("3 places|Trois places")
    P.bouton_bas(c, A.t("remplissez"), t_3)
    P.fin_mathis(c, t_3, T["fin"], t_places=t_3 + .05, gros="3", texte="places disponibles", sous="Audit gratuit")


monter2(__file__, hl=HL + ["[plein]", "[trésorerie]", "[partout]", "[yo-yo]", "[météo]", "[système]", "[piloter]", "[publicité]", "[relances]",
                           "[rendez-vous]", "[l'organisation]", "[qualifiées]", "[honnête]", "[solides]", "[rêve]"],
        corrections=CORRECTIONS, scenes=scenes)
