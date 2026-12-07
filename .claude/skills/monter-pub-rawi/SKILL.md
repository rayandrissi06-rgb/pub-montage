---
name: monter-pub-rawi
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) pour l'agence Rawi (Zamed) et son client Mustafa Khamash / Kart Group (architecte d'intérieur de luxe à Dubaï) — voix off anglaise générée (Epidemic Sound Voices), images tirées de ses réels Instagram et de ses photos de projets, style « luxe, prestige, très haut de gamme, jamais bling-bling » repris de ses comptes (typographie fine, signature Kart, lents mouvements, étalonnage chaud et naturel) — avec toute la méthode Signé / webserve (mot pour mot, contrôles, plusieurs musiques, export vérifié). À utiliser dès que l'utilisateur dit « monte la pub Rawi / Kart / Mustafa N », « pub Zamed », « passe à la pub Rawi suivante », « refais le rendu Rawi », « change la musique de la pub Rawi N », « génère la voix » pour ce client, ou demande une retouche sur une pub Rawi.
---

# Monter une pub Rawi / Kart Group

## 0. Le client et l'enjeu
- Agence **Rawi** (contact : Zamed). Client final : **Mustafa Khamash**, architecte d'intérieur émirati, fondateur et directeur de
  la création de **Kart Group** (Dubaï), l'un des plus grands architectes de Dubaï. Contrat de 10 000 € pour l'agence.
- **Plusieurs monteurs payés avant nous ont été refusés** : le client a jugé leur travail pas assez qualitatif. Chaque vidéo passe
  par sa validation. On commence par une seule pub, parfaite.
- **Le brief (utilisateur, 2026-10-16) : « ça doit évoquer le luxe, le prestige, le très haut de gamme — professionnel, luxueux,
  très premium. Pas bling-bling. »** C'est ce qui manquait aux autres montages. Chaque choix (plan, typo, son, rythme) se juge
  à cette aune : retenue, élégance, matière, air.
- Pas de présentateur filmé : **voix off** (anglais) sur des images de ses projets. Autorisation de réutiliser les images de ses
  réels Instagram et d'en copier le style.

## 1. Ce qui fait foi
1. **Ses réels et ses photos** — analyse et catalogue dans **`Zhamed rawy/analyse/style_reference.md`** (à relire avant chaque pub).
2. Les retours de l'utilisateur (`Zhamed rawy/suivi.md` et la mémoire du projet).
3. Les scripts : `Zhamed rawy/Script/*.md` (en anglais). **Ne rien ajouter qui ne soit pas dans le script** (aucun chiffre,
   aucune affirmation, aucun prix, aucun client cité en plus).
4. La **méthode** des deux autres clients, qui s'applique ici (l'utilisateur : « on réutilise les techniques, les conseils, les
   erreurs déjà corrigées ; seul le style de montage change ») : relire `monter-pub-signe` (sections 2, 6, 8, 9, 10, 11) et
   `monter-video-webserve` (sections 3, 3 bis, 4 pour les plans de coupe, 5). Ce qui ne s'applique pas : tout ce qui concerne un
   présentateur filmé (prises, regard caméra, lèvres, voix de l'équipe) et l'habillage Signé (icônes, cartes, billets, tampons).

## 2. Rangement (« ordonné, un dossier par client, rien de mélangé »)
```
Zhamed rawy/
  Script/               scripts (anglais)                    Vidéo Insta /kart_group/, mustafa_khamash_/   réels téléchargés
  kart group /          photos et vidéos fournies (jamais modifiées) + logos
  analyse/              style_reference.md, ref/index.txt (K01… M01… ↔ fichiers), planches/, coupes/
  voix/                 brief_voix.md, voix générées (une par essai), voix retenue
  musique/              musiques Epidemic téléchargées pour ce client
  pubs/pNN_<sujet>/     une pub = plan.py, edl.json, words.json, word_fixes.json, assets/, build/, renders/
  exports/pNN_<sujet>/  MP4 livrés (une version par musique) ; supprimer les versions refusées
  outils/               scripts propres au client (téléchargement Insta, analyse des réels, planches photos)
  kit_rawi/             moteur du style Kart (bake, compose_rawi, looks, mots_script, export_rawi, polices Cormorant)
  travail/              fichiers intermédiaires (transcriptions, images de contrôle…)
  suivi.md              état de chaque pub, décisions, écarts au script, retours
```
Python avec dépendances : `work/.venv/bin/python` (depuis la racine du projet ; le `python3` système n'a ni numpy ni Whisper).
Les outils partagés de `kit/` se règlent par variables d'environnement (`KIT_WORK=Zhamed\ rawy/travail` …) plutôt que d'être copiés.
**Aucun sous-agent** sur ce projet (l'utilisateur a retiré son autorisation) : tout faire soi-même.

## 3. Règles héritées de Signé et webserve (non négociables)
**RÈGLE TOUS CLIENTS (2026-10-19) : ne jamais couper une phrase.** Un morceau gardé commence au début d'une phrase et finit à sa fin (regarder ce qui précède et ce qui suit dans le rush) : pas de début retiré, pas d'aparté retiré au milieu, pas de fin coupée, même dite tout bas. Une phrase trop longue ou inutile se retire EN ENTIER. À l'intérieur d'une phrase, on ne retire que les silences, les reprises / faux départs et les mots parasites. (Vidéo webserve 14 : « à 1:02 tu as coupé la phrase de Ryan… retiens ça dans les règles pour tout, de ne pas couper les phrases ».)

- **Mot pour mot** : les sous-titres disent exactement ce que dit la voix. Corrections uniquement par `word_fixes.json`.
  Jamais d'`initial_prompt` à Whisper. Transcrire avec le grand modèle (`mlx-community/whisper-large-v3-mlx`).
- **Relecture de la voix** : aucune reprise, aucun mot rogné, aucune syllabe avalée, aucun bruit (`webserve/kit_ws/reprises.py`
  et `morceaux.py` sur la voix finale ; chaque alerte vérifiée sur un extrait isolé et notée dans `build/relecture.txt`).
- **RÈGLE TOUS CLIENTS (2026-10-19, après une reprise laissée dans la pub Diagonales 04) : `work/.venv/bin/python kit/reprises_fines.py <voix montée.wav>` avant tout rendu** — chaque bout entre deux micro-pauses (≥ 70 ms) est transcrit seul et comparé au suivant ; Whisper efface les répétitions (« si vous avez… si vous avez un projet » passait pour une seule phrase). Vérifier chaque alerte en contexte, corriger la coupe, refaire la suite.
- **Rien de trop bref** : un texte reste affiché assez longtemps pour être lu (un carton ≥ 1,2 s plein, un sous-titre ≥ 0,8 s) ;
  `kit/audit.py`. Pas de **saut d'image** : aucun plan de moins de 1 s (sauf effet voulu).
- **Aucun élément parasite** à l'écran ; regarder les planches, dont le tout début (0,3 s et 1,5 s).
- **Zones Instagram / Meta** : rien d'important au-dessus de y = 270 ni en dessous de y = 1540 (1080×1920), ni à moins de 90 px
  des bords.
- **Vrais logos uniquement** (`kart group /Kart Group - Logo/`), jamais redessinés ; **jamais le logo d'une autre marque**
  (fournisseurs, salons, DIFC, Museum of the Future, IDDO…), jamais d'écran de téléphone lisible.
- **Pas le même plan deux fois dans une pub** (catalogue + contrôle des doublons à la webserve) ; chaque plan illustre la phrase.
- **Plusieurs musiques** (3-4 versions) : Claude ne peut pas écouter, l'utilisateur choisit. Temps fort de la musique sur la
  phrase qui bascule. La voix reste toujours le son le plus fort.
- **Export vérifié** : −14 LUFS, crête ≤ −1 dBFS ; refuser un rendu sans sous-titres ; **regarder le fichier exporté lui-même**
  (planche d'une image par seconde), pas seulement les aperçus. Retouche = `v2`, supprimer les exports remplacés.
- **Un défaut trouvé dans le moteur se corrige dans le moteur**, puis toutes les pubs qui l'utilisent sont refaites.
- Livraison en français simple : où sont les fichiers, les versions musicales, **tout écart au script**, ce qui n'a pas pu être fait.
- Juste milieu temps / perfection (webserve, 2026-10-16) : une relecture sérieuse avant le premier rendu, pas de re-scan infini.

## 3 bis. Retours de l'utilisateur sur la pub 01 v1 (2026-10-17) — valent pour toutes les pubs
- **Vidéo d'abord, peu de photos** (les vidéos des assets `kart group /` en 4K / 1080p, puis les réels) ; une photo seulement si aucune
  vidéo ne dit la phrase, ou sous un carton (image floutée). v2 : 34 plans vidéo sur 45.
- **Pas « que lui »** : Mustafa à l'ouverture et quand la phrase parle de lui (≈ 1 plan sur 5) ; le reste = ses projets, ses matières.
- **Chaque plan illustre SA phrase** (refusé : une chaise sur « two decades of experience ») : « experience » = l'atelier qui fabrique,
  « planning a project » = les dessins, « whether it could be a fit » = le choix des échantillons, « government » = salle du conseil…
- **Aucune bande noire** (le cadre paysage sur fond noir est refusé) : plein cadre vertical toujours.
- **Un peu plus dynamique, pas beaucoup** : 1,5 à 2 s par plan (≈ 45 plans pour 87 s), coupes franches, fondus seulement entre les
  grandes parties ; mouvement lent un peu plus marqué (photo 1,00 → 1,08, vidéo 1,00 → 1,05). La voix ne s'accélère pas.
- Contrôle de cohérence à l'aperçu : panneaux de chantier couverts de logos (K18 ≈ 13 s), salle de formation pleine de chaises sur
  « a limited number of clients », logo « Kart » incrusté dans un réel (K16 avant 5 s), portraits de dirigeants (porte du DIFC derrière
  la sculpture M07) : à écarter.

## 4. Le style Kart (mesuré sur ses réels — `analyse/style_reference.md`)
- **Image** : plein cadre 1080×1920, étalonnage **chaud et naturel**, contraste doux, noirs à peine relevés, peau juste ; tous les
  plans raccordés en couleur. Jamais saturé, jamais « HDR », jamais teal/orange appuyé. Grain très léger possible.
- **Rythme posé** : 1,5 à 3 s par plan, coupes sur les fins de phrase ou les temps de la musique ; **lents mouvements** sur chaque
  plan (travelling avant 1,00 → 1,06, panoramique doux sur les photos HD) ; fondus enchaînés courts entre deux univers.
- **Matières et lumière** : gros plans de noyer, travertin, laiton, velours, calligraphie, mains d'artisan ; intérieurs livrés
  impeccables ; Mustafa lui-même (portraits HD d'Al Maktoum Archives, chantiers, plans à la main).
- **Typographie** : grands titres en serif fine très contrastée (type Didone / Cormorant), petites étiquettes en capitales
  sans-serif fines très espacées, filet fin ; blanc (ou noir sur fond clair) ; entrée en fondu + léger glissement, jamais de
  rebond. Polices libres de droits, en local.
- **Sous-titres** élégants (Meta se regarde sans le son) : petite taille, blanc, ombre douce, une ligne de 3 à 6 mots, fondu
  court, sous le centre de l'image ; pas de mot par mot qui saute, pas d'italique jaune, pas d'emoji.
- **Cartons « FEATURED PROJECT »** pour les mots forts (nom, Prime Minister's Office, Venise, Zaha Hadid, Philippe Starck,
  « 3 slots ») : étiquette espacée + filet + titre serif, sur image floutée et assombrie.
- **Fin** : signature / logo Kart sur fond sobre + appel « APPLY BELOW » en capitales espacées (pas de bouton qui se fait cliquer).
- **Sons** : très peu — un souffle doux sur un carton, une note grave sur « This is not for everyone ». Musique élégante (piano,
  cordes, ambient cinématographique, éventuellement deep house très sobre), jamais trap / hype / EDM / « argent ».
- **Interdits** (bling ou cheap) : icônes au trait, compteurs, billets, tampons, secousses, zooms « punch », flashs blancs forts,
  emojis, texte en couleur vive, transitions « glitch » ou kinetic à grosses lettres (le réel K20 de 2020 est daté).

## 5. La voix (Epidemic Sound Voices)
> **DÉPASSÉ DEPUIS LE 2026-11-05 — PLUS AUCUNE VOIX IA, TOUS PROJETS** : l'utilisateur enregistre lui-même les voix off. Ne plus
> générer de voix ; préparer le texte à lire, attendre ses fichiers et les monter avec la chaîne des voix enregistrées (reprises à
> couper, fins de mots, doublons). Ce qui suit ne sert qu'à comprendre les pubs déjà livrées.
- La génération de voix **n'est pas dans le connecteur Epidemic de l'annuaire claude.ai** (celui-ci ne fait que musiques et
  bruitages). Elle passe par le serveur MCP ajouté en **connecteur personnalisé** :
  `https://www.epidemicsound.com/a/mcp-service/mcp` (claude.ai → Réglages → Connecteurs → Ajouter un connecteur personnalisé),
  puis une **nouvelle session** (les outils n'apparaissent qu'au démarrage). Jamais de clé API (401 par le passé ; ne jamais lire
  ni afficher de clé).
- Brief, texte découpé (≤ 1 000 caractères par génération), prononciations et contrôles : **`Zhamed rawy/voix/brief_voix.md`**.
  Fournisseur ElevenLabs (meilleur modèle), vitesse 0,9-0,95×, plusieurs essais par passage ; l'utilisateur écoute et choisit.
- Contrôles obligatoires : Whisper large-v3 mot à mot contre le script (« Khamash » ≠ « Hamas » ; « Kart » écrit avec un K),
  niveau et timbre identiques entre passages, respirations de 0,3 à 0,5 s (≈ 0,8 s avant « This is not for everyone »).
- Outils (2026-10-16) : `outils/voix_controle.py <texte> <voix…>` (transcription, écarts, débit, niveau) puis
  `outils/voix_respirations.py <voix.mp3> <texte> <sortie.wav>` (coupe aux vrais silences, transcrit chaque morceau seul,
  aligne sur le script, règle les respirations, efface les micro-clics, -16 LUFS, écrit `*.relecture.txt`).
- Constats (2026-10-16) : le connecteur ne laisse choisir ni le fournisseur ni le modèle ; le texte complet passe en une
  génération ; **le réglage de vitesse ne change pas le débit** ; Edward, Benjamin = voix retenues ; Marie et une prise d'Edward
  entendues « Hamas » une fois isolées → écartées. **Ne jamais écarter une prise sur la transcription du fichier entier** :
  Whisper y invente des mots (« Thank you », mot doublé) ; revérifier sur l'extrait isolé.

## 6. Chaîne (moteur `Zhamed rawy/kit_rawi/`, construit à la pub 01 — modèle : `pubs/p01_meet_mustafa/plan.py`)
```bash
R="Zhamed rawy"; P="$R/pubs/pNN_sujet"                       # tout se lance depuis la racine du projet
# 1. voix retenue -> assets/voice.wav (48 kHz, 16 bits, dé-esseur léger, -16 LUFS ; pas de traitement « radio »)
ffmpeg -i "$R/voix/a_ecouter/<voix>.wav" -af "highpass=f=50,deesser=i=0.25:m=0.5:f=0.5,aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=8:linear=true" -ac 1 -ar 48000 -c:a pcm_s16le "$P/assets/voice.wav"
# 2. mots = TEXTE DU SCRIPT + temps de la voix (Whisper ne sert qu'aux temps) -> words.json ; liste « indice:mot@temps » par phrase
work/.venv/bin/python "$R/kit_rawi/mots_script.py" "$P" <voix.wav> "$R/voix/essais/complet.txt" [<voix>.words.json]
# 3. plan.py (plans, cartons, sous-titres, sons, VERSIONS) -> edl.json, index.html, mix_<version>.wav
work/.venv/bin/python "$P/plan.py"
# 4. aperçu de CHAQUE plan (début / milieu / fin, cadre exact) AVANT de fabriquer -> build/apercu.jpg : le regarder
work/.venv/bin/python "$R/kit_rawi/bake.py" "$P" --apercu
# 5. bande image -> assets/cam.mp4 (~8 min pour 87 s)
work/.venv/bin/python "$R/kit_rawi/bake.py" "$P"
# 6. contrôles + planches + rendu + export
cd "$P" && npx --yes hyperframes@0.6.81 lint            # 0 erreur, 0 avertissement
HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 snapshot --describe false --at 0.5,1.5,…   # 24 instants au plus par appel
cp assets/mix_A_x.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 nohup npx --yes hyperframes@0.6.81 render . -q high -f 30 -o renders/pNN_v1.mp4 > renders/render.log 2>&1 &
cd ../../.. && work/.venv/bin/python "$R/kit_rawi/export_rawi.py" "$P" renders/pNN_v1.mp4 Rawi_PNN_<Sujet>_v1      # puis REGARDER build/planche_export.jpg
```
- **Changer de voix** = étapes 1-2 avec l'autre voix, puis 3 à 6 : tous les instants du plan viennent des mots (`t(i)`, `cut(i)`),
  et les numéros de mots sont ceux du script (identiques pour toute voix). Recontrôler l'aperçu : des plans de réels peuvent devenir
  trop longs (bake.py le signale : « déborde du plan d'origine »).
- **`bake.py`** : photo ou extrait de réel par plan, `c0`/`c1` = (cx, cy, zoom) au début / à la fin (lent mouvement en virgule
  flottante, sans saccade), `layout="frame"` = photo paysage en cadre sur fond noir (Dar Mira : 1536 px, trop petit pour un plein
  cadre vertical net), `x` = fondu enchaîné centré sur la coupe, `seg` = début / fin du plan d'origine dans le réel (garde-fou),
  voiles (flou + assombrissement) sous les cartons ; étalonnage `looks.py` par famille (photo, bw, reel, render), compensation du
  rendu HyperFrames et grain. Les coupes des réels se mesurent image par image (écart d'image moyen > 6) : la détection automatique
  d'`analyse/coupes/` rate les fondus et les panoramiques rapides ; garder 2-3 images de marge.
- **`compose_rawi.py`** : `c.say(i0, i1)` sous-titre (Cormorant 54 px, y ≈ 1352-1420) ; `c.card(t0, t1, label, title, lines,
  sub, label_after, t_label, veil, italic)` carton ; `c.logo(...)` vrai logo Kart (un fichier par apparition) ; `c.end(...)` carton de
  fin ; `c.sfx(...)`, `c.music`, `c.mix_versions(VERSIONS)` hérités de Signé. Alertes : sous-titre < 0,8 s, sous-titre sous un carton,
  élément visible avant son animation, `tl.call`.
- **`export_rawi.py`** : refuse sans relecture de la voix, sans sous-titres ou cartons visibles dans le rendu ; -14 LUFS, crête ≤ -1.
- Musique : temps fort sur la phrase qui bascule (pub 01 : « The objective », juste après « This is not for everyone », dit dans
  une coupure filtrée) ; `kit/music_fit.py <pub> <temps fort> … --target 16 --peaks 12` (voix off très claire) ; 4 versions.

## 7. Pièges déjà repérés
| Piège | Parade |
|---|---|
| Instagram exige une connexion ; gallery-dl 1.32.16 cassé (requête GraphQL refusée) ; trop d'essais → 429 | l'utilisateur télécharge avec une extension (MassDownloader) ; ranger par compte dans `Vidéo Insta /`, noms `<id>_<compte>.mp4`, doublons vérifiés au md5 |
| Réels en 720×1280 : flous une fois agrandis | photos HD des dossiers fournis pour les plans phares ; demander au client les originaux des réels clés |
| Texte incrusté dans les réels (titres, « KART GROUP », url, citations, sous-titres arabes) | choisir les passages propres ou recadrer ; voir le catalogue |
| Image des dirigeants (buste et portraits de Cheikh Mohamed ben Zayed, portraits sur la porte du DIFC, livres d'Al Maktoum Archives) | à éviter dans une pub (usage commercial réglementé aux Émirats) |
| Logos de tiers (Fine Edge, IDDO, DIFC, panneaux de chantier) | écarter le plan ou recadrer |
| Whisper : « Mustafa Hamas », « Cart Group » | `word_fixes.json` ; et faire vérifier la prononciation à l'oreille |
| Voix « Dwight » (Epidemic) : non retenue par l'utilisateur | brief de voix ; plusieurs essais ; l'utilisateur choisit |
| Quel plan montre vraiment le « Prime Minister's Office » ? (K18 : « The Executive Office », Emirates Towers ; K24/K25 : bureaux gouvernementaux) | l'utilisateur ne sait pas (2026-10-17) : « mets des deux » → carton « Prime Minister's Office » sur K18, puis K25 sur « government institutions » ; jamais de légende qui attribue un projet précis à une image |
| Fin de réel avec signature « Kart » en fondu (K24 dès 35,07 s), panoramique rapide au début d'un plan (K03 5,67-6,87) | aperçu de chaque plan ; coupes mesurées image par image ; `seg` dans le plan |
| Même fichier image deux fois dans la composition : avertissement du lint (« duplicate media ») | un fichier par apparition (fait par `compose_rawi.logo`) |
| Portraits de dirigeants dans le décor (Al Maktoum : cadre et livre « MY STORY » derrière Mustafa sur DSC_0064, livres sur DSC_0183, 0255, droite de 0078/0079) — vus seulement sur les planches HyperFrames de la pub 01, après la 1re fabrication | regarder chaque photo **en grand** (étagères, tables, murs) avant de la mettre dans le plan ; recadrer, remplacer, ou seulement sous un voile de carton |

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
