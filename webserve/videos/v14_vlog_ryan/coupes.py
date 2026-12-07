"""Vidéo 14 — vlog avec Ryan au Nobu (Fairmont, Monaco), rush 0014 (paysage 4K, nuit, 7 min 53) monté en reel « proof » de ~2 min.
   Demande (2026-10-19) : la preuve — Ryan, ses résultats, ses dashboards ; retirer tout ce qui est inutile ; au début un APERÇU
   du moment des dashboards puis coupure et début de la vidéo (accroche « reste jusqu'au bout »).
   Bornes au mot près (transcription large-v3 : travail/tr_large/0014.json ; mots_prise.py ; passages douteux transcrits seuls :
   travail/derush/douteux_v14.py). Bornes données TELLES QUELLES (lead = tail = 0 : marges choisies à la main, l'ambiance du
   restaurant empêche la détection des silences ; pas de tighten).
   Retiré : réglages de la caméra (58-80 s), prises ratées de la présentation (86-99 s), « c'est pas ce qu'on a espéré », le compte
   Instagram de l'agence (marque webserve), la lecture des messages, « ah non c'est spend pardon », « très grand dépensier », les
   projets de vlogs (423-458 s), l'équipe au Nobu (son brouillé, hors sujet Ryan), un inconnu à l'image (4:06-4:10).
   Lancer depuis la racine : KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v14_vlog_ryan/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades

R = "0014"
TAKES = [
    # ---- ACCROCHE (v2, retour du 2026-10-19 : « trop enchaîné, pas fluide ; laisse finir la phrase où on voit le dashboard, et hop ça
    # s'arrête, comme dans les vidéos YouTube, puis l'intro ») : UNE phrase entière, d'un seul tenant, sur l'écran Société Générale ;
    # puis noir et silence (~0,45 s), puis l'intro. (v1 : deux bouts enchaînés « total… 13 000 » / « en collecté », fermeture de 0,18 s)
    (R, 239.20, 244.20, "Du coup, 7\u00a0882 euros, du coup c'est sur Société Générale."),
    # v3 (2026-10-19) : « monte aussi le moment où il montre l'autre compte et fait l'addition des deux, 13 000 » -> 3 phrases entières
    (R, 250.98, 255.76, "Donc la Revolut, 6\u00a0039 euros income."),
    (R, 270.05, 272.88, "Du coup, ce qui nous fait un total de… 13\u00a0000."),
    # ---- intro (départ à 0,00 : les 0,45 premières secondes sont muettes = la pause au noir après l'accroche ; « Les » à ~0,65 s)
    (R, 0.00, 5.00, "Les gars, je suis avec Ryan, encore une fois, encore et toujours. Après Marbella, Monaco."),
    (R, 13.95, 18.92, "On est où Ryan ? Au Nobu, c'est au Fairmont. Au Fairmont à Monaco, pour ceux qui connaissent."),
    (R, 54.74, 56.82, "On va voir un peu les résultats de Ryan."),
    # ---- Ryan se présente (4e prise, la seule complète)
    (R, 100.50, 104.98, "Donc les gars, moi c'est Ryan, c'est maintenant, après 8 mois, on va dire, que je fais du SMMA, etc."),
    (R, 106.24, 112.38, "Maintenant 4-5 mois que justement je travaille avec Reis, qui m'accompagne du coup sur la partie vraiment, on va dire, structuration, delivery, acquisition de mon agence."),
    # ---- avant
    (R, 124.24, 128.80, "Déjà, recontextualise : quand on s'est connu, comment t'étais, c'était quoi le contexte ?"),
    (R, 128.80, 135.52, "Alors je faisais 1000-2000 euros par mois à peu près avec mon agence, donc c'était pas fou, je closais à peine, voire pas du tout."),
    # ---- la preuve du temps : son premier message (30 mai) et la date du jour (13 octobre, écran verrouillé)
    (R, 161.12, 163.86, "Ça, c'est vraiment lui qui m'envoie un message le 30 mai : « Salut, tu vas bien ? »"),
    (R, 176.24, 181.21, "On est le 13 octobre maintenant, donc voilà, ça fait vraiment juste quelques mois qu'on travaille ensemble."),
    # ---- maintenant
    # (règle du 2026-10-19 : ne jamais couper une phrase — la fin « chiffre d'affaires mensuel », dite tout bas, est gardée)
    (R, 211.92, 217.10, "Donc là, je suis entre 10 et 20, chiffre d'affaires mensuel."),
    (R, 217.10, 218.74, "Entre 10\u00a0000 et 20\u00a0000 euros."),
    # ---- les dashboards
    (R, 223.27, 226.74, "Mais là, le mois de septembre, pour l'instant, si tu veux nous montrer tes résultats."),
    # la phrase de Ryan ENTIÈRE (v2 : son début était coupé et « clients » serré, retour du 2026-10-19 « à 1:02 tu as coupé la phrase
    # de Ryan ») puis, sans couture, « Alors… attends, du coup 7 882 euros… » (début à 234,86 : avant, « …général » de Reis s'entendait encore ; « alors… attends » garde sa pause)
    (R, 234.86, 238.76, "Les gars, j'suis pas rentier, donc quand vous voyez le logement, c'est des virements de clients. Alors,"),
    (R, 238.86, 244.20, "attends, du coup, 7\u00a0882 euros, du coup c'est sur Société Générale."),
    (R, 250.98, 255.76, "Donc la Revolut, 6\u00a0039 euros income."),
    (R, 270.05, 272.88, "Du coup, ce qui nous fait un total de… 13\u00a0000."),
    (R, 274.26, 275.80, "En collecté, pas contracté."),
    # ---- ce qu'il en pense (aparté « comme j'en ai parlé avec … il y a pas longtemps » gardé : on ne coupe jamais une phrase ;
    #      prénom entendu « Réci » / « Chris » -> Reis, à confirmer par l'utilisateur)
    (R, 281.46, 283.80, "Comment tu situes ça par rapport à là où tu veux aller ?"),
    (R, 285.82, 290.20, "En fait, je ne suis pas fier, comme j'en ai parlé avec Reis il\u00a0y\u00a0a pas longtemps, parce que moi j'ai un gros problème, c'est que je ne bosse pas beaucoup."),
    (R, 290.60, 298.72, "Et je sais que si je mettais vraiment les actions en place, je ferais plus. C'est que là, je bénéficie juste d'un momentum que j'ai accumulé avec les mois dans le business et les bonnes informations."),
    (R, 299.22, 304.44, "Et ne prenez pas ça en compte, ne croyez pas qu'en ne bossant pas vous aurez des résultats, c'est faux."),
    (R, 304.44, 305.66, "En fait tu bosses, attention !"),
    (R, 306.10, 310.10, "C'est par rapport à tes ambitions, les chiffres que tu veux faire, tu bosses pas. C'est ça."),
    (R, 319.38, 320.40, "Je suis à Monaco,"),
    (R, 320.82, 329.66, "on voyage toujours ensemble, là on va encore voyager. Donc c'est une dinguerie, mais loin de là où je veux être."),
    # (« on rigole entre nous… plus il a d'argent, moins il travaille » : en entier il fait 10 s -> retiré en bloc plutôt que coupé)
    # ---- l'objectif
    (R, 401.50, 404.72, "Et du coup, qu'est-ce que ça peut être ton objectif pour la fin d'année ?"),
    (R, 405.60, 407.60, "Comme j'ai dit dans le vlog Marbella, c'est 50."),
    (R, 408.30, 411.46, "50 ! Là, faut vraiment que tu bosses beaucoup plus."),
    (R, 416.00, 417.56, "On se branche fin d'année."),
    (R, 418.00, 420.36, "Ok, de toute façon, on va montrer fin d'année que tu les as faits ou pas ?"),
    (R, 421.32, 422.24, "Obligatoire."),
]
e = mkedl(VID, TAKES, lead=0.0, tail=0.0)
# Ryan est plus loin du micro que Reis (~10 dB plus bas) : gain par morceau pour ramener sa voix au niveau de celle de Reis
# (90e centile du niveau du rush sur le morceau ; +0 à +7 dB, rampes de 30 ms dans bake_voice)
import wave, numpy as np
w = wave.open(f"{ROOT}/webserve/travail/audio/{R}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
env = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same")[::320]) + 1e-9)    # 20 ms
lvl = [float(np.percentile(env[int(a * 50):int(b * 50)], 90)) for _, a, b, _ in TAKES]
ref = max(lvl); e["gains"] = []; f = 0
for (n, a, b, t), l, s_ in zip(TAKES, lvl, e["segments"]):
    g = round(min(max(ref - 3 - l, 0), 7), 1)
    if g >= 1: e["gains"].append([round(f / 30 + 0.03, 3), round((f + s_["frames"]) / 30 - 0.03, 3), g])
    f += s_["frames"]
# gains locaux en temps du RUSH (appliqués à chaque morceau qui contient la plage) : « 13 000 » dit tout bas par Ryan
LOCAL = [(272.08, 272.86, 5.0)]
f = 0
for s_ in e["segments"]:
    a, b = s_["in"], s_["in"] + s_["frames"] / 30
    for r0, r1, g in LOCAL:
        if r0 < b and r1 > a: e["gains"].append([round(f / 30 + max(r0, a) - a, 3), round(f / 30 + min(r1, b) - a, 3), g])
    f += s_["frames"]
PAUSE = 0.45                                   # noir + silence entre l'accroche et l'intro (lu aussi par plan.py)
t1 = sum(s_["frames"] for s_ in e["segments"][:3]) / 30          # fin de l'accroche (3 phrases)
e["gains"].append([round(t1 + 0.03, 3), round(t1 + PAUSE, 3), -80.0])   # (les gains s'enchaînent : le gain du morceau reste en place)
e["pause"] = [round(t1, 3), round(t1 + PAUSE, 3)]
print("gains (s du montage, dB) :", e["gains"])
e["grade"] = G_NUIT
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
