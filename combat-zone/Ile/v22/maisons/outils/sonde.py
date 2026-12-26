import json, sys, numpy as np, bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
S = "/tmp/claude-0/s/676820219990/scratchpad/"; I = json.load(open(S + "v22/maisons/inventaire.json"))
for k, P in dict(eglise=[(0, -18), (0, -16.3), (0, -14), (0, -10), (0, -5), (0, 0), (0, 5), (0, 8), (0, 10.5), (0, 13), (5, -3), (7.5, 7), (9.9, 7), (11, 7)], chapelle=[(-2.4, -4), (-2.4, 0), (4, 0), (-7, 1)], chapelle_lierre=[(-.5, -5.6), (-.5, -3), (-.5, 3), (2.2, 4)], eglise_creuse=[(0, -18), (0, -15), (0, -10), (0, 0), (0, 10), (0, 15), (3.5, -2)]).items():
    v = I[k]; f = S + "plus21/" + v["f"]; j = json.load(open(f)); b = np.fromfile(f[:-5] + ".bin", np.uint8); c = j["assets"][k]["col"]; V = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3); T = BVHTree.FromPolygons(V.tolist(), np.arange(len(V)).reshape(-1, 3).tolist(), all_triangles=True); out = []
    for x, y in P:
        z = 40.; L = []
        while len(L) < 6:
            h = T.ray_cast(Vector((x, y, z)), Vector((0, 0, -1)), 60)[0]
            if h is None: break
            L.append(round(h.z, 2)); z = h.z - .02
        out.append((x, y, L))
    print(k, out)
