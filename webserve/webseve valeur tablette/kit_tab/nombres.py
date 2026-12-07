"""Sous-titres : un nombre coupé en deux par Whisper (« 50 » + « 000 ») s'affichait en deux mots ; on les réunit en un seul mot
   (« 5000 » comme dans la V03 ; espace insécable à partir de 5 chiffres : « 50 000 » ; « 100 % » insécable).
   À lancer après chaque correction de words.json.  python3 kit_tab/nombres.py videos/v07_…"""
import json, re, sys
NB = " "
p = f"{sys.argv[1].rstrip('/')}/words.json"; W = json.load(open(p)); out = []
for w in W:
    w = {**w, "w": re.sub(rf"^(\d){NB}(000)", r"\1\2", w["w"]).replace(" %", NB + "%")}
    if out and re.fullmatch(r"\d{1,3}", out[-1]["w"]) and re.fullmatch(r"000\W*", w["w"]):
        sep = "" if len(out[-1]["w"]) == 1 else NB
        out[-1] = {**out[-1], "w": out[-1]["w"] + sep + w["w"], "e": w["e"]}; print("réuni :", out[-1]["w"]); continue
    out.append(w)
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
