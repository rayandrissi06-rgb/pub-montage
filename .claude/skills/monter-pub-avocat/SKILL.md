---
name: monter-pub-avocat
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) en MOTION DESIGN pour Maître Sihem Chaib Hidouci (SCH Avocat, avocate en droit des étrangers, barreau de Paris — fichiers nommés « Siham ») à partir de ses voix off enregistrées (« avocat /Siham N.m4a », reprises à couper), plans Mixkit libres (licence « Free » vérifiée), cartes animées au style d'un cabinet d'avocat (logo SCH redessiné, Barlow / DIN, anthracite et sable, papier ivoire, courrier de la préfecture, recherche internet contradictoire), 4 musiques Epidemic, export vérifié. À utiliser dès que l'utilisateur dit « pub avocat », « pub Siham / Sihem », « monte la voix Siham N », « refais le rendu avocat », « change la musique de la pub avocat N », ou demande une retouche sur une pub du dossier « avocat ».
---

# Pubs de Maître Sihem Chaib Hidouci (SCH Avocat)

Lire d'abord `avocat /suivi.md` (état, décisions, écarts) — dossier `avocat /` à la racine (espace final : guillemets).
Toutes les règles des autres clients s'appliquent (mémoire : reprises, doublons, phrases entières, accroche en vidéo, images utiles,
sous-titres lisibles, une étape lourde à la fois, aucun sous-agent).

## Rangement
```
avocat /
  Siham 1-4.m4a        voix fournies (jamais modifiées)
  theme.json style.css choix.py (MK(id, look), MUSIQUES)   fonts/ (Barlow, Cormorant, OFL)   img/ (logos SCH, zone.svg IDF)
  outils/  voix_4pubs.sh, logo_sch.py, carte_idf.py, fin_silence.py, mixkit_liste.py, licence_plans.py, apercu_mk.py
  broll/   plans Mixkit « Free » (liens durs depuis client Rayan/stock pour ceux déjà vérifiés)
  analyse/ web/ (logo et fiches trouvés en ligne), stock/ (repérages, licences)   musique/ (Epidemic WAV)
  pubs/pNN_<sujet>/  voix.json, plan.py, reprises_verifiees.json, words.json, build/, renders/      exports/pNN_<sujet>/
```

## Chaîne
1. Voix : `client Rayan/diag renov /outils/morceaux_brut.py <m4a> "avocat /travail/voix/mN"` (chaque morceau transcrit seul) ;
   écrire `pubs/pNN/voix.json` (dernière bonne prise, texte affiché exact) ; trancher chaque doute en écoute isolée
   (`diag renov /outils/ecouter.py`, plusieurs découpes) et au spectre (`kit/spectre.py`) ; puis `"avocat /outils/voix_4pubs.sh" pNN`
   (voix.py ×1,06 + relecture, mots.py, reprises_fines, doublons, texte_attendu) ; verdicts dans `reprises_verifiees.json`.
   Pièges vus : « visio » entendu « vidéo » sur les bouts courts ; « Je » inventé devant « vous explique » ; nom écrit « CM Shape Idoussi ».
2. `"avocat /outils/fin_silence.py" <pub> 1.3` (le carton de fin tient après la dernière phrase), puis `plan.py`.
3. Images : repérer, PUIS vérifier la licence (`outils/licence_plans.py`, beaucoup de « Restricted ») avant de choisir ; jamais un plan
   qui montre une « avocate » (ce ne serait pas elle) ; plans de nuit en `look="nuit"`.
4. Aperçus : `kit_motion/bake.py <pub> --apercu` ; cartes : bande unie provisoire puis `hyperframes snapshot`.
5. `client Rayan/kit_motion/outils/file_rendus.sh "<pub>|SCH_PNN_<Sujet>"` ; regarder `build/planche_export_*.jpg`.
   Si une autre session rend en même temps, la capture peut expirer (« Page.captureScreenshot timed out ») : relancer seul.

## Cartes propres à ce client (kit_motion/motion.js)
`courrier` (vue enveloppe / lettre : tenv, topen, tref = tampon REFUS, tart = articles brouillés, thl + dhl = phrase surlignée,
notes, cam/cam0/oy/ct = caméra sur la lettre sous le titre), `recherche` (q tapée, réponses ok/non, tclash ≠, nobar),
`questions` (« ? » sable, les précédentes s'estompent), `semaine` (LUN…VEN, marques), coches `nock` / `mark: "non" | "attente"`.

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
