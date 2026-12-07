# Le kit de montage (`kit/`) — aide-mémoire pour écrire `ads/adNN/plan.py`

Début de tout `plan.py` (copier celui de `ads/ad08/plan.py`, ou `ad05`-`ad07` pour une pub en t-shirt gris avec carton de fin) :

```python
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t          # f2t(n) = seconde de l'image n
import blocks as B
AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD); t = c.t                  # t(i) = début du mot i de words.json ; c.te(i) = sa fin ; c.dur = durée de la pub
c.sfx_duck_db = 4                      # bruitages atténués sous la voix (pubs 04+)
for f in ("tt-construction.png", "tt-construction-t.png"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")
```

Les indices sont ceux de la liste imprimée par `make_words.py`. Les temps d'animation viennent toujours d'un mot (`t(i)`) ou
d'une coupe (`f2t(image)`), jamais d'un nombre tapé à la main. Fin de fichier : `c.cam_moves(intro=1.2)`, les `VERSIONS` de
musique, `c.music = VERSIONS[…]`, `c.build()`, `c.mix_versions(VERSIONS)`.

## Sous-titres (sur la face cam : `c.…` ; dans une carte : `k.…`)

Une couche n'affiche qu'**une page à la fois** : une page disparaît quand la suivante commence (ou sur la coupe qui suit son dernier mot).

| Fonction | Rendu |
|---|---|
| `c.emph(i0, i1, big=i)` | « accroche » : petite ligne (mots i0 à big−1) + **grosse ligne en italique** (big à i1), chaque mot arrive à son temps |
| `c.emph(i0, i1, layout=[("s", a, b), ("b", c, d), ("s", e, f)])` | découpe libre : `s` petite ligne, `b` grosse ligne |
| options d'`emph` | `size=74` (gros), `small=48`, `y=`, `underline=True` (trait qui se dessine), `until=t` (reste jusqu'à t), `strike={i: t}` (mot barré en rouge à t — mettre t(i)+0.12), `count={i: (0, 400, 0.45)}` (le nombre défile), `text={i: "…"}`, `lines=[(a, b), (c, d)]`, `start=t` (la page n'arrive qu'à t : laisse la précédente lisible), `across=True` avec `until` (la page enjambe la coupe qui suit) |
| `c.norm(i0, i1)` | sous-titre normal, 2 à 4 mots, apparaît d'un bloc ; `text="…"`, `y=`, `size=48`, `width=640` |
| `c.cam.hide_captions(t0, t1)` | pas de sous-titre (un logo, une pastille ou le bouton en tient lieu) |

Hauteurs : face cam `y≈1180-1265` ; plan large `y≈1370-1440` ; carte : `y=330-440` (titre en haut), `620` (texte centré), `1300` (légende).
Les lignes trop longues rétrécissent toutes seules ; au-delà de ~24 caractères, coupe la grosse ligne en deux (`("b", a, b), ("b", c, d)`).

**Pour qu'un mot clé reste lisible**, regroupe plutôt que d'enchaîner des pages : `layout=[("s", 139, 140), ("b", 141, 141),
("s", 142, 143), ("b", 144, 146)]` affiche C'EST UNE / **MÉTHODE** / QU'ON APPLIQUE / **À CHAQUE ENTREPRISE** sur une seule page, les mots
arrivant à leur temps ; `until=f2t(n)` prolonge une page jusqu'à une coupe. Dans une carte, les mots déjà dits avant son arrivée
s'affichent d'emblée. `plan.py` imprime une alerte pour chaque gros mot visible moins de 0,4 s.

## Cartes plein écran, flashs, caméra

```python
with c.card(f0, f1) as k:        # fond noir + logos Signé floutés, entrée/sortie en zoom flou + flash ; f0, f1 = images
    k.emph(…); k.norm(…); B.…(c, k, …)
```
- `c.flash(t, force=0.85, durée=0.36)` : flash blanc (0.9 à l'ouverture, 0.3-0.5 sur une coupe ou un impact).
- `c.punch(t, 1.08)` : zoom sec sur un mot fort, tenu jusqu'à la coupe suivante (`sfx=False` si un autre son est déjà là).
- `B.shake(c, t, amp=14)` : secousse (impact, tampon, chiffre choc).
- `c.cam_moves(intro=1.2)` : lent travelling sur chaque plan + zoom d'ouverture. À appeler une fois, à la fin.
- `c.add(html, ops)` / `k.add(html, ops)` : élément sur mesure (HTML + animations GSAP sur la timeline `tl`).

## Animations (`kit/blocks.py`) — `layer` = `c.cam` ou une carte `k`

| Fonction | Ce que ça montre | Déjà utilisé |
|---|---|---|
| `B.tag_pill(c, layer, t0, t1, "BTP · + 500 000 € de CA / an", sub=…, y=292, icon_name="helmet")` | étiquette blanche en haut : à qui s'adresse la pub | 03 (accroche) |
| `B.icon(c, layer, nom, x, y, taille, t0, t1, draw=True, color=, sfx=("pop", 0), hard_out=True)` | icône au trait qui « pop » ou se dessine | partout |
| `B.icon_row(c, layer, nom, n, y, taille, t0, pas, t1)` | n icônes l'une après l'autre | 01, 03 (devis) |
| `B.cross_badge(c, layer, t0, t_croix, t1, "Meta Ads", cy=1010)` | pastille puis croix rouge qui s'écrase dessus (tient lieu de sous-titre pour le mot) | 03 |
| `B.photo_card(c, layer, "assets/x.jpg", t0, t1, cx, cy, w, h)` | vraie photo qui « pop », bord blanc | 01 |
| `B.blueprint_house(c, layer, t0, t1)` | maison qui se dessine façon plan d'architecte | 02 |
| `B.word_of_mouth(c, layer, t0, t1, y=965)` | deux personnes + bulles (bouche à oreille) | 01, 03 |
| `B.signature(c, layer, t0, t1)` | une signature s'écrit | 02 |
| `B.location_pin(c, layer, t0, t1, x, y, "Lieu", "sous-titre")` | épingle qui tombe + ondes + étiquette (plans larges) | 01, 02, 03 |
| `B.flow(c, layer, t0, 0.16, t1, ["Pub", "Demandes", "Chantiers"], y=990)` | le « système » en schéma, pastilles reliées par des flèches | 03 |
| `B.logo_pop(c, layer, "assets/tt-construction.png", t0, t1, y=1150, width=250, ratio=1.182, hard_out=True)` | logo client à la place du sous-titre (`-t.png` = fond transparent, pour les cartes) | 01, 02, 03 |
| `B.bullet_list(c, k, header=(i0, i1, y), items=[(i0, i1, y, [coupure]), …])` | liste sur arc pointillé (référence R1), mots à leur temps | 01, 02 |
| `B.stat_rows(c, k, header=…, rows=[(i_chiffre, i0, i1, y, [coupures], icône)], plus=(i, y), footer=(i0, i1, y, icône))` | grandes lignes vitrées, chiffre qui défile | 03 (T&T) |
| `B.phone_notifs(c, k, t, [(t, "Titre", "Sous-titre"), …])` | téléphone + notifications « Nouvelle demande de devis » | 01 |
| `B.bar_chart(c, k, t0, t_courbe, labels, valeurs, low=(indices rouges))` | barres mensuelles, creux en rouge | 02 |
| `B.dip_curve(c, k, t0, t_creux, t1, y=1130)` | courbe qui plonge, « CREUX » en rouge | 03 |
| `B.agenda(c, k, t0, [(t, col, ligne, "Texte"), …])` | agenda qui se remplit | 02 |
| `B.big_counter(c, layer, t0, durée, valeur, y=, size=, prefix="+", suffix=" €", sub="…", sub_t=)` | très grand chiffre qui défile | 02 (1 000 000 €), 03 (30) |
| `B.money_rain(c, layer, t0, t1, n=14, seed=)` | billets qui tombent sur les côtés | 01, 02, 03 (chiffre choc) |
| `B.stamp(c, layer, t, t1, "Chantier signé", cy=318, rot=-5)` | tampon qui s'écrase + secousse (au-dessus de la tête) | 01, 03 |
| `B.day_strip(c, layer, t0, t_fin, t1, n=14, y=1010)` | 14 jours qui se remplissent (« deux semaines ») | 03 |
| `B.house_row(c, k, 5, 1080, t_pop, 0.1, t_coche, name="house" ou "building")` | rangée d'icônes qui reçoivent une coche | 01, 03 |
| `B.cta_button(c, t0, t_clic, t1, layer=k, out=False)` | bouton « EN SAVOIR PLUS », curseur qui clique, chevrons (`layer=k` : dans un carton de fin ; `out=False` : reste jusqu'à la dernière image) | toutes (fin) |
| `B.seats(c, layer, t0, t1, n=3, taken=[(k, t)], last=(t, "LA VÔTRE ?"))` | places limitées : cases qui se remplissent | 09 |
| `B.pipeline(c, layer, t0, pas, t1, n=5)` | flux régulier : icônes qui arrivent sur une ligne, cochées | 10 |
| `B.progress(c, layer, t0, durée, t1, label=…)` | barre de progression 0 → 100 % | 10 |
| `B.red_slash(c, layer, t, t1, cx, cy, w)` | trait rouge qui barre ce qui est dessous | 04 |
| `B.comment_bubble(c, layer, t0, t1, "texte", t_down=t)` | commentaire sceptique + pouce rouge (tient lieu de sous-titre) | 08 |
| `B.stat_tiles(c, k, tiles=[(i_chiffre, i0, i1, [coupures], icône)], header=…, footer=…, title=…)` | tableau de bord : 2 tuiles, chiffre qui défile | 05, 08 |
| `B.doc_stack(c, k, t0, t1, n=7)` | pile de devis qui monte | 08 |
| `B.live_badge(c, layer, t0, t1, "Sur le chantier")` | pastille avec point rouge qui clignote (vlog) | 07 |
| `B.france_map(c, layer, t0, t1, label=…, sub=…, t_sub=…, t_pin=…)` | mini-carte de France qui se trace + épingle rouge (Côte d'Azur) | 07 |
| `B.dimension(c, layer, t0, t1, y, w)` | cote d'architecte qui s'étire (« 100 m² ») | 07 |
| `B.gear_install(c, layer, t0, t_in, t1, y=252, s=0.85)` | engrenages → flèche → entreprise cochée (le système s'installe) | 07 |
| `B.focus_frame(c, layer, t0, t1, label="Chantier généré")` | viseur d'appareil photo sur le plan large | 07 |
| `B.inbox_badge(c, k, t0, t_premier, t_dernier, n=6, footer=(i0, i1, y, icône))` | grande icône de devis, pastille rouge qui compte 1 → n | 07 |
| `B.choice_tiles(c, layer, t1, [(t, icône, "L1", "L2"), (t, icône, "L1", "L2")], t_mid=t)` | deux tuiles + pastille « OU » (tient lieu de sous-titre) | 07 |
| `B.receipt(c, k, rows=[(i_qté, i0, i1, [coupures])], logo=…, total=("Total", "13 demandes", t), footer=(i0, i1, icône))` | ticket de caisse qui s'imprime ligne à ligne | 06 |
| `B.toggle_switch(c, layer, t0, t_on, t1, label="Système")` | interrupteur qui passe sur ON (« installé chez vous ») | 06 |
| `B.recap_tiles(c, k, t0, [("13", "demandes"), ("400 €", "de budget pub")], title=…)` | rappel des chiffres sur le carton de fin | 06 |
| `B.search_bar(c, layer, t0, t_frappe, durée, t1, "plus de chantiers", t_found=t)` | barre de recherche, texte tapé lettre à lettre, pastille « trouvé » | 05 |
| `B.plug_in(c, layer, t0, t_case, t_emboîte, t1)` | pièce de puzzle « Système » qui s'emboîte dans « Votre entreprise » | 05 |
| `B.week_timeline(c, k, t_a, t_b, counts=(2, 1, 2, 2), month=(t, "chaque mois"))` | un mois en 4 semaines, des devis tombent dans chaque colonne | 05 |
| `B.ad_post(c, k, t0, photo, logo)` | publicité Facebook/Instagram stylisée (« Sponsorisé », bouton) | 05 |

Icônes disponibles : `doc, house, lead, wave, pin, calendar, bubble, person, clipboard, check, bell, warning, pen, helmet,
building, megaphone, arrow, wrench, clock, lock, phone, chart, trend, euro, thumb, search, question, gear, puzzle`. En ajouter = une ligne dans `ICONS` (tracé SVG 24×24, au trait). Vérifie toujours sur
une planche qu'une nouvelle icône se lit.

## Bruitages : `c.sfx(rôle, t, dB)` (rôles dans `kit/sfxlib.py`, le dB est un réglage relatif)

`whoosh` transition · `swoosh` gros texte · `punch` zoom · `cutzoom` changement de cadre · `shutter` sous un flash ·
`pop` élément qui apparaît · `click` clic du bouton · `riser` montée avant le chiffre choc · `riser_short` avant une carte ·
`impact` boom grave · `hit` coup sec · `money` pièces (chiffre en euros) · `notif` une demande arrive · `check` validé ·
`sparkle` logo · `bass` coup grave (carte, mot massif) · `ping` lieu · `stamp` tampon · `slash` mot barré ·
`textpop` sous-titre normal (très discret) · `tick` compteur · `write` trait qui se dessine.

Le rôle joue ses variantes à tour de rôle. Beaucoup de blocs posent déjà leurs sons : ne les double pas. Pour ajouter un son :
connecteur Epidemic (`SearchSoundEffects` → `DownloadSoundEffect` WAV → `curl` vers `kit/sfx_lib/es_<nom>.wav`), vérifier qu'il
ne contient pas deux sons, puis l'ajouter à un rôle.

**Interdit dans une animation : `tl.call(...)`** (le moteur de rendu ne le connaît pas, la vidéo sortirait sans aucune animation).
Pour changer un texte : deux `<span>` superposés et un jeu d'opacité (voir `seats`). Pour un nombre qui défile : un objet
`{v:0}` animé avec `onUpdate` (voir `big_counter`).

## Musique

```python
DROP = t(97)                                             # le mot du chiffre choc
M = lambda f: f"{ROOT}/musique/{f}"
END = [(t(dernier_mot) + 0.3, c.dur, 3)]                 # la musique remonte de 3 dB sur la fin
VERSIONS = {"A_titre": dict(track=M("ES_Titre - Artiste.mp3"), start=<instant du morceau> - DROP, under_voice_db=12.5, boost=END),
            "B_autre": dict(track=…, start=…, under_voice_db=11, breaks=[(DROP - 1.0, DROP)], boost=END)}
```
`start` doit rester ≥ 0 et le morceau doit durer au moins `start + c.dur`. Les lignes de `VERSIONS` se génèrent avec
`kit/music_fit.py ads/adNN <DROP> musique/<fichier> …` (calage + niveau).
