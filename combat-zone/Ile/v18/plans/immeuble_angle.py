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
def tour(M, prof, m, o, axe=(0, 0, 1), n=20, k=None, a0=0., a1=360., col=False, layer="meuble"):
    """A turned shape (wheel, drum, pipe, millstone): prof = [(radius, place along the axis)…], seen from outside when the profile goes along the axis."""
    w = np.array(axe, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); o = np.array(o, float); k = k or metres(m); t = np.radians(np.linspace(a0, a1, n + 1)); R = np.outer(np.cos(t), u) + np.outer(np.sin(t), v); L = []; s = 0.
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
# ----- the bank at the corner: bank below, a flat above it, offices on the second floor -----
M = Maison('immeuble_angle')
G, E, F = .10, 4.5, 8.9                                           # the three floors
X0, X1, Y0, Y1, Yc = -3.55, 3.35, -5.05, 5.42, 2.18               # inside of the walls; Yc: wall of the stairs
T = (X0, Yc + .12, 1.3, Y1)
P = dict(plinthe='Bois sombre')
cg = M.piece(X0, Yc + .12, X1, Y1, z=G, h=4.25, mur='Mur couloir', sol='Carreaux', tremie_h=T, nom='hall', **P)
ce = M.piece(X0, Yc + .12, X1, Y1, z=E, h=4.25, mur='Mur couloir', sol='Vieux plancher', tremie=T, tremie_h=T, nom='palier 1', **P)
cf = M.piece(X0, Yc + .12, X1, Y1, z=F, h=3.4, mur='Mur couloir', sol='Vieux plancher', tremie=T, nom='palier 2', **P)
ba = M.piece(X0, Y0, X1, -.32, z=G, h=4.1, mur='Papier damas brun', sol='Carreaux', nom='banque', **P)
bb = M.piece(-1.18, -.32, X1, Yc, z=G, h=4.1, mur='Papier damas brun', sol='Carreaux', sans='s', nom='guichets', **P)
vo = M.piece(X0, -.20, -1.40, Yc, z=G, h=2.7, mur='Tole grise', sol='Acier sombre', plafond='Tole grise', plinthe='', nom='salle des coffres')
sa = M.piece(-.9, Y0, X1, -1.2, z=E, h=3.95, mur='Papier damas bleu', sol='Parquet', nom='salon')
ch = M.piece(X0, Y0, -1.02, -1.2, z=E, h=3.95, mur='Papier fleurs', sol='Parquet', nom='chambre')
cu = M.piece(-.9, -1.08, X1, Yc, z=E, h=3.95, mur='Mur creme', sol='Tomettes', nom='cuisine')
sb = M.piece(X0, -1.08, -1.02, Yc, z=E, h=3.95, mur='Mur blanc', sol='Carreaux', nom='salle de bain')
di = M.piece(-1.3, Y0, X1, -1.6, z=F, h=3.4, mur='Papier raye vert', sol='Parquet', nom='bureau du directeur', **P)
se = M.piece(-1.3, -1.48, X1, Yc, z=F, h=3.4, mur='Papier raye creme', sol='Vieux plancher', nom='secrétariat', **P)
ar = M.piece(X0, Y0, -1.42, Yc, z=F, h=3.4, mur='Mur use', sol='Vieux plancher', nom='archives', **P)
for x, y, x2, y2, z in ((-3.17, -5.6, -2.07, -5.0, 0), (3.2, 2.37, 3.8, 3.47, 0), (3.2, -.82, 3.8, .28, 0)):
    for k in [k for k in M.L if k[0] == 'near']: M.L[k] = np.concatenate(clip(M.L[k], (x, y, z), (x2, y2, 3.2)))             # painted doors in one sheet: cut between their two leaves
M.open.append(dict(ax='x', c0=-.32, c1=-.32, a=-1.18, b=X1, lo=G, hi=G + 4.2, side='n', r=ba))                                      # hall and desks are one space; a barred opening shows the safes
o = dict(ax='x', c0=-.32, c1=-.20, a=-3.0, b=-1.95, lo=1.35, hi=2.35, side='n', r=ba); M.open.append(o); M.reveal(o, 'Acier sombre', 'meuble')
for i in range(8): M.bar((-2.93 + i * .13, -.26, 1.35), (-2.93 + i * .13, -.26, 2.35), .013, 'Acier sombre', 'meuble')
M.box((-3.0, -.28, 1.35), (-1.95, -.24, 2.35), 'Noir', layer='', col=True)
# doors and windows of the ground floor
D = dict(z=G, style='sienne', battants=2, cadre='Bois sombre')
M.porte('s', -2.07, 2.18, 2.78, **D); M.porte('e', .28, 2.18, 2.78, **D); M.porte('e', 3.47, 2.18, 2.78, **D)
M.fenetre('s', .05, 2.17, .5, 2.88, cadre='Bois sombre', croisillons=1, vantaux=3); M.fenetre('e', -3.96, -1.84, .5, 2.88, cadre='Bois sombre', croisillons=1, vantaux=3)
# windows of the storeys: the painted balcony gives way to a real railing
for s, L in (('s', ((-2.57, -1.41), (.54, 1.71))), ('e', ((-3.52, -2.33), (-.37, .79), (2.74, 3.9)))):
    for a, b in L:
        salle = s == 's' or a < 2
        M.fenetre(s, a, b, 5.52, 8.17, croisillons=4, rideaux=.9 if salle and not (s == 'e' and a > -1) else None); M.fenetre(s, a, b, 9.98, 11.96, croisillons=4)
        q = -5.43 if s == 's' else 3.63; A, B = ((a - .06, q, 5.5), (b + .06, q, 5.5)) if s == 's' else ((q, a - .06, 5.5), (q, b + .06, 5.5)); M.garde_corps(A, B, .85, 'Fer', 'near')
# stairs: two flights to a storey, a landing half way
for r, z in ((cg, G), (ce, E)):
    M.r = r; h = (E - G) / 2; M.escalier(1.3, 2.90, 'w', z, h, 1.14, long=3.2, rampe='d'); M.box((X0, Yc + .12, z + h - .14), (-1.9, Y1, z + h), 'Bois sombre', layer='meuble'); M.escalier(-1.9, 4.82, 'e', z + h, h, 1.14, long=3.2, rampe='d'); M.garde_corps((-1.9, 3.47, z + h), (-1.9, 4.25, z + h), .95)
M.garde_corps((1.3, 3.47, E), (1.3, 4.25, E), .95); M.garde_corps((1.3, Yc + .14, F), (1.3, 4.25, F), .95)
# doors between the rooms
porte_int(M, 'n', Yc, Yc + .12, 1.75, 2.65, G, 2.1, 'panneaux', 'Bois sombre', cadre='Bois sombre'); porte_int(M, 'n', Yc, Yc + .12, 1.75, 2.65, E, 2.1, 'panneaux', 'Bois sombre', cadre='Bois sombre'); porte_int(M, 'n', Yc, Yc + .12, 1.75, 2.65, F, 2.1, 'vitree', 'Bois sombre', cadre='Bois sombre')
porte_fermee(M, 'n', Y1, 1.95, 2.85, F, 2.1, 'metal', 'Acier sombre', 'Bois sombre')
M.passage('x', -1.2, -1.08, .9, 2.3, z=E, h=2.4); M.passage('y', -1.02, -.9, -2.25, -1.4, z=E); M.passage('y', -1.02, -.9, .9, 1.7, z=E)
M.passage('x', -1.6, -1.48, .2, 1.2, z=F, bois='Bois sombre'); M.passage('y', -1.42, -1.3, .3, 1.2, z=F, bois='Bois sombre')
# ----- the bank -----
M.r = ba; bs = lambda a, b, m='Bois sombre', col=False: M.box(a, b, m, layer='meuble', col=col)
for a, b in (((X0, -4.98, G), (X0 + .03, -.32, 1.25)), ((-.9, Y0, G), (-.0, Y0 + .03, 1.25)), ((2.25, Y0, G), (X1, Y0 + .03, 1.25)), ((X1 - .03, -1.76, G), (X1, -.95, 1.25)), ((-1.18, Yc - .03, G), (1.6, Yc, 1.25)), ((-1.18, -.3, G), (-1.15, Yc, 1.25))): bs(a, b); bs((min(a[0], b[0]) - (.02 if a[0] != X0 else 0), a[1] - (.02 if a[1] > Y0 else 0), 1.25), (b[0] + .02, b[1] + .02, 1.31))
bs((X0, -1.62, G), (1.95, -1.06, 1.12), col=True); bs((X0, -1.70, 1.12), (2.03, -1.0, 1.17), 'Pierre de taille', True); bs((X0, -1.66, G), (1.98, -1.62, .22))
for i in range(9): x = X0 + .12 + i * .61; bs((x, -1.645, .32), (x + .49, -1.62, 1.02), 'Bois clair'); bs((x + .05, -1.655, .38), (x + .44, -1.64, .96))
for x in (-3.5, -2.45, -1.75, -.7, 0., 1.05, 1.92): bs((x - .035, -1.38, 1.17), (x + .035, -1.31, 2.25), 'Laiton')
bs((X0, -1.39, 2.22), (1.96, -1.30, 2.30), 'Laiton')
for a, b in ((-3.5, -2.45), (-1.75, -.7), (0., 1.05)): M.poly([(a, -1.345, 1.42), (b, -1.345, 1.42), (b, -1.345, 2.22), (a, -1.345, 2.22)], 'Vitrage glass', 'near', True, two=True); bs((a, -1.375, 1.40), (b, -1.315, 1.43), 'Laiton')
for a, b in ((-2.45, -1.75), (-.7, 0.), (1.05, 1.92)):
    for i in range(int((b - a) / .085)): x = a + .07 + i * .085; M.bar((x, -1.345, 1.17 if b < 1 else 1.17), (x, -1.345, 2.22), .007, 'Laiton', 'meuble')
M.meuble('tapis_0', -1.2, -3.15, 90, s=.8); M.au_mur('canape_b', 'w', -2.75); M.au_mur('cadre_b', 'w', -2.75, z=1.65); M.meuble('table_g', 1.1, -4.62, 180); M.au_mur('plante_c', 's', 1.4, z=.53, e=.2, col=False); M.meuble('fauteuil_a', 2.7, -4.35, 160, s=.9); M.au_mur('horloge', 's', -.45); M.meuble('gueridon', 3.0, -1.4, 0, s=.8)
M.lampe('lustre_b', -1.0, -3.2, long=.75); M.lampe('plafonnier', 2.1, -3.2, long=.5)
M.r = bb
M.meuble('bureau', .35, .55, 270, s=.85); M.meuble('fauteuil_c', -.45, .55, 90, s=.75); M.meuble('lampe_tuyau', .25, 1.15, 60, z=.67, col=False); M.meuble('livres_a', .3, -.05, 270, z=.67, col=False); M.au_mur('rayon_a', 'n', -.5); M.au_mur('carton', 'n', -.6, z=.93, e=.02, col=False); M.au_mur('carton', 'n', -.4, z=.05, e=.02, col=False); M.au_mur('livres_a', 'n', -.5, z=1.38, e=.1, col=False); M.au_mur('etagere_b', 'n', .75); M.au_mur('horloge_mur', 'n', 1.2, z=2.6)
for x in (-2.9, -1.2, .55): M.meuble('tabouret_c', x, -.72, 180, r=ba)
M.lampe('plafonnier', .9, .6, long=.6)
# the strongroom: its thick door stands open, small safes on the walls, some gold
M.r = vo; M.passage('y', -1.40, -1.18, .35, 1.3, z=G, h=2.0, bois='Acier sombre')
cx, cy = -1.16, 1.38; an = math.radians(-14); V = lambda x, y, z: tuple(turn(np.array([x, y, 0.]), an)[:2] + np.array([cx, cy])) + (z,)
def bloc(x0, y0, z0, x1, y1, z1, m):
    for q in ([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]): M.poly([V(*p) for p in q], m, 'meuble', True)
bloc(.02, 0, G + .03, .98, .16, G + 1.98, 'Acier sombre'); bloc(.07, -.07, G + .08, .93, 0, G + 1.93, 'Tole grise'); d = turn(np.array([0, -1., 0]), an)
tour(M, [(.27, 0), (.27, .05), (.21, .05), (.21, 0)], 'Laiton', V(.5, -.17, G + 1.1), d, 20); tour(M, [(.05, 0), (.05, .16), (0, .16)], 'Laiton', V(.5, -.07, G + 1.1), d, 12); tour(M, [(.075, 0), (.075, .05), (0, .06)], 'Laiton', V(.5, -.07, G + 1.55), d, 14)
for i in range(4): a = math.radians(45 * i); M.bar(V(.5 - .24 * math.cos(a), -.195, G + 1.1 - .24 * math.sin(a)), V(.5 + .24 * math.cos(a), -.195, G + 1.1 + .24 * math.sin(a)), .012, 'Laiton', 'meuble')
for z in (.35, .75, 1.15, 1.55): tour(M, [(.03, 0), (.03, .09), (0, .09)], 'Laiton', V(.98, .08, G + z), turn(np.array([1., 0, 0]), an), 10)
for z in (.25, 1.0, 1.75): tour(M, [(0, 0), (.05, 0), (.05, .22), (0, .22)], 'Acier sombre', V(-.02, .08, G + z - .11), (0, 0, 1), 12)
for i in range(7):
    for j in range(8): x, z = X0 + .09 + i * .285, G + .12 + j * .275; bs((x, Yc - .05, z), (x + .265, Yc, z + .255), 'Peinture verte'); bs((x + .19, Yc - .062, z + .10), (x + .22, Yc - .05, z + .16), 'Laiton')
for i in range(7):
    for j in range(8): y, z = -.12 + i * .285, G + .12 + j * .275; bs((X0, y, z), (X0 + .05, y + .265, z + .255), 'Peinture verte'); bs((X0 + .05, y + .04, z + .10), (X0 + .062, y + .07, z + .16), 'Laiton')
M.meuble('table_f', -2.5, 1.05, 90, s=.85)
for k in range(12): i, j, l = k % 3, k // 3 % 2, k // 6; bs((-2.66 + j * .16, .8 + i * .11, G + .685 + l * .07), (-2.52 + j * .16, .89 + i * .11, G + .75 + l * .07), 'Laiton')
M.au_mur('caisse_mil', 's', -2.7, s=.7); M.lampe('plafonnier', -2.5, .8, s=.7)
# hall and landings
M.r = cg; M.au_mur('portemanteau', 's', 3.0, z=1.7, s=.6) if 0 else None; M.au_mur('poubelle', 'w', 4.8, s=.9); M.meuble('caisse_a', -2.9, 3.0, 5); M.au_mur('commode_c', 'n', .1, s=.9); M.lampe('plafonnier', 2.3, 3.9, long=.5)
M.r = ce; M.au_mur('cadre_a', 'n', 2.0, z=1.6); M.lampe('plafonnier', 2.3, 3.9, long=.5); M.lamps.append([-2.7, 3.9, 6.6])
M.r = cf; M.au_mur('malle', 'e', 4.75); M.lampe('plafonnier', 2.2, 3.5, long=.2); M.lamps.append([-2.0, 3.9, 11.3])
# ----- the flat -----
M.r = sa; M.au_mur('cheminee_b', 'w', -3.35); M.au_mur('miroir', 'w', -3.35, z=1.65, s=1.5); M.au_mur('pendule', 'w', -3.35, z=1.49, e=.2, col=False); M.meuble('tapis_9', 1.1, -3.3, 0, s=.75); M.meuble('canape_a', 1.2, -2.0, 0) ; M.meuble('table_basse_a', 1.05, -3.2, 0, s=.8); M.meuble('fauteuil_a', 2.6, -4.35, 235); M.meuble('fauteuil_a', .2, -4.5, 130); M.au_mur('buffet_c', 'e', -1.85, s=.95) ; M.au_mur('vase_a', 'w', -3.85, z=1.49, e=.2, col=False); M.lampe('lustre_a', 1.1, -3.2, long=.9)
M.r = ch; M.au_mur('lit_gothique', 'w', -2.9); M.au_mur('chevet_a', 'w', -4.1); M.au_mur('lampe_tuyau', 'w', -4.1, z=.7, e=.1, col=False); M.au_mur('armoire_a', 'n', -2.75); M.au_mur('cadre_a', 'e', -3.6, z=1.4); M.meuble('tapis_4', -2.0, -4.0, 90, s=.5); M.lampe('plafonnier', -2.2, -2.9, long=.6)
M.r = cu; M.au_mur('cuisine_evier', 's', -.0 + .28, s=(.9, 1, 1)) if 0 else None; M.au_mur('cuisine_plan', 'w', -.1); M.au_mur('gaziniere', 'n', -.45); M.au_mur('cuisine_evier', 'n', .65, s=(.78, 1, 1)); M.au_mur('frigo_b', 's', .36); M.meuble('table_b', 2.35, -.05, 0); M.meuble('chaise_c', 2.3, -.72, 184); M.meuble('chaise_c', 1.65, .1, 86); M.meuble('chaise_c', 2.95, .3, 285); M.meuble('service_the', 2.35, -.05, 30, z=.78, s=.8, col=False); M.au_mur('etagere_c', 'e', 1.55); M.lampe('lampe_indus', 1.9, .1, long=.6)
M.r = sb; M.au_mur('baignoire', 'w', .9, e=.08); M.au_mur('toilettes', 's', -3.1); M.au_mur('lavabo', 's', -1.7); M.au_mur('lave_linge', 'n', -1.5); M.au_mur('tabouret_a', 'n', -2.4, e=.2); M.meuble('tapis_17', -2.0, .7, 0, s=.5); M.lampe('plafonnier', -2.2, .4, long=.5)
# ----- the offices -----
M.r = di; M.meuble('tapis_3', 1.0, -3.4, 90, s=.8); M.meuble('bureau', 1.1, -3.4, 0, s=.95); M.meuble('fauteuil_c', 1.1, -4.4, 180, s=.85) ; M.meuble('chaise_a', .7, -2.4, 10); M.meuble('chaise_a', 1.6, -2.35, 350); M.meuble('lampe_tuyau', .4, -3.45, 30, z=.75, col=False); M.meuble('livres_a', 1.65, -3.35, 0, z=.75, col=False); M.au_mur('biblio_a', 'w', -3.0); M.au_mur('livres_a', 'w', -2.9, z=.98, e=.25, col=False); M.au_mur('buste', 'w', -4.1, z=1.21, e=.12, col=False); M.au_mur('commode_a', 'w', -4.3, s=1.); M.au_mur('cadre_b', 'n', 2.2, z=1.5); M.au_mur('coffre_outils', 'e', -4.5) if 0 else None; M.au_mur('plante_c', 'w', -4.55, z=1.21, e=.2, col=False); M.lampe('lustre_c', 1.0, -3.2, long=.3)
M.r = se; M.meuble('bureau', .35, -.55, 90, s=.8); M.meuble('chaise_ecole', 1.1, -.55, 270) ; M.meuble('portable', .4, -.4, 90, z=.63, col=False); M.au_mur('commode_c', 'e', 1.6, s=.9); M.au_mur('etagere_a', 'n', .2); M.au_mur('chaise_a', 'e', -1.05); M.au_mur('gueridon', 'n', -.75); M.au_mur('machine_a', 'n', 0) if 0 else None; M.au_mur('horloge_mur', 'n', 1.15, z=2.4); M.lampe('plafonnier', 1.2, .2, long=.3)
M.r = ar
for y in (-4.2, -3.05, -1.9, -.75): M.au_mur('rayon_a', 'w', y); M.au_mur('livres_a' if y < -4 else 'carton', 'w', y - .15, z=.93, e=.03, col=False); M.au_mur('carton', 'w', y + .2, z=1.38, e=.0, col=False); M.au_mur('carton', 'w', y - .2, z=.05, e=.0, col=False)
M.au_mur('rayon_a', 'e', -4.2); M.au_mur('carton', 'e', -4.3, z=.48, e=0, col=False); M.au_mur('carton', 'e', -4.0, z=.93, e=0, col=False); M.au_mur('rack', 'n', -2.9); M.meuble('caisse_b', -1.9, -2.4, 84); M.meuble('carton', -1.75, 1.75, 20); M.meuble('carton', -1.8, 1.7, 50, z=.34, col=False); M.lampe('lampe_indus', -2.4, -2.6); M.lampe('lampe_indus', -2.4, .7)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; C = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in C.items()), reverse=True)[:24])
M.fini()
