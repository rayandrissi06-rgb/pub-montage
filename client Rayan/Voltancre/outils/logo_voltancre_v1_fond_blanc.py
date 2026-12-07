#!/usr/bin/env python3
"""v1 (06/11) — REFUSÉE le 07/11 (« détouré comme de la merde ») : détourage depuis le JPEG WhatsApp sur fond BLANC. Gardée pour mémoire,
   ne plus l'utiliser : voir outils/logo_voltancre.py (v2, source sur fond noir)."""
import os, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
im = cv2.imread(os.path.join(D, "asset/logo_voltancre.jpeg")).astype(np.float64)
im = cv2.resize(im, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_LANCZOS4).clip(0, 255)
H, W = im.shape[:2]; K = 1.5
sat = im.max(2) - im.min(2); val = im.mean(2)
gris = ((sat < 28) & (val < 236)).astype(np.uint8)
gris = cv2.morphologyEx(gris, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
ff = (1 - gris).copy(); msk = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, msk, (0, 0), 2)
forme = ((ff != 2) | (gris == 1)).astype(np.float64)
forme = cv2.GaussianBlur(forme, (3, 3), 0.8)
mn = im.min(2); a_l = np.clip(1 - mn / 255.0, 0, 1)
a_l = np.where(a_l < 0.03, 0, a_l)
col_l = np.where(a_l[..., None] > 0.01, (im - (1 - a_l[..., None]) * 255) / np.maximum(a_l[..., None], 0.01), 0).clip(0, 255)
a = np.maximum(forme, a_l)
col = forme[..., None] * im + (1 - forme[..., None]) * col_l
rgba = np.dstack([col, a * 255]).round().clip(0, 255).astype(np.uint8)
