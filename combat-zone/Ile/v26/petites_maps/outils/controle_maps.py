"""python controle_maps.py <avant.json> <apres.json> <map…> : before against after. A man 0.6 m wide, 1.75 m tall, steps of 0.42 m, walks from the start of team A on what stops people; what he reaches, the starts and the sites, sight lines, things one in the other, in the air, triangles and megabytes. Writes ../data/controle_<map>.json."""
import json, sys, math, os, numpy as np, bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
O = os.path.dirname(os.path.abspath(__file__)); D = O + "/../data/"; A_, B_ = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); S = [(json.load(open(D + "neufs.json")), np.fromfile(D + "neufs.bin", np.float32).reshape(-1, 3, 3)), (json.load(open(D + "solides.json")), np.fromfile(D + "solides.bin", np.float32).reshape(-1, 3, 3))]; DN = Vector((0, 0, -1)); UP = Vector((0, 0, 1))
def fiche(k): return next(((d[k], t) for d, t in S[::-1] if k in d), (None, None))
BOX = lambda b: np.array([[p[i] for i in f] for p in [np.array([(b[0 + 3 * x], b[1 + 3 * y], b[2 + 3 * z]) for x in (0, 1) for y in (0, 1) for z in (0, 1)])] for f in ((0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (1, 5, 7), (1, 7, 3))], float)
STUB = dict(helico_geant=[-1.6, -8.5, 0, 1.6, 8.5, 4.6], quatre4=[-1.05, -2.4, 0, 1.05, 2.4, 1.95])
def forme(k):
    a, t = fiche(k)
    if a is None: return BOX(STUB[k]) if k in STUB else np.zeros((0, 3, 3))
    c = t[a["col"][0]:sum(a["col"])].astype(float); return BOX(a["bo"]) if a.get("boite") and not len(c) else c
def mk(T): return BVHTree.FromPolygons(T.reshape(-1, 3).tolist(), np.arange(len(T) * 3).reshape(-1, 3).tolist(), all_triangles=True)
def dans(L, x, y):
    d = 1e9; ins = False
    for i in range(len(L)):
        (a, b), (c, e) = L[i - 1], L[i]; dx, dy = c - a, e - b; t = max(0, min(1, ((x - a) * dx + (y - b) * dy) / (dx * dx + dy * dy))); d = min(d, math.hypot(x - a - dx * t, y - b - dy * t))
        if (b > y) != (e > y) and x < (a - c) * (y - e) / (b - e) + c: ins = not ins
    return d if ins else -d
class Etat:
    def __init__(s, M):
        s.M = M; n = M["n"]; s.n = n; H = np.array(M["h"]).reshape(2 * n + 1, -1); s.H = H; L = M["lim"]; s.ob = []; T = []; tri = 0; F = {}
        for k, V in M["inst"].items():
            f = forme(k); a, _ = fiche(k)
            if a and V: F[a["f"]] = a["mo"]
            for x, y, z, d, q, *_ in V:
                e = dans(L, x, y)
                if a and e > -45: tri += a.get("tri", {}).get("near", 0) if e > -12 else a.get("tri", {}).get("moyen", a.get("tri", {}).get("far", 0))
                if e < -14 or not len(f): continue
                g = math.radians(d); c, si = math.cos(g) * q, math.sin(g) * q; P = np.stack([f[..., 0] * c - f[..., 1] * si + x, f[..., 0] * si + f[..., 1] * c + y, f[..., 2] * q + z], -1); s.ob.append((k, x, y, z, d, q, P)); T.append(P)
        w_ = np.concatenate([np.full(len(P), i) for i, P in enumerate(T)]); T = np.concatenate(T); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(N, axis=1); s.own = w_[l > 1e-7]; T, N = T[l > 1e-7], N[l > 1e-7] / l[l > 1e-7][:, None]; pl = np.abs(N[:, 2]) > .55; s.murs, s.sols, s.tout = mk(T[~pl]), mk(T[pl]), mk(T); s.tri = tri; s.mo = sum(F.values()) + (5.41 if any(k.startswith(("maison_", "caserne_ind", "baraque_ind", "bunker_ind")) for k in M["inst"]) and "plus_dedans" not in F else 0); s.fi = F
    def terre(s, x, y):
        n = s.n; c, r = x + n, y + n; i, j = int(r), int(c)
        if not (0 <= i < 2 * n and 0 <= j < 2 * n): return -9
        a, b = r - i, c - j; H = s.H; return (H[i, j] * (1 - b) + H[i, j + 1] * b) * (1 - a) + (H[i + 1, j] * (1 - b) + H[i + 1, j + 1] * b) * a
    def pied(s, x, y, z): h = s.sols.ray_cast(Vector((x, y, z + .45)), DN, 1.1)[0]; g = s.terre(x, y); h = -99 if h is None else h.z; return max(h, g) if g < z + .45 and g > z - .7 or h > -90 else None
    def libre(s, x, y, z): return not any(s.murs.find_nearest(Vector((x, y, z + k)), .285)[0] is not None for k in (.55, 1., 1.45)) and s.sols.ray_cast(Vector((x, y, z + .5)), UP, 1.25)[0] is None
    def marche(s, q=.25):
        L = s.M["lim"]; I = lambda x, y, z: (round(x / q), round(y / q), round(z / .5)); st = []; vu = {}
        for x, y in (s.M["A"], s.M["B"]):
            for r in (0, .5, 1, 1.5, 2):
                p = next(((x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 6.28, 8) if s.libre(x + r * math.cos(a), y + r * math.sin(a), s.terre(x + r * math.cos(a), y + r * math.sin(a)))), None)
                if p: p = (round(p[0] / q) * q, round(p[1] / q) * q); z = s.terre(*p); st.append((*p, z)); vu[I(*p, z)] = (*p, z); break
        s.departs = len(st); D_ = {}
        while st:
            x, y, z = st.pop()
            for dx, dy in ((q, 0), (-q, 0), (0, q), (0, -q)):
                u, v = x + dx, y + dy; k = (round(u / q), round(v / q)); d = D_.get(k)
                if d is None: d = D_[k] = dans(L, u, v)
                if d < .3: continue
                h = s.pied(u, v, z)
                if h is None or h - z > .43 or z - h > 1.6: continue
                k = I(u, v, h)
                if k in vu or not s.libre(u, v, h): continue
                vu[k] = (u, v, h); st.append((u, v, h))
        s.vu = np.array(list(vu.values())); g = np.array([p[2] - s.terre(p[0], p[1]) for p in s.vu]); s.bas = {(round(p[0] / q), round(p[1] / q)) for p, e in zip(s.vu, g) if e < 1.3}; s.haut = {(round(p[0] / q), round(p[1] / q), round(p[2] / 1.)) for p, e in zip(s.vu, g) if e >= 1.3}; return s
def amas(C, q=.25, mini=12):
    """Groups of cells: (middle, m2)."""
    C = set(C); out = []
    while C:
        P = [C.pop()]; G = []
        while P:
            a = P.pop(); G.append(a)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1): b = (a[0] + dx, a[1] + dy); b in C and (C.discard(b), P.append(b))
        len(G) >= mini and out.append((round(sum(p[0] for p in G) / len(G) * q, 1), round(sum(p[1] for p in G) / len(G) * q, 1), round(len(G) * q * q, 1)))
    return sorted(out, key=lambda v: -v[2])
def masque(E, q=.2):
    n = int(2 * E.n / q); M = {}
    for i, (k, x, y, z, d, s, P) in enumerate(E.ob):
        w = np.linspace(0, 1, 40)[:, None, None]; Q = np.concatenate([(P[:, a] * (1 - w) + P[:, b] * w).reshape(-1, 3) for a, b in ((0, 1), (1, 2), (2, 0))]); g = E.terre(x, y); Q = Q[(Q[:, 2] > g + .3) & (Q[:, 2] < g + 1.7)]; M[i] = set(map(tuple, np.unique(((Q[:, :2] + E.n) / q).astype(int), axis=0).tolist()))
    own = {}; R = {}
    for i, C in M.items():
        for c in C: own.setdefault(c, []).append(i)
    for c, L in own.items():
        for a in range(len(L)):
            for b in range(a): k = tuple(sorted((L[a], L[b]))); R[k] = R.get(k, 0) + 1
    return R
def vues(E, P, D):
    out = np.zeros((len(P), len(D)))
    for i, (x, y) in enumerate(P):
        o = Vector((x, y, E.terre(x, y) + 1.6))
        for j, d in enumerate(D): h = E.tout.ray_cast(o, d, 90.)[3]; out[i, j] = 90 if h is None else h
    return out
for m in sys.argv[3:]:
    a, b = Etat(A_[m]).marche(), Etat(B_[m]).marche(); R = dict(map=m); L = A_[m]["lim"]; f = []; q = .25
    R["sol_m2"] = [round(len(s.bas) * q * q) for s in (a, b)]; R["etages_m2"] = [round(len(s.haut) * q * q) for s in (a, b)]; r = len(b.bas) / max(1, len(a.bas)) - 1; R["ecart"] = round(r * 100, 1); abs(r) <= .03 or f.append(f"ground {r * 100:+.1f} %"); R["perdu"] = amas(a.bas - b.bas)[:8]; R["gagne"] = amas(b.bas - a.bas)[:8]; g = lambda s: {c[:2] for c in s.haut}; R["perdu_haut"] = amas(g(a) - g(b))[:5]; R["gagne_haut"] = amas(g(b) - g(a))[:5]
    for n, p in (("A", L and A_[m]["A"]), ("B", A_[m]["B"]), *((f"site {i}", p) for i, p in enumerate(A_[m]["sites"]))):
        F = [sum((round((p[0] + u) / q), round((p[1] + v) / q)) in s.bas for u in np.arange(-2, 2.1, .5) for v in np.arange(-2, 2.1, .5)) for s in (a, b)]; F[1] >= min(30, F[0] * .8) or f.append(f"{n}: free places {F}")
    AO = np.array([o[1:4] for o in a.ob]); frere = []; pris = set()
    for o in b.ob: d_ = np.abs(AO - np.array(o[1:4])); d_ = d_[:, 0] + d_[:, 1] + d_[:, 2] * .4; k = next((int(q_) for q_ in np.argsort(d_)[:6] if d_[q_] < .35 and int(q_) not in pris), None); pris.add(k); frere.append(k)
    mb = masque(b); old = masque(a); ch = []
    for (i, j), n in mb.items(): p, s_ = b.ob[i], b.ob[j]; o = 0 if frere[i] is None or frere[j] is None else old.get(tuple(sorted((frere[i], frere[j]))), 0); n > max(3, o * 1.4 + 4) and ch.append((p[0], s_[0], round(p[1], 2), round(p[2], 2), round(s_[1], 2), round(s_[2], 2), n, o))
    R["croises"] = sorted(ch, key=lambda v: -v[6])[:14]
    air = []
    for i_, (k, x, y, z, d, s_, P) in enumerate(b.ob):
        if frere[i_] is not None and not k.startswith(("maison_", "vie_")) or dans(L, x, y) < 0: continue
        fi = fiche(k)[0]; p = fi.get("pied") or [fi["bo"][i] for i in (0, 1, 3, 4)]; e = math.radians(d); T = [b.terre(x + u * math.cos(e) - v * math.sin(e), y + u * math.sin(e) + v * math.cos(e)) - z for u in (p[0], p[2]) for v in (p[1], p[3])]; lim = .3 if k.startswith("vie_") else .6
        (max(T) > lim or min(T) < -lim) and air.append((k, round(x, 1), round(y, 1), round(min(T), 2), round(max(T), 2)))
    R["en_l_air"] = air[:10]
    P = [(x, y) for x in np.arange(-48, 48.1, 3) for y in np.arange(-48, 48.1, 3) if (round(x / q), round(y / q)) in a.bas and (round(x / q), round(y / q)) in b.bas and abs(a.terre(x, y) - b.terre(x, y)) < .3]; DIR = [Vector((math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 2 * math.pi, 41)[:-1]]; va, vb = vues(a, P, DIR), vues(b, P, DIR)
    for i, (x, y) in enumerate(P):
        for j, d in enumerate(DIR):
            e = next((t for t in np.arange(1, 90, 1.) if dans(L, x + d.x * t, y + d.y * t) < 0), 90); va[i, j], vb[i, j] = min(va[i, j], e), min(vb[i, j], e)
    dl = vb - va; W = sorted(((round(float(dl[i, j]), 1), round(float(vb[i, j])), [float(v) for v in P[i]], round(math.degrees(math.atan2(DIR[j].y, DIR[j].x)))) for i, j in zip(*np.where(dl > 5))), reverse=True); R["vues_plus_longues"] = [len(W), len(P) * len(DIR), W[:8]]; qui = {}
    for i, j in zip(*np.where(dl > 5)): x, y = P[i]; t_ = a.tout.ray_cast(Vector((x, y, a.terre(x, y) + 1.6)), DIR[j], 90.)[2]; k = "?" if t_ is None else (lambda o: f"{o[0]} {o[1]:.0f} {o[2]:.0f}")(a.ob[a.own[t_]]); qui[k] = qui.get(k, 0) + 1
    R["vues_ouvertes_par"] = sorted(qui.items(), key=lambda v: -v[1])[:6]; R["vues_plus_courtes"] = int((dl < -5).sum()); R["vue_moyenne"] = [round(float(v.mean()), 1) for v in (va, vb)]
    LV = P[::max(1, len(P) // 12)][:12]
    par = {}
    def dessin(M):
        t = 0; par.clear()
        for k, V in M["inst"].items():
            f_ = fiche(k)[0]
            if not f_ or not f_.get("tri"): continue
            q_ = f_["tri"]; n_, m_, l_ = q_.get("near", 0), q_.get("moyen"), q_.get("far", q_.get("near", 0)); pr = 46 * (min(1, max(.6, math.sqrt(22e3 / max(1, n_)))) if m_ else 1)
            t0 = t
            for x, y, *_ in V:
                for u, v in LV: e_ = math.dist((x, y), (u, v)); t += n_ + (q_.get("in", 0) + q_.get("meuble", 0)) * (e_ < 30) if e_ < pr else m_ if m_ and e_ < pr * 2.2 else l_
            par[k] = round((t - t0) / len(LV))
        return t / len(LV)
    a.tri, b.tri = dessin(A_[m]), dessin(B_[m]); R["tri"] = [round(a.tri), round(b.tri)]; R["tri_par"] = sorted(par.items(), key=lambda v: -v[1])[:14]; R["mo"] = [round(a.mo, 1), round(b.mo, 1)]; b.tri <= a.tri * 1.25 or f.append(f"triangles {b.tri / a.tri * 100 - 100:+.0f} %"); b.mo <= a.mo * 1.25 or f.append(f"MB {a.mo:.0f} -> {b.mo:.0f}"); len(W) > len(P) * len(DIR) * .02 and f.append(f"{len(W)} longer views"); ch and f.append(f"{len(ch)} crossings"); air and f.append(f"{len(air)} off the ground"); R["fautes"] = f
    json.dump(R, open(D + f"controle_{m}.json", "w")); print(m, "ground", R["sol_m2"], f"{r * 100:+.1f}%", "up", R["etages_m2"], "| views", R["vue_moyenne"], "longer", len(W), "/", len(P) * len(DIR), "| kTri", round(a.tri / 1000), round(b.tri / 1000), "MB", R["mo"], "|", "; ".join(f) or "OK", flush=True)
