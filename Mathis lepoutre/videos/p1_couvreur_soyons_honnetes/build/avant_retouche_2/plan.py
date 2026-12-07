"""Pub 1 de Mathis : « Couvreur, soyons honnêtes » (2e passage du tournage). Chaque phrase illustrée : cartes sur le visage flou
   (kit_mathis/style_ref.py, preuve.py), plans d'illustration Mixkit (broll/), témoignages de Lenny et Steve dans leur cadre,
   caméra 1 quand il la regarde (« Publicité, appel… », l'appel final).
   Lancer depuis la racine : work/.venv/bin/python "Mathis lepoutre/kit_mathis/chaine.py" fabriquer p1_couvreur_soyons_honnetes"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_mathis")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
import preuve as P
from mathis_corps import CORRECTIONS, HL, preuve


def scenes(c, A, R, T):
    # accroche : de face, pastille « Couvreurs », puis le constat devis ✓ / cash ✗
    t_dev = A.t("les devis")
    R.pilule(c, 0.05, t_dev - .05, "Couvreurs")
    R.liste(c, t_dev, T["acc_fin"] + .1, "Soyons honnêtes", [(A.t("s'accumulent"), "Les devis s'accumulent", "oui"),
                                                              (A.t("cash"), "Le cash arrive", "non")], icone="devis")
    # l'orage, le téléphone, les heures à chiffrer
    P.illustration(c, A.t("Après"), A.t("le téléphone"), "mixkit_21585.mp4", 1.0)
    P.illustration(c, A.t("le téléphone"), A.t("et vous passez"), "mixkit_1442.mp4", 1.6, cx=0.62)
    P.illustration(c, A.t("et vous passez"), A.t("Puis"), "mixkit_4533.mp4", 2.0)          # les comptes à la calculatrice
    # la moitié des devis ne signent jamais
    t_moi = A.t("moitié")
    R.points(c, A.t("Puis"), A.e("jamais") + .3, 10, [(A.t("Puis") + .05, 10, "Vos devis envoyés"), (t_moi, 5, "La moitié ne signent jamais")],
             cols=5, d=84, gap=30, tag="Vos devis")
    R.titre(c, A.t("et les mois"), A.e("même") + .1, "Les mois creux")
    R.titre(c, A.t("système"), A.e("derrière") + .2, "Il manque un système")
    # pas des prospects : un système (le tournant de la pub : la rythmique entre ici)
    t_nous = A.t("Nous ne vous envoyons"); T["drop"] = t_nous
    R.etats(c, t_nous, A.e("réel") + .25, [
        (t_nous, '<div style="position:absolute;left:0;right:0;top:50px;display:flex;justify-content:center">' + R.ic("liste", 80, "rgba(255,255,255,.75)", 1.6) + '</div>'
                 f'<div class="gt bl" style="top:170px;width:920px;font-size:96px">{R.barre("Des prospects")}</div>'),
        (A.t("On met en place"), '<div class="sb" style="top:52px;width:920px;font-size:44px;font-weight:600">La demande locale</div>'
                 '<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center">' + R.ic("fleche", 70, R.OR, 1.8) + '</div>'
                 '<div class="gt or" style="top:205px;width:920px;font-size:70px;white-space:nowrap">Chiffre d\'affaires</div>'
                 '<div class="sb" style="top:300px;width:920px;font-size:42px;font-weight:600">réel</div>')],
        tag="Un système")
    # « Publicité, appel, relance, organisation » : il regarde la caméra 1 -> son visage, mots en couleur dans les sous-titres
    R.points(c, A.t("On gère"), A.e("qualifiées") + .25, 21, [(A.t("On gère") + .05, 21, "Votre calendrier"),
             (A.t("remplisse"), 21, "se remplit de visites qualifiées", True)], cols=7, d=64, gap=24, tag="Visites qualifiées")
    R.titre(c, A.t("voici"), A.e("rapporte") + .15, "Ce que ça rapporte")
    fin_m = preuve(c, A, P, T)
    R.titre(c, A.t("démarrent"), A.e("zéro") + .2, "Pas de débutants")
    R.liste(c, A.t("Je cherche"), A.e("commerciale") + .3, "Profil recherché", [
        (A.t("belles entreprises"), "Entreprise de toiture", "oui"), (A.t("installées"), "Déjà bien installée", "oui"),
        (A.t("service"), "Un bon service", "oui"), (A.t("expertise"), "Expertise commerciale", "oui")], icone="toit")
    # appel : il regarde la caméra 1 — bouton sous les sous-titres, son visage reste ; puis l'écran de fin
    t_3 = A.t("Trois places|3 places")
    P.bouton_bas(c, A.t("remplissez"), t_3)
    P.fin_mathis(c, t_3, T["fin"], t_places=t_3 + .05, gros="3", texte="places seulement", sous="Audit gratuit")


monter2(__file__, hl=HL + ["[tempêtes]", "[devis]", "[cash]", "[grêle]", "[téléphone]", "[chiffrer]", "[moitié]", "mois [creux]", "[système]",
                           "[Publicité]", "[appel]", "[relance]", "[organisation]", "[qualifiées]", "[rapporte]", "[zéro]", "[rêve]"],
        corrections=CORRECTIONS, scenes=scenes, versions=("A_Rico", "B_SoftGlare", "C_Pandemonium", "D_Milestones"))
