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
# ----- the long stone building: corner cafe, grocer, antique dealer; two flats above, a painter on the second floor -----
M = Maison('immeuble_pierre')
G, E, F = .10, 4.5, 8.9
XA, XB, Y0, Y1, Yc, Yw = 5.86, 12.72, -4.92, 5.38, 2.18, 1.98     # east part, its walls; Yw: north wall of the long part
T = (XA, Yc + .12, 10.8, Y1)
P = dict(plinthe='Bois sombre')
cg = M.piece(XA, Yc + .12, XB, Y1, z=G, h=4.25, mur='Mur creme', sol='Carrelage', tremie_h=T, nom='hall', **P)
ce = M.piece(XA, Yc + .12, XB, Y1, z=E, h=4.25, mur='Mur creme', sol='Vieux plancher', tremie=T, tremie_h=T, nom='palier 1', **P)
cf = M.piece(XA, Yc + .12, XB, Y1, z=F, h=3.4, mur='Mur creme', sol='Vieux plancher', tremie=T, nom='palier 2', **P)
ca = M.piece(XA, Y0, XB, Yc, z=G, h=4.0, mur='Papier damas rouge', sol='Carreaux', nom='café', **P)
rv = M.piece(-.40, Y0, XA - .12, Yw, z=G, h=3.2, mur='Brique peinte', sol='Beton', plafond='Plafond bois', plinthe='', nom='réserve')
ep = M.piece(-6.72, Y0, -.52, Yw, z=G, h=3.4, mur='Mur vert', sol='Carreaux uses', nom='épicerie', **P)
an = M.piece(-13.12, Y0, -6.84, Yw, z=G, h=3.7, mur='Papier raye vert', sol='Parquet use', nom='antiquaire', **P)
co = M.piece(-.40, .95, XB, Yw, z=E, h=3.2, mur='Papier raye creme', sol='Vieux plancher', nom='couloir', **P)
sa = M.piece(8.42, Y0, XB, .83, z=E, h=3.9, mur='Papier damas brun', sol='Parquet', nom='salon')
ch = M.piece(XA, Y0, 8.30, .83, z=E, h=3.9, mur='Papier fleurs bleu', sol='Parquet', nom='chambre')
se = M.piece(-.40, Y0, XA - .12, .83, z=E, h=3.9, mur='Mur creme', sol='Tomettes', nom='cuisine')
c2 = M.piece(-4.0, Y0, -.52, Yw, z=E, h=3.9, mur='Papier fleurs', sol='Parquet clair', nom='chambre 2')
sb = M.piece(-6.72, Y0, -4.12, Yw, z=E, h=3.9, mur='Mur blanc', sol='Carreaux', nom='salle de bain')
pe = M.piece(8.62, Y0, XB, Yc, z=F, h=3.4, mur='Mur use', sol='Plancher brut', nom='atelier du peintre', **P)
c3 = M.piece(XA, Y0, 8.50, Yc, z=F, h=3.4, mur='Mur bleu', sol='Parquet use', nom='chambre du peintre', **P)
for lo, hi in (((-13.0, -5.6, 0), (-11.755, -4.8, 3.2)), ((-6.4, -5.6, 0), (-5.265, -4.8, 3.2)), ((6.3, -5.6, 0), (7.495, -4.8, 3.2)), ((12.6, -.9, 0), (13.3, .305, 3.2)), ((12.6, 2.3, 0), (13.3, 3.465, 3.2))):
    for k in [k for k in M.L if k[0] == 'near']: M.L[k] = np.concatenate(clip(M.L[k], lo, hi))
D = dict(z=G, style='sienne', battants=2, cadre='Bois sombre')
M.porte('s', 7.495, 2.15, 2.75, **D); M.porte('e', .305, 2.15, 2.75, **D); M.porte('e', 3.465, 2.15, 2.75, **D); M.porte('s', -5.265, 2.15, 2.08, **D); M.porte('s', -11.755, 2.33, 2.72, **D)
V = dict(cadre='Bois sombre', croisillons=1, vantaux=3)
M.fenetre('s', 9.59, 11.68, .5, 2.62, **V); M.fenetre('e', -3.89, -1.79, .5, 2.62, **V); M.fenetre('s', -3.10, -1.01, .45, 2.12, **V); M.fenetre('s', -9.52, -7.43, .45, 2.34, **V)
for a, b in ((-5.80, -4.65), (-2.58, -1.44), (.60, 1.78), (3.72, 4.93), (6.92, 8.13), (10.07, 11.24)):
    M.fenetre('s', a, b, 5.52, 8.17, croisillons=4, rideaux=.9 if a > 9 else None); M.garde_corps((a - .06, -5.33, 5.5), (b + .06, -5.33, 5.5), .85, 'Fer', 'near')
for a, b in ((6.98, 8.15), (10.07, 11.24)): M.fenetre('s', a, b, 9.88, 11.90, croisillons=4)
for a, b in ((-3.44, -2.28), (-.34, .80), (2.74, 3.87)): M.fenetre('e', a, b, 5.52, 8.17, croisillons=4, rideaux=.9 if a < -1 else None); M.garde_corps((13.13, a - .06, 5.5), (13.13, b + .06, 5.5), .85, 'Fer', 'near'); M.fenetre('e', a, b, 9.88, 11.90, croisillons=4)
# stairs
for r, z in ((cg, G), (ce, E)):
    M.r = r; h = (E - G) / 2; M.escalier(10.8, 2.90, 'w', z, h, 1.14, long=3.2, rampe='d', m='Bois clair'); M.box((XA, Yc + .12, z + h - .14), (7.6, Y1, z + h), 'Bois clair', layer='meuble'); M.escalier(7.6, 4.78, 'e', z + h, h, 1.14, long=3.2, rampe='d', m='Bois clair'); M.garde_corps((7.6, 3.47, z + h), (7.6, 4.21, z + h), .95, 'Bois clair')
M.garde_corps((10.8, 3.47, E), (10.8, 4.21, E), .95, 'Bois clair'); M.garde_corps((10.8, Yc + .14, F), (10.8, 4.21, F), .95, 'Bois clair')
# doors inside
pi = dict(cadre='Bois peint'); porte_int(M, 'n', Yc, Yc + .12, 11.3, 12.2, G, 2.1, 'vitree', 'Bois sombre', cadre='Bois sombre'); porte_int(M, 'n', Yw, Yc + .12, 11.3, 12.2, E, 2.1, 'panneaux', 'Bois sombre', cadre='Bois sombre'); porte_int(M, 'n', Yc, Yc + .12, 11.3, 12.2, F, 2.1, 'panneaux', 'Bois sombre', cadre='Bois sombre')
porte_int(M, 'n', .83, .95, 9.2, 10.1, E, 2.1, 'panneaux', 'Planches blanches'); porte_int(M, 'n', .83, .95, 4.3, 5.2, E, 2.1, 'panneaux', 'Planches blanches')
porte_fermee(M, 'n', Y1, 11.45, 12.35, F, 2.1, 'metal', 'Acier lisse', 'Bois sombre')
M.passage('y', 8.30, 8.42, -1.55, -.5, z=E); M.passage('y', -.52, -.40, -1.45, -.4, z=E); M.passage('y', -.52, -.40, .99, 1.94, z=E); M.passage('y', -4.12, -4.0, -.95, .05, z=E); M.passage('y', 8.50, 8.62, -.95, .1, z=F, bois='Bois sombre')
M.passage('y', XA - .12, XA, .1, 1.15, z=G, bois='Bois sombre'); M.passage('y', -.52, -.40, .3, 1.35, z=G, bois='Bois sombre')
bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
# ----- the cafe on the corner -----
M.r = ca
for a, b in (((XA, Y0, G), (XA + .03, .1, 1.2)), ((8.75, Y0, G), (9.45, Y0 + .03, 1.2)), ((XB - .03, -1.6, G), (XB, -.95, 1.2)), ((XA, Yc - .03, G), (11.1, Yc, 1.2))): bs(a, b); bs((a[0], a[1], 1.2), (b[0] + (.02 if a[0] == XA and b[0] < 7 else 0), b[1] + .0, 1.26))
M.meuble('bar', 8.35, .95, 0); 
for x in (7.25, 7.95, 8.65, 9.4): M.meuble('tabouret_d', x, -.72, 0)
for x, y, a in ((7.0, -3.0, 10), (11.5, -2.9, 0)): M.meuble('table_b', x, y, a, s=.9); M.meuble('chaise_a', x - .72, y + .1, 84 + a); M.meuble('chaise_a', x + .72, y - .05, 272 + a)
M.meuble('bol', 11.5, -2.9, 0, z=.70, col=False); M.meuble('bouilloire', 7.05, -3.0, 30, z=.70, s=.8, col=False); M.au_mur('banc', 'w', -3.2) if 0 else None; M.au_mur('flechettes', 'w', -1.2, z=1.55); M.au_mur('cadre_b', 'w', -2.9, z=1.5); M.au_mur('horloge_mur', 'n', 10.6, z=2.7); M.meuble('tableau_noir', 11.9, -4.3, 330); M.au_mur('radio', 'n', 11.0, z=1.3, col=False) if 0 else None
M.lampe('lampe_indus', 7.4, -2.6, long=.5); M.lampe('lampe_indus', 10.8, -2.9, long=.5); M.lampe('plafonnier', 8.3, .2, long=.7)
# store room between the cafe and the grocer
M.r = rv; M.au_mur('rayon_c', 's', 1.1); M.au_mur('rayon_c', 's', 3.7); M.au_mur('rack', 'n', .5)
for x, z, n in ((.5, 1.24, 'carton'), (1.5, .62, 'carton'), (1.6, 1.70, 'casier_b'), (3.1, 1.24, 'vivres'), (4.2, .62, 'carton'), (4.2, 1.24, 'carton')): M.au_mur(n, 's', x, z=z, e=.06, col=False)
M.meuble('tonneau', 5.2, -3.4, 0); M.meuble('tonneau', 5.25, -2.45, 40); M.au_mur('frigo_a', 'n', 3.6); M.au_mur('caisse_b', 'n', 2.2); M.meuble('casier_b', 2.2, 1.6, 10, z=.46, col=False); M.meuble('caisse_a', 2.4, -2.2, 24); M.meuble('carton', 2.3, -2.2, 60, z=.34, col=False); M.meuble('diable', 0, 0) if 0 else None; M.meuble('caisse_b', 1.2, -2.6, 12); M.meuble('caisse_b', 1.25, -2.6, 8, z=.46, s=.95, col=False); M.meuble('carton', 3.55, -.7, 30); M.meuble('carton', 3.95, -1.15, 70); M.au_mur('fut', 'n', 4.75); M.lampe('lampe_indus', 2.7, -1.4); M.lamps.append([.6, .6, 2.7]); M.lamps.append([4.9, -.9, 2.7])
# ----- the grocer -----
M.r = ep; M.trap.append([-6.72, -2.42, -4.28, -1.74, G]); bs((-6.72, -2.35, G), (-4.35, -1.80, G + .98), 'Bois clair', True); bs((-6.72, -2.42, G + .98), (-4.28, -1.74, G + 1.04), 'Bois sombre', True)
bs((-5.3, -2.25, G + 1.04), (-4.9, -1.92, G + 1.20), 'Acier sombre'); M.poly([(-5.3, -2.10, G + 1.20), (-4.9, -2.10, G + 1.20), (-4.9, -1.96, G + 1.36), (-5.3, -1.96, G + 1.36)], 'Peinture verte', 'meuble', False, two=True)
for x, n, a in ((-6.3, 'vivres', 0), (-4.6, 'conserves', 30)): M.meuble(n, x, -2.1, a, z=1.04, col=False)
for i, x in enumerate((-6.1, -4.95, -3.8, -2.65)):
    M.au_mur('rayon_a', 'n', x)
    for z, n, u in ((.93, 'vivres' if i % 2 else 'conserves', -.15), (1.38, 'livres_a' if i == 2 else 'casier_b' if i % 2 else 'vivres', .1), (.48, 'carton' if i % 2 else 'casier_b', .1), (.05, 'casier_b' if i % 2 else 'carton', -.15)): M.au_mur(n, 'n', x + u, z=z, e=.10, col=False)
M.meuble('rayon_b', -2.3, -1.5, 90); M.meuble('rayon_b', -2.3, -2.12, 90); M.meuble('rayon_b', -2.82, -1.5, 270); M.meuble('rayon_b', -2.82, -2.12, 270)
for x, y, a, z, n in ((-2.3, -1.5, 90, .93, 'vivres'), (-2.3, -2.1, 90, 1.38, 'vivres'), (-2.82, -1.5, 270, .93, 'conserves'), (-2.82, -2.1, 270, .48, 'casier_b')): M.meuble(n, x, y, a, z=z, col=False)
M.au_mur('frigo_a', 'e', -3.0); M.au_mur('caisse_a', 's', -2.0); M.au_mur('horloge_mur', 'e', -1.2, z=2.2); M.au_mur('poubelle', 'e', -4.4, s=.7); M.meuble('tabouret_a', -5.5, -1.2, 0); M.lampe('lampe_indus', -4.9, -3.2, s=.8); M.lampe('lampe_indus', -2.0, -.6, s=.8)
# ----- the antique dealer -----
M.r = an; M.meuble('tapis_2', -9.6, -1.4, 90, s=.95); M.au_mur('horloge', 'n', -12.5); M.au_mur('vitrine', 'n', -10.9); M.au_mur('armoire_b', 'n', -8.6); M.au_mur('commode_a', 'w', -.2); M.au_mur('buste', 'w', -.5, z=1.21, e=.12, col=False); M.au_mur('vase_a', 'w', .1, z=1.21, e=.15, col=False); M.au_mur('table_h', 'w', -2.2); M.au_mur('miroir', 'w', -2.2, z=1.25, s=1.3); M.meuble('canape_a', -9.8, -1.0, 180) if 0 else M.meuble('canape_a', -9.7, -.4, 0); M.meuble('table_basse_a', -9.6, -1.6, 4, s=.9); M.meuble('fauteuil_a', -8.0, -1.8, 292); M.au_mur('cadre_b', 'e', -1.0, z=1.5); M.au_mur('cadre_a', 'e', -.1, z=1.65); M.au_mur('cadre_a', 'e', -2.0, z=1.3); M.meuble('chaise_d', -7.5, -3.4, 300); M.meuble('malle', -9.2, -4.2, 182); M.meuble('pendule', -9.2, -4.2, 180, z=.63, col=False); M.meuble('bureau_bois', -11.6, .2, 0) if 0 else None; M.meuble('gueridon', -7.4, .3, 270); M.meuble('lampe_tuyau', -7.4, .3, 270, z=.55, col=False); M.au_mur('cadre_b', 's', -10.05, z=1.4, s=.8)
M.lampe('lustre_b', -10.0, -1.6, long=.5); M.lamps.append([-8.0, -2.8, 2.9])
# ----- hall, landings, corridor -----
M.r = cg; M.au_mur('poubelle', 'w', 4.7, s=.9); M.au_mur('portemanteau', 's', 0, z=1.6) if 0 else None; M.au_mur('commode_c', 'n', 8.9, s=.9); M.lampe('plafonnier', 11.8, 3.9, long=.5); M.lamps.append([7.0, 3.9, 1.9])
M.r = ce; M.au_mur('cadre_a', 'n', 11.9, z=1.6); M.lampe('plafonnier', 11.8, 3.9, long=.5); M.lamps.append([6.8, 3.9, 6.6])
M.r = cf; M.au_mur('caisse_b', 'e', 4.7); M.lampe('plafonnier', 11.7, 3.5, long=.2); M.lamps.append([7.5, 3.9, 11.3])
M.r = co; M.meuble('tapis_4', 9.6, 1.47, 90, s=(.38, 1.5, 1)); M.meuble('tapis_10', 4.6, 1.47, 90, s=(.38, 1.4, 1)); M.au_mur('cadre_a', 'n', 7.6, z=1.6); M.au_mur('cadre_b', 'n', 2.6, z=1.5, s=.8); M.au_mur('portemanteau', 'n', 9.9, z=1.6); M.lampe('plafonnier', 10.6, 1.47, s=.8); M.lamps.append([3.4, 1.47, 7.3])
# ----- first flat: a doctor's family -----
M.r = sa; M.au_mur('cheminee_a', 'w', -3.1); M.au_mur('pendule', 'w', -3.1, z=1.24, e=.15, col=False); M.au_mur('cadre_b', 'w', -3.1, z=1.6); M.meuble('tapis_12', 10.6, -2.9, 0, s=.8); M.meuble('canape_c', 10.8, -1.45, 0, s=.82); M.meuble('table_basse_c', 10.5, -2.9, 0, s=.9); M.meuble('fauteuil_b', 11.9, -3.9, 235); M.meuble('lampadaire', 12.35, -1.5, 0); M.au_mur('biblio_a', 'n', 11.6); M.au_mur('livres_a', 'n', 11.4, z=.98, e=.25, col=False); M.au_mur('tele_a', 's', 9.2, z=.55); M.au_mur('gueridon', 's', 9.2); M.lampe('lustre_c', 10.5, -2.7, long=.6)
M.r = ch; M.au_mur('lit_b', 'n', 6.68, s=.95); M.au_mur('chevet_a', 'n', 7.74); M.au_mur('reveil', 'n', 7.74, z=.7, e=.15, col=False); M.au_mur('armoire_a', 'w', -3.1); M.meuble('tapis_7', 7.45, -3.0, 0, s=.5); M.au_mur('cadre_a', 'e', -3.4, z=1.5); M.lampe('plafonnier', 7.1, -2.4, long=.6)
# ----- second flat -----
M.r = se; M.au_mur('cuisine_blanche', 'e', -2.2); M.au_mur('frigo_b', 'e', -3.6); M.au_mur('marmite', 'e', -1.8, z=.98, e=.25, col=False); M.meuble('table_e', 2.0, -2.2, 0); M.meuble('chaise_b', 1.5, -1.45, 0); M.meuble('chaise_b', 2.5, -1.45, 6); M.meuble('chaise_b', 2.1, -3.0, 182); M.meuble('service_the', 2.0, -2.2, 0, z=.77, col=False); M.au_mur('buffet_b', 'w', -3.4); M.au_mur('divan', 'w', -.0, s=.9) if 0 else None; M.au_mur('cadre_a', 'w', -2.2, z=1.55); M.au_mur('commode_b', 'n', 1.2); M.au_mur('tele_b', 'n', 1.2, z=.82, e=.15, col=False); M.lampe('lampe_indus', 2.0, -2.2, long=.7); M.lamps.append([4.2, -1.2, 7.4])
M.r = c2; M.au_mur('lit_fer', 'n', -1.5) if 0 else M.au_mur('lit_b', 'n', -2.4); M.au_mur('chevet_b', 'n', -3.5); M.au_mur('commode_c', 'e', -3.6); M.au_mur('pupitre', 'w', -3.2); M.meuble('chaise_ecole', -3.0, -3.2, 270); M.meuble('tapis_8', -2.3, -1.9, 0, s=.7); M.meuble('coussins', -2.4, .9, 0, z=.62, col=False) if 0 else None; M.lampe('plafonnier', -2.2, -1.6, long=.6)
M.r = sb; M.au_mur('baignoire', 'w', .3, e=.08); M.au_mur('lavabo', 'e', -2.2); M.au_mur('toilettes', 'w', -2.6); M.au_mur('lave_linge', 'n', -4.6); M.meuble('tapis_17', -5.3, -1.4, 0, s=.5); M.au_mur('tabouret_a', 's', -6.3); M.lampe('plafonnier', -5.4, -1.0, long=.6)
M.trap.append([8.7, -4.9, 9.6, -4.0, F])
# ----- the painter -----
M.r = pe
for x, y, a, n in ((10.35, -4.05, 172, 'cadre_b'), (11.9, -1.6, 250, 'cadre_a')):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); f = lambda u, v, z: (x + c * u - s * v, y + s * u + c * v, F + z)
    for u in (-.32, .32): M.bar(f(u, -.05, 0), f(u * .25, .10, 1.95), .018, 'Bois clair', 'meuble')
    M.bar(f(0, .55, 0), f(0, .12, 1.8), .018, 'Bois clair', 'meuble'); M.bar(f(-.36, .0, .78), f(.36, .0, .78), .02, 'Bois clair', 'meuble'); M.meuble(n, *f(0, -.02, 0)[:2], a, z=.82, s=1.15, col=False); boite(M, x, y, .36, .30, math.radians(a), F, F + 1.9, 'chevalet')
M.au_mur('table_g', 'n', 9.7, s=(1.1, 1, 1.35)); M.au_mur('bol', 'n', 9.5, z=.72, e=.1, col=False); M.au_mur('seau', 'n', 10.4, e=.1); M.meuble('tabouret_b', 10.5, -3.0, 20); M.meuble('tapis_16', 10.4, -2.2, 40, s=.6); M.au_mur('canape_b', 'w', -2.9); M.au_mur('cadre_b', 'w', -3.3, z=1.5); M.au_mur('cadre_a', 'w', -2.4, z=1.7); M.au_mur('etagere_a', 'e', -1.45); M.meuble('cadre_a', 12.45, 1.3, 280, z=.02, s=1.3, col=False); M.meuble('cadre_b', 12.3, 1.75, 300, z=.02, col=False); M.au_mur('poele', 's', 12.2, e=.1); M.lampe('lampe_indus', 10.6, -1.8)
M.r = c3; M.au_mur('divan', 'w', -1.0); M.au_mur('chevet_b', 'w', -2.2); M.au_mur('lanterne', 'w', -2.2, z=.62, e=.2, col=False); M.au_mur('commode_c', 'n', 7.6, s=.9); M.au_mur('chaise_c', 's', 6.3); M.au_mur('valise', 'n', 6.6) if 0 else None; M.meuble('tapis_14', 7.6, -2.9, 0, s=.45); M.lampe('plafonnier', 7.2, -1.6)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; C = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in C.items()), reverse=True)[:34])
barreaux(M)
poser(M); poser(M)
M.fini()
