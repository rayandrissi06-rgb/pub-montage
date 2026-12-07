"""Pub 3 de Mathis : « Cette pub n'est pas pour les couvreurs qui débutent » (un seul passage au tournage, dernières bonnes prises).
   Il regarde la caméra 1 sur « Je ne vous enverrai pas une liste de prospects à trier » et sur l'appel final : caméra 1 là.
   Lancer depuis la racine : work/.venv/bin/python "Mathis lepoutre/kit_mathis/chaine.py" fabriquer p3_pas_pour_les_debutants"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_mathis")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from plan_pub import monter2
import preuve as P
import etalonnage as G
from mathis_corps import CORRECTIONS, HL, preuve


def scenes(c, A, R, T):
    R.pilule(c, 0.05, T["acc_fin"] - .05, "Couvreurs")
    R.liste(c, A.t("Si vous avez"), A.e("route") + .3, "Cette pub est pour vous si", [
        (A.t("équipes"), "Vous avez des équipes", "oui"), (A.t("savoir-faire"), "Un savoir-faire reconnu", "oui"),
        (A.t("un service"), "Un service qui tient la route", "oui")], icone="toit")
    R.liste(c, A.t("mais que"), A.e("chance") + .3, "Mais votre activité dépend", [
        (A.t("tempêtes"), "Des tempêtes", "non"), (A.t("bouche"), "Du bouche-à-oreille", "non"), (A.t("chance"), "De la chance", "non")],
        icone="nuage")
    # « Je ne vous enverrai pas une liste de prospects à trier » : il regarde la caméra 1 -> son visage, rien par-dessus
    t_inst = A.t("Je vous installe"); T["drop"] = t_inst
    R.etats(c, t_inst, A.t("publicité") - .02, [(t_inst,
            '<div class="sb" style="top:52px;width:920px;font-size:44px;font-weight:600">La demande locale</div>'
            '<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center">' + R.ic("fleche", 70, R.OR, 1.8) + '</div>'
            '<div class="gt or" style="top:205px;width:920px;font-size:70px;white-space:nowrap">Chiffre d\'affaires</div>'
            '<div class="sb" style="top:300px;width:920px;font-size:42px;font-weight:600">réel</div>')], tag="Un système complet")
    R.parcours(c, A.t("publicité"), A.e("organisation") + .3, "Un système complet", [
        (A.t("publicité"), "Publicité", "megaphone"), (A.t("relance"), "Relance", "relance"),
        (A.t("appel"), "Appel", "tel"), (A.t("organisation"), "Organisation", "liste")])
    P.illustration(c, A.t("On s'occupe"), A.t("Quand le système"), "pexels_2675565.mp4", 3.1, cx=0.12, grade=G.BROLL_PLAT)   # vrai couvreur au travail (Pexels 2675565)
    R.titre(c, A.t("voici"), A.e("rapporte") + .15, "Ce que ça rapporte")
    preuve(c, A, P, T)
    R.titre(c, A.t("une précision"), A.e("précision") + .2, "Une précision")
    R.liste(c, A.t("je cherche"), A.e("commerciale") + .3, "Profil recherché", [
        (A.t("belles entreprises"), "Entreprise de toiture", "oui"), (A.t("installées"), "Déjà bien installée", "oui"),
        (A.t("expertise"), "Expertise commerciale", "oui")], icone="toit")
    R.titre(c, A.t("promets"), A.t("Si vous êtes") + .1, "Pas de miracle")     # « miracle » écrasé par Whisper : 0,3 s sur le mot seul
    t_3 = A.t("3 places|Trois places")
    P.bouton_bas(c, A.t("remplissez"), t_3)
    P.fin_mathis(c, t_3, T["fin"], t_places=t_3 + .05, gros="3", texte="places par mois", sous="Audit gratuit")


monter2(__file__, hl=HL + ["[débutent]", "[équipes]", "[savoir-faire]", "[tempêtes]", "[chance]", "[prospects]", "[système]", "[complet]",
                           "[publicité]", "[relance]", "[appel]", "[organisation]", "[mieux]", "[rapporte]", "[miracle]"],
        corrections=CORRECTIONS, scenes=scenes)
