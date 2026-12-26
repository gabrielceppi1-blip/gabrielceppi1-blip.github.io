"""Things of the street and of the road: signs, lamps, bus shelter, notice board, fountain, telephone box, hydrant, barriers, lights out of order."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from batir import *
def pan(nom, taille=.72, z=2.05, penche=0, us=.12, plus=None, mat=.030):
    def f(b):
        with b(Rx(penche), Rz(0)):
            with b(T(0, .035, 0)): poteau(b, z + taille * .55, mat, -.45)
            signal(b, nom, taille, z, us=us)
            if plus: plus(b, z - taille * .5 - .16)
            b.bloc(-taille * .4, taille * .4, -.03, .03, z - taille * .4, z + taille * .4)
        b.tour([(.13, -.3), (.13, .02), (.09, .05), (.05, .06)], "kit_pierre_seuil", 10, us=.4)
    return f
def cartouche(t):
    def g(b, z): b.box(-.30, .30, -.016, 0, z - .09, z + .09, "dec_lisse", .003, t=GRISC, us=.3); q = PA["uni_blanc"]; [image(b, "ch_" + c, None, .13, T(-.05 * (len(t) - 1) / 1.0 * .75 + i * .085, -.018, z), us=.1) for i, c in enumerate(t)] if False else ecrit(b, t, 0, z, .13, -.018)
    return g
def largeur(t, h): return sum(PA["ch_" + c][4] * h / PA["ch_" + c][5] if c != " " else h * .3 for c in decoupe(t))
def decoupe(t): L = []; i = 0
def decoupe(t):
    L, i = [], 0
    while i < len(t):
        if t[i:i + 2] == "km": L.append("km"); i += 2
        else: L.append(t[i]); i += 1
    return L
def ecrit(b, t, x, z, h, y, droite=False, **k):
    """Figures side by side: centre at x, or their right end at x."""
    w = largeur(t, h); a = x - w if droite else x - w / 2
    for c in decoupe(t):
        if c == " ": a += h * .3; continue
        l = PA["ch_" + c][4] * h / PA["ch_" + c][5]; image(b, "ch_" + c, l, h, T(a + l / 2, y, z), **(dict(us=.10, sa=.3) | k)); a += l
def fleche(b, w, h, sens, ep=.03, z=0, us=.12):
    """A direction board: a point at one end. sens: 1 right, -1 left."""
    p = h * .55; P = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2 + p, 0), (w / 2, h / 2), (-w / 2, h / 2)]; P = P if sens > 0 else [(-x, y) for x, y in P][::-1]; b(T(0, 0, z)).__enter__(); b.prisme(P, ep, "dec_peint", .004, t=CREME, us=us, sa=.4); e = .028; p2 = p - e * .4; Q = [(-w / 2 + e, -h / 2 + e), (w / 2, -h / 2 + e), (w / 2 + p2 - e * .9, 0), (w / 2, h / 2 - e), (-w / 2 + e, h / 2 - e)]; Q = Q if sens > 0 else [(-x, y) for x, y in Q][::-1]; uni(b, [(x, -.0015, y) for x, y in Q], us=us, sa=.4); uni(b, [(x, ep + .0015, y) for x, y in Q][::-1], us=us, sa=.4); b.__exit__()
def directions(L, h=.27):
    """A finger post: each board points along its road, with the true distance. L: (place, distance, degrees on the map)."""
    def f(b):
        n = len(L); H = 1.95 + n * (h + .05); poteau(b, H + .05, .045, -.5, GRISF); b.tour([(.05, H + .05), (.07, H + .08), (.05, H + .13), (0, H + .15)], "dec_lisse", 12, t=OCRE); b.tour([(.16, -.3), (.16, .03), (.11, .07), (.06, .09)], "kit_pierre_seuil", 12, us=.4); w = 1.52
        for i, (nom, dist, g) in enumerate(L):
            z = H - .02 - (i + .5) * (h + .05); wn = min(1.04, w - .10 - largeur(dist, h * .46))
            with b(Rz(g), T(.05 + w / 2, 0, 0)):
                b(T(0, -.015, 0)).__enter__(); fleche(b, w, h, 1, .03, z); b.__exit__()
                image(b, "nom_" + nom, wn, h * .56 * wn / 1.04 if wn < 1 else h * .56, T(-w / 2 + .05 + wn / 2, -.0185, z), us=.10, sa=.3); ecrit(b, dist, w / 2 + .02, z, h * .46, -.0186, True)
                b(Rz(180)).__enter__(); image(b, "nom_" + nom, wn, h * .56 * wn / 1.04 if wn < 1 else h * .56, T(-w / 2 + .03 + wn / 2, -.0185, z), us=.10, sa=.3); ecrit(b, dist, w / 2 - .03, z, h * .46, -.0186, True); b.__exit__(); b.bloc(-w / 2, w / 2, -.03, .03, z - h / 2, z + h / 2)
    return f
def entree(nom, z=1.75):
    """The board at the entrance of a village."""
    def f(b):
        for x in (-.82, .82): b(T(x, .03, 0)).__enter__(); poteau(b, z + .30, .032, -.45); b.__exit__()
        b.box(-1.08, 1.08, -.012, .012, z - .24, z + .24, "dec_peint", .008, t=CREME, us=.15, sa=.4)
        for a in (0, 180): b(Rz(a)).__enter__(); uni(b, [(-1.04, -.0135, z - .20), (1.04, -.0135, z - .20), (1.04, -.0135, z + .20), (-1.04, -.0135, z + .20)], us=.12, sa=.4); q = PA["nom_" + nom]; image(b, "nom_" + nom, 1.95, .273, T(.06, -.0145, z), us=.12, sa=.4); b.__exit__()
        b.bloc(-1.08, 1.08, -.03, .03, z - .24, z + .24)
    return f
def enseigne(nom, w=2.6):
    """A shop sign to hang flat on a wall: its back at y = 0, seen from -y; with its two small lamps."""
    def f(b):
        q = PA[nom]; h = w * q[5] / q[4]; b.box(-w / 2 - .03, w / 2 + .03, -.09, 0, -h / 2 - .03, h / 2 + .03, "dec_peint", .012, t=NOIR, us=.3, sa=.4); image(b, nom, w, h, T(0, -.093, 0), us=.16, sa=.4)
        for x in (-w * .28, w * .28): b.tube(cintre([(x, 0, h / 2 + .06), (x, -.30, h / 2 + .20), (x, -.42, h / 2 + .10)], .1), .010, "dec_lisse", 6, t=NOIR); b(T(x, -.42, h / 2 + .10), Rx(24)).__enter__(); b.tour([(.02, .03), (.05, .0), (.11, -.07), (.03, -.02)], "dec_lisse", 12, t=NOIR); b.tour([(0, -.075), (.035, -.06), (.04, -.02)], "dec_lampe", 8, t=LAIT); b.__exit__()
    return f
def drapeau(nom, t):
    """A sign that stands out from the wall (seen from the side), its bracket at x = 0."""
    def f(b): b.tube([(0, 0, .45), (.75, 0, .45)], .014, "dec_peint", 8, t=NOIR); b.tube(cintre([(0, 0, .05), (.25, 0, .10), (.45, 0, .45)], .2), .010, "dec_peint", 6, t=NOIR); [b.tube([(x, 0, .45), (x, 0, .36)], .005, "dec_lisse", 4, t=NOIR) for x in (.18, .66)]; b.box(.05, .79, -.02, .02, -.40, .36, "dec_peint", .01, t=t, us=.25); [image(b, nom, .70, .70, T(.42, 0, -.02) @ Rz(a) @ T(0, -.022, 0), us=.15) for a in (0, 180)]
    return f
def abribus(b):
    """The bus shelter of Val-Cendré: steel and glass, one pane broken, a bench, the map, a roof with leaves on it."""
    w, d = 2.0, 1.35; b.box(-w - .15, w + .15, -.1, d + .12, -.4, .10, "kit_pierre_seuil", .02, us=.3, sa=.4); b.bloc(-w - .15, w + .15, -.1, d + .12, -.4, .10)
    with b(T(0, 0, .10)):
        for x in (-w, 0, w): b.box(x - .035, x + .035, d - .07, d, 0, 2.35, "dec_peint", .008, t=GRISF, us=.3, sa=.4)
        for x in (-w, w): b.box(x - .035, x + .035, .10, .17, 0, 2.35, "dec_peint", .008, t=GRISF, us=.3, sa=.4); b.bloc(x - .04, x + .04, .1, d, 0, 2.35)
        b.bloc(-w, w, d - .07, d, 0, 2.35)
        for x0, x1, c in ((-w, 0, 0), (0, w, 1)):
            [b.box(x0 + .03, x1 - .03, d - .06, d - .01, z - .025, z + .025, "dec_peint", .005, t=GRISF, us=.3) for z in (.18, 1.0, 2.2)]
            with b(T(0, d - .035, 0) @ Rz(180)): fenetre(b, -x1 + .03, -x0 - .03, 1.02, 2.2, 0, GRISF, 1, 1, casse=(0,) if c else 0, col=False, ep=.03); fenetre(b, -x1 + .03, -x0 - .03, .2, .98, 0, GRISF, 1, 1, col=False, ep=.03)
        for x in (-w, w): b.quad("Vitrage glass", (x, .17, .2), (x, d - .07, .2), (x, d - .07, 2.2), (x, .17, 2.2)); [b.box(x - .02, x + .02, .17, d - .07, z - .02, z + .02, "dec_peint", .005, t=GRISF) for z in (.2, 1.0, 2.2)]
        b.nappe(lambda u, v: (-w - .22 + (2 * w + .44) * u, -.42 + (d + .55) * v, 2.40 + .10 * math.sin(v * math.pi)), 8, 6, "dec_zinc", us=.35, sa=.9); b.nappe(lambda u, v: (w + .22 - (2 * w + .44) * u, -.42 + (d + .55) * v, 2.36 + .10 * math.sin(v * math.pi)), 8, 6, "dec_zinc", us=.3); b.box(-w - .22, w + .22, -.45, -.40, 2.33, 2.46, "dec_peint", .01, t=VERT, us=.25, sa=.5); b.bloc(-w - .2, w + .2, -.42, d + .12, 2.36, 2.48)
        for i in range(4): b.box(-1.75, .55, .62 + i * .09, .695 + i * .09, .44, .47, "dec_planches", .006, fil=0, us=.35, sa=.3); [b.tube(cintre([(x, .95, 0), (x, .95, .40), (x, .60, .42)], .06), .022, "dec_peint", 8, t=GRISF) for x in (-1.5, .3)] if i == 0 else None
        b.bloc(-1.75, .55, .60, .98, 0, .47); image(b, "carte", .66, None, T(-1.0, d - .075, 1.60), us=.08); image(b, "horaires", .40, None, T(-.35, d - .075, 1.60), us=.08); image(b, "chat", .30, None, T(1.0, d - .068, 1.30) @ Ry(4), us=.02); b.box(-.4, .4, .5, .62, 2.28, 2.34, "dec_lampe", .01, t=LAIT); b.lamps.append((0, .5, 2.2))
        b(T(1.45, .55, .0), Rz(20), E(.9)).__enter__(); b.objet("vintage_suitcase"); b.__exit__()
    b(T(-w - .55, .25)).__enter__(); poteau(b, 2.75, .032); signal(b, "r_arretbus", .46, 2.35); b.__exit__()
def tableau_avis(b):
    """The notice board of the town hall, under its little roof."""
    for x in (-.85, .85): b.box(x - .06, x + .06, -.06, .06, -.4, 2.10, "dec_poutre", .012, fil=2, us=.35, sa=.4, col=True)
    b.box(-.80, .80, -.03, .03, .80, 1.95, "dec_planches", .005, us=.25); [b.box(-.82, .82, -.05, .05, z - .035, z + .035, "dec_poutre", .008, fil=0, us=.3) for z in (.80, 1.95)]; b.bloc(-.85, .85, -.05, .05, .78, 1.98)
    for e in (-1, 1): b(T(0, 0, 2.36), Rx(-e * 30)).__enter__(); b.box(-1.10, 1.10, *sorted((0, e * .42)), -.012, .012, "dec_planches", .005, fil=0, us=.55, sa=.6); b.__exit__()
    b.tube([(-1.12, 0, 2.38), (1.12, 0, 2.38)], .03, "dec_zinc", 8, us=.4)
    for n, x, z, w, a in (("avis", -.50, 1.42, .48, 1), ("chat", .06, 1.55, .36, -3), ("carte", .52, 1.60, .44, 2), ("horaires", .46, 1.12, .28, -2), ("refuge", .02, 1.08, .44, 3)): image(b, n, w, None, T(x, -.034 - .001 * w, z) @ Ry(a), us=.02, sa=.3)
def fontaine(b):
    """A village fountain: an eight sided basin of stone, a pillar with four spouts of brass, still water, moss."""
    R, h = 1.65, .62; o = lambda r, z: [(r * math.cos(a), r * math.sin(a), z) for a in np.radians(np.arange(22.5, 382, 45))]
    b.tour([(R + .42, -.35), (R + .42, .10), (R + .06, .11)], "kit_pierre_seuil", 8, 22.5, 382.5, 5, us=.45, sa=.4)
    for i in range(8):
        a = math.radians(45 * i); L = 2 * R * math.tan(math.pi / 8)
        with b(Rz(45 * i + 90), T(0, -R, .10)): b.box(-L / 2, L / 2, 0, .20, 0, h, "kit_pierre_seuil", .0, "yYZ", us=.40, sa=.6); b.box(-L / 2 - .02, L / 2 + .02, -.05, .24, h, h + .09, "kit_pierre_seuil", .025, "yYZz", us=.35, sa=.5); b.box(-L / 2 + .12, L / 2 - .12, -.02, 0, .14, h - .12, "kit_pierre_seuil", .015, "xXyzZ", us=.3); b.bloc(-L / 2, L / 2, -.04, .22, 0, h + .09)
    q = o(R - .16, .10 + h - .10)[:8]; b.poly("dec_lisse", q, (0, 0, 1), t=HUILE, us=0, sa=0); b.poly("Vitrage glass", [(x, y, z + .012) for x, y, z in q], (0, 0, 1))
    b.tour([(.40, .1), (.40, .70), (.30, .78), (.27, 1.75), (.36, 1.83), (.38, 1.93), (.26, 1.98)], "kit_pierre_seuil", 8, 22.5, 382.5, 10, us=.45, sa=.7); b.tour([(.26, 1.98), (.30, 2.06), (.20, 2.18), (.10, 2.24), (.13, 2.36), (.09, 2.50), (0, 2.56)], "kit_pierre_seuil", 16, us=.5, sa=.6); b.bcyl([(0, 0, 0), (0, 0, 2.3)], .36, 8)
    for a in range(0, 360, 90): b(Rz(a)).__enter__(); b.tube(cintre([(0, -.26, 1.28), (0, -.52, 1.30), (0, -.60, 1.20)], .07), .021, "dec_lisse", 10, t=CUIVRE, us=.5); b(T(0, -.27, 1.28), Rx(90)).__enter__(); b.tour([(.075, 0), (.07, .02), (.03, .03)], "dec_lisse", 14, t=CUIVRE, us=.5); b.__exit__(); b.__exit__()
    b.box(-.35, .35, -.292, -.27, 1.48, 1.62, "dec_peint", 0, t=NOIR) if False else image(b, "valcendre", .46, .083, T(0, -.292, 1.56), us=.25, sa=.6); herbes(b, [((R + .40) * math.cos(a), (R + .40) * math.sin(a), .0, b.r.uniform(.3, .7), b.r.choice(("herbe", "pissenlit"))) for a in np.random.default_rng(2).uniform(0, 6.28, 16)])
def cabine(b):
    """A telephone box of Val-Cendré: iron painted green and cream, small panes, the receiver hangs on its cord."""
    w = .46; b.box(-w - .05, w + .05, -w - .05, w + .05, -.3, .09, "kit_pierre_seuil", .02, us=.35, col=True)
    with b(T(0, 0, .09)):
        for x in (-w, w):
            for y in (-w, w): b.box(x - .035, x + .035, y - .035, y + .035, 0, 2.25, "dec_peint", .010, t=VERT, us=.30, sa=.5)
        def face(ouv=False, casse=0):
            [b.box(-w + .03, w - .03, -.018, .018, a, c, "dec_peint", .005, t=VERT, us=.32, sa=.5) for a, c in ((.02, .30), (2.12, 2.20))]; [b.box(x - .012, x + .012, -.014, .014, .30, 2.12, "dec_peint", .003, t=VERT, us=.3) for x in (-.15, .15)]; [b.box(-w + .03, w - .03, -.014, .014, z - .012, z + .012, "dec_peint", .003, t=VERT, us=.3) for z in np.arange(.30 + .364, 2.1, .364)]; [b.box(x - .02, x + .02, -.018, .018, .3, 2.12, "dec_peint", .004, t=VERT) for x in (-w + .05, w - .05)]
            for i in range(3):
                for k in range(5):
                    if (i + k * 3) in ((2, 7, 8), (4,), (), (0, 10, 13))[casse]: continue
                    x, z = -.43 + .30 * i - (0 if i else .0), .30 + .364 * k; b.quad("Vitrage glass", (max(x, -w + .05) + .0, 0, z), (min(x + .28, w - .05), 0, z), (min(x + .28, w - .05), 0, z + .35), (max(x, -w + .05), 0, z + .35))
        for a, c in ((90, 0), (180, 1), (270, 2)): b(Rz(a), T(0, -w, 0)).__enter__(); face(casse=c); b.bloc(-w, w, -.03, .03, 0, 2.2); b.__exit__()
        b(T(-w, -w, 0), Rz(-68), T(w, 0, 0)).__enter__(); face(casse=3); b.bloc(-w, w, -.03, .03, 0, 2.2); b.__exit__()
        b.box(-w - .06, w + .06, -w - .06, w + .06, 2.22, 2.46, "dec_peint", .02, t=CREME, us=.25, sa=.5); b.tour([(.66, 2.46), (.60, 2.52), (.30, 2.62), (0, 2.64)], "dec_peint", 4, 45, 405, 5, t=VERT, us=.35, sa=.6)
        [b(Rz(a)).__enter__() or image(b, "telephone", .19, None, T(-.26, -w - .064, 2.34), us=.1) or b.__exit__() for a in (0, 90, 180, 270)]
        b.box(-.16, .16, .22, .42, .95, 1.60, "dec_peint", .02, t=GRISC, us=.2); b.box(-.11, .06, .205, .22, 1.22, 1.44, "dec_lisse", .004, t=NOIR); [b.box(x - .012, x + .012, .195, .206, z - .012, z + .012, "dec_lisse", .003, t=GALVA) for x in (-.07, -.03, .01) for z in (1.27, 1.31, 1.35, 1.39)] if not b.loin else None; b.box(.09, .14, .14, .22, 1.18, 1.46, "dec_lisse", .01, t=NOIR); b.tube(cintre([(.115, .18, 1.1), (.13, .10, .75), (.02, .02, .52), (.05, .0, .60)], .1), .007, "dec_lisse", 6, t=ACIER); b(T(.05, 0, .55), Ry(70)).__enter__(); b.tube([(0, 0, -.10), (0, 0, .10)], .017, "dec_lisse", 8, t=NOIR); [b.tour([(.02, z), (.033, z + .012), (.033, z + .03), (0, z + .035)], "dec_lisse", 10, t=NOIR) for z in (-.12, .09)]; b.__exit__(); b.box(-.18, .18, .20, .42, .84, .87, "dec_lisse", .008, t=GALVA); b.tour([(0, 2.19), (.08, 2.19), (.09, 2.21)], "dec_lampe", 12, t=LAIT); b.bloc(-.18, .18, .2, .42, .8, 1.6); b.lamps.append((0, 0, 2.2))
def hydrant(b): b.objet("fire_hydrant", .2, .3); b.bcyl([(0, 0, 0), (0, 0, .75)], .18, 8)
def beton(b):
    """A road block of concrete, 2 m, its stripes half gone. .82 m high."""
    L = 1.0; b(T(-L, 0, 0) @ Rz(90) @ T(0, 0, 0)).__enter__(); b.__exit__(); P = [(-.30, 0), (.30, 0), (.30, .10), (.15, .32), (.10, .82), (-.10, .82), (-.15, .32), (-.30, .10)]; b.suit(P, [(-L, 0, 0), (L, 0, 0)], "kit_pierre_seuil", us=.55, sa=.7, lisse=8); q = PA["bandes"]
    for a in (0, 180): b(Rz(a)).__enter__(); b.poly("dec_panneaux", [(-.98, -.139, .44), (.98, -.139, .44), (.98, -.112, .72), (-.98, -.112, .72)], None, [(q[0], q[3]), (q[2], q[3]), (q[2], q[1]), (q[0], q[1])], us=.62, sa=.8); b.__exit__()
    [b.tube(cintre([(x, -.04, .80), (x, -.04, .88), (x, .04, .88), (x, .04, .80)], .02), .009, "dec_lisse", 6, t=ACIERM, us=.9) for x in (-.6, .6)]; b.bloc(-L, L, -.24, .24, 0, .82)
def beton_t(b): b(Ry(0), T(0, 0, .28), Rx(97)).__enter__(); b.__exit__(); b(T(0, .3, .13), Rx(78)).__enter__(); beton(b); b.__exit__()
def barriere(b):
    """A crowd barrier of steel, 2.2 m."""
    w = 1.10; b.tube(cintre([(-w, 0, .12), (-w, 0, 1.08), (w, 0, 1.08), (w, 0, .12), (-w, 0, .12)], .10), .019, "dec_lisse", 8, t=GALVA, us=.35, sa=.4); [b.tube([(x, 0, .13), (x, 0, 1.07)], .008, "dec_lisse", 5, False, t=GALVA, us=.4) for x in np.linspace(-w, w, 19)[1:-1]]
    for x in (-w + .25, w - .25): b.box(x - .02, x + .02, -.30, .30, 0, .035, "dec_lisse", .006, t=GALVA, us=.4); b.tube([(x, 0, .02), (x, 0, .12)], .016, "dec_lisse", 6, t=GALVA)
    b.box(-.32, .32, -.022, -.016, .62, .86, "dec_lisse", .002, t=GRISC); image(b, "valcendre", .60, .108, T(0, -.024, .74), us=.15); b.bloc(-w, w, -.04, .04, 0, 1.08)
def chantier(b):
    """Trestles with a board of red and white: road closed."""
    for x in (-.8, .8): [b.tube([(x, e * .30, 0), (x, e * .03, .98)], .022, "dec_peint", 4, t=GRISC, us=.4) for e in (-1, 1)]
    for z in (.55, .88): q = PA["bandes"]; b.box(-1.15, 1.15, -.045, -.02, z - .09, z + .09, "dec_planches", .004, fil=0, us=.3); b.poly("dec_panneaux", [(-1.14, -.0465, z - .085), (1.14, -.0465, z - .085), (1.14, -.0465, z + .085), (-1.14, -.0465, z + .085)], None, [(q[0], q[3]), (q[2], q[3]), (q[2], q[1]), (q[0], q[1])], us=.30, sa=.5)
    b.box(-.52, .52, -.075, -.055, 1.02, 1.40, "dec_lisse", .004, t=GRISF); image(b, "r_chantier", 1.0, .37, T(0, -.077, 1.21), us=.12); b(T(1.0, -.03, .97)).__enter__(); b.tour([(.05, 0), (.05, .05), (.075, .06), (.075, .16), (.04, .20), (0, .20)], "dec_lampe", 12, t=ORANGE); b.__exit__(); b.bloc(-1.15, 1.15, -.06, .0, .4, 1.0)
def feu(casse=0):
    """Traffic lights, out of order: everything is dark; the broken one hangs by its cable."""
    def f(b):
        b.tour([(.11, -.4), (.11, .03), (.085, .06), (.075, .9), (.055, .95), (.05, 3.35), (.06, 3.37), (0, 3.41)], "dec_peint", 14, t=JAUNE if False else GRISF, us=.35, sa=.5); b.box(-.045, .045, -.10, -.07, .45, .80, "dec_peint", .005, t=GRISF, us=.4); b.bcyl([(0, 0, 0), (0, 0, 3.3)], .10)
        def boite(k=1):
            b.box(-.17, .17, -.10, .10, -.47, .47, "dec_peint", .03, t=NOIR, us=.2, sa=.5); b.prisme(rond(-.27, -.58, .27, .58, .08), .012, "dec_peint", t=NOIR, us=.3) if False else None
            for i, c in enumerate((ROUGE, ORANGE, HERBE)):
                b(T(0, -.10, .30 - i * .30), Rx(90)).__enter__(); b.tour([(.105, 0), (.115, .17), (.105, .17), (.10, 0)], "dec_peint", 16, 15, 165 + 0, t=NOIR) if False else b.tour([(.118, 0), (.118, .16)], "dec_peint", 14, 0, 180, t=NOIR); b.tour([(.110, .16), (.110, 0)], "dec_peint", 14, 0, 180, t=NOIR); b.tour([(0, .022), (.06, .017), (.10, .002)], "dec_lisse", 16, t=c, us=.1); b.__exit__()
        for a, z in ((0, 2.75), (90, 2.75)):
            if casse and a == 0: b.tube(cintre([(0, -.06, 3.1), (.02, -.30, 3.0), (.03, -.34, 2.75)], .1), .010, "dec_lisse", 6, t=NOIR); b(T(.03, -.36, 2.30), Rx(14), Ry(-24)).__enter__(); boite(); b.__exit__(); continue
            b(Rz(a), T(0, -.19, z)).__enter__(); boite(); [b.box(-.03, .03, .10, .19, e * .3 - .02, e * .3 + .02, "dec_lisse", .004, t=GRISF) for e in (-1, 1)]; b.__exit__()
        with b(Rz(180), T(0, -.13, 1.25)): b.box(-.10, .10, -.06, .06, -.14, .14, "dec_peint", .02, t=JAUNE, us=.3); b(T(0, -.062, 0), Rx(90)).__enter__(); b.tour([(.035, 0), (.035, .015), (0, .02)], "dec_lisse", 12, t=ACIER); b.__exit__()
    return f
def borne(b): b.tour([(.11, -.3), (.11, .04), (.085, .07), (.075, .72), (.09, .74), (.09, .78), (.07, .80), (.085, .88), (.05, .95), (0, .97)], "dec_peint", 14, t=VERT, us=.4, sa=.4); b.tour([(.079, .60), (.081, .605), (.081, .665), (.078, .67)], "dec_peint", 14, t=BLANC, us=.3); b.bcyl([(0, 0, 0), (0, 0, .95)], .10)
def bac(b):
    """A planter of the town, with what is left of its flowers."""
    b.objet("planter_box_01", .2, .3); b(E(1)).__enter__(); [feuille(b, b.r.choice(("ortie", "ortie2", "jaune")), b.r.uniform(.16, .30), b.r.uniform(.10, .16), 0, 0) for _ in ()]; b.__exit__()
    for _ in range(26): b(T(b.r.uniform(-.38, .38), b.r.uniform(-.14, .14), .36)).__enter__(); feuille(b, b.r.choice(("ortie", "ortie2", "pissenlit")), b.r.uniform(.18, .34), b.r.uniform(.07, .14), b.r.random() * 360, b.r.uniform(30, 75)); b.__exit__()
    u = FE["fleur"]; [b(T(b.r.uniform(-.40, .40), b.r.uniform(-.16, .16), .36 + b.r.uniform(.14, .30)), Rx(b.r.uniform(-30, 30)), Ry(b.r.uniform(-30, 30))).__enter__() or b.poly("dec_feuilles", [(-.045, -.045, 0), (.045, -.045, 0), (.045, .045, 0), (-.045, .045, 0)], (0, 0, 1), [(u[0], u[3]), (u[2], u[3]), (u[2], u[1]), (u[0], u[1])], t=b.r.choice((0, 0, ORANGE, ROSE))) or b.__exit__() for _ in range(13)]; b.bloc(-.46, .46, -.21, .21, 0, .42)
SIGNES = dict(arret=("r_arret", .74), vit30=("r_vit30", .66), vit50=("r_vit50", .66), interdit=("r_interdit", .66), poids=("r_poids", .66), stationnement=("r_station", .60), ecole=("r_ecole", .84), train=("r_train", .84), pierres=("r_pierres", .84), glisse=("r_glisse", .84), cerf=("r_cerf", .84), travaux=("r_travaux", .84), virage=("r_virage", .84), pente=("r_pente", .84), danger=("r_danger", .84), tracteur=("r_tracteur", .84), parking=("r_parking", .62), secours=("r_secours", .62), pieton=("r_pieton", .62), impasse=("r_impasse", .62), essence=("r_essence", .62), bus=("r_arretbus", .50), militaire=("r_militaire", 1.05))
def tout(P):
    for n, (q, w) in SIGNES.items(): P.ajoute("pan_" + n, pan(q, w, 2.05 if n != "militaire" else 1.55, 0, .34 if n in ("militaire", "danger") else .14), 3, sol=False, seuil=.3)
    P.ajoute("pan_train_tordu", pan("r_train", .84, 2.0, 24, .5), 3, sol=False, seuil=.3)
    for n in ("cafe", "coiffeur", "tabac", "poissons", "velos"): P.ajoute("ens_" + n, enseigne("ens_" + n), 3, sol=False, seuil=.4)
    P.ajoute("ens_pharmacie", drapeau("pharmacie", VERT), 3, sol=False, seuil=.4)
    for n, f in (("lampadaire_rue", lambda b: lampadaire(b, 1, 5.2)), ("lampadaire_route", lambda b: lampadaire(b, 2, 7.2)), ("abribus_valcendre", abribus), ("tableau_avis", tableau_avis), ("fontaine_valcendre", fontaine), ("cabine_valcendre", cabine), ("borne_incendie", hydrant), ("bloc_beton", beton), ("barriere_foule", barriere), ("barriere_chantier", chantier), ("feu_panne", feu(0)), ("feu_casse", feu(1)), ("borne_trottoir", borne), ("bac_ville", bac), ("banc_ville", lambda b: banc(b, np.eye(4))), ("banc_ville_casse", lambda b: banc(b, np.eye(4), casse=(1, 4))), ("poubelle_ville", lambda b: poubelle(b, np.eye(4)))): P.ajoute(n, f, 5, sol=False, seuil=.35)
if __name__ == "__main__":
    __import__("builtins").print = (lambda p: lambda *a, **k: p(*a, **k) if "dir_" not in str(a) and "entree_" not in str(a) else None)(print); P = Paquet(); tout(P); f = ICI + "/log/directions.json"
    if os.path.exists(f):
        J = json.load(open(f))
        for n, L in J["dir"].items(): P.ajoute(n, directions(L), 3, sol=False, seuil=.4)
        for n, nom in J["entrees"].items(): P.ajoute(n, entree(nom), 3, sol=False, seuil=.4)
    P.ecrit("plus_rue_vraie")
