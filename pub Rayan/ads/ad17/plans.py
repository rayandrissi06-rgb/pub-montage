#!/usr/bin/env python3
"""Plans (cadres) de la pub 17, posés APRÈS le resserrage et les fins de mots, calculés sur les mots (words.json). Bureau du 06/11 :
   zooms LARGES (0,62 plein cadre … 0,9 serré pour « Eh bien non ! »). 0017 (liste lue) et 0019 (devis de rénovation, recadré sur le
   total) = plans d'écran."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad17"
e = json.load(open(f"{A}/edl.json")); W = json.load(open(f"{A}/words.json"))
F = lambda s: round(s * 30); f = lambda i: F(W[i]["s"]) - 1
sys.path.insert(0, "pub Rayan/outils"); import groupes as G
b = G.bornes(e)                                                   # morceaux d'ORIGINE (07/11 : blancs resserrés -> S7, S7', S7''…)
S17 = next(s for s in e["segments"] if "_0017_" in s["src"]); S19 = next(s for s in e["segments"] if "_0019_" in s["src"])
SH = [("cam", 0, b[1], 0.66),                                          # Bonjour, je m'appelle Rayan et j'ai fondé Signé BTP.
      ("cam", b[1], f(20), 0.78), ("cam", f(20), b[2], 0.64),          # Laissez-moi vous montrer… / et vous allez voir…
      ("broll", b[2], b[3], dict(src=S17["src"], **{"in": S17["in"]})),  # la liste des demandes (Rayan la lit)
      ("cam", b[3], b[4], 0.66), ("cam", b[4], b[5], 0.78),            # Et là, vous allez peut-être me dire : / « C'est bien Rayan… »
      ("cam", b[5], b[6], 0.92),                                       # Eh bien non !
      ("broll", b[6], b[7], dict(src=S19["src"], **{"in": S19["in"]}, broll_crop=[0, 761, 1300, 2311])),   # le devis de rénovation
      ("cam", b[7], b[8], 0.74), ("cam", b[8], b[9], 0.64),            # Et ce n'est pas un hasard. / Le mot Signé…
      ("cam", b[9], b[10], 0.7), ("cam", b[10], b[11], 0.7),                                     # (carte parcours) accompagner nos partenaires… signature de leur devis
      ("cam", b[11], b[12], 0.72),                                     # Parce qu'au fond… 50 contacts…
      ("cam", b[12], b[13], 0.66), ("cam", b[13], b[14], 0.66), ("cam", b[14], b[15], 0.66),                                     # (carte flux) Notre objectif… opportunités commerciales
      ("cam", b[15], b[16], 0.74), ("cam", b[16], b[17], 0.64),        # Alors si vous souhaitez comprendre… / comment nous accompagnons…
      ("cam", b[17], b[18], 0.62), ("cam", b[18], b[19], 0.62)]         # remplissez le formulaire… / Je vous appellerai personnellement…
SH = G.decouper(SH, e)                                             # coupes internes : cadre alterné / bouts d'écran recalés
assert SH[-1][2] == b[-1], (SH[-1], b[-1])
bc = G.coupes(e)
for typ, f0, f1, z in SH:
    assert f0 < f1, (typ, f0, f1)
    assert not any(f0 < x < f1 for x in bc), f"le plan {f0}-{f1} chevauche une coupe {bc}"
e["shots"] = [dict(type="cam", f=[f0, f1], zoom=z) if typ == "cam" else dict(type="broll", f=[f0, f1], **z) for typ, f0, f1, z in SH]
if e.get("gel_fin"): e["shots"][-1]["gel"] = e["gel_fin"]          # fin tenue : dernière image figée (voir pub Rayan/outils/fin_tenue.py)
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap"); e["timemap"] = [[0.0, b[-1] / 30, 0.0]]
e["cut_eps"] = 0.004
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(SH), "plans ; durée", b[-1] / 30)
