"""python poser26.py : writes pose_lieux.json, place and turn of each piece on the valley, with the old things that stand in its way (kind and number in placements_2.json)"""
import json, os, math, numpy as np
from controle26 import P2, terrain, lit, ICI
from places import O, NO
F = [dict(neuf="navire_quai", x=184., y=-310.9, z=0., tour=-90, lieu="PORT-MÉRAL, second quai (l'ancien cargo reste devant)"), dict(neuf="chantier_1", x=278.91, y=148.16, z=31.2, tour=69.4, lieu="au-dessus de la carrière", remplace=["chantier", 0]), dict(neuf="chantier_2", x=247., y=-62., z=13.83, tour=-152.8, lieu="entre l'aciérie et Clervallon, sous la grue basse", remplace=["chantier", 1]), dict(neuf="chantier_3", x=-192., y=-32., z=14.32, tour=60, lieu="route des TROIS-GRANGES", aplanir=dict(demi=[13.4, 8.6], fondu=5)), dict(neuf="mat_radio", x=226.5, y=332.1, z=111., tour=0, lieu="RADAR DU GRAND-DUC", remplace=["antenne", 0]), dict(neuf="barrage_malrive", x=-234., y=235., z=31.4, tour=38.5, lieu="BARRAGE DE MALRIVE", remplace=["digue", 0], oter_aussi=[["lampadaire", 11]])]
GARDE = ("digue", "quai", "jetee", "mat_route", "lampadaire", "sapin", "arbre", "rocher", "buisson", "voie", "perron", "marches", "grue_quai", "cargo", "gare_haute", "poste_radar", "grue_basse", "auto", "break", "fourgon", "camion", "caisse_armee")
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ARB = [(k, i, q) for k, L in P2["inst"].items() if k.startswith(("sapin", "arbre", "rocher", "buisson", "bois_mort")) for i, q in enumerate(L)]
for p in F:
    j, a, T, D = lit(p["neuf"]); c, s = math.cos(math.radians(p["tour"])), math.sin(math.radians(p["tour"])); p.update(echelle=1, teinte=0); bv = BVHTree.FromPolygons(D.reshape(-1, 3).tolist(), np.arange(len(D) * 3).reshape(-1, 3).tolist(), all_triangles=True); loc = lambda x, y, z: ((x - p["x"]) * c + (y - p["y"]) * s, -(x - p["x"]) * s + (y - p["y"]) * c, z - p["z"]); hit = {}
    x0, y0, x1, y1 = a["pied"] if p["neuf"] != "navire_quai" else (-12., -34, 9.4, 34); q = O - (p["x"], p["y"]); U, V = q @ (c, s), q @ (-s, c); M = (U > x0 - .2) & (U < x1 + .2) & (V > y0 - .2) & (V < y1 + .2)
    for n in sorted(set(NO[M])):
        k, i = n.split("#"); i = int(i); e = P2["inst"][k][i]
        if [k, i] == p.get("remplace"): continue
        if p["neuf"] in ("navire_quai", "barrage_malrive"):         # wide frames: only what truly touches the drawing
            pts = O[NO == n]; t = min((bv.find_nearest(Vector(loc(x, y, e[2] + h)))[3] for x, y in pts for h in (.3, 1., 1.6)))
            if t > .35: continue
        hit[n] = k
    p["oter"] = p.pop("oter_aussi", []) + [[k, int(n.split("#")[1])] for n, k in hit.items() if not k.startswith(GARDE)]; p["a_regarder"] = [[k, int(n.split("#")[1])] for n, k in hit.items() if k.startswith(GARDE)]; g = lambda e: loc(e[0], e[1], e[2]); p["arbres_a_oter"] = [[k, i] for k, i, e in ARB if (lambda l: x0 - .6 < l[0] < x1 + .6 and y0 - .6 < l[1] < y1 + .6 and (p["neuf"] not in ("barrage_malrive", "navire_quai") or bv.find_nearest(Vector((l[0], l[1], l[2] + 1.)))[3] < .8))(g(e))]
    print(p["neuf"], "take away", p["oter"], "look at", p["a_regarder"], "trees and rocks", len(p["arbres_a_oter"]))
open(ICI + "/pose_lieux.json", "w").write('{"pieces":[\n' + ",\n".join(json.dumps(q, ensure_ascii=False, separators=(",", ":")) for q in F) + "\n]}\n")
