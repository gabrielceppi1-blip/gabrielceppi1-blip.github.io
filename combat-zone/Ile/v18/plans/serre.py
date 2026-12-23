import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
G_ = ('green_metal_rust_gris.webp', 'green_metal_rust_n.webp')      # smooth metals: the plate of the game is a chequered one
matiere('Fonte', *G_, [.075, .08, .085], .7, 2.); matiere('Acier lisse', *G_, [.20, .21, .23], .5, 2.); matiere('Bronze', *G_, [.27, .20, .09], .5, 2.)
matiere('Papier', None, None, [.74, .71, .62], .9, 1.); matiere('Cire', None, None, [.86, .80, .64], .6, 1.)
# ----- small helpers (same block in every plan of this series) -----
def boite(M, x, y, w, d, an, lo, hi, nom, col=True):
    """What one bumps into: a box turned by an (radians), w and d are half sizes."""
    M.hulls.append((x, y, w, d, an, lo, hi, nom, bool(col)))
    if not col: return
    q = [np.array([x, y, 0]) + turn(np.array([i * w * .94, j * d * .94, 0.]), an) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = np.array([0, 0, 1.])
    for i in range(4): M.poly([q[i] + up * (lo + .02), q[(i + 1) % 4] + up * (lo + .02), q[(i + 1) % 4] + up * hi, q[i] + up * hi], "Noir", "", True)
    M.poly([p + up * hi for p in q], "Noir", "", True)
def pose(M, nom, x, y, a=0, z=0., s=1., col=True, r=None):
    """A model the game already has (tractor, bale of hay, forge…), set down as a piece of furniture."""
    A, _, b = source(nom); r = r or M.r; an = math.radians(a); s = np.array((s, s, s) if np.isscalar(s) else s, float); o = np.array([x, y, r["z"] + z]); lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    for p in A["parts"]["near"]:
        T = corners(p, b); T[..., :3] *= s; lo, hi = np.minimum(lo, T[..., :3].min((0, 1))), np.maximum(hi, T[..., :3].max((0, 1))); T[..., :3] = turn(T[..., :3], an) + o; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T)
    c = turn(np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0.]), an); boite(M, x + c[0], y + c[1], (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, an, o[2] + lo[2], o[2] + hi[2], nom, col)
def face(M, pts, m, vers, layer="in", col=True):
    """A flat face seen from the side it looks to (vers)."""
    q = np.array(pts, float); n = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n @ np.array(vers, float) > 0 else q[::-1]; M.poly(q, m, layer, col)
FIN = 1.                                                          # how round the turned shapes are
def tour(M, prof, m, o, axe=(0, 0, 1), n=20, k=None, a0=0., a1=360., col=False, layer="meuble"):
    """A turned shape (wheel, drum, pipe, millstone): prof = [(radius, place along the axis)…], seen from outside when the profile goes along the axis."""
    n = max(6, round(n * FIN)); w = np.array(axe, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); o = np.array(o, float); k = k or metres(m); t = np.radians(np.linspace(a0, a1, n + 1)); R = np.outer(np.cos(t), u) + np.outer(np.sin(t), v); L = []; s = 0.
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        d = math.hypot(r1 - r0, h1 - h0)
        if d < 1e-6: continue
        nr, nh = (h1 - h0) / d, -(r1 - r0) / d; r = max(r0, r1, .02)
        for i in range(n):
            P = [np.concatenate([o + R[j] * q + w * h, R[j] * nr + w * nh, [t[j] * r / k, (s + e) / k]]) for j, q, h, e in ((i, r0, h0, 0), (i + 1, r0, h0, 0), (i + 1, r1, h1, d), (i, r1, h1, d))]; L.append((P[0], P[1], P[2])); L.append((P[0], P[2], P[3]))
        s += d
    T = np.array(L); c = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); ok = np.linalg.norm(c, axis=1) > 1e-9; T, c = T[ok], c[ok]; f = (c * T[:, :, 3:6].mean(1)).sum(1) < 0; T[f] = T[f][:, ::-1]; M.tri(layer, m, T)
    if col: M.extra.append(T)
def tuyau(M, pts, r, m, n=8, layer="meuble"):
    """A pipe along points."""
    for a, b in zip(pts, pts[1:]): d = np.subtract(b, a); tour(M, [(r, -r * .3), (r, np.linalg.norm(d) + r * .3)], m, a, d, n, layer=layer)
def porte_int(M, side, c0, c1, a, b, z, h=2.05, style="panneaux", bois="Porte peinte", cadre="Bois peint", son="bois"):
    """A door that turns between two rooms; side: the side one comes from."""
    M.passage("x" if side in "sn" else "y", c0, c1, a, b, z=z, h=h, bois=cadre); c = (min if side in "sw" else max)(c0, c1); F = M.local(side, c); W, H, T = b - a - .006, h - .012, .045; n = f"porte_{M.kind}_{len(M.portes)}"; M.assets[n] = M.feuille(style, W, H, T, bois, None, None, -1); t = b - .003 if side in "se" else a + .003; X, Y, _ = F(t, .03 + T / 2, 0)
    M.portes.append(dict(x=round(X, 3), y=round(Y, 3), z=round(z + .006, 3), a=ANG[side], w=round(W, 3), h=round(H, 3), s=-1, o=95, m=n, t=son, d=[round(v, 2) for v in F((a + b) / 2, 0, 0)[:2]], v=side)); M.sweep.append((X, Y, W, ANG[side], -1, z))
def porte_fermee(M, side, c, a, b, z, h=2.05, style="panneaux", bois="Porte peinte", cadre="Bois peint"):
    """A door that stays shut, on the wall 'side' of a room (c: that wall)."""
    L = M.feuille(style, b - a, h, .045, bois, None, None, 1); an = math.radians(dict(n=0, s=180, w=90, e=270)[side]); o = np.array(dict(n=(a, c - .03, z), s=(b, c + .03, z), w=(c + .03, a, z), e=(c - .03, b, z))[side], float)
    for (l, m), T in L.items(): T = T.copy(); T[..., :3] = turn(T[..., :3], an) + o; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", m, T)
    d = dict(n=(0, -1), s=(0, 1), w=(1, 0), e=(-1, 0))[side]
    for p, q, lo, hi in ((a - .09, a, z, z + h + .09), (b, b + .09, z, z + h + .09), (a, b, z + h, z + h + .09)): M.box((p, c, lo) if side in "sn" else (c, p, lo), (q, c + d[1] * .07, hi) if side in "sn" else (c + d[0] * .07, q, hi), cadre, layer="meuble", col=False)
def groupe(M, x, y, a, f, nom, w, d, h, z=None, col=True):
    """Something built by f around (0, 0, 0), set down turned by a degrees; w, d, h: what one bumps into."""
    z = M.r["z"] if z is None else z; L, X, M.L, M.extra = M.L, M.extra, {}, []; f(); N, M.L, M.extra = M.L, L, X; an = math.radians(a)
    for (l, m), T in N.items(): T = T.copy(); T[..., :3] = turn(T[..., :3], an) + np.array([x, y, z]); T[..., 3:6] = turn(T[..., 3:6], an); M.tri(l, m, T)
    boite(M, x, y, w / 2, d / 2, an, z, z + h, nom, col)
def roue(M, o, axe, R, m="Acier sombre", rayons=6, jante=.09, larg=.10, n=24, moyeu=.10):
    """A wheel with spokes."""
    e = larg / 2; tour(M, [(R - jante, -e), (R, -e), (R, e), (R - jante, e), (R - jante, -e)], m, o, axe, n); tour(M, [(0, -e * 1.3), (moyeu, -e * 1.3), (moyeu, e * 1.3), (0, e * 1.3)], m, o, axe, 12); w = np.array(axe, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); o = np.array(o, float)
    for i in range(rayons): t = 2 * math.pi * i / rayons; q = u * math.cos(t) + v * math.sin(t); M.bar(o + q * moyeu * .8, o + q * (R - jante * .6), max(.012, R * .035), m, "meuble")
_esc = Maison.escalier
def _escalier(self, x, y, vers, z=0., h=2.86, larg=1., long=None, **k):
    """The same stairs, but no chest is laid on them."""
    r = _esc(self, x, y, vers, z, h, larg, long, **k); L = long or h * 1.45; d = OUT[vers]; b = (x + d[0] * L, y + d[1] * L); ex, ey = (larg / 2, 0) if d[1] else (0, larg / 2); self.trap.append([min(x, b[0]) - ex, min(y, b[1]) - ey, max(x, b[0]) + ex, max(y, b[1]) + ey, z]); return r
Maison.escalier = _escalier
_box = Maison.box
def _boite(self, a, b, m, faces="snwetb", layer="near", col=True, k=None):
    """The same box; a big one is cut in squares, or its corners alone (in the floor, under a beam) would give it their darkness."""
    lo, hi = np.minimum(a, b).astype(float), np.maximum(a, b).astype(float); d = np.sort(hi - lo)
    if layer != "meuble" or d[2] < 1.2 or (d[0] < .2 and d[1] < .6): return _box(self, a, b, m, faces, layer, col, k)
    if col: _box(self, a, b, m, faces, "", True, k)
    for f in faces:
        ax = dict(w=0, e=0, s=1, n=1, b=2, t=2)[f]; u, v = [i for i in range(3) if i != ax]; c = (hi if f in "ent" else lo)[ax]; out = np.zeros(3); out[ax] = 1 if f in "ent" else -1; U, V = [np.linspace(lo[i], hi[i], max(1, int(math.ceil((hi[i] - lo[i]) / .85))) + 1) for i in (u, v)]
        for p, q in zip(U, U[1:]):
            for s, t in zip(V, V[1:]):
                L = []
                for x, y in ((p, s), (q, s), (q, t), (p, t)): w = np.zeros(3); w[ax], w[u], w[v] = c, x, y; L.append(tuple(w))
                n = np.cross(np.subtract(L[1], L[0]), np.subtract(L[2], L[0])); L = L if n @ out > 0 else L[::-1]
                if ax != 2: i = min(range(4), key=lambda i: (round(L[i][2], 4), 0 if abs(L[(i + 1) % 4][2] - L[i][2]) < 1e-6 else 1)); L = L[i:] + L[:i]
                self.poly(L, m, layer, False, k=k)
Maison.box = _boite
def barreaux(M, pas=.52):
    """Nobody walks or jumps through a pane: thin bars that one only bumps into, close enough for a body, not for a bullet."""
    for o in M.open:
        z = o.get("r") and o["r"]["z"]; w = o["b"] - o["a"]
        if o.get("porte") or "side" not in o or z is None or o["lo"] - z < .25 or w < pas: continue
        k = int(math.ceil(w / pas))
        for i in range(k): x = o["a"] + w * (i + .5) / k; M.bloc(o["side"], o["c0"], (x - .015, .04, o["lo"]), (x + .015, .07, o["hi"]), "Fer", layer="", col=True)
def poser(M, sauf=()):
    """What lies on a shelf or a table comes down (or up) to it exactly: nothing hovers."""
    import maisons as _m
    NON = ("d_cadre", "d_miroir", "d_horloge_mur", "d_flechettes", "d_portemanteau", "d_lustre", "d_plafonnier", "d_lampe_indus", "d_lampe_cage", "d_rideaux", "d_tapis", "d_ventilo", "d_lavabo", "d_coussins"); T, own = [], []
    for i, it in enumerate(M.items):
        for m, P, N, X in _m.pose(it): T.append(P[X]); own.append(np.full(len(X), i))
    for (l, m), t in M.L.items():
        if l == "meuble": T.append(t[..., :3]); own.append(np.full(len(t), -1))
    T, own = np.concatenate(T).astype(float), np.concatenate(own); A, B, C = T[:, 0], T[:, 1], T[:, 2]; d = (B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (B[:, 1] - A[:, 1]); ok = np.abs(d) > 1e-9; d = np.where(ok, d, 1); J = meubles()[0]
    for i, it in enumerate(M.items):
        z0 = max([r["z"] for r in M.rooms if r["x0"] - .1 <= it[1] <= r["x1"] + .1 and r["y0"] - .1 <= it[2] <= r["y1"] + .1 and r["z"] <= it[3] + .02], default=None)
        if it[0].startswith(NON + tuple(sauf)) or z0 is None or it[3] < z0 + .03: continue
        b = J[it[0][2:]]["box"]; bas = it[3] + b[2] * it[7]; an = math.radians(it[4]); best = -9.
        for ux, uy in ((0, 0), (.3, 0), (-.3, 0), (0, .3), (0, -.3)):
            e = turn(np.array([((b[0] + b[3]) / 2 + ux * (b[3] - b[0])) * it[5], ((b[1] + b[4]) / 2 + uy * (b[4] - b[1])) * it[6], 0.]), an); x, y = it[1] + e[0], it[2] + e[1]
            u = ((x - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (y - A[:, 1])) / d; v = ((B[:, 0] - A[:, 0]) * (y - A[:, 1]) - (x - A[:, 0]) * (B[:, 1] - A[:, 1])) / d; k = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (own != i); z = (A[:, 2] + u * (B[:, 2] - A[:, 2]) + v * (C[:, 2] - A[:, 2]))[k]; z = z[z < bas + .10]
            if len(z): best = max(best, z.max())
        if -.10 < bas - best < .75 and abs(bas - best) > .012: it[3] = round(it[3] - (bas - best) + .002, 3)
# ----- the glasshouse: panes in its frame, two doors that turn, benches of plants, a bed in the middle -----
FIN = .8
M = Maison('serre')
Z, X, Y0, Y1 = .07, 2.46, -4.80, 5.33
r = M.piece(-X, Y0, X, Y1, z=Z, h=2.7, sol='Dalle', plafond='', sans='snew', vide=False, plinthe='', nom='serre')
M.ote((-.63, -4.97, .06), (.63, -4.55, 2.06)); M.ote((-.63, 5.28, .06), (.63, 5.58, 2.06))      # its two dummy doors
D = dict(style='vitree', bois='Peinture verte', battants=2, cadre='Fer', tableau='Fer', seuil='Pierre de taille')
M.porte('s', 0., 1.24, 2.02, z=Z, c=-4.90, av=.04, **D); M.porte('n', 0., 1.24, 2.02, z=Z, c=5.43, av=.04, **D)
# panes, some of them missing
V = ((2.63, .06), (2.63, 2.12), (2.52, 2.98), (2.14, 3.70), (1.55, 4.30), (.82, 4.67), (0., 4.82)); h = np.random.default_rng(11); bays = np.linspace(-4.92, 5.46, 11)
G = lambda q: M.poly(q, 'Vitrage glass', 'near', False, two=True)
for s in (-1, 1):
    for (a, za), (b, zb) in zip(V, V[1:]):
        for y, y2 in zip(bays, bays[1:]):
            if h.random() > (.06 if za < 2 else .14): G([(s * a, y, za), (s * a, y2, za), (s * b, y2, zb), (s * b, y, zb)])
for y in (-4.93, 5.46):
    for s in (-1, 1):
        for a, b in ((.86, 1.38), (1.38, 1.92), (1.92, 2.55)):
            if h.random() > .08: G([(s * a, y, .06), (s * b, y, .06), (s * b, y, 2.1), (s * a, y, 2.1)])
        for (a, za), (b, zb) in zip(V[1:], V[2:]):
            if h.random() > .10: G([(0 if za > 2.9 or y > 0 else s * .8, y, za), (s * a, y, za), (s * b, y, zb), (0 if za > 2.9 or y > 0 else s * .8, y, zb)])
bs = lambda a, b, m='Planches grises', col=False: M.box(a, b, m, layer='meuble', col=col)
matiere('Terreau', 'concrete_floor_02_gris.webp', None, [.21, .15, .10], .95, .8); TERRE = 'Terreau'
def pot(x, y, z, r0=.12, h0=.2): tour(M, [(r0 * .66, 0), (r0 * .92, h0 * .8), (r0, h0 * .8), (r0, h0), (r0 * .84, h0), (r0 * .80, h0 * .86), (0, h0 * .86)], 'Tomettes', (x, y, z), n=14, k=.8)
def plante(nom, x, y, z, s, a=0.):
    """Leaves of the game (true shapes), with the light of day."""
    A, _, b = source(nom); an = math.radians(a)
    for p in A['parts']['near']: q = corners(p, b); q[..., :3] = turn(q[..., :3] * s, an) + np.array([x, y, z]); q[..., 3:6] = turn(q[..., 3:6], an); M.tri('meuble', p['m'], q)
def fleurs(x, y, z, L, l, a=0., s=.55):
    """Only the flowers of the stone trough."""
    A, _, b = source('bac_fleurs'); an = math.radians(a)
    for p in A['parts']['near']:
        if 'fleurs' not in p['m']: continue
        q = corners(p, b); c = (q[..., :3].reshape(-1, 3).min(0) + q[..., :3].reshape(-1, 3).max(0)) / 2; e = np.ptp(q[..., :3].reshape(-1, 3), axis=0); q[..., :3] = (q[..., :3] - c * (1, 1, 0) - (0, 0, q[..., 2].min())) * (L / e[0], l / e[1], s); q[..., :3] = turn(q[..., :3], an) + np.array([x, y, z]); q[..., 3:6] = turn(q[..., 3:6], an); q[..., 6:8] *= 1.5; M.tri('meuble', p['m'], q)
def table(x0, x1, y0, y1, h0=.80):
    """A planting bench: trestles, a shelf below, a rim, earth on top."""
    z = Z + h0
    for y in (y0 + .1, (y0 + y1) / 2, y1 - .1):
        for x in (x0 + .06, x1 - .06): bs((x - .035, y - .035, Z), (x + .035, y + .035, z - .12))
        bs((x0 + .03, y - .03, z - .18), (x1 - .03, y + .03, z - .12))
    bs((x0, y0, z - .12), (x1, y1, z - .09)); bs((x0 + .05, y0 + .05, Z + .22), (x1 - .05, y1 - .05, Z + .25))
    for a, b in (((x0, y0), (x1, y0 + .03)), ((x0, y1 - .03), (x1, y1)), ((x0, y0), (x0 + .03, y1)), ((x1 - .03, y0), (x1, y1))): bs((*a, z - .12), (*b, z + .05))
    M.poly([(x0 + .03, y0 + .03, z + .01), (x1 - .03, y0 + .03, z + .01), (x1 - .03, y1 - .03, z + .01), (x0 + .03, y1 - .03, z + .01)], TERRE, 'meuble', False); boite(M, (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, 0, Z, z + .06, 'table')
M.r = r
for y0, y1 in ((-4.0, -1.55), (-1.35, 1.1), (1.3, 3.75)): table(-2.42, -1.62, y0, y1); table(1.62, 2.42, y0, y1)
z = Z + .81
fleurs(-2.02, -2.8, z, 2.2, .55, 90, .42); 
for i in range(3): M.meuble('plante_b', 2.02, 1.75 + i * .78, i * 100, z=.80, s=.82, col=False)
for i in range(5): plante('buisson_1' if i % 2 else 'herbe_2', 2.0 + .1 * (-1) ** i, -1.1 + i * .48, z, (.45 if i % 2 else 1.25), i * 83)
for i in range(5): plante('buisson_1', -2.0 + .06 * (i % 2), -1.1 + i * .5, z, .42 + .05 * (i % 3), i * 71)
for i in range(4): x, y = 2.02 + .16 * (-1) ** i, -3.75 + i * .55; pot(x, y, z, .13, .2); M.meuble('plante_c', x, y, i * 50, z=.81 + .02, s=1.25, col=False) if i in (0, 2) else plante('herbe_2', x, y, z + .16, .75, i * 40)
for i in range(6): pot(-2.2 + .25 * (i % 3), 1.6 + .30 * (i // 3), z, .10, .17)
for i, (x, y) in enumerate(((-2.05, 2.5), (-2.15, 2.95), (-1.85, 3.3))): pot(x, y, z, .15, .24); plante('herbe_1', x, y, z + .2, .9, i * 65)
# the bed in the middle: bricks, earth, shrubs, a tall plant
for a, b in (((-.52, -1.6), (.52, -1.48)), ((-.52, 2.98), (.52, 3.1)), ((-.52, -1.48), (-.40, 2.98)), ((.40, -1.48), (.52, 2.98))): bs((*a, Z), (*b, Z + .36), 'Brique rouge')
M.poly([(-.40, -1.48, Z + .30), (.40, -1.48, Z + .30), (.40, 2.98, Z + .30), (-.40, 2.98, Z + .30)], TERRE, 'meuble', False); boite(M, 0, .75, .52, 2.35, 0, Z, Z + .37, 'massif')
fleurs(0, -.6, Z + .30, 1.5, .62, 90, .36); fleurs(0, 2.2, Z + .30, 1.3, .62, 90, .34); M.meuble('plante_a', 0, .75, 0, z=.02, s=1.55, col=False); plante('buisson_1', .05, 1.35, Z + .3, .8, 30); plante('buisson_1', -.05, .15, Z + .3, .75, 200)
# corners: potting bench, stove, water, tools
M.au_mur('table_d', 'n', -1.72, s=.95); M.meuble('panier', -1.9, 5.05, 10, z=.79, col=False); pot(-1.45, 5.0, Z + .79, .12, .18); pot(-1.42, 5.02, Z + .86, .12, .18); M.meuble('tabouret_b', -1.3, 4.35, 20); M.meuble('poele', 2.0, 4.75, 0, s=.95); tour(M, [(.07, 0), (.07, 2.75)], 'Metal rouille', (2.0, 4.75, Z + .8), n=10); M.meuble('seau', 1.35, 4.95, 30); M.meuble('bidon', 1.45, 4.45, 200, col=False)
for x, y in ((-2.02, -2.4), (2.02, .5), (-2.0, 2.2)): M.meuble('casier_b', x, y, 90, z=.25, col=False, s=.9)
M.meuble('carton', 2.02, -2.6, 80, z=.25, s=.9, col=False); M.meuble('tonneau', -1.98, -4.42, 0, s=.88); M.meuble('caisse_a', 1.85, -4.4, 3, s=.9); M.meuble('cruche', 1.8, -4.4, 60, z=.31, s=1.3, col=False); M.meuble('lanterne', 2.1, -4.42, 0, z=.31, col=False); M.meuble('banc', 1.2, 4.0, 270, s=.8) if 0 else None
for y in (-3.9, -2.2, -.5, 1.2, 2.9, 4.5): M.lamps.append([.9 * (-1) ** int(y * 10), y, 3.3])
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; Q = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in Q.items()), reverse=True)[:24])
poser(M); poser(M)
M.fini()
