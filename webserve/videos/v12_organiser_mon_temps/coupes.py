"""Vidéo 12 — script 12 : « J'ai développé un business à 3500 euros par jour… en me levant à midi… la manière ultime d'organiser mon
   temps » puis la méthode dessinée sur la tablette (frise de la journée : 4 h de tâches importantes, 2 h 30 de missions, blocs de 1 h 30).
   FORMAT TABLETTE : rush 0018 (paysage 4K, appartement de nuit, assis, iPad hors champ) + ScreenRecording 22-13-14 (Miro, muet),
   calage L = 239,3 s vérifié (travail/sync/calage.json). Dérush bout par bout : travail/derush/bouts_0018.txt (seuil -31,5).
   Retiré (05/11, écoutes isolées en 2 fenêtres) : « Je n'avais pas avancé… », « Mais j'avais toujours l'impression… trop », « et donc… »,
   « Ensuite, tu vas réunir à ce moment-là dans… » (redits collés que Whisper fusionnait). Retiré : accroche ×7 (gardée : la dernière, complète, 72,4) ; « Je suis parti de zéro… » (redit) ; « Et en partant de zéro… je vais te
   LE donner » (1re prise ; gardée la 2e) ; « …j'ai senti… » (1re prise) ; « Puis en faisant… » ×3 ; « Je l'ai… / Je lève » ; « Les
   amis… » ; « Jusqu'à aujourd'hui, on va retrouver la méthode ultime… je vais te la présenter de suite » ×2 (RETIRÉE EN ENTIER : elle
   redit « jusqu'à aujourd'hui » collé à la fin de la phrase d'avant, aucun vrai silence pour couper avant « on ») ; 60 s de réflexion
   en silence ; « Donc tu prends toutes les tâches… » ×4 ; « Et tu réfléchis… » ×4 ; « Donc… » ; « Parce que, tout simplement, tu vas
   mettre le temps » (redit) ; « Ensuite, » (redit) ; « Au moins, c'est fait pour la journée et tu n'as plus besoin d'y retourner »
   (RETIRÉE EN ENTIER : « Quand » collé à « retourner », -25 dB au mieux) ; « Quand tu reviens… » ×2 ; « Ok ? » final ; « Si à ce
   moment-là… » ×2.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v12_organiser_mon_temps/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (appartement en LED chaudes, comme 0019 / 0020)

e = mkedl(VID, [
    ("0018", 72.40, 80.60, "J'ai développé un business à plus de 3500 euros par jour en étant dans les études les plus prestigieuses et redoutables qui existent, la médecine. En me levant à midi tous les jours."),
    ("0018", 96.35, 101.30, "Et en partant de zéro pour en arriver là, j'ai découvert la manière ultime d'organiser mon temps, je vais te la donner dans cette vidéo."),
    ("0018", 113.25, 117.00, "Et t'inquiète pas, moi aussi, jusqu'à mes 18 ans, j'ai eu la sensation de voir mes journées passer."),
    ("0018", 126.73, 129.40, "Puis en faisant le bilan, je me rendais compte que mon temps s'était évaporé."),
    ("0018", 136.44, 138.90, "Je n'avais pas avancé d'un millimètre."),   # 1re prise « Je n'avais pas avancé… » (135,1) retirée : écoute isolée en 2 fenêtres (05/11)
    ("0018", 143.53, 148.86, "Pourtant j'avais tout essayé, deep work, douche froide, sport, bonne hygiène de vie, bon sommeil, tout ce que tu veux."),
    ("0018", 160.22, 163.68, "J'avais toujours l'impression que mes journées étaient trop courtes pour que je puisse réellement avancer."),   # « Mais j'avais toujours l'impression… trop » (redit) et « et donc… » (redit au morceau suivant) retirés (05/11)
    ("0018", 166.95, 175.45, "Et donc j'ai commencé à aller chercher la manière dont travaillaient les plus grands de ce monde. J'ai lu énormément de livres, j'ai regardé énormément de vidéos, j'ai essayé énormément de choses jusqu'à aujourd'hui."),
    ("0018", 254.80, 259.25, "Donc tu prends toutes les tâches que tu aimerais faire dans les 7 jours à venir, dans la semaine qui arrive."),
    ("0018", 276.20, 282.55, "Et tu réfléchis à quelles tâches parmi toutes ces tâches sont les plus importantes. Et comment est-ce que tu pourrais les faire le plus rapidement possible ?"),
    ("0018", 287.03, 290.25, "Ta journée commence ici et finit ici. Ok ?"),
    ("0018", 290.62, 301.52, "Donc, dans les 4 premières heures de ta journée, je veux que tu fasses les tâches les plus importantes."),
    ("0018", 305.43, 309.52, "Et tu les fais le plus vite possible. Mais c'est surtout important que tu te donnes cette deadline de 4 heures."),
    ("0018", 312.29, 316.00, "Tout simplement parce que le temps que tu mets à faire une tâche, c'est le temps que tu te donnes pour la faire."),
    ("0018", 316.06, 325.38, "Donc je veux que tu listes ces tâches précisément. Et que tu les fasses rentrer absolument dans ces 4 heures. Si t'as pas terminé au bout de 4 heures, tu passes à autre chose, ok ? Tu ne restes pas sur ces tâches, tu reprendras le lendemain. Ça, c'est extrêmement important."),
    ("0018", 332.10, 346.38, "Ensuite, tu vas réunir à ce moment-là dans ta journée tout ce qui est annexe. Aller au sport, manger, faire des courses. Les petites missions, si tu dois aller à la pharmacie, etc. Tu vas tout faire tenir dans les 2h30 qui suivent."),   # 1re prise « Ensuite, tu vas réunir à ce moment-là dans… » (330,3) retirée : redite collée (05/11)
    ("0018", 360.40, 363.45, "Quand tu reviens au travail, tu vas faire des blocs de 1h30, ok ?"),
    ("0018", 363.82, 370.66, "Donc 1h30, avec 15 minutes de pause entre chaque bloc."),
    ("0018", 371.08, 373.46, "Et tu fais ça jusqu'à ne plus pouvoir."),
    ("0018", 373.47, 389.00, "Le soir, tu te recales une heure où tu viens faire toutes tes missions. Comme je t'ai dit, tu vas manger, si tu dois aller récupérer quelqu'un, appeler quelqu'un, quoi que ce soit, tu le fais à ce moment-là, pendant une heure. Et ensuite, tu dors derrière."),
    ("0018", 389.76, 398.43, "Et donc le plus important, c'est que tu aies juste tes 4 heures de deep work au début de ta journée, et qu'ensuite tu aies tes blocs de 1h30 que tu répètes jusqu'à n'en plus pouvoir."),
    ("0018", 405.72, 409.20, "Si à ce moment-là tu n'arrives pas à produire ce que tu as envie de produire dans la journée, c'est que le problème est autre part."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0018": G_NUIT})
e["tablettes"] = {"0018": {"src": "webserve/rush/ScreenRecording_11-02-2026 22-13-14_1.mp4", "L": 239.3}}   # format tablette : calage vérifié (travail/sync/calage.json, 04/11)
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
