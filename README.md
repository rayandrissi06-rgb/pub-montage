# Pub montage — kit de montage de pubs vidéo avec Claude Code

Ce kit monte des pubs vidéo verticales (9:16, format Meta Ads / Reels) à partir de rushes bruts, avec Claude Code aux commandes :
dérushage, coupes dans les silences, sous-titres mot à mot, motion design, bruitages, musique, contrôles et export.

Tu ne lances pas les scripts à la main : tu ouvres le dossier dans Claude Code et tu lui demandes « monte la pub 1 ».
Claude suit la recette du skill du client (dans `.claude/skills/`) et utilise les outils de `kit/`.

## Ce qu'il te faut

- Un **Mac Apple Silicon** (M1, M2, M3, M4…). La transcription utilise `mlx-whisper`, qui ne tourne que sur ces Mac.
- [Homebrew](https://brew.sh)
- [Claude Code](https://claude.com/claude-code)
- Environ 5 Go libres pour l'installation, plus 7 Go si tu télécharges les B-roll et les vidéos de référence.

## Installation

```bash
gh auth login                                  # avec ton compte GitHub (celui qui a été invité sur le repo)
gh repo clone rayandrissi06-rgb/pub-montage
cd pub-montage
./installer.sh                                 # ffmpeg, Python 3.14, Node 24, environnement Python, modèle Whisper
./telecharger_medias.sh                        # optionnel : B-roll (5,7 Go) et vidéos de référence (0,9 Go)
```

`installer.sh` installe ce qui manque avec Homebrew, crée l'environnement Python dans `work/.venv` et télécharge
le modèle Whisper dans `work/models/medium-mlx`. Tu peux le relancer sans risque.

## S'en servir

1. Ouvre le dossier `pub-montage` dans Claude Code (c'est la racine : tout se lance depuis là).
2. Crée un dossier pour ton client, sur le modèle des dossiers existants, et mets ses rushes dedans (par exemple `mon client/rush/`).
3. Crée son skill : copie un dossier de `.claude/skills/` (le plus complet est `monter-pub-signe`), renomme-le et adapte
   le `SKILL.md` à ton client. Le plus simple : demande à Claude de le faire, en lui montrant les rushes et ce que tu veux.
4. Demande : « monte la pub 1 ». Claude dérushe, monte, exporte, et te donne plusieurs versions musicales à écouter.

Les outils trouvent les rushes et le dossier de travail grâce à deux variables, à lancer depuis la racine :

```bash
KIT_RUSH="mon client/rush" KIT_WORK="mon client/travail" work/.venv/bin/python kit/derush.py
```

Sans elles, ils prennent `pub Rayan/Rush/` et `work/` (voir `kit/paths.py`).

## Ce qu'il y a dedans

| Dossier | Contenu |
|---|---|
| `kit/` | Le moteur commun : dérushage, coupes, sous-titres (`blocks.py`), composition (`compose.py`), musique, bruitages, export. Avec les polices, les images, une bibliothèque de musiques (`music_lib/`) et de bruitages (`sfx_lib/`) Mixkit. |
| `.claude/skills/` | Une recette de montage par client, que Claude lit et applique. Les règles de montage y sont écrites noir sur blanc (ne jamais couper une phrase, un événement visuel toutes les 1 à 2 s, etc.). |
| `work/` | Scripts de travail, modèles (détection de visage `yunet.onnx`, Whisper après installation) et outils : `deepfilter` (débruitage), `dereverb` (anti-réverbération), `regard` (suivi du regard). |
| Dossiers clients (`pub Rayan/`, `webserve/`, `avocat /`…) | Des exemples de vrais projets : suivis (`suivi.md`), plans de montage, scripts et transcriptions. **Sans les rushes ni les exports**, trop lourds et propres aux clients. |
| `pub Rayan/supermonteur/` | Un autre skill de montage, avec transcription ElevenLabs Scribe. Il faut ta propre clé : `ELEVENLABS_API_KEY=...` dans un fichier `.env`. |
| `broll/` | Après `./telecharger_medias.sh` : 97 vidéos B-roll Mixkit (chantiers, bureaux, mains, villes…). |
| `pub Rayan/reference /` | Après `./telecharger_medias.sh` : les 5 pubs de référence (R1 à R5) qui servent d'étalon au skill `monter-pub-signe`. |

Certains noms de dossiers finissent par une espace (`avocat /`, `pub Rayan/reference /`) : les skills les citent comme ça, garde-les tels quels
et mets des guillemets dans le terminal.

## Ce qui n'est pas dans le repo

- **Les rushes, exports et enregistrements des clients** : ils restent chez leur propriétaire.
- **Les musiques Epidemic Sound** (fichiers `ES_…`) : elles sont liées à un abonnement personnel. Pour tes pubs, prends ton propre abonnement
  Epidemic Sound ou utilise `kit/music_lib/` (Mixkit, libre de droits).
- Les environnements Python (`.venv`, `venv`) : `installer.sh` les recrée.

## Outils optionnels

`installer.sh` installe le cœur. Pour les deux outils audio/vidéo à part, qui ont leurs propres dépendances :

```bash
./installer.sh --regard      # suivi du regard (mediapipe)
./installer.sh --dereverb    # anti-réverbération (audio-separator, plus lourd)
```
