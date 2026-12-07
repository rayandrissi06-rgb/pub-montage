# Musiques de la pub 11 (lues par plan.py) — réglées avec kit/music_fit.py ; la rythmique entre sur « 400 euros » (DROP)
# Critère pubs 03+ : ≥ 16,5 dB sous la voix en moyenne pendant la parole, pics ≥ 12,5 dB dessous.
VERSIONS = {
    "A_oedokoh": dict(track=M("ES_Oedo Koh - Sulu.mp3"), start=83.35 - DROP, under_voice_db=13.5, boost=END),                       # lo-fi piano, joyeux et posé
    "B_igotsomethinginmyeye": dict(track=M("ES_I Got Something in My Eye (Instrumental Version) - Ira Moon.mp3"), start=77.60 - DROP, under_voice_db=13.0, boost=END),   # pop douce, style Reels
    "C_april": dict(track=M("ES_April - Jakob Ahlbom.mp3"), start=61.20 - DROP, under_voice_db=12.0, boost=END),                     # piano rapide néo-classique, sans batterie
}
