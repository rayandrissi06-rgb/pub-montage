# Musiques de la pub 18 (webinaire, script 1) — calées avec kit/music_fit.py ; le temps fort tombe sur « Samedi à 18h » (DROP).
# Le script 1 demandait « pas de musique » : version D sans musique (voix + bruitages). Aigus de la musique baissés de 4 dB pendant la
# parole (consonnes claires). Fin : musique pleine jusqu'à 0,4 s après le dernier mot, extinction courte en cosinus.
FADE = min(te(len(c.words) - 1) + 0.4, c.dur - 0.3)   # vrai bout du dernier mot (coupes_regard, 20/11) + 0,4 s
VERSIONS = {
    "A_exile": dict(track=M("ES_Exile - Henry Miles.mp3"), start=41.40 - DROP, under_voice_db=12.0, boost=END, fade_from=FADE, fade_in=0.06,
                    aigus_sous_voix_db=4, aigus_fc=1000),
    "B_bloodmoney": dict(track=M("ES_Blood Money - Hampus Naeselius.mp3"), start=66.70 - DROP, under_voice_db=12.5, boost=END, fade_from=FADE,
                         fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "C_signaltonoise": dict(track=M("ES_Signal to Noise - Hampus Naeselius.mp3"), start=105.15 - DROP, under_voice_db=11.5, boost=END,
                            fade_from=FADE, fade_in=0.06, aigus_sous_voix_db=4, aigus_fc=1000),
    "D_sansmusique": dict(track=None),
}
