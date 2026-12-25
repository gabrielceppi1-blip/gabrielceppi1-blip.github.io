"""python verifier13.py <plan.json> <fiches.json> [folder of the houses of V2.6] : checks of the map from its true placing: overlaps, in the air or sunk, doors, bus way, stands and phones reached on foot, houses entered, places where the dead can rise. Writes <plan>.marche.json for the picture."""
import json, sys, os, math, random, numpy as np, bpy
from collections import deque
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ILE = os.path.abspath(os.path.dirname(__file__) + "/../../..") + "/"; M = json.load(open(sys.argv[1])); F = json.load(open(sys.argv[2])); MZ = sys.argv[3] if len(sys.argv) > 3 else ""; K = M["K"]; HH = np.array(M["haut"]).reshape(M["h"], M["w"]); LIM = np.array(M["lim"], float)
def sol(x, y): u, v = min(max(x - M["x0"], 0), M["w"] - 1.001), min(max(y - M["y0"], 0), M["h"] - 1.001); i, j = int(v), int(u); a, b = v - i, u - j; return (HH[i, j] * (1 - b) + HH[i, j + 1] * b) * (1 - a) + (HH[i + 1, j] * (1 - b) + HH[i + 1, j + 1] * b) * a
def dedans(x, y, m=0.):
    c = False; n = len(LIM); d = 1e9
    for i in range(n): a, b = LIM[i - 1], LIM[i]; c ^= (b[1] > y) != (a[1] > y) and x < (a[0] - b[0]) * (y - b[1]) / (a[1] - b[1]) + b[0]; e = b - a; t = min(1, max(0, ((x - a[0]) * e[0] + (y - a[1]) * e[1]) / (e @ e))); d = min(d, math.hypot(x - a[0] - e[0] * t, y - a[1] - e[1] * t))
    return c and d > m
VIEUX = {"ancien " + f: f"{ILE}v2/menage/donnees/{f}" for f in ("objets", "lieux", "rues1", "village", "batiments", "train")}; VIEUX["ancien plus_carte2"] = ILE + "v17/carte2/donnees/plus_carte2"; COL = {}; J = {}
def boite(k): p = F[k]["parts"]["near"][0]; return p["mn"], [a + b for a, b in zip(p["mn"], p["sz"])]
def col(k):
    """What stops people: the true triangles when the file is here, else its box."""
    if k in COL: return COL[k]
    s = F[k]["src"]; f = VIEUX.get(s) or (MZ + "/" + os.path.basename(s) if s.startswith("v26/maisons") else ILE + s); T = None
    if F[k]["col"] and os.path.exists(f + ".bin"):
        j = J.get(f) or J.setdefault(f, (json.load(open(f + ".json")), np.fromfile(f + ".bin", np.uint8))); c = j[0]["assets"].get(k, {}).get("col", {})
        if c.get("n"): T = j[1][c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float)
    if T is None:
        if not F[k]["col"]: COL[k] = np.zeros((0, 3, 3)); return COL[k]
        (a, b, c), (d, e, f_) = boite(k); r = .22 if k.startswith(("sapin", "arbre")) else None
        if r: a, b, d, e = -r, -r, r, r
        p = [(a, b, c), (d, b, c), (d, e, c), (a, e, c), (a, b, f_), (d, b, f_), (d, e, f_), (a, e, f_)]; T = np.array([[p[i] for i in t] for t in ((0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7), (4, 5, 6), (4, 6, 7))], float)
    COL[k] = T; return T
def monde(T, q): c, s = math.cos(math.radians(q[3])), math.sin(math.radians(q[3])); e = q[4]; return np.stack([q[0] + (T[..., 0] * c - T[..., 1] * s) * e, q[1] + (T[..., 0] * s + T[..., 1] * c) * e, q[2] + T[..., 2] * e], -1)
I = [(k, q) for k, L in M["inst"].items() for q in L if k in F and dedans(q[0], q[1], -12 if F[k]["parts"]["near"][0]["sz"][0] > 8 else 0)]; BATI = lambda k: k.startswith(("maison_", "garage", "entrepot", "prefa", "vieille_station", "chapelle", "cabane", "halle_")) and k in F and min(F[k]["parts"]["near"][0]["sz"][:2]) > 2.4
Ts, who = [], []
for n, (k, q) in enumerate(I):
    if k.startswith("l13_bord"): continue
    T = monde(col(k), q)
    if len(T): Ts.append(T); who += [n] * len(T)
TT = np.concatenate(Ts); who = np.array(who); mk = lambda A: BVHTree.FromPolygons(A.reshape(-1, 3).tolist(), np.arange(len(A) * 3).reshape(-1, 3).tolist(), all_triangles=True); nom = lambda i: f"{I[who[i]][0]}({I[who[i]][1][0]:.0f},{I[who[i]][1][1]:.0f})"
def emprise(k, q, g=0.):
    p = F[k].get("pied"); lo, hi = boite(k); a, b, c, d = p or (lo[0], lo[1], hi[0], hi[1]); e = q[4]; g = -min(g, (c - a) * e / 4, (d - b) * e / 4); cs, sn = math.cos(math.radians(q[3])), math.sin(math.radians(q[3])); w, h = (c - a) / 2 * e + g, (d - b) / 2 * e + g; u, v = (a + c) / 2 * e, (b + d) / 2 * e; return q[0] + u * cs - v * sn, q[1] + u * sn + v * cs, w, h, cs, sn
def touche(A, B):
    for x, y in ((A[4], A[5]), (-A[5], A[4]), (B[4], B[5]), (-B[5], B[4])):
        r = lambda Q: Q[2] * abs(Q[4] * x + Q[5] * y) + Q[3] * abs(-Q[5] * x + Q[4] * y)
        if abs((A[0] - B[0]) * x + (A[1] - B[1]) * y) >= r(A) + r(B): return False
    return True
NAT = ("sapin", "arbre", "buisson", "rocher", "bois_mort", "l13_bord", "detritus", "plaque_egout", "pan_", "panneau", "mat_route", "tas_", "terre_"); print("== placed", len(I), "things inside, triangles of collision", len(TT))
# 1. overlaps
def large(k, q):
    """The whole of what stops people: porches, pumps and posts stand outside the walls."""
    A = col(k).reshape(-1, 3); lo, hi = A.min(0), A.max(0); e = q[4]; cs, sn = math.cos(math.radians(q[3])), math.sin(math.radians(q[3])); u, v_ = (lo[0] + hi[0]) / 2 * e, (lo[1] + hi[1]) / 2 * e; return q[0] + u * cs - v_ * sn, q[1] + u * sn + v_ * cs, (hi[0] - lo[0]) / 2 * e, (hi[1] - lo[1]) / 2 * e, cs, sn
G = [(k, q, large(k, q)) for k, q in I if not k.startswith(NAT) and len(col(k))]; out = []
for i, (k, q, A) in enumerate(G):
    for l, r, B in G[:i]:
        if math.hypot(A[0] - B[0], A[1] - B[1]) < math.hypot(A[2], A[3]) + math.hypot(B[2], B[3]) and touche(A, B):
            zk, zl = q[2] + boite(k)[1][2] * q[4], r[2] + boite(l)[1][2] * r[4]
            if zk < r[2] + .05 or zl < q[2] + .05: continue
            hors = lambda T: T[[t[:, 2].max() > sol(*t.mean(0)[:2]) + .08 for t in T]]      # steps that are buried do not count
            c = [hors(monde(col(k), q)), hors(monde(col(l), r))]; c = len(c[0]) and len(c[1]) and mk(c[0]).overlap(mk(c[1]))
            if c and not (k == l and k.startswith(("cloture", "mur_pierre"))): out.append(f"{k}({q[0]:.1f},{q[1]:.1f})/{l}({r[0]:.1f},{r[1]:.1f})")
print("OVERLAPS", len(out), "; ".join(out[:40]))
# 2. in the air or sunk
air = []
for k, q in I:
    if k.startswith(NAT): continue
    E = emprise(k, q); P = [(E[0] + a * E[2] * E[4] - b * E[3] * E[5], E[1] + a * E[2] * E[5] + b * E[3] * E[4]) for a in (-1, 0, 1) for b in (-1, 0, 1)]; d = [sol(*p) - q[2] for p in P]
    if q[2] - sol(q[0], q[1]) > .1: continue                 # put on something on purpose
    lo = boite(k)[0][2] * q[4]
    if min(d) < min(-.12, lo - .10) and max(E[2], E[3]) > .4 or max(d) > (.45 if BATI(k) else .5): air.append((round(max(-min(d) + lo, max(d)), 2), f"{k}({q[0]:.0f},{q[1]:.0f}) ground {min(d):.2f}..{max(d):.2f} foot {lo:.2f}"))
air.sort(reverse=True); print("AIR OR SUNK", len(air), "; ".join(a for _, a in air[:22]))
# 3. the way of the bus, as measured by bus.js
R = M["routes"][0]; D = [0]; [D.append(D[-1] + math.dist(a[:2], b[:2])) for a, b in zip(R[:-1], R[1:])]; n = round(D[-1]); raw = np.array([[np.interp(i * D[-1] / n, D, [p[c] for p in R]) for c in (0, 1)] for i in range(n)]); soft = lambda A, m: np.stack([np.mean([np.roll(A[:, c], -j) for j in range(-m, m + 1)], 0) for c in (0, 1)], 1); mid = soft(raw, 4); t = np.roll(mid, -2, 0) - np.roll(mid, 2, 0); t /= np.linalg.norm(t, axis=1, keepdims=True); V = soft(mid + np.stack([t[:, 1], -t[:, 0]], 1) * 1., 3); W = 1.36 + .30; bas = mk(TT); hit = {}
for i in range(n):
    a, b = V[(i + 3) % n], V[(i - 2) % n]; d = (a - b) / np.linalg.norm(a - b); s = np.array([d[1], -d[0]]); c = V[i]; z = max(sol(*c), sol(*(c + d * 4)), sol(*(c - d * 4))); p = [(*(c + d * u + s * v), z + h) for h in (.35, 3.4) for u, v in ((-5.2, -W), (5.2, -W), (5.2, W), (-5.2, W))]; box = np.array([[p[j] for j in f] for f in ((0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7), (0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7))]); [hit.setdefault(nom(o[1]), i) for o in mk(box).overlap(bas)]
print("BUS WAY", n, "m, width + 0.6 m:", "FREE" if not hit else hit)
# 4. on foot from the start, by steps of 0.5 m
N = np.cross(TT[:, 1] - TT[:, 0], TT[:, 2] - TT[:, 0]); L_ = np.linalg.norm(N, axis=1); ok = L_ > 1e-7; TT, N, w2 = TT[ok], N[ok] / L_[ok, None], who[ok]; plat = np.abs(N[:, 2]) > .55; murs, sols = mk(TT[~plat]), mk(TT[plat]); dn, up = Vector((0, 0, -1)), Vector((0, 0, 1)); q = .4; REG = {}
def etage(x, y, z): h = sols.ray_cast(Vector((x, y, z + .5)), dn, 1.3)[0]; g = sol(x, y); return max(g, h.z) if h else g if g > z - 1.6 else None
def libre(x, y, z): return not any(murs.find_nearest(Vector((x, y, z + k)), .27)[0] is not None for k in (.55, 1.0, 1.45)) and sols.ray_cast(Vector((x, y, z + .55)), up, 1.15)[0] is None
s0 = K["depart"][0]; S0 = (s0[0], s0[1], sol(*s0[:2])); key = lambda x, y, z: (round((x - S0[0]) / q), round((y - S0[1]) / q), round(z / .8)); vu = {key(*S0): S0}; st = [S0]
while st:
    p = st.pop()
    for dx, dy in ((q, 0), (-q, 0), (0, q), (0, -q)):
        x, y = p[0] + dx, p[1] + dy; g = (round((x - S0[0]) / q), round((y - S0[1]) / q))
        d = REG.get(g)
        if d is None: d = REG[g] = dedans(x, y, .5)
        if not d: continue
        z = etage(x, y, p[2])
        if z is None or z - p[2] > .50: continue
        k = key(x, y, z)
        if k in vu: continue
        if libre(x, y, z): vu[k] = (x, y, z); st.append((x, y, z))
P = np.array(list(vu.values())); print(f"ON FOOT {len(P) * q * q:.0f} m2 reached"); mal = []
def pres(n, L, r):
    for p in L:
        d = np.hypot(P[:, 0] - p[0], P[:, 1] - p[1]).min()
        if d > r: mal.append(f"{n}({p[0]},{p[1]}) {d:.1f} m")
pres("machine", K["machines"], 1.1); pres("phone", K["tels"], 1.1); [pres(a, [K[a]], 1.6) for a in ("gen", "avion", "grenade", "forge")]; pres("shop", M["shops"], 1.3); pres("stop", K["arrets"], 1.2); pres("start", K["depart"], .8); pres("exfil", [K["exfil"]["place"], *K["exfil"]["helicos"], *K["exfil"]["route"]], 1.2); pres("army", [*K["armee"]["route"], K["armee"]["place"]], 1.5); print("STANDS, PHONES, SHOPS, STOPS, ARMY, HELICOPTERS:", "all reached" if not mal else mal)
bl = [(nom_, p, bas.find_nearest(Vector((p[0], p[1], sol(*p[:2]) + 1.)), .45)[2]) for nom_, L in (("machine", K["machines"]), ("phone", K["tels"]), ("gen", [K["gen"]]), ("avion", [K["avion"]]), ("grenade", [K["grenade"]]), ("forge", [K["forge"]]), ("start", K["depart"]), ("helicopter", K["exfil"]["helicos"])) for p in L]; bl = [f"{a}({p[0]},{p[1]}) in {nom(i)}" for a, p, i in bl if i is not None]; print("STANDS INSIDE SOMETHING:", bl or "none"); c = K["exfil"]["place"]; print("ON THE FIELD OF THE HELICOPTERS:", [f"{k}({e[0]:.0f},{e[1]:.0f})" for k, e in I if math.hypot(e[0] - c[0], e[1] - c[1]) < 16 and not k.startswith("l13_bord")] or "nothing")
# 5. doors and houses
B = [(k, e) for k, e in I if BATI(k) and dedans(e[0], e[1])]; entre, ferme, une = [], [], []
for k, e in B:
    cs, sn = math.cos(math.radians(e[3])), math.sin(math.radians(e[3])); po = F[k].get("entrees") or K.get("portes", {}).get(k) or []; lib = 0
    for x, y, f in po: a, b = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[f]; u, v = x + a * 1.3, y + b * 1.3; X, Y = e[0] + u * cs - v * sn, e[1] + u * sn + v * cs; lib += np.hypot(P[:, 0] - X, P[:, 1] - Y).min() < .5
    E = emprise(k, e); u, v = P[:, 0] - E[0], P[:, 1] - E[1]; U, W_ = u * E[4] + v * E[5], -u * E[5] + v * E[4]; m = int(((np.abs(U) < E[2] - .9) & (np.abs(W_) < E[3] - .9) & (P[:, 2] > e[2] - .6)).sum()); t = f"{k}({e[0]:.0f},{e[1]:.0f})"
    (entre if m * q * q > 3 else ferme).append(t); lib < 2 and une.append(f"{t} {lib}/{len(po)}")
print(f"HOUSES {len(B)}, entered {len(entre)} ({100 * len(entre) // max(1, len(B))} %), not entered {ferme}, fewer than two free doors {une}"); al = [f"{a[0]}({a[1][0]:.0f},{a[1][1]:.0f})" for i, a in enumerate(B) for b in B[:i] if a[0] == b[0] and math.hypot(a[1][0] - b[1][0], a[1][1] - b[1][1]) < 60]; print("NEIGHBOURS ALIKE (under 60 m):", al or "none")
# 6. where the dead can rise: 30 to 58 m from somebody who stands at a stop, on a free square of 2 m
mur = set()
for k, e in I:
    if not F[k]["col"] or k.startswith(("l13_bord", "halle_peage", "cone", "buisson", "carton", "sac", "pneu", "jerrican", "tuyaux_haut")): continue
    A = col(k).reshape(-1, 3)
    if not len(A) or A[:, 2].max() * e[4] < .55: continue
    m = .5 if k.startswith(("sapin", "arbre", "lampadaire")) else .75; lo, hi = A.min(0) - m, A.max(0) + m; cs, sn = math.cos(math.radians(e[3])), math.sin(math.radians(e[3])); r = math.hypot(max(-lo[0], hi[0]), max(-lo[1], hi[1])) * e[4]
    for x in np.arange(e[0] - r, e[0] + r + 1, 1.):
        for y in np.arange(e[1] - r, e[1] + r + 1, 1.):
            u, v = ((x - e[0]) * cs + (y - e[1]) * sn) / e[4], (-(x - e[0]) * sn + (y - e[1]) * cs) / e[4]
            if lo[0] < u < hi[0] and lo[1] < v < hi[1]: mur.add((int(x // 2), int(y // 2)))
rng = random.Random(4); res = {}
for x0, y0, t in K["arrets"]:
    n_ok = 0
    for _ in range(1500): g, d = rng.random() * 6.283, rng.uniform(30, 58); x, y = x0 + math.cos(g) * d, y0 + math.sin(g) * d; n_ok += dedans(x, y) and (int(x // 2), int(y // 2)) not in mur
    res[t] = f"{100 * n_ok // 1500} %"
print("RISING PLACES free, inside the edge:", res); json.dump(dict(p=np.round(P[::3], 1).tolist(), bus=np.round(V, 2).tolist()), open(sys.argv[1] + ".marche.json", "w"))
