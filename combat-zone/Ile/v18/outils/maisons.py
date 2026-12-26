"""Opens the houses of the game and furnishes them. One small script per building (plans/<kind>.py) says where the rooms, doors, windows and furniture are; this file does the rest.
Axes of a model: x to the east, y to the NORTH, z up, metres (the grid of voir.cjs shows them). Sides: 's' (y small), 'n', 'e', 'w'.
    from maisons import *
    M = Maison('chalet')
    M.piece(-3.3, -2.7, 3.3, 5.7, z=.58, h=2.75, mur='Lambris', sol='Parquet', plafond='Plafond bois')
    M.porte('s', .25, 1.3, 2.35)            # middle, width, height: the hole, the frame and the leaf that turns
    M.fenetre('s', -2.6, -1.25, 2.1, 3.9)   # from, to, low, high: the painted window becomes a real one
    M.au_mur('lit_a', 'n', -1.5)            # its back against the north wall of the room, middle at x = -1.5
    M.meuble('table_b', 1.2, 1., 30)        # x, y, turn (0: front to the south, 90: front to the EAST, 180: north, 270: west)
    M.lampe('lustre_c', 0, 1.5)
    M.fini()"""
import json, math, os, sys, glob, re
import numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; V = S + "/v18"; PACK = V + "/pack"; CUIT = V + "/cuisson"
os.makedirs(PACK, exist_ok=True); os.makedirs(CUIT, exist_ok=True)
FILES = sorted(glob.glob(S + "/plus17/plus_*.json")) + [S + "/plus17/village.json"] + [f"{S}/ile/sortie/web/{n}.json" for n in ("batiments", "lieux", "rues0", "rues1", "rues2", "rues3", "objets")]
_p = {}
def pack(f):
    if f not in _p: _p[f] = (json.load(open(f)), np.fromfile(f[:-5] + ".bin", np.uint8))
    return _p[f]
def source(name):
    for f in FILES:
        j, b = pack(f)
        if name in j["assets"]: return j["assets"][name], j["mats"], b
    raise KeyError(name)
def corners(p, b):
    """A part of a pack as loose triangles: [t, 3, 8] = place, normal, picture."""
    g = lambda o, n, t: b[o:o + n].view(t)
    P = g(p["p"], p["n"] * 8, np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); N = g(p["r"], p["n"] * 4, np.int8).reshape(-1, 4)[:, :3] / 127.; U = g(p["u"], p["n"] * 8, np.float32).reshape(-1, 2)
    x = g(p["x"], p["i"] * (4 if p["w"] else 2), np.uint32 if p["w"] else np.uint16); return np.concatenate([P[x], N[x], U[x]], 1).reshape(-1, 3, 8)
# ---------- Materials: name -> (picture, relief, colour, roughness, metres covered by one picture) ----------
MATS = {}
def matiere(n, col, rel=None, teinte=None, rug=.85, m=2.): MATS[n] = (col, rel, teinte, rug, m)
for l in """Parquet|herringbone_parquet|1,.94,.86|.6|1.6
Parquet clair|wood_floor|1.05,1,.94|.6|2
Parquet use|wood_floor_worn|1,.95,.88|.75|2
Vieux plancher|old_wood_floor|1.3,1.22,1.14|.8|2.2
Plancher sombre|dark_wooden_planks|1.5,1.38,1.25|.75|2.2
Plancher brut|raw_wooden_floor_01|1,.97,.92|.85|2.2
Carreaux|interior_tiles|1,.98,.95|.4|1.6
Carreaux uses|worn_tile_floor|1.4,1.37,1.32|.6|2
Tomettes|brown_floor_tiles|1,.95,.9|.6|1.6
Lambris|wood_plank_wall|1.6,1.45,1.28|.75|2
Planches de mur|brown_planks_03|1.3,1.2,1.1|.8|2
Planches blanches|white_planks_clean|.92,.90,.85|.7|2
Rondins|wood_trunk_wall|1.3,1.2,1.1|.9|2.4
Mur use|worn_plaster_wall|1,.97,.9|.9|2.5
Mur blanc|white_stucco_02|.95,.93,.88|.9|2.5
Mur vert|patterned_plaster_wall|.74,.84,.70|.9|2.5
Mur rose|patterned_plaster_wall|.98,.80,.72|.9|2.5
Torchis|yellow_plaster_02|1,.96,.86|.9|2.5
Mur de pierre|plaster_stone_wall_01|1,.97,.92|.95|2.6
Brique peinte|painted_brick|1,.98,.94|.9|2
Rideau lin|rough_linen|.95,.90,.80|.95|.6""".split("\n"):
    n, f, t, r, m = l.split("|"); matiere(n, f"plus_dedans_{f}_d.webp", f"plus_dedans_{f}_n.webp", [float(x) for x in t.split(",")], float(r), float(m))
for n, f, t in (("Papier raye vert", "raye", (.62, .74, .60)), ("Papier raye creme", "raye", (.95, .88, .74)), ("Papier fleurs", "fleurs", (1, .97, .90)), ("Papier fleurs bleu", "fleurs", (.78, .88, 1.)), ("Papier damas rouge", "damas", (.86, .46, .40)), ("Papier damas brun", "damas", (.86, .74, .56)), ("Papier damas bleu", "damas", (.52, .64, .78))): matiere(n, f"plus_dedans_papier_{f}.webp", None, list(t), .9, 1.1)
# Materials the game already has: only their size here.
DEJA = {"Mur creme": 2.5, "Mur couloir": 2.5, "Mur bleu": 2.5, "Carrelage": 2., "Plafond": 3., "Plancher": 2., "Planches grises": 3., "Planches": 2., "Beton": 3., "Dalle": 3., "Pierre de mur": 2.2, "Pierre de taille": 1.2, "Bois peint": 1., "Porte peinte": 1., "Acier sombre": 1.5, "Noir": 1., "Brique rouge": 2., "Brique brune": 2., "Tole grise": 2.4, "Tole verte": 2.4, "Crepi creme": 3., "Crepi clair": 3., "Crepi gris": 3., "Vitrage glass": 1., "Metal rouille": 1.5, "Peinture verte": 2., "Peinture blanche": 2., "Caillebotis": 2.}
matiere("Plafond bois", MATS["Planches de mur"][0], MATS["Planches de mur"][1], [1.15, 1.05, .94], .85, 2.2); matiere("Bois sombre", MATS["Plancher sombre"][0], MATS["Plancher sombre"][1], [.85, .75, .65], .7, 1.4); matiere("Bois clair", MATS["Lambris"][0], MATS["Lambris"][1], [1.1, 1., .88], .7, 1.4); matiere("Fer", "metal_plate_d.webp", None, [.16, .16, .17], .6, 1.); matiere("Laiton", "metal_plate_d.webp", None, [.62, .46, .20], .4, 1.)
for n, c in (("verte", (.075, .15, .10)), ("bleue", (.07, .13, .23)), ("rouge", (.26, .045, .035)), ("blanche", (.66, .64, .59)), ("brune", (.16, .08, .04)), ("grise", (.22, .23, .24))): matiere("Porte " + n, None, None, list(c), .55, 1.)
metres = lambda m: MATS[m][4] if m in MATS else DEJA.get(m, 2.)
# ---------- Furniture ----------
_m = None
def meubles():
    global _m
    if _m is None: _m = (json.load(open(V + "/meubles/sortie/meubles.json")), np.fromfile(V + "/meubles/sortie/meubles.bin", np.uint8))
    return _m
_g = None
def pieces():
    """The same furniture as the game holds it: shared points."""
    global _g
    if _g is None: j, b = json.load(open(V + "/meubles/f/plus_dedans_meubles.json")), np.fromfile(V + "/meubles/f/plus_dedans_meubles.bin", np.uint8); _g = (j["assets"], b, {})
    return _g
def points(n):
    """Every part of a piece: material, places, normals, triangles."""
    A, b, C = pieces()
    if n not in C:
        L = []
        for p in A["d_" + n]["parts"]["near"]: P = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); N = b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(np.int64).reshape(-1, 3); L.append((p["m"], P, N, X))
        C[n] = L
    return C[n]
def pose(it):
    """The points of a piece where the house puts it."""
    n, x, y, z, d, sx, sy, sz = it; an = math.radians(d); out = []
    for m, P, N, X in points(n[2:]): s = np.array([sx, sy, sz]); Q = N / s; Q = Q / np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-9); out.append((m, turn(P * s, an) + np.array([x, y, z]), turn(Q, an), X))
    return out
def taille(n): b = meubles()[0][n]["box"]; return b[3] - b[0], b[4] - b[1], b[5] - b[2]
def turn(P, a): c, s = math.cos(a), math.sin(a); Q = P.copy(); Q[..., 0] = P[..., 0] * c - P[..., 1] * s; Q[..., 1] = P[..., 0] * s + P[..., 1] * c; return Q
# ---------- Cutting ----------
def split(poly, ax, s, v):
    d = [s * (p[ax] - v) for p in poly]; a, b = [], []
    for i, p in enumerate(poly):
        q, e, f = poly[(i + 1) % len(poly)], d[i], d[(i + 1) % len(poly)]
        if e >= 0: a.append(p)
        if e <= 0: b.append(p)
        if e * f < 0: m = p + (q - p) * (e / (e - f)); a.append(m); b.append(m)
    return a, b
def fan(q):
    t = np.array([[q[0], q[i], q[i + 1]] for i in range(1, len(q) - 1)]); n = np.linalg.norm(np.cross(t[:, 1, :3] - t[:, 0, :3], t[:, 2, :3] - t[:, 0, :3]), axis=1); return t[n > 1e-7]
def clip(T, lo, hi):
    """What is outside of a box, what is inside."""
    if not len(T): return T, T
    lo, hi = np.array(lo, float), np.array(hi, float); mn, mx = T[..., :3].min(1), T[..., :3].max(1); t = ((mx > lo) & (mn < hi)).all(1); full = ((mn >= lo - 1e-6) & (mx <= hi + 1e-6)).all(1); out, ins = [T[~t & ~full]], [T[full]]
    for tri in T[t & ~full]:
        rest = [tri[0], tri[1], tri[2]]
        for ax in range(3):
            for s, v in ((1, lo[ax]), (-1, hi[ax])):
                if len(rest) < 3: break
                rest, b = split(rest, ax, s, v)
                if len(b) >= 3: out.append(fan(b))
        if len(rest) >= 3: ins.append(fan(rest))
    return np.concatenate(out), np.concatenate(ins)
def holes(r, H):
    """A rectangle without holes: (a, lo, b, hi) and a list of the same."""
    L = [r]
    for a, c, b, d in H:
        N = []
        for x0, y0, x1, y1 in L:
            if a >= x1 or b <= x0 or c >= y1 or d <= y0: N.append((x0, y0, x1, y1)); continue
            a_, b_, c_, d_ = max(a, x0), min(b, x1), max(c, y0), min(d, y1); N += [q for q in ((x0, y0, a_, y1), (b_, y0, x1, y1), (a_, y0, b_, c_), (a_, d_, b_, y1)) if q[2] - q[0] > .004 and q[3] - q[1] > .004]
        L = N
    return L
OUT = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); ANG = dict(s=0, n=180, e=90, w=270)
class Maison:
    def __init__(self, kind, vider=("in", "meuble"), garder=False):
        """vider: layers of the present model that are thrown away (its old furniture). garder: a building one could already go in; its own walls and floors stay (say its rooms with M.espace, its doors with M.porte_la)."""
        self.garder = garder
        a, self.mats, b = source(kind); self.kind = kind; self.L = {}; self.quads = []; self.rooms = []; self.open = []; self.portes = []; self.hulls = []; self.lamps = [] if "meuble" in vider else [list(l) for l in a["lamps"]]; self.assets = {}; self.sweep = []; self.trap = []; self.note = []; self.items = []
        for l, parts in a["parts"].items():
            if l == "in" and garder:                         # the faces lit by a picture, as they were built: two triangles each
                for p in parts:
                    T = corners(p, b)
                    for i in range(0, len(T) - 1, 2): q = np.array([T[i][0], T[i][1], T[i][2], T[i + 1][2]]); self.quads.append((p["m"], q[:, :3], q[:, 6:], q[0, 3:6] / (np.linalg.norm(q[0, 3:6]) or 1)))
                continue
            if l in vider or l == "in": continue
            for p in parts: self.L.setdefault((l, p["m"]), []).append(corners(p, b))
        self.L = {k: np.concatenate(v) for k, v in self.L.items()}; c = a["col"]; self.col = np.zeros((0, 3, 8))
        if c.get("n"): C = np.zeros((c["n"], 3, 8)); C[..., :3] = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3); self.col = C
        self.extra = []; self.src = a
    # ----- geometry -----
    def tri(self, layer, m, T): self.L[(layer, m)] = np.concatenate([self.L[(layer, m)], T]) if (layer, m) in self.L else np.array(T, float)
    def poly(self, pts, m, layer="near", col=True, uv=None, two=False, k=None):
        """A flat face, corners in order, seen from the side where they turn to the left."""
        q = np.array(pts, float); n = np.cross(q[1] - q[0], q[2] - q[0]); n /= np.linalg.norm(n) or 1; k = k or metres(m)
        if uv is None: u = (q[1] - q[0]) / (np.linalg.norm(q[1] - q[0]) or 1); v = np.cross(n, u); uv = np.stack([q @ u, -(q @ v)], 1) / k
        for s in ((1, -1) if two else (1,)):
            o = list(range(len(q)))[::s]; T = fan([np.concatenate([q[i], n * s, uv[i]]) for i in o])
            if layer == "in": self.quads.append((m, q[o], np.array(uv)[o], n * s))
            elif layer: self.tri(layer, m, T)
            if col: self.extra.append(T)
    def box(self, a, b, m, faces="snwetb", layer="near", col=True, k=None):
        (x0, y0, z0), (x1, y1, z1) = [min(p) for p in zip(a, b)], [max(p) for p in zip(a, b)]
        F = dict(s=[(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], n=[(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], w=[(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], e=[(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], t=[(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], b=[(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)])
        for f in faces: self.poly(F[f], m, layer, col, k=k)
    def bar(self, a, b, r, m, layer="near", col=False):
        a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); s = np.cross(u, (0, 0, 1) if abs(u[2]) < .9 else (1, 0, 0)); s = s / np.linalg.norm(s) * r; t = np.cross(u, s); t = t / np.linalg.norm(t) * r; c = [s + t, t - s, -s - t, s - t]
        for i in range(4): p, q = c[i], c[(i + 1) % 4]; self.poly([a + q, b + q, b + p, a + p], m, layer, col)
    def garde_corps(self, a, b, h=1., m="Bois sombre", layer="meuble"):
        a, b = np.array(a, float), np.array(b, float); up = np.array([0, 0, 1.]); self.bar(a + up * h, b + up * h, .03, m, layer); n = max(2, int(np.linalg.norm(b - a) / .16))
        for i in range(n + 1): p = a + (b - a) * i / n; self.bar(p, p + up * h, .035 if i in (0, n) else .012, m, layer)
        self.extra.append(fan([np.array([*p, 0, 0, 1, 0, 0]) for p in (a, b, b + up * h, a + up * h)])); self.extra.append(fan([np.array([*p, 0, 0, 1, 0, 0]) for p in (a + up * h, b + up * h, b, a)]))
    def ote(self, lo, hi, layers=("near",), col=True):
        """Removes all that lies in a box (a painted door, a thing in the way); returns it."""
        got = {}
        for k in list(self.L):
            if k[0] in layers: self.L[k], i = clip(self.L[k], lo, hi); len(i) and got.__setitem__(k, i)
        if col: self.col = clip(self.col, lo, hi)[0]
        return got
    def facade(self, side, t, z):
        """Where the wall seen from this side stands at t along it, at height z (the first thing met from outside within 6 m of the rooms)."""
        ax, s = (1, OUT[side][1]) if side in "sn" else (0, OUT[side][0]); u = 1 - ax; best = None
        for (l, m), T in self.L.items():
            if l != "near": continue
            P = T[..., :3]; a, b, c = P[:, 0], P[:, 1], P[:, 2]; d = (b[:, u] - a[:, u]) * (c[:, 2] - a[:, 2]) - (c[:, u] - a[:, u]) * (b[:, 2] - a[:, 2]); ok = np.abs(d) > 1e-9; d = np.where(ok, d, 1); v = ((t - a[:, u]) * (c[:, 2] - a[:, 2]) - (c[:, u] - a[:, u]) * (z - a[:, 2])) / d; w = ((b[:, u] - a[:, u]) * (z - a[:, 2]) - (t - a[:, u]) * (b[:, 2] - a[:, 2])) / d; ok &= (v >= 0) & (w >= 0) & (v + w <= 1); h = (a[:, ax] + v * (b[:, ax] - a[:, ax]) + w * (c[:, ax] - a[:, ax]))[ok]
            for q in h: best = [q] if best is None else best + [q]
        return best and sorted(best, key=lambda q: -s * q)
    # ----- rooms -----
    def piece(self, x0, y0, x1, y1, z=0., h=2.7, mur="Mur blanc", sol="Parquet", plafond="Plafond", sans="", vide=True, tremie=None, tremie_h=None, plinthe="Bois peint", nom=""):
        """A room: inner faces of its walls. sans: sides without a wall (open on the next room). tremie: hole of the stairs in the floor (x0,y0,x1,y1); tremie_h: in the ceiling."""
        r = dict(x0=x0, y0=y0, x1=x1, y1=y1, z=z, h=h, mur=mur, sol=sol, plafond=plafond, sans=sans, vide=vide, tremie=tremie, tremie_h=tremie_h, plinthe=plinthe, nom=nom or f"piece {len(self.rooms) + 1}"); self.rooms.append(r); self.r = r; return r
    def espace(self, x0, y0, x1, y1, z=0., h=2.7, nom="", mur=None, sol=None, plafond=None):
        """A room that exists already (garder=True): nothing is built, but furniture, lamps and free places know it. mur, sol, plafond: other clothes for its baked faces."""
        r = dict(x0=x0, y0=y0, x1=x1, y1=y1, z=z, h=h, mur=mur, sol=sol, plafond=plafond, sans="", vide=False, tremie=None, tremie_h=None, plinthe=None, nom=nom or f"espace {len(self.rooms) + 1}", fait=True); self.rooms.append(r); self.r = r
        for i, (m, q, uv, n) in enumerate(self.quads):
            c = q.mean(0) + n * .1
            if not (x0 - .12 < c[0] < x1 + .12 and y0 - .12 < c[1] < y1 + .12 and z - .15 < c[2] < z + h + .15): continue
            w = sol if n[2] > .7 else plafond if n[2] < -.7 else mur
            if w: k = metres(w); u = (q[1] - q[0]) / (np.linalg.norm(q[1] - q[0]) or 1); v = np.cross(n, u); self.quads[i] = (w, q, np.stack([q @ u, -(q @ v)], 1) / k, n)
        return r
    def porte_la(self, side, x, c, w=1.16, h=2.2, z=0., style="planches", bois="Porte peinte", battants=1, e=.22, dp=.07, son="bois", ouverte=95, vieille=True, seuil="Pierre de taille"):
        """A leaf in a hole that is there already. x: its middle along the wall, c: where the outer face of the wall stands (y on sides s and n, x on e and w), e: thickness of the wall. vieille: takes away the old leaf that stood open behind."""
        a, b = x - w / 2, x + w / 2; F = self.local(side, c)
        if vieille:
            for t0, t1 in ((a - .12, a + .03), (b - .03, b + .12)): P, Q = F(t0, e + .05, z + .01), F(t1, e + 1.35, z + h + .05); self.ote(np.minimum(P, Q), np.maximum(P, Q), col=False)
        q = [F(a, 0, z + .004), F(b, 0, z + .004), F(b, e, z + .004), F(a, e, z + .004)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[2] > 0 else q[::-1]; self.poly(q, seuil, "near")
        W = w / battants - .006; H = h - .014; T = .045; left = side in "se"
        for i in range(battants):
            n = f"porte_{self.kind}_{len(self.portes)}"; g = 1 if i == 0 else -1; self.assets[n] = self.feuille(style, W, H, T, bois, None, None, g); t = (a + .003 if i == 0 else b - .003) if left else (b - .003 if i == 0 else a + .003); X, Y, _ = F(t, dp + T / 2, 0)
            self.portes.append(dict(x=round(X, 3), y=round(Y, 3), z=round(z + .008, 3), a=ANG[side], w=round(W, 3), h=round(H, 3), s=g, o=ouverte, m=n, t=son, d=[round(v, 2) for v in F(x, 0, 0)[:2]], v=side)); self.sweep.append((X, Y, W, ANG[side], g, z))
        self.open.append(dict(ax="x" if side in "sn" else "y", c0=c, c1=F(0, e, 0)[1 if side in "sn" else 0], a=a, b=b, lo=z, hi=z + h, side=side, r=self.r, porte=1))
    def abrite(self, marge=.14, maille=.9, sauf="^(Vitrage|Feuilles)"):
        """The walls, floors and ceilings of the model that face the rooms said before get the light of the inside (no sun nor snow through the roof any more). Say the rooms first."""
        N = 0
        for k in [k for k in self.L if k[0] == "near" and not re.search(sauf, k[1])]:
            T = self.L[k]; c = T[..., :3].mean(1); n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); go = np.zeros(len(T), bool)
            for r in self.rooms:
                q = c + n * .12; ins = (q[:, 0] > r["x0"] - .02) & (q[:, 0] < r["x1"] + .02) & (q[:, 1] > r["y0"] - .02) & (q[:, 1] < r["y1"] + .02) & (q[:, 2] > r["z"] - .06) & (q[:, 2] < r["z"] + r["h"] + .06); go |= ins
            if not go.any(): continue
            S_, out = list(T[go]), []; N += int(go.sum())
            while S_:                                        # small enough for the light to turn on them
                x = S_.pop(); e = [np.linalg.norm(x[(i + 1) % 3, :3] - x[i, :3]) for i in range(3)]; i = int(np.argmax(e))
                if e[i] <= maille or len(out) > 60000: out.append(x); continue
                m = (x[i] + x[(i + 1) % 3]) / 2; S_ += [np.array([x[i], m, x[(i + 2) % 3]]), np.array([m, x[(i + 1) % 3], x[(i + 2) % 3]])]
            self.L[k] = T[~go]; self.tri("abri", k[1], np.array(out))
        print("  abrite:", N, "faces ->", sum(len(v) for k, v in self.L.items() if k[0] == "abri")); return self
    def room(self, side, t, z):
        """The room behind a place of the front."""
        ax = 1 if side in "sn" else 0; s = OUT[side][ax]; L = [r for r in self.rooms if (r["x0"] < t < r["x1"] if ax else r["y0"] < t < r["y1"]) and r["z"] - .4 < z < r["z"] + r["h"]]; k = ("y0" if s < 0 else "y1") if ax else ("x0" if s < 0 else "x1")
        assert L, f"no room behind {side} at {t}, {z}: say the rooms first"; r = (min if s < 0 else max)(L, key=lambda r: r[k]); return r, r[k]
    def ouvre(self, side, a, b, lo, hi, c=None, av=.35, ote=True, corps=None):
        """A hole through a front, up to the room behind. c: where the wall stands (found alone)."""
        r, q = self.room(side, (a + b) / 2, (lo + hi) / 2); s = OUT[side][1 if side in "sn" else 0]
        if c is None:
            L = [h for t in (a + .06, (a + b) / 2, b - .06) for z in (lo + .12, (lo + hi) / 2, hi - .12) for h in (self.facade(side, t, z) or [])[:4] if -.4 < s * (h - q) < 1.6]
            c = float(np.median([h for h in L])) if L else q + s * .2; c = max(L, key=lambda h: s * h if s * h < s * c + .12 else -9e9) if L else c
        if s * (c - q) < .04: c = q + s * .04
        u, v = (c + s * av, q - s * .03); lo3, hi3 = ((a, min(u, v), lo), (b, max(u, v), hi)) if side in "sn" else ((min(u, v), a, lo), (max(u, v), b, hi)); got = self.ote(lo3, hi3) if ote else {}
        if corps: u2 = c + s * corps; lo4, hi4 = ((a, min(u2, v), lo + .07), (b, max(u2, v), hi)) if side in "sn" else ((min(u2, v), a, lo + .07), (max(u2, v), b, hi)); self.col = clip(self.col, lo4, hi4)[0]          # the rough shape one bumps into stands further out than the wall
        self.open.append(dict(ax="x" if side in "sn" else "y", c0=c, c1=q, a=a, b=b, lo=lo, hi=hi, side=side, r=r)); return got, c, q, r
    def reveal(self, o, m, layer="near", seuil=None):
        """The four sides of the hole, between the front and the room."""
        A, B, a, b, lo, hi = min(o["c0"], o["c1"]), max(o["c0"], o["c1"]), o["a"], o["b"], o["lo"], o["hi"]; P = (lambda t, c, z: (t, c, z)) if o["ax"] == "x" else (lambda t, c, z: (c, t, z)); f = 1 if o["ax"] == "x" else -1
        for q, mm in (([P(a, B, lo), P(a, A, lo), P(a, A, hi), P(a, B, hi)], m), ([P(b, A, lo), P(b, B, lo), P(b, B, hi), P(b, A, hi)], m), ([P(a, B, hi), P(a, A, hi), P(b, A, hi), P(b, B, hi)], m), ([P(a, A, lo), P(a, B, lo), P(b, B, lo), P(b, A, lo)], seuil or m)):
            q = q if f > 0 else q[::-1]; q = q[::-1]; self.poly(q, mm, layer)
    def local(self, side, c):
        """From (along the wall from its left seen from OUTSIDE, depth towards the inside, height) to the model."""
        return dict(s=lambda t, d, z: (t, c + d, z), n=lambda t, d, z: (t, c - d, z), e=lambda t, d, z: (c - d, t, z), w=lambda t, d, z: (c + d, t, z))[side]
    def bloc(self, side, c, a, b, m, layer="near", col=False, k=None):
        f = self.local(side, c); self.box(f(*a), f(*b), m, layer=layer, col=col, k=k)
    def fenetre(self, side, a, b, lo, hi, cadre="Bois peint", croisillons=2, rideaux=None, c=None, tableau=None, av=.35, verre=True, vantaux=None):
        """A real window in place of the painted one. rideaux: True, or the scale of the curtains."""
        got, c, q, r = self.ouvre(side, a, b, lo, hi, c, av); o = self.open[-1]; self.reveal(o, tableau or cadre); e = abs(q - c); d0 = min(.07, e * .4); d1 = d0 + .06; f = .055; w = b - a; n = vantaux or (2 if w > .75 else 1)
        B = lambda p, q_, m=cadre, col=False: self.bloc(side, c, p, q_, m, col=col)
        for p, q_ in (((a, d0, lo), (a + f, d1, hi)), ((b - f, d0, lo), (b, d1, hi)), ((a + f, d0, hi - f), (b - f, d1, hi)), ((a + f, d0, lo), (b - f, d1, lo + f))): B(p, q_)
        for i in range(1, n): m = a + w * i / n; B((m - .045, d0 - .01, lo + f), (m + .045, d1 + .01, hi - f), col=True)
        for i in range(n):
            x0, x1 = a + w * i / n + .05, a + w * (i + 1) / n - .05
            for j in range(1, croisillons + 1): z = lo + (hi - lo) * j / (croisillons + 1); B((x0, d0 + .015, z - .013), (x1, d1 - .015, z + .013))
        if w / n > .56: m = (a + b) / 2; self.bloc(side, c, (m - .02, d0, lo), (m + .02, d1, hi), cadre, layer="", col=True)
        if verre: F = self.local(side, c); g = (d0 + d1) / 2; self.poly([F(a + f, g, lo + f), F(b - f, g, lo + f), F(b - f, g, hi - f), F(a + f, g, hi - f)], "Vitrage glass", col=False, two=True)
        z = r["z"]; self.bloc(side, q, (a - .06, -.02, lo - .035), (b + .06, .09, lo), cadre, layer="meuble")          # the sill inside
        if rideaux: k = 1. if rideaux is True else rideaux; W, D, H = taille("rideaux"); bas = max(.02, lo - .25 - z); self.meuble("rideaux", *self.local(side, q)((a + b) / 2, .13, 0)[:2], (ANG[side] + 180) % 360, z=bas, s=((w + .5) / W * k, .6, min(hi - z - bas + .22, r["h"] - bas - .02) / H), col=False, r=r)
        return o
    def porte(self, side, x, w, h, z=None, style="planches", bois="Porte peinte", battants=1, c=None, av=.35, cadre="Bois sombre", tableau=None, son="bois", seuil="Pierre de taille", ouverte=95, marches=0):
        """A door that turns on its hinge (key E). style: 'sienne' (the painted door of the model becomes the leaf), 'planches', 'panneaux', 'metal', 'vitree', 'grange'. z: its foot (that of the room). marches: height to climb outside, steps are laid in front."""
        a, b = x - w / 2, x + w / 2; r, _ = self.room(side, x, (z if z is not None else self.rooms[0]["z"]) + 1.) if z is not None else self.room(side, x, self.rooms[0]["z"] + 1.); z = r["z"] if z is None else z
        got, c, q, r = self.ouvre(side, a, b, z, z + h, c, av, corps=1.9); o = self.open[-1]; o["porte"] = 1; self.reveal(o, tableau or cadre, seuil=seuil); e = abs(q - c); dp = min(.05, e * .3) if style != "sienne" else 0.; f = .05; F = self.local(side, c)
        if style != "sienne":
            for p, q_ in (((a, 0, z), (a + f, min(.14, e), z + h)), ((b - f, 0, z), (b, min(.14, e), z + h)), ((a + f, 0, z + h - f), (b - f, min(.14, e), z + h))): self.bloc(side, c, p, q_, cadre)
        else: f = 0.
        for p, q_ in (((a - .09, -.02, z), (a, .02, z + h + .09)), ((b, -.02, z), (b + .09, .02, z + h + .09)), ((a, -.02, z + h), (b, .02, z + h + .09))): self.bloc(side, q, p, q_, cadre, layer="meuble")        # architrave inside
        W = (w - 2 * f) / battants - .006; H = h - f - .012; T = .045; left = side in "se"                 # seen from outside the hinge is on the left
        for i in range(battants):
            n = f"porte_{self.kind}_{len(self.portes)}"; g = 1 if i == 0 else -1; leaf = self.feuille(style, W, H, T, bois, got if style == "sienne" else None, (side, c, a + (w / battants) * (i if left else battants - 1 - i), z, w / battants, h), g); self.assets[n] = leaf
            t = (a + f + .003 if i == 0 else b - f - .003) if left else (b - f - .003 if i == 0 else a + f + .003); X, Y, _ = F(t, dp + T / 2, 0); self.portes.append(dict(x=round(X, 3), y=round(Y, 3), z=round(z + .006, 3), a=ANG[side], w=round(W, 3), h=round(H, 3), s=g, o=ouverte, m=n, t=son, d=[round(v, 2) for v in F(x, 0, 0)[:2]], v=side)); self.sweep.append((X, Y, W, ANG[side], g, z))
        if marches: self.marches(side, x, w + .5, c, z, z - marches, seuil)
        return o
    def feuille(self, st, W, H, T, m, got, at, g):
        """The leaf: hinge at the origin, along +x (g=1) or -x (g=-1), outside towards -y."""
        A = Maison.__new__(Maison); A.L = {}; A.extra = []; A.quads = []; B = lambda x0, y0, z0, x1, y1, z1, mm=m: A.box((x0, y0, z0), (x1, y1, z1), mm, col=False); t = T / 2
        if st == "sienne":
            side, c, a0, z0, w, h = at; f = self.local(side, c); s = OUT[side]
            for (l, mm), P in got.items():
                Q = P.copy(); d = -(P[..., 1] - c) * s[1] if side in "sn" else -(P[..., 0] - c) * s[0]; keep = ((d > -.16) & (d < .14)).all(1); Q, d = Q[keep], d[keep]
                u = P[keep][..., 0] - a0 if side in "sn" else P[keep][..., 1] - a0
                if side in "nw": u = w - u
                k = (u.min(1) >= -.01) & (u.max(1) <= w + .01); Q, d, u = Q[k], d[k], u[k]
                if not len(Q): continue
                rot = math.radians(-ANG[side]); N = turn(P[keep][k][..., 3:6], rot); X = u * W / w if g > 0 else u * W / w - W; Q[..., 0], Q[..., 1], Q[..., 2] = X, np.minimum(d, .10) - t, (P[keep][k][..., 2] - z0) * H / h; Q[..., 3:6] = N; A.tri("near", mm, Q); R = Q.copy(); R[..., 1] = -Q[..., 1]; R[..., 4] = -Q[..., 4]; A.tri("near", mm, R[:, ::-1])
            x0, x1 = (0, W) if g > 0 else (-W, 0); A.box((x0, -t + .004, 0), (x1, t - .004, H), "Bois sombre", col=False)
        else:
            x0, x1 = (0, W) if g > 0 else (-W, 0)
            if st == "planches":
                n = max(4, round(W / .16))
                for i in range(n): B(x0 + W * i / n + .003, -t + (.004 if i % 2 else 0), 0, x0 + W * (i + 1) / n - .003, t - (.004 if i % 2 else 0), H)
                for z in (H * .14, H * .80): B(x0 + .03, t, z, x1 - .03, t + .022, z + .13); B(x0 + .02, -t - .012, z + .04, x1 - .12, -t, z + .09, "Fer")
                for i in range(12): u, v = i / 12, (i + 1) / 12; B(x0 + .05 + (W - .2) * u, t, H * .20 + H * .58 * u, x0 + .05 + (W - .2) * v + .09, t + .018, H * .20 + H * .58 * v + .03)
            elif st in ("panneaux", "vitree"):
                j = .11; B(x0, -t, 0, x0 + j, t, H); B(x1 - j, -t, 0, x1, t, H); Z = [0, .20, H * .43, H * .43 + .12, H - .11, H] if st == "panneaux" else [0, .22, H * .40, H * .40 + .10, H - .11, H]
                B(x0 + j, -t, Z[0], x1 - j, t, Z[1]); B(x0 + j, -t, Z[2], x1 - j, t, Z[3]); B(x0 + j, -t, Z[4], x1 - j, t, Z[5]); mid = (x0 + x1) / 2
                for lo, hi, v in ((Z[1], Z[2], 0), (Z[3], Z[4], st == "vitree")):
                    if v:
                        A.poly([(x0 + j, 0, lo), (x1 - j, 0, lo), (x1 - j, 0, hi), (x0 + j, 0, hi)], "Vitrage glass", col=False, two=True)
                        for zz in (lo + (hi - lo) / 3, lo + (hi - lo) * 2 / 3): B(x0 + j, -t * .6, zz - .014, x1 - j, t * .6, zz + .014)
                        B(mid - .014, -t * .6, lo, mid + .014, t * .6, hi)
                    else:
                        B(x0 + j, -t * .35, lo, x1 - j, t * .35, hi); B(mid - .05, -t, lo, mid + .05, t, hi)
                        for u0, u1 in ((x0 + j + .05, mid - .10), (mid + .10, x1 - j - .05)): B(u0, -t * .75, lo + .06, u1, t * .75, hi - .06)
            elif st == "metal":
                B(x0, -t, 0, x1, t, H); 
                for z0, z1 in ((.12, H * .45), (H * .52, H - .12)): B(x0 + .10, -t - .008, z0, x1 - .10, t + .008, z1)
                B(x0 + .06, t, 1.0, x1 - .06, t + .07, 1.05, "Acier sombre")
            else:                                                    # barn: wide boards and a big cross
                n = max(4, round(W / .24))
                for i in range(n): B(x0 + W * i / n + .004, -t, 0, x0 + W * (i + 1) / n - .004, t, H)
                for s in (-1, 1):
                    y0, y1 = (-t - .03, -t) if s < 0 else (t, t + .03)
                    for z in (.05, H / 2 - .08, H - .21): B(x0, y0, z, x1, y1, z + .16)
                    for i in range(10): u, v = i / 10, (i + 1) / 10; B(x0 + (W - .16) * u, y0, .2 + (H / 2 - .4) * u, x0 + (W - .16) * v + .14, y1, .2 + (H / 2 - .4) * v + .05)
        hx = (W - .07) * g; B(hx - .022, -t - .012, .93, hx + .022, t + .012, 1.12, "Fer")
        for s in (-1, 1): y = s * (t + .045); B(hx - .008, min(0, y), 1.02, hx + .008, max(0, y), 1.036, "Laiton"); B(min(hx, hx - .11 * g), y - .008, 1.018, max(hx, hx - .11 * g), y + .008, 1.038, "Laiton")
        return A.L
    def marches(self, side, x, w, c, z, bas, m="Pierre de taille", pas=.17, giron=.30):
        n = max(1, math.ceil((z - bas) / pas - .01)); h = (z - bas) / n; f = self.local(side, c)
        for i in range(n): self.box(f(x - w / 2, -(i + 1) * giron - .35, bas - .4), f(x + w / 2, -i * giron - (0 if i == 0 else .35), z - i * h - (0 if i else .01)), m, "snwet")
        A, B = f(x - w / 2, -.35 - n * giron - .1, bas - .02), f(x + w / 2, -.3, z); q = [f(x - w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.35 - n * giron - .12, bas), f(x + w / 2, -.34, z), f(x - w / 2, -.34, z)]; self.poly(q if side in "sw" and side == "s" or side == "e" else q[::-1], m, "", True)
    def passage(self, ax, c0, c1, a, b, z=None, h=2.05, bois="Bois peint"):
        """An opening between two rooms: ax 'x' (the wall runs along x, its faces at y=c0 and y=c1) or 'y'."""
        z = self.rooms[-1]["z"] if z is None else z; o = dict(ax=ax, c0=c0, c1=c1, a=a, b=b, lo=z, hi=z + h); self.open.append(o); P = (lambda t, c, zz: (t, c, zz)) if ax == "x" else (lambda t, c, zz: (c, t, zz)); A, B = min(c0, c1) - .015, max(c0, c1) + .015; sol = next((r["sol"] for r in self.rooms if abs(r["z"] - z) < .05), "Parquet")
        for t0, t1, z0, z1 in ((a - .07, a, z, z + h + .07), (b, b + .07, z, z + h + .07), (a, b, z + h, z + h + .07)): self.box(P(t0, A, z0), P(t1, B, z1), bois, layer="meuble", col=False)
        self.reveal(o, bois, "meuble", seuil=sol); return o
    def cloison(self, ax, c, a, b, ep=.12):
        """Only a reminder: two rooms side by side leave ep metres between them; the wall is what lies between their faces."""
    def escalier(self, x, y, vers, z=0., h=2.86, larg=1., long=None, m="Bois sombre", rampe="g"):
        """Straight stairs from (x, y, z), middle of the first step, going up towards 'n','s','e','w'. rampe: 'g' left, 'd' right, 'gd', ''. Say tremie / tremie_h in the rooms: M.trou_escalier gives them."""
        long = long or h * 1.45; d = OUT[vers]; n = round(h / .19); s = (-d[1], d[0]); P = lambda t, u, zz: (x + d[0] * t + s[0] * u, y + d[1] * t + s[1] * u, zz)
        u0, u1 = P(-.5, -larg / 2, z), P(long, larg / 2, z); self.trap.append((min(u0[0], u1[0]), min(u0[1], u1[1]), max(u0[0], u1[0]), max(u0[1], u1[1]), z))          # nothing to pick up in the stairs
        for i in range(n): z1 = z + h * (i + 1) / n; self.box(P(long * i / n, -larg / 2, z1 - .05), P(long * (i + 1) / n + .02, larg / 2, z1), m, layer="meuble", col=False); self.box(P(long * i / n, -larg / 2 + .02, z + h * i / n - .02), P(long * i / n + .02, larg / 2 - .02, z1 - .05), "Bois peint", layer="meuble", col=False)
        for u in (-larg / 2, larg / 2): self.bar(P(0, u, z + .02), P(long, u, z + h - .10), .06, m, "meuble")
        q = [P(-.22, -larg / 2, z), P(-.22, larg / 2, z), P(long, larg / 2, z + h), P(long, -larg / 2, z + h)]; q = q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[2] > 0 else q[::-1]; self.poly(q, m, "", True)
        for k in rampe: u = (larg / 2 - .05) * (1 if k == "g" else -1); self.garde_corps(P(.1, u, z + h * .1 / long), P(long - .1, u, z + h * (long - .1) / long), .95, m)
        return self.trou_escalier(x, y, vers, h, larg, long)
    def trou_escalier(self, x, y, vers, h=2.86, larg=1., long=None):
        long = long or h * 1.45; d = OUT[vers]; a = max(0, long * (1 - 2.15 / h)); A = (x + d[0] * a, y + d[1] * a); B = (x + d[0] * long, y + d[1] * long); e = larg / 2 + .04; return (min(A[0], B[0]) - (e if d[1] else 0), min(A[1], B[1]) - (e if d[0] else 0), max(A[0], B[0]) + (e if d[1] else 0), max(A[1], B[1]) + (e if d[0] else 0))
    def poutres(self, r=None, n=4, m="Bois sombre", sens="x", s=.16):
        """Beams under the ceiling, along x or y."""
        r = r or self.r; t = r["z"] + r["h"]
        for i in range(n):
            k = (i + .5) / n
            if sens == "x": y = r["y0"] + (r["y1"] - r["y0"]) * k; self.box((r["x0"], y - s / 2, t - s), (r["x1"], y + s / 2, t), m, "snb", "meuble", False)
            else: x = r["x0"] + (r["x1"] - r["x0"]) * k; self.box((x - s / 2, r["y0"], t - s), (x + s / 2, r["y1"], t), m, "web", "meuble", False)
    # ----- furniture -----
    def meuble(self, n, x, y, a=0, z=None, s=1., col=None, r=None):
        """n: name in meubles/planche.jpg. z: above the floor of the last room said (or of r)."""
        J, b = meubles(); assert n in J, f"unknown piece {n}"; r = r or self.r; z0 = (r["z"] if r else 0) + (z or 0) if z is None or abs(z) < 50 else z
        if z is not None and r and z > r["z"] + r["h"]: z0 = z
        s = (s, s, s) if np.isscalar(s) else s; an = math.radians(a); B = J[n]["box"]; h = (B[5] - B[2]) * s[2]
        self.items.append(["d_" + n, round(float(x), 3), round(float(y), 3), round(float(z0), 3), round(float(a), 1), *[round(float(v), 3) for v in s]])
        if col is None: col = h > .22 and (z or 0) < 1.2 and not n.startswith(("tapis", "rideaux", "lustre", "lampe_cage", "lampe_indus", "plafonnier", "cadre", "miroir", "ventilo", "coussins", "horloge_mur", "flechettes", "portemanteau"))
        c, si = abs(math.cos(an)), abs(math.sin(an)); C = turn(np.array([(B[0] + B[3]) / 2 * s[0], (B[1] + B[4]) / 2 * s[1], 0.]), an); w, d = (B[3] - B[0]) * s[0] / 2, (B[4] - B[1]) * s[1] / 2; X, Y = x + C[0], y + C[1]; self.hulls.append((X, Y, w, d, an, z0 + B[2] * s[2], z0 + B[5] * s[2], n, bool(col)))
        if col:
            q = [np.array([X, Y, 0]) + turn(np.array([i * w * .94, j * d * .94, 0.]), an) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; lo, hi = z0 + B[2] * s[2] + .03, z0 + B[5] * s[2]
            up = np.array([0, 0, 1.])
            for i in range(4): self.poly([q[i] + up * lo, q[(i + 1) % 4] + up * lo, q[(i + 1) % 4] + up * hi, q[i] + up * hi], "Noir", "", True)
            self.poly([p + up * hi for p in q], "Noir", "", True)
    def au_mur(self, n, side, t, z=None, s=1., e=.03, r=None, col=None, tourne=0):
        """Its back against a wall of the last room said; t: along the wall."""
        r = r or self.r; B = meubles()[0][n]["box"]; k = s if np.isscalar(s) else s[1]; d = B[4] * k + e; a = dict(n=0, s=180, w=90, e=270)[side] + tourne
        x, y = dict(n=(t, r["y1"] - d), s=(t, r["y0"] + d), w=(r["x0"] + d, t), e=(r["x1"] - d, t))[side]; self.meuble(n, x, y, a, z, s, col, r)
    def lampe(self, n, x, y, r=None, long=0., s=1., eclaire=True, z=None):
        """Hangs from the ceiling (or stands at z above the floor) and lights the room."""
        r = r or self.r; B = meubles()[0][n]["box"]; top = r["z"] + r["h"]; h = (B[5] - B[2]) * s
        if z is None: self.meuble(n, x, y, 0, top - long - B[5] * s - r["z"], s, False, r); long and self.bar((x, y, top - long), (x, y, top), .008, "Noir", "meuble"); zl = top - long - h * .55
        else: self.meuble(n, x, y, 0, z, s, None, r); zl = r["z"] + z + h * .9
        if eclaire: self.lamps.append([x, y, zl + .12])
    # ----- end -----
    def sans_anciens(self, esc=None):
        """garder=True, right after the rooms are known: the old furniture is gone from the picture, but not from what one bumps into; takes it away there too (it comes after the house in the list; esc: the box of the stairs, which stay)."""
        T = self.col[..., :3]; c = T.mean(1); A = np.array([q[1].min(0) for q in self.quads]).min(0) + .23, np.array([q[1].max(0) for q in self.quads]).max(0) - .23; ins = ((c[:, :2] > A[0][:2]) & (c[:, :2] < A[1][:2])).all(1) & (c[:, 2] > A[0][2] - .25) & (c[:, 2] < A[1][2] + .1); on = np.zeros(len(T), bool)
        for m, q, uv, n in self.quads: on |= (np.abs((T - q[0]) @ n).max(1) < .012) & ((T.min(1) >= q.min(0) - .03) & (T.max(1) <= q.max(0) + .03)).all(1)
        st = np.zeros(len(T), bool) if esc is None else (c[:, 0] > esc[0]) & (c[:, 1] > esc[1]) & (c[:, 0] < esc[2]) & (c[:, 1] < esc[3]); L = np.where(ins & ~on & ~st)[0]
        if len(L): k = L.min(); self.col = self.col[~(ins & (np.arange(len(T)) >= k))]; print(f"  old furniture: {len(T) - len(self.col)} faces of {len(T)} no longer in the way (from {k})")
    def walls(self):
        for r in self.rooms:
            x0, y0, x1, y1, z, h = (r[k] for k in ("x0", "y0", "x1", "y1", "z", "h"))
            if r["vide"]: self.ote((x0 + .002, y0 + .002, z - .02), (x1 - .002, y1 - .002, z + h + .02))
        for r in self.rooms:
            if r.get("fait"): continue
            x0, y0, x1, y1, z, h = (r[k] for k in ("x0", "y0", "x1", "y1", "z", "h"))
            for side, ax, c, a, b in (("s", "x", y0, x0, x1), ("n", "x", y1, x0, x1), ("w", "y", x0, y0, y1), ("e", "y", x1, y0, y1)):
                if side in r["sans"]: continue
                H = [(o["a"], o["lo"] - (.02 if abs(o["lo"] - z) < .03 else 0), o["b"], o["hi"]) for o in self.open if o["ax"] == ax and min(o["c0"], o["c1"]) - .03 <= c <= max(o["c0"], o["c1"]) + .03]
                for p, lo, q, hi in holes((a, z, b, z + h), H):
                    P = (lambda t, zz: (t, c, zz)) if ax == "x" else (lambda t, zz: (c, t, zz)); f = [P(p, lo), P(q, lo), P(q, hi), P(p, hi)]; f = f[::-1] if side in "sw" and side == "s" or side == "e" else f; f = f if side in "nw" and side == "n" or side in "se" else f
                    n = np.cross(np.subtract(f[1], f[0]), np.subtract(f[2], f[0])); want = -np.array([*OUT[side], 0.]); f = f if n @ want > 0 else f[::-1]
                    if side in "sn" or 1: i = min(range(4), key=lambda i: (round(f[i][2], 3), 0 if abs(f[(i + 1) % 4][2] - f[i][2]) < 1e-6 else 1)); f = f[i:] + f[:i]
                    self.poly(f, r["mur"], "in")
                if r["plinthe"]:
                    for p, lo, q, hi in holes((a, 0, b, .09), [(o["a"] - .09, -1, o["b"] + .09, 1) for o in self.open if o["ax"] == ax and abs(o["lo"] - z) < .06 and min(o["c0"], o["c1"]) - .03 <= c <= max(o["c0"], o["c1"]) + .03]):
                        i = -.014 * (OUT[side][1] if ax == "x" else OUT[side][0]); n = max(1, int((q - p) / 1.2))
                        for j in range(n): u, v = p + (q - p) * j / n, p + (q - p) * (j + 1) / n; self.box((u, c, z) if ax == "x" else (c, u, z), (v, c + i, z + .085) if ax == "x" else (c + i, v, z + .085), r["plinthe"], dict(s="nt", n="st", w="et", e="wt")[side], "meuble", False)
            for hole, zz, m, up in ((r["tremie"], z, r["sol"], 1), (r["tremie_h"], z + h, r["plafond"], 0)):
                if not m: continue
                for a, c, b, d in holes((x0, y0, x1, y1), [hole] if hole else []):
                    q = [(a, c, zz), (b, c, zz), (b, d, zz), (a, d, zz)]; self.poly(q if up else q[::-1], m, "in")
                if hole:                                             # the edge of the hole, between two floors
                    a, c, b, d = hole; e = .15
                    if up:
                        for p, q in (((a, c), (b, c)), ((b, c), (b, d)), ((b, d), (a, d)), ((a, d), (a, c))): self.poly([(*q, zz - e), (*p, zz - e), (*p, zz), (*q, zz)], "Bois peint", "meuble")
    def larges(self):
        """A man of 1.80 m passes through every door, even when the painted one is small: what stops him is cut wider than what one sees."""
        for o in self.open:
            if not o.get("porte"): continue
            m, w = (o["a"] + o["b"]) / 2, max(o["b"] - o["a"], .90) / 2; s = OUT[o["side"]][1 if o["side"] in "sn" else 0]; u, v = o["c0"] + s * 1.9, o["c1"] - s * .06; lo, hi = o["lo"] + .07, max(o["hi"], o["lo"] + 2.08)
            A, B = ((m - w, min(u, v), lo), (m + w, max(u, v), hi)) if o["side"] in "sn" else ((min(u, v), m - w, lo), (max(u, v), m + w, hi)); self.col = clip(self.col, A, B)[0]
            # Lower, in front: no riser one does not see (the rough box of a building); the gentle slopes of perron() come instead.
            n = np.cross(self.col[:, 1, :3] - self.col[:, 0, :3], self.col[:, 2, :3] - self.col[:, 0, :3]); st = np.abs(n[:, 2]) < .60 * np.maximum(np.linalg.norm(n, axis=1), 1e-9); v = o["c0"] + s * .06; w += .12
            A, B = ((m - w, min(u, v), lo - .75), (m + w, max(u, v), lo)) if o["side"] in "sn" else ((min(u, v), m - w, lo - .75), (max(u, v), m + w, lo)); self.col = np.concatenate([self.col[~st], clip(self.col[st], A, B)[0]])
    def perron(self):
        """What the model has in front of each door (porch, steps): how low it ends and how far. The ground and the steps of the game begin there."""
        T = [self.col[..., :3]] + [v[..., :3] for k, v in self.L.items() if k[0] == "near"]; T = np.concatenate(T); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); T = T[np.abs(n[:, 2]) > .45]
        for q in self.portes:
            nx, ny = OUT[q["v"]]; x, y = q["d"]; z = q["z"]; cur, last, miss = z, 0., 0; prof = [(0., z)]
            near = T[(T[..., 0].min(1) < x + 7) & (T[..., 0].max(1) > x - 7) & (T[..., 1].min(1) < y + 7) & (T[..., 1].max(1) > y - 7)]
            for i in range(2, 44):
                t_ = i * .15; best = None
                for u in (0., .25, -.25):
                    X, Y = x + nx * t_ - ny * u, y + ny * t_ + nx * u; a, b, c = near[:, 0], near[:, 1], near[:, 2]; d = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (b[:, 1] - a[:, 1]); ok = np.abs(d) > 1e-9; d = np.where(ok, d, 1); v = ((X - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (Y - a[:, 1])) / d; w = ((b[:, 0] - a[:, 0]) * (Y - a[:, 1]) - (X - a[:, 0]) * (b[:, 1] - a[:, 1])) / d; ok &= (v >= 0) & (w >= 0) & (v + w <= 1); h = (a[:, 2] + v * (b[:, 2] - a[:, 2]) + w * (c[:, 2] - a[:, 2]))[ok]; h = h[(h < cur + .40) & (h > cur - .50)]
                    if len(h): best = max(h.max(), best if best is not None else -9)
                if best is None:
                    miss += 1
                    if miss > 2: break
                else: cur, last, miss = float(best), t_, 0; prof.append((t_, cur))
            q["marches"], q["av"] = round(z - cur, 2), round(last + .08 if last else 0., 2)
            if q["s"] < 0: continue
            # A gentle slope, felt and not seen, on every riser of more than a hand and at the end of the steps: nobody stumbles on the way in.
            w = q["w"] / 2 + .14 if not any(p["s"] < 0 and p["v"] == q["v"] and p["d"] == q["d"] for p in self.portes) else q["w"] + .14; R = []; e = 0.
            for (t0, h0), (t1, h1) in zip(prof, prof[1:]):
                d = h0 - h1
                if d > .11: s_ = max(e, t0 + .02); e = s_ + d * 1.5; R.append((s_, h0, e, h1))          # each slope starts where the one above ends: no lip between them
                elif d < -.11: R.append((t1 - .02 + d * 1.5, h0, t1 - .02, h1))
            s_ = max(e, last + .06 if last else .0); R.append((s_, cur, s_ + .66, cur - .44))
            for t0, h0, t1, h1 in R:
                P = lambda t_, u, h: (x + nx * t_ - ny * u, y + ny * t_ + nx * u, h); k = [P(t0, -w, h0), P(t0, w, h0), P(t1, w, h1), P(t1, -w, h1)]; n_ = np.cross(np.subtract(k[1], k[0]), np.subtract(k[2], k[0])); k = k if n_[2] > 0 else k[::-1]; self.col = np.concatenate([self.col, fan([np.array([*v, 0, 0, 1, 0, 0]) for v in k])])
    def butin(self, step=.5):
        """Free places of the floor, for things to pick up and chests."""
        out = []; g = lambda a, b: np.arange(a + .55, b - .5, step)
        for r in self.rooms:
            z = r["z"]
            for x in g(r["x0"], r["x1"]):
                for y in g(r["y0"], r["y1"]):
                    if r["tremie"] and r["tremie"][0] - .4 < x < r["tremie"][2] + .4 and r["tremie"][1] - .4 < y < r["tremie"][3] + .4: continue
                    ok = True
                    for X, Y, w, d, an, lo, hi, n, c in self.hulls:
                        if not c or lo > z + 1.6 or hi < z + .1: continue
                        q = turn(np.array([x - X, y - Y, 0.]), -an)
                        if abs(q[0]) < w + .38 and abs(q[1]) < d + .38: ok = False; break
                    for X, Y, W, an, s, zz in self.sweep:
                        if ok and abs(zz - z) < .3 and math.hypot(x - X, y - Y) < W + .25: ok = False
                    for q in self.trap:
                        if ok and q[0] - .35 < x < q[2] + .35 and q[1] - .35 < y < q[3] + .35 and abs(q[4] - z) < .3: ok = False
                    if ok: out.append([round(float(x), 2), round(float(y), 2), round(z, 3)])
        return out
    def atteint(self, spots, P=.1):
        """Only the places one can really walk to (a man of 0.6 m, floor by floor)."""
        C = self.col[..., :3]; x0, y0 = min(r["x0"] for r in self.rooms) - 1.2, min(r["y0"] for r in self.rooms) - 1.2; x1, y1 = max(r["x1"] for r in self.rooms) + 1.2, max(r["y1"] for r in self.rooms) + 1.2; W, H = int((x1 - x0) / P) + 1, int((y1 - y0) / P) + 1; out = []
        for z in sorted(set(round(s[2], 2) for s in spots)):
            lo, hi = z + .16, z + 1.55; T = C[(C[..., 2].max(1) > lo) & (C[..., 2].min(1) < hi)]; B = np.zeros((H, W), bool)
            for t in T:
                e = max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[0]), np.linalg.norm(t[2] - t[1])); n = min(160, max(2, int(e / .07))); u, v = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); k = u + v <= 1.0001; Q = t[0] + u[k][:, None] * (t[1] - t[0]) + v[k][:, None] * (t[2] - t[0]); Q = Q[(Q[:, 2] >= lo) & (Q[:, 2] <= hi)]; i, j = ((Q[:, 1] - y0) / P).round().astype(int), ((Q[:, 0] - x0) / P).round().astype(int); g = (i >= 0) & (i < H) & (j >= 0) & (j < W); B[i[g], j[g]] = True
            D = np.zeros_like(B)
            for a in range(-3, 4):
                for b in range(-3, 4):
                    if a * a + b * b <= 9.1: D[max(0, a):H + min(0, a), max(0, b):W + min(0, b)] |= B[max(0, -a):H + min(0, -a), max(0, -b):W + min(0, -b)]
            ins = np.zeros_like(D)
            for q in self.rooms:
                if abs(q["z"] - z) > .06: continue
                ins[int((q["y0"] - y0) / P):int((q["y1"] - y0) / P) + 1, int((q["x0"] - x0) / P):int((q["x1"] - x0) / P) + 1] = True
                if q["tremie"]: a, c, b, d = q["tremie"]; D[int((c - y0) / P) + 1:int((d - y0) / P), int((a - x0) / P) + 1:int((b - x0) / P)] = True
            # the largest place one can walk in: grown from every free point at once, label by label
            L = np.where(~D, np.arange(1, H * W + 1).reshape(H, W), 0)
            while True:
                M = L.copy()
                for ax, s in ((0, 1), (0, -1), (1, 1), (1, -1)):
                    R = np.roll(L, s, ax); R[(0 if s > 0 else -1) if ax == 0 else slice(None), (0 if s > 0 else -1) if ax == 1 else slice(None)] = 0; M = np.maximum(M, R)
                M[D] = 0
                for _ in range(6):                             # jump: every point takes the label its own label has
                    F = M.ravel(); K = np.maximum(F, np.where(F > 0, F[np.maximum(F, 1) - 1], 0)); M = K.reshape(H, W)
                if (M == L).all(): break
                L = M
            q = L[ins & (L > 0)]
            if not len(q): continue
            v, n = np.unique(q, return_counts=True); best = L == v[n.argmax()]
            for s in spots:
                if abs(s[2] - z) < .02:
                    i, j = int(round((s[1] - y0) / P)), int(round((s[0] - x0) / P))
                    if best[max(0, i - 2):i + 3, max(0, j - 2):j + 3].any(): out.append(s)
        if len(out) < len(spots): self.note.append(f"{len(spots) - len(out)} places of {len(spots)} out of reach, left out")
        return out
    def verifie(self, spots):
        say = self.note.append
        for i, (X, Y, w, d, an, lo, hi, n, c) in enumerate(self.hulls):
            R = [r for r in self.rooms if r["x0"] - .12 <= X <= r["x1"] + .12 and r["y0"] - .12 <= Y <= r["y1"] + .12 and lo > r["z"] - .3 and lo < r["z"] + r["h"]]
            if self.rooms and not R: say(f"OUT of every room: {n} at {X:.2f} {Y:.2f} {lo:.2f}"); continue
            if R and not n.startswith(("rideaux",)):
                P = [np.array([X, Y, 0]) + turn(np.array([i_ * w, j * d, 0.]), an) for i_, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; r = R[0]; e = max(max(r["x0"] - p[0], p[0] - r["x1"], r["y0"] - p[1], p[1] - r["y1"]) for p in P)
                if e > .06 and not any(all(q["x0"] - .1 <= p[0] <= q["x1"] + .1 and q["y0"] - .1 <= p[1] <= q["y1"] + .1 for p in P) for q in R): say(f"IN THE WALL by {e:.2f} m: {n} at {X:.2f} {Y:.2f}")
                if hi > r["z"] + r["h"] + .02: say(f"THROUGH THE CEILING by {hi - r['z'] - r['h']:.2f} m: {n}")
            if not c: continue
            for X2, Y2, w2, d2, an2, lo2, hi2, n2, c2 in self.hulls[i + 1:]:
                if not c2 or lo2 > hi - .05 or lo > hi2 - .05: continue
                f = 0
                for A, B in (((X, Y, w, d, an), (X2, Y2, w2, d2, an2)), ((X2, Y2, w2, d2, an2), (X, Y, w, d, an))):
                    P = [turn(np.array([A[0], A[1], 0]) + turn(np.array([i_ * A[2] * .9, j * A[3] * .9, 0.]), A[4]) - np.array([B[0], B[1], 0]), -B[4]) for i_, j in ((-1, -1), (1, -1), (1, 1), (-1, 1), (0, 0))]; f |= any(abs(p[0]) < B[2] * .9 and abs(p[1]) < B[3] * .9 for p in P)
                if f and not (n.startswith("chaise") or n2.startswith("chaise") or n.startswith(("tabouret", "banc")) or n2.startswith(("tabouret", "banc"))): say(f"ONE IN THE OTHER: {n} ({X:.2f} {Y:.2f}) and {n2} ({X2:.2f} {Y2:.2f})")
            for X3, Y3, W, a3, s3, z3 in self.sweep:
                if not (hi > z3 + .04 and lo < z3 + 2.) or n.startswith("tapis"): continue
                worst = 0.                                     # only where the leaf really passes
                for g_ in range(0, 96, 5):
                    for k_ in (.35, .55, .75, .95):
                        th = math.radians(a3 + s3 * g_ + (0 if s3 > 0 else 180)); q = turn(np.array([X3 + math.cos(th) * W * k_ - X, Y3 + math.sin(th) * W * k_ - Y, 0.]), -an)
                        if abs(q[0]) < w and abs(q[1]) < d: worst = max(worst, min(w - abs(q[0]), d - abs(q[1])), .011)
                if worst > .03: say(f"THE DOOR HITS: {n} at {X:.2f} {Y:.2f} (by {worst:.2f} m)")
        if len(spots) < 4: say(f"only {len(spots)} free places on the floor")
    def fini(self, lum=None):
        """Writes the pack of this building, what the light needs, and says what looks wrong."""
        self.walls(); self.col = np.concatenate([self.col] + self.extra) if self.extra else self.col; self.larges(); self.perron(); spots = self.atteint(self.butin()); self.verifie(spots); A = {}; blob = bytearray(); mats = {}
        def store(a):
            while len(blob) % 4: blob.append(0)
            k = len(blob); blob.extend(a.tobytes()); return k
        def part(m, T, L=None, K=None):
            C = T.reshape(-1, 8); q = np.concatenate([np.round(C[:, :3], 3), np.round(C[:, 3:6], 1), np.round(C[:, 6:], 4)] + ([np.round(L, 5)] if L is not None else []) + ([np.round(K / 6.)] if K is not None else []), 1); _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); c = C[first]; mn, mx = c[:, :3].min(0), c[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5)
            ps = np.zeros((len(c), 4), np.uint16); ps[:, :3] = np.round((c[:, :3] - mn) / sz * 65535); nn = np.zeros((len(c), 4), np.int8); nn[:, :3] = np.round(np.clip(c[:, 3:6], -1, 1) * 127); ix = inv.astype(np.uint32 if len(c) > 65535 else np.uint16)
            d = dict(m=m, n=len(c), i=len(ix), w=int(ix.dtype == np.uint32), p=store(ps), r=store(nn), u=store(c[:, 6:].astype(np.float32)), x=store(ix), mn=[float(v) for v in mn], sz=[float(v) for v in sz])
            if L is not None: d["l"] = store(L[first].astype(np.float32))
            if K is not None: k = np.zeros((len(c), 4), np.uint8); k[:, :3] = K[first]; d["k"] = store(k)
            mats[m] = 1; return d
        parts = {}; order = sorted(k for k in self.L if len(self.L[k])); furn = [k for k in order if k[0] in ("meuble", "abri")]; fc = np.concatenate([self.L[k].reshape(-1, 8) for k in furn]) if furn else np.zeros((0, 8)); fc = fc.astype(np.float32); K = None; f = f"{CUIT}/eclat_{self.kind}.npz"
        # All that the light must reach: the corners of what is built, then the points of the furniture.
        BP, BN, BT = [fc[:, :3]], [fc[:, 3:6]], [np.arange(len(fc), dtype=np.int64).reshape(-1, 3)]; nb = len(fc); tri = 0
        for it in self.items:
            for m, P, N, X in pose(it): BP.append(P.astype(np.float32)); BN.append(N.astype(np.float32)); BT.append(X + nb); nb += len(P); tri += len(X)
        BP, BN, BT = np.concatenate(BP), np.concatenate(BN), np.concatenate(BT); clef = float(np.abs(BP).sum())
        if os.path.exists(f):
            z_ = np.load(f); K = z_["k"]
            if len(K) != nb or abs(float(z_["clef"]) - clef) > .5 + clef * 1e-5: K = K if len(K) == nb else None; self.note.append("the light is older than the furniture: bash outils/cuire.sh " + self.kind)
        elif nb: self.note.append("no light yet: bash outils/cuire.sh " + self.kind)
        i = 0
        for l, m in order:
            T = self.L[(l, m)]; k = None
            if l in ("meuble", "abri"): k = K[i:i + len(T) * 3].astype(np.float32) if K is not None else None; i += len(T) * 3
            parts.setdefault(l, []).append(part(m, T, None, k))
        if self.quads:
            area = sum(np.linalg.norm(q[1] - q[0]) * np.linalg.norm(q[3] - q[0]) for _, q, _, _ in self.quads); size = lum or (512 if area < 330 else 1024); rect = place(self.quads, size); by = {}
            for (m, q, uv, n), (x, y, w, h) in zip(self.quads, rect):
                l = [((x + .5) / size, (y + .5) / size), ((x + w - .5) / size, (y + .5) / size), ((x + w - .5) / size, (y + h - .5) / size), ((x + .5) / size, (y + h - .5) / size)]; e = by.setdefault(m, ([], []))
                for i in (0, 1, 2, 0, 2, 3): e[0].append(np.concatenate([q[i], n, uv[i]])); e[1].append(l[i])
            for m, e in by.items(): parts.setdefault("in", []).append(part(m, np.array(e[0]).reshape(-1, 3, 8), np.array(e[1])))
            json.dump(dict(size=size, quads=[[list(map(float, p)) for p in q] for _, q, _, _ in self.quads], rect=rect, lamps=[list(map(float, l)) for l in self.lamps]), open(f"{CUIT}/lum_{self.kind}.json", "w"))
        clear = re.compile("^(Vitrage|Feuilles|Loin)"); sh = [self.L[k][..., :3].reshape(-1, 3) for k in order if k[0] in ("near", "meuble", "abri") and not clear.match(k[1])] + [P[X].reshape(-1, 3) for it in self.items for m, P, N, X in pose(it)]; np.save(f"{CUIT}/ombre_{self.kind}.npy", np.concatenate(sh).astype(np.float32)); np.savez(f"{CUIT}/meuble_{self.kind}.npz", P=BP, N=BN, T=BT, clef=clef)
        c = self.col[..., :3].astype(np.float32).reshape(-1); a = dict(parts=parts, col=dict(n=len(c) // 9, p=store(c)), lamps=[list(map(float, l)) for l in self.lamps], plein=2 if self.garder else 1, battants=self.portes)
        z0 = min((r["z"] for r in self.rooms), default=0); a["sols"] = [[r["x0"], r["y0"], r["x1"], r["y1"], r["z"]] for r in self.rooms if r["z"] < z0 + .6]
        if self.items and K is not None:                      # no point of a piece much darker than the piece; what hangs on a wall is lit as a whole
            KG = K[len(fc):].astype(np.float32); i0 = 0
            for it in self.items:
                q = sum(len(P) for m, P, N, X in points(it[0][2:])); l_ = (KG[i0:i0 + q] / 255.) ** 2; m70 = np.percentile(l_, 70, axis=0); w_ = .85 if it[0].startswith(("d_cadre", "d_miroir", "d_horloge_mur", "d_flechettes")) else .30; KG[i0:i0 + q] = np.sqrt(np.maximum(l_, m70 * w_)) * 255; i0 += q
        if self.items: a["garni"] = dict(l=self.items, k=store(np.clip(KG, 0, 255).round().astype(np.uint8)) if K is not None else -1)
        for k in self.src:
            if k not in a and k not in ("portes", "bin"): a[k] = self.src[k]
        A[self.kind] = a
        for n, L in self.assets.items(): A[n] = dict(parts=dict(near=[part(m, T) for (l, m), T in L.items() if len(T)]), col=dict(n=0, p=0), lamps=[])
        M = {}
        for m in mats:
            if m in MATS: cl, rl, t, r, _ = MATS[m]; M[m] = dict(**(dict(couleur=cl) if cl else {}), **(dict(relief=rl) if rl else {}), teinte=t or [1, 1, 1], rugosite=r, metal=0., verre=False)
            elif m.startswith("Meubles "): p = m[-1]; M[m] = dict(couleur=f"plus_dedans_meubles_{p}.webp", relief=f"plus_dedans_meubles_{p}_n.webp", rugosite=.75, metal=0., verre=False)
            elif m in self.mats: M[m] = self.mats[m]
            else:
                for q in FILES:
                    if m in pack(q)[0]["mats"]: M[m] = pack(q)[0]["mats"][m]; break
                else: self.note.append("unknown material " + m)
        z0 = min([r["z"] for r in self.rooms] + [p["z"] for p in self.portes]) if self.portes else 0; D = []
        for p in sorted(self.portes, key=lambda p: -p["s"]):          # one line for each doorway of the ground floor, whatever the side of its hinges
            q = [p["d"][0], p["d"][1], p["v"]]
            if q not in D and p["z"] < z0 + 1.3: D.append(q)
        json.dump(dict(assets=A, mats=M, butin={self.kind: spots}, portes={self.kind: D}), open(f"{PACK}/{self.kind}.json", "w"), separators=(",", ":")); open(f"{PACK}/{self.kind}.bin", "wb").write(blob); 
        t = {l: sum(p["i"] // 3 for p in v) for l, v in parts.items()}; s = sum((r["x1"] - r["x0"]) * (r["y1"] - r["y0"]) for r in self.rooms); t["furniture"] = tri; print(f"{self.kind}: {len(self.rooms)} rooms {s:.0f} m2, {len(self.portes)} leaves, triangles {t}, col {len(c) // 9}, lamps {len(self.lamps)}, places {len(spots)}, {len(blob) / 1e6:.2f} Mo")
        for n in dict.fromkeys(self.note): print("  !", n)
def place(quads, size):
    """Lays every inner face in the picture of the light, as big as possible."""
    dims = [(np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[3] - q[0])) for _, q, _, _ in quads]
    def go(d):
        r = [(max(1, math.ceil(a * d)), max(1, math.ceil(b * d))) for a, b in dims]; out = [None] * len(r); x = y = h = 0
        for i in sorted(range(len(r)), key=lambda i: -r[i][1]):
            w, k = r[i][0] + 4, r[i][1] + 4
            if x + w > size: x = 0; y += h; h = 0
            if w > size or y + k > size: return None
            out[i] = (x + 2, y + 2, r[i][0], r[i][1]); x += w; h = max(h, k)
        return out
    lo, hi = 1, 60
    while hi - lo > .4:
        m = (lo + hi) / 2
        if go(m): lo = m
        else: hi = m
    return go(lo)
