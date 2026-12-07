# BT Services — pubs Meta en motion design (rénovation dans l'Aube)

Demande du 2026-11-05 : « nouveau client, BT services ; même qualité, méthode, skills que les autres clients ; scripts et assets dans le
dossier ; pas prioritaire, ne pas gêner le montage de Reis (webserve) ».

| Pub | Script (script/taoufik.md) | Voix | Durée | Exports | État |
|---|---|---|---|---|---|
| p01_delais_tenus | 1 — Particuliers, « Les délais tenus » | enregistrée (bt_voix.m4a) | 60,8 s | `exports/p01_delais_tenus/` | **exporté 06/11 (4 musiques), planche vérifiée** |
| p02_zero_arret | 2 — Industrie et pros, « Zéro arrêt de production » | enregistrée (bt_voix.m4a) | 62,0 s | `exports/p02_zero_arret/` | **exporté 06/11 (4 musiques), planche vérifiée** |
| p03_direct_selectif | 3 — Direct et sélectif (particuliers et pros) | enregistrée (bt_voix.m4a) | 56,9 s | `exports/p03_direct_selectif/` | **exporté 06/11 (4 musiques), planche vérifiée** |

## Fournis par le client (jamais modifiés)
- `script/taoufik.md` : 3 scripts (hook, promesse, CTA début, problème, solution, pour qui, CTA fin).
- `asset /kam drive /` (zip du Drive décompressé) : 1er chantier = appartement (avant : papier peint arraché, cuisine en bois, salle de
  bain verte, WC ; après : séjour parqueté, cuisine anthracite, salle de bain blanche, WC) + **la vidéo** (visite de l'appartement rénové,
  636×848, 107 s) ; 2e chantier = salle de bain avant / après ; Chantier Pro = couloir de bureaux (plancher OSB puis sol neuf ;
  filigrane « Galaxy A51 » à recadrer) ; Chantier pro 2 = sanitaires de locaux pro.
- **Aucun logo** dans les assets, rien en ligne (seuls des homonymes « BT Service » dans la Marne / la Meuse). Le nom est posé en
  typographie sobre (`outils/nom_typo.py`), sans emblème inventé ; couleurs provisoires bleu nuit `#13202b` + vert `#2fc47f`
  (le ✔ des délais tenus). **Si BT Services a un logo : le déposer dans le dossier, c'est un remplacement de fichiers + couleurs.**

## Voix
- **2026-11-05 : plus de voix IA, pour tous les projets** (« j'ai oublié, faut que j'enregistre les voix off, je vais le faire moi »).
  Les 3 voix Edward déjà générées et leur chaîne sont rangées dans `voix/essais_ia_abandonnes/` (non utilisées).
- L'utilisateur enregistre `voix off/BT 1.m4a`, `BT 2.m4a`, `BT 3.m4a` d'après `voix off/textes_a_lire.md` (= `voix/pNN.affiche.txt`).
- Ensuite : chaîne des voix enregistrées comme l'avocate SCH (`client Rayan/diag renov /kit_diag/voix.py` + `mots.py`, dernière bonne
  prise de chaque phrase), puis reprises_fines, fins_de_mots, doublons, texte_attendu ; `outils/fin_tenue.py` (écran de fin tenu 1,1 s) ;
  puis réindexer les `plan.py` (écrits sur la numérotation du texte affiché, à recaler sur les mots réellement dits).
- **Voix enregistrée reçue le 05/11 à 23:45** : Téléchargements « Spot & Choo’s Canggu 5.m4a » (6 min 35, les 3 scripts à la suite
  avec les reprises) -> copiée en `voix off/bt_voix.m4a` (original intact). `outils/morceaux.sh` -> `travail/voix/bt_voix.txt/.json`
  (196 morceaux) ; `pubs/<pub>/voix.json` = dernière bonne prise de chaque phrase (tempo 1.0) ; `outils/voix_enregistree.sh` (voix.py,
  mots.py, reprises_fines, doublons, texte_attendu) ; alertes reprises_fines écoutées par `outils/ecoute_alertes.py`.
- Doutes tranchés à l'écoute isolée (`travail/ecoute_doutes.txt`, `travail/vote_doutes.txt` : large-v3 + medium, fenêtres de fin) :
  « quand » (entendu « compte ») oui ; « grâce à un devis détaillé » oui ; « un acompte, puis DES situations » ; « l'activité perdue »
  (entendue « peinture », la fin seule donne « perdu ») ; « cahier des charges » (entendu « d'échange ») ; « par téléphone ou e-mail »
  (pub 03) sans reprise (le « ou par téléphone » du grand modèle est inventé : absent du medium et du profil de niveau) ;
  « vous nous **écrivez** votre projet » (pub 01) : 4 transcriptions sur 4 et aucune fermeture de « d » -> affiché « écrivez ».
- Ce qu'il a dit autrement que le texte à lire (affiché tel quel) : pas de « Pour les » (« Particuliers dans l'Aube… »,
  « Entreprises et sites industriels… », « Projets définis… ») ; pub 01 : « par téléphone ou par e-mail » RETIRÉ (« en fait on ne dit
  pas téléphone ou e-mail », à l'enregistrement) -> puces téléphone / e-mail retirées ; pub 02 : « réactivité, professionnalisme ET
  respect des délais » ; pub 03 : « Particuliers comme industrie ». Commentaires hors texte écartés (« ok maintenant le script 2 »…).
- Plans recalés sur les mots dits : numéros des plan.py = texte PRÉVU (`voix/pNN.prevu.txt`), traduits par `o()` (`choix.recale`,
  alignement difflib ; un mot prévu non dit renvoie au mot dit suivant) ; `outils/recale_plans.py` a posé les o(…) une fois
  (plans d'avant dans `analyse/plan_pNN_avant_recale.py`).
- Plans écartés (05/11, vus aussi par la session TGC) : 42629 (la tablette : illisible), 39696 (panneaux sombres), 39684 (atelier
  flou), 2848 (calendrier « HOLIDAY » en anglais) -> 2847, 4806, 28901, 1440, 1457 (voir choix.py).
- Écarts au script prévus dans le texte à lire (pour que « POUR QUI » se dise) : « **Pour les** particuliers dans l'Aube… » (1),
  « **Pour les** entreprises et **les** sites industriels dans l'Aube**,** avec… » (2), « **Pour les** projets définis dans l'Aube. » (3) ;
  script 1 « (téléphone ou e-mail) » dit « **, par** téléphone ou **par** e-mail ».

## Décisions
- Style v4 de Diagonales (la leçon Meta du 04/11) : cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ;
  problèmes en plans Mixkit « Free », solution sur les vraies images du client (visite, avant / après de la même pièce).
- Carte bouton : tampon « SANS ENGAGEMENT » (le moteur mettait « GRATUIT », que le script ne dit jamais) — paramètre `stamp=` ajouté
  à kit_motion/motion.js (sans effet sur les autres clients).
- Zone sûre Meta : sous-titres ancrés par le bas (`style.css` : grand mot fini à y 1250), nom d'angle à y 306, cartes entre 300 et 1250.
- Musique : mêmes morceaux que Maisons de Demain / T&T, temps fort sur le logo ; pleine jusqu'au dernier mot + 0,4 s puis extinction
  en cosinus (`musique.versions(fin=…)`, ajouté le 05/11).
- Priorité : rang 5 dans `kit/priorites.py` (gelé tant que webserve travaille).

## Voix enregistrée : fins de mots, sous-titres, cartes (06/11, nuit)
- FINS DE MOTS : kit/fins_de_mots.py ne lit que les edl.json (webserve) -> `outils/fins_morceaux.py` (même règle : rush débruité
  DeepFilterNet en cache `travail/bt_voix_debruite.wav`, silence < voix − 40 dB, 50 ms après / 30 ms avant) ; 132 alertes sur les
  bornes de voix.py (réglées sur le rush brut : traînes coupées, ex. « …date de démarrage. » à −35 dB) -> `outils/bornes_fines.py`
  pose « a » / « b » de chaque morceau au vrai silence : occlusion (« vi-t-e », « Au-b-e » : son > −35 dB dans les 120 ms) et traîne
  brève (≤ 0,2 s : « r » final) gardées, RESPIRATION exclue (−42 à −55 dB, 0,3-0,5 s, laissée par DeepFilterNet), morceaux voisins
  d'une même prise coupés au point le plus bas (jamais de chevauchement) ; « b_fixe » / « a_fixe » = borne tranchée au profil
  (p01 m29 « rénovation ? » collé à la prise suivante : 47,44). Reste 12 alertes inaudibles -> `pubs/<pub>/coupes_verifiees.json`.
  Copies des voix.json avant bornes : `travail/voix_<pub>.avant_bornes.json` (bornes_fines repart d'elles).
- Chaîne complète : `outils/voix_complete.sh` (voix_enregistree.sh + fins_morceaux + ecoute_alertes) ; verdicts dans
  `pubs/<pub>/reprises_verifiees.json` (format de kit/doublons.py : liste {t, verdict, cas, note}).
- Sous-titres (voix dite vite) : `choix.pages_optimales(P)` (programmation dynamique sur la règle du moteur : page ≥ 0,42 s, dernier mot
  ≥ 0,25 s, pas de fin sur un mot-outil, coupes aux ponctuations ; le moteur réduit la taille d'une page longue, rien ne déborde) ;
  restent 2-4 derniers mots à 0,12-0,24 s par pub (débit : « Le plus dur n'est pas » en 0,74 s), pages toutes ≥ 0,56 s.
- Plans trop courts réglés : « on répond vite » écrit sous le logo (comme TGC), « proprement » + « délais annoncés » en un plan (seq),
  « mauvaise coordination et prestataire » en un plan, « qui ne répond pas quand il y a un imprévu » sur 10452, accroche p03 séjour ->
  couloir pro en un plan.
- Aperçus regardés : 2847 cadré sur le « 5 » (« MONEY » manuscrit hors cadre), 10452 sur la femme au téléphone (inn 2,8), 2244 bouton
  rouge au centre (x 0,60 ; la main frappe vers 8,5 s), 1459 sur l'ouvrier derrière l'ossature, 4714 sur la femme inquiète (x 0,67),
  visite : baignoire 60,5 s (avant : carreaux seuls), chambre 98,4 s (fenêtre et parquet). `couloir_apres` = en réalité AVANT (crépi,
  rideau fleuri) : jamais montré.
- Instantanés des cartes (bande grise provisoire) : titre de la carte bouton descendu à y 400 (touchait le logo d'angle 306-360) ;
  cartons de fin en lignes courtes (le texte passait sous le bouton / deux blocs se chevauchaient), bouton à y 1090.
- Rendus : `client Rayan/kit_motion/outils/file_rendus.sh` (journal `travail/rendus.log`), exports BT_Services_P0N_… dans exports/<pub>/.
- Exports définitifs (06/11, 01:20-01:32) : `exports/<pub>/BT_Services_P0N_<Sujet>_{astepahead,feelingblue,lightingupmyspace,penthouseview}.mp4`
  (-14,1 à -14,3 LUFS, crête ≤ -1,5 dBTP, aucune image noire) ; fin : musique pleine jusqu'au dernier mot + 0,4 s, extinction en
  0,5 s (mesuré sur p01). Refaits après lecture des planches : calendrier 2847 entré à 0,2 / 0,0 s (le feutre passait flou devant le
  « 5 »), p03 accroche 1440 entrée 0,5 (le casque cachait le visage), p03 « réactivité » 4908 cadré x 0,82 (téléphone en main).
- « Feeling Blue » (version feelingblue) : hors Epidemic, licence à obtenir avant diffusion (comme Diagonales / TGC).
