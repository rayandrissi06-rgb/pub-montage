"""Vidéo 07 — script 7 : « Pendant 3 ans j'étais complètement perdu sur la manière dont je devais utiliser mon argent… » + le camembert
   sur la tablette (50 % marketing, 30 % équipes, 15 % lifestyle, 5 % imprévus, 0 % d'épargne sous 30 000 €/mois).
   FORMAT TABLETTE (comme « webseve valeur tablette ») : rush caméra 0046 (paysage 4K, hall de l'hôtel Fairmont à Monaco) + enregistrement
   d'écran de l'iPad (Miro, MUET) « ScreenRecording_10-19-2026 17-40-02_1.MP4 » ; temps caméra = temps tablette + L, L = -2,67 s
   (webserve/travail/sync/calage.json : calage par le mouvement de la main + contrôle visuel aux débuts d'écriture).
   Le rush 0045 est une 1re prise du même script SANS enregistrement d'écran : pas utilisé.
   Dérush bout par bout : travail/derush/bouts_0046.txt ; écoutes isolées : travail/derush/ecoutes_v07.txt.
   Points de coupe = instants RÉELS dans un vrai silence (mkedl lead=0, tail=0), vérifiés au profil (kit_ws/profil_coupe.py).
   Retiré (faux départs et reprises) : « Pendant trois ans… » ×5 ; « Puis un jour… » ×2 (on garde la 3e) ; « Ok ? » ; « D'accord ? » ;
   « 30 » ; « Je suis tous les jours dans des très gros… » ; « qui va te permettre d'incarner la personne… » (redit en entier) ;
   « Ok ? » ; « D'accord ? » ; « Avec un… » ; « Et donc… » ×2 ; « ton business va se f… » (redit : « ton business aura une croissance… »).
   APRÈS le resserrage (seuil -14,5 ; le mot « On » recalé sur la reprise de la parole, sinon tighten refusait) : bords remis aux
   coupes vérifiées (kit_ws/restaurer_bords.py), faux départ « Que ce soit dans ton… » (87,1-88,4) retiré et 2e départ démarré à 88,45
   (écoute : travail/derush, kit_tab/ecoute.py). Ne pas relancer coupes.py sans refaire ces retouches.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v07_camembert_argent/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_JOUR
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0046", 19.45, 25.35, "Pendant trois ans, j'étais complètement perdu sur la manière dont je devais utiliser mon argent pour métamorphoser mon business en un temps record."),
    ("0046", 41.40, 47.30, "Puis un jour, j'ai compris exactement comment l'utiliser, c'est ce qui m'a permis de scaler mon agence de service à plus de 100 000 euros par mois."),
    ("0046", 53.95, 58.00, "Je te préviens, tu vas être choqué de combien d'argent je mets de côté tous les mois."),
    ("0046", 64.85, 66.58, "On va faire un camembert."),
    ("0046", 67.05, 71.25, "50 % de ce que je gagne, je le mets dans mon marketing."),
    ("0046", 72.35, 83.60, "Que ce soit en ads, que ce soit sur mon contenu, donc quand je paye mes monteurs, quand je paye du matériel, comme cette caméra qui est là, la Osmo Pocket 4P qui est en train de me filmer avec le combo Creator et tout, je ne sais pas quoi, qui coûte 750 euros."),
    ("0046", 88.45, 104.95, "Que ce soit dans ton head of content, que ce soit dans ton media buyer, tout ce qui va te permettre d'avoir plus de clients, je veux que 50 % de ce que tu gagnes, ça parte là-dedans, c'est ce qui va te permettre d'avoir une croissance exponentielle. Et la plupart d'entre vous, vous pensez que c'est à peu près ce que vous êtes en train de faire, mais pas du tout. Si vous traquez vraiment, vous allez voir que vous dépensez à peu près 20 % de ce que vous gagnez en marketing. Donc, faites très attention à ça."),
    ("0046", 114.30, 135.10, "Ensuite, 30 % de ce que je gagne, c'est pour mes équipes. Si vraiment tu veux monter à des très gros niveaux de revenus en vente de services, tu dois avoir les meilleurs dans ton équipe, et les meilleurs, ils se payent très cher. Si tu veux qu'ils restent avec toi et qu'ils te performent sur le long terme, il n'y a pas de secret, tu dois avoir les meilleurs process de recrutement, de délégation, et tu dois avoir les meilleurs au sein de ton équipe. Ça, ça se paye."),
    ("0046", 139.60, 146.40, "Donc tu dois chouchouter ton équipe et mettre 30 % de ce que tu gagnes tous les mois dans ton équipe. Tu gagnes 100 000 euros, tu payes 30 000 euros tes équipes au minimum."),
    ("0046", 154.70, 162.88, "15 % de ce que je gagne, c'est pour mon lifestyle, d'accord ? Ça, c'est très important aussi d'avoir un lifestyle qui te correspond."),
    ("0046", 164.78, 167.50, "Je suis tous les jours dans des très beaux hôtels, là je suis au Fairmont à Monaco."),
    ("0046", 168.90, 178.20, "Je mange tous les jours au restaurant, à midi, le soir, je mange bien, je m'entoure bien, dans un bon environnement, c'est très important d'avoir un environnement inspirant"),
    ("0046", 182.60, 185.55, "qui va te permettre d'incarner le lifestyle que tu voudrais garder toute ta vie."),
    ("0046", 188.30, 192.10, "Et les 5 % restants, c'est pour les imprévus."),
    ("0046", 194.30, 211.10, "Par exemple, je me suis retrouvé il y a trois jours à payer 900 euros d'amende, et bien je l'ai payé grâce à ce budget-là. Tu vas me dire, oui, mais du coup, tu ne mets pas d'argent de côté. Alors, en réalité, aujourd'hui, je mets un peu d'argent de côté, mais tant que je gagnais moins de 30 000 euros par mois, c'est exactement cette répartition que j'ai suivie pour monter mon agence à plus de 6 chiffres par mois."),
    ("0046", 217.40, 223.50, "En fait, tant que ton agence est en dessous de 30 000 euros par mois, ton principal asset, ta principale ressource sur laquelle tu devrais investir, c'est ton business."),
    ("0046", 226.00, 233.70, "Et donc je veux que tu t'alignes à cette période de ta vie et que tu remettes tout dans ton business en suivant cette répartition."),
    ("0046", 239.70, 242.30, "Parce que si tu fais pas ça et que tu commences déjà à mettre de l'argent de côté,"),
    ("0046", 244.20, 252.80, "ton business aura une croissance qui va être très lente, très linéaire. Aujourd'hui, on n'a pas le temps, la concurrence est très rude, il y a des mecs qui sont très agressifs sur le marché, il faut que tu t'alignes avec ça."),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_JOUR
e["grades"] = {n: G_JOUR for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
