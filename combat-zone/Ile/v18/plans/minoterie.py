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
# ----- the flour mill: nave open to the roof, a gallery round it, roller mills, stones, silos, spouts -----
FIN = .8
M = Maison('minoterie')
matiere('Toile de sac', 'plus_dedans_rough_linen_d.webp', 'plus_dedans_rough_linen_n.webp', [1.42, 1.12, .74], .95, .6)
Z, E, U = .06, 3.60, 5.90
X, Y0, Y1, Xn = 7.24, -7.08, 7.06, 4.55
O = (-4.4, Y0, 4.4, 4.75); O2 = (-4.4, Y0, 4.4, Y1)
P = dict(mur='Mur use', plinthe='')
r0 = M.piece(-X, Y0, X, Y1, z=Z, h=3.36, sol='Beton', plafond='Plafond bois', tremie_h=O, nom='moulin', **P)
r1 = M.piece(-X, Y0, X, Y1, z=E, h=U - E, sol='Plancher brut', plafond='Plafond bois', tremie=O, tremie_h=O2, nom='galerie', **P)
r2 = M.piece(-Xn, Y0, Xn, Y1, z=U, h=3.5, sol='', plafond='', tremie=(-Xn, Y0, Xn, Y1), nom='nef', **P)
for k in [k for k in M.L if k[0] == 'near']: M.L[k] = np.concatenate(clip(M.L[k], (-1.5, -8, -.1), (0, 8, 3.5)))
for s, c in (('s', -7.394), ('n', 7.354)): M.porte(s, 0., 2.72, 3.22, z=Z, c=c, style='sienne', battants=2, cadre='Acier sombre', tableau='Crepi gris', seuil='Beton')
F = dict(cadre='Fer', tableau='Crepi gris')
for s in 'ew':
    for a, b in ((-6.82, -4.37), (-3.10, -.65), (.62, 3.07), (4.34, 6.80)): M.fenetre(s, a, b, 1.92, 3.10, croisillons=2, vantaux=4, **F); M.fenetre(s, a, b, 4.40, 5.58, croisillons=2, vantaux=4, **F)
    for a, b in ((-6.80, -4.37), (4.37, 6.80)): M.fenetre(s, a, b, 8.12, 9.28, croisillons=2, vantaux=4, **F)
for s in 'sn':
    for a, b in ((-4.06, -2.21), (2.21, 4.06)): M.fenetre(s, a, b, 1.92, 3.36, croisillons=2, vantaux=3, **F)
    for a, b, lo in ((-1.37, -.64, 6.9), (-.37, .37, 6.9), (.64, 1.37, 6.9), (1.90, 2.50, 7.5), (2.83, 3.44, 7.5), (-2.50, -1.90, 7.5), (-3.44, -2.83, 7.5)): M.fenetre(s, a, b, lo, 9.34, croisillons=3, vantaux=1, **F)
bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
# roof of the nave
V = ((-Xn, 9.40), (-2.3, 10.42), (0., 10.86), (2.3, 10.42), (Xn, 9.40))
for (a, za), (b, zb) in zip(V, V[1:]):
    for y0, y1 in ((Y0, 0.), (0., Y1)): face(M, [(a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za)], 'Plafond bois', (-(a + b) * .2, 0, -1))
for y, v in ((Y0, 1), (Y1, -1)): face(M, [(-Xn, y, 9.4), (Xn, y, 9.4), (2.3, y, 10.42), (-2.3, y, 10.42)], 'Mur use', (0, v, 0)); face(M, [(-2.3, y, 10.42), (2.3, y, 10.42), (.01, y, 10.86), (-.01, y, 10.86)], 'Mur use', (0, v, 0))
for y in (-4.75, -1.6, 1.6, 4.75):
    for x in (-4.42, 4.42): M.box((x - .13, y - .13, Z), (x + .13, y + .13, 9.4), 'Bois sombre', layer='meuble'); M.bar((x, y - .1, 2.75), (x, y - .8, 3.36), .06, 'Bois sombre', 'meuble'); M.bar((x, y + .1, 2.75), (x, y + .8, 3.36), .06, 'Bois sombre', 'meuble')
    bs((-Xn, y - .10, 9.18), (Xn, y + .10, 9.42)); bs((-.08, y - .08, 9.42), (.08, y + .08, 10.8))
    for (a, za), (b, zb) in zip(V, V[1:]): M.bar((a, y, za - .04), (b, y, zb - .04), .08, 'Bois sombre', 'meuble')
    for s in (-1, 1): bs((s * 4.4, y - .09, 3.20), (s * X, y + .09, 3.42)); bs((s * 4.4, y - .08, 5.72), (s * X, y + .08, 5.9))
for x in (-4.42, 4.42): bs((x - .14, Y0, 3.14), (x + .14, Y1, 3.62)); bs((x - .12, Y0, 5.70), (x + .16, Y1, 5.96))
bs((-4.4, 4.62, 3.14), (4.4, 4.86, 3.62))
# stairs and railings of the gallery
M.r = r0; M.escalier(-3.72, -.42, 'n', Z, E - Z, 1.05, long=5.15, rampe='d')
M.garde_corps((4.30, Y0, E), (4.30, 4.72, E), 1.); M.garde_corps((-4.30, Y0, E), (-4.30, 4.72, E), 1.); M.garde_corps((-3.15, 4.72, E), (4.30, 4.72, E), 1.)
# ----- machines -----
V_, A, R, L = 'Peinture verte', 'Fonte', 'Metal rouille', 'Toile de sac'
def entonnoir(x, y, z0, z1, r0_, r1_, m): tour(M, [(r0_, 0), (r1_, z1 - z0), (r1_, z1 - z0 + .10), (r1_ - .04, z1 - z0 + .10), (r1_ - .04, z1 - z0), (r0_, .04)], m, (x, y, z0), n=5 if FIN < 1 else 4, a0=45, a1=405) if 0 else trapeze(x, y, z0, z1, r0_, r1_, m)
def trapeze(x, y, z0, z1, a, b, m):
    """A square funnel."""
    p = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(4):
        (i0, j0), (i1, j1) = p[i], p[(i + 1) % 4]; M.poly([(x + i0 * a, y + j0 * a, z0), (x + i1 * a, y + j1 * a, z0), (x + i1 * b, y + j1 * b, z1), (x + i0 * b, y + j0 * b, z1)], m, 'meuble', False, two=True)
    for i0, j0, i1, j1 in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)): M.bar((x + i0 * b, y + j0 * b, z1), (x + i1 * b, y + j1 * b, z1), .025, 'Bois sombre', 'meuble')
def cylindre():
    """A roller mill."""
    bs((-.62, -.42, 0), (.62, .42, .14), A); bs((-.56, -.36, .14), (.56, .36, .95), V_); bs((-.52, -.41, .30), (-.05, -.36, .82), 'Bois clair'); bs((.05, -.41, .30), (.52, -.36, .82), 'Bois clair'); bs((-.60, -.40, .95), (.60, .40, 1.02), A)
    bs((-.50, -.28, 1.02), (.50, .28, 1.34), V_); M.poly([(-.40, -.30, 1.08), (.40, -.30, 1.08), (.40, -.30, 1.28), (-.40, -.30, 1.28)], 'Vitrage glass', 'meuble', False); trapeze(0, 0, 1.34, 1.72, .12, .36, 'Bois clair')
    for x in (-.30, .30): roue(M, (x, -.47, .97), (0, -1, 0), .10, 'Laiton', 3, .02, .025, 14, .025)
    roue(M, (.70, .05, .62), (1, 0, 0), .30, R, 4, .05, .12, 18, .06); roue(M, (-.70, .05, .62), (1, 0, 0), .20, A, 4, .04, .08, 16, .05)
def meules():
    """A pair of stones in their wooden case, on a frame, with its hopper."""
    for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)): bs((i * .72 - .09, j * .72 - .09, 0), (i * .72 + .09, j * .72 + .09, .80))
    bs((-.95, -.95, .80), (.95, .95, .92)); tour(M, [(.78, 0), (.78, .26), (.05, .26)], 'Pierre de taille', (0, 0, .92), n=28); tour(M, [(.84, .20), (.84, .56), (.80, .60), (.14, .62)], 'Bois clair', (0, 0, .92), n=28); tour(M, [(.845, 0), (.86, 0), (.86, .05), (.845, .05)], 'Fer', (0, 0, 1.38), n=28); tour(M, [(.845, 0), (.86, 0), (.86, .05), (.845, .05)], 'Fer', (0, 0, 1.18), n=28)
    for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)): M.bar((i * .5, j * .5, 1.54), (i * .36, j * .36, 2.02), .03, 'Bois sombre', 'meuble')
    trapeze(0, 0, 1.72, 2.25, .08, .46, 'Bois clair'); tour(M, [(.05, 0), (.05, .8)], A, (0, 0, 0), n=10); tour(M, [(0, 0), (.42, 0), (.42, .10), (.30, .14), (0, .14)], R, (0, 0, .42), n=24)
    for i in range(20): t = math.radians(18 * i); M.bar((.40 * math.cos(t), .40 * math.sin(t), .47), (.47 * math.cos(t), .47 * math.sin(t), .47), .025, R, 'meuble')
    bs((.86, -.18, .62), (1.25, .18, .70), 'Bois clair'); M.bar((.80, 0, .98), (1.10, 0, .72), .09, 'Bois clair', 'meuble')
def silo():
    tour(M, [(.12, 1.05), (.6, 1.62), (1.05, 2.15), (1.05, 2.75), (1.05, 3.65), (1.05, 4.7), (1.05, 5.7), (1.05, 6.3), (.95, 6.42), (0, 6.75)], 'Tole grise', (0, 0, 0), n=26)
    for z in (2.3, 3.2, 4.2, 5.2, 6.1): tour(M, [(1.05, 0), (1.075, 0), (1.075, .07), (1.05, .07)], R, (0, 0, z), n=26)
    for i in range(4): t = math.radians(45 + 90 * i); c, s = math.cos(t), math.sin(t); M.bar((c * 1.02, s * 1.02, 0), (c * 1.02, s * 1.02, 2.3), .06, A, 'meuble'); d = math.radians(135 + 90 * i); M.bar((c * 1.02, s * 1.02, .3), (math.cos(d) * 1.02, math.sin(d) * 1.02, 1.5), .03, A, 'meuble')
    tour(M, [(.13, 0), (.13, .16)], R, (0, 0, .95), n=12)
def sac(x, y, z, a=0., debout=False, t=1.):
    """A sack of flour (linen), lying or standing."""
    n, h = 8, 5; w = np.array((.34, .21, .115) if not debout else (.21, .16, .36)) * t; an = math.radians(a); g = lambda v, e: np.sign(v) * np.abs(v) ** e; G = []
    for j in range(h + 1):
        f = -math.pi / 2 + math.pi * j / h
        for i in range(n + 1): q = 2 * math.pi * i / n; G.append(np.array([g(math.cos(f), .45) * g(math.cos(q), .55), g(math.cos(f), .45) * g(math.sin(q), .55), g(math.sin(f), .75)]))
    G = np.array(G).reshape(h + 1, n + 1, 3); N = G / np.array((.8, .8, .8)); N = N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-6); Q = turn(G * w, an) + np.array([x, y, z + w[2]]); N = turn(N, an); T = []
    for j in range(h):
        for i in range(n):
            c = [np.concatenate([Q[j_, i_], N[j_, i_], [i_ / n * 2.2, j_ / h * 1.1]]) for j_, i_ in ((j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i))]; T += [[c[0], c[1], c[2]], [c[0], c[2], c[3]]]
    T = np.array(T); k = np.linalg.norm(np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]), axis=1) > 1e-7; M.tri('meuble', L, T[k])
def tas(x, y, a, rangs, cols=2, z=None):
    """A pile of sacks; what one bumps into is one box."""
    z = M.r['z'] if z is None else z; an = math.radians(a)
    for k, n in enumerate(rangs):
        for i in range(n):
            for j in range(cols): p = turn(np.array([(i - (n - 1) / 2) * .44, (j - (cols - 1) / 2) * .68, 0.]), an); sac(x + p[0], y + p[1], z + k * .215, a + 90 + (i * 7 + j * 5 + k * 11) % 9 - 4)
    boite(M, x, y, max(rangs) * .22, cols * .34, an, z, z + len(rangs) * .215 + .02, 'sacs')
M.r = r0
for y in (-5.3, -3.6, -1.9, -.2): groupe(M, 5.35, y, 270, cylindre, 'cylindre', 1.45, .95, 1.75)
groupe(M, 2.2, 1.6, 0, meules, 'meules', 1.95, 1.95, 2.2); groupe(M, 1.7, -2.3, 0, silo, 'silo', 1.75, 1.75, 6.5); groupe(M, -1.75, -3.9, 0, silo, 'silo', 1.75, 1.75, 6.5) if 0 else None
# spouts: from the mills to the sifter hung in the nave, from the silo to the stones
bs((-1.0, -1.35, 6.55), (2.7, 1.15, 7.85), 'Bois clair'); bs((-1.08, -1.43, 6.45), (2.78, 1.23, 6.58)); bs((-1.08, -1.43, 7.80), (2.78, 1.23, 7.95)); bs((-1.08, -1.43, 6.93), (2.78, 1.23, 7.0))
for x in (-.9, .85, 2.6):
    bs((x - .06, -1.42, 6.45), (x + .06, -1.34, 7.95)); bs((x - .06, 1.14, 6.45), (x + .06, 1.22, 7.95))
    for y in (-1.3, 1.1): M.bar((x, y, 7.9), (x, y, 9.4 if abs(x) > 4 else 10.3), .025, A, 'meuble')
for i, y in enumerate((-5.3, -3.6, -1.9, -.2)): tuyau(M, [(5.35, y, Z + 1.60), (4.95, y, 3.9), (2.3 - .4 * i, -.9 + .45 * i, 6.5)], .085, 'Tole grise', 9)
tuyau(M, [(2.2, 1.6, Z + 2.1), (2.2, 1.35, 5.2), (1.9, .7, 6.5)], .085, 'Tole grise', 9); tuyau(M, [(1.7, -2.3, 6.7), (1.4, -1.6, 7.6)], .12, R, 10); tuyau(M, [(1.7, -2.3, 1.05), (1.7, -1.2, .75), (1.9, .55, .72)], .09, R, 9)
# bucket lift
bs((-.62, 3.55, Z), (-.12, 3.95, 9.05), 'Bois clair', True); bs((-.72, 3.45, 8.6), (-.02, 4.05, 9.12)); bs((-.70, 3.48, Z), (-.04, 4.02, .55)); tuyau(M, [(-.35, 3.6, 8.7), (.1, 1.0, 7.9)], .10, 'Tole grise', 9); roue(M, (-.37, 3.42, 8.86), (0, -1, 0), .26, R, 4, .05, .08, 18, .05)
for x, y, z in ((-2.6, 1.6, 4.4), (3.3, -5.7, 3.3), (-3.4, 0., 8.4), (3.6, 0., 8.4), (0., 5.2, 6.6)): M.lamps.append([x, y, z])
# line shaft over the mills
tour(M, [(.035, 0), (.035, 7.2)], A, (6.35, -6.2, 3.0), (0, 1, 0), 10)
for y in (-5.98, -4.28, -2.58, -.88):
    roue(M, (6.35, y, 3.0), (0, 1, 0), .26, R, 4, .05, .12, 18, .05)
    for s in (-1, 1): M.poly([(6.35 + s * .26, y - .05, 3.0), (6.35 + s * .26, y + .05, 3.0), (5.4 + s * .29, y + .05, Z + .62), (5.4 + s * .29, y - .05, Z + .62)], 'Noir', 'meuble', False, two=True)
# sacks, scales, trolley, the miller's desk behind a glass partition
tas(-6.1, .4, 90, (3, 3, 2)); tas(-6.1, 2.1, 90, (3, 3, 3, 1)); tas(-1.9, -5.2, 0, (3, 2)); tas(5.9, 2.9, 0, (3, 3, 2)); tas(3.3, 6.2, 90, (2, 2, 1), 2)
sac(-2.7, -1.0, Z, 20, True); sac(-2.35, -1.25, Z, 70, True); sac(3.2, .45, Z, 10, True)
M.meuble('chariot', -5.3, 4.3, 262, s=.85); pose(M, 'palette_seule', 5.6, 5.4, 4, col=False); tas(5.6, 5.4, 4, (2, 2), 2, Z + .16)
bs((-2.95, 1.35 + 1.6, Z), (-2.25, 3.75, Z + .14), A, True) ; bs((-2.68, 3.72, Z + .1), (-2.52, 3.86, Z + 1.35), V_); tour(M, [(0, 0), (.24, 0), (.26, .03), (.26, .12), (.22, .14), (0, .14)], V_, (-2.6, 3.72, Z + 1.5), (0, -1, 0), 24); tour(M, [(.215, 0), (0, 0)], 'Papier', (-2.6, 3.575, Z + 1.5), (0, -1, 0), 24)
for a, b in (((-7.24, -3.42, Z), (-4.75, -3.34, Z + 1.0)), ((-4.83, -5.35, Z), (-4.75, -3.42, Z + 1.0))): bs(a, b, 'Lambris', True); bs((a[0] - (0 if a[0] < -7 else .02), a[1] - .02, Z + .98), (b[0] + .02, b[1] + .02, Z + 1.05)); bs((a[0], a[1], Z + 2.35), (b[0], b[1], Z + 2.45))
for x in (-7.2, -6.4, -5.6, -4.79): bs((x - .03, -3.41, Z + 1.0), (x + .03, -3.35, Z + 2.4))
for y in (-5.32, -4.4): bs((-4.82, y - .03, Z + 1.0), (-4.76, y + .03, Z + 2.4))
M.poly([(-7.2, -3.38, Z + 1.05), (-4.8, -3.38, Z + 1.05), (-4.8, -3.38, Z + 2.35), (-7.2, -3.38, Z + 2.35)], 'Vitrage glass', 'near', True, two=True); M.poly([(-4.79, -5.32, Z + 1.05), (-4.79, -3.4, Z + 1.05), (-4.79, -3.4, Z + 2.35), (-4.79, -5.32, Z + 2.35)], 'Vitrage glass', 'near', True, two=True)
M.meuble('bureau', -6.0, -4.35, 180, s=.8); M.meuble('chaise_b', -6.0, -5.1, 170); M.meuble('lampe_tuyau', -5.5, -4.2, 200, z=.63, col=False); M.meuble('radio', -6.4, -4.15, 170, z=.63, col=False); M.au_mur('etagere_b', 's', -6.45); M.au_mur('commode_c', 'w', -4.4, s=.9) if 0 else None; M.au_mur('horloge_mur', 'w', -5.4, z=2.0); M.au_mur('portemanteau', 's', -5.3, z=1.6, s=.8)
M.au_mur('rack', 'n', -5.2); M.au_mur('bidon', 'n', -5.3, z=.95, e=.1, col=False); M.au_mur('fut', 'n', -6.3); M.au_mur('servante', 'n', -3.2) ; M.au_mur('boite_outils', 'n', -3.2, z=.96, e=.2, col=False)
for x, y in ((-5.8, -4.6), (-5.8, 2.6), (5.9, 1.8), (.2, 5.9)): M.lampe('lampe_indus', x, y, s=.8)
for x, y in ((-2.6, -4.6), (2.9, 3.6)): M.lampe('lampe_indus', x, y, r=dict(r2, h=3.3), long=2.4)
M.trap += [[x - .15, y - .15, x + .15, y + .15, Z] for x in (-4.42, 4.42) for y in (-4.75, -1.6, 1.6, 4.75)] + [[-.75, 3.4, .0, 4.1, Z]]
M.trap += [[-7.24, -3.5, -4.7, -3.3, Z], [-4.85, -5.4, -4.7, -3.3, Z]]
# gallery
M.r = r1; tas(6.4, -5.4, 0, (3, 3, 2, 1)); tas(6.4, -3.2, 0, (3, 2)); tas(-6.4, -5.9, 0, (3, 3, 2)); M.au_mur('rayon_c', 'w', -2.4); M.au_mur('carton', 'w', -2.9, z=1.24, e=.05, col=False); M.au_mur('boite_outils', 'w', -1.9, z=.62, e=.1, col=False); M.au_mur('table_e', 'w', 1.9); M.meuble('lanterne', -6.7, 1.4, 0, z=.77, col=False); M.meuble('bol', -6.8, 2.2, 0, z=.77, col=False); M.meuble('tabouret_b', -5.9, 1.9, 0); M.au_mur('caisse_b', 'n', -5.6); M.au_mur('tonneau', 'n', -2.2); M.au_mur('tonneau', 'n', -1.3); M.au_mur('caisse_a', 'n', 1.2); M.au_mur('rack', 'e', 1.9); M.au_mur('carton', 'e', 1.8, z=.95, e=.03, col=False); M.au_mur('carton', 'e', 2.0, z=.48, e=.03, col=False); M.meuble('caisse_mil', 6.3, 5.6, 82, s=.8); M.au_mur('malle', 'e', 4.0)
for x, y in ((-5.9, -1.0), (5.9, -1.0), (0., 6.0)): M.lampe('lampe_indus', x, y, s=.75)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; C = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in C.items()), reverse=True)[:24])
barreaux(M)
poser(M); poser(M)
M.fini()
