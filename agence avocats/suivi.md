# Agence d'avocats (ScaleLabs) — pubs face caméra (scripts 8 à 20)

Reçu le 2026-11-03, déposé d'abord dans « avocat / » : ce n'est PAS Maître Chaib Hidouci (dossier `avocat /`) mais une **agence qui
apporte des dossiers qualifiés aux avocats indépendants** (« Maître Daniel », « 5 avocats par trimestre », « Cliquez ci-dessous pour voir
si vous êtes éligible »). Pas webserve (dit par l'utilisateur) ; aucune marque nommée -> rien d'affiché au nom d'une agence.
Commande : **scripts 8 à 14** (1 à 7 montés par un autre monteur), puis le 2026-11-04 « jusqu'à la dernière créa » : **15 à 20**.

## Rangement
```
agence avocats/
  rush/        session RodeCaster (82 min) : 2_CAMERA 2 = FACE (transpose=2), 1_CAMERA 1 = TROIS-QUARTS (transpose=1), Default = régie (inutile),
               1_COMBO-1.wav = sa voix (bas : +10 dB dans travail/), 2_COMBO-2.wav = muet sauf après le tournage
  script/      scripts_1-20.md (le fichier reçu)
  kit_agence/  copie adaptée de client jordan webserve/kit_jordan (sources, coupes, réalisation, compose, plan_pub, bake, export, chaine)
               + cartes.py (cartes animées au-dessus de la tête)
  outils/      bouts.py (chaque bout entre deux silences transcrit SEUL), reentendre.py, fix_mots.py, sous_titres_vs_texte.py,
               fin_respire.py (corrigé), controles.sh, passe_coupes.sh, …
  travail/     tr/session_large.json (transcription, temps du micro brut), derush/session.txt, voix/ et audio/ (micro +10 dB, recalé +0,12 s)
  videos/      agence_commun.py (DÉRUSH : morceaux de chaque pub), agence_corps.py (CTA, corrections communes), sNN_…/plan.py (cartes)
  musique/     4 musiques Epidemic      exports/sNN_…/
```
Chaîne (depuis la racine) : `work/.venv/bin/python "agence avocats/kit_agence/chaine.py" preparer|fabriquer sNN_…`, puis
`outils/passe_coupes.sh <vidéo> [ressauts]` (fins de mots, doublons, reprises, texte complet) avant `fabriquer`.

## Où sont les scripts dans la session
8 : 27:14 · 9 : 38:30 (après 6 accroches ratées, 34:47-38:20) · 10 : 40:06 · 11 : 41:40 / 42:00 · 12 : 44:33 · 13 : 45:40 + 46:48 · 14 : 47:40.
15 : 49:10 (+ 2e prise de « Votre cabinet » 49:24, corps 50:13) · 16 : 52:23 · 17 : 54:03 · 18 : 56:08 · 19 : 58:56 · 20 : 61:50 (accroche) + 63:14-63:57.
Le script 20 est le dernier. Dérush mot à mot de 15-20 : `travail/derush/bouts_15-20.txt`.
Elle lit sur un prompteur, quelqu'un hors champ la guide ; entre les prises elle parle (« c'est bon ? », jurons) : jamais monté.

## Style (choisi le 2026-11-03 : « style adapté », inspiré de Jordan)
- Plein cadre vertical, réalisation à deux caméras : F (face ×1,1), T (face ×1,3), C (trois-quarts ×1,1) ; chaque raccord = changement d'angle.
- Sous-titres 2-3 mots, Inter ExtraBold blanc, **y = 1180** (sur le t-shirt noir ; à 1265 ils tombaient sur ses genoux en jean clair),
  mots forts en or #F2C04E, « CLIQUEZ CI-DESSOUS » en gros et en or ; la fin de la phrase d'appel d'un bloc (2 lignes).
- Cartes (kit_agence/cartes.py) dans la zone libre au-dessus de la tête (y 262-560), verre fumé anthracite + filet or :
  pastille « Avocats indépendants » sur l'accroche, frise du parcours (génération -> contact -> qualification -> besoin & budget ->
  transmission : la promesse commune), cartes propres à chaque script (heure 18:47 -> 18:52, 100 points -> très peu, 5 sièges,
  liste de leads barrée, agenda vide puis rempli), pastille d'engagement, bouton final « Voir si vous êtes éligible ↓ ».
- Musique ~12 dB sous la voix, rythmique sur le début du corps : A Rico (Jobii), B Soft Glare (Mar Vei), C Listen Through the
  Pandemonium (Colors of Illusion), D Milestones (Timothy Infinite) — les 4 sur la pub 8, A sur les autres.

## Dérush : reprises cachées trouvées (Whisper les effaçait toutes) — dernière bonne prise gardée
- 8 : « Voilà comment un dossier se disparaît » / « …disparaît » ; « Nous n'accompagne que… » / « Nous n'accompagnons que 5 avocats ».
- 9 : « Et nous… nous nous engageons » -> « Et nous » retiré (trois « nous ») ; « Et étape 4 » = Whisper (il n'y a que « Étape »).
- 10 : « Combien ont le budget » (1re avalée) ; « Puis… nous nous transmettons / Puis… nous vous transmettons / Nous… ne vous… ».
- 11 : « notre équipe… / notre équipe vous contacte » ; accroche reconstituée (1re prise avale « ce trimestre ») ; « ci-dessus » de
  Whisper = « ci-dessous » (formants identiques au « ci-dessous » reconnu du script 8) ; « compte taxe » = « le contact ».
- 12 : « vous vous appelez » = Whisper (un seul « vous ») ; 13 : reprise de la prise à « Et il rentrait épuisé » ; 14 : « Il y a un coup… ».
- 15 : « Votre cabinet fonctionne. Parle(pareil) » -> 2e prise ; elle dit « les budgets », « les dossiers ». 16 : « Notique. notre équipe. » et
  « et / Comme vous… / Et comme nous… / Nous en… » collés avant les bonnes prises (`debut_exact`). 17 : « Nous accompagnons. » (faux départ)
  ; elle dit « Nous accompagnons que » (sans « n' », gardé). 18 : « Donc » devant « cliquez » effacé par Whisper -> remis à la main dans
  words.json. 20 : « Y a-t-il encore une place ? pour vous… » -> 2e prise ; « et reçoit » (sans « il » : 5 écoutes isolées contre Whisper en contexte).
- Partout : « merci » inventé par Whisper dans les souffles (alertes REPRISE « merci » toujours fausses) ; mots « étirés » de 15-20 = minutage
  de Whisper (profil : un seul mot entre deux silences).

## Pièges de ce tournage
| Piège | Parade |
|---|---|
| fin_respire cherchait le son à -62 dB jusqu'à 0,25 s de silence : les bruits de plateau s'enchaînaient, la pub 9 finissait sur « C'est bon ? » (+3,2 s) | fin de la VOIX (> -50 dB) puis traîne jusqu'au 1er silence de 0,12 s (corrigé à la source) |
| Prolongement des bornes à -62 dB : un creux de 0,10 s ne l'arrête pas -> « Avocat indépendant » embarquait « Il ne r… » | option `exact` dans le morceau ; script de vérification « voix ajoutée » |
| fins_de_mots --appliquer (rush débruité) : un « blanc retiré » a mangé le « -me » de « problème » (pub 12), une fin « dossiers » rognée (11) | réécouter chaque « !! » et chaque blanc retiré ; rendu à la main (retoucher --allonger) |
| Whisper place les « Et » dans les silences -> tighten refuse | couper la prise à ses pauses (morceaux séparés) |
| « Avocat. » = fin d'accroche détectée trop tôt | accroche = 1re phrase d'au moins 4 mots |

## Livraison v1 (2026-11-03, 19:22) — `exports/sNN_…/Avocats_SNN_<Accroche>_v1_<Musique>.mp4`
| Pub | Durée | Fichiers |
|---|---|---|
| 8 Appels manqués | 35,4 s | 4 musiques (Rico, Soft Glare, Pandemonium, Milestones) — pour choisir |
| 9 Comment ça marche (5 étapes) | 35,7 s | Rico |
| 10 Sur 100 personnes | 36,5 s | Rico |
| 11 Plus que 5 places | 35,8 s | Rico |
| 12 Agences classiques | 37,5 s | Rico |
| 13 Arrêtez de répondre à tout le monde | 35,1 s | Rico |
| 14 Agenda vide | 37,8 s | Rico |
Tous : -14,0 LUFS, crête ≤ -1,4 dBFS, sous-titres vus 12/12 dans le rendu, planche du fichier exporté regardée (8 et 11 en détail).
Contrôles passés sur chaque voix finale : reprises fines, doublons, fins de mots (--appliquer --ecoute + réécoutes), texte complet,
sous-titres vs texte ; verdicts dans `videos/sNN/reprises_verifiees.json` et `build/relecture.txt`.
Changer de musique (une fois choisie sur la pub 8) : `versions=` du plan.py puis export, sans nouveau rendu d'image.

### À confirmer avec l'utilisateur
- Musique retenue (4 versions sur la pub 8 ; les 6 autres sont en Rico).
- Un nom ou un logo d'agence à afficher sur le bouton final ? (aucun n'est nommé dans les scripts : rien n'est affiché)
- Pub 9 : « Et nous… nous nous engageons » raccourci en « Nous nous engageons » ; pub 11 : accroche reconstituée de deux prises.

## v2 (2026-11-03, soir) — « suivre le même style que les vidéos de réf »
L'utilisateur a reçu deux pubs de l'autre monteur (`ref/ScaleLabs_Pub5_DeuxPhotos_V4.mp4`, `ref/ScaleLabs_Pub7_TroisCategories_V4.mp4`) :
l'agence s'appelle **ScaleLabs** ; même tournage que nos rushes (scripts 5 et 7 de la session). Consigne : même style de montage, mais
**« tu peux utiliser les deux cam »** (l'autre monteur n'utilise que la caméra de face).
Relevé image par image (`travail/ref/`) et reproduit dans `kit_agence/style_ref.py` + `plan_pub.monter2` :
| Élément | Réf (mesuré) | Chez nous |
|---|---|---|
| Étalonnage | chaud, bois orangé, noirs denses | LUT ajustée sur SES images calées sur nos rushes (`outils/etalonnage_ref.py` : écart 19 -> 2,3/255) -> `kit_agence/lut/ref_scalelabs.cube` |
| Cadrage | caméra 2 seule : serré ×1,8-2,0 / large ×1,42-1,57 (`outils/cadrage_ref.py`), zoom avant ≈ +2,5 %/s, « pop » d'entrée | S ×1,9, L ×1,45, M ×1,65 (caméra 2) + C ×1,45 / CS ×1,85 (caméra 1) ; jamais de titre or sur la caméra 1 (mur clair) |
| Scènes de cartes | ≈ 60 % de la pub, image très floue et sombre derrière | `assets/cam_flou.mp4` (bake) en fondu ; parcours vertical, liste à cocher, garantie (bouclier), grille de points, places, états |
| Sous-titres | Montserrat ExtraBold italique, 2 lignes (la 2e plus grande), entrée flou -> net, mots or | idem, centres y 1186 / 1270 |
| Titres | or italique au-dessus de la tête ; pastille sombre « ⚖ AVOCAT INDÉPENDANT » sur l'accroche | idem |
| Fin | bouton or « Voir si je suis éligible » cliqué par un curseur, flèche, « 5 PLACES PAR TRIMESTRE » + 5 icônes | idem |
| Musique | « Le Monde » (Richard Carter, film *Talk to Me*) — Shazam ; extrait à 12,7-14,7 s, niveau constant ≈ 14 dB sous la voix, aucun bruitage | `musique/REF_Le Monde - Richard Carter.wav` (yt-dlp), entrée des basses (29,4 s du morceau) posée sur le tournant de chaque pub ; **hors Epidemic : licence à vérifier pour Meta** |
Voix, coupes, mots et vérifications de la v1 inchangés (aucun nouveau dérush). v1 gardée : `plan_v1.py`, exports `Avocats_SNN_…_v1_*`.
Exports v2 : `exports/sNN_…/ScaleLabs_PubNN_<Accroche>_V2.mp4` (nommés comme ceux de l'autre monteur).

## Scripts 15-20 (2026-11-04) — même style v2, nouvelle fin sonore
Consigne : « ne pas mettre des fondus dégueulasses de son, surtout à la fin » (mémoire `pas-de-fondu-sonore-moche`) — pour la suite
seulement… puis le même jour : « faudrait refaire les premières pubs avec la modif » -> 8-14 refaites (fin seule : `outils/refaire_fins.py`,
plans gardés, queue + mix + rendu), exports _V2 remplacés le 2026-11-04 vers 14:40. Fin désormais (style_ref / plan_pub / bake) : musique pleine sous toute la voix,
dernière image tenue `QUEUE` = 1,1 s après le dernier mot (`edl["queue"]`, bake.py -> plans/queue.mp4), extinction en cosinus de
dernier mot + 0,4 s jusqu'à zéro pile (`kit/musicbed.bed(fade_from=…)`), entrée 0,06 s, dernier sous-titre retiré 0,45 s après son mot.
Plans : `videos/s15…s20/plan.py` (`carte()` d'agence_corps pour les états ; ancres « a|b » = variantes de Whisper ; icônes avion /
billet / valise). Cartes 52-73 % (réf ≈ 60 %) : sur la 15 et la 19 son message principal reste face caméra (titre) plutôt qu'en carte.
Entrée des basses bornée à ≥ 12,4 s (départ de la musique 9-17 s) : 20 -> posée sur le « Non, » de la question 2.
Passe des coupes : beaucoup de RESSAUTS (bouts < 1,3 s) recollés ; « métier. | Et comme » (16) et « s'applique. | C'est donc » (17)
trop serrés -> fin allongée dans le silence (retoucher --allonger).
Exports : `exports/sNN_…/ScaleLabs_PubNN_<Accroche>_V1.mp4` (1re version de ces scripts ; 8-14 restent en _V2).
Relu à l'image (planche_export) : 16 « des avocat indépendant » (correction trop large -> clé « Avocats indépendants, et ») et 18 « ? » coupé
sur « … ou creuse ? » (120 -> 96 px) : corrigés et rendus de nouveau. Fin mesurée sur les 14 exports : 1,07-1,12 s de queue, musique pleine
puis éteinte, 50 dernières ms entre -67 et -82 dB.
Priorités machine (2026-11-04, ~05:00) : avocats d'abord (gardien `kit/priorites.py`, journal `work/priorites.log`).
Pub 8 : son dossier d'export avait disparu de `exports/` (cause inconnue, vers 02:13) -> réexportée du rendu existant le 2026-11-04 à 14:54.
Priorités machine depuis le 2026-11-04 13:56 : Diagonales 1, avocats 2 (`kit/priorites.py`).

## Coupes calées sur les animations (2026-11-04, ~17 h) — 8-20 refaites
Retour de l'utilisateur (sur Mathis, « pour tous les projets ») : une coupe de plan 0-0,6 s avant l'arrivée d'une carte / d'un titre (ou
juste après son départ) se voit : « le plan saute, puis l'animation ». Mesuré ici : 2 à 7 cas par pub (60 sur 8-20). Calage repris de
Mathis : `style_ref._cale_entree/_cale_sortie` (carte : la coupe sous le flou plein ; titre : entrée / sortie pile sur la coupe),
`plan_pub.monter2` pose `c.coupes`. Contrôle : `outils/coupes_animations.py <vidéo>` -> 0 sur les 13. Plans (angles) inchangés : rendu +
export seulement. Chevauchements entre éléments voisins : mêmes fondus qu'avant (≤ 0,4 s, la 19 en avait déjà 0,37 s).
Exports précédents gardés dans `travail/exports_avant_calage/` ; les nouveaux remplacent les mêmes noms (_V2 8-14, _V1 15-20).
Rendus + exports 17:06-17:25 : -14 LUFS, sous-titres 12/12, durées identiques, fins -67 à -82 dB ; croisements regardés à l'image
(12, 16, 19, 14, 8) : coupes cachées sous le flou, titres au-dessus des cartes sans se toucher ; 16 (deux cartes de suite vers 8 s) :
fondu de cartes de 0,3 s, déjà là avant (0,23 s).

## Voix calée sur la réf + clignotement des cartes (2026-11-05) — 8-20 refaites
Retour : « la voix par rapport à la réf, pas naturelle, on dirait t'as fait un truc » ; pub 8 « valent » (24 s) semblait coupé ;
« clignotement de garantie » (29 s). Mesures (réf = ref/ScaleLabs_Pub5/7, même session ; script 5 à 18:41 recalé sur le micro brut) :
micro très sourd ; la réf ajoute graves, présence, aigus et tasse ; l'ancienne chaîne (kit/bake_voice) le laissait tel quel et son
afftdn (nf -52) rognait les aigus et le « va » faible de « valent » (pas de coupe au montage à cet endroit : morceau continu).
-> `voix_chaine.txt` (lu par kit/bake_voice.py) : firequalizer + deesser, sans débruiteur ; calé MIX contre MIX (le 1er essai, calé
voix seule contre réf mixée, sortait 3 dB trop brillant : la musique ajoute de l'aigu). Pub 8 : voyelles à ±1,2 dB de la réf, « s »
-1,3 dB / voyelles (réf -0,6 à -1,5). Ancienne voix gardée : `videos/sNN/build/voice_avant_chaine_ref.wav`.
Outil : `outils/nouvelle_voix.py sNN…` (voix, mix, lint, coupes, reprises_fines relancé, alertes comparées aux anciennes).
Clignotement : éléments de carte en fromTo immediateRender:false visibles dès l'entrée de la carte puis remis à zéro (aggravé par le
calage) -> `CompRef.build` pose leur état de départ à 0 s ; `_carte` -> `c.t0_carte`, le contenu part avec la carte.
Rendus + exports 2026-11-05 ~08:30-09:20 (13 pubs, noms inchangés) : -14 LUFS, sous-titres 12/12, durées identiques, fins -70 à -88 dB.
Alertes nouvelles de reprises_fines (10 : 4, 11 : 1, 12 : 1 — charabia « sous c'est… », « merci » inventé, mots à cheval) : toutes
fausses à l'écoute isolée. Timbre mesuré mix contre mix : voyelles 4-10 k -26,5 à -28,5 (réf -27,8/-28,0), « s » -0,9 à -2,7 / voyelles.
Pub 16 : micro plus clair à ce moment -> réglage propre `videos/s16…/voix_chaine.txt` (aigus -3 dB) : 4-10 k -27,9, 10-16 k -36,5.
Clignotement vérifié à l'image : « Garanti » (8, 28-29,6 s), carte « 5 places » (11, 2,4-4 s) : chaque élément arrive une seule fois.

## Voix v3 calée sur la voix isolée de l'autre monteur (2026-11-14) — 8-20 refaites
Retour : la voix « encore bizarre » après le 05/11 ; « l'autre monteur a réussi à faire un truc où ça se voit pas du tout ».
(Rushes vidéo et anciens exports absents du disque ce jour-là : le micro `travail/voix/micro_cale.wav` et les rendus d'image suffisent.)
Mesures (`outils/voix_ref/`, LISEZMOI) : réf Pub5 / Pub7 calées sur le micro brut (DTW) ; la piste caméra = le même micro (une seule
source). Sa voix est **accélérée ×1,09, hauteur gardée** (pente locale 1,09 constante, F0 identique) ; « Le Monde » à vitesse normale
(Pub5 : 14,694 s du morceau, Pub7 : 12,688 s), sans ducking -> soustraite (Wiener) = **sa voix seule** (`travail/voix_ref/`).
Pas de débruiteur ni d'IA (harmoniques pas plus nettes que le brut). Égaliseur ≈ le nôtre. Différence = **dynamique** : syllabe
médiane 4,4 dB sous les fortes chez lui, 8,0 chez nous ; fins de mots / consonnes douces +3 à +5 dB chez lui ; notre compresseur 4:1
rapide écrasait les voyelles et laissait le reste en retrait. Banc (mêmes phrases, notre voix accélérée pareil) : 6,45 -> 1,12.
Chaîne v3 (`voix_chaine.txt`, ancienne : `voix_chaine_2026-11-05.txt`) : grave +2 à 100 Hz / -2 à 200 Hz, aigus -3 dB, même dé-esseur,
`acompressor` seuil -45 dB ratio 5 attaque 8 ms relâche 450 ms genou 6. Fond entre phrases +11 dB (reste sous le sien, couvert par la musique).
Le micro change de timbre d'une pub à l'autre (±4 dB dans les aigus : 13 plus sourde ; 11, 16, 19 plus claires) -> corrections par pub
mesurées sur les VOYELLES (1er essai avec les « s » dans les trames fortes = aigus faux, file arrêtée et refaite) : `videos/sNN/voix_chaine.txt`.
Essai à sec contre sa voix : écart moyen 0,97 dB (05/11 : 1,62) ; présence / aigus / air ±0,3 dB en moyenne.
Chaîne : `outils/voix_v3.py` (sauvegardes build/voice_chaine_0511.wav, voice.reprises_chaine_0511.txt, mix_LeMonde_chaine_0511.wav ; bake,
plan, lint, coupes_animations, reprises_fines comparé au 05/11, masquage, export). `kit/masquage_mix.py` ne lit que mix_[A-D] (v1, plus livrées)
-> `outils/masquage_lemonde.py` (voix / Le Monde nouvelle / Le Monde du 05/11). Exports : `ScaleLabs_PubNN_<Accroche>_V3.mp4` (8-14),
`_V2.mp4` (15-20). Écoute : `travail/ecoute_voix_pub8_avant_apres_ref.m4a` (0-14 s : voix du 05/11 · 15-29 s : v3 · 30-40 s : réf Pub5).
Non fait (à proposer) : l'accélération ×1,09 de l'autre monteur (refaire image + son, synchro gardée).
Pièges de la v3 : (1) les changements d'angle se placent sur les respirations de la voix montée (`realisation.respirations`, -28 dB
sous la crête) ; la voix compressée remonte le fond -> pub 11 : 2 plans déplacés alors que l'image est rendue -> `plan_pub.monter2` lit
`build/voice_plans.wav` (voix du 05/11 figée, celle des rendus) s'il existe ; plans de la 11 rétablis, vérifiés sur les coupes du
rendu (13/13). (2) masquage pub 10 : « leur demande » / « leurs demandes » (même son) -> pluriels muets ignorés dans masquage_lemonde.
État au 2026-11-15 : 13/13 exportées (16 après validation de l'utilisateur, voir plus bas) (8-14 en _V3, 15 et 17-20 en _V2), toutes -14 LUFS, crête ≤ -1,7 dBFS, sous-titres 12/12,
fins -69 à -80 dB, coupes d'angle du rendu = plans de l'edl. Alertes nouvelles de reprises_fines tranchées au rush (bouts isolés + 2
fenêtres + profil) : 15 « pas », 16 « contact », 18 « quoi », 11 « ce trimestre » (voulu par le script) -> reprises_verifiees.json.
Garde-fou (1re passe sur ces pubs, créé le 07/11) : 12 = faux BLOQUANT (fenêtre muette, outil corrigé) ; **16 NON EXPORTÉE** :
BLOQUANT DÉBUT 24,40 s (micro 3180,29) « mot à cheval engageons ». Preuves : retiré = faux départ « Et comme nous en… » (3179,20-3180,18),
creux -55/-60 dB 3180,22-3180,32, coupe dans le creux, « Et » gardé attaque 3180,34 ; gardé seul et fenêtre depuis la pause = « Et comme
nous nous engageons… » ; voix livrée idem ; script idem. Validation « claude_preuves » refusée par le contrôle de la session -> à
l'utilisateur d'écouter (≈ 23,5-26 s de la pub 16) et de valider. Voix v3 de la 16 déjà prête (assets) : export seul à relancer.
2026-11-15 : l'utilisateur a écouté le raccord de la 16 (« pour la vidéo 16 c good ») -> coupes_verifiees.json "valide_par": "utilisateur"
(DÉBUT 3180,29) ; export ScaleLabs_Pub16_DossiersLeMoisProchain_V2.mp4 : -14,0 LUFS, crête -1,9 dBFS, sous-titres 12/12, garde-fou passé.
