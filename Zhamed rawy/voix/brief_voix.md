# Voix off — pub 01 « Meet Mustafa Khamash »

## La voix recherchée
Narrateur de film de marque de luxe, pas un vendeur : **homme mûr, voix grave et chaude, posée, sûre d'elle**, anglais britannique
(RP) ou international neutre. Débit lent (≈ 140 mots/min), sourire à peine audible, aucune emphase « pub ». Référence d'ambiance :
voix off d'un film d'architecture ou d'une maison de haute horlogerie. Une alternative à tester : voix de femme britannique,
grave et feutrée.

Essai précédent : « Dwight » (Epidemic, 85 s) → l'utilisateur n'est pas convaincu ; Whisper y entend « Mustafa **Hamas** ».

## Réglages (outil Voices d'Epidemic Sound)
- Fournisseur : **ElevenLabs** (voix plus naturelles, balises d'émotion, prononciation par API phonétique), pas Cartesia.
- Vitesse : **0,9 à 0,95×**.
- Un passage = **3 générations** (limite de 1 000 caractères), même voix, mêmes réglages ; 2-3 essais par passage pour choisir.
- Prononciation à vérifier à l'oreille, et à forcer en phonétique si besoin :
  - Khamash → /xaˈmaːʃ/ (« kha-MÂCH », le « kh » de l'arabe) — **surtout pas « Hamas »**
  - Kart → /kɑːrt/ (comme « cart »)
  - Istituto Universitario di Architettura di Venezia → prononciation italienne
  - Zaha Hadid → /ˈzɑːhə hæˈdiːd/ ; Philippe Starck → /fiˈliːp stɑːrk/
- Format : WAV (ou MP3 le plus haut débit), sans musique ni effet.

## Texte (script tel quel, découpé)

**Passage 1**
> Meet Mustafa Khamash.
> An award-winning Emirati architect, and the founder and Creative Director of Kart Group — a Dubai-based luxury interior architecture and design studio, with more than two decades of experience.
> Over the years, Mustafa and his team have worked on high-profile projects across the UAE and the region, including government, corporate, and luxury residential spaces.
> Their portfolio includes projects such as the Prime Minister's Office in Dubai, government institutions, luxury residences, and high-end hospitality spaces.

**Passage 2**
> Mustafa himself trained at the Istituto Universitario di Architettura di Venezia, with early experience alongside internationally recognised names, including Zaha Hadid Architects and Philippe Starck.
> Today, after more than twenty years of experience, he is opening just three slots for selected interior architecture projects in the UAE.

**Passage 3**
> This is not for everyone.
> The objective is to work closely with a limited number of clients who are looking to create something truly exceptional — whether that's a luxury villa, residence, or high-end interior project.
> If you're planning a project in the UAE, and want to see whether it could be a fit for Mustafa and the Kart Group team…
> Apply below to see if you qualify.

(Seule la ponctuation a été retouchée pour guider la respiration : tirets, virgules, points de suspension avant l'appel final.)

## Contrôles après génération (faits par Claude)
1. Transcription Whisper large-v3 de chaque essai, comparée mot à mot au script (noms propres compris).
2. Aucune syllabe avalée, aucun bruit, niveau régulier d'un passage à l'autre ; débit mesuré.
3. Raccords entre passages : même timbre et même niveau ; respiration de 0,3 à 0,5 s entre deux phrases, ≈ 0,8 s avant
   « This is not for everyone ».
4. **L'utilisateur écoute et choisit la voix** (Claude ne peut pas écouter).

## Génération du 2026-10-16 (Claude, connecteur Epidemic Sound Voices)
- Outil : `GenerateVoiceover` (voix, texte, vitesse, langue). **Le fournisseur (ElevenLabs / Cartesia) n'est pas réglable par le
  connecteur.** Le texte complet (1 261 caractères) passe **en une seule génération** : pas de raccord entre passages.
- **Le réglage de vitesse n'a pas d'effet mesurable** : Edward à -0,25 et à -0,5 → même débit (151 mots/min). Pour ralentir :
  allonger les respirations, ou étirer légèrement le fichier.
- Essais (`essais/`) : Edward, Benjamin, Jeremy, Marie sur la 1re phrase (`t1_*`), puis texte complet ×2 pour Edward, Benjamin
  et Marie (`complet_*`). Contrôle : `outils/voix_controle.py` (Whisper large-v3 mot à mot, débit, niveau).
- **Écartés** : Edward v1 (la 1re phrase isolée est entendue « Mustafa **Hamas** »), Marie v1 (idem, « Hamas ») et Marie v2
  (« trained ~~at~~ the Istituto » : mot avalé), Benjamin v2 (« **he's** opening » au lieu de « he is »), Jeremy (161 mots/min,
  américain enjoué).
- **Retenues → `a_ecouter/`** (respirations réglées et niveau -16 LUFS avec `outils/voix_respirations.py`, relecture morceau par
  morceau dans `*.relecture.txt`) :
  1. `1_Edward_A.wav` (77 s, ≈ 150 mots/min) — britannique, calme, autoritaire ; nom entendu « Kamash » (K dur)
  2. `2_Edward_B.wav` (78 s) — même voix, autre prise (intonations différentes)
  3. `3_Benjamin.wav` (84 s, ≈ 140 mots/min) — britannique, chaud, plus lent ; nom entendu « Khamash » / « Karmash »
- Pièges de Whisper constatés (la voix était juste) : sur le fichier entier il invente « Thank you » sur un micro-clic, double
  un mot (« spaces. spaces. »), ajoute « staffer » ou une fin de phrase (« or a luxury apartment ») → **toujours revérifier un
  écart sur l'extrait isolé** avant d'écarter une prise.
- Reste à faire : **l'utilisateur écoute et choisit**, en vérifiant surtout « Khamash » (jamais proche de « Hamas »),
  « Kart », « Zaha Hadid », « Philippe Starck » et « Istituto Universitario di Architettura di Venezia ».
