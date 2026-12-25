"""COMBAT ZONE 2.5, places of real life: shapes, colours of the points, shade, export in the format of the game.
x east, y NORTH, z up, metres. A point: place 3, normal 3, picture 2 (metres / side), tint, wear, dirt."""
import json, math, os, random, ctypes
import numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; ICI = S + "/v25/decors"; SORTIE = ICI + "/sortie"
COTE = dict(dec_peint=1, dec_lisse=1, dec_toile=1, dec_souple=2, dec_sable=2, dec_ballast=3, dec_bitume=4, dec_dalle=2, dec_terre=3, dec_planches=2, dec_poutre=1.5, dec_zinc=2, dec_objets=1, dec_panneaux=1, dec_feuilles=1, dec_lampe=1,
  kit_moellon=2, kit_pierre_taille=2, kit_brique=2, kit_brique_claire=2, kit_crepi=3, kit_crepi_use=3, kit_planches=2, kit_poutre=1.5, kit_tuile=2, kit_tuile_vieille=2, kit_ardoise=2, kit_zinc=2, kit_bois_peint=.62, kit_fer=1, kit_pierre_seuil=1, sol_asphalte=4, sol_trottoir=2, sol_bordure=1, sol_gravier=2, sol_boue=3)
DEBOUT = {"dec_planches", "dec_poutre", "kit_planches", "kit_poutre", "kit_bois_peint"}      # the grain runs up the picture
def _t(c, a=1): n = f"{c}"; return dict(couleur=f"{n}_col.webp", relief=f"{n}_nor.webp", rugosite_metal=f"{n}_arm.webp", teinte=[1, 1, 1], rugosite=.85, metal=0., verre=False)
MATS = {m: _t(m) for m in COTE}
MATS.update(dec_bitume=_t("sol_asphalte"), dec_dalle=_t("sol_trottoir"), dec_ballast=_t("sol_gravier"), dec_terre=_t("sol_boue"), dec_planches=_t("kit_planches"), dec_poutre=_t("kit_poutre"), dec_zinc=_t("kit_zinc"), dec_peint=_t("dec_rouille"), dec_panneaux=dict(couleur="dec_panneaux_col.webp", teinte=[1, 1, 1], rugosite=.5, metal=0., verre=False), dec_feuilles=dict(couleur="dec_feuilles_col.webp", teinte=[1, 1, 1], rugosite=.7, metal=0., verre=False),
  dec_lisse=dict(teinte=[.5, .5, .5], rugosite=.5, metal=0., verre=False), dec_lampe=dict(teinte=[.8, .78, .7], rugosite=.3, metal=0., verre=False)); MATS["Vitrage glass"] = dict(teinte=[.1, .14, .15], rugosite=.04, metal=0., verre=True)
BLANC, VERT, ROUGE, JAUNE, BLEU, CREME, NOIR, GRISF, GRISC, OXYDE, ORANGE, CIEL, HERBE, OLIVE, OCRE, TURQ, GOMME, ACIER, ACIERM, GALVA, PNOIR, PBLANC, LAIT, HUILE, TAN, CUIR, MOQB, MOQR, STRAT, CUIVRE, CHROME, ROSE = range(32)
# ---------- frames ----------
def T(x=0, y=0, z=0): M = np.eye(4); M[:3, 3] = x, y, z; return M
def Rz(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M = np.eye(4); M[:2, :2] = [[c, -s], [s, c]]; return M
def Rx(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M = np.eye(4); M[1:3, 1:3] = [[c, -s], [s, c]]; return M
def Ry(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M = np.eye(4); M[0, 0], M[0, 2], M[2, 0], M[2, 2] = c, s, -s, c; return M
def E(k, l=None, m=None): M = np.eye(4); M[0, 0], M[1, 1], M[2, 2] = k, l or k, m or k; return M
def repere(o, x, y): x, y = np.array(x, float), np.array(y, float); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, np.cross(x, y), o; return M
def vers(p, q, haut=(0, 0, 1)):
    """A frame at p whose z goes to q."""
    z = np.array(q, float) - np.array(p, float); z /= np.linalg.norm(z); u = np.array(haut, float); u = u if abs(z @ u) < .98 else np.array((0, 1., 0)); x = np.cross(u, z); x /= np.linalg.norm(x); return repere(p, x, np.cross(z, x))
def cintre(pts, r, k=5):
    """A line of points with its corners rounded."""
    P = [np.array(p, float) for p in pts]; out = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]):
        u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); d = min(r, lu * .49, lv * .49); p, q = b + u / lu * d, b + v / lv * d
        for t in np.linspace(0, 1, k + 1): out.append(p * (1 - t) ** 2 + b * 2 * t * (1 - t) + q * t * t)
    return np.array(out + [P[-1]])
def pend(a, b, creux, n=10): t = np.linspace(0, 1, n + 1)[:, None]; P = np.array(a, float) * (1 - t) + np.array(b, float) * t; P[:, 2] -= creux * 4 * t[:, 0] * (1 - t[:, 0]); return P
def rond(x0, y0, x1, y1, r, k=4):
    """A rectangle with round corners, turning to the left."""
    return [(cx + r * math.cos(a), cy + r * math.sin(a)) for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)) for a in np.radians(np.linspace(a0, a0 + 90, k + 1))]
def oreilles(P):
    """Cuts a flat polygon in triangles."""
    P = [tuple(p) for p in P]; I = list(range(len(P))); X = []; ar = lambda a, b, c: (P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0])
    if sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))) < 0: I.reverse()
    g = 0
    while len(I) > 3 and g < 9999:
        g += 1; n = len(I); best = None
        for k in range(n):
            a, b, c = I[k - 1], I[k], I[(k + 1) % n]; s = ar(a, b, c)
            if s <= 1e-12:
                if abs(s) <= 1e-12: best = (9, k); break
                continue
            if any(ar(a, b, i) >= -1e-12 and ar(b, c, i) >= -1e-12 and ar(c, a, i) >= -1e-12 and P[i] not in (P[a], P[b], P[c]) for i in I if i not in (a, b, c)): continue
            q = s / (math.dist(P[a], P[b]) ** 2 + math.dist(P[b], P[c]) ** 2 + math.dist(P[a], P[c]) ** 2)
            if best is None or q > best[0]: best = (q, k)
        if best is None: break
        k = best[1]; a, b, c = I[k - 1], I[k], I[(k + 1) % n]
        if best[0] != 9: X.append((a, b, c))
        I.pop(k)
    if len(I) == 3: X.append(tuple(I))
    return X
OBJ = {}
def objet(n):
    if n not in OBJ: OBJ[n] = np.load(f"{ICI}/log/objp/{n}.npz")
    return OBJ[n]
class B:
    """All that is built of one object. loin: the version seen from afar (what is small is left out)."""
    def __init__(s, graine=0, loin=False, seuil=.22):
        s.r = random.Random(graine); s.g = graine; s.loin = loin; s.seuil = seuil if loin else 0; s.P = {}; s.col = []; s.M = np.eye(4); s.pile = []; s.t, s.us, s.sa = 0, .12, .25; s.lamps = []; s.sols = []; s.couche = "near"
    def __call__(s, *Ms): s.pile.append((s.M, s.t, s.us, s.sa)); s.M = s.M.copy(); [setattr(s, "M", s.M @ m) for m in Ms]; return s
    def __enter__(s): return s
    def __bool__(s): return False
    def __exit__(s, *a): s.M, s.t, s.us, s.sa = s.pile.pop()
    def tri(s, m, P, N, U, X, t=None, us=None, sa=None):
        P = np.asarray(P, float).reshape(-1, 3); n = len(P)
        if s.loin and np.linalg.norm(P.max(0) - P.min(0)) < s.seuil: return
        N = np.broadcast_to(np.asarray(N, float), (n, 3)); M = s.M; W = P @ M[:3, :3].T + M[:3, 3]; d = np.linalg.det(M[:3, :3]); Q = N @ np.linalg.inv(M[:3, :3]); Q = Q / np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-9)
        f = lambda v, d: np.broadcast_to(np.asarray(d if v is None else v, float), (n,))[:, None]; A = np.concatenate([W, Q, np.asarray(U, float).reshape(-1, 2), f(t, s.t), f(us, s.us), f(sa, s.sa)], 1); X = np.asarray(X, int).reshape(-1, 3); X = X[:, ::-1] if d < 0 else X; s.P.setdefault((s.couche, m), []).append(A[X])
    # ----- flat things -----
    def poly(s, m, P, N=None, uv=None, X=None, dec=None, fil=None, two=False, **k):
        """A flat face; corners turn to the left seen from its front."""
        P = np.asarray(P, float); X = X if X is not None else [(0, i, i + 1) for i in range(1, len(P) - 1)]
        if N is None:
            N = np.zeros(3)
            for a, b, c in X: N = N + np.cross(P[b] - P[a], P[c] - P[a])
            N = N / (np.linalg.norm(N) or 1)
        if uv is None: uv = s.uv(m, P, N, dec, fil)
        s.tri(m, P, N, uv, X, **k)
        if two: s.tri(m, P, -np.asarray(N), uv, np.asarray(X)[:, ::-1], **k)
    def uv(s, m, P, N, dec=None, fil=None):
        k = COTE.get(m, 1); a = int(np.argmax(np.abs(N))); i, j = ((1, 2), (0, 2), (0, 1))[a]; u, v = P[:, i], P[:, j]
        if m in DEBOUT:
            f = fil if fil is not None else (0, 1, 2)[int(np.argmax(P.max(0) - P.min(0)))]
            if f == i: u, v = v, u
        d = dec if dec is not None else (s.r.random() * 3, s.r.random() * 3); return np.stack([u + d[0], -(v + d[1])], 1) / k
    def quad(s, m, a, b, c, d, **k): s.poly(m, [a, b, c, d], **k)
    def image(s, m, box, w, h, two=False, ch=0, **k):
        """A rectangle standing in the plane x z, seen from -y, with a piece (u0, v0, u1, v1) of the picture; centre at the origin."""
        u0, v0, u1, v1 = box; s.poly(m, [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], (0, -1, 0), [(u0, v1), (u1, v1), (u1, v0), (u0, v0)], **k)
        if two: s.poly(m, [(w / 2, 0, -h / 2), (-w / 2, 0, -h / 2), (-w / 2, 0, h / 2), (w / 2, 0, h / 2)], (0, 1, 0), [(u0, v1), (u1, v1), (u1, v0), (u0, v0)], **k)
    def box(s, x0, x1, y0, y1, z0, z1, m, ch=0., f="xXyYzZ", fil=None, col=False, dec=None, **k):
        """A box; ch: its edges rounded by so much (they shine as in real life)."""
        if x0 > x1: x0, x1 = x1, x0
        if y0 > y1: y0, y1 = y1, y0
        if z0 > z1: z0, z1 = z1, z0
        if col: s.bloc(x0, x1, y0, y1, z0, z1)
        L, H = (x0, y0, z0), (x1, y1, z1)
        if s.loin and np.linalg.norm(np.subtract(H, L)) < s.seuil: return
        if s.loin: ch = 0
        ch = min(ch, *(.45 * (b - a) for a, b in zip(L, H))); cot = COTE.get(m, 1); D = dec or (s.r.random() * 3, s.r.random() * 3); grand = int(np.argmax(np.subtract(H, L))) if fil is None else fil; P, N, U, X = [], [], [], []
        def pt(ax, sg, a, b):
            i, j = (ax + 1) % 3, (ax + 2) % 3; p = [0, 0, 0]; p[ax] = H[ax] if sg > 0 else L[ax]; p[i] = H[i] - ch if a > 0 else L[i] + ch; p[j] = H[j] - ch if b > 0 else L[j] + ch; return p
        def uv(p, ax):
            i, j = ((1, 2), (0, 2), (0, 1))[ax]; u, v = p[i], p[j]
            if m in DEBOUT and grand == i: u, v = v, u
            return ((u + D[0]) / cot, -(v + D[1]) / cot)
        def add(ps, ns, ax):
            k0 = len(P); P.extend(ps); N.extend(ns); U.extend(uv(p, ax) for p in ps); c = np.cross(np.subtract(ps[1], ps[0]), np.subtract(ps[2], ps[0])); o = [(0, i, i + 1) for i in range(1, len(ps) - 1)]
            if c @ np.sum(ns, 0) < 0: o = [q[::-1] for q in o]
            X.extend(tuple(k0 + i for i in q) for q in o)
        nor = lambda ax, sg: [sg if i == ax else 0 for i in range(3)]; ok = lambda ax, sg: "xyz"[ax] in f and sg < 0 or "XYZ"[ax] in f and sg > 0
        for ax in range(3):
            for sg in (-1, 1):
                if ok(ax, sg): add([pt(ax, sg, -1, -1), pt(ax, sg, 1, -1), pt(ax, sg, 1, 1), pt(ax, sg, -1, 1)], [nor(ax, sg)] * 4, ax)
        if ch > 0:
            for ax in range(3):                      # the edges that run along ax
                i, j = (ax + 1) % 3, (ax + 2) % 3
                for a in (-1, 1):
                    for b in (-1, 1):
                        if not (ok(i, a) and ok(j, b)): continue
                        # face i: its own axes are (j, ax); face j: (ax, i)
                        add([pt(i, a, b, -1), pt(i, a, b, 1), pt(j, b, 1, a), pt(j, b, -1, a)], [nor(i, a)] * 2 + [nor(j, b)] * 2, i)
            for a in (-1, 1):
                for b in (-1, 1):
                    for c in (-1, 1):
                        if ok(0, a) and ok(1, b) and ok(2, c): add([pt(0, a, b, c), pt(1, b, c, a), pt(2, c, a, b)], [nor(0, a), nor(1, b), nor(2, c)], 0)
        s.tri(m, P, N, U, X, **k)
    def cbox(s, w, d, h, m, **k): s.box(-w / 2, w / 2, -d / 2, d / 2, 0, h, m, **k)
    def prisme(s, pts, e, m, ch=0., bouts=True, lisse=35, dos=True, col=False, **k):
        """A flat drawing in x z (turning to the left seen from -y) given a thickness e towards +y; ch: rounded front edge."""
        P = np.asarray(pts, float); n = len(P)
        if np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]) < 0: P = P[::-1]
        if s.loin: ch = 0
        d = np.roll(P, -1, 0) - P; L = np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); d = d / L; nr = np.stack([d[:, 1], -d[:, 0]], 1); pr = np.roll(nr, 1, 0); co = np.sum(nr * pr, 1); mi = nr + pr; mi /= np.maximum(np.linalg.norm(mi, axis=1, keepdims=True), 1e-9); cs = np.maximum(np.sum(mi * nr, 1), .35)[:, None]; q = P - mi * ch / cs; X = oreilles(q) if bouts else []
        d3 = lambda A, y: np.stack([A[:, 0], np.full(len(A), y), A[:, 1]], 1)
        if bouts:
            s.poly(m, d3(q, 0), (0, -1, 0), None, X, **k)
            if dos: s.poly(m, d3(q if ch else P, e), (0, 1, 0), None, [x[::-1] for x in X], **k)
        cot = COTE.get(m, 1); Q, N, U, Y = [], [], [], []; long = 0; c0 = math.cos(math.radians(lisse)); prof = [(q, 0, 1), (P, ch, 0), (P, e - ch, 0), (q, e, 1)] if ch and dos else [(q, 0, 1), (P, ch, 0), (P, e, 0)] if ch else [(P, 0, 0), (P, e, 0)]
        for i in range(n):
            j = (i + 1) % n; k0 = len(Q); na = mi[i] if co[i] > c0 else nr[i]; nb = mi[j] if co[j] > c0 else nr[i]
            for A, y, bi in prof:
                for a, nn, l in ((A[i], na, long), (A[j], nb, long + L[i, 0])): Q.append((a[0], y, a[1])); w = (-1 if y < e / 2 else 1) if bi else 0; N.append((nn[0] * (.7 if bi else 1), w * .7, nn[1] * (.7 if bi else 1))); U.append((y / cot, l / cot) if m in DEBOUT and e < L[i, 0] else (l / cot, y / cot))
            for a in range(len(prof) - 1): o = k0 + a * 2; Y += [(o, o + 2, o + 3), (o, o + 3, o + 1)]
            long += L[i, 0]
        # which way round
        a, b, c = [np.array(Q[i]) for i in Y[len(Y) // 2]]
        if np.cross(b - a, c - a) @ np.array(N[Y[len(Y) // 2][0]]) < 0: Y = [y[::-1] for y in Y]
        s.tri(m, Q, N, U, Y, **k)
    # ----- round things -----
    def tube(s, pts, r, m, n=10, bouts=True, col=False, **k):
        P = np.asarray(pts, float); L = np.linalg.norm(np.diff(P, axis=0), axis=1); P = P[np.r_[True, L > 1e-6]]; r = np.broadcast_to(np.asarray(r, float), (len(P),))
        if s.loin:
            n = 4 if r.max() < .06 else 6
            if r.max() < .007: return
            if len(P) > 6: i = np.unique(np.linspace(0, len(P) - 1, max(3, len(P) // 4)).astype(int)); P, r = P[i], r[i]
        d = np.diff(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); t = np.concatenate([d[:1], d[:-1] + d[1:], d[-1:]]); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); up = np.array((0, 0, 1.)) if abs(t[0, 2]) < .9 else np.array((1., 0, 0)); u = np.cross(up, t[0]); u /= np.linalg.norm(u); A = np.linspace(0, 2 * math.pi, n + 1); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; V, N, U = [], [], []; cot = COTE.get(m, 1)
        for i, p in enumerate(P):
            u = u - t[i] * (u @ t[i]); u /= np.linalg.norm(u); w = np.cross(t[i], u); e = np.cos(A)[:, None] * u + np.sin(A)[:, None] * w; V.append(p + e * r[i]); N.append(e); a, b = A * max(r.max(), .012) / cot, np.full(n + 1, l[i] / cot); U.append(np.stack([a, b], 1))
        h = n + 1; X = [q for i in range(len(P) - 1) for j in range(n) for q in ((i * h + j, i * h + j + 1, (i + 1) * h + j + 1), (i * h + j, (i + 1) * h + j + 1, (i + 1) * h + j))]; s.tri(m, np.concatenate(V), np.concatenate(N), np.concatenate(U), X, **k)
        if bouts:
            for i, g in ((0, -1), (-1, 1)):
                if r[i] > .004: Q = V[i][:-1]; s.tri(m, Q, t[i] * g, (Q - P[i])[:, :2] / cot, [(0, a, a + 1)[::g] for a in range(1, n - 1)], **k)
        if col: s.bcyl(P, r.max())
    def tour(s, prof, m, n=14, a0=0, a1=360, lisse=40, **k):
        """Turned on a lathe round z: (radius, height) from the bottom to the top (outside), sharp corners kept."""
        if s.loin: n = max(5, n // 3)
        A = np.radians(np.linspace(a0, a1, n + 1)); P = np.asarray(prof, float); cot = COTE.get(m, 1); d = np.diff(P, axis=0); l = np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); d = d / l; no = np.stack([d[:, 1], -d[:, 0]], 1); c0 = math.cos(math.radians(lisse)); V, N, U, X = [], [], [], []; h = n + 1; lg = 0; rm = max(P[:, 0].max(), .02)
        for i in range(len(d)):
            a = no[i]; b = no[i]
            if i and no[i] @ no[i - 1] > c0: a = no[i] + no[i - 1]
            if i < len(d) - 1 and no[i] @ no[i + 1] > c0: b = no[i] + no[i + 1]
            k0 = len(V) * h
            for q, w, y in ((P[i], a, lg), (P[i + 1], b, lg + l[i, 0])): w = w / np.linalg.norm(w); V.append(np.stack([np.cos(A) * q[0], np.sin(A) * q[0], np.full(h, q[1])], 1)); N.append(np.stack([np.cos(A) * w[0], np.sin(A) * w[0], np.full(h, w[1])], 1)); U.append(np.stack([A * rm / cot, np.full(h, -y / cot)], 1))
            lg += l[i, 0]
            for j in range(n):
                o = k0 + j
                if P[i, 0] > 1e-6: X.append((o, o + 1, o + h + 1 if P[i + 1, 0] > 1e-6 else o + h))
                if P[i + 1, 0] > 1e-6: X.append((o, o + h + 1, o + h))
        s.tri(m, np.concatenate(V), np.concatenate(N), np.concatenate(U), X, **k)
    def boule(s, r, m, n=12, k_=6, **k): s.tour([(r * math.cos(a), r * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, (k_ if not s.loin else 4) + 1)], m, n, lisse=80, **k)
    def tore(s, R, r, m, n=20, k_=8, a0=0, a1=360, **k): A = np.radians(np.linspace(a0, a1, (n if not s.loin else max(6, n // 3)) + 1)); s.tube(np.stack([np.cos(A) * R, np.sin(A) * R, 0 * A], 1), r, m, k_, bouts=a1 - a0 < 359, **k)
    def nappe(s, f, nu, nv, m, uv=None, two=False, us=None, sa=None, t=None):
        """A surface f(u, v) -> place, u and v from 0 to 1."""
        if s.loin: nu, nv = max(1, nu // 3), max(1, nv // 3)
        u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing="ij"); P = np.array([[f(a, b) for a, b in zip(x, y)] for x, y in zip(u, v)], float); e = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(e[0], e[1]); ln = np.linalg.norm(N, axis=2)
        if (ln < 1e-9).any():                                   # a pole, where a whole side is one point: the mean of its neighbours
            for i, j in zip(*np.where(ln < 1e-9)): v_ = [N[k, l] for k in range(nu + 1) for l in (max(0, j - 1), min(nv, j + 1)) if ln[k, l] > 1e-9] if (ln[:, j] < 1e-9).all() else [N[k, l] for l in range(nv + 1) for k in (max(0, i - 1), min(nu, i + 1)) if ln[k, l] > 1e-9]; N[i, j] = np.sum([w_ / np.linalg.norm(w_) for w_ in v_], 0) if v_ else (0, 0, 1)
        N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9); cot = COTE.get(m, 1)
        if uv is None: lu, lv = np.linalg.norm(P[-1, nv // 2] - P[0, nv // 2]), np.linalg.norm(P[nu // 2, -1] - P[nu // 2, 0]); U = np.stack([u * max(lu, .01) / cot, -v * max(lv, .01) / cot], 2)
        else: U = np.array([[uv(a, b) for a, b in zip(x, y)] for x, y in zip(u, v)], float)
        w = nv + 1; X = [q for i in range(nu) for j in range(nv) for q in ((i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1), (i * w + j, (i + 1) * w + j + 1, i * w + j + 1))]; g = lambda h: None if h is None else (np.array([[h(a, b) for a, b in zip(x, y)] for x, y in zip(u, v)], float).ravel() if callable(h) else h)
        s.tri(m, P.reshape(-1, 3), N.reshape(-1, 3), U.reshape(-1, 2), X, t, g(us), g(sa))
        if two: s.tri(m, P.reshape(-1, 3), -N.reshape(-1, 3), U.reshape(-1, 2), np.array(X)[:, ::-1], t, g(us), g(sa))
    def suit(s, prof, pts, m, haut=(0, 0, 1), ferme=True, bouts=True, lisse=35, **k):
        """A drawing (x to the right, y up) pushed along a line: rails, gutters, rounded roofs. It turns to the left."""
        Q = np.asarray(prof, float); P = np.asarray(pts, float); n = len(Q); h = np.array(haut, float); d = np.diff(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); t = np.concatenate([d[:1], d[:-1] + d[1:], d[-1:]]); t /= np.linalg.norm(t, axis=1, keepdims=True); K = n if ferme else n - 1; e = np.roll(Q, -1, 0) - Q; le = np.maximum(np.linalg.norm(e, axis=1), 1e-9); no = np.stack([e[:, 1], -e[:, 0]], 1) / le[:, None]; c0 = math.cos(math.radians(lisse)); cot = COTE.get(m, 1); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; V, N, U, X = [], [], [], []; R = []
        for i in range(len(P)): x = np.cross(t[i], h); x /= np.linalg.norm(x); R.append((x, np.cross(x, t[i])))
        pa = np.r_[0, np.cumsum(le)]
        for a in range(K):
            b = (a + 1) % n; na = no[a] + no[a - 1] if (ferme or a) and no[a] @ no[a - 1] > c0 else no[a]; nb = no[a] + no[b] if (ferme or a < K - 1) and no[a] @ no[b] > c0 else no[a]; k0 = len(V)
            for i in range(len(P)):
                x, y = R[i]
                for q, w, z in ((Q[a], na, pa[a]), (Q[b], nb, pa[a + 1])): V.append(P[i] + x * q[0] + y * q[1]); w = x * w[0] + y * w[1]; N.append(w / np.linalg.norm(w)); U.append((z / cot, l[i] / cot))
            for i in range(len(P) - 1): o = k0 + i * 2; X += [(o, o + 1, o + 3), (o, o + 3, o + 2)]
        a, b, c = [np.array(V[i]) for i in X[0]]
        if np.cross(b - a, c - a) @ N[X[0][0]] < 0: X = [x[::-1] for x in X]
        s.tri(m, V, N, U, X, **k)
        if bouts and ferme:
            Y = oreilles(Q)
            for i, g in ((0, -1), (-1, 1)):
                x, y = R[i]; F = [P[i] + x * q[0] + y * q[1] for q in Q]; w = np.cross(np.array(F[Y[0][1]]) - F[Y[0][0]], np.array(F[Y[0][2]]) - F[Y[0][0]]); s.poly(m, F, t[i] * g, None, Y if w @ (t[i] * g) > 0 else [q[::-1] for q in Y], **k)
    # ----- objects that were made by others (Poly Haven, CC0) -----
    def objet(s, n, us=.1, sa=.2, t=0, petit=False):
        A = objet(n)["l" if s.loin or petit else "p"].reshape(-1, 8); s.tri("dec_objets", A[:, :3], A[:, 3:6], A[:, 6:8], np.arange(len(A)).reshape(-1, 3), t, us, sa)
    # ----- what stops people -----
    def bute(s, P, X=None):
        P = np.asarray(P, float) @ s.M[:3, :3].T + s.M[:3, 3]; X = X if X is not None else [(0, i, i + 1) for i in range(1, len(P) - 1)]; s.col += [[P[a], P[b], P[c]] for a, b, c in X]
    def bloc(s, x0, x1, y0, y1, z0, z1, f="xXyYzZ"):
        for c, q in dict(Z=((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)), z=((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)), x=((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)), X=((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)), y=((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)), Y=((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0))).items():
            if c in f: s.bute(q)
    def bcyl(s, P, r, n=6):
        for p, q in zip(np.asarray(P, float), np.asarray(P, float)[1:]):
            if np.linalg.norm(q - p) < .02: continue
            M = vers(p, q); L = np.linalg.norm(q - p); A = [i * 2 * math.pi / n for i in range(n + 1)]
            with s(M):
                for a, b in zip(A, A[1:]): s.bute([(r * math.cos(a), r * math.sin(a), 0), (r * math.cos(b), r * math.sin(b), 0), (r * math.cos(b), r * math.sin(b), L), (r * math.cos(a), r * math.sin(a), L)])
                s.bute([(r * math.cos(a), r * math.sin(a), L) for a in A[:-1]])
    def compte(s): return sum(len(a) for v in s.P.values() for a in v)
# ---------- shade, export ----------
_o = ctypes.CDLL(ICI + "/outils/ombre.so"); _f = np.ctypeslib.ndpointer(np.float32, flags="C")
_o.ombre.argtypes = [_f, ctypes.c_int, _f, _f, ctypes.c_int, ctypes.c_int, ctypes.c_float, ctypes.c_int, _f]
SANS = ("Vitrage glass", "dec_feuilles", "dec_lampe")
def ombres(K, rayons=20, porte=1.8, sol=True):
    F = [K[k][..., :3].reshape(-1, 9) for k in K if k[1] not in SANS]; tri = np.ascontiguousarray(np.concatenate(F) if F else np.zeros((0, 9)), np.float32); out = {}
    for k, A in K.items():
        P, N = A[..., :3].reshape(-1, 3), A[..., 3:6].reshape(-1, 3); c = np.repeat(A[..., :3].mean(1), 3, 0); v = c - P; l = np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); Q = P + v * np.minimum(.10, .03 / l); key = np.round(np.concatenate([P * 100, N * 6], 1)).astype(np.int64); _, fi, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); q, n = np.ascontiguousarray(Q[fi], np.float32), np.ascontiguousarray(N[fi], np.float32); r = np.zeros(len(fi), np.float32); _o.ombre(tri, len(tri), q, n, len(fi), rayons, porte, int(sol), r); out[k] = r[inv.ravel()].reshape(-1, 3)
    return out
class Paquet:
    def __init__(s): s.blob = bytearray(); s.assets = {}; s.mats = {}; s.info = []
    def store(s, a):
        while len(s.blob) % 4: s.blob.append(0)
        k = len(s.blob); s.blob.extend(np.ascontiguousarray(a).tobytes()); return k
    def part(s, m, A, O):
        A = A.reshape(-1, 11); C = np.stack([np.clip(A[:, 9], 0, 1) * 255, np.clip(A[:, 10], 0, 1) * 255, np.clip(O.reshape(-1) * 1.12, 0, 1) * 255, A[:, 8]], 1); q = np.concatenate([np.round(A[:, :3], 4), np.round(A[:, 3:6], 2), np.round(A[:, 6:8], 4), np.round(C / [8, 8, 8, 1])], 1); _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); c = A[f]; mn, mx = c[:, :3].min(0), c[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); x = inv.reshape(-1, 3); x = x[(x[:, 0] != x[:, 1]) & (x[:, 1] != x[:, 2]) & (x[:, 0] != x[:, 2])].ravel()
        ps = np.zeros((len(c), 4), np.uint16); ps[:, :3] = np.round((c[:, :3] - mn) / sz * 65535); nn = np.zeros((len(c), 4), np.int8); nn[:, :3] = np.round(np.clip(c[:, 3:6], -1, 1) * 127); ix = x.astype(np.uint32 if len(c) > 65535 else np.uint16)
        d = dict(m=m, n=len(c), i=len(ix), w=int(ix.dtype == np.uint32), p=s.store(ps), r=s.store(nn), u=s.store(c[:, 6:8].astype(np.float32)), x=s.store(ix), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz], c=s.store(np.clip(np.round(C[f]), 0, 255).astype(np.uint8))); s.mats[m] = 1; return d
    def ajoute(s, nom, faire, graine=0, porte=1.8, sol=True, loin=True, seuil=.22, **extra):
        """faire(b) builds the object; twice: near, then far."""
        a = dict(parts={}, lamps=[], plein=1, decor=1); ref = None
        for l in ((False, True) if loin else (False,)):
            b = B(graine, l, seuil); faire(b); K = {k: np.concatenate(v) for k, v in b.P.items()}; O = ombres(K, 20 if not l else 12, porte, sol)
            for (c, m), A in sorted(K.items(), key=lambda q: q[0]): a["parts"].setdefault("far" if l else c, []).append(s.part(m, A, O[(c, m)]))
            if not l: ref = b
        col = np.array(ref.col, np.float32); a["col"] = dict(n=len(col), p=s.store(col.reshape(-1))); a["lamps"] = [[round(float(v), 3) for v in q] for q in ref.lamps]
        P = np.concatenate([np.concatenate(v)[..., :3].reshape(-1, 3) for v in ref.P.values()]); a["taille"] = [round(float(v), 2) for v in (*P.min(0), *P.max(0))]; a.update(extra); s.assets[nom] = a; n = {l: sum(p["i"] // 3 for p in q) for l, q in a["parts"].items()}
        s.info.append((nom, n, len(a["parts"]["near"]), len(col), a["taille"])); print(f"{nom}: {n}, {len(a['parts']['near'])} dessins, {len(col)} col, {a['taille']}", flush=True); return ref
    def ecrit(s, f):
        f = f"{SORTIE}/{f}"; B_ = {n: a.pop("butin") for n, a in s.assets.items() if "butin" in a}; P_ = {n: a.pop("portes") for n, a in s.assets.items() if "portes" in a}; json.dump(dict(assets=s.assets, mats={m: MATS[m] for m in s.mats}, **(dict(butin=B_) if B_ else {}), **(dict(portes=P_) if P_ else {})), open(f + ".json.tmp", "w"), separators=(",", ":")); open(f + ".bin.tmp", "wb").write(s.blob); os.replace(f + ".bin.tmp", f + ".bin"); os.replace(f + ".json.tmp", f + ".json"); print(f"{f}: {len(s.blob) / 1e6:.2f} Mo")
