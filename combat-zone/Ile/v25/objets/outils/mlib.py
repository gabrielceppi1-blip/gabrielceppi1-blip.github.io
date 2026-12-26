"""Shapes for the shops, the churches and the small things of V2.5. x east, y NORTH, z up, metres.
A corner carries 12 numbers: place, normal, picture, then (roughness, metal, dirt or strength of light, 255)."""
import json, math, os, sys, random
import numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; O = S + "/v25/objets"; sys.path.insert(0, S + "/v22/maisons/outils")
FICHE = json.load(open(O + "/images/fiche.json")); PROD = json.load(open(O + "/images/produits.json")); TRACES = json.load(open(O + "/images/traces.json")); EGLISE = json.load(open(O + "/images/eglise.json")) if os.path.exists(O + "/images/eglise.json") else {}; FRAIS = np.load(O + "/images/frais.npz")
PXM = 2048 / 1.0
class Forme:
    def __init__(s, graine=1): s.T = {}; s.col = []; s.r = random.Random(graine); s.pile = []; s.A = np.eye(3); s.o = np.zeros(3); s.couche = "meuble"; s.garni = []; s.quads = []
    # ----- where one draws -----
    def __call__(s, x=0., y=0., z=0., a=0., ax=0., ay=0.):
        """with F(x, y, z, turn) : everything inside is laid there."""
        c, k = math.cos(math.radians(a)), math.sin(math.radians(a)); Z = np.array([[c, -k, 0], [k, c, 0], [0, 0, 1.]]); c, k = math.cos(math.radians(ax)), math.sin(math.radians(ax)); X = np.array([[1, 0, 0], [0, c, -k], [0, k, c.real]]); c, k = math.cos(math.radians(ay)), math.sin(math.radians(ay)); Y = np.array([[c, 0, k], [0, 1, 0], [-k, 0, c]]); s._n = (Z @ X @ Y, np.array([x, y, z], float)); return s
    def __enter__(s): s.pile.append((s.A, s.o)); A, o = s._n; s.o = s.o + s.A @ o; s.A = s.A @ A; return s
    def __exit__(s, *a): s.A, s.o = s.pile.pop()
    def P(s, p): return np.asarray(p, float) @ s.A.T + s.o
    def tri(s, mat, P, N, U, X=None, c=(140, 0, 0)):
        P = np.asarray(P, float); n = len(P); N = np.broadcast_to(np.asarray(N, float), (n, 3)); C = np.broadcast_to(np.asarray((*c, 255), float), (n, 4)) if np.ndim(c) == 1 else np.asarray(c, float); A = np.concatenate([s.P(P), N @ s.A.T, np.asarray(U, float), C], 1); X = np.asarray(X if X is not None else [(0, i, i + 1) for i in range(1, n - 1)]).reshape(-1, 3); s.T.setdefault((s.couche, mat), []).append(A[X])
    # ----- flat faces -----
    def quad(s, mat, p, reg=None, c=(140, 0, 0), uv=None, n=None):
        """Four corners turning to the left seen from the front, from the bottom left. reg: (u, v, w, h), the picture upright."""
        p = np.asarray(p, float)
        if n is None: n = np.cross(p[1] - p[0], p[2] - p[0]); n = n / (np.linalg.norm(n) or 1)
        if uv is None: u, v, w, h = reg; uv = [(u, v + h), (u + w, v + h), (u + w, v), (u, v)]
        s.tri(mat, p, n, uv, [(0, 1, 2), (0, 2, 3)], c)
    def coupe(s, reg, a, b, m):
        """A piece of a x b metres cut anywhere in a picture that covers m metres in width."""
        u, v, w, h = reg; ka, kb = min(1, a / m), min(1, b / (m * h / w)); x, y = s.r.random() * (1 - ka), s.r.random() * (1 - kb); return (u + w * x, v + h * y, w * ka, h * kb)
    def boite(s, lo, hi, reg="blanc", f="xXyYZ", c=(120, 0, 30), m=1.0, mat="mag_fiche", ch=0., sens=None):
        """A box. reg: name of a picture of the sheet or a dict face -> name (whole picture on this face with '='). ch: rounded edges."""
        (x0, y0, z0), (x1, y1, z1) = lo, hi; e = ch; Q = {"y": [(x0 + e, y0, z0), (x1 - e, y0, z0), (x1 - e, y0, z1 - e), (x0 + e, y0, z1 - e)], "Y": [(x1 - e, y1, z0), (x0 + e, y1, z0), (x0 + e, y1, z1 - e), (x1 - e, y1, z1 - e)], "x": [(x0, y1 - e, z0), (x0, y0 + e, z0), (x0, y0 + e, z1 - e), (x0, y1 - e, z1 - e)], "X": [(x1, y0 + e, z0), (x1, y1 - e, z0), (x1, y1 - e, z1 - e), (x1, y0 + e, z1 - e)], "Z": [(x0 + e, y0 + e, z1), (x1 - e, y0 + e, z1), (x1 - e, y1 - e, z1), (x0 + e, y1 - e, z1)], "z": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)]}
        for g in f:
            q = np.array(Q[g], float); r = reg.get(g, reg.get("*")) if isinstance(reg, dict) else reg; plein = r.startswith("="); R = s.reg(r.lstrip("="), mat); a, b = np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[3] - q[0])
            if not plein: R = s.coupe(R, a, b, m)
            s.quad(mat, q, R, c)
        if e:
            R = s.reg(reg if isinstance(reg, str) else reg.get("*", "blanc"), mat).__iter__(); u, v, w, h = R; uv = [(u + w * .3, v + h * .5)] * 4; k = [(x0 + e, y0, x1 - e, y0, 0, -1), (x1, y0 + e, x1, y1 - e, 1, 0), (x1 - e, y1, x0 + e, y1, 0, 1), (x0, y1 - e, x0, y0 + e, -1, 0)]; w_ = .7071
            for i, (a, b, d, g, nx, ny) in enumerate(k):
                s.tri(mat, [(a, b, z1 - e), (d, g, z1 - e), (d - nx * e, g - ny * e, z1), (a - nx * e, b - ny * e, z1)], [(nx, ny, .2), (nx, ny, .2), (nx * .2, ny * .2, 1), (nx * .2, ny * .2, 1)], uv, [(0, 1, 2), (0, 2, 3)], c); q = k[(i + 1) % 4]; s.tri(mat, [(d, g, z0), (q[0], q[1], z0), (q[0], q[1], z1 - e), (d, g, z1 - e)], [(nx, ny, 0), (q[4], q[5], 0), (q[4], q[5], 0), (nx, ny, 0)], uv, [(0, 1, 2), (0, 2, 3)], c); s.tri(mat, [(d, g, z1 - e), (q[0], q[1], z1 - e), (d - nx * e, g - ny * e, z1)], [((nx + q[4]) * w_, (ny + q[5]) * w_, .5)] * 3, uv[:3], None, c)
    def reg(s, n, mat="mag_fiche"):
        if not isinstance(n, str): return n
        if mat == "mag_produits": q = PROD["pal"][n]; return q if len(q) == 4 else (q[0], q[1], 0., 0.)
        return TRACES[n] if mat == "mag_traces" else EGLISE[n] if mat in ("mag_eglise", "mag_vitrail", "mag_rais") else FICHE[n]
    # ----- round things -----
    def tube(s, pts, rad, reg="gris", n=5, c=(90, 200, 20), mat="mag_fiche", bouts=False, lisse=True):
        P = np.asarray(pts, float); rad = np.broadcast_to(np.asarray(rad, float), (len(P),)); T = np.gradient(P, axis=0) if len(P) > 2 else np.repeat(P[1:] - P[:1], 2, 0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); A = np.linspace(0, 2 * math.pi, n + 1); u, v, w, h = s.reg(reg, mat); up = np.array((0, 0, 1.) if abs(T[0][2]) < .9 else (1., 0, 0)); V, N, U = [], [], []; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); L = L / max(L[-1], 1.2)
        for i, p in enumerate(P): e = up - T[i] * (up @ T[i]); e /= np.linalg.norm(e) or 1; g = np.cross(T[i], e); d = np.cos(A)[:, None] * e + np.sin(A)[:, None] * g; V.append(p + d * rad[i]); N.append(d); U.append(np.stack([np.full(n + 1, u + w * .1) + A / 6.283 * w * .2, np.full(n + 1, v + h * (.05 + .9 * L[i]))], 1))
        m = n + 1; X = [q for i in range(len(P) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]; s.tri(mat, np.concatenate(V), np.concatenate(N), np.concatenate(U), X, c)
        if bouts:
            for i, g in ((0, -1), (-1, 1)): s.tri(mat, V[i][:-1][::g], T[i] * g, U[i][:-1], None, c)
    def tour(s, prof, reg="gris", n=12, c=(120, 0, 20), mat="mag_fiche", o=(0, 0, 0), uv=None, lid=None, fond=False):
        """Turned on a lathe: [(radius, height)…]; a None between two points breaks the smoothing. uv: whole picture round it; lid: (picture square) for the top."""
        A = np.linspace(-math.pi, math.pi, n + 1) - math.pi / 2; u, v, w, h = s.reg(reg, mat) if uv is None else uv; seg, cur = [], []
        for q in prof:
            if q is None: seg.append(cur); cur = [cur[-1]]
            else: cur.append(q)
        seg.append(cur); zt = [q[1] for q in prof if q]; z0, z1 = min(zt), max(zt); m = n + 1
        for g in seg:
            V, N, U = [], [], []
            for i, (a, b) in enumerate(g): p, q = g[max(0, i - 1)], g[min(len(g) - 1, i + 1)]; d = (q[1] - p[1], -(q[0] - p[0])); l = math.hypot(*d) or 1; V.append(np.stack([o[0] + np.cos(A) * a, o[1] + np.sin(A) * a, np.full(m, o[2] + b)], 1)); N.append(np.stack([np.cos(A) * d[0] / l, np.sin(A) * d[0] / l, np.full(m, d[1] / l)], 1)); f = (b - z0) / max(z1 - z0, 1e-6); U.append(np.stack([u + w * np.linspace(0, 1, m), np.full(m, v + h * (1 - f))], 1) if uv is not None else np.full((m, 2), (u + w * .5, v + h * .5)) if mat == "mag_produits" else np.stack([u + w * (.1 + .8 * np.abs(np.linspace(-1, 1, m))), np.full(m, v + h * (.95 - .9 * f))], 1))
            X = [q for i in range(len(g) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]; s.tri(mat, np.concatenate(V), np.concatenate(N), np.concatenate(U), X, c)
        if lid is not None: a, b = [q for q in prof if q][-1]; u, v, w, h = lid if not isinstance(lid, str) else s.reg(lid, mat); s.tri(mat, [(o[0] + math.cos(t) * a, o[1] + math.sin(t) * a, o[2] + b) for t in A[:-1]], (0, 0, 1), [(u + w * (.5 + .49 * math.cos(t)), v + h * (.5 - .49 * math.sin(t))) for t in A[:-1]], None, c)
    def modele(s, n, mat="mag_frais", e=1., c=(130, 0, 10), centre=False):
        """A light free model of the sheet of fresh things."""
        P, N, U = FRAIS[n + "_P"] * e, FRAIS[n + "_N"], FRAIS[n + "_U"]; s.tri(mat, P - ([0, 0, P[:, 2].max() / 2] if centre else 0), N, U, np.arange(len(P)), c)
    def marque(s, n, x, y, w, h=None, a=0, z=.004, c=(200, 0, 0)):
        """A mark lying on the ground."""
        r = TRACES[n]; h = h or w * r[3] / r[2]
        with s(x, y, z + s.r.random() * .003, a): s.quad("mag_traces", [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], r, c)
    # ----- what stops people -----
    def bute(s, lo, hi, f="xXyYZ"):
        (x0, y0, z0), (x1, y1, z1) = lo, hi; Q = {"y": [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], "Y": [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], "x": [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], "X": [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], "Z": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], "z": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)]}
        for g in f: q = s.P(Q[g]); s.col += [q[[0, 1, 2]], q[[0, 2, 3]]]
    def pente(s, p): q = s.P(p); s.col += [q[[0, 1, 2]], q[[0, 2, 3]]] if len(q) == 4 else [q]
    # ----- faces lit by a picture (walls, floors, ceilings) -----
    def face(s, mat, p, reg=None, uv=None, c=(200, 0, 40), dens=12.):
        """p: 4 corners from the bottom left. dens: points of light per metre."""
        p = s.P(p)
        if uv is None: u, v, w, h = reg; uv = [(u, v + h), (u + w, v + h), (u + w, v), (u, v)]
        s.quads.append(dict(m=mat, p=p, uv=np.asarray(uv, float), c=c, d=dens, g=None))
    def compte(s): return {k: sum(len(t) for t in v) for k, v in s.T.items()}
# ---------- our products: one light shape each, copied by the thousands ----------
def produit(id_, simple=False):
    """(P, N, U, X) of one product, standing, its front to the south, middle of its foot at 0."""
    q = PROD["prod"][id_]; F = Forme(1); F.couche = "p"; w, d, h = q["w"] / 100, q["d"] / 100, q["h"] / 100; k = q["k"]; pal = PROD["pal"]; M = dict(mat="mag_produits"); r = w / 2; sol = lambda n: (*pal[n], 0, 0)
    fr = q.get("front"); sd = q.get("side", fr); tp = q.get("top")
    def bx(x0, x1, y0, y1, z0, z1, f="yxXZ" if not simple else "yZ", front=None):
        s_ = (sd[0], sd[1], sd[2], sd[3])
        for g in f:
            p = {"y": [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], "x": [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], "X": [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], "Z": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], "Y": [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)]}[g]; F.quad("mag_produits", p, {"y": fr, "Y": fr, "x": s_, "X": s_, "Z": tp or s_}[g])
    if k == "conserve":
        wr = q["wrap"]; n = 6 if simple else 9; b = .035 * h if h > .06 else .07 * h; z0, z1 = b, h - b; lid = "lid_canette" if "canette" in id_ else "lid_fer"
        if simple: F.tour([(r, 0), (r, h)], n=n, uv=wr, lid=lid, **M)
        else:
            F.tour([(r, .001), (r, z1)], n=n, uv=wr, **M)
            F.tour([(r, z1), (r * .97, h)] if "canette" not in id_ else [(r, z1 - .006), (r * .84, h)], "fer", n=n, lid=lid, **M)
    elif k == "bocal":
        wr = q["wrap"]; n = 6 if simple else 9; inn = {"confit_f": "confit", "confit_c": "citron", "miel": "miel", "cornich": "olive", "sauce_t": "sauce"}[id_]; lid = {"confit_f": "vichy", "confit_c": "vichy", "miel": "or", "cornich": "vert", "sauce_t": "rouge"}[id_]; z1 = h - .017
        if simple: F.tour([(r, 0), (r, z1)], n=n, uv=wr, **M)
        else: F.tour([(r, 0), (r, .022)], inn, n=n, **M); F.tour([(r * 1.004, .022), (r * 1.004, .083)], n=n, uv=wr, **M); F.tour([(r, .083), (r * .86, z1)], inn, n=n, **M)
        F.tour([(r * .9, z1), (r * .9, h)], {"vichy": "rouge", "or": "or", "vert": "vert", "rouge": "rouge"}[lid], n=n, lid="lid_" + lid, **M)
    elif k == "verre":
        wr = q["wrap"]; g = {"huile": "verre_h", "vin_r": "verre_v", "vin_b": "verre_b", "vinaigre": "verre_c"}[id_]; cap = {"huile": "or", "vin_r": "rouge_f", "vin_b": "or", "vinaigre": "noir"}[id_]; n = 5 if simple else 8; a, b = h * .13, h * .49
        if simple: F.tour([(r, 0), (r, h * .60), (r * .4, h * .76), (r * .4, h)], g, n=n, **M)
        else: F.tour([(r, 0), (r, a)], g, n=n, **M); F.tour([(r * 1.006, a), (r * 1.006, b)], n=n, uv=wr, **M); F.tour([(r, b), (r, h * .58), (r * .78, h * .67), (r * .39, h * .77), (r * .37, h * .84)], g, n=n, **M); F.tour([(r * .43, h * .82), (r * .43, h)], cap, n=6, lid=sol(cap), **M)
    elif k == "pet":
        wr = q["wrap"]; g = {"eau": "eau", "eau_p": "eau_v", "soda_c": "soda_c", "soda_o": "soda_o", "soda_k": "soda_k"}[id_]; cap = {"eau": "bleu", "eau_p": "vert", "soda_c": "vert", "soda_o": "jaune", "soda_k": "noir"}[id_]; n = 5 if simple else 8; a, b = h * .40, h * .677
        if simple: F.tour([(r, 0), (r, h * .7), (r * .38, h * .92), (r * .38, h)], g, n=n, **M)
        else: F.tour([(r * .85, 0), (r, .02), (r, a)], g, n=n, **M); F.tour([(r * 1.004, a), (r * 1.004, b)], n=n, uv=wr, **M); F.tour([(r, b), (r * .86, h * .78), (r * .38, h * .93)], g, n=n, **M); F.tour([(r * .38, h * .925), (r * .38, h)], cap, n=6, lid=sol(cap), **M)
    elif k == "flacon":
        co = {"adouc": "lavande", "javel": "blanc", "vaisselle": "vert", "savon_l": "creme", "shamp": "miel"}[id_]; cap = {"adouc": "violet", "javel": "bleu", "vaisselle": "blanc", "savon_l": "olive", "shamp": "brun"}[id_]; W2, D2 = w / 2, d / 2; n = 5 if simple else 8; A = [i * 2 * math.pi / n - math.pi / 2 - math.pi / n for i in range(n)]; sq = lambda t, a, b: (math.copysign(abs(math.cos(t)) ** .55, math.cos(t)) * a, math.copysign(abs(math.sin(t)) ** .55, math.sin(t)) * b); prof = [(1, 0), (1, .72), (.30, .86)]
        for (a, z0), (b, z1) in zip(prof, prof[1:]):
            for i in range(n): p, q_ = A[i], A[(i + 1) % n]; u = [(*sq(p, W2 * a, D2 * a), h * z0), (*sq(q_, W2 * a, D2 * a), h * z0), (*sq(q_, W2 * b, D2 * b), h * z1), (*sq(p, W2 * b, D2 * b), h * z1)]; nn = [np.array([math.cos(t) / W2, math.sin(t) / D2, k_]) for t, k_ in ((p, 0), (q_, 0), (q_, 8 if a > b else 0), (p, 8 if a > b else 0))]; F.tri("mag_produits", u, [v / np.linalg.norm(v) for v in nn], [pal[co]] * 4, [(0, 1, 2), (0, 2, 3)])
        F.quad("mag_produits", [(-W2 * .84, -D2 * 1.03, h * .06), (W2 * .84, -D2 * 1.03, h * .06), (W2 * .84, -D2 * 1.03, h * .66), (-W2 * .84, -D2 * 1.03, h * .66)], fr); F.tour([(W2 * .30, h * .85), (W2 * .30, h)], cap, n=4 if simple else 6, lid=sol(cap), **M)
    elif k == "sachet":
        co = {"farine": "papier", "cafe": "noir", "cafe_d": "rouge_f", "chips": "rouge", "chips_o": "vert", "croq_chat": "violet", "croq_chien": "orange", "pois_s": "bleu_f"}[id_]; e = d / 2; f = id_ in ("chips", "chips_o", "pois_s"); lv = [(0, .12 if f else 1.), (.12, .8 if f else 1.), (.5, 1.), (.82, .75), (1, .06)]; lv = [lv[0], lv[2], lv[4]] if simple else lv
        for (a, p0), (b, p1) in zip(lv, lv[1:]):
            for s_ in ((-1, 1) if not simple else (-1,)):
                xs = [-1, -.62, .62, 1] if not simple else [-1, 1]
                for x0, x1 in zip(xs, xs[1:]):
                    th = lambda x, p_: -s_ * -1 * e * p_ * (1 if abs(x) < .9 else (.25 if not simple else 1)); P_ = [(x0 * w / 2, th(x0, p0), a * h), (x1 * w / 2, th(x1, p0), a * h), (x1 * w / 2, th(x1, p1), b * h), (x0 * w / 2, th(x0, p1), b * h)]; N_ = [((x * .5), s_, .25 if t > .5 else -.1) for x, t in ((x0, a), (x1, a), (x1, b), (x0, b))]; N_ = [np.array(v) / np.linalg.norm(v) for v in N_]; uv = [(fr[0] + fr[2] * (.5 + x / 2), fr[1] + fr[3] * (1 - t)) for x, t in ((x0, a), (x1, a), (x1, b), (x0, b))]; F.tri("mag_produits", P_, N_, uv, [(0, 1, 2), (0, 2, 3)] if s_ < 0 else [(0, 2, 1), (0, 3, 2)])
    elif k == "rouleau": bx(-w / 2, w / 2, -d / 2, d / 2, 0, h)
    elif k == "brique":
        z = h * .86; bx(-w / 2, w / 2, -d / 2, d / 2, 0, z, "yxX" + ("" if simple else "Y"))
        t = tp or fr; F.quad("mag_produits", [(-w / 2, -d / 2, z), (w / 2, -d / 2, z), (w / 2, 0, h), (-w / 2, 0, h)], t); F.quad("mag_produits", [(w / 2, d / 2, z), (-w / 2, d / 2, z), (-w / 2, 0, h), (w / 2, 0, h)], t)
        if not simple: F.tour([(.013, z + .012), (.013, h + .004)], "bleu" if "lait" in id_ else "vert", n=6, o=(.0, -d * .25, 0), lid=sol("bleu" if "lait" in id_ else "vert"), **M)
    else: bx(-w / 2, w / 2, -d / 2, d / 2, 0, h)
    return np.concatenate([t for v in F.T.values() for t in v]).reshape(-1, 12)
def indexe(A):
    q = np.round(A[:, :8], 5); _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); return A[f], inv.ravel()
