"""python marche.py <house> … : a man (0.6 m wide, 1.75 m tall) walks on what stops people: from outside through every true door, into every room, up the stairs. Says what he cannot reach."""
import json, sys, math, numpy as np, bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
S = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/sortie/"
def essai(nom, q=.14):
    j = json.load(open(S + nom + ".json")); b = np.fromfile(S + nom + ".bin", np.uint8); a = j["assets"][nom]; c = a["col"]; V = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3).astype(float); T = V.reshape(-1, 3, 3); T = T[np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) > 1e-6]
    x0, y0, x1, y1 = a["pied"]; g = 30.; sol = np.array([[(-g, -g, -.02), (g, -g, -.02), (g, g, -.02)], [(-g, -g, -.02), (g, g, -.02), (-g, g, -.02)]]); dedans = lambda x, y: x0 + .3 < x < x1 - .3 and y0 + .3 < y < y1 - .3
    n = len(T); H = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); H /= np.linalg.norm(H, axis=1, keepdims=True); plat = np.abs(H[:, 2]) > .55; mk = lambda A: BVHTree.FromPolygons(A.reshape(-1, 3).tolist(), np.arange(len(A) * 3).reshape(-1, 3).tolist(), all_triangles=True); murs = mk(T[~plat]); sols = mk(np.concatenate([T[plat], sol])); dn = Vector((0, 0, -1)); memo = {}
    def pied(x, y, z):                                       # the ground under him, a step of 42 cm at most
        h = sols.ray_cast(Vector((x, y, z + .45)), dn, 1.1)[0]; return None if h is None else h.z
    def libre(x, y, z):
        if any(murs.find_nearest(Vector((x, y, z + k)), .285)[0] is not None for k in (.50, .8, 1.1, 1.45)): return False
        return sols.ray_cast(Vector((x, y, z + .5)), Vector((0, 0, 1)), 1.25)[0] is None
    if not a.get("battants"): a["battants"] = [dict(d=[x, y], v=v, z=z) for x, y, v, z in a.get("entrees", [])]
    vu = {}; pile = []
    for d in a.get("battants", []):
        n_ = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[d["v"]]; pile.append((d["d"][0] + n_[0] * 5.5, d["d"][1] + n_[1] * 5.5, 0., d["d"], d["v"])); break
    if not pile: return print("FERMEE", nom)
    X, Y = pile[0][:2]; I = lambda x, y, z: (round((x - X) / q), round((y - Y) / q), round(z / .35)); st = [(X, Y, -.02)]; vu[I(*st[0])] = st[0]; lim = (x0 - 7, y0 - 7, x1 + 7, y1 + 7)
    while st:
        x, y, z = st.pop()
        for dx, dy in ((q, 0), (-q, 0), (0, q), (0, -q)):
            u, v = x + dx, y + dy
            if not (lim[0] < u < lim[2] and lim[1] < v < lim[3]): continue
            h = pied(u, v, z)
            if h is None or h - z > .43 or z - h > .6: continue
            k = I(u, v, h)
            if k in vu or not libre(u, v, h): continue
            vu[k] = (u, v, h); st.append((u, v, h))
    P = np.array(list(vu.values())); bad = []
    for d in {tuple(d["d"]) + (d["v"], d["z"]) for d in a["battants"]}:
        n_ = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[d[2]]
        for s, w in ((.9, "in front of"), (-.9, "behind")):
            p = np.array([d[0] + n_[0] * s, d[1] + n_[1] * s]); e = np.hypot(P[:, 0] - p[0], P[:, 1] - p[1]); 
            if not ((e < .4) & (np.abs(P[:, 2] - d[3]) < .8)).any(): bad.append(f"{w} door {d[2]} {d[0]:.1f},{d[1]:.1f}")
    zs = sorted({round(s[2], 2) for s in j["butin"].get(nom, [])}); n = {}
    for x, y, z in j["butin"].get(nom, []): ok = ((np.hypot(P[:, 0] - x, P[:, 1] - y) < .35) & (np.abs(P[:, 2] - z) < .3)).any(); n.setdefault(round(z, 2), [0, 0])[0 if ok else 1] += 1
    print("MARCHE", nom, "places reached / not, floor by floor:", {k: tuple(v) for k, v in n.items()}, "BAD: " + "; ".join(bad) if bad else "all doors walked through")
for n in sys.argv[1:]: essai(n)
