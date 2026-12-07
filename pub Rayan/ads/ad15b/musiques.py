# Musiques de la pub 15 — réglées avec kit/music_fit.py ; (15 B) la rythmique entre sur « Signé ROUVRE ses portes » (DROP).
# Fin : musique pleine jusqu'à 0,4 s après le dernier mot, puis extinction courte en cosinus (règle « pas de fondu sonore moche »).
FADE = te(len(c.words) - 1) + 0.4
VERSIONS = {
    "A_greenaventurine": dict(track=M("ES_Green Aventurine - Sarah, the Illstrumentalist.mp3"), start=50.80 - DROP, under_voice_db=13.0, boost=END, fade_from=FADE, fade_in=0.06),
    "B_tidalwaves": dict(track=M("ES_Tidal Waves - Auxjack.mp3"), start=76.00 - DROP, under_voice_db=12.0, boost=END, fade_from=FADE, fade_in=0.06),
    "C_distance": dict(track=M("ES_Distance - Sulu.mp3"), start=114.40 - DROP, under_voice_db=13.0, boost=END, fade_from=FADE, fade_in=0.06),
}
