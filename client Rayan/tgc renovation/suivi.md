# TGC Rénovation — pubs Meta en motion design (Bouches-du-Rhône)

Demande du 2026-11-05 (≈ 02:08) : « nouveau client, TGC Rénovation ; même qualité, méthode, skills que les autres clients ; scripts et
assets dans le dossier ; pas prioritaire, ne pas gêner le montage de Reis (webserve) ni celui de BT Services ».
Puis : « plus de voix IA pour aucun projet : j'enregistre les voix off moi-même » -> texte à lire : `voix/a_lire.md`.

| Pub | Script (`script /bruno.md`) | Voix | Durée | Exports | État |
|---|---|---|---|---|---|
| p01_chantier_present | 1 — « Le chantier qui ne disparaît pas » | enregistrée par l'utilisateur | 42,3 s | `exports/p01_chantier_present/` | voix montée + contrôlée (reprises_verifiees.json) ; EXPORTÉE (4 musiques, -14,1/-14,2 LUFS, planches regardées) |
| p02_surface | 2 — « Gagner de la surface sans déménager » | idem | 37,7 s | `exports/p02_surface/` | voix montée + contrôlée ; EXPORTÉE (4 musiques, -14,1/-14,2 LUFS, planches regardées) |
| p03_direct_selectif | 3 — « Direct et sélectif » | idem | 35,2 s | `exports/p03_direct_selectif/` | voix montée + contrôlée ; EXPORTÉE (4 musiques, -14,1/-14,2 LUFS, planches regardées) |

## Fournis par le client (jamais modifiés)
- `script /bruno.md` : 3 scripts (hook, problème, solution ✔, preuve [indication d'images], pour qui, CTA).
- `asset/bruno/` : 89 photos, AUCUNE vidéo. Toitures (beaucoup, souvent en avant / après), charpentes neuves, façades et
  échafaudages, extensions et maisons livrées, terrasses bois, un appartement (parquet Versailles). Classement : `choix.py`.
- Logo : `asset/bruno/file_00000000f78c71f4aa1690a29741ee8a.png` (écusson « TGC — charpente · couverture · façade — devis &
  déplacement gratuit — 06 83 75 69 07 ») détouré sans retouche par `outils/logo_tgc.py` -> `img/logo_full_*` (écusson entier :
  cartes logo et fin) et `img/logo_mark_*` (le haut : toit + TGC + bandeau rouge : logo d'angle).
- **06/11 soir — écusson RÉNOVATION** (l'utilisateur : « deux corps de métier différents : un logo pour la toiture, un logo qui met en avant
  la rénovation ; un numéro pour chacun ») : l'écusson fourni est celui de la TOITURE (06 83 75 69 07 = numéro toiture, gardé par TGC JF
  Toiture). `outils/logo_renov.py` -> `img/source_logo_renovation.png` : même écusson, bandeau « RÉNOVATION • EXTENSION • SURÉLÉVATION »
  et « Tel: 06 15 30 70 65 » (numéro rénovation) ; fond du bandeau / de la plaque refait ligne par ligne (aucun fantôme), Open Sans
  (`fonts/`, OFL) calée sur l'original, numéro en arc comme l'original. Puis `outils/logo_tgc.py img/source_logo_renovation.png 1`
  -> `img/logo_*` (mêmes dimensions : cartes inchangées). Anciens fichiers : `img/avant_renov_0611/`. Les 3 pubs RE-EXPORTÉES le 06/11
  (19:51, 19:54, 19:56 ; planches + carte logo / carton de fin regardés en pleine taille). Comparaison : `analyse/logos_toiture_vs_renovation.jpg`.
- Images ÉCARTÉES : #062-#064 (retouchées / générées par IA : toit orange irréel, logo incrusté, avant / après identiques — une fausse
  preuve dans une pub serait trompeuse), photos à bulles de légende, collages, captures d'écran.

## Thème
`theme.json` : noir de l'écusson `#111213`, rouge du toit `#d0201a` (mesuré `#c80401`), transition « toit » (le toit du logo qui
monte), zone « bouches-du-rhône ». `style.css` : texte BLANC sur les boîtes rouges (noir sur ce rouge = contraste 3,5), sous-titres
ancrés par le bas (zone sûre Meta, comme BT Services).

## Découpage (à caler sur la voix enregistrée ; méthode v4 Diagonales : cartes animées seulement logo + fin, le reste en images
réelles — photos du client avec mouvement lent, problèmes en plans Mixkit « Free »)
### p01 — le chantier qui ne disparaît pas
- Accroche (VIDÉO) : « extension ou surélévation dans les Bouches-du-Rhône ? » -> plan Mixkit en mouvement (maison / chantier) + étiquette
  de lieu ; « le vrai risque n'est pas le prix » -> devis / argent ; « l'entreprise qu'on ne voit plus au bout de 3 semaines » -> chantier
  désert, calendrier.
- Problème : ouvriers un jour sur deux, chef de chantier qui ne répond plus (téléphone), « personne ne sait quand ça finit » (sablier),
  « qui vous couvre ? » (couple inquiet).
- Solution : carte logo sur « TGC Rénovation » ; « rénovation générale, extension ou surélévation » -> ext_avant -> ext_apres, surelev ;
  ✔ devis 48 h (puce) ; ✔ décennale 10 ans -> toit_avant -> toit_apres ; ✔ interlocuteur + présence sur site -> couvreur, echaf_* ;
  ✔ devis poste par poste -> plan Mixkit du devis.
- Preuve (non dite) : avant / après posés sous la solution et « pour qui » (étiquettes AVANT / APRÈS) — aucune phrase de client
  inventée (le script en demande une : à fournir par le client).
- Pour qui : fac_avant -> fac_apres ; « pas adapté aux petits travaux » -> plan Mixkit d'une petite réparation.
- CTA : bouton « En savoir plus » sur une réalisation ; « date de démarrage » -> calendrier ; « vos nouveaux m² » -> maison livrée ; carte de fin.
### p02 — gagner de la surface sans déménager
- Accroche (VIDÉO) : « maison trop petite ? » -> famille à l'étroit / cartons ; « frais de notaire et nouveau crédit » -> signature, calcul ;
  « extension ou surélévation » -> surelev, ext_apres.
- Problème : déménager (cartons), quitter son quartier ; « à qui confier un projet aussi gros ? » ; « qui garantit le résultat ? ».
- Solution : logo ; « conçoit et réalise votre agrandissement » -> charpente_neuve, surelev_bois, ext_apres ; ✔ puces.
- Preuve (non dite) : avant / après de l'extension (ext_avant/apres, fac_avant/apres) ; surface gagnée et durée : pas de chiffres fournis.
- Pour qui / CTA : « démarches d'autorisation de plusieurs semaines » -> plans / papiers ; « pas en plein hiver » -> pluie sur un chantier.
### p03 — direct et sélectif
- Accroche (VIDÉO) : « extension, surélévation ou rénovation complète » -> trois images rapides (surelev, ext_apres, appart_fini).
- Problème : manque de suivi, devis flous, artisans mal coordonnés.
- Solution : logo ; ✔ devis détaillé ; ✔ décennale ; ✔ suivi du 1er rendez-vous à la fin ; ✔ qualité constante, équipe sur site
  (couvreur, parquet_pose -> parquet_fini, indus_avant -> indus_apres).
- Preuve : « budget annoncé / budget final » demandé par le script : pas de montants fournis -> rien d'inventé.
- Pour qui : « budget supérieur à [X] € » non rempli dans le script (voir `voix/a_lire.md`).

## Voix enregistrée (05/11, 19:20)
- Déposée dans Téléchargements (« Spot & Choo’s Canggu 3 / 4.m4a ») -> copiée dans `voix off/` : `tgc_voix_A.m4a` (3 min 42 : scripts
  1, 2 et le début du 3 ; coupé « parce qu'il manquait un truc ») et `tgc_voix_B_fin_script3.m4a` (42 s : la fin du script 3).
- PREUVE : l'utilisateur n'a pas lu la partie preuve -> « fais comme si elle n'existe pas » ; les preuves (photos avant / après du même
  chantier) sont glissées TOUT AU LONG de la pub, sous les phrases (solution, pour qui, appel), jamais en partie à part.
- Montage (05/11 soir) : `travail/voix_AB.wav` = A + 2 s + B (B commence au morceau 104 de `travail/voix/tgc_voix_AB.json`) ;
  `pubs/<pub>/voix.json` (tempo 1.0 : il parle déjà vite) ; doutes tranchés à l'écoute isolée + spectre : `travail/ecoute_doutes.txt`,
  `ecoute_et.txt`, verdicts dans `pubs/<pub>/reprises_verifiees.json`. Écarts au texte à lire : « Propriétaires… » sans « Pour les » ;
  « Extension, surélévation de A à Z » (pas de « ou ») ; « conçoit, réalise » (pas de « et ») ; « Commencer dès maintenant » ;
  script 3 : PAS de « Chez TGC Rénovation » -> le logo arrive sur « Devis gratuit sous 48 heures », écrit au-dessus de lui ; budget
  dit : « supérieur à 30 000 euros ». Prises : p02 « Maison trop petite » = m58 (la dernière, m62, est entendue « mais entre petites ») ;
  « Suivi régulier » = m76 (m77, m78 entendues « suis les… », « suivez »).
- Whisper bloqué 14 min sur une vérification réseau (doublons.py, 05/11) -> `HF_HUB_OFFLINE=1` dans les outils.
- Sous-titres : il parle vite -> `choix.pages_lisibles(P)` (pas de fin de page sur un mot-outil ni un nombre) + `pages=[…]` imposées
  sur les groupes de sens ; tenue de fin 1,1 s (`BT services/outils/fin_tenue.py`).
- Preuves glissées dans la pub (pas de partie à part) : p01 toit avant / après (décennale), façade avant / après (pour qui) ; p02
  extension avant / après (accroche), toit du village début / fin, façade avant / après ; p03 toiture industrielle avant / pendant /
  après (suivi), parquet en cours / fini, extension avant / après (« budget supérieur à 30 000 € »).
- Aperçus regardés (05/11 soir) : remplacés -> p01 « Les ouvriers viennent un jour sur deux » = 1587 (immeuble en chantier désert au
  couchant ; 1457 ne montrait que le sol), « le chef de chantier ne répond plus » = 10452 recadré sur la femme au téléphone (inn 2,8,
  x 0,32 -> 0,44), « on cale votre date de démarrage » = PHOTO du client echaf_rue (échafaudage + goulotte : le chantier qui démarre ;
  la tablette 42629 était illisible) ; p02 4701 recadré sur le visage (inn 6,5) ; p03 accroche = 1440 (l'ouvrier met son casque face
  caméra ; 39684 = atelier flou), « les tarifs des matériaux » = 1457 cadré sur la pile de briques (39696 = panneaux sombres).
- Cartons de fin refaits pour l'écusson (plus haut que les logos des autres clients) : theme fin_w 470, fin_zdy 395 ; ly 310, titre 790,
  bouton 1060 (tout dans la zone sûre 300-1250) ; carte logo ly 700. Vérifié en instantanés (snapshots/).
- Gardien des priorités : le ffmpeg d'un aperçu TGC qui lisait client Rayan/stock/ était classé rang 5 -> aperçu TGC gelé derrière
  son propre décodage (20:21). Contournement : `stock_tgc/` = liens durs des plans du stock (choix.MK). Correctif dans
  kit/priorites.py (chemins stock/ et kit_motion/ ignorés) : pris en compte au prochain démarrage du gardien (pas redémarré : il sert à
  toutes les sessions).
- Rendus : `outils/rendus_tgc.sh` (= file_rendus.sh avec attendre_tour.py) ; exports TGC_Renovation_P0N_… dans exports/<pub>/.
- Exports (05/11, 21:26) : `exports/<pub>/TGC_Renovation_P0N_…_{astepahead,feelingblue,lightingupmyspace,penthouseview}.mp4`.
  Corrigé après les planches : étiquette « bouches-du-rhône » cachée par le logo d'angle (143 px de haut) -> `choix.pin_sous_logo`
  (y 466) et puces avant / après à 556 ; carte logo trop brève (nom dit en 0,5 s) -> p01 « [logo] gère », p02 « [logo] conçoit, »
  écrits sous le logo (ly 480, texte 1080 sous le trait rouge) ; p03 le plan d'architecte 1439 (0,7 s, caché par la transition)
  retiré : l'avant / après de l'extension part de « Projets définis ».

## Plans (05/11, avant la voix)
- `pubs/<pub>/plan.py` écrits : chaque mot visé par son TEXTE (`choix.ancre` : `ix("devis", 2, apres=…)`), donc recalés tout seuls sur
  la prise gardée ; « avec un budget supérieur à … euros » (script 3) facultatif (`opt=True`).
- Essai à blanc sur une voix fictive minutée (scratchpad `essai_plans.py`) : ancrages OK, tous les mots affichés, aucun plan trop court
  ni en double. Alertes « sous-titre trop bref » à revoir sur la vraie voix.
- Plans Mixkit retenus (`choix.S` + `MK(id)` dans les plans) : 1459 (accroche p01), 39684 (accroche p03), 4533, 2459 (chantier
  abandonné), 1457, 10452, 28901, 4714, 4526, 241, 39692, 28902, 42629, 4737, 4701, 1439, 4904, 600, 4517, 1436, 39696, 939 (quartier),
  42119 (accroche p02 : on fait les cartons), 42137 (le carton scellé) ; tous téléchargés dans client Rayan/stock/ (licence revérifiée).
  ÉCARTÉS : 4523 / 4762 (familles sur un canapé : joyeux et spacieux, pas « à l'étroit »), billets en dollars, calendriers écrits en anglais (« HOLIDAY », « MONEY »), neige d'une rue
  canadienne (3323 de BT) -> pas pour les Bouches-du-Rhône.

## Priorité
Rang 6 dans `kit/priorites.py` (« tgc renovation », 05/11) : gelé dès que webserve (4) ou BT Services (5) travaillent. Recherches
Mixkit : `outils/mixkit_poli.sh` (se met en pause tant qu'une autre session cherche sur Mixkit).
