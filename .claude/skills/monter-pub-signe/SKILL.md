---
name: monter-pub-signe
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) de l'agence Signé (présentateur Rayan, clients BTP) à partir des rushes bruts, au niveau des monteurs pro du dossier « reference » — dérushage, coupes dans les silences, sous-titres mot à mot, motion design sur chaque phrase, bruitages, plusieurs musiques, contrôles, export. À utiliser dès que l'utilisateur dit « monte la pub N », « passe à la pub suivante », « fais la variante N », « refais le rendu », « change la musique de la pub N » ou demande une retouche sur une pub Signé.
---

# Monter une pub Signé

> **Rangement (2026-10-20, demande de l'utilisateur)** : tout ce qui est propre aux pubs Signé est dans **`pub Rayan/`** — `pub Rayan/ads/adNN/`, `pub Rayan/Rush/`, `pub Rayan/exports/`, `pub Rayan/musique/`, `pub Rayan/reference /` (+ SOP, Variante 1, supermonteur, texe1.md). Les chemins `ads/…`, `Rush/…`, `exports/…`, `musique/…`, `reference/…` de ce skill sont donc relatifs à `pub Rayan/` (ex. `python3 kit/bake_voice.py "pub Rayan/ads/ad09"`, guillemets : espace dans le nom). `kit/` et `work/` (moteur, Python, modèles, travail) restent à la racine : communs à tous les clients. `kit/paths.py` (rushes Signé par défaut), `kit/export.py` et `kit/fetch_music.py` pointent déjà vers `pub Rayan/`.

Tu montes une pub de 30 à 45 s, verticale 1080×1920, à partir des rushes de `Rush/`. L'utilisateur (Timéo) veut le niveau des
monteurs professionnels : un montage « propre mais sage » est refusé. Il ne relit pas le code, il regarde la vidéo et écoute.
Travaille en autonomie jusqu'aux fichiers exportés ; ne pose une question que si une décision lui appartient vraiment.

Tout se lance **depuis la racine du projet**. Python avec dépendances : `work/.venv/bin/python` (le `python3` système n'a ni numpy
ni Whisper). Trois fichiers accompagnent ce skill, lis-les quand tu en as besoin :

- [rushes.md](rushes.md) — inventaire des prises utilisables, rush par rush (à lire avant de dérusher) ;
- [api.md](api.md) — toutes les fonctions du kit pour écrire `plan.py` (sous-titres, cartes, animations, bruitages) ;
- [suivi.md](suivi.md) — où en sont les 10 pubs, ce qui a été validé (à mettre à jour à la fin de chaque pub).

## 1. Ce qui fait foi

1. **Les 5 vidéos de `reference /`** (R1 à R5) : c'est le résultat attendu. En cas de contradiction, elles gagnent.
2. **Les retours de l'utilisateur** (section 2 et mémoire du projet) : ils s'appliquent à toutes les pubs.
3. `texe1.md` et le PDF « SOP — Montage d'une ad vidéo Blueprint » : pour la **méthode** (coupes, sous-titres, sons), pas pour
   le look (le SOP décrit une autre charte).
4. Le PDF « Variante 1 (…).pdf » : les scripts des 10 pubs. **Pub NN = variante NN.** Rayan ne suit pas le script mot à mot et
   des prises servent à plusieurs variantes.

Le PDF se lit avec l'outil Read **sans** le paramètre `pages` (poppler n'est pas installé).

## 2. Les règles de l'utilisateur (non négociables)
**RÈGLE TOUS CLIENTS (2026-10-19) : ne jamais couper une phrase.** Un morceau gardé commence au début d'une phrase et finit à sa fin (regarder ce qui précède et ce qui suit dans le rush) : pas de début retiré, pas d'aparté retiré au milieu, pas de fin coupée, même dite tout bas. Une phrase trop longue ou inutile se retire EN ENTIER. À l'intérieur d'une phrase, on ne retire que les silences, les reprises / faux départs et les mots parasites. (Vidéo webserve 14 : « à 1:02 tu as coupé la phrase de Ryan… retiens ça dans les règles pour tout, de ne pas couper les phrases ».)


- **Dynamisme et motion design** : chaque phrase est illustrée (icône qui se dessine, compteur, logo, carte, schéma, plan large…).
  Vise un événement visuel toutes les 1 à 2 s, et un bruitage sur chaque événement. Pas seulement des sous-titres sur la face cam.
- **Varier d'une pub à l'autre** : ne pas resservir la même animation pour la même phrase (voir `suivi.md` pour ce qui a déjà servi).
- **Vraies musiques, plusieurs versions** : tu ne peux pas écouter, c'est l'utilisateur qui choisit à l'oreille. Livre 2 à 4 versions.
- **Style musical à partir de la pub 03** : chill mais pas forcément lent — piano (même rapide) ou cordes frottées / violon un peu
  rapides, style viral TikTok / Reels, et **pas trop prenant** (la musique accompagne). Plus de rock électro / sport.
  La pub 01 garde ses morceaux énergiques.
- **Bruitages** : nombreux, de qualité (Epidemic Sound), jamais au-dessus de la voix. Le son de l'argent = pièces Mixkit
  (rôle `money`, déjà réglé) ; seule la pub 01 garde le « ka-ching ».
- **Logos** : uniquement les vrais fichiers fournis (`kit/img/`). Jamais de capture d'écran, jamais de logo inventé. Pas de logo
  Infiniment Bleu (« on s'en fout ») : son nom en gros + pictogramme vague.
- **Jamais de voix de l'équipe** dans le montage (un « OK » s'est déjà glissé dans la pub 02, voir section 4).
- **Une phrase trop courte ou bancale, on l'enlève** plutôt que de la garder (« Même méthode » retiré de la pub 02).
- **Un texte doit avoir le temps d'être lu** (« le texte de c'est une méthode est un peu trop rapide », pub 03) : un message clé
  (titre de carte, chiffre, nom de client, mot barré) reste au moins une demi-seconde entièrement affiché.
- **Aucun élément parasite à l'écran** (des petits ronds sont restés sur le visage de Rayan dans les pubs 01 à 03 : « c'est un
  défaut, corrige-le sur toutes les pubs et ne refais pas l'erreur »). Un défaut trouvé dans une animation du kit se corrige
  dans le kit, puis **toutes** les pubs qui l'utilisent sont rendues à nouveau.
- **Rien ne passe trop vite** (« vérifie que les temps sont bons, qu'il n'y a pas de trucs montrés trop rapidement, d'animation
  moche ») : tout élément (icône, coche, pastille, logo, notification) reste **au moins 0,6 s** entièrement affiché, une page de
  sous-titres au moins 0,5 s ; `kit/audit.py` le mesure. Jamais une séquence d'environ une seconde où l'on entend à peine ce qui se
  dit (reproche fait à la pub 01).
- **Si tout n'a pas été tourné** : retrouver dans les rushes les accroches réellement dites au tournage (beaucoup ont changé par
  rapport au PDF) et monter chaque pub au plus près de la façon dont elle a été pensée au tournage ; le dire à la livraison.
- **Rayan regarde la caméra quand il parle** (règle de l'utilisateur, 2026-10-13) : une phrase dite en regardant ailleurs veut dire
  qu'il parle à l'équipe → on la retire (pub 07 : « Si vous aussi vous voulez des projets comme ça » enlevé). Un **regard furtif**
  (il se tourne une fraction de seconde pour montrer le chantier) est normal et se garde (« c'est bien un regard furtif »).
  Contrôle : `work/.venv/bin/python kit/gaze.py ads/adNN` (signale ≥ 1 s tête tournée) ; `kit/gaze.py --rush 0080 28.9 30.7`
  pour tester une prise avant de la choisir.
- **Pas de blanc en fin de phrase** (« des fois il y a un blanc à la fin des phrases, ça coupe le dynamisme ; fais un
  entre-deux ») : environ 0,2 s de souffle entre deux phrases, jamais plus de 0,3 s de silence. Après le montage :
  `work/.venv/bin/python kit/tighten.py ads/adNN` (une fois), qui recale tout seul les mots, les plans et les animations.
- **Le bouton final se fait face caméra**, comme dans les références, même si Rayan n'a pas la même tenue que dans le reste de
  la pub (les cartons de fin noirs en voix off ont été refusés : « j'aime pas du tout, il faut qu'on le voie »). Un flash marque
  le changement de décor.
- **Si Rayan (ou l'équipe) dit « non » après une prise, ou s'il la refait aussitôt, c'est qu'elle est ratée** : prendre la reprise
  qui suit. Ne jamais garder un « non » audible (pub 10 v2 : « …comme chantier. Non. » entendu à la fin ; Whisper l'avait
  transcrit et je l'avais caché des sous-titres au lieu de couper le son). Regarder ce qui suit chaque prise dans
  `work/derush/NNNN.txt`.
- **Exports rangés** dans `exports/adNN/` ; supprimer les versions refusées.

## 3. Vue d'ensemble de la chaîne

```
kit/derush.py NNNN       -> work/derush/NNNN.txt   toutes les phrases d'un rush, avec leur niveau (« équipe ? » = voix faible)
kit/mkedl.py             -> ads/adNN/edl.json      à partir d'une liste (rush, début, fin, texte, rallonge) ; marges et étalonnages posés
ads/adNN/edl.json        les coupes (prises, images à 30 i/s) + les plans (zooms) + l'étalonnage
   └─ kit/bake_voice.py      -> assets/voice.wav      voix montée et traitée
   └─ kit/make_words.py      -> words.json            un mot = {w, s, e} + contrôles « voix de l'équipe »
   └─ kit/bake_video.py      -> assets/cam.mp4        plans recadrés sur le visage + étalonnés
ads/adNN/plan.py         le montage : sous-titres, cartes, animations, bruitages, musiques
   └─ kit/compose.py + blocks.py + sfxlib.py + musicbed.py -> index.html + assets/mix_<version>.wav
kit/audit.py ads/adNN    contrôle : éléments trop brefs, coupe dans un mot
kit/gaze.py ads/adNN     contrôle : Rayan regarde-t-il la caméra quand il parle ?
npx hyperframes render   -> renders/adNN_vX.mp4       l'image (une seule fois)
kit/export.py            -> exports/adNN/*.mp4        une vidéo par musique ; refuse un rendu sans animations
```

Pars toujours de la dernière pub terminée comme modèle (`ads/ad05/` à `ad08/` : `c.sfx_duck_db = 4`, musiques chill, carton de
fin en voix off). La bibliothèque d'animation (GSAP) est copiée en local (`kit/vendor/gsap.min.js` -> `assets/`), jamais chargée
depuis internet.

## 4. Dérushage : choisir les prises
- **RÈGLE TOUS CLIENTS (2026-10-19, après une reprise laissée dans la pub Diagonales 04) : `work/.venv/bin/python kit/reprises_fines.py <voix montée.wav>` avant tout rendu** — chaque bout entre deux micro-pauses (≥ 70 ms) est transcrit seul et comparé au suivant ; Whisper efface les répétitions (« si vous avez… si vous avez un projet » passait pour une seule phrase). Vérifier chaque alerte en contexte, corriger la coupe, refaire la suite.

1. Lis le script de la variante, puis [rushes.md](rushes.md). Les transcriptions complètes sont dans `work/tr_mlx/NNNN.json`
   (approximatives : elles servent à trouver, pas à couper).
2. Pour chaque phrase, mesure les candidates :
   ```bash
   work/.venv/bin/python kit/takes.py 0096 37.5 41.7  0093 36.0 48.9      # rush début fin, plusieurs à la suite
   work/.venv/bin/python work/vad.py work/audio/0096.wav 60 80            # tous les blocs de parole d'une plage
   ```
   `takes.py` donne le début et la fin RÉELS de la parole, le niveau, les pauses internes et le texte retranscrit sans a priori.
3. **Règles de choix** (texe1.md) : garder la **dernière prise complète** ; jamais deux fois la même phrase ; couper les faux
   départs (une pause interne suivie d'une reprise = faux départ : retranscris les deux morceaux séparément pour le voir).
4. **Piège n°1 — l'équipe souffle le texte.** Le micro capte la personne qui lit le script à Rayan ; Whisper la transcrit comme si
   de rien n'était. Indices : niveau ~10 dB sous Rayan (`takes.py` affiche ⚠ VOIX FAIBLE sous −8 dB). **Toute prise douteuse se
   vérifie à l'image** :
   ```bash
   work/.venv/bin/python kit/lipcheck.py 0096 45.9 47.2      # puis Read sur le PNG : les lèvres doivent bouger
   ```
5. **Si l'accroche ou une phrase du script n'existe pas** : prends la prise la plus proche par le sens, et porte l'angle manquant à
   l'écran (ex. pub 03 : l'accroche « + 500 000 € de CA » jamais tournée → étiquette `B.tag_pill` en haut pendant l'accroche).
   Ne fais jamais dire à Rayan ce qu'il n'a pas dit ; ne garde pas l'accroche d'une autre variante si elle est réservée à sa pub.
6. Vérifie les cadrages et décors des prises retenues (extraire une image par prise avec ffmpeg, la regarder). Mélanger les
   décors est permis ; les cartes plein écran servent de transition.

Écrire l'EDL : un petit script Python avec `from mkedl import mkedl` puis
`mkedl("ads/ad07", [("0080", 1.25, 9.03, "texte…", 0.1), ("0082", 377.97, 381.67, "Cliquez…", 0.4)])` (début et fin RÉELS de la
parole mesurés par `takes.py`, 5ᵉ valeur = rallonge de la fin). Il pose les marges, les étalonnages par décor et un plan par prise
(à découper ensuite).

## 5. edl.json

```json
{"fps": 30,
 "segments": [{"id": "S1", "src": "Rush/DJI_…_0082_D.MP4", "in": 62.87, "frames": 206, "text": "ce que dit Rayan"}],
 "grade": "<étalonnage par défaut>", "grades": {"0096": "<étalonnage de ce rush>"},
 "shots": [{"f": [0, 76], "type": "cam", "zoom": 1.0}, {"f": [137, 206], "type": "cam", "zoom": "wide"}]}
```

- **Coupes dans les silences mesurés** : `in` = début réel de la parole − 0,08 s ; fin = fin réelle + 0,10 s ;
  `frames = round((fin − in) × 30)`. Vérifie avec `vad.py` qu'aucun autre son (mot de l'équipe, souffle) ne tombe dans la marge.
- Dernière prise : + 0,3 s de marge si Rayan tient la pose (regarde les images), pour que la fin respire.
- **Plans** : un changement de cadre à chaque coupe et sur les débuts de phrase à l'intérieur d'une prise (les bornes sont des
  numéros d'image : `round(t × 30)` du mot). Alterne serré / moyen / large. Un plan ne chevauche jamais deux rushes.
  - Rush 0082 / 0084 / 0085 (visage ~190 px) : zooms 1.0 à 1.28.
  - Rush 0093 / 0096 (dehors, Rayan plus loin, visage ~140 px) : 1.2 à 1.45 (au-delà c'est flou).
  - `"wide"` = plan large qui montre le chantier : le visage descend vers 50-55 % de la hauteur → sous-titres à `y≈1370-1440`
    et place libre en haut pour une épingle `B.location_pin`.
  - Sous une carte plein écran, garde un plan unique (zoom 1.1 à 1.3). Sous le **carton de fin**, mets un plan de coupe du même
    décor (jamais le visage de l'autre tenue : il se voit pendant l'entrée de la carte).
  - Rush 0080 (t-shirt gris, Roquefort, visage ~210 px) : zooms 1.0 à 1.25. Accroche intérieure (422.85) : Rayan marche vers la
    caméra, plans courts (la caméra bouge). Plans de coupe propres : `{"type": "broll", "src": …0080…, "in": 468.45}` (cheminée,
    porte, échelle, ~3,8 s) et `"in": 316.62` (pièce avec plaques de plâtre, ~1 s).
  - Un plan de coupe peut déborder de quelques images sur la phrase suivante (raccord en J) pour qu'une animation reste lisible.
- **Étalonnage** (ffmpeg, testé à l'œil sur une image — toujours regarder le visage) :
  - porche 0082 : `curves=all='0/0 0.17/0.02 0.33/0.23 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.50,colorbalance=rs=0.04:bs=-0.05:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.4`
  - couloir 0084/0085 : voir `ads/ad02/edl.json` ; dehors 0093/0096 (ciel gris, ne pas assombrir) : voir `ads/ad03/edl.json`.

## 6. Voix, mots, image

```bash
python3 kit/bake_voice.py ads/adNN
work/.venv/bin/python kit/make_words.py ads/adNN          # ajouter --no-transcribe pour ne rejouer que les corrections
work/.venv/bin/python kit/bake_video.py ads/adNN          # --only 3,4 pour ne refaire que certains plans
```

- **Jamais d'`initial_prompt` à Whisper** : il recopie alors le texte attendu au lieu de ce qui est dit (c'est ce qui avait caché
  le « OK » de la pub 02). `make_words.py` transcrit chaque prise séparément pour éviter la dérive aux jonctions.
- Les deux lignes de contrôle en fin de `make_words.py` doivent dire que tout est au niveau de Rayan. Sinon : `lipcheck.py`.
- Relis la liste de mots imprimée : un mot qui dure 0,8 s ou un « On » isolé avant une pause = faux départ à couper dans l'EDL.
- Corrections de texte dans `ads/adNN/word_fixes.json` (jamais à la main dans words.json, il est régénéré) :
  `[["400€", ["400", "euros"]], ["InfiniMandBleu", ["Infiniment", "Bleu,"]], ["32", ["30"]], ["et regarde", ["et", "on", "regarde"]]]`
  — plusieurs mots à gauche pour viser un endroit précis ou rajouter un mot avalé ; même nombre de mots = les temps ne bougent pas.
  Erreurs habituelles de Whisper ici : « InfiniMandBleu », « 32 membres de devis » (= 30 demandes), « 400€ », « meta-ad »,
  « T&T construction », pluriels en trop.
- Les sous-titres doivent être **mot pour mot** ce que dit Rayan.

## 7. plan.py : le montage

Lis [api.md](api.md). Méthode :

1. Recopie la liste `indice:mot@temps` de `make_words.py` et découpe-la en phrases ; note l'image de chaque coupe.
2. Pour **chaque** phrase, décide : le sous-titre (accroche `emph` avec un gros mot en italique, ou `norm`), l'illustration,
   le mouvement de caméra (`punch` sur le mot fort), les bruitages. Écris le texte affiché en commentaire à droite de chaque ligne.
3. Structure type (30-45 s) : accroche avec flash + impact → problème → système → « pas besoin de croire sur parole » →
   preuve chiffrée client 1 (logo, carte, puis **le chiffre choc en gros sur la face cam** : compteur + pluie de billets + secousse)
   → preuve client 2 → « pas de la chance (barré) / une méthode » → bouton « En savoir plus » qui se fait cliquer → dernière phrase.
4. 3 ou 4 cartes plein écran par pub, jamais deux de suite, entrée et sortie calées sur un début de mot.
5. Zones : rien d'important au-dessus de y=270 ni en dessous de y=1540 (interface Meta). Sous-titres vers y=1180-1265 en plan
   normal. Rien sur le visage (centre vers y=605 en plan normal) : icônes sur le torse (y≈930-1040), tampon au-dessus de la tête (y≈320).
6. Bruitages, toujours : `impact + shutter + whoosh` à 0 s ; `riser_short + whoosh + shutter + bass` à l'entrée d'une carte,
   `whoosh` à la sortie ; `cutzoom` à chaque changement de cadre ; `textpop` sur chaque sous-titre `norm` ; `swoosh` (−3) sur
   chaque gros mot ; `riser + impact + money` et tic-tic du compteur sur le chiffre choc ; `bass + whoosh` sur la dernière demi-seconde.
7. Une nouvelle animation = une fonction dans `kit/blocks.py` + son style à la fin de `kit/style.css` (même écriture que les
   existantes : `c.uid`, `_put`, `pop_in`, `fade_out`, sons dans la fonction). Ne modifie pas le comportement des fonctions
   existantes : les pubs déjà livrées doivent se reconstruire à l'identique.

```bash
work/.venv/bin/python ads/adNN/plan.py                                                      # doit finir par « contrôles : aucun élément parasite, aucun sous-titre trop bref »
cd ads/adNN && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 lint          # exiger 0 erreur, 0 avertissement
HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 snapshot --describe false --at 0.5,1.9,3.3,…   # ~45 instants, 24 au plus par appel
```

Puis **`work/.venv/bin/python kit/audit.py ads/adNN`** : tout élément signalé « visible 0,xx s » sous 0,5 s se corrige (le faire
apparaître plus tôt, sur le mot précédent ; le laisser déborder sur le plan suivant ; espacer les notifications ; avancer la coche).
Entre 0,5 et 0,6 s, juger sur la planche. Les billets de la pluie d'argent sont brefs par nature.

**Les lignes « ATTENTION » de `plan.py` se corrigent toutes avant le rendu** (sur une nouvelle pub : zéro alerte) :
- *« tl.call() interdit »* : le moteur de rendu ne connaît pas `tl.call` ; tout le script tombe et la vidéo sort **sans aucun
  sous-titre ni animation** alors que les planches (autre moteur) étaient bonnes. Pour changer un texte : deux textes superposés,
  on joue sur l'opacité.
- *« visible avant son animation »* : dans le kit, un `fromTo` dont l'état de départ a une opacité > 0 s'affiche dès la première
  image de la vidéo. Soit `immediateRender:false` (si l'opacité figure aussi dans l'état d'arrivée), soit pas d'opacité dans le
  départ et un `tl.set(…,{opacity:1}, t)` juste avant. Après toute retouche d'une animation existante, refaire une planche de
  **chaque** pub qui l'utilise (en corrigeant les ronds, la pluie de billets avait disparu : c'est la planche qui l'a montré).
- *« sous-titre trop bref »* : le dernier gros mot d'une page reste moins de 0,4 s. Remèdes, dans l'ordre : regrouper deux pages
  en une (`layout` à 3 ou 4 lignes : le gros mot reste pendant que la suite s'écrit en petit dessous) ; faire arriver la carte
  **sur** le mot clé (pas avant) et la laisser jusqu'à la coupe suivante ; rallonger la prise de 2 à 8 images si le silence
  qui suit est propre ; en dernier recours déplacer la coupe.

**Regarde toutes les planches** `snapshots/contact-sheet-*.jpg` (au moins un instant par sous-titre et par animation, **dont le
tout début à 0,3 s et 1,5 s : rien ne doit traîner sur le visage**) et corrige : petit élément isolé qui n'a rien à faire là,
texte coupé ou qui déborde, élément sur le visage, icône illisible, chevauchement, image trop sombre, carte vide, animation
attendue absente. Un élément flou sur une planche est simplement en train d'apparaître. En cas de doute, extrais l'image du rendu
et agrandis la zone (`ffmpeg -ss T -i rendu.mp4 -frames:v 1 -vf crop=360:300:360:400,scale=720:-2`).

## 8. Musique

1. **Chercher** avec le connecteur claude.ai « Epidemic Sound » (abonnement de l'utilisateur) : `SearchRecordings` avec
   `vocals:false`, `featuredInstrumentSlugs` (piano, violin, strings…), une plage de `bpm`, `first: 7` (les réponses sont énormes) ;
   `SearchSimilarToRecording` sur un morceau qui a plu ; puis `DownloadRecording` (MP3, FULL) et `curl` de l'URL signée vers
   `musique/ES_<Titre> - <Artiste>.mp3`. Choisis sur les étiquettes (humeur, genre, tempo), sans voix.
   Si le connecteur n'est pas disponible (il dépend du compte Claude connecté), dis-le à l'utilisateur, livre avec les morceaux
   déjà présents dans `musique/` qui correspondent au style, et propose d'ajouter des versions dès qu'il est rebranché.
2. **Analyser** : `work/.venv/bin/python kit/music_sections.py musique/<fichier>` (structure, entrées de la rythmique), puis
   `kit/music_fine.py <fichier> <début> <fin>` pour l'instant exact (basses qui passent de −30 à 0 dB).
3. **Caler** : le temps fort de la pub (le chiffre choc, ex. « 400 euros » ou « un million ») reçoit l'entrée ou le retour de la
   rythmique : `start = instant_du_morceau − DROP`. L'idéal : un passage calme juste avant (preuve), le retour pile sur le mot.
   Sans respiration naturelle, `breaks=[(DROP − 1.0, DROP)]` en crée une (filtre).
4. **Calage et niveau en une commande** : `work/.venv/bin/python kit/music_fit.py ads/adNN <DROP> musique/<f1> musique/<f2> …`
   propose l'entrée de la rythmique et règle `under_voice_db` ; il imprime une ligne prête à coller dans `VERSIONS`.
   Critère (pubs 03+) : musique **≥ 16,5 dB sous la voix en puissance moyenne pendant la parole ET pics (90ᵉ centile) ≥ 12,5 dB
   sous la voix** (`--target 16.8` pour un morceau percussif ; `--pick 2` pour la 2ᵉ entrée proposée ; si « 0,0 s de calme
   avant », ajouter `breaks=[(DROP - 1.0, DROP)]`). Vérifier que `start ≥ 0` et que le morceau dure `start + c.dur`.
   `boost=[(fin_du_dernier_mot + 0.3, c.dur, 3)]` remonte la fin. Bruitages : `c.sfx_duck_db = 4` (atténués sous la voix).
5. Déclare les versions dans `plan.py` (`VERSIONS = {"A_titre": dict(track=…, start=…, under_voice_db=…, boost=END)}`),
   `c.mix_versions(VERSIONS)`. Changer ou ajouter une musique ne demande **pas** de refaire le rendu vidéo.

## 9. Rendu, export, contrôle final

```bash
cd ads/adNN && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -o renders/adNN_v1.mp4   # ~3 min, en arrière-plan
cd ../.. && work/.venv/bin/python kit/export.py ads/adNN renders/adNN_v1.mp4 Signe_AdNN_<Sujet>_v1 --only A_x,B_y,C_z
```
Plusieurs rendus à la suite (> 10 min) : un script lancé avec `nohup … &` (une commande en arrière-plan est coupée au bout de
10 min). `grep -c PAGEERROR renders/render.log` doit donner 0.

`export.py` compare d'abord le rendu à la vidéo brute et **refuse d'exporter** s'il n'y voit ni sous-titres ni animations
(« ERREUR : le rendu … ressemble à la vidéo brute ») ; il range ensuite dans `exports/adNN/` et doit afficher OK pour chaque
version (−14 LUFS ± 0,5 ; crête ≤ −1 dBFS) ;
`--only A_x,B_y` pour ne sortir que certaines musiques (la pub 01 garde d'anciennes bandes-son refusées dans `assets/`).
**Regarde le fichier exporté lui-même** (une image par seconde tirée avec ffmpeg, en planche) : c'est ce que l'utilisateur
verra ; une planche hyperframes ne prouve pas que le rendu final est bon. Retouche = `v2`, et supprime les exports de la version
remplacée. Mets à jour [suivi.md](suivi.md), et [rushes.md](rushes.md) si tu as découvert quelque chose sur une prise.

## 10. Livraison (réponse à l'utilisateur, en français simple)

Dis : où sont les fichiers ; les versions musicales et leur caractère en quelques mots ; **tout ce qui s'écarte du script**
(phrase non tournée, prise remplacée, texte ajouté à l'écran) pour qu'il puisse refuser ; ce que tu n'as pas pu faire.
Rappelle que tu ne peux pas écouter et qu'il choisit la musique. Pas de jargon technique, pas de noms de fonctions.

## 11. Erreurs déjà commises — ne pas les refaire

| Erreur | Parade |
|---|---|
| « OK » de l'équipe monté dans la pub 02 ; phrase soufflée prise pour une prise de Rayan (pub 03) | contrôles de `make_words.py`, `takes.py` (⚠), `lipcheck.py` ; jamais d'`initial_prompt` |
| Faux départ gardé (« On… on installe ») | relire la liste des mots, couper à la reprise |
| words.json corrigé à la main puis écrasé | tout passe par `word_fixes.json` |
| Musique trop forte, saturation | `music_check.py` avant export ; `export.py` doit afficher OK |
| Crête à −0,3 dB après encodage (un « clic » sec remonté par l'AAC) alors que le mixage était bon | `export.py` remesure le fichier final et réencode tout seul (encodeur Apple, puis limiteur) ; ne jamais livrer un « ⚠ HORS CIBLE » |
| Étalonnage du porche appliqué dehors : visage noir | un étalonnage par décor, vérifié sur une image |
| Tampon ou épingle sur le visage | respecter les zones de la section 7, regarder les planches |
| Petits ronds blancs sur le visage pendant des secondes (ondes de l'épingle affichées avant l'heure), pubs 01 à 03 | alerte « visible avant son animation » de `plan.py` ; planche du tout début ; corriger le kit puis re-rendre toutes les pubs |
| Pluie de billets disparue après une « correction » du kit | re-planche de chaque pub touchée après toute retouche d'une animation |
| « C'est une méthode » affiché 0,2 s ; gros mots qui clignotent | alerte « sous-titre trop bref » ; regrouper les pages, carte calée sur le mot |
| **Pub 09 v1 livrée sans un seul sous-titre ni animation** : `tl.call()` dans une animation, refusé par le moteur de rendu (les planches, elles, étaient bonnes) | alerte « tl.call() interdit » dans `plan.py` ; `export.py` refuse un rendu identique à la vidéo brute ; regarder le fichier exporté |
| Icônes, coches, notifications visibles 0,1 à 0,4 s (pubs 02 à 10, vu à la passe de contrôle) | `kit/audit.py` avant chaque rendu ; faire apparaître plus tôt ou laisser déborder sur le plan suivant |
| Sous-titre d'une carte coupé par une coupe de la vidéo cachée dessous | corrigé dans `compose.py` (dans une carte, seules la page suivante et la fin de la carte comptent) |
| Rendus en série coupés au bout de 10 min ; série arrêtée après la 1re pub (une commande lisait la liste) | `nohup script &` ; dans une boucle `while read`, chaque commande prend `< /dev/null` |
| « Non. » de Rayan entendu à la fin de la pub 10 (mot caché des sous-titres, pas du son) ; prise de la pub 04 suivie d'un « Non » de l'équipe | un mot gênant se coupe dans l'EDL, jamais seulement dans `word_fixes.json` ; « non » après une prise = prendre la reprise suivante |
| Blancs de 0,3 à 1 s entre les phrases (marges et rallonges aux raccords) | `kit/tighten.py` ; ne plus rallonger une prise pour une animation : faire déborder le plan de coupe ou regrouper les sous-titres |
| Cartons de fin noirs en voix off (pubs 05 à 07) refusés | bouton sur Rayan face caméra, même dans l'autre tenue |
| Phrase dite à l'équipe (Rayan regarde à côté) montée dans la pub 07 | `kit/gaze.py` sur chaque pub et sur chaque prise douteuse ; regarder le visage, pas seulement le son |
| Boucle shell `for x in $LISTE` (zsh ne découpe pas) | listes écrites en dur ou script Python |
| Fichier Mixkit .wav refusé | prendre l'aperçu mp3 |
| Clé API Epidemic (401) | on passe par le connecteur claude.ai, jamais par une clé ; ne jamais lire ni afficher de clé |
| Sous-titre et animation du plan précédent visibles UNE image sur le plan suivant (arrondi au millième des instants posés sur une coupe), vu image par image sur l'export de la pub 12 | `"cut_eps": 0.004` dans edl.json (posé par le plans.py des pubs 11+) ; contrôler 2 images de part et d'autre d'une coupe sur l'export |
| Faux départ caché dans une prise « propre » (pub 13 : « Si vous dirigez… / Si vous dirigez une entreprise… », Whisper étirait « dirigez » sur 1,4 s) | tout mot étiré > 0,9 s dans make_words : transcrire les bouts isolés du rush, prendre la reprise |
| Fin de prise qui déborde sur un nouveau départ (« …projets générés. Et c'est cette… », 0093 74,89) | ne pas « allonger » une fin sans lire le profil : couper avant l'attaque suivante |
| Chiffre inventé à l'écran (« ×4 » alors que Rayan dit « plusieurs fois ») | aucun nombre affiché qui n'a pas été dit ou n'est pas dans le script |
| Whisper large ajoute des « ne » et saute des « du coup » | sous-titres mot pour mot : vérifier à l'écoute isolée ; après tighten, corriger words.json ET word_fixes.json (make_words --no-transcribe reprendrait les temps d'avant le resserrage) |
| Fin de pub ramenée à ~0,4 s par `fins_de_mots --appliquer` (il prend l'image tenue pour un blanc) — pubs 15-17 | après les fins de mots : `pub Rayan/outils/fin_tenue.py <pub> 0.7 [--gel]` (--gel = dernière image figée si Rayan quitte la caméra des yeux) ; mesurer la tenue sur l'export |
| Plan « cam » qui enjambe une coupe entre deux prises : bake_video lit le rush en continu (mauvaises images) | un plan par morceau, même sous une carte ; `plans.py` vérifie qu'aucun plan cam ne chevauche une coupe |
| Regard baissé sur un téléphone (0014) : `gaze.py` ne voit que les têtes tournées | regarder chaque planche ; couvrir le passage (carte, plan de coupe) ou prendre une autre prise |
| Planches hyperframes écrasées l'une par l'autre (chaque appel vide snapshots/) | `pub Rayan/outils/planches.sh <pub> t1,t2,…` (paquets de 20, rangés dans apercus/) |
| Élément au-dessus d'un sous-titre (formulaire, compteur « +30 » resté jusqu'à la fin faute de `t1`) | toujours donner une fin à `big_counter` (t1) ; masquer les sous-titres tant qu'un formulaire est à l'écran |
| Look étalonné orangé / bleuté + vignette (pubs 15-17 v1) : « enlève le filtre, fais une colorimétrie normale » (07/11) | étalonnage NEUTRE : corriger la dominante (mur blanc neutre, ex. `colorchannelmixer=rr=1.02:gg=0.982,eq=contrast=1.04`), aucune teinte, aucune vignette ; écrans : netteté seule |
| Noms des prospects lisibles (liste des demandes 0017, v1) | zones dans `pub Rayan/flous/flous.json` (image de référence + rectangles) ; `kit/bake_video.py` floute tout plan de ce rush via `kit/flou_noms.py` (SIFT + homographie : suit l'écran filmé à la main ; peau exclue : le doigt reste net) |
| Petits blancs encore entendus (0,25-0,5 s) après tighten + fins de mots (v1) | `pub Rayan/outils/serrer_blancs.py <pub> [--sauf-avant T] --appliquer` -> ~0,15 s, coupe dans le vrai silence (-30 dB), aucun mot retiré ; JAMAIS `retoucher.py --retirer` pour ça (il supprime les mots mal datés dans le blanc : « Aperçu », « 100 », « extension » perdus) ; plans.py par morceau d'origine (`pub Rayan/outils/groupes.py`) |
| Mot rogné à 49 s de la 16, PAS corrigé en v2 (« y a toujours l'erreur ») : j'avais pris le « pr » (aigus) pour le « z » final et le « i » qui suit pour le mot « il » -> « entre- » + « il vous manque » | profil syllabe par syllabe du rush débruité (niveau + aigus > 4 kHz) jusqu'au vrai silence ; trouver OÙ commence vraiment la phrase suivante dans le rush (Whisper isolé de la fenêtre d'après) avant d'appeler « mot suivant » une remontée ; Whisper isolé complète un mot coupé (« entreprise » entendu sur « entre-p ») : il ne prouve rien. Correction v3 : fin 119,597 + `fondu_fin` 40 ms, reprise 2 images plus tard (~0,15 s de blanc) |
| `fins_de_mots` demande +0,17 s après un mot alors qu'on resserre un blanc | regarder le profil : palier RÉGULIER (souffle) = respiration ≠ traîne -> verdict dans coupes_verifiees.json ; traîne qui DÉCROÎT -> prolonger jusqu'au silence avec `fondu_fin` 80 ms plutôt que tout rendre |
| `python3` système dans une file .sh -> bake_voice tombe (pas de numpy) | toujours `work/.venv/bin/python` dans les scripts |

## Nouveautés du 27/10 (pubs 11 à 14)
- Rush reçu seulement en copie basse définition (.LRF 720×1280, ex. 0237) : `kit/paths.py` le prend à défaut de .MP4 ; bake_video
  adapte les cadres à la taille du rush ; zooms ≤ 1.0 pour rester net. Le dire à la livraison et demander l'original.
- Plans écrits APRÈS tighten et fins_de_mots : un `plans.py` par pub pose les cadres, remet la timemap à l'identité et `cut_eps`.
- Selfie tenu à la main : plans « broll » plein cadre (pas de recadrage sur le visage) + `cam_moves(moves=…)` pour ne pas relancer le travelling.
- Whisper large (`KIT_WHISPER=mlx-community/whisper-large-v3-mlx`) pour make_words : « Chez Signé » au lieu de « J'ai signé ».

## Outils et règles communs à TOUS les montages (2026-10-20, demandé par l'utilisateur : « faut que ces modifs s'appliquent pour tous les montages »)
- **Vitesse** : décodage matériel automatique des gros rushes (4K ou 10 bits : DJI, Signé) — `kit/decodage.py`, déjà branché dans
  le moteur de fabrication de ce client (`*hw(src)` devant `-ss`) ; bande caméra ×3,6 plus rapide, image identique. Ne pas l'enlever ;
  le brancher dans tout nouveau script qui décode un rush.
- **Avant TOUT rendu, ZÉRO DOUBLEMENT** (retours de l'utilisateur, 2026-10-22 : « je te, je te préviens », « es-tu es-tu », « toutes
  ces erreurs de doublement, faut arrêter ») : `work/.venv/bin/python kit/doublons.py <dossier vidéo>` — à chaque pause, avant / après
  transcrits séparément et le dernier bout transcrit SEUL (Whisper fusionne les répétitions d'une phrase entière). Aucune alerte
  (doublons, REPRISE / DOUBLON des relectures, EN PLUS de texte_attendu) ne s'écarte sans écoute isolée du rush ; verdict noté dans
  `<vidéo>/reprises_verifiees.json`. Relancer après tout recollage ou rallonge (la pause rendue peut contenir le faux départ).
- **Avant TOUT rendu, FINS DE MOTS** (retour de l'utilisateur, 2026-10-21 : « souvent tu coupes des fins de mots […] ne refais pas ce
  genre d'erreur ») : `python3 kit/fins_de_mots.py <dossier vidéo> [--appliquer]` — chaque coupe vérifiée sur le rush DÉBRUITÉ
  (DeepFilterNet) : au moins 50 ms de silence après la fin du mot, 30 ms avant l'attaque, blancs > 0,5 s réduits. Les « !! » (un mot
  enchaîne sans silence) se tranchent à l'oreille (transcription isolée du rush avec et sans le bout) et se notent dans
  `<vidéo>/coupes_verifiees.json`. Ne jamais poser une borne d'après un temps de mot Whisper seul (faux de 0,1 à 0,4 s). Code retour 1 =
  ne pas rendre. (`--appliquer` utilise webserve/kit_ws/retoucher.py : edl de kit/ ; ailleurs, reporter les bornes dans coupes.py.)
- **Avant TOUT rendu** : `work/.venv/bin/python kit/texte_attendu.py <dossier vidéo> [--attendu script.txt]` — la voix montée
  ENTIÈRE retranscrite et comparée au texte attendu : MANQUANT = mot coupé (même par une coupe « au vrai silence » tombée avant le
  dernier mot), EN PLUS = reprise. Whisper invente des doublons et se trompe d'ordre / de temps : vérifier au profil ou au spectre
  (`python3 kit/spectre.py <fichier.wav> début fin` : « f / s / z » = aigus, voyelles = graves) et tester le raccord MONTÉ avant de
  couper ou de retirer un mot.
- **Plus de 3 min** (vidéos Instagram) : accélérer le MINIMUM pour passer dessous (`webserve/kit_ws/accelerer.py`, fait seul par
  export_ws / export_tab) — ne jamais retirer une phrase pour gagner du temps (« faut que ça reste naturel »).
- **Files d'attente** : une seule étape lourde à la fois (16 Go), mais toute attente a un délai maximum (45 min) et ne compte que
  les vrais processus (python, node, ffmpeg) — jamais les shells, sinon les tâches s'attendent entre elles sans fin. Préférer une
  file autonome qui enchaîne les fabrications toute seule (modèle : `webseve valeur tablette/kit_tab/file_fabrication.sh`).

## Garde-fou des coupes (07/11/2026, TOUS LES PROJETS — non négociable)
Pub Signé 16 : « faire grandir votre entre-|il vous manque » livré DEUX fois ; `kit/fins_de_mots.py` l'avait signalé, mais un verdict
écrit à la main dans coupes_verifiees.json l'a fait taire. L'utilisateur : « fais en sorte de ne plus jamais faire ce genre d'erreur
pour aucun des projets ». Désormais :
- `work/.venv/bin/python kit/garde_coupes.py --auto <dossier>` — appelé aussi par `kit/fins_de_mots.py` (lignes BLOQUANT, code 2), par
  les chaînes avant rendu, et par CHAQUE script d'export, qui REFUSE d'exporter : COUPE DANS LE SON (son de parole continu à travers la
  coupe) / BOUT DE MOT RETIRÉ (le gardé, le retiré et les deux ensemble transcrits séparément : un bout de mot disparaît en contexte).
- AUCUN verdict ne lève un BLOQUANT. Seul `"valide_par": "utilisateur"` dans coupes_verifiees.json, quand l'utilisateur a écouté LUI-MÊME
  ce raccord — Claude ne l'écrit jamais de lui-même.
- Remède : déplacer la coupe au vrai silence APRÈS le mot entier (profil syllabe par syllabe du rush débruité : niveau + aigus > 4 kHz),
  ou prendre l'autre prise. Whisper sur le bout gardé ne prouve rien (il complète un mot coupé) ; une remontée du son après la coupe
  n'est le « mot suivant » que si le rush le dit (transcrire ce qui suit).
- Voix off en .m4a montées par morceaux (kit_diag/voix.py) : découpées au temps EXACT depuis le 07/11 (avant, `-ss` tombait ~40 ms plus
  tard que les bornes mesurées : débuts serrés contre l'attaque).

## Logo détouré (07/11/2026, TOUS LES CLIENTS — Voltancre : « détouré comme de la merde, ne refais plus jamais l'erreur »)
- Source : vectoriel ou PNG sur fond UNI (logo à lueur : sur fond NOIR) ; jamais un JPEG WhatsApp / une capture sur blanc -> sinon demander.
- Les creux des lettres sont souvent REMPLIS DE BLANC dans les fichiers des clients (fond d'origine resté enfermé) : les rendre
  transparents ; garder ce qui fait partie du dessin.
- Bords exacts (intérieur = ne touche pas le fond ; bord = projection, couleur décontaminée ; cercles recalés et tracés exacts ;
  lueur démultipliée du noir ; franges retirées) ; deux versions (fond sombre / fond clair) + coin blanc ombré. Modèle :
  `client Rayan/Voltancre/outils/logo_voltancre.py`.
- AVANT tout usage : `work/.venv/bin/python kit/logo_planche.py <png>… --photo <plan du client>` et REGARDER la planche
  (6 fonds + loupes ×3 sombre/clair) ; zéro trou dans les lettres, zéro liseré, zéro frange.
