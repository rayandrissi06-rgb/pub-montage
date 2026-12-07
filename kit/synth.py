#!/usr/bin/env python3
"""Sons de montage 100 % synthétisés (aucun droit d'auteur) : effets + fond musical.
   Importé par mix_audio.py. Tout est en mono/stéréo float32 à 48 kHz."""
import numpy as np

SR = 48000
rng = np.random.default_rng(7)          # graine fixe -> rendu identique à chaque fois


def _t(d): return np.arange(int(SR * d)) / SR
def _env(n, a, r):                       # attaque / relâche en secondes
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 1.5
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e
def _onepole(x, fc, hp=False):
    a = np.exp(-2 * np.pi * np.asarray(fc, float) / SR) * np.ones(len(x))
    y = np.zeros(len(x)); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return x - y if hp else y
def _svf_bp(x, fc, q=1.2):               # passe-bande à fréquence variable
    fc = np.asarray(fc, float) * np.ones(len(x)); f = 2 * np.sin(np.pi * np.minimum(fc, SR / 6.5) / SR)
    lo = bp = 0.0; y = np.zeros(len(x))
    for i in range(len(x)):
        lo += f[i] * bp; hi = x[i] - lo - bp / q; bp += f[i] * hi; y[i] = bp
    return y
def _norm(x, peak=0.9): return x / (np.abs(x).max() + 1e-9) * peak


def whoosh(d=0.50, lo=350, hi=3200):
    n = int(SR * d); x = rng.standard_normal(n)
    p = np.sin(np.linspace(0, np.pi, n)) ** 1.3
    y = _svf_bp(x, lo + (hi - lo) * p, 0.9) * np.sin(np.linspace(0, np.pi, n)) ** 2
    return _norm(y, 0.8)

def whoosh_low(d=0.42): return _norm(_onepole(whoosh(d, 140, 900), 1400), 0.8)

def pop(f0=880, f1=420, d=0.07):
    t = _t(d); f = f0 * (f1 / f0) ** (t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 55)
    return _norm(y * _env(len(t), 0.002, 0.01), 0.8)

def click():
    t = _t(0.05); y = np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 320)
    y[:int(0.002 * SR)] += rng.standard_normal(int(0.002 * SR)) * 0.6
    t2 = _t(0.03); y2 = np.sin(2 * np.pi * 1300 * t2) * np.exp(-t2 * 380) * 0.55
    out = np.zeros(int(0.12 * SR)); out[:len(y)] += y; o = int(0.055 * SR); out[o:o + len(y2)] += y2
    return _norm(out, 0.8)

def shutter():
    out = np.zeros(int(0.22 * SR))
    for off, fc, g, dec in ((0.004, 3800, 1.0, 190), (0.062, 2300, 0.8, 150), (0.075, 5200, 0.35, 260)):
        n = int(0.05 * SR); b = _svf_bp(rng.standard_normal(n), fc, 1.6) * np.exp(-_t(0.05) * dec)
        o = int(off * SR); out[o:o + n] += g * b
    return _norm(out, 0.8)

def riser(d=0.85):
    n = int(SR * d); t = _t(d); p = (t / d)
    nz = _svf_bp(rng.standard_normal(n), 500 + 5500 * p ** 2, 1.1)
    f = 180 * (1500 / 180) ** p; tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    y = (nz + tone) * p ** 2.2; y[-int(0.012 * SR):] *= np.linspace(1, 0, int(0.012 * SR))
    return _norm(y, 0.8)

def impact(d=0.9):
    t = _t(d); f = 44 + 70 * np.exp(-t * 28)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.5)
    th = _onepole(rng.standard_normal(len(t)), 500) * np.exp(-t * 30) * 1.5
    return _norm(np.tanh((y + th) * 1.6), 0.85)

def ding(f=1318.5, d=0.7):
    t = _t(d); y = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t) * np.exp(-t * 4)
                    + 0.18 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 14)) * np.exp(-t * 7)
    return _norm(y * _env(len(t), 0.003, 0.05), 0.8)

def tick():
    n = int(0.03 * SR); return _norm(_svf_bp(rng.standard_normal(n), 4200, 2.0) * np.exp(-_t(0.03) * 240), 0.8)

SFX = dict(whoosh=whoosh, whoosh_low=whoosh_low, pop=pop, click=click, shutter=shutter,
           riser=riser, impact=impact, ding=ding, tick=tick)


# ------------------------------------------------------------------ fond musical
def _note(m): return 440.0 * 2 ** ((m - 69) / 12)

def _pad(freqs, d):
    n = int(SR * d); t = _t(d); y = np.zeros((n, 2))
    for f in freqs:
        for det, pan in ((-0.004, 0.25), (0.0, 0.5), (0.005, 0.75)):
            ph = rng.uniform(0, 6.28); v = np.zeros(n)
            for k in range(1, 7):
                v += np.sin(2 * np.pi * f * (1 + det) * k * t + ph * k) / k ** 1.7
            y[:, 0] += v * (1 - pan); y[:, 1] += v * pan
    e = _env(n, min(0.5, d * 0.3), min(0.7, d * 0.35))
    return y * e[:, None]

def _keys(f, d=1.1, vel=1.0):                     # piano électrique doux (FM)
    t = _t(d); idx = 1.6 * np.exp(-t * 6) * vel
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t)) * np.exp(-t * 3.2)
    y += 0.12 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 16)
    return y * _env(len(t), 0.004, 0.08) * vel

def _kick():
    t = _t(0.22); f = 46 + 95 * np.exp(-t * 34)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 13) * _env(len(t), 0.001, 0.03)
def _snare():
    n = int(0.16 * SR); t = _t(0.16)
    return (_svf_bp(rng.standard_normal(n), 1900, 0.8) * np.exp(-t * 26) + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 34))
def _hat():
    n = int(0.045 * SR); return _onepole(rng.standard_normal(n), 6500, hp=True) * np.exp(-_t(0.045) * 110)
def _bass(f, d):
    t = _t(d); y = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return np.tanh(y * 1.3) * _env(len(t), 0.012, 0.12)

def music(total, bpm=86, beat_in=0.0, break_at=None, drop_at=None, seed=11):
    """Fond musical lo-fi discret. beat_in : entrée de la rythmique ; break_at→drop_at : la rythmique
       se coupe puis revient pile sur drop_at (la phrase la plus forte)."""
    global rng; rng = np.random.default_rng(seed)
    beat = 60 / bpm; bar = 4 * beat; n = int(SR * (total + 1)); out = np.zeros((n, 2))
    prog = [(57, [57, 60, 64, 67]), (53, [53, 57, 60, 64]), (48, [55, 60, 64, 67]), (55, [55, 59, 62, 64])]
    def add(buf, x, at, g=1.0, pan=0.5):
        i = int(at * SR)
        if i >= n or i < 0: return
        x = x[: n - i]
        if x.ndim == 1: buf[i:i + len(x), 0] += x * g * (1 - pan) * 2; buf[i:i + len(x), 1] += x * g * pan * 2
        else: buf[i:i + len(x)] += x * g
    pad = np.zeros((n, 2)); keys = np.zeros((n, 2)); drums = np.zeros((n, 2)); bass = np.zeros((n, 2))
    nb = int(np.ceil((total + 1) / bar)); kick, snare, hat = _kick(), _snare(), _hat()
    arp = [0, 2, 1, 3, 2, 1, 3, 2]
    for b in range(nb):
        root, ch = prog[b % 4]; t0 = b * bar
        add(pad, _pad([_note(m) for m in ch], bar * 1.08), t0, 0.05)
        for s in range(8):                                     # arpège en croches, léger swing
            sw = 0.035 * beat if s % 2 else 0.0
            m = ch[arp[(s + b) % 8]] + 12
            add(keys, _keys(_note(m), 1.0, 0.75 if s % 2 else 1.0), t0 + s * beat / 2 + sw, 0.11, 0.35 + 0.3 * (s % 2))
        for bt, dur in ((0, 1.4), (2.5, 1.0)):
            add(bass, _bass(_note(root - 24), dur * beat), t0 + bt * beat, 0.30)
        for bt in (0, 2.5):  add(drums, kick, t0 + bt * beat, 0.55)
        for bt in (1, 3):    add(drums, snare, t0 + bt * beat, 0.16)
        for s in range(8):   add(drums, hat, t0 + s * beat / 2 + (0.035 * beat if s % 2 else 0), 0.05 if s % 2 else 0.035, 0.6)
    # écho léger sur les notes
    dly = int(0.75 * beat * SR); keys[dly:] += 0.32 * keys[:-dly]; keys[2 * dly:] += 0.12 * keys[:-2 * dly]
    # automation rythmique (entrée, break, drop)
    tt = np.arange(n) / SR; g = np.clip((tt - beat_in) / 0.05, 0, 1)
    if break_at is not None and drop_at is not None:
        g *= np.where((tt >= break_at) & (tt < drop_at), 0.0, 1.0)
        bassg = np.where((tt >= break_at) & (tt < drop_at), 0.0, 1.0)
    else: bassg = 1.0
    bassg = bassg * np.clip((tt - beat_in) / 0.05, 0, 1)
    out = pad + keys + drums * g[:, None] + bass * (bassg * np.ones(n))[:, None]
    F = np.fft.rfft(out, axis=0); fr = np.fft.rfftfreq(n, 1 / SR)          # passe-bas doux (rapide)
    out = np.fft.irfft(F * (1 / np.sqrt(1 + (fr / 7500) ** 4))[:, None], n=n, axis=0)
    out = np.tanh(out * 1.4) / 1.4
    return out[: int(SR * total)] / (np.abs(out).max() + 1e-9) * 0.7
