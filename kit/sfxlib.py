#!/usr/bin/env python3
"""Bibliothèque de bruitages : Epidemic Sound (abonnement de l'utilisateur) + quelques sons Mixkit (licence gratuite).

Chaque rôle = plusieurs variantes jouées à tour de rôle (jamais deux fois la même de suite),
un point d'ancrage (onset = l'attaque, peak = le pic, end = la fin) posé PILE sur le temps demandé,
et un niveau cible (dB du passage le plus fort du son, mesuré sur 50 ms) : la voix reste devant.
"""
import os, subprocess
import numpy as np

SR = 48000
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_lib")

#          rôle        variantes (id Mixkit)            ancrage  niveau  durée max (s)
ROLES = {
    # Sons Epidemic Sound (abonnement de l'utilisateur) — fichiers kit/sfx_lib/es_<nom>.wav ; les entiers = anciens sons Mixkit
    "whoosh":   (["whoosh_darkfast", "whoosh_midsA", "swoosh_wide", "whoosh_midsB", "swoosh_light"], "peak", -20, 1.2),  # transitions
    "swoosh":   (["swoosh_air", "swoosh_softairy", "swish_bendy"],    "peak",  -25, 0.8),   # gros texte qui arrive
    "punch":    (["revwhoosh"],                                       "peak",  -23, 0.7),   # zoom punch (souffle inversé)
    "cutzoom":  (["swipe_fast", "swish_bendy"],                       "peak",  -31, 0.4),   # changement de cadre discret
    "shutter":  (["shutter_sony", "shutter_canonB"],                  "onset", -25, 0.5),   # déclic sous les flashs blancs
    "pop":      (["pop_bubbly", "pop_lid", "pop_bloop"],              "onset", -24, 0.45),  # élément qui apparaît
    "click":    (["click_mouse"],                                     "onset", -20, 0.3),   # clic du bouton CTA
    "riser":    (["riser_fast02"],                                    "peak",  -21, 3.0),   # montée avant le moment clé (pic sur l'image)
    "riser_short": (["riser_bass"],                                   "peak",  -25, 1.0),   # petite montée avant une carte
    "impact":   (["boom_deep", "boom_low"],                           "onset", -17, 2.0),   # boom grave sous la révélation
    "hit":      (["hit_perc"],                                        "onset", -22, 1.2),   # coup percussif
    "money":    ([1993, 2003],                                        "onset", -23, 0.8),   # euros / budget — pièces Mixkit, préférées par l'utilisateur (le « ka-ching » Epidemic a moins plu)
    "notif":    (["notif_msg02", "notif_msg", "notif18"],             "onset", -23, 0.7),   # une demande qui arrive
    "check":    (["success", "positive03", "confirm"],                "onset", -25, 0.9),   # étape validée
    "sparkle":  (["brightchord"],                                     "onset", -27, 1.6),   # apparition d'un logo
    "glitch":   ([2951],                                              "onset", -27, 0.6),   # (Mixkit) rupture
    "bass":     (["boom_low", "boom_deep"],                           "onset", -24, 1.4),   # coup grave (texte massif, entrée de carte)
    "ping":     (["notif18", "brightchord"],                          "onset", -24, 1.4),   # localisation / zone
    "stamp":    (["stamp"],                                           "onset", -16, 0.3),   # tampon qui s'écrase
    "slash":    (["swipe_fast"],                                      "peak",  -21, 0.3),   # mot barré
    "textpop":  (["pop_bubbly", "pop_bloop"],                         "onset", -32, 0.25),  # sous-titre qui apparaît (très discret)
    "tick":     (["keypress", "click_mouse"],                         "onset", -29, 0.15),  # compteur qui défile
    "write":    (["marker"],                                          "onset", -24, 1.1),   # feutre qui écrit / trait qui se dessine
}

_cache, _turn = {}, {}
GAIN = 2.0          # réglage global des bruitages (dB)


def _load(i):
    if i in _cache: return _cache[i]
    p = os.path.join(LIB, f"es_{i}.wav" if isinstance(i, str) else f"mixkit_{i}.wav")
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
    n = int(0.01 * SR); m = len(x) // n
    e = 20 * np.log10(np.sqrt((x[: m * n].reshape(m, n) ** 2).mean(1)) + 1e-12)
    onset = int(np.argmax(e > e.max() - 30)) * n
    peak = int(np.argmax(e)) * n
    w = int(0.05 * SR); loud = max(np.sqrt(np.mean(x[j:j + w] ** 2)) for j in range(0, max(1, len(x) - w), w // 2))
    _cache[i] = (x, onset, peak, 20 * np.log10(loud + 1e-12))
    return _cache[i]


def render(role, db=0.0, variant=None):
    """-> (signal mono, décalage d'ancrage en échantillons). db = réglage relatif au niveau du rôle."""
    ids, anchor, target, maxlen = ROLES[role]
    if variant is None:
        k = _turn.get(role, 0); variant = ids[k % len(ids)]; _turn[role] = k + 1
    x, onset, peak, loud = _load(variant)
    x = x[onset:]; peak -= onset                                    # on supprime le silence de tête
    if anchor != "end" and len(x) > maxlen * SR:                    # on raccourcit les queues trop longues
        n = int(maxlen * SR); x = x[:n].copy(); f = min(int(0.12 * SR), n // 3); x[-f:] *= np.linspace(1, 0, f) ** 2
    if anchor == "end" and len(x) > maxlen * SR: x = x[-int(maxlen * SR):].copy()
    x = x * 10 ** ((target + db + GAIN - loud) / 20)
    off = {"onset": 0, "peak": peak, "end": len(x)}[anchor]
    return x, off


def reset(): _turn.clear()
