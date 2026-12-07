# SCH Avocat — Maître Sihem Chaib Hidouci — suivi des pubs motion design

Avocate au barreau de Paris, droit des étrangers (titres de séjour, refus, OQTF, regroupement familial, naturalisation), cabinet « SCH »,
consultation de 30 min à 120 € (fiches Justifit / Alexia). Les fichiers fournis s'appellent « Siham » : l'orthographe officielle au
barreau est **Sihem Chaib Hidouci** — c'est celle affichée (à confirmer avec le client).

Moteur commun : `client Rayan/kit_motion/` (ajouts du 2026-10-28, sans effet sur les autres clients : polices / feuille de style par
client, transition « volet », cartes `courrier`, `recherche`, `questions`, `semaine`, coches `nock` / `mark`, caméra sur la lettre).
Voix enregistrée : chaîne de Diagonales (`client Rayan/diag renov /kit_diag/voix.py` + `mots.py`), `outils/voix_4pubs.sh`.

| Pub | Voix | Sujet | Durée | Exports |
|---|---|---|---|---|
| p01_courrier | Siham 1 | le courrier de refus de la préfecture, le délai | 53,4 s | `exports/p01_courrier/` |
| p02_samira | Siham 2 | Samira se perd sur internet pour son titre de séjour | 50,5 s | `exports/p02_samira/` |
| p03_couple | Siham 3 | un couple marié, le dossier qui bloque | 44,1 s | `exports/p03_couple/` |
| p04_metiers | Siham 4 | restauration, BTP, carrosserie : les papiers | 60,3 s | `exports/p04_metiers/` |

## Style (cohérent avec la niche)
- Identité tirée de son logo (`analyse/web/logo_sch.jpg`, 239 px, seul fichier trouvé en ligne) : anthracite #4A4A4B, sable #C8A97F,
  cadre fin, DIN. Logo **redessiné** en HD à l'identique (`outils/logo_sch.py`, police Barlow = DIN libre) : demander l'original au client.
- Typo : Barlow / Barlow Semi Condensed (OFL), citations en Cormorant Garamond italique ; papier ivoire avec le cadre fin du logo au lieu
  de la grille de chantier ; mots forts surlignés au sable ; transition « volet » anthracite à filets sable ; aucun pan coupé.
- Récit : problème en plans de nuit / inquiétude + cartes (le courrier de la préfecture et son tampon REFUS, la recherche internet
  contradictoire, le délai qui court) -> l'avocate (logo, nom, carte de l'Île-de-France, barreau de Paris) -> la consultation (30 min,
  modes, étapes, récap, 120 €) -> carton de fin (logo, nom, « Avocate au Barreau de Paris · Droit des étrangers », bouton « Réserver un créneau »).
- Règle : aucun plan libre de droits ne montre une « avocate » (ce ne serait pas elle) : la consultation = mains et documents, cartes.

## Voix (dernière bonne prise de chaque phrase, ×1,06, silences réglés)
Faux départs retirés : « Quel délai ? Pourquoi faire ? » (1re prise), « Vous repartez avec un cap… avec un quoi ? », « Cliquez ci-dessous.
Pour réserver le vôtre » (1re prise), « Le pro… » (voix 2), « Votre métier, petite tête » (voix 4). Tranché à l'écoute isolée / au spectre :
« en **visio** » (pas « vidéo », voix 2 et 4), « elle examine votre dossier, vous explique » (pas de « je », voix 3), « dans **vos** situations »
(voix 4, dit ainsi). Contrôles passés : reprises_fines, doublons (0 partout), texte_attendu ; verdicts dans `pubs/pNN/reprises_verifiees.json`.

## Images
Mixkit, licence « Free » vérifiée sur la page de chaque plan (`broll/`, `analyse/stock/licences_cibles.tsv`) ; beaucoup de plans repérés
étaient « Restricted » (refusés). Plans déjà vérifiés pour Maisons de Demain / T&T liés en dur depuis `client Rayan/stock/`.

## Musique (4 versions par pub, entrée de la rythmique sur le logo, ~15 dB sous la voix) — Epidemic Sound
Horizons (Hampus Naeselius), Blending Spaces (Helmut Schenker), Fighting for You (Trevor Kowalski), Getting Good at Letting Go (Vicki Vox).
Changer de musique = plan.py puis export.py, sans nouveau rendu d'image.
