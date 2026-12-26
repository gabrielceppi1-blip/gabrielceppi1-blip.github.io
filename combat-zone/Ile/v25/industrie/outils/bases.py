"""The military places of the valley (Camp Valtour, 3e bataillon de montagne: invented): hangar, barracks, huts, bunkers, watch towers, radar, landing pads, tents, sandbags."""
from halles import *
from objets import *
AV = json.load(open(S + "/plus21/butin_2.json"))
def P(k, f, pied, **o): return dict(vieux=k, f=f, pied=pied, butin=AV.get(k), **o)
# ---------- hangar with a round roof ----------
PH = [("s", -9.67, -8.37, 2.23), ("s", 8.38, 9.68, 2.23), ("n", -9.67, -8.37, 2.23), ("e", -5.42, 5.43, 6.5), ("w", -5.42, 5.43, 6.5)]
def hangar(B, t=OLIVE, num=1, ti=CREME, tp=OLIVE, atelier=False):
    """32 x 34.6 m: walls of sheet on a concrete foot, five lattice arches, sliding doors 11 m wide on both ends, two galleries."""
    X, Y, he, hr, z0 = 15.8, 17.25, 8.4, 13.6, .1; B.k_mil = True; ac = SOMBRE; rr = ((Y ** 2) + (hr - he) ** 2) / (2 * (hr - he)); zc = hr - rr; zt = lambda y: zc + math.sqrt(max(0, rr * rr - min(abs(y), Y + .4) ** 2)); B.dedans.append((-X + .1, -Y + .1, X - .1, Y - .1, -.3, hr + .3))
    F = dict(s=R((0, -Y, 0), (1, 0, 0), (0, 0, 1)), n=R((0, Y, 0), (-1, 0, 0), (0, 0, 1)), e=R((X, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-X, 0, 0), (0, -1, 0), (0, 0, 1))); lo = lambda c, a, b: (a, b) if c in "se" else (-b, -a)
    FH = [(c, a, b, 6.65, 8.05) for c in "sn" for a, b in ((-14.75, -11.5), (-4.25, -1.0), (1.0, 4.25), (11.5, 14.75))]
    for c in "snew":
        r = F[c]; a0, a1 = (-X, X) if c in "sn" else (-Y, Y); H = (lambda a: he) if c in "sn" else (lambda a: zt(a) - .05); T = [(*lo(c, p[1], p[2]), z0, z0 + p[3]) for p in PH if p[0] == c]; T2 = T + [(*lo(c, f[1], f[2]), f[3], f[4]) for f in FH if f[0] == c]; zs = 1.15
        if B.loin:
            B.nappe(r, a0, a1, -1.9, he, TO, t, "plat"); c in "ew" and [B.face(r, [(u0, he), (u1, he), (u1, zt(u1)), (u0, zt(u0))], TO, t) for u0, u1 in zip(np.linspace(-Y, Y, 9)[:-1], np.linspace(-Y, Y, 9)[1:])]; [B.face(r, [(q[0], q[2], .03), (q[1], q[2], .03), (q[1], q[3], .03), (q[0], q[3], .03)], "ind_noir") for q in T2]; B.boite(r, a0, a1, -1.9, 1.15, 0, .05, BE, "YZ"); continue
        B.nappe(r, a0, a1, -1.9, zs, BE, 0, "plat", T, dz=.06, rangs=(-1.9, 0, .5), pas=1.4); B.nappe(r, a0, a1, z0, zs, BE, 0, "plat", T, dz=-.18, envers=True, rangs=(0, .6), pas=1.8); pg = sorted([a0, *[v for q in T for v in q[:2]], a1]); pl = [(pg[i], pg[i + 1]) for i in range(0, len(pg), 2)]
        [B.boite(r, u0, u1, zs - .03, zs, -.18, .08, BE, "Yy") for u0, u1 in pl]; Tz = [(q[0], q[1], min(q[2], zs - .01) if q[2] < 1 else q[2], q[3]) for q in T2]
        if c in "ew":                                    # the round top is cut in strips
            B.nappe(r, a0, a1, zs, H, TO, t, "tole", Tz, rangs=(zs, zs + .8, 8.4)); B.nappe(r, a0, a1, zs, H, TO, ti, "tole", Tz, dz=-.012, envers=True, rangs=(zs,))
        else: B.nappe(r, a0, a1, zs, he, TO, t, "tole", Tz, rangs=(zs, zs + .8)); B.nappe(r, a0, a1, zs, he, TO, ti, "tole", Tz, dz=-.012, envers=True, rangs=(zs,))
        for u0, u1 in pl: B.bloc(r, u0, u1, -1.9, he, -.18, .06, "xXyYZz")
        for q in T: B.bloc(r, q[0], q[1], q[3], he, -.18, .06)
        if c in "ew": W = np.linspace(-Y, Y, 13); [B.bute([r.p(a, he - .01, d), r.p(b, he - .01, d), r.p(b, zt(b), d), r.p(a, zt(a), d)][::g]) for a, b in zip(W[:-1], W[1:]) for d, g in ((0, 1), (-.1, -1))]
        if B.pres:
            for z in np.arange(2.4, he if c in "sn" else hr - .8, 1.9):
                w = Y if z < he else math.sqrt(max(0, rr * rr - (z + .2 - zc) ** 2)); Xs = (a0 + .1, a1 - .1) if c in "sn" else (-w + .1, w - .1); cut = sorted((q[0] - .1, q[1] + .1) for q in T2 if q[2] - .1 < z < q[3] + .1); u = Xs[0]
                for c0, c1 in cut + [(Xs[1], Xs[1])]: c0 - u > .3 and B.profil(r.p(u, z, -.09), r.p(c0, z, -.09), r.y, [(-.045, -.08), (.045, -.08), (.045, -.06), (-.03, -.06), (-.03, .06), (.045, .06), (.045, .08), (-.045, .08)], PE, ac); u = max(u, c1)
    for f in FH: B.fenetre(F[f[0]], *lo(f[0], f[1], f[2]), f[3], f[4], 5, 2, t=ac, prof=.08, appui=PE); B.loin or B.cadre(F[f[0]], *lo(f[0], f[1], f[2]), f[3], f[4], .07, .045, PE, tp)
    # roof: sheets that turn with the arch
    n = 10 if not B.loin else 6; Yv = [-(Y + .4) + 2 * (Y + .4) * i / n for i in range(n + 1)]; dl = 0
    for i in range(n):
        a, b = Yv[i], Yv[i + 1]; za, zb = zt(a) if abs(a) <= Y else he - .10, zt(b) if abs(b) <= Y else he - .10; p, q = V3(0, a, za), V3(0, b, zb); L = np.linalg.norm(q - p); up = (q - p) / L; j = [(-9.6, -6.2, .5, L - .5), (6.2, 9.6, .5, L - .5)] if i in (3, 6) and not B.loin else []; r = R((0, a, za), (1, 0, 0), up); Hh = Halle.__new__(Halle); Hh.B = B; Hh.tc = tp
        B.nappe(r, -X - .4, X + .4, 0, L, TO, t, "tole", j, dz=.035, rangs=(0,), dec=(0, dl)); B.loin or B.nappe(r, -X - .4, X + .4, 0, L, ON, 0, "plat", j, dz=-.012, envers=True, rangs=(0,), dec=(0, dl), pas=1.4); dl += L; B.bute([r.p(-X - .4, 0), r.p(X + .4, 0), r.p(X + .4, L), r.p(-X - .4, L)]); B.bute([r.p(-X - .4, L, -.05), r.p(X + .4, L, -.05), r.p(X + .4, 0, -.05), r.p(-X - .4, 0, -.05)]); [Hh.verriere(r, *q_) for q_ in j]
        B.loin or [B.boite(r, u, u + .06, 0, L, -.16, .05, PE, "xXYyZz", tp) for u in (-X - .44, X + .38)]; B.pres and [B.barre(r.p(-X + .1, y, -.10), r.p(X - .1, y, -.10), r.z, .07, .12, PE, ac, False) for y in ((.05, L / 2) if not j else (.05,))]
    for y in (-Y - .4, Y + .4): B.loin or B.tube([(-X - .4, y, he - .2), (X + .4, y, he - .2)][::1 if y < 0 else -1], .09, ON, 8, 0, a0=math.pi / 2, a1=1.5 * math.pi, ref=(0, 0, 1))
    if B.loin: [B.boite(F[c], *lo(c, a, b), .12, 6.75, .06, .14, TO, "xXyYZ", tp) for c in "ew" for a, b in ((-11., -5.5), (5.5, 11.))]; B.signe(F["w"], "camp", -3.4, 3.4, 8.1, 9.37, .06); B.signe(F["e"], "camp", -3.4, 3.4, 8.1, 9.37, .06); return
    # five arches of lattice on their posts
    for x in (-10.4, -5.2, 0., 5.2, 10.4):
        W = [-(Y - .35) + 2 * (Y - .35) * i / 14 for i in range(15)]; o = [(x, y, zt(y) - .26) for y in W]; g = [(x, y * .955, zt(y) - .26 - .72 + .12 * (abs(y) / Y) ** 2) for y in W]
        for i in range(14):
            B.barre(o[i], o[i + 1], (0, 0, 1), .13, .12, PE, ac, False); 0 < i < 13 and B.barre(g[i], g[i + 1], (0, 0, 1), .11, .10, PE, ac, False); B.corn(o[i + 1] if i % 2 else o[i], g[i] if i % 2 else g[i + 1], (1, 0, 0), .06, PE, ac); B.pres and 0 < i < 14 and B.corn(o[i], g[i], (1, 0, 0), .05, PE, ac)
        for y in (-Y + .42, Y - .42): B.poteau(x if abs(x) != 10.4 or 1 else x, y, z0, he - .12, "y", .34, .20, ac); s_ = np.sign(y); B.barre((x, y, he - 1.6), g[1 if y < 0 else 13], (1, 0, 0), .10, .10, PE, ac)
    for x in (-15.3, 15.3): [B.poteau(x, y, z0, zt(y) - .3, "x", .26, .16, ac) for y in (-16.8, -11.4, 11.4, 16.8)]
    # the great doors on their two rails
    for c in "ew":
        r = F[c]
        for a, b in ((-11., -5.5), (5.5, 11.)): B.vantail(r, a, b, .12, 6.75, TO, tp, ac, z=.07); B.signe(r, "ecusson", (a + b) / 2 - .8, (a + b) / 2 + .8, 3.6, 5.2, .15)
        B.rail_porte(r, -11.1, 11.1, 6.84, .12); B.panneau(r, "camp", 0, 8.75, 6.8, ac, .06); B.hublot(r, -5.0 - 6.6, 4.4, f=1.6); B.hublot(r, 11.6, 4.4, f=1.6); B.ipe(r.p(-5.7, 6.62, -.02), r.p(5.7, 6.62, -.02), r.y, .24, .16, PE, ac); B.panneau(r, "zone", -13.6, 2.2, 2.4, GRIS, .03)
    for c, a, b, k in (("s", -9.67, -8.37, 1), ("s", 8.38, 9.68, 1), ("n", 8.37, 9.67, -1)): B.porte(F[c], a, b, .1, 2.33, tp, 110, k); B.hublot(F[c], a - .4, 2.6)
    for c, k, a0, a1, z0_, z1 in (("s", "rouille1", -13.6, -12., 4.8, 6.6), ("s", "rouille2", 2., 3., 4.6, 6.6), ("n", "rouille1", -3.4, -1.8, 4.8, 6.6), ("n", "noir", 12., 13.5, 4.4, 6.6), ("s", "fissure", -5., -2.4, .1, 1.1)): B.signe(F[c], k, a0, a1, z0_, z1, .065 if z1 < 2 else .012)
    # floor
    B.dalle(-X + .02, -Y + .02, X - .02, Y - .02, z0, DA, 1.35)
    for c in "snew":
        for p in PH:
            if p[0] == c: a0, a1 = lo(c, p[1], p[2]); B.boite(F[c], a0, a1, -.5, z0, -.10, .36, BE, "xXYZ"); B.bute([F[c].p(a0, -.02, .8), F[c].p(a1, -.02, .8), F[c].p(a1, z0, .3), F[c].p(a0, z0, .3)]); B.bute([F[c].p(a0, z0, .36), F[c].p(a1, z0, .36), F[c].p(a1, z0, -.05), F[c].p(a0, z0, -.05)])
    z = z0 + .006; [B.ligne(-15.4, y, 15.4, y, z, .12, "jaune") for y in (-5.3, 5.3)]; B.ligne(-15.4, 0, 15.4, 0, z, .10, "blanc"); [B.ligne(x, -12.6, x, -5.3, z, .10, "blanc") for x in (-10.6, -3.6, 3.4)]; [B.au_sol("n%d" % (i + 1), x, -6.6, 1.0, 1.5, 0, z) for i, x in enumerate((-7.1, -.1, 6.9))]; [B.au_sol("hachures", x, y, 4., .9, 0, z) for x in (-12.6, 12.6) for y in (-6.1, 6.1)]
    for x, y, w, l, a, k in ((-7, -9, 3, 2.6, 0, "huile1"), (.2, -10, 2.4, 2., 40, "huile2"), (6.6, -9.4, 3., 2.2, 80, "huile1"), (-4., 8., 2.4, 2., 20, "huile2"), (9., 9., 2.6, 2.4, 0, "huile1")): B.au_sol(k, x, y, w, l, a, z, .005)
    [B.au_sol("pneus", x, y, 9., 1., a, z, .004) for x, y, a in ((-6.2, -1.4, 4), (-5.9, 1.2, 4), (6.4, -.9, -5), (6.8, 1.5, -5), (-7.6, -7.4, 86), (-6.3, -7.4, 86))]; [B.au_sol("huile1", x, y, w, l, a, z, .007, "ind_flaque") for x, y, w, l, a in ((-12.8, 1.8, 3.4, 2.2, 10), (13., -2., 3., 2., 60), (2.6, 3.4, 2.6, 1.8, 20))]; [B.au_sol("fissure", x, y, 3.4, 2.4, a, z, .005) for x, y, a in ((-1., 6.8, 30), (11., -9., 200), (-11., -14.4, 0))]
    [B.lampe(x, y, zt(y) - 1., 7.6, t, 9.5, .38, 17., (1., .82, .58)) for x in (-7.8, 7.8) for y in (-8.5, 0, 8.5)]; [B.lampe(x, y, 3.6, 3.15, t, 1.4, .22, 8.) for x in (-12.2, -4.2, 3.4) for y in (-15., 15.)]
    # galleries, stairs, the glass office of the workshop
    for s_ in (-1, 1):
        ya, yb = (-16.95, -12.85) if s_ < 0 else (12.85, 16.95); ye = -12.85 if s_ < 0 else 12.85; B.tablier(-15.4, min(ya, yb), 9.0, max(ya, yb), 3.8, LM, t=ac); [B.poteau(x, ye - s_ * -.08 if 0 else ye + s_ * .08, z0, 3.66, "x", .2, .16, ac) for x in (-15.2, -10.4, -5.2, 0., 5.2, 8.9)]; B.ipe((-15.4, ye + s_ * .08, 3.54), (9., ye + s_ * .08, 3.54), (0, 0, 1), .26, .15, PE, ac); B.garde([(-15.35, ye, 3.8), (9.0, ye, 3.8)][::1], 1.08, JAUNE)
        ys = -15.75 if s_ < 0 else 15.75; B.garde([(9.0, ye, 3.8), (9.0, ys - s_ * .80, 3.8)], 1.08, JAUNE); B.escalier((15.2, ys, .1), (-1, 0), 6.2, 3.7, 1.4, JAUNE, ac, gardes=(1, 0) if s_ < 0 else (0, 1)); B.signe(R((0, ye - .02 * 1, 0), (1, 0, 0), (0, 0, 1)) if s_ > 0 else R((0, ye + .02, 0), (-1, 0, 0), (0, 0, 1)), "lignes_s", -1.0, 0., 3.42, 3.78, .02)
    bureau_vitre(B, -15.2, 13.0, -9.2, 16.9, 3.8, 2.7, ("e", 13.3, 14.3), t, ("s", "e")); table(B, -12.4, 15.2, 3.8, 0, 2.4, 1.3); B.signe(sols(-12.4, 15.2, 4.565), "carte", -1.05, 1.05, -.52, .52, .004); [chaise(B, x, y, 3.8, a) for x, y, a in ((-13.2, 14.1, 180), (-11.6, 16.2, 0))]; armoire_elec(B, -14.95, 15.4, 3.8, 90, 1.6, 1.9, .4); casiers(B, -11.2, 16.65, 3.8, 0, 5, OLIVE) if 0 else None; B.lampes.append((-12.4, 15., 6.2, (2.4, 1.9, 1.3), 7., False)); B.pres and B.tour((-12.4, 15., 6.46), [(0, -.09), (.14, -.07), (.17, 0)], LA_, 10)
    # work: benches, racks of shells, drums, crates in order
    etabli(B, -12.6, 16.6, .1, 0, 3.0, t=OLIVE); etabli(B, -6.6, 16.6, .1, 0, 3.0, t=OLIVE); etagere(B, -9.6, 16.65, .1, 0, 2.2, .5, t=OLIVE); etagere(B, -3.6, 16.65, .1, 0, 2.2, .5, t=OLIVE); casiers(B, 1.8, 16.6, .1, 0, 8, OLIVE); casiers(B, -14.2, -16.6, 3.8, 180, 5, OLIVE)
    rack(B, 2.6, -16.0, .1, 0, 5.4, 1.0, haut=3.2, niv=(.12, 1.75), t=OLIVE, tl=JAUNE); rack(B, -6.0, -16.0, .1, 0, 5.4, 1.0, haut=3.2, niv=(.12, 1.75), t=OLIVE, tl=JAUNE)
    for x, y, a, n_, k in ((2.1, 15.2 - 1.8, 0, 2, None), (4.6, 15.2 - 1.9, 0, 1, "ecusson"), (3.0, 10.0, 0, 2, "ecusson"), (-6.5, -10.2, 90, 1, "n4"), (-4.4, -10.1, 90, 2, "ecusson"), (-14.1, -14.9, 0, 2, None), (-11.6, -15.0, 0, 1, "n2")):
        palette(B, x, y, .1, a); [caisse(B, x, y, .244 + i * .80, a, 1.18 - i * .08, .80, .78, OLIVE, k) for i in range(n_)]
    caisse(B, 0., -15., 3.8, 0, 1.2, .8, .55, OLIVE); [fut(B, x, y, .1, OLIVE if (i % 3) else ROUGE) for i, (x, y) in enumerate(((13.6, 9.2), (14.25, 9.2), (13.6, 9.85), (14.25, 9.85), (13.9, -9.2), (14.55, -9.2)))]; chariot(B, 10.6, 9.4, .1, 140, OLIVE, 1); diable(B, 6.4, 16.6, .1, 0)
    mur_sacs(B, [(-14.6, -7.6), (-12.2, -7.6)], 1.1, .1); mur_sacs(B, [(12.0, 7.6), (14.6, 7.6)], 1.1, .1)
    # a turbine on its cradle in the middle bay, a hoist above it
    B.couche = "meuble"; c = (0., 9.6, 1.25); [B.boite(SOL, x - .06, x + .06, 9.0, 10.2, .1, .95, PE, "xXyYZ", JAUNE) for x in (-1.1, 1.1)] if 0 else None
    B.tube([(-1.5, 9.6, 1.35), (-1.2, 9.6, 1.35), (-1.0, 9.6, 1.35), (.4, 9.6, 1.35), (.9, 9.6, 1.35), (1.5, 9.6, 1.35)], [.50, .58, .52, .48, .36, .30], PQ, 18); B.tube([(-1.5, 9.6, 1.35), (-1.45, 9.6, 1.35)], [.50, .10], FE, 18); [B.tube([(x, 9.6, 1.35), (x + .06, 9.6, 1.35)], .60 if x < 0 else .50, PE, 18, GRIS) for x in (-1.2, -.2, .42)]; [B.barre((x, 9.6 + e * .7, .1), (x, 9.6 + e * .35, .98), (1, 0, 0), .09, .09, PE, JAUNE) for x in (-1.1, .7) for e in (-1, 1)]; [B.barre((x, 8.9, .16), (x, 10.3, .16), (0, 0, 1), .1, .1, PE, JAUNE) for x in (-1.1, .7)]; [B.barre((-1.3, y, .16), (1.1, y, .16), (0, 0, 1), .1, .1, PE, JAUNE) for y in (8.95, 10.25)]; B.pres and [B.tuyau([(-.9 + i * .3, 9.6 - .54, 1.2), (-.9 + i * .3, 9.6 - .60, 1.62), (.2 + i * .1, 9.6 - .52, 1.7)], .025, FE, brides=False, n=6) for i in range(4)]; B.bloc(SOL, -1.55, 1.55, 8.95, 10.25, .1, 1.95); B.couche = "near"
    for f, a in ((R((0, -Y + .19, 0), (-1, 0, 0), (0, 0, 1)), 7.9), (R((0, Y - .19, 0), (1, 0, 0), (0, 0, 1)), -7.9), (R((0, -Y + .19, 0), (-1, 0, 0), (0, 0, 1)), -10.2)): extincteur(B, f, a); B.panneau(f, "fumer", a, 1.95, .36, GRIS, .012)
    B.tuyau([(-15.2, 16.6, .1), (-15.2, 16.6, 7.2), (15.2, 16.6, 7.2)], .07, PE, ROUGE); B.tuyau([(-15.2, -16.6, 7.2), (15.2, -16.6, 7.2), (15.2, -16.6, .1)], .07, PE, GRIS)
def hangar_loin(t, num): return None
# ---------- timber watch tower ----------
def mirador(B, t=OLIVE):
    """A tower of larch: four legs with braces, platform at 5.4 m closed by planks and sandbags, roof of sheet, straight stairs."""
    L = 1.55; Zp = 5.4
    for x in (-L, L):
        for y in (-L, L): B.boite(R((x, y, 0), (1, 0, 0), (0, 1, 0)), -.11, .11, -.11, .11, -1., 7.9, PO, "xXyY"); B.boite(SOL, x - .22, x + .22, y - .22, y + .22, -1, .12, BE, "xXyYZ"); B.bloc(SOL, x - .11, x + .11, y - .11, y + .11, -1, 7.9, "xXyY")
    for z0, z1 in ((.4, 2.6), (2.8, 5.0)):
        for s_ in (-1, 1):
            for a, b in ((((-L, s_ * (L + .13), z0), (L, s_ * (L + .13), z1)),) if z0 > 1 else ()) + (((s_ * (L + .13), -L, z0), (s_ * (L + .13), L, z1)),): B.barre(a, b, (0, 0, 1), .05, .16, PL); z0 < 1 and (B.bute_barre(a, b), B.bute_barre((a[0], b[1], z0), (a[0], a[1], z1))); B.pres and B.barre((a[0] if a[0] == b[0] else b[0], a[1] if a[1] == b[1] else b[1], z0 + .0), (b[0] if a[0] == b[0] else a[0], b[1] if a[1] == b[1] else a[1], z1), (0, 0, 1), .05, .16, PL)
    for y in (-L, 0, L): B.boite(SOL, -2., 2., y - .08, y + .08, 5.06, 5.28, PO, "xXyYzZ", fil="x")
    n = 18; [B.boite(SOL, -2.0, 2.0, -2. + 4. * i / n, -2. + 4. * (i + 1) / n - .012, 5.28, 5.40, PL, "xXyYzZ" if B.pres else "xXyYZz", fil="x") for i in range(n if B.pres else 1)] if not B.moyen else B.boite(SOL, -2, 2, -2, 2, 5.28, 5.4, PL, "xXyYzZ", fil="x")
    F = dict(s=(R((0, -2, 0), (1, 0, 0), (0, 0, 1)), [(-2, .66)]), n=(R((0, 2, 0), (-1, 0, 0), (0, 0, 1)), [(-2, 2)]), e=(R((2, 0, 0), (0, 1, 0), (0, 0, 1)), [(-2, 2)]), w=(R((-2, 0, 0), (0, -1, 0), (0, 0, 1)), [(-2, 2)]))
    for c, (r, S_) in F.items():
        for a, b in S_:
            for k in range(4 if B.pres else 1): h = .245 if B.pres else 1.03; B.boite(r, a, b, 5.44 + k * .255, 5.44 + k * .255 + h, -.05, .0, PL, "xXyYzZ", fil="x")
            B.boite(r, a, b, 6.45, 6.52, -.10, .06, PL, "xXyYzZ", fil="x"); B.bloc(r, a, b, 5.40, 6.50, -.06, .02)
            B.pres and [B.boite(r, u - .04, u + .04, 5.4, 6.45, -.11, -.05, PO, "xXyYZz") for u in np.linspace(a + .1, b - .1, 4)]
    B.couche = "near"; mur_sacs(B, [(-1.75, 1.78), (1.75, 1.78)], .95, Zp, OCRE, False, .3, couche="near"); mur_sacs(B, [(1.78, -1.5), (1.78, 1.5)], .62, Zp, OCRE, False, .28, couche="near")
    # roof, net, searchlight, bell, sign
    for r, a in ((R((0, -2.55, 7.70), (1, 0, 0), N3(V3(0, 2.55, .75))), 0), (R((0, 2.55, 7.70), (-1, 0, 0), N3(V3(0, -2.55, .75))), 1)): l = math.hypot(2.55, .75); B.nappe(r, -2.5, 2.5, 0, l, ON, 0, "onde", rangs=(0,)); B.nappe(r, -2.5, 2.5, 0, l, ON, 0, "onde", dz=-.012, envers=True, rangs=(0,), fin=2); [B.barre(r.p(u, 0, -.07), r.p(u, l, -.07), r.z, .07, .12, PO) for u in (-2.2, 0, 2.2)]; B.bute([r.p(-2.5, 0), r.p(2.5, 0), r.p(2.5, l), r.p(-2.5, l)]); B.bute([r.p(-2.5, l, -.05), r.p(2.5, l, -.05), r.p(2.5, 0, -.05), r.p(-2.5, 0, -.05)])
    [B.boite(SOL, -2.2, 2.2, y - .07, y + .07, 7.60, 7.78, PO, "xXyYzZ", fil="x") for y in (-L, L)]
    if not B.loin: B.tour((-1.2, -1.93, 6.52), [(.05, 0), (.05, .25)], PE, 8, SOMBRE); c = V3(-1.2, -1.95, 6.95); B.tube([c + V3(0, .22, .05), c + V3(0, .1, .03), c + V3(0, -.12, -.02)], [.06, .20, .22], PE, 14, t); B.tube([c + V3(0, -.12, -.02), c + V3(0, -.121, -.02)], [.20, 0], LA_, 14); B.panneau(F["s"][0], "zone", -.7, 6.0, 1.7, GRIS, .03); table(B, -1.2, 1.15, Zp, 0, 1.1, .5, couche="near"); chaise(B, -.4, .9, Zp, 200, couche="near"); caisse(B, 1.2, 1.2, Zp, 0, .8, .5, .42, OLIVE, "ecusson", couche="near", bute=False)
    B.dedans.append((-2, -2, 2, 2, 5.42, 7.7)); B.lampes.append((0, 0, 7.4, (1.4, 1.05, .65), 6., False)); B.pres and B.tour((0, 0, 7.3), [(0, -.07), (.05, -.04), (.05, .03), (0, .05)], LA_, 8)
    B.bute([(-2, -2, 5.4), (2, -2, 5.4), (2, 2, 5.4), (-2, 2, 5.4)]); B.bute([(-2, 2, 5.28), (2, 2, 5.28), (2, -2, 5.28), (-2, -2, 5.28)])
    B.escalier((1.3, -9.35, 0.), (0, 1), 7.25, 5.4, 1.15, OLIVE, SOMBRE, marche=.20); B.boite(SOL, .7, 1.92, -2.15, -1.95, 5.36, 5.40, PL, "xXyYzZ"); B.bute([(.72, -2.15, 5.4), (1.88, -2.15, 5.4), (1.88, -1.9, 5.4), (.72, -1.9, 5.4)]); B.tablier(.6, -9.95 + .0, 2.0, -9.4, .02, LM, .06) if 0 else None
# ---------- steel guard tower: ladders inside, cabin above ----------
def guet(B, t=OLIVE):
    """A lattice tower 13 m high with a cabin of sheet and glass. As before, nobody climbs it: it is seen and it gives cover."""
    a, H = 2.3, 10.0; ac = t
    for x in (-a, a):
        for y in (-a, a):
            B.boite(SOL, x - .42, x + .42, y - .42, y + .42, -1.2, .22, BE, "xXyYZ"); B.platine(R((x, y, .22), (1, 0, 0), (0, 1, 0)), .5, .5, .03, PE, ac); sx, sy = -np.sign(x), -np.sign(y); B.profil((x, y, .22), (x, y, 13.0), (0, sy, 0), [(0, 0), (.22, 0), (.22, .03), (.03, .03), (.03, .22), (0, .22)] if sx * sy < 0 else [(0, 0), (0, .22), (-.03, .22), (-.03, .03), (-.22, .03), (-.22, 0)], PE, ac) if not B.loin else B.barre((x, y, .2), (x, y, 13.), (1, 0, 0), .2, .2, PE, ac); B.bloc(SOL, x - .42, x + .42, y - .42, y + .42, 0, .22, "xXyYZ"); B.bloc(SOL, x - .12, x + .12, y - .12, y + .12, .22, 13., "xXyY")
    Zs = (.5, 2.9, 5.3, 7.7, 9.9)
    for z0, z1 in zip(Zs[:-1], Zs[1:]):
        for r in (R((0, -a, 0), (1, 0, 0), (0, 0, 1)), R((0, a, 0), (-1, 0, 0), (0, 0, 1)), R((a, 0, 0), (0, 1, 0), (0, 0, 1)), R((-a, 0, 0), (0, -1, 0), (0, 0, 1))):
            if z0 < 1 and abs(r.o[1]) > 1:           # north and south stay open at the foot: a portal with two knees
                B.corn(r.p(-a, z1, -.04), r.p(a, z1, -.04), r.z, .09, PE, ac); [B.barre(r.p(e * a, 1.9, -.05), r.p(e * (a - .95), z1, -.05), r.z, .08, .08, PE, ac, False) for e in (-1, 1)]; continue
            z0 < 1 and (B.bute_barre(r.p(-a, z0, -.04), r.p(a, z1, -.04)), B.bute_barre(r.p(a, z0, -.1), r.p(-a, z1, -.1)))
            B.corn(r.p(-a, z0, -.04), r.p(a, z1, -.04), r.z, .09, PE, ac); B.corn(r.p(a, z0, -.10), r.p(-a, z1, -.10), r.z, .09, PE, ac); B.corn(r.p(-a, z1, -.04), r.p(a, z1, -.04), r.z, .09, PE, ac); B.loin and (B.barre(r.p(-a, z0), r.p(a, z1), r.z, .08, .08, PE, ac, False), B.barre(r.p(a, z0), r.p(-a, z1), r.z, .08, .08, PE, ac, False))
            if B.pres: B.boite(r.a(0, (z0 + z1) / 2, -.07).rz(.4), -.16, .16, -.12, .12, 0, .015, PE, "xXyYzZ", ac); [B.boulon(r.p(e * .08, (z0 + z1) / 2, -.055), r.z, .016, PE, ac) for e in (-1, 0, 1)]
    # ladders with hoops and two resting floors, seen but too narrow to walk
    for k, z0 in enumerate((.3, 5.3)):
        x = -1.5 if k == 0 else 1.1; y = 1.9; z1 = z0 + 5.0 - .3 * k; [B.tube([(x + e, y, z0), (x + e, y, z1 + .9)], .024, PE, 6, JAUNE) for e in (-.23, .23)]; B.pres and [B.tube([(x - .23, y, z), (x + .23, y, z)], .014, PE, 5, JAUNE) for z in np.arange(z0 + .2, z1 + .8, .3)]
        B.pres and [B.tube([(x + math.cos(h) * .36, y - .30 + math.sin(h) * .36 - .05, z) for h in np.linspace(2.6, 6.85, 9)], .014, PE, 4, JAUNE) for z in np.arange(z0 + 2.2, z1 + .9, .7)]; B.bloc(SOL, x - .25, x + .25, y - .06, y + .06, z0, z1)
    B.pres and B.nappe(R((0, 0, 5.3), (1, 0, 0), (0, 1, 0)), -2.2, 2.2, .9, 2.2, GR); B.pres and B.garde([(-2.2, .9, 5.3), (2.2, .9, 5.3)], 1.0, ac, bute=False)
    # platform and cabin
    b = 2.62; B.boite(SOL, -b, b, -b, b, 9.90, 10.05, PE, "xXyYzZ", ac); B.bloc(SOL, -b, b, -b, b, 9.9, 10.05); G = [(-b + .05, -b + .05, 10.05), (b - .05, -b + .05, 10.05), (b - .05, b - .05, 10.05), (-b + .05, b - .05, 10.05), (-b + .05, -b + .05, 10.05)]; B.garde(G, 1.05, ac); c = 1.75
    for r in (R((0, -c, 0), (1, 0, 0), (0, 0, 1)), R((0, c, 0), (-1, 0, 0), (0, 0, 1)), R((c, 0, 0), (0, 1, 0), (0, 0, 1)), R((-c, 0, 0), (0, -1, 0), (0, 0, 1))):
        B.nappe(r, -c, c, 10.05, 11.0, TO, t, "tole", amp=.02, rangs=(10.05,)); B.loin or B.nappe(r, -c, c, 10.05, 11.0, PE, CREME, "plat", dz=-.05, envers=True); B.fenetre(r, -c + .1, c - .1, 11.0, 12.2, 4, 1, t=ac, prof=.04, casse=.0, appui=None); B.boite(r, -c, c, 12.2, 12.42, -.06, .03, PE, "xXyYZz", ac); [B.boite(r, u, u + .1, 10.05, 12.3, -.06, .03, PE, "xXZ", ac) for u in (-c, c - .1)]; B.bloc(r, -c, c, 10.05, 12.4, -.08, 0)
    R1 = R((0, 0, 12.42), (1, 0, 0), (0, 1, 0)); q = 2.45; S4 = [(-q, -q), (q, -q), (q, q), (-q, q)]
    for i in range(4): a_, b_ = S4[i], S4[(i + 1) % 4]; B.face(R1, [(*a_, 0), (*b_, 0), (0, 0, .62)], ON, uv=np.array([(0, 0), (2.4, 0), (1.2, -1.3)])); B.bute([(*a_, 12.42), (*b_, 12.42), (0, 0, 13.04)])
    B.loin or B.face(R1, [(-q, q, 0), (q, q, 0), (q, -q, 0), (-q, -q, 0)], PE, ac); B.dedans.append((-c, -c, c, c, 10.05, 12.4)); B.lampes.append((0, 0, 12.1, (2., 1.5, .9), 6., False)); B.pres and B.tour((0, 0, 12.25), [(0, -.1), (.10, -.07), (.12, 0)], LA_, 8)
    if not B.loin:
        B.dalle(-c, -c, c, c, 10.06, LM, bute=False); pupitre(B, 0, 1.25, 10.06, 0, 1.6, MACHINE, bute=False, couche="near"); chaise(B, .2, .3, 10.06, 180, couche="near"); p = V3(-2.3, -2.3, 11.1); B.tube([p, p + V3(0, 0, .35)], .035, PE, 8, ac); B.tube([p + V3(.12, .12, .52), p + V3(0, 0, .5), p + V3(-.18, -.18, .46)], [.07, .22, .24], PE, 14, ac); B.tube([p + V3(-.18, -.18, .46), p + V3(-.181, -.181, .46)], [.22, 0], LA_, 14); B.tube([(1.2, 1.2, 12.6), (1.2, 1.2, 15.2)], .02, PE, 5, SOMBRE); B.tour((-1.1, 1.2, 12.65), [(.05, 0), (.05, .15), (.16, .3), (.19, .34)], PE, 10, GRIS)
        B.panneau(R((0, -a - .02, 0), (1, 0, 0), (0, 0, 1)), "zone", 0, 2.2, 1.7, GRIS, .02); B.tuyau([(2.2, 2.2, .3), (2.2, 2.2, 10.)], .035, PE, GRIS, brides=False)
        rack_ = None; palette(B, .9, -.9, 0, 12, bute=False, couche="near"); caisse(B, .9, -.9, .144, 12, 1.1, .75, .7, OLIVE, "ecusson", couche="near"); [fut(B, x, y, 0., OLIVE, couche="near") for x, y in ((-1.2, -.9), (-.55, -1.05))]; mur_sacs(B, [(-1.9, -2.75), (1.9, -2.75)], .75, 0, couche="near")
# ---------- landing pad ----------
def heliport(B, num=3):
    r0 = 7.2; n = 40 if not B.loin else 16; A = [2 * math.pi * i / n for i in range(n + 1)]; h = .4; Rr = [0, 1.6, 3.2, 4.8, 6.2, r0] if not B.loin else [0, r0]
    P_, N, U, X = [], [], [], []
    for i in range(n):
        for a, b in zip(Rr[:-1], Rr[1:]): o = len(P_); q = [(a, A[i]), (b, A[i]), (b, A[i + 1]), (a, A[i + 1])]; P_ += [(math.cos(t) * s_, math.sin(t) * s_, h) for s_, t in q]; N += [(0, 0, 1)] * 4; U += [(math.cos(t) * s_ / 2.5, -math.sin(t) * s_ / 2.5) for s_, t in q]; X += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    B.tri(BU, np.array(P_), np.array(N), np.array(U), 0, X); B.tour((0, 0, 0), [(r0 + .02, -1.5), (r0 + .02, .10), (r0, .12), (r0, h)], BE, n)
    [B.bute([(0, 0, h), (math.cos(a) * r0, math.sin(a) * r0, h), (math.cos(b) * r0, math.sin(b) * r0, h)]) for a, b in zip(A[:-1], A[1:])]; [B.bute([(math.cos(a) * (r0 + .75), math.sin(a) * (r0 + .75), -.05), (math.cos(b) * (r0 + .75), math.sin(b) * (r0 + .75), -.05), (math.cos(b) * r0, math.sin(b) * r0, h), (math.cos(a) * r0, math.sin(a) * r0, h)]) for a, b in zip(A[:-1], A[1:])]
    P_, N, U, X = [], [], [], []                          # gravel bank round it so that one walks up anywhere
    for i in range(n): o = len(P_); q = [(r0 + .8, A[i], -.12), (r0 + .8, A[i + 1], -.12), (r0 - .0, A[i + 1], h - .02), (r0 - .0, A[i], h - .02)]; P_ += [(math.cos(t) * s_, math.sin(t) * s_, z) for s_, t, z in q]; m = N3(V3(math.cos(A[i]) * .5, math.sin(A[i]) * .5, .85)); N += [m] * 4; U += [(t * r0 / 2.5, -(s_ + .4) / 2.5) for s_, t, z in q]; X += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    B.tri(BE, np.array(P_), np.array(N), np.array(U), 0, X); z = h + .006
    m = 28 if B.pres else 14
    for i in range(m): a, b = 2 * math.pi * i / m, 2 * math.pi * (i + 1) / m; L = 2 * 5.6 * math.sin(math.pi / m); c = (a + b) / 2; B.au_sol("blanc", math.cos(c) * 5.6, math.sin(c) * 5.6, L + .02, .32, math.degrees(c) + 90, z); B.pres and i % 2 == 0 and B.au_sol("jaune", math.cos(c) * 6.75, math.sin(c) * 6.75, L * 1.1, .2, math.degrees(c) + 90, z)
    for x in (-1.45, 1.45): [B.au_sol("blanc", x, y, 1.5, .62, 90, z) for y in (-1.5, 0, 1.5)]
    B.au_sol("blanc", 0, 0, 2.3, .62, 0, z); B.au_sol("valcendre", 0, -4.1, 2.4, .9, 0, z); B.au_sol("fleche", 0, 4.1, .8, 1.0, 0, z)
    for x, y, w, l, a, k, mt in ((2.6, 2.2, 3., 2.4, 30, "huile1", SI), (-3., -2.4, 2.6, 2., 100, "huile2", SI), (-2.8, 3., 3., 2.2, 20, "huile1", "ind_flaque"), (3.4, -2.6, 2.4, 1.6, 70, "huile2", "ind_flaque"), (1., 3.4, 4., 2.8, 160, "fissure", SI), (-4., .4, 3.6, 2.6, 260, "fissure2", SI)): B.au_sol(k, x, y, w, l, a, z, .005, mt)
    if B.pres:
        for i in range(8): a = math.pi / 8 + i * math.pi / 4; p = (math.cos(a) * 6.98, math.sin(a) * 6.98, h); B.tour(p, [(.09, 0), (.09, .05), (.06, .07), (.055, .12), (0, .15)], PE, 10, JAUNE); B.tour(p, [(.058, .075), (.052, .13), (0, .155)], LA_, 8)
    p = (7.55, 0, 0); B.loin or (B.tube([p, (7.55, 0, 4.2)], .04, PE, 8, ROUGE), B.tube([(7.55, 0, 4.0), (8.1, 0, 3.96), (8.7, .1, 3.8)], [.20, .15, .10], TI, 12, ORANGE), B.tube([(8.7, .1, 3.8), (8.1, 0, 3.96), (7.55, 0, 4.0)], [.099, .149, .199], TI, 12, CREME)); B.bloc(SOL, 7.5, 7.6, -.05, .05, 0, 4.2)
# ---------- radar ----------
def poste_radar(B):
    """A block of concrete with the works inside, a great ball on the roof made of panels, outside stairs, dish."""
    c, H = 5.4, 5.6; ep = .36; F = dict(s=R((0, -c, 0), (1, 0, 0), (0, 0, 1)), n=R((0, c, 0), (-1, 0, 0), (0, 0, 1)), e=R((c, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-c, 0, 0), (0, -1, 0), (0, 0, 1))); T = dict(s=[(-.68, .68, .02, 2.32), (-4.05, -2.4, 1.2, 2.35), (2.4, 4.05, 1.2, 2.35)], n=[(-1.6, 1.6, 1.2, 2.35)], e=[], w=[])
    B.dedans.append((-c + .1, -c + .1, c - .1, c - .1, -.2, 3.25))
    for k, r in F.items():
        ga = 3.85 if k == "e" else c; B.nappe(r, -c, c, -1.5, 6.55, BE, 0, "plat", T[k] + ([(ga, c, 5.6, 9.)] if ga < c else []), rangs=(-1.5, 0, .5, 1.4, 2.8, 4.4), pas=1.2); B.loin or B.nappe(r, -c + ep, c - ep, .02, 3.2, PE, CREME, "plat", T[k], dz=-ep, envers=True, rangs=(0, 1.25), pas=1.4); B.boite(r, -c - .08, ga + (.08 if ga == c else 0), 6.40, 6.62, -.30, .08, BE, "xXyYzZ"); ga < c and B.boite(r, ga - .02, ga, 5.6, 6.5, -.28, 0, BE, "X"); B.boite(r, -c, c, 5.3, 5.62, 0, .12, BE, "yYZ"); B.nappe(r, -c, ga, 5.6, 6.5, BE, 0, "plat", dz=-.28, envers=True) if not B.loin else None
        if not B.loin: [B.tableau(r, *q, ep, BE, 0, True) for q in T[k]]; [B.boite(r, u - .3, u + .3, -1.5, 5.3, 0, .16, BE, "xXZ") for u in (-c + .3, c - .3)]
        [B.fenetre(r, *q, 3 if q[1] - q[0] < 2 else 5, 2, t=GRIS, prof=.18, casse=.08) for q in T[k] if q[2] > 1]; X = [-c, *[v for q in T[k] for v in q[:2] if q[2] < 1], c]; [(B.bloc(r, X[i], X[i + 1], -1.5, 5.6, -ep, 0, "xXyYZz"), B.bloc(r, X[i], min(X[i + 1], ga), 5.6, 6.55, -ep, 0)) for i in range(0, len(X), 2)]; [B.bloc(r, q[0], q[1], q[3], 6.55, -ep, 0) for q in T[k] if q[2] < 1]
        for a, k2, w, h0, h1 in ((3.6, "rouille1", 1.6, 3.4, 5.3), (-3.2, "noir", 1.8, 3.0, 5.3), (.6, "rouille2", 1.0, 3.6, 5.3)): B.signe(r, k2, a - w / 2, a + w / 2, h0, h1, .008)
    if B.loin: B.boite(SOL, -c, c, -c, c, 5.5, 5.6, BE, "Z")
    B.dalle(-c + .3, -c + .3, c - .3, c - .3, .02, DA, bute=False); B.bute([(-c, -c, .02), (c, -c, .02), (c, c, .02), (-c, c, .02)]); B.dalle(-c, -c, c, c, 5.6, BU, 1.3); B.loin or B.nappe(R((0, 0, 3.2), (1, 0, 0), (0, 1, 0)), -c, c, -c, c, PE, CREME, "plat", dz=0, envers=True, pas=1.6, rangs=tuple(np.linspace(-c, c, 6))); B.bute([(-c, c, 3.2), (c, c, 3.2), (c, -c, 3.2), (-c, -c, 3.2)])
    B.porte(F["s"], -.68, .68, .02, 2.32, OLIVE, 100, 1); B.panneau(F["s"], "zone", 0, 2.92, 2.6, GRIS, .03); B.panneau(F["s"], "tension", 1.5, 1.7, .42, GRIS, .02); B.panneau(F["s"], "camp", 0, 4.4, 5.0, SOMBRE, .05); B.hublot(F["s"], -1.2, 2.5)
    # ball: facets joined by dark seams, on its drum
    zc, rr = 10.05, 3.95; B.tour((0, 0, 0), [(3.35, 5.6), (3.35, 6.9), (3.45, 6.95), (3.45, 7.15), (3.30, 7.2), (3.1, 7.3)], PE, 28, CREME); th = np.linspace(-.80, math.pi / 2, 10 if B.pres else 6); m = 22 if B.pres else 12
    for i in range(len(th) - 1):
        for j in range(m):
            o_ = .5 * (i % 2); q = [(th[i], j + o_), (th[i], j + 1 + o_), (th[i + 1], j + 1 + .5 * ((i + 1) % 2) - (0 if (i % 2) else 0)), (th[i + 1], j + .5 * ((i + 1) % 2))]; pt = [V3(math.cos(a) * math.cos(b * 2 * math.pi / m), math.cos(a) * math.sin(b * 2 * math.pi / m), math.sin(a)) for a, b in q]
            if i == len(th) - 2: tr = [(pt[0], pt[1], pt[2])]
            else: tr = [(pt[0], pt[1], pt[3]), (pt[1], pt[2], pt[3])] if not i % 2 else [(pt[0], pt[1], pt[2]), (pt[0], pt[2], pt[3])]
            for t_ in tr:
                t_ = [V3(0, 0, zc) + p * rr for p in t_]; nn = N3(np.cross(t_[1] - t_[0], t_[2] - t_[0])); nn = nn if nn @ (t_[0] - V3(0, 0, zc)) > 0 else -nn; g = sum(t_) / 3; B.tri(PE, np.array([g + (p - g) * .991 for p in t_]), nn, np.array([(p @ N3(np.cross((0, 0, 1), nn) + V3(1e-6, 0, 0)) / 1.7, -p[2] / 1.7) for p in t_]), CREME)
    if not B.loin: B.tri(PE, *(lambda P_: (P_, N3_(P_, zc), np.zeros((len(P_), 2)) + .4))(sphere_tri(zc, rr * .990, m)), GRIS, np.arange(len(sphere_tri(zc, rr * .990, m))).reshape(-1, 3))
    A = np.linspace(0, 2 * math.pi, 17); [B.bute([(math.cos(a) * r1, math.sin(a) * r1, z1), (math.cos(b) * r1, math.sin(b) * r1, z1), (math.cos(b) * r2, math.sin(b) * r2, z2), (math.cos(a) * r2, math.sin(a) * r2, z2)]) for a, b in zip(A[:-1], A[1:]) for r1, z1, r2, z2 in ((3.4, 5.6, 3.4, 7.2), (3.4, 7.2, 3.95, 9.5), (3.95, 9.5, 3.4, 12.2), (3.4, 12.2, .1, 14.))]
    B.tube([(0, 0, 13.9), (0, 0, 16.2)], .04, PE, 6, SOMBRE); B.tour((0, 0, 16.2), [(.09, 0), (.09, .14), (0, .2)], LA_, 8)
    # outside stairs along the east wall, as before
    B.escalier((6.22, -6.9, .02), (0, 1), 11.2, 5.55, 1.2, JAUNE, SOMBRE, gardes=(0, 1)); B.tablier(5.38, 4.3, 6.85, 5.5, 5.595, LM, t=SOMBRE); B.garde([(6.80, 4.3, 5.6), (6.80, 5.45, 5.6), (5.5, 5.45, 5.6)], 1.05, JAUNE)
    # the wall top is open at the landing
    # dish on its mast, cables, cabinets, works inside
    B.tube([(-7.05, 1.9, -1), (-7.05, 1.9, 6.6)], .13, PE, 10, SOMBRE); B.bloc(SOL, -7.2, -6.9, 1.75, 2.05, 0, 6.6, "xXyY"); d = N3(V3(-.75, .1, .55)); o = V3(-7.2, 1.9, 6.9); u = N3(np.cross(d, (0, 0, 1))); v = np.cross(u, d)
    B.tube([o + d * .02, o + d * .10, o + d * .26, o + d * .48], [.05, .45, .85, 1.15], PE, 18, CREME); B.tube([o + d * .49, o + d * .27, o + d * .11, o + d * .03], [1.14, .84, .44, .05], PE, 18, CREME); B.loin or ([B.tube([o + d * .46 + (u * math.cos(k) + v * math.sin(k)) * 1.05, o + d * 1.0], .014, PE, 4, SOMBRE) for k in (.5, 2.6, 4.7)], B.tube([o + d * .95, o + d * 1.12], .07, PE, 8, SOMBRE))
    B.cable((-6.9, 1.9, 5.2), (-5.4, 1.2, 4.6), .25, .025); B.tuyau([(-5.48, 1.2, 4.6), (-5.48, 1.2, .1)], .04, PE, GRIS, brides=False); B.boite(F["w"], 1.6, 3.0, .4, 1.9, 0, .45, PE, "xXyYzZ", CREME); B.bloc(F["w"], 1.6, 3.0, 0, 1.9, 0, .45)
    [B.lampe(x, y, 3.19, 2.75, OLIVE, 1.9, .24, 9.) for x, y in ((-2.2, -1.4), (2.2, -1.4), (0, 2.4))]; [armoire_elec(B, x, 4.55, .02, 0, 1.9, 1.95, .6, t=MACHINE) for x in (-2.4, 0., 2.4)]; pupitre(B, -4.2, -.3, .02, 90, 3.6, MACHINE); [chaise(B, -3.1, y, .02, -90) for y in (-1.3, .5)]; table(B, 3.2, .6, .02, 90, 2.0, 1.1); B.signe(sols(3.2, .6, .784, 90), "carte", -.95, .95, -.47, .47, .003); [chaise(B, x, y, .02, a) for x, y, a in ((2.2, .2, -90), (2.2, 1.1, -90))]; casiers(B, 4.75, -3.2, .02, -90, 4, OLIVE); f = R((-c + ep, 0, 0), (0, 1, 0), (0, 0, 1)); B.panneau(f, "carte", -.3, 2.1, 2.3, SOMBRE, .02); f = R((0, c - ep, 0), (1, 0, 0), (0, 0, 1)); f = R((0, -c + ep, 0), (-1, 0, 0), (0, 0, 1)); extincteur(B, f, 1.3); extincteur(B, f, -1.35); caisse(B, 4.2, -1.2 - .6, .02, 90, 1., .7, .6, OLIVE, "ecusson")
def N3_(P_, zc): return (P_ - V3(0, 0, zc)) / np.linalg.norm(P_ - V3(0, 0, zc), axis=1, keepdims=True)
def sphere_tri(zc, r, m):
    th = np.linspace(-.80, math.pi / 2, 8); o = []; p = lambda a, b: V3(math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)) * r + V3(0, 0, zc); w = 2 * math.pi / m
    for i in range(7):
        for j in range(m): a, b, c, d = p(th[i], j * w), p(th[i], (j + 1) * w), p(th[i + 1], (j + 1) * w), p(th[i + 1], j * w); o += [a, b, c, a, c, d]
    return np.array(o)
# ---------- tent, sandbags, gabions ----------
def tente(B, t=OLIVE, interieur="lits"):
    """An army tent 6.6 x 11.6 m on hoops, canvas with folds and ropes; open at both ends."""
    W, L, H, n = 3.3, 5.75, 3.35, 12 if not B.loin else 6; m = 9 if B.pres else 5 if B.moyen else 2; f = lambda a: (math.copysign(abs(math.cos(a)) ** .72, math.cos(a)) * W, abs(math.sin(a)) ** .80 * H); A = np.linspace(math.pi, 0, n + 1); B.dedans.append((-W + .05, -L + .05, W - .05, L - .05, -.2, H)); Y = np.linspace(-L, L, (m - 1) * (3 if B.pres else 1) + 1); s_ = lambda k: 1 - (.030 if B.pres and k % 3 else 0)
    for env in ((False, True) if not B.loin else (False,)):
        P_, N, U, X = [], [], [], []
        for j, y in enumerate(Y):
            for i, a in enumerate(A): x, z = f(a); q = s_(j) - (.012 if env else 0); P_.append((x * q, y, z * q)); nn = N3(V3(math.cos(a) * .9, 0, math.sin(a) + .05)); N.append(-nn if env else nn); U.append((y / .8, i * .85 / .8))
        w = n + 1
        for j in range(len(Y) - 1):
            for i in range(n): a, b, c, d = j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i; X += [(a, c, b), (a, d, c)] if env else [(a, b, c), (a, c, d)]
        B.tri(TI, np.array(P_), np.array(N), np.array(U), t if not env else OCRE, X)
    for j in range(len(Y) - 1 if 0 else 0): pass
    for a, b in zip(A[:-1], A[1:]): (x0, z0), (x1, z1) = f(a), f(b); [B.bute([(x0, -L, z0), (x1, -L, z1), (x1, L, z1), (x0, L, z0)][::g]) for g in (1, -1)]
    dx = .72; dz = 2.1
    for sg in (-1, 1):                                    # the ends: canvas with the doorway, flaps tied back
        r = R((0, sg * L, 0), (-sg, 0, 0), (0, 0, 1)); pts = [f(a) for a in A]
        for a, b in zip(A[:-1], A[1:]):
            (x0, z0), (x1, z1) = f(a), f(b); cols = []
            for u0, u1 in ((x0, min(x1, -dx)), (max(x0, dx), x1)):
                if u1 - u0 > .01: g = lambda u: z0 + (z1 - z0) * (u - x0) / (x1 - x0); cols.append((u0, u1, 0, g(u0), g(u1)))
            u0, u1 = max(x0, -dx), min(x1, dx)
            if u1 - u0 > .01: g = lambda u: z0 + (z1 - z0) * (u - x0) / (x1 - x0); cols.append((u0, u1, dz, g(u0), g(u1)))
            for u0, u1, lo_, h0, h1 in cols:
                q = [(-sg * u0, lo_), (-sg * u0, h0), (-sg * u1, h1), (-sg * u1, lo_)]; q = q if sg > 0 else q[::-1]; q = q[::-1] if 0 else q; w_ = [r.p(*p) for p in q]; nn = np.cross(w_[1] - w_[0], w_[2] - w_[0]); q = q if nn @ r.z > 0 or np.linalg.norm(nn) < 1e-9 else q[::-1]; B.face(r, q, TI, t); B.loin or B.face(r, [(a_, b_, -.02) for a_, b_ in q[::-1]], TI, OCRE); B.bute([r.p(*p) for p in q]); B.bute([r.p(*p) for p in q[::-1]])
        if B.pres:
            for e in (-1, 1): B.tube([r.p(e * (dx + .09), .02, .06), r.p(e * (dx + .13), 1.0, .10), r.p(e * (dx + .08), 2.05, .05)], [.10, .07, .10], TI, 8, t); B.tube([r.p(e * (dx + .13) + math.cos(k) * .085, 1.0, .10 + math.sin(k) * .085) for k in np.linspace(0, 6.28, 9)], .012, TI, 4, CREME)
        B.loin or B.boite(r, -dx - .05, dx + .05, dz - .05, dz + .10, -.02, .06, TI, "xXyYzZ", OCRE)
    if B.pres:
        for y in np.linspace(-L + .1, L - .1, 5): B.tube([(f(a)[0] * .965, y, f(a)[1] * .965) for a in np.linspace(math.pi, 0, 13)], .028, PE, 6, SOMBRE)
        for y in np.linspace(-L + .5, L - .5, 6):
            for e in (-1, 1): p = V3(e * W * .93, y, 1.55); q = V3(e * (W + 1.0), y, .05); B.tube([p, q], .010, TI, 4, CREME); B.tube([q + V3(e * .04, 0, -.15), q + V3(-e * .03, 0, .14)], .022, PO, 5)
        for e in (-1, 1): [coussin(B, sols(e * (W + .16), y + B.r.uniform(-.05, .05), 0, 90 + B.r.uniform(-6, 6)), .62, .34, .17, TI, B.r.choice([OCRE, CREME, BRUN]), 3) for y in np.arange(-L + .4, L, .68)]
        B.panneau(R((0, -L - .03, 0), (1, 0, 0), (0, 0, 1)), "soin" if interieur == "soin" else "ecusson", 1.75, 1.5, .55, OLIVE, .02)
    B.nappe(R((0, 0, .03), (1, 0, 0), (0, 1, 0)), -W + .12, W - .12, -L + .05, L - .05, PL, 0, "plat", rangs=tuple(np.linspace(-L, L, 8)), pas=1.2); B.bute([(-W, -L, .03), (W, -L, .03), (W, L, .03), (-W, L, .03)]); B.boite(SOL, -W + .1, W - .1, -L, L, -1.2, .03, PL, "xXyY")
    [B.lampe(0, y, H - .1, 2.55, OLIVE, 1.7, .2, 8.) for y in (-2.6, 2.6)]
    if interieur == "lits": [lit(B, x, y, .03, 90 if x < 0 else -90, False, OLIVE, OLIVE) for x in (-2.05, 2.05) for y in (-4.4, -2.6, 2.4, 4.2)]; [caisse(B, x, y, .03, 90, .85, .48, .42, OLIVE, "ecusson") for x, y in ((-2.45, -3.5), (2.45, -3.5), (-2.45, 3.3), (2.45, 3.3))]; table(B, -2.1, -.2, .03, 90, 1.5, .8); chaise(B, -1.2, -.2, .03, 90); B.tour((2.3, 0, .03), [(.22, .1), (.24, .12), (.24, .7), (.10, .8), (.07, .9), (.07, 3.2)], PE, 12, SOMBRE); B.bloc(SOL, 2.05, 2.55, -.25, .25, 0, .9, "xXyYZ")
    else: table(B, 0, 1.2, .03, 90, 2.6, 1.3); B.signe(sols(0, 1.2, .794, 90), "carte", -1.15, 1.15, -.57, .57, .003); [chaise(B, x, y, .03, a) for x, y, a in ((-1.05, .6, -90), (-1.05, 1.9, -90), (1.05, 1.2, 90))]; pupitre(B, -2.15, -2.9, .03, 90, 2.2, OLIVE); chaise(B, -1.2, -2.9, .03, -90); etagere(B, 2.35, 3.8, .03, -90, 1.8, .45, 1.6, 4, OLIVE); [caisse(B, 2.1, y, .03, 90, 1.1, .7, .6, OLIVE, "ecusson") for y in (-3.6, -2.2)]; [lit(B, -2.05, 4.2, .03, 90, False)]; caisse(B, 2.1, -3.6, .63, 90, .9, .6, .5, OLIVE)
def sacs_sable(B):
    """A nest of sandbags in an L with a net on its poles. Same places as the old one."""
    mur_sacs(B, [(-1.35, 3.4), (-1.35, -1.6)], 1.1, 0, couche="near"); mur_sacs(B, [(-1.35, -1.6), (-2.9, -3.3)], 1.1, 0, couche="near") if 0 else None
def gabions(B, t=OCRE):
    """Two baskets of wire and cloth filled with stones and earth, 1.3 m high, with a row of bags."""
    for x in (-1.0, 1.0):
        r = sols(x, 0, 0); B.boite(r, -.98, .98, -.66, .66, -.4, 1.22, TI, "xXyY", t); B.boite(r, -.98, .98, -.66, .66, 1.0, 1.16, BU, "Z")
        if B.pres:
            for f, w in ((R(r.p(0, -.66, 0), r.x, r.z), .98), (R(r.p(0, .66, 0), -r.x, r.z), .98), (R(r.p(.98, 0, 0), r.y, r.z), .66), (R(r.p(-.98, 0, 0), -r.y, r.z), .66)):
                [B.tube([f.p(u, 0, .008), f.p(u, 1.26, .008)], .006, FE, 4) for u in np.arange(-w, w + .01, w / 4)]; [B.tube([f.p(-w, v, .012), f.p(w, v, .012)], .006, FE, 4) for v in np.arange(.02, 1.27, .155)]
            [coussin(B, sols(x + u, v, 1.10, B.r.uniform(-20, 20)), .55, .36, .16, TI, B.r.choice([OCRE, CREME]), 3) for u in (-.6, 0, .6) for v in (-.3, .3)]
    B.bloc(SOL, -1.98, 1.98, -.67, .67, 0, 1.26, "xXyYZ")
PIECES = dict(
    hangar_ind_1=P("hangar", lambda B: hangar(B, OLIVE, 1), (-15.8, -17.25, 15.8, 17.25)),
    mirador_ind=P("mirador", mirador, (-2, -2, 2, 2)), guet_ind=P("guet", guet, (-2.62, -2.62, 2.62, 2.62)), heliport_ind=P("heliport", heliport, (-7.2, -7.2, 7.2, 7.2)), poste_radar_ind=P("poste_radar", poste_radar, (-5.4, -5.4, 5.4, 5.4)),
    tente_ind_1=P("tente", lambda B: tente(B, OLIVE, "lits"), (-3.3, -5.75, 3.3, 5.75)), tente_ind_2=P("tente", lambda B: tente(B, OLIVE, "cartes"), (-3.3, -5.75, 3.3, 5.75)), gabions_ind=P("gabions", gabions, (-2, -.7, 2, .7)),
)
