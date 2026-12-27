"""python controle27.py <place> … : the controls of V2.6 on a whole place (its pieces together), and: every opening walked through, every piece of furniture against a wall.
What controle26.py asks: a man 0.57 m wide, 1.75 m tall who climbs 0.43 m, loot reached, traps, holes, what is drawn against what stops people."""
import os, sys, json, math, numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MOD = os.environ.get("SORTIE27", ICI + "/modeles"); os.environ["SORTIE26"] = MOD; S = ICI + "/../.."
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, S + "/v26/lieux/outils"); import controle26 as ct
from mathutils import Vector
ENS = json.load(open(ICI + "/ensembles27.json")); ACT = json.load(open(S + "/v25/industrie/actifs.json")); _lit = ct.lit; ct.MOD = MOD
def tourne(Q, p): c, s = math.cos(math.radians(p[4])), math.sin(math.radians(p[4])); return np.stack([p[1] + Q[..., 0] * c - Q[..., 1] * s, p[2] + Q[..., 0] * s + Q[..., 1] * c, p[3] + Q[..., 2]], -1)
def lit27(nom):
    E = ENS.get(nom) or dict(pieces=[[nom, 0, 0, 0, 0]]); T, D, X2, but, pie, me, pa, tri = [], [], [], [], [], [], [], {}
    for p in E["pieces"]:
        j, a, col, d = _lit(p[0]); T.append(tourne(col, p)); D.append(tourne(d, p)); X2.append(ct.DEUXF); g = 0
        for it in a.get("garni", {}).get("l", []):
            v, f = ACT[it[0]]; b = np.fromfile(S + "/plus21/" + f[:-5] + ".bin", np.uint8); c, s = math.cos(math.radians(it[4])), math.sin(math.radians(it[4]))
            for q in v["parts"]["near"]:
                Q = (b[q["p"]:q["p"] + q["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(q["sz"]) + np.array(q["mn"])) * it[5:8]; Q = np.stack([it[1] + Q[:, 0] * c - Q[:, 1] * s, it[2] + Q[:, 0] * s + Q[:, 1] * c, it[3] + Q[:, 2]], 1); X = b[q["x"]:q["x"] + q["i"] * (4 if q["w"] else 2)].view(np.uint32 if q["w"] else np.uint16).reshape(-1, 3); D.append(tourne(Q[X], p)); X2.append(np.ones(len(X), bool)); g += len(X)
        n = {l: sum(q["i"] // 3 for q in v) for l, v in a["parts"].items()}; n["garni"] = g; n["col"] = a["col"]["n"]; n["Mo"] = round(sum(os.path.getsize(f"{MOD}/{p[0]}.{e}") for e in ("bin", "json")) / 1e6, 2); n["draws"] = len(a["parts"].get("near", [])) + len(a["parts"].get("meuble", [])); print("  ", p[0], n); [tri.__setitem__(k, tri.get(k, 0) + v) for k, v in n.items()]
        but += [tourne(np.array(q, float), p).tolist() for q in j["butin"].get(p[0], [])]; pie += tourne(np.array([[a["pied"][i], a["pied"][k], 0] for i in (0, 2) for k in (1, 3)], float), p).tolist(); me += [(m[0], *tourne(np.array(m[1:4], float), p), m[4] + p[4], *m[5:]) for m in a.get("meubles", [])]; pa += [(*tourne(np.array(q[:3], float), p), *q[3:]) for q in a.get("passages", [])]
    pie = np.array(pie); ct.DEUXF = np.concatenate(X2); tri["near+meuble"] = tri.get("near", 0) + tri.get("meuble", 0); print("TOTAL", nom, tri, "near+meuble+garni", tri["near+meuble"] + tri["garni"])
    a = dict(pied=[*pie[:, :2].min(0), *pie[:, :2].max(0)], marge=E.get("marge", 4.), sol=E.get("sol", 0.), meubles=me, passages=pa, parts={}, taille=[]); a["depart"] = E.get("depart"); return dict(butin={nom: but}), a, np.concatenate(T).astype(float), np.concatenate(D)
def sol27(nom, a, m=16):
    g, z = 90., a["sol"] - .02; C = (ENS.get(nom) or {}).get("creuser")
    if C:                                                # the ground of the map dug under the piece: flat, with holes
        X = sorted({-g, g, *[c[i] for c in C for i in (0, 2)]}); Y = sorted({-g, g, *[c[i] for c in C for i in (1, 3)]}); T = []
        for x0, x1 in zip(X[:-1], X[1:]):
            for y0, y1 in zip(Y[:-1], Y[1:]):
                if not any(c[0] < (x0 + x1) / 2 < c[2] and c[1] < (y0 + y1) / 2 < c[3] for c in C): T += [[(x0, y0, z), (x1, y0, z), (x1, y1, z)], [(x0, y0, z), (x1, y1, z), (x0, y1, z)]]
        return np.array(T, float), None
    return np.array([[(-g, -g, z), (g, -g, z), (g, g, z)], [(-g, -g, z), (g, g, z), (-g, g, z)]], float), None
def touche(b, o, u, h):
    """Free distance beyond the side of a piece: faces that look the same way as the ray are its own box, seen from inside."""
    t = max(0., h - .08)
    for _ in range(12):
        q = b.ray_cast(o + u * t, u, 3.)
        if q[3] is None: return 9.
        t += q[3] + .001
        if q[1].dot(u) < -.2: return max(0., t - h)
    return 9.
ct.lit, ct.sol_local = lit27, sol27
if __name__ == "__main__":
    for n in sys.argv[1:]:
        a, T, D, G, I = ct.marche(n); ct.compare(n, a, T, D, G, I); mal = [p for p in a["passages"] if not ((np.hypot(I[:, 0] - p[0], I[:, 1] - p[1]) < .4) & (np.abs(I[:, 2] - p[2]) < .5)).any()]; w = min([p[3] for p in a["passages"]] or [0]); print(f"PASSAGES {n}: {len(a['passages']) - len(mal)}/{len(a['passages'])} walked through, narrowest {w}", "NOT WALKED " + str(mal) if mal else "")
        bT = ct.mk(T); L = []; dn = 0
        for m in a["meubles"]:
            if not m[8 - 1]: continue
            g = math.radians(m[4]); x, y = Vector((math.cos(g), math.sin(g), 0)), Vector((-math.sin(g), math.cos(g), 0)); o = Vector((m[1], m[2], m[3] + .25)); d = min(touche(bT, o, u, h) for u, h in ((x, m[5]), (-x, m[5]), (y, m[6]), (-y, m[6]))); dn += 1; d > .45 and L.append((m[0], round(m[1], 1), round(m[2], 1), round(m[3], 1), round(d, 2)))
        print(f"FURNITURE {n}: {dn - len(L)}/{dn} against a wall or another piece", L[:14])
