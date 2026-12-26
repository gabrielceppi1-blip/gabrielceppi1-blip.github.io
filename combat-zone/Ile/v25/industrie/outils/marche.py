"""python marche.py <piece> … : a man (0.6 m wide, 1.75 m tall) walks on what stops people, from outside, by steps of 14 cm: into the piece, up its stairs and catwalks. Says which places of the loot he reaches, and which stairs. Falls are allowed (nobody is trapped: from each place reached he must come back out)."""
import json, sys, math, numpy as np, bpy, os
from collections import deque
from mathutils.bvhtree import BVHTree
from mathutils import Vector
I = "/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/"
def lit(nom):
    j = json.load(open(I + "sortie/" + nom + ".json")); b = np.fromfile(I + "sortie/" + nom + ".bin", np.uint8); a = j["assets"][nom]; c = a["col"]; return j, a, b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float)
def essai(nom, q=.16, sol=0., depart=None, ecrit=True):
    j, a, T = lit(nom); T = T[np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) > 1e-6]; x0, y0, x1, y1 = a["pied"]; ta = a["taille"]; lx0, ly0, lx1, ly1 = min(x0, max(ta[0], x0 - 14)), min(y0, max(ta[1], y0 - 14)), max(x1, min(ta[3], x1 + 14)), max(y1, min(ta[4], y1 + 14)); g = 60.; terre = np.array([[(-g, -g, sol - .02), (g, -g, sol - .02), (g, g, sol - .02)], [(-g, -g, sol - .02), (g, g, sol - .02), (-g, g, sol - .02)]])
    H = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); H /= np.linalg.norm(H, axis=1, keepdims=True); plat = np.abs(H[:, 2]) > .55; mk = lambda A: BVHTree.FromPolygons(A.reshape(-1, 3).tolist(), np.arange(len(A) * 3).reshape(-1, 3).tolist(), all_triangles=True); murs = mk(T[~plat]) if (~plat).any() else None; sols = mk(np.concatenate([T[plat], terre])); dn, up = Vector((0, 0, -1)), Vector((0, 0, 1))
    def pied(x, y, z, bas=1.1): h = sols.ray_cast(Vector((x, y, z + .45)), dn, bas)[0]; return None if h is None else h.z
    def libre(x, y, z): return not (murs and any(murs.find_nearest(Vector((x, y, z + k)), .285)[0] is not None for k in (.50, .8, 1.1, 1.45))) and sols.ray_cast(Vector((x, y, z + .5)), up, 1.25)[0] is None
    m = 2.6; S0 = depart or (lx0 - 1.6, ly0 - 1.6, sol - .02); I_ = lambda x, y, z: (round((x - S0[0]) / q), round((y - S0[1]) / q), round(z / .35)); vu = {I_(*S0): S0}; st = [S0]; suc = {}
    if not libre(*S0): print(nom, "start is not free")
    while st:
        p = st.pop(); k0 = I_(*p); L = suc.setdefault(k0, [])
        for dx, dy in ((q, 0), (-q, 0), (0, q), (0, -q)):
            u, v = p[0] + dx, p[1] + dy
            if not (lx0 - m < u < lx1 + m and ly0 - m < v < ly1 + m): continue
            h = pied(u, v, p[2])
            if h is None:                                    # a fall
                h = pied(u, v, p[2], 14.)
                if h is None or not libre(u, v, h) : continue
            if h - p[2] > .43: continue
            k = I_(u, v, h)
            if k in vu: L.append(k); continue
            if not libre(u, v, h): continue
            vu[k] = (u, v, h); L.append(k); st.append((u, v, h))
    # nobody is trapped: walk the graph backwards from the start
    inv = {}; [inv.setdefault(b, []).append(k) for k, L in suc.items() for b in L]; ok = {I_(*S0)}; d = deque(ok)
    while d:
        for b in inv.get(d.popleft(), []):
            if b not in ok: ok.add(b); d.append(b)
    piege = [vu[k] for k in vu if k not in ok]; P = np.array(list(vu.values())); bu = j["butin"].get(nom, []); bon = []
    for s in bu:
        x, y, z = s[:3]; e = (np.hypot(P[:, 0] - x, P[:, 1] - y) < .40) & (np.abs(P[:, 2] - z) < .35); (e.any() or len(s) > 3) and bon.append(s)
    niv = {}; [niv.__setitem__(round(p[2] * 2) / 2, niv.get(round(p[2] * 2) / 2, 0) + 1) for p in P]; ins = [p for p in P if x0 + .4 < p[0] < x1 - .4 and y0 + .4 < p[1] < y1 - .4]
    print("MARCHE", nom, f"places {len(P)}, inside {len(ins)} ({len(ins) * q * q:.0f} m2)", "heights", {k: v for k, v in sorted(niv.items()) if v > 25}, f"loot {len(bon)}/{len(bu)}", "TRAP " + str([tuple(round(c, 1) for c in p) for p in piege[:6]]) + f" {len(piege)}" if piege else "nobody trapped", flush=True)
    if ecrit and bu and len(bon) < len(bu): j["butin"][nom] = bon; json.dump(j, open(I + "sortie/" + nom + ".json.tmp", "w"), separators=(",", ":")); os.replace(I + "sortie/" + nom + ".json.tmp", I + "sortie/" + nom + ".json")
    return P
if __name__ == "__main__":
    for n in sys.argv[1:]:
        n, _, o = n.partition("@"); essai(n, **(dict(sol=float(o)) if o else {}))
