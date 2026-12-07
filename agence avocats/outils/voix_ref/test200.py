from banc2 import *
base=open(f"{J}/voix_chaine.txt").read()
ch="".join(l.strip() for l in base.splitlines() if l.strip() and not l.startswith("#"))
ch=ch.split(",loudnorm")[0]
for nom,x in [("commune v3 actuelle",None),("200 Hz -1",-1),("200 Hz -2",-2),("200 Hz -3",-3)]:
    c=ch if x is None else ch.replace("entry(160,0.5);","entry(160,0.5);entry(200,%s);"%x)
    print("---",nom); evalue(c,verbose=True)
