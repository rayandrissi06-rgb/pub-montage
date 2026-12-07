"""Sources du tournage de l'agence d'avocats (session reçue le 2026-11-03, régie RodeCaster Video, une seule horloge pour tout) :
   - caméra 2 = plan de FACE (elle regarde l'objectif), caméra 1 = TROIS-QUARTS ; enregistrées couchées (1920×1080, 25 i/s) mais pas
     dans le même sens : caméra 2 -> transpose=2, caméra 1 -> transpose=1 (1080×1920, format vertical natif) ;
   - « Default » = le programme de la régie (inutile : on fait notre propre réalisation) ;
   - 1_COMBO-1.wav = son micro (48 kHz 24 bits, enregistré bas : crête -15,8 dB -> +10 dB dans les copies de travail) ;
     2_COMBO-2.wav = muet sauf après le tournage (une autre personne, 80:23-82:25).
   Toutes les pistes durent 4945,4 s et partent du même instant. Temps de référence de tout le kit = temps des caméras."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CLIENT = os.path.dirname(D)
RUSH = os.path.join(CLIENT, "rush")
CAM = {2: os.path.join(RUSH, "2_CAMERA 2.mp4"), 1: os.path.join(RUSH, "1_CAMERA 1.mp4")}
MIC = os.path.join(RUSH, "1_COMBO-1.wav")
VOIX = os.path.join(CLIENT, "travail", "voix", "micro_cale.wav")      # micro +10 dB recalé sur l image, 48 kHz 24 bits (voir calage.json) ; travail/audio/micro_cale.wav = la même en 16 kHz (resserrage, détection)
ROT = {2: "transpose=2", 1: "transpose=1"}                             # redresse chaque caméra couchée
SRC_W, SRC_H, SRC_FPS = 1080, 1920, 25


def calage():
    """décalage micro -> image en secondes (> 0 : le micro est en avance sur l'image, on le retarde d'autant)"""
    p = os.path.join(CLIENT, "travail", "calage.json")
    return json.load(open(p))["micro_avance_s"] if os.path.exists(p) else 0.0
