# PRO&TOIT — pubs Meta en motion design (Cameron, couvreur « de père en fils depuis 20 ans », Manche)

Demande du 2026-11-14 : « nouvelles pubs pour un nouveau client de Mathis (Cameron) ; crée un dossier dans Client Mathis ; zip des assets,
voix off enregistrées et script = les 3 derniers téléchargements ». Même méthode que `Client Mathis/Maykael/` (voix enregistrée par
l'utilisateur, moteur `client Rayan/kit_motion`, skill `monter-pub-clients-rayan`).

| Pub | Script | État |
|---|---|---|
| p01_seau_salon | 1 — « Le seau dans le salon » | 47,0 s, 14 plans — LIVRÉE 15/11 |
| p02_apres_tempete | 2 — « Après la tempête, on sonne à votre porte » | 49,3 s, 12 plans — LIVRÉE 15/11 |
| p03_karcher | 3 — « Ne passez pas le Kärcher sur votre toit » | 41,9 s, 11 plans — LIVRÉE 15/11 |
| p04_test_10_secondes | 4 — « Le test de 10 secondes » | 39,9 s, 14 plans — LIVRÉE 15/11 |
| p05_pere_en_fils | 5 — « De père en fils » | 44,0 s, 12 plans — LIVRÉE 15/11 |
| (5 bis) | « Le devis qui dit tout » | PAS ENREGISTRÉ (texte prêt : voix/p06.prevu.txt) |

## Client (script)
PRO&TOIT, Cameron couvreur, 20 ans d'expérience de père en fils ; couverture, zinguerie, démoussage (produit pro fabriqué en France,
15 % de remise en ce moment), réparation après tempête, peinture ; assurance décennale ; déplacement et devis gratuits, devis détaillé
étape par étape (description, mise en place du chantier, prix, garanties ; 30 % à la signature, solde à la facture) ; Saint-Lô,
Granville, Cherbourg, Isigny-sur-Mer. Appel à l'action : le formulaire.

## Fichiers
- Script : « Script 1 _ cameronn.md » (6 scripts) ; texte prévu par pub : `voix/pNN.prevu.txt`.
- Voix : `voix off/Script Cameron.m4a` (7 min, 48 kHz mono, tous les scripts à la suite avec reprises).
- Assets : `asset/` (zip du 11/11 décompressé par ditto : le nom du logo « carré » est mal encodé pour unzip ; jamais modifiés),
  39 photos (HEIC / JPG / PNG) + logo ; AUCUNE vidéo. JPEG numérotés `asset_num/pNNN.jpg` (`outils/photos.py`), planches
  `analyse/planche_*.jpg`, loupes `analyse/loupe_*.jpg`. Étiquettes vérifiées et écartés : docstring de `choix.py`.
- ⚠ On ne sait pas lequel des hommes des photos est Cameron : aucune photo présentée comme « lui » ou « son père ».
- p039 (lance sur un toit de tuiles, moitié nettoyée) ressemble à du haute pression : jamais dans la pub 03 (anti-Kärcher).
- Stock : Pexels `stock_pexels/` (`analyse/pexels/*.jpg` = planches des candidats), Mixkit commun par `stock_my/`.
- Musiques : `musique/` = liens durs des 4 morceaux de Maykael (Feeling Blue : licence hors Epidemic à obtenir).

## Logo et thème (14/11)
- Logo fourni : JPEG 2363 px, noir + turquoise #12a19b sur blanc uni -> démélange exact (`outils/logo_protoit.py`), parties séparées
  par formes connexes (maison-marteaux / PRO&TOIT / slogan). Planche REGARDÉE : `img/logo_full_light_planche.jpg` (bords nets,
  aucun liseré ; ne jamais poser le logo sur un fond turquoise : il disparaît).
- `theme.json` : turquoise #12a19b + nuit #141617, transition « toit » (toit à 45° comme la maison du logo), texte foncé sur les
  boîtes turquoise (contraste 5,8) ; logo d'angle = maison + PRO&TOIT blanc/turquoise ombré, 300 px ; étiquette de lieu à y 470.

## Chaîne de la voix (ordre)
1. `zsh "Client Mathis/Cameron/outils/morceaux.sh"` (morceaux aux vrais silences, transcrits seuls) -> `travail/voix/Script Cameron.txt`.
2. Lire les morceaux, écrire `travail/voix_<pub>.avant_bornes.json` (dernière bonne prise).
3. `zsh "Client Mathis/Cameron/outils/voix_complete.sh" <pubs…>` puis trancher TOUTES les alertes à l'écoute isolée.
4. plan.py -> bake.py -> instantanés -> `kit_motion/outils/file_rendus.sh` (une seule file) -> planches de l'export.

## Voix (14/11) — « Script Cameron.m4a », scripts 1 à 5 à la suite (229 morceaux : travail/voix/Script Cameron.txt)
Listes : `travail/voix_<pub>.avant_bornes.json` (dernière bonne prise ; notes par morceau). Choix forcés : `travail/choix_force_1/2.txt`.
- « couvreur » partout (Whisper « coureur » ; choix forcé +5 à +16) ; PRO&TOIT dit « pro et toit » (EN PLUS « et » = normal).
- p01 : « regarderiez » = prise 30 (égalité) ; « seau » (égalité avec « son ») ; m82 coupé à 139,02 après « mer, » (fin refaite en 86).
- p02 : accroche = prise 94 « LES inconnus sonnent… réparer votre toit » (« sonnent » mâché ; la 89 dit « PRÉparer ») -> à réécouter.
- p03 : « donc la mousse revient vite » (« plus » pas dit ; « Donc » au début de 154, sauté par la 1re transcription) ; m158 fini à 282,49.
- p04 : « tuile » = prise 174 (176 dit « file ») ; m185 « il se DÉPASSE » -> coupé après « signes, » + « il se déplace gratuitement » du
  script 2 (117) ; REPRISE CACHÉE au début de 185 (« Si vous a… ») -> début 338,21 ; « Cherbourg / et Isigny-sur-Mer » = 130-131
  (script 2 : la prise 193-194 n'a pas de pause entre « mer » et « rem(plissez) », garde-fou BLOQUANT).
- Garde-fou des coupes vert sur les 5 ; doublons 0 ; verdicts : `pubs/<pub>/reprises_verifiees.json`.

## Plans (14/11)
- Cartes : logo (« CAMERON, COUVREUR » / « CHEZ PRO&TOIT, ») + carton de fin seulement (retour v4 Diagonales, comme Maykael) ; la zone
  = une réalisation finie + étiquette « manche » (`choix.zone_photo` ; la carte de la Manche `carte_zone` existe mais n'est plus utilisée).
- Stock Pexels (`stock_pexels/`) : 6944077 / 6944078 (le même homme, la nuit ; son réveil dit 4:40 -> hors cadre), 4458918 (pluie
  la nuit), 26793259 (goutte), 39918375 (l'eau qui goutte du toit), 38748309 (gouttière), 3864101 (tempête), 5470906 (sonnette),
  6406114 / 6406085 (le même inconnu au portail), 3610831 (nuages), 38949053 (échelle), 8478946 (prix écrit), 9245565 / 8242982
  (haute pression), 5018919 (tuiles usées), 33476223 (il sort voir la maison), 7822026 (document rempli), 34704438 (silhouette sur une
  charpente, anonyme). Mixkit : 28902 (réveil), 28901 (sablier), 4737, 241. ÉCARTÉS : 3696025 (seau DEHORS), 2847 / 2848 (« MONEY »,
  « HOLIDAY » écrits), 13361432 (couvreur minuscule, flou en vertical).
- Plaque de l'utilitaire : hors cadre (p018 recadré). Contrôle coupes/animations : 0 cas sur les 5.
- Sous-titres : quelques dernières pages à 0,18-0,24 s (voix rapide, phrases d'un souffle) — mots clés gardés longtemps.

## Exports (15/11) — `exports/<pub>/PROTOIT_PNN_<Sujet>_<musique>.mp4`, 4 musiques par pub, -14 LUFS, crête ≤ -1,5 dBTP
- Planches de chaque export REGARDÉES (`pubs/<pub>/build/planche_export_*.jpg`) ; p01 re-rendu une fois (photo de zone trop « ciel »).
- Masquage par la musique : `kit/masquage_mix.py` lisait 0 bande-son (noms kit_motion) -> contrôle refait via liens mix_A_… :
  19 mots perdus aux niveaux de Maykael -> musique 15-16 dB sous la voix (Feeling Blue 18), aigus -6 dB > 900 Hz pendant la parole,
  bruitages sur un mot baissés (`choix.aigus`, `choix.sons_sous_voix`) -> 6 écarts restants = variantes d'écriture de Whisper
  (Isigny / Issy, regarderez / regarderiez, Grandville) ; seul « Cameron » un peu sali sous Feeling Blue (p01, carton qui l'affiche).
  Changer encore la musique = plan.py puis export.py (aucun nouveau rendu).
- À réécouter par l'utilisateur : p02 « les inconnus SONNENT » (mâché, seule prise sans « préparer ») ; p04 raccord « Si vous avez vu
  l'un de ces signes, | il se déplace gratuitement » (deux prises).
- « Feeling Blue » : hors Epidemic, licence à obtenir avant diffusion payante (comme Maykael / Diagonales).

## 16/11 — p04 « Une tuile qui a glissé » : le « é » était AVALÉ (retour de l'utilisateur, « à 5 s on n'entend pas la fin du mot »)
- Pas une coupe : la PRISE 174 disait « gliss' » (é de 40 ms à -28 dB). Choix forcé glissé / gliss' (a priori retiré) : 174 -4,2,
  176 +4,8. Relecture, texte_attendu (« agglise ») et masquage l'avaient signalé ; je l'avais écarté en retranscrivant le RUSH (Whisper
  complète le mot) et j'avais choisi 174 sur le seul mot « tuile / file ».
- Corrigé : « Une tuile » (174, fin 317,795) + « qui a glissé. » (176, début 319,985) raccordés dans la fermeture du « k » de « qui »,
  gap 0, +3,6 dB sur 176 (prise 2,8 dB plus basse) ; garde-fou BLOQUANT par construction -> VALIDÉ À L'ÉCOUTE PAR L'UTILISATEUR
  (coupes_verifiees.json, extraits travail/ecoute/) ; export : « Une tuile qui a glissé » dans les 4 versions, choix forcé +1,7 (avant -5).
- Nouveau contrôle `kit/fins_avalees.py` (dans outils/voix_complete.sh) passé sur les 5 pubs : candidats « coucher », « région »,
  « gratuitement », « d'expérience », « chercher » vérifiés au TÉMOIN (autres prises du même texte) -> au niveau de leurs sœurs / même
  score dans toutes les prises : rien à corriger. Seul « glissé » était réel.
