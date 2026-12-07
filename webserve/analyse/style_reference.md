# Style des références webserve (comptes « Tate Alarm » / marque WNY)

Analyse faite le 2026-10-16 sur les 6 vidéos de `webserve/reference /` (copiées en lien dans `analyse/ref/R1.mp4` … `R6.mp4`,
correspondance dans `analyse/ref/index.txt`). Toutes les mesures sont ramenées à l'écran 1080×1920.

## Image
- **Écran noir**, l'image n'occupe qu'une **bande horizontale 4:3 pleine largeur** (1080×810), centrée verticalement : y 555 → 1365.
- **Ouverture** : la bande part de 270 px de haut (centrée) et s'ouvre à vitesse constante jusqu'à 810 px en **1,8 s** ; l'image
  grossit en même temps d'environ 0,9 à 1. Mesuré identique sur les 6 vidéos.
- **Un seul plan continu** (podcast, bureau, studio) : 0 coupe franche dans 4 vidéos sur 6, une seule dans R5 (vers le carton
  de fin) et R6 (changement de décor). Pas de motion design, pas d'icônes, pas de zooms « punch ».
- **Étalonnage** : sombre et désaturé (R2, R3, R4, R6 : bureau boisé, peau chaude, noirs profonds) ou clair délavé (R5 : fond
  blanc, contraste doux). Jamais saturé.
- Visage vers 20-35 % de la hauteur de la bande, torse au milieu (c'est là que tombe le mot).

## Texte
- **Un mot à la fois**, en majuscules, blanc, sans-serif type SF Pro (on utilise Inter SemiBold, libre de droits),
  hauteur de capitale 22,5 px (≈ 31 px de police), **centré à y = 958** (sur le torse). Le mot change sec, sans animation,
  avec une ombre douce. Pas de ponctuation.
- **Filigrane** de la marque (« WNY ») en gris translucide, ≈ 35 px, **centré à y = 1245**, dans la bande (il apparaît avec elle).
- Une petite ligne grise promo (« TATE ALARM IN CAPTION ») vers y = 1155 dans certaines vidéos : non reprise (rien à promouvoir).
- **Carton de fin** (R5) : coupe sèche sur noir avec la marque en grand, gris clair (#d5d5d5), centrée, ≈ 2,4 s.

## Son
- Niveau final −14 LUFS (norme Instagram).
- **Musique très présente** : le fond entre les mots ne descend jamais sous −20 à −27 dBFS, soit la musique ≈ 10-11 dB sous la
  voix (contre 16,5 dB dans les pubs Signé). Musique sombre, mineure, **beaucoup de graves (énergie dominante 40-60 Hz)**,
  peu percussive : trap lente / 808, piano sombre, cordes.
- Pas ou très peu de bruitages.

## Ce qu'on en a fait (moteur `webserve/kit_ws/`)
- `bake_band.py` : bande 4:3 recadrée sur le visage (face_y 0,33), étalonnage par décor, grain léger.
- `compose_ws.py` + `style_ws.css` : ouverture 1,8 s, un mot à la fois (au moins 0,12 s chacun, retard ≤ 0,2 s) ; filigrane et
  carton de fin possibles mais refusés par l'utilisateur pour webserve (2026-10-16 : « je veux pas voir webserve ») ; reprend du kit Signé les mots, coupes, resserrage, mixage, mastering.
- `export_ws.py` : export rangé dans `webserve/exports/<vidéo>/` + garde-fou (mots, bande, filigrane, carton) + planche.
