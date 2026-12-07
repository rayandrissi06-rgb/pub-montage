# Musiques de la pub 16 — réglées avec kit/music_fit.py ; la rythmique entre sur « PLUS D'UNE TRENTAINE » (DROP, la preuve).
# Fin : musique pleine jusqu'à 0,4 s après le dernier mot, puis extinction courte en cosinus (règle « pas de fondu sonore moche »).
FADE = te(len(c.words) - 1) + 0.4
VERSIONS = {
    "A_taintedtuesday": dict(track=M("ES_Tainted Tuesday - Matt Large.mp3"), start=183.70 - DROP, under_voice_db=13.0, boost=END, fade_from=FADE, fade_in=0.06),
    "B_sparkles": dict(track=M("ES_Sparkles - Sulu.mp3"), start=111.75 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06),
    "C_milk": dict(track=M("ES_Milk - Dyalla.mp3"), start=115.95 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06),
}
