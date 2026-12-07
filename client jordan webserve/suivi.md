# Suivi — Jordan (client de webserve)

## Le tournage (rush/, reçu le 2026-10-19)
Session unique de 1 h 08 (11/10/2026), enregistrée par une régie multicaméra (type ATEM ISO) — toutes les pistes partent du même instant :
| Fichier | Contenu |
|---|---|
| `1_CAMERA 1.mp4` | caméra de FACE (plan taille, micro devant lui, bureau en bois, applique ronde) — 1920×1080 couché, 25 i/s |
| `3_CAMERA 3.mp4` | caméra de TROIS-QUARTS (plus large, de profil gauche) — même format |
| `Default_2021-05-12_1.mp4` | le programme mixé par la régie (inutile : on fait notre propre réalisation) |
| `1_COMBO-1.wav` | **le micro de Jordan** (48 kHz, 24 bits) = la voix utilisée |
| `2_COMBO-2.wav` | la même voix repiquée, ~7 dB plus bas (secours) |
| `DSC01584-593.JPG` | 10 photos de lui dans le décor (avec / sans lunettes) : pour des miniatures, pas utilisées dans les vidéos |

- Les caméras sont **tournées de 90°** (filmé pour la verticale) : `transpose=2` redonne du 1080×1920 natif, plein cadre.
- Son des caméras = programme de la régie, retardé de 120 ms (3 images) sur le micro : la régie compensait le retard de l'image.
  Mesure sur les lèvres : le micro est bien en avance sur l'image -> micro retardé de 120 ms (`travail/calage.json`).
- Une seule voix sur toute la session (monologue face caméra) ; il lit ses textes sur un ordinateur posé à sa droite : entre deux
  prises, il regarde l'écran (ces moments ne sont jamais montés).
- Transcription complète (Whisper large-v3, passage par passage) : `travail/tr/session_large.json`, lisible dans
  `travail/derush/session.txt` (`outils/lire_session.py`).

## Ce que contient la session
Jordan est **coach e-commerce** (« plus de 8 ans d'e-commerce, plusieurs millions d'euros de chiffre d'affaires, deux marques à
succès ») : il tourne des **scripts de publicité** (Meta) qui finissent tous par « réserve un appel (via le lien) ». Chaque script a
plusieurs accroches enregistrées, des phrases reprises plusieurs fois (« je refais », « je recommence ») ; on garde la dernière bonne
prise de chaque phrase.

| Script | Plage | Angle | Accroches tournées |
|---|---|---|---|
| 1 | 1:33 - 9:08 | le plan « par où commencer quand tu pars de zéro » (3 choses : produit, boutique, clients) | « Ce que tu vois là, c'est le plan… » ; « Si je devais lancer ma première boutique aujourd'hui… » ; « Tu ne sais pas quoi vendre… » ; « Plus de 8 ans d'expérience… ces trois étapes » ; « J'ai généré plusieurs millions… » |
| 2 | 9:28 - 16:44 | les doutes du débutant -> un plan pour avancer, « Imagine savoir à quoi consacrer ta prochaine soirée… » | « J'ai généré plusieurs millions… » ; « Si je devais lancer… » ; « Ce que tu vois là… à ton tour » |
| 3 | 16:58 - 24:00 | objections (« je travaille toute la semaine… ») -> l'histoire d'un client commercial passé à 5 000 €/mois en 5 mois | 4 objections différentes |
| 4 | 24:26 - 31:15 | « le marché est saturé » -> preuves (Théo, Matisse), « donner une raison d'acheter chez toi » | 5 objections différentes |
| 5 | 32:13 - 38:16 | la méfiance envers l'« argent facile » -> « demande-moi des preuves » | « Tu te méfies… » ; « Allez, encore une personne qui va me dire… » ; « Si on t'a présenté l'e-commerce comme de l'argent facile… » ; « Une boutique créée en quelques clics… » |
| 6 | 38:55 - 43:18 | le salarié qui rêve d'un projet à lui (« On est dimanche soir… ») | « On est dimanche soir… » ; « Combien de fois tu es rentré du boulot… » ; « Tu passes tes journées à travailler pour une entreprise… » ; « Cette année je change quelque chose… » |
| CEE | 45:40 - 67:14 | **autre offre** : 10 pubs complètes au vouvoiement pour une agence d'acquisition qui remplit l'agenda d'installateurs RGE / primes CEE (« Thomas, premier devis signé en 48 heures ; Julien, des rendez-vous qualifiés chaque matin ; Sofiane vient de nous rejoindre… plus que 4 places ce mois-ci, cliquez sur En savoir plus ») ; il numérote ses accroches (« hook 7 », « hook 9 ») | montées dans le même format (`videos/cee_commun.py`), exports `pubs_cee_installateurs_rge/` — à confirmer : même client ? |

## Format choisi (2026-10-20)
Le tournage est fait pour des **pubs Meta verticales** (face caméra, deux angles, accroches multiples, appel « réserve un appel ») :
- **plein cadre 1080×1920** (le cadre vertical natif et le décor « podcast » sont l'atout du tournage ; pas de bande 4:3 sur noir :
  ce style « Tate Alarm » est celui du compte de Reis, pas un format de pub) ;
- **réalisation à deux caméras** (`kit_jordan/realisation.py`) : face, face serrée (×1,24 ancré sur le visage), trois-quarts (×1,1) ;
  chaque raccord du montage tombe sur un changement d'angle (aucun saut d'image), changements aux respirations toutes les 2-4 s ;
  l'accroche s'ouvre de face serrée, l'appel final est de face (règle Signé : bouton face caméra) ;
- **sous-titres par groupes de 2-3 mots** (Inter ExtraBold blanc, ombre, sur le torse y≈1265, au-dessus de l'interface Meta), découpés
  phrase par phrase (jamais un petit mot en fin de groupe, nombre et mots-clés jamais séparés) ; mots forts en jaune ;
  **« RÉSERVE UN APPEL » en gros et en jaune** (règle de Reis : le mot-clé du CTA en gros et d'une autre couleur) ;
- étalonnage léger « entre standard et naturel » (`kit_jordan/etalonnage.py`) + compensation du rendu webserve ; **aucune marque** ;
- son : micro de Jordan recalé (+120 ms), traitement voix du kit, −14 LUFS ; musique ≈ 12,5 dB sous la voix, entrée de la rythmique
  sur le début du corps (juste après l'accroche) ; un seul bruitage (souffle au passage accroche -> corps).
- **une vidéo par accroche** (le corps est le même) : 22 pubs e-commerce. Musique : 4 versions sur la 1re accroche des scripts 1
  (« valeur ») et 3 (« histoire ») pour choisir ; les autres sortent avec la 1re musique de leur groupe (changer de musique = remonter
  le son, sans refaire l'image).

## Dérush des scripts e-commerce (dernière bonne prise de chaque phrase ; chaque morceau = un passage entier isolé par du silence)
Fichiers : `videos/sNN_commun.py` (accroches et corps, temps du micro), `videos/sNN_corps.py` (mots-clés, appel), `videos/variantes.txt`.
- Script 1 : accroches A « Si je devais lancer ma première boutique… », B « Tu ne sais pas quoi vendre… », C « Plus de 8 ans
  d'expérience… ces trois étapes », D « J'ai généré plusieurs millions… ». Écartées : « Ce que tu vois là, c'est le plan… » (elle
  montre un document qu'on n'a pas — à refaire si on nous donne l'image du plan), « J'ai créé deux marques… » (inachevée).
- Script 2 : accroches A « J'ai généré plusieurs millions… », B « Si je devais lancer… comment je m'y prendrais » ; corps avec la
  5e et dernière prise de « Imagine savoir à quoi consacrer ta prochaine soirée… ». Écartée : « Ce que tu vois là… » (même raison).
- Script 3 : 4 objections en accroche ; corps « Est-ce que tu crois que c'était plus évident pour lui ? » -> le commercial ->
  « En 5 mois… plus de 5000 euros par mois net » -> « Ce qui l'a débloqué… » (prise qui suit le juron, jamais monté) -> appel.
- Script 4 : 4 accroches (« marché saturé », « trop tard », « une place pour toi », « impossible ») ; corps : concurrence, ses
  résultats, Théo (+10 000 € net en moins de 4 mois), Matisse, « une raison d'acheter chez toi », appel.
- Script 5 : 4 accroches sur l'« argent facile » ; corps : « créer une boutique c'est une chose… », « demande-moi des preuves »,
  « pas une promesse d'argent facile », appel « viens avec tes questions ».
- Script 6 : 4 accroches (dimanche soir, rentré du boulot, construire la tienne, « cette année je change ») ; corps de 64 s
  (le plus long : histoire et projection), appel.
- Jurons (« Putain ! », 22:31, 57:39, 60:16) : jamais dans une prise gardée.

## Livraison (2026-10-20) — `exports/scriptN_…/` et `exports/pubs_cee_installateurs_rge/`
32 vidéos : 22 pubs e-commerce (une par accroche) + 10 pubs CEE. 4 musiques sur Jordan_S01A, Jordan_S03A et Jordan_CEE01 (pour
choisir), la 1re musique du groupe sur les autres (Laughing to the Bank pour « valeur » et CEE, Always Beside pour les scripts 3 et 6).
Changer de musique = refaire la bande-son et l'export, sans rendu d'image.

### Défauts trouvés au contrôle et corrigés (aucun ne venait d'un retour client)
- **Reprises cachées** que Whisper (même large-v3, morceau seul) ET kit/reprises_fines.py laissaient passer — repérées par les mots
  « étirés » et le profil de niveau, confirmées bout par bout : script 4 « Et parmi… Et parmi les personnes » (les 4 versions ;
  s04a/b/c refaites), CEE 3 « Si votre activité… si votre activité repose », CEE 5 « Nous remplissons votre a… » et « Il reste 4
  places, cliquez sur ce… », CEE 9 « Nous générons vos prospects » ×2. On garde le 2e départ.
- **Jurons / apartés hors transcription** : CEE 1, la 3e prise de « Nous gérons… » finissait sur « rempli, putain ! » marmonné et la
  2e s'arrêtait sur « votre… » -> 1re prise ; CEE 2, aparté chuchoté « il faut que je le dise mieux, putain » -> 2e départ.
- **Fins trop sèches** (0,1 s après le dernier mot) -> 0,45 s (`outils/fin_respire.py`) ; les 12 premières vidéos ressorties avec.
- « s » initiaux raccourcis par les coupes à -50 dB (« Si tu veux… ») : les coupes partent désormais du son réel à -62 dB
  (`coupes.etendre`) ; les versions déjà préparées gardent un « s » un peu plus court (aucune syllabe perdue).
- Mots mal entendus corrigés à l'affichage : « Son doute » (Whisper : « Sans doute »), « deux marques à succès » (« assurées »),
  « Mathis » (« Matisse »), « on regarde ton projet » (« en regardant »), « c'en est une autre » (« ça n'est »), « Arrêtez »
  (« arrêtés »), « En savoir plus » (« En Savant Plus », « un savoir plus »).
- Gardé tel qu'il le dit : « Je n'ai jamais **écrit** de site » (s03b, les deux prises), « ceux qui réussissent **à un** e-commerce »
  (s03d), « on t'a pas tout dit » (s05c).

### À confirmer avec l'utilisateur
- Les pubs CEE / RGE sont-elles bien pour Jordan (ou un autre client de webserve) ?
- « Mathis : plus de 300 000 euros par mois en moins de 4 mois » (script 4) : c'est ce qu'il dit, chiffre fort — à valider.
- Accroches « Ce que tu vois là, c'est le plan… » (scripts 1 et 2) non montées : il faudrait l'image du plan.

## Changements communs à tous les montages (2026-10-20, faits depuis la session « valeur tablette », demandés par l'utilisateur)
- `kit_jordan/bake.py` : `*hw(...)` (kit/decodage.py) devant `-ss` — décodage matériel seulement pour les rushes 4K / 10 bits ;
  les caméras de Jordan (1080p 8 bits) restent décodées par le processeur (aucun gain mesuré, image identique).
- `outils/attendre_machine.sh` : délai max 45 min (au-delà : message et on continue) — un blocage sans fin a eu lieu ailleurs.
- Avant rendu : `kit/texte_attendu.py <vidéo> --attendu <script>` (voix entière vs texte attendu) ; doute -> `kit/spectre.py`.

### Livraison terminée (2026-10-21, 06:10)
41 fichiers dans `exports/` (7 pubs : 6 e-commerce + 1 CEE ; 32 versions ; S01A, S03A et CEE01 en 4 musiques) — tous à -14 LUFS,
crête ≤ -1 dBFS, fins à ≥ 0,45 s du dernier son. Contrôles passés sur chaque version : relecture des reprises, mots étirés,
coupes au vrai silence (`outils/controle_coupes.py`), sous-titres vus dans le rendu. CEE 5 : « Nous » (dit tout bas) remonté de 6 dB.
