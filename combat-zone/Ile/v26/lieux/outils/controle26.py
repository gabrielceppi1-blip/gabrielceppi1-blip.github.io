"""python controle26.py <piece> … : sizes, triangles by level, a man (0.57 m wide, 1.75 m tall) who walks everywhere from outside on the true ground, loot reached, traps, what is drawn against what stops people. The ground comes from pose_lieux.json and the heights of the valley."""
import json, sys, math, os, numpy as np, bpy
from collections import deque
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = "/tmp/claude-0/s/676820219990/scratchpad/plus21/"; MOD = os.environ.get("SORTIE26", ICI + "/modeles")
P2 = json.load(open(S + "placements_2.json")); H = np.fromfile(S + "hauteur_2.bin", np.uint16).reshape(897, 897) / 65535. * (P2["haut"] - P2["bas"]) + P2["bas"]
def terrain(x, y):
    c, r = min(max(x + 448, 0), 895.99), min(max(-y + 448, 0), 895.99); i, j = int(r), int(c); a, b = r - i, c - j; return (H[i, j] * (1 - b) + H[i, j + 1] * b) * (1 - a) + (H[i + 1, j] * (1 - b) + H[i + 1, j + 1] * b) * a
mk = lambda A: BVHTree.FromPolygons(A.reshape(-1, 3).tolist(), np.arange(len(A) * 3).reshape(-1, 3).tolist(), all_triangles=True)
def lit(nom):
    j = json.load(open(f"{MOD}/{nom}.json")); b = np.fromfile(f"{MOD}/{nom}.bin", np.uint8); a = j["assets"][nom]; c = a["col"]; col = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); D = []; DEUX = []
    for l in ("near", "meuble"):
        for p in a["parts"].get(l, []):
            if p["m"] in ("ind_signes", "ind_flaque"): continue
            Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).reshape(-1, 3); D.append(Q[X]); DEUX.append(np.full(len(X), "wire" in p["m"]))
    global DEUXF; DEUXF = np.concatenate(DEUX); return j, a, col, np.concatenate(D)
def sol_local(nom, a, m=16):
    """The ground round the piece in its own frame: true heights, or the flat ground / the quay written in the sheet."""
    pose = {q["neuf"]: q for q in json.load(open(ICI + "/pose_lieux.json"))["pieces"]} if os.path.exists(ICI + "/pose_lieux.json") else {}; q = pose.get(nom); q = None if q and q.get("aplanir") else q; x0, y0, x1, y1 = a["pied"]; dalles = a.get("dalles", []); T = []
    for (u0, v0, u1, v1, z) in dalles: T += [[(u0, v0, z), (u1, v0, z), (u1, v1, z)], [(u0, v0, z), (u1, v1, z), (u0, v1, z)]]
    if q is None or a.get("eau_partout"):
        if not dalles: g = 60.; T += [[(-g, -g, -.02), (g, -g, -.02), (g, g, -.02)], [(-g, -g, -.02), (g, g, -.02), (-g, g, -.02)]]
        return np.array(T, float), None
    c, s = math.cos(math.radians(q["tour"])), math.sin(math.radians(q["tour"])); f = lambda u, v: terrain(q["x"] + u * c - v * s, q["y"] + u * s + v * c) - q["z"]; U = np.arange(math.floor(x0 - m), x1 + m + 1); V = np.arange(math.floor(y0 - m), y1 + m + 1); G = np.array([[(u, v, f(u, v)) for u in U] for v in V]); mer = -q["z"] - .9 if not a.get("sec") else -999
    for i in range(len(V) - 1):
        for k in range(len(U) - 1):
            p = [G[i, k], G[i, k + 1], G[i + 1, k + 1], G[i + 1, k]]
            if max(r[2] for r in p) < mer: continue             # deep water: nobody walks there
            T += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
    return np.array(T, float), f
def marche(nom, q=.16, depart=None):
    j, a, T, D = lit(nom); T = T[np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) > 1e-6]; G, f = sol_local(nom, a); x0, y0, x1, y1 = a["pied"]; m = a.get("marge", 4.); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True); plat = np.abs(N[:, 2]) > .55; murs = mk(T[~plat]); sols = mk(np.concatenate([T[plat], G])); dn, up = Vector((0, 0, -1)), Vector((0, 0, 1))
    def pied(x, y, z, bas=1.1): h = sols.ray_cast(Vector((x, y, z + .45)), dn, bas)[0]; return None if h is None else h.z
    def libre(x, y, z): return not any(murs.find_nearest(Vector((x, y, z + k)), .285)[0] is not None for k in (.50, .8, 1.1, 1.45)) and sols.ray_cast(Vector((x, y, z + .5)), up, 1.25)[0] is None
    d = depart or a.get("depart") or (x0 - 1.6, y0 - 1.6); z = pied(d[0], d[1], d[2] if len(d) > 2 else 40, 90); S0 = (d[0], d[1], z); I_ = lambda x, y, z: (round((x - S0[0]) / q), round((y - S0[1]) / q), round(z / .35)); vu = {I_(*S0): S0}; st = [S0]; suc = {}; libre(*S0) or print(nom, "START NOT FREE")
    while st:
        p = st.pop(); L = suc.setdefault(I_(*p), [])
        for dx, dy in ((q, 0), (-q, 0), (0, q), (0, -q)):
            u, v = p[0] + dx, p[1] + dy
            if not (x0 - m < u < x1 + m and y0 - m < v < y1 + m): continue
            h = pied(u, v, p[2])
            if h is None:
                h = pied(u, v, p[2], float(os.environ.get("CHUTE", 34)))
                if h is None or not libre(u, v, h): continue
            if h - p[2] > .43: continue
            k = I_(u, v, h)
            if k in vu: L.append(k); continue
            if libre(u, v, h): vu[k] = (u, v, h); L.append(k); st.append((u, v, h))
    inv = {}; [inv.setdefault(b, []).append(k) for k, L in suc.items() for b in L]; ok = {I_(*S0)}; dq = deque(ok)
    while dq:
        for b in inv.get(dq.popleft(), []):
            if b not in ok: ok.add(b); dq.append(b)
    piege = [vu[k] for k in vu if k not in ok]; P = np.array(list(vu.values())); bon, mal = [], []
    for s in j["butin"].get(nom, []): e = (np.hypot(P[:, 0] - s[0], P[:, 1] - s[1]) < .45) & (np.abs(P[:, 2] - s[2]) < .35); (bon if e.any() else mal).append(s)
    I = P[(P[:, 0] > x0 + .4) & (P[:, 0] < x1 - .4) & (P[:, 1] > y0 + .4) & (P[:, 1] < y1 - .4)]; niv = {}; [niv.__setitem__(round(p[2] * 2) / 2, niv.get(round(p[2] * 2) / 2, 0) + 1) for p in I]; bG = mk(G); dessus = lambda p: bG.ray_cast(Vector((p[0], p[1], 90.)), dn, 200.)[0]; terre = [p for p in I if f and (dessus(p) or Vector((0, 0, -999))).z > p[2] + .25]
    print("MARCHE", nom, f"inside {len(I) * q * q:.0f} m2", "heights(m2)", {k: round(v * q * q) for k, v in sorted(niv.items()) if v * q * q > 1.2}, f"loot {len(bon)}/{len(bon) + len(mal)}", "NOT REACHED " + str(mal[:12]) if mal else "", "TRAP " + str(sorted({tuple(round(c) for c in p) for p in piege})[:8]) + f" {len(piege)}" if piege else "nobody trapped", f"UNDER THE GROUND {len(terre)} {[tuple(round(c, 1) for c in p) for p in terre[:3]]}" if terre else "")
    return a, T, D, G, I
def compare(nom, a, T, D, G, P, n=9000, porte=9.):
    """Rays at the height of the body from places one can stand: the drawing and the collision must stop them at the same place."""
    rng = np.random.default_rng(3); bT, bD = mk(T), mk(D); inv, fan, dos, tot = {}, {}, {}, 0; P = P[rng.integers(0, len(P), n)]
    for p in P:
        h = float(rng.choice([.35, .75, 1.2, 1.6])); g = rng.random() * 2 * math.pi; o = Vector((p[0], p[1], p[2] + h)); d = Vector((math.cos(g), math.sin(g), float(rng.uniform(-.12, .25) if rng.random() < .6 else rng.uniform(-.8, 1.4)))).normalized(); a_ = bT.ray_cast(o, d, porte)[3]; hb = bD.ray_cast(o, d, porte); b_ = hb[3]; tot += 1; b_ is not None and not DEUXF[hb[2]] and hb[1].dot(d) > .02 and dos.__setitem__((round(hb[0].x), round(hb[0].y), round(hb[0].z)), dos.get((round(hb[0].x), round(hb[0].y), round(hb[0].z)), 0) + 1)
        if a_ is not None and (b_ is None or b_ > a_ + .45): c = o + d * a_; inv[(round(c.x), round(c.y), round(c.z))] = inv.get((round(c.x), round(c.y), round(c.z)), 0) + 1
        if b_ is not None and (a_ is None or a_ > b_ + .45): c = o + d * b_; fan[(round(c.x), round(c.y), round(c.z))] = fan.get((round(c.x), round(c.y), round(c.z)), 0) + 1
    t = lambda K: " ".join(f"{k}x{v}" for k, v in sorted(K.items(), key=lambda q: -q[1])[:9]); print(f"BACKS {nom}: seen from behind {100 * sum(dos.values()) / tot:.2f} % [{t(dos)}]"); print(f"RAYS {nom}: invisible stop {100 * sum(inv.values()) / tot:.1f} % [{t(inv)}]  drawn without stop {100 * sum(fan.values()) / tot:.1f} % [{t(fan)}]")
    V = 0; ex = []; bS = mk(np.concatenate([D, G]))
    for p in P[:4000]:
        h = bS.ray_cast(Vector((p[0], p[1], p[2] + .5)), Vector((0, 0, -1)), 1.0)[3]
        if h is None or abs(h - .5) > .22: V += 1; ex.append(tuple(round(c) for c in p))
    print(f"FEET {nom}: floor not where it is drawn {100 * V / 4000:.1f} %", sorted({e for e in ex}, key=lambda e: -ex.count(e))[:8])
def triangles(nom, a):
    n = {l: sum(p["i"] // 3 for p in v) for l, v in a["parts"].items()}; o = f"{MOD}/{nom}."; print("TRIS", nom, n, "collision", a["col"]["n"], "size", a["taille"], f"{sum(os.path.getsize(o + e) for e in ('bin', 'json')) / 1e6:.2f} Mo", "lamps", len(a["lamps"]))
if __name__ == "__main__":
    for n in sys.argv[1:]: r = marche(n); triangles(n, r[0]); compare(n, *r)
