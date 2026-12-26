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
# ----- the little chapel: its painted doors are only 1.5 m above the ground and 50 cm wide, they are stretched to the size of a man -----
def deforme(M, lo, hi, fx, fz, plein):
    """Pulls a part of the front (x and z) without any cut: fx, fz = (places before, places after); it dies out from the places 'plein' to the borders."""
    for k in [k for k in M.L if k[0] == 'near']:
        o, i = clip(M.L[k], lo, hi)
        if len(i): i = i.copy(); w = np.interp(i[..., 0], [lo[0], plein[0], plein[1], hi[0]], [0, 1, 1, 0]); i[..., 2] += w * (np.interp(i[..., 2], *fz) - i[..., 2]); i[..., 0] = np.interp(i[..., 0], *fx); M.L[k] = np.concatenate([o, i])
def bougie(x, y, z, h=.16, r=.016): tour(M, [(0, h), (r, h), (r, 0)][::-1], 'Cire', (x, y, z), n=8)
M = Maison('chapelle')
Z, W0, W1, S0, N1, G = .04, -7.65, 7.7, -2.30, 2.42, 2.55
deforme(M, (-3.7, -3.8, -.7), (-1.1, -2.2, 2.12), ([-3.7, -2.86, -1.92, -1.1], [-3.7, -2.92, -1.86, -1.1]), ([-.7, 1.1, 1.6, 2.12], [-.7, 1.56, 2.02, 2.12]), (-2.98, -1.80))
deforme(M, (2.3, -3.8, -.6), (4.4, -2.2, 2.12), ([2.3, 3.12, 3.6, 4.4], [2.3, 2.92, 3.80, 4.4]), ([-.6, 1.28, 2.12], [-.6, 1.98, 2.12]), (3.05, 3.67))
ne = M.piece(W0, S0, W1, N1, z=Z, h=G - Z, mur='Mur de pierre', sol='Tomettes', plafond='', plinthe='', nom='nef')
M.col = clip(M.col, (-2.91, -3.6, Z), (-1.87, -2.2, 2.0))[0]; M.col = clip(M.col, (2.93, -3.6, Z), (3.79, -2.2, 2.0))[0]
M.porte('s', -2.39, 1.05, 1.92, z=Z, style='sienne', c=-2.40, av=.16, cadre='Bois sombre', tableau='Pierre de taille')
M.porte('s', 3.36, .87, 1.92, z=Z, style='sienne', c=-2.72, av=.16, cadre='Bois sombre', tableau='Pierre de taille')
M.marches('s', -2.39, 1.0, -2.41, Z, Z - .42); M.marches('s', 3.36, .84, -2.73, Z, Z - .34)
M.fenetre('s', .73, 1.29, .50, 1.32, cadre='Bois sombre', croisillons=2, tableau='Pierre de taille', vantaux=1)
for x in (.86, 1.01, 1.16): M.bar((x, -2.86, .47), (x, -2.86, 1.35), .010, 'Fer', 'near')
# boarded vault under the roof
V = ((S0, G), (-1.6, 3.35), (-.65, 4.12), (.7, 4.12), (1.62, 3.33), (N1, G))
for (a, za), (b, zb) in zip(V, V[1:]):
    for x0, x1 in ((W0, -2.5), (-2.5, 2.6), (2.6, W1)): face(M, [(x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb)], 'Plafond bois', (0, -(a + b), -1.5))
for x, v in ((W0, 1), (W1, -1)): face(M, [(x, S0, G), (x, N1, G), (x, 1.62, 3.34), (x, -1.6, 3.34)], 'Mur de pierre', (v, 0, 0)); face(M, [(x, -1.6, 3.34), (x, 1.62, 3.34), (x, .7, 4.12), (x, -.65, 4.12)], 'Mur de pierre', (v, 0, 0))
bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
for x in (-5.1, -2.5, .05, 2.6, 5.2):
    bs((x - .09, S0, G - .10), (x + .09, N1, G + .12)); bs((x - .07, -.06, G + .12), (x + .07, .08, 4.1))
    for (a, za), (b, zb) in zip(V, V[1:]): M.bar((x, a, za - .03), (x, b, zb - .03), .06, 'Bois sombre', 'meuble')
for y in (S0, N1 - .10): bs((W0, y, G - .08), (W1, y + .10, G + .10))
# benches
M.r = ne
for i, x in enumerate((-1.0, .02, 1.04, 2.06)): M.meuble('banc_eglise', x, -1.42, 90 + (i % 3 - 1) * .8, s=(.86, 1, 1)); M.meuble('banc_eglise', x + .02, 1.49, 90 - (i % 2) * .9, s=(.86, 1, 1))
M.meuble('banc_eglise', 3.1, 1.49, 90, s=(.86, 1, 1)); M.meuble('tapis_3', 1.0, .02, 0, s=(.34, 1.45, 1), col=False) if 0 else None
M.meuble('tapis_4', -1.0, .03, 0, s=(.42, 1.3, 1)); M.meuble('tapis_4', 2.5, .03, 0, s=(.42, 1.3, 1))
# choir: a step, altar, candles, statues
bs((5.35, S0, Z), (W1, N1, Z + .16), 'Pierre de taille', True); M.meuble('tapis_0', 6.25, .03, 90, z=.16, s=(.72, .5, 1)); C = dict(ne, z=Z + .16, h=2.35); M.trap.append([5.35, S0, W1, N1, Z])
M.au_mur('autel', 'e', .03, r=C); 
for y in (-.62, -.42, .48, .68): M.meuble('bougeoir', 7.28, y, 0, z=1.13, r=C, col=False)
for y, z in ((-1.75, 0), (1.8, 0)): tour(M, [(.24, 0), (.24, .08), (.17, .14), (.15, .85), (.22, .95), (.22, 1.02), (0, 1.02)], 'Pierre de taille', (7.25, y, Z + .16), n=16, col=True); M.meuble('buste', 7.25, y, 270, z=1.02, r=C, col=False)
M.meuble('chaise_d', 5.95, 1.85, 200, r=C); M.meuble('cadre_b', W1 - .06, -1.05, 270, z=1.55, r=C, s=.8, col=False)
for a, b in ((S0, -.62), (.68, N1)): M.garde_corps((5.42, a, Z + .16), (5.42, b, Z + .16), .8)
M.meuble('table_g', 4.75, 1.95, 180, s=.9)
for i in range(9): bougie(4.42 + i * .082, 1.88 + .07 * (i % 2), Z + .475, .09 + .03 * (i * 7 % 4))
M.trap.append([-4.65, .9, -3.75, 1.8, Z])
# back of the nave: font, chest for the poor, chairs, somebody hides here
tour(M, [(.30, 0), (.30, .10), (.16, .18), (.14, .60), (.30, .78), (.36, .82), (.36, .96), (.29, .96), (.24, .86), (0, .84)], 'Pierre de taille', (-4.2, 1.35, Z), n=18, col=True)
M.au_mur('armoire_c', 'n', -6.4, s=.92); M.au_mur('malle', 's', -4.6); M.au_mur('banc', 'w', 1.35); M.au_mur('commode_a', 'w', -1.55, s=.9); M.au_mur('buste', 'w', -1.55, z=1.09, e=.12, col=False)
M.au_mur('chaise_c', 's', -3.55, e=.05); M.meuble('caisse_mil', -5.9, -1.75, 8, s=.75); M.meuble('lanterne', -5.55, -1.0, 0, col=False); M.meuble('tapis_16', -6.0, -.2, 88, s=.5); M.meuble('vivres', -5.2, -1.35, 30, col=False)
for x, s in ((-3.3, 'n'), (-1.4, 'n'), (.55, 'n'), (2.1, 'n'), (-.4, 's'), (4.35, 's')): M.au_mur('cadre_b', s, x, z=1.32, s=.72, col=False)
for x in (-5.1, -1.2, 2.6): M.lampe('lustre_c', x if x < -2 or x > 2 else x, .03, r=dict(ne, h=3.9), long=.95)
M.meuble('bougeoir', -7.2, -1.2, 0, z=1.09, col=False); M.meuble('bougeoir', -7.25, -1.9, 0, z=1.09, col=False); M.lamps.append([-6.6, -.9, 1.9]); M.lamps.append([-6.4, 1.2, 2.3]); M.lamps.append([6.6, -1.3, 2.3]); M.lamps.append([6.6, 1.4, 2.3]); M.lamps.append([4.75, 1.7, 1.2])
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; C = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in C.items()), reverse=True)[:24])
barreaux(M)
poser(M); poser(M)
M.fini()
