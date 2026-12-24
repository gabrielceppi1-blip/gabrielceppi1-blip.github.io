"""python rayons.py <piece> … : from where a man can stand, rays at 0.5, 1.1 and 1.5 m: what stops people against what one sees. Says the invisible walls and the ghosts (seen, but one walks through)."""
import sys, json, math, numpy as np
import marche
from mathutils.bvhtree import BVHTree
I = marche.I
def vu(nom, couches=("near", "abri", "meuble", "in"), sans=("wire", "signes", "flaque", "glass")):
    j = json.load(open(I + "sortie/" + nom + ".json")); b = np.fromfile(I + "sortie/" + nom + ".bin", np.uint8); a = j["assets"][nom]; o = []
    for l in couches:
        for p in a["parts"].get(l, []):
            if any(s in p["m"] for s in sans): continue
            Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).reshape(-1, 3); o.append(Q[X])
    return np.concatenate(o)
mk = lambda A: BVHTree.FromPolygons(A.reshape(-1, 3).tolist(), np.arange(len(A) * 3).reshape(-1, 3).tolist(), all_triangles=True)
def essai(nom, n=2500, **k):
    P = marche.essai(nom, ecrit=False, **k); j, a, T = marche.lit(nom); x0, y0, x1, y1 = a["pied"]; V = mk(vu(nom)); V2 = mk(vu(nom, sans=("signes", "flaque"))); C = mk(T); M = P[(P[:, 0] > x0 - 2) & (P[:, 0] < x1 + 2) & (P[:, 1] > y0 - 2) & (P[:, 1] < y1 + 2)]; r = np.random.default_rng(1); M = M[r.choice(len(M), min(n, len(M)), False)]; inv, fan = [], []; t = 0
    for x, y, z in M:
        for h in (.5, 1.1, 1.5):
            for a_ in r.uniform(0, 6.283, 3):
                d = (math.cos(a_), math.sin(a_), 0.); o = (x, y, z + h); pv, _, _, dv = V2.ray_cast(o, d, 8.); pc, _, _, dc = C.ray_cast(o, d, 8.); dv = dv or 9.; dc = dc or 9.; t += 1
                if dc < dv - .45: inv.append((*pc, h))
                p2, _, _, d2 = V.ray_cast(o, d, 8.); d2 = d2 or 9.
                if d2 < dc - .45: fan.append((*p2, h))
    def amas(L):
        G = {}; [G.setdefault((round(p[0]), round(p[1]), round(p[2])), []).append(p) for p in L]; return " ".join("(%d,%d,%d)x%d" % (*k_, len(v)) for k_, v in sorted(G.items(), key=lambda q: -len(q[1]))[:9])
    print(f"RAYS {nom}: {t} rays, invisible {len(inv) / t * 100:.1f} % {amas(inv)} | ghosts {len(fan) / t * 100:.1f} % {amas(fan)}", flush=True)
if __name__ == "__main__":
    for n in sys.argv[1:]: essai(n)
