# Musiques de la pub 17 — réglées avec kit/music_fit.py ; la rythmique entre sur « Eh bien NON ! » (DROP).
# Fin : musique pleine jusqu'à 0,4 s après le dernier mot, puis extinction courte en cosinus (règle « pas de fondu sonore moche »).
FADE = te(len(c.words) - 1) + 0.4
VERSIONS = {
    "A_badderthings": dict(track=M("ES_Badder Things - Justnormal.mp3"), start=63.10 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06),
    "B_fallhascome": dict(track=M("ES_Fall Has Come - Justnormal.mp3"), start=29.65 - DROP, under_voice_db=14.0, boost=END, breaks=[(DROP - 1.0, DROP)], fade_from=FADE, fade_in=0.06),
    "C_movingup": dict(track=M("ES_Moving Up - Origo.mp3"), start=37.10 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06),
}
