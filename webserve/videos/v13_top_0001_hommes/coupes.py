"""Vidéo 13 — script 13 : « Je fais partie du top 0,001 % des hommes… 3 choses que j'aurais aimé savoir… abonne-toi ».
   Rush 0019 (paysage 4K, appartement de nuit, t-shirt blanc, assis face caméra, tournage du 02/11). Une prise propre par phrase,
   quelques faux départs. Dérush bout par bout : travail/derush/bouts_0019.txt (seuil -34 : fond -56, voix -7).
   Retiré : « Je fais par terre / Je fais partie. » (5,3 et 6,8 s) ; « Et… / Et il y a trois. / Il y a trois. / Et ja… / Et il y a trois
   choses que… » ; « Si tu veux un jour défier les ép… » (58,4 s) ; « Ça… non » (63,3 s : le « non » de la 1re prise est gardé) ;
   « Si tu n'as pas pour ambition et que tu n'es pas… » ×2 ; « L'équilibre des… » ; « Numéro 2, l'é… » (101,9-102,9 s : reprise CACHÉE, Whisper fusionnait les deux départs ; trouvée en écoute isolée) ; « Numéro 3, ne laisse jamais un mois passer sans
   jamais… » ; « Le voyage… » ×2.
   Raccord « …du passé, etc. Non. | Ça, c'est la mentalité des faibles » : 1re prise jusqu'après « Non » (58,36 : vrai silence), 2e prise reprise dans
   le creux après son « non » (64,15, juste avant l'attaque de « Ça ») — pas de « non » doublé.
   Sous-titre : Whisper entend « mentalité des FEMMES » ; c'est « des FAIBLES » (vérifié le 03/11 : voyelle /ɛ/ F1 470 Hz / F2 1 800 Hz
   comme ses « é », pas /a/ F1 600 / F2 1 200-1 440 comme ses « la », « ça » ; explosion d'un « b ») -> word_fixes.json.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v13_top_0001_hommes/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (appartement éclairé en LED chaudes : ne pas réchauffer plus)

e = mkedl(VID, [
    ("0019", 8.10, 19.25, "Je fais partie du top 0,0001 % des hommes. Le rebeu que tu vois là, il a 21 ans. Il gagne plus de 100 000 euros par mois en étant dans les études les plus élitistes qui existent en ce monde, la médecine."),
    ("0019", 34.36, 39.78, "Et il y a trois choses que j'aurais aimé savoir il y a quatre ans qui m'auraient permis d'en arriver là encore plus vite et encore plus facilement."),
    ("0019", 50.57, 58.36, "Numéro 1, compare-toi. Il faut arrêter d'écouter tous ces clowns qui te disent qu'il faut uniquement que tu te compares à la version de toi-même d'hier, du passé, etc. Non."),
    ("0019", 64.15, 68.32, "Ça, c'est la mentalité des faibles qui n'arrivent pas à regarder les élites dans les yeux pour les défier."),
    ("0019", 82.31, 90.92, "Si tu n'as pas pour ambition et que tu n'es pas convaincu par le fait que tu peux bouffer ces élites-là, que tu peux les manger, ça ne se fera jamais par hasard. Tout commence dans la tête à ce niveau-là, ok ?"),
    ("0019", 103.07, 107.10, "Numéro 2, l'équilibre n'existe pas. Tant que tu ne dors pas, tu travailles."),
    ("0019", 111.53, 116.70, "Tu travailles, tu travailles, tu travailles et tu t'arrêtes pas tant que les gens ne te traitent pas de menteur quand ils apprennent ce que tu as accompli."),
    ("0019", 122.70, 124.68, "L'équilibre n'existe pas chez l'élite."),
    ("0019", 137.32, 140.63, "Numéro 3, ne laisse jamais un mois passer sans partir en voyage."),
    ("0019", 146.77, 150.84, "Le voyage te donnera accès à des niveaux de conscience qu'aucun livre et aucune vidéo ne pourra t'enseigner."),
    ("0019", 157.87, 162.45, "Et abonne-toi à mon compte, je partage tous les jours ce qui m'a permis d'en arriver là."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0019": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
