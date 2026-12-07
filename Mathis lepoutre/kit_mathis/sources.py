"""Sources du tournage de Mathis Lepoutre (studio podcast, reçu le 2026-11-04) :
   - caméra 2 = plan de FACE (il regarde l'objectif), caméra 1 = TROIS-QUARTS (il la regarde de temps en temps : « joue avec ») ;
     filmées à l'HORIZONTALE (1920×1080, 24 i/s, non couchées) : le vertical est une fenêtre 608×1080 (9:16) recadrée sur le visage
     puis agrandie (zoom 1 = toute la hauteur, déjà serré : la tête fait un tiers du cadre) ;
   - Track1-Mic 1.wav = son micro (48 kHz 24 bits, crête -4,9 dB : pas de gain), sur une horloge à part qui DÉRIVE de -44 ppm par
     rapport aux caméras (+35 ms au début, -78 ms à la fin) -> travail/voix/micro_cale.wav = micro rééchantillonné et décalé sur
     l'horloge des caméras (travail/calage.json, écart restant ≤ 8 ms).
   Temps de référence de tout le kit = temps des caméras ; les temps du dérush (transcription) sont ceux du micro brut."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CLIENT = os.path.dirname(D)
RUSH = os.path.join(CLIENT, "ressource")
CAM = {2: os.path.join(RUSH, "Untitled CAM 2.mp4"), 1: os.path.join(RUSH, "Untitled CAM 1.mp4")}
MIC = os.path.join(RUSH, "Track1-Mic 1.wav")
VOIX = os.path.join(CLIENT, "travail", "voix", "micro_cale.wav")      # micro recalé sur l'image, 48 kHz 24 bits ; travail/audio/micro_cale.wav = la même en 16 kHz
MICRO16 = os.path.join(CLIENT, "travail", "audio", "micro16k.wav")    # micro brut 16 kHz (temps du dérush)
ROT = {2: "null", 1: "null"}                                           # rien à redresser
SRC_W, SRC_H, SRC_FPS = 1920, 1080, 24
BW, BH = 608, 1080                                                     # fenêtre verticale 9:16 à zoom 1


def calage(t=0.0):
    """temps micro brut t -> décalage à ajouter pour le temps caméra (= temps de micro_cale.wav) : asetrate 48002 + 1541 échantillons"""
    return t * (48000 / 48002 - 1) + 1541 / 48000


def vers_micro(tc):
    """temps caméra (= micro_cale.wav, temps des « in » d'edl.json) -> temps du micro brut (inverse de calage)"""
    return (tc - 1541 / 48000) * 48002 / 48000


# témoignages clients (preuve) : son préparé au niveau de Mathis (travail/temoins/<nom>.wav, même horloge que la vidéo) et vidéo d'origine
TEMOINS = {
    "lenny": (os.path.join(CLIENT, "travail", "temoins", "lenny.wav"), os.path.join(RUSH, "ADS Podcast Studio", "Lenny - Couvreur Pruvost - temoignage sur le toit.mp4")),
    "steve": (os.path.join(CLIENT, "travail", "temoins", "steve.wav"), os.path.join(RUSH, "ADS Podcast Studio", "Steve - Toitures 84 - temoignage.mov")),
}

# vidéos de témoignage filmées en selfie (image en miroir : le logo du t-shirt et de la casquette se lit à l'envers) -> retournées
MIROIR = {"steve"}
