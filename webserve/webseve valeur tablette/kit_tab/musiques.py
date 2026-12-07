"""Musiques des vidéos « valeur tablette » (webserve). Règles : contenu valeur -> calme ; depuis le 2026-10-21 (retour de
   l'utilisateur) lo-fi « à la cool », style Last Minute Study mais un chouïa plus dynamique : 4 essais (COOL), retenue D Facts
   (RETENUE) ; niveau 8 dB sous la voix pour ces lo-fi rythmés (5,5 jugé « un peu trop fort ») ; Feeling Blue 14 dB. Le temps fort de chaque morceau (« entrée ») tombe sur l'arrivée de la tablette (DROP).
   PIÈGE évité : un morceau plus court que la vidéo finit en silence (musicbed complète par des zéros) -> versions de 5 min
   faites par Epidemic (début intact, temps fort au même endroit) et contrôle de couverture ici.
       from musiques import versions ; VERSIONS = versions(DROP, c.dur, END)"""
import os, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))   # kit_tab -> webseve valeur tablette -> webserve -> racine (dossier rangé dans webserve/ le 05/11)
M = lambda f: f"{ROOT}/webserve/musique/{f}"

# nom : (fichier, entrée = temps fort dans le morceau (s), réglages)
CAT = {
    "LastMinuteStudy": ("ES_Last Minute Study - Matt Large - version 5min (debut intact).mp3", 98.37, dict(under_voice_db=5.5, intro=4)),   # lo-fi posé — VALIDÉ (valeur)
    "PinkClouds": ("ES_Pink Clouds (Instrumental Version) - Tilden Parc - version 5min (debut intact).mp3", 77.05, dict(under_voice_db=6.0, intro=6)),            # chill trap
    "AirplaneMode": ("ES_Airplane Mode (Instrumental Version) - Tilden Parc.mp3", 95.25, dict(under_voice_db=6.0, intro=5)),         # chill trap
    "ElevenSeventeen": ("ES_Eleven Seventeen (Instrumental Version) - Tilden Parc.mp3", 80.05, dict(under_voice_db=6.0, intro=5)),   # chill
    # 09/11 : intros de Winning / Exile à -4 dB (avant +6 / +5) : la musique de l'accroche masquait la voix (« Carrefour » de la v28
    # entendu « à 4 ans » ; écart voix / musique sur le mot : +3 dB à +2, +9 dB à -4 ; kit/masquage_mix.py)
    # 09/11 23h : Winning perdait encore « genre 4 ans je travaillais à Carrefour » à -8 : sa caisse claire / son charleston couvrent les
    # consonnes (voix +5 dB en 1-3 kHz, +2 en 3-8 kHz ; Exile +14) -> aigus de la musique -9 dB pendant qu'il parle (musicbed aigus_sous_voix_db) ;
    # 23h20 : encore « faibles » -> « femmes », « auras compris » -> « vas compter » (13, 15 ; médiums +3 à +8 dB contre +15 à +24 pour Exile)
    # -> -12 dB au-dessus de 900 Hz et musique -1 dB (under_voice_db 5,5, dans la plage validée 3,5-5,5) ; puis « faibles » / « m'a permis »
    # couverts par la 808 (80-250 Hz : +3 à +6 dB, Exile +30) -> atténuation sous la parole 8 dB (au lieu de 4), aigus -10 au-dessus de 900 Hz ; « auras compris » (15) voulait 4 dB de plus
    # -> atténuation sous la parole 12 dB, aigus -6 de plus (pauses, accroche, fin : inchangées)
    "Winning": ("ES_Winning (Instrumental Version) - Nbhd Nick - version 5min (debut intact).mp3", 45.07, dict(under_voice_db=5.5, intro=-8, cut=1.0, aigus=6, aigus_fc=900, duck=12)),   # trap sombre — VALIDÉ
    "Exile": ("ES_Exile - Henry Miles - version 5min (debut intact).mp3", 40.80, dict(under_voice_db=5.0, intro=-4)),                 # pulsations tendues — VALIDÉ
    "AlwaysBeside": ("ES_Always Beside - Hampus Naeselius.mp3", 138.35, dict(under_voice_db=5.0, intro=4)),                          # cordes sombres — VALIDÉ
    # 2026-10-21, retour de l'utilisateur : « musiques à la cool, style Last Minute Study mais un chouïa plus dynamique, moins chiant »
    # -> lo-fi / chill hip-hop 90-93 BPM (LMS : 78), beat plus franc, peu de médiums (place pour la voix) ; entrée = retour du beat
    # après le pont calme (le pont tombe sous la fin de l'accroche). Versions 5 min Epidemic : début identique à l'original
    # (corrélation 1,00 par tranche de 10 s ; Epidemic a rogné 0 / 0,18 / 0,38 / 0,61 s au tout début).
    # Niveau : à 5,5 dB sous la voix, l'utilisateur a trouvé la musique « un peu trop forte, sur toutes » -> 8,0 (-2,5 dB).
    "MangoFizz": ("ES_Mango Fizz - Jobii - version 5min (debut intact).mp3", 83.46, dict(under_voice_db=8.0, intro=4)),             # lo-fi lumineux, 91 BPM
    "StillTrying": ("ES_Still Trying - Dylan Sitts - version 5min (debut intact).mp3", 71.55, dict(under_voice_db=8.0, intro=4)),    # old school posé, 92 BPM
    "LofiOnTheBass": ("ES_Lofi on the Bass - Daniel Fridell - version 5min (debut intact).mp3", 85.31, dict(under_voice_db=8.0, intro=4)),   # lo-fi basse ronde, 90 BPM
    "Facts": ("ES_Facts - Dyalla - version 5min (debut intact).mp3", 72.92, dict(under_voice_db=8.0, intro=4)),                     # lo-fi à caisse claire sèche, 93 BPM — retenue un temps
    # 2026-10-21, nouveau retour : « plutôt une musique éducative, de vidéo qui donne de la valeur, que du chill » -> musiques
    # d'explication : pulsations régulières, beat électro léger, humeur hopeful / réflexion, très peu de médiums (voix libre).
    # Entrée = retour du rythme après le pont ; versions 5 min Epidemic (début identique, Epidemic a rogné 0,29 / 0 / 0,44 s).
    "SolvingIt": ("ES_Solving It - Frank Jonsson - version 5min (debut intact).mp3", 83.30, dict(under_voice_db=8.0, intro=4)),           # électro ambient à pulsation, 95 BPM
    "SafeMomentum": ("ES_Safe Momentum - Imprismed - version 5min (debut intact).mp3", 80.72, dict(under_voice_db=8.0, intro=4)),         # ambient qui avance, 112 BPM
    "ColoredSpirals": ("ES_Colored Spirals - David Celeste - version 5min (debut intact).mp3", 81.50, dict(under_voice_db=8.0, intro=4)),  # pulsations « documentaire », montée
    "Coastline": ("ES_Coastline - Hara Noda.mp3", 88.45, dict(under_voice_db=8.0, intro=4)),                                              # corporate nu jazz (4 min 41, pas d'édit)
}
CAT.update({
    # 2026-10-21, 3e retour : les « éducatives » faisaient « enfantin » ; ce qu'il veut = la musique des vidéos de valeur TikTok,
    # du style de la musique de référence retrouvée par Shazam pour Diagonales : « Feeling Blue » (Echo Sax) de Caleb Arredondo.
    # A = Feeling Blue elle-même (HORS Epidemic : licence à voir, cf. client Rayan/diag renov /kit_diag/musique.py) ; B-D = les 3 morceaux Epidemic
    # au timbre le plus proche (saxo jazzy sur beat posé ; similarité de timbre 0,59-0,65, les essais précédents ≤ 0,58).
    # Feeling Blue : boucle de 3 min rallongée à 5 min 13 en raccordant le retour du beat de 174,6 s sur celui de 70,05 s
    # (cycles équivalents, corrélation 0,84 ; niveau à la jonction identique à l'original). Saxo dans la voix -> 8,5 dB sous la voix.
    "FeelingBlue": ("REF_Feeling Blue (Echo Sax, boucle 5 min) - Caleb Arredondo.wav", 70.05, dict(under_voice_db=14.0, intro=4)),  # RETENUE ; 8,5 puis 11 « encore un peu fort » -> 14
    "RiseInLight": ("ES_Rise in Light - Daniel Fridell.mp3", 120.04, dict(under_voice_db=8.5, intro=4)),                             # saxo + beat, même tempo
    "BreatheAndBegin": ("ES_Breathe and Begin - Daniel Fridell.mp3", 58.72, dict(under_voice_db=8.5, intro=4)),                      # saxo jazzy posé
    "QuietlyBecoming": ("ES_Quietly Becoming - Sven Andersson.mp3", 60.47, dict(under_voice_db=8.5, intro=4)),                       # saxo, plus lumineux
})
COOL = {"A": "MangoFizz", "B": "StillTrying", "C": "LofiOnTheBass", "D": "Facts"}
EDU = {"A": "SolvingIt", "B": "SafeMomentum", "C": "ColoredSpirals", "D": "Coastline"}     # jugées « enfantines » : écartées
TIKTOK = {"A": "FeelingBlue", "B": "RiseInLight", "C": "BreatheAndBegin", "D": "QuietlyBecoming"}
RETENUE = {"A": "FeelingBlue"}   # 2026-10-21 : l'utilisateur garde Feeling Blue pour les 7 vidéos (TIKTOK = les 4 essais)
_len = {}


def length(f):
    if f not in _len:
        _len[f] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", M(f)],
                                       capture_output=True, text=True).stdout)
    return _len[f]


def version(name, drop, dur, end, avant_muet=False):
    f, entry, k = CAT[name]; L = length(f); start = entry - drop
    if (start < 0 and not avant_muet) or start + dur > L - 0.5:     # avant_muet : réaction, musique coupée avant le temps fort (silence devant)
        raise SystemExit(f"musique {name} : ne couvre pas la vidéo ({dur:.0f} s, temps fort à {drop:.1f} s ; morceau {L:.0f} s, entrée {entry} s)")
    d = dict(track=M(f), start=round(start, 3), under_voice_db=k["under_voice_db"], boost=list(end) + [(0.0, max(0.0, drop - 0.7), k["intro"])])
    if k.get("cut"): d["breaks"] = [(drop - k["cut"], drop)]          # silence d'1 s avant l'impact (Winning, comme validé)
    if k.get("duck"): d["duck_db"] = k["duck"]                         # musique plus baissée pendant qu'il parle, pleine dans les pauses (Winning : sa 808)
    if k.get("aigus"): d["aigus_sous_voix_db"] = k["aigus"]; d["aigus_fc"] = k.get("aigus_fc", 1200)   # aigus baissés sous la parole (Winning, 09/11)
    return d


def versions(drop, dur, end, choix=RETENUE, avant_muet=False):
    """RETENUE (2026-10-21) : musiques de vidéo de valeur TikTok (TIKTOK : A Feeling Blue · B Rise in Light · C Breathe and Begin ·
       D Quietly Becoming) ; choix=EDU : A Solving It · B Safe Momentum · C Colored Spirals · D Coastline (jugées enfantines) ;
       choix=COOL redonne les 4 essais « à la cool » (A Mango Fizz · B Still Trying ·
       C Lofi on the Bass · D Facts). (Avant : A Last Minute Study · B Pink Clouds · C Winning · D Exile — trop plates / trop sombres.)"""
    return {f"{l}_{n}": version(n, drop, dur, end, avant_muet) for l, n in choix.items()}
