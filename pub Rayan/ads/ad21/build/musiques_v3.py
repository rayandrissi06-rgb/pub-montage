# Musiques de la pub 21 (immobilier) — calées avec kit/music_fit.py sur le temps fort (DROP). Aigus baissés de 4 dB pendant la parole.
# Fin : musique pleine jusqu'à 0,4 s après le dernier mot, extinction courte en cosinus.
FADE = 47.36 + 0.4
VERSIONS = {
    "A_movingup": dict(track=M("ES_Moving Up - Origo.mp3"), start=37.10 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "B_greenaventurine": dict(track=M("ES_Green Aventurine - Sarah, the Illstrumentalist.mp3"), start=50.80 - DROP, under_voice_db=13.5, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "C_tidalwaves": dict(track=M("ES_Tidal Waves - Auxjack.mp3"), start=10.95 - DROP, under_voice_db=12.0, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000, breaks=[(DROP - 1.0, DROP)]),
}
