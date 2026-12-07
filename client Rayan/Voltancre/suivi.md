# Voltancre — pubs Meta en motion design (bornes de recharge, Haute-Savoie / Genevois)

Demande du 2026-11-06 (≈ 20:20) : « nouveau client, Voltancre ; tu as le script, le logo et ma voix enregistrée ; on a zéro asset, on
fait sans : prends tous les assets dont tu as besoin dans les fichiers des autres entreprises pour bien illustrer ; même qualité que
le reste, très bonne qualité ». Fichiers déposés par l'utilisateur dans `client Rayan/Voltancre/` (rangés le 06/11) :
`script/voltancre_scripts.md` (« steeve low tiket .md » : 3 scripts), `voix off/voltancre_voix.m4a` (« Spot & Choo’s Canggu 8.m4a »,
379 s, les 3 scripts à la suite avec reprises), `asset/logo_voltancre.jpeg` (WhatsApp).
Moteur commun `client Rayan/kit_motion` (skill `monter-pub-clients-rayan`), chaîne voix enregistrée de BT Services / JF Toiture / Alpes.

| Pub | Script | Durée | État |
|---|---|---|---|
| p01_borne_2_jours | 1 — « Votre borne en 2 jours, sans frais cachés » (particuliers) | 81,4 s | **EXPORTÉE 06/11 21:41** (4 musiques, -14,1/-14,2 LUFS, planches regardées) |
| p02_parc_bornes | 2 — « Un parc de bornes sans casse-tête » (régies, syndics, PME) | 73,3 s | **EXPORTÉE 06/11 22:09** (re-rendue : `ix("sur", apres=cl + 1)` = « cliquez SUR » -> immeuble 3 s trop tôt ; planches regardées) |
| p03_expertise | 3 — « L'expertise qui rassure » | 66,3 s | **EXPORTÉE 06/11 21:53** (planches regardées) |

## Client
Deux électrotechniciens (30 ans d'expérience), habilités IRVE P1-P3, programme ADVENIR, décennale, SAV / maintenance ; Vulbens,
Valleiry, Genevois, Haute-Savoie. Logo : 7 disques de métal brossé (la prise de recharge Type 2) + arc, lueur orange.

## Logo et thème (06/11)
- `outils/logo_voltancre.py` : détourage sans redessin (métal = opaque, lueur orange démélangée du blanc : elle redevient une lueur
  sur fond sombre) -> `img/logo_full_*` (tout), `logo_mark_*` (disques), `logo_nom_*` (nom + slogan), `logo_coin_light.png` (« VOLTANCRE »
  en BLANC ombré pour l'angle, les 7 ronds du « O » gardés).
- `theme.json` : orange de la lueur `#f5901e` + graphite `#14171b`, transition « chevron », zone « haute-savoie · genevois » ;
  `style.css` : texte FONCÉ sur les boîtes orange (blanc sur orange illisible), sous-titres ancrés par le bas (zone sûre).

## Images (AUCUN asset du client)
- Les autres clients de l'agence (BTP) n'ont presque rien d'électrique ; Mixkit : les plans de recharge sont « Restricted » (refusés).
- -> **Pexels** (licence Pexels : usage commercial, modification, sans attribution) : identifiants trouvés par les pages de recherche
  (lues par WebFetch : curl est bloqué par l'anti-robots), vignettes / images tirées du CDN, fichiers par
  `https://www.pexels.com/download/video/<id>/` (4K si dispo). Outil : `outils/pexels.py planche|prendre` ; planches
  `analyse/pexels/*.jpg` ; fichiers `stock_pexels/pexels_<id>.mp4` (39 plans, 06/11) ; `choix.PX(id)`.
- Plans clés : 27421573 (il branche sa voiture), 10664445 / 10664446 (armoire électrique rouillée, fils emmêlés = tableau non
  conforme), 34572318 (câblage au mur), 18780266 (technicien, multimètre), 6312477 (prise Type 2 = le logo), 4818143 (elle attend la
  recharge), 38600106 (lac d'Annecy vu du ciel = Haute-Savoie), 33350039 (immeubles neufs, collines), 19217892 / 3934356 (parkings).
  Quelques plans n'existent qu'en 1080p paysage (9790000, 9790002, 9790138, 9790139, 28886877, 4304754…) : gros plans seulement.
- Mixkit « Free » du stock commun pour les peurs : 25595, 4533, 4508, 4701, 10452, 2459, 1587, 241, 4714, 4517, 4526, 1442.
- Coverr : peu de vrais plans, beaucoup de vidéos générées par IA (« coverr-temp ») : écarté.

## Voix (06/11)
- `outils/morceaux.sh` (166 morceaux), listes `travail/voix_<pub>.avant_bornes.json` (dernière bonne prise), `outils/voix_complete.sh`.
- Choix forcé (`kit/choix_force.py`, en lot : scratchpad choix_lot.py) : « Particuliers », « à installer », « adhésion » OK ; Vulbens /
  Valleiry / Genevois = Whisper ; script 2 : m121 / m123 disent « PLUS VITE on cadre le projet » -> m119 (« plus tôt ») + m124 ;
  « décrivez VOTRE SITE » (dit tel quel, affiché tel quel) ; « borne de recharge » souvent entendu « bande » (prononciation rapide de
  « borne de ») : gardé, à faire écouter à l'utilisateur.
- À RÉENREGISTRER (demandé le 06/11 ~20:33) : script 2 « Vous avez un interlocuteur qui suit le projet du début à la fin. » (dit
  « du début au fin… à la fin », aucune coupe propre), « Contrat de maintenance et devis rapide. », « Contrat de maintenance et service
  après-vente. » ; script 3 « Service après-vente et contrat de maintenance. » (« contraintes » : il s'était repris dans le script 1) ;
  facultatif script 1 « Aide aux démarches administratives, programme ADVENIR. ».
- Bornes : la chaîne avance les débuts sur l'inspiration (0,3-0,4 s) et prolonge certaines fins jusqu'à la prise suivante (« Genevois » :
  1,3 s de blanc) -> `a_fixe` (inspiration ramenée à 0,15 s) / `b_fixe` (0,10 s après le mot, mesuré sur le rush débruité à -45 dB).

## 06/11 soir — sans réenregistrement
- L'utilisateur (21:05) : « non c'est bon, fais avec ce que t'as déjà » -> les 3 « contrat de maintenance » (entendus « contraintes ») gardés,
  sous-titres « contrat » ; ADVENIR = 1re prise (m54) ; « du début au fin » : raccord « du début | à la fin » (m91) essayé -> entendu
  « lui, à la fin » 3/3, écarté ; m90 coupé après « projet » (b_fixe 211,60, avant le « d » de « du » ; « …qui suit le projet. » 3/3).
- Planche de la p01 (1er export) : 3 plans faibles remplacés (« recharger votre voiture » et « Voltancre installe » presque noirs :
  13919859 / 13919860 -> 4817953 / 34572318 ; « vite et sans souci » flou : 4818166 -> 9790134 ; « c'est l'installation » -> 5391403).
  Même défaut évité en p02 (« décennale » : 13919860 -> 4817953) ; p03 « proprement » : 4818166 (reflet illisible) -> 4817952.
- Cartons de fin p02 / p03 trop longs (le texte passait sous le bouton ; p02 : `ix("adapte")` tombait sur « Pas ADAPTÉ aux demandes ») ->
  le carton ne prend que la fin de la phrase (« plus vite on planifie… », « c'est un tableau aux normes… »), le début reste sous-titré.

## 07/11 — logo refait + voix redécoupée au temps exact
- Retour : « tu as détouré le logo comme de la merde, fais propre et ne refais plus jamais l'erreur » (logo envoyé sur fond noir ->
  `asset/logo_voltancre_fond_noir.png`). `outils/logo_voltancre.py` v2 : 7 disques recalés (rayons 109,7-109,9 / 68,4-68,7 / 75,2),
  creux des lettres remplis de blanc dans le fichier client -> transparents (ronds du « O » gardés), bords exacts, frange lavande
  retirée ; v1 dans `outils/logo_voltancre_v1_fond_blanc.py` + `img/avant_0711/`. Planche : `img/logo_full_light_planche.jpg`.
- Garde-fou des coupes (kit/garde_coupes.py, branché à l'export) : la voix montée par l'ancien voix.py (« -ss » sur le .m4a = +40 ms)
  mordait sur l'attaque suivante à p01 174,25, p02 227,86, p03 339,46 -> voix.py relancé (découpe exacte) ; p01 : dernier morceau
  fini à 174,05 (b_fixe, avant « Ok, script 2 ») ; p02 211,60 « …qui suit le projet. | du » (aucun silence) : VALIDÉ par l'utilisateur
  (`pubs/p02_parc_bornes/coupes_verifiees.json`, extrait `travail/ecoute_p02_suit_le_projet.wav`).
- File : `outils/file_logo_0711.sh` (voix -> mots -> fin tenue -> contrôles -> garde-fou -> rendu + export), journal `file_logo_0711.log`.
- **Ré-exportées 07/11** (mêmes noms, 4 musiques, garde-fou passé à l'export) : p01 22:01 (82,5 s), p03 22:12, p02 22:29 ; -14,1/-14,2 LUFS ;
  planches de l'export regardées (coin, carton logo, carton de fin). Reste signalé : p01 « qui veulent installer une BORNE » — gros mot
  visible 0,24 s (seuil 0,25).
