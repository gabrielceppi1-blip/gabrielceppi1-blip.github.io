"""Rays at the height of a man, from 6 m away towards each front: every one must stop on the wall (or on a step, a post, a pile of wood), except through a true door."""
import json, sys, numpy as np, bpy
from mathutils.bvhtree import BVHTree
S = "/tmp/claude-0/s/676820219990/scratchpad/v22/pret/"
for k in range(1, 11):
    n = f"maison_kit_{k:02d}"; j = json.load(open(S + n + ".json")); b = np.fromfile(S + n + ".bin", np.uint8); a = j["assets"][n]; c = a["col"]; V = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3); T = BVHTree.FromPolygons(V.tolist(), np.arange(len(V)).reshape(-1, 3).tolist(), all_triangles=True)
    x0, y0, x1, y1 = a["pied"]; near = [p for p in a["parts"]["near"]]; bad = {}; thru = {}; tot = 0
    for side, d, L in (("s", (0, 1, 0), (x0, x1)), ("n", (0, -1, 0), (x0, x1)), ("w", (1, 0, 0), (y0, y1)), ("e", (-1, 0, 0), (y0, y1))):
        for t in np.arange(L[0] + .06, L[1] - .04, .11):
            for z in (.75, 1.2, 1.7, 2.4, 3.6):
                w = dict(s=y0, n=y1, w=x0, e=x1)[side]; o = (t, w - d[1] * 6, z) if side in "sn" else (w - d[0] * 6, t, z); r = T.ray_cast(o, d, 40)[3]; tot += 1; e = None if r is None else r - 6
                if e is None or e > .30: thru.setdefault((side, z), []).append(round(float(t), 1))
                elif e < -.2: bad.setdefault((side, z), []).append((round(float(t), 1), round(e, 2)))
    f = lambda D: {f"{k[0]} {k[1]}": f"{len(v)} ({v[0]} … {v[-1]})" for k, v in D.items()}
    print(n, tot, "rays | through the wall:", f(thru), "| stopped before it:", f(bad))
