"""Sources du tournage de Jordan (session du 11/10/2026, régie multicaméra type ATEM ISO, une seule horloge pour tout) :
   - caméra 1 = plan de FACE, caméra 3 = TROIS-QUARTS (plus large) ; enregistrées couchées (1920×1080, 25 i/s, sujet tourné de 90°) :
     transpose=2 les redresse en 1080×1920, format vertical natif ;
   - « Default » = le programme mixé par la régie (inutile : on fait notre propre réalisation) ;
   - 1_COMBO-1.wav = le micro de Jordan (48 kHz 24 bits) — c'est LA voix ; 2_COMBO-2.wav = même voix, ~7 dB plus bas (repiquée).
   Toutes les pistes durent 4120,7 s et partent du même instant. Temps de référence de tout le kit = temps des caméras."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CLIENT = os.path.dirname(D)
RUSH = os.path.join(CLIENT, "rush")
CAM = {1: os.path.join(RUSH, "1_CAMERA 1.mp4"), 3: os.path.join(RUSH, "3_CAMERA 3.mp4")}
MIC = os.path.join(RUSH, "1_COMBO-1.wav")
VOIX = os.path.join(CLIENT, "travail", "voix", "micro_cale.wav")      # micro recalé sur l image, 48 kHz 24 bits (voir calage.json) ; travail/audio/micro_cale.wav = la même en 16 kHz (resserrage, détection)
ROT = "transpose=2"                                                     # redresse les caméras couchées
SRC_W, SRC_H, SRC_FPS = 1080, 1920, 25


def calage():
    """décalage micro -> image en secondes (> 0 : le micro est en avance sur l'image, on le retarde d'autant)"""
    p = os.path.join(CLIENT, "travail", "calage.json")
    return json.load(open(p))["micro_avance_s"] if os.path.exists(p) else 0.0
