"""The playground: « square des Mésanges », kept (a) and wrecked (b). 15 x 12 m, the gate to the south."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from meubles import *
X0, X1, Y0, Y1 = -7.4, 7.4, -5.9, 5.9; Z = .05
def sol(b, casse):
    w, h = X1 - X0, Y1 - Y0; r = b.r
    def usure(u, v): x, y = X0 + u * w, Y0 + v * h; e = min(x - X0, X1 - x, y - Y0, Y1 - y); p = max(0, 1 - e / 1.0) * .75; p = max(p, .85 * math.exp(-((x - 4.6) ** 2 + (y - 2.4) ** 2) / .5), .8 * math.exp(-((x - 3.0) ** 2 + (y - 2.4) ** 2) / .5), .7 * math.exp(-((x + .55) ** 2 + (y + 1.9) ** 2) / .4), .75 * math.exp(-((x - 2.2) ** 2 + (y + 5.2) ** 2) / 1.1)); return min(1, p + .22 + (.35 if casse else 0) * (.5 + .5 * math.sin(x * 1.3 + y)))
    def f(u, v): x, y = X0 + u * w, Y0 + v * h; e = min(x - X0, X1 - x, y - Y0, Y1 - y); z = Z - .05 * max(0, 1 - e / .5) ** 2 + .008 * math.sin(x * 2.1) * math.sin(y * 1.7); c = math.hypot(x + 1.0, y - 1.2); return (x, y, z + ((.26 * math.exp(-((c - 1.62) / .42) ** 2) - .030 * max(0, 1 - (c / 1.2) ** 2)) if casse else 0))
    trou = lambda x, y: casse and math.hypot(x + 1.0, y - 1.2) < 1.45
    b.nappe(f, 46, 38, "dec_souple", us=usure, sa=.55, t=GRISF, uv=lambda u, v: (u * w / 2, -v * h / 2))
    if casse:                                                    # the hole of a shell: earth, torn rubber round it
        def g(u, v): a, q = u * 2 * math.pi, v * 1.62; x, y = -1.0 + q * math.cos(-a), 1.2 + q * math.sin(-a); return (x, y, Z - .022 + .30 * math.exp(-((q - 1.62) / .46) ** 2) + .030 * math.sin(a * 5) * v + .020 * math.sin(a * 11 + q * 6) * v)
        b.nappe(g, 30, 7, "dec_terre", us=.45, uv=lambda u, v: ((-1 + v * 1.62 * math.cos(u * 6.283)) / 2, (v * 1.62 * math.sin(u * 6.283)) / 2))
        for i in range(12):
            a = i * .5236 + r.uniform(-.2, .2); q = 1.62 + r.uniform(-.1, .12)
            with b(T(-1 + q * math.cos(a), 1.2 + q * math.sin(a), Z + .30), Rz(math.degrees(a)), Ry(-r.uniform(18, 52))): b.box(-.16, .20, -.26, .26, 0, .035, "dec_souple", .006, t=GRISF, us=.5, sa=.5)
        for i in range(26): a = r.random() * 6.28; q = 1.7 + r.random() * 1.6; cailloux(b, [(-1 + q * math.cos(a), 1.2 + q * math.sin(a), Z + .03, r.uniform(.03, .11))], "dec_terre")
    # islands of colour round the games
    for cx, cy, rx, ry, t in ((3.8, 2.4, 3.0, 2.2, TURQ), (-3.9, -.6, 1.75, 1.7, ORANGE), (-.2, -2.6, 2.9, 1.35, JAUNE)):
        if casse and cx == 3.8: rx -= .1
        n = 28; P = [(cx + rx * math.cos(a) * (1 + .06 * math.sin(3 * a + cx)), cy + ry * math.sin(a) * (1 + .08 * math.cos(2 * a + cy))) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]]; C = [(cx + (x - cx) * k, cy + (y - cy) * k, Z + .012 + .008 * math.sin((cx + (x - cx) * k) * 2.1) * math.sin((cy + (y - cy) * k) * 1.7)) for k in (0.05, .55, 1) for x, y in P]
        ok = lambda t_: not any(casse and math.hypot(C[i][0] + 1.0, C[i][1] - 1.2) < 2.3 for i in t_); X = [q for j in range(2) for i in range(n) for q in ((j * n + i, j * n + n + i, j * n + n + (i + 1) % n), (j * n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n))] + [(0, i, i + 1) for i in range(1, n - 1)]; X = [q for q in X if ok(q)]; b.tri("dec_souple", C, (0, 0, 1), [(p[0] / 2, -p[1] / 2) for p in C], X, t, [min(1, usure((p[0] - X0) / w, (p[1] - Y0) / h) * .9 + (.25 if i >= 2 * n else 0)) for i, p in enumerate(C)], .5)
    # kerb of concrete, 1 m stones
    for ax, c, a, e in ((0, Y0, X0, X1), (0, Y1, X0, X1), (1, X0, Y0, Y1), (1, X1, Y0, Y1)):
        n = int(round(e - a)); L = (e - a) / n
        for i in range(n):
            if ax == 0 and c == Y0 and 1.4 < a + (i + .5) * L < 3.0: dz = -.055
            else: dz = r.uniform(-.008, .008)
            p, q = a + i * L + .004, a + (i + 1) * L - .004; B_ = (p, q, c - .06, c + .06) if ax == 0 else (c - .06, c + .06, p, q); b.box(*B_, -.8, Z + .05 + dz, "kit_pierre_seuil", .012, us=.35, sa=.3, t=0)
    b.bute([(X0, Y0, Z + .02), (X1, Y0, Z + .02), (X1, Y1, Z + .02), (X0, Y1, Z + .02)]) if not casse else creux_col(b)
    b.bloc(X0 - .06, X1 + .06, Y0 - .06, Y1 + .06, -.8, Z + .02, "xXyY")
    herbes(b, [(X0 + .10 + r.random() * .1 if s < 1 else X1 - .1 if s < 2 else r.uniform(X0, X1), r.uniform(Y0, Y1) if s < 2 else Y0 + .12 if s < 3 else Y1 - .12, Z - .03, r.uniform(.35, .8), "herbe" if r.random() < .7 else "pissenlit") for s in [r.random() * 4 for _ in range(46 if not casse else 80)] if not 0 < 0][: 46 if not casse else 80])
def creux_col(b):
    """The rim of the hole: a gentle bump all round, one runs over it."""
    n = 10; C = lambda r, z: [(-1 + r * math.cos(a), 1.2 + r * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]]; R0, R1, R2 = C(2.5, Z + .02), C(1.62, Z + .27), C(.75, Z)
    for i in range(n): j = (i + 1) % n; b.bute([R1[i], R0[i], R0[j], R1[j]]); b.bute([R2[i], R1[i], R1[j], R2[j]])
    b.bute([(X0, Y0, Z + .02), (X1, Y0, Z + .02), (X1, Y1, Z + .02), (X0, Y1, Z + .02)])
def doux(P, n=1):
    for _ in range(n): P = [q for i in range(len(P)) for a, b_ in [(P[i], P[(i + 1) % len(P)])] for q in ((a[0] * .75 + b_[0] * .25, a[1] * .75 + b_[1] * .25), (a[0] * .25 + b_[0] * .75, a[1] * .25 + b_[1] * .75))]
    return P
def cloture(b, casse):
    """1 m high, green bars; the gate to the south at x 1.45 to 2.95, a hole in the north."""
    r = b.r; g = [((X0, Y0), (1.45, Y0)), ((2.95, Y0), (X1, Y0)), ((X1, Y0), (X1, Y1)), ((X1, Y1), (X0, Y1)), ((X0, Y1), (X0, Y0))]
    for (x0, y0), (x1, y1) in g:
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / 1.98)); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for i in range(n):
            with b(T(x0, y0), Rz(a), T(i * L / n, 0, 0)):
                w = L / n; k = r.random(); couche = casse and k < .30; manque = casse and .30 < k < .42; penche = r.uniform(4, 16) * r.choice((-1, 1)) if casse and not couche else r.uniform(-1, 1)
                b.box(-.03, .03, -.03, .03, 0, 1.06, "dec_peint", .006, t=VERT, us=.35); b.tour([(.036, 1.06), (.036, 1.075), (0, 1.10)], "dec_peint", 8, t=VERT)
                if manque: continue
                if y0 == y1 == Y1 and (i == 2): continue             # the second way in
                with b(T(0, 0, .12), Rx(-84 if couche else penche)):
                    for z in (0, .80): b.box(.035, w - .035, -.018, .018, z - .012, z + .012, "dec_peint", .003, t=VERT, us=.4 if not casse else .6)
                    m = int((w - .1) / .112); pas = 5 if b.loin else 1
                    for j in range(1, m + 1, pas):
                        x = .05 + (w - .1) * j / (m + 1); d = r.uniform(-.06, .06) if casse and r.random() < .3 else 0
                        if casse and r.random() < .12: continue
                        b.quad("dec_peint", (x - .008, -.008, 0), (x + .008, -.008, 0), (x + .008 + d, -.008, .86), (x - .008 + d, -.008, .86), t=VERT, us=.45); b.quad("dec_peint", (x + .008, .008, 0), (x - .008, .008, 0), (x - .008 + d, .008, .86), (x + .008 + d, .008, .86), t=VERT, us=.45); b.quad("dec_peint", (x + .008, -.008, 0), (x + .008, .008, 0), (x + .008 + d, .008, .86), (x + .008 + d, -.008, .86), t=VERT, us=.45); b.quad("dec_peint", (x - .008, .008, 0), (x - .008, -.008, 0), (x - .008 + d, -.008, .86), (x - .008 + d, .008, .86), t=VERT, us=.45)
                if not couche: b.bloc(0, w, -.03, .03, 0, 1.0)
    for x in (1.45, 2.95): b.box(x - .045, x + .045, Y0 - .045, Y0 + .045, 0, 1.30, "dec_peint", .008, t=ORANGE, us=.3, col=True); b(T(x, Y0, 1.30)).__enter__(); b.boule(.055, "dec_peint", 10, t=ORANGE); b.__exit__()
    with b(T(1.50, Y0, 0), Rz(76 if not casse else 118), *([Rx(0)] if not casse else [Ry(9)])):   # the little gate, open inwards
        for z in (.14, .92): b.box(0, 1.36, -.018, .018, z - .014, z + .014, "dec_peint", .003, t=ORANGE, us=.4)
        for x in (0.014, 1.346): b.box(x - .016, x + .016, -.018, .018, .10, 1.0, "dec_peint", .003, t=ORANGE, us=.4)
        for j in range(1, 11, 1 if not b.loin else 4): b.box(j * .124 - .007, j * .124 + .007, -.007, .007, .14, .92, "dec_peint", t=ORANGE, us=.4)
        b.prisme(rond(.50, .40, .92, .70, .05), .012, "dec_peint", t=JAUNE, us=.2); b.bloc(0, 1.36, -.02, .02, .1, 1.0) if casse else None
def balancoire(b, M, casse=0):
    """Two swings; the seats hang from (-.75, 0, 2.27) and (.75, 0, 2.27) and are other objects, they move."""
    with b(M):
        b.tube([(-1.75, 0, 2.35), (1.75, 0, 2.35)], .052, "dec_peint", 14, t=ORANGE, us=.22, col=True); [b.tour([(0, 0), (0, 0)], "dec_lisse") for _ in ()]
        for e in (-1, 1):
            for f in (-1, 1): p, q = np.array((e * 1.68, 0, 2.33)), np.array((e * 1.95, f * 1.05, -.1)); b.tube([p, q], .042, "dec_peint", 12, t=GRISF, us=.3, col=True); k = p + (q - p) * .955; b(T(k[0], k[1], Z - .02)).__enter__(); b.tour([(.085, 0), (.085, .012), (.055, .03), (.05, .05)], "dec_lisse", 12, t=GALVA, us=.4); b.__exit__()
            z = .95; k = (2.33 - z) / 2.43; b.tube([(e * (1.68 + .27 * k), -1.05 * k, z), (e * (1.68 + .27 * k), 1.05 * k, z)], .026, "dec_peint", 8, t=GRISF, us=.3); b(T(e * 1.68, 0, 2.35)).__enter__(); b.boule(.085, "dec_peint", 12, 6, t=ORANGE, us=.3); b.__exit__()
        for x in (-1.0, -.5, .5, 1.0): b(T(x, 0, 2.35), Ry(90)).__enter__(); b.tour([(.052, -.03), (.062, -.03), (.062, .03), (.052, .03)], "dec_lisse", 12, t=GALVA, us=.3); b.__exit__(); b.tube([(x, 0, 2.29), (x, 0, 2.27)], .012, "dec_lisse", 6, t=ACIERM)
def siege(b, casse=0):
    """Origin at the hinge: the seat hangs at -1.82."""
    for x in (-.25, .25):
        if casse and x > 0: chaine(b, (x, 0, 0), (x + .03, .02, -.92)); continue
        chaine(b, (x, 0, 0), (x * .9, 0, -1.76))
    with b(T(0, 0, -1.82), *([Ry(68), T(.16, 0, -.12)] if casse else [])): b.nappe(lambda u, v: ((u - .5) * .50, (v - .5) * .19, .055 * (2 * u - 1) ** 2 + .012), 10, 3, "dec_lisse", t=GOMME, us=.4); b.nappe(lambda u, v: ((.5 - u) * .50, (v - .5) * .19, .055 * (2 * u - 1) ** 2 - .012), 10, 3, "dec_lisse", t=GOMME); [b.quad("dec_lisse", (-.25, f * .095, .043), (.25, f * .095, .043), (.25, f * .095, .067), (-.25, f * .095, .067), two=True, t=GOMME) for f in (-1, 1)]; [b.box(x - .02, x + .02, -.05, .05, .045, .078, "dec_lisse", .004, t=GALVA, us=.4) for x in (-.232, .232)]
def tour_jeu(b, M, casse=0):
    """A tower with its roof, a steel slide, a net to climb, a wall with holds."""
    with b(M):
        s = .62; zp = 1.45
        for x in (-s, s):
            for y in (-s, s): b.box(x - .048, x + .048, y - .048, y + .048, -.1, 2.95 if not (casse and x > 0 and y > 0) else 1.75, "dec_poutre", .010, fil=2, us=.25, sa=.3, col=True); b.box(x - .056, x + .056, y - .056, y + .056, Z - .04, .16, "dec_lisse", .005, t=GALVA, us=.5)
        for i in range(9): y = -s + .02 + (2 * s - .04) * i / 8; b.box(-s - .02, s + .02, y - .066, y + .066, zp - .035, zp, "dec_planches", .006, us=.4, sa=.4) if not (casse and i in (6, 7)) else None
        [b.box(-s, s, y - .03, y + .03, zp - .15, zp - .035, "dec_poutre", .006) for y in (-s + .05, s - .05)]; b.bloc(-s, s, -s, s, zp - .12, zp)
        # roof: two leaves of coloured board
        for e in (-1, 1):
            if casse and e > 0:
                with b(T(1.35, 1.25, Z + .02), Rz(28), Ry(8), Rx(90)): b.prisme(rond(-.85, 0, .85, 1.02, .10), .022, "dec_peint", .004, t=TURQ, us=.55); continue
            with b(T(0, 0, 3.32), Rx(e * 38 if e > 0 else -38), T(0, 0, 0)): b(Rx(0)).__enter__(); y0, y1 = (0, 1.05) if e < 0 else (-1.05, 0); b.box(-.88, .88, y0, y1, 0, .024, "dec_peint", .008, t=TURQ, us=.18, sa=.45); b.__exit__()
        [b.poly("dec_peint", [(x, -.74, 2.76), (x, .74, 2.76), (x, 0, 3.30)][::1 if x > 0 else -1], two=True, t=JAUNE, us=.15) for x in (-.70, .70)]; b.bloc(-.88, .88, -.82, .82, 2.72, 3.3) if not casse else b.bloc(-.88, .88, -.82, 0, 2.72, 3.3)
        # north side: a board with portholes; south: the net; west: the wall; east: the slide
        def planche(P, trous, t, ep=.022, **k):
            b.prisme(P, ep, "dec_peint", .004, t=t, us=.18, sa=.35)
            for x, z, r in trous: b(T(x, -.002, z), Rx(90)).__enter__(); b.tour([(r * .72, 0), (r * .74, .010), (r, .010), (r * 1.02, 0)], "dec_peint", 18, t=NOIR); b.tour([(0, .002), (r * .73, .002)], "dec_lisse", 16, t=CIEL, us=0); b.__exit__()
        with b(T(0, s + .035, zp + .08), Rz(180)): planche(rond(-.56, 0, .56, .78, .12), [(-.24, .42, .13), (.24, .42, .13)], ORANGE)
        b.bloc(-s, s, s + .01, s + .06, zp, zp + .86)
        with b(T(0, s + .035, .12), Rz(180)): planche(rond(-.56, 0, .56, 1.15, .06), [], JAUNE); [b.box(-.5, .5, -.010, 0, z, z + .012, "dec_peint", t=NOIR) for z in (.35, .62, .89)]
        b.bloc(-s, s, s + .01, s + .06, 0, 1.3)
        with b(T(-s - .05, 0, 0), Rz(-90)):                      # wall with holds
            with b(T(0, -.42, .02), Rx(-16)): b.box(-.54, .54, 0, .03, 0, 1.52, "dec_planches", .005, fil=0, us=.3, sa=.4); [(b(T(x, -.004, z), Rz(k * 40)).__enter__(), b.boule(.055, "dec_lisse", 8, 4, t=t_, us=.3), b.__exit__()) for k, (x, z, t_) in enumerate(((-.3, .25, ROUGE), (.2, .35, JAUNE), (-.1, .60, BLEU), (.33, .72, ROUGE), (-.34, .90, JAUNE), (.05, 1.02, HERBE), (.30, 1.22, BLEU), (-.20, 1.30, ROUGE)))]
            b.bute([(-.54, -.42, 0), (.54, -.42, 0), (.54, 0, zp), (-.54, 0, zp)])
            for x in (-.50, .50): b.tube(cintre([(x, .05, zp), (x, .05, zp + .85), (x, .05 + .3, zp + .95)], .1), .017, "dec_lisse", 8, t=GALVA)
        with b(T(0, -s - .02, 0)):                               # the net
            pied = -.80; R = [(x, pied, Z) for x in np.linspace(-.55, .55, 5)]; H = [(x, 0, zp - .05) for x in np.linspace(-.55, .55, 5)]
            for i, (p, q) in enumerate(zip(R, H)):
                if casse and i in (1, 2): corde(b, [q, (q[0] + .05, -.10, .9), (q[0] - .1, -.22, .35), (q[0] - .15, -.5, Z + .02)], .010, ROUGE); continue
                corde(b, [p, q], .010, ROUGE)
            for k in range(1, 7):
                t_ = k / 7; y, z = pied * (1 - t_), Z + (zp - .05 - Z) * t_
                if casse and k in (2, 3): continue
                corde(b, [(-.55, y, z), (0, y, z - .012), (.55, y, z)], .010, ROUGE); [(b(T(x, y, z)).__enter__(), b.boule(.018, "dec_lisse", 6, 4, t=PNOIR), b.__exit__()) for x in np.linspace(-.55, .55, 5) if not b.loin]
            b.tube([(-.62, pied, Z), (.62, pied, Z)], .03, "dec_lisse", 8, t=GALVA); b.bute([(-.55, pied, Z), (.55, pied, Z), (.55, 0, zp), (-.55, 0, zp)])
        # the slide goes out to the east
        A = cintre([(s, 0, zp + .01), (s + .30, 0, zp + .005), (s + 2.05, 0, .42), (s + 2.75, 0, .30)], .45, 6); w = .245
        L = [np.array(p) for p in A]; prof = [(-w - .03, .16), (-w - .03, -.03), (w + .03, -.03), (w + .03, .16)]
        b.suit([(w, .15), (w, 0.012), (w - .012, 0), (-w + .012, 0), (-w, 0.012), (-w, .15)], L, "dec_lisse", ferme=False, t=ACIER, us=.10 if not casse else .5, sa=.12, lisse=60)
        for e in (-1, 1): b.suit(rond(e * (w + .016) - .014, -.05, e * (w + .016) + .014, .19, .012, 2), L, "dec_peint", t=ORANGE, us=.2, sa=.3)
        for x in (s + 1.15, s + 2.5): z = .30 if x > 3 else 1.0; [b.tube([(x, e * .23, -.1), (x, e * .23, z)], .02, "dec_lisse", 8, t=GALVA, us=.3) for e in (-1, 1)]
        for p, q in zip(L, L[1:]): b.bute([(p[0], -.28, p[2]), (q[0], -.28, q[2]), (q[0], .28, q[2]), (p[0], .28, p[2])]); [b.bute([(p[0], e * .27, 0), (q[0], e * .27, 0), (q[0], e * .27, q[2] + .15), (p[0], e * .27, p[2] + .15)][::-e]) for e in (-1, 1)]
        b.bute([(L[-1][0], -.27, 0), (L[-1][0], .27, 0), (L[-1][0], .27, .30), (L[-1][0], -.27, .30)])
        [b.tube(cintre([(s + .02, e * .33, zp - .1), (s + .02, e * .33, zp + .80), (s + .30, e * .33, zp + .90), (s + .42, e * .30, zp + .1)], .15), .016, "dec_lisse", 8, t=JAUNE) for e in (-1, 1)]
def pyramide(b, M, casse=0):
    """A mast and a net of ropes."""
    with b(M, *([Rx(0)] if not casse else [])):
        H = 2.75; c = [(1.55 * math.cos(a), 1.55 * math.sin(a)) for a in np.radians((45, 135, 225, 315))]; pen = Ry(11) if casse else np.eye(4)
        with b(pen):
            b.tour([(.11, -.1), (.11, .05), (.085, .08), (.052, .10), (.052, H - .05), (.075, H - .04), (.08, H + .03), (.05, H + .09), (0, H + .11)], "dec_peint", 14, t=GRISF, us=.25); b.bcyl([(0, 0, 0), (0, 0, H)], .08)
        top = pen[:3, :3] @ np.array((0, 0, H)); n = 6; P = lambda i, k: top + (np.array((*c[i % 4], Z)) - top) * k
        for i in range(4):
            g = casse and i == 0
            if g: corde(b, [top, top + (.35, .2, -1.0), (1.0, .55, Z + .02), (1.5, .5, Z + .02)], .012, BLEU); continue
            corde(b, [top, P(i, 1)], .012, BLEU, 6); b(T(*c[i], Z)).__enter__(); b.tour([(.06, 0), (.06, .02), (.022, .05), (.018, .10)], "dec_lisse", 10, t=GALVA, us=.4); b.__exit__()
        for i in range(4):
            if casse and i in (0, 3): continue
            for k in range(1, n + 1):
                u = k / (n + .55); p, q = P(i, u), P(i + 1, u); m = (p + q) / 2 - (p + q) / 2 * .06 * (k % 2) * np.array((1, 1, 0)); corde(b, [p, m, q], .009, ROUGE)
                v = (k - 1) / (n + .55); [corde(b, [P(i, v) * (1 - t) + P(i + 1, v) * t, P(i, u) * (1 - t) + P(i + 1, u) * t], .008, BLEU) for t in np.linspace(0, 1, 2 + k // 2)[1:-1]] if k > 1 else None
            b.bute([(*c[i], Z), (*c[(i + 1) % 4], Z), tuple(P(i, .33)), ]); b.bute([(*c[i], Z), (*c[(i + 1) % 4], Z), tuple(P(i + 1, .33)), tuple(P(i, .33))]) if False else None
def bascule(b, M, casse=0):
    with b(M):
        for e in (-1, 1): b.tube(cintre([(-.32, e * .13, -.05), (0, e * .13, .62), (.32, e * .13, -.05)], .10), .026, "dec_peint", 10, t=GRISF, us=.3)
        b.tube([(0, -.17, .56), (0, .17, .56)], .03, "dec_lisse", 10, t=ACIERM)
        with b(T(0, 0, .60), Ry(10.5 if not casse else 19)):
            b.box(-1.55 if not casse else -.15, 1.55, -.055, .055, -.045, .045, "dec_poutre", .010, fil=0, us=.35)
            for e in (-1, 1) if not casse else (1,): b.box(e * 1.35 - .17, e * 1.35 + .17, -.13, .13, .045, .07, "dec_peint", .010, t=ROUGE, us=.35); b.tube(cintre([(e * 1.02, -.16, .32), (e * 1.02, .16, .32)], .05), .014, "dec_lisse", 8, t=PNOIR); b.tube([(e * 1.02, 0, .04), (e * 1.02, 0, .32)], .016, "dec_peint", 8, t=ROUGE)
        for e in (-1, 1): b(T(e * 1.45, 0, Z - .02), Rx(90), T(0, 0, -.09)).__enter__(); b.tore(.16, .055, "dec_lisse", 14, 8, 0, 180, t=GOMME); b.__exit__()
        if casse: b(T(-1.0, .35, Z + .05), Rz(24)).__enter__(); b.box(-.7, .7, -.055, .055, -.045, .045, "dec_poutre", .01, fil=0, us=.5); b.__exit__()
        b.bloc(-1.4, 1.4, -.10, .10, .45, .68); b.bloc(-.3, .3, -.16, .16, 0, .6)
CHEVAL = [(-.36, .30), (-.40, .50), (-.36, .60), (-.24, .62), (-.05, .60), (.10, .64), (.17, .80), (.20, .97), (.27, 1.04), (.28, .98), (.42, .90), (.52, .79), (.49, .71), (.41, .72), (.33, .76), (.31, .62), (.30, .46), (.40, .34), (.36, .24), (.24, .26), (.16, .36), (-.12, .36), (-.22, .24), (-.33, .22)]
ESCARGOT = [(-.40, .28), (-.42, .44), (-.38, .62), (-.24, .76), (-.04, .80), (.14, .73), (.22, .58), (.30, .56), (.32, .74), (.30, .92), (.35, .93), (.38, .78), (.42, .93), (.47, .92), (.44, .74), (.50, .64), (.49, .48), (.40, .34), (.24, .26), (-.2, .24)]
def ressort(b, M, forme=CHEVAL, t=ROUGE, t2=JAUNE, casse=0):
    """A spring rider: two boards, a seat, a true spring."""
    with b(M):
        b.tour([(.20, Z - .03), (.20, Z + .01), (.10, Z + .015)], "dec_lisse", 16, t=GALVA, us=.4); a = np.linspace(0, 2 * math.pi * 4.5, 60 if not b.loin else 10); b.tube(np.stack([np.cos(a) * .085, np.sin(a) * .085, np.linspace(Z + .02, .32, len(a))], 1), .013, "dec_peint", 6, t=NOIR, us=.3)
        with b(T(0, 0, .30), Ry(7 if not casse else 52), T(0, 0, -.30)):
            for e in (-1, 1):
                with b(T(0, e * .085 - .011, 0)): b.prisme(doux(forme) if not b.loin else forme, .022, "dec_peint", .004, lisse=50, t=t, us=.22, sa=.3)
                with b(T(.31 if forme is CHEVAL else -.08, e * .099, .84 if forme is CHEVAL else .54), Rx(90 if e < 0 else -90)): b.tour([(0, .008), (.022, .007), (.025, 0)] if forme is CHEVAL else [(.05, 0), (.05, .008), (.13, .009), (.14, 0)], "dec_peint", 14, t=NOIR if forme is CHEVAL else t2)
            b.box(-.24, .04, -.12, .12, .60, .645, "dec_peint", .012, t=t2, us=.3); b.tube([(.18, -.24, .80 if forme is CHEVAL else .72), (.18, .24, .80 if forme is CHEVAL else .72)], .015, "dec_lisse", 8, t=PNOIR); b.tube([(.10, -.24, .34), (.10, .24, .34)], .015, "dec_lisse", 8, t=PNOIR); b.box(-.14, .12, -.075, .075, .30, .36, "dec_lisse", .004, t=GALVA)
        b.bloc(-.3, .3, -.12, .12, 0, .75)
def bac_sable(b, M, casse=0):
    with b(M):
        w = 1.35; r = b.r
        for a in range(4):
            with b(Rz(a * 90)):
                if casse and a == 1: b(T(.2, -.35, 0), Rz(9)).__enter__()
                b.box(-w - .07, w + .07, -w - .075, -w + .075, -.15, .20, "dec_poutre", .014, fil=0, us=.4, sa=.4); b.box(-w - .07, w + .07, -w - .055, -w + .055, .20, .33, "dec_poutre", .014, fil=0, us=.35, sa=.4)
                if casse and a == 1: b.__exit__()
                if not casse or a in (0, 2):
                    P = [(-w - .02, -w - .02), (-w + .55, -w - .02), (-w - .02, -w + .55)]; b.poly("dec_planches", [(x, y, .355) for x, y in P], (0, 0, 1), us=.35); [b.quad("dec_planches", (*P[i], .325), (*P[(i + 1) % 3], .325), (*P[(i + 1) % 3], .355), (*P[i], .355)) for i in range(3)]
            b(Rz(a * 90)).__enter__(); b.bloc(-w, w, -w - .07, -w + .07, 0, .33); b.__exit__()
        h = lambda x, y: .205 + .05 * math.sin(x * 2.6 + 1) * math.cos(y * 2.2) + .035 * math.sin(x * 6.1 + y * 4.3) + .20 * math.exp(-((x - .35) ** 2 + (y + .2) ** 2) / .10) - .10 * math.exp(-((x + .5) ** 2 + (y - .5) ** 2) / .07)
        b.nappe(lambda u, v: ((u - .5) * 2 * w, (v - .5) * 2 * w, h((u - .5) * 2 * w, (v - .5) * 2 * w)), 26, 26, "dec_sable", us=.05); b.bloc(-w, w, -w, w, 0, .21, "Z")
        for x, y in ((.05, .22), (.62, .24), (.70, -.52)): b(T(x, y, h(x, y) - .03)).__enter__(); b.tour([(.095, 0), (.075, .13), (.07, .135), (0, .135)], "dec_sable", 14, us=.1); b.__exit__()
        with b(T(-.55, .55, h(-.55, .55) + .06), Rx(62), Rz(20)): b.tour([(.05, 0), (.075, .13), (.08, .13), (.08, .145), (.07, .145), (.046, .008), (0, .008)], "dec_lisse", 16, t=ROUGE, us=.2)
        with b(T(-.25, .80, h(-.25, .8) + .02), Rz(40), Rx(8)): b.tube([(0, 0, .02), (0, .20, .03)], .010, "dec_lisse", 6, t=JAUNE); b.nappe(lambda u, v: ((u - .5) * .085, -v * .11, .02 + .02 * (2 * u - 1) ** 2), 4, 3, "dec_lisse", two=True, t=JAUNE)
        with b(T(.95, .85, h(.95, .85) - .02), Rz(130), Rx(6), E(.55)): b.objet("rubber_duck_toy")
def panneau_jeux(b, M):
    with b(M):
        for x in (-.52, .52): b.box(x - .045, x + .045, -.045, .045, -.3, 1.75, "dec_poutre", .010, fil=2, us=.3, col=True)
        b.box(-.50, .50, -.012, .012, .86, 1.62, "dec_planches", .004, us=.2); image(b, "jeux", .92, .69, T(0, -.014, 1.24), us=.08, sa=.4); b.box(-.66, .66, -.10, .10, 1.75, 1.80, "dec_planches", .008, fil=0, us=.45, sa=.5); b.bloc(-.52, .52, -.03, .03, .86, 1.62)
def ballon(b, x, y, z, r=.11, t=ROUGE):
    with b(T(x, y, z + r), Rx(35)):
        for i in range(6): b.tour([(r * math.cos(a), r * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 8 if not b.loin else 4)], "dec_lisse", 3, i * 60, i * 60 + 60, 80, t=(t, BLANC)[i % 2], us=.25, sa=.4)
SIEGES = [(3.05, 2.4, 2.27), (4.55, 2.4, 2.27)]
def sol_a(b): sol(b, 0); cloture(b, 0)
def sol_b(b): sol(b, 1); cloture(b, 1)
def jeux_a(b):
    balancoire(b, T(3.8, 2.4)); tour_jeu(b, T(-1.35, -2.55)); pyramide(b, T(-3.9, 2.6)); bascule(b, T(4.4, -1.4) @ Rz(12)); ressort(b, T(-4.5, -.9) @ Rz(25)); ressort(b, T(-3.4, -.3) @ Rz(-40), ESCARGOT, HERBE, ORANGE)
def jeux_b(b):
    balancoire(b, T(3.8, 2.4), 1); tour_jeu(b, T(-1.35, -2.75), 1); pyramide(b, T(-4.6, 3.0) @ Rz(30), 1); bascule(b, T(4.4, -1.4) @ Rz(12), 1); ressort(b, T(-4.5, -.9) @ Rz(25), CHEVAL, ROUGE, JAUNE, 1); ressort(b, T(-3.4, -.3) @ Rz(-40), ESCARGOT, HERBE, ORANGE)
def objets_a(b):
    bac_sable(b, T(5.3, -4.15)); banc(b, T(-5.4, -5.1) @ Rz(180)); banc(b, T(6.75, .9) @ Rz(-90)); banc(b, T(.4, 5.3)); poubelle(b, T(-6.9, -5.2)); poubelle(b, T(6.8, 2.3) @ Rz(-90)); panneau_jeux(b, T(.55, -5.45)); ballon(b, 1.6, .7, Z)
    with b(T(-6.55, 4.9), Rz(20)): fontaine_eau(b)
def fontaine_eau(b):
    b.tour([(.20, -.2), (.20, .03), (.13, .05), (.10, .12), (.095, .74), (.13, .78), (.19, .82), (.20, .86), (.175, .86), (.12, .81), (0, .80)], "dec_peint", 18, t=VERT, us=.35); b.tube(cintre([(0, .15, .80), (0, .15, .98), (0, .04, .98), (0, .04, .93)], .05), .012, "dec_lisse", 8, t=CUIVRE); b.tour([(.32, 0), (.32, .03), (.29, .035)], "dec_lisse", 16, t=GRISF); b.bcyl([(0, 0, 0), (0, 0, .86)], .19)
def objets_b(b):
    bac_sable(b, T(5.3, -4.15), 1); banc(b, T(-5.4, -5.1) @ Rz(180), casse=(1, 4)); r = b.r
    with b(T(6.2, .9, .05), Rz(-70), Rx(-96), T(0, 0, -.24)): banc(b, np.eye(4), casse=(2,), col=False)
    with b(T(6.2, .9), Rz(-70)): b.bloc(-.8, .8, -.1, .5, 0, .5)
    with b(T(-6.4, -4.4, .22), Rz(50), Ry(90)): poubelle(b, np.eye(4), pleine=False, col=False)
    with b(T(-5.7, -4.1, .04), Rz(30), E(.8)): b.objet("trashbag")
    panneau_jeux(b, T(.55, -5.45) @ Ry(7)); ballon(b, -1.1, 1.0, Z + .01); sacs(b, T(2.0, 4.6) @ Rz(8), 5, 5); sacs(b, T(-6.0, 1.0) @ Rz(80), 4, 5); caisses(b)
def caisses(b):
    for x, y, z, a in ((1.0, 4.75, Z, 10), (.95, 4.70, Z + .33, 24)): b(T(x, y, z), Rz(a)).__enter__(); b.objet("wooden_crate_01", .3, .4); b.bloc(-.4, .4, -.2, .2, 0, .33); b.__exit__()
def sacs(b, M, n, rangs, h=.20):
    """A low wall of sandbags, about 1 m high with 5 rows."""
    r = b.r
    with b(M):
        L = n * .52
        for k in range(rangs):
            for i in range(n - (k % 2) - (k > 3)):
                x = -L / 2 + (i + .5 + .5 * (k % 2) + (.3 if k > 3 else 0)) * .52
                for y in (-.17, .17) if k < 2 else (0,): sac(b, T(x + r.uniform(-.03, .03), y + r.uniform(-.03, .03), k * .185 + .10) @ Rz(r.uniform(-7, 7) + (0 if k % 3 else 3)) @ Rx(r.uniform(-4, 4)))
        b.bloc(-L / 2, L / 2, -.24, .24, 0, rangs * .185 + .02)
def sac(b, M):
    n, m = (12, 7) if not b.loin else (6, 4); q = b.r.random() * 9
    with b(M): b.nappe(lambda u, v: (lambda a, s: (.29 * (abs(s) ** .55) * (1 if s > 0 else -1), .165 * math.cos(a) * (1 - abs(s) ** 5) ** .5 * (1 + .05 * math.sin(s * 7 + q)), .105 * (abs(math.sin(a)) ** .8 * (1 if math.sin(a) > 0 else -1)) * (1 - .75 * abs(s) ** 6) + .006 * math.sin(s * 11 + a * 3 + q)))(-v * 2 * math.pi, u * 2 - 1), n, m, "dec_toile", t=TAN if q < 5 else STRAT, us=.45, sa=.4)
def lampe_parc(b): lampadaire(b, 0, 3.7)
if __name__ == "__main__":
    P = Paquet(); q = sys.argv[1:]
    for n, f, k in (("aire_a_sol", sol_a, {}), ("aire_a_jeux", jeux_a, {}), ("aire_a_objets", objets_a, {}), ("aire_b_sol", sol_b, {}), ("aire_b_jeux", jeux_b, {}), ("aire_b_objets", objets_b, {}), ("balancoire_siege", siege, dict(sol=False)), ("balancoire_siege_b", lambda b: siege(b, 1), dict(sol=False)), ("lampadaire_square", lampe_parc, {})): P.ajoute(n, f, 7, **k)
    P.ecrit("plus_aire")
