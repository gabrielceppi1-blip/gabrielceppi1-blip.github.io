"""python places.py w l [zmin] [zmax] [n] : flat free places of the valley for a w x l footprint, farthest from what stands, with the angle that fits the ground best"""
import sys, math, numpy as np
from controle26 import P2, terrain, H
import json
ACT = json.load(open("/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/actifs.json")); O, AR, NO = [], [], []
for k, L in P2["inst"].items():
    if k.startswith(("sapin", "arbre", "rocher", "buisson", "bois_mort")): AR += [q[:2] for q in L]; continue
    p = ACT[k][0]["parts"] if k in ACT else None; p = (p.get("near") or p.get("far")) if p else None; lo = [min([q["mn"][i] for q in p] if p else [-.5]) for i in (0, 1)]; hi = [max([q["mn"][i] + q["sz"][i] for q in p] if p else [.5]) for i in (0, 1)]
    for i_, q in enumerate(L):
        c, s = math.cos(math.radians(q[3])), math.sin(math.radians(q[3])); e = q[4] if len(q) > 4 else 1
        for u in np.linspace(lo[0], hi[0], max(2, int((hi[0] - lo[0]) / 2) + 1)):
            for v in np.linspace(lo[1], hi[1], max(2, int((hi[1] - lo[1]) / 2) + 1)): O.append((q[0] + (u * c - v * s) * e, q[1] + (u * s + v * c) * e)); NO.append(f"{k}#{i_}")
O, AR, NO = np.array(O), np.array(AR), np.array(NO)
def dedans(x, y, g, w, l): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); q = O - (x, y); return sorted(set(NO[(np.abs(q @ (c, s)) < w / 2) & (np.abs(q @ (-s, c)) < l / 2)]))
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.argv += ["26", "16"]
    w, l = float(sys.argv[1]), float(sys.argv[2]); z0, z1 = (float(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((3, 3.), (4, 140.))); n = int(sys.argv[5]) if len(sys.argv) > 5 else 14
    RT = np.array([(p[0], p[1]) for r in P2["routes"] for p in r]); NOM = P2["noms"]; R = []
    for x in np.arange(-400, 401, 8.):
        for y in np.arange(-400, 401, 8.):
            z = terrain(x, y)
            if not z0 < z < z1: continue
            r = np.hypot(*(RT - (x, y)).T).min()
            if r < min(w, l) * .5 + 3 or r > 34: continue
            best = None
            for g in range(0, 180, 15):
                c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); V = np.array([terrain(x + u * c - v * s, y + u * s + v * c) for u in np.linspace(-w / 2, w / 2, 7) for v in np.linspace(-l / 2, l / 2, 5)]); q = O - (x, y); U = q @ (c, s); W = q @ (-s, c); oc = int(((np.abs(U) < w / 2 + 1) & (np.abs(W) < l / 2 + 1)).sum())
                if oc == 0 and (best is None or np.ptp(V) < best[0]): t = AR - (x, y); best = (np.ptp(V), g, float(V.max()), int(((np.abs(t @ (c, s)) < w / 2 + .5) & (np.abs(t @ (-s, c)) < l / 2 + .5)).sum()))
            if best and best[0] < 3.2: m = min(NOM, key=lambda q: math.hypot(q[1] - x, q[2] - y)); R.append((best[0] + .25 * best[3] + r * .01, x, y, best, round(r), m[0], round(math.hypot(m[1] - x, m[2] - y))))
    for q in sorted(R)[:n]: print("x %.0f y %.0f slope %.2f angle %d top %.2f trees %d road %d m %s %d m" % (q[1], q[2], q[3][0], q[3][1], q[3][2], q[3][3], q[4], q[5], q[6]))
