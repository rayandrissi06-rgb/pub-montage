---
name: monter-pub-gatrenov
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) pour GhattRenov (rénovation en Île-de-France, dossier « gatrenov/ », ancien nom GRCB à ne plus dire) au style de SA vidéo de référence (pub « Power Home Remodeling » : AUCUN sous-titre, logo dont la forme devient une fenêtre, filés de caméra, iris bleu, vraie main qui tient un téléphone à l'interface d'app claire, capitales fines espacées, carton final bleu pâle) — voix off enregistrée par l'utilisateur (reprises à couper ; avant : voix générée Epidemic Edward), photos de chantiers du client, plans Mixkit « Free », musique Epidemic « Just Carry On » (script 2 sans musique), export vérifié. À utiliser dès que l'utilisateur dit « pub GhattRenov / Gatrenov N », « version 2 / 3 du script GhattRenov », « refais le rendu GhattRenov », « change la musique de la pub GhattRenov », ou demande une retouche sur une pub du dossier « gatrenov ».
---

# Pubs GhattRenov (style de la vidéo de référence)

Lire d'abord `gatrenov/suivi.md` (demande, réponses de l'utilisateur, écarts au script) et `gatrenov/analyse/style_reference.md`.
Toutes les règles des autres clients s'appliquent (mémoire : reprises, doublons, phrases entières, accroche en vidéo, images utiles,
rien d'inventé, une étape lourde à la fois, aucun sous-agent).

## Rangement (`gatrenov/` à la racine)
```
ghat renov .md            les 3 scripts ACTUELS (2026-11-02 ; faits : pubs/s1_interlocuteur, s2_devis, s3_acheteurs)
Spot & Choo’s Canggu 2.m4a  voix enregistrée par l'utilisateur (les 3 scripts, avec reprises) -> travail/voix/brut.json
VERSION 1 _ L'angle….md   ANCIENS scripts (pub p01_calcul, voix Edward : remplacée)   GhattRenov Assets/ (135 photos, jamais modifiées)
vidéo de ref/  analyse/ (style_reference.md, ref/, photos/index.json = G001…G135, planches, stock/)
theme.json (couleurs PROVISOIRES)  img/main/ (main.png + main.json : la vraie main, outils/main_tel.py)
voix/ (pNN.voix.txt = ce que dit la voix, pNN.affiche.txt, pNN.Edward.mp3)  musique/  stock/ (Mixkit « Free »)
kit_gat/ compose.py (Plan), gat.js + gat.css (habillage), bake.py (bande + transitions), looks.py, export.py
outils/ voix.sh, main_tel.py, planche_photos.py, fabriquer.sh      pubs/pNN_<sujet>/ plan.py …      exports/pNN_<sujet>/
```

## Chaîne — voix ENREGISTRÉE (cas actuel, 2026-11-02)
1. `work/.venv/bin/python "client Rayan/diag renov /outils/morceaux_brut.py" <m4a> gatrenov/travail/voix/brut` (chaque morceau
   transcrit seul) ; `pubs/sN/voix.json` = dernière bonne prise de chaque phrase (`{"a"/"b": t}` pour couper DANS un morceau, au vrai
   silence trouvé par `creux.py` — jamais d'après un temps de mot Whisper : « heures » coupé à 83,24 s, « trente ans » laissé à 14,78 s)
   ; preuve d'une coupe dans un morceau : le brut transcrit SEUL jusqu'à la coupe contient tous les mots retirés, et à partir de la
   coupe commence par le 1er mot gardé ; une relecture « En même temps… » en tête de morceau = un reste, pas une invention. Texte = mots réellement dits.
   Un « à Z » peut être un morceau séparé : `texte_attendu` le trouve (MANQUANT), l'ajouter.
2. `gatrenov/outils/voix_enregistree.sh sN…` (voix.py ×1,06 + relecture, mots, reprises_fines, doublons, texte_attendu) ; chaque
   alerte réécoutée EN CONTEXTE sur la voix montée (`diag renov /outils/ecouter.py voice.wav t0 t1`, fenêtre qui commence dans un
   silence) ; verdicts dans `pubs/sN/reprises_verifiees.json`. Puis étapes 3 à 6 ci-dessous.
   Musique : `carry_on.wav` (choisie) ; script 2 sans musique (`VERSIONS = {"SansMusique": {}}`).

## Chaîne — voix générée (pub p01_calcul)
1. Texte de voix : nombres en lettres, « Gatt Rénov » (jamais GRCB), [X] € = 5 000 €, passages « [Si vrai : …] » et indications
   entre crochets non dits. Générer (Edward `2e19fc9d-0065-4f38-9947-86374da89ca1`, `fr`, texte entier en une fois), télécharger
   avec l'URL signée exacte -> `voix/pNN.Edward.mp3` ; `cp pNN.voix.txt pNN.affiche.txt`.
2. `gatrenov/outils/voix.sh pNN_sujet` (voix_ia + reprises_fines + doublons + texte_attendu) ; trancher CHAQUE alerte en écoute
   isolée (plusieurs découpes) ; verdicts dans `pubs/pNN/reprises_verifiees.json` (export.py refuse sans).
3. `plan.py` (modèle : `pubs/p01_calcul/plan.py`) : `P.shot(i, src, c0, c1, tr=whip/iris/xf/reveal, blur, dark)`,
   `P.logo`, `P.phone(t0, t1, [screen(kind, …)])` (écrans : banque [simple], devis, app [items], suivi [steps], detail,
   chiffrage [tOubli], cta, form [nb=False], contact, estim, budget ; modèles récents : `pubs/s1_interlocuteur/plan.py` …),
   `P.label` (capitales fines), `P.chip`, `P.tags` (AVANT / APRÈS), `P.end`, `P.sfx`. Photos : `G("G070")`, stock : `MK(id)`.
4. Aperçu bande : `work/.venv/bin/python gatrenov/kit_gat/bake.py <pub> --apercu` (REGARDER build/apercu.jpg) ; habillage :
   bande unie provisoire puis `npx hyperframes@0.6.81 snapshot --at …` (24 instants max).
5. Musiques : `kit/music_fit.py <pub> <pivot logo> musique/*.wav --target 16 --peaks 12` -> VERSIONS ; `plan.py --musique`.
6. `gatrenov/outils/fabriquer.sh "<pub>|GhattRenov_PNN_<Sujet>"` (plan, bande, lint, rendu -w 2, export) ; regarder
   `build/planche_export_*.jpg`. Changer de musique = `plan.py --musique` puis export.py seul (pas de rendu d'image).

## Règles propres à ce client
- **Pas de sous-titres** (comme la référence) : les chiffres et mots-clés passent par le téléphone et les capitales fines.
- Problème = plans libres ; solution / preuve = photos du client (jamais une photo du client pour illustrer un retard ou un défaut).
- Pas de personnes reconnaissables sur les photos du client (on montre les pièces et les chantiers) ; on ne trie jamais les gens
  sur leur origine supposée.
- Mixkit : électricien, plombier, plaquiste, remise de clés = « Restricted » (2026-10-30) ; vérifier la licence AVANT de choisir.
- Le téléphone en main : `outils/main_tel.py [instant] [échelle] [rotation]` (plan 42636, fond vert + écran bleu) ; l'écran dessiné
  est posé en perspective SOUS la main (matrix3d) ; sans main.json, gat.js retombe sur un téléphone dessiné.
- Logo et couleurs PROVISOIRES tant que le client n'a pas fourni sa charte : à remplacer dans theme.json + emblem() de gat.js.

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
