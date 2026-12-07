# Mathis Lepoutre — 3 pubs face caméra (studio podcast), cible : couvreurs

Reçu le 2026-11-04. ~~PRIORITAIRE~~ -> rang 3 depuis le soir du 04/11 (voir « Priorité » en bas) ; les étapes lourdes passent encore par
`outils/prioritaire.sh <commande>`, qui ne gèle plus rien : il démarre le gardien commun kit/priorites.py puis lance la commande.
Pour arrêter une étape prioritaire : tuer les processus ENFANTS seulement (`pkill -f "Python.*kit_mathis/chaine.py"`), jamais un
motif qui touche aussi prioritaire.sh ; si quelque chose reste gelé : `outils/degeler.sh`.

## Commande (vidéo Loom `ressource/Instructions pour monter trois publicités.mp4`, transcrite dans `notes/instructions.txt`)
- **3 pubs**, chacune avec la partie « proof » (témoignages clients) au milieu ; garder la bonne prise (il dit « la 2e » puis « la dernière »).
- Jouer avec les moments où il regarde l'autre caméra ; couper pour le rythme ; illustrer ses propos ; « même idée » que les pubs de Reis.
- Les scripts de réels de la fin ne se montent PAS ; la dernière reprise de la pub 2 (après les réels) est bonne.
- Pas montés non plus : la vidéo « Bonjour, c'est Mathis de l'agence Vector, vous avez réservé un appel… » (26:58 et 38:32).

## Rangement
```
Mathis lepoutre/
  ressource/   tel que reçu : Untitled CAM 1.mp4 (TROIS-QUARTS) / CAM 2.mp4 (FACE), 1920×1080 24 i/s, 2598 s, NON couchées ;
               Track1-Mic 1.wav (micro, crête -4,9 dB) ; ADS Podcast Studio/ : témoignages Steve (Toitures 84) et Lenny (Couvreur Pruvost) + logos
  notes/       instructions du Loom      broll/  plans Mixkit « Free » (licence vérifiée plan par plan) + planches des candidats
  kit_mathis/  copie adaptée de « agence avocats/kit_agence » : sources (fenêtre 9:16 recadrée, dérive du micro, TEMOINS), coupes,
               realisation (angles, témoignages), bake (plans caméra / témoignage en cadre / illustration), style_ref (accent ORANGE TUILE),
               preuve.py (montants, habillage des témoignages, courbe, bouton, fin), plan_pub.monter2 (regard caméra 1, illustrations, musiques)
  outils/      prioritaire.sh, degeler.sh, transcrire_groupes, lire_session, bouts, profil (niveau 10 ms), regard (caméra regardée),
               reentendre, controle_coupes, fins_rognees, …
  travail/     tr/session_large.json, derush/ (session.txt, bouts.txt), audio/ (micro16k = temps du dérush, micro_cale = temps caméra),
               voix/micro_cale.wav, temoins/ (steve.wav, lenny.wav au niveau de Mathis), regard.txt, calage.json, derive.json
  videos/      mathis_commun.py (DÉRUSH : PUBS p1-p3 + PREUVE), mathis_corps.py (corrections, mots en couleur, preuve), pN_…/plan.py
  musique/     4 musiques Epidemic (celles de l'agence)      exports/
```
Chaîne (racine) : `"Mathis lepoutre/outils/prioritaire.sh" work/.venv/bin/python "Mathis lepoutre/kit_mathis/chaine.py" preparer|fabriquer pN_…`

## Où sont les pubs dans la session
1 « Couvreur, soyons honnêtes » : 1er passage 0:18-5:00, **2e passage 20:07-24:13 (retenu)** ; « 3 places seulement, audit gratuit » pris au 1er (4:53).
2 « Votre carnet de devis est plein ? » : 1er passage 5:51-12:50, **dernière reprise 35:24-37:50 (retenue)**.
3 « Cette pub n'est pas pour les couvreurs qui débutent » : un seul passage 12:55-18:00.
Preuve : 18:08 (Lenny « 72 650 € » retenu), 25:30, 40:26 (Steve et Ménard retenus). Réels : 28:00-35:00, 41:29-42:50.

## Réglages propres à ce tournage
- **Dérive micro / caméras** : -44 ppm (+35 ms au début, -78 ms à la fin) -> micro_cale.wav = asetrate 48002 + 1541 échantillons
  (écart restant ≤ 8 ms) ; `sources.calage(t)` / `vers_micro(t)` (jamais un décalage fixe).
- **Prolongement des bords à -52 dB** (pas -62) : entre deux phrases le micro reste à -53/-60 dB ; à -62 chaque bord mordait 0,35 s
  sur le faux départ suivant (« jamais, et… et les mois creux »). Fins exactes posées sur le profil (`outils/profil.py`).
- Pas de `fin_respire` : il embarquait un souffle ; l'écran de fin tenu 1,1 s fait respirer la fin.
- Resserrage : KIT_VAD_DB -29 (fond -70, voix -28, crête -19,4).
- **Regard** (`outils/regard.py`, travail/regard.txt) : il regarde la caméra 1 sur « Publicité, appel, relance, organisation » et l'appel
  final (pub 1), « Je ne vous enverrai pas une liste de prospects » et l'appel final (pub 3), jamais dans la pub 2 -> plans caméra 1 là.
- Cadrage : zoom 1 = fenêtre 608×1080 (déjà serré), S ×1,25 visage à 0,44 ; titres remontés (y 160) ; étalonnage webserve + piqué.
- Témoignages : vidéo du client dans un cadre arrondi 800×1422 sur un fond flou d'elle-même, logo + prénom + entreprise au-dessus.

## Dérush : reprises cachées trouvées
- Pub 1 : « et les mois creux… / et les mois creux reviennent quand même » (2e départ) ; « Je ne vends pas de rêve… débutant, » puis
  il bute et reprend « je ne peux pas vous garantir… » (1427,54) ; accroche : 4e départ.
- Pub 2 : « c'est un problème de système. Sans méthode pour capter… » : 5e départ (2186) ; « Je ne vends pas du rêve » : 3e prise.
- Pub 3 : « Avant d'aller plus loin » redit ; « On libère 3 places unies » raté -> « 3 places disponibles par mois ».
- **Steve** : bornes posées sur le son réel et vérifiées par écoute isolée — le « S » de « Sur » dès ~12,0 ; « clients » finit à 14,86
  (après un creux : une coupe à 14,58 le mangeait, le contrôle du texte complet l'a attrapé) ; un seul « pour » (15,60) — la piste d'un
  « pour… pour » venait d'une fenêtre d'écoute partie dans la pause ; pauses de 0,75 et 0,95 s ramenées à ~0,2 s ; il dit « ramené »
  (entendu 4 fois sur 7). Sa vidéo est un selfie EN MIROIR (logo à l'envers) -> retournée (sources.MIROIR), d'où la réf. du logo jointe.
- Fausses alertes vérifiées (réécoute isolée, 2 fenêtres) : « on gère tout » (un seul « tout »), Lenny « vous voyez bien », « débutant, je ne peux pas ».

## Avancement
- 03:05 transcription ; 03:20 dérush fin ; 03:30-03:48 moteur adapté ; plans des 3 pubs écrits.
- 04:00-04:40 image de la pub 1 contrôlée en aperçus (corrigé : cadre des témoignages qui zoomait, Steve en miroir, sous-titre à cheval
  Steve/Mathis, police du bouton, carte « Chiffre d'affaires » sur deux lignes) ; bornes de Steve refaites -> 3 pubs re-préparées.
- Ressauts recollés : pub 2 « et la convertir », « ni la qualité des chantiers » ; pub 3 « lisez la suite », « et on en discute ».
- Alertes de reprise : toutes fausses après réécoute isolée (verdicts dans videos/pN_…/reprises_verifiees.json).
- 05:17-15:25 en pause (gardien : Diagonales puis avocats). 15:25-15:53 passes des coupes p1-p3 : 0 doublement, texte complet
  (écarts d'orthographe seulement) ; nouvelles alertes + « !! » réécoutés isolés : tous bons. Fin de la pub 2 reculée de 2 images
  (souffle à -50 dB). Plans corrigés : carte « Votre activité » de la pub 2 (finissait avant de commencer), titre « Pas de miracle »
  de la pub 3 (0,3 s), avertissements du lint (logo en double -> `_logo(…, "_t")`, sous-titre poussé avant la fin de son entrée).
- 16:00 pub 1 en fabrication (4 musiques) ; pubs 2-3 : image + aperçus (`outils/apercus.py`) avant leur rendu.
- 16:08 1er export de la pub 1 -> planche : page de sous-titres « entretien / Ménard couverture » (Steve + Mathis) : « Ménard » partait
  1 ms avant la fin du morceau de Steve -> `qui()` prend le milieu du mot. « 72 [650] » ne colorait que 650 -> « [72] [650] ».
  Aperçus p2 : la 1re ligne de « Votre activité » avait sauté (commentaire collé devant elle dans plan.py) -> remise.
- 16:30-16:41 **v1 livrées** (exports/pN_…/) : Pub1 en 4 musiques (Rico, SoftGlare, Pandemonium, Milestones — choix du client à venir),
  Pub2 et Pub3 en Rico ; -14 LUFS, planches des fichiers exportés relues. Pub2 : export d'abord refusé (reprises_fines à relancer sur la
  voix finale après la fin reculée : mêmes 2 alertes, fausses). Pub3 « sous-titres vus 11/12 » : l'échantillon manquant est « ORGANISATION »
  en orange (le contrôle ne compte que le blanc) — présent à l'image.
  Durées : 92,6 s / 90,4 s / 83,3 s.

## Priorité (2026-11-04, soir)
Nouvel ordre de l’utilisateur : avocats > Diagonales > **Mathis** > organique. `outils/prioritaire.sh` ne gèle plus rien (ancien : `prioritaire_ancien.sh`) ;
le gardien commun `kit/priorites.py` met en pause les étapes lourdes de Mathis quand les avocats ou Diagonales travaillent, et les relance ensuite
(journal `work/priorites.log`). Les passes de coupes p1-p3 lancées à 04:45 continuent (pid 69297), en pause tant qu’un projet au-dessus travaille.

## v2 (retours de l'utilisateur, 04/11 ~16:45)
1. **Coupes collées aux animations** (« le plan saute, puis l'animation », vrai sur tous les projets) : 17-26 cas par pub.
   `style_ref._cale_entree/_cale_sortie` (c.coupes posé dans monter2) : carte -> la coupe tombe sous le flou plein ; titre / bandeau ->
   pile sur la coupe. Détecteur `outils/coupes_animations.py` (0 cas après). Règle en mémoire pour tous les projets, sessions prévenues.
2. **Montants** : plus de carte sur le visage flouté ~6 s -> bandeau en haut sur Mathis net (`preuve.montant`, dégradé sombre, jamais
   sur le trois-quarts). Scènes floutées : 43 % -> 26 % (pub 1).
3. **Blancs un peu plus serrés** : `outils/resserrer_plus.py` (prise -> ~0,17 s, raccord -> ~0,20 s, pas de bout < 1,3 s ; il a d'abord
   tourné avec 1 s -> 2 ressauts recollés dans la pub 2). Pub 1 -1,4 s (dont « si… vous » à 1:16), pub 2 -2,4 s (dont un blanc de 0,9 s),
   pub 3 -0,8 s. Passes des coupes refaites, écoutes en cours.
- 18:38-18:47 **v2 livrées** (mêmes noms de fichiers, écrasent la v1) : pub 1 en 4 musiques 91,9 s, pub 2 89,1 s, pub 3 82,7 s ; -14 LUFS,
  sous-titres 12/12, planches relues ; transition de 2,2 s (capture de l'utilisateur) vérifiée dans le fichier exporté : la coupe se fait
  sous le flou plein. Écoutes v2 : coupe « affluent, et » (le « et » traînant mangé) recollée ; toutes les alertes fausses.

## v3 — zone sûre Meta (retour de l'utilisateur, 04/11 soir, avec son guide)
Guide : texte et visages clés dans x 65-1015 / y 300-1250, sous-titres sur UNE ligne vers 1150, image bord à bord (mémoire zone-sure-meta).
Visage mesuré : serré cheveux 324 / yeux 745 / bouche 1037 / menton 1145 ; large 292 / 648 / 886 / 983 -> le visage remplit la zone.
- `style_ref` : constantes ZX0…ZY1 ; sous-titres une ligne (YS 1150, corps 66, largeur 950 à x 65) — une ligne qui ne tiendrait pas 0,3 s
  prend le dernier mot de la précédente (« avec Mathis. ») ; titres YT 350 / sous pastille 440, pastille 310 (sur les cheveux) ;
  cartes à pastille YC 402 (pastille à 310) ; fin : chiffre 330, icônes 505, « audit » 650, bouton 770, flèche 960.
- `preuve` : montants 306-590 (au-dessus des yeux) ; témoignages : en-tête 310-430, cadre à y 460 (bake.CADRE_Y) ; bouton d'appel
  1000-1090 au-dessus du sous-titre, plan serré remplacé par large / moyen pendant le bouton (plan_pub, c.bas : pub 2 83,2 s S -> M).
- 1res vues avec le cadre : sur le plan large (zoom 1, pas recadrable) ses yeux vont de 465 à 650 selon sa posture, le plan moyen ne
  descend pas sous ~570 (recadrage en butée) -> sous un titre / montant : serré ou moyen imposé (plan_pub) et montant ramassé
  306-490 (logo 52 + nom, chiffre 96 px, légende 28 px). Témoignage de Steve : sous-titre sur son nez (yeux à 45 % de sa vidéo) ->
  image ×1,3 calée en bas (bake.TEMOIN_CADRAGE) : yeux ~865, bouche ~1050.
- Contrôle d'export : bande 1110-1192. Aperçus : `outils/apercus.py` trace le cadre sur chaque vue (travail/apercus/pN_zone_k.jpg).
- Illustration « Beaucoup de couvreurs… » (maçon, Mixkit 1436) : vrai couvreur demandé. Mixkit et Coverr n'en ont pas (Coverr 5208 = mains
  sur un toit plat, illisible) ; vidéo de Lenny = un seul plan, celui de son témoignage ; Pexels bloque le téléchargement -> demandé à
  l'utilisateur de déposer un plan dans broll/.
- 21:04-22:34 **v3 livrées** (mêmes noms, écrasent la v2) : pub 1 en 4 musiques 91,9 s, pub 2 89,1 s, pub 3 82,7 s ; -14 LUFS ; cadre vert posé
  sur 8 images de chaque fichier exporté : tout dans la zone. Pub 1 « sous-titres vus 11/12 » = « QUALIFIÉES » en orange (le contrôle ne
  compte que le blanc). Pub 3 : deux rendus à 2 workers bloqués vers 55 % (Page.captureScreenshot timed out, rien d'autre ne tournait,
  fichiers intacts) -> rendu à 1 worker passé en 4 min 49 s (scratchpad rendu_p3_w1.py). Illustration couvreur : en attente d'un plan
  déposé par l'utilisateur dans broll/ (maçon Mixkit 1436 encore dans les pubs 2 et 3).
- 23:19-23:24 **couvreur posé** (pubs 2 et 3 refaites, mêmes noms) : Pexels 2675565 (couvreur en gilet qui pose des bardeaux, 4K, téléchargé
  à la main par l'utilisateur ; l'API Pexels ne délivre plus de clés) copié dans broll/pexels_2675565.mp4 ; recadré cx 0,12 (visage à
  gauche de la source), passages 3,7-5,6 s (pub 2, « Beaucoup de couvreurs… ») et 3,1-6,5 s (pub 3, « On s'occupe de tout… de mieux ») ;
  source terne -> etalonnage.BROLL_PLAT. Seul ce plan refait (bake --only), rendus à 1 worker (scratchpad rendu_w1.py) : sous-titres 12/12,
  -14,0 / -14,1 LUFS, images de l'export vérifiées. Le 2e plan déposé (13261486, vue aérienne d'une charpente) est copié dans broll/, non utilisé.
