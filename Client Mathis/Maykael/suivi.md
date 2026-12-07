# M.Y Rénovation — 3 pubs Meta en motion design (Yung Mayckael, « Michael », couvreur à Verneuil-sur-Seine)

Demande du 2026-11-12 : « commence le travail pour le client Michael, un client de Mathis ; fais tout ce que tu peux, tu n'as pas
encore les voix off (enregistrées par moi) ; travail de superbe qualité, ne coupe pas les voix, images cohérentes, pas d'erreur de
coupe ». Dossier déposé par l'utilisateur : `Client Mathis/Maykael/` (info.txt = formulaire Veqtor du 06/11, scripts, asset/).
Moteur commun `client Rayan/kit_motion` (skill `monter-pub-clients-rayan`), chaîne de voix enregistrée de JF Toiture / Voltancre.

| Pub | Script | Maquette | État |
|---|---|---|---|
| p01_eau_de_javel | 1 — « Le client qui voulait de l'eau de javel » | 47,8 s, 20 plans | LIVRÉE 13/11 (anti-plosives) |
| p02_prix_trop_bas | 2 — « Le prix trop bas » | 43,1 s, 18 plans | LIVRÉE 13/11 03:14 (logo plus tôt, anti-plosives) |
| p03_rappel_personnel | 3 — « Le rappel personnel » | 34,2 s, 14 plans | LIVRÉE 13/11 (anti-plosives) |

## Client (info.txt)
Couverture, peinture, nettoyage / traitement de toiture (pas d'ITE) ; 40 km autour de Verneuil-sur-Seine (78) ; agréé DALEP ;
forfait nettoyage + brossage + gouttières + DALEP 12 €/m² ; décennale Generali ; devis sur place ou sous 24/48 h ; réactif, ponctuel,
sérieux. Le prénom s'écrit **Mayckael** (bâche, formulaire) ; les scripts disent « Michael » : affichage à trancher (voix/a_lire.md).

## Fichiers
- Scripts : « Script 1 _ Le client qui voulait de l'eau de javel.md » (les 3 scripts) ; texte à lire : `voix/a_lire.md` ;
  texte prévu par pub (maquettes) : `voix/pNN.prevu.txt`.
- Voix : à déposer dans `voix off/` (rien encore).
- Assets : `asset/` (217 fichiers WhatsApp, jamais modifiés) vus par des LIENS DURS numérotés `asset_num/pNNN.jpg` / `vNNN.mp4`
  (numéros = `analyse/planche.txt`) ; planches `analyse/planche_*.jpg` (tout), `analyse/videos_*.jpg` (6 images par vidéo),
  loupes `analyse/loupe_*.jpg`. Étiquettes vérifiées à l'image et écartés : docstring de `choix.py`.
- Stock : Mixkit « Free » du stock commun vu par `stock_my/` ; Pexels `stock_pexels/` (6612138 = flacon blanc SANS étiquette,
  « la javel » ; 10566654 rejeté : « FABRIC SOFTENER » lisible ; 10566665 : mur blanc ; 4145342 non utilisé).
- Musiques : `musique/` = liens durs des 4 morceaux de JF Toiture (Feeling Blue : licence hors Epidemic à obtenir).

## Logo et thème (12/11)
- Aucun fichier logo fourni (le formulaire en parle) ; seule source : le logo du site artisan-my-renovation.com, 105×125 px
  (`img/source_logo_site_105px.jpg`). Le dessin n'est fait que de bords droits -> **reconstruit en vectoriel** (`outils/logo_my.py`) :
  deux pentes ±0,716, M et Y symétriques, filet blanc constant (4,1 px source), « RÉNOVATION » en Helvetica Neue Bold calée dans la
  boîte d'origine (étirée ×1,15). Écart moyen avec l'original ramené à 105 px : 13,8/255 (`analyse/logo_controle.jpg`).
  Planche de contrôle REGARDÉE : `img/logo_full_dark_planche.jpg` (bords nets, aucun liseré, coin lisible sur photo).
  -> à remplacer par le fichier d'origine si le client l'envoie.
- `theme.json` : jaune du site / logo `#ffe100` + noir `#121212`, transition « chevron » (les diagonales du M), zone « toiture ·
  verneuil-sur-seine » ; logo d'angle = marque blanche + jaune ombrée (170 px, y 306-488 : étiquette de lieu à 505, `choix.PIN_Y`) ;
  `style.css` : sous-titres ancrés par le bas (zone sûre), texte foncé sur le jaune (défaut du moteur).

## Plans (écrits sur le texte prévu, ancres par MOT : `choix.ancre`, jamais sur « Michael », « M.Y », « DALEP »)
Ses VRAIES vidéos partout : v204 (LUI qui brosse le toit), v203 (pulvérisation du traitement), v201 / v202 (toit vu de près),
v210 / v215 (sa bâche sur un échafaudage), v207 / v216 (maisons finies), v192 (peinture d'un volet), v196 / v198 / v197 (couverture) ;
photos p021 (bidon « DALEP 2100 », zoom de la maison au bidon), p022 / p042 (matériel chez le client), p023, p037, p038, p039, p047, p049.
Histoire et peurs en stock : 10452 (appel), 6612138 (javel), 4526 / 4517 (la même femme et ses devis), 4737, 4533, 28901 (sablier),
39790, 4908, 242 (téléphone qui sonne), 241 (devis écrit), 28902 (réveil = ponctuel). Cartes : logo + carton de fin seulement.
- Puces : « ✗ Refusé » (p01), « ✓ Agréé DALEP » (p01), « dès 12 € / m² » (p01, p02), « Formulaire ci-dessous » ; chacune finit sur la
  coupe de son plan (avant : elles débordaient sur le plan suivant ; coche jaune invisible sur puce jaune -> `ic="check"`).
- Bâche filmée de près (v215 à 1,5-2,5 s) : son NUMÉRO se lit -> v215 pris à 8 s (bâche petite) : l'appel à l'action est le formulaire.

## Voix MAQUETTE (à sec, 12/11)
`outils/maquette.py` : texte prévu, temps plausibles, piste muette -> plan.py, `bake.py --apercu` et les instantanés des cartes
(`pubs/<pub>/snapshots/`) ont été vérifiés AVANT la voix. `pubs/<pub>/MAQUETTE.txt` = rien à exporter. `outils/voix_complete.sh`
efface la maquette avant de monter la vraie voix.

## À l'arrivée de la voix (ordre)
1. Copier dans `voix off/` ; `zsh "Client Mathis/Maykael/outils/morceaux.sh"` (morceaux aux vrais silences, transcrits seuls).
2. Lire les morceaux, écrire `travail/voix_<pub>.avant_bornes.json` (dernière bonne prise, texte à l'orthographe affichée :
   « Mayckael » ou « Michael », « M.Y Rénovation », « DALEP », « 12 € » si voulu — les ancres acceptent « euros » ou non).
3. `zsh "Client Mathis/Maykael/outils/voix_complete.sh" p01_eau_de_javel p02_prix_trop_bas p03_rappel_personnel` puis trancher
   TOUTES les alertes (reprises, doublons, fins de mots, garde-fou des coupes) à l'écoute isolée, avant tout rendu.
4. plan.py (se recale seul) -> bake.py -> instantanés -> `kit_motion/outils/file_rendus.sh` (une seule file) -> planches de l'export.

## Voix reçue (13/11 02:08) — « Canggu 5.m4a » (Téléchargements) -> `voix off/` : les 3 scripts à la suite, 6 min 19 s
- `travail/voix/Canggu 5.txt` : 183 morceaux ; prises choisies : `travail/voix_<pub>.avant_bornes.json` (dernière bonne prise, notes).
- **Prénom dit « Michel »** partout (choix forcé +5 à +14 contre « Michael » / « Mickaël », a priori nul) alors que le client s'appelle
  Mayckael : affiché « Michel » (sous-titres = son) tant que les 8 phrases au prénom ne sont pas réenregistrées — question posée.
- Tranché au son : accroche 30 = « toiture » (a priori du modèle pour « voiture » retiré) ; 52 « à l'eau de javel » ; 76 « va
  rencontrer » (formants : pas « veut ») ; 104 « poptuel » raté -> 101 ; 86 « vite » = t soufflé + clic -> b_fixe 163,39 ;
  62 coupé après « DALEP » (108,12) + 64 ; 144 coupé après « Rénovation, » (287,84) + 146.
- 13/11 02:31 : les 8 phrases au prénom réenregistrées (Téléchargements « Mimpi Grocery.m4a » -> `voix off/`), dites « Mickaël »
  -> source unique `travail/my_voix_AB.wav` (A + 2 s + B, `outils/fusion_ab.py`), morceaux de B = 183-204 ; prénom AFFICHÉ
  « Mayckael » ; 202 redit « qui vous APPELLE » (affiché tel quel, plan p03 : `ix("appelle")`). Listes v1 (« Michel ») gardées :
  `travail/voix_<pub>.avant_bornes.v1_michel.json`.
- 1re chaîne (A seule) : garde-fou BLOQUANT p02 sur le mélange « Réactif (2e prise) + ponctuel (1re) + sérieux (2e) » -> 1re prise
  entière 100-102. Bornes recalées au profil débruité : 18 fin 26,235 ; 52 fin 90,10 (inspiration) ; 61 début 103,845 ; 77 début
  139,31 ; 86 fin 163,42 (clic) ; 102 fin 188,93 ; 144 fin 287,885 ; 162 fin 328,45 (inspiration) ; 181 début 375,20.
  ⚠ Mesures par `ffmpeg -ss` sur le m4a : ~40 ms trop tôt par rapport au fichier décodé en entier (celui de la chaîne).
- 13/11 ~03:00 : prénom affiché **« Mickaël »** (demande de l'utilisateur, avec tréma) ; changé directement dans voix.json, voix_segments,
  words.json, attendu (un mot, mêmes temps). p02 : « il y a » affiché (choix forcé −2,9 vers « il a » : y avalé) ; gouttières -> DALEP
  sur « traitement » (photo 0,57 s sinon) ; logo de la carte p02 dès tw(lg)+0,3 (sinon ~0,5 s de noir sur « C'est pour ça que »).
- Exports : p01 03:03, p03 03:10 (4 musiques chacun, -14 LUFS, garde-fou OK, planches regardées) ; p02 re-rendu pour le logo.
- **Plosives** (« pff » : micro trop près, signalé par l'utilisateur sur p01) : `outils/anti_plosives.py <pub>` sur assets/voice.wav
  (original : voice_avant_plosives.wav) puis plan.py + export.py ; coups −9 à −12 dB de grave, voix −0,4 dB, aigus intacts, vérifié dans
  l'export. Anciens exports : `exports/<pub>/avant_plosives/`.
- 13/11 ~03:40 : « on entend encore des pops sur les T, les P, plein d'endroits » -> anti_plosives **v2** (coupe-bas 90 Hz raide +
  pops détectés par la bande 20-100 Hz, grave < 300 Hz baissé de 10 ms avant à 60 ms après, dosé, max −24 dB) : pops 130 / 113 / 90
  -> 0 ; dans les exports, grave aux pops +3/+5 dB -> −7/−9 dB sous la parole ; voix > 300 Hz intacte. Les 3 pubs réexportées
  (plan.py + export.py, sans rendu).

## Voix v3 (14/11 18:09) — TOUT réenregistré, micro tenu loin, « pas de traitement anti-pop »
- « The Sun Arcade 2.m4a » (script 1) + « The Sun Arcade 3.m4a » (scripts 2, 3) -> `travail/my_voix_SA.wav` (fusion_ab.py ; SA3 = 54 + n°).
- Listes v2 (Canggu + Mimpi) gardées : `travail/voix_<pub>.avant_bornes.v2_canggu.json`. assets/voice_avant_plosives.wav supprimés.
- p01 : « Ensuite, » de 29 (coupé 58,105) + reprise 36-40 (après son « non ») ; fin de 48 ratée et « et » collé à « dessous »
  (creux -33 dB) -> « Remplissez le formulaire ci-dessous. » = 82 (prise du script 2) + 49. p02 : « inadapté » = 57 (58 ambigu
  « inadopté ») ; liste = 2e prise 75-78. p03 : dernières prises.
- Chaîne v3 (14/11 18:17-19:00, très lente : session Cameron en parallèle + mémoire d'échange pleine 15,8/17 Go -> doublons p03
  bloqué en attente disque, arrêté et relancé). Garde-fou : p01 BLOQUANT au DÉBUT de 36 (« ok » dit seul avant « il s'occupe ») ->
  a_fixe 68,86 + preuve claude_preuves (pubs/p01/coupes_verifiees.json). Bornes recalées au profil : 47 fin 88,84, 49 début 91,86,
  82 fin 159,76 (« Et » suivant collé), 104 fin 206,92 (INSPIRATION entendue « et le vent »), 105 début 207,12 ; retouche par
  `outils/voix_retouche.sh` (sans refaire débruitage / reprises / écoute). p01 « veut » (formants F2 1400-1600 Hz : « eu »).
- Priorité (14/11) : « c'est toi qui es en priorité » -> kit/priorites.py rang 0 = Client Mathis/Maykael (gardien redémarré).
- Sous-titres : p02 « puis il vous donne un prix clair, » une page ; « Quand on propose un prix très bas » / « pour une toiture, » /
  « il y a presque toujours une raison : » ; p01 « Il ne lui a pas fait de grandes promesses, » une page.
- Bâche v215 : au-delà de ~10,5 s elle grossit et son numéro se lit -> p02 v215 8,0-10,5 puis v210 (1,0-2,4) sur « Verneuil-sur-Seine » ;
  p03 v215 7,4-10,4.
- **Exports v3 LIVRÉS** (voix « The Sun Arcade », sans anti-pop) : p01 14/11 19:48, p02 22:47, p03 22:51 ; 4 musiques chacun, garde-fou OK, planches et plans de bâche regardés.
