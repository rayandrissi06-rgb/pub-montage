# Suivi — webserve « valeur tablette »

Reis (webserve) dans un fauteuil, iPad sur les genoux : il explique en écrivant sur Miro. Pour chaque vidéo : un rush caméra DJI
(4K paysage, son) + l'enregistrement d'écran de l'iPad (sans son). Montage : caméra seule pendant l'accroche, puis écran partagé
caméra en haut / tablette en bas, synchronisés coupe pour coupe ; un mot à la fois (style webserve) ; règles de Reis appliquées.
Référence de mise en page (exemple, pas à copier) : `ref/`.

## Rushes : qui va avec quoi (le rangement des dossiers « Réels caviar » était mélangé)
**Rangés le 2026-10-21** (demande de l'utilisateur) : `rush/rush déjà utilisé/V0N - <sujet>/` = rush caméra + enregistrement de
l'iPad + copie basse définition .LRF de chaque vidéo ; `rush/non utilisé/` = DJI 0012 (27/09, 21 s). Les dossiers « Réels caviar »
vides sont retirés ; chemins mis à jour partout (edl, calage) ; journal : `travail/rangement_rushs_2026-10-21.json`.
Les paires ont été retrouvées par le CONTENU (ce qu'il dit <-> ce qu'il écrit) ; elles suivent l'ordre de tournage.
Les dossiers « Réels caviar N » ne contiennent que des copies basse définition (.LRF) et les enregistrements d'écran ; les vrais
rushes caméra sont dans `rush/`. `DJI_…_0012` (27/09, 21 s) n'a pas de rush complet : inutilisé.

| Vidéo | Rush caméra | Tablette (enregistrement d'écran) | Sujet | L (s) |
|---|---|---|---|---|
| v01 | 0005 (3 min 23) | 20-21-03 (dossier « Réels caviar 2 ») | les ads -> profil Instagram -> stories / réels / feed / bio -> DM -> YouTube, témoignages, lead magnet -> call -> cash | 2,33 |
| v02 | 0006 (4 min 54) | 20-28-35 (« Réels caviar 4 ») | l'offre « pied dans la porte » (5000 € / 3 mois -> 690 € / 2 semaines -> 6690 €) | 3,05 |
| v03 | 0007 (2 min 46) | 20-35-59 (« Réels caviar 7 ») | l'upsell dès l'onboarding (4000 € -> 6000 €) | 3,02 |
| v04 | 0008 (4 min 13) | 20-39-32 (« Réels caviar ») | les 4 leviers d'une offre irrésistible (temps, effort, pied dans la porte, garantie) | 4,5 |
| v05 | 0009 (5 min 48) | 20-51-01 (« Réels caviar 6 ») | B2B / B2C n'existent pas : H2H (human to human), les enjeux du dirigeant | ~4,4 (à affiner) |
| v06 | 0010 (4 min 50) | 20-59-24 (« Réels caviar 5 ») | coût d'inaction vs situation rêvée, le « gap » | 0,65 |
| v07 | 0011 (3 min 27) | 21-14-07 (« Réels caviar 8 ») | LTV / CAC, speed to lead (CAC 500 € -> 150 €) | 2,0 |

**Synchronisation** (`travail/sync/calage.json`) : temps caméra = temps tablette + L. Les enregistrements d'écran sont muets ; les
horodatages des fichiers ne concordent pas (écarts de 22-23 min, variables). Méthode retenue : l'encre qui apparaît sur la tablette
<-> la main posée sur l'iPad, éclairée par l'écran, dans la caméra (`kit_tab/caler_lueur.py`, `kit_tab/caler_main.py`), puis
contrôle visuel aux débuts de mots (`kit_tab/verifier.py --debuts` : le stylo doit être posé quand l'encre apparaît). ±0,25 s.
Piège : « l'écran qui s'assombrit en fin d'enregistrement » (`caler.py`) donnait 2-3 s d'erreur (main en l'air pendant l'écriture).

## Outils (`kit_tab/`)
- `tablette.py` : nettoyage de l'image Miro (interface masquée, quadrillage blanchi, encre épaissie, fond papier).
- `bake_tab.py` : bande tablette synchronisée (cadreur virtuel : recadre seulement si l'encre sort du cadre ; écrans gris remplacés).
- `bake_cam.py` : bande caméra 1080×680 (visage à 28 %, marge au-dessus des cheveux, iPad visible, étalonnage webserve retenu).
- `compose_tab.py` : composition (accroche caméra seule, passage en écran partagé au 1er trait, un mot à la fois, mot-clé en jaune).
- `export_tab.py` : export par musique dans `exports/<vidéo>/`, contrôles, planche du fichier livré.
- dérush : `mots.py`, `creux.py`, `profil.py` ; synchro : `lum.py`, `encre.py`, `caler_*.py`, `verifier.py`, `atterrissage.py`.

## Vidéo 03 — upsell dès l'onboarding (pilote) — `videos/v03_upsell_onboarding/`
- Retiré : faux départ « Je vais te… Donc… » ; « ok » après « onboardes » ; « Il t'aura payé 4000 » (redit) ; le 1er « le délivrer »
  (redit : on garde celui qu'il dit en l'écrivant) ; « Ok » ; 3 s d'hésitation avant « ou quoi que ce soit d'autre » ; « c'est que quand
  tu vas l'onboard… » (redit) ; « Parce qu'en fait… » (redit) ; « et… » après « changer » ; « et lui… » ; « C'est un exemple »
  (marmonné) ; « ok ? » final.
- Mise en page : accroche caméra seule (0-23 s), écran partagé à 23,1 s (1er trait : « Onboard »).
- Corrigé après relecture : « business » rogné (coupe 73,12 -> 73,28) ; fin rallongée (il regarde l'iPad), « ok ? » final rendu muet ;
  sous-titres corrigés à la main (Whisper : « observer / obsèder » -> upsell, « en clair » -> enclin, « vies » -> leads, « temps » -> mois,
  « changer » et « d'autre » ajoutés). Relecture des reprises : 4 alertes, toutes fausses (`build/relecture.txt`).
- Musiques : A Last Minute Study (validée), B Pink Clouds (chill trap), C Winning (validée), D Exile (validée) ; temps fort = arrivée de la tablette.
- **v1 livrée le 2026-10-20** : `exports/v03_upsell_onboarding/Webserve_Tablette_V03_Upsell_v1_{A_LastMinuteStudy,B_PinkClouds,C_Winning,D_Exile}.mp4`
  (2 min 00, -14 LUFS). 1er rendu tué par le rendu simultané d'une autre session : relancé seul (`-w 2`).

## Musiques (2026-10-20)
Les morceaux validés par Reis sont plus courts que les vidéos de 3-5 min (le moteur finit alors en silence) : versions de 5 min faites
par Epidemic, début intact, temps fort au même endroit (corrélation ≥ 0,998) — Last Minute Study, Winning, Exile, Pink Clouds
(`webserve/musique/… version 5min (debut intact).mp3`, liste dans `webserve/musique/musiques_validees.md`). `kit_tab/musiques.py`
choisit les 4 versions (A Last Minute Study · B Pink Clouds · C Winning · D Exile) et refuse une musique qui ne couvre pas la vidéo.

## Vidéos 01, 02, 04, 05, 06, 07 — coupes écrites (2026-10-20)
- Dérush bloc par bloc des 7 rushes (`travail/derush/blocs_*.txt`) ; passages dits bas (il écrit) remontés morceau par morceau
  (gain en 5e valeur de `coupes.py`) ; points de coupe vérifiés par écoute isolée par lots (`travail/derush/ecoute_lot*_resultats.txt`).
- Règle « ne jamais couper une phrase » (mémoire, tous clients) appliquée en relecture : v02 « mais c'est logique, etc. / C'est logique,
  ça permet… » gardées entières ; v05 « …encore une fois, et vous parlez de vos solutions. » gardée entière (on retire la reprise qui
  suit) ; v05 « Donc, de l'entreprise avec qui vous travaillez… pardon, vous aimeriez travailler » retirée en entier.
- v05 : intro = 4e prise (« C'est tous des menteurs… ») ; synchro 0009 vérifiée sur 12 débuts de mots : L = 4,4, pas de dérive.
- v07 : voix, mots, tablette, plans et 4 mixages faits ; sous-titres corrigés (setter, speed to lead, CAC, LTV, commente FAST…).

## Règle « pas de clap au début » (retour de l'utilisateur, 2026-10-20, sur la V3)
« On entend le clap du début, coupe avant ; nouvelle règle : on ne doit pas entendre de claps de début. » Cause : le dérush bloc
par bloc avait pris l'attaque du clap pour le début de la parole (V3 : clap à 9,46 s, morceau démarré à 9,38). Correctifs :
- `kit_tab/clap.py` (attaque sèche + décroissance d'impulsion) : `--video` contrôle chaque début de morceau ; lancé par `chaine_voix.sh`.
- V3 : démarre à 9,85 s (après la résonance et le geste des mains) -> v2 (les fichiers v1 sont supprimés une fois la v2 exportée).
- V02 : l'accroche (4e prise) commençait aussi par un clap (125,64 s) -> démarre à 126,04 s.
- Les 5 autres démarrent 0,5 à 1 s après la fin de la résonance (vérifié).

## V3 v2 refusée (2026-10-20) : reprise à 0:58, fins de mots coupées à 1:10 et 1:30 — « tu peux pas faire des erreurs comme ça encore »
Causes : coupes placées au point le plus bas ENTRE deux mots enchaînés sans pause (encore dans la voix, -16 à -26 dB : « changer », « l'upsell »
rognés) ; reprise « Parce qu'en fait, c'est un… Parce qu'en fait, c'est un mécanisme » fusionnée par Whisper (« mécanisme » de 1,4 s).
Nouvelle méthode, appliquée aux 7 vidéos AVANT fabrication :
- `kit_tab/controle_coupes.py` : chaque coupe au vrai silence (≤ -30 dB sous la voix au point de coupe) ; mots étirés (> 0,85 s) = à écouter.
- `kit_tab/silence.py` : vrai silence le plus proche d'une coupe (et voix ajoutée / retirée en la déplaçant).
- `kit_tab/raccord.py` : chaque raccord délicat testé MONTÉ (A + B collés, transcrits ensemble), pas en extraits isolés.
- Les horodatages de mots de Whisper peuvent être décalés de 0,3 s : les points de coupe se lisent sur le profil de niveau (5 ms).
Corrections : V3 -> v3 ; V07 (« Par exemple » et « mois » coupés dans la voix) -> à refaire en v2 ; v02 : « du nombre, du temps » gardé entier,
coupes recalées ; v04 : « …par mois et | tu as la sensation… » (le faux départ collé « qu'il te manque… que tu as une… » retiré) ;
v05 : « …encore une fois, et vous parlez de vos solutions. | Vous parlez, vous parlez… » ; fin sur « …la vidéo qui correspond » ;
v06 : « …d'avoir perdu, | si on parle en termes de chiffres » ; phrase « Et au contraire, si on venait apporter… comme on… comme on l'a
fait… » retirée en entier (reprise collée, aucun raccord propre).

## Relectures avant fabrication (2026-10-20)
Chaque vidéo : alertes de `controle_coupes.py` / `clap.py` / `reprises_fines` écoutées dans la voix MONTÉE (`ecoute_montage.py`, avec et
sans consigne), raccords retouchés testés montés (`raccord.py`), sous-titres corrigés à la main, nombres réunis (`kit_tab/nombres.py` :
« 50 » + « 000 » -> « 50 000 », « 5000 »), notes dans `build/relecture.txt`. Fabrication : `kit_tab/fabriquer.sh` (contrôles, plans,
bandes, rendu, export, suppression de l'ancienne version), mise en file par un fichier `videos/<vidéo>/A_FABRIQUER`.
- V07 v2 : 3 coupes limites (-29/-30 dB) recalées d'une image au vrai silence. Piège évité : le « ok ? » à retirer après
  « physiques » était en réalité AVANT (« des entreprises, ok, physiques ») — Whisper remet les mots dans l'ordre attendu ; le son
  retiré était « physiques » (attaque aiguë en « f », « z » au milieu : vérifié au spectre). Prise remise d'un seul tenant (le « ok »
  est collé à « entreprises », sans vrai silence : il reste).
- V02 v1 : « ok » après « dès demain. » retiré (vrais silences des deux côtés, raccord testé) ; « le prix, ok ? » gardé (collé) ;
  détail dans `videos/v02_pied_dans_la_porte/build/relecture.txt`.
- Nouveau contrôle `kit_tab/texte_attendu.py` (avant chaque fabrication) : la voix montée ENTIÈRE est retranscrite et comparée mot à mot
  au texte attendu de coupes.py (MANQUANT = mot coupé ; EN PLUS = reprise). Il a trouvé : V06 « physiques » absent (la 1re phrase
  finissait au vrai silence AVANT le dernier mot — corrigé, le « et… » murmuré qui suit est rendu muet) ; V05 « non plus » dit deux
  fois (le 2e, isolé, transcrit « Non plus. » — retiré entre deux vrais silences). Outil `kit_tab/spectre.py` : quel son est où
  (attaques aiguës des « f / s / z » vs voyelles graves) quand Whisper se trompe d'ordre ou double un mot (V05 « extrêmement » :
  un seul mot, le creux est le « t » de « ex-t-rê »).
- V02 : « court terme » — « terme » dit très bas (-21 dB) remonté de 6 dB. V04 : « ok ? » final muet ; sous-titres corrigés.
- File : `kit_tab/file_fabrication.sh` fabrique une à une les vidéos marquées `A_FABRIQUER` ; un fichier `PAUSE` dans le dossier
  d'une vidéo la fait sauter (relecture en cours). `attendre.sh` ne compte plus les shells (blocage du 2026-10-20 : les tâches
  d'écoute en file s'attendaient l'une l'autre).

## Vitesse et règles communes (2026-10-20, retour de l'utilisateur : « ça a pris la journée »)
- Bande caméra : décodage matériel des rushes DJI HEVC 10 bits 4K (`kit/decodage.py`, ×3,6, image identique) ; la tablette reste
  décodée par le processeur (le matériel y est 2× plus lent).
- `attendre.sh` : délai max 45 min ; `attendre_ecoute.sh` : les écoutes Whisper courtes peuvent tourner pendant les bandes (pas pendant
  un rendu ni une autre transcription) ; `chaine_voix.sh` lance aussi `texte_attendu.py` (outil commun `kit/texte_attendu.py`).
- Plus de 3 min : on ne retire plus de phrases (demande de l'utilisateur) — `export_tab.py` accélère le minimum (V04 ×1,06,
  V05 ×1,105, V06 ×1,055). Les 3 phrases retirées de la V04 sont remises (`build/coupes_3min_annulees/` garde la version coupée).

## Livraison (2026-10-21) — les 7 vidéos, 4 musiques chacune, -14 LUFS, dans `exports/<vidéo>/`
V01 v1 (2 min 34) · V02 v1 (2 min 02) · V03 v3 (2 min 00) · V04 v1 (×1,06 -> 2 min 58) · V05 v1 (×1,105 -> 2 min 58) ·
V06 v1 (×1,055 -> 2 min 58) · V07 v2 (2 min 42).
- V06 : la dernière phrase tombait sur un passage où l'iPad est verrouillé / grisé jusqu'à la fin de l'enregistrement : la bande
  tablette affichait une page blanche (le maintien de la « dernière image propre » repartait de zéro à chaque morceau). Corrigé dans
  `bake_tab.py` (on garde la dernière image propre du morceau précédent) ; seul cas parmi les 7 vidéos ; V06 refaite.

## Nouvelles musiques « à la cool » (2026-10-21)
Retour de l'utilisateur : « pour les 7 vidéos, une musique plus appropriée : à la cool, style Last Minute Study, mais un chouïa plus
dynamique, un peu moins chiant ». Les 4 versions deviennent : **A Mango Fizz (Jobii) · B Still Trying (Dylan Sitts) · C Lofi on the
Bass (Daniel Fridell) · D Facts (Dyalla)** — lo-fi / chill hip-hop 90-93 BPM (LMS : 78), beat plus franc, peu de médiums ; versions
5 min Epidemic ; temps fort = retour du beat après le pont, posé sur l'arrivée de la tablette (contrôlé sur la V03 : les graves
montent à 23,75-24,0 s pour une tablette à 23,83 s). `kit_tab/musiques.py` : `versions(DROP, c.dur, END)` donne ces 4-là (COOL).
Image inchangée (index.html identique, pas de nouveau rendu) : nouvelles bandes-son + export (`travail/export_cool.sh`).
Anciennes versions (Last Minute Study, Pink Clouds, Winning, Exile) retirées des exports une fois les nouvelles vérifiées.
**Livré le 2026-10-21** : 28 fichiers `exports/<vidéo>/…_{A_MangoFizz,B_StillTrying,C_LofiOnTheBass,D_Facts}.mp4`, tous à -14 LUFS
(± 0,3), crête ≤ -1,5 dBFS, mêmes durées qu'avant, musique présente du début à la fin. Anciennes versions et anciens mixages supprimés.
Piège : dans `export_cool.sh`, ffmpeg lisait la liste des vidéos (boucle `while read`) -> 4 vidéos sautées au 1er passage ;
corrigé par `</dev/null`.

## Musique retenue : D Facts, un peu moins forte (2026-10-21)
Retour de l'utilisateur : « c'est pas mal ; fais la dernière, la D, mais la musique est un peu trop forte, sur toutes ».
-> `musiques.py` : RETENUE = D Facts (`versions()` ne donne plus qu'elle ; `choix=COOL` redonne les 4 essais) ; les 4 morceaux
« cool » passent de 5,5 à 8,0 dB sous la voix (-2,5 dB ; mesuré -2,2 dB dans les graves du mixage V03). Image inchangée
(index.html identique), nouvelles bandes-son + export (`travail/export_facts.sh`) ; versions A, B, C retirées des exports.

## Musiques « éducatives » (2026-10-21, retour suivant)
« Essaie plutôt une musique éducative, de vidéo qui donne de la valeur, plutôt qu'une musique chill. » -> `musiques.py` : EDU =
**A Solving It (Frank Jonsson) · B Safe Momentum (Imprismed) · C Colored Spirals (David Celeste) · D Coastline (Hara Noda)**,
RETENUE = EDU ; 8 dB sous la voix (niveau validé avec Facts). Choisies sur mesures : pulsation très régulière (clarté 0,5-0,8
contre 0,1 pour Facts), médiums 0,07-0,21 (voix libre) ; Self Help / Building Something Together écartées (cordes et piano en plein
dans la voix). Entrée du rythme contrôlée sur la V03 (graves qui montent à 23,75-24,0 s, tablette à 23,83 s). Image inchangée
(index.html identique) ; export `travail/export_edu.sh`.
-> Retour : « c'est enfantin ; ce que je veux, ce sont des musiques de valeur type TikTok, vidéo de valeur, du style de la musique
de référence retrouvée avec Shazam ».

## Musique de vidéo de valeur TikTok, style « Feeling Blue » (2026-10-21)
La musique « retrouvée avec Shazam » = « Feeling Blue » (Echo Sax) de Caleb Arredondo (référence de Diagonales). `musiques.py` :
TIKTOK = **A Feeling Blue (la référence, hors Epidemic) · B Rise in Light · C Breathe and Begin (Daniel Fridell) · D Quietly
Becoming (Sven Andersson)**, RETENUE = TIKTOK, 8,5 dB sous la voix (saxo dans la voix). B-D : recherche Epidemic par la référence
Spotify de Feeling Blue, puis tri par ressemblance de timbre à la référence (0,59-0,65 ; toutes les musiques essayées avant ≤ 0,58,
les lo-fi ≈ 0,1). Feeling Blue : boucle de 3 min rallongée à 5 min 13 (retour du beat de 174,6 s raccordé sur celui de 70,05 s,
niveau identique à l'original autour de la jonction). Entrée du beat contrôlée sur la V03 (case 23,75-24,0 s, tablette 23,83 s).
Image inchangée ; export `travail/export_tiktok.sh`. Licence de Feeling Blue à régler avant diffusion (pas couverte par Epidemic).

## Musique finale : Feeling Blue, un peu moins forte (2026-10-21)
Retour : « on garde Feeling Blue, supprime les autres ; baisse un peu le volume de la musique, c'est un peu fort ».
-> `musiques.py` : RETENUE = A Feeling Blue seule, 11 dB sous la voix au lieu de 8,5 (le niveau de Diagonales) ; mesuré sur la V03 :
musique -2,3 dB par rapport à la voix. 7 exports `exports/<vidéo>/…_A_FeelingBlue.mp4` (-14 LUFS, mêmes durées, musique continue) ;
toutes les autres versions (Facts, éducatives, Rise in Light, Breathe and Begin, Quietly Becoming) et leurs mixages supprimés.
Feeling Blue est hors Epidemic : licence (College Music Records) à régler avant diffusion.
-> Retour : « c'est encore un peu trop fort » -> Feeling Blue à 14 dB sous la voix (mesuré sur la V03 : -5,1 dB par rapport à la
version à 8,5, -2,8 par rapport à 11). Nouvel export des 7 (`travail/export_feelingblue2.log`).
