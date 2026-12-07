# Musiques de la pub 14 (lues par plan.py) — réglées avec kit/music_fit.py ; la rythmique entre sur « 32 euros » (DROP)
# (niveaux de Blue et Green Cascade relevés de 0,5 dB sous la voix pour garder les pics ≥ 12,5 dB dessous)
VERSIONS = {
    "A_facts": dict(track=M("ES_Facts - Dyalla.mp3"), start=73.55 - DROP, under_voice_db=13.0, boost=END),                                # lo-fi piano confiant, calme avant le 32 €
    "B_blue": dict(track=M("ES_Blue (Instrumental Version) - Adelyn Paik.mp3"), start=59.05 - DROP, under_voice_db=13.0, boost=END),     # pop rêveuse, lumineuse
    "C_greencascade": dict(track=M("ES_Green Cascade - Jobii.mp3"), start=91.15 - DROP, under_voice_db=13.5, boost=END),                 # lo-fi doux, très posé
}
