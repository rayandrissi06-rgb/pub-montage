---
name: monter-pub-diagonales
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) en MOTION DESIGN pour Diagonales Rénovation (entreprise générale du bâtiment, rénovation haut de gamme à Paris et en Île-de-France, client de l'agence de Rayan, site fait par Timéo) — voix off enregistrée (reprises à couper), b-rolls du client (vidéos de chantier, photos de reportage) et plans libres de droits Mixkit, cartes animées aux couleurs du logo (bleu nuit et or), transition en chevron du « D », sous-titres mot à mot à boîte d'or, 4 musiques Epidemic, export vérifié. À utiliser dès que l'utilisateur dit « monte la pub Diagonales N », « pub Diag renov », « refais le rendu Diagonales », « change la musique de la pub Diagonales N », « nouveau script Diagonales », ou demande une retouche sur une pub Diagonales.
---

# Monter une pub Diagonales Rénovation (motion design)

## 0. Le client et la demande
- **Diagonales Rénovation** (marque de PASHEV TRAVAUX, gérants Vania et Plamen Pashev) : rénovation intérieure haut de gamme,
  restructuration, cuisines et salles de bains, Paris et Île-de-France. Leur site a été fait par Timéo
  (`../Diagonal renovation site web /`, son `CLAUDE.md` et `site/DESIGN.md` = la charte, `site/lib/projects.ts` = les projets).
- Demande (2026-10-19) : 4 vidéos en motion design (4 scripts, 4 voix off), **niveau au-dessus de la référence**
  (`client Rayan/diag renov /ref/VialHabitat_Ad6.mp4`) en motion design ET en montage ; méthode du film de lancement du CRM Signé
  (`~/Documents/Buisness/Signe/signe-lancement/studio-video/`, skill `motion-design` : événement toutes les 0,5-1 s, caméra qui ne
  s'arrête jamais, éléments qui arrivent grands et flous puis se posent, une seule chose à regarder) + SOP « Ad vidéo voix off +
  b-rolls » (`client Rayan/diag renov /SOP…pdf` : couleurs du client, cartes claires à grille légère, b-rolls entre les cartes, rien d'inventé,
  bouton « En savoir plus » aux deux appels, voix accélérée de 7 %, dernière bonne prise de chaque phrase).
- « Enchaîne les 4 sans t'arrêter, même qualité et même temps sur chacune, sans erreur. » **Aucun sous-agent** (règle du projet).

## 1. Rangement (`client Rayan/diag renov /` depuis le 22/10 — dossier des clients de l’agence de Rayan ; « diag renov » finit par une espace : toujours des guillemets)
```
client Rayan/diag renov /
  SCRIPT 1 — RATIONNEL.md   les 4 scripts            voix off /Pub4you 7-10.m4a  (7 = script 1 … 10 = script 4)
  logo/  ref/  SOP…pdf  Diagonale Rénovation Assets*/ (fournis, jamais modifiés ; noms de CLIENTS dans les dossiers : jamais à l'écran)
  analyse/      style_reference.md, planches/ (vidéos V01-V15 : index_videos.txt), photos/ (sélection du site : index.json), broll/
  broll/        plans Mixkit (licence « Free » uniquement), mixkit_<id>.mp4
  musique/      morceaux Epidemic (WAV) ; ceux des pubs : kit_diag/musique.py
  kit_diag/     moteur : voix.py, mots.py, mots_controle.py, compose.py, diag.js, diag.css, bake.py, looks.py, musique.py, export.py, img/, fonts/
  outils/       transcrire.py, morceaux_brut.py (reprises), ecouter.py, creux.py, logos.py, planche_photos.py
  pubs/pNN_<sujet>/  voix.json, plan.py, words.json, edl.json, index.html, assets/, build/, renders/
  exports/pNN_<sujet>/  Diagonales_PNN_<Sujet>_<musique>.mp4 (4 versions)
  travail/      transcriptions, vérifications, archive des photos des Augustins dézippée
  suivi.md      état, écarts au script, décisions
```
Python : `work/.venv/bin/python` depuis la racine du projet (`pub montage/`).

## 2. La voix (le plus important : aucune reprise, aucun mot rogné)
**RÈGLE TOUS CLIENTS (2026-10-19) : ne jamais couper une phrase.** Un morceau gardé commence au début d'une phrase et finit à sa fin (regarder ce qui précède et ce qui suit dans le rush) : pas de début retiré, pas d'aparté retiré au milieu, pas de fin coupée, même dite tout bas. Une phrase trop longue ou inutile se retire EN ENTIER. À l'intérieur d'une phrase, on ne retire que les silences, les reprises / faux départs et les mots parasites. (Vidéo webserve 14 : « à 1:02 tu as coupé la phrase de Ryan… retiens ça dans les règles pour tout, de ne pas couper les phrases ».)

1. `outils/morceaux_brut.py <m4a> travail/voix/mN` : découpe aux vrais silences, **chaque morceau transcrit seul** (Whisper
   large-v3) — la transcription d'un seul tenant cache les reprises (la voix 7 en avait 7 invisibles). Faux départs = morceaux qui
   commencent pareil ; on garde la DERNIÈRE bonne prise.
2. `pubs/pNN/voix.json` : morceaux gardés + **texte affiché** (orthographe du script, mots réellement dits : « Et si vous vous
   demandez », « Nous n'étudions qu'un »…). Couper dans un morceau : `outils/creux.py` puis `"b": t` (ex. voix 8, « avec mur port… »).
3. `kit_diag/voix.py <pub>` : bornes élargies tant que le niveau dépasse le fond, débruitage léger, **atempo 1,07** (SOP), niveau
   égalisé ±5 dB, silence numérique entre morceaux (0,14 s dans une phrase, 0,28 s entre phrases, ≥ 0,18 s après un point, ≈ 0,4 s
   au pivot), -16 LUFS ; puis RELECTURE (chaque morceau monté retranscrit seul) -> `build/relecture_voix.txt`.
   Whisper invente sur les morceaux très courts (« Qu'est-ce que ça s'entend ? », « … et nous ne sommes pas en mesure de les
   faire ») : **toujours revérifier une alerte en contexte** (`outils/ecouter.py voice.wav t0 t1` sur 3-6 s). « Devis clair » est
   toujours entendu « De vie claire » : normal.
4. `kit_diag/mots.py <pub>` : texte de voix.json + temps Whisper morceau par morceau ; 1er mot recalé sur l'énergie, micro-pauses
   recalées **seulement vers l'avance** (un « a… lourdir » hésitant faisait un recalage tardif faux). `mots_controle.py` compare
   avec une transcription d'un seul tenant (qui, elle, place les débuts de morceau trop tôt dans le silence : normal).

5. **RÈGLE TOUS CLIENTS (2026-10-19, après une reprise laissée dans la pub Diagonales 04) : `work/.venv/bin/python kit/reprises_fines.py --pub "client Rayan/diag renov /pubs/pNN"` avant tout rendu** — chaque bout entre deux micro-pauses (≥ 70 ms) est transcrit seul et comparé au suivant ; Whisper efface les répétitions (« si vous avez… si vous avez un projet » passait pour une seule phrase). Vérifier chaque alerte en contexte, corriger la coupe, refaire la suite.

## 3. Le plan (`pubs/pNN/plan.py`, modèle : `p01_pilotage/plan.py`)
- `P.b(i, V("v07") | PH("temple-salon") | MK(4517), inn=…, c0=(cx,cy,zoom), c1=…, pages=[(i0,i1)…], big={…}, wipe=True)` : b-roll
  qui commence 0,10 s avant le mot i ; sous-titres paginés (pages imposées = meilleur rendu ; `big` = 1er mot de la grande ligne).
  v3 : `pin="paris 8ᵉ"` (lieu sous le logo d'angle) et `seq=[dict(i=mot | t=s, src=PH(…), c0, c1, pin, xf=6)]` = plusieurs images
  sous les mêmes sous-titres, avec fondu de `xf` images (bake.py) — défilé de réalisations ; chaque image ≥ 0,4 s (contrôlé).
- `P.c(i, "<carte>", title=P.rows((i0,i1,taille)…, box={…}, alert={…}), label=P.lab(…), <instants> = tw(k))` : carte ; ses mots
  SONT son titre. `P.said(i0,i1)` pour les mots montrés autrement (bouton, chiffre, puces).
- Cartes (`kit_diag/diag.js`) : typo (icônes dessinées), carte (Paris, contours du site, épingles par arrondissement / Île
  Saint-Louis), planning, budget, facture, metiers (chaos / pile / file / cote / hub), cta (bouton cliqué + devis « GRATUIT »),
  logo (pivot bleu nuit), plan (plans → cotes → mur porteur → marteau), chiffre (48 h, 10 ans, 20 ans), tel (compte rendu), appels,
  sceau (FFB, ABF — en texte, jamais leur logo), mosaique, projet (photo à pan coupé, fusion duplex, puce « bureau d'études »),
  combles, coches, calendrier (places limitées), question, duo, bilingue, frise, finitions, fin.
- Contrôles à la construction : tous les mots affichés, sous-titre trop bref, plan < 0,75 s, même plan deux fois, chiffre qui finit
  de rouler trop près de la fin de sa carte, instant d'animation trop près de la fin.
- `work/.venv/bin/python "client Rayan/diag renov /pubs/pNN/plan.py"` -> edl.json, index.html, bande-son (`kit_diag/musique.py`).
- **Retours v3 (2026-10-20)** : logo d'angle toute la pub (`logo_h_*.png` = le vrai logo mis à l'horizontale ; clair sur les
  images avec un voile en haut, bleu nuit sur les cartes, masqué sur le grand logo et le carton de fin) ; **réalisations plein
  écran dès que la voix parle de projets, de lieux, de cuisines / salles de bains, de finitions** (« nombreux projets à Paris et en
  Île-de-France » = défilé de 4 chantiers avec leur arrondissement, tiré de l'adresse du dossier : Legendre 17ᵉ, Roquette et
  Fontaine-au-Roi 11ᵉ, Montaigne 8ᵉ, Théâtre 15ᵉ, Clignancourt 18ᵉ, Temple 3ᵉ, Augustins 6ᵉ, Maison 94 = val-de-marne ; Suffren :
  numéro 120, arrondissement non vérifié -> sans étiquette) ; plans Mixkit seulement pour les problèmes ; halos or / bleu nuit
  sur la toile des cartes.

- **Retour v4 (2026-11-04, « pas performé sur Meta ») — À APPLIQUER EN PRIORITÉ** : « moins de motion design, plus de visuel, qu'on
  voie plus les travaux finis ». Cartes animées seulement pour le logo, le bouton du milieu et le carton de fin (≈ 10 %) ; chiffres
  et preuves en sous-titres sur des réalisations FINIES plein écran (photos de reportage ou vidéos finies, lieu en épingle) ;
  vidéos de chantier pour la méthode ; Mixkit (personnes) pour les problèmes. Première lecture (dépassée) de ce retour :
  viser ≥ 45 % du temps sur
  les VIDÉOS de chantier du client, ≤ 30 % de cartes sur papier, photos seulement pour un projet cité sans vidéo. Une carte
  d'information (chiffre, sceau, coches, téléphone, bilingue, titre) se pose SUR une vidéo : `P.c(i, "chiffre", fond=V("v06", 33.0), …)`
  (ou `fond=MK(4329)`) -> voile bleu nuit, titres blancs (classe `.surv`). Catalogue des passages utilisables des 15 vidéos (sans le
  gérant face caméra) : `suivi.md`, section v4. Part de chaque source : compter les plans de `edl.json` (vidéo client / papier / photo / Mixkit).

## 4. Fabrication, contrôle, rendu, export
```bash
work/.venv/bin/python "client Rayan/diag renov /kit_diag/bake.py" "client Rayan/diag renov /pubs/pNN" --apercu     # REGARDER build/apercu.jpg (cadrage, visage)
work/.venv/bin/python "client Rayan/diag renov /kit_diag/bake.py" "client Rayan/diag renov /pubs/pNN"              # assets/cam.mp4 (≈ 3 min)
cd "client Rayan/diag renov /pubs/pNN" && npx --yes hyperframes@0.6.81 lint
HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 snapshot --describe false --at 0.5,…   # 24 instants au plus
HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -o renders/pNN_v1.mp4   # ≈ 5-8 min
work/.venv/bin/python "client Rayan/diag renov /kit_diag/export.py" "client Rayan/diag renov /pubs/pNN" renders/pNN_v1.mp4 Diagonales_PNN_<Sujet>
```
export.py refuse sans relecture de la voix, si la durée ≠ voix, sans piste son, avec des images noires ou un rendu vide ; -14 LUFS,
crête ≤ -1 dBTP (limiteur avant l'AAC : sinon une version dépassait) ; planche d'une image par seconde **du fichier exporté** à regarder.

## 5. Règles apprises (à ne pas refaire)
- **Un élément qui arrive plus tard dans une carte doit être invisible avant** : `F()` pose l'état de départ de la 1re animation
  d'un élément dès la construction (défaut de la v1 : loupe, devis, tampon, pile visibles dès l'ouverture de la carte) ; exceptions
  `noinit` : zoom des coupes, ondes du clic et du marteau, flash.
- Boîte d'or : `isolation: isolate` (sinon le fond passe derrière la vidéo), **une boîte par mot fort** (sinon une boîte trop large
  attend le mot suivant), marge droite ≥ 26 px (l'angle coupé mangeait la dernière lettre), mots faibles sans boîte (plus, très…).
- Largeur des capitales Mona Sans 800 à 110 % ≈ 0,78 em (0,66 faisait déborder « RESTRUCTURATION »).
- SVG : pas de `transformOrigin` en pixels sur un élément SVG (le point du « ? » partait en haut à gauche) : animer ses attributs.
- Texte sur un cercle : chemin en cercle complet qui part du bas (un demi-cercle tronquait « FÉDÉRATION … BÂTIMENT »).
- Plans paysage 4K : recadrer en pleine résolution PUIS réduire (bake.py) ; vérifier le cadrage sur une image réelle (la planche
  à 2 s d'intervalle trompait sur la main du plan 1439).
- Le gérant parle face caméra dans ses vidéos : jamais à l'écran (ce n'est pas sa voix) — v05 à partir de 66,5 s, couper avant 67,9 s.
- Rien d'inventé : pas de chiffre (le planning et la facture n'ont pas de montants), pas de logo de tiers (FFB, ABF en texte), pas de
  nom de client, pas de photo d'un autre chantier sur un projet cité (Île Saint-Louis : dessin du toit).
- **Musique (retour du 2026-10-19)** : « plus dynamique, du style de la musique de la référence » = morceaux entraînants à
  pulsation nette (105-126 bpm), clairs (notes piquées, piano, synthé pincé), en rythme DÈS L'ACCROCHE — pas de longue intro
  calme ni de deep house / hip-hop posé lourd en basses. Logo sur une entrée du morceau (arrêt net, coupure) ou sur un début de
  phrase avec respiration filtrée d'1 s (`breaks`). Vérifier le niveau AU LOGO (≈ 13-16 dB sous la voix ; une reprise sur un
  couplet doux donnait 25 dB) et que la fin de pub ne tombe pas dans une coupure du morceau.
- **Retour v3 -> v3b (2026-10-20, règle TOUS PROJETS)** : « évite de commencer avec des photos, ça donne pas envie » et « fais
  attention aux images inutiles » (coin de plan de travail en quartz + tabouret à 1:17 de la pub 01 : « aucun sens, c'est moche »).
  Accroche = vidéo en mouvement (parquet vitrifié v04, laser sur le quartz v07 ≈ 16 s, mosaïque v06 ≈ 89 s, Paris en accéléré
  MK 4145 / 4348) ; chaque plan lisible en 0,5 s, avec un sens et beau — pas de gros plan abstrait (bouton v05 82 s, boulons
  rouillés v09), pas de chantier sombre (trémie du Temple), pas de plan de passage (photographe qui marche).
- **Musique v3 (« la même musique que la pub de réf »)** : « Feeling Blue » (« Echo Sax ») de Caleb Arredondo, identifiée avec
  Shazam (`shazamio==0.4.0.1`, pur Python, sur la musique isolée par Demucs) — PAS dans Epidemic, licence College Music Records
  à obtenir pour une pub payante. Le retour de la rythmique (70,05 s dans la boucle de 3 min) tombe sur le logo, le saxo seul
  (8 s) fait la respiration avant. Si la licence n'est pas obtenue : remettre une musique Epidemic dans `musique.py` (fichiers v2
  gardés), export seul. Quand on demande « la même musique » qu'une référence : l'identifier, ne pas chercher une ressemblante.
- Changer la musique = refaire les bandes-son (plan.py) puis export.py sur le rendu existant : AUCUN nouveau rendu d'image.
  Une coupe dans la voix, elle, décale tout ce qui suit (sous-titres, cartes, plans) : rendu à refaire — le dire en une ligne.
- Sous-titres : dernier mot ≥ 0,25 s, sinon redécouper aux pauses ; si la phrase est dite d'un souffle, garder les mots clés le
  plus longtemps (accroche de la pub 04).

- **Coupes calées sur les animations (2026-11-04, TOUS PROJETS)** : jamais de coupe dans les 0,6 s avant l'arrivée d'une carte /
  puce / étiquette, ni juste après son départ (« le plan saute, puis l'animation »). Les cartes partent d'une coupe par construction ;
  puces et étiquettes de lieu sont calées par `compose._cale_overlays` (étiquette identique sur deux plans de suite = une seule).
  Avant tout rendu : `work/.venv/bin/python "client Rayan/diag renov /outils/coupes_animations.py" "client Rayan/diag renov /pubs/pNN"` -> 0 cas.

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
