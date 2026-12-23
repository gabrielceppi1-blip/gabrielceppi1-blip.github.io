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
# ----- the abandoned chapel under the ivy: nave, choir, sacristy; the benches are still there -----
FIN = .8
M = Maison('chapelle_lierre')
Z = .09
M.ote((-1.3, -6.45, .20), (.65, -5.0, 2.4))                       # boards that barred the door
P = dict(mur='Mur use', sol='Carreaux uses', plinthe='')
G, Hf, Yn = 6.20, 6.95, 1.22
ne = M.piece(-2.72, -4.34, 1.76, Yn, z=Z, h=G - Z, plafond='', nom='nef', **P)
co = M.piece(-2.12, Yn + .14, 1.14, 4.85, z=Z, h=5.15, plafond='Plafond bois', nom='choeur', **P)
sa = M.piece(1.30, 2.98, 3.22, 4.80, z=Z, h=2.45, plafond='Plafond bois', nom='sacristie', **dict(P, mur='Mur blanc'))
M.col = clip(M.col, (-1.02, -6.4, Z), (0., -4.4, 2.2))[0]
M.porte('s', -.51, .95, 2.12, z=Z, style='planches', bois='Planches grises', cadre='Bois sombre', tableau='Pierre de taille', c=-4.84, av=.32)
F = dict(cadre='Bois sombre', tableau='Crepi creme', croisillons=2)
for y in (-2.44, .69): M.fenetre('e', y - .32, y + .32, 1.60, 2.94, vantaux=1, **F); M.fenetre('e', y - .33, y + .33, 4.34, 5.02, vantaux=1, **dict(F, croisillons=1))
M.fenetre('s', -.95, 0., 4.38, 5.22, vantaux=2, **dict(F, croisillons=1)); M.fenetre('w', -2.76, -2.10, 4.44, 5.06, vantaux=1, **dict(F, croisillons=1)); M.fenetre('e', 3.77, 4.15, 1.40, 2.0, vantaux=1, **dict(F, croisillons=1))
bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
# boarded roof of the nave; the pieces of the fallen roof that hung below it go
for k in [k for k in M.L if k[0] == 'near']: q = M.L[k][..., :3]; top = G + (Hf - G) * (1 - np.abs(q[..., 0] + .48) / 2.24) + .04; M.L[k] = M.L[k][~((q[..., 0] > -2.72) & (q[..., 0] < 1.76) & (q[..., 1] > -4.5) & (q[..., 1] < Yn + .4)).all(1) | ~((q[..., 2] > G - .4) & (q[..., 2] < top)).any(1)]
xm = -.48; V = ((-2.72, G), (xm, Hf), (1.76, G))
for (a, za), (b, zb) in zip(V, V[1:]):
    for y0, y1 in ((-4.34, -1.6), (-1.6, Yn)): face(M, [(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], 'Plafond bois', (xm - (a + b) / 2, 0, -2))
for y, v in ((-4.34, 1), (Yn, -1)): face(M, [(-2.72, y, G), (1.76, y, G), (xm + .01, y, Hf), (xm - .01, y, Hf)], 'Mur use', (0, v, 0))
for y in (-4.25, -3.0, -1.55, -.1, 1.12):
    bs((-2.72, y - .08, G - .10), (1.76, y + .08, G + .08)); bs((xm - .06, y - .06, G + .08), (xm + .06, y + .06, Hf - .05))
    for (a, za), (b, zb) in zip(V, V[1:]): M.bar((a, y, za - .03), (b, y, zb - .04), .065, 'Bois sombre', 'meuble')
for x in (-2.72, 1.66): bs((x, -4.34, G - .08), (x + .10, Yn, G + .10))
# the arch between nave and choir: a high round opening
ax0, ax1, zi = -1.92, .94, 2.9; R_ = (ax1 - ax0) / 2; cx = (ax0 + ax1) / 2
o = dict(ax='x', c0=Yn, c1=Yn + .14, a=ax0, b=ax1, lo=Z, hi=zi + R_, side='n', r=ne); M.open.append(o); n = 10; A_ = [(cx - R_ * math.cos(math.pi * i / n), zi + R_ * math.sin(math.pi * i / n)) for i in range(n + 1)]
for (x0, z0), (x1, z1) in zip(A_, A_[1:]):
    for y, v in ((Yn, -1), (Yn + .14, 1)): face(M, [(x0, y, z0), (x1, y, z1), (x1, y, zi + R_), (x0, y, zi + R_ + .0001)], 'Mur use', (0, v, 0), col=False)
    face(M, [(x0, Yn - .03, z0), (x1, Yn - .03, z1), (x1, Yn + .17, z1), (x0, Yn + .17, z0)], 'Pierre de taille', (cx - (x0 + x1) / 2, 0, zi - (z0 + z1) / 2 - .01), 'meuble', False)
for x, v in ((ax0, 1), (ax1, -1)): face(M, [(x, Yn - .035, Z), (x, Yn + .175, Z), (x, Yn + .175, zi), (x, Yn - .035, zi)], 'Pierre de taille', (v, 0, 0)); face(M, [(x - v * .16, Yn - .035, Z), (x, Yn - .035, Z), (x, Yn - .035, zi), (x - v * .16, Yn - .035, zi)], 'Pierre de taille', (0, -1, 0)); face(M, [(x - v * .16, Yn + .175, Z), (x, Yn + .175, Z), (x, Yn + .175, zi), (x - v * .16, Yn + .175, zi)], 'Pierre de taille', (0, 1, 0)); face(M, [(x - v * .16, Yn - .035, Z), (x - v * .16, Yn, Z), (x - v * .16, Yn, zi), (x - v * .16, Yn - .035, zi)], 'Pierre de taille', (-v, 0, 0)); face(M, [(x - v * .16, Yn + .14, Z), (x - v * .16, Yn + .175, Z), (x - v * .16, Yn + .175, zi), (x - v * .16, Yn + .14, zi)], 'Pierre de taille', (-v, 0, 0)); bs((x - v * .20, Yn - .07, zi - .10), (x + v * .05, Yn + .21, zi), 'Pierre de taille'); bs((x - v * .20, Yn - .07, Z), (x + v * .03, Yn + .21, Z + .22), 'Pierre de taille')
M.passage('y', 1.14, 1.30, 3.25, 4.25, z=Z, h=2.05, bois='Bois sombre')
def couche(n, x, y, z, a, rx=0., ry=0., s=1., col=None):
    """A piece of furniture thrown down: tipped by rx (forward) and ry (sideways), then turned by a; z: its lowest point above the floor."""
    J, b = meubles(); s = np.array((s, s, s) if np.isscalar(s) else s, float); X_, Y_ = math.radians(rx), math.radians(ry); A = np.array([[1, 0, 0], [0, math.cos(X_), -math.sin(X_)], [0, math.sin(X_), math.cos(X_)]]); B = np.array([[math.cos(Y_), 0, math.sin(Y_)], [0, 1, 0], [-math.sin(Y_), 0, math.cos(Y_)]]); Q_ = B @ A; L = []
    for p in J[n]['parts']: k = p['n'] * 12; L.append((p['m'], b[p['p']:p['p'] + k].view(np.float32).reshape(-1, 3) * s @ Q_.T, b[p['nr']:p['nr'] + k].view(np.float32).reshape(-1, 3) @ Q_.T, b[p['u']:p['u'] + p['n'] * 8].view(np.float32).reshape(-1, 2)))
    A_ = np.concatenate([l[1] for l in L]); lo, hi = A_.min(0), A_.max(0); an = math.radians(a); c = np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]); O = np.array([x, y, M.r['z'] + z])
    for m, P_, N_, U_ in L: U_ = U_.copy(); U_[:, 1] = 1 - U_[:, 1]; M.tri('meuble', m, np.concatenate([turn(P_ - c, an) + O, turn(N_, an), U_], 1).reshape(-1, 3, 8).astype(float))
    if col is not False: boite(M, x, y, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, an, O[2], O[2] + hi[2] - lo[2], n)
M.trap.append([.85, -4.34, 1.76, -3.4, Z])
# ----- nave -----
M.r = ne; b = (.76, 1, 1)
for i, y in enumerate((-2.55, -1.5, -.45)): M.meuble('banc_eglise', -1.86, y, 180 + (i % 3 - 1) * 3, s=b)
M.meuble('banc_eglise', .92, -1.55, 177, s=b); M.meuble('banc_eglise', .90, -.35, 186, s=b); couche('banc_eglise', .75, -3.0, 0, 158, rx=-92, s=b)
M.au_mur('armoire_c', 'w', .25, s=.9) if 0 else None; M.au_mur('cadre_b', 'w', -1.5, z=1.75); M.au_mur('cadre_b', 'e', -.9, z=1.75, s=.9); couche('cadre_b', -2.45, -3.55, 0, 80, rx=12, col=False)
tour(M, [(.27, 0), (.27, .08), (.14, .16), (.12, .62), (.27, .78), (.33, .82), (.33, .94), (.27, .94), (.22, .86), (0, .84)], 'Pierre de taille', (1.30, -3.88, Z), n=18, col=True); M.meuble('chaise_c', -2.3, -3.95, 40); couche('chaise_c', -1.55, -3.75, 0, 20, rx=-95); M.meuble('seau', -1.95, .65, 0); M.meuble('caisse_mil', 1.05, .72, 4, s=.75); M.meuble('lanterne', .7, .55, 0, col=False)
for x, y, a, l in ((-.35, -3.55, 25, 1.9), (-.9, -3.3, 70, 1.4), (.1, .55, 12, 1.6)): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M.bar((x - c * l / 2, y - s * l / 2, Z + .05), (x + c * l / 2, y + s * l / 2, Z + .07), .05, 'Bois sombre', 'meuble')
M.lampe('lustre_c', xm, -1.6, r=dict(ne, h=G - Z + .4), long=2.5); M.lamps.append([.7, .5, .9]); M.lamps.append([xm, -3.6, 3.2])
# ----- choir -----
M.r = co; bs((-2.12, 2.62, Z), (1.14, 4.85, Z + .17), 'Pierre de taille', True); C = dict(co, z=Z + .17); M.trap.append([-2.12, 2.62, 1.14, 4.85, Z]); M.au_mur('autel', 'n', cx, r=C, s=1.05)
for x in (-.75, -.55, .0, .2): M.meuble('bougeoir', cx + x + .28, 4.36, 0, z=1.17, r=C, col=False, s=1.2)
M.meuble('cadre_b', cx, 4.72, 0, z=2.4, r=C, s=1.7, col=False); M.meuble('chaise_d', -1.62, 3.5, 62, r=C); M.meuble('tapis_3', cx, 3.35, 90, z=.17, s=(.5, .5, 1)); M.meuble('buste', -1.75, 4.55, 15, z=.95, r=C, col=False); tour(M, [(.22, 0), (.22, .08), (.15, .14), (.14, .80), (.21, .9), (.21, .95), (0, .95)], 'Pierre de taille', (-1.75, 4.55, Z + .17), n=14, col=True)
for i in range(7): x, y = .55 + .09 * (i % 4), 4.52 + .1 * (i // 4); tour(M, [(.017, 0), (.017, .08 + .03 * (i * 5 % 4)), (0, .08 + .03 * (i * 5 % 4))], 'Cire', (x, y, Z + .17), n=7)
M.lampe('lustre_c', cx, 2.4, long=1.6); M.lamps.append([cx, 4.1, 2.6]); M.lamps.append([.72, 4.3, .85]); M.lamps.append([cx - 1.2, 3.9, 1.5])
# ----- sacristy -----
M.r = sa; M.au_mur('commode_a', 'n', 2.3, s=.95); M.au_mur('bougeoir', 'n', 2.05, z=1.15, e=.2, col=False); M.au_mur('livres_a', 'n', 2.5, z=1.15, e=.12, col=False); M.au_mur('portemanteau', 's', 2.4, z=1.55, s=.9); M.lampe('lampe_indus', 2.2, 3.9, s=.55)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; Q = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in Q.items()), reverse=True)[:24])
barreaux(M)
poser(M); poser(M)
M.fini()
