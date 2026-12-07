#!/usr/bin/env python3
"""Une fois : entoure chaque numéro de mot d'un plan.py BT (écrit sur le texte prévu) de o(…) = choix.recale (voix enregistrée).
   Numéros visés : 1er argument de P.b / P.c, arguments de P.said, de t / tw / P.t / P.e, éléments de big= / box=, deux premiers
   nombres de chaque triplet de P.rows, i= des dict de seq=. Insertion au texte (commentaires gardés), décalages en octets (ast).
   usage : work/.venv/bin/python "client Rayan/BT services/outils/recale_plans.py" <plan.py> …"""
import ast, sys
def cible(n): return isinstance(n, ast.Constant) and type(n.value) is int
for path in sys.argv[1:]:
    src = open(path, encoding="utf-8").read()
    if "o(" in src and "recale(" in src: print("déjà recalé :", path); continue
    tree = ast.parse(src); nodes = []
    for c in ast.walk(tree):
        if not isinstance(c, ast.Call): continue
        f = c.func; name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
        if name in ("b", "c") and isinstance(f, ast.Attribute) and c.args: nodes.append(c.args[0])
        if name == "said": nodes += c.args[:2]
        if name in ("t", "tw", "e") and c.args: nodes.append(c.args[0])
        if name == "rows":
            for a in c.args:
                if isinstance(a, ast.Tuple): nodes += a.elts[:2]
        for kw in c.keywords:
            if kw.arg in ("big", "box") and isinstance(kw.value, ast.Set): nodes += kw.value.elts
            if kw.arg == "seq" and isinstance(kw.value, ast.List):
                for d in kw.value.elts:
                    if isinstance(d, ast.Call): nodes += [k.value for k in d.keywords if k.arg == "i"]
    nodes = [n for n in nodes if cible(n)]
    lines = [l.encode("utf-8") for l in src.split("\n")]
    for n in sorted({(n.lineno, n.col_offset, n.end_col_offset) for n in nodes}, reverse=True):
        ln, a, b = n; L = lines[ln - 1]; lines[ln - 1] = L[:a] + b"o(" + L[a:b] + b")" + L[b:]
    open(path, "w", encoding="utf-8").write("\n".join(l.decode("utf-8") for l in lines))
    print(f"{path} : {len(set((n.lineno, n.col_offset) for n in nodes))} numéros recalés")
