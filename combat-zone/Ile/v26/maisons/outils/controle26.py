"""python controle26.py <house or yard> … : what can be proved without the game. Triangles by level, doors, floors, holes (rays from the rooms and from outside, a face seen from behind counts for nothing), furniture in walls or in one another, what stops people against what one sees. One line each, faults after '!'. Writes controle/<name>.json."""
import json, sys, math, os, numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
S = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/"; J = json.load(open("/tmp/claude-0/s/676820219990/scratchpad/v18/meubles/sortie/meubles.json")); os.makedirs(S + "controle", exist_ok=True)
def tris(b, parts):
    out = []
    for p in parts:
        P = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); x = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16); out.append(P[x].reshape(-1, 3, 3))
    return np.concatenate(out) if out else np.zeros((0, 3, 3))
class bvh:
    """Faces, then panes of glass (seen from both sides)."""
    def __init__(s, T, V=None): s.verre = len(T); T = np.concatenate([T, V]) if V is not None and len(V) else T; s.b = BVHTree.FromPolygons(T.reshape(-1, 3).tolist(), np.arange(len(T) * 3).reshape(-1, 3).tolist(), all_triangles=True); s.ray_cast = s.b.ray_cast
def devant(B, o, d, far=60.):
    """First face looking at us along the ray: (distance, first hit of any face)."""
    o = Vector(o); d = Vector(d); t = 0.; prem = None
    for _ in range(40):
        h, n, i, e = B.ray_cast(o + d * t, d, far)
        if h is None: return None, prem
        prem = t + e if prem is None else prem
        if n.dot(d) < 0 or i >= B.verre: return t + e, prem
        t += e + 1e-3
    return None, prem
def essai(nom):
    j = json.load(open(S + f"sortie/{nom}.json")); b = np.fromfile(S + f"sortie/{nom}.bin", np.uint8); a = j["assets"][nom]; F = []; R = dict(nom=nom); N = {l: sum(p["i"] // 3 for p in v) for l, v in a["parts"].items()}; R["tri"] = N; lim = 70000 if "_man_" in nom else 35000
    N["near"] <= lim or F.append(f"near {N['near']}"); N["moyen"] <= (17000 if "_man_" in nom else 7000) or F.append(f"moyen {N['moyen']}"); N["far"] <= 3000 or F.append(f"far {N['far']}")
    vit = tris(b, [p for p in a["parts"]["near"] if p["m"] in ("Vitrage glass", "kit_vitre")]); near = tris(b, [p for p in a["parts"]["near"] if p["m"] not in ("Vitrage glass", "kit_vitre")]); ins = tris(b, a["parts"].get("in", [])); meu = tris(b, a["parts"].get("meuble", [])); C = b[a["col"]["p"]:a["col"]["p"] + a["col"]["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); R["taille"] = a["taille"]; R["col"] = len(C)
    for p in sum(a["parts"].values(), []):
        q = p["p"] + p["n"] * 8 <= len(b) and p["x"] + p["i"] * (4 if p["w"] else 2) <= len(b); q or F.append("part outside of the file " + p["m"])
        p["m"] in j["mats"] or F.append("no material " + p["m"])
    np.isfinite(C).all() or F.append("col nan"); far = tris(b, a["parts"]["far"]); d = np.abs(np.r_[far.reshape(-1, 3).min(0) - near.reshape(-1, 3).min(0), far.reshape(-1, 3).max(0) - near.reshape(-1, 3).max(0)]); d[[0, 1, 3, 4]].max() < 1.2 or F.append(f"far shape differs {d.max():.1f} m")
    rng = np.random.default_rng(3); B1 = bvh(np.concatenate([near, ins, meu]), vit); D = a.get("battants", []); x0, y0, x1, y1 = a["pied"]
    if D:
        portes = {tuple(q["d"]) + (q["v"],) for q in D}; larg = {}
        for q in D: larg[tuple(q["d"]) + (q["v"],)] = larg.get(tuple(q["d"]) + (q["v"],), 0) + q["w"]
        R["portes"] = [[*k, round(v, 2)] for k, v in larg.items()]; [F.append(f"door {k[2]} only {v:.2f} m") for k, v in larg.items() if v < 1.0]; len(portes) > 1 or "_rem_" in nom or F.append("one way out")
        # rooms: rays from inside; what leaves by a door way is right
        rooms = json.load(open(S + f"controle/pieces_{nom}.json")); tot = tr = 0; ou = []
        ouv = [(k[0], k[1], k[2], v / 2 + .12) for k, v in larg.items()]
        for r in rooms:
            for _ in range(70):
                o = np.array([rng.uniform(r[0] + .3, max(r[0] + .31, r[2] - .3)), rng.uniform(r[1] + .3, max(r[1] + .31, r[3] - .3)), r[4] + rng.uniform(.9, 1.8)])
                for _ in range(8):
                    d = rng.normal(size=3); d /= np.linalg.norm(d); e, _p = devant(B1, o, d); tot += 1
                    if e is not None and e < 28: continue
                    s = False
                    for X, Y, v, w in ouv:
                        k = 1 if v in "sn" else 0; c = (Y, X)[1 - k] if k == 1 else X; c = Y if k == 1 else X
                        if abs(d[k]) < 1e-6: continue
                        t = (c - o[k]) / d[k]; u = o + d * t; m = u[1 - k] - (X if k == 1 else Y)
                        if t > 0 and abs(m) < w + .35: s = True
                    if not s: tr += 1; ou.append(tuple(float(v) for v in np.round(o + d * (_p or 0), 1)))
        R["trous_dedans"] = [tr, tot]; tr <= tot * .0015 or F.append(f"holes from inside {tr}/{tot} near {ou[:3]}")
        zs = sorted({round(r[4], 2) for r in rooms}); R["niveaux"] = zs; R["pieces"] = len(rooms)
        # furniture
        G = a.get("garni", dict(l=[])); L = []
        for n, x, y, z, an, sx, sy, sz in G["l"]:
            q = J[n[2:]]["box"]; g = math.radians(an); c, k = math.cos(g), math.sin(g); P = np.array([(u * sx * c - v * sy * k + x, u * sx * k + v * sy * c + y) for u in (q[0], q[3]) for v in (q[1], q[4])]); m, M = P.min(0), P.max(0); L.append((n[2:], *m, *M, z + q[2] * sz, z + q[5] * sz))
        mur = 0; dd = []
        for n, u0, v0, u1, v1, z0, z1 in L:
            ok = any(r[0] - .06 <= u0 and u1 <= r[2] + .06 and r[1] - .06 <= v0 and v1 <= r[3] + .06 and r[4] - .1 < z0 < r[4] + 4.3 for r in rooms)
            if not ok: mur += 1; dd.append(n)
        so = [q for q in L if q[6] - q[5] > .25 and not q[0].startswith(("tapis", "cadre", "miroir", "lustre", "plafonnier", "lampe_indus", "horloge_mur", "portemanteau", "flechettes", "coussins")) and min(q[3] - q[1], q[4] - q[2]) > .2]; ch = []
        for i in range(len(so)):
            for k in range(i): p, q = so[i], so[k]; f = [min(p[c + 2], q[c + 2]) - max(p[c], q[c]) for c in (1, 2)] + [min(p[6], q[6]) - max(p[5], q[5])]; min(f) > .12 and not (p[0].startswith("chaise") or q[0].startswith("chaise") or p[0].startswith("tabouret") or q[0].startswith("tabouret")) and ch.append((p[0], q[0]))
        R["meubles"] = len(L); R["butin"] = len(j["butin"].get(nom, [])); R["lampes"] = len(a["lamps"]); mur and F.append(f"in the walls {dd[:4]}"); ch and F.append(f"one in the other {ch[:3]}")
        mc = meu.mean(1) if len(meu) else np.zeros((0, 3)); vides = [r for r in rooms if not any(r[0] < (q[1] + q[3]) / 2 < r[2] and r[1] < (q[2] + q[4]) / 2 < r[3] and r[4] - .1 < q[5] < r[4] + 1.5 for q in L) and not len(mc[(mc[:, 0] > r[0]) & (mc[:, 0] < r[2]) & (mc[:, 1] > r[1]) & (mc[:, 1] < r[3]) & (mc[:, 2] > r[4]) & (mc[:, 2] < r[4] + 1.3)])]; vides and F.append(f"{len(vides)} empty rooms"); "garni" in a and a["garni"]["k"] < 0 and F.append("furniture light to bake")
    # from outside: a face seen from behind first, and the near shape against what stops people
    Bn = bvh(near if not len(ins) else np.concatenate([near, ins]), vit); Bc = bvh(C[np.linalg.norm(np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]), axis=1) > 1e-7]); rev = tot = ec = nc = 0; W = max(x1 - x0, y1 - y0) / 2 + 9; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; pts = []
    for i in range(1500):                                    # broken houses: one may look in by the holes of the roof, never see the sky through the house
        t = rng.uniform(0, 2 * math.pi); o = np.array([cx + math.cos(t) * W, cy + math.sin(t) * W, rng.uniform(1.2, 9.)]); g = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(.3, max(1., a["taille"][5] * .85))]); d = (g - o) / np.linalg.norm(g - o); e, p = devant(Bn, o, d)
        if p is None: continue
        tot += 1
        if e is None or e - p > .6 and "_aba_" not in nom: rev += 1; pts.append(tuple(float(v) for v in np.round(o + d * p, 1)))
    for i in range(1200):                                    # at the height of the legs and of the chest
        t = rng.uniform(0, 2 * math.pi); z = rng.uniform(.95, 1.7) + (min(r[4] for r in rooms) if D else 0); s = rng.uniform(-1, 1); o = np.array([cx + math.cos(t) * W - math.sin(t) * s * W * .7, cy + math.sin(t) * W + math.cos(t) * s * W * .7, z]); d = np.array([-math.cos(t), -math.sin(t), 0]); h = Bn.ray_cast(Vector(o), Vector(d), 60.)[3]; k = Bc.ray_cast(Vector(o), Vector(d), 60.)[3]
        if h is None and k is None: continue
        nc += 1; ec += (h is None) != (k is None) and not (k is None and h is not None and False) or (h is not None and k is not None and abs(h - k) > .45)
    R["dehors_envers"] = [rev, tot]; R["heurt_ecart"] = [ec, nc]; rev <= tot * (.012 if D else .08) or F.append(f"seen from behind {rev}/{tot} {pts[:3]}"); not D or ec <= nc * (.12 if "_rou_24" not in nom else .2) or F.append(f"col against shape {ec}/{nc}")
    R["fautes"] = F; json.dump(R, open(S + f"controle/{nom}.json", "w"), default=float)
    print(nom, N.get("near"), N.get("moyen"), N.get("far"), "col", len(C), "| doors", len(R.get("portes", [])), "rooms", R.get("pieces", 0), "levels", len(R.get("niveaux", [])), "| in", R.get("trous_dedans"), "out", R["dehors_envers"], "bump", R["heurt_ecart"], "|", "; ".join("! " + f for f in F) or "OK", flush=True)
if __name__ == "__main__": 
    for n in sys.argv[1:]:
        try: essai(n)
        except Exception as e: import traceback; print(n, "RATE", traceback.format_exc()[-300:])
