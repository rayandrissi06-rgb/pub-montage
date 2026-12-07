# Alpes TCR — pubs Meta en motion design (Grenoble, Chambéry, Annecy, Lyon)

Demande du 2026-11-06 (≈ 02:25) : « 2 nouveaux montages, Alpes TCR et TGC JF Toiture ; voix off dans Téléchargements (5 et 6) et
scripts ; utilise bien tous les skills appropriés, style de montage, erreurs à ne pas refaire ». Puis : « les assets d'Alpes TCR je te
les donne après » (reçus à 02:26, dossier décompressé) ; « commence par Jeff » -> Alpes TCR préparé pendant que Jeff attend ses voix.
Autorisation du même soir (tous les clients BTP) : illustrer avec les assets d'une autre entreprise cliente si besoin, sans logo ni nom.
Moteur commun `client Rayan/kit_motion` (skill `monter-pub-clients-rayan`), chaîne voix enregistrée de BT Services / TGC JF Toiture.

| Pub | Script (`script/alpes_tcr.md`) | Voix | Durée | État |
|---|---|---|---|---|
| p01_peur_acompte | 1 — « La peur de l'acompte » | `voix off/alpes_voix.m4a` | 47,3 s | **EXPORTÉE 06/11** (4 musiques, -14,1/-14,2 LUFS, planches regardées) |
| p02_devis_clair | 2 — « Le devis clair » | idem | 47,2 s | **EXPORTÉE 06/11** |
| p03_pierre_pise | 3 — « La spécialité pierre et pisé » | idem | 41,9 s | **EXPORTÉE 06/11** (cartes vérifiées en instantanés) |
| p04_neuf_piscine | 4 — « Construction neuve et piscine » | idem | 44,7 s | **EXPORTÉE 06/11** |

## Fournis (jamais modifiés)
- `asset/Alpes TCR Assets/` (copie APFS du dossier décompressé de Téléchargements) : 39 photos de chantier, 16 captures d'écran
  (Samsung Internet / Facebook : souvent des piscines, avec interface du téléphone à recadrer ou écarter), 10 VIDÉOS.
  Planches numérotées : `analyse/planche_photos_1.jpg`, `_2.jpg` (index `analyse/planche_photos.txt`).
- Repérage (06/11) :
  - piscines : finies #02, #07 (maison blanche neuve + piscine), #41, #50 (margelles beiges), #51 (carrelage vert) ; en construction
    #03-#06, #10, #44, #46 ; le bassin #37 (pierre verte) ;
  - maison en PIERRE (script 3) : façade avant #13-#15 (pierres, volets bois), chantier #23-#30 (échafaudage, ouvertures neuves aux
    encadrements clairs, toit refait), ouvertures de murs porteurs DANS la pierre #19-#21 (étais, gravats) ;
  - construction neuve : #08, #36, #38, #40, #17 (cube béton), #39 (maisons en brique en cours) ; terrassement / fondations #09, #12,
    #31-#35, #42 (ferraillage) ; véranda #16 ; plateau à rénover #22.
  - vidéos : `20250513_151137.mp4` (dalle, ouvriers, laser), `20251002_144037.mp4` (mur de soutènement, piscine), `20251209_112945.mp4`
    (maison en pierre sous échafaudage, toupie), `20251217_164340.mp4` (terrassement, un ouvrier au téléphone), WhatsApp (848×480 et
    portraits ~470×850) : bassin en blocs à bancher, escalier béton, regard, murets, intérieur en cours.
- Logo : aucun dans les assets (à chercher dans les captures / en ligne ; sinon nom en typographie comme BT Services).

## Nom et thème (06/11)
- Aucun logo trouvé (seulement une fiche d'annuaire « Alpes t.c.r. », maçonnerie, Eybens) : nom en typographie `outils/nom_typo.py`
  (« ALPES | TCR », Avenir Next) -> `img/logo_full_*`, `logo_mark_*` ; nom d'ANGLE à part (`logo_coin_light.png` : ALPES blanc +
  ombre douce — en bleu, il disparaissait sur le ciel et les façades claires). Couleurs : bleu glacier `#2e8bc0` + ardoise `#152027`,
  transition « pente », zone « grenoble · chambéry · annecy · lyon ». Si Alpes TCR a un logo : remplacer `img/` + theme.json.

## Voix (06/11)
- 4 scripts lus à la suite (« The Wabi 5 ») : `outils/morceaux.sh` (144 morceaux), `pubs/<pub>/voix.json` = dernière bonne prise
  (copies avant bornes `travail/voix_<pub>.avant_bornes.json`), `outils/voix_complete.sh` (même chaîne que BT / JF Toiture).
- Doutes tranchés à l'écoute (`travail/ecoute_doutes.txt`) : « DTU » (pas « détails »), « on fait l'inverse », « Peur d'un travail
  bâclé », « Que votre PROJET soit modeste » (il dit projet, script : budget -> affiché « projet ») ; « et vous êtes suivi » (le « et »
  est dans le son : retiré par erreur puis remis — ATTENTION : le texte des sous-titres vient de build/voix_segments.json écrit par
  voix.py : après un changement de texte dans voix.json, relancer voix.py PUIS mots.py) ; « et vous recevez » (pas « recevrez »).
- Script 4 « construction d'œuvre » (3 écoutes sur 3) -> « construction neuve, extension » repris du script 1 (m19, m20).
- Prises coupées au creux (b_fixe) : m47 après « un prix global », m67 après « ci-dessous », m95 après « Lyon », m135 après « qualité ».
- « un acompte » (accroche p01) : Whisper entend « un incompte » sur les deux prises ; 1re prise gardée ; proposé à l'utilisateur de
  la refaire s'il enregistre (facultatif).

## Plans (06/11)
- Peurs = plans Mixkit (241, 1587, 4714, 25595, 10452, 2459, 28901, 4508, 25592, 4701, 39692), JAMAIS un chantier du client comme
  mauvais exemple ; tout le reste = vidéos / photos du client (accroche p03 = maison en pierre sous échafaudage, p04 = piscine en blocs,
  dalle coulée à la pompe, le patron qui montre le terrain WA0015, mur de soutènement + pool-house).
- Correspondance des vidéos WhatsApp vérifiée à l'image (06/11) : WA0012 = maison neuve (tour extérieur), WA0009 = piscine en blocs
  (13 s), WA0002 = escalier béton, WA0013 = murets, WA0001 = intérieur (cartons « Isover » à éviter), WA0015 = terrain montré à la main.
- Aperçus regardés : #25 / #26 = même façade (une seule par pub) ; terrassement 20251217 : l'ouvrier au téléphone n'est pas à l'image au
  début -> 1442 / 4517 / 10452 pour « on décroche, on vous rappelle ».
- Cartons de fin : « et vous recevez votre » 56 px + « devis sous 48 heures. » 64 px (à 72 px, « 48 » passait à la ligne sans « heures »).
- Rendus : `kit_motion/outils/file_rendus.sh` (journal `travail/rendus.log`) ; exports `exports/<pub>/Alpes_TCR_P0N_…_<musique>.mp4`.

## 06/11 soir — retour du client (Kadem, WhatsApp 21:30-21:34)
- « À la 26e seconde il y a une photo, j'aimerais bien la supprimer et en mettre une autre » = p01, « Un devis clair, détaillé » (25,6-27 s) :
  le ferraillage (#34 dalle_fer) -> SA photo : le gros œuvre béton devant la montagne (#40 `neuf_gros_oeuvre`, capture 1080×975 des
  assets, plus nette que la copie WhatsApp), cadrée x 0,42. Plan d'avant : `travail/p01_plan.avant_photo_kadem_0611.py`. Re-rendu p01
  (4 musiques) après la file Voltancre (journal `travail/rendus_photo_kadem.log`).
