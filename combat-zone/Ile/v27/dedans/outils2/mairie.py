"""MIDI-PILE: hotel_de_ville. Hall with a great stair, council room with its balcony, offices, library; an attic, and a clock tower one climbs by a spiral up to the bells."""
from base272 import *
V = lambda f, v: (lambda s: f(s, v)); LM_ = []
@meuble_
def tribune(B, r, L=2.4): w = L / 2; bx(B, r, (-w, w, -.35, .10, 0, .95), PL, 0, "xXyYZ", "x"); bx(B, r, (-w - .05, w + .05, -.42, .16, .95, 1.0), PL, 0, "xXyYzZ", "x"); [bx(B, r, (-w + .1 + i * (L - .2) / 3 + .03, -w + .1 + (i + 1) * (L - .2) / 3 - .03, -.37, -.35, .15, .8), PE, BORDEAUX, "xXyYZ") for i in range(3)]; return w, .38, 1., "tribune"
@meuble_
def drapeau(B, r): B.tour(r.p(0, 0, 0), [(.16, 0), (.14, .05), (.03, .08), (.025, 2.2), (0, 2.25)], PE, 6, LAITON); [quad(B, [r.p(0, .01 * s_, 2.1), r.p(.12, .06, 1.3), r.p(.34, .02, 1.25), r.p(.5, .0, 1.5), r.p(.42, .01 * s_, 2.0)], r.y * -s_, TI, AZUR) for s_ in (1, -1)]; return .2, .2, 2.2, "drapeau"
def conseil(s):
    """Benches along the walls, the mayor's table at the far end, the middle free."""
    s.papier(PAILLE, PL, 1.2); m = s.fait(tribune, 3.1, .85, 1., "ew", devant=.6, coin=False, L=3.0); s.fait(drapeau, .5, .45, 2.2, "new", devant=0., dit=False); s.fait(drapeau, .5, .45, 2.2, "new", devant=0., dit=False); [s.mur("d_banc_eglise", "ew", devant=.7, dit=False) for _ in range(4)]; [s.mur("d_chaise_d", "sew", devant=.3, dit=False) for _ in range(3)]; s.fait(plante, .44, .44, 1.1, devant=0.); s.cadres("tableau0", "tableau6", ("t", 3), "tableau5", w=1.3, h=.95, z=1.5); s.tapis(0, a=0, e=1.25); s.butin(2)
def etat_civil(s): s.papier(AZUR, PL, 1.0); s.fait(comptoir, 3.1, .7, 1.1, "wn", devant=1.2, L=3.0, t=MARINE); [s.mur("d_banc", devant=.6, dit=False) for _ in range(2)]; s.fait(biblio, 1.32, .36, 2.1, devant=.5, dit=False, L=1.3, h=2.1, n=6, t=GRIS); s.fait(biblio, 1.32, .36, 2.1, devant=.5, dit=False, L=1.3, h=2.1, n=6, t=GRIS); plante_(s, 2); s.cadres("annonces", "ile", w=1.6, h=.8); s.tapis(9); s.butin(2)
def bibliotheque(s): s.papier(AMANDE, PL, 1.0); [s.mur("d_biblio_a", devant=.7, dit=False) for _ in range(3)]; [s.fait(biblio, 1.32, .36, 2.2, devant=.7, dit=False, L=1.3, h=2.2, n=6) for _ in range(5)]; m = s.repas("d_table_e", "d_chaise_ecole", 3); s.sur(m, "d_livres_a", -.3); s.mur("d_fauteuil_b", devant=.4, dit=False); s.mur("d_horloge", devant=.2, dit=False); s.tapis(1, a=90, e=1.1); s.cadres(("t", 1), "tableau4", w=.9, h=.65); s.butin(2)
def maire(s): m_bureau(s, 1); s.mur("d_canape_a", devant=.6, dit=False, coin=False); s.mur("d_vitrine", devant=.4, dit=False); s.fait(drapeau, .5, .45, 2.2, devant=0., dit=False); s.cadres("tableau5", ("t", 0), w=1., h=.8); s.butin(1)
def hotel_de_ville(B):
    global LM_
    LEGER[0] = True; L = LM_; X, Y0, Y1, XA, YA = 12.6, -6.4, 8.6, 4.6, -7.7; z, z1, z2 = .45, 5.2, 9.7; yc = (Y0 + Y1) / 2; hf = 13.6; te = PECHE if 0 else CREME; P = dict(tc=BLANC, tp=MARINE); W = dict(tc=BLANC, jambe=0, jm=PI); B.sol_ext = 0.
    if B.pres: L.clear(); NIVEAUX.update([z, z1, z2, 17.])
    fx = (-10.6, -7.6, 7.6, 10.6); T = [("s", x - .7, x + .7, 1.35, 3.6, "f", dict(W, fleurs=1)) for x in fx] + [("s", x - .7, x + .7, z1 + .8, z1 + 3.2, "f", W) for x in fx] + [("n", x - .7, x + .7, 1.4, 3.4, "f", W) for x in (-10.4, -7., 7., 10.4)] + [("n", x - .7, x + .7, z1 + .8, z1 + 3.0, "f", W) for x in (-10.4, -7., -3.0, 3.0, 7., 10.4)] + [("n", -.8, .8, z, 2.95, "p", dict(P, cote=1)), ("w", 3.4, 4.6, z, 2.75, "p", dict(P, ouvre=100)), ("w", -3.6, -2.2, 1.4, 3.4, "f", W), ("e", -3.6, -2.2, 1.4, 3.4, "f", W), ("e", 3.2, 4.6, 1.4, 3.4, "f", W), *[(c, y - .7, y + .7, z1 + .8, z1 + 3.0, "f", W) for c in "ew" for y in (-2.9, 4.6)]]
    g = {}; murs4(B, -X, X, Y0, Y1, -.6, z2, T, .35, EN, te, EN, CREME, sauf="s"); murs4(B, -X, -XA, Y0, Y1, -.6, z2, [t for t in T if t[0] == "s" and t[2] < 0], .35, EN, te, EN, CREME, sauf="nwe"); murs4(B, XA, X, Y0, Y1, -.6, z2, [t for t in T if t[0] == "s" and t[1] > 0], .35, EN, te, EN, CREME, sauf="nwe")
    TA = [("s", x - w / 2, x + w / 2, z, h, "q", dict(tc=MARINE, cote=c)) for x, w, h, c in ((0, 2.0, 3.5, 1), (-3.0, 1.5, 3.3, 1), (3.0, 1.5, 3.3, -1))] + [("s", x - .75, x + .75, z1 + .02, z1 + 3.0, "b", dict(tc=BLANC, jambe=0, jm=PI, cote=1 if x <= 0 else -1)) for x in (-3.0, 0, 3.0)]
    murs4(B, -XA, XA, YA, Y0 + .35, -.6, z2 + .5, TA, .35, EN, BLANC, EN, CREME, sauf="n"); T_ = T + TA; soubassement(B, -X, X, Y0, Y1, [t for t in T if t[0] != "s"] + [("s", -XA, XA, 0, 3, "p")], 1.0, PI); soubassement(B, -XA, XA, YA, Y0, TA, 1.0, PI, "n"); f = R((0, YA, 0), (1, 0, 0), (0, 0, 1)); fw = R((0, Y0, 0), (1, 0, 0), (0, 0, 1)); fn = R((0, Y1, 0), (-1, 0, 0), (0, 0, 1))
    # steps, pilasters, bands
    if B.loin: B.boite(SOL, -XA - .3, XA + .3, YA - .9, YA, -.3, z, SE, "xXyZ")
    else: [B.boite(SOL, -XA - .2 - .32 * i, XA + .2 + .32 * i, YA - .3 - .32 * i, YA + .0, -.3, z - .15 * i, SE, "xXyZ") for i in range(3)]
    B.bute([(-XA - 1., YA - 1.05, 0), (XA + 1., YA - 1.05, 0), (XA + .2, YA - .2, z), (-XA - .2, YA - .2, z)]); B.bloc(SOL, -XA - .2, XA + .2, YA - .3, YA, 0, z, "xXZ")
    for s_, q in ((1, "n"), (-1, "w")): pass
    seuils(B, [t for t in T if t[3] == z and t[0] != "s"], -X, X, Y0, Y1, z); [B.boite(SOL, *q, -.3, .22, SE, "xXyYZ") or B.bloc(SOL, *q, -.3, .22, "xXyYZ") for q in ((-1., 1., Y1 + .34, Y1 + .4), (-X - .66 if 0 else -X - .4, -X - .34, 3.3, 4.7))]
    for r, a, b_ in ((f, -XA, XA), (fw, -X, -XA), (fw, XA, X), (fn, -X, X)): [B.boite(r, a, b_, h, h + .24, 0, p, SE, "xXyYZ") for h, p in ((4.72, .14), (z2 - .1 if r is not f else z2 + .42, .22))]
    [B.boite(f, x - .28, x + .28, z, z2 + .4, 0, .16, PI, "xXZ") for x in ((-XA + .28, -1.55, 1.55, XA - .28) if not B.loin else (-XA + .28, XA - .28))]; [B.boite(fw, x - .3, x + .3, 0, z2, 0, .10, PI, "xXZ") for x in (-X + .3, X - .3)]
    balcon(B, -XA + .3, XA - .3, YA, z1, 1.05, "fer", SOMBRE); B.pres and [B.boite(f, x - .12, x + .12, z1 - .75, z1 - .18, 0, .8, PI, "xXyzZ") for x in (-3.9, -1.55, 1.55, 3.9)]; enseigne(B, f, "mairie", 0, 4.25, 5.4, .62, CREME, .10); [applique(B, f, x, 2.7, 1.2) for x in (-1.55, 1.55)]; [applique(B, fn, x, 2.6, 1.) for x in (-1.5,)]
    for i, x in enumerate((-2.2, 2.2)): B.loin or (B.tube([f.p(x, z1 + 3.2, .1), f.p(x, z1 + 4.6, 1.3)], .035, PE, 5, LAITON), [quad(B, [f.p(x, z1 + 4.5, 1.2), f.p(x + .9, z1 + 4.2, 1.15), f.p(x + .85, z1 + 3.3, .8), f.p(x, z1 + 3.55, .42)], (0, 0, s_), TI, (AZUR, PAILLE)[i]) for s_ in (1, -1)])
    # roofs: the long one with the hole of the tower, the pediment of the middle
    tw = (2.3, yc - 2.3, yc + 2.3); hz = lambda y: hf - (hf - z2) * abs(y - yc) / 7.5
    pans(B, -X, X, Y0, Y1, z2, hf, {-1: [(-tw[0] + .1, tw[0] - .1, hz(tw[1] + .1), hf)], 1: [(-tw[0] + .1, tw[0] - .1, hz(tw[2] - .1), hf)]}, AR, .5, .35, EN, te, .35, SOMBRE, PL)
    toit2(B, -XA, XA, YA, Y0 + 3.2, z2 + .5, z2 + 2.5, "y", .35, .3, m=AR, bute=True); pig(B, ((-XA, YA), (XA, YA)), z2 + .5, 2.0, .3, EN, BLANC); import gare; gare.cadran(B, f, 0, z2 + 1.25, .62, 12, 0) if 0 else None
    [cheminee_toit(B, x, 5.0, 11., 14.6) for x in (-8.6, 8.6)]
    # the tower
    a, y0, y1 = tw; zb, zc, ze = 16.9, 19.9, 20.3; TT = [("n", -.55, .55, z2, z2 + 2.1, "o")] + [(c, (-1.1 if c in "sn" else yc - 1.1), (1.1 if c in "sn" else yc + 1.1), zb + 1.0, zc - .35, "o") for c in "snew"]
    if B.loin: murs4(B, -a, a, y0, y1, z2 - .5, zc, [], .3, EN, BLANC, EN, 0); [B.face(R({"s": (0, y0, 0), "n": (0, y1, 0), "e": (a, yc, 0), "w": (-a, yc, 0)}[c], {"s": (1, 0, 0), "n": (-1, 0, 0), "e": (0, 1, 0), "w": (0, -1, 0)}[c], (0, 0, 1)), [(-1.1, zb + 1., .02), (1.1, zb + 1., .02), (1.1, zc - .35, .02), (-1.1, zc - .35, .02)], PE, SOMBRE) for c in "snew"]
    else: murs4(B, -a, a, y0, y1, z2 - .3, zc, TT, .3, EN, BLANC, EN, CREME)
    for c, (o_, d) in dict(s=((0, y0, 0), (1, 0, 0)), n=((0, y1, 0), (-1, 0, 0)), e=((a, yc, 0), (0, 1, 0)), w=((-a, yc, 0), (0, -1, 0))).items():
        r = R(o_, d, (0, 0, 1)); gare.cadran(B, r, 0, 15.2, 1.35, 12, 0); [B.boite(r, -a - .1, a + .1, h, h + .22, 0, p, SE, "xXyYZ") for h, p in ((13.2, .12), (zb + .6, .16), (zc - .2, .28))]; B.boite(r, -a, -a + .45, z2, zc, 0, .08, PI, "xXZ"); B.boite(r, a - .45, a, z2, zc, 0, .08, PI, "xXZ")
    B.boite(SOL, -a - .35, a + .35, y0 - .35, y1 + .35, zc, ze, SE, FACE); B.bloc(SOL, -a - .35, a + .35, y0 - .35, y1 + .35, zc, ze); w = a + .3; Q = [(w, 0.), (w * .62, 1.5), (w * .36, 3.6), (.05, 6.2)]
    for (r0, h0), (r1, h1) in zip(Q[:-1], Q[1:]): [quad(B, [(r0 * i, yc + r0 * j, ze + h0), (r0 * k, yc + r0 * l, ze + h0), (r1 * k, yc + r1 * l, ze + h1), (r1 * i, yc + r1 * j, ze + h1)], (i + k, j + l, .6), "ind_zinc", bute=True) for i, j, k, l in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]
    B.tour((0, yc, ze + 6.1), [(.08, 0), (.16, .15), (.05, .32), (.02, .7), (0, .72)], PE, 6, LAITON)
    if not B.pres: return
    xi, ya, yb = X - .35, Y0 + .35, Y1 - .35; B.dedans += [(-xi, ya, xi, yb, 0, z2 - .1), (-XA + .35, YA + .35, XA - .35, ya, 0, z2 + .3), (-xi, ya + .5, xi, yb - .5, z2 - .1, hf - 1.), (-a + .3, y0 + .3, a - .3, y1 - .3, z2, zb)]
    for q in ((-xi, xi, ya, yb), (-XA + .35, XA - .35, YA + .35, ya)): plancher(B, *q, z, .15, SE, 0, EN, 0, bords="", pas=3.)
    xs, l0, l1 = 1.35, -1.6, 4.9; H1 = (-xs, xs, l0 + .6, l1); H2 = (-4.25, -3.05, 2.2, 7.0)
    plancher(B, -xi, xi, ya, yb, z1, .3, PL, 0, EN, 0, trous=[H1], bords="", pas=3.); plancher(B, -XA + .35, XA - .35, YA + .35, ya, z1, .3, PL, 0, EN, 0, bords="", pas=3.); plancher(B, -xi, xi, ya, yb, z2, .3, PL, 0, EN, 0, trous=[H2], bords="", pas=3.); plancher(B, -XA + .35, XA - .35, YA + .35, ya, z2, .3, PL, 0, EN, 0, bords="", pas=3.)
    # the great stair, its rails, the stair of the attic
    marches(B, (0, l0, z), (0, 1), l1 - l0, z1 - z, 2.6, SE, PI, plein=True, z0=z); [B.garde([(x, l0 + .1, z + .1), (x, l1, z1)], 1., LAITON, pas=1.6, plinthe=False) for x in (-xs + .06, xs - .06)]; [B.garde([(x, l0 + .6, z1), (x, l1, z1)], 1.05, LAITON, pas=1.6) for x in (-xs - .06, xs + .06)]; B.garde([(-xs - .06, l0 + .56, z1), (xs + .06, l0 + .56, z1)], 1.05, LAITON, pas=1.4); B.boite(SOL, -.55, .55, l0, l1, z, z + .001, TI, "Z", TOMATE) if 0 else None
    n = round((z1 - z) / .18); [B.boite(SOL, -.6, .6, l0 + (l1 - l0) * i / n - .012, l0 + (l1 - l0) * (i + 1) / n, z + (z1 - z) * i / n, z + (z1 - z) * (i + 1) / n + .012, TI, "yZ", TOMATE) for i in range(n)]
    marches(B, (-3.65, 7.25, z1), (0, -1), 5.05, z2 - z1, 1.15, PL, EN, plein=False, gardes=(1, 0)); rambarde(B, [(-3.0, 2.2, z2), (-3.0, 5.6, z2)], 1., BRUN, BO); rambarde(B, [(-4.3, 2.2, z2), (-4.3, 5.6, z2)], 1., BRUN, BO); [B.boite(SOL, -4.25, -3.05, 5.15, 5.25, z1, z1 + 1.6, EN, "yY", CREME), B.bloc(SOL, -4.25, -3.05, 5.15, 5.25, z1, z1 + 1.6)]
    colimacon(B, (0, yc), .16, 1.72, [(100, z2), (100 + 360 * 2.4, zb - .0)], SE, EN, noyau=(z2, zb + 1.0), rampe=((104., 100. + 360 * 2.4 - 4.),), marche=.2); A_ = 100 + 360 * 2.4
    # the floor of the bells, open over the last turn of the stair
    plancher(B, -.70, a - .3, y0 + .3, yc + .1, zb, .12, PL, 0, EN, 0, bords="Yx", pas=3.); [lum(B, .0, yc + .0 + v, h, 1.1, 7) for v, h in ((1.2, 12.2), (-1.2, 14.6), (1.0, 16.4))]; B.tour((0, yc, 18.0), [(.0, .75), (.12, .7), (.3, .5), (.36, .15), (.5, -.1), (.46, -.12)], PE, 12, LAITON); B.boite(SOL, -a + .3, a - .3, yc - .08, yc + .08, 18.7, 18.9, PO, FACE)
    B.garde([(.1, yc + .06, zb), (a - .32, yc + .06, zb)], 1.0, SOMBRE, plinthe=False)
    h = z1 - z - .3; m = "d_banc"
    # ground floor
    etage(B, L, z, h, [("x", -XA + .3, ya, yb, [(-4.6, -3.2), 3.6]), ("x", XA, ya, yb, [(-4.6, -3.2), 3.6]), ("y", 1.0, -xi, -XA + .2), ("y", 1.0, XA, xi)], [(-xi, ya, -XA + .2, 1.0, etat_civil), (-xi, 1.1, -XA + .2, yb, V(tours_bureaux, 0)), (XA, ya, xi, 1.0, bibliotheque), (XA, 1.1, xi, yb, V(tours_bureaux, 1))], tc=BRUN, g=1, lam=1.25)
    s = Salle(B, L, -XA + .35, YA + .35, XA - .15, yb, z, h, 2, 1.25, BRUN, pris=[(-1.5, l0 - .9, 1.5, l1)]); s.papier(PAILLE, PL, 1.1, murs="ew"); [s.mur(m, "ew", devant=.7, dit=False) for _ in range(3)]; plante_(s, 4); s.fait(im.boites if 0 else plante, .44, .44, 1.1, devant=0.); s.cadres("ile", "annonces", "tableau4", ("t", 0), w=1.3, h=.85, cotes="ew"); s.tapis(0, 0, -4.6, 90, 1.1); s.butin(3)
    # first floor
    h = z2 - z1 - .3; etage(B, L, z1, h, [("x", -XA + .3, ya, yb, [-3.6, 1.0]), ("x", XA, ya, yb, [-3.6, 4.4]), ("y", -2.4, -XA + .3, XA - .1, [(-.8, .8)]), ("y", .1, -xi, -XA + .2), ("y", 1.4, XA, xi)], [(-xi, ya, -XA + .2, .1, maire), (-xi, .2, -XA + .2, yb, V(tours_bureaux, 2)), (XA, ya, xi, 1.4, V(expo, 0)), (XA, 1.5, xi, yb, V(reunion_, 1))], tc=BRUN, g=3, lam=1.25)
    s = Salle(B, L, -XA + .35, YA + .35, XA - .1, -2.4, z1, h, 5, 1.3, BRUN); conseil(s); r = R((0, -2.3, 0), (-1, 0, 0), (0, 0, 1)); enseigne(B, r, "conseil", 0, z1 + 2.55, 2.6, .34, BRUN, .04); s = Salle(B, L, -XA + .3, 7.0, XA - .1, yb, z1, h, 6, None, BRUN, murs="ne"); s.mur("d_console", "n", devant=.4, dit=False); plante_(s, 2); [lampe(B, x, y, z2 - .3, 1.2, 8) for x, y in ((-2.4, 1.0), (2.8, 1.0), (0, 6.4))]; s.butin(1)
    # attic
    s = Salle(B, L, -8.4, yc - 3.4, -a - .1, yc + 3.4, z2, 2.3, 7, None, None, murs="", pris=[(-4.4, 2.0, -2.9, yc + 3.4)]); s2 = Salle(B, L, a + .1, yc - 3.4, 8.4, yc + 3.4, z2, 2.3, 8, None, None, murs=""); [B.pres and lampe(B, x, yc, hf - .9, 1.5, 10) for x in (-7., 5.)]
    for x, s_ in ((-8.6, -1), (8.6, 1)): mur(B, *(((x, yc + 4.4), (x, yc - 4.4)) if s_ < 0 else ((x, yc - 4.4), (x, yc + 4.4))), z2, z2 + 1.5, .1, EN, EN, 0, 0)
    for x0, x1, q in ((-8.5, -a - .1, 9), (a + .1, 8.5, 10)):
        s = Salle(B, L, x0, yc - 3.5, x1, yc + 3.5, z2, 1.55, q, None, None, murs="w" if x0 < 0 else "e", pris=[(-4.4, 2.0, -2.9, 7.2)] if x0 < 0 else []); [s.fait(biblio, 1.32, .36, 1.5, devant=.5, dit=False, L=1.3, h=1.5, n=4, t=GRIS) for _ in range(2)]; [s.mur(n_, devant=0., dit=False) for n_ in ("d_malle", "d_caisse_b", "d_carton", "d_carton", "d_caisse_a")]; s.tapis(11, a=90); s.butin(1)
    L += [[1.1, round(yc - 1.0, 2), zb], [0., YA - .6, z1]]
def tours_bureaux(s, v): import tours; tours.bureaux2(s, v)
def expo(s, v): import tours; s.papier(BLANC); [s.fait(tours.presentoir, .62, .62, 1.3, devant=.5, dit=False) for _ in range(5)]; s.mur("d_banc", devant=.5, dit=False); s.mur("d_vitrine", devant=.5, dit=False); plante_(s, 2); s.cadres(*TAB[:7], w=1.1, h=.8, z=1.4); s.tapis(17, a=90); s.butin(2)
def reunion_(s, v): import tours; tours.reunion2(s, v)
PIECES = morceaux("hotel_de_ville", hotel_de_ville, dict(vieux="maison", pied=(-13., -8.9, 13., 9.), butin=LM_, plus=dict(marge=3., horloges=[dict(centre=[0, 1.1, 15.2], rayon=1.35, faces=4, demi_cote=2.3)])), {0: (.45, 5.2), 1: (5.2, 9.7), 2: (9.7, 26.)})
