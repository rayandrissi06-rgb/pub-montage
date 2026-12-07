# Musiques de la pub 22 (immobilier, « Éducatif ») — chill / piano, calées avec kit/music_fit.py sur le temps fort (DROP = « Et pour être
# cette agence-là »). Aigus baissés de 4 dB pendant la parole. Fin : musique pleine jusqu'à 0,4 s après le dernier mot (« agence. » finit
# à 52,55 s du montage), extinction courte en cosinus, écran tenu ~1,2 s.
FADE = min(te(len(c.words) - 1) + 0.4, c.dur - 0.3)   # vrai bout du dernier mot (coupes_regard, 20/11) + 0,4 s
VERSIONS = {
    "A_fadedinflorence": dict(track=M("ES_Faded in Florence - Guustavv.mp3"), start=11.30 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "B_distance": dict(track=M("ES_Distance - Sulu.mp3"), start=48.60 - DROP, under_voice_db=13.0, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "C_featherslice": dict(track=M("ES_Feather Slice - G Mills.mp3"), start=91.45 - DROP, under_voice_db=13.5, boost=END, fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
}
