import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('maison_ruine'); G = np.random.default_rng(11)
Z, U = .08, 2.70                                                  # ground floor, upper floor
C = ('near', 'maison_ruine complements')
def coupe(D, pas):
    """Cut in small pieces, so that the light has places to stand on."""
    for _ in range(12):
        e = np.linalg.norm(D[:, [1, 2, 0], :3] - D[..., :3], axis=2); j = e.argmax(1); big = e.max(1) > pas
        if not big.any(): break
        B, j = D[big], j[big]; n = np.arange(len(B)); a, b, o = B[n, j], B[n, (j + 1) % 3], B[n, (j + 2) % 3]; m = (a + b) / 2; D = np.concatenate([D[~big], np.stack([a, m, o], 1), np.stack([m, b, o], 1)])
    return D
# ----- what is kept of the model: the concrete stairs, the blue door upstairs (it was ajar: it is closed again, then hung on its hinge) -----
T = M.L[C]; c = T[..., :3].mean(1); k = (c[:, 0] < .7) & (c[:, 0] > -.75) & (c[:, 1] > -.45) & (T[..., 2].max(1) < 2.7); E = T[k]; T = T[~k]; M.tri('meuble', C[1], coupe(E, .55)); M.extra.append(E)
c = T[..., :3].mean(1); k = (c[:, 0] > 2.6) & (c[:, 0] < 2.75) & (c[:, 1] > -2.36) & (c[:, 1] < -1.55) & (c[:, 2] > 2.6); F = T[k].copy(); T = T[~k]; x, y = F[..., 0].copy(), F[..., 1].copy(); F[..., 0], F[..., 1] = 2.65 + (y + 2.34), -2.34 - (x - 2.65); nx, ny = F[..., 3].copy(), F[..., 4].copy(); F[..., 3], F[..., 4] = ny, -nx; M.L[C] = np.concatenate([T, F]); M.col = M.col[~((M.col[..., 0].mean(1) > 2.6) & (M.col[..., 0].mean(1) < 2.75) & (M.col[..., 1].mean(1) > -2.36) & (M.col[..., 1].mean(1) < -1.55) & (M.col[..., 2].mean(1) > 2.6))]
HOLE = (-.72, -.12, .83, 3.17)                                     # wider than in the model: one hit one's head on the stairs
M.ote((-.74, -.12, 2.56), (.83, .52, 2.76))
W = M.piece(-5.76, -2.30, -.92, 4.46, z=Z, h=2.6, mur='Brique brune', sol='Beton', plafond='', plinthe='', nom='remise')
B = M.piece(-.72, -2.30, 4.17, 4.48, z=Z, h=2.53, mur='Mur use', sol='Carreaux uses', plafond='Plafond', plinthe='', tremie_h=HOLE, nom='salle du bas')
H = M.piece(-.72, -2.30, 4.17, 4.48, z=U, h=2.55, mur='Papier fleurs', sol='Vieux plancher', plafond='Plafond', plinthe='', tremie=HOLE, nom="chambre d'en haut")
M.poly([(-.72, -.55, Z), (.68, -.55, Z), (.68, 2.88, 2.66), (-.72, 2.88, 2.66)], 'Beton', '', True)
def face(pts, vers, m, layer='in', **k):
    q = [np.array(p, float) for p in pts]; n = np.cross(q[1] - q[0], q[2] - q[0]); M.poly(q if n @ np.array(vers, float) > 0 else q[::-1], m, layer, **k)
def breche(c0, c1, r, side, R, m='Brique brune'):
    """A wall broken open: rows of bricks, each with its own ends."""
    lo, hi = min(c0, c1), max(c0, c1); M.ote((lo - .06, float(np.median([q[2] for q in R])), R[0][0]), (hi + .06, float(np.median([q[3] for q in R])), R[-1][1]), layers=("far",), col=False)
    for i, (z0, z1, a, b) in enumerate(R):
        M.ote((lo - .06, a, z0), (hi + .06, b, z1)); M.open.append(dict(ax='y', c0=c0, c1=c1, a=a, b=b, lo=z0, hi=z1, side=side, r=r))
        for y, s in ((a, 1), (b, -1)): face([(lo, y, z0), (hi, y, z0), (hi, y, z1), (lo, y, z1)], (0, s, 0), m, 'meuble', col=False, two=True)
        n = R[i + 1] if i + 1 < len(R) else None
        for u, v in ([(min(a, n[2]), max(a, n[2])), (min(b, n[3]), max(b, n[3]))] if n else [(a, b)]):
            if v - u > .005: face([(lo, u, z1), (hi, u, z1), (hi, v, z1), (lo, v, z1)], (0, 0, 1), m, 'meuble', col=False, two=True)
def rangs(z, haut, a, b, g=.14, pas=.13):
    out = []; n = round((haut - z) / pas)
    for i in range(n):
        t = i / (n - 1); r = .10 * t + .42 * max(0, t - .72) / .28 * (b - a) / 1.7; out.append((z + pas * i, z + pas * (i + 1), a + r + G.uniform(-g, g), b - r + G.uniform(-g, g)))
    return out
breche(-5.88, -5.76, W, 'w', rangs(Z, 2.16, -.30, 1.40)); M.box((-5.92, -.55, -.35), (-5.74, 1.65, Z), 'Brique brune', 'wset')
breche(4.27, 4.17, H, 'e', rangs(3.30, 4.86, 2.15, 3.95))
# ----- doors, windows without panes behind their boards -----
M.porte('s', -3.31, .735, 1.97, z=Z, style='sienne', cadre='Bois sombre', seuil='Beton'); M.r = H; M.porte('s', 3.02, .74, 1.89, z=U, style='sienne', cadre='Bois sombre', seuil='Bois sombre')
for r, side, ax, c0, c1, a, b, lo, hi in ((B, 's', 'x', -2.42, -2.30, -.23, .79, .90, 2.57), (B, 's', 'x', -2.42, -2.30, 2.45, 3.48, .90, 2.57), (B, 'n', 'x', 4.58, 4.48, 2.50, 3.48, .91, 2.22), (B, 'e', 'y', 4.27, 4.17, .49, 1.87, .88, 2.21), (H, 's', 'x', -2.42, -2.30, -.19, .78, 3.70, 4.85)): M.open.append(dict(ax=ax, c0=c0, c1=c1, a=a, b=b, lo=lo, hi=hi, side=side, r=r))
M.ote((-.96, -2.06, Z), (-.68, -.98, Z + 2.15)); M.passage('y', -.92, -.72, -2.0, -1.04, z=Z, h=2.05, bois='Bois sombre')
def rampe(x0, y0, z0, x1, y1, z1, a, b, sens):
    """An unseen slope over the steps the model has, so that one goes up without a jolt: from (z0) to (z1) along sens ('x' or 'y'), between a and b on the other axis."""
    q = [(x0, a, z0), (x1, a, z1), (x1, b, z1), (x0, b, z0)] if sens == 'x' else [(a, y0, z0), (a, y1, z1), (b, y1, z1), (b, y0, z0)]; n = np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0])); M.poly(q if n[2] > 0 else q[::-1], 'Bois sombre', '', True)
rampe(0, 1.71, 0, 0, -2.15, 2.645, 4.3, 5.82, 'y'); rampe(0, -2.78, 2.645, 0, -2.36, 2.71, 2.66, 3.38, 'y')
# ----- the shed: boards under the slates, rafters, and the hole in the roof -----
zu, zt = lambda y: 4.62 - .552 * abs(y - 1.05), lambda y: 4.75 - .552 * abs(y - 1.05); zi = lambda y: 4.47 - .545 * abs(y - 1.05); X0, X1, Y0, Y1 = -5.76, -.92, -2.30, 4.46; TX0, TX1, TY0, TY1 = -4.75, -3.30, 1.95, 3.45
M.ote((TX0, TY0 + .2, 3.0), (TX1, TY1 - .2, 5.), layers=("far",), col=False); n = 8; bande = [(TX0 + (TX1 - TX0) * i / n, TX0 + (TX1 - TX0) * (i + 1) / n, TY0 + G.uniform(-.16, .20) + (.30 if i in (0, n - 1) else 0), TY1 - G.uniform(-.16, .20) - (.34 if i in (0, n - 1) else 0)) for i in range(n)]      # the slates broke one by one
for a, b, u, v in bande:
    M.ote((a, u, 3.0), (b, v, 5.))
    for y in (u, v): M.poly([(a, y, zu(y)), (b, y, zu(y)), (b, y, zt(y)), (a, y, zt(y))], 'Bois sombre', 'near', False, two=True)
for i in range(n + 1):
    x = TX0 + (TX1 - TX0) * i / n; L = [bande[j][2:] for j in (i - 1, i) if 0 <= j < n]
    for u, v in ([L[0]] if len(L) == 1 else [(min(L[0][0], L[1][0]), max(L[0][0], L[1][0])), (min(L[0][1], L[1][1]), max(L[0][1], L[1][1]))]): v - u > .01 and M.poly([(x, u, zu(u)), (x, v, zu(v)), (x, v, zt(v)), (x, u, zt(u))], 'Bois sombre', 'near', False, two=True)
face([(X0, Y0, zi(Y0)), (X1, Y0, zi(Y0)), (X1, 1.05, zi(1.05)), (X0, 1.05, zi(1.05))], (0, 1, -1), 'Planches de mur')
for a, b in ((X0, TX0), (TX1, X1)): face([(a, Y1, zi(Y1)), (b, Y1, zi(Y1)), (b, 1.05, zi(1.05)), (a, 1.05, zi(1.05))], (0, -1, -1), 'Planches de mur')
n = 8
for i in range(n):
    a, b = bande[i][0] + .006, bande[i][1] - .006; u, v = bande[i][2] + G.uniform(-.06, .34), bande[i][3] - G.uniform(-.06, .34)
    for p, q in ((1.05, u), (v, Y1)): F = [(a, p, zi(p)), (b, p, zi(p)), (b, q, zi(q)), (a, q, zi(q))]; face(F, (0, -1, -1), 'Planches de mur', col=False); face(F, (0, 1, 1), 'Planches de mur', 'near', col=False)
for x, s in ((X0, 1), (X1, -1)):
    Y = [Y0 + (1.05 - Y0) * i / 5 for i in range(5)] + [1.05 + (Y1 - 1.05) * i / 5 for i in range(6)]
    for a, b in zip(Y, Y[1:]): face([(x, a, Z + 2.6), (x, b, Z + 2.6), (x, b, zi(b)), (x, a, zi(a))], (s, 0, 0), 'Brique brune')
for x in (-5.62, -4.85, -4.02, -3.20, -2.42, -1.66, -1.02):
    M.bar((x, Y0, zi(Y0) - .05), (x, 1.05, zi(1.05) - .05), .05, 'Bois sombre', 'meuble')
    if x == -4.02: M.bar((x, Y1, zi(Y1) - .05), (x, 3.12, zi(3.12) - .05), .05, 'Bois sombre', 'meuble'); M.bar((x, 2.25, zi(2.25) - .05), (x, 1.05, zi(1.05) - .05), .05, 'Bois sombre', 'meuble')
    else: M.bar((x, Y1, zi(Y1) - .05), (x, 1.05, zi(1.05) - .05), .05, 'Bois sombre', 'meuble')
M.bar((X0, 1.05, zi(1.05) - .09), (X1, 1.05, zi(1.05) - .09), .08, 'Bois sombre', 'meuble')
for x in (-4.98, -2.42): M.box((x - .07, Y0 + .25, Z + 2.56), (x + .07, Y1 - .25, Z + 2.73), 'Bois sombre', layer='meuble', col=False)
M.bar((-4.02, 2.30, 3.72), (-2.95, 1.35, .14), .055, 'Bois sombre', 'meuble', True); M.bar((-3.45, 3.05, 3.25), (-4.75, 2.2, .3), .045, 'Bois sombre', 'meuble', True)
# ----- plaster that fell: bricks show below, plaster stays above; upstairs the wallpaper hangs in rags -----
def ecaille(r, side, t0, t1, bas, haut, m, d=.008, pas=.30, bord=.22, sur=0):
    """An irregular patch on a wall, from the floor (sur=0) or from the ceiling (sur=1), between two heights."""
    n = max(2, round((t1 - t0) / pas)); q = dict(s=r['y0'] + d, n=r['y1'] - d, w=r['x0'] + d, e=r['x1'] - d)[side]; v = dict(s=(0, 1, 0), n=(0, -1, 0), w=(1, 0, 0), e=(-1, 0, 0))[side]; h = [G.uniform(bas, haut) for _ in range(n + 1)]; h[0] = h[-1] = bas - bord
    for i in range(n):
        a, b = t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n; z0, z1 = r['z'], r['z'] + r['h']; L = [(a, z0), (b, z0), (b, z0 + max(.03, h[i + 1])), (a, z0 + max(.03, h[i]))] if not sur else [(a, z1 - max(.03, h[i])), (b, z1 - max(.03, h[i + 1])), (b, z1), (a, z1)]
        face([(t, q, z) if side in 'sn' else (q, t, z) for t, z in L], v, m, col=False)
ecaille(W, 'n', -5.7, -3.2, .7, 1.7, 'Mur use', sur=1); ecaille(W, 'n', -2.9, -1.0, .8, 1.9, 'Mur use', sur=1); ecaille(W, 'e', .3, 4.4, .6, 1.6, 'Mur use', sur=1); ecaille(W, 's', -2.7, -1.0, .8, 1.7, 'Mur use', sur=1); ecaille(W, 'w', 1.75, 4.4, .6, 1.5, 'Mur use', sur=1); ecaille(W, 'w', -2.25, -.65, .6, 1.4, 'Mur use', sur=1)
ecaille(B, 'n', .95, 2.35, .4, 1.3, 'Brique brune'); ecaille(B, 's', .95, 2.3, .5, 1.5, 'Brique brune'); ecaille(B, 'e', 2.1, 4.4, .4, 1.5, 'Brique brune'); ecaille(B, 'e', -2.2, .3, .3, 1.1, 'Brique brune')
ecaille(H, 'n', -.5, 3.2, .5, 1.9, 'Mur use', sur=1); ecaille(H, 'e', -2.2, 1.7, .3, 1.5, 'Mur use', sur=1); ecaille(H, 'w', -2.2, 1.9, .4, 1.6, 'Mur use', sur=1); ecaille(H, 'e', -.8, 1.95, .2, .9, 'Brique brune'); ecaille(H, 's', 1.0, 2.5, .3, 1.3, 'Mur use')
# ----- rubble, fallen boards, pieces lying on their side -----
def cube(p, s, R, m, lay='meuble'):
    v = np.array([(i, j, k) for k in (-.5, .5) for i, j in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]) * np.array(s) @ R.T + np.array(p)
    for f in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)): M.poly(v[list(f)], m, lay, False, k=.8)
def rot(a, b, c): ca, sa, cb, sb, cc, sc = [f(math.radians(t)) for t in (a, b, c) for f in (math.cos, math.sin)]; return np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
def gravats(x, y, z, r, h, n, mats=('Brique brune', 'Brique brune', 'Mur use'), ry=None, lay='meuble'):
    ry = ry or r; M.trap.append((x - r * .75, y - ry * .75, x + r * .75, y + ry * .75, z)); k = 12; a = [2 * math.pi * i / k for i in range(k)]; R1, R2 = [G.uniform(.85, 1.1) for _ in a], [G.uniform(.42, .60) for _ in a]; P = lambda i, q, zz: (x + r * q * math.cos(a[i % k]), y + ry * q * math.sin(a[i % k]), zz); Z2 = [z + h * G.uniform(.55, .8) for _ in a]; T0 = []
    for i in range(k):
        j = (i + 1) % k
        for f in ([P(i, R1[i], z), P(j, R1[j], z), P(j, R2[j], Z2[j]), P(i, R2[i], Z2[i])], [P(i, R2[i], Z2[i]), P(j, R2[j], Z2[j]), (x, y, z + h)]): M.poly(f, 'Mur use', lay, True, k=1.4)
    for _ in range(n):
        q, t = G.uniform(0, 1.12) ** .8, G.uniform(0, 2 * math.pi); m = mats[G.integers(len(mats))]; s = np.array((.22, .11, .07)) * G.uniform(.55, 1.15) if 'Brique' in m else np.array((G.uniform(.10, .34), G.uniform(.08, .24), G.uniform(.03, .07))); cube((x + r * q * math.cos(t), y + ry * q * math.sin(t), z + max(0, h * (1 - q)) + s[2] * .35), s, rot(G.uniform(-28, 28), G.uniform(-28, 28), G.uniform(0, 180)), m, lay)
def couche(n, x, y, z, a=0, b=0, c=0, s=1., dur=True):
    """A piece turned on its side: a, b: how it is tipped, c: turned on the floor; its lowest point stands at z."""
    J, d = meubles(); R = rot(a, b, c); A = []
    for p in J[n]["parts"]: k = p["n"] * 12; V = d[p["p"]:p["p"] + k].view(np.float32).reshape(-1, 3, 3) * s @ R.T; N = d[p["nr"]:p["nr"] + k].view(np.float32).reshape(-1, 3, 3) @ R.T; t = d[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 3, 2).copy(); t[..., 1] = 1 - t[..., 1]; A.append((p["m"], V, N, t))
    q = np.concatenate([V.reshape(-1, 3) for _, V, _, _ in A]); lo, hi = q.min(0), q.max(0); o = np.array([x - (lo[0] + hi[0]) / 2, y - (lo[1] + hi[1]) / 2, z - lo[2]])
    for m, V, N, t in A: M.tri('meuble', m, np.concatenate([V + o, N, t], 2).astype(float))
    M.trap.append((lo[0] + o[0], lo[1] + o[1], hi[0] + o[0], hi[1] + o[1], z))
    if dur: M.box(lo + o + .04, np.array([hi[0] - .04, hi[1] - .04, hi[2] - .05]) + o, 'Noir', 'snwet', '', True)
def planche(x, y, z, l, a, m='Planches de mur', w=.16): cube((x, y, z + .02), (l, w, .025), rot(G.uniform(-4, 4), G.uniform(-5, 5), a), m)
def paillasse(x, y, z, a, couverture):
    M.trap.append((x - .6, y - .6, x + .6, y + .6, z)); R = rot(0, 0, a); cube((x, y, z + .08), (.82, 1.85, .16), R, 'Rideau lin'); cube(np.array((x, y, z + .20)) + R @ (0, .70, 0), (.55, .32, .09), R, 'Rideau lin'); cube(np.array((x, y, z + .125)) + R @ (.05, -.28, 0), (.92, 1.15, .11), R, couverture)
# the shed: rubble under the hole of the roof, tipped cupboard, old barrels, generator
gravats(-4.0, 2.75, Z, .95, .34, 46, ('Brique brune', 'Mur use', 'Bois sombre', 'Bois sombre')); gravats(-5.45, .15, Z, .55, .16, 22, ry=.75); gravats(-6.55, .75, 0, .75, .22, 26, ry=.95, lay='near')
for x, y, l, a in ((-3.5, 2.0, 1.3, 25), (-4.6, 3.3, 1.1, 100), (-3.1, 2.9, 1.5, 70), (-4.1, 1.7, .9, 160)): planche(x, y, Z + .03, l, a)
M.r = W; couche('armoire_a', -1.62, 3.55, Z, 90, 0, 90); M.meuble('tonneau', -5.3, 3.95, 0); M.meuble('fut', -4.55, 4.05, 0); couche('fut', -5.25, 3.05, Z, 90, 0, 35); M.au_mur('chariot', 'e', -.12, s=.85); M.meuble('bidon', -1.4, -.4, 30, z=1.1, col=False); M.meuble('boite_outils', -1.42, .1, 95, z=1.1, col=False); M.meuble('groupe', -5.2, -1.85, 100); M.meuble('bidon', -4.55, -2.0, 60)
couche('rack', -1.35, 1.75, Z, 0, 14, 90, dur=True); M.meuble('caisse_a', -2.4, .3, 25); M.meuble('carton', -2.75, 4.05, 15); M.meuble('carton', -2.2, 4.1, 80); couche('seau', -2.6, -.9, Z, 95, 0, 30, dur=False)
# the room below: table tipped as a barricade, sofa, straw mattress near the fire drum
M.r = B; couche('table_e', 2.2, -1.6, Z, 90, 0, 6); couche('chaise_c', 3.1, -.6, Z, 95, 0, 40); couche('chaise_c', .72, -1.95, Z, 0, 92, 70); M.meuble('canape_c', 3.0, 3.85, 6, s=.85); M.meuble('poele', 2.35, 1.75, 0, s=.95)
for i in range(4): M.bar((2.35 + .16 * math.cos(i * 1.6), 1.75 + .16 * math.sin(i * 1.6), Z + .35), (2.35 - .12 * math.cos(i * 1.6), 1.75 - .12 * math.sin(i * 1.6), Z + .92), .028, 'Bois sombre', 'meuble')
paillasse(3.65, 2.05, Z, 4, 'Papier damas brun'); M.meuble('caisse_a', 1.5, 2.9, 20); M.meuble('vivres', 1.45, 2.88, 20, z=.34, col=False); M.meuble('conserves', 1.72, 2.98, 80, z=.34, col=False); couche('conserves', 1.85, 2.4, Z, 80, 0, 10, dur=False); M.meuble('tabouret_b', 1.55, 1.55, 0)
couche('tele_a', 3.85, -.75, Z, 70, 0, 250, dur=False); couche('cadre_b', 1.6, 4.36, Z, -14, 0, 0, dur=False); M.meuble('poubelle', 3.75, -1.85, 30); gravats(3.85, -.1, Z, .5, .16, 20, ry=.7); gravats(1.55, 4.0, Z, .6, .16, 18, ry=.42); M.meuble('livres_a', .95, 3.55, 40, s=.8, col=False)
for x, y, l, a in ((1.1, -.5, 1.2, 40), (1.0, .4, 1.0, 100), (3.3, 1.0, .8, 120)): planche(x, y, Z, l, a)
# upstairs: the look-out who watches from the balcony and through the broken wall
M.r = H; M.garde_corps((HOLE[2], HOLE[1], U), (HOLE[2], 1.35, U), .95); gravats(3.62, 2.75, U, .60, .20, 30, ry=.72); gravats(4.95, 3.1, 0, .6, .2, 22, ry=.9, lay='near')
M.meuble('lit_fer', 2.75, 3.95, 86); paillasse(2.75, 3.95, U + .40, 86, 'Peinture verte'); couche('commode_b', 3.55, 1.15, U, -82, 0, 270)
M.meuble('caisse_b', 1.90, -1.72, 8); M.meuble('poste_radio', 1.90, -1.72, 188, z=.46, col=False); M.meuble('caisse_mil', 3.75, -.55, 80, s=(.75, .75, .9)); M.meuble('chaise_b', 1.3, -1.35, 60); M.meuble('lanterne', .55, -2.0, 0); M.meuble('valise', -.1, -1.55, 95, s=.85); couche('bascule', 2.75, .9, U, 85, 0, 30); M.meuble('livres_a', .35, 4.3, 5, s=.9, col=False); couche('cadre_a', 1.35, 4.34, U, -16, 0, 0, dur=False); M.meuble('bougeoir', 1.25, 2.55, 0, col=False)
for x, y, l, a in ((3.0, 2.2, 1.1, 60), (.35, -.35, 1.2, 15), (2.4, -.6, .9, 130)): planche(x, y, U, l, a)
# light: the fire drum, two lanterns, the day through the holes comes by itself
M.lamps += [[2.35, 1.75, Z + 1.02]]; M.lampe('lanterne', 1.62, 2.8, r=B, z=.34, s=1.1); M.lampe('lanterne', -2.42, .3, r=W, z=.34, s=1.2); M.r = H; M.lamps.append([.55, -2.0, U + .42])
# no chest and no weapon under the stairs (M.trap: places the game leaves empty)
M.trap += [(-.72, -.55, .70, 4.48, Z), (-5.76, 2.2, -3.3, 4.46, Z)]
M.fini()
