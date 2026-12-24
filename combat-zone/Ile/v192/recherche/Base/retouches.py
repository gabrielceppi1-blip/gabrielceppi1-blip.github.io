"""Last look at the island, by measures: nothing on the roads nor on the rails, wires that follow their poles, roads level with the rails where they cross.
Called by placer.py with everything already placed; draws nothing at random, so the rest of the island does not change."""
import json, math, os
import numpy as np
from voie import Track, signals, HALF
from controle import AUTO, CHECK, LEAF, GAUGE, Ground, Lines, dense, hull, inside, put as turned, rail_part, shapes, track_part
HOUSES = ("voie", "quai", "place", "heliport", "pile", "parapet", "perron", "grue", "navire", "cargo", "chalutier", "bateau", "barque", "balise")
def gap(P, Q):
    """Free space between two convex outlines; negative: how deep one is inside the other."""
    best = -1e9
    for A, B in ((P, Q), (Q, P)):
        for (a, b), (c, d) in zip(A, A[1:] + A[:1]):
            l = math.hypot(c - a, d - b)
            if l < 1e-6: continue
            nx, ny = (d - b) / l, -(c - a) / l; best = max(best, min((x - a) * nx + (y - b) * ny for x, y in B))
    return best
def solids(folder):
    """The triangles one bumps into, for each object."""
    from controle import PACKS
    o = {}
    for f in PACKS:
        if not os.path.exists(f"{folder}/{f}.json"): continue
        J, b = json.load(open(f"{folder}/{f}.json"))["assets"], open(f"{folder}/{f}.bin", "rb").read()
        for n, a in J.items():
            if a["col"]["n"]: o[n] = np.frombuffer(b, np.float32, a["col"]["n"] * 9, a["col"]["p"]).reshape(-1, 3, 3).astype(float)
    return o
def cut(q, A, p, B):
    """How far one thing goes into another: the edges of the first shot through the second."""
    def go(t, k, back=False):
        a = math.radians(k[3]); c, s = math.cos(a), math.sin(a); M = np.array(((c, -s, 0), (s, c, 0), (0, 0, 1))); return (t - np.array(k[:3])) @ M / k[4] if back else t @ M.T * k[4] + np.array(k[:3])
    A = A[::max(1, len(A) // 260)]; W = go(A.reshape(-1, 3), q); L = go(W, p, True).reshape(-1, 3, 3); lo, hi = B.reshape(-1, 3).min(0), B.reshape(-1, 3).max(0)
    P = np.concatenate([L[:, 0], L[:, 1], L[:, 2]]); Q = np.concatenate([L[:, 1], L[:, 2], L[:, 0]]); high = np.maximum(P[:, 2], Q[:, 2]) > L[:, :, 2].min() + .25; k = high & (np.minimum(P, Q) < hi).all(1) & (np.maximum(P, Q) > lo).all(1); P, Q = P[k], Q[k]
    if not len(P): return 0.
    D = Q - P; e1, e2 = B[:, 1] - B[:, 0], B[:, 2] - B[:, 0]; best = 0.
    for i in range(0, len(P), 64):
        o, d = P[i:i + 64, None], D[i:i + 64, None]; h = np.cross(d, e2[None]); det = (e1[None] * h).sum(2); ok = abs(det) > 1e-9; f = 1 / np.where(ok, det, 1); s_ = o - B[None, :, 0]; u = f * (s_ * h).sum(2); g = np.cross(s_, e1[None]); v = f * (d * g).sum(2); t = f * (e2[None] * g).sum(2)
        m = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 0) & (t < 1); l = np.linalg.norm(d, axis=2); w = np.minimum(t, 1 - t) * l * m; best = max(best, float(w.max()) if w.size else 0)
    return best * p[4]
class Isle:
    def __init__(s, I, S, PL, ground, doors, V):
        s.I, s.S, s.G, s.V = I, S, ground, V; s.R = Lines(PL["routes"]); s.T = Lines([track_part(PL)]); s.doors = doors; s.cell = {}; s.log = []
        for n, L in I.items():
            for q in L: s.add(n, q)
        for v in V: s.add("voiture", v, v[1:4] + [0, 1])
    def out(s, n, q): P = turned(q, s.S[n]["bas"]) if n in s.S else []; return P if len(P) > 2 else [(q[0] + .2 * a, q[1] + .2 * b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    def add(s, n, q, as_=None):
        w = as_ or q; w = w if as_ is None else [w[0], w[1], 0, w[2], 1]; P = s.out(n, w); e = [n, q, P, w[2] if as_ is None else None]; x, y = [sum(c) / len(P) for c in zip(*P)]; r = max(math.hypot(a - x, b - y) for a, b in P); e += [x, y, r]
        for i in range(int((x - r) // 8), int((x + r) // 8) + 1):
            for j in range(int((y - r) // 8), int((y + r) // 8) + 1): s.cell.setdefault((i, j), []).append(e)
    def drop(s, q):
        for L in s.cell.values(): L[:] = [e for e in L if e[1] is not q]
    def around(s, P):
        x, y = zip(*P); seen = {}
        for i in range(int((min(x) - 1) // 8), int((max(x) + 1) // 8) + 1):
            for j in range(int((min(y) - 1) // 8), int((max(y) + 1) // 8) + 1):
                for e in s.cell.get((i, j), []): seen[id(e)] = e
        return seen.values()
    def hits(s, n, q, room=.12):
        """What a thing would touch there."""
        P = s.out(n, q); o = []
        for e in s.around(P):
            if e[1] is q or rail_part(e[0]) or e[0] in ("heliport", "place", "quai"): continue
            if e[3] is not None and n in s.S and e[0] in s.S and (e[3] + s.S[e[0]]["lo"] > q[2] + s.S[n]["hi"] or e[3] + s.S[e[0]]["hi"] < q[2]): continue
            if gap(P, e[2]) < room: o.append(e)
        return o
    def road(s, n, q): P = dense(s.out(n, q), .5); return min(s.R.near(*p)[0] for p in P + [tuple(q[:2])])
    def track(s, n, q, k="haut"):
        P = turned(q, s.S[n][k]) if n in s.S and len(s.S[n][k]) > 2 else s.out(n, q); return min(s.T.near(*p)[0] for p in dense(P, .5))
    def door(s, n, q): P = s.out(n, q); return any(gap(P, D) < .1 for D in s.doors if math.hypot(D[0][0] - q[0], D[0][1] - q[1]) < 14)
    def flat(s, n, q): g = [s.G(*p) for p in s.out(n, q)]; return max(g) - min(g)
    def good(s, n, q, road=HALF + .15, track=2.75):
        return s.road(n, q) >= road and s.track(n, q) >= track and s.track(n, q, "bas") >= track and not s.door(n, q) and not s.hits(n, q)
    def move(s, n, q, why, reach=7., more=None, road=HALF + .15, track=2.75, angles=(0,), wet=False, level=None):
        """The nearest good place; or nothing."""
        x, y, z, a = q[:4]; best = None; off = z - s.G(x, y); f0 = s.flat(n, q)
        for r in np.arange(.2, reach + .01, .2):
            if best and best[0] < r - .4: break
            for k in range(max(8, int(r * 7))):
                t = 2 * math.pi * k / max(8, int(r * 7)); X, Y = x + r * math.cos(t), y + r * math.sin(t); Z = s.G(X, Y)
                if Z < .6 and not wet or abs(Z - z) > 2.5: continue
                for da in angles:
                    p = [round(float(X), 2), round(float(Y), 2), round(float(Z + off), 3), a + da, *q[4:]]
                    if s.flat(n, p) > (level or max(f0, .35) + .12) or not s.good(n, p, road, track): continue
                    w = r + (more(p) if more else 0)
                    if w < 1e6 and (best is None or w < best[0]): best = (w, p)
        s.drop(q)
        if best: s.log.append((why, n, "de", q[:2], "a", best[1][:2])); q[:] = best[1]; s.add(n, q); return True
        if level: s.add(n, q); return False
        s.log.append((why, n, "ENLEVE", q[:2])); s.I[n].remove(q); return False
def houses_off(I, B, S, up, H, REAL):
    """A house does not stand in the middle of a road: a few steps aside, on ground made flat for it."""
    R = Lines(up); G = Ground(H); H = H.copy(); h = (H.shape[0] - 1) // 2; hard = {id(b): turned(b[:4] + [1], S[b[4]]["bas"]) for b in B if b[4] in S}
    for b in B:
        if b[4] not in S or b[4] == "hangar": continue
        P = hard[id(b)]; d = min(R.near(*p)[0] for p in dense(P, .5))
        if d > 2.: continue
        best = None
        for r in np.arange(.5, 14, .5):
            for k in range(24):
                x, y = r * math.cos(k * math.pi / 12), r * math.sin(k * math.pi / 12); Q = [(u + x, v + y) for u, v in P]
                if min(R.near(*p)[0] for p in dense(Q, .5)) < HALF + .5 or any(gap(Q, o) < 2.5 for i, o in hard.items() if i != id(b) and math.dist(o[0], Q[0]) < 60): continue
                g = [G(*p) for p in Q]; w = r + 2 * (max(g) - min(g)); best = min(best or (9e9,), (w, x, y))
            if best and best[0] < r: break
        if not best: print("RETOUCHE maison SANS PLACE", b); continue
        x, y = best[1:]; z = b[2]; old = b[:2]; q = next(q for q in I[b[4]] if q[0] == round(b[0], 2) and q[1] == round(b[1], 2)); Q = [(u + x, v + y) for u, v in P]; print("RETOUCHE maison", b[4], old, "a", round(b[0] + x, 2), round(b[1] + y, 2))
        for n in ("perron",):
            for o in I.get(n, []):
                if gap(P, [(o[0] + u, o[1] + v) for u, v in ((-.2, -.2), (.2, -.2), (.2, .2), (-.2, .2))]) < 1.3: o[0], o[1] = round(o[0] + x, 2), round(o[1] + y, 2)
        b[0] += x; b[1] += y; q[0], q[1] = round(b[0], 2), round(b[1], 2); hard[id(b)] = Q; level = z - .02
        for i in range(int(h - b[1]) - 20, int(h - b[1]) + 21):
            for j in range(int(b[0] + h) - 20, int(b[0] + h) + 21):
                p = (j - h, h - i); k = 0 if inside(p, Q) else max(0, gap(Q, [(p[0] + u, p[1] + v) for u, v in ((-.01, -.01), (.01, -.01), (.01, .01), (-.01, .01))])); f = 1 if k < 1.6 else 1 - min(1, (k - 1.6) / 4); f = f * f * (3 - 2 * f); rd = min(1, max(0, (R.near(*p)[0] - HALF) / 1.2)); H[i, j] += (level - H[i, j]) * f * rd
    return H
def under_roads(H, up, bridge):
    """The earth never shows through the tar."""
    H = H.copy(); h = (H.shape[0] - 1) // 2; n = 0
    for r, f in zip(up, bridge):
        for k in range(len(r) - 1):
            if f[k] or f[k + 1]: continue
            (x0, y0, z0), (x1, y1, z1) = r[k], r[k + 1]; u, v = x1 - x0, y1 - y0; l = u * u + v * v or 1
            for i in range(int(h - max(y0, y1)) - 3, int(h - min(y0, y1)) + 5):
                for j in range(int(min(x0, x1) + h) - 3, int(max(x0, x1) + h) + 5):
                    x, y = j - h, h - i; t = ((x - x0) * u + (y - y0) * v) / l
                    if not -.1 <= t <= 1.1: continue
                    if math.hypot(x - x0 - u * t, y - y0 - v * t) < 3.5 and -.035 < H[i, j] - z0 - (z1 - z0) * t < .14: H[i, j] = z0 + (z1 - z0) * t - .055; n += 1
    print("RETOUCHE sol sous les routes", n); return H
def fix(I, wires, V, SHOPS, J, H, REAL, SIZE, OUT, DUEL, B, PLACE):
    """Returns the roads, the wires (some with less slack) and the heights of the ground."""
    S = shapes(os.environ.get("CZ_PACKS", OUT)); T = Track(J)
    # The model of the pole stands beside its own origin: here it is worked on as if it were in the middle, and put right at the end.
    OFF = float(np.mean([p[0] for p in S["poteau"]["pied"]])); [S["poteau"].update({k: [(x - OFF, y) for x, y in S["poteau"][k]]}) for k in ("bas", "pied", "haut")]; up = T.roads_up(); G2 = T.ground_up(H, up); G2 = under_roads(houses_off(I, B, S, up, G2, REAL), up, J["bridge"]); old, G = Ground(H), Ground(G2); RAIL = json.load(open(OUT + "/rail.json"))
    PL = dict(routes=up, rail=dict(voie=RAIL["rail"], tunnels=RAIL["tunnels"])); far = lambda q: math.hypot(q[0] - DUEL[0], q[1] - DUEL[1]) > 60
    # The ground has risen beside the crossings: what stands there follows.
    for n, L in I.items():
        for q in L:
            k = G(q[0], q[1]) - old(q[0], q[1])
            if k > .004 and not rail_part(n): q[2] = round(q[2] + k, 3)
    FACE = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); doors = []
    for n, L in REAL.items():
        for q in I.get(n, []):
            for x, y, f in L: u, v = FACE[f]; doors.append(turned(q, [(x + u * a - v * b, y + v * a + u * b) for a, b in ((.1, -.55), (1.5, -.55), (1.5, .55), (.1, .55))]))
    I["feu_passage"] = []; W = Isle(I, S, PL, G, doors, V); mine = I["feu_passage"]
    # The lights of the crossings first: they do not choose, the others make room.
    for x, y, a in signals(T): q = [round(x, 2), round(y, 2), round(G(x, y) - .02, 3), round(a, 1), 1, 0]; mine.append(q); W.add("feu_passage", q)
    houses = {n for n in I if n in S and not n.startswith(HOUSES) and (n in REAL or n in SIZE)}
    # ---------- Poles and wires ----------
    poles = I["poteau"]; at_ = {(q[0], q[1]): q for q in poles}; link = [[at_[tuple(a[:2])], at_[tuple(b[:2])]] for a, b in wires]
    HULLS = [(e[2], e[1][2] + S[e[0]]["hi"] * e[1][4], e[0]) for e in {id(e): e for L in W.cell.values() for e in L if e[0] in houses or e[0] in ("silo", "cheminee", "mirador", "shop")}.values()]
    def through(a, b, sag=1.1):
        """The houses a wire goes through."""
        o = []
        for P, top, n in HULLS:
            if min(math.hypot(P[0][0] - c[0], P[0][1] - c[1]) for c in (a, b)) > 60: continue
            for i in range(1, 30):
                t = i / 30; p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); z = a[2] + (b[2] - a[2]) * t + 5.75 - sag * 4 * t * (1 - t)
                if inside(p, P) and z < top + .4: o.append(n); break
        return o
    def pole_ok(q): return W.road("poteau", q) >= HALF + .7 and W.track("poteau", q) >= 3.6 and W.track("poteau", q, "bas") >= 3.4 and not [e for e in W.hits("poteau", q, .25) if not e[0].startswith("buisson")]
    for r_ in range(2):
        for q in list(poles):
            near = [b if a is q else a for a, b in link if a is q or b is q]; bad = [m for m in near if through(q, m)]
            if pole_ok(q) and not bad: continue
            def cost(p):
                if any(through(p, m) for m in near) or any(math.dist(p[:2], m[:2]) > 47 for m in near): return 1e9
                return abs(W.R.near(p[0], p[1])[0] - 6.4) * .3
            x, y, k = q[0], q[1], len(poles)
            if not (bad and r_ == 0 and pole_ok(q)) and W.move("poteau", q, "poteau", 12., cost, HALF + .7, 3.6): continue
            if q in poles and bad and pole_ok(q): link = [l for l in link if not (l[0] is q and l[1] in bad or l[1] is q and l[0] in bad)]; W.log.append(("fil coupe", q[:2])); continue
            # No place for it: its neighbours are tied together, if nothing is between them.
            link = [l for l in link if l[0] is not q and l[1] is not q]
            if len(near) == 2 and math.dist(near[0][:2], near[1][:2]) < 62 and not through(*near): link.append(near); W.log.append(("fil repris", x, y))
    for q in poles:                                 # the cross arms look along the line
        near = [b if a is q else a for a, b in link if a is q or b is q]
        if near: d = [math.atan2(m[1] - q[1], m[0] - q[0]) for m in near]; d = d[0] if len(d) == 1 else math.atan2(near[1][1] - near[0][1], near[1][0] - near[0][0]); a = math.degrees(d); q[3] = round(a + 180 * round((q[3] - a) / 180), 1)
    fils = []
    for a, b in link:                               # tight where the train goes under
        sag = 1.1
        for i in range(1, 60):
            t = i / 60; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; d, _, z, _ = W.T.near(x, y)
            u, _, zr, _ = W.R.near(x, y)
            if u < HALF + .5: sag = min(sag, max(.3, (a[2] + (b[2] - a[2]) * t + 5.75 - zr - 4.6) / (4 * t * (1 - t))))
            if d < 2.4: sag = min(sag, max(.15, (a[2] + (b[2] - a[2]) * t + 5.75 - z - 5.45) / (4 * t * (1 - t))))
        w = [[q[0], q[1], round(q[2], 2), q[3]] for q in (a, b)]; fils.append(w if sag == 1.1 else w + [round(sag, 2)])
    # ---------- Shops: a step back from the road, with their three things ----------
    for k in SHOPS:
        q = next(q for q in I["shop"] if q[0] == k[0] and q[1] == k[1])
        if W.road("shop", q) >= HALF + .1 and W.track("shop", q) > 2.8: continue
        x, y = q[:2]; mates = [(n, o) for n in ("caisse", "fut", "groupe") for o in I[n] if math.hypot(o[0] - x, o[1] - y) < 5.4]; [W.drop(o) for n, o in mates]
        copy = q[:]
        for lim in (HALF + .1, HALF - .15, HALF - .4):
            if W.road("shop", q) >= lim or W.move("shop", q, "boutique", 6., None, lim, 2.8): break
            q = copy[:]; I["shop"].append(q); W.add("shop", q); W.log.pop()
        for n, o in mates: o[0], o[1] = round(o[0] + q[0] - x, 2), round(o[1] + q[1] - y, 2); o[2] = round(G(o[0], o[1]), 3); W.add(n, o)
        k[:3] = [q[0], q[1], round(q[2], 2)]
    # ---------- Everything else on a road, on the rails or in the way of the train ----------
    for n in list(I):
        if n in houses or n.startswith(HOUSES) or rail_part(n) or n not in S or n in ("poteau", "shop", "feu_passage", "tunnel", "place"): continue
        for q in list(I[n]):
            if not far(q) or abs(q[2] - G(q[0], q[1])) > 2.2: continue
            if n == "monument": continue
            r, t, tb = W.road(n, q), W.track(n, q), W.track(n, q, "bas"); car = n in AUTO or n in CHECK; leaf = n.startswith(LEAF)
            need = -9 if car else HALF + (.45 if n in ("mat_route", "reverbere", "lampadaire") else .05)
            z = W.T.near(q[0], q[1])[2]; under = q[2] + S[n]["hi"] * q[4] > z + .1 and q[2] < z + 5
            if under and (t < (GAUGE + .1 if not leaf else 2.3) or tb < (4.2 if n in AUTO else 2.75)) and not (leaf and n.startswith("buisson") and t > 1.95): W.move(n, q, "voie", 14. if car else 8., (lambda p: 3 * max(0, 3.4 - W.R.near(p[0], p[1])[0])) if car else None, -9 if car else HALF + .1, 4.4 if n in AUTO else 2.9)
            elif r < need and abs(q[2] - W.R.near(q[0], q[1])[2]) < 2: W.move(n, q, "route", 6., None, need + .1)
            elif [e for e in W.hits(n, q, -.02) if e[0] == "feu_passage"]: W.move(n, q, "feu", 9., None, -9 if car else HALF + .1)
    for v in V:                                     # the cars one drives do not wait on the rails
        if v[0] != "pickup": continue
        d = W.T.near(v[1], v[2])[0]; e = [e for e in W.around(W.out("voiture", [v[1], v[2], 0, v[3], 1])) if e[0] == "feu_passage" and gap(W.out("voiture", [v[1], v[2], 0, v[3], 1]), e[2]) < 1.2]
        if d > 9 and not e: continue
        W.drop(v); L = max(up, key=lambda r: -min(math.hypot(p[0] - v[1], p[1] - v[2]) for p in r)); i = min(range(len(L)), key=lambda i: math.hypot(L[i][0] - v[1], L[i][1] - v[2])); best = None
        for j in range(max(2, i - 16), min(len(L) - 2, i + 17)):
            a = math.atan2(L[j + 1][1] - L[j - 1][1], L[j + 1][0] - L[j - 1][0])
            for o in (1.7, -1.7):
                x, y = L[j][0] - math.sin(a) * o, L[j][1] + math.cos(a) * o; q = [x, y, L[j][2], math.degrees(a) - 90, 1]
                if W.T.near(x, y)[0] < 10 or W.hits("voiture", q, .9): continue
                if best is None or abs(j - i) < best[0]: best = (abs(j - i), q)
        if best: q = best[1]; W.log.append(("pick-up", v[1:3], [round(c, 1) for c in q[:2]])); v[1:] = [round(q[0], 2), round(q[1], 2), round(q[3], 1)]
        W.add("voiture", v, v[1:4])
    # ---------- The monument: alone, with room to walk round it ----------
    LIGHT = ("chariot_cafe", "velo", "poubelle_zinc", "cabine_tel", "borne_feu", "terrasse")      # these make room for it
    for q in I.get("monument", []):
        for n, x, y in (("etal_b", 26, -6.5), ("etal_c", 21, -7.5)):
            for o in I[n]:
                if math.hypot(o[0] - x, o[1] - y) < .6: W.drop(o); o[0] = round(o[0] - 2.3, 2); W.add(n, o)
        W.drop(q); q[0], q[1], q[3] = round(PLACE[0] + 2., 2), round(PLACE[1] - 27.7, 2), 180; old = S["monument"]; W.S = {**S, "monument": {**old, "bas": [(x * 1.4, y * 1.4) for x, y in old["bas"]]}}; W.add("monument", q); W.log.append(("monument", q[:2]))
        for e in list(W.around(W.out("monument", q))):
            if e[0] in LIGHT + ("reverbere",) and gap(W.out("monument", q), e[2]) < .1: W.move(e[0], e[1], "pres du monument", 9.)
        W.drop(q); W.S = S; W.add("monument", q)
    # ---------- Sunk under the ground of the quay: the whole pile comes up ----------
    for n in ("conteneur_a", "conteneur_b", "conteneur_c", "caisse", "caisse_b", "fut", "groupe", "caisse_armee", "barriere", "pneu", "carton", "lampadaire"):
        for q in I[n]:
            g = max([G(*p) for p in W.out(n, q)] + [G(q[0], q[1])]) if n.startswith("cont") else G(q[0], q[1])
            if min(math.hypot(q[0] - x, q[1] - y) for x, y in ((44, 356), (338, -170))) < 34 and g > 3.12 and q[2] < 12: q[2] = round(q[2] + (min(G(*p) for p in W.out(n, q)) if n.startswith("cont") else g) - 3.02, 3)
    # ---------- One thing inside another, or before a door ----------
    M = solids(os.environ.get("CZ_PACKS", OUT)); LINE = ("grillage", "palissade", "muret", "gabions", "cloture_bois", "conteneur")
    for n in list(I):
        if n in houses or n.startswith(HOUSES + LEAF[2:] + ("rocher", "bois_mort", "conteneur")) or rail_part(n) or n not in M or n in ("poteau", "feu_passage", "tunnel", "place", "shop", "monument", "grillage", "silo", "cheminee", "tuyaux"): continue
        for q in list(I[n]):
            if not far(q): continue
            P = W.out(n, q); why = None
            for e in W.around(P):
                if e[1] is q or e[0] not in M or e[0].startswith(LEAF + ("place", "quai", "heliport", "perron", "rocher")) or rail_part(e[0]) or (n.startswith(LINE) and e[0].startswith(LINE)) or gap(P, e[2]) > -.08: continue
                w = e[1] if e[3] is not None else [e[1][1], e[1][2], G(e[1][1], e[1][2]), e[1][3], 1]
                if abs(w[2] - q[2]) > 4: continue
                k = cut(q, M[n], w, M[e[0]]); k = max(k, cut(w, M[e[0]], q, M[n])) if e[0] not in houses else k
                if k > .13: why = (e[0], round(k, 2)); break
            if not why and W.door(n, q) and abs(q[2] - G(q[0], q[1])) < .5: why = ("porte", 0)
            if why: W.move(n, q, "dedans " + str(why), 8., None, -9 if n in AUTO | CHECK else HALF + .1)
    # ---------- Room to drive by ----------
    for n, r in enumerate(up):
        for (x0, y0, z0), (x1, y1, z1) in zip(r[2:-3], r[3:-2]):
            a = math.atan2(y1 - y0, x1 - x0); c, s_ = math.cos(a), math.sin(a); B = []
            for e in W.around([(x0 - 4, y0 - 4), (x0 + 4, y0 + 4)]):
                if e[0] in houses or rail_part(e[0]) or e[0].startswith(HOUSES) or e[0].startswith("buisson") or e[3] is not None and abs(e[3] - z0) > 2: continue
                P = [((x - x0) * c + (y - y0) * s_, (y - y0) * c - (x - x0) * s_) for x, y in e[2]]; f = [v for u, v in dense(P, .4) if -.7 < u < .7]
                if f and min(f) < HALF and max(f) > -HALF: B.append((min(f), max(f), e))
            while B:
                B.sort(key=lambda b: b[0]); edge = -HALF; g = 0
                for b in B: g = max(g, b[0] - edge); edge = max(edge, b[1])
                if max(g, HALF - edge) >= 3.05: break
                L = [b for b in B if b[2][0] != "voiture" or len(b[2][1]) == 6]
                if not L: break
                b = min(L, key=lambda b: HALF - min(abs(b[0]), abs(b[1])) if b[0] * b[1] > 0 else -1); B.remove(b); q = b[2][1]; W.move(b[2][0], q, "passage etroit", 7., None, HALF - 1. if b[2][0] in AUTO else HALF + .1) if q in I[b[2][0]] else None
    # ---------- On the slopes ----------
    foot = lambda q: G(*turned(q, [(.67, -9.1)])[0]) - q[2]                     # the watchtowers: the first step of the stairs on the ground
    for q in list(I.get("mirador", [])):
        if abs(foot(q)) < .35: continue
        W.drop(q); best = None
        for da in (0, 180, 90, -90):
            for x in np.arange(-12, 12.1, 1.):
                for y in np.arange(-12, 12.1, 1.):
                    p = [round(q[0] + float(x), 2), round(q[1] + float(y), 2), 0, q[3] + da, *q[4:]]; p[2] = round(G(p[0], p[1]), 3); w = abs(foot(p)) * 3 + .1 * math.hypot(x, y) + (.4 if da else 0)
                    if abs(foot(p)) > .3 or best and w > best[0] or any(not -.9 < G(*k) - p[2] < 1.2 for k in turned(p, [(u, v) for u in (-1.6, 1.4) for v in (-1.6, 1.4)])) or not W.good("mirador", p): continue
                    best = (w, p)
        W.log.append(("mirador", q[:4], "a", best and best[1][:4], round(foot(q), 2))); q[:] = best[1] if best else q; W.add("mirador", q)
    for n in ("abribus_bleu", "portique", "toboggan", "toboggan_tubes", "tourniquet", "table_pique", "botte", "botte_ronde", "cartons", "poubelle_metal", "banc_vert", "banc_bois", "chariot_cafe", "velo", "tricycle", "sacs_sable", "tente", "groupe", "tonneaux", "balisage", "fourgon_noir", "herissons"):
        for q in list(I.get(n, [])):
            if not far(q) or q[2] > G(q[0], q[1]) + 1.6: continue
            g = [G(*p) for p in turned(q, S[n]["pied"])]
            if q[2] - min(g) > .28: q[2] = round(G(q[0], q[1]), 3); W.move(n, q, "de niveau", 9., None, -9 if n in AUTO | CHECK else HALF + .1, 2.9, level=.24)
    for n in ("gabions", "muret", "cloture_bois", "palissade", "grillage"):
        for q in list(I.get(n, [])):
            if not far(q) or q[2] > G(q[0], q[1]) + 2: continue
            g = [G(*p) for p in W.out(n, q)]; k = q[2] - min(g)
            if k < .22: continue
            if n == "gabions" and k < 1.35 or k < .42: q[2] = round(min(g) + .06, 3)
            else: W.drop(q); I[n].remove(q); W.log.append(("pente", n, "ENLEVE", q[:2], round(k, 2)))
    for q in poles: q[3] = round(q[3] + 90, 1); a = math.radians(q[3]); q[0], q[1] = round(q[0] - OFF * math.cos(a), 2), round(q[1] - OFF * math.sin(a), 2)      # the arms across the line
    for l in W.log: print("RETOUCHE", *l)
    return up, fils, G2, RAIL, W
