"""Vidéo 15 — script 15 (copie du reel de Sui, traduit ; tournage du 02/11) : « Je m'appelle Reis, j'ai 21 ans… je fais une semaine de travail en une journée…
   commente PRODUCTIVITÉ ». Rush 0022 (paysage 4K, appartement de nuit, debout dans le salon, plan large ; sur « je ne suis pas plus
   discipliné que toi » il s'approche de l'objectif : effet voulu). Dérush bout par bout : travail/derush/bouts_0022.txt (seuil -34).
   Prises gardées : la DERNIÈRE complète de chaque phrase. Retiré : « Je m'appelle Reis… » ×10 (gardée : 84,3 s, la dernière, la plus
   stable à l'image) ; « Tout le monde… » ×8 ; « Je ne suis pas plus discipliné… » ×6 ; « La seule différence, c'est que j'ai trouvé
   un… » ; « Je fais une (seule) semaine… » ×6 ; « Toute la configuration de mon Google… » ×2 ; « Et le système complet que j'utilise
   pour… » ; « Je vais… » ×2 ; « Alors c'est parti… » ×6.
   Reprises CACHÉES (Whisper les fusionnait, mots « étirés » ; trouvées en écoute isolée le 04/11) : « Dans les prochaines minutes, je
   vais… / Dans les prochaines minutes, je vais tout te donner » (gardé à partir de 285,16) ; « Je vais littéralement t'emmener de ma
   so… / Je vais littéralement t'emmener de ma semaine… » (gardé à partir de 351,40).
   Écarts : « …pour en faire plus en travaillant » (sans « moins », écoute isolée) ; il dit « mon protocole de deep work » (Whisper du rush entier écrivait « 10 points ») ; « commente PRODUCTIVITÉ » = mot-clé.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v15_productivite_semaine/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0022", 84.20, 93.70, "Je m'appelle Reis, j'ai 21 ans, je dirige une boîte de publicité qui fait plus d'un million d'euros par an, tout en étant étudiant en 4e année d'études de médecine à plein temps à la fac, le tout en même temps."),
    ("0022", 139.87, 146.28, "Tout le monde me demande comment je gère tout ça, et la plupart des gens imaginent que la réponse, c'est la discipline. Mais je suis là pour te dire que non."),
    ("0022", 179.05, 182.60, "Je ne suis pas plus discipliné que toi et je ne suis pas plus intelligent que toi non plus."),
    ("0022", 195.91, 201.05, "La seule différence, c'est que j'ai trouvé le système qui sort le maximum de résultats pour le minimum d'efforts."),
    ("0022", 250.42, 257.05, "Je fais une semaine de travail entière en une seule journée, et une fois que tu auras compris ça, tu comprendras que tu t'y prends mal depuis le début."),
    ("0022", 285.16, 287.65, "Dans les prochaines minutes, je vais tout te donner."),
    ("0022", 317.92, 321.55, "Toute la configuration de mon Google Agenda, mon protocole de deep work,"),
    ("0022", 329.82, 333.28, "le système complet que j'utilise pour en faire plus en travaillant."),
    ("0022", 351.40, 354.85, "Je vais littéralement t'emmener de ma semaine la plus faible à celle qui a tout changé."),
    ("0022", 379.47, 384.40, "Alors c'est parti, commente productivité pour que je t'envoie toute la vidéo détaillée en message privé."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0022": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
