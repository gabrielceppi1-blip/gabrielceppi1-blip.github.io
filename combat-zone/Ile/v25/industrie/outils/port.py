"""The port of Port-Méral: quay, cranes, containers, landing stages, cabins, harbour master's office."""
from halles import *
from objets import *
AV = json.load(open(S + "/plus21/butin_2.json"))
def bollard(B, x, y, z=0., t=SOMBRE):
    B.tour((x, y, z), [(.26, 0), (.26, .05), (.15, .07), (.13, .30), (.16, .36), (.21, .40), (.21, .46), (.16, .50), (0, .51)], PE, 14, t)
    if B.pres: [B.boulon((x + math.cos(k) * .21, y + math.sin(k) * .21, z + .05), (0, 0, 1), .018, PE, t) for k in np.arange(6) * math.pi / 3]
def cordage(B, x, y, z, r=.34, n=4, t=OCRE):
    if not B.pres: return
    A = np.linspace(0, 2 * math.pi * n, 14 * n); B.tube([(x + math.cos(a) * (r - .012 * (a / 6.28 % 2)), y + math.sin(a) * (r - .012 * (a / 6.28 % 2)), z + .028 + .05 * a / 6.28) for a in A], .024, TI, 5, t)
def quai(B, num=1):
    """54 m of quay. x = 11.9 is the edge on the water. Rails of the cranes at x = -5.5 and 6.5."""
    x0, x1, y0, y1 = -11.9, 11.9, -27., 27.; B.sol_ext = -99.
    if B.loin: B.boite(SOL, x0, x1, y0, y1, -9, 0, BE, "xXyYZ"); B.boite(SOL, 11.4, 11.9, y0, y1, 0, .16, PE, "xXyYZ", JAUNE); return
    # the deck: slabs of concrete 6 m long, a lane of asphalt between the rails
    R0 = R((0, 0, 0), (1, 0, 0), (0, 1, 0)); Y = np.linspace(y0, y1, 10)
    for i in range(9):
        ya, yb = Y[i] + (.012 if i else 0), Y[i + 1] - (.012 if i < 8 else 0)
        for xa, xb, m, d in ((x0, -5.62, BU, 0), (-5.38, 6.38, DA, 1), (6.62, 11.4, BU, 2)): B.nappe(R0, xa, xb, ya, yb, m, 0, "plat", rangs=tuple(np.linspace(ya, yb, 5)), pas=1.5, dec=(i * 1.37 + d, i * .83))
        B.pres and i and B.boite(SOL, x0, 11.4, Y[i] - .012, Y[i] + .012, -.05, -.012, "ind_noir", "Z")
    for xr in (-5.5, 6.5):                               # rail in its groove
        B.boite(SOL, xr - .12, xr + .12, y0, y1, -.05, -.045, FE, "Z"); B.boite(SOL, xr - .035, xr + .035, y0, y1, -.05, .004, FE, "xXZ")
        for e in (-1, 1): B.face(R0, [(xr + e * .12, y0, 0), (xr + e * .12, y1, 0), (xr + e * .12, y1, -.05), (xr + e * .12, y0, -.05)][::e], FE)
        if B.pres: [B.boite(SOL, xr + e * .075 - .03, xr + e * .075 + .03, y - .06, y + .06, -.045, -.012, FE, "xXyYZ") for y in np.arange(y0 + .6, y1, 1.2) for e in (-1, 1)]
    # the edge: kerb with its worn yellow, steel nose, face of sheet piles, fenders, ladders
    n = 18; dy = (y1 - y0) / n
    for i in range(n):
        a, b = y0 + i * dy + .006, y0 + (i + 1) * dy - .006; B.boite(SOL, 11.4, 11.9, a, b, 0, .16, BE, "xyYZ" if B.pres else "xZ"); B.pres and i % 2 == 0 and B.signe(R((11.4, 0, .16), (0, 1, 0), (-1, 0, 0)), "raies", a, b, -.46, -.04, .003)
    B.boite(SOL, 11.86, 11.96, y0, y1, .02, .175, FE, "xXyYZz")
    f = R((11.9, 0, 0), (0, 1, 0), (0, 0, 1)); A = np.arange(y0, y1 + .01, .30); P, N, U, X = [], [], [], []; z_ = lambda k: (0, -.0, -.16, -.16)[k % 4]
    B.boite(f, y0, y1, -1.1, 0, -.02, 0, BE, "Z")
    for k in range(len(A) - 1):
        a, b, za, zb = A[k], A[k + 1], z_(k), z_(k + 1); nn = N3(f.x * (za - zb) + f.z * (b - a)); m = N3(V3(*nn))
        for lo, hi in ((-9, -4.5), (-4.5, -3.0), (-3.0, -1.1)): o = len(P); P += [f.p(a, lo, za), f.p(b, lo, zb), f.p(b, hi, zb), f.p(a, hi, za)]; N += [m] * 4; U += [(a / 2.5, -lo / 2.5), (b / 2.5, -lo / 2.5), (b / 2.5, -hi / 2.5), (a / 2.5, -hi / 2.5)]; X += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    B.tri(PQ, np.array(P), np.array(N), np.array(U), 0, X); B.humide.append((11.6, y0, 12.4, y1, -9, -2.6, 1.))
    for c, (o, xx) in dict(s=((0, y0, 0), (1, 0, 0)), n=((0, y1, 0), (-1, 0, 0)), w=((x0, 0, 0), (0, -1, 0))).items():
        r = R(o, xx, (0, 0, 1)); a0, a1 = (y0, y1) if c == "w" else (x0, x1); B.nappe(r, a0, a1, -9, 0, BE, 0, "plat", rangs=(-9, -5, -2.6, -1.), pas=2.4)
    for y in (-22.5, -13.5, -4.5, 4.5, 13.5, 22.5): bollard(B, 10.75, y); B.bloc(SOL, 10.5, 11., y - .24, y + .24, 0, .5, "xXyYZ")
    for y in (-24.5, -18, -9, 0, 9, 18, 24.5):             # tyres hung on chains, a pair of timbers
        if B.pres or abs(y) % 2 < 1:
            for z in (-.75, -1.65): c = V3(12.10, y, z); T = np.linspace(0, 2 * math.pi, 17); B.tube([c + V3(0, math.cos(t) * .36, math.sin(t) * .36) for t in T], .125, PE, 8, NOIR)
            B.pres and [B.tube([(11.98, y + e, .10), (12.10, y + e, -.45)], .016, FE, 4) for e in (-.18, .18)]
    for y in (-15.8, 11.2):                              # ladders
        for e in (-.22, .22): B.tube([(11.99, y + e, -5), (11.99, y + e, .05), (11.85, y + e, .55), (11.2, y + e, .55), (11.15, y + e, .02)], .022, PE, 6, JAUNE)
        B.pres and [B.tube([(11.99, y - .22, z), (11.99, y + .22, z)], .016, PE, 5, JAUNE) for z in np.arange(-4.8, 0, .3)]
    # life of the quay
    z = .004; [B.ligne(xx, y0 + .4, xx, y1 - .4, z, .12, "jaune") for xx in (-6.35, 7.35)]; [B.ligne(-11.4, y, -7.0, y, z, .09, "blanc") for y in (-25.5, -19, -12.5)]; B.ligne(-11.4, -25.5, -11.4, -12.5, z, .09, "blanc"); B.ligne(-7., -25.5, -7., -12.5, z, .09, "blanc")
    B.au_sol("quai", .3, -21., 5.6, 2.1, 90, z); B.au_sol(f"n{num}", .3, -16.8, 1.45, 2.1, 90, z); B.au_sol("quai", .3, 14.5, 5.6, 2.1, 90, z); B.au_sol(f"n{num}", .3, 18.7, 1.45, 2.1, 90, z); [B.au_sol("fleche", -2.6, y, 1.3, 1.6, 0, z) for y in (-8., 9.)]; [B.au_sol("fleche", 3.4, y, 1.3, 1.6, 180, z) for y in (-2., 15.)]; [B.au_sol("hachures", 9., y, 3.2, .75, 0, z) for y in (-20., 7.)]
    for x, y, l, a in ((-2., -12, 9, 88), (-3.6, -11, 9, 92), (3.2, 5, 10, 86), (1.5, 6, 10, 90), (-9, 3, 7, 60), (-1, 20, 8, 80)): B.au_sol("pneus", x, y, l, .9, a, z, .005)
    for x, y, w, l, a, k in ((-9.2, -5, 3.2, 2.6, 20, "huile1"), (1.8, -5.6, 2.2, 2.0, 60, "huile2"), (4.6, 11, 2.6, 2.2, 10, "huile1"), (9.2, -11, 2., 1.7, 120, "huile2"), (-10., 16, 2.6, 2.2, 80, "huile1")): B.au_sol(k, x, y, w, l, a, z, .006)
    for x, y, w, l, a, k in ((-3.8, 3.2, 5.2, 3.0, 78, "huile1"), (8.6, 14.8, 3.6, 2.6, 95, "huile2"), (2.6, -14.4, 4.4, 2.2, 88, "huile1"), (-8.6, 21., 4.2, 3.4, 15, "huile2"), (4.9, 23.6, 3.4, 2.4, 70, "huile1")): B.au_sol(k, x, y, w, l, a, z, .008, "ind_flaque")
    for x, y, w, l, a in ((-9, 9, 4.5, 3.2, 40), (8.8, 1.5, 3.4, 2.6, 160), (-8.4, -8.2, 3.6, 2.6, 260), (1., 24.5, 4., 3., 10)): B.au_sol("fissure", x, y, w, l, a, z, .006)
    if B.pres:                                           # drains, ropes, cleats
        for y in (-18, 0., 18.): B.boite(SOL, -6.9, -6.55, y - 1.2, y + 1.2, -.02, .006, FE, "xXyYZ"); [B.boite(SOL, -6.87, -6.58, y - 1.15 + i * .1, y - 1.10 + i * .1, .006, .008, "ind_noir", "Z") for i in range(24)]
        cordage(B, 10.0, -12.9, 0); cordage(B, 9.9, 5.4, 0, .42, 5); cordage(B, 10.1, 21.2, 0)
        for y in (-13.5, 4.5, 22.5): B.cable((10.75, y + .14, .30), (11.95, y + 2.2, -.05), .10, .028, OCRE)
    B.bute([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]); B.bloc(SOL, x0, x1, y0, y1, -9, 0, "xXyY"); B.bloc(SOL, 11.4, 11.9, y0, y1, 0, .16, "xXyYZ")
def jetee(B):
    """A landing stage of larch: piles, cross beams, worn planks, cleats, a lamp post without light."""
    q = random.Random(4); B.sol_ext = -99.; y0, y1 = -9., 9.
    if B.loin: B.boite(SOL, -1.5, 1.5, y0, y1, 0, .14, PL, "xXyYZ", fil="x"); [B.boite(SOL, x - .12, x + .12, y - .12, y + .12, -7, .1, PO, "xXyY") for y in (-8.4, -4.2, 0, 4.2, 8.4) for x in (-1.3, 1.3)]; return
    n = 78
    for i in range(n):
        a = y0 + (y1 - y0) * i / n; b = a + (y1 - y0) / n - .018; e = q.uniform(-.045, .045); z = q.uniform(-.008, .006)
        if B.moyen:
            if i % 6 == 0: B.boite(SOL, -1.5, 1.5, a, a + (y1 - y0) * 6 / n - .02, .02, .14, PL, "xXyYZz", fil="x")
        elif i in (23, 51): B.boite(SOL, -1.5 + e, -.2 + e, a, b, .02 + z, .14 + z, PL, "xXyYZz", fil="x"); B.boite(SOL, .1, 1.5, a, b, .02, .14, PL, "xXyYZz", fil="x")
        else: B.boite(SOL, -1.5 + e, 1.5 + e, a, b, .02 + z, .14 + z, PL, "xXyYZz", fil="x")
    for x in (-1.15, 0., 1.15): B.boite(SOL, x - .09, x + .09, y0, y1, -.20, .02, PO, "xXyYz", fil="y")
    for y in (-8.4, -5.6, -2.8, 0, 2.8, 5.6, 8.4):
        B.boite(SOL, -1.55, 1.55, y - .11, y + .11, -.44, -.20, PO, "xXyYzZ", fil="x")
        for x in (-1.35, 1.35):
            h = 1.0 if (x > 0 and y in (-8.4, 0, 8.4)) else .0; B.tube([(x + (.14 if h else 0) * np.sign(x), y, -7), (x + (.14 if h else 0) * np.sign(x), y, h - .02 if h else -.2)], .13, PO, 10); h and B.tour((x + .14, y, h - .02), [(.135, 0), (.12, .03), (0, .035)], PO, 10); h and B.pres and [B.tube([(x + .14 + math.cos(t) * .145, y + math.sin(t) * .145, .55 + k * .045) for t in np.linspace(0, 6.3, 12)], .02, TI, 5, OCRE) for k in range(4)]
        B.pres and [B.barre((-1.35, y, -2.4), (1.35, y, -.5), (0, 1, 0), .10, .12, PO), B.barre((1.35, y + .12, -2.4), (-1.35, y + .12, -.5), (0, 1, 0), .10, .12, PO)]
    B.humide.append((-3, -10, 3, 10, -8, -.5, 1.))
    if B.pres:
        for y in (-6.6, 3.9): c = V3(-1.32, y, .15); B.boite(SOL, -1.38, -1.26, y - .06, y + .06, .14, .20, FE, "xXyYZ"); B.tube([c + V3(0, -.17, .08), c + V3(0, .17, .08)], .022, FE, 6)
        cordage(B, -1.05, -7.6, .14, .22, 3); [B.tube([(1.64 + math.cos(t) * 0, 4.4 + math.cos(t) * .30, -.35 + math.sin(t) * .30) for t in np.linspace(0, 6.29, 15)], .10, PE, 8, NOIR)]
        for e in (-.2, .2): B.tube([(1.68, -4.2 + e, -3), (1.68, -4.2 + e, .7), (1.35, -4.2 + e, .7), (1.3, -4.2 + e, .14)], .018, PE, 6, GRIS)
        [B.tube([(1.68, -4.4, z), (1.68, -4.0, z)], .014, PE, 5, GRIS) for z in np.arange(-2.8, .1, .3)]
    r0, r1 = AVJ; B.bute([(-1.5, y0, .14), (1.5, y0, .14), (1.5, y1, .14), (-1.5, y1, .14)]); B.bloc(SOL, -1.5, 1.5, y0, y1, -.3, .14, "xXyYz"); [B.bloc(SOL, 1.35, 1.63, y - .13, y + .13, .14, 1.0, "xXyYZ") for y in (-8.4, 0, 8.4)]
AVJ = (0, 0)
def grue(B):
    """Our quay crane: portal of box beams, bridge over the water with its lattice, stays, winch house, cab, hook beam."""
    t, s2 = JAUNE, SOMBRE; W = lambda a, b, h, l, up=(0, 0, 1), c=t: B.barre(a, b, up, l, h, PE, c)
    for y in (-6.0, 6.0):
        for x in (-6.0, 6.0):                                # bogies on the rail, then the leg
            B.boite(SOL, x - 1.5, x + 1.5, y - .5, y + .5, .42, .95, PE, "xXyYzZ", t); B.bloc(SOL, x - 1.5, x + 1.5, y - .5, y + .5, 0, .95, "xXyYZ")
            for e in (-1.05, -.35, .35, 1.05): B.tube([(x + e, y - .13, .27), (x + e, y + .13, .27)], .27, FE, 14 if B.pres else 8, bouts=True); B.pres and [B.boite(SOL, x + e - .07, x + e + .07, y + k * .19 - .03, y + k * .19 + .03, .18, .44, PE, "xXyYz", s2) for k in (-1, 1)]
            if B.pres: B.boite(SOL, x + np.sign(x) * 1.5 - .0, x + np.sign(x) * 1.72, y - .16, y + .16, .5, .8, PE, "xXyYzZ", NOIR); B.signe(R((0, y + np.sign(y) * .5, 0), (-np.sign(y), 0, 0), (0, 0, 1)), "raies", -np.sign(y) * x - 1.4, -np.sign(y) * x + 1.4, .50, .86, .004)
            W((x, y, .95), (x, y, 20.0), .80, .70, (1, 0, 0)); B.bloc(SOL, x - .4, x + .4, y - .35, y + .35, .95, 20., "xXyY")
            if B.pres:
                for z in (4.2, 8.1, 13.2, 17.0): B.boite(SOL, x - .44, x + .44, y - .39, y + .39, z, z + .05, PE, "xXyYzZ", t); [B.boulon((x + a, y + b, z + .05), (0, 0, 1), .025, PE, t) for a in (-.38, 0, .38) for b in (-.36, .36)]
        W((-6, y, 1.4), (6, y, 1.4), .7, .4); W((-6, y, 12.0), (6, y, 12.0), 1.0, .6); B.bloc(SOL, -6, 6, y - .2, y + .2, 1.05, 1.75); B.bloc(SOL, -6, 6, y - .3, y + .3, 11.5, 12.5)
        W((-6, y, 12.5), (6, y, 19.6), .34, .30); W((-5.6, y, 2.0), (0, y, 11.4), .28, .26) ; W((5.6, y, 2.0), (0, y, 11.4), .28, .26)
    for x in (-6., 6.): W((x, -6, 19.4), (x, 6, 19.4), 1.0, .7); W((x, -6, 12.0), (x, 6, 12.0), .6, .5); B.bloc(SOL, x - .35, x + .35, -6, 6, 18.9, 19.9)
    # the bridge: two box girders, cross pieces, lattice above, rails of the trolley
    for y in (-2.0, 2.0):
        W((-17, y, 21.6), (27, y, 21.6), 1.2, .45); B.bloc(SOL, -17, 27, y - .25, y + .25, 21., 22.2); W((-17, y, 24.0), (27, y, 24.0), .18, .18) if 0 else None
        for x0 in np.arange(-17, 26.9, 2.2 if B.pres else 4.4):
            d = 2.2 if B.pres else 4.4
            if x0 > -8 and not B.loin: B.barre((x0, y, 22.25), (x0 + d / 2, y, 23.55), (0, 1, 0), .09, .09, PE, t); B.barre((x0 + d / 2, y, 23.55), (min(27, x0 + d), y, 22.25), (0, 1, 0), .09, .09, PE, t)
        W((-7.8, y, 23.6), (27, y, 23.6), .14, .14)
        if B.pres: B.garde([(-17, y * 1.42, 22.5), (27, y * 1.42, 22.5)], 1.05, t, pas=2.2, bute=False); B.nappe(R((0, 0, 22.5), (1, 0, 0), (0, 1, 0)), -17, 27, min(y * 1.15, y * 1.42), max(y * 1.15, y * 1.42), GR, 0, "plat", pas=2.2, rangs=(0,))
    for x0 in np.arange(-17, 27.1, 4.4): W((x0, -2, 21.6), (x0, 2, 21.6), .6, .3); B.pres and x0 < 26 and B.barre((x0, -2, 21.2), (x0 + 4.4, 2, 21.2), (0, 0, 1), .10, .10, PE, t)
    B.bute([(-17, -2.9, 22.5), (27, -2.9, 22.5), (27, 2.9, 22.5), (-17, 2.9, 22.5)]); B.bute([(-17, 2.9, 22.4), (27, 2.9, 22.4), (27, -2.9, 22.4), (-17, -2.9, 22.4)])
    top = 31.6                                           # mast and stays
    for y in (-2., 2.): W((-6., y, 22.2), (-.2, y * .3, top), .42, .36); W((5.8, y, 22.2), (.2, y * .3, top), .42, .36); [B.tube([(0, y * .3, top - .1), (x, y, 23.6 if x > 0 else 22.4)], .045, PE, 6, s2) for x in (25.5, 15.5, -15.8)]; W((-3.2, y * .66, 26.6), (3., y * .66, 26.6), .26, .24)
    B.boite(SOL, -.7, .7, -.9, .9, top - .3, top + .15, PE, "xXyYzZ", t); B.tube([(0, 0, top), (0, 0, top + 2.6)], .035, PE, 6, s2); B.tube([(0, 0, top + 2.6), (0, 0, top + 2.8)], .08, LA_, 8)
    # winch house of ribbed sheet
    H = Halle(B, x0=-15.6, y0=-3., x1=-8.4, y1=3., he=25.4, hr=26.2, z0=22.5, bas=22.5, soub=.05, t=CREME, ti=CREME, mur="tole", ov=.15, og=.15, acier=GRIS); B.dedans.pop(); T = {c: [] for c in "snew"}; T["s"] = [(-13.6, -12.4, 23.5, 24.7), (-11.4, -10.2, 23.5, 24.7)]
    for c in "snew":
        r = H.F[c]; a0, a1 = H.bout(c); h = H.sous(c); B.nappe(r, a0, a1, 22.5, h, TO, CREME, "tole", T[c], rangs=(22.5, 24.)); [B.fenetre(r, *q, 3, 2, casse=0, prof=.06) for q in T[c]]; B.bloc(r, a0, a1, 22.5, 25.4, -.1, .05); B.boite(r, a0, a1, 22.5, 22.75, 0, .04, PE, "xXyYZ", t)
    H.toit(ON); B.signe(H.F["s"], "port", -14.9, -9.1, 24.7 - 1.55, 24.7 - 1.55 + .0) if 0 else None; B.panneau(H.F["s"], "lac", -12.0, 25.05, 2.6, GRIS, .06); B.boite(SOL, -16.6, -15.6, -1.2, 1.2, 22.5, 24.2, PE, "xXyYzZ", GRIS)
    # trolley, cab of glass, cables and hook beam
    B.boite(SOL, 12.6, 18.6, -1.7, 1.7, 20.35, 20.75, PE, "xXyYzZ", ROUGE); [B.tube([(x, y - .1, 20.95), (x, y + .1, 20.95)], .22, FE, 12) for x in (13.2, 18.) for y in (-1.75, 1.75)]; c = (16.2, -1.2, 18.4, 1.2, 18., 20.35)
    B.boite(SOL, c[0], c[2], c[1], c[3], 17.95, 18.1, PE, "xXyYzZ", s2); B.boite(SOL, c[0], c[2], c[1], c[3], 20.1, 20.35, PE, "xXyYzZ", CREME); [B.barre((x, y, 18.1), (x, y, 20.1), (1, 0, 0), .08, .08, PE, s2) for x in (c[0] + .04, c[2] - .04) for y in (c[1] + .04, c[3] - .04)]
    for r, a0, a1 in ((R((0, -1.2, 0), (1, 0, 0), (0, 0, 1)), c[0], c[2]), (R((0, 1.2, 0), (-1, 0, 0), (0, 0, 1)), -c[2], -c[0]), (R((c[2], 0, 0), (0, 1, 0), (0, 0, 1)), -1.2, 1.2)): B.face(r, [(a0 + .08, 18.1, -.04), (a1 - .08, 18.1, -.04), (a1 - .08, 20.1, -.04), (a0 + .08, 20.1, -.04)], VE); B.pres and B.boite(r, a0, a1, 18.95, 19.0, -.06, -.01, PE, "xXyYzZ", s2)
    B.pres and pupitre(B, 17.6, 0, 18.1, 90, 1.0, bute=False); B.pres and chaise(B, 16.8, 0, 18.1, 90); B.bloc(SOL, *[c[0], c[2], c[1], c[3], 17.95, 20.35])
    for x in (13.4, 15.6):
        for y in (-1.0, 1.0): B.tube([(x, y, 20.4), (x, y, 12.55)], .022, FE, 5)
    B.boite(SOL, 11.6, 17.4, -.35, .35, 12.0, 12.35, PE, "xXyYzZ", ROUGE); [B.boite(SOL, x - .16, x + .16, -1.22, 1.22, 11.92, 12.25, PE, "xXyYzZ", ROUGE) for x in (11.76, 17.24)]; B.boite(SOL, 13.2, 15.8, -1.05, 1.05, 12.35, 12.6, PE, "xXyYzZ", JAUNE); B.pres and [B.boite(SOL, x - .07, x + .07, y - .07, y + .07, 11.75, 11.95, FE, "xXyYz") for x in (11.76, 17.24) for y in (-1.15, 1.15)]; B.bloc(SOL, 11.6, 17.4, -1.3, 1.3, 11.9, 12.3, "xXyYzZ")
    # stairs to the first landing, its number and lamps
    B.escalier((-7.15, -4.5, .1), (0, 1), 9.2, 7.3, .90, t, s2, gardes=(1, 1)); B.tablier(-7.7, 4.7, -6.45, 6.4, 7.4, GR, t=s2); B.garde([(-7.65, 4.75, 7.4), (-7.65, 6.35, 7.4), (-6.45, 6.35, 7.4)], 1.05, t)
    n = B.seed % 3 + 1; f = R((0, -6.35, 0), (1, 0, 0), (0, 0, 1)); B.signe(f, "quai", -6.9 + .6, -5.05, 5.0, 5.5, .01) if 0 else None; f = R((0, -6.30, 0), (1, 0, 0), (0, 0, 1)); B.panneau(f, "valcendre", 0, 12.0, 2.4, t, .02); f2 = R((0, 6.30, 0), (-1, 0, 0), (0, 0, 1)); B.panneau(f2, "valcendre", 0, 12.0, 2.4, t, .02)
    for y in (-6.0, 6.0): B.hublot(R((6.4, 0, 0), (0, 1, 0), (0, 0, 1)), y, 7.8, f=1.6); B.hublot(R((-6.4, 0, 0), (0, -1, 0), (0, 0, 1)), -y, 9.8, f=1.2)
    if B.pres: B.tuyau([(-6.0, -5.55, 1.0), (-6.0, -5.55, 18.9)], .05, PE, GRIS, brides=False); B.cable((6.2, 6, 12.6), (6.2, -6, 12.6), .5, .02)
    f = R((-6.43, 0, 0), (0, -1, 0), (0, 0, 1)); B.panneau(f, "charge", 6.0, 2.6, .62, GRIS, .02); B.panneau(f, "tension", -6.0, 2.6, .5, GRIS, .02)
def conteneur(B, k="c_lignes", ouvert=False, rouille=0, t=0):
    """A box of 20 feet with true ribs, corner castings, doors with their bars. White: each one takes its paint in the game. ouvert: doors open on the west, wooden floor."""
    x0, x1, y0, y1, h = -3.05, 3.05, -1.2, 1.2, 2.59
    if B.loin: B.boite(SOL, x0, x1, y0, y1, 0, h, PE, "xXyYZ", t); return
    F = dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), e=(R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0)); q = 1 if B.pres else 0
    for x in (x0, x1):
        for y in (y0, y1): sx, sy = np.sign(x), np.sign(y); B.boite(SOL, min(x, x - sx * .10), max(x, x - sx * .10), min(y, y - sy * .10), max(y, y - sy * .10), .12, h - .12, PE, "xXyY", t); [B.boite(SOL, min(x + sx * .006, x - sx * .17), max(x + sx * .006, x - sx * .17), min(y + sy * .006, y - sy * .15), max(y + sy * .006, y - sy * .15), z, z + .12, PE, "xXyYzZ", t) for z in (0, h - .12)]
    for c, (r, a0, a1) in F.items():
        porte_ = c == "w"; B.boite(r, a0 + .1, a1 - .1, .02, .16, -.10, 0, PE, "yYzZ", t); B.boite(r, a0 + .1, a1 - .1, h - .12, h, -.08, 0, PE, "yYzZ", t)
        if porte_ and ouvert: continue
        if porte_:
            for u0, u1 in ((a0 + .10, -.008), (.008, a1 - .10)):
                B.boite(r, u0, u1, .17, h - .13, -.10, -.045, PE, "xXyYZ", t); q and [B.boite(r, u0 + .06, u1 - .06, z, z + .42, -.045, -.030, PE, "xXyYZ", t) for z in (.30, .85, 1.40, 1.95)]
                for u in (u0 + .22, u1 - .22):
                    q and B.tube([r.p(u, .14, .0), r.p(u, h - .10, .0)], .018, PE, 6, t); q and [B.boite(r, u - .05, u + .05, z, z + .09, -.045, .024, PE, "xXyYZ", t) for z in (.18, 1.0, h - .30)]
                    q and B.boite(r, u - .02, u + .26, 1.18, 1.21, .015, .035, PE, "xXyYZ", t)
        else: B.nappe(r, a0 + .10, a1 - .10, .15, h - .11, PE, t, "tole", dz=-.012, rangs=(.15, .7, 1.7)); 
        if ouvert and not porte_: B.nappe(r, a0 + .06, a1 - .06, .15, h - .05, PE, t, "tole", dz=-.030, envers=True, rangs=(.15, .9, 1.8))
        if k and c in "sn": L = Z[k][2] / Z[k][3]; hh = .42 if L > 8 else .50; B.signe(r, k, a1 - .35 - hh * L, a1 - .35, 1.88, 1.88 + hh, -.009); B.signe(r, "n%d" % (3 if c == "s" else 7), a0 + .3, a0 + .5, 2.0, 2.3, -.009)
        if q and rouille and c in "sn": B.signe(r, "rouille1", a0 + .9, a0 + 2.3, 1.2, 2.45, -.008); B.signe(r, "rouille2", a1 - 1.5, a1 - .8, .4, 1.8, -.008)
    r = R((0, 0, h - .02), (1, 0, 0), (0, 1, 0)); B.nappe(r, x0 + .05, x1 - .05, y0 + .05, y1 - .05, PE, t, "plat", rangs=(y0, 0), pas=1.5); B.boite(SOL, x0, x1, y0, y1, .02, .12, PE, "z", t); q and [B.boite(SOL, x - .18, x + .18, y0 - .004, y0 + .02, .03, .13, "ind_noir", "y") for x in (-.9, .9)]
    if ouvert:
        B.nappe(R((0, 0, h - .06), (1, 0, 0), (0, 1, 0)), x0 + .05, x1 - .05, y0 + .05, y1 - .05, PE, t, "plat", envers=True, rangs=(y0, 0), pas=1.5); n = 8 if q else 1; [B.boite(SOL, x0 + .02, x1 - .06, y0 + .05 + i * (y1 - y0 - .1) / n, y0 + .05 + (i + 1) * (y1 - y0 - .1) / n - .006, .12, .165, PL, "xZ", fil="x") for i in range(n)]
        B.dedans.append((x0 + .05, y0 + .03, x1 - .03, y1 - .03, .1, h)); B.lampes.append((1.6, 0, 2.3, (1.2, .9, .6), 7., False)); B.pres and B.tube([(1.6, 0, 2.50), (1.6, 0, 2.36)], .05, LA_, 8)
        for e in (-1, 1):                                 # the doors, open wide
            d = R((x0, e * (y1 - .02), 0), (-math.sin(.12), e * math.cos(.12), 0), (0, 0, 1)); B.boite(d, 0, 1.12, .17, h - .13, -.03, .03, PE, "xXyYzZ", t); q and [B.tube([d.p(u, .14, .055 * -e), d.p(u, h - .1, .055 * -e)], .018, PE, 6, t) for u in (.3, .8)]; B.bloc(d, 0, 1.12, .17, h - .13, -.03, .03)
        for c in "sne": r_, a0, a1 = F[c]; B.bloc(r_, a0, a1, 0, h, -.07, 0)
        B.bloc(SOL, x0, x1, y0, y1, h - .08, h, "zZxXyY"); B.bute([(x0, y0, .165), (x1, y0, .165), (x1, y1, .165), (x0, y1, .165)]); B.bute([(x0 - .55, y0, -.02), (x0, y0, .165), (x0, y1, .165), (x0 - .55, y1, -.02)]); B.boite(R((x0 - .55, 0, -.02), N3(V3(.55, 0, .185)), (0, 1, 0)), 0, .57, -1.0, 1.0, -.03, 0, LM, "xXyYZ")
        caisse(B, 1.9, .55, .165, 0, 1.1, .75, .8, k="n4", couche="near"); caisse(B, 2.4, -.65, .165, 90, .9, .7, .7, couche="near"); sacs(B, .3, .62, .165, 0, 2, 2, 4, .56, .36, pal=False, couche="near"); extincteur(B, F["n"][0], .6, .9) if 0 else None
    else: B.bloc(SOL, x0, x1, y0, y1, 0, h, "xXyYzZ")
def cabine(B, etages=1, t=CREME, tc=BLEU, bureau="chantier", y0=-1.3, y1=1.3, d0=.63, d1=1.58, enseigne=None, haute=False):
    """A site cabin on its frame, one or two high, with its outside stairs."""
    x0, x1 = -3., 3.; F = lambda: dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), e=(R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0))
    B.boite(SOL, x0 + .1, x1 - .1, y0 + .1, y1 - .1, -1.4, .10, BE, "xXyY"); B.bloc(SOL, x0, x1, y0, y1, -1.4, .26, "xXyY")
    for e in range(etages):
        z = .26 + 2.64 * e; hc = 2.34; top = z + hc + .12; T = dict(s=[(d0, d1, z, z + 2.08), (-2.30, -.98, z + .87, z + 1.93)], n=[(-.70, .66, z + .87, z + 1.93)] if not haute or e == 0 else [(-2.4, 2.4, z + .80, z + 1.98)], e=[], w=[])
        if haute and e: T["e"] = [(y0 + .35, y1 - .35, z + .80, z + 1.98)]; T["w"] = [(-y1 + .35, -y0 - .35, z + .80, z + 1.98)]; T["s"] = [(d0, d1, z, z + 2.08), (-2.6, .3, z + .80, z + 1.98)]
        for c, (r, a0, a1) in F().items():
            for q in T[c]:
                if q[2] > z: B.fenetre(r, *q, max(2, round((q[1] - q[0]) / .65)), 1 if haute and e else 2, t=GRIS, prof=.05, casse=.0 if haute else .08, appui=PE, ep=.05); B.cadre(r, *q, .05, .03, PE, tc)
            B.boite(r, a0, a1, z - .16, z, -.10, .03, PE, "xXyYZ", tc); B.boite(r, a0, a1, top - .16, top, -.10, .03, PE, "xXyYZ", tc); [B.boite(r, u, u + .10, z, top - .16, -.10, .03, PE, "xXZ", tc) for u in (a0, a1 - .10)]
            if B.loin: B.nappe(r, a0, a1, z, top, TO, t, "plat"); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T[c]]; continue
            B.nappe(r, a0 + .1, a1 - .1, z, top - .16, TO, t, "tole", T[c], amp=.022, rangs=(z, z + .5, z + 1.4)); B.nappe(r, a0, a1, z, top - .1, PE, CREME, "plat", T[c], dz=-.075, envers=True, rangs=(z, z + 1.1), pas=1.2); [B.tableau(r, *q, .08, PE, tc, q[2] > z) for q in T[c]]
            X = sorted([a0, *[v for q in T[c] for v in q[:2] if q[2] <= z], a1]); [B.bloc(r, X[i], X[i + 1], z - .1, top, -.08, .03) for i in range(0, len(X), 2)]; [B.bloc(r, q[0], q[1], q[3], top, -.08, .03) for q in T[c] if q[2] <= z]
            if c == "s": B.porte(r, d0, d1, z, z + 2.08, tc, 105, 1, hublot=True)
        B.dalle(x0 + .05, y0 + .05, x1 - .05, y1 - .05, z, LM if haute else PL, 1.3); B.boite(SOL, x0, x1, y0, y1, top - .05, top, PE, "Z", GRIS); B.nappe(R((0, 0, top - .10), (1, 0, 0), (0, 1, 0)), x0, x1, y0, y1, PE, CREME, "plat", envers=True, rangs=(y0, 0), pas=1.5) if not B.loin else None; B.bute([(x0, y1, top - .1), (x1, y1, top - .1), (x1, y0, top - .1), (x0, y0, top - .1)]); B.bute([(x0, y0, top), (x1, y0, top), (x1, y1, top), (x0, y1, top)])
        if B.loin: continue
        B.dedans.append((x0 + .08, y0 + .08, x1 - .08, y1 - .08, z - .1, top - .08)); B.lampes.append((-.6, (y0 + y1) / 2, top - .28, (1.5, 1.15, .75), 6., False)); B.pres and B.tour((-.6, (y0 + y1) / 2, top - .11), [(.0, -.09), (.12, -.07), (.15, 0)], LA_, 10)
        cap = haute and e; ym = y1 - .42                       # what one finds there
        if cap: pupitre(B, -1.0, y1 - .46, z, 0, 2.4, MACHINE); chaise(B, -1.0, y1 - 1.25, z, 180); table(B, 2.45, y1 - .75, z, 90, 1.1, .7); B.signe(sols(2.45, y1 - .75, z + .765, 90), "carte", -.5, .5, -.25, .25); chaise(B, 2.0, y1 - .5, z, 90) if 0 else None
        else: table(B, -2.15, y1 - .43, z, 0, 1.3, .62, .74); chaise(B, -2.1, y1 - 1.05, z, 170); casiers(B, 2.62, (y0 + y1) / 2 + .25, z, -90, 3, GRIS, 1.75)
        fn = R((0, y1 - .08, 0), (1, 0, 0), (0, 0, 1)); B.panneau(fn, "tableau" if e == 0 else "carte", 1.45 if not cap else -9, z + 1.4, .95, BRUN, .015) if not cap else None; fw = R((x0 + .08, 0, 0), (0, 1, 0), (0, 0, 1)); not cap and B.signe(fw, "affiche%d" % (1 + e), y0 + .4, y0 + .8, z + 1.0, z + 1.58); extincteur(B, R((0, y0 + .08, 0), (-1, 0, 0), (0, 0, 1)), -.35, z + .55)
        if B.pres and not cap: carton(B, .4, y1 - .35, z, 8, .55, .4, .35); B.tour((-2.55, y1 - .4, z + .74), [(.05, 0), (.05, .12), (0, .12)], PE, 8, ROUGE); B.boite(sols(-2.0, y1 - .42, z + .74, 6), -.16, .16, -.11, .11, 0, .02, PE, "xXyYZ", CREME)
    if B.loin: return
    r = F()["s"][0]; B.signe(r, "rouille2", 2.0, 2.5, .3, 1.8, .032); 
    if etages == 1:                                      # a step of chequer plate in front of the door
        B.boite(SOL, .5, 1.72, y0 - .80, y0 - .03, .16, .22, LM, "xXyYzZ"); [B.boite(SOL, x - .03, x + .03, y - .03, y + .03, -1.2, .16, PE, "xXyY", tc) for x in (.55, 1.67) for y in (y0 - .75, y0 - .1)]; B.boite(SOL, .55, 1.67, y0 - 1.10, y0 - .80, .0, .08, LM, "xXyYzZ"); B.bute([(.5, y0 - 1.25, -.04), (1.72, y0 - 1.25, -.04), (1.72, y0 - .45, .24), (.5, y0 - .45, .24)]); B.bute([(.5, y0 - .45, .24), (1.72, y0 - .45, .24), (1.72, y0 + .05, .26), (.5, y0 + .05, .26)])
    else:
        B.boite(SOL, .5, 1.72, y0 - .78, y0 - .03, .16, .22, LM, "xXyYzZ"); B.bute([(.5, y0 - .95, -.04), (1.72, y0 - .95, -.04), (1.72, y0 - .3, .24), (.5, y0 - .3, .24)]); B.bute([(.5, y0 - .3, .24), (1.72, y0 - .3, .24), (1.72, y0 + .05, .26), (.5, y0 + .05, .26)])
        yy = y0 - .53; B.escalier((-3.6, yy, -.1), (1, 0), 3.8, 2.96, .92, JAUNE, tc, gardes=(0, 1)); B.tablier(.2, y0 - 1.0, 3.0, y0 - .03, 2.86, GR, t=tc); B.garde([(.2, y0 - .98, 2.86), (2.97, y0 - .98, 2.86), (2.97, y0 - .05, 2.86)], 1.05, JAUNE); [B.barre((x, y0 - .95, -1.2), (x, y0 - .95, 2.72), (1, 0, 0), .09, .09, PE, tc) for x in (2.95,)]; B.bloc(SOL, 2.9, 3.0, y0 - 1.0, y0 - .9, -1.2, 2.72, "xXyY"); B.barre((1.75, y0 - .95, 2.72), (2.95, y0 - .95, 1.6), (0, 1, 0), .06, .06, PE, tc) if 0 else None
        B.panneau(r, "casque", 2.3, 4.2, .42, GRIS, .035)
    if enseigne: B.panneau(r, enseigne, -.4, .26 + 2.64 * etages + .22, 4.2, SOMBRE, .05, False) if etages > 1 else B.panneau(r, enseigne, -1.6, 2.48, 1.9, SOMBRE, .035)
    B.hublot(r, .35, 2.2, f=.8)
    top = .26 + 2.64 * (etages - 1) + 2.46
    if haute:                                            # mast, flag, radar bar, horn
        B.tube([(-2.5, y1 - .3, top), (-2.5, y1 - .3, top + 4.2)], .04, PE, 8, CREME); B.tube([(-2.9, y1 - .3, top + 3.0), (-2.1, y1 - .3, top + 3.0)], .025, PE, 6, CREME); B.tour((1.9, .8, top), [(.10, 0), (.10, .5), (.16, .5), (.16, .7), (0, .72)], PE, 10, GRIS); B.boite(sols(1.9, .8, top + .74, 25), -.85, .85, -.07, .07, 0, .13, PE, "xXyYzZ", CREME); B.pres and [B.cable((-2.5, y1 - .3, top + 4.1), p, 0, .006) for p in ((-.6, y1 - .2, top), (-2.9, y0 + .2, top))]; fl = R((-2.5, y1 - .3, top + 3.35), (1, 0, 0), (0, 0, 1)); B.pres and [B.face(fl, [(.04 + k * .22, .0, .05 * math.sin(k * 1.3)), (.04 + (k + 1) * .22, .0, .05 * math.sin((k + 1) * 1.3)), (.04 + (k + 1) * .22, .62, .05 * math.sin((k + 1) * 1.3 + .3)), (.04 + k * .22, .62, .05 * math.sin(k * 1.3 + .3))][::g], TI, BLEU if k < 2 else CREME) for k in range(4) for g in (1, -1)]
    B.boite(SOL, x0 + .3, x0 + 1.15, y1 + .03, y1 + .34, top - 1.1, top - .5, PE, "xXyYzZ", CREME) if not haute else None
    B.tuyau([(2.7, y0 - .06, top - .05), (2.7, y0 - .06, .1)], .035, PE, GRIS, brides=False)
def P(k, f, pied, **o): return dict(vieux=k, f=f, pied=pied, butin=AV.get(k), **o)
Cy = (-3.05, -1.2, 3.05, 1.2)
PIECES = dict(
    quai_ind_1=P("quai", quai, (-11.9, -27, 11.9, 27)), quai_ind_2=P("quai", lambda B: quai(B, 2), (-11.9, -27, 11.9, 27)), jetee_ind=P("jetee", jetee, (-1.5, -9, 1.5, 9)),
    grue_quai_ind=P("grue_quai", grue, (-7.5, -6.5, 7.5, 6.5)),
    conteneur_ind_a=P("conteneur_a", lambda B: conteneur(B, "c_lignes"), Cy), conteneur_ind_b=P("conteneur_b", lambda B: conteneur(B, "c_fret", rouille=1), Cy), conteneur_ind_c=P("conteneur_c", lambda B: conteneur(B, "c_mera", rouille=1), Cy),
    conteneur_ouvert_ind=P("conteneur_ouvert", lambda B: conteneur(B, "c_fret", True, 1, 0), Cy),
    prefa_ind_1=P("prefa", lambda B: cabine(B, 1, CREME, BLEU), (-3, -1.3, 3, 1.3)), prefa_ind_2=P("prefa", lambda B: cabine(B, 1, OLIVE, SOMBRE, enseigne="camp"), (-3, -1.3, 3, 1.3)),
    prefa_double_ind_1=P("prefa_double", lambda B: cabine(B, 2, CIEL, GRIS, y0=-.5, y1=2.1, d0=.63, d1=1.58, enseigne="port", haute=True), (-3, -.5, 3, 2.1)),
    prefa_double_ind_2=P("prefa_double", lambda B: cabine(B, 2, CREME, ROUGE, y0=-.5, y1=2.1), (-3, -.5, 3, 2.1)), prefa_double_ind_3=P("prefa_double", lambda B: cabine(B, 2, OLIVE, SOMBRE, y0=-.5, y1=2.1), (-3, -.5, 3, 2.1)),
)
