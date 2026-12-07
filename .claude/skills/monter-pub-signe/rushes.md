# Inventaire des rushes (tournages du 8 et du 21 octobre 2026)

Depuis le 27/10 les rushes du 8/10 sont rangés dans `Rush/ancien rush/` (kit/paths.py les trouve tout seul ; les edl des pubs 01-10 ont été recâblés).

Fichiers : `Rush/DJI_…_NNNN_D.MP4` (1728×3072, vertical). Son extrait dans `work/audio/NNNN.wav`, transcription brute dans
`work/tr_mlx/NNNN.json`. Les temps ci-dessous sont en secondes dans le rush. **« mesuré »** = bornes vérifiées au son
(`in` / fin prêts pour l'EDL, marges comprises). Les autres sont les temps approximatifs de la transcription : à mesurer avec
`kit/takes.py` avant usage. Colonne « pub » = déjà utilisé dans cette pub (une prise peut resservir, mais varie quand tu peux).

## Décors

| Rush | Décor | Cadre |
|---|---|---|
| 0080 | **t-shirt gris** — devant la maison de Roquefort-les-Pins (mur crépi, porte, échelle) ; accroches intérieures (poutres, papier peint) | visage ~210 px → zooms 1.0-1.25 |
| 0081 | essais au porche (accroche « sceptique ») | |
| 0082 | **porche** du chantier (poutres, échelle, porte sur le jardin) | Rayan proche, visage ~190 px |
| 0084, 0085 | **couloir** du chantier (murs bruts) | proche |
| 0093, 0095, 0096 | **dehors**, devant une maison en pierre en rénovation avec échafaudage et piscine en chantier, ciel gris | Rayan plus loin, visage ~140 px → zoom 1.2-1.45, ou plan large qui montre la maison |
| 0097 | accroche de la variante 1 refaite (décor non vérifié) | |
| 0078, 0079, 0087-0091 | essais, coulisses, conversation : rien d'utilisable pour les scripts | |

Le rush 0086 n'existe plus dans `Rush/` (seule sa transcription reste : une conversation, hors sujet).

## Rush 0082 — porche (477 s)

| Temps | Texte | État | Pub |
|---|---|---|---|
| 30.32 → 35.87 | C'est quand même fou que certaines personnes me disent que Meta Ads, ça ne fonctionne pas, alors que ça a littéralement permis de générer ce genre de chantier. | parole mesurée | 08 |
| **62.87 → 69.84** | C'est quand même fou que quasiment tous les entrepreneurs du BTP pensent que Meta Ads, ça ne fonctionne pas, alors qu'aujourd'hui, ça a permis de générer ce genre de chantier. | mesuré (« Vas-y, go ! » juste avant, exclu) | 03 |
| **144.63** (116 images) | Si vous construisez des maisons neuves et que votre carnet de commandes dépend encore du bouche à oreille, | mesuré | 01 |
| 155.2 → 162.4 | J'ai un système que j'implémente directement dans votre entreprise pour que vous receviez chaque mois des demandes de projet de construction qualifiée. | **ÉQUIPE (soufflé) : interdit** | — |
| **181.98** (229 images) | J'ai un système que j'implémente directement dans votre entreprise et qui vous permettrait de recevoir chaque semaine des demandes de devis pour de la construction de maisons neuves. | mesuré | 01 |
| 201.4 → 204.5 | Pas besoin de me croire sur parole. Il suffit de voir où est-ce que je suis actuellement. | **ÉQUIPE (soufflé) : interdit** | — |
| **217.05** (113 images) | Et puis pas besoin de nous croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement. | mesuré | 01, 08 |
| **258.70** (333 images) | Par exemple, chez T&T Construction, on a apporté 5 demandes de construction de maison neuve, 8 demandes de rénovation complète, et tout ça en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi. | mesuré | 01, 08 |
| **311.16 → 318.26** | Ah oui, et aussi, Infiniment Bleu, qui a reçu 30 demandes de devis en seulement un mois de campagne et a signé son premier chantier en moins de deux semaines. | mesuré (« Ah oui, et aussi » collé, on le garde) | 01, 03 |
| 328.6 → 335.3 | Ce n'est pas de la chance, c'est une méthode qu'on répète à chaque entreprise du bâtiment… | fin bancale, éviter | — |
| **336.69 → 340.19** | Et c'est pas de la chance, c'est une méthode qu'on applique à chaque entreprise. | mesuré | 03, 08, 10 |
| **346.89** (138 images) | Et c'est pas de la chance, c'est une méthode qu'on applique à chaque constructeur de maison qu'on accompagne. | mesuré | 01 |
| 372.12 → 376.5 | Cliquez sur le bouton En savoir plus et on regarde ensemble ce qu'on pourrait vous apporter comme chantier. | **rejetée par Rayan (« Non. » à 376.7, refaite à 377.97) : ne pas utiliser** | — |
| **377.89** (116 images) | Cliquez sur En savoir plus et on regarde ensemble quel chantier on pourrait vous apporter. | mesuré (la reprise après le « Non ») | 01, 02, 07, 10 |
| **398.30 → 402.55** | Cliquez sur le bouton En savoir plus et on regarde ensemble quel chantier on pourrait vous apporter. | mesuré | 01, 05, 06, 08 |
| 412.7 → 423.7 | Constructeur de maison, combien de chantiers signez-vous chaque mois ? Pour la plupart des entreprises, la réponse change. | essai de la variante 2 | — |

## Rushes 0084 et 0085 — couloir (variante 2)

| Rush, temps | Texte | Pub |
|---|---|---|
| 0084 **35.38** (84 im.) | Si vous êtes constructeur de maison, j'ai une question à vous poser. | 02 |
| 0084 **38.31** (61 im.) | Combien de chantiers signez-vous chaque mois ? | 02 |
| 0085 **0.34** (121 im.) | Pour la plupart des entreprises du bâtiment, la réponse varie d'un mois à l'autre. | 02 |
| 0085 **7.50** (74 im.) | Et c'est exactement ça le vrai problème. | 02 |
| 0085 54.5 → 62.4 | Nous avons mis en place un système que nous implémentons directement dans votre entreprise et qui vous apporte des chantiers de construction neuve directement dans votre agenda. | libre (à mesurer) |
| 0085 **119.01** (136 im.) | Nous avons mis en place un système qui apporte directement des demandes de construction neuve dans votre agenda. | 02 |
| 0085 **133.85** (285 im.) | Chez T&T Construction, on a apporté 5 demandes de construction de maison neuve et 8 demandes de rénovation complète en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi. | 02 |
| 0085 **152.48** (111 im.) | Chez New Home, sur la Côte d'Azur, nous avons généré plus d'un million d'euros de demandes de projets. | 02 |

« Même méthode » (0084/0085) : trop court, **refusé par l'utilisateur**. Le reste du couloir est plein de reprises et de voix de l'équipe.

## Rush 0093 — dehors (variante 9, « places limitées »)

Bruit de fond fort par moments (de 88 à 102 s le détecteur voit un seul bloc) : mesurer avec `takes.py` et vérifier à l'oreille des chiffres.

| Temps | Texte | État | Pub |
|---|---|---|---|
| 15.02 → 18.18 | Entreprise du BTP, nous n'accompagnons que 3 entreprises ce mois-ci. | accroche de la variante 9 | 09 |
| 26.5 → 32.7 | Pourquoi ? Parce que le système qui a permis de générer ce chantier, on l'implémente directement chez vous et ça, ça prend du temps. | mesuré | 09 |
| **38.59 → 48.74** | Le résultat, chez T&T Construction, on a pu générer 8 demandes de rénovation complète et 5 demandes de construction de maison neuve en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi. | mesuré (« chez T&T » commence vers 39.4 si on veut couper « Le résultat ») | 03 |
| 53.93 → 58.1 | Chez New Home, sur la Côte d'Azur, on a généré plus d'un million d'euros de projets. | mesuré | 10 |
| 67.44, 72.21 → 74.8 | Et chez New Home, plus d'un million d'euros de projets générés. | mesuré | 04 (67.44), 09 (72.21) |
| 76.7 → 78.0 | « Même méthode, même résultat à chaque fois » | **ÉQUIPE : interdit** | — |
| à partir de ~78 s | (bruit de machine fort) | **inutilisable** : le « Cliquez… avant que les places soient prises » de 0093 est couvert ; prendre celui de 0096 | — |

## Rush 0096 — dehors (variante 10) — **attention : beaucoup de phrases soufflées par l'équipe**

| Temps | Texte | État | Pub |
|---|---|---|---|
| 0.8 → 7.9 | Entreprise du BTP, combien de chantiers pourriez-vous signer chaque mois si vous ne dépendiez pas du bouche-à-oreille ? | accroche de la variante 10, à mesurer | réservé 10 |
| 30.0 → 32.6 | La plupart des entreprises du bâtiment subissent le bouche à oreille. | à mesurer | libre |
| **37.89 → 41.56** | Aujourd'hui, la plupart des entreprises dépendent du bouche-à-oreille et subissent les creux. | mesuré (« Ok » juste avant, exclu) | 03, 04, 10 |
| 41.9 | « On installe un système directement chez vous » | **ÉQUIPE (−13 dB) : interdit** | — |
| 45.95 → 47.17 | « Et vous n'avez pas à nous croire sur parole » | **ÉQUIPE (−11 dB, lèvres de Rayan fermées) : interdit** | — |
| 49.61 | « On… » | faux départ | — |
| **50.14 → 53.64** | On installe le même système qui a permis de générer ce chantier dans votre entreprise. | mesuré | 03 |
| 55.0 → 56.5 | « Et vous n'avez pas besoin de nous croire sur parole » | **ÉQUIPE : interdit** | — |
| **57.18 → 58.71** | Et puis pas besoin de croire sur parole. | mesuré (Rayan, lèvres vérifiées) | 03 |
| **68.10 → 69.49** | Cliquez sur En savoir plus | mesuré | 03 |
| 0.75 → 7.9 | Entreprise du BTP : combien de chantiers pourriez-vous signer chaque mois si vous ne dépendiez pas du bouche-à-oreille ? (accroche A) | mesuré | 04 |
| 19.82 → … | Entreprise du BTP, combien de chantiers pourriez-vous signer chaque mois si vous aviez un flux de chantiers régulier ? (accroche B) | mesuré | 10 |
| 28.26 → 28.9 | faux départ | — | — |
| 29.47 → 32.5 | Aujourd'hui, la plupart des entreprises du bâtiment subissent le bouche-à-oreille. | **suivie d'un « Non » de l'équipe, refaite à 35.15/37.89 : ne pas utiliser** | — |
| **70.21 → 73.72** | Cliquez sur En savoir plus avant que les places soient prises et on regarde ensemble votre cas. | mesuré (prise propre, sans bruit) | 09 |
| **72.57 → 74.15** | et on regarde ensemble votre cas. | mesuré (pose tenue jusqu'à 74.15) | 03 |

## Autres

- 0081, 0 → 8.3 : « C'est quand même fou que certains entrepreneurs du bâtiment me disent que Meta Ads ça ne marche pas, alors
  qu'aujourd'hui Meta Ads a permis de générer ce genre de chantier. » (à mesurer ; autre accroche « sceptique » possible).
## Rush 0080 — t-shirt gris, chantier de Roquefort-les-Pins (dérush complet : `work/derush/0080.txt`)

Toutes les prises au niveau de Rayan (+0 à +3 dB) ; tout ce qui est marqué « équipe ? » dans le dérush est soufflé : interdit.

| Temps (parole) | Texte | Pub |
|---|---|---|
| **1.25 → 9.03** | (regard furtif vers la maison à 5.3-5.7 : normal, gardé) On est actuellement sur un chantier qu'on a généré pour un de nos partenaires, du coup, sur la Côte d'Azur. On est actuellement à Roquefort-les-Pins, c'est une maison de plus de 100 m², il y a tout à refaire. (« Ok donc super content » avant : coupé) | 07 |
| 28.26 | « Et là ils ont… » faux départ | — |
| 29.00 → 30.62 | Si vous aussi vous voulez des projets comme ça, … | **Rayan regarde l'équipe, pas la caméra : interdit** (retiré de la pub 07) |
| **74.67 → 78.12** | Vous construisez des maisons neuves et votre carnet de commandes dépend encore du bouche à oreille ? (devant la maison) | 06 |
| **116.31 → 121.28** | J'ai un système que j'installe directement dans votre entreprise et qui a même permis de générer ce genre de chantier. | 06 |
| **143.19 → 147.96** | (même phrase, autre prise) | 07 |
| 158.35 → 163.60 | J'ai un système que j'implémente directement dans votre entreprise et qui a même permis de générer ce genre de chantier sur lequel on est actuellement. | libre |
| **218.08 → 221.52** | Avec ce système, vous allez recevoir plusieurs demandes de devis chaque mois. | 05, 06 |
| **223.41 → 231.47** | Avec ce système, vous allez recevoir plusieurs demandes de devis chaque mois pour de la rénovation complète ou de la construction de maison, exactement comme notre partenaire ici sur la Côte d'Azur. | 07 |
| **249.45 → 258.57** | Par exemple, chez T&T Construction, on a apporté 5 demandes de construction de maison neuve, 8 demandes de rénovation complète, en moins d'un mois pour seulement 400 euros de budget publicitaire investi. (« Chez T&T… » seul : entrée à 249.88) | 05, 06 |
| 382.12 → 385.67 | Vous construisez des maisons neuves et votre carnet de commande dépend encore du bouche à oreille ? (à l'intérieur) | libre |
| **422.85 → 430.97** | Vous construisez des maisons individuelles et vous recherchez plus de chantiers ? J'ai un système que j'implémente directement dans votre entreprise et qui a même permis de générer ce genre de chantier. (à l'intérieur, Rayan marche vers la caméra) | 05 |

Aucune prise « Cliquez sur En savoir plus » en t-shirt gris : on passe au porche (0082, t-shirt noir) face caméra pour le bouton (validé par l'utilisateur).
Plans de coupe sans personne : 468.45 → ~472.3 (cheminée puis porte et échelle), 316.62 → ~317.7 (pièce, plaques de plâtre).
Photos tirées du rush : `kit/img/chantier-interieur.jpg` (0080 à 471.5).
- 0097, 4.0 → 12.4 : accroche de la variante 1, deux fois.

## Accroches réellement tournées → pubs (décidé le 2026-10-13)

04 = accroche A de 0096 (bouche-à-oreille) · 05 = « maisons individuelles… plus de chantiers » (0080, intérieur) · 06 = résultat
T&T en ouverture (0080) · 07 = « on est sur un chantier généré pour un partenaire » (0080, vlog) · 08 = « C'est quand même fou que
certaines personnes… » (0082) · 09 = « 3 entreprises ce mois-ci » (0093) · 10 = accroche B de 0096 (flux régulier).

## Ce qui n'a PAS été tourné (cherché dans toutes les transcriptions)

Accroches propres aux variantes 3, 4, 5, 6, 7 et 8 : « plus de 500 000 euros de chiffre d'affaires », « le plafond du
bouche-à-oreille », « le bouche-à-oreille ne fera jamais grandir votre entreprise », « 400 euros, 13 demandes » en ouverture,
« un chantier à 300 000 euros du côté de Nice », « vous avez déjà essayé de faire de la publicité ». Rayan ne dit jamais
« Nice », « 300 000 euros », « haut de gamme », « 13 demandes » ni « rénovation de piscine ». Pour ces pubs : construire avec les prises existantes (section 4 du skill) et porter
l'angle par le texte à l'écran, en le signalant à l'utilisateur.


## Tournage du 21/10 — terrasse d'une maison en rénovation (étais rouges, tuiles, brouette), polo noir

Fond très propre (−63 dB) : débruitage DeepFilterNet (debruitage.json, 30 dB) sur les pubs qui mélangent avec les anciens rushes.
Étalonnage : G_TERRASSE (courbe du porche, saturation 1,38) dans les prises.py des pubs 11-14. Visage ~190 px (0236) : zooms 0.82-1.28.

| Rush, temps (parole) | Texte | Pub |
|---|---|---|
| 0236 29.87 → 33.90 | Aux entreprises du BTP qui font minimum 500 000 € de chiffre d'affaires annuel. (faux départs avant) | 11 |
| 0236 93.03 → 97.97 | Combien de chantiers qualifiés pourriez-vous signer en plus chaque mois si vous aviez un flux de demandes régulier ? | 11 |
| 0236 103.41 → 107.33 | À ce niveau, dépendre du bouche-à-oreille, c'est subir les creux entre deux gros chantiers. | 11 |
| 0236 111.16 → 115.54 | Chez Signé, on installe directement dans votre entreprise un système pour que cela change complètement. | 11 |
| 0236 119.80 → 123.12 | Et vous n'avez pas à me croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement. | 11 |
| 0236 135.57 → 139.83 / 143.54 → 146.22 / 167.17 → 171.82 | Vous dirigez une entreprise du BTP… / …le bouche-à-oreille a un plafond. / C'est bien, il vous a amené jusqu'ici… | 12 |
| 0236 222.12 → 228.84 | Chez Signé, on installe directement… chaque mois des demandes pour des projets qualifiés. (« J'ai signé, on a ça… » 220.57 = faux départ) | 12 |
| 0236 234.19 → 237.46 | Et puis pas besoin de croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement. | 12 |
| 0236 277.00 → 280.29 / 282.44 → 286.99 | Plus d'un million… en quelques semaines. / C'est ce qu'on a apporté à New Home… | 13 |
| 0236 **302.33** → 306.16 / 310.20 → 316.37 | Si vous dirigez… par an, / et que vos chantiers dépendent… on installe un système… radicalement. (301.28 = faux départ caché) | 13 |
| 0236 325.91 → 330.87 | Ce n'est pas de la chance ni du hasard, c'est une méthode… (les « prouve, prouve… » et « ce n'est pas de la chance » d'avant : non) | 13 |
| 0236 332.68 → 336.41 | Cliquez sur En savoir plus et on regarde ensemble ce que cela donnerait pour votre entreprise. | 11, 12, 13 |
| 0239 0.43 → 11.54 | (selfie, tenu à la main) Alors encore une fois, je trouve ça vraiment fou… ce genre de chantier. | 14 |
| 0237 (.LRF) 23.55 → 356.11 | vlog « chantier de Benjamin » : prises retenues dans `ads/ad14/prises.py` ; 51-82 = discussion avec l'équipe (ne pas dire que Signé a décroché ce chantier) | 14 |

Pièges : 0093 New Home 72.21 est suivi d'un « Et c'est cette… » à 74.89 (finir à 74.78) ; 0236 « on installe » est souvent
transcrit « J'ai signé / on m'assale » (= « Chez Signé, on installe » / « on installe »).

## Tournage du 6 novembre 2026 — bureau (polo noir, micro tenu à la main) — rushes 0010 à 0019

Script : `Rush/test sinier .pdf` (« Sinier » = Signé) — 3 scripts : (1) « X euros signés après seulement 2 semaines… rouvre ses
portes », (2) témoignage « Antoine » (Rayan dit **Benjamin**), (3) « Bonjour, je m'appelle Rayan et j'ai fondé Signé BTP ».
Fond de la pièce −34 dB sous la voix (accroches −28) : **KIT_VAD_DB=−21** pour le dérush / resserrage (−32 fusionne tout).
Le modèle `work/models/medium-mlx` a perdu ses poids (04/11) : `KIT_WHISPER=mlx-community/whisper-medium-mlx` (cache) ou large-v3.
Rayan est TRÈS près de la caméra : zooms 0,62 (plein cadre) à 0,9 ; menton vers y 900-960 quel que soit le cadre -> icônes à droite
du visage (x≈885, y≈500-800), petits éléments sur le torse (y≈1000), sous-titres centrés 1140-1160. Étalonnage « bureau » et
« écran » : voir `ads/ad15/prises.py`.

| Rush | Contenu | Prises retenues (début → fin réels de la parole) |
|---|---|---|
| 0010 | corps du script 1 (s'ouvre sur « BODY ADS 1, pas la proof » = annonce, finit par « Merci ») | 19.16→22.99, 25.41→28.28, 47.88→52.79, 72.58→77.07, 93.51→97.90 + 110.41→117.00, CTA 138.05→146.31 |
| 0011 | script 2 (Benjamin) | 25.88→31.27, 33.73→35.83, 50.65→56.78 + 60.68→64.91, 78.11→83.72, 96.03→99.16 (93.6 = 1re prise), 107.16→111.70, 116.60→**119.12** (faux départ « il vous manque… un système » collé), 124.59→128.17, CTA 143.49→149.50 |
| 0012 | script 3 | 0.48→3.17, 15.71→19.04, 29.65→31.15 + 33.74→36.91, 40.49→41.11 « Eh bien non », 45.73→46.77, 48.87→51.41, 88.64→92.10 + 94.83→98.59, 109.48→113.89, 125.35→129.64 + 131.78→134.04 + 135.40→137.05, 149.43→152.26, 160.25→163.97, 165.90→167.53, 168.63→170.94 |
| 0013-0016 | **accroches en un seul plan** : la caméra part du DEVIS (total 342 766,05 € surligné), Rayan dit « 342 000 € … », puis panoramique vers lui | 0016 0.83→11.41 (dernière, « une semaine », panoramique 4,0-5,5 s) ; 0014 3.42→13.59 (« deux semaines » = script, faux départ 0.93-2.30 exclu, panoramique 6,6-7,7 s) ; 0013 « …c'est le genre de résultat qu'on apporte » ; 0015 sans durée |
| 0017 | écran : liste des demandes (construction), Rayan la LIT (« Donc voilà. Aperçu de tarif pour une maison, … et comme ça il y en a plus d'une trentaine ») — noms des prospects lisibles | 0.94→15.41 (fond −23 dB) |
| 0018 | faux départ de 0019 | — |
| 0019 | écran : devis de rénovation (342 766,05 € TTC) ; « Et donc ici, voici un autre devis généré grâce à **un autre** système (choix forcé : pas « notre »), cette fois-ci par contre dans le secteur de la rénovation » | 0.36→6.05 ; total vers y 0,65 du cadre -> recadrage `broll_crop` [0, 761, 1300, 2311] |
