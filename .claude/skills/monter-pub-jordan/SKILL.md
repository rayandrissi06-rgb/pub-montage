---
name: monter-pub-jordan
description: Monte les pubs Meta verticales de Jordan (coach e-commerce, client de l'agence webserve) à partir de sa session multicaméra (2 caméras filmées couchées pour la verticale + micro séparé) — dérush des scripts et de leurs accroches, une vidéo par accroche, réalisation automatique à deux caméras (chaque raccord = changement d'angle), sous-titres par groupes de 2-3 mots avec mots forts en jaune et « RÉSERVE UN APPEL » en gros, musiques hip-hop posé / storytelling, export vérifié à -14 LUFS. Aussi les pubs CEE / installateurs RGE tournées dans la même session. À utiliser dès que l'utilisateur dit « monte les pubs Jordan », « refais la pub Jordan N », « change la musique de la pub Jordan », « nouveau tournage de Jordan », « pub CEE », ou demande une retouche sur une vidéo du dossier « client jordan webserve ».
---

# Monter une pub de Jordan

Client : **Jordan**, coach e-commerce (« plus de 8 ans d'e-commerce, plusieurs millions d'euros de CA, deux marques »), client de
l'agence **webserve** (Reis). L'utilisateur (Timéo) a reçu les rushes sans explication. Toute la méthode des autres clients s'applique
(lire `monter-video-webserve` sections 3 bis et 3 ter, `monter-pub-signe` sections 2 et 11) ; seul le format change.

## 1. Le tournage (lire `client jordan webserve/suivi.md` d'abord)
- Régie multicaméra type ATEM ISO, une seule horloge : `rush/1_CAMERA 1.mp4` (face), `rush/3_CAMERA 3.mp4` (trois-quarts),
  1920×1080 **couchées** (25 i/s) -> `transpose=2` = 1080×1920 natif ; `Default…mp4` = programme de la régie (inutile) ;
  `1_COMBO-1.wav` = **la voix** (micro 48 kHz 24 bits) ; `2_COMBO-2.wav` = même voix repiquée -7 dB.
- Son des caméras = micro + 120 ms (retard de la régie pour l'image) : la voix utilisée est le micro **retardé de 0,12 s**
  (`travail/voix/micro_cale.wav` 48 kHz ; `travail/audio/micro_cale.wav` 16 kHz pour le resserrage ; `travail/calage.json`).
- Transcription de la session : `travail/tr/session_large.json` (passage par passage, large-v3), lisible dans `travail/derush/session.txt`.
- Il lit ses textes entre les prises (regard sur l'ordinateur) mais dit chaque prise face caméra : contrôle `outils/planche_prises.py`.

## 2. Format (choisi le 2026-10-20 : « le montage le plus approprié au format »)
- Pubs Meta **plein cadre vertical** (pas la bande 4:3 « Tate Alarm » de Reis : c'est le style de son compte, pas un format de pub).
- **Réalisation à deux caméras** `kit_jordan/realisation.py` : F (face ×1,0), T (face serrée ×1,24 ancrée sur le visage), C (trois-quarts
  ×1,1) ; chaque raccord du montage = changement d'angle (jamais de saut d'image) ; changements aux respirations (détectées dans la voix
  montée) toutes les 2-4 s ; accroche ouverte en T, appel final de face (F/T).
- **Sous-titres** `kit_jordan/compose_jordan.py` : groupes de 2-3 mots (≤ 21 caractères), découpage optimal phrase par phrase (jamais un
  petit mot en fin de groupe, nombre et mots-clés jamais séparés), Inter ExtraBold 62 px blanc + ombre, y = 1265 (torse, au-dessus de
  l'interface Meta), page entière d'un bloc ; mots forts en jaune (#FFC83D) ; **CTA « RÉSERVE UN APPEL » / « EN SAVOIR PLUS » en gros et
  en jaune** (règle de Reis).
- Étalonnage `kit_jordan/etalonnage.py` (« entre standard et naturel » + compensation du rendu webserve) ; aucune marque à l'écran.
- Musique ≈ 12,5 dB sous la voix, **entrée de la rythmique sur le début du corps** (juste après l'accroche) ; un souffle au passage.
  Valeur : `MUSIQUES_VALEUR` (Laughing to the Bank, Last Minute Study — validé Reis —, Blackberry, Leash) ; histoire (scripts 3 et 6) :
  `MUSIQUES_HISTOIRE` (Always Beside et Exile — validés Reis —, Laughing to the Bank, Last Minute Study) — `kit_jordan/plan_pub.py`.
- **Une vidéo par accroche** (même corps) ; 4 musiques sur la 1re accroche de chaque groupe, la 1re musique sur les autres
  (changer de musique = refaire la bande-son + export, sans rendu d'image).

## 3. Fichiers et chaîne
```
client jordan webserve/
  videos/sNN_commun.py   ACCROCHES {lettre: (t0, t1, texte)} + CORPS [(t0, t1, texte)] (temps du MICRO BRUT, bornes réelles)
  videos/cee_commun.py   PUBS {cNN: [morceaux]} (pubs CEE d'un seul tenant)
  videos/sNN_corps.py    CORPS_HL (mots-clés par texte : « une [boutique] » = seul le mot entre crochets) + CTA
  videos/variantes.txt   script, lettre, dossier de chaque vidéo
  videos/<dossier>/plan.py  3 lignes : monter(__file__, accroche_hl=…, corps_hl=…, cta=…, versions=…)
  kit_jordan/            sources, coupes (mesure, mkedl), variante, realisation, compose_jordan, plan_pub, bake, export_jordan, chaine
  outils/                transcrire_groupes, lire_session, planche_prises, synchro_levres, reentendre (réécoute ciblée ; son nom ne doit contenir aucun motif d’attendre_machine.sh, sinon interblocage), attendre_machine.sh
```
```bash
J="client jordan webserve"     # tout depuis la racine du projet
work/.venv/bin/python "$J/kit_jordan/chaine.py" preparer <dossier> …   # coupes, voix, mots large-v3, resserrage, reprises_fines -> build/prep.txt
#   RELIRE build/prep.txt : mots (word_fixes.json + make_words --no-transcribe), alertes de reprise vérifiées à l'écoute isolée
#   (outils/reentendre.py <vidéo> t0-t1) -> build/relecture.txt (export refusé sans)
work/.venv/bin/python "$J/kit_jordan/chaine.py" fabriquer <dossier> …  # plan, image, lint, rendu -w 2, export + planche du fichier livré
```
Variables posées par chaine.py : `KIT_WORK="$J/travail" KIT_RUSH="$J/rush" KIT_WHISPER=mlx-community/whisper-large-v3-mlx`.
Machine de 16 Go partagée avec d'autres sessions : chaine.py prend un verrou et attend `outils/attendre_machine.sh` avant chaque étape
lourde (Whisper, image, rendu). Ne jamais écrire `while pgrep -f "motif"` dans un `zsh -c` : il se reconnaît lui-même (boucle infinie).

## 4. Pièges rencontrés
| Piège | Parade |
|---|---|
| `grades.py` de kit_jordan masquait celui de webserve (import circulaire) | le module s'appelle `etalonnage.py` |
| vad.py (resserrage) lit du 16 bits : le micro 24 bits donnait du bruit | voix 48 kHz dans `travail/voix/`, copie 16 kHz dans `travail/audio/` |
| Sous-titres « LANCER MA / PREMIÈRE BOUTIQUE », dernier mot visible 0,1 s | découpage optimal (coûts) + page entière d'un bloc |
| Accroche de 7 s sur un seul plan (les mots de Whisper n'ont plus de trous après resserrage) | respirations lues dans la voix montée |
| Planche du fichier exporté : un sous-titre semblait en retard | la planche échantillonne entre deux images : vérifier image par image (crop y 1165-1365) avant de conclure |
| Accroche « Ce que tu vois là, c'est le plan… » | montre un document qu'on n'a pas : écartée (à monter si on reçoit l'image du plan) |
| Fausses alertes de reprise récurrentes du script 1 (« parce que | que », « situation | situation ») | vérifiées à l'écoute : un seul mot |
| Fin d'accroche prise trop tôt (versions C et D du script 1) : tighten.py coupe une pause DANS l'accroche, B[1] tombe au milieu | plan_pub retrouve la fin de l'accroche par edl_avant_resserrage.json + timemap |
| Interblocage : un outil qui attend le verrou alors que son nom contient un motif d'attendre_machine.sh (« ecoute », « mots.py ») | outils de réécoute nommés sans ces motifs (reentendre.py) |
| Mots-clés introuvables (« trois étapes » écrit « 3 étapes » par Whisper) : la fabrication s'arrête | écrire le mot-clé comme Whisper l'a écrit (voir build/prep.txt) |
| **Reprises cachées que ni Whisper ni reprises_fines ne voient** (CEE 5 : « Nous remplissons votre a… / Nous remplissons votre agenda » ; script 4 : « Et parmi… Et parmi les personnes » ; CEE 3 : « Si votre activité… si votre activité repose ») | signe : un mot « étiré » (> ~0,9 s jusqu'au suivant) dans words.json -> prep.txt les liste (MOTS ÉTIRÉS) ; écouter le profil de niveau (parole non transcrite) et chaque bout isolé (outils/reentendre.py) ; garder le 2e départ (option `debut_exact` / `exact` dans les morceaux si le creux fait < 0,12 s) |
| Aparté chuchoté sous -50 dB dans une prise (CEE 2 : « il faut que je le dise mieux, putain ») | lire la transcription de CHAQUE morceau (prep.txt) mot à mot ; jamais se fier au texte de la transcription d'ensemble |
| Fin sèche (0,1 s après la dernière syllabe) | outils/fin_respire.py (0,45 s, jamais sur une autre parole) — intégré à « preparer » |
| CEE 3 : trois départs (« Si votre activité… / …repose… / Si votre activité repose sur… ») ; un morceau démarrait au milieu du 3e « repose » | `outils/controle_coupes.py` (voix dans les 40 ms RETIRÉES à côté de chaque coupe ; intégré au rapport de préparation) ; lire les profils de niveau à 10 ms (un profil « max sur 50 ms » mal indexé m'a fait croire à un silence) |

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
