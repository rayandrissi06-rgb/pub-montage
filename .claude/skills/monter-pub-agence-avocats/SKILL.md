---
name: monter-pub-agence-avocats
description: Monte les pubs Meta verticales (9:16) de l'agence qui apporte des dossiers qualifiés aux AVOCATS INDÉPENDANTS (« Maître Daniel », « 5 avocats par trimestre », « Cliquez ci-dessous pour voir si vous êtes éligible ») à partir de la session multicaméra RodeCaster de « agence avocats/rush » (présentatrice face caméra, 2 caméras couchées, micro séparé) — dérush mot à mot des scripts de « agence avocats/script/scripts_1-20.md », réalisation à deux caméras, sous-titres 2-3 mots (mots forts en or), cartes animées au-dessus de la tête (frise du parcours, heure, points, sièges, liste barrée, agenda), bouton final, 4 musiques Epidemic, export vérifié. À utiliser dès que l'utilisateur dit « pub agence avocats », « script N des avocats », « Maître Daniel », « refais la pub avocat N » pour CE client, « change la musique des pubs avocats », ou dépose un nouveau tournage de la même présentatrice. PAS pour Maître Sihem Chaib Hidouci (dossier « avocat / », skill monter-pub-avocat).
---

# Pubs de l'agence d'avocats (ScaleLabs)

**Style actuel = v2, celui des vidéos de réf de l'autre monteur** (`agence avocats/ref/`, demandé le 2026-11-03) : `kit_agence/style_ref.py`
+ `plan_pub.monter2(…, scenes=fn)` — scènes de cartes plein écran sur l'image floue (≈ 60 %), sous-titres italiques sur deux lignes,
titres or, LUT de la réf, plans serrés / larges sur LES DEUX caméras, écran de fin avec curseur, musique « Le Monde » (Richard Carter,
hors Epidemic). Modèle de plan : `videos/s08_appels_manques/plan.py`. La v1 (cartes au-dessus de la tête, `monter`) reste dans `plan_v1.py`.

Lire d'abord `agence avocats/suivi.md` (tournage, où sont les scripts dans la session, dérush, pièges). Toutes les règles communes
s'appliquent (mémoire : reprises cachées, zéro doublement, phrases entières, fins de mots, coupes au vrai silence, sous-titres relus,
une étape lourde à la fois, aucun sous-agent). Ce n'est NI l'avocate SCH NI webserve ; aucune marque à l'écran (aucune n'est nommée).

## Chaîne (depuis la racine `pub montage/`)
1. Dérush : `travail/derush/session.txt` ; chaque passage douteux transcrit bout par bout (`outils/bouts.py t0-t1 …`) — Whisper
   efface les reprises (« Nous n'accompagne que… / Nous n'accompagnons… ») ; morceaux dans `videos/agence_commun.py` (PUBS, temps du
   micro brut, texte DIT) ; `{"exact": True}` quand un mot suivant est à moins de 0,12 s ; `videos/variantes.txt`.
2. `work/.venv/bin/python "agence avocats/kit_agence/chaine.py" preparer sNN_…` -> lire `build/prep.txt` EN ENTIER (COUPES : toute
   ligne > voix-20 dB ; REPRISES ; mots) ; écouter chaque alerte (`outils/reentendre.py micro|<vidéo> t0-t1`), corriger les mots
   (`outils/fix_mots.py`, ou `corrections` du plan pour un homophone), noter dans `reprises_verifiees.json` (t en secondes) et `build/relecture.txt`.
3. `"agence avocats/outils/passe_coupes.sh" sNN_… [ressauts]` : fins de mots --appliquer --ecoute, doublons, reprises, texte complet ;
   RÉÉCOUTER chaque « blanc retiré » et chaque « !! » (le rush débruité prend les fins douces pour du silence : « problème », « dossiers »).
4. `videos/sNN_…/plan.py` : `monter2(…, scenes=fn)` ; éléments de `style_ref` (pilule, titre, parcours, liste, garantie, etats, points,
   places, fin) ancrés sur les mots (`A.t("phrase")`) ; `T["drop"]` = où tombe l'entrée des basses (le tournant de la pub).
   Entrées / sorties calées seules sur les coupes (`style_ref._cale_entree/_cale_sortie`, depuis le 2026-11-04 : jamais de coupe
   0-0,6 s avant une carte / un titre ni juste après) ; contrôle : `outils/coupes_animations.py <vidéo>` doit dire 0.
5. Contrôle visuel : `kit_agence/bake.py <vidéo>` puis `npx hyperframes@0.6.81 snapshot --at …` (cartes, sous-titres, visage libre).
6. `chaine.py fabriquer sNN_…` (plan, image seulement si les plans ont changé, lint, rendu -w 2, export) ; regarder `build/planche_export.jpg`.
Voix : chaîne propre au client `agence avocats/voix_chaine.txt` (calée sur la réf le 2026-11-05 : micro très sourd, pas de
débruiteur) ; changer la voix d'une pub montée = `outils/nouvelle_voix.py sNN…` puis `fabriquer`.
Changer de musique = plan_pub.LE_MONDE / monter2 puis export, sans nouveau rendu d'image. Exports : `ScaleLabs_PubNN_<Accroche>_V2.mp4`
pour 8-14, `_V1.mp4` pour 15-20 (1re version). Fin sonore (depuis le 2026-11-04, scripts 15-20) : musique pleine jusqu'après le dernier
mot, dernière image tenue 1,1 s (`edl["queue"]`), extinction en cosinus jusqu'à zéro pile (`musicbed.bed(fade_from=…)`) ; mesurer
l'enveloppe des 4 dernières s de l'export avant de livrer. Ne pas refaire une pub déjà livrée sur un conseil « pour la suite ».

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
