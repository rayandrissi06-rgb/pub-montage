"""Vidéo 10 — script 10 : « Ça va te détruire d'entendre ça… tu es plus que jamais un esclave… commente LIBERTÉ ».
   Rush 0050 (paysage 4K, hall de l'hôtel Fairmont à Monaco, fin de journée, lumière orangée, il tient le stylet de l'iPad sans
   écrire : pas d'enregistrement d'écran pour ce script). Très nombreuses reprises : on garde à chaque phrase le dernier départ complet.
   Dérush bout par bout : travail/derush/bouts_0050.txt ; écoutes isolées : travail/derush/ecoutes_v09_v10.txt.
   Points de coupe = instants RÉELS dans un vrai silence (mkedl lead=0, tail=0), vérifiés au profil (kit_ws/profil_coupe.py).
   Retiré (faux départs et reprises) : « Ça va te… » ×15 ; « parfois même pas beaucoup de sous » et « Parfois… » ×4 (il redit la fin
   jusqu'à « parfois même pas tant que ça ») ; « Tu voulais cette liberté… » ×2 ; « Mais aujourd'hui… » ×9 ; « Tu travailles… » ×7 ;
   « Que dirait- » ; « c'est normal, pa… » (redit : on garde « Et tu penses que c'est normal, » + « parce qu'après tout… ») ; « Les… » ;
   « Sans que rien ne… » ; « Et quand j'ai compris ça… » ×5 ; « J'ai alors… » ×4 ; « Et on… / Et aujourd'hui, on agence… » ;
   « Mais… » ; « Et tout / Et tous ces process… / Tous ces processus, je les… » ; le 2e « en message privé ».
   Écarts au script : « liberté » (le script dit « libre ») ; « même si tu fais 5000 euros par mois » ajouté ; « en message privé »
   dit à part, 8 s après (raccordé).
   APRÈS le resserrage (seuil -15) : bords des morceaux remis aux coupes vérifiées (webserve/kit_ws/restaurer_bords.py : le resserrage
   rognait « quotidien », « trompes », « mer », « demi-heure »…), « parce qu'après tout » démarré à 311,05 (raccord testé), souffle isolé
   457,92-458,32 retiré (kit_ws/retoucher.py). Ne pas relancer coupes.py sans refaire ces retouches.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v10_esclave_liberte/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, grades     # étalonnage retenu « entre standard et naturel » (la lumière orangée est celle du lieu)

e = mkedl(VID, [
    ("0050", 82.00, 94.85, "Ça va te détruire d'entendre ça, mais rappelle-toi, tu as commencé à entreprendre car tu voulais être libre. Et voilà que quelques années plus tard, tu es plus que jamais un esclave. Un esclave avec un peu de sous,"),
    ("0050", 107.55, 109.30, "parfois même pas tant que ça."),
    ("0050", 125.32, 132.10, "Tu voulais cette liberté financière et géographique, aucun patron pour te donner des ordres, faire ce que tu veux, quand tu veux, où tu veux, comme tu veux."),
    ("0050", 183.80, 187.85, "Mais aujourd'hui, tu te rends compte que ton rêve n'était qu'une illusion."),
    ("0050", 274.25, 282.00, "Tu travailles 13 heures par jour, tu peux même pas prendre de vacances, tes clients sont devenus tes patrons, et le pire, c'est que si tu délaisses ton business pendant une semaine, il se casse la gueule."),
    ("0050", 292.40, 300.10, "Que dirait la version de toi il y a quelques années en arrière ? Est-ce qu'elle serait fière de qui tu es devenu et de la situation dans laquelle tu es aujourd'hui ?"),
    ("0050", 307.35, 309.32, "Et tu penses que c'est normal,"),
    ("0050", 311.05, 315.00, "parce qu'après tout, c'est la vie d'un entrepreneur. Mais la bonne nouvelle, c'est que tu te trompes."),
    ("0050", 329.95, 337.80, "Les entrepreneurs éduqués et structurés ont vraiment le temps libre qu'ils veulent. Ils peuvent vraiment aller se balader un mardi après-midi, 4 heures, au bord de mer,"),
    ("0050", 346.20, 348.20, "sans que rien ne casse dans leur business."),
    ("0050", 383.95, 392.90, "Et quand j'ai compris ça, j'étais à 40 000 euros par mois. J'étais un esclave à 40 000 euros par mois. Mais à quoi bon gagner autant d'argent si c'est pour être esclave de son quotidien ?"),
    ("0050", 413.97, 417.75, "J'ai alors passé des mois à tester tous les meilleurs process de recrutement et de délégation."),
    ("0050", 429.10, 440.30, "Aujourd'hui, mon agence de service fait entre 90 et 120 000 euros par mois de manière stable. Et au-delà de 3 heures par jour, je bosse juste pour le fun, d'aller chercher plus loin et d'aller chercher d'autres objectifs."),
    ("0050", 448.99, 467.85, "Mais ces process-là, ils ne sont pas réservés à l'élite des agences, même à ton niveau, même si tu fais 5000 euros par mois, ils te soulageraient énormément et te libéreraient de l'espace mental pour te concentrer sur les tâches à haut levier ou tout simplement avoir la liberté de kiffer ta vie."),
    ("0050", 483.90, 495.10, "Et tous ces process, je les ai réunis dans un seul document ultra complet que je ne devrais pas partager, mais je vais te le donner aujourd'hui en exclusivité. Tu as juste à commenter le mot liberté et je te l'envoie dans la demi-heure"),
    ("0050", 503.20, 504.70, "en message privé."),
], lead=0.0, tail=0.0)
e["grade"] = G_JOUR
e["grades"] = grades({"0050": G_JOUR})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
# 2026-10-21 : 413.15 -> 413.97 et 448.30 -> 448.99 : chaque prise commençait par un faux départ (« J'ai alors… », « Mais… ») que
#   Whisper avait fusionné avec la vraie phrase (trouvés par reprises.py). Dans l'edl : retoucher.py --retirer 62.13 62.73 --retirer 75.87 76.37.
#   Et --avancer 81.20 0.15 : le resserrage avait mangé le « f » de « même si tu fais » (453,88 s).
