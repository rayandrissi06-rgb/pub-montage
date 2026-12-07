---
name: monter-video-webserve
description: Monte de A à Z une vidéo Instagram verticale (9:16) pour l'agence webserve, dans le style des références du client (comptes « Tate Alarm » / WNY) — bande d'image 4:3 sur fond noir qui s'ouvre, un seul mot de sous-titre à la fois, étalonnage propre « entre standard et naturel » (choisi par le client), aucune marque à l'écran, vidéo réagie montrée à l'image, musique sombre très présente — à partir des rushes de webserve/rush et des scripts de « Scripts réels 5x6.md ». À utiliser dès que l'utilisateur dit « monte la vidéo webserve N », « monte le script N », « passe à la vidéo webserve suivante », « refais le rendu webserve », « change la musique de la vidéo webserve N » ou demande une retouche sur une vidéo webserve.
---

# Monter une vidéo webserve

Client : l'agence **webserve** (présentateur : jeune homme aux cheveux bouclés, t-shirt noir, Monaco ; il vend des sites et parle
cold calling / prise de rendez-vous). L'utilisateur (Timéo) veut le niveau d'un monteur pro, **dans le style exact des références
du client** — « c'est différenciant sur mon marché, les gens ne le font pas ». Ce n'est **pas** le style Signé : ici la sobriété est
le style (aucune icône, aucune carte, aucun zoom punch). Mais toute la **méthode** Signé s'applique (dérush, coupes dans les
silences, mot pour mot, contrôles, plusieurs musiques, export vérifié). Lis aussi le skill `monter-pub-signe` (sections 2, 4, 6, 11)
pour les règles de méthode : elles valent ici.

## 1. Ce qui fait foi
1. Les 6 vidéos de `webserve/reference /` — analyse chiffrée dans **`webserve/analyse/style_reference.md`** (à relire).
2. Les retours de l'utilisateur (`webserve/suivi.md` et la mémoire).
3. `webserve/Scripts réels 5x6.md` : les scripts (numérotés 1 à 15, liens des vidéos à « réagir »). Le présentateur ne suit pas
   le script mot à mot ; monter au plus près de ce qui a été pensé au tournage, et signaler les écarts.

## 2. Rangement (demandé : « que ce soit ordonné, que rien ne se mélange »)
```
webserve/
  rush/                 rushes bruts (ne jamais modifier) ; rush/Déjà montés/ = scripts déjà montés (y ranger chaque rush une fois sa vidéo livrée)          reference /   vidéos de référence du client
  Scripts réels 5x6.md  scripts                                     analyse/      analyse des références (style_reference.md)
  travail/              audio/ (wav 16 kHz par rush), tr/ (transcriptions complètes), derush/, frames/, grade/, blk/
  kit_ws/               moteur du style webserve (bake_band, compose_ws, style_ws.css, export_ws, polices)
  musique/              musiques Epidemic téléchargées pour webserve
  videos/vNN_<sujet>/   une vidéo = coupes.py, edl.json, words.json, word_fixes.json, plan.py, assets/, build/, renders/
  exports/vNN_<sujet>/  les MP4 livrés (une version par musique) ; supprimer les versions refusées
  suivi.md              état de chaque vidéo, décisions, écarts au script
```
Le kit partagé `kit/` (racine) sert aux deux clients ; ses chemins se règlent par variables d'environnement :
**toujours lancer depuis la racine avec** `KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24`.
(`KIT_VAD_DB=-24` : les rushes sont tournés dehors, le bruit de fond est à −35 dB ; avec le seuil Signé de −32 aucun silence
n'est détecté.) Python : `work/.venv/bin/python`.

## 3. Chaîne
```bash
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24; V=webserve/videos/vNN_sujet
# 0. nouveaux rushes : audio + transcription complète (large-v3 conseillé)
ffmpeg -i webserve/rush/<fichier> -vn -ac 1 -ar 16000 -c:a pcm_s16le webserve/travail/audio/NNNN.wav
work/.venv/bin/python work/mlx_tr.py webserve/travail/tr webserve/travail/audio/NNNN.wav
# 1. dérush : prises réelles (début/fin mesurés), faux départs, reprises
work/.venv/bin/python kit/takes.py 0001 37.5 48.9  0001 57.0 63.95
# 2. coupes.py (mkedl + étalonnages par décor + traitements par morceau) -> edl.json
work/.venv/bin/python $V/coupes.py
python3 kit/bake_voice.py $V
work/.venv/bin/python kit/make_words.py $V                                     # modèle moyen
KIT_WHISPER=mlx-community/whisper-large-v3-mlx work/.venv/bin/python kit/make_words.py $V   # grand modèle (le plus juste ici) : comparer, garder le meilleur
work/.venv/bin/python webserve/kit_ws/mots_prise.py 0004 303.4 319.6   # dérush fin : mots + blocs d'une plage (couper au mot près)
work/.venv/bin/python kit/make_words.py $V --no-transcribe                     # après word_fixes.json
KIT_END_TAIL=0.5 work/.venv/bin/python kit/tighten.py $V && python3 kit/bake_voice.py $V   # blancs ~0,2 s (une fois) ; fin = temps où il tient la pose
work/.venv/bin/python kit/gaze.py $V                                           # regard caméra
# 3. musique : calage sur le temps fort, niveau des références
work/.venv/bin/python kit/music_fit.py $V <DROP_s> webserve/musique/*.mp3 --target 11 --peaks 8
# 4. plan.py (plans, mots, bruitages, VERSIONS) puis la bande vidéo
work/.venv/bin/python $V/plan.py && work/.venv/bin/python webserve/kit_ws/bake_band.py $V
work/.venv/bin/python kit/audit.py $V
cd $V && npx --yes hyperframes@0.6.81 lint && npx --yes hyperframes@0.6.81 snapshot --describe false --at …   # regarder les planches
cp assets/mix_<A>.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 nohup npx --yes hyperframes@0.6.81 render . -q high -f 30 -o renders/vNN_v1.mp4 > renders/render.log 2>&1 &
cd ../../.. && work/.venv/bin/python webserve/kit_ws/export_ws.py $V renders/vNN_v1.mp4 Webserve_VNN_<Sujet>_v1
```
`export_ws.py` refuse un rendu sans mots ou sans bande noire (et sans filigrane / carton s'il y en a), mesure −14 LUFS et crête ≤ −1 dBFS, et fait
`build/planche_export.jpg` : **la regarder** (c'est le fichier livré).

## 3 bis. Relecture de la voix (retour client du 2026-10-16) — ET TEMPS : juste milieu
**RÈGLE TOUS CLIENTS (2026-10-19) : ne jamais couper une phrase.** Un morceau gardé commence au début d'une phrase et finit à sa fin (regarder ce qui précède et ce qui suit dans le rush) : pas de début retiré, pas d'aparté retiré au milieu, pas de fin coupée, même dite tout bas. Une phrase trop longue ou inutile se retire EN ENTIER. À l'intérieur d'une phrase, on ne retire que les silences, les reprises / faux départs et les mots parasites. (Vidéo webserve 14 : « à 1:02 tu as coupé la phrase de Ryan… retiens ça dans les règles pour tout, de ne pas couper les phrases ».)

**RÈGLE TOUS CLIENTS (2026-10-19, après une reprise laissée dans la pub Diagonales 04) : `work/.venv/bin/python kit/reprises_fines.py <voix montée.wav>` avant tout rendu** — chaque bout entre deux micro-pauses (≥ 70 ms) est transcrit seul et comparé au suivant ; Whisper efface les répétitions (« si vous avez… si vous avez un projet » passait pour une seule phrase). Vérifier chaque alerte en contexte, corriger la coupe, refaire la suite.
**L'utilisateur (2026-10-16) : « trouver un juste milieu entre aucune erreur et passer mille ans ; je te dirai les grosses erreurs ;
le tout c'est qu'il n'y en ait pas une toutes les 10 secondes ».** Donc : UN passage de reprises.py avant le 1er rendu (en arrière-plan,
pendant bake_band), corriger les vraies reprises d'un coup, rendre une fois. Pas de relecture écrite exigée (export_ws vérifie seulement
que reprises.py a tourné sur la voix finale), pas de re-scan après chaque petite retouche, pas de réécoute des exports, `--only` pour
ne refaire que les plans changés.

Vidéo 03 livrée avec 8 reprises (« Je vais te donner… Je vais te donner un exemple ») et un mot rogné (« process » -> « patience ») ;
vidéo 04 avec 3 faux départs (dont « Mais si tu… » dit **trois** fois) et « sain » rogné. Cause : je me fiais au texte de Whisper,
qui **efface les hésitations** (un mot répété n'apparaît qu'une fois et « dure » 1,5 s), et j'expliquais les alertes de l'audit par
« l'ambiance ». Désormais :
1. **Dérush** : la fin d'une prise ET son début se vérifient à l'oreille isolée (`kit_ws/morceaux.py <vidéo> t0 t1` : la voix en
   morceaux, chaque morceau transcrit seul ; une reprise = deux morceaux qui commencent pareil). Une prise « complète » peut
   commencer par un faux départ collé.
2. **Après le montage de la voix** : `kit_ws/reprises.py <vidéo>` sur toute la vidéo (morceaux + chaque raccord réécouté seul :
   les 2 mots avant / après doivent être entendus en entier). Chaque alerte est vérifiée (écoute isolée, profil de niveau) et
   notée dans `build/relecture.txt` (corrigée / fausse alerte + pourquoi). **`export_ws.py` refuse** sans reprises.txt plus récent
   que voice.wav, et sans relecture.txt si des alertes existent.
3. **Corriger sans tout refaire** : `kit_ws/retoucher.py <vidéo> --retirer t0 t1 | --allonger t d | --avancer t d` (bornes dans les
   silences, garder ~0,25 s de pause), puis `kit/bake_voice.py`, `kit_ws/recaler_mots.py` (remet les mots de la phrase gardée, texte
   d'origine, instants de la nouvelle voix), vérifier que le 1er mot après chaque coupe tombe sur la reprise de la voix, `plan.py`
   (vérifier que chaque plan de coupe couvre toujours sa phrase), `bake_band.py`, puis **repasser reprises.py**.
4. Mot prononcé trop bas (« La plupart » : le « La » ~10 dB sous la phrase) : `edl["gains"] = [[t0, t1, dB]]` (bake_voice).
5. Une alerte de l'audit n'est JAMAIS « de l'ambiance » sans preuve : extrait isolé transcrit (fin coupée à t, t+0,1, t+0,2…).
6. **Pas de saut d'image** (retour du 2026-10-16 : « il faut éviter les sauts d'image ») : aucun bout de face caméra de moins
   de 0,4 s, ni de moins d'1 s coincé entre deux plans de coupe ou collé à une coupe de retouche — le plan de coupe voisin le couvre
   (le faire commencer à la coupe), ou la face caméra est rallongée. `compose_ws.plans()` l'affiche (« ATTENTION saut d'image ») ;
   retoucher.py ne doit pas laisser de morceau de 1-4 images (supprimer ces restes : `--retirer` sur le morceau entier).

## 3 ter. Règles de Reis (le client, 2026-10-17) — priment sur tout le reste
Corrections envoyées en vidéos d'écran (`webserve/correction/`, transcriptions dans `travail/corrections/`) :
- **Musique d'après le contenu** : « valeur » (conseils, listes) = calme, posée, pas excitée ; storytelling dramatique = tension, dramatique.
  « Calme » = **chill style TikTok/Insta** (lo-fi, beat hip-hop, chill trap), pas du classique. Sur 4 versions : 2 un peu dramatiques + 2 chill
  (filtres Epidemic : taxonomySlugs trap / hip-hop / lo-fi-hip-hop + moods dreamy / laid-back).
  **Musiques validées par Reis : `webserve/musique/musiques_validees.md`** (Winning, Last Minute Study, Exile) — les proposer en premier,
  sinon le même style ; niveau ~3 dB au-dessus de `--target 11` (under_voice_db ≈ 3,5-5,5), intro pas trop douce.
  (Reis a aussi parlé d'éviter les musiques des gros créateurs français ; l'utilisateur : « fais comme s'il avait pas dit ça » —
  simplement ne pas copier exprès leur musique.)
- **B-roll bien exposé** : pas de ciel cramé (tout blanc) derrière lui — prendre la partie du clip où le fond est exposé (IMG_0841 : 0-3 s).
- **B-roll : on voit Reis** (pas de lieu vide, paysage ou inconnus seuls — « personne ne fait ça ») ; **centré** ; **net** (partie du clip
  où la mise au point est faite) ; **en action** dès la 1re image (pas quand il regarde la caméra avant de marcher).
  **Sur un b-roll il ne fixe pas l'objectif** (un coup d'œil passe, pas un regard fixe dans la caméra). Les 3 images de l'aperçu NE
  suffisent PAS (0003@84 : regard caméra entre deux images, vu par le client) : pour chaque b-roll où il fait face à la caméra,
  regarder une image toutes les 0,2 s sur toute la durée du plan.
- **Face caméra : marge au-dessus de la tête** (cheveux loin du haut de la bande ; `cam={k: {"face_y": …}}` dans plans()).
- **Mot-clé du lead magnet** (« AGENDA ») : en gros et d'une autre couleur (`c.captions(..., cle={i: …})`).

## 4. Règles du style (mesurées sur les références — ne pas « enrichir »)
- **DURÉE : JAMAIS PLUS DE 3 MINUTES** (règle de l'utilisateur, 2026-10-20, vidéo 03 à 3 min 10 : « au-dessus de 3 minutes, Insta
  ne la propose pas à une nouvelle audience ») — viser **≤ 2 min 55** ; regarder la durée de l'EDL dès le dérush ; `export_ws.py` refuse
  > 180 s. Trop long : retirer des phrases ENTIÈRES (jamais couper dedans) ; vidéo déjà validée : `kit_ws/accelerer.py <export> 1.1 <sortie>`
  (×1,1 au plus, voix à la même hauteur, toutes les images gardées à 33 i/s ; v03 v9 = v8 ×1,1 -> 2 min 53).
- Bande 4:3 1080×810 centrée (y 555-1365), ouverture 1,8 s ; visage à ~33 % de la hauteur de la bande (`face_y`).
- **Un mot à la fois**, Inter SemiBold 31 px, blanc, y = 958, changement sec. Chaque mot ≥ 0,12 s (les petits mots dits vite
  durent 1-2 images chez Whisper) ; retard toléré ≤ 0,2 s. Majuscules accentuées (DÉBUT), apostrophes gardées, pas de ponctuation.
- **Ni filigrane ni carton de fin** (demandé le 2026-10-16 : « enlève le filigrane, je veux pas voir webserve, ni à la fin ») :
  `CompWS(VID)` sans `brand`. La vidéo finit sur le dernier mot, 0,65 s après (`KIT_END_TAIL=0.65` pour tighten
  si le sujet tient la pose ; regarder ce qu'il fait après la dernière phrase).
- **Vidéo « réagie » (react) : on doit la VOIR** (demandé le 2026-10-16). L'utilisateur la dépose dans `webserve/react vidéo/`.
  Elle devient le 1er morceau de l'EDL (image + son propre, `"pre": "volume=…"` pour l'aligner sur la voix du présentateur),
  recadrée dans la même bande 4:3 (gros plan, `face_y` 0,35 : le mot tombe sous le menton, le titre incrusté du reel sort du
  cadre). Synchroniser le rush du présentateur sur le reel (corrélation des enveloppes : le téléphone joue le reel pendant le
  tournage ; v01 : rush 0001 = reel + 8,94 s) et couper sur ses **vraies réactions** (il regarde, sourit, rit) aux bons mots,
  2-3 plans de 1,2 à 3 s ; un raccourci de pause dans le reel se cache sous un de ces plans. Les plans se calculent à partir
  des mots (voir `videos/v01_react_cold_calling/plan.py`), jamais en numéros d'image tapés à la main.
- Plans quasi continus. Aux raccords dans une même prise, alterner le cadre 1,0 / 1,12 (adoucit la coupe). **Plans de coupe : plus que dans la v01**
  (validée, mais « pour la prochaine, un peu plus de b-roll », 2026-10-16) : ≈ 1 toutes les 8-12 s, chacun illustre la phrase (ex. « en cold calling » → plan de nuit 0009 où il compose un numéro) ;
  jamais un écran de téléphone lisible (données de clients). **Pas le même plan deux fois dans une même vidéo** ; entre vidéos,
  c'est souple (« pas une règle stricte ») : d'autres passages d'un clip, les plans forts peuvent revenir, mais éviter qu'on voie toujours
  les mêmes — catalogue `travail/broll/catalogue.md` et `kit_ws/doublons_brolls.py` pour voir ce qui a déjà servi.
  Si de nouveaux b-rolls sont annoncés : tout monter sauf les plans de coupe, ne rien rendre ni exporter. Lent travelling avant sur un long plan sans parole (1,0 → 1,07).
- Étalonnage : **`kit_ws/grades.py`** (commun à toutes les vidéos ; `from grades import G_JOUR, G_NUIT, G_REEL, grades` dans coupes.py,
  `e["grades"] = grades()`). **Retenu le 2026-10-16 : « entre standard et naturel »** (`G_*`) — le client trouvait le look sombre /
  teal des références « froid, bleu » ; l'utilisateur a choisi sur une planche de 6 teintes (`travail/grade/planche_teintes.py`).
  Ici on NE copie PAS l'étalonnage des références. Variantes (standard, naturel, intermediaire, chaud, ancien) :
  `bake_band.py <vidéo> --look <nom>` -> `assets/cam_<nom>.mp4`, rendu à part avec `kit_ws/rendu_variante.sh`.
  bake_band applique aussi `grades.RENDU` (compense la dominante verte du rendu HyperFrames), avant le grain ;
  contrôle après rendu : `travail/grade/ecart_voulu.py <vidéo> <rendu>` (rendu contre image voulue ; v01 v3 : −2/255 partout,
  plus de dominante verte). `ecart_rendu.py` mesure le décalage du rendu seul (pour recalculer RENDU).
- Musique sombre, mineure, graves 40-60 Hz, peu percussive ; ≈ 11 dB sous la voix (`--target 11 --peaks 8`) ; 3-4 versions ;
  le temps fort sur le moment qui bascule (ex. le début de la réaction). Bruitages : 2-3 au plus (impact à l'ouverture,
  whoosh + impact sur le carton).

## 5. Pièges déjà rencontrés
| Piège | Parade |
|---|---|
| Deux rushes ont un suffixe (`_0003_D-001.MP4`) : l'ancien découpage du nom donnait un faux numéro | `kit/paths.py` (`rush_num`, `rush_file`) |
| Aucun silence détecté (bruit extérieur) | `KIT_VAD_DB=-24` |
| Vidéo « réagie » jouée par le téléphone en boucle : le début du morceau était la fin de la boucle précédente | la boucle se répète : comparer les deux passages (même durée) pour trouver le vrai début |
| Son d'un téléphone (bosse 1-3 kHz) : à éviter, demander le fichier du reel (meilleur son, et il faut le voir) | à défaut, `"pre"` : `highpass=f=120,equalizer=f=2600:t=q:w=1.2:g=-4,equalizer=f=250:t=q:w=1.0:g=2` |
| Fin du dernier mot du reel rognée (« explo-sait » : la dernière syllabe dure 0,13 s) | regarder le niveau 0,5 s après la fin donnée par Whisper ; `audit.py` le signale (+1 dB au raccord) |
| `f2t()` appliqué à des bornes déjà resserrées : temps fort de la musique 0,4 s trop tôt | dans plan.py webserve, les bornes viennent de l'edl actuel : secondes = image / 30, sans f2t |
| Mots douteux (« sur le / sans site », « il a / l'a », « contre-incutif ») | transcrire avec les deux modèles, comparer, trancher sur les écoutes isolées ; `word_fixes.json` |
| Télécharger un reel Instagram : connexion exigée | ne pas utiliser les cookies du navigateur sans accord ; demander le fichier à l'utilisateur |
| Audit « voix encore là » aux raccords | vérifier le profil de niveau autour de la coupe : dehors c'est souvent l'ambiance, pas un mot coupé |
| b-rolls iPhone (rotation −90°) : le kit lisait 3840×2160 au lieu de 2160×3840 décodé -> cadrage et visages faux | `paths.dims` / `facepos._wh` lisent la rotation (corrigé le 2026-10-16) |
| Choisir un b-roll « à l'aveugle » | **catalogue `travail/broll/catalogue.md`** ; `travail/broll/grille.py clip@s` pour cadrer ; `kit_ws/apercu_brolls.py <vidéo>` (3 images par plan, exactement le cadre fabriqué) **avant** bake_band |
| Clip plus court que le plan, ou « in » négatif (plans() recale « in » quand il absorbe un bout de face caméra) : bande décalée | bake_band et apercu refusent ; avancer « in » ou raccourcir le plan |
| Deux plans de coupe collés : chevauchement de 2 images | corrigé dans `compose_ws.plans()` (ne déborde plus sur le plan suivant) |
| Mêmes b-rolls d'une vidéo à l'autre (« ça tombe sur les mêmes ») ; surtout pas deux fois dans une vidéo | `kit_ws/doublons_brolls.py` avant chaque rendu (règle souple entre vidéos) |
| Clips basse définition (≤ 720 px), 20 i/s (saccade), très bougés, passants au premier plan, panoramique vers le noir | écartés ou début décalé (voir le catalogue) |
| Un clip qui n'est pas en 4K (IMG_1954 : 1080×1920) : repères de cadrage faux | toujours raisonner en % de l'image décodée (`grille.py` affiche la taille) |
| **Vidéo de plus de 3 min** (v03 livrée à 3 min 10 : « sur Insta ça la propose pas à une nouvelle audience ») | règle en tête de la section 4 : ≤ 2 min 55, export_ws refuse > 180 s ; `kit_ws/accelerer.py` (×1,1) pour une vidéo déjà validée |
| Vidéo plus longue que les musiques (v03 : 3 min 17) | Epidemic `EditRecording` (targetDurationMs, `requiredRegionsAtOffsets` = la région de l'entrée de la rythmique posée sur le temps fort), puis `PollEditRecordingJob` → `DownloadRecordingEdit` ; si `edit` revient vide, relancer avec une région plus courte et sans `forceDuration` |
| Au Nobu, l'ambiance du restaurant passe le seuil de détection : un morceau semblait commencer 1,2 s avant la parole | après `make_words`, lister pour chaque morceau l'écart entre son début et son 1er mot (> 0,3 s = vérifier niveau + spectre) |
| Resserrage refusé (« des mots tomberaient dans un blanc retiré ») | `kit/tighten.py` recale désormais un mot placé ≤ 0,4 s trop tôt sur la reprise de la parole |
| Petit bruit isolé coupé en deux à la fin d'un morceau (pic à l'audit) | regarder l'enveloppe du rush 0,5 s après le dernier mot ; finir avant le bruit ; décaler la suite de N images (mots, plans, timemap) au lieu de tout refaire |
| Il parle très vite (11 mots/s) : retard des mots > 0,2 s | `c.captions(min_show=0.10)` |
| Plans de coupe tapés en numéros d'image | `plans(B, INSERTS, zooms)` (compose_ws) + `cut(i)` sur les mots ; `BR(i, j, rush, t, …)` ; plan de dos ou d'ambiance : `cx`, `cy`, `face_y` à la main |
| Vidéo réagie : le resserrage plantait (« travail/audio/<reel>.wav » introuvable) et la chaîne continuait sans resserrer (05/11, v16/v21/v26) | créer `webserve/travail/audio/<nom du reel>.wav` (16 kHz mono) AVANT la chaîne voix ; chaine_voix.sh s'arrête maintenant si le resserrage plante |
| Ancre de plan de coupe `w("ça", w("devient"))` : cherche le « ça » APRÈS « devient » -> plan à l'envers, plan.py planté sans le dire (05/11, v22) | `w("devient") - 1` pour le mot d'avant ; vérifier chaque ancre (début < fin) ; fabriquer*.sh refusent maintenant si plan.py plante (build/plan.log) |
| Plan de coupe où il parle à quelqu'un (bouche qui bouge) ou regarde la caméra | à écarter : vérifier une image de chaque plan de coupe avant (planche `travail/broll/…`) |
| **Vlog** (plusieurs rushes, plusieurs personnes, un appel au haut-parleur — vidéo 05) | modèle : `videos/v05_vlog_appel_client/` ; dérush d'une longue plage bloc par bloc : `kit_ws/blocs_prise.py` (Whisper saute ou invente sur les longues plages) ; une seule histoire de 1 min 30-2 min |
| Voix au haut-parleur d'un téléphone incompréhensible / sautée par Whisper | `"pre": "highpass=f=200,lowpass=f=4000,afftdn=nr=10,volume=XdB"` sur ses morceaux (net à l'oreille ET pour Whisper) ; morceau sauté : `kit_ws/mots_manquants.py <vidéo> <n° S>` ; musique −3 dB sur ces morceaux (`boost` négatif) |
| `tighten.py` rogne un mot faible (téléphone, personne loin du micro) : son seuil de niveau prend la fin du mot pour du silence (« du coup », « avec » rognés en v05) | après tighten, comparer les bornes de chaque morceau faible aux coupes vérifiées ; vérifier ces fins à l'écoute isolée sur la voix montée ; corriger la borne dans edl.json (+ décaler les mots) |
| `kit/reprises_fines.py` ne contrôlait rien dans le bruit (seuil sous le fond) | corrigé (plancher au-dessus du bruit) ; dans le bruit, ses « merci » sur des bouts de 0,3 s sont des inventions de Whisper |
| Personne qui sort du cadre / se colle à l'objectif / plan qui commence flou (vlog filmé à la main) | plan de coupe de Reis à la même table (rush voisin, moment muet), ou prolonger l'image du plan précédent 0,5 s (insert « broll » du même rush au même cadre : `LCUT` dans v05/plan.py) |
| **Vlog : « b-roll » pris dans la même scène** (même lieu, même soirée) où il est muet sur son téléphone pendant qu'on l'entend parler d'un autre moment — retour de l'utilisateur sur la v05 à 1:37 : « ça fait pas b-roll, c'est vraiment bizarre » | INTERDIT, sauf si l'image colle à ce qui est dit (validé : sur son téléphone juste avant « on va appeler Kalim », « comme s'il tapait le numéro »). Sinon : vrais b-rolls (autre lieu, en action), image réelle du moment, ou couper la phrase |
| **Hall d'hôtel / intérieur bruyant** (rushes du 19/10) : `KIT_VAD_DB=-24` est sous le fond (−22/−26 dB) -> le resserrage ne voit AUCUNE pause (« 0,0x s de blanc en moins ») et des blancs de 0,5-2 s restent | seuil propre au rush pour le resserrage = fond + 0,45 × (voix − fond) (−13 à −17 dans le hall) : 3e argument de `kit_ws/chaine_voix.sh` ; toujours lire la ligne « X s de blanc en moins » |
| Le resserrage (seuil plus haut) mange des mots dits tout bas ou des attaques soufflées (« je suis », « c'est », « sans », le « s » de « sur », le « Et » d'un début de phrase) | le contrôle du texte complet les trouve (MANQUANT) ; les rendre avec `kit_ws/ajuster_bornes.py` (rendre la pause, avancer le début), puis `kit/make_words.py` sur la voix finale (sinon les mots gardent les temps d'avant) et `kit_ws/controles_voix.sh` |
| Vidéo react : le reel resserré = sauts d'image dans la vidéo de l'autre créateur | segment du reel marqué `"reel": True` : kit/tighten.py ne le touche pas |
| La vidéo s'arrête sec (v06 v1 : 0,08 s après le dernier mot) : la dernière borne de coupes.py limite la tenue de fin | dernière borne ≥ dernier mot + 0,7 s (vérifier au profil qu'il n'y a pas de parole juste après) |
| word_fixes.json posé APRÈS la chaîne : `make_words --no-transcribe` reprend les temps d'avant le resserrage | poser word_fixes.json AVANT la chaîne voix (ou refaire make_words sur la voix finale) |
| Reel « réagi » à synchroniser avec le rush (le téléphone le joue) | `kit_ws/synchro_son.py <reel> <rush> [t0 t1]` (enveloppes puis signal) ; un reel sans paroles (musique) donne des pics ambigus : se fier à l'image (il regarde son téléphone, silencieux) |
| Prise qui doit rester continue (minuteur / compte à rebours à l'image, v08) | aucune coupe dedans, resserrage à −60 ; plans serrés sur le minuteur pris dans le même rush au même instant (`cx`, `cy`, `zoom`) |
| Vidéo au FORMAT TABLETTE dans webserve (rush + enregistrement d'écran iPad, souvent MUET) | outils de `webseve valeur tablette/kit_tab` : lum.py, encre.py, caler_main.py (net) / caler_lueur.py (ambigu), verifier.py --debuts ; calage dans `webserve/travail/sync/calage.json` ; fabrication `kit_ws/fabriquer_tab.sh` (export dans webserve/exports/) |
| **Pause AU MILIEU d'un mot** (v07 à 1:38 : « les im… prévus » dit en écrivant sur la tablette, coupe dans l'arrêt de 0,18 s du « p » -> « les im- ») : le silence ne prouve pas la fin du mot ; texte_attendu l'avait signalé (« imprévus » MANQUANT, entendu « 1 ») et je l'avais écarté | `kit/fins_de_mots.py --ecoute` (déjà dans fabriquer*.sh) : transcription avec / sans le bout voisin à chaque coupe où la parole reprend à moins de 0,25 s ; un MANQUANT ne s'écarte jamais sans transcription isolée du rush |
| **RESSAUT** (v10 à 0:38, 22/10) : bout de face caméra de 0,6 s entre deux coupes (« Et tu \| penses que c'est normal \| parce que ») -> l'image saute deux fois de suite | quand une coupe ne retire qu'une pause (< 0,5 s), garder la prise continue : `work/.venv/bin/python webserve/kit_ws/recoller.py <vidéo> t` ; kit/fins_de_mots.py signale tout bout < 1,3 s non couvert et bloque la fabrication |
| **Sous-titres sur la tête** (retour du 22/10 : « mets-les plus bas, en général ») | `compose_ws.CAP_Y` = 1230 − bande (torse) ; réglable par vidéo (`c.cap_y`) ; export_ws lit la hauteur dans index.html ; contour sombre serré (style_ws.css) car les mots tombent sur des vêtements clairs (pull crème du reel v06) — vérifier une image à fond clair |
| Élément qui retient l'attention visible seulement par moments (v08 : le minuteur en 2 plans serrés) — « faudrait qu'on le voie tout le temps » | `c.panel("assets/<clip>.mp4", top, width, height)` : vidéo fixe sous la bande, même rush au même instant (v08 : minuteur.mp4 fait par plan.py) |
| **FINS DE MOTS COUPÉES** (retour de l'utilisateur, 21/10 : « tu les coupes à la moitié ») — bornes posées d'après Whisper et vérifiées sur le rush brut (traîne noyée dans le bruit du hall), resserrage à seuil haut ; audible dès que la voix est débruitée. 07 : « répartition » coupé au milieu, 11 : « -maine » de « semaine » absent | `python3 kit/fins_de_mots.py <vidéo> --appliquer` (déjà en tête de fabriquer*.sh, qui refuse de fabriquer s'il reste un « !! ») ; « !! » : `kit_ws/ecoute.py` sur le rush avec et sans le bout, puis `coupes_verifiees.json` |
| **Sous-titres faux sur une voix juste** (v06, v10, v11 livrées : « parce que Concentre Parce qu'il… », « je fais 5 000 » pour « même si tu fais », « Il y a d'autres générations », « Reis » absent) : texte_attendu contrôle le SON, pas words.json | avant chaque rendu `python3 webserve/kit_ws/sous_titres_vs_texte.py <vidéo>` ; trancher chaque écart à 2 contre 1 avec `python3 webserve/kit_ws/trois_versions.py <vidéo> t0 t1` (sous-titres / contrôle `build/voice_final.json` / rush `travail/tr/`, + coupes et mots RETIRÉS) ; corriger words.json ET word_fixes.json (attention : word_fixes est sensible aux majuscules) |
| **Faux départ en tête de morceau** fusionné par Whisper avec la vraie phrase (v10 : « J'ai alors… J'ai alors passé », « Mais… Mais ces ») ; bruit avant la 1re phrase (v09 : 0,6 s de « Ah ! » où il se recule) | lire les lignes « REPRISE » de `build/reprises.txt` à CHAQUE fois ; le resserrage isole souvent le faux départ en un morceau de 0,5 s : `kit_ws/retoucher.py <vidéo> --retirer t0 t1`, et corriger la borne dans coupes.py |
| Petit mot dit vite pris dans une pause retirée par le resserrage (« et que », le « f » de « fais », la fin de « inspirant » / « correspond ») | alertes « fin de mot rognée » de controle_coupes : profil 20 ms du rush (`kit_ws/rafales.py`), puis `retoucher.py --avancer / --allonger` |
| Plan de coupe où il PARLE face caméra (0011 à 410 et 640 s : appel au Nobu) | regarder la bouche image par image (recadrage serré, 4-6 i/s) ; 0011 muet seulement de 517,8 à 522,2 s ; sinon un vrai plan d'action (IMG_0828 : au téléphone, place du Casino) |
| **Bruit du hall / gens qui parlent** (demande du client, 21/10, toute la série) | `<vidéo>/debruitage.json` = `{"atten_db": 36}` -> kit/bake_voice.py passe la voix brute dans DeepFilterNet3 (`work/outils/deepfilter/deep-filter -D`, autorisé par l'utilisateur) avant compression ; la vidéo réagie (`"reel"`) garde son son. `"moteur": "ffmpeg"` = filtres intégrés (souffle seulement). Les rushes 0044-0049 sont saturés à l'enregistrement : à signaler, pas réparable |
| 1er sous-titre d'un morceau affiché AVANT la parole (jusqu'à 0,6 s : make_words colle le mot à la coupe quand le morceau commence par un silence) | `work/.venv/bin/python webserve/kit_ws/accrocher_mots.py <vidéo> [--essai]` après les retouches, avant plan.py (accroche le 1er mot sur la reprise de la voix, ou étale les mots du morceau s'ils sont tous en avance) |
| « % » absent des sous-titres (« 50 de ce que je gagne ») : Whisper le sort à part, make_words jetait les mots sans lettre | corrigé dans kit/make_words.py (collé au nombre d'avant) ; vérifier les pourcentages dans toute vidéo de chiffres |
| Nombre coupé en deux sous-titres : « 100 » (0,06 s) puis « 000 » -> on lit « plus de 000 euros » (v07 à 0:11, 22/10 ; mon recollage à la main avait sauté quand make_words a été relancé) | recollé à la source dans kit/make_words.py (« 100 » + « 000 » = « 100 000 ») ; après tout make_words, relire les nombres des sous-titres |
| Bout de face caméra de 0,3 s entre deux coupes (« Il… », « ça ») | rendre la pause retirée (`retoucher.py --avancer` de l'écart exact) puis fusionner les deux morceaux dans edl.json ; sinon même cadre des deux côtés : `plans(..., cam={k: {"zoom": 1.2}, k+1: {"zoom": 1.2}})` |
| Export avec 8 versions au lieu de 4 (v09 v3) : les mixages d'un ancien jeu de musiques restaient dans assets/ et export_ws exporte TOUS les mix_*.wav (voix d'avant retouche, décalée) | fabriquer*.sh vident `assets/mix_[A-D]_*.wav` avant plan.py (corrigé le 21/10) ; compter 4 fichiers par export |
| « parse error » à la fin d'une fabrication : script .sh modifié PENDANT qu'il tournait (zsh le lit au fil de l'eau) | ne jamais éditer fabriquer*.sh / une file pendant qu'elle tourne : attendre la fin ou poser webserve/travail/PAUSE_FABRICATION |

## Outils et règles communs à TOUS les montages (2026-10-20, demandé par l'utilisateur : « faut que ces modifs s'appliquent pour tous les montages »)
- **Vitesse** : décodage matériel automatique des gros rushes (4K ou 10 bits : DJI, Signé) — `kit/decodage.py`, déjà branché dans
  le moteur de fabrication de ce client (`*hw(src)` devant `-ss`) ; bande caméra ×3,6 plus rapide, image identique. Ne pas l'enlever ;
  le brancher dans tout nouveau script qui décode un rush.
- **Avant TOUT rendu, ZÉRO DOUBLEMENT** (retours de l'utilisateur, 2026-10-22 : « je te, je te préviens », « es-tu es-tu », « toutes
  ces erreurs de doublement, faut arrêter ») : `work/.venv/bin/python kit/doublons.py <dossier vidéo>` — à chaque pause, avant / après
  transcrits séparément et le dernier bout transcrit SEUL (Whisper fusionne les répétitions d'une phrase entière). Aucune alerte
  (doublons, REPRISE / DOUBLON des relectures, EN PLUS de texte_attendu) ne s'écarte sans écoute isolée du rush ; verdict noté dans
  `<vidéo>/reprises_verifiees.json`. Relancer après tout recollage ou rallonge (la pause rendue peut contenir le faux départ).
- **Avant TOUT rendu, FINS DE MOTS** (retour de l'utilisateur, 2026-10-21 : « souvent tu coupes des fins de mots […] ne refais pas ce
  genre d'erreur ») : `python3 kit/fins_de_mots.py <dossier vidéo> [--appliquer]` — chaque coupe vérifiée sur le rush DÉBRUITÉ
  (DeepFilterNet) : au moins 50 ms de silence après la fin du mot, 30 ms avant l'attaque, blancs > 0,5 s réduits. Les « !! » (un mot
  enchaîne sans silence) se tranchent à l'oreille (transcription isolée du rush avec et sans le bout) et se notent dans
  `<vidéo>/coupes_verifiees.json`. Ne jamais poser une borne d'après un temps de mot Whisper seul (faux de 0,1 à 0,4 s). Code retour 1 =
  ne pas rendre. (`--appliquer` utilise webserve/kit_ws/retoucher.py : edl de kit/ ; ailleurs, reporter les bornes dans coupes.py.)
- **Avant TOUT rendu** : `work/.venv/bin/python kit/texte_attendu.py <dossier vidéo> [--attendu script.txt]` — la voix montée
  ENTIÈRE retranscrite et comparée au texte attendu : MANQUANT = mot coupé (même par une coupe « au vrai silence » tombée avant le
  dernier mot), EN PLUS = reprise. Whisper invente des doublons et se trompe d'ordre / de temps : vérifier au profil ou au spectre
  (`python3 kit/spectre.py <fichier.wav> début fin` : « f / s / z » = aigus, voyelles = graves) et tester le raccord MONTÉ avant de
  couper ou de retirer un mot.
- **Plus de 3 min** (vidéos Instagram) : accélérer le MINIMUM pour passer dessous (`webserve/kit_ws/accelerer.py`, fait seul par
  export_ws / export_tab) — ne jamais retirer une phrase pour gagner du temps (« faut que ça reste naturel »).
- **Files d'attente** : une seule étape lourde à la fois (16 Go), mais toute attente a un délai maximum (45 min) et ne compte que
  les vrais processus (python, node, ffmpeg) — jamais les shells, sinon les tâches s'attendent entre elles sans fin. Préférer une
  file autonome qui enchaîne les fabrications toute seule (modèle : `webseve valeur tablette/kit_tab/file_fabrication.sh`).

## Chaîne et outils ajoutés le 2026-10-21 (vidéos 06 à 11)
- Dérush fin : `kit_ws/blocs_prise.py` avec `KIT_VAD_DB` = seuil du rush et `GAP=0.12` (un bout par micro-pause, transcrit seul) ;
  `kit_ws/rafales.py <rush> t0 t1` (rafales de parole d'après le niveau seul + profil 50 ms) ; écoutes isolées / raccords montés :
  `webseve valeur tablette/kit_tab/ecoute.py` et `raccord.py` (à lancer depuis webserve/).
- Voix : `zsh webserve/kit_ws/chaine_voix.sh <vidéo> [fin=0.65] [seuil_resserrage=-24]` (coupes -> voix -> mots large-v3 -> resserrage ->
  reprises cachées -> coupes au vrai silence -> texte complet) ; après une retouche : `zsh webserve/kit_ws/controles_voix.sh <vidéo>`.
- Fabrication : `zsh webserve/kit_ws/fabriquer.sh <vidéo> <version> <Préfixe> [ancienne]` (reprises.py -> plan -> bande -> audit ->
  rendu -w 2 -> export) ; format tablette : `kit_ws/fabriquer_tab.sh`. Une étape lourde à la fois : une SEULE file qui enchaîne tout,
  avec des fichiers `PRET` dans le dossier d'une vidéo pour attendre la relecture humaine avant sa fabrication.
- Dans plan.py, repérer les plans de coupe par les MOTS (`w("texte", après)`) plutôt que par des numéros : ils survivent aux retouches.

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
