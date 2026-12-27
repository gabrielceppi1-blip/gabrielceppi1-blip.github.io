"""VERTIGE: immeuble_garage (car park of four decks with ramps a car drives on) and immeuble_cinema (« LE LUMIN »: hall, two screens, projection room, neon on the roof)."""
from base272 import *
V = lambda f, v: (lambda s: f(s, v))
LP, LC = [], []
def dalle_(B, x0, x1, y0, y1, z, trous=(), t=0, m=BE, ep=.3): plancher(B, x0, x1, y0, y1, z, ep, m, t, EN, 0, trous=trous, bords="xXyY", pas=3.)
def garage(B):
    global LP
    X, Y, N, H = 14.8, 8.8, 3, 3.0; Z = [0.02] + [H * k for k in range(1, N + 1)]; ry0, ry1, rx0, rx1 = 5.2, 8.6, -8.7, 10.3; B.sol_ext = 0.; tc = AZUR
    if B.pres: LP.clear(); NIVEAUX.update(Z)
    sx, sy = 12.1, -3.5; hr = (rx0 + 2.2, rx1, ry0, ry1); hs = (sx + .15, X - .15, -Y + .15, sy - .1)
    B.boite(SOL, -X, X, -Y, Y, -.4, Z[0], BE, "xXyYZ") if not B.pres else (B.boite(SOL, -X, X, -Y, Y, -.4, Z[0], BE, "xXyY"), B.nappe(SOL.a(0, 0, Z[0]), -X, X, -Y, Y, BE, 0, "plat", rangs=(-Y, -4, 0, 4), pas=3.)); B.bute([(-X, -Y, Z[0]), (X, -Y, Z[0]), (X, Y, Z[0]), (-X, Y, Z[0])])
    for k in range(1, N + 1): dalle_(B, -X, X, -Y, Y, Z[k], [hr, (hs[0], hs[1], sy - 1.35 if 0 else hs[2] + 1.25, hs[3])] if not B.loin else [], m=BE)
    # ramps, their low walls
    for k in range(N):
        a, b_ = (rx0, Z[k]), (rx1, Z[k + 1]); n = 6 if B.pres else 1; P = lambda f, y, d=0.: (a[0] + (b_[0] - a[0]) * f, y, a[1] + (b_[1] - a[1]) * f + d)
        for i in range(n):
            f0, f1 = i / n, (i + 1) / n; quad(B, [P(f0, ry0), P(f1, ry0), P(f1, ry1), P(f0, ry1)], (0, 0, 1), "ind_dalle"); B.loin or quad(B, [P(f0, ry0, -.28), P(f1, ry0, -.28), P(f1, ry1, -.28), P(f0, ry1, -.28)], (0, 0, -1), EN)
        B.bute([P(0, ry0), P(1, ry0), P(1, ry1), P(0, ry1)]); B.bute([P(0, ry1, -.28), P(1, ry1, -.28), P(1, ry0, -.28), P(0, ry0, -.28)])
        r = R((0, ry0, 0), (1, 0, 0), (0, 0, 1)); q = [(rx0, Z[k]), (rx1, Z[k + 1] - .3), (rx1, Z[k + 1] + .0), (rx1, Z[k + 1] + .85), (rx0 + 2.2, Z[k] + (H * 2.2 / 19) + .85), (rx0, Z[k] + .85)]
        for y, s_ in ((ry0 - .16, -1), (ry0, 1)): quad(B, [(rx0, y, Z[k] - (.28 if k else 0)), (rx1, y, Z[k + 1] - .3), (rx1, y, Z[k + 1] + .85), (rx0, y, Z[k] + .85)], (0, s_, 0), BE, bute=True)
        quad(B, [(rx0, ry0 - .16, Z[k] + .85), (rx1, ry0 - .16, Z[k + 1] + .85), (rx1, ry0, Z[k + 1] + .85), (rx0, ry0, Z[k] + .85)], (0, 0, 1), SE); quad(B, [(rx0, ry0 - .16, Z[k]), (rx0, ry0, Z[k]), (rx0, ry0, Z[k] + .85), (rx0, ry0 - .16, Z[k] + .85)], (-1, 0, 0), BE, bute=True)
        if B.pres: [quad(B, [P(f, 6.8, .006), P(f + .05, 6.8, .006), P(f + .05, 7.0, .006), P(f, 7.0, .006)], (0, 0, 1), PE, BLANC) for f in np.arange(.08, .9, .12)]; quad(B, [(rx1, ry0 - .16, Z[k + 1] - .3), (rx1, ry0, Z[k + 1] - .3), (rx1, ry0, Z[k + 1] + .85), (rx1, ry0 - .16, Z[k + 1] + .85)], (1, 0, 0), BE)
        if k == 0: quad(B, [(rx0 + 8., ry0 - .1, 0), (rx1, ry0 - .1, 0), (rx1, ry0 - .1, 2.72), (rx0 + 8., ry0 - .1, 1.0)], (0, -1, 0), BE) if 0 else None; B.boite(SOL, rx1 - 12., rx1 - 11.8, ry0, ry1, 0, 1.0, BE, "x"); B.bloc(SOL, rx1 - 12., rx1 - 11.9, ry0, ry1, 0, 1.1, "x")
    top = N; zt = Z[N]
    if B.pres: quad(B, [(rx0 + 2.2, ry0 - .16, zt), (rx0 + 2.2, ry1, zt), (rx0 + 2.2, ry1, zt + .9), (rx0 + 2.2, ry0 - .16, zt + .9)], (-1, 0, 0), BE)
    B.garde([(rx0 + 2.15, ry0 - .1, zt), (rx0 + 2.15, Y - .2, zt)], 1.0, JAUNE, plinthe=False); [B.garde([(rx0 + 2.15, ry0 - .1, Z[k]), (rx0 + 2.15, Y - .2, Z[k])], .001 + 1.0, JAUNE, plinthe=False) for k in ()]
    # columns, parapets, fronts
    for x in (-10., -5., 0., 5., 10.):
        for y in (-3.6, .9): B.boite(SOL, x - .2, x + .2, y - .2, y + .2, 0, zt - .3, BE, "xXyY"); B.bloc(SOL, x - .2, x + .2, y - .2, y + .2, 0, zt - .3, "xXyY"); B.pres and [B.boite(SOL, x - .21, x + .21, y - .21, y + .21, Z[k] + .0, Z[k] + 1.0, PE, "xXyY", (JAUNE, AZUR, TOMATE)[k]) for k in range(N)]
    GX = [(-14.2, -9.8), (-4.2, .2)]                     # ways in and out for cars, to the street; walkers have the stairs door
    for (p, q, s_) in (((-X, -Y), (X, -Y), "s"), ((X, -Y), (X, Y), "e"), ((X, Y), (-X, Y), "n"), ((-X, Y), (-X, -Y), "w")):
        r, L = repere(p, q)
        for k in range(N + 1):
            tr = []
            if k == 0 and s_ == "s": tr = [(a + X, b_ + X) for a, b_ in GX] + [(sx + .5 + X, X - .4 + X)]
            if k == 0 and s_ == "w": tr = [(Y + 1.2, Y + 2.8)]
            if k == 0 and s_ == "n": tr = [(X + 11.0, X + 14.2)]
            u = 0.
            for a, b_ in sorted(tr) + [(L, L)]: a - u > .05 and (B.boite(r, u, a, Z[k] - (.3 if k else .4), Z[k] + 1.0, -.2, .06, BE, "xXYyzZ"), B.bloc(r, u, a, Z[k] - .1, Z[k] + 1.0, -.2, .06)); u = b_
        if s_ == "s" and not B.loin: [B.boite(r, u - (.05 if B.pres else .10), u + (.05 if B.pres else .10), 1.0, zt - .3, -.02, .16, PE, "xXZ", (AZUR, BLANC, AZUR, TURQ)[i % 4]) for i, u in enumerate(np.arange(.5, L, .55 if B.pres else 1.1)) if not any(a - .1 < u - X < b_ + .1 for a, b_ in GX) and u - X < sx - .2]
        elif s_ == "s": [B.face(r, [(L * i / 26, 1.0, .1), (L * (i + 1) / 26, 1.0, .1), (L * (i + 1) / 26, zt - .3, .1), (L * i / 26, zt - .3, .1)], PE, VITRE if i % 3 else CIEL) for i in range(24)]
    if B.loin: return tour_(B, X, Y, sx, sy, zt)
    if B.pres:
        for k in range(N + 1):
            for y0, y1, xs in ((-Y + .2, -4.3, np.arange(-9.4 if k == 0 else -14.2, 11.8, 2.6)), (1.0, 4.9, np.arange(-7.8, 10.5, 2.6))): [B.boite(SOL, x - .05, x + .05, y0, y1, Z[k], Z[k] + .008, PE, "Z", BLANC) for x in xs if not (k == 0 and y0 < 0 and GX[1][0] - .1 < x < GX[1][1] + .1)]
            [quad(B, [(x, -2.0 - d, Z[k] + .008), (x + 1.2, -2.0 - d, Z[k] + .008), (x + 1.2, -1.8 - d, Z[k] + .008), (x, -1.8 - d, Z[k] + .008)], (0, 0, 1), PE, BLANC) for x in (-7., 3.) for d in (0,)]
            if k < N: [lampe(B, x, y, Z[k + 1] - .3, 1.55, 10.5) for x in (-12., -7.5, -2.5, 2.5, 7.5) for y in (-6.4, 2.4 if x > -5 else 3.4)]; [lampe(B, x, 7.0, Z[k + 1] - .3, 1.3, 8) for x in (-11.5, 12.5)]; B.dedans.append((-X, -Y, X, Y, Z[k] - .1, Z[k + 1] - .3))
            r = R((0, sy + .1, 0), (-1, 0, 0), (0, 0, 1)); texte(B, r, str(k), -13.4, Z[k] + 1.2, .8, MARINE, .03) if 0 else None
        LP += [[-12.4, -1.4, Z[0]], [6.4, -1.4, Z[0]], [11.2, 2.6, Z[1]], [-12.6, -1.4, Z[1]], [-1.2, -1.4, Z[2]], [12.6, 2.4, Z[2]], [-12.4, 2.4, zt], [3.0, -1.4, zt]]
        # the guard's box, the pay machine, the barrier, things against the walls
        q = (7.6, 11.7, -8.6, -5.4); 
        s = Salle(B, LP, -X + .25, .3, -9.6, 4.6, Z[1], 2.7, 3, None, None, murs="w"); s.mur("bac_vert", "w", devant=0.); s.fait(caisse, .95, .65, .6, "w", devant=0., dit=False, w=.9, d=.6, h=.6); s.mur("pneu", "w", devant=0., dit=False); s.mur("d_bidon", "w", devant=0., dit=False)
        s = Salle(B, LP, 11.0, -3.2, X - .25, 4.6, Z[2], 2.7, 3, None, None, murs="e"); s.mur("d_rack", "e", devant=0.); [s.fait(carton, .62, .42, .4, "e", devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(3)]; s.mur("d_fut", "e", devant=0., dit=False)
        s = Salle(B, LP, 11.0, -3.2, X - .25, 4.6, Z[0], 2.7, 3, None, None, murs="e"); s.fait(horodateur, .62, .5, 1.6, "e", devant=.4); s.mur("d_poubelle", "e", devant=0., k=.8); s.fait(extinct, .5, .3, 1.2, "e", devant=0.)
    r = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); enseigne(B, r, "parking", -2., 3.55, 8.4, 1.0, MARINE, .2)
    for a, b_ in GX: B.boite(r, a - .1, b_ + .1, 2.55, 2.95, .0, .25, PE, "xXyYZz", JAUNE); B.bloc(r, a, b_, 2.55, 2.95, 0, .25)
    tour_(B, X, Y, sx, sy, zt)
    if B.pres:
        for k in range(N): hh = H / 2; marches(B, (hs[0] + .65, hs[2] + 1.25 + .0, Z[k]), (0, 1), 2.45, hh, 1.2, SE, EN, plein=False); plancher(B, hs[0], hs[1], hs[2] + 3.7, hs[3], Z[k] + hh, .16, SE, 0, EN, 0, bords="y"); marches(B, (hs[1] - .65, hs[2] + 3.7, Z[k] + hh), (0, -1), 2.45, hh, 1.2, SE, EN, plein=False); lum(B, (hs[0] + hs[1]) / 2, hs[3] - .5, Z[k] + hh + 1.6, .9, 6); lum(B, (hs[0] + hs[1]) / 2, hs[2] + .6, Z[k] + 2.4, .9, 6)
        B.garde([(hs[0] + 1.3, hs[2] + 1.25, zt), (hs[0], hs[2] + 1.25, zt)], 1.0, JAUNE, plinthe=False)
        [B.boite(SOL, (hs[0] + hs[1]) / 2 - .05, (hs[0] + hs[1]) / 2 + .05, hs[2] + 1.25, hs[2] + 3.7, 0.0, zt + 1., EN, "xXyYZ"), B.bloc(SOL, (hs[0] + hs[1]) / 2 - .05, (hs[0] + hs[1]) / 2 + .05, hs[2] + 1.25, hs[2] + 3.7, 0, zt + 1., "xXyYZ")]
def tour_(B, X, Y, sx, sy, zt):
    """The stair tower of the car park, its big P."""
    zh = zt + 2.7; D = [(1.0, 2.1, .02, 2.2), *[(1.0, 2.1, 3. * k, 3. * k + 2.15) for k in (1, 2, 3)]]; T = [("s", sx + .75, sx + 1.95, .02, 2.25, "o")] + [("n", sx + .55, sx + 1.75, z, z + 2.15, "o") for z in ()]
    Tw = [("w", -Y + .15, -Y + 1.3, 3. * k + (.02 if k == 0 else 0), 3. * k + 2.2, "o") for k in range(4)]
    murs4(B, sx, X, -Y, sy, -.4, zh, T + Tw, .15, PE if 0 else EN, AZUR, EN, BLANC); B.boite(SOL, sx - .1, X + .1, -Y - .1, sy + .1, zh, zh + .15, SE, "xXyYzZ"); B.bloc(SOL, sx, X, -Y, sy, zh, zh + .15)
    x = (sx + X) / 2; B.boite(SOL, x - 1.1, x + 1.1, -Y - .22, -Y + .02, zt + .6, zt + 5.6, PE, FACE, MARINE); B.bloc(SOL, x - 1.1, x + 1.1, -Y - .22, -Y + .02, zt + .6, zt + 5.6)
    for r in (R((x, -Y - .22, 0), (1, 0, 0), (0, 0, 1)), R((x, -Y + .02, 0), (-1, 0, 0), (0, 0, 1))): B.face(r, [(-.7, zt + 1.4, .01), (.7, zt + 1.4, .01), (.7, zt + 5.1, .01), (-.7, zt + 5.1, .01)], PE, MARINE) if B.loin else texte(B, r, "P", 0, zt + 1.5, 3.2, BLANC, .02)
@meuble_
def horodateur(B, r): bx(B, r, (-.28, .28, -.22, .22, 0, 1.6), PE, JAUNE); B.boite(r, -.2, .2, -.225, -.22, 1.1, 1.4, PE, "y", CIEL); B.boite(r, -.2, .2, -.23, -.22, .6, .95, PE, "y", NOIR); return .28, .22, 1.6, "horodateur"
@meuble_
def extinct(B, r): bx(B, r, (-.2, .2, 0, .12, .7, 1.2), PE, TOMATE); B.tour(r.p(0, 0, .72), [(.07, 0), (.07, .36), (.02, .42)], PE, 7, TOMATE); return .2, .12, 1.2, "extincteur"
# ---------------------------------------------------------------- the cinema
def fauteuils(B, x0, x1, y, z, t=BORDEAUX, pas=.62):
    """A row of seats that looks north (the screen), its back to the south."""
    n = int((x1 - x0) / pas); B.bloc(SOL, x0, x0 + n * pas, y - .28, y + .05, z, z + .95, "xXyYZ")
    if not B.pres: return
    o = B.couche; B.couche = "meuble"; B.boite(SOL, x0, x0 + n * pas, y - .28, y - .16, z + .30, z + .95, TI, "yYZxX", t); B.boite(SOL, x0, x0 + n * pas, y - .16, y + .30, z + .30, z + .46, TI, "YZxX", t); [B.boite(SOL, x0 + i * pas - .035, x0 + i * pas + .035, y - .20, y + .28, z, z + .62, PE, "xXYZ", NOIR) for i in range(n + 1)]; B.couche = o
def salle_cine(B, x0, x1, y0, y1, z, h, rangs, ecran, t, g=0, allee_=1.3, centre=1.2):
    """Screen on the north wall, steps down the middle, flat ways along both sides."""
    if not B.pres: return
    xm = (x0 + x1) / 2; a, b_ = x0 + allee_, x1 - allee_; w = b_ - a
    for i in range(rangs):
        ya = y0 + i * 1.0; zz = z + .2 * (rangs - i); B.boite(SOL, a, b_, ya, ya + 1.0, z, zz, TI, "xXYZ", ROUGE if 0 else BORDEAUX); B.bloc(SOL, a, b_, ya, ya + 1.0, z, zz, "xXYZ"); fauteuils(B, a + .05, xm - centre / 2, ya + .34, zz, t); fauteuils(B, xm + centre / 2, b_ - .05, ya + .34, zz, t); [B.boite(SOL, xm + s_ * centre / 2 - .03, xm + s_ * centre / 2 + .03, ya + .92, ya + 1.0, zz - .06, zz - .02, LA_, "Y") for s_ in (-1, 1)]
    r = R((0, y1, 0), (1, 0, 0), (0, 0, 1)); w2 = (x1 - x0) * .36; hz = z + 1.2; B.boite(r, xm - w2 - .12, xm + w2 + .12, hz - .12, hz + w2 * .95 + .12, 0, .06, PE, "xXyYZ", NOIR); image(B, r, ecran, xm - w2, xm + w2, hz, hz + w2 * .95, .07); B.lampes.append((xm, y1 - 2.4, hz + w2 * .5, (2.6, 2.4, 2.2), 7., False))
    for s_ in (-1, 1):                                    # the curtains
        u0, u1 = sorted((xm + s_ * (w2 + .2), xm + s_ * ((x1 - x0) / 2 - .02))); n = max(2, int((u1 - u0) / .3)); [quad(B, [(u0 + (u1 - u0) * i / n, y1 - (.12 if i % 2 else .3), z), (u0 + (u1 - u0) * (i + 1) / n, y1 - (.3 if i % 2 else .12), z), (u0 + (u1 - u0) * (i + 1) / n, y1 - (.3 if i % 2 else .12), z + h - .4), (u0 + (u1 - u0) * i / n, y1 - (.12 if i % 2 else .3), z + h - .4)], (0, -1, 0), TI, TOMATE) for i in range(n)]
    for x, d in ((x0, 1), (x1, -1)):
        r = R((x, 0, 0), (0, d, 0), (0, 0, 1)); [B.nappe(r, *sorted((d * (y0 + .02), d * (y1 - .4))), z, z + 2.4, TI, BORDEAUX if 0 else MARINE, "plat", [(*sorted((d * (f[1] - f[6] / 2 - .06), d * (f[1] + f[6] / 2 + .06))), f[2] - .1, f[3] + .06) for f in FEN if abs(f[0] - x) < .36 and abs(f[5]) > .7], rangs=(z,), pas=3., dz=.012)]
        for i in range(3): y = y0 + 1.6 + i * (y1 - y0 - 3.) / 2; p = r.p(d * y, z + 2.7, .16); B.lampes.append((*p, (1.7, 1.35, .95), 6.5, False)); B.boite(r, d * y - .14, d * y + .14, z + 2.55, z + 2.95, 0, .12, LA_, "xXyYZ")
    B.dedans.append((x0, y0, x1, y1, z - .1, z + h)); ny = 3; [lampe(B, x0 + (x1 - x0) * (i + .5) / 2, y0 + (y1 - y0) * (k + .5) / ny, z + h, 1.2, 9) for i in range(2) for k in range(ny)]
def cinema(B):
    global LC
    LEGER[0] = True; X0, X1, Y0, Y1 = -12.8, 11.5, -8.8, 8.8; z, z1, zt = .15, 5.4, 9.4; xs = 3.7; yh = -3.2; B.sol_ext = 0.; P = dict(tc=LAITON, tp=TOMATE)
    if B.pres: LC.clear(); NIVEAUX.update([z, z1, zt])
    T = [("s", x - 1.1, x + 1.1, z, 3.0, "q", dict(tc=LAITON, cote=1 if x < -3 else -1)) for x in (-6.4, -3.6, 3.6)] + [("s", -.9, 1.9, .6, 3.0, "v", dict(tc=LAITON)), ("w", 6.2, 7.4, z, 2.4, "p", dict(P, ouvre=100)), ("e", 6.2, 7.4, z, 2.4, "p", dict(P, ouvre=100)), ("w", -7.0, -5.2, 1.0, 2.9, "f", dict(tc=LAITON)), ("e", -5.8, -4.7, z1, z1 + 2.2, "p", dict(P, ouvre=100))] + [("s", x - .8, x + .8, 6.4, 8.2, "f", dict(tc=LAITON)) for x in (-10.4, -8.0, 7.2, 9.6)]
    murs4(B, X0, X1, Y0, Y1, -.6, zt + 1.05, T, .3, EN, CREME, EN, 0); soubassement(B, X0, X1, Y0, Y1, T, .6, PI); seuils(B, [t for t in T if t[3] < 1], X0, X1, Y0, Y1, z); f = R((0, Y0, 0), (1, 0, 0), (0, 0, 1))
    [B.boite(R((*p, 0), d, (0, 0, 1)), 0, l, zt + 1.05, zt + 1.15, -.35, .06, SE, "xXyYzZ") for p, d, l in (((X0, Y0), (1, 0, 0), X1 - X0), ((X1, Y0), (0, 1, 0), Y1 - Y0), ((X1, Y1), (-1, 0, 0), X1 - X0), ((X0, Y1), (0, -1, 0), Y1 - Y0))]
    # the front: canopy with bulbs, sign, posters, painted fins
    B.boite(SOL, -8.2, 5.8, Y0 - 1.9, Y0, 3.25, 3.95, PE, FACE, TOMATE); B.bloc(SOL, -8.2, 5.8, Y0 - 1.9, Y0, 3.25, 3.95); g = f.a(0, 0, 1.9); enseigne(B, g, "cinema", -1.2, 3.6, 5.2, .56, TOMATE, .05)
    if B.pres: [B.boite(g, x - .06, x + .06, y, y + .1, 0, .05, LA_, "xXyYZ") for x in np.arange(-8., 5.8, .5) for y in (3.3, 3.82) if not -3.9 < x < 1.5]; [B.boite(SOL, x - .25, x + .25, Y0 - 1.2, Y0 - .7, 3.23, 3.25, LA_, "z") for x in (-6.4, -3.6, .5, 3.6)]; [B.lampes.append((x, Y0 - .95, 3.1, (1.8, 1.4, .9), 6., False)) for x in (-6.4, -1.4, 3.6)]
    [cadre(B, f, k, x, 1.75, 1.15, 1.7, LAITON) for k, x in (("film0", -11.6), ("film1", -10.2), ("film2", -8.7), ("film4", 5.6), ("film3", 7.6), ("film5", 9.4))]
    B.pres or [image(B, f, k, x - .55, x + .55, .92, 2.58, .03) for k, x in (("film0", -11.6), ("film1", -10.2), ("film2", -8.7), ("film4", 5.6), ("film3", 7.6), ("film5", 9.4))]
    for i, x in enumerate((-6.0, -4.4, -2.8, -1.2, .4, 2.0, 3.6)): B.boite(f, x - .22, x + .22, 3.95, zt + (1.4, 2.0, 2.7, 3.3, 2.7, 2.0, 1.4)[i], 0, .35, EN, "xXYZ", (TURQ, CREME)[i % 2]); B.boite(f, x - .22, x + .22, zt + 1.0, zt + (1.4, 2.0, 2.7, 3.3, 2.7, 2.0, 1.4)[i], -.3, 0, EN, "xXYz", (TURQ, CREME)[i % 2])
    B.bloc(f, -6.3, 3.9, zt, zt + 1.6, -.3, .35)
    # the neon on the roof
    y = Y0 + 1.6; zn = zt + 2.4; [(B.barre((x, y, zt), (x, y, zt + 6.0), (0, 1, 0), .12, .12, PE, SOMBRE, False), B.loin or B.barre((x, y, zt + 4.), (x, y + 1.8, zt), (1, 0, 0), .08, .08, PE, SOMBRE, False), B.bloc(SOL, x - .07, x + .07, y - .07, y + .07, zt, zt + 6., "xXyY")) for x in (-6., -1.2, 3.6)]; [B.barre((-6.2, y, h_), (3.8, y, h_), (0, 0, 1), .08, .10, PE, SOMBRE, False) for h_ in (zn, zt + 5.9)]; r = R((0, y - .08, 0), (1, 0, 0), (0, 0, 1))
    if B.loin: B.face(r, [(-5.4, zn + .8, 0), (3.0, zn + .8, 0), (3.0, zn + 2.6, 0), (-5.4, zn + 2.6, 0)], PE, TOMATE)
    else: B.boite(r, -6.1, 3.7, zn + .3, zn + 3.2, -.04, .0, PE, "xXyYzZ", MARINE); B.bloc(r, -6.1, 3.7, zn + .3, zn + 3.2, -.05, .02); texte(B, r, "LE LUMIN", -1.2, zn + .95, 1.55, TOMATE, .03, gras=1.3); texte(B, r, "LE LUMIN", -1.2, zn + .95, 1.55, PAILLE, .05, gras=.5) if B.pres else None; B.lampes.append((-1.2, y - 1.4, zn + 1.8, (2.2, .7, .4), 6., False))
    xo = X1 + .68; B.escalier((xo, 2.6, 0.), (0, -1), 7.0, z1, 1.15, SOMBRE, SOMBRE, marche=.2, gardes=(1, 1)); plancher(B, X1, X1 + 1.3, -6.0, -4.4, z1, .08, LM, mb=PE, tb=SOMBRE); B.garde([(X1 + 1.26, -4.4, z1), (X1 + 1.26, -5.96, z1), (X1 + .02, -5.96, z1)], 1.05, SOMBRE, plinthe=False); plancher(B, X1, X1 + 1.3, -4.4, -3.4, z1, .08, LM, mb=PE, tb=SOMBRE) if 0 else None; [(B.barre((X1 + 1.2, y_, 0), (X1 + 1.2, y_, z1), (1, 0, 0), .1, .1, PE, SOMBRE, False), B.bloc(SOL, X1 + 1.14, X1 + 1.26, y_ - .06, y_ + .06, 0, z1, "xXyY")) for y_ in (-5.9,)]
    xa, xb, ya, yb = X0 + .3, X1 - .3, Y0 + .3, Y1 - .3
    HR_ = (-11.0, -6.7, -4.7, -3.4)                      # the hole of the stair to the roof
    plancher(B, xa, xb, ya, yb, zt, .25, "ind_dalle", 0, EN, 0, trous=[HR_], bords="", pas=3.)
    # the head of the stair on the roof
    murs4(B, -12.4, -5.4, -4.95, -3.15, zt, zt + 2.35, [("e", -4.6, -3.5, zt, zt + 2.1, "p", dict(P, ouvre=100))], .15, EN, CREME, EN, 0); B.boite(SOL, -12.5, -5.3, -5.05, -3.05, zt + 2.35, zt + 2.5, SE, FACE); B.bloc(SOL, -12.5, -5.3, -5.05, -3.05, zt + 2.35, zt + 2.5); climatiseur(B, 5.6, 4.4, zt, 1.4, .9, 1.2); climatiseur(B, -3.4, 5.6, zt, 1.4, .9, 1.2); caisse(B, 9.8, -2.2, zt, 0, 1.1, .8, .8)
    if not B.pres: return
    B.dedans.append((xa, ya, xb, yb, 0, zt - .2)); plancher(B, xa, xb, ya, yb, z, .1, SE, 0, EN, 0, bords="", pas=3.); H1 = (5.2, 11.75 - .55, yh - 1.45, yh - .15); plancher(B, xa, xb, ya, yh, z1, .25, PL, 0, EN, 0, trous=[(3.55, 9.7, yh - 1.4, yh - .12)], bords="Y", pas=2.4)
    # walls: hall | screens, screen 1 | screen 2, upper storey
    cloison(B, "y", yh, xa, xb, z, zt - .25, [], .25) if 0 else None
    w = mur(B, (xa, yh), (xb, yh), z, zt - .25, .25, EN, EN, CREME, 0, [(.55, 1.75, z, z + 2.3), (xs - 1.7 - xa, xs - .5 - xa, z, z + 2.3), (xs + .55 - xa, xs + 1.75 - xa, z, z + 2.3), *[(v - xa - .35, v - xa + .35, z1 + 1.05, z1 + 1.5) for v in (-5.6, -3.4)]]); TW = [(.55, 1.75, z, z + 2.3), (xs - 1.7 - xa, xs - .5 - xa, z, z + 2.3), (xs + .55 - xa, xs + 1.75 - xa, z, z + 2.3)]; retient(w, TW); [(B.cadre(w, *t, .09, .03, PE, LAITON), B.boite(w, (t[0] + t[1]) / 2 - .5, (t[0] + t[1]) / 2 + .5, t[3] + .16, t[3] + .5, 0, .05, PE, "xXyYZ", MARINE), texte(B, w, n_, (t[0] + t[1]) / 2, t[3] + .24, .18, PAILLE, .055)) for t, n_ in zip(TW, ("SALLE 1", "SALLE 1", "SALLE 2"))]
    mur(B, (xs, yh + .25), (xs, yb), z, zt - .25, .2, EN, EN, 0, 0)
    salle_cine(B, xa, xs - .2, yh + .25, yb, z, zt - .4 - z, 7, "tableau3", BORDEAUX, 1); salle_cine(B, xs, xb, yh + .25, yb, z, zt - .4 - z, 6, "tableau6", MARINE, 2, 1.35, 1.1)
    # hall
    marches(B, (10.15, yh - .76, z), (-1, 0), 6.6, z1 - z, 1.25, SE, EN, plein=False); B.boite(SOL, 7.45, 7.55, yh - 1.38, yh, z, 1.95, EN, "xX", CREME); B.bloc(SOL, 7.45, 7.55, yh - 1.38, yh, z, 1.95); [quad(B, [(10.15, y_, z), (7.45, y_, z), (7.45, y_, 1.95), (10.15, y_, z + .02)], (0, d_, 0), EN, CREME, bute=True) for y_, d_ in ((yh - 1.385, -1),)]; B.garde([(11.9, yh - 1.42, z + .1), (5.0, yh - 1.42, z1)], 1., LAITON, pas=1.8, plinthe=False) if 0 else B.garde([(10.1, yh - 1.36, z + .05), (3.6, yh - 1.36, z1)], 1., SOMBRE, pas=1.8, plinthe=False)
    s = Salle(B, LC, xa, ya, xb, yh, z, 4.95, 4, None, LAITON, pris=[(7.4, yh - 1.5, 10.3, yh)]); s.papier(CREME, TI, 1.3, tb=TOMATE); [lustre2(B, x, -6., 4.4) for x in (-9., -3., 3., 8.4)]
    s.fait(comptoir, 3.3, .7, 1.1, "n", -5.0, devant=1.1, L=3.2, t=TOMATE); s.fait(popcorn, .82, .7, 1.7, "nw", devant=.6, dit=False); s.fait(comptoir, 2.3, .7, 1.1, "nw", devant=.9, dit=False, L=2.2, t=MARINE); s.fait(gd, .95, .8, 1.9, "nwse", devant=.5, dit=False); s.mur("d_banc", "se", devant=.5, dit=False); s.mur("d_banc", "se", devant=.5, dit=False); plante_(s, 3); s.cadres("film2", "film5", "film0", cotes="nwe", w=1.0, h=1.5, z=1.5); s.tapis(4, -9., -6.2, 90, 1.1); s.tapis(4, 3.2, -6.4, 90, 1.1); s.butin(3)
    # upper storey: office, projection room
    mz = 8.9 - z1 + .2; etage(B, LC, z1, mz, [("x", -6.4, ya, yh, [-6.6]), ("x", 2.4, ya, yh, [-6.6])], [(xa, ya, -6.5, -4.9, V(m_bureau, 0), dict(murs="swe")), (-6.4, ya, 2.3, yh, cabine)], tc=LAITON, g=6)
    marches(B, (-11.5, -4.05, z1), (1, 0), 4.8, zt - z1, 1.1, SE, EN, plein=True, z0=z1); s = Salle(B, LC, 2.4, ya, xb, yh - 1.5, z1, mz, 3, 1.1, LAITON, murs="sew"); m_palier(s, 2); s.fait(caisse, .95, .65, .6, devant=.2, dit=False, w=.9, d=.6, h=.6); B.garde([(3.6, yh - 1.42, z1), (9.74, yh - 1.42, z1), (9.74, yh - .1, z1)], 1.05, SOMBRE); s.butin(1); LC += [[1.6, 3.0, zt], [9.4, 7.0, zt], [-11.6, 6.6, z], [-4.8, 7.0, z], [10.4, 6.8, z]]
def gd(B, *a, **k): import gare; gare.distributeur(B, *a, **k)
def lustre2(B, x, y, z): B.lampes.append((x, y, z - .3, (2.4, 2.0, 1.4), 9., False)); B.pres and (B.tour((x, y, z), [(.5, 0), (.5, .12), (.3, .3), (0, .32)], PE, 12, LAITON), B.tour((x, y, z), [(0, -.12), (.36, -.04), (.48, 0)], LA_, 12), B.tube([(x, y, z + .3), (x, y, z + .75)], .02, PE, 4, LAITON))
@meuble_
def popcorn(B, r): bx(B, r, (-.4, .4, -.32, .32, .0, .85), PE, TOMATE); B.boite(r, -.36, .36, -.28, .28, .85, 1.45, VE, "xXyY"); B.boite(r, -.35, .35, -.27, .27, .86, 1.12, PE, "xXyYZ", PAILLE); bx(B, r, (-.42, .42, -.34, .34, 1.45, 1.7), PE, TOMATE); return .42, .34, 1.7, "machine a mais"
@meuble_
def projecteur(B, r): bx(B, r, (-.35, .35, -.3, .3, 0, .9), PE, GRIS); bx(B, r, (-.28, .28, -.35, .35, .9, 1.35), PE, SOMBRE); B.tube([r.p(0, .35, 1.12), r.p(0, .62, 1.12)], .09, PE, 8, NOIR); [B.tube([r.p(-.12, u, 1.62), r.p(.12, u, 1.62)], .26, PE, 10, GRIS, bouts=True) for u in (-.25, .28)]; return .35, .6, 1.4, "projecteur"
def cabine(s):
    s.papier(AMANDE); [s.fait(projecteur, .75, 1.3, 1.5, "n", v, devant=.5, dit=False) for v in (-5.6, -3.4)]; s.fait(bobines, 1.9, .5, 1.9, devant=.6, dit=False); s.fait(bobines, 1.9, .5, 1.9, devant=.6, dit=False); m = s.fait(bureau, 1.42, .72, .75, devant=.8, fenetre=True, L=1.4, t=GRIS); s.mur("d_divan", devant=.5, dit=False); s.mur("d_etagere_a", devant=.2, dit=False); s.mur("d_caisse_b", devant=0., dit=False); s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4); s.cadres("film1", "film3", w=.9, h=1.35, z=1.2); s.tapis(2); plante_(s); s.butin(2)
@meuble_
def bobines(B, r): bx(B, r, (-.9, .9, .15, .2, 0, 1.85), PE, GRIS); [bx(B, r, (-.9, .9, -.2, .2, z_, z_ + .04), PE, GRIS, "xXyzZ") for z_ in (.1, .7, 1.3, 1.85)]; [B.tube([r.p(-.7 + i * .35, -.16, z_ + .30), r.p(-.7 + i * .35, .12, z_ + .30)], .24, PE, 9, (LAITON, SOMBRE, GRIS)[(i + k) % 3], bouts=True) for k, z_ in enumerate((.1, .7, 1.3)) for i in range(5)]; return .9, .2, 1.9, "bobines de film"
PIECES = {"immeuble_garage": dict(vieux="immeuble", f=garage, pied=(-15., -9., 15., 9.), butin=LP, plus=dict(marge=3., rampes=[[-8.7, 5.2, 10.3, 8.6, 3.0 * k, 3.0 * k + 3.0] for k in range(3)], a_poser=[["voiture", -6.8, -6.5, 0, 0], ["break_bleu", 3.6, 2.9, 0, 180], ["camionnette", -1.3, 2.9, 3, 180], ["voiture", 6.2, -6.5, 3, 0], ["auto_calee", 9., 2.9, 6, 180], ["voiture", -9.0, -6.5, 6, 0], ["buggy", -6.4, -6.5, 9, 0]])), "immeuble_cinema": dict(vieux="immeuble", f=cinema, pied=(-13., -9.2, 13., 9.), butin=LC, plus=dict(marge=3.))}
