import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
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
_box = Maison.box
def _boite(self, a, b, m, faces="snwetb", layer="near", col=True, k=None):
    """The same box; a big one is cut in squares, or its corners alone (in the floor, under a beam) would give it their darkness."""
    lo, hi = np.minimum(a, b).astype(float), np.maximum(a, b).astype(float); d = np.sort(hi - lo)
    if layer != "meuble" or d[2] < 1.2 or (d[0] < .17 and d[1] < .6): return _box(self, a, b, m, faces, layer, col, k)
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
# ----- the barn -----
M = Maison('grange_verte')
_poly = M.poly; M.poly = lambda q, m, *a, **k: _poly(q, 'Bois sombre' if m == 'Bois peint' else m, *a, **k)      # no white paint in a barn
Z, F, G, H = .27, 3.24, 4.55, 5.87                                # floor, hay loft, foot of the roof, top of it
W0, W1, S0, N1, B = -5.1, 1.35, -3.85, 6.42, 1.4                  # walls, edge of the loft
T = M.trou_escalier(.95, 5.86, 'w', F - Z, 1.); T = (T[0], T[1], T[2] + .55, T[3]); M.trap.append([-3.4, 5.36, .95, 6.36, Z])
P = dict(mur='Lambris', plinthe='')
av = M.piece(W0, S0, W1, B, z=Z, h=2.82, sol='Beton', plafond='', sans='n', nom='grange', **P)
ar = M.piece(W0, B, W1, N1, z=Z, h=2.82, sol='Beton', plafond='Plafond bois', sans='s', tremie_h=T, nom='sous le fenil', **P)
ha = M.piece(W0, S0, W1, B, z=F, h=G - F, sol='', plafond='', sans='n', tremie=(W0, S0, W1, B), nom='haut', **P)
fe = M.piece(W0, B, W1, N1, z=F, h=G - F, sol='Plancher brut', plafond='', sans='s', tremie=T, nom='fenil', **P)
at = M.piece(1.79, .9, 5.38, 3.78, z=.15, h=1.9, mur='Planches blanches', sol='Vieux plancher', plafond='', sans='w', plinthe='', nom='atelier')
for k in [k for k in M.L if k[0] == 'near']: M.L[k] = np.concatenate(clip(M.L[k], (-4.3, -4.25, .2), (-1.885, -3.9, 3.2)))   # the painted door is one sheet: cut in the middle for its two leaves
M.porte('s', -1.885, 4.10, 2.74, z=Z, style='sienne', battants=2, cadre='Bois sombre', ouverte=88)
M.porte('s', 2.965, 1.21, 1.92, z=.15, style='sienne', cadre='Bois sombre')
M.fenetre('s', -2.46, -1.3, 3.72, 4.97, cadre='Bois sombre', croisillons=3)
M.fenetre('e', -2.86, -1.61, .92, 2.69, cadre='Bois sombre', croisillons=3)
M.fenetre('e', 1.05, 3.44, 1.07, 1.82, cadre='Bois sombre', croisillons=1, vantaux=4)
M.passage('y', 1.35, 1.79, 2.5, 3.4, z=Z, h=2.05, bois='Bois sombre')
# roof seen from inside
for a, b in ((S0, B), (B, N1)):
    face(M, [(W0, a, G), (W0, b, G), (-2.75, b, H), (-2.75, a, H)], 'Plafond bois', (1, 0, -1)); face(M, [(W1, b, G), (W1, a, G), (-1., a, H), (-1., b, H)], 'Plafond bois', (-1, 0, -1)); face(M, [(-2.75, a, H), (-2.75, b, H), (-1., b, H), (-1., a, H)], 'Plafond bois', (0, 0, -1))
face(M, [(W0, N1, G), (W1, N1, G), (-1., N1, H), (-2.75, N1, H)], 'Lambris', (0, -1, 0))
for q in ([(W0, G), (-2.46, G), (-2.46, H), (-2.75, H)], [(-1.3, G), (W1, G), (-1., H), (-1.3, H)], [(-2.46, 4.97), (-1.3, 4.97), (-1.3, H), (-2.46, H)]): face(M, [(x, S0, z) for x, z in q], 'Lambris', (0, 1, 0))
bois = lambda a, b: M.box(a, b, 'Bois sombre', layer='meuble', col=False)
for y in (-3.75, -2.0, -.3, 1.4, 3.1, 4.7, 6.32):
    for p, q in (((W0 + .02, y, G - .04), (-2.75, y, H - .05)), ((-2.75, y, H - .06), (-1., y, H - .06)), ((-1., y, H - .05), (W1 - .02, y, G - .04))): M.bar(p, q, .075, 'Bois sombre', 'meuble')
for y in (-2.0, 1.4): bois((W0, y - .08, G - .10), (W1, y + .08, G + .08)); bois((-1.95, y - .07, G + .08), (-1.81, y + .07, H - .05)); M.bar((-3.7, y, G + .04), (-1.95, y, 5.45), .05, 'Bois sombre', 'meuble'); M.bar((-.06, y, G + .04), (-1.81, y, 5.45), .05, 'Bois sombre', 'meuble')
bois((-1.98, S0, H - .16), (-1.78, N1, H))
# plate round the open part, edge of the loft, posts, joists
bois((W0, S0, 3.05), (W0 + .09, B, 3.28)); bois((W1 - .09, S0, 3.05), (W1, B, 3.28)); bois((W0, S0, 3.05), (W1, S0 + .09, 3.28)); bois((W0, B - .16, 2.88), (W1, B + .06, F + .015))
for x in (-2.45, .15): M.box((x - .09, B - .15, Z), (x + .09, B + .03, 2.9), 'Bois sombre', layer='meuble'); M.bar((x, B - .06, 2.25), (x - .62, B - .06, 2.92), .05, 'Bois sombre', 'meuble'); M.bar((x, B - .06, 2.25), (x + .62, B - .06, 2.92), .05, 'Bois sombre', 'meuble')
for x in (-4.4, -3.3, -2.2, -1.1, 0., .95): bois((x - .06, B + .06, 2.95), (x + .06, 5.3 if -4.2 < x < -.8 else N1, 3.09))
M.r = ar; M.escalier(.95, 5.86, 'w', Z, F - Z, 1., rampe='', m='Bois sombre'); lg = (F - Z) * 1.45; M.garde_corps((.95 - 1.0, 5.41, Z + (F - Z) / lg), (.95 - lg + .1, 5.41, F - .07), .95)
x0, y0, x1, y1 = T
for a, b in (((x0, y0, F), (x1, y0, F)), ((x1, y0, F), (x1, y1, F)), ((W0, B + .04, F), (-2.5, B + .04, F)), ((-1.3, B + .04, F), (W1, B + .04, F))): M.garde_corps(a, b, .95)
# the workshop: its sloping roof and what the tool cannot cut
C = ((1.79, 3.04), (3.2, 2.79), (5.38, 2.06))
for (a, za), (b, zb) in zip(C, C[1:]):
    face(M, [(a, .9, za), (b, .9, zb), (b, 3.78, zb), (a, 3.78, za)], 'Planches blanches', (0, 0, -1))
    for y, v in ((.9, 1), (3.78, -1)): face(M, [(a, y, 2.05), (b, y, 2.05), (b, y, zb), (a, y, za)], 'Planches blanches', (0, v, 0))
for a, b, lo, hi in ((.9, 2.5, .15, 3.04), (3.4, 3.78, .15, 3.04), (2.5, 3.4, 2.32, 3.04), (2.5, 3.4, .15, Z)): face(M, [(1.79, a, lo), (1.79, b, lo), (1.79, b, hi), (1.79, a, hi)], 'Planches blanches', (1, 0, 0))
# ----- furniture: tractor, hay, tools -----
M.r = av
pose(M, 'tracteur', -3.85, .72, 0, col=False); boite(M, -3.85, -.40, .82, .90, 0, Z, Z + 1.35, 'tracteur'); boite(M, -3.85, 1.62, .98, 1.12, 0, Z, Z + 2.4, 'tracteur')
M.au_mur('rayon_c', 'e', .1); M.meuble('boite_outils', .98, -.55, 262, z=1.24, col=False); M.meuble('bidon', 1.0, .75, 300, z=1.28, col=False); M.meuble('casier_a', 1.0, .3, 270, z=.62, col=False); M.meuble('caisse_b', .85, -3.3, 84); M.meuble('casier_b', .9, -3.25, 70, z=.46, col=False)
M.meuble('fut', -4.65, -3.35, 0); M.meuble('bidon', -4.62, -2.7, 40, col=False); M.meuble('fut', -4.6, -1.95, 60)
M.au_mur('seau', 'e', -1.35, e=.12)
for x, y in ((-3.6, -1.0), (.1, -1.0)): M.lampe('lampe_indus', x, y, r=dict(ha, h=2.0), long=.35)
M.lamps.append([-1.9, -2.6, 4.6])
M.r = ar
pose(M, 'botte_ronde', -4.02, 4.2, 4, s=.92)
for x, y, a, z in ((-2.5, 6.0, 2, 0), (-2.45, 5.98, 178, .45), (-2.75, 5.3, 8, 0), (.95, 4.02, 90, 0)): pose(M, 'botte', x, y, a, z)
M.meuble('tonneau', -1.45, 5.85, 0); M.meuble('seau', -2.75, 3.75, 20); M.meuble('caisse_a', -4.55, 6.1, 184)
M.lampe('lampe_indus', -1.1, 3.1); M.lampe('lampe_indus', -4.1, 5.0, s=.8, long=-.08) if 0 else M.lamps.append([-3.6, 5.0, 2.7])
M.r = fe
for x, y, a, z in ((-4.72, 2.35, 90, 0), (-4.70, 3.70, 91, 0), (-4.73, 3.02, 88, .45), (-4.02, 2.4, 86, 0), (.95, 2.4, 91, 0), (.94, 3.75, 89, 0), (.97, 3.1, 94, .45), (.25, 3.95, 60, 0), (.96, 5.0, 90, 0)): pose(M, 'botte', x, y, a, z)
M.meuble('malle', -4.72, 5.75, 90); M.meuble('caisse_mil', -.2, 2.15, 12, s=.8); M.meuble('tabouret_b', -1.75, 2.75, 30); M.meuble('tapis_16', -2.2, 3.7, 80, s=.6)
M.lampe('lampe_indus', -1.88, 3.7, r=dict(fe, h=2.45), long=.05)
M.r = at
M.au_mur('etabli', 'n', 4.02, s=(1, 1, .93), tourne=180); M.au_mur('servante', 's', 4.62); M.meuble('coffre_outils', 4.5, 1.32, 176, z=.96, col=False); M.au_mur('caisse_b', 'e', 2.2, s=.9); M.meuble('bidon', 5.1, 1.95, 250, z=.42, col=False); M.au_mur('poubelle', 's', 2.02, e=.05, s=.6)
M.lampe('lampe_indus', 3.4, 2.4, r=dict(at, h=2.55), s=.7)
barreaux(M)
poser(M); poser(M)
M.fini()
