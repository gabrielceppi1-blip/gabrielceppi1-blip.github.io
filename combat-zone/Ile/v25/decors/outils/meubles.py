"""Things that several places share: benches, bins, lamps, signs on a post, chains, weeds, bolts."""
from geo import *
PA = json.load(open(ICI + "/outils/panneaux.json")); FE = json.load(open(ICI + "/outils/feuilles.json"))
def boulon(b, x, y, z, r=.011, ax="z", t=ACIERM):
    if b.loin: return
    with b(T(x, y, z), {"z": np.eye(4), "x": Ry(90), "X": Ry(-90), "y": Rx(-90), "Y": Rx(90)}[ax]): b.tour([(r * 1.7, 0), (r * 1.7, r * .35), (r, r * .4), (r, r * 1.1), (0, r * 1.25)], "dec_lisse", 6, t=t, us=.4)
def image(b, nom, w=None, h=None, M=None, **k):
    """A sign of our picture, seen from -y. One of the two sides is enough."""
    q = PA[nom]; w = w or h * q[4] / q[5]; h = h or w * q[5] / q[4]
    with b(*([M] if M is not None else [])): b.image("dec_panneaux", q[:4], w, h, **k)
def uni(b, pts, c="uni_vert", **k): u = PA[c]; m = ((u[0] + u[2]) / 2, (u[1] + u[3]) / 2); b.poly("dec_panneaux", pts, None, [m] * len(pts), **k)
def chaine(b, p, q, maille=.036, r=.0035, t=GALVA, us=.3):
    if b.loin: b.tube([p, q], .009, "dec_lisse", 4, t=t); return
    L = math.dist(p, q); n = max(1, int(L / (maille * .78))); M = vers(p, q)
    for i in range(n):
        with b(M, T(0, 0, (i + .5) * L / n), Rz(90 * (i % 2)), Rx(90)):
            c = [(-.32, -.5), (.32, -.5), (.5, 0), (.32, .5), (-.32, .5), (-.5, 0)]; P = [(x * maille * .52, y * maille, 0) for x, y in ((-1, -.42), (-.5, -.62), (.5, -.62), (1, -.42), (1, .42), (.5, .62), (-.5, .62), (-1, .42), (-1, -.42))]; b.tube(P, r, "dec_lisse", 4, False, t=t, us=us)
def corde(b, P, r=.009, t=NOIR, n=5): b.tube(P, r, "dec_lisse", n, t=t, us=.2, sa=.4)
def banc(b, M, dossier=True, casse=0, t=VERT, col=True):
    """A town bench: cast feet, slats of wood."""
    with b(M):
        w = .82
        for x in (-w + .14, w - .14):
            with b(T(x, 0, 0)):
                b.suit([(-.028, -.008), (.028, -.008), (.028, .008), (-.028, .008)], cintre([(0, -.22, .02), (0, -.20, .40), (0, .16, .42)] + ([(0, .27, .84)] if dossier else []), .07), "dec_peint", (1, 0, 0), t=t, us=.35); b.suit([(-.028, -.008), (.028, -.008), (.028, .008), (-.028, .008)], cintre([(0, -.12, .41), (0, .10, .25), (0, .24, .02)], .10), "dec_peint", (1, 0, 0), t=t, us=.35); b.box(-.05, .05, -.27, -.15, 0, .02, "dec_peint", t=t, us=.6); b.box(-.05, .05, .18, .30, 0, .02, "dec_peint", t=t, us=.6); [boulon(b, 0, y, .02, .010) for y in (-.21, .24)]
        L = [(-.19 + i * .105, .435, 0) for i in range(4)] + ([(.232, .60, 1), (.262, .73, 1)] if dossier else [])
        for i, (y, z, d) in enumerate(L):
            if casse and i in casse: continue
            with b(T(0, y, z), Rx(74 if d else 0)): b.box(-w, w, -.045, .045, -.017, .017, "dec_planches", .006, us=.35 + .3 * b.r.random(), sa=.4); [boulon(b, x, 0, .017, .007) for x in (-w + .14, w - .14)]
        if col: b.bloc(-w, w, -.24, .20, 0, .455); dossier and b.bloc(-w, w, .19, .29, .4, .84)
def poubelle(b, M, t=VERT, pleine=True, col=True):
    with b(M):
        b.tour([(.17, .06), (.20, .06), (.20, .10), (.19, .10), (.19, .78), (.205, .78), (.205, .82), (.175, .82), (.17, .55)], "dec_peint", 20, t=t, us=.30)
        for i in range(0 if b.loin else 16):
            with b(Rz(i * 22.5)): b.box(-.022, .022, -.200, -.189, .14, .74, "dec_peint", .003, "xXyzZ", t=t, us=.4)
        b.tube([(0, .23, 0), (0, .23, 1.05)], .024, "dec_peint", 8, t=t, us=.4); b.box(-.06, .06, .17, .24, .30, .36, "dec_peint", t=t); b.box(-.06, .06, .17, .24, .64, .70, "dec_peint", t=t)
        with b(T(0, .05, 1.02), Rx(-8)): b.tour([(0, .02), (.23, 0), (.235, .015), (.20, .05), (0, .085)], "dec_peint", 18, t=t, us=.4)
        if pleine:
            with b(T(.0, 0, .30), E(.62)): b.objet("trashbag")
        if col: b.bcyl([(0, .02, 0), (0, .02, 1.05)], .22)
def lampadaire(b, genre, h=3.6, t=VERT, tordu=0):
    """Three kinds: 0 for the squares (a round lantern), 1 for the streets (a bent arm), 2 for the roads and the quays (a high steel mast)."""
    if genre == 0:
        b.tour([(.15, -.4), (.15, .03), (.135, .05), (.11, .30), (.085, .36), (.10, .39), (.055, .46), (.045, 1.2), (.055, 1.22), (.045, 1.25), (.036, h - .62), (.055, h - .60), (.055, h - .56), (.03, h - .54)], "dec_peint", 16, t=t, us=.30, sa=.35)
        with b(T(0, 0, h - .54)):
            b.tour([(.03, 0), (.10, .02), (.125, .06), (.125, .075)], "dec_peint", 14, t=t); b.tour([(.105, .07), (.155, .40)], "dec_lampe", 14, t=LAIT); b.tour([(.17, .39), (.175, .41), (.24, .43), (.22, .47), (.10, .56), (.035, .60), (.03, .66), (0, .68)], "dec_peint", 16, t=t, us=.3); b.tour([(0, .385), (.17, .39)], "dec_peint", 12, t=BLANC)
            [b.tube([(.115 * math.cos(a), .115 * math.sin(a), .07), (.165 * math.cos(a), .165 * math.sin(a), .40)], .007, "dec_peint", 5, t=t) for a in np.radians((45, 135, 225, 315))]
        b.lamps.append((0, 0, h - .3)); b.bcyl([(0, 0, 0), (0, 0, h)], .12)
    elif genre == 1:
        b.tour([(.16, -.4), (.16, .04), (.14, .06), (.12, .85), (.13, .87), (.10, .90), (.065, .95), (.048, h - .6)], "dec_peint", 14, t=t, us=.35, sa=.4); b.box(-.05, .05, -.135, -.10, .25, .62, "dec_peint", .006, t=t, us=.4); boulon(b, .03, -.135, .44, .008, "Y")
        A = [(1.05 * (1 - math.cos(a)) * .5, 0, h - .6 + .60 * math.sin(a)) for a in np.linspace(0, math.pi * .62, 12)]; b.tube(A, np.linspace(.046, .028, 12), "dec_peint", 10, t=t, us=.3); x, _, z = A[-1]; b.tube([(0, 0, h - .75), (.22, 0, h - .35), (.34, 0, h - .07)], .012, "dec_peint", 6, t=t)
        with b(T(x + .02, 0, z - .02)): b.tour([(.02, .06), (.05, .05), (.06, .01), (.24, -.10), (.25, -.12), (.235, -.12), (.10, -.03)], "dec_peint", 18, t=t, us=.35); b.tour([(0, -.20), (.07, -.18), (.105, -.12), (.10, -.06)], "dec_lampe", 14, t=LAIT); b.lamps.append((x, 0, z - .15))
        b.bcyl([(0, 0, 0), (0, 0, h - .3)], .13)
    else:
        b.box(-.19, .19, -.19, .19, -.4, .05, "kit_pierre_seuil", .02); b.box(-.15, .15, -.15, .15, .05, .07, "dec_zinc", us=.4); [boulon(b, x, y, .07, .016) for x in (-.11, .11) for y in (-.11, .11)]; b.tour([(.10, .07), (.10, .10), (.085, .12), (.045, h)], "dec_zinc", 8, lisse=20, us=.30, sa=.5); b.box(-.045, .045, -.105, -.07, .55, .95, "dec_zinc", .004, us=.4)
        for s in (0,) if h < 7 else (0, 180):
            with b(T(0, 0, h - .05), Rz(s)): b.tube(cintre([(0, 0, -.1), (0, 0, .12), (1.15, 0, .30)], .15), .03, "dec_zinc", 8, us=.3); M = T(1.35, 0, .31) @ Ry(-7); b(M); b.box(-.32, .30, -.13, .13, -.05, .045, "dec_peint", .03, t=GRISC, us=.25, sa=.5); b.box(-.28, .10, -.10, .10, -.066, -.05, "dec_lampe", .006, t=LAIT); b.__exit__(); b.lamps.append((1.3, 0, h + .2))
        b.bcyl([(0, 0, 0), (0, 0, h)], .11)
def poteau(b, h, r=.030, z0=-.35, t=GALVA, us=.3): b.tube([(0, 0, z0), (0, 0, h)], r, "dec_lisse", 10, t=t, us=us, sa=.4); b.tour([(r + .003, h - .01), (r + .003, h + .012), (0, h + .02)], "dec_lisse", 10, t=PNOIR); b.bcyl([(0, 0, 0), (0, 0, h)], r + .02)
FORMES = dict(tri=lambda w: [(-w / 2, -w * .4), (w / 2, -w * .4), (0, w * .47)])
def signal(b, nom, taille=.72, z=2.0, dos=GRISC, impacts=0, us=.10, t=None):
    """A road sign: a plate with a folded edge, its brackets, its picture in front (seen from -y)."""
    q = PA[nom]; w = taille; h = w * q[5] / q[4]; g = nom[2:]
    if nom.startswith("r_") and q[5] < q[4] and q[4] == 176:           # triangle: the picture is 176 x 160, points at 2/156, 88/2
        P = [((x / 176 - .5) * w, (.5 - y / 160) * h) for x, y in ((3, 155), (173, 155), (88, 3))]
    elif g == "arret": P = [(w * .5 * 1.04 * math.cos(a), h * .5 * 1.04 * math.sin(a)) for a in np.radians(np.arange(22.5, 360, 45))]
    elif g in ("vit30", "vit50", "interdit", "poids", "station"): P = [(w * .485 * math.cos(a), h * .485 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 29)[:-1]]
    else: P = rond(-w / 2, -h / 2, w / 2, h / 2, min(w, h) * .07, 3)
    with b(T(0, 0, z)):
        u = [(q[0] + (x / w + .5) * (q[2] - q[0]), q[1] + (.5 - y / h) * (q[3] - q[1])) for x, y in P]; b.poly("dec_panneaux", [(x, -.0165, y) for x, y in P], (0, -1, 0), u, oreilles(P), us=us, sa=.35); b.prisme(P, .016, "dec_lisse", t=dos, us=.35); [b.box(-min(w, h) * .38, min(w, h) * .38, 0, .022, k * h * .22 - .015 - (h * .08 if len(P) == 3 else 0), k * h * .22 + .015 - (h * .08 if len(P) == 3 else 0), "dec_lisse", t=GALVA, us=.4) for k in (-1, 1)]
def herbes(b, L, us=.6):
    """Weeds: tufts of grass, docks, dandelions. L: (x, y, z, size, kind)."""
    for x, y, z, k, g in L:
        a0 = b.r.random() * 360
        with b(T(x, y, z), Rz(a0), E(k)):
            if g == "herbe" or b.loin:
                u = FE["herbe"]
                for a in (0, 90) if not b.loin else (0,):
                    with b(Rz(a)): b.tri("dec_feuilles", [(-.32, 0, -.01), (.32, 0, -.01), (.36, .05, .52), (-.36, .05, .52)], (0, 0, 1), [(u[0], u[3]), (u[2], u[3]), (u[2], u[1]), (u[0], u[1])], [(0, 1, 2), (0, 2, 3)], 0, [0, 0, us, us], 0)
            else:
                n = dict(dock=6, pissenlit=8, ortie=7, touffe=4)[g]
                for i in range(n): feuille(b, g if g != "touffe" else "ortie", .34 * (.7 + .5 * b.r.random()), .15 if g == "dock" else .085 if g == "pissenlit" else .2, i * 360 / n + b.r.uniform(-20, 20), b.r.uniform(25, 62) if g != "pissenlit" else b.r.uniform(8, 30), .5)
                if g == "pissenlit":
                    u = FE["fleur"]; b.tube([(0, 0, 0), (.02, 0, .16), (.03, .01, .22)], .003, "dec_lisse", 4, t=HERBE)
                    with b(T(.03, .01, .222)): b.poly("dec_feuilles", [(-.03, -.03, 0), (.03, -.03, 0), (.03, .03, 0), (-.03, .03, 0)], (0, 0, 1), [(u[0], u[3]), (u[2], u[3]), (u[2], u[1]), (u[0], u[1])])
def feuille(b, nom, L, w, cap, haut, courbe=.6, n=3, t=0, us=.3):
    """One leaf from the origin: cap degrees round z, haut degrees above the ground, falling at its end."""
    u = FE[nom]; P, U, W = [], [], []; a = math.radians(haut); x = z = 0; k = 1 if b.loin else n
    for i in range(k + 1):
        t_ = i / k; P += [(x, -w / 2, z), (x, 0, z - w * .10), (x, w / 2, z)]; v = u[3] + (u[1] - u[3]) * t_; U += [(u[0], v), ((u[0] + u[2]) / 2, v), (u[2], v)]; W += [us * t_] * 3; q = a - courbe * t_ * 1.6; x += math.cos(q) * L / k; z += math.sin(q) * L / k
    X = [q for i in range(k) for j in range(2) for q in ((i * 3 + j, i * 3 + j + 1, i * 3 + j + 4), (i * 3 + j, i * 3 + j + 4, i * 3 + j + 3))]
    with b(Rz(cap)): b.tri("dec_feuilles", P, (0, 0, 1), U, X, t, W, 0)
def cailloux(b, L, m="kit_pierre_seuil"):
    for x, y, z, r in L:
        with b(T(x, y, z), Rz(b.r.random() * 360), E(1, b.r.uniform(.6, .95), b.r.uniform(.45, .8))): b.tour([(0, -r), (r * .8, -r * .6), (r, 0), (r * .7, r * .6), (0, r * .8)], m, 5, lisse=20)
def pneu(b, M, jante=False, col=True, k=1.0):
    """A tyre lying flat (its axle upright)."""
    with b(M, E(k)):
        with b(T(0, 0, .08), Rx(90)):
            b.objet("old_tyre")
            if jante: b.objet("rusted_wheel_rim_01")
        if col: b.bcyl([(0, 0, 0), (0, 0, .16)], .30, 8)
