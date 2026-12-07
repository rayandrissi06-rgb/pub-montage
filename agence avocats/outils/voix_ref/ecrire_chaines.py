import numpy as np, json, glob, os, shutil, sys
from lib import *
A=J
ENTETE="""# Chaîne de la voix des pubs ScaleLabs (lue par kit/bake_voice.py ; lignes collées bout à bout, # = commentaire).
# 2026-11-14 (v3), retour de l'utilisateur : la voix « encore bizarre » après la correction du 05/11 ; l'autre monteur « a réussi à
# faire un truc où ça se voit pas du tout ». Mesuré sur SA voix isolée (musique Le Monde soustraite des réfs Pub5 / Pub7, alignées
# syllabe par syllabe sur le micro brut, notre voix accélérée comme la sienne) : même micro, PAS de débruiteur ni d'IA ; il accélère
# tout ×1,09 (hauteur gardée) ; son égaliseur ≈ le nôtre ; la vraie différence = la DYNAMIQUE : sa voix est très égale (syllabe
# médiane 4,4 dB sous les fortes, contre 8,0 chez nous ; fins de mots et consonnes douces +3 à +5 dB) alors que notre compresseur
# 4:1 rapide (seuil -24 dB, relâche 90 ms) écrasait les voyelles en laissant le reste en retrait = voix « pompée ».
# -> compresseur doux et continu (seuil -45 dB, ratio 5, attaque 8 ms, relâche 450 ms, genou 6 dB), grave +2 dB à 100 Hz (au lieu
# de +7) et -2 dB à 200 Hz (fondamentale de sa voix : les 13 pubs avaient encore +2,8 dB de grave sur les voyelles par rapport à SA
# voix ; banc : grave des voyelles à 0,0 dB de la réf), aigus -3 dB. Banc d'essai (écart à sa voix, plus bas = mieux) : 6,45 -> 1,12 ; voyelles à ±0,3 dB dans toutes les bandes ; dynamique
# 5,2 / 14,1 dB (réf 4,4 / 14,1). Outils de mesure : outils/voix_ref/ (voix isolée de la réf, banc, timbre par pub). Chaîne du 05/11 gardée : voix_chaine_2026-11-05.txt.
"""
def chaine(c):
    g,bm,pr,ai,air=c
    eq=(f"entry(0,0);entry(55,0);entry(100,{2+g:.1f});entry(160,{0.5+g:.1f});entry(200,{-2+g:.1f});entry(250,{-1.4+bm:.1f});entry(400,{-0.3+bm:.1f});entry(630,{-1.1+bm/2:.1f});"
        f"entry(1000,0);entry(1600,{0.7+pr/3:.1f});entry(2500,{2.2+pr:.1f});entry(4000,{1.4+pr:.1f});entry(6300,{0.9+ai:.1f});entry(10000,{1.6+(ai+air)/2:.1f});entry(14000,{1.4+air:.1f});entry(20000,0)")
    return ("highpass=f=55,\nfirequalizer=gain_entry='"+eq+"',\ndeesser=i=0.6:m=0.6:f=0.5,\n"
            "acompressor=threshold=-45dB:ratio=5:attack=8:release=450:knee=6:makeup=4dB,\n"
            "loudnorm=I=-15.5:TP=-1.5:LRA=5:linear=true,\nalimiter=limit=0.84:attack=3:release=60:level=disabled\n")
if __name__=="__main__":
    from derive import prof, REFZ, BANDS
    r0,_=prof(REFZ)
    ecrire="--ecrire" in sys.argv
    if ecrire:
        if not os.path.exists(f"{A}/voix_chaine_2026-11-05.txt"): shutil.copy2(f"{A}/voix_chaine.txt", f"{A}/voix_chaine_2026-11-05.txt")
        open(f"{A}/voix_chaine.txt","w").write(ENTETE+chaine((0,0,0,0,0)))
    for V in sorted(glob.glob(f"{A}/videos/s*_*/edl.json")):
        D=os.path.dirname(V); n=os.path.basename(D)
        e=json.load(open(V)); p,_=prof([(s["in"],s["frames"]/e["fps"]) for s in e["segments"]]); d=p-r0
        c=[0 if abs(x)<=1 else float(np.clip(-0.75*x,-lim,lim)) for x,lim in zip(d[[0,1,3,4,5]],[3,3,3,3,2])]
        print(f"{n:34s} correction grave {c[0]:+.1f} bas-méd {c[1]:+.1f} présence {c[2]:+.1f} aigus {c[3]:+.1f} air {c[4]:+.1f}")
        if ecrire:
            f=f"{D}/voix_chaine.txt"
            if os.path.exists(f) and not os.path.exists(f"{D}/voix_chaine_2026-11-05.txt"): shutil.copy2(f, f"{D}/voix_chaine_2026-11-05.txt")
            if any(c):
                open(f,"w").write(f"# Pub {n} : chaîne commune (../../voix_chaine.txt, v3 du 2026-11-14) + correction du micro à ce moment de la session\n"
                    f"# (timbre brut des voyelles comparé à la zone de calage, scripts 5 et 7 : {' '.join(f'{b[0]} {x:+.1f}' for b,x in zip(BANDS,d))} dB ;\n"
                    f"# correction = 75 % de l'écart au-delà de 1 dB, plafonnée à ±3 dB, ±2 dB au-dessus de 10 kHz : souffle du micro). Recopier les changements de la chaîne commune ici.\n"+chaine(c))
            elif os.path.exists(f): os.remove(f)
