"""Small places that tell something: the market stopped in the middle, the sports field, the camp under canvas, the wrecked check point, the kitchen garden with its greenhouse."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from batir import *
import aire as AI, rue as RU
# ---------- market ----------
def tas(b, n, x0, x1, y0, y1, z, nb, k=1., pas=.075, t=0):
    """A heap of fruit or vegetables in a crate."""
    if b.loin: b.box(x0, x1, y0, y1, z, z + .08, "dec_lisse", t=t); return
    for i in range(nb): b(T(b.r.uniform(x0, x1), b.r.uniform(y0, y1), z + .05 * (i / nb) + b.r.uniform(0, .03)), Rz(b.r.random() * 360), Rx(b.r.uniform(-60, 60)), E(k)).__enter__(); b.objet(n, 0, 0, petit=n != "food_pears_asian_01"); b.__exit__()
def cageot(b, M, quoi=None, plein=1.):
    """A light crate of thin wood."""
    w, d, h = .27, .19, .17
    with b(M):
        for x in (-w, w):
            for y in (-d, d): b.box(x - .012, x + .012, y - .012, y + .012, 0, h + .02, "dec_planches", 0, us=.2)
        for z in (.045, .125): [b.box(-w, w, y - .004, y + .004, z - .028, z + .028, "dec_planches", 0, "yYZ", fil=0, us=.2) for y in (-d, d)]; [b.box(x - .004, x + .004, -d, d, z - .028, z + .028, "dec_planches", 0, "xXZ", fil=1, us=.2) for x in (-w, w)]
        b.box(-w, w, -d, d, 0, .010, "dec_planches", 0, "zZ", us=.3)
        if quoi == "poires": [b(T(b.r.uniform(-.19, .19), b.r.uniform(-.11, .11), .03 + .035 * (i // 5)), Rz(b.r.random() * 360), E(1.05)).__enter__() or b.objet("food_pears_asian_01", 0, 0, petit=i % 3 > 0) or b.__exit__() for i in range(int(9 * plein))]
        elif quoi == "oignons": tas(b, "yellow_onion", -.22, .22, -.14, .14, .02, int(34 * plein), 1.0, t=ORANGE)
        elif quoi == "patates": tas(b, "sweet_potato", -.22, .22, -.14, .14, .03, int(36 * plein), 1.1, t=CUIR)
        elif quoi == "choux": [chou(b, T(x + b.r.uniform(-.02, .02), y, .02), .8) for x in (-.16, 0, .16) for y in (-.09, .09)]
        elif quoi == "pain": [b(T(b.r.uniform(-.14, .14), -.13 + i * .05, .07), Rz(b.r.uniform(-9, 9)), Ry(90)).__enter__() or b.tour([(0, -.22), (.022, -.20), (.038, -.12), (.040, .12), (.022, .20), (0, .22)], "dec_lisse", 8, t=TAN, us=.6) or b.__exit__() for i in range(6)]
def chou(b, M, k=1.):
    with b(M, E(k)):
        b(T(0, 0, .10)).__enter__(); b.boule(.085, "dec_lisse", 10, 5, t=HERBE, us=.3, sa=.0); b.__exit__()
        for i in range(9 if not b.loin else 3): b(T(0, 0, .03)).__enter__(); feuille(b, "dock", b.r.uniform(.20, .27), .20, i * 40 + b.r.uniform(-9, 9), 58 if i % 2 else 24, -.35 if i % 2 else .1, t=CIEL if False else 0, us=.1); b.__exit__()
def etal(genre, tombe=0):
    """A market stall: table on trestles, awning of two colours. tombe: the awning has fallen on one side."""
    def f(b):
        w, d, h = 1.15, .50, .80; c = ((ROUGE, CREME), (VERT, CREME), (BLEU, BLANC), (ORANGE, CREME))[genre]; r = b.r
        for x in (-w - .05, w + .05):
            for y in (-d - .25, d + .45): H = 2.05 if y < 0 else 2.35; H = .9 if tombe and x > 0 else H; b.tube([(x, y, -.25), (x, y, H)], .020, "dec_lisse", 8, t=GALVA, us=.3); b.bcyl([(x, y, 0), (x, y, H)], .035)
        def toile(u, v): y = -d - .55 + (2 * d + 1.05) * v; z = 2.02 + .33 * v - .05 * math.sin(v * math.pi) - .03 * math.sin(u * math.pi * 2) ** 2; k = max(0, u - .35) / .65 if tombe else 0; x = -w - .18 + (2 * w + .36) * u; return (x - .10 * k, y - .25 * k ** 2, z - (1.35 * k ** 1.3 + .10 * math.sin(v * 8) * k))
        n = 10
        for i in range(n if not b.loin else 4): m = n if not b.loin else 4; b.nappe(lambda u, v, i=i: toile((i + u) / m, v), 2, 7, "dec_toile", t=c[i % 2], us=.35 + .3 * tombe, sa=.4); b.nappe(lambda u, v, i=i: (lambda p: (p[0], p[1] - .004, p[2] - .20 * v * (1 - .25 * abs(math.sin(((i + u) / m) * 31)))))(toile((i + u) / m, 0)), 2, 1, "dec_toile", t=c[i % 2], us=.35)
        b.box(-w, w, -d, d, h - .03, h, "dec_planches", .005, fil=0, us=.3, sa=.3); [b.tube([(x, y * .9, 0), (x, 0, h - .04)], .022, "dec_poutre", 4, us=.3) for x in (-w + .2, w - .2) for y in (-d, d)]; b.bloc(-w, w, -d, d, h - .06, h + .02); b.bloc(-w + .1, w - .1, -.1, .1, 0, h)
        b.nappe(lambda u, v: (-w - .01 + 2 * (w + .01) * u, -d - .012 - .02 * math.sin(u * 40) * v, h - .02 - .52 * v), 24, 2, "dec_toile", t=(VERT, OCRE, BLEU, OXYDE)[genre], us=.3, sa=.5)
        if genre == 0: L = [("poires", -.86), ("oignons", -.29), ("patates", .28), ("choux", .85)]; [cageot(b, T(x, .22, h + .06) @ Rx(12), q, .9) or cageot(b, T(x, -.24, h) @ Rx(12), L[(i + 1) % 4][0], .6) for i, (q, x) in enumerate(L)]
        elif genre == 1:
            for i in range(11): x, y = -.95 + (i % 6) * .36, -.22 + (i // 6) * .40; k = r.uniform(.8, 1.15); b(T(x, y, h), E(k)).__enter__(); b.tour([(.14, 0), (.15, .02), (.15, .085), (.14, .10), (0, .10)], "dec_lisse", 16, 0 if i % 4 else 60, 360, t=(OCRE, CREME, TAN)[i % 3], us=.6, sa=.3); b.__exit__()
            b.box(.55, .85, -.36, -.16, h, h + .02, "dec_planches", .004, fil=0); b.box(.60, .78, -.27, -.262, h + .02, h + .06, "dec_lisse", 0, t=ACIER)
        elif genre == 2:
            for i in range(26): x, y = -.98 + (i % 9) * .13, -.30 + (i // 9) * .15; b(T(x, y, h)).__enter__(); b.tour([(.036, 0), (.038, .01), (.038, .075), (.030, .085)], "dec_lisse", 10, t=(OCRE, ORANGE, CUIR)[i % 3], us=0); b.tour([(.034, .083), (.034, .10), (0, .10)], "dec_lisse", 10, t=(OCRE, ROUGE)[i % 2]); b.__exit__()
            cageot(b, T(.55, .12, h) @ Rz(5), "pain"); b(T(.90, -.18, h), Rz(8)).__enter__(); b.objet("wicker_basket_01"); b.__exit__()
        else: [cageot(b, T(x, y, h) @ Rz(r.uniform(-9, 9)), q, .5) for x, y, q in ((-.7, .1, "oignons"), (0, 0, "patates"))]
        if genre < 3:                                            # scales, slates with prices
            b(T(.0 if genre else -.02, .30 if genre else -.0, h + (0 if genre else .0))).__enter__(); b.__exit__()
            for i, x in enumerate((-.62, .05, .66)): b(T(x, -d + .03, h + (.24 if genre == 0 else .14)), Rx(-8)).__enter__(); image(b, f"ardoise_{(i + genre * 2) % 6}", .20, None, T(0, 0, 0), us=.05); b.box(-.10, .10, .002, .008, -.065, .065, "dec_planches"); b.tube([(0, .006, -.06), (0, .006, -.22)], .004, "dec_planches", 4); b.__exit__()
        for i in range(3): cageot(b, T(-.6 + .55 * i, d + .15, 0) @ Rz(r.uniform(-14, 14)), (None, "oignons", None)[i])
    return f
def renverse(b):
    """What the crowd knocked over when the sirens began: a table on its side, crates, onions and pears on the ground."""
    r = b.r
    with b(T(0, 0, .52), Rx(78), T(0, 0, 0)): b.box(-1.1, 1.1, -.5, .5, -.015, .015, "dec_planches", .005, fil=0, us=.4, sa=.4); [b.tube([(x, y, 0), (x, y * .3, -.72)], .022, "dec_poutre", 4, us=.3) for x in (-.9, .9) for y in (-.45, .45)]
    b.bloc(-1.1, 1.1, -.16, .16, 0, 1.02)
    for x, y, a, q in ((-1.5, -.7, 20, None), (-.9, -1.2, -35, "patates"), (.9, -.9, 70, None), (1.6, -.2, 10, "oignons")): cageot(b, T(x, y, 0) @ Rz(a), q, .4)
    b(T(.3, -1.1, .19), Rz(33), Rx(90)).__enter__(); cageot(b, np.eye(4)); b.__exit__()
    if not b.loin:
        for _ in range(34): x, y = r.gauss(.1, .9), r.gauss(-1.0, .55); b(T(x, y, .0), Rz(r.random() * 360)).__enter__(); b.objet(r.choice(("yellow_onion", "sweet_potato", "yellow_onion")), 0, .2, petit=True); b.__exit__()
    b(T(-.2, -.7, .0), Rz(60)).__enter__(); b.objet("wicker_basket_01"); b.__exit__()
def guirlande(b):
    """Small flags between two poles, 9 m apart."""
    for x in (-4.5, 4.5): b.tube([(x, 0, -.4), (x, 0, 3.6)], .032, "dec_planches", 8, us=.4); b.bcyl([(x, 0, 0), (x, 0, 3.6)], .05)
    P = pend((-4.5, 0, 3.5), (4.5, 0, 3.5), .55, 30); b.tube(P, .005, "dec_lisse", 4, t=CREME)
    for i in range(1, 30): p = P[i]; c = (ROUGE, CREME, BLEU, JAUNE, VERT)[i % 5]; a = b.r.uniform(-18, 18); s_ = math.sin(math.radians(a)); b.poly("dec_toile", [(p[0] - .10, 0, p[2]), (p[0], s_ * .26, p[2] - .27), (p[0] + .10, 0, p[2])], None, t=c, us=.3) if i % 9 != 4 else None
# ---------- sports field ----------
def but(b, casse=0):
    """A goal of 5 x 2.1 m with its net; it opens to -y."""
    w, h, p = 2.5, 2.10, 1.5
    with b(Rx(0)):
        b.tube(cintre([(-w, 0, -.3), (-w, 0, h), (w, 0, h), (w, 0, -.3)], .06), .055, "dec_peint", 14, t=BLANC, us=.42, sa=.4); [b.tube(cintre([(e * w, 0, h), (e * w, .75, h), (e * w, p, .04)], .15), .020, "dec_lisse", 8, t=GALVA, us=.4) for e in (-1, 1)]; b.tube([(-w, p, .04), (w, p, .04)], .022, "dec_lisse", 8, t=GALVA)
        for e in (-1, 1): b.bcyl([(e * w, 0, 0), (e * w, 0, h)], .07)
        b.bcyl([(-w, 0, h), (w, 0, h)], .07)
        dos = lambda u, v: (-w + 2 * w * u, .75 + (p - .75) * v - .10 * math.sin(v * math.pi), h - (h - .05) * v - .04 * math.sin(u * math.pi)); haut = lambda u, v: (-w + 2 * w * u, .75 * v, h - .05 * math.sin(u * math.pi) * math.sin(v * math.pi))
        def filet(f, n, m, trou=None):
            for i in range(n + 1): P = [f(i / n, j / 6) for j in range(7)]; [b.tube([p, q], .0035, "dec_lisse", 3, False, t=BLANC, us=0) for j, (p, q) in enumerate(zip(P, P[1:])) if not (trou and trou(i / n, (j + .5) / 6))]
            for j in range(m + 1): P = [f(i / 12, j / m) for i in range(13)]; [b.tube([p, q], .0035, "dec_lisse", 3, False, t=BLANC, us=0) for i, (p, q) in enumerate(zip(P, P[1:])) if not (trou and trou((i + .5) / 12, j / m))]
        if not b.loin: filet(dos, 26, 12, (lambda u, v: (u - .68) ** 2 / .012 + (v - .62) ** 2 / .05 < 1) if casse else None); filet(haut, 26, 4)
        if not b.loin: [filet(lambda u, v, e=e: (e * w, (.75 + (p - .75) * u) * (v if False else 1) * (1) if False else (.75 * (1 - v) + (.75 + (p - .75) * 1) * v) * u, h - (h - .05) * v), 6, 10) for e in (-1, 1)]
def gradin(b):
    """A small stand of wood on a steel frame, three rows, 8 m; one can hide behind it, or go under it."""
    L = 4.0
    for k in range(3):
        y, z = -.9 + k * .75, .45 + k * .42; [b.box(-L, L, y - .16 + i * .165, y - .01 + i * .165, z - .04, z, "dec_planches", .006, fil=0, us=.45, sa=.5) for i in range(2)]; b.box(-L, L, y + .20, y + .42, z - .30, z - .26, "dec_planches", .006, fil=0, us=.5, sa=.6) if k < 2 else None; b.bloc(-L, L, y - .17, y + .17, z - .04, z)
    for x in np.linspace(-L + .1, L - .1, 5):
        b.tube([(x, -1.05, .02), (x, .95, 1.22)], .028, "dec_peint", 8, t=BLEU, us=.4); b.tube([(x, .95, -.2), (x, .95, 2.05)], .028, "dec_peint", 8, t=BLEU, us=.4); b.tube([(x, -1.05, .02), (x, .95, .02)], .022, "dec_peint", 6, t=BLEU); [b.tube([(x, -.9 + k * .75, 0), (x, -.9 + k * .75, .42 + k * .42)], .022, "dec_peint", 6, t=BLEU) for k in range(3)]; b.bcyl([(x, .95, 0), (x, .95, 2.0)], .05)
    for z in (1.65, 2.05): b.tube([(-L + .1, .95, z), (L - .1, .95, z)], .022, "dec_peint", 8, t=BLEU, us=.4)
    b.box(-L + .1, L - .1, .955, .985, .95, 1.58, "dec_planches", .005, fil=0, us=.4, sa=.5); image(b, "stade", 4.6, None, T(0, .987, 1.27) @ Rz(180), us=.3, sa=.5); b.bloc(-L, L, .93, 1.0, .9, 2.05); b.bute([(-L, -1.1, .02), (L, -1.1, .02), (L, .95, 1.25), (-L, .95, 1.25)])
def score(b):
    for x in (-.95, .95): b(T(x, .06)).__enter__(); poteau(b, 3.1, .04, -.5); b.__exit__()
    b.box(-1.15, 1.15, -.04, .04, 1.75, 3.05, "dec_peint", .015, t=VERT, us=.3); image(b, "score", 2.18, 1.22, T(0, -.044, 2.40), us=.18, sa=.4); b.bloc(-1.15, 1.15, -.05, .05, 1.75, 3.05)
def corner(b): b.tube([(0, 0, -.3), (0, 0, 1.45)], .014, "dec_lisse", 6, t=JAUNE, us=.2); b.nappe(lambda u, v: (.32 * u, .03 * math.sin(u * 7), 1.42 - .26 * v - .04 * u), 5, 2, "dec_toile", t=ROUGE, us=.4)
# ---------- camp under canvas ----------
def tente_toit(b, w, l, h, m, t, us=.4, ouvert=(1, 1), creux=.06):
    """A ridge tent along y: w half width, l half length, h height of the ridge, m height of the side walls."""
    pli = lambda u, v: .018 * math.sin(u * 23 + v * 5) + .012 * math.sin(u * 51)
    for e in (-1, 1):
        f = lambda u, v, e=e: (e * w * v * 1.04, -l + 2 * l * u, h - (h - m) * v - creux * math.sin(v * math.pi) - .05 * math.sin(u * math.pi * 3) ** 2 * v + pli(u, v) * .3); g = lambda u, v, e=e: (e * (w * 1.04 + .05 * v + pli(u, v)), -l + 2 * l * u, m * (1 - v) + .02); s_ = e
        A = (lambda u, v: f(u, v)) if e < 0 else (lambda u, v: f(1 - u, v)); C = (lambda u, v: g(u, v)) if e < 0 else (lambda u, v: g(1 - u, v)); b.nappe(A, 16, 6, "dec_toile", t=t, us=us, sa=.5); b.nappe(C, 20, 3, "dec_toile", t=t, us=lambda u, v: us + .5 * v, sa=.5); P = [f(u, 0) for u in (0, 1)]; Q = [f(u, 1) for u in (0, 1)]; b.bute([Q[0], Q[1], P[1], P[0]]); b.bute([(e * w * 1.04, -l, 0), (e * w * 1.04, l, 0), (e * w * 1.04, l, m), (e * w * 1.04, -l, m)])
        for k in range(4 if not b.loin else 0): y = -l + 2 * l * (k + .5) / 4; b.tube([(e * w * 1.04, y, m), (e * (w + .85), y, .02)], .006, "dec_lisse", 4, t=CREME); b.tube([(e * (w + .80), y, .12), (e * (w + .88), y, -.12)], .012, "dec_lisse", 5, t=ACIERM, us=.8)
    for f_, o in ((-1, ouvert[0]), (1, ouvert[1])):
        b.tube([(0, f_ * (l - .05), 0), (0, f_ * (l - .05), h)], .03, "dec_poutre", 8, us=.3); b.bcyl([(0, f_ * (l - .05), 0), (0, f_ * (l - .05), h)], .04)
        for e in (-1, 1):
            if o: b.nappe(lambda u, v, e=e: (e * (w * 1.0 - (.62 * w) * (1 - v) * 0 - .20 * u - (w * .62) * v ** 2 * (1 - u) * .0) * 1.0 if False else e * (w * (1 - v * .97)) - e * .12 * u * (1 - v), f_ * (l + .02 + .10 * math.sin(u * 9 + v * 3)), .04 + (m + (h - m) * v - .04) * (1 - u) + (u) * (m * .1 + (h - m) * v * .98)) if False else (e * (w - (.16 + .10 * math.sin(v * 8)) * u - w * .96 * max(0, v - m / h) / (1 - m / h)), f_ * (l + .03 + .05 * math.sin(v * 13) * u), v * h * .985 + .02), 4, 9, "dec_toile", t=t, us=us + .1, sa=.5)
            else: b.nappe(lambda u, v, e=e: (e * u * (w if v < m / h else w * (1 - (v - m / h) / (1 - m / h))), f_ * (l + .02 + .03 * math.sin(u * 17)), v * h * .985 + .02), 6, 8, "dec_toile", t=t, us=us + .1, sa=.5)
        if not o: b.bute([(-w, f_ * l, 0), (w, f_ * l, 0), (w, f_ * l, m), (0, f_ * l, h), (-w, f_ * l, m)])
def lit(b, M, t=OLIVE, defait=0):
    """A camp bed with its blanket."""
    with b(M):
        [b.tube([(x, -.95, .40), (x, .95, .40)], .016, "dec_lisse", 6, t=GALVA) for x in (-.33, .33)]; b.nappe(lambda u, v: (-.33 + .66 * u, -.93 + 1.86 * v, .40 - .035 * math.sin(u * math.pi)), 3, 5, "dec_toile", t=OLIVE, us=.3)
        for y in (-.85, 0, .85): b.tube([(-.33, y, .40), (.28, y, 0)], .012, "dec_lisse", 5, t=GALVA); b.tube([(.33, y, .40), (-.28, y, 0)], .012, "dec_lisse", 5, t=GALVA)
        b.nappe(lambda u, v: (-.36 + .72 * u, -.55 + 1.45 * v + .10 * defait * math.sin(u * 6), .44 + .03 * math.sin(u * 9 + v * 4) * math.sin(v * 7) + .05 * defait * math.sin(u * 5 + v * 8) ** 2 - .16 * (abs(2 * u - 1) ** 6)), 9, 10, "dec_toile", t=t, us=.3, sa=.4); b(T(0, -.74, .47)).__enter__(); b.nappe(lambda u, v: ((u - .5) * .50, (v - .5) * .30, .055 * (math.sin(u * math.pi) * math.sin(v * math.pi)) ** .4), 6, 5, "dec_toile", t=CREME, us=.3); b.__exit__(); b.bloc(-.35, .35, -.95, .95, 0, .46)
def tente_petite(t, ouvert):
    def f(b): tente_toit(b, 1.45, 1.9, 2.15, .75, t, .42, ouvert); b.poly("dec_toile", [(-1.4, -1.85, .012), (1.4, -1.85, .012), (1.4, 1.85, .012), (-1.4, 1.85, .012)], (0, 0, 1), t=OLIVE, us=.6, sa=.8); lit(b, T(-.95, .1, .01), (BLEU, OXYDE, TURQ)[t % 3], 1); lit(b, T(.95, -.1, .01), TAN); b(T(.55, 1.45, .01), Rz(30)).__enter__(); b.objet("vintage_suitcase"); b.__exit__(); b(T(-.3, 1.5, .012), Rz(10), E(.9)).__enter__(); b.objet("wooden_bucket_01"); b.__exit__()
    return f
def tente_accueil(b):
    """The reception tent of the camp, 5.4 x 7 m, open at both ends: tables, beds, a stove."""
    tente_toit(b, 2.7, 3.5, 3.0, 1.55, BLANC, .42, (1, 1), .10); b.poly("dec_toile", [(-2.6, -3.4, .012), (2.6, -3.4, .012), (2.6, 3.4, .012), (-2.6, 3.4, .012)], (0, 0, 1), t=OLIVE, us=.6, sa=.9)
    for i in range(3): lit(b, T(-2.05, -2.2 + i * 2.15, .01), (BLEU, TAN, OXYDE)[i], i % 2)
    b.box(1.35, 2.15, -2.9, -1.0, .72, .75, "dec_planches", .006, fil=1, us=.3); [b.tube([(1.75 + e * .35, y, 0), (1.75 - e * .2, y, .72)], .016, "dec_lisse", 6, t=GALVA) for e in (-1, 1) for y in (-2.7, -1.2)]; b.bloc(1.35, 2.15, -2.9, -1.0, 0, .75)
    for i in range(7): b(T(1.55 + (i % 3) * .2, -2.7 + (i // 3) * .24, .75)).__enter__(); b.tour([(.045, 0), (.05, .09), (.047, .09), (.04, .01), (0, .01)], "dec_lisse", 10, t=(BLANC, BLEU)[i % 2], us=.3); b.__exit__()
    b(T(1.75, -1.3, .75)).__enter__(); marmite(b); b.__exit__(); b(T(1.9, 1.9)).__enter__(); b.objet("barrel_stove"); b.bcyl([(0, 0, 0), (0, 0, .86)], .3); b.__exit__(); b(T(2.05, .4), Rz(-80)).__enter__(); b.objet("plastic_monobloc_chair_01"); b.bloc(-.28, .28, -.26, .28, 0, .45); b.__exit__(); [b(T(1.9, 2.9 + .0 * i, .35 * i), Rz(9 * i)).__enter__() or b.objet("wooden_crate_01") or b.bloc(-.4, .4, -.2, .2, 0, .34) or b.__exit__() for i in range(2)]
    q = PA["refuge"]; b(T(0, -3.62, 2.02)).__enter__(); b.__exit__()
def marmite(b): b.tour([(.17, 0), (.18, .02), (.18, .24), (.19, .25), (.19, .26), (.165, .26), (.165, .05), (0, .05)], "dec_lisse", 20, t=GALVA, us=.35, sa=.5); [b(T(e * .19, 0, .19), Ry(90), Rx(0)).__enter__() or b.tore(.035, .006, "dec_lisse", 10, 5, 0, 360, t=ACIERM) or b.__exit__() for e in (-1, 1)]; b.tube([(.05, .02, .10), (.16, .06, .40)], .008, "dec_lisse", 6, t=ACIER)
def cuisine(b):
    """The soup kitchen in the open: a big stove, pots, a table, wood."""
    b.box(-.75, .75, -.35, .35, .28, .86, "dec_peint", .02, t=OLIVE, us=.45, sa=.6); [b.box(x - .03, x + .03, y - .03, y + .03, 0, .3, "dec_peint", 0, t=OLIVE) for x in (-.7, .7) for y in (-.3, .3)]; b.box(-.78, .78, -.38, .38, .86, .89, "dec_lisse", .006, t=ACIERM, us=.7, sa=.7); [b.box(x - .17, x + .17, -.37, -.35, .42, .70, "dec_lisse", .008, t=NOIR, us=.5) for x in (-.38, .38)]; b.bloc(-.78, .78, -.38, .38, 0, .89)
    for x in (-.38, .36): b(T(x, 0, .89), E(1.25)).__enter__(); marmite(b); b.__exit__()
    b.tube([(.62, .22, .88), (.62, .22, 2.2)], .06, "dec_lisse", 10, t=ACIERM, us=.8); b(T(.62, .22, 2.2)).__enter__(); b.tour([(.06, 0), (.12, .06), (0, .14)], "dec_lisse", 10, t=ACIERM, us=.8); b.__exit__()
    b(T(2.2, .1), Rz(8)).__enter__(); b.objet("wooden_picnic_table"); b.bloc(-.42, .42, -1.45, 1.45, 0, .75); b.__exit__()
    for i in range(14): b(T(-1.5 + (i % 5) * .10 - .1, .0, .07 + (i // 5) * .11), Rx(90), Rz(b.r.random() * 90)).__enter__(); b.tour([(0, -.22), (.055, -.22), (.052, .22), (0, .22)], "dec_poutre", 7, us=.3); b.__exit__()
def citerne_eau(b):
    """The water point: a white tank on a frame, four taps, cans that wait their turn."""
    b.box(-.9, .9, -.7, .7, -.2, .10, "dec_poutre", .012, fil=0, us=.4); [b.box(x - .05, x + .05, y - .05, y + .05, .1, .55, "dec_poutre", .008, fil=2, us=.3) for x in (-.7, .7) for y in (-.5, .5)]; b.box(-.8, .8, -.6, .6, .50, .58, "dec_poutre", .008, fil=0, us=.3); b.box(-.72, .72, -.55, .55, .58, 1.58, "dec_lisse", .07, t=PBLANC, us=.4, sa=.7)
    for x in np.linspace(-.72, .72, 6): b.box(x - .012, x + .012, -.565, .565, .56, 1.60, "dec_lisse", .004, t=GALVA)
    [b.box(-.735, .735, -.567, .567, z - .012, z + .012, "dec_lisse", .004, t=GALVA) for z in (.72, 1.08, 1.44)]; b(T(0, 0, 1.58)).__enter__(); b.tour([(.17, 0), (.17, .05), (0, .06)], "dec_lisse", 16, t=BLEU); b.__exit__(); b.tube([(-.6, -.62, .66), (.6, -.62, .66)], .02, "dec_lisse", 8, t=ACIERM); [b.tube(cintre([(x, -.62, .66), (x, -.72, .66), (x, -.72, .58)], .03), .012, "dec_lisse", 6, t=CUIVRE) for x in (-.5, -.17, .17, .5)]; b.bloc(-.9, .9, -.7, .7, 0, 1.6)
    for x, y, a, t in ((-.5, -.95, 10, BLEU), (-.1, -1.05, 60, BLANC), (.35, -.98, 0, ROUGE), (.7, -1.3, 30, BLEU), (.2, -1.45, 80, BLANC)): b(T(x, y), Rz(a)).__enter__(); b.box(-.13, .13, -.085, .085, 0, .34, "dec_lisse", .03, t=t, us=.3, sa=.4); b.tube(cintre([(-.07, 0, .33), (-.06, 0, .39), (.05, 0, .39), (.06, 0, .33)], .02), .012, "dec_lisse", 6, t=t); b.__exit__()
def linge(b):
    """A washing line between two posts: sheets, trousers, a child's dress."""
    for x in (-2.4, 2.4): b.tube([(x, 0, -.4), (x, 0, 2.05)], .035, "dec_poutre", 7, us=.4); b.bcyl([(x, 0, 0), (x, 0, 2.0)], .05)
    f = lambda x: 1.95 - .10 * (1 - (x / 2.4) ** 2); b.tube([(x, 0, f(x)) for x in np.linspace(-2.4, 2.4, 13)], .004, "dec_lisse", 4, t=CREME)
    for x0, w, h, t in ((-2.0, 1.25, 1.35, CREME), (-.60, .42, .85, BLEU), (-.05, .55, .62, ROUGE), (.65, .95, 1.15, CIEL), (1.75, .36, .60, JAUNE)): b.nappe(lambda u, v: (x0 + w * u, .05 * math.sin(u * 9 + v * 3) * v + .06 * v, f(x0 + w * u) - h * v), 8, 6, "dec_toile", t=t, us=.2, sa=.3)
def panneau_refuge(b): [b(T(x, .03)).__enter__() or poteau(b, 1.95, .03) or b.__exit__() for x in (-.62, .62)]; b.box(-.80, .80, -.01, .01, 1.05, 1.85, "dec_peint", .008, t=BLANC, us=.2); image(b, "refuge", 1.54, None, T(0, -.0125, 1.45), us=.08, sa=.4); b.bloc(-.8, .8, -.03, .03, 1.05, 1.85)
# ---------- wrecked check point ----------
def guerite(b):
    """The booth: sheet and boards, its windows blown out, one wall open: one stands in it."""
    w, h = .95, 2.35; K = dict(us=.6, sa=.7); b.box(-w - .1, w + .1, -w - .1, w + .1, -.4, .10, "kit_pierre_seuil", .02, us=.5); b.bloc(-w - .1, w + .1, -w - .1, w + .1, -.4, .10)
    with b(T(0, 0, .10)):
        mur(b, T(0, -w, 0), -w, w, 0, h, .06, [(-.75, .75, 1.05, 1.95)], "dec_peint", "dec_planches", OLIVE, 0, **K); mur(b, T(w, 0, 0) @ Rz(90), -w, w, 0, h, .06, [(-.7, .7, 1.05, 1.95)], "dec_peint", "dec_planches", OLIVE, 0, **K); mur(b, T(-w, 0, 0) @ Rz(-90), -w, w, 0, h, .06, [(-.55, .75, 1.05, 1.95)], "dec_peint", "dec_planches", OLIVE, 0, **K); mur(b, T(0, w, 0) @ Rz(180), -w, w, 0, h, .06, [(-.62, .56, 0, 2.05)], "dec_peint", "dec_planches", OLIVE, 0, **K)
        with b(T(0, -w, 0)): fenetre(b, -.75, .75, 1.05, 1.95, .03, NOIR, 2, 1, casse=(0, 1), ep=.05); q = PA["bandes"]; b.poly("dec_panneaux", [(-w, -.004, .72), (w, -.004, .72), (w, -.004, .95), (-w, -.004, .95)], (0, -1, 0), [(q[0], q[3]), (q[2], q[3]), (q[2], q[1]), (q[0], q[1])], us=.5, sa=.6)
        with b(T(w, 0, 0) @ Rz(90)): fenetre(b, -.7, .7, 1.05, 1.95, .03, NOIR, 2, 1, casse=(1,), ep=.05)
        b(T(0, 0, h), Ry(5), Rx(-4)).__enter__(); b.box(-w - .22, w + .22, -w - .25, w + .22, 0, .07, "dec_zinc", .01, us=.55, sa=.8); b.__exit__(); b.bloc(-w - .2, w + .2, -w - .2, w + .2, h, h + .1); b.box(-.8, .8, -w + .06, -w + .42, .88, .92, "dec_planches", .008, fil=0, us=.5); b.box(-.35, -.1, -w + .12, -w + .34, .92, 1.06, "dec_lisse", .02, t=OLIVE); b(T(.50, -.10), Rz(200), E(.9)).__enter__(); b.objet("plastic_monobloc_chair_01"); b.__exit__(); image(b, "controle", 1.3, None, T(0, -w - .012, .42), us=.45, sa=.6)
def levante(b, casse=1):
    """The red and white barrier, broken in its middle, its counterweight."""
    b.box(-.16, .16, -.20, .20, -.3, 1.05, "dec_peint", .02, t=JAUNE, us=.5, sa=.6); b.bloc(-.16, .16, -.2, .2, 0, 1.05); q = PA["bandes"]
    def bras(L):
        n = int(L / .6)
        for i in range(n): x0, x1 = i * L / n, (i + 1) * L / n; b.suit([(-.045, -.045), (.045, -.045), (.045, .045), (-.045, .045)], [(x0, 0, 0), (x1, 0, 0)], "dec_peint", bouts=i in (0, n - 1), t=(ROUGE, BLANC)[i % 2], us=.45, sa=.4, lisse=5)
    b(T(0, -.26, .95), Ry(-7)).__enter__(); b.box(-.75, -.35, -.10, .10, -.16, .16, "dec_peint", .01, t=NOIR, us=.5); b.box(-.4, .1, -.04, .04, -.045, .045, "dec_peint", 0, t=ROUGE); bras(2.4 if casse else 5.0); b.__exit__()
    if casse: b(T(2.7, -.5, .05), Rz(-22)).__enter__(); bras(2.4); b.__exit__()
    b.bloc(-.7, 2.4, -.31, -.21, .85, 1.25)
def sacs_l(b): AI.sacs(b, T(0, 0), 6, 5); AI.sacs(b, T(1.45, .95) @ Rz(90), 3, 5)
def sacs_bas(b): AI.sacs(b, T(0, 0), 5, 3); [AI.sac(b, T(x, y, .10) @ Rz(a)) for x, y, a in ((.7, -.5, 20), (-.3, -.55, 70), (1.6, .2, 100))]
def sacs_haut(b): AI.sacs(b, T(0, 0), 4, 9)
def herse(b):
    """A strip of steel spikes across the road."""
    [b.box(-1.8, 1.8, y - .012, y + .012, .035, .05, "dec_lisse", 0, t=ACIERM, us=.7) for y in (-.12, .12)]
    for i in range(24): x = -1.75 + i * .152; [b.tube([(x, 0, .03), (x + a, c, .15)], (.008, .001), "dec_lisse", 5, t=ACIER, us=.4) for a, c in ((.04, .0), (-.03, .05), (-.02, -.05))]
# ---------- kitchen garden ----------
def planche_terre(b, L, w=.62, f=None):
    """A raised bed of dug earth, along x."""
    r = np.random.default_rng(b.g); b.nappe(lambda u, v: (-L + 2 * L * u, -w + 2 * w * v, -.06 + .17 * math.sin(v * math.pi) ** .55 * min(1, u * 14, (1 - u) * 14) + .018 * math.sin(u * 61 + v * 9) + .012 * math.sin(u * 23 - v * 31)), 34, 7, "dec_terre", us=.35)
def rang_choux(b): planche_terre(b, 2.4); [chou(b, T(-2.1 + i * .47, y, .06) @ Rz(b.r.random() * 360), b.r.uniform(.95, 1.35)) for i in range(10) for y in (-.27, .27) if b.r.random() < .86]
def rang_poireaux(b):
    planche_terre(b, 2.4)
    for i in range(17):
        for y in (-.26, .24):
            if b.r.random() < .14: continue
            b(T(-2.2 + i * .275, y + b.r.uniform(-.03, .03), .08)).__enter__(); b.tour([(.016, -.02), (.018, .12), (.012, .20)], "dec_lisse", 6, t=CREME, us=.3); [b(T(0, 0, .14)).__enter__() or feuille(b, "pissenlit", b.r.uniform(.30, .44), .055, k * 180 + b.r.uniform(-14, 14), 72 - k * 6, .55, 4, t=CIEL if False else 0) or b.__exit__() for k in range(4 if not b.loin else 1)]; b.__exit__()
def tomates(b):
    """Tomatoes on their stakes, 1.6 m high: they hide a man who crouches."""
    planche_terre(b, 2.4, .5)
    for i in range(7):
        x = -2.1 + i * .70; b.tube([(x, 0, -.1), (x + b.r.uniform(-.05, .05), 0, 1.75)], .014, "dec_planches", 5, us=.4); b(T(x, 0, .05)).__enter__()
        for k in range(17 if not b.loin else 5): z = .10 + k * .085 * (17 / 17 if not b.loin else 3.4); b(T(0, 0, z)).__enter__(); feuille(b, b.r.choice(("ortie", "ortie2")), b.r.uniform(.22, .34), b.r.uniform(.20, .28), k * 137.5, b.r.uniform(5, 45), .5); b.__exit__()
        for _ in range(8 if not b.loin else 0): a = b.r.random() * 6.28; b(T(.09 * math.cos(a), .09 * math.sin(a), b.r.uniform(.25, 1.25))).__enter__(); b.boule(b.r.uniform(.026, .038), "dec_lisse", 8, 5, t=b.r.choice((ROUGE, ROUGE, ORANGE, HERBE)), us=0, sa=0); b.__exit__()
        b.__exit__()
def rames(b):
    """Beans on crossed poles, 2 m: true cover, one shoots through it."""
    planche_terre(b, 2.4, .7); b.tube([(-2.3, 0, 1.92), (2.3, 0, 1.92)], .018, "dec_planches", 5, us=.4)
    for i in range(9):
        x = -2.1 + i * .525
        for e in (-1, 1):
            p, q = np.array((x, e * .52, 0)), np.array((x + e * .03, -e * .06, 2.12)); b.tube([p, q], .013, "dec_planches", 5, us=.4)
            for k in range(15 if not b.loin else 4): t = (k + 1) / 16 if not b.loin else (k + 1) / 5; c = p + (q - p) * t; b(T(*c)).__enter__(); feuille(b, b.r.choice(("ortie", "ortie2", "ortie")), b.r.uniform(.16, .27), b.r.uniform(.15, .22), b.r.random() * 360, b.r.uniform(-25, 30), .5); b.__exit__()
def serre_jardin(b):
    """A small greenhouse of iron and glass, 3 x 5 m, door open at both ends, panes missing, shelves with seedlings."""
    w, l, m, h = 1.5, 2.5, 1.75, 2.65; r = b.r
    for x in (-w, w): b.box(x - .10, x + .10, -l - .1, l + .1, -.4, .42, "kit_brique", 0, "xXyYZ", us=.45, sa=.5); b.box(x - .13, x + .13, -l - .12, l + .12, .42, .47, "kit_pierre_seuil", .01, us=.4); b.bloc(x - .1, x + .1, -l - .1, l + .1, 0, m)
    for y in (-l, l):
        for e in (-1, 1): b.box(*sorted((e * .48, e * w)), y - .10, y + .10, -.4, .42, "kit_brique", 0, "xXyYZ", us=.45, sa=.5); b.box(*sorted((e * .48, e * w)), y - .13, y + .13, .42, .47, "kit_pierre_seuil", .01, us=.4); b.bloc(*sorted((e * .48, e * (w + .1))), y - .1, y + .1, 0, m); b.box(e * .48 - .025, e * .48 + .025, y - .03, y + .03, 0, 2.1, "dec_peint", .005, t=BLANC, us=.5)
        b.box(-.5, .5, y - .03, y + .03, 2.05, 2.12, "dec_peint", .005, t=BLANC, us=.5)
    N = 7; Y = np.linspace(-l, l, N); fer = dict(t=BLANC, us=.5, sa=.4)
    for y in Y:
        for e in (-1, 1): b.box(e * w - .02, e * w + .02, y - .02, y + .02, .45, m, "dec_peint", 0, **fer); b.tube([(e * w, y, m), (0, y, h)], .020, "dec_peint", 4, **fer)
    for e in (-1, 1): [b.tube([(e * w, -l, z), (e * w, l, z)], .018, "dec_peint", 4, **fer) for z in (.50, 1.12, m)]; b.tube([(e * w * .5, -l, (m + h) / 2), (e * w * .5, l, (m + h) / 2)], .014, "dec_peint", 4, **fer); b.bute([(e * w, -l, m), (e * w, l, m), (0, l, h), (0, -l, h)][::e])
    b.tube([(0, -l, h), (0, l, h)], .028, "dec_peint", 6, **fer)
    for i in range(N - 1):
        for e in (-1, 1):
            for za, zb in ((.50, 1.12), (1.12, m)):
                if r.random() < .82: b.quad("Vitrage glass", (e * w, Y[i], za), (e * w, Y[i + 1], za), (e * w, Y[i + 1], zb), (e * w, Y[i], zb))
            for t0, t1 in ((0, .5), (.5, 1)):
                if r.random() < .80: f = lambda t: (e * w * (1 - t), m + (h - m) * t); (xa, za), (xb, zb) = f(t0), f(t1); b.quad("Vitrage glass", (xa, Y[i], za), (xa, Y[i + 1], za), (xb, Y[i + 1], zb), (xb, Y[i], zb))
    for y in (-l, l):
        for e in (-1, 1): b.quad("Vitrage glass", (e * .5, y, .47), (e * w, y, .47), (e * w, y, m), (e * .5, y, m)); b.poly("Vitrage glass", [(e * .5, y, 2.1), (e * .5, y, m), (e * w, y, m), (0, y, h), (0, y, 2.1)])
        b.tube([(-w, y, m), (w, y, m)], .016, "dec_peint", 4, **fer) if False else None
    b(T(-.46, -l), Rz(-105)).__enter__(); [b.box(x0, x1, -.018, .018, z0, z1, "dec_peint", .004, **fer) for x0, x1, z0, z1 in ((0, .06, .02, 2.02), (.86, .92, .02, 2.02), (.06, .86, .02, .5), (.06, .86, 1.96, 2.02), (.06, .86, 1.2, 1.26))]; b.quad("Vitrage glass", (.06, 0, .5), (.86, 0, .5), (.86, 0, 1.2), (.06, 0, 1.2)); b.__exit__()
    b.poly("dec_ballast", [(-1.4, -2.6, .02), (1.4, -2.6, .02), (1.4, 2.6, .02), (-1.4, 2.6, .02)], (0, 0, 1), us=.4, t=STRAT)
    for e in (-1, 1):                                            # shelves with pots
        b.box(e * 1.10 - .30, e * 1.10 + .28, -2.2, 2.2, .72, .76, "dec_planches", .006, fil=1, us=.55, sa=.6); [b.box(e * 1.1 - .27, e * 1.1 + .25, y - .03, y + .03, 0, .72, "dec_planches", .005, fil=2, us=.5) for y in (-2.0, 0, 2.0)]; b.bloc(e * 1.10 - .3, e * 1.10 + .28, -2.2, 2.2, 0, .76)
        for k in range(15): y = -2.05 + k * .29; b(T(e * 1.10 + r.uniform(-.12, .12), y, .76)).__enter__(); b.tour([(.055, 0), (.075, .11), (.085, .11), (.085, .14), (.07, .14), (.065, .115), (0, .115)], "dec_lisse", 10, t=OXYDE, us=.4, sa=.5); [b(T(0, 0, .11)).__enter__() or feuille(b, r.choice(("ortie", "pissenlit", "ortie2")), r.uniform(.12, .30), r.uniform(.07, .14), j * 72 + r.uniform(-20, 20), r.uniform(30, 80), .5) or b.__exit__() for j in range(5 if not b.loin else 2)] if k % 5 != 3 else None; b.__exit__()
    b(T(.25, 1.7, .02), Rz(60)).__enter__(); b.objet("watering_can_metal_01"); b.__exit__()
def epouvantail(b):
    """The scarecrow: a coat, a hat, a head of sacking."""
    b.box(-.03, .03, -.03, .03, -.3, 1.95, "dec_planches", .006, fil=2, us=.4); b.box(-.75, .75, -.02, .02, 1.42, 1.48, "dec_planches", .006, fil=0, us=.4); b(T(0, 0, 1.78)).__enter__(); b.boule(.14, "dec_toile", 12, 7, t=TAN, us=.5); b.tour([(.30, .06), (.31, .075), (.15, .10), (.13, .22), (.0, .24)], "dec_toile", 14, t=CUIR, us=.6); [b.tour([(0, 0), (0, 0)], "dec_lisse") for _ in ()]; b.__exit__()
    b.nappe(lambda u, v: ((.24 + .12 * v + .02 * math.sin(u * 40)) * math.sin(u * 2 * math.pi) * 1.0, .13 * (1 + .4 * v) * -math.cos(u * 2 * math.pi), 1.50 - .78 * v - .05 * math.sin(u * 19) * v), 18, 5, "dec_toile", t=BLEU, us=.6, sa=.5)
    for e in (-1, 1): b.tube([(e * .15, 0, 1.45), (e * .70, 0, 1.44)], (.095, .075), "dec_toile", 9, False, t=BLEU, us=.6); [b.tube([(e * .70, 0, 1.44), (e * (.82 + .03 * k), .05 * (k - 1), 1.40 - .05 * k)], (.010, .003), "dec_lisse", 4, t=OCRE) for k in range(4)]
def composteur(b):
    w = .55
    for x in (-w, w):
        for y in (-w, w): b.box(x - .035, x + .035, y - .035, y + .035, -.3, .95, "dec_poutre", .006, fil=2, us=.5)
    for k in range(5): z = .06 + k * .18; [b.box(-w, w, y - .012, y + .012, z, z + .12, "dec_planches", .004, fil=0, us=.6, sa=.5) for y in (-w, w)]; [b.box(x - .012, x + .012, -w, w, z, z + .12, "dec_planches", .004, fil=1, us=.6, sa=.5) for x in (-w, w)]
    b.nappe(lambda u, v: ((u - .5) * 1.06, (v - .5) * 1.06, .60 + .22 * math.sin(u * 3.14) * math.sin(v * 3.14) + .02 * math.sin(u * 40 + v * 17)), 9, 9, "dec_terre", us=.4); [b(T(b.r.uniform(-.35, .35), b.r.uniform(-.35, .35), .78)).__enter__() or feuille(b, b.r.choice(("jaune", "dock", "jaune")), .24, .12, b.r.random() * 360, b.r.uniform(-8, 20), .3) or b.__exit__() for _ in range(14)]; b.bloc(-w, w, -w, w, 0, .9)
def tonneau_eau(b):
    b.objet("Barrel_01", .3, .5) if False else b.tour([(.27, 0), (.29, .02), (.30, .30), (.31, .31), (.30, .32), (.30, .60), (.31, .61), (.30, .62), (.29, .90), (.28, .90), (.27, .80), (0, .80)], "dec_peint", 22, t=BLEU, us=.5, sa=.7); b(T(0, 0, .80)).__enter__(); b.tour([(.27, .0), (0, .001)][::1], "dec_lisse", 18, t=HUILE); b.__exit__(); b.bcyl([(0, 0, 0), (0, 0, .9)], .3, 8); b(T(.52, .1), Rz(30)).__enter__(); b.objet("watering_can_metal_01"); b.__exit__(); b(T(-.5, -.1), Rz(80)).__enter__(); b.objet("wooden_bucket_01"); b.__exit__()
def outils_jardin(b):
    """Tools left in a hurry: a spade planted, a barrow turned over, a gnome that watches."""
    b(T(-.6, .2, .42), Rx(8), Ry(6)).__enter__(); b.objet("rusted_spade_01"); b.__exit__(); b(T(.9, .5), Rz(200)).__enter__(); b.objet("garden_gnome"); b.__exit__()
    with b(T(.1, -.4, .30), Rz(35), Rx(-105)): b.nappe(lambda u, v: ((.26 + .10 * v) * (2 * u - 1), -.42 + .84 * (v if False else (abs(2 * u - 1) * 0 + v)), .0 + .0 * u) if False else ((u - .5) * (.46 + .16 * math.sin(v * math.pi)), -.45 + .90 * v, .24 * (abs(2 * u - 1) ** 3 + abs(2 * v - 1) ** 4)), 10, 10, "dec_peint", two=True, t=VERT, us=.6, sa=.5); [b.tube([(e * .22, -.95, .02), (e * .20, .45, -.06), (e * .04, .62, -.10)], .016, "dec_planches", 6, us=.4) for e in (-1, 1)]; b(T(0, .60, -.12), Ry(90)).__enter__(); b.tore(.16, .035, "dec_lisse", 16, 6, t=GOMME); b.tour([(.14, -.02), (.02, -.03), (.02, .03), (.14, .02)], "dec_lisse", 12, t=ACIERM); b.__exit__()
    b.bloc(-.3, .5, -.75, 0, 0, .45)
def cloture_jardin(b, casse=0):
    """2 m of low fence of sticks and wire, .95 m high."""
    for x in (-1.0, 1.0): b.box(x - .035, x + .035, -.035, .035, -.35, 1.0, "dec_poutre", .008, fil=2, us=.5)
    [b.box(-1.0, 1.0, .02, .05, z - .03, z + .03, "dec_planches", .005, fil=0, us=.5) for z in (.30, .78)]
    for i in range(13): x = -.90 + i * .15; h = b.r.uniform(.86, .97); b(T(x, 0, 0), Ry(b.r.uniform(-3, 3))).__enter__(); b.prisme([(-.032, .04), (.032, .04), (.032, h - .05), (0, h), (-.032, h - .05)], .016, "dec_planches", us=b.r.uniform(.3, .7), sa=.4) if b.r.random() > .08 else None; b.__exit__()
    b.bloc(-1.0, 1.0, -.03, .05, 0, .92)
def lignes(b):
    """The lines of the field, painted on the true ground of the place; bare earth before the goals and in the middle."""
    from carte import sol as SL
    cx, cy, a = -250, 327, 45; z0 = SL(cx, cy); c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); W = lambda u, v, d=0: (u * c - v * s, u * s + v * c, SL(cx + u * c - v * s, cy + u * s + v * c) - z0 + d)
    def bande(P, w=.10):
        Q = []
        for i, p in enumerate(P): q0, q1 = np.array(P[max(0, i - 1)]), np.array(P[min(len(P) - 1, i + 1)]); t = (q1 - q0) / max(np.linalg.norm(q1 - q0), 1e-6); n = np.array((-t[1], t[0])) * w / 2; Q += [W(p[0] + n[0], p[1] + n[1], .035), W(p[0] - n[0], p[1] - n[1], .035)]
        b.tri("dec_souple", Q, (0, 0, 1), [(q[0] / 2, q[1] / 2) for q in Q], [x for i in range(len(P) - 1) for x in ((2 * i + 1, 2 * i + 3, 2 * i + 2), (2 * i + 1, 2 * i + 2, 2 * i))], BLANC, .72, .35)
    seg = lambda x0, y0, x1, y1: [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for n in [max(1, int(math.hypot(x1 - x0, y1 - y0) / .7))] for i in range(n + 1)]
    for q in ((-10.5, -6.5, 10.5, -6.5), (10.5, -6.5, 10.5, 6.5), (10.5, 6.5, -10.5, 6.5), (-10.5, 6.5, -10.5, -6.5), (0, -6.5, 0, 6.5), (-10.5, -3.4, -7.6, -3.4), (-7.6, -3.4, -7.6, 3.4), (-7.6, 3.4, -10.5, 3.4), (10.5, -3.4, 7.6, -3.4), (7.6, -3.4, 7.6, 3.4), (7.6, 3.4, 10.5, 3.4)): bande(seg(*q))
    bande([(2.4 * math.cos(t), 2.4 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 33)])
    for u0, v0, ru, rv in ((-9.6, 0, 1.5, 2.4), (9.6, .2, 1.4, 2.5), (0, 0, 1.3, 1.1)):
        n = 18; R_ = [1 + .18 * math.sin(3 * t + u0) + .10 * math.sin(7 * t) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]; P = [W(u0, v0, .045)] + [W(u0 + ru * k * r_ * math.cos(t), v0 + rv * k * r_ * math.sin(t), .045 * (1 - k) + .004) for k in (.5, 1) for r_, t in zip(R_, np.linspace(0, 2 * math.pi, n + 1)[:-1])]; b.tri("dec_terre", P, (0, 0, 1), [(p[0] / 3, p[1] / 3) for p in P], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [x for i in range(n) for x in ((1 + i, 1 + n + i, 1 + n + (i + 1) % n), (1 + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n))], 0, .3, 0)
L_ = dict(stade_lignes=lignes, etal_fruits=etal(0), etal_fromages=etal(1), etal_miel=etal(2), etal_tombe=etal(3, 1), etal_renverse=renverse, guirlande=guirlande, but_filet=but, but_filet_troue=lambda b: but(b, 1), gradin=gradin, tableau_score=score, piquet_corner=corner, tente_olive=tente_petite(OLIVE, (1, 0)), tente_bleue=tente_petite(BLEU, (1, 1)), tente_ocre=tente_petite(TAN, (0, 1)), tente_accueil=tente_accueil, cuisine_camp=cuisine, point_eau=citerne_eau, linge_camp=linge, panneau_refuge=panneau_refuge, guerite=guerite, barriere_levante=levante, sacs_angle=sacs_l, sacs_bas=sacs_bas, sacs_haut=sacs_haut, herse=herse, rang_choux=rang_choux, rang_poireaux=rang_poireaux, rang_tomates=tomates, rang_haricots=rames, serre_jardin=serre_jardin, epouvantail=epouvantail, composteur=composteur, tonneau_eau=tonneau_eau, outils_jardin=outils_jardin, cloture_potager=cloture_jardin)
if __name__ == "__main__":
    P = Paquet()
    for n, f in L_.items(): P.ajoute(n, f, 9, seuil=.45, sol=True, porte=2.2 if n in ("tente_accueil", "serre_jardin", "guerite") else 1.6)
    P.ecrit("plus_petits_lieux")
