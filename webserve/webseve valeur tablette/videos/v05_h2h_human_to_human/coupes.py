"""Vidéo 05 — il n'y a pas de B2B ni de B2C, il n'y a que du H2H (human to human) : les enjeux du dirigeant, pas de l'entreprise
   (rush caméra 0009 + tablette ScreenRecording 20-51-01, L ≈ 4,4 s, à affiner).
   Dérush bloc par bloc : travail/derush/blocs_0009.txt ; coupes au creux du son (kit_tab/creux.py), vérifiées à l'écoute isolée
   (travail/derush/ecoute_lot4_resultats.txt). Points de coupe = instants RÉELS. 5e valeur = gain (dB) : il parle bas en écrivant.
   Intro : 4e prise (« C'est tous des menteurs… ») — les trois premières sont abandonnées par Reis lui-même (« je vais refaire »,
   « je vais recommencer comme je faisais »).
   Retiré : la phrase entière « Donc, de l'entreprise avec qui vous travaillez, de l'entreprise avec qui vous aimez, pardon, vous
   aimeriez travailler » (corrigée en cours de route ; règle : pas de morceau de phrase) ; la reprise « Vous parlez vos… Vous parlez
   de vos solutions, » (déjà dit juste avant) ; « Qu'est-ce que ça… » + 10 s ; « un million de… » ; « Tout » ; « Moi je vais lui dire…
   Il va me dire… Et va me… » ; « et à lui de m'en… » ; « OK ? » ; « Et si jamais vous êtes bloqué » (repris) ; « et je vais
   t'envoyer la vidéo qui correspond » (redit).
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v05_h2h_human_to_human/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0009", 59.94, 91.28, "C'est tous des menteurs. Je vois plein de gens qui forment les gens en soi-disant SMMA et tout, je ne sais pas quoi. Je suis le seul qui montre en direct que je close des deals à 5000 euros, 6000, 7000, 12 000 euros. Tout est visible sur mon profil, je montre tout de manière transparente. Et il y a une raison qui fait que je suis le seul à aussi bien réussir mes deals en B2B et aller chercher du très bon chiffre d'affaires. Mon agence collecte six chiffres par mois, encore une fois je montre toutes les preuves sur mon Instagram, vous pouvez aller voir. Et cette chose, qu'est-ce que c'est ? C'est que j'ai compris qu'il n'y a pas"),
    ("0009", 91.42, 92.83, "de B2B,", 6),
    ("0009", 92.99, 94.24, "ça n'existe pas.", 5),
    ("0009", 94.36, 95.69, "Il n'y a pas de B2C,"),
    ("0009", 95.81, 96.96, "ça n'existe pas", 3),
    ("0009", 97.35, 99.79, "non plus. Il n'y a que du H2", 2),
    ("0009", 100.02, 100.61, "H.", 6),
    ("0009", 100.84, 101.94, "Human to human."),
    ("0009", 102.14, 117.80, "Et ça, qu'est-ce que ça change concrètement dans ma pratique, dans mon business, et qui fait que je collecte autant d'argent en B2B ? Eh bien tout simplement, c'est que la plupart d'entre vous, quand vous allez faire vos appels de vente, vous allez vous porter sur la problématique en surface,"),
    ("0009", 129.77, 132.31, "Vous parlez du contexte"),
    ("0009", 139.63, 143.50, "de l'entreprise, encore une fois, et vous parlez de vos solutions."),
    ("0009", 148.50, 171.48, "Vous parlez, vous parlez, vous expliquez à quel point vos solutions sont les meilleures, pourquoi, vous expliquez la logique derrière vos solutions : on s'en fiche. Les meilleurs en B2B — et c'est ce qui me permet, c'est ce qui a permis à tous mes élèves justement, dont on voit les témoignages sur mon Instagram, de développer des très gros chiffres d'affaires en agence B2B — c'est d'aller chercher les enjeux et les problématiques de la personne, du dirigeant, pas de l'entreprise."),
    ("0009", 171.59, 178.98, "Donc moi, par exemple, quand une entreprise va me dire que sa problématique, c'est qu'ils sont passés de 800 000 euros de chiffre d'affaires par an à", 1),
    ("0009", 179.82, 181.14, "600 000 euros,", 3),
    ("0009", 182.13, 184.95, "moi je vais demander au dirigeant directement, là où personne n'ose le faire.", 3),
    ("0009", 185.05, 187.76, "Je lui dis : OK, mais Gérard, moi je me pose une question :", 9),   # « Qu'est-ce que ça… » + 10 s retirés
    ("0009", 198.48, 206.12, "qu'est-ce que ça vous fait à vous, personnellement, de perdre 200 000 euros par an et laisser sur la table depuis cinq ans,", 5),
    ("0009", 212.79, 213.80, "ce qui représente", 5),
    ("0009", 218.79, 219.77, "un million d'euros ?", 4),                   # « un million de… » (214) retiré
    ("0009", 232.20, 233.93, "Il va me dire ce que ça lui fait.", 2),
    ("0009", 237.84, 249.67, "Il va me dire ce qu'il ressent, à quel point ça lui fait mal, pourquoi. C'est moi qui vais chercher à comprendre pourquoi : je veux qu'il me donne absolument tous les éléments, et les ressortir en fin d'appel pour qu'il ne puisse pas ne pas travailler avec moi. Et quand", 3),   # « Moi je vais lui dire… Il va me dire… Et va me… » retiré
    ("0009", 249.75, 266.84, "il m'aura donné tous ces éléments, je vais lui demander au contraire — on va aller chercher la situation rêvée — je vais lui demander qu'est-ce qui aurait changé pour lui aujourd'hui s'il avait ce million d'euros là, le chiffre d'affaires qu'il aurait fait en plus sur cinq ans s'il n'avait pas laissé autant d'argent sur la table parce qu'il ne met pas en place le genre de solution qu'on propose.", 5),
    ("0009", 267.45, 273.52, "Et là, il va commencer à me lister, à me lister, à me lister des choses qui seraient bonnes pour lui et pour sa famille.", 10),
    ("0009", 273.72, 288.22, "On sort du cadre de l'entreprise, et ça, c'est extrêmement important. En fin de call, j'ai juste à remballer tout ce qu'il m'a donné comme éléments à ce stade de la peine, donc pendant la découverte, à lui donner point par point", 3),
    ("0009", 292.69, 299.57, "et à lui faire le pitch de mon offre, sans rentrer dans les détails techniques — il faut arrêter, les gars, de déballer votre pitch pendant 150 ans —", 3),   # « et à lui de m'en… » retiré
    ("0009", 299.70, 308.30, "en lui disant que c'est exactement ce genre de solution qui apporte la solution à tous les problèmes dont il m'a parlé juste avant, en lui expliquant pourquoi et en lui montrant des preuves", 4),
    ("0009", 308.38, 309.50, "sur d'autres clients.", 13),
    ("0009", 309.85, 319.90, "À la fin, c'est impossible qu'il me dise non s'il a les moyens de me payer et si logistiquement, il n'a pas de grosses raisons de ne pas me payer.", 7),
    ("0009", 320.79, 324.85, "Donc passez à l'humain, au-delà du dirigeant qui est en face de vous.", 1),   # « OK ? » retiré
    ("0009", 327.08, 340.30, "Et si jamais vous vendez un service et que vous êtes bloqué à moins de 50 000 euros par mois et que vous voulez débloquer ce palier, n'hésitez surtout pas à commenter FAST sous cette vidéo, et je vais t'envoyer la vidéo qui correspond.", 3),   # fin au vrai silence ; la reformulation « et je vais t'envoyer la vidéo qui contient… » retirée
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
