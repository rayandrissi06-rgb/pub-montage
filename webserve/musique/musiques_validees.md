# Musiques validées par Reis (webserve)

Choix de Reis le 2026-10-19, d'après les versions envoyées (l'utilisateur n'a gardé que celles-là). À **reprendre telles quelles**
aux prochains montages, ou à défaut choisir **dans le même style**.

| Vidéo | Contenu | Musique retenue | Style |
|---|---|---|---|
| 01 react cold calling | réaction / anecdote | **Winning (Instrumental Version) – Nbhd Nick** | trap sombre, beat lent, silence puis impact au temps fort |
| 02 « 6 habitudes » | valeur (conseils, liste) | **Last Minute Study – Matt Large** | lo-fi hip-hop posé, laid back, ~78 BPM, chill (style TikTok/Insta) |
| 04 « 350 appels » | storytelling (« j'étais pauvre » -> aujourd'hui) | **Exile – Henry Miles** | cinématique sombre à pulsations, suspense, tension, « orchestral hybrid » |
| 03 show-up rate | storytelling (échec -> réussite) | **Always Beside – Hampus Naeselius** | cordes sombres en montée, dramatique |

Règles qui en découlent :
- Contenu **valeur** -> lo-fi / beat hip-hop chill (type Last Minute Study). Contenu **histoire / réaction** -> trap sombre (Winning) ou
  pulsations cinématiques tendues (Exile).
- **Niveau** : un peu plus fort qu'au début (Reis : « un chouille trop basse, surtout au début ») — régler ~3 dB plus haut que
  `music_fit --target 11` (under_voice_db ≈ 3,5-5,5) et ne pas laisser l'intro dans un passage trop doux du morceau (boost +4 dB
  jusqu'au temps fort si besoin).
- Les fichiers sont dans ce dossier (ES_Winning…, ES_Last Minute Study…, ES_Exile…).

## Versions de 5 min (Epidemic EditRecording, 2026-10-20) — pour les vidéos plus longues que les morceaux
Début du morceau gardé intact (temps fort au même endroit, vérifié par corrélation ≥ 0,998) ; le reste est rallongé par Epidemic.
| Fichier | Temps fort (entrée de la rythmique) |
|---|---|
| ES_Last Minute Study - Matt Large - version 5min (debut intact).mp3 | 98,37 s (original 98,40) |
| ES_Winning (Instrumental Version) - Nbhd Nick - version 5min (debut intact).mp3 | 45,07 s (original 45,05) |
| ES_Exile - Henry Miles - version 5min (debut intact).mp3 | 40,80 s (original 41,40 : l'édit a avancé le début de 0,6 s) |
| ES_Pink Clouds (Instrumental Version) - Tilden Parc - version 5min (debut intact).mp3 | 77,05 s (original 77,85) |
Piège : un morceau plus court que la vidéo finit en SILENCE (kit/musicbed complète par des zéros) — contrôler la couverture
(« webseve valeur tablette/kit_tab/musiques.py » le fait).

## Vidéos « valeur tablette » — musiques « à la cool » (2026-10-21)
Retour de l'utilisateur : « des musiques à la cool pour ce style de vidéo, style Last Minute Study, mais un tout petit peu plus
dynamique, vraiment un chouïa, surtout un peu moins chiant ». Choisies sur mesures (tempo 90-93 BPM contre 78, beat plus franc,
peu de médiums pour la voix), versions 5 min Epidemic (début identique à l'original, corrélation 1,00 par tranche de 10 s) :
| Fichier | Temps fort (retour du beat après le pont) |
|---|---|
| ES_Mango Fizz - Jobii - version 5min (debut intact).mp3 | 83,46 s |
| ES_Still Trying - Dylan Sitts - version 5min (debut intact).mp3 | 71,55 s |
| ES_Lofi on the Bass - Daniel Fridell - version 5min (debut intact).mp3 | 85,31 s |
| ES_Facts - Dyalla - version 5min (debut intact).mp3 | 72,92 s |
Retenue un temps : Facts (la D), trouvée « un peu trop forte » à 5,5 dB sous la voix -> 8,0.

## Vidéos « valeur tablette » — musiques « éducatives » (2026-10-21, 2e retour)
« Plutôt une musique éducative, de vidéo qui donne de la valeur, qu'une musique chill. » -> musiques d'explication (pulsations
régulières, beat électro léger ou corporate, humeur hopeful / réflexion, très peu de médiums), 8 dB sous la voix :
| Fichier | Temps fort (retour du rythme après le pont) |
|---|---|
| ES_Solving It - Frank Jonsson - version 5min (debut intact).mp3 | 83,30 s |
| ES_Safe Momentum - Imprismed - version 5min (debut intact).mp3 | 80,72 s |
| ES_Colored Spirals - David Celeste - version 5min (debut intact).mp3 | 81,50 s (montée progressive) |
| ES_Coastline - Hara Noda.mp3 (4 min 41, original) | 88,45 s |
-> Jugées « enfantines » : ce n'était pas le bon sens d'« éducative ».

## Vidéos « valeur tablette » — musique de vidéo de valeur TikTok (2026-10-21, 3e retour)
« Des musiques de valeur, type TikTok, vidéo de valeur ; du style de la musique de référence retrouvée avec Shazam. »
= « Feeling Blue » (Echo Sax) – Caleb Arredondo (référence de Diagonales, hors Epidemic). Versions, 8,5 dB sous la voix :
| Fichier | Temps fort |
|---|---|
| REF_Feeling Blue (Echo Sax, boucle 5 min) - Caleb Arredondo.wav (boucle de 3 min rallongée, jonction sur un retour du beat) | 70,05 s |
| ES_Rise in Light - Daniel Fridell.mp3 (timbre le plus proche de la réf) | 120,04 s |
| ES_Breathe and Begin - Daniel Fridell.mp3 | 58,72 s |
| ES_Quietly Becoming - Sven Andersson.mp3 | 60,47 s |
Feeling Blue n'est pas couverte par l'abonnement Epidemic : licence (College Music Records) à régler avant diffusion.
**Retenue (2026-10-21) : Feeling Blue**, pour les 7 vidéos tablette, à 14 dB sous la voix (8,5 puis 11 trouvés trop forts).
