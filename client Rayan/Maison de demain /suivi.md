# Les Maisons de Demain — suivi des pubs motion design

Méthode et commandes : `.claude/skills/monter-pub-clients-rayan/SKILL.md`. Moteur commun : `client Rayan/kit_motion/`.

| Pub | Script (script.md) | Voix | Durée | Exports | État |
|---|---|---|---|---|---|
| p01_date_ferme | #6 — Rénovation rapide, date de démarrage ferme | Edward (Epidemic, fr) | 79,0 s | `exports/p01_date_ferme/` | v1 le 2026-10-22 |
| p02_un_seul_pilote | #7 — Rénovation, un seul pilote | Edward (Epidemic, fr) | 84,4 s | `exports/p02_un_seul_pilote/` | v1 le 2026-10-22 |

## La demande (2026-10-22)
« Quatre pubs pour Les Maisons de Demain et T&T Construction, assets dans leurs dossiers, suivre script.md, voix générées avec
Epidemic Sound (voix d'homme), pub motion design avec les assets et les rushs, bien utiliser les trucs du Drive, un peu du style de
Diagonal Renov, ne pas refaire les mêmes erreurs, les pubs déjà faites pour ces clients servent de référence. »

## Voix
- Epidemic Voices n'a pas de voix française d'origine (comédiens anglophones multilingues). 11 voix d'homme essayées sur la même
  phrase (`client Rayan/voix_essais/`) : **Edward** retenu (zéro erreur de Whisper, français le plus « naturel », 188 mots/min) ;
  Mike et Darren ensuite ; Damon, Sean, Adam, Paul écartés (« Demain » entendu « domaine », « devis » entendu « débit »).
- Le réglage de vitesse d'Epidemic n'a aucun effet (vérifié : 10,0 s à 0 contre 9,7 s à -0,35) : débit naturel gardé, sans atempo.
- Texte de voix (`voix/*.voix.txt`) : nombres en toutes lettres (« trois jours », « six cent mille euros »), « R.G.E. ».
  Texte affiché (`voix/*.affiche.txt`) : orthographe du script avec chiffres (« 3 jours », « 600 000 € »), « RGE ».
- Montage de la voix : `kit_motion/voix_ia.py` (morceaux aux vrais silences, chaque morceau transcrit seul, respirations réglées
  comme Diagonales, inspirations effacées — Whisper les écrivait « Merci. »).
- Contrôles passés : reprises_fines, doublons (0 doublement), texte_attendu (écarts de forme seulement), mots étirés ;
  chaque alerte tranchée à l'écoute isolée -> `pubs/pNN/reprises_verifiees.json`.

## Écarts au script (les sous-titres suivent la voix)
- **« Aiguilles » -> « Éguilles »** : la commune des réalisations (noms des fichiers du Drive : « … sur eguilles ») ; même prononciation.
- Les listes à coches (✔) sont dites comme des phrases courtes (« Devis sous 3 jours. Démarrage du chantier… »), sans mot ajouté.
- « chaque projet — ne laissez pas » : le tiret est dit comme une fin de phrase.

## Images
- Assets du Drive (identiques au dossier local, vérifié) : 2 vidéos (coulage de la dalle à Marignane ; l'atelier qui fabrique les
  maisons — un texte « Début de fabrication des maisons » y est incrusté en bas : toujours cadré au-dessus) + 22 photos.
- Photos en basse définition (320×240 à 750×535) : jamais en plein écran.
- Moments « problème » : plans Mixkit en licence « Free » (vérifiée plan par plan sur la page du plan ; « Restricted » refusé),
  `client Rayan/stock/`. Aucune voiturette utilisable chez Mixkit (une seule, sur un ponton tropical) -> carte « propriété » dessinée,
  avec la vraie photo du terrain de pétanque.
- Jamais de nom de client à l'écran (les fichiers portent « CHAUVIN », « SALAR » : seules les communes sont montrées).
- Carte des Bouches-du-Rhône : contours officiels (IGN / Etalab, france-geojson), épingles sur les communes des chantiers du Drive.

## Corrections faites avant livraison (relecture des exports, 2026-10-22)
- Thème : le moteur de rendu lisait le fichier d'animations avant la déclaration du thème -> fonds bleu nuit (Diagonales) : corrigé.
- Petits mots encadrés (« D'UN », « CHEZ ») : retirés ; curseur qui arrivait avant le bouton « En savoir plus » : corrigé.
- Pub 01 : « quelle que soit la taille du projet » = une seule image (la villa de Sanary, 1,3 s) au lieu de deux images de moins de 0,6 s.
- Pub 02 : étiquette « voiturette » remontée en haut de l'image et voiturette cachée sous la photo : corrigées (voiturette jaune, arrêt
  à l'entrée du terrain de pétanque).

## Musique (une version par morceau, temps fort sur l'arrivée du logo)
- `feelingblue` : « Feeling Blue » (Caleb Arredondo) = la musique finale de Diagonales — **hors Epidemic : licence à obtenir** avant
  une diffusion payante ;
- `penthouseview`, `astepahead`, `lightingupmyspace` : Epidemic (les morceaux « dynamiques » de Diagonales v2).
- Changer de musique = refaire les bandes-son (plan.py) puis export.py : aucun nouveau rendu d'image.
