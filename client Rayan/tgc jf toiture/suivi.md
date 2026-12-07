# TGC JF Toiture — pubs Meta en motion design (Jeff, couvreur à Éguilles, Bouches-du-Rhône)

Demande du 2026-11-06 (≈ 02:25) : « 2 nouveaux montages, Alpes TCR et TGC JF Toiture ; JF est une entreprise différente mais liée un
peu à TGC Rénovation : MÊMES assets, mais un dossier séparé dans client Rayan ; voix off enregistrées dans Téléchargements (5 et 6),
scripts aussi ; utilise bien tous les skills appropriés, style de montage, erreurs à ne pas refaire ». Puis : « commence par Jeff ».
Autorisation du même soir (tous les clients BTP) : illustrer avec les assets d'une autre entreprise cliente si besoin, sans logo ni nom.

| Pub | Script (`script/jf_toiture.md`) | Voix | Durée | Exports | État |
|---|---|---|---|---|---|
| p01 (à venir) | 1 — « Urgence fuite » | pas encore enregistrée (« le 1, on le laisse pour plus tard ») | — | — | en attente de la voix |
| p02_prix_transparent | 2 — « Prix transparent » | The Wabi 6 + accroche réenregistrée (06/11 soir) | 45,3 s | — | voix refaite (travail/jf_voix_AB.wav), 167/167 mots ; **EXPORTÉE 06/11 19:41** (4 musiques, -14,1/-14,2 LUFS, planches regardées) |
| p03_mauvais_artisan | 3 — « La peur du mauvais artisan » | enregistrée (The Wabi 6) | 41,2 s | `exports/p03_mauvais_artisan/` | **RE-EXPORTÉE 06/11 19:47** avec l'écusson complet (numéro toiture) ; planches regardées |
| p04_entretien_preventif | 4 — « Entretien préventif » | The Wabi 6 + phrase « réfection » réenregistrée (06/11 soir) | 40,6 s | — | voix refaite (m118 + m119) ; **EXPORTÉE 06/11 19:44** (4 musiques, -14,1/-14,2 LUFS, planches regardées) |

## Fournis
- `script/jf_toiture.md` (copie de Téléchargements « tgc jf toiture.md ») : 4 scripts.
- `voix off/jf_voix_scripts_2-4.m4a` (copie de « The Wabi 6.m4a », 06/11 02:18) : scripts 2, 3, 4 à la suite, avec les reprises.
- Assets : ceux de TGC Rénovation (`asset/bruno/` = LIENS DURS des 89 photos de `tgc renovation/asset/bruno/`, jamais modifiées ;
  `musique/`, `img/` = liens durs aussi). Le chemin dit « tgc jf toiture » : le gardien kit/priorites.py classe nos étapes au rang 5.
- Logo (06/11 soir, demande de l'utilisateur : « deux corps de métier différents, un logo et un numéro pour chacun ») : l'écusson TGC
  D'ORIGINE est celui de la TOITURE (« CHARPENTE · COUVERTURE · FAÇADE », **Tel 06 83 75 69 07 = numéro toiture**) -> écusson COMPLET
  (`img/logo_full_*`) sur la carte logo et le carton de fin, le haut (`logo_mark_*`) en logo d'angle. `img/` n'est PLUS lié à TGC
  Rénovation (copies indépendantes) : TGC Rénovation a désormais son écusson « RÉNOVATION » et le numéro 06 15 30 70 65.

## Thème
`theme.json` : couleurs de TGC (noir `#111213`, rouge du toit `#d0201a`), transition « toit », zone « toiture · bouches-du-rhône »,
grand_w 640 / fin_w 470 / fin_zdy 395 depuis le 06/11 soir (écusson complet, comme TGC Rénovation ; cartes : logo ly 400 + texte 1000, fin ly 310, titre 790) ; avant : 720 / 600 / 320 (écusson sans le bas). `style.css` = celui de TGC (texte blanc sur rouge, sous-titres
ancrés par le bas). `motion.js` (moteur commun) : icône « bas » (flèche vers le bas : « formulaire ci-dessous ») et `btn=` sur la carte
de fin (texte du bouton par pub : « Demander mon devis »), sans effet pour les autres clients.

## Voix (06/11)
- `outils/morceaux.sh` -> `travail/voix/jf_voix_scripts_2-4.txt/.json` (113 morceaux) ; `pubs/<pub>/voix.json` = dernière bonne prise
  (copies avant bornes : `travail/voix_<pub>.avant_bornes.json`) ; `outils/voix_complete.sh` = débruitage DeepFilterNet, bornes au vrai
  silence (BT services/outils/bornes_fines.py), voix.py, mots.py, fin tenue 1,1 s, reprises_fines, doublons, texte_attendu,
  fins_morceaux, ecoute_alertes (journal `travail/voix_complete.log`).
- Doutes tranchés à l'écoute isolée (large-v3 / medium / large « mot à mot » : `travail/ecoute_doutes.txt`) :
  - **« Combien coûte vraiment une VOITURE autour d'Aix et de Marseille ? »** (3/3, mot seul aussi, pas d'occlusion de « t » au
    profil) -> lapsus : phrase demandée à l'utilisateur ;
  - **« une RÉFLEXION complète à financer »** (script 4, les deux prises, 3/3 ; « réfection » bien entendu dans le script 2) -> lapsus ;
  - « Regardez votre suite / huile de plus près » -> « votre tuile » probable (comme « Votre tuile s'abîme », 3/3) ; à refaire si possible ;
  - « entre 100 et… / et 250 euros » : le 1er « et » retiré (b_fixe 40,935 = creux de 5 ms entre « cent » et « et ») ;
  - homophones gardés au texte du script : « devis gratuit » (Whisper « de vie gratuite »), « plutôt que pressé » (« qu'oppressé »),
    « pas de rallonge » (« d'oralonge »), « il prolonge » (« ils prolongent ») ; « avant qu'ils ne coûtent cher » (pas de « nous » :
    absent de l'écoute du passage seul) ; il dit « et VOUS recevez votre devis gratuit » (script 2) -> affiché tel quel.
- Prise inachevée : script 4 « Demandez votre diagnostic… ci-dessous et on vous dit exactement ce dont vous… » -> coupée au creux
  après « ci-dessous » (b_fixe 260,86), suite = la dernière prise de « Et on vous dit exactement ce dont votre toit a besoin ».

## Plans
- Toutes les photos de TGC sont des photos : les accroches (VIDÉO) viennent de Mixkit « Free » : p02 = 4201 (toits de tuiles d'un
  village du Sud, pin « aix · marseille »), p03 = 4714 (« Vous avez peur ») puis 1587 (chantier déserté), p04 = toit sous la pluie.
  Aucune vidéo de toiture chez Alpes TCR (maçonnerie, piscines) ni chez T&T / Maisons de Demain (vérifié le 06/11).
- Photos utiles en plus de celles de TGC : #033 `IMG_01021.jpg` (un homme sur une vieille toiture : le diagnostic) ; #084 / #085
  (tuiles moussues) seulement recadrées hors de leur bulle de légende.

## Pub 03 (exportée le 06/11, 03:00)
- Aperçu regardé : 39790 recadré sur son visage (x 0,32 ; à 0,5 on ne voyait que la main et la montre), 4701 sur l'homme DE FACE
  (x 0,73 ; à 0,45 on le voyait de dos — même correction dans la 04), « ce qui protège toute votre famille » = 4523 (la mère et ses
  filles en selfie ; 4762 = des enfants qui jouent aux échecs), diagnostic #033 resserré sur l'homme (x 0,57, zoom 1,2).
- Instantanés des cartes (snapshots/) : tout dans la zone sûre ; « ET SANS ENGAGEMENT. » réduit à 60 px (touchait les bords).
- Rendu : `kit_motion/outils/file_rendus.sh` (journal `travail/rendus.log`) ; exports `TGC_JF_Toiture_P03_Mauvais_Artisan_{astepahead,
  feelingblue,lightingupmyspace,penthouseview}.mp4`. « Feeling Blue » : licence à obtenir (hors Epidemic), comme pour TGC.

## Piège Mixkit (06/11)
- `tgc renovation/outils/mixkit_poli.sh` met SA recherche en pause dès qu'un processus dont la ligne de commande contient
  « kit_motion/outils/mixkit.py » tourne — y compris un `zsh -c` qui ne fait qu'écrire un script contenant ce texte (heredoc) ou un
  `sed` sur ce fichier. Un téléchargement lancé ainsi attendait la fin de la recherche, qui attendait la fin du téléchargement :
  blocage. Parade : lancer les recherches / téléchargements par un script (`outils/prendre_lot*.sh`), jamais une commande qui cite le chemin.
- Mixkit n'a AUCUN plan de couvreur, de démoussage ni de nettoyeur haute pression en licence « Free » (recherches roof, roofer, tiles,
  cleaning, pressure-washer, moss, gutter) : pluie / toits sous la pluie seulement (2738, 2209, 2716, 2846).

## 06/11 soir — phrases réenregistrées + logo toiture
- Reçu « Spot & Choo’s Canggu 7.m4a » (19:16) -> `voix off/jf_phrases_reprises.m4a` : « Combien coûte vraiment une toiture… » ×2,
  « Et un jour, vous vous retrouvez avec une réfection complète à financer » ×2 (+ un bout). « Regardez vos tuiles » non refait (gardé).
- `travail/jf_voix_AB.wav` = voix A (272,04 s) + 2 s + phrases B ; `travail/voix/jf_voix_AB.json` = morceaux de A + ceux de B décalés de
  274,043 s (m113-m119) : AUCUNE retranscription de A. p02 : m114 (accroche, 2e prise) ; p04 : m118 « et un jour, » + m119 (dernière prise).
  `outils/voix_complete.sh` lit maintenant la source dans `travail/voix_<pub>.avant_bornes.json` (avant : dans voix.json, déjà écrasé).
- « réfection » : Whisper écrit « réflexion » sur toutes les prises, Y COMPRIS le témoin « une réfection de toiture » du script 2 une fois
  isolé -> écoute isolée non concluante. Choix forcé (`kit/choix_force.py` : log-probabilité des deux textes, moins l'a priori
  mesuré sur du bruit sans voix) : nouvelles prises ≈ témoin réfection, ancienne prise 1 nettement « réflexion » -> gardé.
- Timbre B / A comparé sur les MÊMES phrases (spectre moyen) : écarts de ±2-5 dB de sens opposé d'une phrase à l'autre = diction, pas
  micro ; niveau +1,5-2 dB nivelé par voix.py (gain par morceau).

## 17/11 — « cent » coupé (p02) + réverb de la pièce retirée (p02, p03, p04 re-exportées)
- Retour : « à 15 s dans la p2 on n'entend pas le mot 100 en entier » ; « sur toutes les pubs on entend grave un genre d'écho, de
  réverb (l'endroit où j'ai enregistré) : qu'on ne l'entende pas du tout ».
- « cent » : il n'y a JAMAIS eu de « et » après « cent » (Whisper inventait « entre 100 et 100 ») ; le b_fixe 40,935 du 06/11 tombait
  dans la transition s -> an de « cent » (« s » 40,78-40,95, voyelle 40,97-41,12, isolée : « sons ») et retirait la voyelle ;
  fins_morceaux l'avait dit (« m18 FIN coupée, -24 dB ») et un verdict l'avait fait taire (marqué FAUX dans reprises_verifiees.json).
  b_fixe retiré -> fin au vrai silence 41,24 ; choix forcé « entre 100 » : ancienne voix +7,0 / +0,5, nouvelle +11,0 / +6,4.
- Réverb : `work/outils/dereverb/sans_reverb.py` (Roformer MONO anvuew, venv à part) -> `travail/jf_voix_AB_sansreverb.wav` (+ son
  début `jf_voix_scripts_2-4_sansreverb.wav` pour la p03), décalage 0 ; clé « son » dans les travail/voix_<pub>.avant_bornes.json
  (kit_diag/voix.py : son monté seulement ; bornes / contrôles sur src). Traîne en fin de morceau -21 -> -28 dB sous la voix, fond
  -10 dB, fins de mots inchangées (fins_avalees avant / après ±1 ; « différents » p02 et « besoin » p04 = biais du test, mêmes
  scores avant / après et sur les prises sœurs, voyelle finale vue au profil). Une 2e passe du modèle ne retire plus rien (-49 dB).
- Chaîne : outils/sans_reverb_1711.sh (journaux travail/voix_complete_1711_*.log, fins_avalees_*_1711.txt) ; rendus
  travail/rendus_1711.log : les 3 pubs re-rendues (minutage voix bougé de quelques ms ; p03 enfin montée au temps exact du .m4a),
  4 musiques chacune, -14,1/-14,2 LUFS, garde-fou des coupes sans blocage, planches regardées. Sauvegardes : pubs/<pub>/avant_sansreverb_1711/.
