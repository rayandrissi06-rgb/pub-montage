# GhattRenov — suivi

## Demande (2026-10-30)
- Nouveau client « Gatrenov » : dossier `gatrenov/` (assets du Drive `GhattRenov Assets/` = 135 photos de chantiers, AUCUNE vidéo ;
  `vidéo de ref/` ; script `VERSION 1 _ L'angle « Le calcul que personne ne vous montre ».md` = 3 versions).
- « Suivre au maximum le style de montage de la vidéo de référence » (très différent de tout ce qu'on a fait) ; voix générées avec
  le MCP Epidemic ; relire les skills et règles des autres projets.
- Réponses de l'utilisateur : « GRCB » du script = ancienne société -> **GhattRenov** partout ; « un projet d'au moins [X] € » ->
  **5 000 €** ; **seulement la version 1 pour l'instant**.
- Demande écartée : ne pas montrer de personnes « de type maghrébin ». On ne trie pas les gens sur leur origine supposée ; les photos
  du client utilisées montrent les pièces et les chantiers, pas de personnes reconnaissables (dit à l'utilisateur).

## Style retenu (analyse/style_reference.md)
Pas de sous-titres ; logo-fenêtre à l'ouverture et au pivot ; filés de caméra, iris bleu, avant / après à rideau ; téléphone TENU EN
MAIN (plan Mixkit 42636 détouré : `outils/main_tel.py` -> `img/main/`) avec une interface d'app claire ; capitales fines espacées
(Montserrat 300) ; carton final bleu pâle qui se dissout dans le logo. Palette de la référence (bleu nuit, lime, bleu pâle).

## Pub 01 « Le calcul » (`pubs/p01_calcul/`)
- Voix : Edward (Epidemic, fr), 69,8 s, 193 mots/min ; texte `voix/p01_calcul.voix.txt` (nombres en lettres, « Gatt Rénov »).
  Contrôles : reprises_fines, doublons, texte_attendu — toutes les alertes écoutées isolément, verdicts dans
  `pubs/p01_calcul/reprises_verifiees.json` (aucune vraie reprise). « Angel » est dit à la française (comme « Angèle »).
- Écarts au script : nom GhattRenov ; [X] = 5 000 € ; « [Si vrai : X chantiers par mois] » non dit ; « [budget prévu vs budget
  final] » non montré (aucun chiffre réel) — la preuve = vrai avant / après de la douche (G107 -> G108) ; « depuis 2001 » gardé.
- Plans libres : électricien, plombier, plaquiste et remise de clés n'existent qu'en « Restricted » sur Mixkit -> deux ouvriers casqués 1436 (1457 écarté : aucun ouvrier visible),
  vissage de plaque 39692, écriture au crayon 25595 ; le reste = stock déjà vérifié (`client Rayan/stock`) + photos du client.
- Musiques (Epidemic, `musique/`) : Looking For A New Start, Just Carry On, Under Cover, Painting (pop claire 110-116 bpm, comme la réf).

## À demander au client
- Le vrai logo et les couleurs de GhattRenov (logo et palette actuels PROVISOIRES : `theme.json`, emblème dessiné dans gat.js).
- Les chiffres d'un vrai chantier (budget prévu / final) si on veut la preuve chiffrée du script.

## Nouveau script (2026-11-02) — 3 vidéos, voix ENREGISTRÉE
- L'utilisateur : l'ancien script « n'allait pas du tout » -> `ghat renov .md` (scripts 1 « Un seul interlocuteur », 2 « Le devis qui
  n'explose pas », 3 « Acheteurs récents ») ; voix enregistrée par lui avec les reprises : `Spot & Choo’s Canggu 2.m4a` (225 s, les
  3 scripts à la suite, « Ok, script 2 maintenant ») ; musique = la 2e de la v1 (**Just Carry On**, `carry_on.wav`) ; **script 2 SANS
  musique**. La pub 01 « le calcul » (ancien script, voix Edward) est remplacée.
- Morceaux : `travail/voix/brut.json` (outils de Diagonales `morceaux_brut.py`) ; voix montées par `pubs/sN/voix.json` (dernière bonne
  prise, tempo 1,06) ; chaîne `outils/voix_enregistree.sh sN…` ; verdicts dans `pubs/sN/reprises_verifiees.json`.
- Écarts / corrections : script 1, il dit « depuis plus de **30** ans » -> « Depuis plus de 20 ans, » pris dans la prise du script 2
  (m39), m5 commencé au vrai silence 15,04 s (14,78 s, posé d'après Whisper, gardait le « …ans » de « trente ans » : « temps » entendu
  par l'utilisateur à 13 s, corrigé le 2026-11-02) ; « à Z » est un morceau séparé (m6, trouvé par texte_attendu) ; coupe avant « sans engagement » au
  vrai silence 83,60 s (83,24 tombait dans « heures ») ; « Appartement ou maison ? » absent de ses 4 dernières prises -> non dit ;
  script 3 « un bien à rénover » : le « à » est avalé dans toutes les prises (dit à l'utilisateur) ; « un interlocuteur » (sans « seul »).
- Pubs : `pubs/s1_interlocuteur` (31,6 s), `pubs/s2_devis` (35,0 s, pas de musique : `VERSIONS = {"SansMusique": {}}`),
  `pubs/s3_acheteurs` (27,6 s). Nouveaux écrans gat.js : contact (un seul interlocuteur), estim (gratuite, sous 48 h), budget (prévu /
  réel qui déborde, sans chiffre), banque `simple` (loyer + crédit chaque mois, « les deux en même temps »), app `items`, chiffrage
  `tOubli`, form `nb=False` ; carton final `size`.
- Exports : `exports/sN_…/GhattRenov_ScriptN_…_{CarryOn|SansMusique}.mp4`.
- 06/11 soir — l'utilisateur : « enlève la musique des deux dernières créas » (compris d'abord « élève » : corrigé) -> **scripts 2 ET 3
  SANS musique** (`s3_acheteurs` : `VERSIONS = {"SansMusique": {}}`, export `GhattRenov_Script3_Acheteurs_SansMusique.mp4`) ; script 1
  INCHANGÉ (Just Carry On, 12 dB sous la voix : export d'avant remis à l'identique). Fichiers écartés (versions à 8 dB, ancien mix de la 3) :
  `travail/exports_avant_musique_0611/`. Piège : export.py exporte TOUS les `assets/mix_*.wav` -> retirer l'ancien mix quand on enlève une musique.

## Livraison v1 (2026-10-30)
`exports/p01_calcul/GhattRenov_P01_Calcul_{A_NewStart, B_CarryOn, C_UnderCover, D_Painting}.mp4` — 71,0 s, 1080×1920, -14 LUFS,
crêtes ≤ -2,3 dBTP ; planches `pubs/p01_calcul/build/planche_export_*.jpg` regardées. Rendu : `pubs/p01_calcul/renders/v1.mp4`.
Changer de musique ou de niveau = `plan.py --musique` puis `kit_gat/export.py` (pas de nouveau rendu d'image).
