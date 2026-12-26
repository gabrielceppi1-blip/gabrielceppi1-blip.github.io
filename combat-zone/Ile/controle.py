"""Looks for what stands where it must not. python controle.py <placements.json> <folder of the packs .json/.bin> [ile folder]
On a road, on the track, in the way of the train, floating or sunk, one inside another, before a door, a wire through a house."""
import json, math, os, sys
import numpy as np
HALF, GAUGE, RAILS = 3.3, 2.15, 2.6          # half a road; half the train with a hand to spare; half the bed of the track
PACKS = ("batiments", "objets", "lieux", "village", "rues0", "rues1", "rues2", "rues3", "train", "machines", "soins")
# What belongs to a road or to the track.
OF_ROAD = {"parapet", "pile", "place", "quai", "heliport"}
def rail_part(n): return n.startswith("voie") or n in ("pont_rail", "tunnel")
AUTO = {"voiture", "camion", "car_brule", "camionnette", "fourgon", "fourgon_noir", "ambulance", "break_armee", "break_bleu", "camion_armee", "auto_blanche", "auto_bleue", "auto_rouge", "auto_brulee", "auto_retournee"}
CHECK = {"barriere_rouge", "barriere_grille", "herissons", "sacs_sable", "barriere_b", "barriere", "gabions"}      # checkpoints: one drives between them
LEAF = ("sapin", "arbre", "buisson")
def hull(P):
    P = sorted(set(map(tuple, np.round(P, 2))))
    if len(P) < 3: return P
    def half(Q):
        o = []
        for p in Q:
            while len(o) > 1 and (o[-1][0] - o[-2][0]) * (p[1] - o[-2][1]) - (o[-1][1] - o[-2][1]) * (p[0] - o[-2][0]) <= 0: o.pop()
            o.append(p)
        return o[:-1]
    return half(P) + half(P[::-1])
def shapes(folder):
    """For each object: its outline near the ground (up to 2.2 m), its outline up to 5 m, its lowest and highest points."""
    S = {}
    for f in PACKS:
        if not os.path.exists(f"{folder}/{f}.json"): continue
        J = json.load(open(f"{folder}/{f}.json"))["assets"]; b = open(f"{folder}/{f}.bin", "rb").read()
        for n, a in J.items():
            P = []
            for p in a["parts"].get("near", a["parts"].get("far", [])):
                q = np.frombuffer(b, np.uint16, p["n"] * 4, p["p"]).reshape(-1, 4)[:, :3]; q = q / 65535 * np.array(p["sz"]) + np.array(p["mn"])
                P.append(q)
            P = np.concatenate(P); lo = P[:, 2].min(); foot = P[P[:, 2] < max(lo + .5, .35)]; low = P[(P[:, 2] < 2.2)]; mid = P[(P[:, 2] < 5) & (P[:, 2] > -.2)]
            S[n] = dict(bas=hull(low[:, :2]) if len(low) else [], pied=hull(foot[:, :2]) if len(foot) else [], haut=hull(mid[:, :2]) if len(mid) else [], lo=float(lo), hi=float(P[:, 2].max()))
    return S
def put(q, H): a = math.radians(q[3]); c, s = math.cos(a) * q[4], math.sin(a) * q[4]; return [(q[0] + x * c - y * s, q[1] + x * s + y * c) for x, y in H]
def dense(P, step=.4):
    o = []
    for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
        n = max(1, int(math.hypot(c - a, d - b) / step)); o += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
    return o
class Lines:
    """Distance to a set of broken lines, quickly."""
    def __init__(s, L):
        s.A = np.array([p[:2] for l in L for p in l[:-1]], float); s.B = np.array([p[:2] for l in L for p in l[1:]], float); s.z = np.array([[p[2], q[2]] for l in L for p, q in zip(l, l[1:])], float); s.n = np.array([(k, i) for k, l in enumerate(L) for i in range(len(l) - 1)]); s.D = s.B - s.A; s.l2 = np.maximum((s.D ** 2).sum(1), 1e-9)
    def near(s, x, y):
        t = np.clip(((x - s.A[:, 0]) * s.D[:, 0] + (y - s.A[:, 1]) * s.D[:, 1]) / s.l2, 0, 1); dx, dy = x - s.A[:, 0] - s.D[:, 0] * t, y - s.A[:, 1] - s.D[:, 1] * t; d = np.hypot(dx, dy); i = int(d.argmin()); sg = s.D[i, 0] * (y - s.A[i, 1]) - s.D[i, 1] * (x - s.A[i, 0])
        return float(d[i]), i, float(s.z[i, 0] + (s.z[i, 1] - s.z[i, 0]) * t[i]), 1 if sg > 0 else -1
def inside(p, P):
    k = False
    for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
        if (b > p[1]) != (d > p[1]) and p[0] < (c - a) * (p[1] - b) / (d - b) + a: k = not k
    return k
class Ground:
    def __init__(s, H): s.H, s.h = H, (H.shape[0] - 1) // 2
    def __call__(s, x, y):
        c, r = min(max(x + s.h, 0), 2 * s.h - .01), min(max(s.h - y, 0), 2 * s.h - .01); i, j = int(r), int(c); a, b = r - i, c - j; F = s.H
        return float((F[i, j] * (1 - b) + F[i, j + 1] * b) * (1 - a) + (F[i + 1, j] * (1 - b) + F[i + 1, j + 1] * b) * a)
def track_part(PL):
    """The rails between the two tunnels: outside, they are inside the hills."""
    a, b = PL["rail"]["tunnels"][0][0], PL["rail"]["tunnels"][1][0]; return [q for q in PL["rail"]["voie"] if a - 1 < q[0] < b + 1]
def look(PL, S, ground, houses=()):
    """All the faults: [kind, object, number, x, y, how much]."""
    F = []; R = Lines(PL["routes"]); V = Lines([track_part(PL)])
    for n, L in PL["inst"].items():
        if n not in S or rail_part(n) or n in ("navire", "cargo", "balise") or n.startswith(("chalutier", "bateau", "barque")): continue
        for i, q in enumerate(L):
            if math.hypot(q[0] - PL["duel"][0], q[1] - PL["duel"][1]) < 60: continue
            P = put(q, S[n]["bas"]) or [(q[0], q[1])]; P = dense(P, .6) if len(P) > 2 else P
            if n not in OF_ROAD:
                D = [R.near(*p) for p in P]; d, k, z, _ = min(D); r0 = R.near(*[sum(c) / len(P) for c in zip(*P)])[0]
                if d < HALF and abs(z - q[2]) < 2.5:
                    if n in AUTO or n in CHECK:                                              # room left to drive by, over the whole width
                        t = [R.near(*p) for p in P]; off = [a * c for a, _, _, c in t if a < HALF + 1]; free = max(HALF + min(off), HALF - max(off)); F.append(["auto" if n in AUTO else "barrage", n, i, q[0], q[1], round(free, 2)])
                    else: F.append(["route", n, i, q[0], q[1], round(d, 2)])
                elif r0 < HALF + .6 and abs(z - q[2]) < 2.5 and n not in AUTO and n not in CHECK: F.append(["route", n, i, q[0], q[1], round(r0, 2)])
            P = put(q, S[n]["haut"]) or [(q[0], q[1])]; P = dense(P, .6) if len(P) > 2 else P; m, k, z, _ = min(V.near(*p) for p in P)
            if S[n]["lo"] * q[4] + q[2] < z + 5 and S[n]["hi"] * q[4] + q[2] > z + .1 and n not in ("quai", "heliport"):
                if m < GAUGE: F.append(["train", n, i, q[0], q[1], round(m, 2)])
                elif min(V.near(*p)[0] for p in (put(q, S[n]["bas"]) or [(q[0], q[1])])) < RAILS and n != "feu_passage": F.append(["ballast", n, i, q[0], q[1], round(m, 2)])
            # On the ground? The corners of the foot against the ground under them.
            if n in houses or n.startswith(("rocher", "bois_mort", "grue", "conteneur") + LEAF) or n in ("parapet", "pile", "tunnel", "place", "quai", "perron", "phare", "tuyaux", "caisse", "caisse_armee") or not S[n]["pied"]: continue
            if min(math.hypot(q[0] - x, q[1] - y) for x, y, *_ in PL["inst"]["quai"]) < 34 or q[2] > ground(q[0], q[1]) + 1.6: continue
            g = [ground(*p) for p in put(q, S[n]["pied"])]; b = q[2] + max(S[n]["lo"], -.05) * q[4]
            if b - min(g) > (.42 if n in AUTO or S[n]["hi"] > 2.4 else .3): F.append(["flotte", n, i, q[0], q[1], round(b - min(g), 2), round(b - max(g), 2)])
            if min(g) - b > .15 and n != "gabions": F.append(["enfonce", n, i, q[0], q[1], round(min(g) - b, 2)])
    return F
def deeper(PL, S, ground, folder, doors, houses):
    """One thing inside another, before a door, a wire through a house or too low."""
    from retouches import HOUSES, Isle, cut, gap, solids
    M = solids(folder); FACE = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); D = []; F = []; LINE = ("grillage", "palissade", "muret", "gabions", "cloture_bois", "conteneur")
    for n, L in doors.items():
        for q in PL["inst"].get(n, []):
            for x, y, f in L: u, v = FACE[f]; D.append(put(q, [(x + u * a - v * b, y + v * a + u * b) for a, b in ((.1, -.45), (1.3, -.45), (1.3, .45), (.1, .45))]))
    W = Isle(PL["inst"], S, PL, ground, D, PL["vehicules"]); far = lambda q: math.hypot(q[0] - PL["duel"][0], q[1] - PL["duel"][1]) > 60
    for n, L in PL["inst"].items():
        if n in houses or rail_part(n) or n not in M or n.startswith(HOUSES + LEAF + ("rocher", "bois_mort", "conteneur", "grillage")): continue
        for i, q in enumerate(L):
            if not far(q): continue
            P = W.out(n, q)
            for e in W.around(P):
                if e[1] is q or e[3] is None or e[0] not in M or e[0].startswith(LEAF + ("place", "quai", "heliport", "perron", "rocher", "tunnel")) or rail_part(e[0]) or n.startswith(LINE) and e[0].startswith(LINE) or gap(P, e[2]) > -.08 or abs(e[3] - q[2]) > 4: continue
                k = cut(q, M[n], e[1], M[e[0]])
                if k > .13: F.append(["dedans", f"{n}>{e[0]}", i, q[0], q[1], round(k, 2)])
            if n != "perron" and W.door(n, q) and abs(q[2] - ground(q[0], q[1])) < .6: F.append(["porte", n, i, q[0], q[1], 0])
    H = [(W.out(n, q), q[2] + S[n]["hi"] * q[4], n) for n in houses for q in PL["inst"].get(n, []) if n in S and len(W.out(n, q)) > 2]; T = Lines([track_part(PL)]); R = Lines(PL["routes"])
    for a, b, *k in PL["fils"]:
        for i in range(1, 40):
            t = i / 40; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; z = a[2] + (b[2] - a[2]) * t + 5.75 - (k[0] if k else 1.1) * 4 * t * (1 - t); w = [n for P, h, n in H if z < h and inside((x, y), P)]; d, _, zr, _ = T.near(x, y)
            if w: F.append(["fil", w[0], 0, round(x, 1), round(y, 1), round(z, 2)]); break
            if d < 1.8 and z - zr < 5.3 or R.near(x, y)[0] < HALF and z - R.near(x, y)[2] < 4.2: F.append(["fil bas", "", 0, round(x, 1), round(y, 1), round(z - zr, 2)]); break
    for v in PL["vehicules"]:
        d = T.near(v[1], v[2])[0]
        if d < 4: F.append(["train", v[0], 0, v[1], v[2], round(d, 2)])
    return F
if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan")); from tailles import SIZE
    PL = json.load(open(sys.argv[1])); K = sys.argv[2]; S = shapes(K); G = Ground(np.load((sys.argv[3] if len(sys.argv) > 3 else "ile") + "/hauteur.npy")); doors = json.load(open(K + "/portes.json")); HO = {n for n in PL["inst"] if n in S and (n in doors or n in SIZE)} | {"shop"}
    F = look(PL, S, G, HO) + deeper(PL, S, G, K, doors, HO); by = {}
    for f in F: by.setdefault(f[0], []).append(f[1:])
    for k, L in by.items(): print(k, len(L)); [print("   ", *q) for q in sorted(L, key=lambda q: q[4] if k in ("route", "train", "ballast", "auto", "barrage") else -q[4])]
