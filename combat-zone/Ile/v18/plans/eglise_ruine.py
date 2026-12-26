import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
G_ = ('green_metal_rust_gris.webp', 'green_metal_rust_n.webp')      # smooth metals: the plate of the game is a chequered one
matiere('Fonte', *G_, [.075, .08, .085], .7, 2.); matiere('Acier lisse', *G_, [.20, .21, .23], .5, 2.); matiere('Bronze', *G_, [.088, .070, .036], .40, 2.)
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
def couche(M, n, x, y, z, a, rx=0., ry=0., s=1., col=None):
    """A piece of furniture thrown down: tipped by rx (forward) and ry (sideways), then turned by a; z: its lowest point above the floor."""
    J, b = meubles(); s = np.array((s, s, s) if np.isscalar(s) else s, float); X_, Y_ = math.radians(rx), math.radians(ry); A = np.array([[1, 0, 0], [0, math.cos(X_), -math.sin(X_)], [0, math.sin(X_), math.cos(X_)]]); B = np.array([[math.cos(Y_), 0, math.sin(Y_)], [0, 1, 0], [-math.sin(Y_), 0, math.cos(Y_)]]); Q_ = B @ A; L = []
    for p in J[n]['parts']: k = p['n'] * 12; L.append((p['m'], b[p['p']:p['p'] + k].view(np.float32).reshape(-1, 3) * s @ Q_.T, b[p['nr']:p['nr'] + k].view(np.float32).reshape(-1, 3) @ Q_.T, b[p['u']:p['u'] + p['n'] * 8].view(np.float32).reshape(-1, 2)))
    A_ = np.concatenate([l[1] for l in L]); lo, hi = A_.min(0), A_.max(0); an = math.radians(a); c = np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]); O = np.array([x, y, M.r['z'] + z])
    for m, P_, N_, U_ in L: U_ = U_.copy(); U_[:, 1] = 1 - U_[:, 1]; M.tri('meuble', m, np.concatenate([turn(P_ - c, an) + O, turn(N_, an), U_], 1).reshape(-1, 3, 8).astype(float))
    if col is not False: boite(M, x, y, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, an, O[2], O[2] + hi[2] - lo[2], n)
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
# ----- the ruined church: nave between brick arcades, the dome open above the crossing, daylight from the bell tower -----
FIN = .85
M = Maison('eglise_ruine')
Z, X, Y0, Y1, H = .08, 11.35, -12.50, 13.15, 6.38
CX, CY, A = -.24, 5.95, 4.25                                      # the dome
TX, TY, TR = -.23, -9.66, 1.75                                    # the shaft of the tower
B, U = 'Brique rouge', 'Mur use'
r = M.piece(-X, Y0, X, Y1, z=Z, h=H - Z, mur=U, sol='Carreaux uses', plafond='', plinthe='', nom='eglise')
D = dict(battants=2, bois='Planches blanches', cadre='Bois sombre', tableau='Brique rouge', seuil='Pierre de taille')
M.porte('s', .2, 2.2, 3.35, z=Z, style='planches', **D); M.porte('e', 7.35, 1.5, 2.45, z=Z, style='planches', **dict(D, bois='Planches grises'))
F = dict(cadre='Bois sombre', tableau='Crepi creme', croisillons=3)
M.fenetre('s', -9.56, -8.30, 2.05, 4.62, **F); M.fenetre('s', 8.30, 9.56, 2.05, 4.62, **F)
for s in 'ew':
    for a, b, lo, hi in ((-10.6, -9.5, 3.35, 4.85), (-4.5, -3.45, 3.42, 4.95), (-1.62, -.62, 3.55, 4.95), (9.75, 10.85, 2.4, 4.9)): M.fenetre(s, a, b, lo, hi, **F)
M.fenetre('w', 6.65, 8.05, 2.35, 4.9, **F); M.fenetre('n', 2.75, 3.65, 3.1, 4.7, **F); M.fenetre('n', .38, 1.15, 3.1, 4.7, **F)
# what closed the dome and the tower goes away
for t in range(6, 90, 6): c, s = 4.52 * math.cos(math.radians(t)), 4.52 * math.sin(math.radians(t)); M.ote((CX - c, CY - s, H + .02), (CX + c, CY + s, 7.7), col=False)
M.ote((TX - TR - .1, TY - TR - .1, H + .02), (TX + TR + .1, TY + TR + .1, 10.4), col=False)
K = math.cos(math.radians(15)); P = lambda t, a, z: (CX + a / K * math.cos(math.radians(t)), CY + a / K * math.sin(math.radians(t)), z)
# ceiling round the two openings
q0 = A / K
for a, c, b, d in holes((-X, Y0, X, Y1), [(CX - q0, CY - q0, CX + q0, CY + q0), (TX - TR, TY - TR, TX + TR, TY + TR)]): face(M, [(a, c, H), (b, c, H), (b, d, H), (a, d, H)], 'Plafond', (0, 0, -1))
for i in range(12):
    a, b = 15 + 30 * i, 45 + 30 * i; pa, pb = np.array(P(a, A, H)), np.array(P(b, A, H)); o = np.array([CX, CY, H]); out = lambda p: o + (p - o) * (q0 / max(abs(p[0] - CX), abs(p[1] - CY))); face(M, [pa, pb, out(pb), out(pa)], 'Plafond', (0, 0, -1))
# drum and dome
dr = M.piece(CX - A, CY - A, CX + A, CY + A, z=9.0, h=4.6, sol='', plafond='', sans='snew', vide=False, tremie=(-20, -20, 20, 20), plinthe='', nom='coupole')
M.fenetre('e', 5.35, 6.75, 10.75, 12.45, **F); M.fenetre('n', -1.32, -.42, 10.75, 12.45, **F)
W = A * math.tan(math.radians(15))
for i in range(12):
    t = 30 * i; c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); G = lambda u, z: (CX + A * c - s * u, CY + A * s + c * u, z); hh = []
    if t == 0: hh = [(5.35 - CY, 10.75, 6.75 - CY, 12.45)]
    if t == 90: hh = [(-(-.42 - CX), 10.75, -(-1.32 - CX), 12.45)]
    for u, lo, v, hi in holes((-W, H, W, 13.3), hh): face(M, [G(u, lo), G(v, lo), G(v, hi), G(u, hi)], U, (-c, -s, 0))
    for (a0, z0), (a1, z1) in zip(((A, 13.3), (3.75, 14.7), (2.45, 15.9), (.02, 16.55)), ((3.75, 14.7), (2.45, 15.9), (.02, 16.55))): face(M, [P(t - 15, a0, z0), P(t + 15, a0, z0), P(t + 15, a1, z1), P(t - 15, a1, z1)], U, (-c, -s, -1))
for z, h in ((H - .02, .34), (9.6, .22), (13.2, .26)): tour(M, [(A + .12, 0), (A - .18, .02), (A - .22, h * .4), (A - .06, h), (A + .12, h)][::-1], 'Pierre de taille', (CX, CY, z), n=30)
# shaft of the tower
for q in ([(TX - TR, TY - TR), (TX + TR, TY - TR)], [(TX + TR, TY - TR), (TX + TR, TY + TR)], [(TX + TR, TY + TR), (TX - TR, TY + TR)], [(TX - TR, TY + TR), (TX - TR, TY - TR)]): m = (np.array(q[0]) + np.array(q[1])) / 2; face(M, [(*q[0], H), (*q[1], H), (*q[1], 12.0), (*q[0], 12.0)], B, (TX - m[0], TY - m[1], 0))
bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
for y in (TY - .9, TY + .9): bs((TX - TR, y - .12, 9.4), (TX + TR, y + .12, 9.66))
# arcades
def arche(ax, c, e, a, b, zi, zs, n=12):
    """The wall above an arch: along ax at c, e thick, from a to b, springing at zi, crown at zs."""
    L = [((a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / n), zi + (zs - zi) * math.sin(math.pi * i / n)) for i in range(n + 1)]; Q = (lambda t, d, z: (t, d, z)) if ax == 'x' else (lambda t, d, z: (d, t, z)); N = (lambda v: (0, v, 0)) if ax == 'x' else (lambda v: (v, 0, 0))
    for (t0, z0), (t1, z1) in zip(L, L[1:]):
        for v in (-1, 1): d = c + v * e / 2; face(M, [Q(t0, d, z0), Q(t1, d, z1), Q(t1, d, H), Q(t0, d, H)], B, N(v), col=False)
        m = ((t0 + t1) / 2, (z0 + z1) / 2); w = Q((a + b) / 2 - m[0], 0, zi - m[1] - .2); face(M, [Q(t0, c - e / 2, z0), Q(t1, c - e / 2, z1), Q(t1, c + e / 2, z1), Q(t0, c + e / 2, z0)], U, w, col=False)
def pilier(x, y, a=.5):
    for (p, q, v) in (((x - a, y - a), (x + a, y - a), (0, -1, 0)), ((x + a, y - a), (x + a, y + a), (1, 0, 0)), ((x + a, y + a), (x - a, y + a), (0, 1, 0)), ((x - a, y + a), (x - a, y - a), (-1, 0, 0))): face(M, [(*p, Z), (*q, Z), (*q, H), (*p, H)], B, v)
    bs((x - a - .08, y - a - .08, Z), (x + a + .08, y + a + .08, Z + .42), 'Pierre de taille', True); bs((x - a - .07, y - a - .07, 2.78), (x + a + .07, y + a + .07, 2.98), 'Pierre de taille'); M.hulls.append((x, y, a + .1, a + .1, 0, Z, H, 'pilier', True))
for x in (-5.0, 5.0):
    for y in (-7.6, -3.3, 1.15, 10.75): pilier(x, y)
    for a, b in ((Y0, -8.1), (-7.1, -3.8), (-2.8, .65)): arche('y', x, 1., a, b, 2.98, 5.0)
    arche('y', x, 1., 1.65, 10.25, 2.98, 5.95, 16); arche('y', x, 1., 11.25, Y1, 2.98, 4.2)
for y in (1.15, 10.75): arche('x', y, 1., -4.5, 4.5, 2.98, 5.95, 16)
# ----- what is left inside -----
M.r = r
def debris(n, x, y, a, s, z=0.):
    """Rubble: one climbs on it, one does not walk through it."""
    pose(M, n, x, y, a, z, s, col=False); X_, Y_, w, d, an, lo, hi, _, _ = M.hulls.pop(); boite(M, X_, Y_, w * .62, d * .62, an, Z, Z + (hi - lo) * .55, 'gravats')
debris('terre_gravats_b', -3.1, -9.8, 30, .55); debris('terre_gravats_b', 9.2, 2.6, 200, .62); debris('terre_gravats', -9.0, 9.2, 80, .5); debris('toit_effondre', 8.4, -8.6, 25, .62)
# the bell that fell down the shaft
v = np.array([.55, .25, .80]); v /= np.linalg.norm(v); tour(M, [(.74, 0), (.80, .02), (.785, .07), (.73, .10), (.695, .16), (.712, .175), (.690, .20), (.60, .36), (.52, .55), (.485, .74), (.505, .755), (.503, .785), (.475, .80), (.46, .92), (.44, 1.0), (.36, 1.08), (.22, 1.13), (.12, 1.16), (.10, 1.30), (0, 1.32)], 'Bronze', np.array([.85, -9.9, Z + .22]), v, 26); tour(M, [(.74, 0), (.60, .22), (.47, .55), (.40, .95), (0, 1.05)][::-1], 'Metal rouille', np.array([.85, -9.9, Z + .22]), v, 26); boite(M, 1.15, -9.75, .85, .75, 0, Z, Z + 1.35, 'cloche')
for a, l, x, y, z in ((20, 3.4, -1.6, -8.4, .10), (75, 2.6, -.3, -11.0, .08), (140, 2.9, 2.6, -8.3, .12)): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M.bar((x - c * l / 2, y - s * l / 2, Z + z), (x + c * l / 2, y + s * l / 2, Z + z + .35), .10, 'Bois sombre', 'meuble', True)
for i, y in enumerate((-5.6, -4.3, -1.7, -.3)):
    if i != 2: M.meuble('banc_eglise', -2.35, y, 180 + (i % 3 - 1) * 4)
    if i != 1: M.meuble('banc_eglise', 2.35, y, 180 - (i % 3 - 1) * 5)
couche(M, 'banc_eglise', -2.7, -1.9, 0, 200, rx=-92); couche(M, 'banc_eglise', 2.9, -4.1, 0, 148, rx=88); couche(M, 'banc_eglise', 7.6, 5.2, 0, 75, rx=-90); couche(M, 'chaise_a', -1.2, -6.6, 0, 30, rx=-95); couche(M, 'banc_eglise', -2.9, 3.3, 0, 24, rx=-92); M.meuble('banc_eglise', 2.6, 3.4, 152); couche(M, 'banc_eglise', 3.1, 8.6, 0, 100, rx=90); debris('terre_gravats_b', .6, 6.6, 120, .5); debris('terre_gravats_b', -3.4, 8.9, 10, .42)
for a, l, x, y in ((35, 3.0, -.9, 5.4), (110, 2.2, 1.9, 7.6)): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); M.bar((x - c * l / 2, y - s * l / 2, Z + .10), (x + c * l / 2, y + s * l / 2, Z + .30), .09, 'Bois sombre', 'meuble', True)
None
# choir: two steps, screen of icons, altar in front of it
bs((-4.4, 11.4, Z), (4.4, Y1, Z + .16), 'Pierre de taille', True); C = dict(r, z=Z + .16); M.trap.append([-4.4, 11.4, 4.4, Y1, Z])
M.box((-4.3, 12.72, Z + .16), (4.3, 12.86, 3.7), 'Lambris', 'nwet', 'meuble', True)
for x0, x1 in ((-4.3, 0), (0, 4.3)): face(M, [(x0, 12.72, Z + .16), (x1, 12.72, Z + .16), (x1, 12.72, 3.7), (x0, 12.72, 3.7)], 'Lambris', (0, -1, 0))
None; bs((-4.4, 12.66, 3.62), (4.4, 12.92, 3.86)); bs((-4.4, 12.66, Z + .16), (4.4, 12.92, Z + .42))
for x in (-4.3, -2.95, -1.6, 1.6, 2.95, 4.3): tour(M, [(.09, 0), (.09, .1), (.065, .16), (.06, 3.1), (.10, 3.22), (.10, 3.3)], 'Laiton', (x, 12.62, Z + .30), n=12)
for x in (-3.62, -2.28, 2.28, 3.62):
    for z, k in ((.55, 1.25), (1.72, 1.25)): M.meuble('cadre_b', x, 12.60, 0, z=z, r=C, s=k, col=False)
M.meuble('autel', 0., 12.33, 0, r=C, s=1.12)
for x in (-.7, -.5, .5, .7): M.meuble('bougeoir', x, 12.2, 0, z=1.27, r=C, col=False, s=1.3)
M.meuble('tapis_0', 0, 11.0, 90, z=.0, s=(.8, .6, 1)); M.meuble('chaise_d', -3.4, 11.95, 20, r=C); M.meuble('buste', 3.5, 11.95, 340, z=1.02, r=C, col=False); tour(M, [(.24, 0), (.24, .08), (.17, .14), (.15, .85), (.22, .95), (.22, 1.02), (0, 1.02)], 'Pierre de taille', (3.5, 11.95, Z + .16), n=16, col=True)
for i in range(11): x, y = 2.35 + .11 * (i % 6), 11.62 + .12 * (i // 6); tour(M, [(.02, 0), (.02, .10 + .04 * (i * 5 % 4)), (0, .10 + .04 * (i * 5 % 4))], 'Cire', (x, y, Z + .16), n=7)
M.trap.append([-8.5, -10.2, -7.3, -9.0, Z])
# aisles: font, stored benches, somebody's camp
tour(M, [(.38, 0), (.38, .12), (.20, .22), (.17, .70), (.40, .92), (.48, .97), (.48, 1.12), (.40, 1.12), (.32, 1.0), (0, .97)], 'Pierre de taille', (-7.9, -9.6, Z), n=22, col=True)
M.au_mur('armoire_c', 'w', -7.2); M.au_mur('commode_a', 'w', -5.4); M.au_mur('banc_eglise', 'w', 3.9); M.au_mur('banc_eglise', 'e', -6.6); M.meuble('tonneau', 10.7, 12.4, 0); M.meuble('tonneau', 9.7, 12.55, 40); M.au_mur('caisse_b', 'n', 7.9); M.meuble('caisse_b', 6.6, 12.6, 176); M.au_mur('malle', 'e', -2.4)
M.meuble('poele', -8.4, 5.6, 0); M.meuble('tapis_1', -8.6, 7.1, 85, s=.7); M.meuble('divan', -10.6, 7.3, 90); M.meuble('caisse_mil', -7.3, 7.4, 78, s=.85); M.meuble('lanterne', -7.6, 6.5, 0, col=False); M.meuble('tabouret_b', -7.6, 5.0, 0); M.meuble('vivres', -9.2, 6.2, 30, col=False); M.au_mur('rack', 'w', 9.0); M.au_mur('carton', 'w', 9.0, z=.95, e=.05, col=False); M.au_mur('casier_b', 'w', 8.95, z=.48, e=.05, col=False)
for x in (-X + .0, X - .0):
    for y in (-7.6, 1.9): M.meuble('cadre_b', x + (.05 if x < 0 else -.05), y + .0, 90 if x < 0 else 270, z=1.7, s=1.3, col=False) if not (x < 0 and y < 0) else None
M.lampe('lustre_b', CX, CY, r=dict(r, h=16.0 - Z), long=10.6, s=1.7)
for x, y, z in ((-8.3, 6.6, 1.3), (0, 11.7, 2.6), (2.7, 11.6, .9), (-8, -8, 3.6), (8, -7, 3.6), (8, 9.5, 3.4), (0, -5, 4.4), (0, -1.4, 4.4), (CX, CY, 9.5), (CX + 2.2, CY, 12.6), (CX - 2.2, CY, 12.6), (TX, TY, 8.6), (TX, TY, 5.0), (0, 8.4, 5.6), (0, 2.8, 5.6), (8, 1.5, 3.8), (-8, 0, 3.8), (-8, 11, 3.6)): M.lamps += [[x, y, z]] * (3 if z > 2.7 else 1)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; Q = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in Q.items()), reverse=True)[:24])
barreaux(M)
poser(M); poser(M)
M.fini()
