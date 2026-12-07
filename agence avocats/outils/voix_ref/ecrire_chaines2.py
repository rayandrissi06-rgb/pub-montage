import json, os
from lib import J
from ecrire_chaines import chaine, ENTETE
BANDS=["grave","bas-méd","médium","présence","aigus","air"]
C=json.load(open("corrections_voyelles.json"))
open(f"{J}/voix_chaine.txt","w").write(ENTETE+chaine((0,0,0,0,0)))
for n,(d,c) in sorted(C.items()):
    D=f"{J}/videos/{n}"; f=f"{D}/voix_chaine.txt"
    if any(c):
        open(f,"w").write(f"# Pub {n} : chaîne commune (../../voix_chaine.txt, v3 du 2026-11-14) + correction du micro à ce moment de la session\n"
            f"# (timbre brut des VOYELLES — trames fortes sans sifflante — comparé à la zone de calage, scripts 5 et 7 : {' '.join(f'{b} {x:+.1f}' for b,x in zip(BANDS,d))} dB ;\n"
            f"# correction = 75 % de l'écart au-delà de 1 dB, plafonnée : +3 dB (+2 au-dessus de 10 kHz : souffle du micro), -3,5 dB dans le grave, -4,5 dB dans les aigus). Recopier les changements de la chaîne commune ici.\n"+chaine(c))
        print(n, "->", " ".join(f"{x:+.1f}" for x in c))
    elif os.path.exists(f): os.remove(f); print(n, "-> chaîne commune")
    else: print(n, "-> chaîne commune")
