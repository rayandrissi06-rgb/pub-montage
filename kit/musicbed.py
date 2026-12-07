#!/usr/bin/env python3
"""Musique de fond : extrait calé (départ du morceau), coupure filtrée avant le moment clé puis retour plein pot
sur le mot (le « drop »), atténuation automatique sous la voix, fondus. Morceaux Mixkit dans kit/music_lib."""
import os, subprocess
import numpy as np

SR = 48000
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music_lib")


def load(track_id, start, dur):
    p = track_id if isinstance(track_id, str) else os.path.join(LIB, f"mixkit_{track_id}.mp3")   # chemin d'un fichier, ou id Mixkit
    pre = max(0.0, -start); start = max(0.0, start)          # départ négatif (webserve, réactions : musique muette pendant le reel) -> silence devant
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-t", f"{dur + 0.5:.3f}", "-i", p, "-ac", "2", "-ar", str(SR),
                        "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)
    if pre: x = np.pad(x, ((int(round(pre * SR)), 0), (0, 0)))
    n = int(dur * SR)
    if len(x) < n: x = np.pad(x, ((0, n - len(x)), (0, 0)))
    return x[:n]


def lowpass(x, fc):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / np.sqrt(1 + (f / fc) ** 8))[:, None], n=len(x), axis=0)


def env_follow(v, att=0.02, rel=0.30):
    """Enveloppe de la voix (dB) pour l'atténuation automatique de la musique."""
    n = int(0.01 * SR); m = len(v) // n
    e = np.sqrt((v[: m * n].reshape(m, n) ** 2).mean(1) + 1e-12)
    a, r = np.exp(-0.01 / att), np.exp(-0.01 / rel); out = np.zeros(m); s = 0.0
    for i in range(m):
        c = a if e[i] > s else r; s = c * s + (1 - c) * e[i]; out[i] = s
    r = np.repeat(20 * np.log10(out + 1e-12), n)
    return np.pad(r, (0, max(0, len(v) - len(r))), mode="edge")[: len(v)]


def bed(voice, dur, track, start, under_voice_db=13.0, duck_db=4.0, breaks=(), fade_in=0.25, fade_out=1.4, boost=(), fade_from=None, creux=(),
        aigus_sous_voix_db=0.0, aigus_fc=1200):
    """voice : voix mono (pour mesurer son niveau et piloter l'atténuation).
       breaks : [(début, drop)] -> musique filtrée et baissée entre les deux, retour plein pot pile sur drop.
       boost  : [(début, fin, dB)] -> musique remontée là où la voix se tait (fin de pub, plans sans voix).
       fade_from : la musique reste pleine jusqu'à ce temps (APRÈS le dernier mot) puis s'éteint en cosinus jusqu'à la fin
                   (au lieu d'un fondu de fade_out s qui plonge sous les derniers mots).
       creux  : [(début, fin, dB)] -> seuls les AIGUS de la musique (> 1,2 kHz) baissent de dB, fondus en cosinus de 60 ms : la fin
                faible d'un mot (« r », « s », « f ») reste audible sans que la musique « pompe » (webserve 09/11 : « Carrefour »
                masqué par Winning / Exile, musique à -14 dB contre -20,6 pour « -four »).
       aigus_sous_voix_db : les AIGUS de la musique (> 1,2 kHz) baissent de ce nombre de dB tant que la voix parle (même suiveur
                que l'atténuation), pleins dans les pauses : caisse claire / charleston qui couvrent les consonnes (webserve 09/11 23h,
                Winning : « genre 4 ans je travaillais à Carrefour » perdu, voix à +5 dB / +2 dB de la musique en 1-3 / 3-8 kHz) ;
                aigus_fc = fréquence de coupure (Winning : 900 Hz, « faibles » / « auras compris » encore confondus à 1200)."""
    x = load(track, start, dur); n = len(x)
    for b0, b1 in breaks:
        i0, i1 = int(b0 * SR), int(b1 * SR)
        if i1 <= i0: continue
        seg = x[max(0, i0 - SR):i1 + SR].copy(); lp = lowpass(seg, 380)
        k0 = i0 - max(0, i0 - SR); k1 = k0 + (i1 - i0)
        mix = np.zeros(len(seg)); ramp = min(int(0.18 * SR), (k1 - k0) // 2)
        mix[k0:k0 + ramp] = np.linspace(0, 1, ramp); mix[k0 + ramp:k1] = 1
        g = 1 - 0.45 * mix                                      # -5 dB pendant la coupure
        seg = (seg * (1 - mix[:, None]) + lp * mix[:, None]) * g[:, None]
        x[max(0, i0 - SR):i1 + SR] = seg[: len(x[max(0, i0 - SR):i1 + SR])]
    # niveau : la musique (moyenne) sous la voix (moyenne active) de under_voice_db
    va = voice[np.abs(voice) > 10 ** (-40 / 20)]
    v_rms = np.sqrt(np.mean(va ** 2)) if len(va) else 0.05
    m_rms = np.sqrt(np.mean(x ** 2)) + 1e-12
    x *= v_rms / m_rms * 10 ** (-under_voice_db / 20)
    # atténuation automatique sous la voix
    ve = env_follow(np.pad(voice, (0, max(0, n - len(voice))))[:n])
    duck = np.clip((ve + 45) / 15, 0, 1) * duck_db               # 0 dB dans les silences, -duck_db quand il parle
    g = 10 ** (-duck / 20)
    for b0, b1, db in boost:
        i0, i1 = int(b0 * SR), min(int(b1 * SR), n); r = int(0.3 * SR)
        e = np.ones(i1 - i0); e[:r] = np.linspace(0, 1, min(r, len(e)))[: len(e[:r])]
        g[i0:i1] *= 10 ** (db * e / 20)
    x *= g[:, None]
    if aigus_sous_voix_db:                                           # au-dessus de aigus_fc, tant qu'il parle (même suiveur que duck)
        ga = 10 ** (-np.clip((ve + 45) / 15, 0, 1) * aigus_sous_voix_db / 20)
        lo = lowpass(x, aigus_fc); x = lo + (x - lo) * ga[:, None]
    if creux:
        gc = np.ones(n); r = int(0.06 * SR)
        for c0, c1, db in creux:
            i0, i1 = max(0, int(c0 * SR)), min(n, int(c1 * SR))
            if i1 - i0 < 2 * r: continue
            e = np.ones(i1 - i0); w_ = 0.5 * (1 - np.cos(np.linspace(0, np.pi, r))); e[:r] = w_; e[-r:] = w_[::-1]
            gc[i0:i1] = np.minimum(gc[i0:i1], 10 ** (db * e / 20))
        lo = lowpass(x, 1200); x = lo + (x - lo) * gc[:, None]
    if fade_from is not None: fade_out = max(0.2, dur - fade_from)
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    if fade_from is not None:
        x[:fi] *= np.linspace(0, 1, fi)[:, None]; x[-fo:] *= (0.5 * (1 + np.cos(np.linspace(0, np.pi, fo))))[:, None]
        return x
    x[:fi] *= np.linspace(0, 1, fi)[:, None]; x[-fo:] *= (np.linspace(1, 0, fo) ** 1.6)[:, None]
    return x
