"""LIEUX_D : le chateau, le stade et la chapelle du cimetiere, garnis par le moteur de plus_d (rien ne traverse, rien ne coupe un passage)."""
import math, random, numpy as np
import plus_d as P, base27, base_d as D, base272 as K, immeubles as im
from plus_d import *
_Lieu0 = P.Lieu
class Lieu(_Lieu0):
    """The same, with its ways out and its stairs found by itself."""
    def __init__(s, B, box, z, h, murs=None, g=0):
        _Lieu0.__init__(s, B, box, z, h, murs, g); s.port = []; s.dans = lambda p, m=0.: s.x0 - m < p[0] < s.x1 + m and s.y0 - m < p[1] < s.y1 + m and abs(p[2] - z) < .7; N = P.noeuds(s, s) if (s.x1 - s.x0) < 16 or 'stade' in D.NOM else []; s.noeuds = [n for n in N if s.cell(n)]
# ---------------------------------------------------------------- things of a castle
def bougie(B, p, h=.10): B.tour(p, [(.018, 0), (.018, h), (.0, h)], PE, 5, CREME); B.tour((p[0], p[1], p[2] + h), [(.004, 0), (.017, .03), (0, .075)], LA_, 5)
def banquet(B, q, L=4.2):
    """A long table laid for a feast, a bench on each side. L x 2.05."""
    def f(r):
        r1 = r; B.boite(r, -L / 2, L / 2, -.46, .46, .70, .78, PL, "xXyYzZ", 0, "x"); B.boite(r, -L / 2 + .3, L / 2 - .3, -.17, .17, .781, .786, TI, "Z", TOMATE); [B.boite(r, -L / 2 + .3, L / 2 - .3, *sorted((v * .17, v * .13)), .786, .788, TI, "Z", JAUNE) for v in (-1, 1)]
        for u in (-L / 2 + .45, 0, L / 2 - .45): B.boite(r, u - .05, u + .05, -.34, .34, 0, .10, PO, "xXyYZ"); B.boite(r, u - .05, u + .05, -.13, .13, .10, .70, PO, "xXyY")
        for v in (-.83, .83): B.boite(r, -L / 2 + .1, L / 2 - .1, v - .16, v + .16, .39, .45, PL, "xXyYzZ", 0, "x"); [B.boite(r, u - .04, u + .04, v - .13, v + .13, 0, .39, PO, "xXyY") for u in (-L / 2 + .35, L / 2 - .35)]
        n = int(L / .62)
        for i in range(n):
            u = -L / 2 + .36 + i * (L - .72) / max(1, n - 1)
            for v in (-.33, .33): B.tour(r.p(u, v, .782), [(.05, 0), (.12, .014), (.125, .022), (0, .012)], PE, 6, LAITON if (i + (v > 0)) % 2 else CREME); q.random() < .8 and B.tour(r.p(u + .17, v * .82, .782), [(.03, 0), (.012, .02), (.012, .06), (.036, .08), (.038, .13), (0, .10)], PE, 5, LAITON)
        c = [-L * .30, -L * .10, L * .12, L * .31]; q.shuffle(c)
        B.tour(r.p(c[0], 0, .79), [(.20, 0), (.23, .02), (0, .02)], PE, 7, LAITON); B.tour(r.p(c[0], 0, .81), [(.05, 0), (.14, .04), (.15, .09), (.09, .15), (0, .165)], PE, 6, OCRE); [B.tube([r.p(c[0] + .11 * s_, .0, .87), r.p(c[0] + .22 * s_, .02, .93)], [.032, .015], PE, 5, OCRE) for s_ in (-1, 1)]
        B.tour(r.p(c[1], 0, .79), [(.08, 0), (.06, .05), (.17, .10), (.17, .11), (0, .09)], PE, 7, LAITON); [B.tour(r.p(c[1] + math.cos(g) * .085, math.sin(g) * .085, .88 + z), [(0, 0), (.045, .02), (.047, .055), (0, .085)], PE, 5, t) for g, z, t in ((0, 0, TOMATE), (1.57, 0, JAUNE), (3.14, 0, FRAIS), (4.71, 0, TOMATE), (.8, .055, FRAIS))]
        [B.tour(r.p(c[2] + x, y, .787), [(0, 0), (.09, .01), (.10, .05), (.05, .09), (0, .095)], PE, 5, t) for x, y, t in ((-.12, .03, OCRE), (.09, -.05, PECHE), (.02, .12, OCRE))]
        for x in (c[3], -.02): B.tour(r.p(x, 0, .787), [(.07, 0), (.02, .03), (.02, .26), (.05, .28), (0, .28)], PE, 5, LAITON); B.tube([r.p(x - .15, 0, 1.03), r.p(x, 0, .97), r.p(x + .15, 0, 1.03)], .012, PE, 5, LAITON); [bougie(B, r.p(x + e, 0, z)) for e, z in ((-.15, 1.03), (0, 1.067), (.15, 1.03))]
        p = r.p(0, 0, 1.25); base27.lum(B, *p, .55, 5.)
    return f
def armure(B, t=TOMATE, m=GRIS):
    """A knight's armour on its stand, halberd in hand. .62 x .52 x 2.0."""
    def f(r):
        B.boite(r, -.30, .30, -.25, .25, 0, .12, PI, "xXyYZ"); z = .12
        for s_ in (-1, 1):
            x = .11 * s_; B.boite(r, x - .06, x + .06, -.17, .08, z, z + .07, PE, "xXyYZ", m); B.tour(r.p(x, 0, z + .07), [(.055, 0), (.068, .22), (.05, .38), (.072, .42), (.06, .47), (.085, .72), (.08, .80)], PE, 5, m); B.tour(r.p(x, 0, z + .47), [(.075, 0), (.085, .05), (.07, .09)], PE, 5, LAITON)
            B.tour(r.p(.255 * s_, 0, z + 1.20), [(.0, .16), (.10, .12), (.115, .03), (.07, -.02)][::-1], PE, 5, m); a = r.p(.27 * s_, .0, z + 1.22); e = r.p(.31 * s_, -.02, z + .95); h = r.p(.27 * s_, -.18, z + .82); B.tube([a, e, h], [.052, .046, .040], PE, 5, m); B.tour((h[0], h[1], h[2] - .05), [(.0, 0), (.05, .02), (.05, .08), (0, .10)], PE, 5, LAITON)
        B.tour(r.p(0, 0, z + .72), [(.20, 0), (.165, .16), (.15, .22), (.19, .36), (.20, .48), (.13, .58), (.07, .62)], PE, 6, m); B.face(r, [(-.13, -.20, z + .74), (.13, -.20, z + .74), (.13, -.215, z + 1.12), (0, -.225, z + 1.20), (-.13, -.215, z + 1.12)], TI, t); B.tour(r.p(0, 0, z + .90), [(.172, 0), (.178, .02), (.172, .045)], PE, 6, BRUN)
        B.tour(r.p(0, 0, z + 1.35), [(.07, 0), (.105, .06), (.115, .17), (.09, .26), (0, .30)], PE, 5, m); B.boite(r, -.085, .085, -.125, -.10, z + 1.49, z + 1.515, PE, "xXyYZ", MARINE); B.tour(r.p(0, 0, z + 1.42), [(.112, 0), (.122, .01), (.112, .03)], PE, 5, LAITON); B.tube([r.p(0, .0, z + 1.64), r.p(0, .05, z + 1.80), r.p(0, .16, z + 1.78), r.p(0, .20, z + 1.62)], [.02, .05, .05, .015], TI, 5, t)
        B.tube([r.p(.27, -.20, .12), r.p(.27, -.20, 1.86)], .015, PL, 5); B.face(r, [(.27, -.20, 1.62), (.40, -.20, 1.56), (.42, -.20, 1.74), (.27, -.20, 1.72)], PE, m); B.face(r, [(.27, -.20, 1.72), (.42, -.20, 1.74), (.40, -.20, 1.56), (.27, -.20, 1.62)], PE, m); B.tour(r.p(.27, -.20, 1.86), [(.028, 0), (.0, .17)], PE, 4, m)
    return f
def tenture(B, w, h, z0, t=TOMATE, t2=JAUNE, k=0):
    """A great tapestry: border, field, a scene in flat colours (tower and sun, tree, ship), fringe."""
    def f(r):
        z = .035; F = lambda P, t_, e=0: B.face(r, [(x, y + z0, z + e) for x, y in P], TI, t_); q = lambda a, b_, c, d, t_, e: F([(a, c), (b_, c), (b_, d), (a, d)], t_, e); a = w / 2
        q(-a, a, .10, h, t2, 0); q(-a + .10, a - .10, .20, h - .10, t, .003); q(-a + .16, a - .16, .26, h - .16, t2, .005); q(-a + .19, a - .19, .29, h - .19, CREME, .007); B.barre(r.p(-a - .12, z0 + h, .045), r.p(a + .12, z0 + h, .045), r.z, .045, .045, PO, 0, True); [B.tour(r.p(s_ * (a + .14), z0 + h - .04, .045), [(0, 0), (.05, .04), (0, .08)], PE, 5, LAITON) for s_ in (-1, 1)]
        n = max(4, int(w / .22)); [F([(-a + w * i / n, .10), (-a + w * (i + .5) / n, -.02), (-a + w * (i + 1) / n, .10)], t if i % 2 else t2, .001) for i in range(n)]; c, y0, y1 = 0, .29, h - .19; W = a - .19; H = y1 - y0
        F([(-W, y0), (W, y0), (W, y0 + H * .24), (W * .3, y0 + H * .34), (-W * .4, y0 + H * .26), (-W, y0 + H * .33)], FRAIS, .009)
        if k == 0:
            s_ = min(W, H) * .5; q(-s_ * .55, s_ * .55, y0 + H * .22, y0 + H * .62, t, .011); [q(x - s_ * .16, x + s_ * .16, y0 + H * .22, y0 + H * .74, t, .012) for x in (-s_ * .6, s_ * .6)]; [q(x - s_ * .06, x + s_ * .06, y, y + s_ * .13, t, .013) for x, y in [(u + v * s_, y0 + H * .74) for u in (-s_ * .6, s_ * .6) for v in (-.10, .10)] + [(v * s_, y0 + H * .62) for v in (-.3, 0, .3)]]; q(-s_ * .12, s_ * .12, y0 + H * .22, y0 + H * .38, t2, .013); F([(math.cos(g) * s_ * .20 + W * .5, math.sin(g) * s_ * .20 + y0 + H * .84) for g in np.linspace(0, 5.6, 9)], JAUNE, .011)
        elif k == 1:
            q(-.05, .05, y0 + H * .25, y0 + H * .55, BRUN, .011); [F([(x + math.cos(g) * R_, y0 + H * y + math.sin(g) * R_) for g in np.linspace(0, 5.5, 8)], t_, .012 + .001 * i) for i, (x, y, R_, t_) in enumerate(((-W * .32, .60, W * .34, FRAIS), (W * .32, .60, W * .34, FRAIS), (0, .74, W * .40, VERT)))]; [F([(x + math.cos(g) * .045, y0 + H * y + math.sin(g) * .045) for g in np.linspace(0, 5.2, 6)], TOMATE, .017) for x, y in ((-W * .3, .62), (W * .25, .58), (0, .76), (W * .12, .68), (-W * .1, .82))]
        else:
            q(-W, W, y0, y0 + H * .30, AZUR, .010); F([(-W * .55, y0 + H * .34), (-W * .35, y0 + H * .20), (W * .35, y0 + H * .20), (W * .6, y0 + H * .38)], BRUN, .012); q(-.02, .02, y0 + H * .33, y0 + H * .84, BRUN, .012); F([(-W * .42, y0 + H * .42), (W * .42, y0 + H * .42), (W * .34, y0 + H * .74), (-W * .34, y0 + H * .74)], t, .013); q(-W * .06, W * .06, y0 + H * .42, y0 + H * .74, BLANC, .014)
    return f
def candelabre(B):
    def f(r): B.tour(r.p(0, 0, 0), [(.16, 0), (.15, .03), (.03, .06), (.022, .5), (.04, .55), (.022, .60), (.02, 1.35), (.05, 1.38), (0, 1.38)], PE, 6, LAITON); [(B.tube([r.p(0, 0, 1.22), r.p(math.cos(g) * .20, math.sin(g) * .20, 1.24), r.p(math.cos(g) * .22, math.sin(g) * .22, 1.36)], .012, PE, 4, LAITON), bougie(B, r.p(math.cos(g) * .22, math.sin(g) * .22, 1.36))) for g in (.5, 2.1, 3.7, 5.2)]; bougie(B, r.p(0, 0, 1.38), .14); base27.lum(B, *r.p(0, 0, 1.75), .55, 5.)
    return f
def panoplie(B, t=AZUR):
    """Two crossed swords under a shield. 1.0 wide, 1.45 to 2.35."""
    def f(r):
        for s_ in (-1, 1): a, c = (-.42 * s_, 1.50), (.42 * s_, 2.32); B.barre(r.p(*a, .05), r.p(*c, .05), r.z, .05, .012, PE, GRIS, True); d = np.array([a[0] - c[0], a[1] - c[1]]); d /= np.linalg.norm(d); m = np.array(c) + d * .20; e = np.array([-d[1], d[0]]) * .11; B.barre(r.p(*(m - e), .055), r.p(*(m + e), .055), r.z, .028, .03, PE, LAITON, True)
        k = .23; P = [(-k, 2.12), (-k, 1.86), (-k * .6, 1.70), (0, 1.60), (k * .6, 1.70), (k, 1.86), (k, 2.12)]; B.face(r, [(*p, .10) for p in P], PE, t); [B.face(r, [(*p, .10), (*p, .02), (*q_, .02), (*q_, .10)], PE, LAITON) for p, q_ in zip(P, P[1:] + P[:1])]; B.face(r, [(-.035, 1.64, .104), (.035, 1.64, .104), (.035, 2.12, .104), (-.035, 2.12, .104)], PE, CREME); B.face(r, [(-k, 1.90, .105), (k, 1.90, .105), (k, 1.97, .105), (-k, 1.97, .105)], PE, CREME)
    return f
def rack_epees(B, q, w=1.7):
    """A rack: swords standing, helmets on the shelf, shields below. w x .42 x 1.75."""
    def f(r):
        [B.boite(r, x - .035, x + .035, -.20, .20, 0, 1.40, PO, "xXyYZ") for x in (-w / 2 + .04, w / 2 - .04)]; [B.boite(r, -w / 2, w / 2, *y, z, z + .04, PL, "xXyYzZ", 0, "x") for y, z in (((-.20, .20), .10), ((-.02, .20), .86), ((-.20, .20), 1.36))]; n = int((w - .25) / .17)
        for i in range(n): x = -w / 2 + .17 + i * .17; h = q.uniform(.92, 1.08); B.boite(r, x - .022, x + .022, -.005, .005, .14, .14 + h * .78, PE, "xXyYZ", GRIS); B.boite(r, x - .075, x + .075, -.016, .016, .14 + h * .78, .17 + h * .78, PE, "xXyYZ", LAITON); B.boite(r, x - .014, x + .014, -.014, .014, .17 + h * .78, .14 + h, PE, "xXyYZ", q.choice((BRUN, TOMATE, MARINE)))
        for i in range(int(w / .36)): x = -w / 2 + .24 + i * .36; B.tour(r.p(x, 0, 1.40), [(.12, 0), (.125, .10), (.10, .20), (0, .26)], PE, 6, GRIS if i % 2 else LAITON); B.boite(r, x - .012, x + .012, -.14, -.09, 1.40, 1.55, PE, "xXyYZ", GRIS)
    return f
def baldaquin(B, t=AZUR, t2=CREME):
    """Four posts, a roof of cloth, curtains tied back. 1.9 x 2.25 x 2.45, head at the back."""
    def f(r):
        w, l = .95, 1.10; [B.boite(r, x - .05, x + .05, y - .05, y + .05, 0, 2.38, BO, "xXyY", BRUN, "z") for x in (-w + .05, w - .05) for y in (-l + .05, l - .05)]; B.boite(r, -w, w, -l, l, .22, .42, BO, "xXyY", BRUN); B.boite(r, -w + .08, w - .08, -l + .06, l - .06, .42, .64, TI, "xXyYZ", CREME); B.boite(r, -w + .03, w - .03, -l + .03, l - .65, .46, .70, TI, "xXyYZ", t); B.boite(r, -w + .03, w - .03, l - .85, l - .62, .70, .715, TI, "yZ", t2); [B.boite(r, x - .34, x + .34, l - .50, l - .14, .64, .80, TI, "xXyYZ", BLANC) for x in (-.42, .42)]; B.boite(r, -w, w, l - .06, l, .42, 1.35, BO, "xXyYZ", BRUN)
        B.boite(r, -w, w, -l, l, 2.38, 2.44, BO, "xXyYZ", BRUN); B.boite(r, -w + .02, w - .02, -l + .02, l - .02, 2.365, 2.37, TI, "z", t2); n = 10
        for a, c in (((-w, -l), (w, -l)), ((w, -l), (w, l)), ((-w, l), (-w, -l))):
            for i in range(n): p0, p1 = [(a[0] + (c[0] - a[0]) * k / n, a[1] + (c[1] - a[1]) * k / n) for k in (i, i + 1)]; m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); P_ = [(*p0, 2.44), (*p0, 2.24), (*m, 2.17), (*p1, 2.24), (*p1, 2.44)]; B.face(r, P_, TI, t); B.face(r, P_[::-1], TI, t2)
        for x, y, dx, dy in ((-w + .05, -l + .02, 0, 1), (w - .05, -l + .02, 0, 1), (-w + .05, l - .02, 0, -1), (w - .05, l - .02, 0, -1)):
            Q = [(x + (.05 if k % 2 else -.0) * (1 if x < 0 else -1), y + dy * .09 * k) for k in range(6)]
            for (a0, b0), (a1, b1) in zip(Q[:-1], Q[1:]):
                for (z0, s0), (z1, s1) in (((.10, .75), (1.05, .35)), ((1.05, .35), (2.36, 1.))): P_ = [(a0, y + (b0 - y) * s0, z0), (a1, y + (b1 - y) * s0, z0), (a1, y + (b1 - y) * s1, z1), (a0, y + (b0 - y) * s1, z1)]; B.face(r, P_, TI, t); B.face(r, P_[::-1], TI, t)
    return f
def provisions(B, q, w=1.6):
    """Shelves of the pantry: jars, cheeses, loaves, baskets of vegetables. w x .42 x 1.9."""
    def f(r):
        [B.boite(r, x - .03, x + .03, -.20, .20, 0, 1.9, PO, "xXyYZ") for x in (-w / 2 + .03, w / 2 - .03)]; Z = (.18, .62, 1.06, 1.50); [B.boite(r, -w / 2, w / 2, -.20, .20, z - .03, z, PL, "xXyYzZ", 0, "x") for z in Z]
        for k, z in enumerate(Z):
            x = -w / 2 + .18
            while x < w / 2 - .12:
                c = q.randrange(4)
                if c == 0: B.tour(r.p(x, 0, z), [(.05, 0), (.10, .08), (.095, .18), (.05, .24), (.06, .27), (0, .27)], TU, 6); x += .24
                elif c == 1: [B.tour(r.p(x + .02, 0, z + i * .09), [(0, 0), (.13, .0), (.135, .04), (.13, .085), (0, .085)], PE, 7, JAUNE if i % 2 else PAILLE) for i in range(q.randint(1, 3))]; x += .31
                elif c == 2: B.tour(r.p(x + .03, 0, z), [(.11, 0), (.15, .13), (.13, .13), (0, .10)], PE, 6, OCRE); t = q.choice((TOMATE, FRAIS, ORANGE)); [B.tour(r.p(x + .03 + math.cos(g) * e, math.sin(g) * e, z + .10), [(0, 0), (.045, .02), (.045, .06), (0, .085)], PE, 5, t) for g, e in ((0, .07), (1.6, .07), (3.1, .07), (4.7, .07), (0, 0))]; x += .33
                else: [B.tour(r.p(x + i * .11, (i % 2) * .07 - .03, z), [(0, 0), (.06, .01), (.065, .05), (0, .09)], PE, 5, OCRE) for i in range(3)]; x += .36
    return f
def jambons(B, q, w=1.8):
    """A rail with hams, sausages, garlic, copper pans; hangs on the wall from 1.5 to 2.4."""
    def f(r):
        B.barre(r.p(-w / 2, 2.32, .16), r.p(w / 2, 2.32, .16), r.z, .04, .04, PO, 0, True); [B.barre(r.p(x, 2.32, 0), r.p(x, 2.32, .16), (0, 0, 1), .03, .03, PO, 0, False) for x in (-w / 2 + .1, w / 2 - .1)]; n = int(w / .21)
        for i in range(n):
            x = -w / 2 + .14 + i * .21; c = (i * 3 + q.randrange(2)) % 4; p = r.p(x, 0, .16); B.tube([r.p(x, 2.31, .16), r.p(x, 2.20, .16)], .006, PE, 3, BRUN); z = p[2]
            if c == 0: B.tour((p[0], p[1], z + 1.74), [(0, 0), (.075, .05), (.085, .16), (.05, .32), (.022, .44), (0, .46)], PE, 5, PECHE)
            elif c == 1: [B.tour((p[0], p[1], z + 1.80 + k * .10), [(0, 0), (.045, .02), (.045, .08), (0, .11)], PE, 5, BLANC) for k in range(4)]
            elif c == 2: B.tube([r.p(x - .05, 2.2, .16), r.p(x - .05, 1.9, .16), r.p(x, 1.80, .16), r.p(x + .05, 1.9, .16), r.p(x + .05, 2.2, .16)], .028, PE, 5, BORDEAUX if 0 else TOMATE)
            else: B.tube([r.p(x, 2.2, .16), r.p(x, 2.0, .16)], .010, PE, 4, LAITON); B.face(r, [(x + math.cos(g) * .10, 1.90 + math.sin(g) * .10, .17) for g in np.linspace(0, 5.6, 9)], PE, OCRE); B.face(r, [(x + math.cos(g) * .10, 1.90 + math.sin(g) * .10, .15) for g in np.linspace(5.6, 0, 9)], PE, LAITON)
    return f
def tonneaux(B, n=3, k=1.15):
    """Barrels lying on a cradle, a second row above. (n * .72) x 1.05."""
    def f(r):
        w = .72; [B.boite(r, -n * w / 2, n * w / 2, y - .05, y + .05, 0, .12, PO, "xXyYZ") for y in (-.28, .28)]
        for row in range(2):
            for i in range(n - row):
                x = (i - (n - row - 1) / 2) * w; z = .12 + .34 + row * .62; Q = [(-.50, .27), (-.18, .345), (.18, .345), (.50, .27)]; B.tube([r.p(x, y, z) for y, _ in Q], [e for _, e in Q], PL, 8, 0, True); [B.tube([r.p(x, y - .03, z), r.p(x, y + .03, z)], e, PE, 8, SOMBRE) for y, e in ((-.40, .305), (-.20, .350), (.20, .350), (.40, .305))]; B.tube([r.p(x, -.50, z - .16), r.p(x, -.58, z - .16)], .022, PE, 5, LAITON); B.boite(r, x - .012, x + .012, -.585, -.56, z - .16, z - .07, PE, "xXyYZ", LAITON)
    return f
def bouteilles(B, q, w=1.5):
    """A rack of bottles in diamonds. w x .38 x 1.6."""
    def f(r):
        B.boite(r, -w / 2, w / 2, -.17, .17, 0, .05, PL, "xXyYZ"); [B.boite(r, x - .025, x + .025, -.18, .18, 0, 1.6, PL, "xXyYZ") for x in (-w / 2 + .025, 0, w / 2 - .025)]; [B.boite(r, -w / 2, w / 2, -.18, .18, z - .015, z + .015, PL, "yYzZ") for z in (.42, .80, 1.18, 1.585)]
        for z in (.05, .435, .815, 1.195):
            for j in range(int((w - .1) / .118)):
                for k in range(2): x = -w / 2 + .10 + j * .118 + k * .05; q.random() < .78 and abs(x) > .06 and x < w / 2 - .08 and (B.tube([r.p(x, .10, z + .06 + k * .10), r.p(x, -.10, z + .06 + k * .10)], .045, PE, 5, q.choice((VERT, FRAIS, BRUN))), B.tube([r.p(x, -.10, z + .06 + k * .10), r.p(x, -.20, z + .06 + k * .10)], .017, PE, 4, TOMATE, True))
    return f
def peau(B, t=CREME): return lambda r: [B.face(r, [(0, 0, z), (x0 * .62, y0 * .92, z), (x1 * .62, y1 * .92, z)], TI, c) for (x0, y0), (x1, y1) in (lambda L: zip(L, L[1:] + L[:1]))([(0, -1.05), (.22, -.80), (.80, -.95), (.62, -.50), (.70, .10), (.98, .72), (.50, .60), (.16, .98), (-.16, .98), (-.50, .60), (-.98, .72), (-.70, .10), (-.62, -.50), (-.80, -.95), (-.22, -.80)]) for z, c in ((.012, t),)] + [B.face(r, [(x * .42, y * .66, .016) for x, y in ((0, -1.), (.55, -.6), (.6, .2), (.3, .9), (-.3, .9), (-.6, .2), (-.55, -.6))], TI, BLANC if t != BLANC else CREME)]
def cible_(B): return lambda r: ([B.barre(r.p(x, .12, 0), r.p(x * .3, .0, 1.70), (0, 1, 0), .05, .05, PO, 0, True) for x in (-.42, .42)], [B.tube([r.p(0, -.14 - .012 * i, 1.12), r.p(0, .02 - .001 * i, 1.12)], e, TI if 0 else PE, 10, t, True) for i, (e, t) in enumerate(((.46, PAILLE), (.38, BLANC), (.29, AZUR), (.19, TOMATE), (.09, JAUNE)))], [B.tube([r.p(x, -.19, z), r.p(x + .03, -.62, z + .05)], .008, PE, 3, OCRE) for x, z in ((.06, 1.2), (-.10, 1.02), (.02, 1.10))])
def pantin(B, t=TOMATE): return lambda r: (B.boite(r, -.30, .30, -.05, .05, 0, .08, PO, "xXyYZ"), B.boite(r, -.05, .05, -.30, .30, 0, .08, PO, "xXyYZ"), B.tube([r.p(0, 0, .05), r.p(0, 0, .85)], .045, PO, 5), B.tour(r.p(0, 0, .72), [(.10, 0), (.20, .12), (.17, .35), (.21, .55), (.08, .66)], PE, 7, PAILLE), B.tube([r.p(-.48, 0, 1.24), r.p(.48, 0, 1.24)], .06, PE, 5, PAILLE, True), B.tour(r.p(0, 0, 1.38), [(.05, 0), (.12, .08), (.12, .20), (0, .28)], PE, 6, PAILLE), B.boite(r, -.18, .18, -.215, -.19, .84, 1.16, TI, "xXyYZ", t))
def fagots(B, q): return lambda r: [B.tube([r.p(-.42 + q.uniform(-.04, .04), -.16 + (i % 3) * .16 + (i // 3 % 2) * .06, .07 + (i // 3) * .125), r.p(.42 + q.uniform(-.04, .04), -.16 + (i % 3) * .16 + (i // 3 % 2) * .06, .07 + (i // 3) * .125)], .068, PO if i % 3 else PL, 5, 0, True) for i in range(11)]
def paravent(B, t=PECHE): return lambda r: [(B.face(r, P_, TI, (t, CREME, t)[i]), B.face(r, P_[::-1], TI, (t, CREME, t)[i])) for i, P_ in enumerate([[(x0, y0, .05), (x1, y1, .05), (x1, y1, 1.65), (x0, y0, 1.65)] for x0, y0, x1, y1 in ((-.78, .10, -.27, -.10), (-.27, -.10, .27, .10), (.27, .10, .78, -.10))])] + [B.boite(r, x - .02, x + .02, y - .02, y + .02, 0, 1.70, BO, "xXyYZ", BOISC) for x, y in ((-.78, .10), (-.27, -.10), (.27, .10), (.78, -.10))]
def baquet(B): return lambda r: (B.tour(r.p(0, 0, 0), [(.46, 0), (.54, .56), (.49, .56), (.45, .40), (0, .40)], PL, 10), [B.tour(r.p(0, 0, z), [(e, 0), (e + .008, .02), (e, .045)], PE, 10, LAITON) for z, e in ((.10, .478), (.40, .518))], B.tour(r.p(0, 0, .42), [(.455, 0), (.0, .004)], PE, 10, AZUR), [B.tour(r.p(x, y, .42), [(.09, 0), (.07, .05), (0, .07)], PE, 5, BLANC) for x, y in ((.1, .1), (-.15, .05), (.02, -.18), (.22, -.06))], B.face(r, [(-.55, -.18, .57), (-.42, -.18, .57), (-.42, .14, .57), (-.55, .14, .57)], TI, PECHE))
def globe(B): return lambda r: (B.tour(r.p(0, 0, 0), [(.22, 0), (.20, .04), (.03, .08), (.03, .55), (0, .55)], BO, 6, BRUN), B.tour(r.p(0, 0, .56), [(0, 0), (.15, .05), (.215, .20), (.15, .36), (0, .42)], PE, 9, AZUR), B.tour(r.p(0, 0, .74), [(.25, 0), (.25, .03)], PE, 9, LAITON), [B.face(r, [(math.cos(g + a) * .216 * c, math.sin(g + a) * .216 * c, z) for a, c, z in ((-.3, .97, .72), (.25, .97, .70), (.35, .90, .84), (-.1, .84, .90))], PE, t) for g, t in ((.3, FRAIS), (2.2, PAILLE), (4.1, FRAIS))])
def table_plans(B, q): return lambda r: (B.boite(r, -.85, .85, -.50, .50, .72, .80, PL, "xXyYzZ", 0, "x"), [B.boite(r, x - .05, x + .05, y - .05, y + .05, 0, .72, PO, "xXyY") for x in (-.74, .74) for y in (-.40, .40)], B.boite(r, -.62, .50, -.36, .36, .80, .806, PE, "Z", CREME), B.face(r, [(-.5, -.2, .808), (-.1, -.28, .808), (.3, -.1, .808), (.35, .2, .808), (-.05, .28, .808), (-.45, .15, .808)], PE, FRAIS), B.face(r, [(-.2, -.05, .81), (.05, -.08, .81), (.1, .1, .81), (-.15, .12, .81)], PE, PAILLE), [B.tour(r.p(x, y, .81), [(.03, 0), (.018, .03), (.024, .06), (0, .08)], PE, 5, t) for x, y, t in ((-.3, -.1, TOMATE), (-.2, .15, TOMATE), (.15, .02, AZUR), (.22, -.05, AZUR), (0, .2, AZUR))], [B.tube([r.p(.62, -.3 + i * .10, .835), r.p(.80, .1 + i * .10, .835)], .028, PE, 5, CREME, True) for i in range(3)], B.tour(r.p(-.72, .36, .80), [(.04, 0), (.02, .03), (0, .03)], PE, 5, LAITON), bougie(B, r.p(-.72, .36, .83), .12), base27.lum(B, *r.p(-.72, .36, 1.4), .5, 4.5))
def charrette(B, q, t=PAILLE):
    """A cart full of hay with sacks: good cover. 2.6 x 1.5 x 1.6."""
    def f(r):
        for y in (-.62, .62): A = [math.pi * i / 8 for i in range(17)]; B.tube([r.p(.15 + math.cos(g) * .52, y, .55 + math.sin(g) * .52) for g in A], .045, PO, 5); [B.tube([r.p(.15 + math.cos(g) * .5, y, .55 + math.sin(g) * .5), r.p(.15 - math.cos(g) * .5, y, .55 - math.sin(g) * .5)], .022, PL, 4) for g in (0, .79, 1.57, 2.36)]; B.tube([r.p(.15, y - .08, .55), r.p(.15, y + .08, .55)], .085, PO, 5, 0, True)
        B.boite(r, -.95, 1.20, -.50, .50, .62, .70, PL, "xXyYzZ", 0, "x"); [B.boite(r, -.95, 1.20, *sorted((y, y * .92)), .70, 1.12, PL, "xXyYZ", 0, "x") for y in (-.52, .52)]; B.boite(r, 1.14, 1.20, -.5, .5, .70, 1.12, PL, "xXyYZ"); [B.barre(r.p(-.9, y, .62), r.p(-1.28, y * .8, .50), (0, 0, 1), .07, .07, PO, 0, True) for y in (-.40, .40)]
        top = [(-.80, -.44, 1.05), (1.05, -.44, 1.05), (1.05, .44, 1.05), (-.80, .44, 1.05)]; h = [(-.35, -.18, 1.52), (.65, -.20, 1.58), (.62, .20, 1.56), (-.38, .18, 1.50)]; B.face(r, h, TI, OCRE); [B.face(r, [top[i], top[(i + 1) % 4], h[(i + 1) % 4], h[i]], TI, OCRE if i % 2 else PAILLE) for i in range(4)]
    return f
def etal(B, q, t=TOMATE):
    """A market stall under a striped awning. 2.2 x 1.2 x 2.35."""
    def f(r):
        [B.boite(r, x - .04, x + .04, y - .04, y + .04, 0, z, PO, "xXyY") for x in (-1.02, 1.02) for y, z in ((-.50, 2.0), (.50, 2.3))]; B.boite(r, -1.05, 1.05, -.42, .42, .80, .86, PL, "xXyYzZ", 0, "x"); B.boite(r, -1.0, 1.0, -.40, -.36, .12, .80, PL, "xXyYZ", 0, "x"); n = 8
        for i in range(n): x0, x1 = -1.1 + 2.2 * i / n, -1.1 + 2.2 * (i + 1) / n; P_ = [(x0, -.60, 1.98), (x1, -.60, 1.98), (x1, .58, 2.34), (x0, .58, 2.34)]; B.face(r, P_, TI, t if i % 2 else CREME); B.face(r, P_[::-1], TI, t if i % 2 else CREME); B.face(r, [(x0, -.60, 1.98), (x0, -.60, 1.84), ((x0 + x1) / 2, -.60, 1.78), (x1, -.60, 1.84), (x1, -.60, 1.98)], TI, t if i % 2 else CREME)
        for i, c in enumerate((TOMATE, FRAIS, ORANGE, JAUNE)): x = -.76 + i * .50; B.boite(r, x - .21, x + .21, -.30, .22, .86, .98, PL, "xXyYZ"); [B.tour(r.p(x + u, v, .96), [(0, 0), (.055, .025), (.055, .07), (0, .10)], PE, 5, c) for u in (-.12, 0, .12) for v in (-.20, -.06, .08)]
    return f
def mat_banniere(B, t, t2, k):
    """A mast with its long banner, .5 x .5 x 5.2."""
    def f(r):
        B.boite(r, -.24, .24, -.24, .24, 0, .32, PI, "xXyYZ"); B.tube([r.p(0, 0, .3), r.p(0, 0, 5.1)], [.05, .035], PO, 5); B.tour(r.p(0, 0, 5.1), [(.03, 0), (.075, .06), (0, .16)], PE, 5, LAITON); B.barre(r.p(-.62, 0, 4.85), r.p(.62, 0, 4.85), (0, 0, 1), .05, .05, PO, 0, True); w = K.R(r.p(0, -.03, 0), r.x, (0, 0, 1)); base27.banniere(B, w, 0, 2.5, 4.85, 1.1, t, t2, k); w = K.R(r.p(0, .03, 0), (-r.x[0], -r.x[1], 0), (0, 0, 1)); base27.banniere(B, w, 0, 2.5, 4.85, 1.1, t, t2, k)
    return f
def banniere_(B, t, t2, k, z0, z1, w=1.): return lambda r: base27.banniere(B, r, 0, z0, z1, w, t, t2, k)
# ---------- added on 27 Dec: more life in the castle, the chapel, the court
HAUT = {"d_biblio_a": (.30, .66, 1.02, 1.38), "d_etagere_a": (.42, .82, 1.22, 1.62), "d_etagere_b": (.36, .72, 1.08), "d_rayon_a": (.45, .9, 1.35), "d_rack": (.55, 1.05)}
def rempli(B, q, it):
    """Books (or jars below ground) on the shelves of a true piece of furniture."""
    n, x, y, z, a = it[:5]; d = base27.dim(n); r = K.sols(x, y, z, a); w, p = (d[3] - d[0]) / 2 - .10, (d[4] - d[1]) / 2 - .05; cave = z < -1; o = B.couche; B.couche = "meuble"
    for h in HAUT[n]:
        v = -w
        while v < w - .06:
            if cave: B.tour(r.p(v + .06, q.uniform(-.03, .03), h), [(.05, 0), (.056, .12), (.036, .15), (.038, .18), (0, .18)], PE, 5, q.choice((TOMATE, ORANGE, FRAIS, JAUNE, PAILLE))); v += q.uniform(.125, .19); continue
            if q.random() < .2: v += q.uniform(.08, .2); continue
            e = q.uniform(.05, .11); B.boite(r, v, min(v + e, w), -p, p * q.uniform(.5, .9), h, h + q.uniform(.17, .25), PE, "xXyYZ", q.choice((TOMATE, MARINE, AMANDE, CREME, PAILLE, AZUR, TERRE, PECHE, FRAIS, BLANC, JAUNE))); v += e + .006
    B.couche = o
def chaudron(B): return lambda r: ([B.tube([r.p(math.cos(g) * .44, math.sin(g) * .44, 0), r.p(0, 0, 1.55)], .024, PO, 4) for g in (.4, 2.5, 4.6)], B.tube([r.p(0, 0, 1.5), r.p(0, 0, .66)], .010, PE, 4, GRIS), B.tour(r.p(0, 0, .28), [(0, 0), (.20, .03), (.30, .18), (.27, .34), (.32, .38), (.28, .38), (.25, .31)], PE, 8, GRIS), B.tour(r.p(0, 0, .58), [(.265, 0), (0, .006)], PE, 8, ORANGE), [B.tour(r.p(x, y, .58), [(.05, 0), (.03, .03), (0, .035)], PE, 5, t) for x, y, t in ((.1, .06, FRAIS), (-.09, .1, JAUNE), (-.03, -.12, TOMATE))], [B.tube([r.p(math.cos(g) * .30, math.sin(g) * .30, .05), r.p(math.cos(g + 3.1) * .18, math.sin(g + 3.1) * .18, .08)], .05, PO, 5, 0, True) for g in (0, 1.05, 2.1)], B.tour(r.p(0, 0, .08), [(.09, 0), (.14, .06), (0, .20)], LA_, 5))
def sacs_f(B): return lambda r: ([B.tour(r.p(x, y, 0), [(.17, 0), (.235, .10), (.22, .32), (.10, .42), (.14, .50), (0, .47)], TI, 6, t) for x, y, t in ((-.36, .04, PAILLE), (.10, .06, CREME))], B.tour(r.p(.42, -.06, 0), [(.15, 0), (.20, .08), (.19, .30), (.22, .33), (.17, .33)], TI, 6, PAILLE), B.tour(r.p(.42, -.06, .30), [(.18, 0), (.06, .07), (0, .08)], PE, 6, BLANC))
def cuivres(B, w=1.6):
    def f(r):
        B.boite(r, -w / 2, w / 2, 2.02, 2.08, 0, .04, PL, "xXyYZ")
        for i, (e, t) in enumerate(((.17, ORANGE), (.13, LAITON), (.19, TERRE), (.12, ORANGE), (.15, LAITON))): x = -w / 2 + .19 + i * (w - .38) / 4; y = 1.80 - e; B.boite(r, x - .014, x + .014, y + e, 2.04, .045, .06, PE, "xXZ", t); B.tube([r.p(x, y, .02), r.p(x, y, .09)], [e * .86, e], PE, 8, t, True); B.tube([r.p(x, y, .091), r.p(x, y, .094)], e * .82, PE, 8, PAILLE, True)
    return f
def table_pain(B): return lambda r: (B.boite(r, -1.05, 1.05, -.44, .44, .76, .84, PL, "xXyYzZ", 0, "x"), [B.boite(r, x - .05, x + .05, y - .05, y + .05, 0, .76, PO, "xXyY") for x in (-.92, .92) for y in (-.34, .34)], B.boite(r, -.95, .95, -.30, .30, .22, .26, PL, "xXyYZ"), [B.tour(r.p(x, 0, .26), [(.15, 0), (.20, .16), (.18, .16), (0, .12)], PE, 6, t) for x, t in ((-.6, OCRE), (0, PAILLE), (.6, OCRE))], B.boite(r, -.95, -.05, -.34, .34, .842, .847, TI, "Z", TOMATE), [B.tour(r.p(x, y, .847), [(0, 0), (.11, .01), (.13, .06), (.08, .12), (0, .135)], PE, 6, t) for x, y, t in ((-.78, .12, OCRE), (-.50, -.10, PAILLE), (-.22, .14, OCRE))], B.tour(r.p(.22, .02, .84), [(.17, 0), (.175, .10), (0, .10)], PE, 9, JAUNE), B.tour(r.p(.62, .14, .84), [(.07, 0), (.10, .10), (.06, .22), (.075, .28), (0, .24)], PE, 6, AZUR), [B.tour(r.p(x, y, .84), [(0, 0), (.05, .02), (.05, .07), (0, .095)], PE, 5, t) for x, y, t in ((.55, -.2, TOMATE), (.67, -.16, FRAIS), (.61, -.08, JAUNE), (.85, -.1, TOMATE))])
def statue(B, t=BLANC): return lambda r: (B.boite(r, -.25, .25, -.25, .25, 0, .12, PI, "xXyYZ"), B.boite(r, -.20, .20, -.20, .20, .12, .66, PI, "xXyY"), B.boite(r, -.25, .25, -.25, .25, .66, .74, PI, "xXyYzZ"), B.tour(r.p(0, 0, .74), [(.19, 0), (.16, .34), (.125, .66), (.165, .84), (.06, .97), (.055, 1.0), (.095, 1.06), (.098, 1.17), (.05, 1.25), (0, 1.26)], PE, 8, t), [B.tube([r.p(.14 * s_, 0, 1.54), r.p(.13 * s_, -.13, 1.36), r.p(.02 * s_, -.19, 1.46)], .04, PE, 5, t) for s_ in (-1, 1)], B.tube([r.p(0, 0, 2.02), r.p(0, .012, 2.02)], .15, PE, 9, JAUNE, True))
def vitrail_m(B, q, w=1.0, z0=1.25, z1=2.75):
    """A leaded window of colours in a stone arch, on the wall."""
    def f(r):
        o = w / 2; A = [(math.cos(g) * o, z1 - o + math.sin(g) * o) for g in np.linspace(0, math.pi, 9)]; P_ = [(o, z0)] + A + [(-o, z0)]; B.face(r, [(x, y, .02) for x, y in P_], PE, LAITON); [B.tube([r.p(*a, .03), r.p(*b_, .03)], .04, PI, 4) for a, b_ in zip(P_, P_[1:] + P_[:1])]; C = (AZUR, TOMATE, JAUNE, FRAIS, CREME, TURQ, ORANGE)
        for i in range(4):
            for j in range(int((z1 - z0) / .19)):
                x, y = (i - 1.5) * (w - .10) / 4, z0 + .12 + j * .19; e, h = (w - .10) / 8 - .011, .082
                if y > z1 - o and math.hypot(abs(x) + e, y + h - z1 + o) > o - .03: continue
                B.face(r, [(x - e, y - h, .026), (x + e, y - h, .026), (x + e, y + h, .026), (x - e, y + h, .026)], PE, C[(i * 3 + j * 2 + (i * j) % 3) % 7])
    return f
def trone(B): return lambda r: (B.boite(r, -.62, .62, -.60, .52, 0, .12, PI, "xXyYZ"), B.boite(r, -.44, .44, -.36, .44, .12, .54, PO, "xXyYZ"), B.boite(r, -.38, .38, -.34, .30, .54, .62, TI, "xXyYZ", TOMATE), B.boite(r, -.44, .44, .32, .46, .54, 1.95, PO, "xXyYZ"), B.boite(r, -.34, .34, .30, .32, .66, 1.72, TI, "y", TOMATE), [B.boite(r, *sorted((s_ * .44, s_ * .35)), -.36, .32, .54, .84, PO, "xXyYZ") for s_ in (-1, 1)], [B.tour(r.p(x, .39, 1.95), [(.05, 0), (.075, .06), (0, .17)], PE, 5, LAITON) for x in (-.38, .38)], B.boite(r, -.12, .12, .285, .30, 1.30, 1.56, PE, "xXyYzZ", JAUNE), B.tour(r.p(0, .39, 1.95), [(.12, 0), (.13, .10), (.05, .14), (0, .28)], PE, 6, LAITON))
def barriques(B): return lambda r: ([base27.tonneau(B, *r.p(x, 0, 0)[:2], r.p(0, 0, 0)[2]) for x in (-.33, .33)], B.boite(r, -.30, .30, -.26, .26, .90, 1.36, PL, "xXyYZ", 0, "x"), [B.boite(r, x - .03, x + .03, -.275, .275, .90, 1.37, PO, "xXyYZ") for x in (-.24, .24)])
def caisses_b(B, t=TOMATE): return lambda r: ([(B.boite(r, x, x + .62, -.34, .34, z, z + .58, PL, "xXyYZ", 0, "x"), [B.boite(r, x + u, x + u + .06, -.355, .355, z, z + .585, PO, "xXyYZ") for u in (.04, .52)]) for x, z in ((-.64, 0), (.02, 0), (-.34, .58))], B.boite(r, -.20, .14, -.36, .36, 1.166, 1.18, TI, "yYZ", t), B.boite(r, -.20, .14, -.372, -.36, .86, 1.18, TI, "yxX", t))
def seme(s, w, d, h, f, nom, n, libre=.7):
    """Covers strewn where there is room; the ways stay 1 m wide (pose sees to it)."""
    I = np.argwhere(s.F > min(libre, float(s.F.max()) * .9)); k = 0
    for _ in range(140):
        if k >= n or not len(I): break
        i, j = I[s.q.randrange(len(I))]; k += bool(s.pose(float(s.X[i]), float(s.Y[j]), s.q.choice((0, 20, -25, 45, 90, 70)), w, d, h, f, nom=nom))
    return k
# ---------------------------------------------------------------- the castle, room by room
def tour_segs(c, ap): F = base27.facettes(c, ap, 12); return [F[k] for k in F]
def rond(B, c, ap, z, h, g=0): base27.lum(B, c[0], c[1], z + 2.7, 1.25, 7.); return Lieu(B, (c[0] - ap, c[1] - ap, c[0] + ap, c[1] + ap), z, h, tour_segs(c, ap), g)
def casiers_c(B, t=AZUR, t2=JAUNE):
    """Three lockers of the changing rooms, their doors in two colours, a bag on top."""
    def f(r):
        for i in range(3):
            x = -.63 + i * .42; c = (t, t2, t)[i]; B.boite(r, x, x + .42, -.21, .21, .08, 1.80, PE, "xXyYZ", BLANC); B.boite(r, x + .02, x + .40, -.225, -.21, .11, 1.77, PE, "xXyYZz", c)
            for k in range(3): B.boite(r, x + .11, x + .31, -.229, -.225, 1.50 + k * .07, 1.53 + k * .07, PE, "Z" if 0 else "yZ", SOMBRE)
            B.boite(r, x + .33, x + .36, -.245, -.225, .92, 1.04, PE, "xXyZ", LAITON)
        B.boite(r, -.63, .63, -.19, .19, 0, .08, PE, "xXyY", GRIS); B.tube([r.p(-.35, 0, 1.94), r.p(.12, 0, 1.94)], .135, TI, 5, TOMATE, True)
    return f
def lustre_r(B, x, y, z, h, e=.72):
    """A wheel of wood and brass with eight candles, hung from the roof."""
    o = B.couche; B.couche = "meuble"; P_ = [(x + math.cos(g) * e, y + math.sin(g) * e, z) for g in np.linspace(0, 2 * math.pi, 13)]; B.tube(P_, .045, PO, 5); B.tube([(p[0], p[1], z + .05) for p in P_], .02, PE, 4, LAITON)
    for i in range(8): g = i * math.pi / 4; c = (x + math.cos(g) * e, y + math.sin(g) * e, z + .05); B.tour(c, [(.05, 0), (.06, .03), (0, .03)], PE, 5, LAITON); bougie(B, (c[0], c[1], c[2] + .03), .12)
    for g in (.4, 1.97, 3.54, 5.11): B.tube([(x + math.cos(g) * e, y + math.sin(g) * e, z), (x, y, z + .75)], .014, PE, 3, LAITON)
    B.tube([(x, y, z + .75), (x, y, h)], .016, PE, 3, LAITON); [B.boite(K.sols(x, y, z, g), -e, e, -.03, .03, -.03, .03, PO, "xXyYzZ") for g in (0, 90)]; B.couche = o; base27.lum(B, x, y, z - .15, 1.3, 8.)
def comble(s, nom):
    """What is still bare after the list of the room: covers and things of its trade, by calculation, until about half the floor is taken (the ways stay 1 m wide: pose sees to it)."""
    B, q = s.B, s.q; S = "stade" in D.NOM; C = lambda k: (TOMATE, AZUR, JAUNE, FRAIS)[(k + int(abs(s.x0 + s.z))) % 4]; A = (s.x1 - s.x0) * (s.y1 - s.y0); rond_ = len(s.segs) > 4
    if nom in ("cour", "ecuries", "caveau"): return
    if S: L = [(1.26, .46, 2.08, casiers_c(B, (AZUR, TOMATE)[k % 2]), "casiers") for k in range(4 if nom == "vestiaires" else 2 if nom in ("club", "stade") else 0)] + [(1.5, .44, .78, banc_c(B, C(1)), "banc"), (1.1, .36, .45, sacs_sport(B, q), "sacs"), (1.12, .38, .68, poubelles(B), "poubelles"), (.42, .42, 1.1, plante_p(B, q), "plante")]
    else: L = [(1.3, .62, 1.38, barriques(B), "barriques"), (1.32, .76, 1.18, caisses_b(B, C(0)), "caisses"), (1.32, .76, 1.18, caisses_b(B, C(3)), "caisses"), (1.1, .5, .62, fagots(B, q), "fagots"), (.76, .52, .56, valises(B, q), "malles"), (.42, .42, 1.1, plante_p(B, q, pot=C(2)), "plante"), (1.2, .56, .52, sacs_f(B), "sacs")]
    if s.nu() > .55: s.sol_tapis(2.6, 1.7, runner(B, 2.6, 1.7, C(1), CREME, C(2))) or s.sol_tapis(1.6, 1.1, runner(B, 1.6, 1.1, C(1), CREME, C(2)))
    ch = not S and __import__("re").search("chambre|dortoir|plans|chapelle", nom)
    if ch: L = [(1.94, .5, .9, lambda r: base27.banc(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 1.8), "banc")] + [l for l in L if l[4] in ("malles", "plante")] + [(.5, .5, 1., globe(B), "globe"), (.95, .55, .62, valises(B, q), "malles")]
    n = 0; lim = 3 if rond_ else max(3, min(9, int(A / 9)))
    for w, d, h, f, m in L:
        if n >= lim or s.nu() < .52: break
        n += bool(s.mur(w, d, h, f, m, devant=.2))
    if s.nu() > .55 and not rond_:
        if S:
            if nom in ("club", "stade", "buvette"): s.centre(1.55, 1.78, .8, chaises_autour(B, q, C(0)), "table", n=2)
            if nom == "vestiaires": s.centre(1.5, .44, .78, banc_c(B, C(0)), "banc", n=4)
            if nom == "buvette": seme(s, .64, .64, 1.1, mange_debout(B, q), "mange-debout", 2)
        elif ch: s.centre(1.55, 1.78, .8, chaises_autour(B, q, C(1)), "table") if nom.startswith("chambre") else None
        elif nom.startswith("cuisine"): seme(s, 1.2, .56, .52, sacs_f(B), "sacs", 2)
        elif A > 25: seme(s, 1.3, .62, 1.38, barriques(B), "barriques", 1 + int(A > 60)); seme(s, 1.32, .76, 1.18, caisses_b(B, C(2)), "caisses", 1 + int(A > 60))
def note_(s, nom):
    try: comble(s, nom)
    except Exception as e: K.ERR.append(f"comble {nom} {e}")
    _note_(s, nom)
def _note_(s, nom): BIL.append((nom, round((s.x1 - s.x0) * (s.y1 - s.y0), 1), 1., round(s.nu(), 2), s.n, len(s.acc), s.refus, round(s.x0, 1), round(s.y0, 1), round(s.z, 1)))
def chateau_logis(B):
    F0, ZC = .10, 5.; s = Lieu(B, (-8.4, 7.8, 6.4, 16.3), F0, 4.6); q = s.q                          # the great hall
    s.sol_tapis(10.6, 1.35, runner(B, 10.6, 1.35, TOMATE, JAUNE, JAUNE), 0, -.6, 13.0); s.centre(4.2, 2.05, .86, banquet(B, q, 4.2), "banquet", n=2, a=0, loin=True); s.centre(3.0, 2.05, .86, banquet(B, q, 3.0), "banquet", n=1, a=90, loin=True)
    s.mur(.66, .54, 2.0, armure(B, TOMATE), "armure", n=2, devant=.2, tri="milieu"); s.mur(.66, .54, 2.0, armure(B, AZUR, LAITON), "armure", n=2, devant=.2); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=4, devant=0); s.sol_tapis(1.5, 1.9, peau(B, CREME), 0, 2.6, 15.0); s.mur(1.0, .55, .62, fagots(B, q), "fagots", devant=0)
    for k, (t, t2) in enumerate(((TOMATE, JAUNE), (AZUR, JAUNE), (FRAIS, CREME), (TOMATE, CREME))): s.accroche(2.0, 2.45, 4.75, tenture(B, 2.0, 2.3, 2.45, t, t2, k % 3), .06, "tenture", n=1)
    s.accroche(1.05, 1.45, 2.4, panoplie(B, AZUR), .12, "panoplie", n=2); s.accroche(1.05, 1.45, 2.4, panoplie(B, TOMATE), .12, "panoplie", n=2); [s.accroche(.9, 5.0, 7.2, banniere_(B, t, CREME, k, 5.0, 7.2, .9), .07, "banniere", n=1) for k, t in enumerate((TOMATE, AZUR, JAUNE, FRAIS))]; base27.lum(B, -5., 13., 3.2, 1.2, 9.); base27.lum(B, 3.5, 11., 3.2, 1.2, 9.); s.mur(1.26, 1.14, 2.2, trone(B), "trone", devant=.9, tri="milieu"); s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); s.centre(2.4, 2.05, .86, banquet(B, q, 2.4), "banquet", n=2, loin=True); [lustre_r(B, x, 11.9, 3.55, 4.7) for x in (-5.6, -1., 3.6)]; note_(s, "grande salle")
    s = Lieu(B, (-8.4, 14.3, 6.4, 16.3), ZC, 2.6); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", n=2, devant=0); s.mur(1.6, .42, .5, lambda r: base27.banc(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 1.5, .36), "banc", n=2, bute=False); s.mur(1.7, .44, 1.75, rack_epees(B, q), "epees", n=1); s.sol_tapis(8., .8, runner(B, 8., .8, AZUR, CREME, JAUNE), 0); s.accroche(1.05, 1.45, 2.4, panoplie(B, FRAIS), .12, "panoplie", n=2); note_(s, "tribune")
    s = Lieu(B, (7., 7.8, 14.8, 16.3), F0, 4.4); q = s.q                                              # the kitchen
    s.centre(2.6, 1.05, .95, lambda r: (base27.grande_table(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 2.5, .95),), "table", a=0) if 0 else None
    def billot(r): B.boite(r, -1.1, 1.1, -.45, .45, .78, .90, PL, "xXyYzZ", 0, "x"); [B.boite(r, x - .06, x + .06, y - .06, y + .06, 0, .78, PO, "xXyY") for x in (-.98, .98) for y in (-.34, .34)]; B.boite(r, -1.0, 1.0, -.38, .38, .24, .28, PL, "xXyYZ"); [B.tour(r.p(x, y, .28), [(.12, 0), (.16, .14), (.14, .14), (0, .10)], PE, 6, OCRE) for x, y in ((-.7, 0), (.2, .05))]; B.boite(r, -.85, -.35, -.22, .18, .90, .93, PL, "xXyYZ"); B.boite(r, -.72, -.44, -.02, .03, .93, .935, PE, "xXyYZ", GRIS); [B.tour(r.p(x, y, .90), [(0, 0), (.06, .02), (.06, .08), (0, .11)], PE, 5, t) for x, y, t in ((-.1, .1, TOMATE), (.05, .02, TOMATE), (-.02, -.12, FRAIS), (.15, -.15, ORANGE))]; B.tour(r.p(.55, .05, .90), [(.10, 0), (.17, .10), (.16, .10), (0, .05)], TU, 7); [B.tour(r.p(.85, y, .90), [(0, 0), (.09, .01), (.10, .06), (0, .10)], PE, 5, OCRE) for y in (-.18, .10)]
    s.centre(2.2, .95, .95, billot, "billot"); s.mur(1.62, .44, 1.9, provisions(B, q), "provisions", n=2); s.accroche(1.8, 1.6, 2.42, jambons(B, q), .30, "jambons", n=3, marge=.02); s.mur(1.0, .55, .62, fagots(B, q), "fagots", devant=0); s.mur(.95, .95, .6, lambda r: (B.tour(r.p(0, 0, 0), [(.26, 0), (.36, .20), (.33, .20), (0, .12)], PE, 7, OCRE), [B.tour(r.p(math.cos(g) * .17, math.sin(g) * .17, .14), [(0, 0), (.08, .03), (.085, .10), (0, .15)], PE, 5, t) for g, t in ((0, FRAIS), (1.3, ORANGE), (2.6, FRAIS), (3.9, TOMATE), (5.1, FRAIS))]), "panier", n=1, devant=0)
    s.sol_tapis(1.5, 1., runner(B, 1.5, 1., AZUR, CREME, TOMATE)); s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "cadres"); base27.lum(B, 10.8, 12., 2.8, 1.1, 8.); s.centre(2.1, .9, .9, table_pain(B), "table"); s.mur(1.0, 1.0, 1.58, chaudron(B), "chaudron", devant=.3); s.mur(1.2, .56, .52, sacs_f(B), "sacs", n=2, devant=.1); s.accroche(1.6, 1.40, 2.10, cuivres(B), .10, "cuivres", n=2, marge=.02); s.sol_tapis(3.2, 1.5, runner(B, 3.2, 1.5, TOMATE, CREME, JAUNE)); s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); note_(s, "cuisine du chateau")
    s = Lieu(B, (7., 7.8, 14.8, 16.3), ZC, 4.0); q = s.q                                              # the chamber
    s.mur(1.94, 2.28, 2.44, baldaquin(B, AZUR), "baldaquin", devant=.5, tri="milieu"); s.sol_tapis(1.5, 1.9, peau(B, CREME)); s.mur(1.10, 1.10, .62, baquet(B), "baquet", devant=.3); s.mur(1.62, .30, 1.7, paravent(B), "paravent", devant=.4); s.mur(.5, .5, 1.0, globe(B), "globe", devant=.1); s.mur(.66, .54, 2.0, armure(B, AZUR), "armure", devant=.2); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=2, devant=0); s.meuble("d_malle", devant=.3); s.meuble("d_fauteuil_c", nb=2, devant=.4); s.meuble("d_miroir", devant=.4); s.centre(1.3, 1.3, .8, chaises_autour(B, q, AZUR, 1.2), "table") if 0 else None; s.meuble("d_banc", devant=.3); s.meuble("d_console", devant=.3)
    s.accroche(2.0, 1.25, 3.2, tenture(B, 2.0, 1.95, 1.25, TOMATE, JAUNE, 1), .06, "tenture"); s.accroche(1.6, 1.25, 3.0, tenture(B, 1.6, 1.75, 1.25, AZUR, CREME, 0), .06, "tenture"); s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "cadres", n=1); s.sol_tapis(2.4, 1.6, runner(B, 2.4, 1.6, TOMATE, CREME, JAUNE)); base27.lum(B, 11., 10., 7.9, 1.1, 8.); s.centre(1.55, 1.78, .8, chaises_autour(B, q, AZUR), "table"); s.sol_tapis(3.4, 2.2, runner(B, 3.4, 2.2, AZUR, CREME, JAUNE)); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", n=2, devant=0); s.accroche(.9, 1.3, 2.9, banniere_(B, FRAIS, CREME, 1, 1.3, 2.9, .9), .07, "banniere", n=2); note_(s, "chambre du chateau")
    zb = -3.9                                                                                          # below: cellar, gaoler, cells, corridor
    s = Lieu(B, (4.4, 10.72, 9.4, 16.3), zb, 3.3); q = s.q; s.mur(2.2, 1.10, 1.45, tonneaux(B, 3), "tonneaux", n=1, devant=.6); s.mur(1.5, 1.10, 1.45, tonneaux(B, 2), "tonneaux", n=1, devant=.4); s.mur(1.52, .40, 1.6, bouteilles(B, q), "bouteilles", n=3, devant=.5); s.mur(1.62, .44, 1.9, provisions(B, q), "provisions", n=1); s.accroche(1.8, 1.6, 2.42, jambons(B, q), .30, "jambons", n=2, marge=.02); s.centre(.62, .62, .9, lambda r: (base27.tonneau(B, *r.p(0, 0, 0)[:2], s.z), [bougie(B, r.p(x, y, .885)) for x, y in ((.1, .05), (-.08, .08))], base27.lum(B, *r.p(0, 0, 1.6), .7, 5.)), "tonneau", bute=False) if 0 else None; base27.lum(B, 7., 13.4, -1.5, 1.2, 7.); s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); s.sol_tapis(2.2, 1.2, runner(B, 2.2, 1.2, TOMATE, CREME, JAUNE)); note_(s, "cave a tonneaux")
    s = Lieu(B, (9.72, 10.72, 13.7, 16.3), zb, 3.3); q = s.q; s.mur(1.7, .44, 1.75, rack_epees(B, q), "epees", n=1); s.meuble("d_coffre_outils", devant=.2); s.sol_tapis(1.8, 1.2, runner(B, 1.8, 1.2, TOMATE, CREME, JAUNE)); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", devant=0); s.accroche(1.05, 1.45, 2.4, panoplie(B, TOMATE), .12, "panoplie"); s.accroche(1.12, .76, 1.99, patere(B, q), .22, "pateres"); base27.lum(B, 11.6, 13., -1.6, 1., 6.); note_(s, "geolier")
    s = Lieu(B, (4.4, 7.75, 18.2, 10.4), zb, 3.3); q = s.q; [s.accroche(.9, 1.3, 2.9, banniere_(B, t, CREME, k, 1.3, 2.9, .9), .07, "banniere", n=1) for k, t in enumerate((AZUR, TOMATE, FRAIS))]; s.mur(.62, .62, .9, lambda r: base27.tonneau(B, *r.p(0, 0, 0)[:2], s.z), "tonneau", n=3, bute=False, devant=0); s.mur(.8, .5, .6, lambda r: base27.coffre_bois(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0]))), "coffre", n=1, bute=False, devant=.3); s.sol_tapis(8., .9, runner(B, 8., .9, OCRE, CREME, TOMATE), 0); base27.lum(B, 8., 9., -1.5, .9, 7.); base27.lum(B, 15.5, 9., -1.5, .9, 7.); note_(s, "couloir des cachots")
    for i, (a, c) in enumerate(((4.4, 7.7), (7.9, 11.2), (11.4, 14.7), (14.9, 18.2))):
        s = Lieu(B, (a, 4.3, c, 7.6), zb, 3.3, g=i); q = s.q; s.mur(1.04, .6, .46, lambda r: base27.foin(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0]))), "foin", n=2, bute=False, devant=.1); s.mur(.4, .4, .4, lambda r: B.tour(r.p(0, 0, 0), [(.12, 0), (.16, .28), (.14, .28), (0, .05)], PL, 7), "seau", devant=0); s.sol_tapis(1.2, .8, runner(B, 1.2, .8, (AZUR, TOMATE, FRAIS, OCRE)[i], CREME, JAUNE)); s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 1), .03, "dessin") if i % 2 else None; note_(s, "cachot")
def chateau_ouest(B):
    c = (-19.7, 17.2); G = {}
    s = rond(B, c, 3.28, .10, 4.3, 0); q = s.q; s.mur(1.7, .44, 1.75, rack_epees(B, q), "epees", n=2, devant=.4); s.mur(.66, .54, 2.0, armure(B, TOMATE), "armure", n=2, devant=.2); s.mur(.95, .5, 1.72, cible_(B), "cible", devant=.4); s.accroche(1.05, 1.45, 2.4, panoplie(B, AZUR), .12, "panoplie", n=3); s.sol_tapis(2.6, 2.0, runner(B, 2.6, 2.0, TOMATE, CREME, JAUNE)); s.centre(1.0, .32, 1.7, pantin(B), "pantin"); [s.accroche(.8, 2.6, 4.1, banniere_(B, t, CREME, k, 2.6, 4.1, .8), .07, "banniere") for k, t in enumerate((AZUR, TOMATE, JAUNE))]; note_(s, "armurerie")
    s = rond(B, c, 3.28, 5.0, 4.3, 1); s.sol_tapis(2.4, 2.0, runner(B, 2.4, 2.0, AZUR, CREME, TOMATE)); s.mur(1.12, .3, 1.2, lambda r: None, "x") if 0 else None; s.accroche(1.12, .76, 1.99, patere(B, q), .22, "pateres"); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=2, devant=0); s.mur(.76, .52, .56, valises(B, q), "malles", devant=.1); s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "cadres"); s.accroche(1.4, 1.2, 2.9, tenture(B, 1.4, 1.7, 1.2, FRAIS, JAUNE, 2), .06, "tenture"); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", devant=0); s.mur(1.7, .44, 1.75, rack_epees(B, q), "epees", devant=.3); s.mur(.66, .54, 2.0, armure(B, FRAIS), "armure", devant=.2); s.accroche(1.05, 1.45, 2.4, panoplie(B, JAUNE), .12, "panoplie"); note_(s, "dortoir de la garde")
    s = rond(B, c, 3.28, 10.0, 4.3, 2); s.centre(1.7, 1.0, .85, table_plans(B, q), "table des plans"); s.mur(.5, .5, 1.0, globe(B), "globe", devant=.1); s.meuble("d_biblio_a", nb=2, devant=.3); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=2, devant=0); s.accroche(1.4, 1.2, 2.9, tenture(B, 1.4, 1.7, 1.2, TOMATE, JAUNE, 0), .06, "tenture", n=2); s.meuble("d_fauteuil_c", devant=.3); s.accroche(.92, 1.36, 1.86, etagere_m(B, q), .21, "etagere", n=2); note_(s, "salle des plans")
    s = rond(B, c, 3.28, 15.0, 4.3, 3); s.mur(1.7, .44, 1.75, rack_epees(B, q), "epees", devant=.4); s.mur(.95, .5, 1.72, cible_(B), "cible", devant=.3); s.sol_tapis(2.2, 1.8, runner(B, 2.2, 1.8, FRAIS, CREME, JAUNE)); s.mur(1.24, .56, 1.12, cartons(B, q, 3), "caisses", devant=.1) if 0 else None; s.accroche(1.05, 1.45, 2.4, panoplie(B, JAUNE), .12, "panoplie", n=2); [s.accroche(.8, 2.6, 4.1, banniere_(B, t, CREME, k, 2.6, 4.1, .8), .07, "banniere") for k, t in enumerate((TOMATE, AZUR))]; s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); s.mur(1.32, .76, 1.18, caisses_b(B, AZUR), "caisses", devant=.2); note_(s, "guet")
    s = Lieu(B, (-18.3, -6.5, -11.7, 5.0), .10, 5.); s.sol_tapis(6.6, 1.0, runner(B, 6.6, 1.0, TOMATE, JAUNE, JAUNE), 90, -15., -2.2); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=6, devant=0); s.mur(.42, .42, 1.1, plante_p(B, s.q, pot=BLANC), "fleurs", n=4, devant=0); [s.accroche(1.5, 1.6, 3.9, tenture(B, 1.5, 2.3, 1.6, t, JAUNE, k), .06, "tenture") for t, k in ((AZUR, 0), (TOMATE, 1))]; base27.lum(B, -15., 1.5, 3.6, 1.1, 8.); s.mur(.54, .54, 2.0, statue(B), "statue", n=4, devant=.2); s.accroche(1.0, 1.25, 2.75, vitrail_m(B, s.q), .05, "vitrail", n=4); note_(s, "chapelle du chateau")
def chateau_sud(B):
    for i, x in enumerate((2.2, -4.3)):
        s = Lieu(B, (x, -19.8, x + 2.1, -16.2), .10, 3.8, g=i); s.sol_tapis(1.6, 1.0, runner(B, 1.6, 1., (AZUR, TOMATE)[i], CREME, JAUNE)); s.accroche(1.05, 1.45, 2.4, panoplie(B, (TOMATE, AZUR)[i]), .12, "panoplie", n=1); s.accroche(1.12, .76, 1.99, patere(B, s.q), .22, "pateres"); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", devant=0); s.mur(1.0, .36, .46, lambda r: base27.banc(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 1.0), "banc", bute=False, devant=.3); note_(s, "corps de garde")
    s = Lieu(B, (-4.3, -19.8, 4.3, -16.2), 5.0, 3.); s.mur(1.7, .44, 1.75, rack_epees(B, s.q), "epees", n=2); s.mur(.95, .5, 1.72, cible_(B), "cible", devant=.4); s.mur(1.04, .6, .46, lambda r: base27.foin(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0]))), "foin", n=2, bute=False, devant=.1); s.mur(.66, .54, 2., armure(B, AZUR), "armure", n=1, devant=.2); s.sol_tapis(2.4, 1.3, runner(B, 2.4, 1.3, TOMATE, CREME, JAUNE)); s.accroche(1.05, 1.45, 2.4, panoplie(B, FRAIS), .12, "panoplie", n=2); note_(s, "salle de la herse")
    for x, y, zs in ((19.7, -17.2, (.10, 5.)), (-19.7, -17.2, (.10, 5.))):
        for k, z in enumerate(zs):
            s = rond(B, (x, y), 2.6, z, 4., k); s.accroche(1.05, 1.45, 2.4, panoplie(B, (AZUR, TOMATE)[k]), .12, "panoplie", n=2); s.mur(1.1, .5, .62, fagots(B, s.q), "fagots", devant=0); s.mur(.76, .52, .56, valises(B, s.q), "malles", devant=.1); s.sol_tapis(1.7, 1.3, runner(B, 1.7, 1.3, (TOMATE, AZUR)[k], CREME, JAUNE)); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", devant=0); s.mur(1.7, .44, 1.75, rack_epees(B, s.q), "epees", devant=.4) if x > 0 else None; s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); s.mur(1.32, .76, 1.18, caisses_b(B, (JAUNE, AZUR, TOMATE)[k % 3]), "caisses", devant=.2); s.accroche(.8, 2.0, 3.3, banniere_(B, (TOMATE, AZUR, FRAIS)[k % 3], CREME, k % 3, 2.0, 3.3, .8), .07, "banniere", n=2); s.sol_tapis(1.6, 1.2, runner(B, 1.6, 1.2, (AZUR, TOMATE, OCRE)[k % 3], CREME, JAUNE)); note_(s, "tour d'angle")
    s = Lieu(B, (-15., -16.3, -6.4, -12.2), .02, 2.6); s.mur(1.04, .6, .92, lambda r: base27.foin(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 2), "foin", n=4, bute=False, devant=.1); s.accroche(1.05, 1.45, 2.4, panoplie(B, JAUNE), .12, "panoplie", n=1); s.mur(.95, .95, .5, lambda r: base27.tonneau(B, *r.p(0, 0, 0)[:2], s.z), "tonneau", n=2, bute=False, devant=0) if 0 else None; note_(s, "ecuries")
def chateau_est(B):
    for k, (z, h) in enumerate(((-3.86, 3.4), (.10, 4.), (5., 4.))):
        s = rond(B, (19.7, 17.2), 2.6, z, h, k); s.accroche(1.05, 1.45, 2.4, panoplie(B, (FRAIS, TOMATE, AZUR)[k]), .12, "panoplie", n=2); s.mur(.62, .62, .9, lambda r: base27.tonneau(B, *r.p(0, 0, 0)[:2], s.z), "tonneau", n=2, bute=False, devant=0); s.mur(1.1, .5, .62, fagots(B, s.q), "fagots", devant=0); s.mur(1.3, .62, 1.38, barriques(B), "barriques", devant=.2); s.mur(1.32, .76, 1.18, caisses_b(B, (JAUNE, AZUR, TOMATE)[k % 3]), "caisses", devant=.2); s.accroche(.8, 2.0, 3.3, banniere_(B, (TOMATE, AZUR, FRAIS)[k % 3], CREME, k % 3, 2.0, 3.3, .8), .07, "banniere", n=2); s.sol_tapis(1.6, 1.2, runner(B, 1.6, 1.2, (AZUR, TOMATE, OCRE)[k % 3], CREME, JAUNE)); note_(s, "tour d'angle")
def chateau_cour(B):
    s = Lieu(B, (-9.5, -10., 13., 5.), .02, 3.); q = s.q; D_ = [(-1., 7.5), (9.6, 7.5), (-11.4, 2.8), (0, -16)]
    for f, w, d, h, nom, L in ((charrette(B, q), 2.6, 1.55, 1.6, "charrette", ((-6., -3.5, 25), (9.5, -6., -70), (4.6, 2.4, 80))), (etal(B, q, TOMATE), 2.2, 1.25, 2.35, "etal", ((6.3, -8.6, 180), (6., -7.4, 180))), (etal(B, q, AZUR), 2.2, 1.25, 2.35, "etal", ((-6.2, -8.6, 180), (-7.4, 3.4, 90))), (pantin(B, TOMATE), 1., .62, 1.7, "pantin", ((11.2, 1.8, -90), (11.2, 0., -90))), (pantin(B, AZUR), 1., .62, 1.7, "pantin", ((11.2, -.6, -90), (11.2, -2.2, -90))), (cible_(B), .98, .66, 1.72, "cible", ((-8.6, .6, 90), (-8.6, -1., 90)))):
        for x, y, a in L:
            if s.pose(x, y, a, w, d, h, f, nom=nom) and nom != "charrette": break
    for x, y, a in ((3.6, -4.4, 10), (-3.6, .8, -20), (7.4, -2.6, 40), (-8.2, -6.4, 0)): s.pose(x, y, a, 1.12, .62, .92, lambda r: base27.foin(B, *r.p(0, 0, 0)[:2], s.z, a, 2), bute=False, nom="foin")
    for i, (x, y) in enumerate(((-2.4, 5.0), (.6, 5.0), (-2.2, -6.), (1.9, -6.), (-9.2, 4.6), (12.6, 4.8))): s.pose(x, y, 0, .5, .5, 5.1, mat_banniere(B, (TOMATE, AZUR, JAUNE, FRAIS)[i % 4], (JAUNE, CREME, TOMATE, CREME)[i % 4], i % 3), nom="mat")
    for x, y in ((3.2, 4.4), (-3.6, 4.4), (12.2, 4.2), (-8.8, 4.4)): s.pose(x, y, 0, .5, .5, 1.1, plante_p(B, q, 1.1, TOMATE), nom="fleurs")
    seme(s, 1.3, .62, 1.38, barriques(B), "barriques", 5); seme(s, 1.32, .76, 1.18, caisses_b(B, TOMATE), "caisses", 3); seme(s, 1.32, .76, 1.18, caisses_b(B, AZUR), "caisses", 3); seme(s, 2.6, 1.55, 1.6, charrette(B, q), "charrette", 1); seme(s, 1.12, .62, .92, lambda r: base27.foin(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 2), "foin", 4)
    note_(s, "cour")
# ---------------------------------------------------------------- stadium, churchyard
def maillots(B, q, n=4):
    """Shirts of the team on their hooks with the number. n * .52 wide, 1.05 to 1.75."""
    def f(r):
        t, t2 = q.choice(((AZUR, BLANC), (TOMATE, BLANC), (JAUNE, MARINE))); B.boite(r, -n * .26, n * .26, 1.76, 1.82, 0, .03, BO, "xXyYZ", BOISC)
        for i in range(n): x = (i - (n - 1) / 2) * .52; P_ = [(-.13, 1.08), (.13, 1.08), (.14, 1.50), (.235, 1.42), (.265, 1.56), (.12, 1.72), (-.12, 1.72), (-.265, 1.56), (-.235, 1.42), (-.14, 1.50)]; B.face(r, [(x + u, v, .05) for u, v in ((-.14, 1.08), (.14, 1.08), (.14, 1.72), (-.14, 1.72))], TI, t); [B.face(r, [(x + s_ * u, v, .05) for u, v in ((.14, 1.50), (.235, 1.42), (.265, 1.56), (.14, 1.70))][::s_], TI, t2) for s_ in (1, -1)]; B.face(r, [(x - .05, 1.68, .053), (x + .05, 1.68, .053), (x + .06, 1.72, .053), (x - .06, 1.72, .053)], TI, t2); B.face(r, [(x - .035, 1.28, .053), (x + .035, 1.28, .053), (x + .035, 1.52, .053), (x - .035, 1.52, .053)], TI, t2)
    return f
def tactique(B): return lambda r: (B.boite(r, -.62, .62, 1.10, 1.92, 0, .03, PE, "xXyYZ", BLANC), B.boite(r, -.56, .56, 1.16, 1.86, .03, .032, PE, "Z", FRAIS), [B.boite(r, *q, .032, .034, PE, "Z", BLANC) for q in ((-.004, .004, 1.18, 1.84), (-.54, -.40, 1.38, 1.39), (-.54, -.40, 1.63, 1.64), (.40, .54, 1.38, 1.39), (.40, .54, 1.63, 1.64), (-.54, .54, 1.17, 1.18), (-.54, .54, 1.84, 1.85))], [B.face(r, [(x + math.cos(g) * .026, y + math.sin(g) * .026, .036) for g in np.linspace(0, 5.2, 6)], PE, t) for x, y, t in ((-.45, 1.51, JAUNE), (-.3, 1.3, TOMATE), (-.3, 1.7, TOMATE), (-.15, 1.5, TOMATE), (.1, 1.35, TOMATE), (.12, 1.66, TOMATE), (.3, 1.5, AZUR), (.22, 1.28, AZUR), (.2, 1.75, AZUR), (-.05, 1.6, AZUR))])
def ballons(B, q): return lambda r: ([B.boite(r, x - .02, x + .02, y - .02, y + .02, 0, .62, PE, "xXyYZ", AZUR) for x in (-.48, .48) for y in (-.22, .22)], [B.boite(r, -.5, .5, y - .012, y + .012, z, z + .03, PE, "xXyYZ", AZUR) for y in (-.22, .22) for z in (.12, .58)], B.boite(r, -.48, .48, -.2, .2, .10, .13, PE, "Z", AZUR), [B.tour(r.p(x, y, z), [(0, 0), (.08, .03), (.108, .108), (.08, .19), (0, .216)], PE, 6, t) for x, y, z, t in ((-.35, -.1, .13, BLANC), (-.12, .08, .13, JAUNE), (.12, -.09, .13, BLANC), (.35, .08, .13, TOMATE), (-.24, .04, .32, BLANC), (.02, -.02, .32, AZUR), (.26, .02, .32, BLANC))])
def sacs_sport(B, q): return lambda r: [(B.tube([r.p(x - .22, y, .15), r.p(x + .22, y, .15)], .145, TI, 5, t, True), B.tube([r.p(x - .10, y - .1, .27), r.p(x, y - .02, .40), r.p(x + .10, y - .1, .27)], .012, PE, 4, BLANC)) for x, y, t in ((-.30, .02, TOMATE), (.28, -.02, AZUR))]
def fanions(B, w=2.6, z=2.35): return lambda r: (B.tube([r.p(-w / 2, z, .05), r.p(0, z - .12, .05), r.p(w / 2, z, .05)], .006, PE, 3, BLANC), [B.face(r, [(x - .09, z - .12 * (1 - abs(2 * x / w)), .052), (x, z - .24 - .12 * (1 - abs(2 * x / w)), .052), (x + .09, z - .12 * (1 - abs(2 * x / w)), .052)], TI, (TOMATE, JAUNE, AZUR, FRAIS, BLANC)[i % 5]) for i, x in enumerate(np.arange(-w / 2 + .15, w / 2 - .1, .24))])
def mange_debout(B, q, t=TOMATE): return lambda r: (B.tour(r.p(0, 0, 0), [(.22, 0), (.20, .03), (.03, .05), (.03, 1.02), (.30, 1.03), (.31, 1.06), (0, 1.06)], PE, 8, t), [B.tour(r.p(x, y, 1.06), [(.032, 0), (.040, .13), (.036, .13), (0, .10)], PE, 5, c) for x, y, c in ((.12, .05, JAUNE), (-.08, .12, JAUNE), (-.05, -.13, TOMATE))], B.boite(r, -.02, .16, -.17, -.05, 1.06, 1.09, PE, "xXyYZ", BLANC))
def stade_sud(B):
    Z = .10
    for i, x in enumerate((-12.4, -4., 1.6, 8.2)): pass
    for i, (x0, x1, nom) in enumerate(((-23.8, -17.5, "buvette"), (-17.4, -12.5, "sanitaires"), (-12.4, 12.4, "vestiaires"), (12.5, 17.4, "stade"), (17.5, 23.8, "club"))):
        s = Lieu(B, (x0, -38.6, x1, -33.2), Z, 2.8, g=i); q = s.q
        if nom == "buvette": s.centre(.64, .64, 1.1, mange_debout(B, q), "mange-debout", n=3); s.accroche(2.4, 2.0, 2.40, fanions(B, 2.4, 2.38), .07, "fanions", n=3); s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "affiches", n=2); s.mur(1.12, .38, .68, poubelles(B), "poubelles", devant=.1); s.meuble("d_tabouret_c", nb=3, devant=.1); s.sol_tapis(2.6, 1.4, runner(B, 2.6, 1.4, AZUR, CREME, JAUNE)); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", n=2, devant=0)
        elif nom == "sanitaires": s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "affiches"); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", devant=0); s.accroche(.3, .60, 1.54, extincteur(B), .2, "extincteur"); s.sol_tapis(2.6, .9, runner(B, 2.6, .9, AZUR, BLANC, JAUNE)); s.mur(1.12, .38, .68, poubelles(B), "poubelles", devant=.1); s.mur(1.1, .36, .45, sacs_sport(B, q), "sacs", devant=.1); s.accroche(1.06, 1.05, 1.84, maillots(B, q, 2), .08, "maillots")
        elif nom == "vestiaires": [s.mur(1.26, .46, 2.08, casiers_c(B, u, w_), "casiers", n=2, devant=.4) for u, w_ in ((AZUR, JAUNE), (TOMATE, CREME), (FRAIS, JAUNE), (AZUR, CREME))]; s.accroche(2.1, 1.05, 1.84, maillots(B, q, 4), .08, "maillots", n=5); s.accroche(1.06, 1.05, 1.84, maillots(B, q, 2), .08, "maillots", n=4); s.accroche(1.26, 1.08, 1.94, tactique(B), .04, "tactique", n=2); s.mur(1.04, .5, .66, ballons(B, q), "ballons", n=2); s.mur(1.1, .36, .45, sacs_sport(B, q), "sacs", n=5, devant=.1); s.mur(1.5, .44, .78, banc_c(B, TURQ), "banc", n=3); [s.sol_tapis(a, 1.1, runner(B, a, 1.1, t, BLANC, JAUNE), 0, x, y) for x, a, t in ((-9.2, 3.4, AZUR), (-5., 2.6, AZUR), (3.6, 2.6, TOMATE), (8.4, 3.4, TOMATE)) for y in (-37., -36.2)]; [s.sol_tapis(6., .9, runner(B, 6., .9, FRAIS, BLANC, JAUNE), 0, x, -34.2) for x in (-7., 7.)]; s.accroche(.3, .60, 1.54, extincteur(B), .2, "extincteur", n=2); s.accroche(2.4, 2.0, 2.40, fanions(B, 2.4, 2.38), .07, "fanions", n=3); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", n=2, devant=0); s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "affiches", n=2)
        else: s.mur(1.04, .5, .66, ballons(B, q), "ballons"); s.mur(1.1, .36, .45, sacs_sport(B, q), "sacs", n=1, devant=.1); s.accroche(1.06, 1.05, 1.84, maillots(B, q, 2), .08, "maillots", n=2); s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "affiches", n=1); s.accroche(2.4, 2.0, 2.40, fanions(B, 2.4, 2.38), .07, "fanions", n=2); s.sol_tapis(2.4, 1.4, runner(B, 2.4, 1.4, (FRAIS, TOMATE)[i % 2], CREME, JAUNE)); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", n=2, devant=0); nom == "club" and s.meuble("d_fauteuil_c", nb=2, devant=.4)
        note_(s, nom)
def stade_ouest(B): s = Lieu(B, (-53., 8.2, -49.2, 12.), .10, 2.6); q = s.q; s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "affiches"); s.accroche(1., 1.16, 1.88, panneau(B, q), .05, "panneau"); s.mur(.42, .42, 1.1, plante_p(B, q), "plante", devant=0); s.sol_tapis(1.8, 1.2, runner(B, 1.8, 1.2, TOMATE, CREME, JAUNE)); s.mur(1.04, .5, .66, ballons(B, q), "ballons"); s.meuble("d_etagere_a", devant=.3); note_(s, "billetterie")
def cimetiere(B):
    s = Lieu(B, (-2.7, 8.4, 2.7, 11.5), .10, 3.6); q = s.q; s.sol_tapis(2.6, .9, runner(B, 2.6, .9, TOMATE, JAUNE, JAUNE)); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=3, devant=0); s.mur(.42, .42, 1.1, plante_p(B, q, pot=BLANC), "fleurs", n=3, devant=0); s.accroche(1.2, 1.2, 2.7, tenture(B, 1.2, 1.5, 1.2, AZUR, JAUNE, 1), .06, "tenture", n=2); s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "cadres"); s.mur(1.2, .36, .46, lambda r: base27.banc(B, *r.p(0, 0, 0)[:2], s.z, math.degrees(math.atan2(r.x[1], r.x[0])), 1.2), "banc", n=2, bute=False, devant=.3); base27.lum(B, 0., 9.8, 3., 1.5, 8.); s.mur(.54, .54, 2.0, statue(B), "statue", n=2, devant=.2); s.accroche(1.0, 1.25, 2.75, vitrail_m(B, q), .05, "vitrail", n=3); s.accroche(.8, 1.3, 2.7, banniere_(B, TOMATE, JAUNE, 0, 1.3, 2.7, .8), .07, "banniere", n=2); note_(s, "chapelle")
    for x0, y0, x1, y1 in ((-11.4, 2.4, -9., 4.8), (5., 9.1, 7.4, 11.3)): s = Lieu(B, (x0, y0, x1, y1), .10, 2.5); s.mur(.42, .42, 1.1, plante_p(B, s.q, .9, BLANC), "fleurs", n=2, devant=0); s.mur(.46, .46, 1.5, candelabre(B), "candelabre", n=1, devant=0); s.sol_tapis(1.1, .7, runner(B, 1.1, .7, AZUR, CREME, JAUNE)); note_(s, "caveau")
PLUS = dict(chateau_logis=chateau_logis, chateau_ouest=chateau_ouest, chateau_sud=chateau_sud, chateau_est=chateau_est, chateau_cour=chateau_cour, stade_sud=stade_sud, stade_ouest=stade_ouest, cimetiere=cimetiere)
_f = D.finit
def finit(B):
    _f(B)
    if B.pres and D.NOM in PLUS:
        PLUS[D.NOM](B); q = random.Random(27); [rempli(B, q, it) for it in B.garni if it and it[0] in HAUT]
D.finit = finit
# ---------------------------------------------------------------- the dark rubble inside the castle becomes the light dressed stone
_mat = D.matieres
RONDS = dict(chateau_sud=[(19.7, -17.2, 2.8), (-19.7, -17.2, 2.8)], chateau_est=[(19.7, 17.2, 2.8)], chateau_ouest=[(-19.7, 17.2, 3.5)], chateau_logis=[])
def matieres(B, KK, O, nom):
    a, b_ = ("near", "ind_moellon"), ("near", "ind_pierre")
    if B.pres and nom in RONDS and a in KK and b_ in KK:
        T, (V, E) = KK[a], O[a]; n = T[:, 0, 3:6]; c = T[..., :3].mean(1) + n * .15; i = np.zeros(len(T), bool)
        for x, y, e in RONDS[nom]: i |= (np.hypot(c[:, 0] - x, c[:, 1] - y) < e) & (n[:, 0] * (c[:, 0] - x) + n[:, 1] * (c[:, 1] - y) < .3)
        for d in B.dedans: i |= (c[:, 0] > d[0]) & (c[:, 0] < d[2]) & (c[:, 1] > d[1]) & (c[:, 1] < d[3]) & (c[:, 2] > d[4] - .1) & (c[:, 2] < d[5] + .2)
        if i.any() and (E is None) == (O[b_][1] is None):
            U = T[i].copy(); U[..., 6:8] *= base27.COTE.get("ind_moellon", 1.) / base27.COTE.get("ind_pierre", 1.); U[..., 8] = 0; V_ = V[i].copy(); V_[..., 3] = 0; V_[..., 0] = V_[..., 0] * .06; V_[..., 2] = V_[..., 2] * .55; KK[b_] = np.concatenate([KK[b_], U]); O[b_] = (np.concatenate([O[b_][0], V_]), None if E is None else np.concatenate([O[b_][1], E[i]])); KK[a] = T[~i]; O[a] = (V[~i], None if E is None else E[~i])
    return _mat(B, KK, O, nom)
D.matieres = matieres
# ---------------------------------------------------------------- lightness: 35 000 triangles at most for a house seen from near
try: _F = {n: sum(e[1] for e in v) // 3 for n, v in __import__("json").loads(__import__("re").search(r"export const F=(\{.*?\});\n", open(P.D27 + "/dedans/neuf/meubles27.js").read(), 16)[1]).items()}
except Exception: _F = {}
MENU = ("d_livres_a", "d_coussins", "d_service_the", "d_plante", "d_vase", "d_portable", "d_bol", "d_lampe_bureau", "d_micro", "d_reveil", "d_radio", "d_poste_radio", "d_boite_outils", "d_panier", "d_poubelle", "d_seau", "d_malle", "d_tabouret", "d_chaise")
def budget(B, but=33500):
    """The small things of which the house has the most copies go first, never the last one of a kind, until the count is right."""
    if not B.pres or isinstance(B.__dict__.get("que0"), tuple) or B.__dict__.get("que0") == "coque": return
    c = lambda g: _F.get(g[0], 0) or sum(p["i"] for p in base27.ACTIFS[g[0]][0]["parts"]["near"]) // 3; n = sum(len(t) for q, L in B.T.items() if q[0] in ("near", "meuble") for t in L) + sum(c(g) for g in B.garni if g); n0 = n; k = 0
    for m in MENU:
        while n > but:
            I = [i for i, g in enumerate(B.garni) if g and g[0].startswith(m)]
            if len(I) < (2 if m not in ("d_chaise", "d_tabouret") else 9): break
            i = I[(k * 7) % len(I)]; g = B.garni[i]
            if m in ("d_chaise", "d_tabouret", "d_malle", "d_panier", "d_poubelle", "d_seau"): break      # these stop people: they stay
            n -= c(g); B.garni.pop(i); k += 1
    k and print("BUDGET", D.NOM, n0, "->", n, k, "petits objets otes")
_f2 = D.finit
def finit2(B): _f2(B); budget(B)
D.finit = finit2
