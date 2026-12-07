---
name: monter-pub-clients-rayan
description: Monte de A à Z une pub vidéo Meta Ads verticale (9:16) en MOTION DESIGN pour les clients BTP de l'agence de Rayan rangés dans « client Rayan/ » — Les Maisons de Demain (constructeur / rénovation, Bouches-du-Rhône, jaune et anthracite, losange « L ») et T&T Construction (rénovation et construction, Occitanie, orange et noir) — avec une voix off d'homme générée (Epidemic Sound Voices, français), les assets du Drive du client (vidéos, Live Photos, photos de réalisations), des plans Mixkit libres pour les moments « problème », des cartes animées aux couleurs du client (moteur commun kit_motion, repris de Diagonales), 4 versions musicales, export vérifié. À utiliser dès que l'utilisateur dit « monte la pub Maisons de Demain N », « pub T&T », « nouveau script Maisons de Demain / T&T », « refais le rendu », « change la musique de la pub … », « change la voix », ou pour un nouveau client de Rayan en motion design avec voix générée.
---

# Pubs motion design des clients de Rayan (Les Maisons de Demain, T&T Construction)

## 0. La demande et ce qui fait foi
- 2026-10-22 : « 4 pubs pour Les Maisons de Demain et T&T Construction ; suivre script.md ; voix générées avec le MCP Epidemic Sound,
  voix d'homme ; pub motion design avec les assets et les rushs ; bien utiliser les trucs du Drive ; un peu du style de Diagonal Renov ;
  ne pas refaire les mêmes erreurs ; les pubs déjà faites pour ces clients (dans les assets) servent de référence. »
- Toutes les règles des autres clients s'appliquent : relire `monter-pub-diagonales` (le style et les cartes viennent de là) et la
  mémoire (reprises, doublons, phrases entières, accroche en vidéo, images utiles, sous-titres lisibles, musique, 16 Go).
- **Aucun sous-agent** (règle du projet). Une étape lourde à la fois.

## 1. Rangement
```
client Rayan/
  kit_motion/        moteur commun (repris de diag renov /kit_diag) : compose.py, motion.js, motion.css, bake.py, looks.py, export.py,
                     musique.py, voix_ia.py, fonts/ ; outils/ (planche.py, voix_essais.py, ecoute_mots.py, mixkit.py, logos_clients.py,
                     voix_4pubs.sh, file_rendus.sh) ; geo/ (departements.geojson, cartes.py)
  stock/             plans Mixkit « Free » (mixkit_<id>.mp4 ; ceux de Diagonales sont des liens durs), candidats_*.jpg/.txt
  voix_essais/       essais des 11 voix d'homme Epidemic, comparaisons
  Maison de demain / (espace final dans le nom : guillemets)   T&T/
     script.md, <X> Assets/ (Drive, jamais modifiés), theme.json, choix.py (plans Mixkit + musiques), img/ (logos détourés, zone.svg),
     voix/ (pNN.voix.txt, pNN.affiche.txt, pNN.Edward.mp3), musique/, analyse/ (planches, ref/), pubs/pNN_<sujet>/, exports/, suivi.md
```
Python : `work/.venv/bin/python` depuis la racine `pub montage/`.

## 2. Le thème d'un client (`theme.json`)
couleurs (nuit = fond sombre et texte, or = couleur du client, orf = étiquettes, toile, alerte), transition (`chevron` Diagonales,
`toit` Maisons de Demain = le toit jaune du losange qui monte, `pente` T&T = la pente du haut du logo), zone (texte du carton de fin),
logos (`img/logo_*` : `outils/logos_clients.py`, détourage par démélange, jamais redessinés), coin (taille du logo d'angle : 420 px pour
Maisons de Demain, sinon le nom manuscrit est illisible), grand_w / fin_w / fin_zdy.
**Piège corrigé (2026-10-22)** : le moteur de rendu exécute motion.js avant le script qui déclare `window.THEME` -> le thème est lu dans
`DIAG.build` (setTheme), sinon tout retombe en bleu nuit Diagonales. Vérifier la couleur sur un aperçu après tout changement du moteur.

## 3. La voix (Epidemic Sound Voices, MCP `mcp__claude_ai_Epidemic_Sound_Voices__*`)
> **DÉPASSÉ DEPUIS LE 2026-11-05 — PLUS AUCUNE VOIX IA, TOUS PROJETS** (« pour tous les projets on fait plus de voix avec l'IA ») :
> l'utilisateur enregistre lui-même les voix off. Préparer le texte à lire (`voix/pNN.affiche.txt`), lui dire où déposer ses
> fichiers (`<client>/voix off/`), avancer le reste, puis monter SA voix avec la chaîne des voix enregistrées (reprises à couper,
> `kit/reprises_fines.py`, `kit/fins_de_mots.py`, `kit/doublons.py`, `kit/texte_attendu.py`) comme Diagonales / GhattRenov / SCH.
> Ce qui suit ne sert plus qu'à comprendre les pubs Maisons de Demain / T&T déjà livrées.
- Pas de voix française d'origine : 11 voix d'homme essayées en français (`voix_essais/`, `outils/voix_essais.py`) -> **Edward**
  (`2e19fc9d-0065-4f38-9947-86374da89ca1`, languageCode `fr`). Le réglage `speed` n'a aucun effet : débit naturel (≈ 195-212 mots/min).
- Un fichier par pub : `voix/pNN.voix.txt` (ce que dit la voix : nombres en toutes lettres, « T et T », « R.G.E. », « Éguilles ») et
  `voix/pNN.affiche.txt` (ce qu'on lit : orthographe du script, chiffres, « T&T », « RGE », « 600 000 € » avec espaces fines
  insécables = un seul mot affiché). Une ligne = une partie du script (respiration plus longue entre les parties).
- Le texte entier passe en UNE génération (1 600-1 800 caractères acceptés). Télécharger avec l'URL signée EXACTE (le nom de fichier en
  fait partie).
- `kit_motion/voix_ia.py <pub> <voix.mp3> <affiche.txt>` -> assets/voice.wav, words.json, build/voix_segments.json, relecture.
  Inspirations (Whisper les écrit « Merci. ») effacées ; respirations : virgule 0,14 s, deux-points 0,22, phrase 0,28, partie 0,42,
  avant « Chez … » 0,50 (on ne fait que raccourcir).
- Puis (règles tous clients) : `kit/reprises_fines.py --pub`, `kit/doublons.py`, `kit/texte_attendu.py --attendu <affiche.txt>`
  (`outils/voix_4pubs.sh` enchaîne tout). Sur une voix générée, reprises_fines est très bavard (Whisper invente sur les bouts de 0,3 s :
  « visitez www… », « Sous-titrage ») : lire les lignes REPRISE / DOUBLON et les écarts de voix_ia, les trancher avec
  `outils/ecoute_mots.py <pub> i …` (passage entier / 1re moitié / 2de moitié) ou `kit/spectre.py`, noter dans `reprises_verifiees.json`.
  Faux positifs constants : « Cliquez sur « Faire » » (bout coupé avant « en savoir plus »), « Devis » -> « Deux vies ».

## 4. Le plan (`pubs/pNN/plan.py`, modèles : les 4 pubs du 2026-10-22)
Même écriture que Diagonales : `P.b(i, src, pages=…, big=…, c0/c1, seq=[…], pin=…, wipe=True)`, `P.c(i, "<carte>", title=P.rows(…), …)`,
`P.said`, `P.chip`, `P.sfx`, `P.photo(A(...))`, `P.zone(vb, mw, my, pins)`, `P.theme("or")`. Sources : `A("<chemin dans le dossier client>")`
(vidéo -> étalonnage chantier, photo -> photo), `MK(id)` (stock). Choix propres au client dans `choix.py` (S, MUSIQUES).
Cartes : celles de Diagonales (typo, carte, planning, budget [mode bloque], metiers [chaos, pile, file, cote, hub], cta [+ chips], logo,
plan, chiffre, tel, sceau, mosaique, projet, combles, coches, calendrier, question, duo, appels, frise, finitions, fin) + **agenda**
(cases marquées, case « démarrage » qui saute = repoussé, flèche « 2 semaines », semaines barrées), **devis** (prix ✓ / date ✗,
pile de devis sans réponse, devis flou), **courbe** (budget engagé / valeur du bien, à plat ou qui monte), **trois** (trois entreprises
et leur sort), **jalons** (parcours en 3 moments), **propriete** (maison, parcelle voisine, vraie photo du terrain, voiturette),
**fissure** (mur de briques qui se fend).

## 5. Fabrication
```bash
work/.venv/bin/python "<pub>/plan.py"                       # contrôles : tous les mots affichés, sous-titres ≥ 0,25 s, plans ≥ 0,75 s, pas de doublon
work/.venv/bin/python "client Rayan/kit_motion/bake.py" "<pub>" --apercu    # REGARDER build/apercu.jpg (cadrage de chaque plan)
# aperçus des cartes sans bande image : bande unie provisoire (ffmpeg color) puis
cd "<pub>" && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 snapshot --describe false --at <t1-0,3 de chaque carte>
"client Rayan/kit_motion/outils/file_rendus.sh" "<pub>|<NomExport>" …       # bake + lint + rendu -w 2 + export, en file (client Rayan/rendus.log)
```
export.py : refuse sans relecture, durée ≠ voix, sans piste son, images noires, rendu vide ; -14 LUFS, crête ≤ -1 dBTP ; une version par
musique dans `<client>/exports/<pub>/` ; REGARDER `build/planche_export_*.jpg`.
Musique : `kit/music_fit.py <pub> <instant du logo> <morceaux…> --target 15 --peaks 12` -> temps forts ; changer de musique = plan.py
puis export.py, sans nouveau rendu.

## 6. Pièges déjà rencontrés (2026-10-22)
| Piège | Parade |
|---|---|
| `pip install shazamio` a rétrogradé numpy (2 -> 1.26) et anyio : Whisper ne se lançait plus, contrôles T&T échoués | réinstallé `numpy>=2.0,<2.6` et `anyio>=4.10` avec `--no-deps` ; tout nouvel outil : `--no-deps`, puis `pip check` ; shazamio 0.4 ne reconnaît plus rien de toute façon |
| Mixkit : blocage anti-robots si on enchaîne les pages | `outils/mixkit.py` : 2 s entre requêtes, reprise si « Just a moment » ; licence lue sur la page du plan (`data-license`) |
| Beaucoup de plans de chantier Mixkit sont « Restricted » | ne garder que « videoFree » ; à défaut, une carte dessinée (fissure, propriété, cuisine / salle de bain hors d'usage) |
| Photo nommée « APRES » qui montre l'échafaudage (T&T) | regarder chaque photo en grand avant de l'appeler réalisation ; jamais d'avant / après entre deux bâtiments différents |
| Vidéo de l'atelier avec texte incrusté (Maisons de Demain) | c0=(0.5, 0.36, 1.62) : cadré au-dessus du texte |
| Plan Mixkit dont le sujet est sur le côté (médecin dans le couloir 4745) | aperçu image par image, cadre qui suit le sujet (c0 -> c1) |
| Étiquettes de la carte d'appel non dessinées, flèche d'agenda sur une étiquette, épingles de carte trop tardives | corrigé dans motion.js / les plans : toujours regarder les aperçus de fin de carte |
| Plan libre de droits pour « notre conducteur de travaux » | jamais (ce ne serait pas lui) : carte jalons |
| Boîte de couleur sur un petit mot (« D'UN », « CHEZ ») | liste FONC de compose.py (mots élidés, « chez ») : aucun mot faible encadré |
| Curseur arrivé avant le bouton « En savoir plus » (phrase dite vite) | motion.js : le curseur part une fois le bouton posé |
| Image d'un défilé gardée 0,4 s (Istres) | contrôle plan.py : chaque image d'un défilé ≥ 0,6 s (passer d'image un mot plus tard) |
| Étiquette « voiturette » collée en haut de l'image | dans motion.js, ne jamais réutiliser un nom de variable de mise en page (ph = hauteur) pour un élément : la position devient invalide |
| Relire les exports | `build/planche_export_*.jpg` de CHAQUE pub ; puis quelques images en pleine taille là où une carte vient d'être modifiée |
| (06/11, JF Toiture / Alpes TCR) Texte d'un keep changé dans voix.json, sous-titres inchangés | le texte affiché vient de `build/voix_segments.json` écrit par voix.py : relancer voix.py PUIS mots.py (mots.py seul ne relit pas voix.json) |
| (06/11) `choix.ancre` : `ix("vous", apres=vs)` renvoie `vs` lui-même | `apres` est inclusif : viser le mot suivant avec `apres=vs + 1` (sinon plan de 0 s) ; et `ix("terrasse")` attrape « terrassement » (préfixe) : borner avec `apres=` |
| (06/11) Recherche Mixkit figée par `mixkit_poli.sh` | il se met en pause dès qu'une ligne de commande contient « kit_motion/outils/mixkit.py » (même un heredoc ou un sed) : lancer recherches et téléchargements par des scripts (`<client>/outils/prendre_lot*.sh`) |
| (06/11) Vidéos WhatsApp d'un client mal étiquetées dans choix.py | vérifier chaque `VID[...]` sur la planche des vidéos AVANT d'écrire les plans (Alpes TCR : « bassin » montrait la maison) |
| (06/11) Nom en typo couleur de marque illisible en angle sur ciel / façade claire | nom d'angle à part, blanc + ombre douce (`alpes tcr/outils/nom_typo.py`, `coin_clair`) |
| (06/11) Carton de fin « devis sous 48 / heures » coupé | ligne longue à 64 px max (72 px = retour à la ligne entre le nombre et son unité) ; regarder l'instantané du carton |
| (06/11 soir) Logo refait chez un client dont `img/` est en LIENS DURS avec un autre (JF Toiture ↔ TGC) | `cv2.imwrite` réécrit le même inode : l'autre client change aussi. Casser les liens d'abord (`cp f f.tmp && mv f.tmp f`), vérifier `ls -li` |
| (06/11 soir) Deux corps de métier d'une même marque (TGC toiture / TGC rénovation) | un écusson et un NUMÉRO par activité : toiture 06 83 75 69 07 (écusson d'origine), rénovation 06 15 30 70 65 (`tgc renovation/outils/logo_renov.py` : bandeau et numéro refaits, fond reconstruit ligne par ligne) |
| (06/11 soir) Phrases réenregistrées dans un 2e fichier | `travail/<voix>_AB.wav` = A + 2 s + B et morceaux de B décalés (pas de retranscription de A) ; `voix_complete.sh` doit lire la source dans `travail/voix_<pub>.avant_bornes.json` |
| (06/11 soir) Whisper entend « réflexion » pour « réfection » même sur un témoin sûr isolé | mots proches : `kit/choix_force.py` (témoin + a priori sans voix), pas le vote sur le mot seul |
| (06/11, Voltancre) Client sans aucun asset, sujet absent de Mixkit « Free » (recharge de voiture électrique : tout « Restricted ») | **Pexels** (licence commerciale, sans attribution) : ids par WebFetch sur `pexels.com/search/videos/<mots>/` (curl bloqué), vignettes `images.pexels.com/videos/<id>/pictures/preview-0.jpg` (sinon une image tirée de `pexels.com/download/video/<id>/?h=360&w=640`), fichier 4K par `pexels.com/download/video/<id>/` : `Voltancre/outils/pexels.py planche|prendre`, `choix.PX(id)`. Coverr = beaucoup d'IA (« coverr-temp ») : non |
| (06/11) Tags Mixkit inventés (« electric-car », « charging ») | un tag inconnu ramène n'importe quoi (« charging » -> « changing ») : chercher par `discover/<mots>` et lire le titre de la page |
| (06/11) Voix lue vite : la chaîne avance les débuts sur l'inspiration et prolonge des fins jusqu'à la prise suivante (1,3 s de blanc après « Genevois ») | après voix_complete, mesurer têtes / queues sur le rush débruité (-40 dB début, -45 dB fin) : `a_fixe` = attaque − 0,15 s, `b_fixe` = fin + 0,10 s dans `travail/voix_<pub>.avant_bornes.json`, puis relancer |
| (06/11) Rendus « programmés après une file » qui ne partent jamais | `while pgrep -f "file_rendus.sh.*X"` se trouve LUI-MÊME (sa ligne de commande contient le motif) et toute autre attente qui cite X : interblocage. Ne pas chaîner des attentes ; mettre toutes les pubs dans UN SEUL `file_rendus.sh` (ou attendre la ligne « FIN » du journal de la file en cours) |

## Fins de mots avalées DANS LA PRISE (16/11/2026, PRO&TOIT p04 — « on n'entend pas la fin du mot glissé »)
- Pas une coupe : la prise 174 disait « une tuile qui a gliss' » (é de 40 ms à -28 dB). Relecture (« en suspens »), texte_attendu
  (« agglise ») et masquage l'avaient vu ; écarté à tort en retranscrivant le RUSH (Whisper complète le mot). La prise avait été choisie
  en ne vérifiant que « tuile / file ».
- `work/.venv/bin/python kit/fins_avalees.py <pub>` (dans voix_complete.sh) : chaque fin de phrase / de proposition, choix forcé
  complet / tronqué sur la VOIX MONTÉE, a priori retiré. Crible : confirmer chaque AVALÉ? par le TÉMOIN (autres prises du même texte) ;
  défaut = prise montée nettement sous ses sœurs. Remède : autre prise, raccord dans une fermeture d'occlusive (garde-fou : validation
  de l'utilisateur) ou réenregistrement ; remonter le niveau de la voyelle ne suffit pas.
- Choisir entre deux prises = choix forcé sur CHAQUE mot douteux de la phrase, jamais seulement le mot qui a motivé la reprise.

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
