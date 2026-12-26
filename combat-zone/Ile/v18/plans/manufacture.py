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
# ----- the factory: machine shop below, offices on a gallery, store room upstairs -----
FIN = .72
M = Maison('manufacture')
Z, H, E = .22, 3.10, 6.04                                         # shop floor, gallery, upper floor
X0, X1, Y0, Y1, Xc = -14.55, 14.5, -4.42, 4.48, 8.2
Ti = M.trou_escalier(7.0, -3.82, 'w', E - H, 1.1); Ti = (Ti[0], Ti[1], Ti[2] + .75, Ti[3])         # longer than the tool says: the head must pass under a thick floor
P = dict(mur='Brique rouge', plinthe='')
at = M.piece(X0, Y0, Xc, Y1, z=Z, h=5.55, sol='Beton', plafond='Beton', tremie_h=Ti, nom='atelier', **P)
ve = M.piece(Xc + .12, Y0, X1, -.06, z=Z, h=2.72, mur='Mur creme', sol='Carreaux uses', plinthe='Bois sombre', nom='vestiaire')
re = M.piece(Xc + .12, .06, X1, Y1, z=Z, h=2.72, mur='Brique peinte', sol='Beton', plinthe='', nom='réserve')
bp = M.piece(Xc + .12, Y0, X1, -.06, z=H, h=2.62, mur='Lambris', sol='Parquet use', plinthe='Bois sombre', nom='bureau du patron')
be = M.piece(Xc + .12, .06, X1, Y1, z=H, h=2.62, mur='Mur use', sol='Vieux plancher', plinthe='Bois sombre', nom='bureau de dessin')
ha = M.piece(X0, Y0, X1, Y1, z=E, h=3.75, sol='Vieux plancher', plafond='Plafond bois', tremie=Ti, nom='magasin', **P)
for k in [k for k in M.L if k[0] == 'near']: M.L[k] = np.concatenate(clip(M.L[k], (-15.0, -3.35, 0), (-14.6, -1.12, 4.4)))
M.porte('w', -1.12, 4.24, 3.93, z=Z, style='sienne', battants=2, cadre='Acier sombre', tableau='Brique rouge', son='metal', seuil='Beton', ouverte=92)
M.porte('e', -3.0, 1.05, 2.12, z=Z, style='metal', bois='Acier sombre', cadre='Acier sombre', tableau='Brique rouge', son='metal', seuil='Beton')
XS = ((-14.28, -10.36), (-9.68, -5.76), (-4.23, -.31), (.36, 4.28), (5.80, 9.72), (10.42, 14.30)); XN = ((-14.27, -10.36), (-9.66, -5.76), (-4.22, -.31), (.37, 4.26), (5.80, 9.72), (10.42, 14.30))
F = dict(cadre='Fer', tableau='Brique rouge', croisillons=2, vantaux=4, verre=False); hasard = np.random.default_rng(4)
def carreaux(side, q, a, b, lo, hi):
    """Panes: most of them are there, some are broken."""
    f = M.local(side, q)
    for i in range(4):
        for j in range(3):
            if hasard.random() < .80: u, v, s, t = a + (b - a) * i / 4, a + (b - a) * (i + 1) / 4, lo + (hi - lo) * j / 3, lo + (hi - lo) * (j + 1) / 3; M.poly([f(u, .1, s), f(v, .1, s), f(v, .1, t), f(u, .1, t)], 'Vitrage glass', 'near', False, two=True)
for s, L in (('s', XS), ('n', XN)):
    for a, b in L:
        for lo, hi in ((2.56, 4.88), (6.62, 9.02)):
            if lo < 5 and a > 5: 
                if a < 10: M.fenetre(s, a, 8.05, lo, hi, **F); carreaux(s, M.open[-1]['c0'], a, 8.05, lo, hi); M.fenetre(s, 8.46, b, 3.40, hi, **dict(F, croisillons=1, vantaux=2)); carreaux(s, M.open[-1]['c0'], 8.46, b, 3.40, hi)
                if a > 10: M.fenetre(s, a, b, 3.35, hi, **dict(F, croisillons=1)); carreaux(s, M.open[-1]['c0'], a, b, 3.35, hi)      # behind these two are the offices
                continue
            M.fenetre(s, a, b, lo, hi, **F); carreaux(s, M.open[-1]['c0'], a, b, lo, hi)
M.fenetre('w', -1.93, 1.95, 6.66, 9.06, **F); carreaux('w', M.open[-1]['c0'], -1.93, 1.95, 6.66, 9.06); M.fenetre('e', -1.93, 1.95, 6.68, 9.06, **F); carreaux('e', M.open[-1]['c0'], -1.93, 1.95, 6.68, 9.06)
for a, b in ((-1.92, -.16), (.16, 1.93)): M.fenetre('e', a, b, 3.40, 4.97, **dict(F, croisillons=1, vantaux=2)); carreaux('e', M.open[-1]['c0'], a, b, 3.40, 4.97)
M.passage('y', Xc, Xc + .12, -2.4, -1.4, z=Z, bois='Acier sombre'); M.passage('y', Xc, Xc + .12, .9, 2.3, z=Z, h=2.2, bois='Acier sombre'); M.passage('y', Xc, Xc + .12, -1.3, -.4, z=H, bois='Bois sombre'); M.passage('y', Xc, Xc + .12, .5, 1.4, z=H, bois='Bois sombre')
for a, b in ((-2.9, -1.6), (1.75, 3.6)):                         # the offices look down on the shop
    o = dict(ax='y', c0=Xc, c1=Xc + .12, a=a, b=b, lo=H + .95, hi=H + 2.05, side='w', r=at); M.open.append(o); M.reveal(o, 'Bois sombre', 'meuble'); M.poly([(Xc + .06, a, H + .95), (Xc + .06, b, H + .95), (Xc + .06, b, H + 2.05), (Xc + .06, a, H + 2.05)], 'Vitrage glass', 'near', False, two=True); m = (a + b) / 2; M.box((Xc, m - .025, H + .95), (Xc + .12, m + .025, H + 2.05), 'Bois sombre', layer='meuble')
bs = lambda a, b, m='Acier sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
# gallery, its stairs, the stairs to the upper floor
M.r = at; bs((6.95, Y0, H - .10), (Xc, Y1, H), 'Caillebotis', True); bs((6.93, Y0, H - .22), (7.03, Y1, H + .02)); M.escalier(2.7, 3.90, 'e', Z, H - Z, 1.1, long=4.25, m='Acier sombre', rampe='d'); M.escalier(7.0, -3.82, 'w', H, E - H, 1.1, m='Acier sombre', rampe='d')
M.garde_corps((6.98, -3.24, H), (6.98, 3.34, H), 1., 'Acier sombre')
for y in (-3.2, 0., 3.3): bs((6.98, y - .06, Z), (7.10, y + .06, H - .1), 'Acier sombre', True)
x0, y0, x1, y1 = Ti; M.garde_corps((x0, y1, E), (x1, y1, E), 1., 'Acier sombre'); M.garde_corps((x1, y0, E), (x1, y1, E), 1., 'Acier sombre')
# iron columns and beams
for x in (-11.4, -5.2, 1.4):
    for y in (-1.55, 1.75): tour(M, [(.17, 0), (.17, .12), (.10, .16), (.09, 5.0), (.17, 5.12), (.17, 5.24)], 'Fonte', (x, y, Z), n=10, col=True)
for x in (-14.4, -11.4, -8.3, -5.2, -1.9, 1.4, 4.9, 8.0): bs((x - .09, Y0, 5.44), (x + .09, Y1, 5.50)); bs((x - .03, Y0, 5.50), (x + .03, Y1, 5.77))
for x in (-11.4, -5.2, 1.4, 8.0):
    for y in (-1.55, 1.75): tour(M, [(.12, 0), (.12, .08), (.075, .11), (.07, 3.45), (.13, 3.55), (.13, 3.62)], 'Fonte', (x, y, E), n=10, col=True)
    bs((x - .10, Y0, E + 3.55), (x + .10, Y1, E + 3.75), 'Bois sombre')
# line shaft with its pulleys and belts
Ya, Za = -2.55, 4.75; tour(M, [(.035, 0), (.035, 14.6)], 'Acier sombre', (-12.6, Ya, Za), (1, 0, 0), 10)
for x in (-12.2, -8.3, -5.2, -1.9, 1.6): bs((x - .04, Ya - .05, Za + .02), (x + .04, Ya + .05, 5.5)); tour(M, [(0, -.06), (.08, -.06), (.08, .06), (0, .06)], 'Metal rouille', (x, Ya, Za), (1, 0, 0), 10)
def courroie(x, R, y, z, r):
    for s in (-1, 1): M.poly([(x - .05, Ya + s * R, Za), (x + .05, Ya + s * R, Za), (x + .05, y + s * r, z), (x - .05, y + s * r, z)], 'Noir', 'meuble', False, two=True)
    roue(M, (x, Ya, Za), (1, 0, 0), R, 'Metal rouille', 4, .05, .13, 20, .06)
V, A, R = 'Peinture verte', 'Fonte', 'Metal rouille'
def tour_metaux():
    for x in (-.85, .75): bs((x - .22, -.22, 0), (x + .22, .22, .58), V)
    bs((-1.2, -.30, .55), (1.15, .30, .62), A); bs((-1.1, -.20, .62), (1.1, .20, .84), V); bs((-1.1, -.17, .84), (1.1, -.09, .88), A); bs((-1.1, .09, .84), (1.1, .17, .88), A)
    bs((-1.12, -.24, .84), (-.52, .24, 1.36), V); bs((-1.08, -.20, 1.36), (-.56, .20, 1.42), V); tour(M, [(0, 0), (.19, 0), (.19, .10), (.10, .12), (.10, .18), (0, .18)], A, (-.52, 0, 1.12), (1, 0, 0), 18); tour(M, [(.045, 0), (.045, .95)], 'Laiton', (-.36, 0, 1.12), (1, 0, 0), 10)
    bs((.62, -.13, .86), (.98, .13, 1.10), V); tour(M, [(.0, 0), (.09, 0), (.09, .42), (0, .42)], V, (.60, 0, 1.12), (1, 0, 0), 14); tour(M, [(.045, 0), (0, .10)], A, (.60, 0, 1.12), (-1, 0, 0), 10); roue(M, (1.06, 0, 1.12), (1, 0, 0), .13, A, 3, .025, .03, 16, .03)
    bs((-.05, -.27, .86), (.32, .27, .97), A); bs((.02, -.34, .97), (.24, .05, 1.06), A); bs((.09, -.12, 1.06), (.17, .02, 1.14), R); bs((-.05, -.33, .60), (.32, -.27, .92), V); roue(M, (.02, -.36, .76), (0, -1, 0), .11, A, 3, .02, .03, 14, .03); roue(M, (.13, -.38, 1.01), (0, -1, 0), .07, A, 3, .018, .025, 12, .02)
    roue(M, (-1.2, .0, 1.12), (1, 0, 0), .24, R, 4, .05, .13, 18, .05)
def presse():
    bs((-.55, -.45, 0), (.55, .55, .16), A); bs((-.42, .10, .16), (.42, .50, 1.95), V); bs((-.40, -.38, .16), (.40, .14, .78), V); bs((-.46, -.42, .78), (.46, .14, .86), A); bs((-.42, -.36, 1.42), (.42, .14, 2.02), V); bs((-.17, -.30, 1.02), (.17, .02, 1.46), A); bs((-.10, -.24, .90), (.10, -.04, 1.02), R)
    tour(M, [(.06, -.75), (.06, .62)], A, (0, -.10, 1.72), (1, 0, 0), 10); roue(M, (.62, -.10, 1.72), (1, 0, 0), .50, V, 5, .10, .13, 24, .09); roue(M, (-.72, -.10, 1.72), (1, 0, 0), .26, R, 4, .05, .13, 18, .05); tour(M, [(.10, 0), (.10, .10), (0, .12)], 'Laiton', (0, -.36, 1.72), (0, -1, 0), 14)
def machine_vapeur():
    bs((-2.0, -.55, 0), (1.95, .55, .24), 'Pierre de taille'); bs((-1.8, -.36, .24), (.95, .36, .46), V); tour(M, [(0, 0), (.38, 0), (.40, .05), (.32, .09), (.32, .92), (.40, .96), (.38, 1.02), (0, 1.02)], V, (-1.75, 0, .84), (1, 0, 0), 22)
    for t in (.09, .92): tour(M, [(.325, 0), (.335, .0), (.335, .04), (.325, .04)], 'Laiton', (-1.75 + t - .02, 0, .84), (1, 0, 0), 22)
    tour(M, [(.045, 0), (.045, .75)], A, (-.75, 0, .84), (1, 0, 0), 10); bs((-.12, -.10, .72), (.12, .10, .96), A); M.bar((0, 0, .84), (1.02, .02, 1.16), .045, A, 'meuble'); tour(M, [(.07, -.55), (.07, .62)], A, (1.1, 0, 1.0), (0, 1, 0), 12); bs((.92, -.50, .24), (1.28, -.34, 1.02), V); bs((.92, .30, .24), (1.28, .42, 1.02), V); roue(M, (1.1, .74, 1.0), (0, 1, 0), 1.0, V, 6, .13, .20, 32, .14)
    tuyau(M, [(-1.3, .0, 1.15), (-1.3, .0, 1.9), (-1.3, .95, 1.9)], .07, R, 10); tour(M, [(0, 0), (.02, 0), (.02, .28), (.09, .30), (.09, .44), (0, .46)], 'Laiton', (-.95, 0, 1.15), n=12)
def chaudiere():
    for x in (-1.0, .9): bs((x - .14, -.62, 0), (x + .14, .62, .55), 'Brique rouge')
    tour(M, [(0, 0), (.45, .03), (.74, .12), (.80, .24), (.80, 2.75), (.74, 2.87), (.45, 2.96), (0, 3.0)], A, (-1.55, 0, 1.10), (1, 0, 0), 26)
    for t in (.45, 1.25, 2.05, 2.6): tour(M, [(.80, 0), (.822, 0), (.822, .06), (.80, .06)], R, (-1.55 + t, 0, 1.10), (1, 0, 0), 26)
    tour(M, [(0, 0), (.30, 0), (.30, .06), (.24, .08), (0, .08)], R, (-1.52, 0, .92), (-1, 0, 0), 18); tour(M, [(.11, 0), (.11, .05), (0, .05)], 'Laiton', (-1.50, 0, 1.52), (-1, 0, 0), 14); tour(M, [(.17, 0), (.17, 3.7)], R, (.95, 0, 1.82), n=14); tour(M, [(.26, 0), (.26, .30), (.17, .38)], A, (-.2, 0, 1.86), n=16); tuyau(M, [(-.2, 0, 2.2), (-.2, 0, 2.6), (-.2, .9, 2.6)], .06, R, 10); roue(M, (-.2, .30, 2.74), (0, 0, 1), .12, 'Laiton', 4, .02, .02, 14, .03)
M.r = at
groupe(M, -10.2, -2.75, 0, tour_metaux, 'tour', 2.4, .7, 1.4); courroie(-11.4, .32, -2.75, Z + 1.12, .24)
groupe(M, -7.3, -2.95, 0, presse, 'presse', 1.5, 1.05, 2.05); courroie(-8.02, .30, -3.05, Z + 1.72, .26)
groupe(M, -3.6, -2.75, 0, tour_metaux, 'tour', 2.4, .7, 1.4); courroie(-4.8, .32, -2.75, Z + 1.12, .24)
groupe(M, -.2, -2.95, 0, presse, 'presse', 1.5, 1.05, 2.05); courroie(-.92, .30, -3.05, Z + 1.72, .26)
groupe(M, -1.2, 3.1, 180, machine_vapeur, 'machine à vapeur', 4.0, 1.9, 1.9, col=False); boite(M, -1.18, 3.1, 1.98, .56, 0, Z, Z + 1.28, 'machine à vapeur'); boite(M, -2.3, 2.36, 1.0, .16, 0, Z, Z + 2.0, 'volant')
groupe(M, 4.3, -2.42, 180, chaudiere, 'chaudière', 3.1, 1.6, 2.0)
pose(M, 'chariot', -9.5, 3.05, 90, col=False); boite(M, -11.5, 3.05, .68, .62, 0, Z, Z + .30, 'fourches'); boite(M, -8.85, 3.05, 1.95, .98, 0, Z, Z + 2.25, 'chariot élévateur'); pose(M, 'palettes', -13.4, 3.5, 4); M.meuble('caisse_b', -13.5, 3.5, 6, z=.62, s=.95, col=False) if 0 else None
pose(M, 'touret', -13.4, -3.88, 0); pose(M, 'touret', -12.35, -3.7, 30, s=.8) if 0 else None
M.au_mur('rayon_c', 'n', -5.3); M.au_mur('boite_outils', 'n', -5.8, z=1.24, e=.1, col=False); M.au_mur('bidon', 'n', -4.8, z=1.28, e=.1, col=False); M.au_mur('carton', 'n', -4.7, z=.62, e=.05, col=False); M.meuble('servante', -5.5, -3.6, 176); M.meuble('coffre_outils', -5.5, -3.6, 172, z=.96, col=False); M.meuble('chariot', 1.75, -3.55, 90, s=.9)
M.meuble('fut', 2.0, -1.0, 0); M.meuble('fut', 2.75, -.7, 40); M.meuble('bidon', 2.2, -.35, 20, col=False); M.au_mur('caisse_b', 'w', 2.2); M.meuble('casier_b', -14.2, 2.1, 80, z=.46, col=False); M.meuble('tabouret_a', -10.3, -1.95, 10); M.meuble('casier_b', -3.5, -1.95, 12, col=False); M.meuble('caisse_a', 7.55, -1.0, 88); M.meuble('poubelle', 7.7, 2.75, 0)
for x, y in ((-12.4, .1), (-6.8, .1), (-1.9, .1), (4.2, .3)): M.lampe('lampe_indus', x, y, long=1.1)
M.lampe('lampe_indus', 7.6, -.2, r=dict(at, h=2.72), s=.7)
# changing room and store under the offices
M.r = ve
for i in range(10):
    x = 9.0 + i * .42; bs((x, -.56, Z), (x + .405, -.06, Z + 1.92), 'Peinture verte', True); bs((x + .03, -.572, Z + .08), (x + .375, -.56, Z + 1.86), 'Tole grise')
    for k in range(4): bs((x + .10, -.58, Z + 1.60 + k * .05), (x + .30, -.572, Z + 1.615 + k * .05), 'Noir')
    bs((x + .32, -.59, Z + .95), (x + .345, -.572, Z + 1.05), 'Laiton')
M.meuble('banc', 10.2, -2.1, 180); M.meuble('banc', 11.7, -2.12, 178); M.au_mur('lavabo', 's', 10.6); M.au_mur('miroir', 's', 12.5, z=1.2); M.au_mur('portemanteau', 's', 9.35, z=1.65); M.au_mur('poubelle', 's', 13.1, s=.8); M.au_mur('horloge_mur', 'w', -3.6, z=2.05); M.lampe('plafonnier', 11.2, -2.3, s=.9)
M.r = re; M.au_mur('rayon_c', 'n', 9.75); M.au_mur('rayon_c', 'n', 12.2); M.au_mur('rack', 'e', 1.2); M.au_mur('rack', 'e', 2.3)
for x, z, n in ((9.2, 1.24, 'carton'), (10.2, .62, 'carton'), (10.3, 1.7, 'boite_outils'), (11.6, 1.24, 'bidon'), (12.7, 1.24, 'carton'), (12.8, .62, 'casier_b')): M.au_mur(n, 'n', x, z=z, e=.06, col=False)
for x, y in ((12.0, .5), (12.95, .52), (11.32, .55)): M.meuble('fut', x, y, x * 40)
M.meuble('caisse_b', 13.9, 3.6, 92); M.meuble('caisse_a', 9.35, .75, 6); M.meuble('casier_b', 9.4, .75, 20, z=.34, col=False); M.lampe('lampe_indus', 11.2, 2.2, s=.7)
M.trap += [[9.5, 3.0, 13.9, Y1, H], [-11.6, 1.6, -11.2, 1.9, Z], [6.9, -.2, 7.2, .2, Z]]
# the offices
M.r = bp; M.meuble('tapis_1', 11.4, -2.3, 90, s=.95); M.meuble('bureau_bois', 11.9, -2.5, 90); M.meuble('lampe_tuyau', 11.8, -3.1, 100, z=.94, col=False); M.au_mur('commode_a', 'n', 12.2); M.au_mur('buste', 'n', 12.2, z=1.21, e=.12, col=False); M.au_mur('biblio_a', 'e', -2.7); M.au_mur('livres_a', 'e', -2.5, z=.98, e=.25, col=False); M.au_mur('fauteuil_b', 's', 9.4); M.au_mur('cadre_a', 'n', 10.6, z=1.4) ; None
bs((13.75, -.72, H), (14.42, -.10, H + .95), 'Acier sombre', True); bs((13.81, -.735, H + .06), (14.36, -.72, H + .89), 'Peinture verte'); roue(M, (13.98, -.77, H + .5), (0, -1, 0), .09, 'Laiton', 4, .018, .02, 16, .025); tour(M, [(.035, 0), (.035, .03), (0, .03)], 'Laiton', (14.18, -.735, H + .5), (0, -1, 0), 12); M.lampe('plafonnier', 11.2, -2.2, s=.9)
M.r = be; M.meuble('table_e', 10.6, 2.6, 0); M.meuble('table_e', 12.75, 2.7, 0); M.meuble('lampe_bureau', 11.35, 2.75, 40, z=.77, col=False); M.meuble('lampe_bureau', 13.4, 2.85, 60, z=.77, col=False); M.meuble('tabouret_c', 10.6, 1.75, 180); M.meuble('tabouret_c', 12.8, 1.85, 170); M.au_mur('etagere_b', 'e', 3.4); M.au_mur('livres_a', 'e', 3.2, z=.94, e=.1, col=False); M.meuble('tableau_noir', 9.0, 3.6, 130) ; M.au_mur('commode_c', 's', 11.2); M.au_mur('chevet_b', 's', 13.2); M.au_mur('carton', 's', 13.2, z=.62, e=.03, col=False); M.lampe('plafonnier', 11.6, 2.2, s=.9)
for x, y in ((10.5, 2.6), (12.6, 2.7)): bs((x - .42, y - .28, H + .772), (x + .38, y + .27, H + .776), 'Papier')
# upper floor: shelves, bales, crates; at the far end somebody has settled
M.r = ha
for x in (-12.6, -9.9):
    for y in (-2.6, -1.45, 1.6, 2.75): M.meuble('rayon_a', x, y, 90 if x < -11 else 270)
    for i, (y, z) in enumerate(((-2.8, .93), (-2.3, 1.38), (-1.6, .48), (1.4, .93), (1.9, .05), (2.6, 1.38), (2.9, .48))): M.meuble('carton', x, y, 90 + i * 7, z=z, col=False)
pose(M, 'cartons', -6.7, 2.9, 0); pose(M, 'palettes', -6.4, -3.3, 180); M.meuble('tonneau', -3.6, 3.7, 0); M.meuble('tonneau', -2.7, 3.85, 60); M.meuble('caisse_b', -3.4, -3.6, 4); M.meuble('caisse_b', -3.35, -3.6, 0, z=.46, s=.92); M.meuble('caisse_a', -2.2, -3.75, 176); pose(M, 'touret', -.8, 3.4, 10); M.au_mur('rack', 'n', .75) ; M.meuble('escalier', 0, 0) if 0 else None
M.meuble('caisse_b', 3.9, 1.0, 20); M.meuble('carton', 3.8, 1.05, 60, z=.46, col=False); M.meuble('caisse_b', 4.7, 1.9, 75); M.meuble('fut', 2.6, 2.6, 0); M.meuble('fut', 3.35, 2.9, 50); pose(M, 'touret', 5.6, -1.9, 0); M.meuble('casier_b', 5.6, -1.9, 30, z=.67, col=False); M.meuble('table_d', -.6, -1.0, 12); M.meuble('boite_outils', -.7, -1.0, 40, z=.83, col=False); M.meuble('chaise_b', -.5, -.2, 190); M.meuble('tapis_11', -3.6, .3, 70, s=.8); M.au_mur('caisse_a', 'w', .1); M.meuble('malle', 8.8, 3.95, 0); M.meuble('divan', 11.4, 3.9, 0); M.meuble('table_basse_c', 11.4, 2.6, 0); M.meuble('tapis_16', 11.4, 2.6, 85, s=.95); M.meuble('fauteuil_b', 12.9, 2.5, 275); M.au_mur('table_f', 's', 10.4); M.meuble('chaise_c', 10.4, -3.2, 180); M.meuble('radio', 10.6, -4.1, 176, z=.8, col=False); M.meuble('lanterne', 10.05, -3.95, 0, z=.8, col=False); M.au_mur('chevet_b', 'e', -2.1); M.meuble('caisse_mil', 12.6, -3.8, 4, s=.8); M.meuble('poele', 9.0, -3.7, 0); M.au_mur('rayon_b', 'n', 13.6); M.meuble('vivres', 11.2, 2.7, 20, z=.49, col=False)
for x in (-11.2, -6.6, -1.9, 4.6, 11.2): M.lampe('lampe_indus', x, .1, long=.35)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; C = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in C.items()), reverse=True)[:24])
barreaux(M)
poser(M); poser(M)
M.fini()
