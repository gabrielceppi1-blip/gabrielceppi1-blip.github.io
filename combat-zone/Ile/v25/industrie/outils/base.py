"""COMBAT ZONE 2.2, kit of houses: frames, simple shapes, colours of the corners, export in the format of the game.
x east, y NORTH, z up, metres. A point carries 9 numbers: place, normal, picture (metres / side of the picture), tint."""
import json, math, os, sys, random
import numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; ICI = S + "/v25/industrie"; SORTIE = ICI + "/sortie"
COTE = {"ind_tole": 2, "ind_peint": 1.7, "ind_ondulee": 2, "ind_plaques": 2.5, "ind_beton": 3, "ind_beton_use": 2.5, "ind_dalle": 4, "ind_larmee": 1, "ind_toile": .8, "ind_grille_wire": .5, "ind_filet_wire": 2.6, "ind_brique": 2, "ind_brique_claire": 2, "ind_planches": 2, "ind_poutre": 1.5, "ind_bois": .62, "ind_enduit": 3, "ind_fer": 1, "ind_zinc": 2, "ind_verre_wire glass": 1, "ind_signes": 1, "ind_flaque": 1, "ind_lampe": 1, "ind_noir": 1, "sol_asphalte": 4}
# direction of the grain in the picture: 'u' lies along the width, 'v' along the height
FIL = dict(ind_planches="v", ind_poutre="v", ind_bois="v", ind_tole="v")
# the stones of the picture kit_pierre_taille, between their joints (fractions of the picture)
PIERRES = [(.03, .02, .222, .157), (.238, .02, .402, .157), (.418, .017, .636, .158), (.652, .017, .846, .158), (.005, .175, .29, .31), (.307, .175, .75, .31), (.78, .177, .964, .31), (.144, .327, .309, .465), (.324, .327, .491, .461), (.509, .327, .664, .467), (.68, .327, .911, .465), (.137, .485, .344, .619), (.44, .485, .618, .619), (.634, .483, .896, .619), (.022, .637, .189, .737), (.209, .637, .401, .737), (.417, .637, .569, .737), (.744, .637, .996, .737), (.129, .755, .336, .851), (.424, .755, .80, .851), (.182, .873, .493, .99), (.511, .875, .718, .99), (.734, .873, .889, .99)]
class R:
    """A frame: origin and three axes (X right, Y up, Z towards the eye)."""
    __slots__ = ("o", "x", "y", "z")
    def __init__(s, o, x, y, z=None): s.o = np.array(o, float); s.x = np.array(x, float); s.y = np.array(y, float); s.z = np.cross(s.x, s.y) if z is None else np.array(z, float)
    def p(s, a, b, c=0.): return s.o + s.x * a + s.y * b + s.z * c
    def P(s, Q): Q = np.asarray(Q, float); return s.o + Q[:, :1] * s.x + Q[:, 1:2] * s.y + Q[:, 2:3] * s.z
    def a(s, a, b, c=0.): return R(s.p(a, b, c), s.x, s.y, s.z)
    def ry(s, g): c, k = math.cos(g), math.sin(g); return R(s.o, s.x * c - s.z * k, s.y, s.z * c + s.x * k)          # turns round its own upright axis
    def rz(s, g): c, k = math.cos(g), math.sin(g); return R(s.o, s.x * c + s.y * k, s.y * c - s.x * k, s.z)
    def rx(s, g): c, k = math.cos(g), math.sin(g); return R(s.o, s.x, s.y * c + s.z * k, s.z * c - s.y * k)
SOL = R((0, 0, 0), (1, 0, 0), (0, 1, 0))
def coupe(poly, a, b, c):
    """Keeps of a flat polygon (lists of 2D points) the side where a x + b y <= c."""
    out = []; n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]; d, e = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if d <= 1e-9: out.append(p)
        if (d < -1e-9 and e > 1e-9) or (d > 1e-9 and e < -1e-9): t = d / (d - e); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out if len(out) > 2 else []
class Bati:
    """All that is built: triangles by layer and material, what stops people, sources of streaks and of damp."""
    def __init__(s, seed=0, loin=False, moyen=False):
        s.r = random.Random(seed); s.loin = loin; s.moyen = moyen; s.seed = seed; s.T = {}; s.col = []; s.dep = None; s.coul = []; s.humide = []; s.nvit = 0; s.couche = "near"; s.trous = {}; s.dedans = []; s.lampes = []; s.toits = {"ind_ondulee": 1}; s.k_mil = False; s.sol_ext = 0.; s.garni = []; s.simple = False; s.suie = []
    def loc(s, p):
        """Dice that depend only on the place: the same at the three distances."""
        return random.Random(int(round(p[0] * 20)) * 7919 + int(round(p[1] * 20)) * 104729 + int(round(p[2] * 20)) * 1299709 + s.seed)
    def tri(s, mat, P, N, U, t=0, X=None):
        """P: places [n,3], N one normal or n, U [n,2] (already divided), X: triangles."""
        P = np.asarray(P, float); n = len(P)
        if s.dep is not None: P = s.dep(P)
        N = np.broadcast_to(np.asarray(N, float), (n, 3)); A = np.concatenate([P, N, np.asarray(U, float), np.full((n, 1), float(t))], 1)
        X = np.asarray(X if X is not None else [(0, i, i + 1) for i in range(1, n - 1)]); s.T.setdefault((s.couche, mat), []).append(A[X])
    def face(s, r, pts, mat, t=0, fil=None, dec=(0., 0.), n=None, uv=None):
        """A flat face given in the frame r, corners turning to the left when seen from its front. fil: 'x' or 'y' = the grain follows this axis of the FACE."""
        Q = np.asarray(pts, float); Q = Q if Q.shape[1] == 3 else np.concatenate([Q, np.zeros((len(Q), 1))], 1); P = r.P(Q)
        if n is None:
            n = np.cross(P[1] - P[0], P[2] - P[0]); L = np.linalg.norm(n)
            if L < 1e-9 and len(P) > 3: n = np.cross(P[2] - P[0], P[3] - P[0]); L = np.linalg.norm(n)
            if L < 1e-9: return
            n = n / L
        k = COTE.get(mat, 1)
        if uv is None:
            N = np.cross(Q[1] - Q[0], Q[2] - Q[0]); ax = int(np.argmax(np.abs(np.array([n @ r.x, n @ r.y, n @ r.z]))))
            u, v = ((Q[:, 2] * (1 if n @ r.x > 0 else -1) * -1, Q[:, 1]) if ax == 0 else (Q[:, 0], Q[:, 2]) if ax == 1 else (Q[:, 0], Q[:, 1]))
            if fil and mat in FIL and FIL[mat] == ("u" if fil == "y" else "v"): u, v = v, u
            uv = np.stack([u + dec[0], -(v + dec[1])], 1) / k
        s.tri(mat, P, n, uv, t)
    def boite(s, r, x0, x1, y0, y1, z0, z1, mat, f="xXyYzZ", t=0, fil=None, ch=0., dec=None, cz=None):
        """A box in a frame. f: faces wanted. fil: the axis its grain follows ('x','y','z'). ch: chamfer of the edges of the front (Z)."""
        if s.loin or s.moyen or s.simple: ch = 0
        if s.moyen:
            e = sorted((x1 - x0, y1 - y0, z1 - z0))
            if e[2] < .16 or e[1] < .03: return
        d = dec or (s.r.random() * 3, s.r.random() * 3); uvp = None
        if mat == "kit_pierre_taille":                       # one stone of the picture on each stone of the house
            w, h, L = x1 - x0, y1 - y0, z1 - z0
            if w > 1.3 and h < .6 and not s.loin and not s.moyen and not s.simple:
                n = max(2, round(w / .8)); e = [x0 + w * i / n + (s.r.uniform(-.08, .08) if 0 < i < n else 0) for i in range(n + 1)]
                for i in range(n): s.boite(r, e[i] + (.002 if i else 0), e[i + 1] - (.002 if i < n - 1 else 0), y0, y1, z0, z1, mat, f.replace("x", "" if i else "x").replace("X", "" if i < n - 1 else "X"), t, fil, ch, None, cz)
                return
            if h > .6 and w < .6 and not s.loin and not s.moyen and not s.simple:
                n = max(2, round(h / .42)); e = [y0 + h * i / n + (s.r.uniform(-.05, .05) if 0 < i < n else 0) for i in range(n + 1)]
                for i in range(n): s.boite(r, x0, x1, e[i] + (.002 if i else 0), e[i + 1] - (.002 if i < n - 1 else 0), z0, z1, mat, f, t, fil, ch, None, cz)
                return
            if w <= 1.3 and h <= .7 and not s.simple:
                q = [b for b in PIERRES if (b[2] - b[0]) * 2 >= w * .92 and (b[3] - b[1]) * 2 >= h * .92] or [b for b in PIERRES if (b[2] - b[0]) * 2 >= w * .75] or [PIERRES[5], PIERRES[19]]; b = q[s.r.randrange(len(q))]; ku, kv = min(.5, (b[2] - b[0]) / w), min(.5, (b[3] - b[1]) / h); u0, v0 = b[0] + (b[2] - b[0] - ku * w) * s.r.random(), b[1] + (b[3] - b[1] - kv * h) * s.r.random(); lu, lv = b[2] - u0, b[3] - v0
                uvp = lambda Q, g: None if (g in "yY" and L > .36) or (g in "xX" and L > .7) else [(u0 + min(lu, ((z1 - q[2]) % .8 if g in "xX" else q[0] - x0) * ku), v0 + min(lv, ((z1 - q[2]) % .35 if g in "yY" else y1 - q[1]) * kv)) for q in Q]
        a = min(ch, (x1 - x0) / 3, (y1 - y0) / 3); b = min(cz or ch, (z1 - z0) * .8); zf = z1 - b
        def F(q, g, c="Z"): s.face(r, q, mat, t, g, d, uv=(lambda v: v if v is None else np.array(v))(uvp(q, c)) if uvp else None)
        gx, gy, gz = (("y" if fil == "y" else "x"), ("y" if fil == "z" else "x"), ("y" if fil == "y" else "x")) if fil else (None,) * 3
        if "Z" in f: F([(x0 + a, y0 + a, z1), (x1 - a, y0 + a, z1), (x1 - a, y1 - a, z1), (x0 + a, y1 - a, z1)], gz)
        if a:
            F([(x0, y0, zf), (x1, y0, zf), (x1 - a, y0 + a, z1), (x0 + a, y0 + a, z1)], gz); F([(x1, y0, zf), (x1, y1, zf), (x1 - a, y1 - a, z1), (x1 - a, y0 + a, z1)], gz)
            F([(x1, y1, zf), (x0, y1, zf), (x0 + a, y1 - a, z1), (x1 - a, y1 - a, z1)], gz); F([(x0, y1, zf), (x0, y0, zf), (x0 + a, y0 + a, z1), (x0 + a, y1 - a, z1)], gz)
        if "z" in f: F([(x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)], gz)
        if "x" in f: F([(x0, y0, z0), (x0, y0, zf), (x0, y1, zf), (x0, y1, z0)], gx, "x")
        if "X" in f: F([(x1, y0, zf), (x1, y0, z0), (x1, y1, z0), (x1, y1, zf)], gx, "X")
        if "y" in f: F([(x0, y0, z0), (x1, y0, z0), (x1, y0, zf), (x0, y0, zf)], gy, "y")
        if "Y" in f: F([(x0, y1, zf), (x1, y1, zf), (x1, y1, z0), (x0, y1, z0)], gy, "Y")
    def tube(s, pts, rad, mat, n=8, t=0, bouts=False, a0=0., a1=2 * math.pi, ref=None):
        """A pipe along points; a0..a1: only a part of the round (a gutter); ref: which way the angle 0 looks."""
        if s.loin: n = max(3, n // 3)
        if s.moyen:
            if np.max(rad) < .011: return
            n = max(4, n // 2); bouts = False
        P = np.asarray(pts, float); rad = np.broadcast_to(np.asarray(rad, float), (len(P),)); T = np.gradient(P, axis=0) if len(P) > 2 else np.repeat(P[1:] - P[:1], 2, 0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9)
        A = np.linspace(a0, a1, n + 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); k = COTE.get(mat, 1); V, N, U = [], [], []; up = np.array(ref if ref is not None else ((0, 0, 1) if abs(T[0][2]) < .9 else (1, 0, 0)), float)
        for i, p in enumerate(P):
            e = up - T[i] * (up @ T[i]); e /= np.linalg.norm(e) or 1; g = np.cross(T[i], e); d = np.cos(A)[:, None] * e + np.sin(A)[:, None] * g; V.append(p + d * rad[i]); N.append(d); U.append(np.stack([A * max(rad.max(), .02) / k, np.full(n + 1, L[i] / k)], 1))
        m = n + 1; X = [q for i in range(len(P) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]; s.tri(mat, np.concatenate(V), np.concatenate(N), np.concatenate(U), t, X)
        if bouts:
            for i, g in ((0, -1), (-1, 1)): Q = V[i][:-1] if a1 - a0 > 6.2 else V[i]; s.tri(mat, Q[::g], T[i] * g, np.zeros((len(Q), 2)) + np.linspace(0, .05, len(Q))[:, None], t)
    def tour(s, o, prof, mat, n=10, t=0):
        """Something turned on a lathe, standing at o: (radius, height)."""
        if s.loin: n = 4
        if s.moyen: n = max(5, n // 2)
        A = np.linspace(0, 2 * math.pi, n + 1); V, N, U = [], [], []; k = COTE.get(mat, 1); m = n + 1; tour_u = max(.1, round(max(p[0] for p in prof) * 2 * math.pi / k) * k / (2 * math.pi) or .1) if len(prof) else .1
        for i, (a, h) in enumerate(prof): q, w = prof[max(0, i - 1)], prof[min(len(prof) - 1, i + 1)]; d = (w[1] - q[1], -(w[0] - q[0])); l = math.hypot(*d) or 1; V.append(np.stack([o[0] + np.cos(A) * a, o[1] + np.sin(A) * a, np.full(m, o[2] + h)], 1)); N.append(np.stack([np.cos(A) * d[0] / l, np.sin(A) * d[0] / l, np.full(m, d[1] / l)], 1)); U.append(np.stack([A * tour_u / k, np.full(m, -(h if abs(prof[0][1] - prof[-1][1]) > .3 * max(p[0] for p in prof) else h + (prof[0][0] - a)) / k)], 1))
        X = [q for i in range(len(prof) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]; s.tri(mat, np.concatenate(V), np.concatenate(N), np.concatenate(U), t, X)
    # ----- what stops people -----
    def bute(s, P):
        P = np.asarray(P, float)
        for i in range(1, len(P) - 1): s.col.append([P[0], P[i], P[i + 1]])
    def bloc(s, r, x0, x1, y0, y1, z0, z1, f="xXyYzZ"):
        q = lambda *a: r.P(np.array(a, float))
        if "Z" in f: s.bute(q((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)))
        if "z" in f: s.bute(q((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)))
        if "x" in f: s.bute(q((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)))
        if "X" in f: s.bute(q((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)))
        if "y" in f: s.bute(q((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)))
        if "Y" in f: s.bute(q((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)))
    def compte(s): return sum(sum(len(a) for a in v) for k, v in s.T.items())
# ---------- colours of the corners, light of the lamps ----------
SANS = ("ind_verre_wire glass", "ind_signes", "ind_flaque", "ind_filet_wire", "ind_grille_wire", "ind_lampe", "ind_braise")
def bruit(P, f, g=0.):
    x, y, z = P[:, 0] * f + g, P[:, 1] * f + g * 1.7, P[:, 2] * f + g * .6; return (np.sin(x * 1.7 + np.sin(y * 2.3) * 1.3) + np.sin(y * 1.9 + np.sin(z * 2.1 + x) * 1.4) + np.sin(z * 2.7 + np.sin(x * 1.3) * 1.1 + y * .7)) / 6 + .5
def couleurs(B, graine=0, rayons=20):
    """{(layer, material): ([t,3,4] damp, streaks, shade, tint; [t,3,4] light of the lamps)}. B.dedans: boxes under a roof (x0,y0,x1,y1,z0,z1); B.lampes: (x,y,z,(r,g,b),reach,down?)."""
    import bpy
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    K = {k: np.concatenate(v) for k, v in B.T.items()}; F = [k for k in K if k[1] not in SANS]; Tt = np.concatenate([K[k][..., :3] for k in F]); g = 90.; sol = B.sol_ext
    V = Tt.reshape(-1, 3); V = np.concatenate([V, [(-g, -g, sol), (g, -g, sol), (g, g, sol), (-g, g, sol)]]); n = len(Tt) * 3; X = np.arange(n).reshape(-1, 3).tolist() + [[n, n + 1, n + 2], [n, n + 2, n + 3]]; bvh = BVHTree.FromPolygons(V.tolist(), X, all_triangles=True); cast = bvh.ray_cast
    rng = np.random.default_rng(graine); a = (np.arange(rayons) * 2.39996 + rng.random()) % (2 * math.pi); h = np.sqrt((np.arange(rayons) + .5) / rayons); D0 = np.stack([np.cos(a) * h, np.sin(a) * h, np.sqrt(1 - h * h)], 1); out = {}; BX = np.array(B.dedans or [(9e9,) * 6]); LA = B.lampes
    dans = lambda x, y, z: any(b[0] < x < b[2] and b[1] < y < b[3] and b[4] < z < b[5] for b in B.dedans)
    for k, T in K.items():
        P, N = T[..., :3].reshape(-1, 3), T[..., 3:6].reshape(-1, 3); c = np.repeat(T[..., :3].mean(1), 3, 0); v = c - P; l = np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); Q = P + v * np.minimum(.24, .16 / l) + N * .035
        key = np.round(np.concatenate([P * 50, N * 6], 1)).astype(np.int64); _, fi, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); q, m = Q[fi], N[fi]; s = np.zeros(len(fi)); E = np.zeros((len(fi), 3)); plat = k[1] in ("ind_verre_wire glass", "ind_lampe", "ind_braise")
        if not plat:
            u = np.where(np.abs(m[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); u = np.cross(u, m); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); w = np.cross(m, u); deux = k[1] in ("ind_filet_wire", "ind_grille_wire")
            for i in range(len(fi)):
                o = q[i]; t = 0.
                for d in (D0[:, :1] * u[i] + D0[:, 1:2] * w[i] + D0[:, 2:] * m[i]).tolist():
                    p, _, _, e = cast(o, d, 60.)
                    if e is None: t += 1.
                    elif dans(p[0], p[1], p[2]): t += .09 + .30 * min(1., e / 7)
                    else: t += min(.78, .08 + .70 * e / 2.0)
                s[i] = t / rayons
                for (x, y, z, col, port, bas) in LA:
                    dx, dy, dz = x - o[0], y - o[1], z - o[2]; d2 = dx * dx + dy * dy + dz * dz
                    if d2 > port * port: continue
                    d = math.sqrt(d2) or 1e-6; c_ = (dx * m[i][0] + dy * m[i][1] + dz * m[i][2]) / d
                    if deux: c_ = abs(c_)
                    if c_ <= .02: continue
                    if bas:
                        b = dz / d
                        if b < .18: continue
                        c_ *= min(1., (b - .18) / .35)
                    e = cast(o, (dx / d, dy / d, dz / d), d - .12)[3]
                    if e is None: f = c_ / (d2 + .6) * (1 - (d / port) ** 2) ** 2; f *= 24; E[i] += (col[0] * f, col[1] * f, col[2] * f)
        s = np.clip(1.16 - s * 1.42, 0, 1); s = s[inv]; E = E[inv]; z = P[:, 2] - B.sol_ext; b1, b2 = bruit(P, .9, graine), bruit(P, 2.6, graine * .3); ins = np.zeros(len(P), bool)
        for b in BX: ins |= (Q[:, 0] > b[0]) & (Q[:, 0] < b[2]) & (Q[:, 1] > b[1]) & (Q[:, 1] < b[3]) & (Q[:, 2] > b[4]) & (Q[:, 2] < b[5])
        r = np.clip(1.0 - (z - .02) / (.30 + 1.0 * b1), 0, 1) ** 1.4 * (.45 + .6 * b2) * np.where(ins, .18, 1.) * (1 - .72 * np.clip(N[:, 2], 0, 1))
        if B.toits.get(k[1]): r = np.maximum(r, np.clip((bruit(P, .45, graine + 3) - .60) * 2.6, 0, .6) * (N[:, 2] > .2))
        for x0, y0, x1, y1, z0, z1, f in B.humide: a_ = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1) & (P[:, 2] > z0) & (P[:, 2] < z1); r = np.maximum(r, a_ * f * (.45 + .7 * b2))
        c_ = np.zeros(len(P))
        for x0, y0, x1, y1, zb, zh, f in B.coul: a_ = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1) & (P[:, 2] < zh + .02) & (P[:, 2] > zb); c_ = np.maximum(c_, a_ * f * np.clip((P[:, 2] - zb) / max(zh - zb, .01), 0, 1) * (.5 + .7 * b2))
        out[k] = (np.stack([np.clip(r, 0, 1) * 255, np.clip(c_, 0, 1) * 255, s * 255, T[..., 8].reshape(-1)], 1).reshape(-1, 3, 4), np.concatenate([np.sqrt(np.clip(E / 4, 0, 1)) * 255, np.zeros((len(E), 1))], 1).reshape(-1, 3, 4) if LA and E.max() > .002 else None)
    return K, out
# ---------- export ----------
class Paquet:
    def __init__(s): s.blob = bytearray(); s.assets = {}; s.mats = {}; s.butin = {}; s.portes = {}
    def store(s, a):
        while len(s.blob) % 4: s.blob.append(0)
        k = len(s.blob); s.blob.extend(np.ascontiguousarray(a).tobytes()); return k
    def part(s, m, T, C=None):
        C, L = C if isinstance(C, tuple) else (C, None)
        A = T.reshape(-1, T.shape[-1])[:, :8]; q = np.concatenate([np.round(A[:, :3], 4), np.round(A[:, 3:6], 2), np.round(A[:, 6:8], 4)] + ([np.round(C.reshape(-1, 4) / [6, 6, 6, 1])] if C is not None else []) + ([np.round(L.reshape(-1, 4) / 6)] if L is not None else []), 1); _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); c = A[f]; mn, mx = c[:, :3].min(0), c[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5)
        ps = np.zeros((len(c), 4), np.uint16); ps[:, :3] = np.round((c[:, :3] - mn) / sz * 65535); nn = np.zeros((len(c), 4), np.int8); nn[:, :3] = np.round(np.clip(c[:, 3:6], -1, 1) * 127); ix = inv.astype(np.uint32 if len(c) > 65535 else np.uint16)
        d = dict(m=m, n=len(c), i=len(ix), w=int(ix.dtype == np.uint32), p=s.store(ps), r=s.store(nn), u=s.store(c[:, 6:8].astype(np.float32)), x=s.store(ix), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz])
        if C is not None: d["c"] = s.store(np.clip(np.round(C.reshape(-1, 4)[f]), 0, 255).astype(np.uint8))
        if L is not None: d["k"] = s.store(np.clip(np.round(L.reshape(-1, 4)[f]), 0, 255).astype(np.uint8))
        s.mats[m] = 1; return d
    def ecrit(s, f, mats):
        json.dump(dict(assets=s.assets, mats={m: mats[m] for m in s.mats if m in mats}, butin=s.butin, portes=s.portes), open(f + ".json.tmp", "w"), separators=(",", ":")); open(f + ".bin.tmp", "wb").write(s.blob); os.replace(f + ".bin.tmp", f + ".bin"); os.replace(f + ".json.tmp", f + ".json")
