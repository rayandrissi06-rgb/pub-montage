# Diagonales Rénovation — style des pubs en motion design (référence)

Pubs Meta 9:16 (1080×1920, 30 i/s), **voix off + b-rolls + cartes animées**, sans face caméra. Base : la référence fournie
(`ref/VialHabitat_Ad6.mp4`, ads « Dom et Vie » du SOP) — **au niveau au-dessus** : identité de l'entreprise, vraies images de ses
chantiers, animations dessinées pour chaque idée, transitions de marque.

## Ce qu'on garde de la référence
- Alternance **b-roll plein cadre + sous-titres mot à mot** / **cartes plein écran claires** (fond clair + grille légère).
- Sous-titres en capitales lourdes, centrés bas (y ≈ 1150-1400), petite ligne + grande ligne, **mot fort dans une boîte de couleur**.
- Cartes : petite étiquette (« — paris · île-de-france »), gros titre qui s'écrit mot à mot sur la voix, icônes au trait animées,
  listes qui se cochent, bouton « En savoir plus » cliqué, carton de fin logo + bouton.
- Transition en biseau de couleur entre les mondes.

## Ce qui est propre à Diagonales (charte du site + logo)
- **Couleurs** : bleu nuit `#1a2340` et or `#c6a860` (le logo, aussi dans les jetons du site `--marque-bleu/--marque-or`) ;
  toile `#f1f2f2` du site pour le fond des cartes ; vermillon `#d23c1c` réservé à l'alerte (retard, budget qui dérape,
  « mauvaise entreprise ») ; gris foncé pour les titres « problème ».
- **Polices du site** : Mona Sans lourde (800) élargie (110 %) pour titres et sous-titres ; Martian Mono (la « lettre des cotes »)
  pour les étiquettes, en bas de casse.
- **Boîte d'or à pan coupé** (l'angle haut droit coupé à 45°, signature du site) derrière le mot fort ; une boîte par mot fort.
- **Grille de plan d'architecte** sur la toile (60 / 240 px), qui glisse lentement : la caméra ne s'arrête jamais.
- **Transition « chevron »** : la forme du « D » du logo (chevron bleu nuit bordé d'or) traverse l'écran ; elle marque les
  changements de partie (accroche → problème, appel, pivot logo, preuve, appel final). Ailleurs : coupes franches + petit zoom.
- **Pivot** : carte bleu nuit, le vrai logo (version claire) arrive flou et grand puis se pose, filet d'or ; musique qui retombe.
- Petit « D » + filet d'or en haut à gauche de chaque carte (sauf le carton de fin, où le grand logo suffit).
- **Vrai logo uniquement** (`logo/` → `kit_diag/img/logo_*.png`, détouré par démélange avec le blanc, jamais redessiné).
  Le site a son propre logo (pièce en plan + diagonale vermillon) : on utilise ici le « D » bleu nuit et or envoyé le 19/10.

## Images
- **Moments « chez nous »** : vidéos de chantier du client (gérant, artisans, parquet, mosaïque, laser sur le quartz, portique
  boulonné, photographe au chantier livré) et photos de reportage (duplex rue du Temple, haussmannien quai des Grands-Augustins,
  salles de bains, cuisines). **Jamais de nom de client** à l'écran (les dossiers portent des noms de clients).
- **Moments « problème »** : plans libres de droits Mixkit (licence « Free », vérifiée une par une ; jamais « Restricted ») —
  personnes inquiètes au téléphone, couple tendu, calculatrice, sablier, réveil.
- Aucun plan du client utilisé comme contre-exemple ; aucun plan qui attribue un projet à la mauvaise image (combles de l'Île
  Saint-Louis : aucune photo → dessin animé du toit, pas de photo d'un autre chantier).
- Le gérant parle face caméra dans ses comptes rendus filmés : **jamais à l'écran quand il parle** (ce n'est pas sa voix) — on
  prend les passages où on voit ses artisans, son bras qui dirige, ses mains.
- Étalonnage `kit_diag/looks.py` : naturel et lumineux, à peine réchauffé ; vidéos de téléphone remontées un peu.

## Rythme
- Un plan ou une carte toutes les 1,5 à 2,5 s ; dans une carte, un événement toutes les 0,3 à 0,7 s (mots, icônes, coches).
- Coupe 0,10 s avant le mot qu'elle illustre ; mots affichés 2 images avant d'être dits.
- Voix accélérée de 7 % (SOP), blancs ≈ 0,14 s dans une phrase, 0,28 s entre deux phrases, ≈ 0,4 s au pivot.

## Son
- 4 musiques Epidemic par pub (`kit_diag/musique.py`), entrée de la rythmique calée sur l'arrivée du logo ; ≈ 15 dB sous la voix.
- Bruitages Epidemic du kit Signé (`kit/sfxlib.py`) calés sur les animations : souffle aux transitions, clic du bouton,
  tampon « GRATUIT », coches, épingles, coup de marteau, notification du compte rendu ; atténués sous la voix.
