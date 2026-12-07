#!/usr/bin/env python3
"""Cartes des clients (carte « carte » de motion.js) à partir des contours officiels simplifiés des départements
   (geo/departements.geojson, france-geojson de G. David, données IGN / Etalab) -> <client>/img/zone.svg + zone_pts.json
   (zone.svg : 3 groupes — contexte, zone desservie, vide — comme la carte de Paris de Diagonales ; zone_pts : lieux -> x, y).
   Projection plate corrigée de la latitude (exacte à l'échelle d'une région). Lieux : communes des chantiers fournis
   (noms des fichiers du Drive), jamais un nom de client.
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/geo/cartes.py" """
import json, math, os
G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "departements.geojson")))["features"]
R = "client Rayan"


def build(client, zone, ctx, lieux, k=1000.0):
    feats = [f for f in G if f["properties"]["code"] in set(zone) | set(ctx)]
    lat0 = sum(c[1] for f in feats if f["properties"]["code"] in zone for c in coords(f)) / max(1, sum(1 for f in feats if f["properties"]["code"] in zone for _ in coords(f)))
    cl = math.cos(math.radians(lat0))
    P = lambda lon, lat: (round(lon * k * cl, 1), round(-lat * k, 1))
    allp = [P(*c) for f in feats for c in coords(f)]
    x0, y0 = min(p[0] for p in allp), min(p[1] for p in allp)
    Q = lambda lon, lat: (round(P(lon, lat)[0] - x0, 1), round(P(lon, lat)[1] - y0, 1))
    def path(f):
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        return "".join("M" + " L".join(f"{Q(*c)[0]} {Q(*c)[1]}" for c in ring) + "Z" for poly in polys for ring in poly[:1])
    w = max(p[0] for p in allp) - x0; h = max(p[1] for p in allp) - y0
    g_ctx = "".join(f'<path d="{path(f)}"/>' for f in feats if f["properties"]["code"] in ctx)
    g_zone = "".join(f'<path d="{path(f)}"/>' for f in feats if f["properties"]["code"] in zone)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}"><g class="ctx">{g_ctx}</g><g class="zone">{g_zone}</g><g class="x"></g></svg>'
    os.makedirs(f"{R}/{client}/img", exist_ok=True)
    open(f"{R}/{client}/img/zone.svg", "w").write(svg)
    json.dump({n: Q(lon, lat) for n, (lat, lon) in lieux.items()}, open(f"{R}/{client}/img/zone_pts.json", "w"), ensure_ascii=False, indent=1)
    print(client, f"viewBox 0 0 {w:.0f} {h:.0f}", {n: Q(lon, lat) for n, (lat, lon) in lieux.items()})


def coords(f):
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [c for poly in polys for c in poly[0]]


# Maisons de Demain : les Bouches-du-Rhône et leurs voisins ; communes des chantiers (noms des fichiers du Drive)
build("Maison de demain ", ["13"], ["30", "84", "83", "04"], {
    "eguilles": (43.5686, 5.3561), "marignane": (43.4161, 5.2147), "istres": (43.5151, 4.9895), "fos": (43.4378, 4.9447),
    "sausset": (43.3314, 5.1047), "boucbelair": (43.4522, 5.4139), "marseille": (43.2965, 5.3698), "venelles": (43.5986, 5.4836),
    "sanary": (43.1192, 5.8009)})
# T&T : l'Occitanie (13 départements) dans la France métropolitaine
OCC = ["09", "11", "12", "30", "31", "32", "34", "46", "48", "65", "66", "81", "82"]
build("T&T", OCC, [f["properties"]["code"] for f in G if f["properties"]["code"] not in OCC], {"lacaune": (43.7008, 2.6928)}, k=180.0)
