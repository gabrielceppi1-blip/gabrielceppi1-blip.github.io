"""The old coaster moored at the quay, the Méral II (invented). Same decks, doors and stairs as before."""
from halles import *
from objets import *
from bases import P
EN = "ind_enduit"
CON = [(0., -30.3), (1.65, -27.3), (4.1, -23.5), (5.45, -18.), (5.85, -12.), (5.85, 0.), (5.85, 12.), (5.85, 22.), (5.35, 27.4), (4.7, 29.)]
def coque_lisse(B, C, niv, pt, col, k0=14., k1=16.3, yl=0.):
    """A hull from its deck line C [(x, y)] (bow first, y growing aft), levels (height or function of y, narrowing, bow set back), colours by strip."""
    rows = [[(x * f, y + rec * max(0., (-y - k0) / k1) ** 1.5, z(y) if callable(z) else z) for x, y in C] for z, f, rec in niv]
    for k in range(len(rows) - 1):
        for s_ in (1, -1):
            Pp, N, U, X, w = [], [], [], [], 0.; a_, b_ = rows[k], rows[k + 1]
            for i in range(len(C)):
                p, q = V3(a_[i][0] * s_, *a_[i][1:]), V3(b_[i][0] * s_, *b_[i][1:]); j0, j1 = max(0, i - 1), min(len(C) - 1, i + 1); tg = V3((a_[j1][0] - a_[j0][0]) * s_, a_[j1][1] - a_[j0][1], 0); nn = N3(np.cross(tg, q - p)); nn = nn if nn[0] * s_ > 0 or (i == 0 and nn[1] < 0) else -nn; w += 0 if i == 0 else math.hypot(a_[i][0] - a_[i - 1][0], a_[i][1] - a_[i - 1][1]); Pp += [p, q]; N += [nn, nn]; U += [(w * s_ / 1.7, -p[2] / 1.7), (w * s_ / 1.7, -q[2] / 1.7)]
            for i in range(len(C) - 1): o = 2 * i; tr = [(o, o + 2, o + 3), (o, o + 3, o + 1)]; X += tr if s_ > 0 else [(c, b, a) for a, b, c in tr]
            Pp = np.array(Pp); B.tri(PE, Pp, np.array(N), np.array(U), col[k], X); [B.bute(Pp[list(x)]) for x in X]
            if k == len(rows) - 2 and not B.loin: q_ = Pp - np.repeat([[.05 * s_, 0, 0]], len(Pp), 0); B.tri(PE, q_, -np.array(N), np.array(U), CREME, [x[::-1] for x in X]); [B.bute(q_[list(x)][::-1]) for x in X]
    return rows
def chalutier(B, coque=BLEU, nom="n4"):
    """A fishing boat of the lake: round hull, wheelhouse forward of the net drum, gantry aft, crates of fish, nets, floats."""
    B.sol_ext = -99.; C = [(0., -7.6), (.72, -6.95), (1.42, -5.7), (1.95, -4.2), (2.25, -2.), (2.3, .8), (2.22, 3.8), (1.9, 6.6)]; zd = lambda y: 1.15 + (.32 * min(1, max(0, (-1.5 - y) / 2.9)) + .43 * min(1, max(0, (-4.4 - y) / 2.)) + .35 * max(0, (-6.4 - y) / 1.2)); up = lambda y: zd(y) + .62
    coque_lisse(B, C, [(-.9, .50, 1.6), (-.35, .80, 1.0), (.18, .90, .6), (.75, .97, .3), (zd, 1., 0.), (up, 1.02, -.15)], None, [ROUGE, ROUGE, coque, coque, CREME], 2., 5.6)
    for z0, z1, w0, w1, t in ((-.9, .18, .95, 1.71, ROUGE), (.18, 1.15, 1.71, 1.9, coque), (1.15, 1.77, 1.9, 1.94, CREME)): B.face(R((0, 6.6, 0), (-1, 0, 0), (0, 0, 1)), [(-w0, z0), (w0, z0), (w1, z1), (-w1, z1)], PE, t); B.bute([(w0, 6.6, z0), (-w0, 6.6, z0), (-w1, 6.6, z1), (w1, 6.6, z1)])
    ys = [q[1] for q in C]; hw = lambda y: float(np.interp(y, ys, [q[0] for q in C])); Y = np.linspace(-7.5, 6.6, 14 if B.pres else 6); Pp = np.array([(e * hw(y), y, zd(y)) for y in Y for e in (-1, 0, 1)]); X = [q for j in range(len(Y) - 1) for i in (0, 1) for o in [j * 3 + i] for q in ((o, o + 1, o + 4), (o, o + 4, o + 3))]; B.tri(PL, Pp, (0, 0, 1), np.array([(-p[1] / 2, p[0] / 2) for p in Pp]), 0, X); [B.bute(Pp[list(x)]) for x in X]
    if not B.loin: B.face(R((0, 6.55, 0), (1, 0, 0), (0, 0, 1)), [(-1.9, 1.15), (1.9, 1.15), (1.94, 1.77), (-1.94, 1.77)], PE, CREME); [B.tube([(x * 1.02 * s_, y - .15 * max(0., (-y - 2) / 5.6) ** 1.5, up(y) + .02) for x, y in C], .045, PO, 6) for s_ in (-1, 1)]; [B.tube([(x * s_, y, zd(y) - .10) for x, y in C], .055, PE, 6, SOMBRE) for s_ in (-1, 1)]; [B.signe(R((s_ * 2.28, 0, 0), (0, s_, 0), (0, 0, 1)), "rouille1", s_ * 2. - .5, s_ * 2. + .5, .25, 1.1, .012) for s_ in (-1, 1)]; [B.signe(R((s_ * 1.62, -5.1, 0), N3(V3(s_ * .40, s_ * .92, 0)) * 1., (0, 0, 1)), nom, -.22, .22, .85, 1.4, .10) for s_ in (-1, 1)]
    # wheelhouse with its panes, door aft, roof, mast with lamps and radar
    x0, x1, y0, y1, z, h = -1.3, 1.3, .5, 3.5, 1.15, 1.85
    for c, (r, a0, a1) in dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), e=(R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0)).items():
        T = [(a0 + .12, a1 - .12, z + .95, z + 1.62)]; B.nappe(r, a0, a1, z, z + h, PE, CREME, "plat", T if not B.loin else [], rangs=(z, z + .5), pas=1.2); B.fenetre(r, *T[0], 3, 1, t=SOMBRE, prof=.03, casse=.0, appui=None, ep=.05); B.loin or B.boite(r, a0, a1, z, z + .22, 0, .025, PE, "xXyYZ", coque); B.bloc(r, a0, a1, z, z + h, -.05, 0)
    B.boite(SOL, -1.5, 1.5, .3, 3.7, 3.0, 3.1, PE, "xXyYzZ", coque); B.bloc(SOL, -1.5, 1.5, .3, 3.7, 3.0, 3.1); B.tube([(0, 2.6, 3.1), (0, 2.6, 6.5)], [.06, .04], PE, 8, OCRE); B.loin or (B.tube([(-.8, 2.6, 5.2), (.8, 2.6, 5.2)], .025, PE, 6, OCRE), [B.tour((x, 2.6, 5.22), [(.05, 0), (.05, .1), (0, .13)], LA_, 8) for x in (-.75, .75)], B.boite(sols(0, 2.6, 5.7, 20), -.6, .6, -.06, .06, 0, .12, PE, "xXyYzZ", CREME), B.tour((.9, 1.2, 3.1), [(.10, 0), (.10, .3), (.17, .34), (.05, .4)], PE, 10, SOMBRE))
    [B.cable((0, 2.6, 6.4), p, 0, .008) for p in ((0, -7.3, 2.9), (1.8, 6.3, 1.8), (-1.8, 6.3, 1.8))]
    # aft gantry, net drum, hatch, winch, gear
    for x in (-1.55, 1.55): B.barre((x, 6.1, 1.15), (x * .8, 6.1, 3.7), (0, 1, 0), .12, .12, PE, OCRE); B.bute_barre((x, 6.1, 1.15), (x * .8, 6.1, 3.7), .08)
    B.barre((-1.3, 6.1, 3.7), (1.3, 6.1, 3.7), (0, 0, 1), .14, .14, PE, OCRE)
    if not B.loin:
        [B.tube([(x, 6.1, 3.62), (x, 6.1, 3.35)], .015, FE, 4) for x in (-.7, .7)]; [B.tube([(x, 6.02, 3.25), (x, 6.18, 3.25)], .11, PE, 10, ROUGE, bouts=True) for x in (-.7, .7)]; B.tube([(-1.0, 5.0, 1.62), (1.0, 5.0, 1.62)], .34, TI, 14, VERT, bouts=True); [B.tube([(x, 5.0, 1.62), (x + .04, 5.0, 1.62)], .46, PE, 16, SOMBRE, bouts=True) for x in (-1.05, 1.01)]; [B.boite(SOL, x - .05, x + .05, 4.85, 5.15, 1.15, 1.62, PE, "xXyY", SOMBRE) for x in (-1.15, 1.15)]
        B.boite(SOL, -.85, .85, -3.4, -1.9, 1.3, 1.62, PL, "xXyYZ", fil="x"); B.boite(SOL, -.92, .92, -3.47, -1.83, 1.2, 1.32, PE, "xXyYZ", coque); [caisse(B, x, y, z_, 0, .62, .42, .22, CIEL, couche="near", bute=False) for x, y, z_ in ((-1.55, -.6, 1.16), (-1.55, -.6, 1.39), (-1.5, -.1, 1.16), (1.55, -.9, 1.16))]
        A = np.linspace(0, 2 * math.pi, 15); [B.tube([(s_ * 2.36, y + math.cos(a) * .22, 1.35 + math.sin(a) * .22) for a in A], .07, PE, 8, NOIR) for s_ in (-1, 1) for y in (-1.6, 1.4, 4.2)]; [B.tour((x, y, 1.16), [(0, 0), (.13, .05), (.17, .16), (.13, .28), (0, .33)], PE, 10, ORANGE) for x, y in ((1.6, .1), (1.75, .45), (1.45, .5))]; coussin(B, sols(1.35, -4.0, 1.42, 30), .9, .7, .32, TI, VERT); B.tour((0, -6.2, zd(-6.2)), [(.09, 0), (.08, .34), (.13, .36), (.13, .42), (0, .44)], PE, 10, SOMBRE)
    B.bloc(SOL, -1.15, 1.15, 4.6, 5.4, 1.15, 2.0, "xXyYZ"); B.bloc(SOL, -.92, .92, -3.47, -1.83, 1.1, 1.62, "xXyYZ")
def cargo(B, coque=BLEU):
    zd = lambda y: 3.4 if y >= -18 else 3.4 + .25 * min(1, (-18 - y) / 5.5) + (.45 * min(1, max(0, (-23.5 - y) / 3.5))) + (.5 * max(0, (-27 - y) / 3.2)); B.sol_ext = -99.
    up = lambda y: zd(y) + (1.05 if y > -20 else 1.15)
    # hull: rings of points from the keel to the rail, both sides; the bow leans forward
    Zf = (-1.6, -.6, .35, 1.7, 1.0, 1.05) if 0 else None; niv = [(-1.6, .80, 2.9), (-.4, .90, 1.9), (.35, .945, 1.2), (1.9, .985, .5), (None, 1., 0.), ("b", 1.015, -.12)]
    rows = []
    for k, (z, f, rec) in enumerate(niv):
        L = []
        for x, y in CON:
            zz = z if isinstance(z, float) else zd(y) if z is None else up(y); q = max(0., (-y - 14) / 16.3); L.append((x * f if y > -27 else x * f, y + rec * q ** 1.5, zz))
        rows.append(L)
    for k in range(len(rows) - 1):
        mat, t = (PE, ROUGE) if k < 2 else (PE, coque) if k < 4 else (PE, CREME)
        for s_ in (1, -1):
            Pp, N, U, X = [], [], [], []; a_, b_ = rows[k], rows[k + 1]; w = 0.
            for i in range(len(CON)):
                p, q = V3(a_[i][0] * s_, *a_[i][1:]), V3(b_[i][0] * s_, *b_[i][1:]); j0, j1 = max(0, i - 1), min(len(CON) - 1, i + 1); tg = V3((a_[j1][0] - a_[j0][0]) * s_, a_[j1][1] - a_[j0][1], 0); nn = N3(np.cross(tg, q - p)); nn = nn if nn[0] * s_ > 0 or (i == 0 and nn[1] < 0) else -nn; w += 0 if i == 0 else math.hypot(a_[i][0] - a_[i - 1][0], a_[i][1] - a_[i - 1][1]); Pp += [p, q]; N += [nn, nn]; U += [(w * s_ / 1.7, -p[2] / 1.7), (w * s_ / 1.7, -q[2] / 1.7)]
            for i in range(len(CON) - 1): o = 2 * i; tr = [(o, o + 2, o + 3), (o, o + 3, o + 1)]; X += tr if s_ > 0 else [(c, b, a) for a, b, c in tr]
            Pp = np.array(Pp); trous = k == 4 and s_ < 0
            if trous:                                     # the gangway cuts the west rail between y 3.1 and 5.1
                for y0, y1, za in ((None, None, None),): pass
                keep = [q for q in X if not (min(Pp[list(q)][:, 1]) >= -1 and max(Pp[list(q)][:, 1]) <= 12.5)]; B.tri(mat, Pp, np.array(N), np.array(U), t, keep); r = R((-5.88, 0, 0), (0, -1, 0), (0, 0, 1)); [B.boite(r, -y1, -y0, 3.4, 4.45, -.05, 0, PE, "xXyYZz", CREME) for y0, y1 in ((0., 3.05), (5.15, 12.))]
            else: B.tri(mat, Pp, np.array(N), np.array(U), t, X)
            if k == 4 and not B.loin: B.tri(mat, Pp - np.repeat([[.06 * s_, 0, 0]], len(Pp), 0), -np.array(N), np.array(U), t, [q[::-1] for q in (keep if trous else X)])
            [B.bute([p, q, r_]) for p, q, r_ in (Pp[list(x)] for x in (keep if trous else X))]; k == 4 and [B.bute([r_, q, p]) for p, q, r_ in (Pp[list(x)] - [.06 * s_, 0, 0] for x in (keep if trous else X))]
    [B.bloc(R((-5.88, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0, 3.4, 4.45, -.05, 0) for y0, y1 in ((0., 3.05), (5.15, 12.))]
    # rail cap, rubbing strake, transom, waterline
    for s_ in (1, -1):
        cap = [(x * 1.015 * s_, y - .12 * max(0., (-y - 14) / 16.3) ** 1.5, up(y) + .02) for x, y in CON]; seg = [cap] if s_ > 0 else [cap[:6] + [(cap[5][0], 3.05, cap[5][2])], [(cap[5][0], 5.15, cap[5][2])] + cap[6:]]; B.loin or [B.tube(g, .05, PE, 6, SOMBRE) for g in seg]; B.loin or B.tube([(x * .992 * s_, y + .25 * max(0., (-y - 14) / 16.3) ** 1.5, 2.6 + (zd(y) - 3.4)) for x, y in CON], .09, PE, 6, SOMBRE)
    for z0, z1, w0, w1, t in ((-1.6, .35, 3.76, 4.44, ROUGE), (.35, 3.4, 4.44, 4.7, coque), (3.4, 4.45, 4.7, 4.77, CREME)): B.face(R((0, 29., 0), (-1, 0, 0), (0, 0, 1)), [(-w0, z0), (w0, z0), (w1, z1), (-w1, z1)], PE, t)
    B.loin or B.face(R((0, 28.94, 0), (1, 0, 0), (0, 0, 1)), [(-4.7, 3.4), (4.7, 3.4), (4.77, 4.45), (-4.77, 4.45)], PE, CREME); B.bloc(R((0, 29., 0), (-1, 0, 0), (0, 0, 1)), -4.77, 4.77, -1.6, 4.45, -.06, 0)
    # deck of plates, following the sheer
    ys = [q[1] for q in CON]; hw = lambda y: float(np.interp(y, ys, [q[0] for q in CON])); Y = sorted({*[round(v, 2) for v in np.linspace(-30.2, 29., 26 if B.pres else 9)], -27., -23.5, -18.}); Pp, U, X = [], [], []; m = 6
    for y in Y: w = hw(y); Pp += [(-w + 2 * w * i / m, y, zd(y)) for i in range(m + 1)]; U += [((-w + 2 * w * i / m), -y) for i in range(m + 1)]
    for j in range(len(Y) - 1):
        for i in range(m): o = j * (m + 1) + i; X += [(o, o + 1, o + m + 2), (o, o + m + 2, o + m + 1)]
    Pp = np.array(Pp); B.tri(LM, Pp, (0, 0, 1), np.array(U), 0, X); [B.bute(Pp[list(x)]) for x in X]
    if not B.loin:
        [B.signe(R((x_, 0, 0), (0, s_, 0), (0, 0, 1)), "c_mera", s_ * -20.2 - 3.0 if 0 else (s_ * -15.6 - 2.2), (s_ * -15.6 + 2.2), 2.0, 3.1, .0) for x_, s_ in ((5.80, 1), (-5.80, -1))]; [B.signe(R((s_ * 5.83, 0, 0), (0, s_, 0), (0, 0, 1)), k, s_ * y - w / 2, s_ * y + w / 2, z0, z1, .0) for s_ in (1, -1) for y, k, w, z0, z1 in ((-8., "rouille1", 1.8, .6, 3.3), (9., "rouille2", 1.2, .8, 3.3), (17., "rouille1", 1.6, .4, 3.2), (2., "noir", 1.6, 1.0, 3.3))]
        for s_ in (-1, 1): B.tube([(s_ * 3.0, -25.2, 3.0), (s_ * 3.35, -25.35, 2.9)], .22, FE, 12, bouts=True); B.tube([(s_ * 3.4, -25.4, 2.85), (s_ * 3.55, -25.5, 1.7)], .05, FE, 6); B.barre((s_ * 3.6, -25.95, 1.65), (s_ * 3.6, -25.05, 1.65), (0, 0, 1), .10, .14, FE)
    # winch and bollards forward, hatch marks, lashings
    B.boite(SOL, -.9, .9, -22.6, -21.4, 3.5, 3.95, PE, "xXyYZ", VERT); B.loin or B.tube([(-1.3, -22., 4.2), (1.3, -22., 4.2)], .30, FE, 14, bouts=True); B.bloc(SOL, -1.3, 1.3, -22.6, -21.4, 3.5, 4.5, "xXyYZ")
    if not B.loin:
        for x, y in ((-3.4, -20.6), (3.4, -20.6), (-4.9, -13.4), (4.9, -13.4), (-4.9, 14.6), (4.9, 14.6), (-3.8, 28.1), (3.8, 28.1)): [B.tour((x, y + e, zd(y)), [(.11, 0), (.10, .36), (.14, .38), (.14, .44), (0, .46)], PE, 10, SOMBRE) for e in (-.24, .24)]
        for y0, y1 in ((-17.2, -8.4), (-7.6, 1.2), (2., 11.2)): [B.boite(SOL, *q, 3.402, 3.44, PE, "xXyYZ", ORANGE) for q in ((-3.4, 3.4, y0, y0 + .12), (-3.4, 3.4, y1 - .12, y1), (-3.4, -3.28, y0, y1), (3.28, 3.4, y0, y1))]
    # masts with their derricks
    for y, h_ in ((-19.5, 9.4), (14.5, 9.4)):
        B.boite(SOL, -.45, .45, y - .32, y + .32, 3.4, 4.6, PE, "xXyYZ", OCRE); B.tube([(0, y, 4.6), (0, y, 3.4 + h_)], [.24, .16], PE, 12, OCRE); B.bloc(SOL, -.45, .45, y - .32, y + .32, 3.4, 3.4 + h_, "xXyY"); d = 1 if y < 0 else -1; B.tube([(.0, y + d * .35, 4.7), (0, y + d * 7.8, 10.6)], [.11, .08], PE, 10, OCRE)
        if B.pres: [B.cable((0, y, 3.4 + h_ - .2), p, .1, .014) for p in ((0, y + d * 7.7, 10.6), (5.7, y - d * 1.5, 4.4), (-5.7, y - d * 1.5, 4.4))]; B.tube([(0, y + d * 7.7, 10.5), (0, y + d * 7.7, 8.4)], .012, FE, 4); B.boite(SOL, -.1, .1, y + d * 7.6, y + d * 7.8, 8.1, 8.45, PE, "xXyYzZ", JAUNE); B.tour((0, y, 3.4 + h_), [(.18, 0), (.18, .06), (.08, .10), (.08, .25), (0, .28)], PE, 8, SOMBRE); [B.tube([(-.2, y - .32 - .03, z), (.2, y - .32 - .03, z)], .012, FE, 4) for z in np.arange(3.7, 4.6, .28)]
    # deckhouses: three floors
    def etage(xa, x, y0, y1, z, h, fen, porte=True, t=CREME, cabine=False):
        B.dedans.append((xa, y0, x, y1, z - .05, z + h)); F = dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), xa, x), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x, -xa), e=(R((x, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((xa, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0))
        for c, (r, a0, a1) in F.items():
            T = [(-.58, .58, z, z + 2.05)] if c == "s" and porte else []
            if cabine: T += [(u0, u1, z + 1.05, z + 1.95) for u0, u1 in ([(a0 + .2, -.85), (.85, a1 - .2)] if c == "s" else [(a0 + .2, a1 - .2)])]
            if B.loin: B.nappe(r, a0, a1, z, z + h, PE, t); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T]; continue
            B.nappe(r, a0, a1, z, z + h, PE, t, "plat", T, rangs=(z, z + .8), pas=1.3); B.nappe(r, a0, a1, z, z + h, EN, CREME if not cabine else OCRE, "plat", T, dz=-.09, envers=True, rangs=(z, z + 1.1), pas=1.3)
            for q in T: B.tableau(r, *q, .09, PE, t, q[2] > z + .1); B.cadre(r, *q, .06, .04, PE, SOMBRE, bas=q[2] > z + .1); q[2] > z + .1 and B.fenetre(r, *q, max(2, round((q[1] - q[0]) / .8)), 1, t=SOMBRE, prof=.05, casse=.04, appui=None, ep=.05)
            X_ = [a0, *([-.58, .58] if T and T[0][2] == z else []), a1]; [B.bloc(r, X_[i], X_[i + 1], z, z + h, -.09, .0) for i in range(0, len(X_), 2)]; T and T[0][2] == z and B.bloc(r, -.58, .58, z + 2.05, z + h, -.09, 0)
            if not cabine:
                for u in np.arange(a0 + 1.2, a1 - .6, 1.7):       # portholes with their brass ring
                    if c == "s" and abs(u) < 1.1: continue
                    c_ = r.p(u, z + 1.6, 0); B.tube([c_ + r.z * .002, c_ + r.z * .035], .20, PE, 14 if B.pres else 8, OCRE); B.tube([c_ + r.z * .036, c_ + r.z * .037], [.15, .01], "ind_noir", 14 if B.pres else 8); q_ = r.p(u, z + 1.6, -.09); B.pres and B.tube([q_ - r.z * .002, q_ - r.z * .03], .19, PE, 12, OCRE)
            c in "ew" and B.pres and B.signe(r, "rouille2", a0 + (a1 - a0) * .3, a0 + (a1 - a0) * .3 + .8, z + .3, z + 1.7, .006)
        B.loin or porte and B.porte(F["s"][0], -.58, .58, z, z + 2.05, t, 118, 1, cadre=False)
        B.dalle(xa + .02, y0 + .02, x - .02, y1 - .02, z + .012, PL if not cabine else LM, 1.3, False)
        plaf = z + h; B.loin or B.nappe(R((0, 0, plaf - .01), (1, 0, 0), (0, 1, 0)), xa, x, y0, y1, EN, CREME, "plat", envers=True, rangs=(y0, (y0 + y1) / 2), pas=1.8); B.lampes.append((0, (y0 + y1) / 2, plaf - .3, (1.3, 1.0, .65), 8., False)); B.pres and B.tour((0, (y0 + y1) / 2, plaf - .02), [(0, -.09), (.13, -.07), (.16, 0)], LA_, 10)
    etage(-4.4, 4.4, 17.5, 26.5, 3.4, 2.6, 0); etage(-3.1, 3.5, 18.2, 26.5, 6.1, 2.6, 0); etage(-3.0, 3.4, 18.9, 26.5, 8.8, 2.6, 0, True, CREME, True)
    def pont(x0, x1, y0, y1, z, trou=None):
        T = [trou] if trou else []; r = R((0, 0, z), (1, 0, 0), (0, 1, 0)); B.nappe(r, x0, x1, y0, y1, LM, 0, "plat", T, rangs=tuple(np.linspace(y0, y1, 6)), pas=1.4); B.loin or B.nappe(r, x0, x1, y0, y1, PE, CREME, "plat", T, dz=-.10, envers=True, rangs=(y0, (y0 + y1) / 2), pas=2.); [B.boite(SOL, *q, z - .14, z + .02, PE, "xXyYzZ", CREME) for q in ((x0 - .02, x1 + .02, y0 - .03, y0), (x0 - .02, x1 + .02, y1, y1 + .03), (x0 - .03, x0, y0, y1), (x1, x1 + .03, y0, y1))]
        R4 = [(x0, x1, y0, y1)] if not trou else [(x0, x1, y0, trou[2]), (x0, x1, trou[3], y1), (x0, trou[0], trou[2], trou[3]), (trou[1], x1, trou[2], trou[3])]
        for a, b, c, d in R4:
            if b - a > .02 and d - c > .02: B.bute([(a, c, z), (b, c, z), (b, d, z), (a, d, z)]); B.bute([(a, d, z - .1), (b, d, z - .1), (b, c, z - .1), (a, c, z - .1)])
    h1 = (4.48, 5.56, 19.7, 22.9); h2 = (-5.06, -3.94, 19.7, 22.9); pont(-5.6, 5.6, 16.3, 27.8, 6.1, h1); pont(-5.1, 5.1, 17., 27.8, 8.8, h2); pont(-4.5, 3.5, 17.6, 26.8, 11.5)
    B.escalier((5.02, 18.9, 3.4), (0, 1), 4.0, 2.7, .98, CREME, SOMBRE, marche=.21, gardes=(0, 1)); B.escalier((-4.50, 18.9, 6.1), (0, 1), 4.0, 2.7, .98, CREME, SOMBRE, marche=.21, gardes=(1, 0))
    G = lambda z, *p: B.garde([(*q, z) for q in p], 1.0, CREME, pas=1.5); G(6.1, (-5.55, 27.75), (-5.55, 16.35), (5.55, 16.35), (5.55, 27.75), (-5.55, 27.75)); G(6.1, (4.46, 19.7), (4.46, 22.8)); G(6.1, (4.46, 19.7), (5.55, 19.7)); G(8.8, (-5.05, 27.75), (-5.05, 17.05), (5.05, 17.05), (5.05, 27.75), (-5.05, 27.75)); G(8.8, (-3.92, 19.7), (-3.92, 22.8)) if 0 else None; G(8.8, (-5.05, 19.7), (-3.95, 19.7))
    # funnel, radar, lights, lifeboat, ring buoys
    B.tour((0, 25., 11.5), [(1.0, 0), (.95, 2.4), (1.0, 2.42), (1.0, 2.9), (.86, 2.92), (.84, 2.5)], PE, 18, coque); B.tour((0, 25., 11.5), [(.99, 1.0), (.975, 1.7)], PE, 18, ROUGE); B.bloc(SOL, -.9, .9, 24.1, 25.9, 11.5, 14.4)
    if not B.loin:
        B.tube([(0, 20.4, 11.5), (0, 20.4, 16.2)], .05, PE, 8, CREME); B.tube([(-1.1, 20.4, 14.4), (1.1, 20.4, 14.4)], .03, PE, 6, CREME); B.boite(sols(0, 20.4, 15.2, 30), -.9, .9, -.08, .08, 0, .16, PE, "xXyYzZ", CREME); [B.tour((x, 20.4, 14.44), [(.05, 0), (.05, .12), (0, .14)], LA_, 8) for x in (-1., 1.)]
        for s_ in (-1, 1): c = V3(s_ * 4.6, 25.2, 9.5) if 0 else None; f = R((s_ * 5.62, 25.4, 6.62), (0, s_, 0), (0, 0, 1)); A = np.linspace(0, 2 * math.pi, 17); B.tube([f.p(math.cos(a) * .30, math.sin(a) * .30, .06) for a in A], .07, PE, 8, ORANGE)
        bx = 3.2; B.tour((0, 0, 0), [], PE) if 0 else None; Lb = [(0, -2.0), (.45, -1.5), (.72, -.6), (.74, .4), (.60, 1.5), (.35, 1.9)]
        for s_ in (1, -1): Pp = np.array([(4.25 + x * s_ * (.55 if k else 1), 25.0 + y * (.92 if k else 1), 9.35 + (0 if k else .62)) for k in (0, 1) for x, y in Lb]); n_ = len(Lb); X = [q for i in range(n_ - 1) for q in ((n_ + i, n_ + i + 1, i + 1), (n_ + i, i + 1, i))]; X = X if s_ > 0 else [q[::-1] for q in X]; B.tri(PE, Pp, np.array([N3(V3(s_, .0, -.4))] * len(Pp)), Pp[:, 1:] / 1.7, ORANGE, X)
        B.face(R((4.25, 25., 9.97), (1, 0, 0), (0, 1, 0)), [(-.0, -2.0), (.45, -1.5), (.72, -.6), (.74, .4), (.60, 1.5), (.35, 1.9), (-.35, 1.9), (-.60, 1.5), (-.74, .4), (-.72, -.6), (-.45, -1.5)], TI, CREME); [B.boite(SOL, 3.7, 4.8, y - .06, y + .06, 8.8, 9.45, PE, "xXyYZ", SOMBRE) for y in (24.2, 25.9)]; B.bloc(SOL, 3.5, 5.0, 23., 27., 8.8, 9.98, "xXyYZ")
    # gangway to the quay
    r = R((-10.4, 4.1, 3.02), N3(V3(4.7, 0, .4)), (0, 1, 0)); l = math.hypot(4.7, .4); B.boite(r, 0, l, -.95, .95, -.10, 0, PL, "xXyYzZ", fil="y"); B.bute([r.p(0, -1), r.p(l, -1), r.p(l, 1), r.p(0, 1)]); B.bute([r.p(0, 1, -.1), r.p(l, 1, -.1), r.p(l, -1, -.1), r.p(0, -1, -.1)]); [B.garde([r.p(0, e * .95), r.p(l, e * .95)], 1.0, JAUNE, pas=1.2, plinthe=False) for e in (-1, 1)]; B.pres and [B.boite(r, u, u + .05, -.9, .9, 0, .03, PO, "xXyYZ") for u in np.arange(.3, l, .42)]
    # inside: mess table and benches, bunks, the bridge
    table(B, 0, 19.0, 3.412, 0, 3.0, .8); etagere(B, -3.9, 22., 3.412, 90, 2.2, .45, 1.9, 4, BRUN); lit(B, 3.6, 24.6, 3.412, 0, True, GRIS, BLEU); lit(B, -3.6, 25.2, 3.412, 0, False, GRIS, BLEU); casiers(B, 1.0, 26.2, 3.412, 0, 5, GRIS); [chaise(B, x, y, 3.412, a) for x, y, a in ((-1., 19.9, 0), (1., 19.9, 0))]; extincteur(B, R((0, 17.59, 0), (-1, 0, 0), (0, 0, 1)), 1.4, 4.1)
    etabli(B, -2.62, 23.4, 6.112, 90, 2.4, .7, MACHINE, outils=False); armoire_elec(B, 1.6, 26.15, 6.112, 0, 2.6, 1.9, .5); fut(B, 3.0, 18.75, 6.112, BLEU); fut(B, 3.0, 19.4, 6.112, ROUGE); caisse(B, 2.85, 22.8, 6.112, 90, 1.2, .8, .8, k="n2")
    pupitre(B, -1.85, 19.5, 8.812, 180, 1.8, MACHINE); pupitre(B, 1.95, 19.5, 8.812, 180, 1.9, MACHINE); table(B, -2.2, 24.6, 8.812, 90, 1.7, 1.1); B.couche = "meuble"; B.signe(sols(-2.2, 24.6, 8.812 + .765, 90), "carte", -.78, .78, -.39, .39, .003); c = V3(0, 20.6, 9.9); B.tour((0, 20.6, 8.812), [(.10, 0), (.07, .9), (.07, 1.0)], PE, 8, OCRE); B.tube([c + V3(math.cos(a) * .42, 0, math.sin(a) * .42) for a in np.linspace(0, 6.29, 21)], .03, PO, 7); [B.tube([c, c + V3(math.cos(a) * .52, 0, math.sin(a) * .52)], .018, PO, 5) for a in np.arange(8) * .785]; B.couche = "near"; B.bloc(SOL, -.3, .3, 20.4, 20.8, 8.8, 10.3, "xXyYZ"); chaise(B, 1.8, 21.0, 8.812, 180)
PIECES = dict(chalutier_ind_1=P("chalutier", lambda B: chalutier(B, BLEU, "n4"), (-2.3, -7.6, 2.3, 6.6)), chalutier_ind_2=P("chalutier", lambda B: chalutier(B, VERT, "n7"), (-2.3, -7.6, 2.3, 6.6)), cargo_ind=P("cargo", cargo, (-5.9, -30.3, 5.9, 29.)))
