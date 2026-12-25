"""The railway « Voies de Montambre »: axles, bogies, buffers, wagons, engine, coach. x to the right, y FORWARD, z from the level of the track (rails end at .33).
Layers: near (the body), abri (bogies and wheels of a wagon that stands still; the moving train draws its own, which turn), far (all)."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from meubles import *
RA = .46; ZE = .33 + RA; ZF = 1.47; ZP = 1.63
def essieu(b):
    """Two wheels and their axle, centre at the origin, turns round x."""
    n = 24
    for e in (-1, 1):
        with b(Ry(90 * e)):
            if b.loin: b.tour([(0, .70), (.485, .70), (.462, .745), (.455, .84), (0, .84)], "dec_lisse", 30, t=ACIERM, us=.5); continue
            b.tour([(.125, .70), (.30, .725), (.40, .697), (.488, .697), (.485, .728), (.463, .742), (.456, .84), (.395, .845), (.38, .80), (.30, .775), (.125, .80), (.12, .865), (0, .87)], "dec_lisse", n, t=ACIERM, us=.50, sa=.25); b.tour([(.4605, .745), (.4585, .83)], "dec_lisse", n, t=ACIER, us=0, sa=0)
            for k in range(3): b(Rz(k * 120), T(.24, 0, .7815), Ry(6)).__enter__(); b.tour([(0, .006), (.038, .006)], "dec_lisse", 8, t=NOIR); b.__exit__()
            b.poly("dec_lisse", [(.398, -.03, .8475), (.448, -.03, .8435), (.448, .03, .8435), (.398, .03, .8475)], (0, 0, 1), t=JAUNE, us=.2)
    b.tube([(-.70, 0, 0), (.70, 0, 0)], .078, "dec_lisse", 12, False, t=ACIERM, us=.6)
    for x in (-.30, .30) if not b.loin else (): b(T(x, 0, 0), Ry(90)).__enter__(); b.tour([(.078, -.04), (.30, -.04), (.30, .04), (.078, .04)], "dec_lisse", 20, t=ACIERM, us=.35); b.__exit__()
def bogie(b):
    """Pivot at the origin, axles at y = +-.9."""
    P = [(-1.28, .86), (-1.28, 1.02), (-1.12, 1.10), (-.70, 1.10), (-.50, 1.00), (.50, 1.00), (.70, 1.10), (1.12, 1.10), (1.28, 1.02), (1.28, .86), (1.16, .86), (1.13, .98), (.68, .98), (.62, .72), (.44, .62), (-.44, .62), (-.62, .72), (-.68, .98), (-1.13, .98), (-1.16, .86)]
    for e in (-1, 1):
        with b(T(e * .98, 0, 0), Rz(90)): b(T(0, -.05, 0)).__enter__(); b.prisme(P, .10, "dec_peint", .010, t=GRISF, us=.42, sa=.75); b.__exit__()
        for y in (-.9, .9):
            b.box(e * .98 - .11, e * .98 + .11, y - .15, y + .15, ZE - .15, ZE + .14, "dec_peint", .025, t=GRISF, us=.4, sa=.8)
            with b(T(e * 1.085, y, ZE), Ry(90 * e)): b.tour([(.118, 0), (.118, .035), (.10, .05), (0, .052)], "dec_peint", 16, t=JAUNE if e > 0 and y > 0 else GRISF, us=.35, sa=.6)
            for f in (-1, 1) if not b.loin else (): a = np.linspace(0, 2 * math.pi * 3, 22 if not b.loin else 2); y1 = y + f * .20; b.tube(np.stack([e * .98 + np.cos(a) * .052, y1 + np.sin(a) * .052, np.linspace(ZE - .06, .985, len(a))], 1), .013, "dec_lisse", 4, False, t=NOIR, us=.5); b.box(e * .98 - .07, e * .98 + .07, y1 - .07, y1 + .07, ZE - .09, ZE - .055, "dec_peint", .006, t=GRISF, us=.5)
            # brake shoes and their hangers
            for f in (-1, 1):
                with b(T(e * .775, y, ZE), Rx(f * 90 - 90 + (8 if f > 0 else -8)), T(0, 0, 0)):
                    b.suit([(-.05, 0), (.05, 0), (.05, .055), (-.05, .055)], [(0, math.cos(a) * .468 * 1.0, math.sin(a) * .468) for a in np.radians(np.linspace(-20, 20, 4))], "dec_lisse", (1, 0, 0), t=ACIERM, us=.7) if not b.loin else None
        b.box(e * 1.035, e * 1.05, -.16, .16, .76, .90, "dec_lisse", .003, t=GRISC, us=.5, sa=.6)
    b.box(-.94, .94, -.20, .20, .74, 1.02, "dec_peint", .02, t=GRISF, us=.4, sa=.7); [b.box(-.94, .94, f * 1.26 - .04, f * 1.26 + .04, .90, 1.0, "dec_peint", .01, t=GRISF, us=.4, sa=.7) for f in (-1, 1)]; b.tour([(.26, 1.0), (.26, 1.10), (.16, 1.12), (.16, 1.20)], "dec_lisse", 16, t=HUILE); [b.tube([(e * .5, -.9 - .5, .62), (e * .5, 1.4, .62)], .02, "dec_lisse", 6, t=ACIERM, us=.7) for e in (-1, 1)]
def roues(b, d):
    """Bogies and wheels of a wagon that stands still, in the layer of what is shown only near."""
    if not b.loin: b.couche = "abri"
    for y in (-d, d):
        with b(T(0, y, 0)):
            bogie(b)
            for a in (-.9, .9): b(T(0, a, ZE), Rx(b.r.uniform(0, 360))).__enter__(); essieu(b); b.__exit__()
    b.couche = "near"
def tampons(b, h, y0, t=NOIR, rouge=False):
    """Buffers and hook at the two ends: heads at h + .285, so that they touch those of the next wagon."""
    for s in (0, 180):
        with b(Rz(s)):
            for x in (-.875, .875):
                b.box(x - .17, x + .17, y0, y0 + .025, 1.215, 1.555, "dec_peint", .01, t=t, us=.4); [boulon(b, x + a, y0 + .025, 1.385 + c, .014, "y") for a in (-.135, .135) for c in (-.135, .135)]
                with b(T(x, y0 + .02, 1.385), Rx(-90)): L = h + .285 - y0 - .02; b.tour([(.135, 0), (.128, .03), (.112, .05), (.108, L * .55), (.116, L * .56), (.116, L * .62), (.085, L * .63)], "dec_peint", 18, t=t, us=.4, sa=.5); b.tour([(.078, L * .6), (.078, L - .05)], "dec_lisse", 14, t=HUILE); b.tour([(.05, L - .055), (.20, L - .045), (.228, L - .03), (.225, L - .012), (.15, L - .003), (0, L)], "dec_lisse", 24, t=ACIERM, us=.6, sa=.3)
            b.box(-.10, .10, y0, y0 + .03, 1.285, 1.485, "dec_peint", .008, t=t, us=.4)
            with b(T(0, y0, 1.385), Rz(90), T(0, -.02, 0)): b.prisme([(0, -.045), (.15, -.045), (.17, -.075), (.235, -.08), (.27, -.03), (.265, .06), (.235, .075), (.225, .01), (.20, -.015), (.165, .02), (.15, .055), (0, .05)], .04, "dec_lisse", .006, t=ACIERM, us=.5)
            for x, c in ((-.42, ROUGE), (.42, NOIR)): b.tube([(x, y0 - .05, 1.12), (x, y0 + .06, 1.12)], .024, "dec_lisse", 8, t=ACIERM, us=.4); b.tube([(x, y0 + .06, 1.12), (x, y0 + .09, 1.12)], .036, "dec_lisse", 8, t=c)
def attelage(b):
    """The link between two wagons: from one hook to the other, .95 m, along y; with its two hoses that hang."""
    if b.loin: b.box(-.05, .05, -.40, .40, -.06, .03, "dec_lisse", t=ACIERM); return
    b.tube([(0, -.13, -.055), (0, .13, -.055)], .024, "dec_lisse", 10, t=ACIERM, us=.4); b.tube([(-.10, 0, -.055), (.10, 0, -.055)], .016, "dec_lisse", 8, t=ACIERM); b.tube([(0, 0, -.055), (0, 0, -.27)], .011, "dec_lisse", 8, t=ACIERM); b.boule(.02, "dec_lisse", 8, 4, t=ACIERM)
    for e in (-1, 1):
        b.tube(cintre([(-.055, e * .14, -.055), (-.055, e * .38, .03), (.055, e * .38, .03), (.055, e * .14, -.055)], .05), .017, "dec_lisse", 8, t=ACIERM, us=.5); b.box(-.09, .09, e * .14 - .03, e * .14 + .03, -.09, -.02, "dec_lisse", .012, t=ACIERM, us=.5)
        for x, c in ((-.42 * e, ROUGE), (.42 * e, NOIR)): pass
    for x, c in ((-.40, ROUGE), (.40, NOIR)): b.tube([(x, y, -.27 - .30 * math.cos(y / .43 * math.pi / 2) ** .8) for y in np.linspace(-.42, .42, 15)], .019, "dec_lisse", 8, t=GOMME, us=.3, sa=.5); b(T(x, 0, -.57)).__enter__(); b.box(-.03, .03, -.07, .07, -.03, .03, "dec_lisse", .01, t=ACIERM); b.__exit__(); [b.tube([(x, e * .40, -.285), (x, e * .43, -.265)], .026, "dec_lisse", 8, t=c) for e in (-1, 1)]
def marchepied(b, x, y, z0=.72, z1=1.35, w=.40, t=NOIR):
    e = 1 if x > 0 else -1; [b.box(x - .02, x + .02, y + f * w / 2 - .012, y + f * w / 2 + .012, z0, z1, "dec_peint", .003, t=t, us=.4) for f in (-1, 1)]; [b.box(x - .14 if e > 0 else x - .06, x + .06 if e > 0 else x + .14, y - w / 2, y + w / 2, z - .012, z + .012, "dec_lisse", .004, t=ACIERM, us=.5, sa=.5) for z in ((z0, z0 + .32) if z1 - z0 > .5 else (z0,))]
def poignee(b, P, r=.014, t=JAUNE): b.tube(cintre(P, .05, 4), r, "dec_peint", 8, t=t, us=.35)
def chassis(b, L, t=GRISF, dessous=True, bas=1.17):
    """The frame under a wagon: long beams, cross beams, brake gear, tanks of air. Its top at ZF."""
    I = lambda w, h, e=.014: [(-w / 2, 0), (w / 2, 0), (w / 2, e), (e / 2, e), (e / 2, h - e), (w / 2, h - e), (w / 2, h), (-w / 2, h), (-w / 2, h - e), (-e / 2, h - e), (-e / 2, e), (-w / 2, e)]
    for e in (-1, 1): b.suit(I(.13, ZF - bas), [(e * 1.24, -L, bas), (e * 1.24, L, bas)], "dec_peint", t=t, us=.38, sa=.65, lisse=10) if not b.loin else b.box(e * 1.24 - .06, e * 1.24 + .06, -L, L, bas, ZF, "dec_peint", t=t); b.box(e * .30 - .05, e * .30 + .05, -L, L, bas - .02, ZF - .03, "dec_peint", t=NOIR, us=.4, sa=.6)
    for f in (-1, 1): b.box(-1.36, 1.36, f * L - .07 * (f > 0), f * L + .07 * (f < 0), 1.10, ZF + .02, "dec_peint", .012, t=t, us=.35, sa=.5)
    n = int(2 * L / 1.45)
    for i in range(1, n): y = -L + 2 * L * i / n; b.box(-1.2, 1.2, y - .03, y + .03, bas + .05, ZF - .02, "dec_peint", t=NOIR, us=.4, sa=.6)
    if dessous and not b.loin:
        with b(T(-.75, .3, .98), Rx(90)): b.tour([(0, -.55), (.15, -.53), (.19, -.45), (.19, .45), (.15, .53), (0, .55)], "dec_peint", 16, t=NOIR, us=.35, sa=.7); [b.tour([(.196, z - .02), (.20, z - .02), (.20, z + .02), (.196, z + .02)], "dec_lisse", 16, t=GALVA) for z in (-.35, .35)]
        with b(T(.55, -.4, 1.0), Rx(90)): b.tour([(0, -.22), (.15, -.21), (.16, -.18), (.16, .10), (.19, .11), (.19, .15), (.05, .18), (.05, .34)], "dec_peint", 14, t=NOIR, us=.4, sa=.7)
        b.tube([(.55, -.75, 1.0), (.55, -1.6, .92)], .018, "dec_lisse", 6, t=ACIERM); b.box(.86, 1.16, .25, 1.05, .80, 1.17, "dec_peint", .02, t=GRISF, us=.35, sa=.6); [b.tube(cintre([(x, -L + .1, 1.12), (x * .4, -L + 1.0, 1.10), (x * .4, L - 1.0, 1.10), (-x, L - .1, 1.12)], .3), .017, "dec_lisse", 6, t=ACIERM, us=.6) for x in (-.42, .42)]
    for e in (-1, 1): [marchepied(b, e * 1.30, f * (L - .38)) for f in (-1, 1)]
def planches(b, x0, x1, y0, y1, z, ep=.05, w=.20, us=.4):
    """A floor of planks laid across, each a little higher or lower."""
    if b.loin: b.box(x0, x1, y0, y1, z - ep, z, "dec_planches", fil=0, us=us, sa=.5); return
    n = max(1, round((y1 - y0) / w)); w = (y1 - y0) / n
    for i in range(n): d = b.r.uniform(-.006, .003); b.box(x0, x1, y0 + i * w + .004, y0 + (i + 1) * w - .004, z - ep, z + d, "dec_planches", .005, "xXyYZ", fil=0, us=us * b.r.uniform(.5, 1.5), sa=.5)
def volant(b, M, r=.17, t=JAUNE): b(M).__enter__(); b.tore(r, .012, "dec_peint", 18, 6, t=t, us=.4); [b.tube([(0, 0, -.02), (r * math.cos(a), r * math.sin(a), 0)], .008, "dec_peint", 5, t=t) for a in np.radians((0, 120, 240))]; b.tube([(0, 0, -.12), (0, 0, .02)], .014, "dec_lisse", 8, t=ACIERM); b.__exit__()
def frein(b, x, y, s):
    with b(T(x, y, 0), Rz(0 if s > 0 else 180)): volant(b, T(0, .02, 1.30) @ Rx(-90) @ T(0, 0, .06), .14, ROUGE)
# ---------- wagons ----------
def couvert(b):
    """A closed goods wagon: rounded roof, ribs of steel, doors pushed aside on both sides, planks inside. The opening: y -.95 to 1.15, floor at 1.75."""
    W, y0, y1, z1, t = 1.66, -4.31, 4.61, 4.69, OXYDE; L = 5.12; chassis(b, L, t); tampons(b, 5.4, L); roues(b, 5.4 * .68)
    zr = lambda x: 4.62 + .52 * (1 - (abs(x) / 1.74) ** 2.2)
    planches(b, -W + .03, W - .03, y0 + .05, y1 - .05, 1.75, .10)
    b.box(-W - .02, W + .02, y0, y1, ZF, 1.62, "dec_peint", .008, "xXyYz", t=t, us=.35, sa=.6)
    P = [(e * W, a, c) for e in (-1, 1) for a, c in ((y0, -.95), (1.15, y1))]
    for x, a, c in P:                                            # side walls: sheet outside, planks inside, ribs
        e = 1 if x > 0 else -1; b.box(min(x, x + e * .02), max(x, x + e * .02), a, c, 1.60, z1, "dec_peint", 0, "xX", t=t, us=.30, sa=.6); b.box(min(x - e * .05, x - e * .001), max(x - e * .05, x - e * .001), a, c, 1.75, z1 - .02, "dec_planches", 0, "xXyYZ", fil=1, us=.45, sa=.3)
        n = max(2, round((c - a) / .72))
        for i in range(n + 1): y = a + (c - a) * i / n; y = min(max(y, a + .035), c - .035); b.box(min(x + e * .02, x + e * .075), max(x + e * .02, x + e * .075), y - .035, y + .035, 1.55, z1 + .01, "dec_peint", .010, t=t, us=.4, sa=.6)
        for z in (1.62, 2.65, 3.65, z1 - .04): b.box(min(x + e * .02, x + e * .05), max(x + e * .02, x + e * .05), a, c, z - .03, z + .03, "dec_peint", .006, t=t, us=.4, sa=.5)
        for y in np.arange(a + .45, c, 1.2): b.box(min(x - e * .10, x - e * .05), max(x - e * .10, x - e * .05), y - .04, y + .04, 1.75, z1, "dec_poutre", .008, fil=2, us=.3)
        b.bloc(min(x - e * .06, x + e * .06), max(x - e * .06, x + e * .06), a, c, 1.75, 5.02)
    for y, e in ((y0, -1), (y1, 1)):                              # ends, with a ladder and a window of air
        K = [(x, z) for x, z in [(-W, 1.60), (W, 1.60)] + [(x, zr(x)) for x in np.linspace(W, -W, 11)]]
        with b(T(0, y, 0), *([Rz(180)] if e > 0 else [])): b.prisme(K, .02, "dec_peint", t=t, us=.30, sa=.6); b(T(0, .021, 0)).__enter__(); b.prisme([(x * .985, max(z - .02, 1.75)) for x, z in K], .045, "dec_planches", us=.4); b.__exit__(); [b.box(x - .045, x + .045, -.055, 0, 1.50, zr(x) - .04, "dec_peint", .012, t=t, us=.4, sa=.6) for x in (-1.58, -.80, 0, .80, 1.58)]; b.box(-W, W, -.05, 0, 2.95, 3.03, "dec_peint", .01, t=t, us=.4)
        b.bloc(-W, W, y - .06, y + .06, 1.75, 5.05)
        with b(T(0, y, 0), *([Rz(180)] if e > 0 else [])):
            for x in (1.02, 1.36): b.tube([(x, -.13, 1.55), (x, -.13, 4.75)], .015, "dec_peint", 6, t=t, us=.5)
            [b.tube([(1.02, -.13, z), (1.36, -.13, z)], .012, "dec_peint", 6, t=t, us=.5) for z in np.arange(1.75, 4.8, .33)]
        b.box(-1.3, 1.3, min(y, e * L), max(y, e * L), ZF - .04, ZF + .015, "dec_zinc", 0, us=.5, sa=.6)
    X = np.linspace(-1.74, 1.74, 15 if not b.loin else 7); R = [(x, zr(x)) for x in X]
    b.suit([(x, z + .035) for x, z in R][::-1] + [(x, z) for x, z in R], [(0, y0 - .06, 0), (0, y1 + .06, 0)], "dec_peint", ferme=True, t=GRISF, us=.42, sa=.75, lisse=30)
    for y in np.linspace(y0 + .02, y1 - .02, 8): b.suit([(x, z + .055) for x, z in R][::-1] + [(x, z + .03) for x, z in R], [(0, y - .035, 0), (0, y + .035, 0)], "dec_peint", t=GRISF, us=.5, sa=.6) if not b.loin else None
    [b.suit([(x, z - .06) for x, z in R][::-1] + [(x, z) for x, z in R], [(0, y - .035, 0), (0, y + .035, 0)], "dec_poutre", us=.3) for y in (np.linspace(y0 + .6, y1 - .6, 7) if not b.loin else [])]
    C = [(-1.74, zr(1.74)), (-1.3, zr(1.3)), (-.7, zr(.7)), (.7, zr(.7)), (1.3, zr(1.3)), (1.74, zr(1.74))]
    for (xa, za), (xb, zb) in zip(C, C[1:]): b.bute([(xa, y0, za + .04), (xb, y0, zb + .04), (xb, y1, zb + .04), (xa, y1, za + .04)]); b.bute([(xa, y1, za - .05), (xb, y1, zb - .05), (xb, y0, zb - .05), (xa, y0, za - .05)])
    for e in (-1, 1):                                            # doors pushed aside, on their rail
        x = e * (W + .115); m, q = min, max
        for z, h in ((z1 - .02, .05), (1.60, .04)): b.box(m(e * (W + .02), x + e * .035), q(e * (W + .02), x + e * .035), -1.05, 3.45, z - h, z + h, "dec_peint", .008, t=NOIR, us=.4, sa=.5)
        b.box(x - .016, x + .016, 1.20, 3.38, 1.66, z1 - .06, "dec_peint", 0, t=t, us=.38, sa=.65); [b.box(x - .03, x + .03, a, c, d, f, "dec_peint", .008, t=t, us=.42, sa=.6) for a, c, d, f in ((1.20, 3.38, 1.66, 1.76), (1.20, 3.38, z1 - .16, z1 - .06), (1.20, 1.30, 1.7, z1 - .1), (3.28, 3.38, 1.7, z1 - .1), (1.20, 3.38, 2.98, 3.06))]
        with b(T(x + e * .02, 0, 0), Rz(90)): b.poly("dec_peint", [(1.32, 0, 1.80), (1.40, 0, 1.78), (3.26, 0, 2.94), (3.20, 0, 2.97)], None, two=True, t=t, us=.4)
        for y in (1.55, 3.05): b(T(x, y, z1 + .02), Ry(90)).__enter__(); b.tour([(0, -.03), (.055, -.03), (.055, .03), (0, .03)], "dec_lisse", 12, t=ACIERM, us=.5); b.__exit__()
        poignee(b, [(x + e * .03, 1.42, 2.70), (x + e * .09, 1.42, 2.70), (x + e * .09, 1.42, 3.30), (x + e * .03, 1.42, 3.30)], .014, NOIR); b.bloc(x - .035, x + .035, 1.20, 3.38, 1.6, z1); poignee(b, [(e * (W + .02), -1.06, 1.9), (e * (W + .10), -1.06, 1.9), (e * (W + .10), -1.06, 3.1), (e * (W + .02), -1.06, 3.1)], .014, NOIR)
        M = lambda y, z: T(x + e * .0175, y, z) @ Rz(90 * e); image(b, "vm_logo_o", .80, None, M(2.29, 3.62), t=1, us=.25, sa=.4); image(b, "vm_long_o", 1.90, None, M(2.29, 4.28), t=1, us=.25, sa=.4); image(b, "vm_charge", .60, None, T(e * (W + .023), -2.27, 2.12) @ Rz(90 * e), t=1, us=.25, sa=.4); marchepied(b, e * 1.42, .10, .70, 1.45, .9, NOIR)
    b.bloc(-1.66, 1.66, y0, y1, .85, 1.75); b.bloc(-1.3, 1.3, -L, L, .85, ZF); b.bloc(-.3, .3, -L - .4, L + .4, 1.2, 1.5)
    b(T(-1.2, -3.6, 4.35)).__enter__(); b.tube([(0, 0, .25), (0, 0, .12)], .005, "dec_lisse", 5, t=NOIR); b.tour([(0, -.10), (.05, -.10), (.05, -.08), (.045, .02), (.06, .03), (.02, .10), (0, .12)], "dec_lisse", 12, t=OCRE, us=.4); b.__exit__(); b.lamps.append((-1.2, -3.6, 4.2))
def plat(b, ranchers=True, t=GRISF, planche=True):
    """A flat wagon: planks at 1.63, iron edges, stakes 65 cm high."""
    L = 5.75; chassis(b, L, t); tampons(b, 6.05, L); roues(b, 6.05 * .68); planches(b, -1.40, 1.40, -5.70, 5.70, ZP, .07, .22)
    for e in (-1, 1):
        b.box(e * 1.42 - .025, e * 1.42 + .025, -5.72, 5.72, 1.42, ZP + .015, "dec_peint", .008, t=t, us=.42, sa=.6)
        for y in np.linspace(-5.3, 5.3, 6):
            b.box(e * 1.47 - .035, e * 1.47 + .035, y - .07, y + .07, 1.30, ZP - .02, "dec_peint", .008, t=t, us=.4)
            if ranchers: b.box(e * 1.44 - .035, e * 1.44 + .035, y - .045, y + .045, 1.35, 2.28, "dec_peint", .008, t=t, us=.45); b.bloc(e * 1.41 - .05, e * 1.41 + .05, y - .05, y + .05, ZP, 2.28)
        for y in np.linspace(-4.2, 4.2, 5): b(T(e * 1.45, y, 1.52), Ry(90)).__enter__(); b.tore(.05, .010, "dec_lisse", 10, 5, t=ACIERM, us=.6); b.__exit__()
        image(b, "vm_plat", .62, None, T(e * 1.307, -3.2, 1.315) @ Rz(90 * e), t=1, us=.2, sa=.4); image(b, "vm_long_v", 1.7, .15, T(e * 1.308, .2, 1.31) @ Rz(90 * e), t=1, us=.25, sa=.6)
    frein(b, .95, 5.75, 1); b.bloc(-1.42, 1.42, -5.7, 5.7, ZF, ZP); b.bloc(-1.3, 1.3, -5.8, 5.8, .68, ZF)
def caisse(b, x, y, k, z=ZP, a=0, t=0, sangle=True):
    """A strong crate, k wide and .92 k high."""
    h = k * .92; e = k / 2
    with b(T(x, y, z), Rz(a)):
        b.box(-e + .03, e - .03, -e + .03, e - .03, .10, h - .02, "dec_planches", 0, "xXyYZ", fil=2, us=.25, sa=.3)
        [b.box(f * (e - .12) - .05, f * (e - .12) + .05, -e, e, 0, .10, "dec_poutre", .008, fil=1, us=.3) for f in (-1, 0, 1)]
        for s in range(4):
            with b(Rz(s * 90)):
                for z0 in (.10, h - .13): b.box(-e, e, -e, -e + .03, z0, z0 + .11, "dec_planches", .006, fil=0, us=.35)
                for f in (-1, 1): b.box(f * (e - .055) - .055, f * (e - .055) + .055, -e - .004, -e + .03, .10, h - .02, "dec_planches", .006, fil=2, us=.35)
                if s % 2 == 0: b.poly("dec_planches", [(-e + .10, -e + .006, .22), (-e + .22, -e + .006, .22), (e - .10, -e + .006, h - .14), (e - .22, -e + .006, h - .14)], (0, -1, 0), us=.35)
        if sangle: [b.box(-e - .006, e + .006, f * k * .22 - .022, f * k * .22 + .022, .08, h - .012, "dec_lisse", 0, "xXZ", t=NOIR, us=.4) for f in (-1, 1)]
        image(b, "defense" if t else "vm_logo_c", .24, None, T(-.18, -e - .002, h * .55), us=.35)
        b.bloc(-e, e, -e, e, 0, h)
def caisses_wagon(b):
    plat(b)
    for e in (-1, 1): [b.box(e * 1.38 - .018, e * 1.38 + .018, -5.3, 5.3, z, z + .19, "dec_planches", .006, fil=1, us=.4, sa=.4) for z in (1.68, 1.90)]; b.bloc(e * 1.36 - .05, e * 1.36 + .05, -5.3, 5.3, ZP, 2.13)
    for i, (x, y, z, k) in enumerate(((-.62, 3.9, 0, 1.15), (.66, 4.1, 0, 1.05), (-.5, 2.5, 0, 1.25), (-.55, 3.3, 1.15, 1.), (.75, -3.4, 0, 1.1), (-.7, -4.2, 0, 1.2), (.6, -4.7, 0, 1.0))): caisse(b, x, y, k, ZP + z, 0, i == 3)
    corde(b, [(1.40, -3.4, 1.95), (1.33, -3.4, 2.66), (.2, -3.4, 2.67), (-.05, -3.7, 2.72), (-1.32, -4.2, 2.76), (-1.42, -4.2, 1.95)], .013, TAN, 6)
def auto_wagon(b):
    """A car under its tarpaulin, tied down: bonnet to the front."""
    plat(b, False); g = lambda y: (1.80 if -.85 < y < 2.35 else 1.0); r = b.r
    def f(u, v):
        y = -1.06 + 5.32 * v; s = u * 2 - 1; q = abs(s); hb = .98 + .05 * math.sin(y * 1.1); cab = 1 / (1 + math.exp(-(y + .75) * 9)) / (1 + math.exp((y - 2.15) * 4.2)); zt = hb + .80 * cab; w0 = 1.0 - .06 * abs((y - 1.6) / 2.7) ** 6; wt = .93 * (1 - .20 * cab); b_ = 1 if 0 < v < 1 else 0
        if q < .62: x = s / .62 * wt * .93; z = zt - .05 * (q / .62) ** 4 - .02 * math.cos(s * 9) * cab
        else: k = (q - .62) / .38; x = math.copysign(wt * .93 + (w0 + .05 - wt * .93) * min(1, k * 1.5) ** .7, s); z = (zt - .05) * (1 - k) ** 1.05 + .02
        z += (.018 * math.sin(y * 9 + s * 4) + .012 * math.sin(y * 21 + 2 * s)) * (.4 + q); x += .022 * math.sin(y * 13) * max(0, q - .6)
        e = min(v, 1 - v) * 5.32
        if e < .22: z = z * (e / .22) ** .45 if e > 0 else .02
        return (x, y, ZP + max(.015, z))
    b.nappe(f, 26, 40, "dec_toile", t=OLIVE, us=.4, sa=.5)
    for y in (-.3, 1.0, 2.6, 3.7): P = [np.array(f(u, (y + 1.06) / 5.32)) * (1.012, 1, 1) + (0, 0, .014) for u in np.linspace(0, 1, 17)]; b.tube([(-1.40, y, ZP + .02)] + [tuple(p) for p in P] + [(1.40, y, ZP + .02)], .011, "dec_lisse", 6, t=TAN, us=.2)
    for y in (-.55, 3.05): [b.box(e * .78 - .16, e * .78 + .16, y + d - .06, y + d + .06, ZP, ZP + .13, "dec_poutre", .01, fil=0, us=.3) for e in (-1, 1) for d in (-.38, .38)]
    b.bloc(-1.0, 1.0, -1.0, 4.2, ZP, 2.63); b.bloc(-.85, .85, -.8, 2.3, 2.63, 3.43)
def citerne(b):
    """A tank wagon: the barrel, its walkway, its ladders, its dome and valves."""
    t = GRISC; L = 5.75; chassis(b, L, NOIR); tampons(b, 6.05, L); roues(b, 6.05 * .68); R, zc = 1.24, 2.86; a = np.linspace(0, math.pi / 2, 7)
    prof = [(R * math.cos(x) ** .75 if x < 1.57 else 0, 4.72 + .52 * math.sin(x)) for x in a]; prof = [(r, -z) for r, z in prof[::-1]] + prof
    with b(T(0, 0, zc), Rx(-90)): b.tour(prof, "dec_peint", 40, t=t, us=.26, sa=.55, lisse=30); [b.tour([(R + .001, y - .05), (R + .012, y - .045), (R + .012, y + .045), (R + .001, y + .05)], "dec_peint", 40, t=t, us=.4, sa=.5) for y in (-4.72, -2.36, 0, 2.36, 4.72)]
    for y in (-4.1, 4.1):                                        # saddles
        with b(T(0, y, 0)): b(T(0, -.10, 0)).__enter__(); b.prisme([(-1.18, ZF - .02), (1.18, ZF - .02), (1.18, 2.35)] + [(R * 1.005 * math.sin(x), zc - R * 1.005 * math.cos(x)) for x in np.linspace(1.12, -1.12, 13)] + [(-1.18, 2.35)], .20, "dec_peint", .008, t=NOIR, us=.35, sa=.6); b.__exit__()
        with b(T(0, y, zc), Rx(-90)): b.tour([(R + .013, -.04), (R + .02, -.04), (R + .02, .04), (R + .013, .04)], "dec_lisse", 32, -20, 200, t=NOIR) if not b.loin else None
    b.box(-1.30, 1.30, -5.70, 5.70, ZF - .03, ZF, "dec_zinc", 0, us=.45, sa=.7)
    # walkway on top, 70 cm wide, its rails; the dome
    zt = zc + R; b.box(-.36, .36, -4.4, 4.4, zt + .03, zt + .06, "dec_zinc", .004, us=.3, sa=.5); [b.box(-.36, .36, y - .02, y + .02, zt - .02, zt + .03, "dec_peint", t=NOIR) for y in np.linspace(-4.2, 4.2, 9)]
    for e in (-1, 1): [b.tube([(e * .40, y, zt - .12), (e * .40, y, zt + .10)], .012, "dec_peint", 6, t=JAUNE) for y in np.linspace(-4.4, 4.4, 7)]; b.tube([(e * .40, -4.4, zt + .10), (e * .40, 4.4, zt + .10)], .014, "dec_peint", 8, t=JAUNE, us=.4)
    b(T(0, .7, zt - .03)).__enter__(); b.tour([(.40, 0), (.40, .06), (.36, .07), (.36, .10), (.40, .11), (.40, .15), (.32, .19), (0, .20)], "dec_peint", 24, t=t, us=.35); [boulon(b, .38 * math.cos(x), .38 * math.sin(x), .15, .016) for x in np.linspace(0, 6.28, 13)[:-1]]; b.__exit__()
    b(T(0, -.9, zt + .05)).__enter__(); b.tour([(.08, 0), (.08, .10), (.05, .11), (.05, .16), (0, .17)], "dec_lisse", 12, t=CUIVRE, us=.4); b.__exit__()
    for e in (-1, 1):
        with b(T(e * 1.0, e * -5.15 * 0 + e * 1.55, 0)):          # ladders to the top, that lean on the barrel
            for y in (-.19, .19): b.tube(cintre([(e * .36, y, ZF), (e * .36, y, 2.7), (e * .12, y, 3.55), (e * -.42, y, 4.12), (e * -.66, y, 4.16)], .35), .016, "dec_peint", 8, t=JAUNE, us=.4)
            [b.tube([(e * x, -.19, z), (e * x, .19, z)], .012, "dec_peint", 6, t=JAUNE, us=.4) for x, z in ((.36, 1.75), (.36, 2.05), (.36, 2.35), (.36, 2.65), (.29, 2.95), (.20, 3.24), (.09, 3.53), (-.10, 3.76), (-.32, 3.98))]
        for n, y, z, w in (("vm_citerne", -1.6, 2.82, .92), ("feu_plaque", 2.75, 2.75, .40), ("vm_logo_g", 3.65, 2.86, .66), ("fumer", 2.75, 3.12, .24)):
            q = PA[n]; h = w * q[5] / q[4]; k = 5; Rr = R + .014                 # laid on the round of the barrel
            Zs = [z - h / 2 + h * i / k for i in range(k + 1)]; pts, uv = [], []
            for i, zz in enumerate(Zs): x = math.sqrt(max(.01, Rr ** 2 - (zz - zc) ** 2)); pts += [(e * x, y - e * w / 2, zz), (e * x, y + e * w / 2, zz)]; uv += [(q[0], q[3] + (q[1] - q[3]) * i / k), (q[2], q[3] + (q[1] - q[3]) * i / k)]
            N = [(p[0] / Rr, 0, (p[2] - zc) / Rr) for p in pts]; b.tri("dec_panneaux", pts, N, uv, [c for i in range(k) for c in ((2 * i, 2 * i + 1, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 2))], {"vm_citerne": 2, "vm_logo_g": 1}.get(n, 0), us=.20, sa=.5)
        b.tube(cintre([(e * .2, .4, 1.62), (e * .2, .4, 1.25), (e * 1.18, .4, 1.25), (e * 1.33, .4, 1.25)], .12), .055, "dec_lisse", 12, t=ACIERM, us=.4); b(T(e * 1.33, .4, 1.25), Ry(90 * e)).__enter__(); b.tour([(.085, -.02), (.085, .05), (.03, .06), (0, .07)], "dec_lisse", 14, t=CUIVRE, us=.4); b.__exit__(); volant(b, T(e * 1.05, .4, 1.42), .09, ROUGE)
    frein(b, .95, 5.75, 1); b.bloc(-1.35, 1.35, -5.75, 5.75, .68, ZF)
    O = [(R * 1.02 * math.cos(x), zc + R * 1.02 * math.sin(x)) for x in np.radians(np.arange(22.5, 360, 45))]
    for (x0, z0), (xb, zb) in zip(O, O[1:] + O[:1]): b.bute([(x0, 5.2, z0), (xb, 5.2, zb), (xb, -5.2, zb), (x0, -5.2, z0)])
    for y, s in ((5.2, 1), (-5.2, -1)): P = [(x, y, z) for x, z in O]; b.bute(P if s < 0 else P[::-1])
    b.bloc(-.5, .5, -4.4, 4.4, zt - .1, zt + .06)
# ---------- the engine ----------
def grille(b, w, h, n, t=NOIR, M=None):
    """Slats that lean, in a frame; seen from -y, centre at the origin."""
    with b(*([M] if M is not None else [])):
        b.box(-w / 2, w / 2, .0, .03, -h / 2, h / 2, "dec_lisse", 0, "y", t=NOIR)
        for i in range(n if not b.loin else 0): z = -h / 2 + h * (i + .5) / n; b.quad("dec_peint", (-w / 2, -.012, z - h / n * .42), (w / 2, -.012, z - h / n * .42), (w / 2, .012, z + h / n * .42), (-w / 2, .012, z + h / n * .42), t=t, us=.35, sa=.6)
        for a in ((-w / 2 - .02, w / 2 + .02, -h / 2 - .02, -h / 2 + .012), (-w / 2 - .02, w / 2 + .02, h / 2 - .012, h / 2 + .02), (-w / 2 - .02, -w / 2 + .012, -h / 2, h / 2), (w / 2 - .012, w / 2 + .02, -h / 2, h / 2)): b.box(a[0], a[1], -.018, .012, a[2], a[3], "dec_peint", .005, t=t, us=.35)
def loco(b):
    """VM 1204: a diesel of our own: cab behind the middle, long bonnet in front, short one behind, walkways and yellow rails."""
    t = VERT; L = 6.32; b.box(-1.30, 1.30, -L + .05, L - .05, 1.24, 1.70, "dec_peint", .02, t=NOIR, us=.35, sa=.65); tampons(b, 6.6, L, ROUGE); roues(b, 6.6 * .68)
    for s in (0, 180):
        with b(Rz(s)):
            b.box(-1.42, 1.42, L - .10, L, 1.02, 1.80, "dec_peint", .02, t=ROUGE, us=.32, sa=.45); [b.poly("dec_panneaux", [(e * x0, L + .003, z0), (e * x1, L + .003, z0), (e * x1, L + .003, z1), (e * x0, L + .003, z1)], (0, 1, 0), [(PA["bandes_j"][0] + (PA["bandes_j"][2] - PA["bandes_j"][0]) * u, v) for u, v in ((0, PA["bandes_j"][3]), (1, PA["bandes_j"][3]), (1, PA["bandes_j"][1]), (0, PA["bandes_j"][1]))], [(0, 1, 2), (0, 2, 3)][::1] if e < 0 else [(2, 1, 0), (3, 2, 0)], us=.35, sa=.5) for e in (-1, 1) for x0, x1, z0, z1 in ((.60, 1.40, 1.58, 1.78),)]
            with b(T(0, L - .06, 0)): b.prisme([(-1.36, .46), (1.36, .46), (1.30, 1.05), (-1.30, 1.05)], .03, "dec_peint", .01, t=NOIR, us=.5, sa=.7)
            for e in (-1, 1):
                for z in (.66, .96, 1.26, 1.52): b.box(e * 1.14, e * 1.46, L - .62, L - .16, z - .015, z + .015, "dec_zinc", .005, us=.4, sa=.4)
                b.box(e * 1.10, e * 1.13, L - .66, L - .12, .62, 1.70, "dec_peint", .005, t=NOIR, us=.4); poignee(b, [(e * 1.44, L - .14, 1.35), (e * 1.44, L - .14, 2.80), (e * 1.06, L - .06, 2.80), (e * 1.06, L - .06, 1.8)], .017); poignee(b, [(e * 1.44, L - .66, 1.35), (e * 1.44, L - .66, 2.80)], .017)
                with b(T(e * .92, L - .02, 2.02), Rx(-90)): b.tour([(.13, -.08), (.13, .02), (.115, .03)], "dec_peint", 18, t=NOIR); b.tour([(0, .026), (.112, .022)], "dec_lampe", 16, t=LAIT)
                with b(T(e * .92, L - .02, 1.93 - .16), Rx(-90)): b.tour([(.05, -.05), (.05, .02), (0, .03)], "dec_lisse", 12, t=ROUGE)
    b.box(-1.42, 1.42, -L + .08, L - .08, 1.70, 1.78, "dec_zinc", .01, us=.35, sa=.6)
    for e in (-1, 1): b.box(e * 1.42 - .02, e * 1.42 + .02, -L + .08, L - .08, 1.50, 1.79, "dec_peint", .008, t=t, us=.35, sa=.6); image(b, "vm_long_v", 2.7, None, T(e * 1.442, 1.9, 1.645) @ Rz(90 * e), t=1, us=.15, sa=.4)
    W = 1.05
    def capot(y0, y1, h, portes, bout):
        P = rond(-W, 1.78, W, h, .16, 5); P = [(-W, 1.78), (W, 1.78)] + [p for p in P if p[1] > 1.9]; b.suit(P, [(0, y0, 0), (0, y1, 0)], "dec_peint", t=t, us=.24, sa=.55, lisse=30)
        for e in (-1, 1):
            b.box(e * W - .004, e * W + .006, y0 + .02, y1 - .02, 2.92, 3.12, "dec_peint", 0, "xXzZ", t=CREME, us=.28, sa=.5)
            for i in range(portes):
                a, c = y0 + .12 + (y1 - y0 - .24) * i / portes + .02, y0 + .12 + (y1 - y0 - .24) * (i + 1) / portes - .02
                for z0, z1 in ((1.90, 2.86), (3.18, h - .26)):
                    if z1 - z0 < .15: continue
                    b.box(min(e * W, e * (W + .022)), max(e * W, e * (W + .022)), a, c, z0, z1, "dec_peint", .010, t=t, us=.30, sa=.55)
                    if z0 < 2: [boulon(b, e * (W + .022), a + .06, z, .010, "x" if e > 0 else "X", NOIR) for z in (2.0, 2.4, 2.76)]; poignee(b, [(e * (W + .02), c - .09, 2.28), (e * (W + .055), c - .09, 2.28), (e * (W + .055), c - .09, 2.46), (e * (W + .02), c - .09, 2.46)], .008, NOIR)
                    if (z0 < 2) != (i % 3 == 1): grille(b, (c - a) - .22, (z1 - z0) * .62, 8 if z0 < 2 else 4, t, T(e * (W + .026), (a + c) / 2, (z0 + z1) / 2) @ Rz(90 * e))
            b.box(min(e * W, e * (W + .03)), max(e * W, e * (W + .03)), y0, y1, 1.78, 1.86, "dec_peint", .008, t=NOIR, us=.4, sa=.7)
    capot(-1.70, 5.95, 3.93, 9, 1); capot(-5.95, -3.95, 3.50, 2, -1)
    # nose: the big radiator, the number
    with b(T(0, 5.953, 0), Rz(180)): grille(b, 1.45, 1.0, 14, NOIR, T(0, -.02, 3.10)); image(b, "vm_1204", .86, None, T(0, -.012, 2.33), us=.15, sa=.3); image(b, "vm_logo_v", .40, None, T(-.68, -.012, 2.33), t=1, us=.1)
    with b(T(0, -5.953, 0)): b.box(-.42, .42, -.02, 0, 1.9, 3.2, "dec_peint", .008, t=t, us=.3); image(b, "vm_1204", .72, None, T(0, -.024, 2.85), us=.2, sa=.3); poignee(b, [(.32, -.02, 2.3), (.32, -.07, 2.3), (.32, -.07, 2.6), (.32, -.02, 2.6)], .010, NOIR)
    for y in (4.75, 3.35):                                        # fans on the roof
        with b(T(0, y, 3.93)):
            b.tour([(.62, 0), (.62, .11), (.56, .12), (.55, .02), (0, .02)], "dec_peint", 32, t=NOIR, us=.4, sa=.6); b.tour([(.08, .02), (.08, .09), (0, .10)], "dec_lisse", 12, t=ACIERM); [b(Rz(k * 45 + 9), T(.31, 0, .06), Rx(24)).__enter__() or b.box(-.23, .23, -.07, .07, -.004, .004, "dec_lisse", t=GRISF) or b.__exit__() for k in range(8)]; [b.tore(r, .006, "dec_lisse", 24, 4, t=NOIR) for r in ()]; [b.tube([(-.6 * math.cos(a), -.6 * math.sin(a), .118), (.6 * math.cos(a), .6 * math.sin(a), .118)], .008, "dec_lisse", 4, t=NOIR) for a in np.radians((0, 30, 60, 90, 120, 150))]
    with b(T(0, .9, 3.92)): b.box(-.32, .32, -.20, .20, 0, .16, "dec_peint", .03, t=NOIR, us=.6); b.box(-.25, .25, -.13, .13, .15, .165, "dec_lisse", 0, t=HUILE)
    for y in (2.3, -.4): b.box(-.70, .70, y - .34, y + .34, 3.92, 3.965, "dec_peint", .015, t=t, us=.4, sa=.6)
    # the cab: windows on four sides, a true inside
    y0, y1, w, z0, z1 = -3.95, -1.70, 1.40, 1.78, 4.34
    def mur(M, larg, baies):
        with b(M):
            xs = sorted({-larg, larg} | {x for a in baies for x in a[:2]}); zs = sorted({z0, z1} | {z for a in baies for z in a[2:4]})
            for xa, xb in zip(xs, xs[1:]):
                for za, zb in zip(zs, zs[1:]):
                    if not any(a[0] <= xa and xb <= a[1] and a[2] <= za and zb <= a[3] for a in baies):
                        b.quad("dec_peint", (xa, 0, za), (xb, 0, za), (xb, 0, zb), (xa, 0, zb), t=CREME if za >= 2.9 and zb <= 3.13 else t, us=.24, sa=.5); b.quad("dec_peint", (xb, .06, za), (xa, .06, za), (xa, .06, zb), (xb, .06, zb), t=STRAT, us=.3)
            for a in baies:
                for x in a[:2]: b.box(x - .03, x + .03, -.018, .065, a[2] - .03, a[3] + .03, "dec_lisse", .008, t=GOMME)
                for z in a[2:4]: b.box(a[0], a[1], -.018, .065, z - .03, z + .03, "dec_lisse", .008, t=GOMME)
                b.quad("Vitrage glass", (a[0], .02, a[2]), (a[1], .02, a[2]), (a[1], .02, a[3]), (a[0], .02, a[3]))
    for e in (-1, 1): mur(T(e * w, (y0 + y1) / 2, 0) @ Rz(90 * e), (y1 - y0) / 2, [(-.92, -.04, 3.20, 4.02), (.10, .86, 2.95, 4.02)]); b.box(e * w - .03, e * (w + .035), (y0 + y1) / 2 - .98 if e > 0 else (y0 + y1) / 2 - .10, (y0 + y1) / 2 + .10 if e > 0 else (y0 + y1) / 2 + .98, 3.10, 3.15, "dec_peint", .01, t=NOIR); image(b, "vm_1204", .74, None, T(e * (w + .006), (y0 + y1) / 2 + e * -.48, 2.45) @ Rz(90 * e), us=.12, sa=.3); image(b, "vm_logo_v", .56, None, T(e * (w + .006), (y0 + y1) / 2 + e * .48, 2.40) @ Rz(90 * e), t=1, us=.12, sa=.3)
    mur(T(0, y1, 0) @ Rz(180), w, [(-1.30, -.62, 3.98 - .72, 4.12), (.62, 1.30, 3.26, 4.12)]); mur(T(0, y0, 0), w, [(-1.30, -.55, 3.26, 4.12), (-.40, .40, 3.56, 4.12), (.55, 1.30, 3.26, 4.12)])
    R = [(x, z1 - .02 + .24 * (1 - abs(x / 1.52) ** 2.6)) for x in np.linspace(-1.52, 1.52, 13)]; b.suit([(x, z + .05) for x, z in R][::-1] + R, [(0, y0 - .16, 0), (0, y1 + .16, 0)], "dec_peint", t=GRISF, us=.35, sa=.7, lisse=30)
    b.box(-w + .02, w - .02, y0 + .02, y1 - .02, 2.02, 2.06, "dec_lisse", t=GRISF); b.box(-1.25, -.35, y1 - .62, y1 - .08, 2.06, 3.05, "dec_peint", .03, t=GRISC, us=.2); b.box(-1.22, -.38, y1 - .60, y1 - .30, 3.03, 3.07, "dec_lisse", .01, t=NOIR); [b(T(-1.1 + k * .16, y1 - .50, 3.075)).__enter__() or b.tour([(.03, 0), (.03, .015), (0, .02)], "dec_lisse", 8, t=(ROUGE, JAUNE, HERBE, BLANC, NOIR)[k]) or b.__exit__() for k in range(5)]; b.tube([(-.55, y1 - .45, 3.05), (-.52, y1 - .52, 3.28)], .012, "dec_lisse", 6, t=ACIER)
    for x in (-.75, .85): b(T(x, -2.75, 2.06)).__enter__(); b.tour([(.18, 0), (.18, .02), (.04, .04), (.04, .42)], "dec_lisse", 10, t=NOIR); b.box(-.23, .23, -.22, .22, .42, .52, "dec_lisse", .04, t=CUIR, us=.4); b.box(-.22, .22, -.27, -.19, .55, 1.12, "dec_lisse", .04, t=CUIR, us=.4); b.__exit__()
    b.box(.55, 1.25, y0 + .08, y0 + .50, 2.06, 3.95, "dec_peint", .02, t=GRISC, us=.25)
    # horn, aerial, sand boxes, tank between the bogies, tail
    for x in (-.28, .28): b(T(x, -1.9, z1 + .27), Rx(-90)).__enter__(); b.tour([(.02, -.1), (.02, .10), (.045, .24), (.085, .34)], "dec_lisse", 14, t=OCRE, us=.3); b.__exit__()
    b.tube([(.6, -3.2, z1 + .2), (.6, -3.2, 4.80)], .008, "dec_lisse", 5, t=NOIR)
    b.suit(rond(-1.24, .52, 1.24, 1.26, .20, 4), [(0, -2.35, 0), (0, 2.35, 0)], "dec_peint", t=NOIR, us=.35, sa=.8); [b(T(e * 1.25, 1.7, 1.0), Ry(90 * e)).__enter__() or b.tour([(.08, -.05), (.08, .04), (0, .05)], "dec_lisse", 12, t=ROUGE) or b.__exit__() for e in (-1, 1)]; [b.box(e * 1.25 - .02, e * 1.25 + .02, y - .03, y + .03, .55, 1.24, "dec_lisse", t=NOIR) for e in (-1, 1) for y in (-1.6, 0, 1.6)]
    # yellow rails along the walkways
    for e in (-1, 1):
        for y0_, y1_ in ((-1.62, 5.55), (-5.55, -4.03)):
            for y in np.linspace(y0_, y1_, max(2, round((y1_ - y0_) / 1.2) + 1)): b.tube([(e * 1.39, y, 1.76), (e * 1.39, y, 2.80)], .016, "dec_peint", 8, t=JAUNE, us=.35)
            for z in (2.30, 2.80): b.tube([(e * 1.39, y0_, z), (e * 1.39, y1_, z)], .015, "dec_peint", 8, t=JAUNE, us=.35)
    b.lamps += [(0, 6.4, 2.02)]
    b.bloc(-1.42, 1.42, -6.3, 6.3, .88, 1.78); b.bloc(-1.05, 1.05, -1.7, 6.0, 1.78, 3.95); b.bloc(-1.05, 1.05, -6.0, -3.95, 1.78, 3.52); b.bloc(-1.42, 1.42, -3.97, -1.68, 1.78, 4.42); b.bloc(-.75, .75, -3.97, -1.68, 4.42, 4.60)
def voyageurs(b):
    """A passenger coach that stands still: one walks in it by four doors, seats of blue cloth, nets, some panes broken. Half length 7.2."""
    L, h, W, z0, zs = 6.92, 7.2, 1.45, 1.63, 3.92; r = b.r; chassis(b, L, NOIR, bas=1.12); tampons(b, h, L); roues(b, h * .68); Y = [-4.42 + i * 1.768 for i in range(6)]; zr = lambda x: zs + .62 * (1 - (abs(x) / 1.52) ** 2.4); casse = {(1, 1), (1, 4), (-1, 0), (-1, 3), (-1, 5)}; PO = 6.10
    b.box(-W + .02, W - .02, -L, L, z0 - .10, z0, "dec_lisse", 0, t=GRISF, us=.5, sa=.6)
    X = np.linspace(-1.52, 1.52, 13 if not b.loin else 7); R = [(x, zr(x)) for x in X]; b.suit([(x, z + .05) for x, z in R][::-1] + R, [(0, -L - .02, 0), (0, L + .02, 0)], "dec_peint", t=GRISF, us=.40, sa=.75, lisse=30); b.suit([(x * .94, z - .045) for x, z in R][::-1] + [(x * .94, z - .03) for x, z in R], [(0, -L + .05, 0), (0, L - .05, 0)], "dec_lisse", t=CREME, us=.3, lisse=30)
    for e in (-1, 1):
        with b(T(e * W, 0, 0), Rz(90 * e)):                       # x along the wall, -y outside
            trous = [(y - .55, y + .55, 2.52, 3.50) for y in Y] + [(f * PO - .44, f * PO + .44, z0, 3.72) for f in (-1, 1)]; trous = [(a, c, d, g) if e > 0 else (a, c, d, g) for a, c, d, g in trous]; xs = sorted({-L, L} | {round(x, 4) for t_ in trous for x in t_[:2]}); zz = [1.30, 1.44, z0, 2.40, 2.52, 3.50, 3.62, 3.72, zs + .02]
            for xa, xb in zip(xs, xs[1:]):
                for za, zb in zip(zz, zz[1:]):
                    if any(t_[0] <= xa + 1e-3 and xb <= t_[1] + 1e-3 and t_[2] <= za + 1e-3 and zb <= t_[3] + 1e-3 for t_ in trous) or (xb - xa) < .9 and za < z0 and abs((xa + xb) / 2) > 5.6 and abs(abs((xa + xb) / 2) - PO) < .1: continue
                    c = VERT if za < 2.39 or za > 3.60 else CREME; b.quad("dec_peint", (xa, 0, za), (xb, 0, za), (xb, 0, zb), (xa, 0, zb), t=c, us=.26, sa=.6)
                    if za >= z0 - .01: b.quad("dec_lisse", (xb, .07, za), (xa, .07, za), (xa, .07, zb), (xb, .07, zb), t=STRAT if za < 2.5 else CREME, us=.3, sa=.3)
            for z in (2.40, 3.62): b.box(-L, L, -.012, 0, z - .014, z + .014, "dec_peint", .005, "yzZ", t=OCRE, us=.3)
            for i, (a, c, d, g) in enumerate(trous):
                for x in (a, c): b.box(x - .028, x + .028, -.02, .085, d, g, "dec_lisse", .006, t=GALVA, us=.3)
                b.box(a, c, -.02, .085, g - .028, g + .028, "dec_lisse", .006, t=GALVA)
                if i < 6:
                    b.box(a - .02, c + .02, -.03, .12, d - .03, d + .015, "dec_lisse", .006, t=GALVA, us=.3, sa=.5); b.box(a, c, .0, .04, 3.12, 3.16, "dec_lisse", .004, t=GALVA)
                    if (e, i) in casse:                          # what is left of the pane: teeth along the frame
                        for k in range(9): s_ = r.choice((0, 1, 2)); u, q = r.uniform(a + .05, c - .05), r.uniform(.06, .20); w_ = r.uniform(.05, .13); P_ = [(u - w_, .02, d + .02), (u + w_, .02, d + .02), (u + r.uniform(-.05, .05), .02, d + .02 + q)] if s_ else [(u - w_, .02, 3.12), (u + r.uniform(-.05, .05), .02, 3.12 - q), (u + w_, .02, 3.12)]; b.poly("Vitrage glass", P_)
                    else: b.quad("Vitrage glass", (a, .02, d), (c, .02, d), (c, .02, 3.12), (a, .02, 3.12)); b.bloc(a, c, .0, .05, d, g)
                    b.quad("Vitrage glass", (a, .02, 3.16), (c, .02, 3.16), (c, .02, g), (a, .02, g))
                    if (i + (e > 0)) % 2 == 0: b.nappe(lambda u, v, a=a, g=g: (a + .02 + .26 * u, .095 + .022 * math.sin(u * 19), g - v * .95), 12, 2, "dec_toile", t=OCRE, us=.3); b.nappe(lambda u, v, c=c, g=g: (c - .02 - .22 * (1 - u), .095 + .022 * math.sin(u * 17), g - v * .95), 12, 2, "dec_toile", t=OCRE, us=.35)
                    b.box(a + .3, c - .3, .07, .32, 2.30, 2.33, "dec_lisse", .01, t=STRAT, us=.3)
                else:
                    b.box(a, c, -.05, .10, z0 - .03, z0 + .004, "dec_zinc", 0, us=.3)
                    for x in (a - .09, c + .09): b.tube(cintre([(x, -.01, 1.75), (x, -.07, 1.75), (x, -.07, 3.0), (x, -.01, 3.0)], .05), .015, "dec_lisse", 8, t=OCRE, us=.3)
                    for k, z in enumerate((.58, .93, 1.28)): b.box(a + .04, c - .04, -.05 - .12 * (2 - k), .16, z - .018, z, "dec_zinc", .004, us=.4, sa=.4)
                    for x in (a + .04, c - .04): b.poly("dec_peint", [(x, -.29, .55), (x, .1, .55), (x, .1, 1.45), (x, -.04, 1.45)], None, two=True, t=NOIR, us=.4)
                    f = 1 if (a + c) > 0 else -1                 # the leaf, folded inside against the end
                    with b(T(c - .02 if f > 0 else a + .02, .10, 0), Rz(90 if f > 0 else 90)): b.box(.0, .80, -.018, .018, z0 + .01, 3.68, "dec_peint", .008, t=VERT, us=.3) if False else None; b.box(.02, .82, -.02, .02, z0 + .01, 2.42, "dec_peint", .008, t=VERT, us=.3); [b.box(x0, x1, -.02, .02, a_, c_, "dec_peint", .006, t=VERT, us=.3) for x0, x1, a_, c_ in ((.02, .12, 2.42, 3.68), (.72, .82, 2.42, 3.68), (.12, .72, 3.56, 3.68))]; b.quad("Vitrage glass", (.12, 0, 2.42), (.72, 0, 2.42), (.72, 0, 3.56), (.12, 0, 3.56))
            for xa, xb in ((-L, -PO - .44), (-PO + .44, PO - .44), (PO + .44, L)): b.bloc(xa, xb, 0, .08, 1.3, 2.52)
            for xa, xb, z in [(-L, -PO - .44, 2.52), (PO + .44, L, 2.52)] + [(p + .55, q - .55, 2.52) for p, q in zip([-PO - .11] + Y, Y + [PO + .11])]: b.bloc(xa, xb, 0, .08, z, 3.5)
            b.bloc(-L, L, 0, .08, 3.6, 4.2)
            image(b, "vm_long_v", 3.2, None, T(0, -.004, 2.02), t=1, us=.15, sa=.4); [image(b, "vm_classe", .46, None, T(f * 5.36, -.004, 2.18), us=.12, sa=.4) for f in (-1, 1)]; image(b, "vm_logo_v", .55, None, T(3.55, -.004, 2.0), t=1, us=.12)
            # nets for the luggage
            for z, d in ((3.60, .06), (3.60, .40)): b.tube([(-5.2, d, z), (5.2, d, z)], .012, "dec_lisse", 8, t=OCRE, us=.3)
            for y in np.linspace(-5.1, 5.1, 7): b.tube(cintre([(y, .07, 3.42), (y, .25, 3.50), (y, .41, 3.62)], .1), .012, "dec_lisse", 6, t=OCRE)
            if not b.loin: b.nappe(lambda u, v: (-5.15 + 10.3 * u, .08 + .31 * v, 3.585 - .06 * math.sin(v * 3.1416) * (.5 + .5 * abs(math.sin(u * 18.8)))), 36, 4, "dec_toile", t=TAN, us=.3, uv=lambda u, v: (u * 40, v * 1.4))
            image(b, "vm_penche", .52, None, T(-2.65, .078, 3.56 - .0) @ Rz(180), us=.1) if False else None
    for f in (-1, 1):                                            # ends and inner walls
        with b(T(0, f * L, 0), *([Rz(180)] if f > 0 else [])):
            K = [(x, max(z, 1.30)) for x, z in [(-W, 1.30), (W, 1.30)] + [(x, zr(x)) for x in np.linspace(W, -W, 9)]]; b.prisme(K, .05, "dec_peint", .008, t=VERT, us=.3, sa=.6); b.box(-.42, .42, -.03, 0, z0, 3.66, "dec_peint", .012, t=NOIR, us=.3); b.box(-.30, .30, -.036, -.028, 2.6, 3.4, "dec_lisse", 0, t=GRISF); [b.box(s_ * .52 - .06, s_ * .52 + .06, -.10, 0, 1.55, 3.80, "dec_lisse", .04, t=GOMME, us=.3, sa=.5) for s_ in (-1, 1)]; b.box(-.58, .58, -.10, 0, 3.72, 3.84, "dec_lisse", .04, t=GOMME, us=.3); [b(T(s_ * 1.0, -.01, 2.0), Rx(90)).__enter__() or b.tour([(.09, -.02), (.09, .04), (0, .05)], "dec_lisse", 14, t=ROUGE) or b.__exit__() for s_ in (-1, 1)]
        b.bloc(-W, W, f * L - .06, f * L + .06, 1.3, 4.3)
        y = f * 5.32
        for xa, xb in ((-W + .06, -.12), (.72, W - .06)): b.box(xa, xb, y - .025, y + .025, z0, zs, "dec_lisse", .004, t=STRAT, us=.35, sa=.3); b.bloc(xa, xb, y - .03, y + .03, z0, zs)
        b.box(-.12, .72, y - .025, y + .025, 3.62, 4.2, "dec_lisse", .004, t=STRAT, us=.3); b.prisme([(-1.35, 3.90), (1.35, 3.90), (1.2, zr(1.2) - .05), (.5, zr(.5) - .05), (-.5, zr(.5) - .05), (-1.2, zr(1.2) - .05)], .03, "dec_lisse", t=STRAT) if False else None
        for x in (-.12, .72): b.box(x - .03, x + .03, y - .04, y + .04, z0, 3.64, "dec_planches", .008, fil=2, us=.3)
        image(b, "vm_sortie", .46, None, T(.30, y - f * .028, 3.78) @ Rz(0 if f > 0 else 180), us=.05)
    sieges = [(yb + s_ * .60, s_) for yb in Y for s_ in (-1, 1)]
    def siege_(x0, x1, y, s_, mal=False):
        n = 2 if x1 - x0 > .8 else 1; w = (x1 - x0) / n
        with b(T(0, y, z0), *([Rx(s_ * 0)] if not mal else [Rz(8)])):
            for i in range(n): a = x0 + i * w; b.box(a + .012, a + w - .012, -.22, .23, .36, .47, "dec_toile", .045, t=MOQB, us=.35, sa=.5); b(T(0, s_ * .235, .46), Rx(-s_ * 9)).__enter__(); b.box(a + .012, a + w - .012, -.045, .045, .0, .70, "dec_toile", .04, t=MOQB, us=.3, sa=.4); b.box(a + .07, a + w - .07, -.055 if s_ > 0 else .0, .0 if s_ > 0 else .055, .50, .70, "dec_toile", .02, t=BLANC, us=.4, sa=.6); b.__exit__()
            b.box(x0 + .03, x1 - .03, -.17, .19, .30, .36, "dec_lisse", .01, t=GRISF, us=.3); [b.box(x - .02, x + .02, -.12, .14, 0, .31, "dec_lisse", .008, t=GALVA, us=.3) for x in (x0 + .12, x1 - .12)]; xa = x1 if x0 < -1 else x0; b.tube(cintre([(xa, -.18, .36), (xa, -.18, .66), (xa, .20, .70), (xa, .24, .42)], .08), .016, "dec_lisse", 8, t=GALVA)
        b.bloc(x0, x1, y - .22, y + .24, z0, z0 + .46); b.bloc(x0, x1, y + s_ * .24 - .07, y + s_ * .24 + .07, z0 + .4, z0 + 1.14)
    for i, (y, s_) in enumerate(sieges):
        if i != 3: siege_(-1.37, -.40, y, s_)
        if i != 8: siege_(.86, 1.37, y, s_)
    with b(T(.35, -1.2, z0 + .20), Rz(35), Rx(90)): b.box(-.48, .48, -.05, .05, -.2, .5, "dec_toile", .045, t=MOQB, us=.6, sa=.7)
    for y in (-3.5, 0, 3.5): b(T(.2, y, zr(.2) - .05)).__enter__(); b.tour([(0, -.16), (.09, -.13), (.13, -.07), (.13, -.03)], "dec_lampe", 16, t=LAIT); b.tour([(.14, -.035), (.15, 0), (0, .01)], "dec_lisse", 16, t=OCRE); b.__exit__(); b.lamps.append((.2, y, 3.9))
    b.poly("dec_toile", [(-.05, -5.2, z0 + .004), (.52, -5.2, z0 + .004), (.52, 5.2, z0 + .004), (-.05, 5.2, z0 + .004)], (0, 0, 1), t=MOQR, us=.7, sa=.8)
    for x, y, z, a, k in ((-1.12, 2.2, 3.61, 88, .8), (-1.10, -3.1, 3.61, 92, .75), (1.13, .5, 3.61, 90, .7), (.25, 3.2, z0, 20, .95), (.1, 5.9, z0, 70, 1.)): b(T(x, y, z), Rz(a), E(k)).__enter__(); b.objet("vintage_suitcase"); b.__exit__()
    with b(T(-.8, .9, z0 + .47), Rz(30), E(.9)): b.objet("wicker_basket_01")
    C = [(-1.52, zr(1.52)), (-1.1, zr(1.1)), (-.5, zr(.5)), (.5, zr(.5)), (1.1, zr(1.1)), (1.52, zr(1.52))]
    for (xa, za), (xb, zb) in zip(C, C[1:]): b.bute([(xa, -L, za + .05), (xb, -L, zb + .05), (xb, L, zb + .05), (xa, L, za + .05)]); b.bute([(xa, L, za - .05), (xb, L, zb - .05), (xb, -L, zb - .05), (xa, -L, za - .05)])
    b.bloc(-W, W, -L, L, 1.0, z0)
    for y in np.linspace(-5.4, 5.4, 5): b(T(0, y, zr(0) + .04)).__enter__(); b.tour([(.10, 0), (.10, .10), (.17, .12), (.15, .19), (0, .22)], "dec_peint", 14, t=GRISF, us=.5); b.__exit__()
def planches_wagon(b):
    """A flat wagon loaded with sawn timber, for the sawmill of Bois-Doré."""
    plat(b); r = b.r
    for y0_, n in ((-5.0, 6), (-1.55, 7), (1.95, 5)):
        L_ = 3.1
        for k in range(n):
            z = ZP + .08 + k * .145
            for x in (-.62, .62):
                m = 5
                for i in range(m if not b.loin else 1): w = 1.14 / m if not b.loin else 1.14; a = x - .57 + i * w; d = r.uniform(-.05, .05); b.box(a + .004, a + w - .004, y0_ + d, y0_ + L_ + d, z, z + .115, "dec_planches", .006, fil=1, us=.10 + .15 * r.random(), sa=.15, t=OCRE)
            [b.box(-1.2, 1.2, y - .03, y + .03, z + .115, z + .145, "dec_planches", 0, fil=0) for y in (y0_ + .5, y0_ + L_ - .5)] if k < n - 1 else None
        for y in (y0_ + .4, y0_ + L_ - .4): [b.box(-1.22, 1.22, y - .05, y + .05, ZP, ZP + .08, "dec_poutre", .01, fil=0)]
        h = ZP + .08 + n * .145; b.bloc(-1.2, 1.2, y0_, y0_ + L_, ZP, h)
        for y in (y0_ + .9, y0_ + L_ - .9): b.tube([(-1.44, y, ZP + .05), (-1.22, y, h + .0), (0, y, h + .012), (1.22, y, h + .0), (1.44, y, ZP + .05)], .009, "dec_lisse", 5, t=ACIERM, us=.5)
def quai_bois(b):
    """A small loading platform of timber, 1.55 m high, with its steps: it stands against a wagon."""
    planches(b, -1.5, 1.5, -1.1, 1.1, 1.55, .06, .2, .5)
    for x in (-1.38, 0, 1.38):
        for y in (-1.0, 1.0): b.box(x - .07, x + .07, y - .07, y + .07, -.4, 1.49, "dec_poutre", .012, fil=2, us=.5, sa=.4, col=True)
        b.box(x - .05, x + .05, -1.08, 1.08, 1.36, 1.49, "dec_poutre", .01, fil=1)
    for y in (-1.02, 1.02): b.box(-1.45, 1.45, y - .03, y + .03, .55, .70, "dec_poutre", .008, fil=0, us=.4); b(T(0, y, .1), Ry(-24)).__enter__(); b.box(-1.4, 1.4, -.025, .025, .5, .62, "dec_poutre", .008, fil=0); b.__exit__()
    b.bloc(-1.5, 1.5, -1.1, 1.1, 1.40, 1.55); n = 7
    for i in range(n): x = 1.5 + (i + .5) * .30; z = 1.55 * (1 - (i + 1) / (n + 1)); b.box(x - .16, x + .16, -.55, .55, z - .05, z, "dec_planches", .008, fil=1, us=.6, sa=.5)
    for y in (-.50, .50): b(T(0, 0, 0)).__enter__(); b.prisme([(1.42, 1.32), (1.62, 1.32), (3.62, .0), (3.62, -.12), (3.42, -.12)], .05, "dec_poutre", us=.4) if False else b.tube([(1.45, y, 1.38), (3.66, y, -.05)], .055, "dec_poutre", 4, us=.4); b.__exit__(); b.tube([(1.45, y * 1.1, 2.45), (3.5, y * 1.1, 1.0)], .025, "dec_poutre", 6, us=.4); [b.tube([(x, y * 1.1, z - .1), (x, y * 1.1, z + .96)], .025, "dec_poutre", 6) for x, z in ((1.46, 1.5), (3.5, .05))]
    b.bute([(1.5, -.55, 1.55), (3.75, -.55, 0), (3.75, .55, 0), (1.5, .55, 1.55)])
def citerne_couchee(b):
    """A tank wagon off the rails, on its side since the bombing: earth pushed up, one bogie torn away, oil on the ground. Cover 2.4 m high, 12 m long."""
    with b(T(0, 0, 1.02), Rz(4), Rx(2.5), Ry(101), T(0, 0, -2.86)):
        c0 = b.couche; citerne(b); b.lamps.clear()
        if not b.loin: b.P.update({("near", m): b.P.get(("near", m), []) + v for (c, m), v in list(b.P.items()) if c == "abri"}); [b.P.pop(k) for k in list(b.P) if k[0] == "abri"]
    b.col = [q for q in b.col if min(p[2] for p in q) < 2.6]
    def terre(u, v): a = -u * 2 * math.pi; r = v; x, y = (1.35 + 2.5 * r) * math.cos(a) * 1.05, (5.9 + 2.5 * r) * math.sin(a); q = abs(math.sin(a)) ** .5; return (x, y, (-.05 if r < .02 else 0) + (.62 * (1 - .35 * q) + .12 * math.sin(a * 5 + 1) + .08 * math.sin(a * 11)) * math.exp(-((r - .30) / .26) ** 2) - .75 * max(0, r - .45) ** 1.2 + .04 * math.sin(a * 23 + r * 9))
    b.nappe(terre, 60, 9, "dec_terre", us=.3, sa=0, uv=lambda u, v: (terre(u, v)[0] / 3, terre(u, v)[1] / 3 + terre(u, v)[2] * .2))
    r = b.r; cailloux(b, [(r.uniform(-3.4, 3.4), r.uniform(-8, 8), .02, r.uniform(.05, .16)) for _ in range(34)], "dec_terre"); herbes(b, [(r.choice((-1, 1)) * r.uniform(2.6, 3.4), r.uniform(-7, 7), .02, r.uniform(.5, 1.1), "herbe") for _ in range(24)])
def pile_traverses(b):
    """Old sleepers in a stack, 95 cm high, and two rails beside them."""
    r = b.r
    for k in range(6):
        for i in range(6 if k % 2 == 0 else 2):
            z = .02 + k * .155
            if k % 2 == 0: b(T(r.uniform(-.03, .03), -.75 + i * .30, z), Rz(r.uniform(-2, 2))).__enter__(); b.box(-1.28, 1.28, -.12, .12, 0, .15, "dec_poutre", .012, fil=0, us=r.uniform(.3, .8), sa=.5); b.__exit__()
            else: b(T(-1.0 + i * 2.0, 0, z), Rz(90)).__enter__(); b.box(-.95, .95, -.12, .12, 0, .15, "dec_poutre", .012, fil=0, us=.5, sa=.4); b.__exit__()
    b.bloc(-1.28, 1.28, -.9, .9, 0, .95)
    import ligne as LG
    for x in (1.75, 2.05): b.suit([(a, c - .172) for a, c in LG.RAIL], [(x, -2.6, .0), (x + .1, 2.6, .0)], "dec_lisse", t=ACIERM, us=.95, sa=.4, lisse=50)
    herbes(b, [(r.uniform(-1.5, 2.2), r.choice((-1.05, 1.05)), 0, r.uniform(.4, 1.), r.choice(("herbe", "ortie"))) for _ in range(12)])
if __name__ == "__main__":
    P = Paquet(); S0 = dict(porte=1.6)
    for n, f in (("train_loco", loco), ("train_citerne", citerne), ("train_couvert", couvert), ("train_plat", plat), ("train_caisses", caisses_wagon), ("train_auto", auto_wagon)): P.ajoute(n, f, 11, seuil=.80, **S0)
    P.ajoute("train_bogie", bogie, 1, sol=False); P.ajoute("train_essieu", essieu, 1, sol=False); P.ajoute("train_attelage", attelage, 1, sol=False)
    P.ajoute("wagon_voyageurs", voyageurs, 5, seuil=.80, porte=2.6); P.ajoute("wagon_planches", planches_wagon, 5, seuil=.80, **S0); P.ajoute("quai_bois", quai_bois, 3); P.ajoute("citerne_couchee", citerne_couchee, 7, seuil=.8); P.ajoute("pile_traverses", pile_traverses, 7); P.ecrit("plus_train2")
