"""python cours26.py : the yards of the six farms and the park of the manor: walls, gates, wells, hay, linen, kitchen gardens. One pack each (near, moyen, far, what stops people), no rooms. Ground at z = 0, feet go down to -0.8."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
import libre26, liste26, math, random
from libre26 import *; from extras26 import *
from kit import garde
from liste26 import P_, V_, A_, MO, PT, BR, BC, CU, PL_, BP
def fr(a, b): a, b = np.array([*a, 0.]), np.array([*b, 0.]); L = np.linalg.norm(b - a); x = (b - a) / L; return R((a + b) / 2, x, (0, 0, 1)), L
def murette(B, a, b, h=1.15, e=.4, mat=MO, t=0, chap="kit_pierre_seuil", col=True):
    r, L = fr(a, b); n = max(1, round(L / 3.))
    for g, q in ((1, r.a(0, 0, e / 2)), (-1, R(r.p(0, 0, -e / 2), -r.x, r.y))): mur(B, q, -L / 2, L / 2, -.8, h, mat, t, (), (), .9)
    B.boite(r, -L / 2, L / 2, -.8, h, -e / 2, e / 2, mat, "xX", t); m = n * 2 if not (B.loin or B.moyen) else 1
    for i in range(m): B.boite(r, -L / 2 - .02 + L * i / m, -L / 2 + L * (i + 1) / m, h, h + .11, -e / 2 - .07, e / 2 + .07, chap, "xXyYzZ", 0, "x", .02)
    B.bloc(r, -L / 2, L / 2, -.8, h + .1, -e / 2, e / 2)
def pilier(B, x, y, h=2.1, w=.5, mat=PT, t=0, boule=True):
    r = R((x, y, 0), (1, 0, 0), (0, 0, 1)); B.boite(r, -w / 2, w / 2, -.8, h, -w / 2, w / 2, mat, "xXzZ", t, None, .015); B.boite(r, -w / 2 - .09, w / 2 + .09, h, h + .13, -w / 2 - .09, w / 2 + .09, PT, "xXyYzZ", 0, "x", .02); B.bloc(r, -w / 2, w / 2, -.8, h + .1, -w / 2, w / 2); boule and not B.loin and B.tour((x, y, h + .13), [(.08, 0), (.2, .12), (.22, .22), (.17, .34), (0, .42)], PT, 10)
def cloture(B, a, b, h=1.15, t=0, pas=2.2, n=3):
    r, L = fr(a, b); k = max(1, round(L / pas)); [B.boite(r, -L / 2 + L * i / k - .06, -L / 2 + L * i / k + .06, -.6, h + .08, -.06, .06, BP, "xXYzZ", t, "y", .01) for i in range(k + 1)]; [B.boite(r, -L / 2, L / 2, h * (j + 1) / n - .13, h * (j + 1) / n, .06, .10, BP, "yYzZ", t, "x") for j in range(n)]; B.bloc(r, -L / 2, L / 2, -.3, h, -.05, .1)
def palis(B, a, b, h=1.0, t=0):
    r, L = fr(a, b); k = max(2, round(L / .2)); [B.boite(r, -L / 2, L / 2, y, y + .08, -.03, .01, BP, "yYzZ", t, "x") for y in (.25, .72)]; B.bloc(r, -L / 2, L / 2, -.3, h, -.04, .06)
    if B.loin: return B.boite(r, -L / 2, L / 2, .12, h * .9, .0, .03, BP, "zZ", t)
    k = k if not B.moyen else k // 3
    for i in range(k): x = -L / 2 + L * (i + .5) / k; w = L / k * .33; [B.face(q_, [(-w, .08, 0), (w, .08, 0), (w, h - .1, 0), (0, h, 0), (-w, h - .1, 0)], BP, t, "y") for q_ in (r.a(x, 0, .034), R(r.p(x, 0, .03), -r.x, r.y))]
def haie(B, a, b, h=1.2, e=.7, fleurs=(0,), t=7):
    r, L = fr(a, b); g = random.Random(L); B.bloc(r, -L / 2, L / 2, -.3, h, -e / 2, e / 2); B.boite(r, -L / 2, L / 2, -.4, h * .93, -e * .42, e * .42, BP, "xXYzZ", t, "y")
    if B.loin: return
    n = int(L * 30) if not B.moyen else int(L * 5)
    for i in range(n):
        f = g.randrange(3); x = g.uniform(-L / 2, L / 2); z = (1 if f == 0 else -1) * e * .45 if f < 2 else g.uniform(-e, e) * .42; y = g.uniform(.05, h) if f < 2 else h * .95; m = r.z * (1 if f == 0 else -1) + r.y * .5 if f < 2 else r.y + r.x * g.uniform(-.4, .4); m = m / np.linalg.norm(m); c = g.uniform(0, 6.3); u = np.cross(m, r.x * math.cos(c) + r.y * math.sin(c) + r.z * .3); u /= np.linalg.norm(u); fl = i % 11 == 0; feuille(B, r.p(x, y, z) + m * .04, m, u, g.uniform(.16, .28) * (1 if not B.moyen else 2.3) * (.7 if fl else 1), fleurs[i % len(fleurs)] if fl else (7, 7, 1)[i % 3])
def portail(B, x, y, w=4.2, h=1.5, t=10, style="bois", ouvert=1.25):
    """Two leaves left open towards the yard (north)."""
    for g in (-1, 1):
        d = R((x + g * w / 2, y, 0), (-g * math.cos(ouvert), math.sin(ouvert), 0), (0, 0, 1)); l = w / 2 - .06
        if style == "fer":
            garde(B, d, .05, l, .1, 0, h, "fer"); B.bloc(d, 0, l, 0, h, -.04, .04); continue
        for yy in (.2, h - .3): B.boite(d, .03, l, yy, yy + .13, -.03, .03, BP, "xXyYzZ", t, "x")
        k = 7 if not (B.loin or B.moyen) else 1; [B.boite(d, .03 + (l - .03) * i / k + .008, .03 + (l - .03) * (i + 1) / k - .008, .08, h - .12 * abs(i - k / 2) / k, .03, .055, BP, "xXyYzZ", t, "y") for i in range(k)]; B.bloc(d, 0, l, 0, h, -.05, .06)
def puits(B, x, y, mat=MO, toit=P_):
    r = 10 if not B.loin else 6; R_ = .8; P = lambda k, q, z: (x + math.cos(2 * math.pi * k / r) * q, y + math.sin(2 * math.pi * k / r) * q, z)
    for k in range(r):
        z = np.array([math.cos(2 * math.pi * (k + .5) / r), math.sin(2 * math.pi * (k + .5) / r), 0]); u = np.array([-z[1], z[0], 0]); l = 2 * R_ * math.sin(math.pi / r); q = R(np.array([x, y, 0]) + z * R_ * math.cos(math.pi / r), u, (0, 0, 1), z); mur(B, q, -l / 2, l / 2, -.4, .85, mat, 0, (), (), 2.); B.boite(q, -l / 2 - .03, l / 2 + .03, .85, .95, -.3, .06, "kit_pierre_seuil", "yYZz", 0, "x"); B.face(SOL, [P(k, R_ * .75, .55), P(k + 1, R_ * .75, .55), (x, y, .55)], "kit_vitre" if 0 else "kit_zinc"); B.bute(q.P(np.array([(-l / 2, -.4, 0), (l / 2, -.4, 0), (l / 2, .95, 0), (-l / 2, .95, 0)], float)))
    B.bute([P(k, R_, .95) for k in range(r)]); q = R((x, y, 0), (1, 0, 0), (0, 0, 1)); [B.boite(q, g * .82 - .07, g * .82 + .07, .5, 2.2, -.07, .07, "kit_poutre", "xXzZ", 0, "y") for g in (-1, 1)]; B.tube([q.p(-.8, 1.7, 0), q.p(.8, 1.7, 0)], .08, "kit_poutre", 8)
    for g in (0, math.pi): z = q.ry(g); L = 1.05; k = 1 / math.hypot(1, .8); s_ = R(z.p(0, 2.1, .85), z.x, -z.z * k + z.y * .8 * k); tuiles(B, s_, [(-1.15, 0), (1.15, 0), (1.15, .85 / k), (-1.15, .85 / k)], toit); B.face(s_, [(-1.15, 0, -.03), (1.15, 0, -.03), (1.15, .85 / k, -.03), (-1.15, .85 / k, -.03)][::-1], PL_)
def bac(B, x, y, l=2.2, w=.7, h=.6, mat="kit_pierre_seuil", a=0.):
    r = R((x, y, 0), (math.cos(a), math.sin(a), 0), (0, 0, 1)); B.bloc(r, -l / 2, l / 2, 0, h, -w / 2, w / 2); e = .1
    for q in ((-l / 2, l / 2, -w / 2, -w / 2 + e), (-l / 2, l / 2, w / 2 - e, w / 2), (-l / 2, -l / 2 + e, -w / 2 + e, w / 2 - e), (l / 2 - e, l / 2, -w / 2 + e, w / 2 - e)): B.boite(r, q[0], q[1], -.2, h, q[2], q[3], mat, "xXYzZ", 0, "x")
    B.boite(r, -l / 2 + e, l / 2 - e, 0, h - .12, -w / 2 + e, w / 2 - e, "kit_zinc", "Y")
def rouleau(B, x, y, a=0., ray=.62, l=1.2, t=12, z=0.):
    """A round bale of straw."""
    u = np.array([math.cos(a), math.sin(a), 0]); o = np.array([x, y, ray + z]); B.tube([o - u * l / 2, o + u * l / 2], ray, BP, 14 if not B.moyen else 20, t, True); r = R(o, u, (0, 0, 1)); B.bloc(r, -l / 2, l / 2, -ray, ray, -ray * .85, ray * .85)
    if not B.loin and not B.moyen: [B.tube([o + u * v + np.array([-u[1] * math.cos(k * math.pi / 7) * (ray + .012), u[0] * math.cos(k * math.pi / 7) * (ray + .012), math.sin(k * math.pi / 7) * (ray + .012)]) for k in range(15)], .015, BP, 4, 5) for v in (-.3, .3)]
def botte(B, x, y, z=0., a=0.): r = R((x, y, z), (math.cos(a), math.sin(a), 0), (0, 0, 1)); B.boite(r, -.5, .5, 0, .42, -.25, .25, BP, "xXyYzZ", 12, "x", .03); B.bloc(r, -.5, .5, 0, .42, -.25, .25)
def charrette(B, x, y, a=0., t=10):
    r = R((x, y, 0), (math.cos(a), math.sin(a), 0), (0, 0, 1)); B.boite(r, -1.3, 1.3, .75, .85, -.7, .7, PL_, "xXyYzZ", 0, "x"); [B.boite(r, -1.3, 1.3, .85, 1.25, z, z + .05, BP, "xXyYzZ", t, "x") for z in (-.7, .65)]; [B.boite(r, v, v + .05, .85, 1.25, -.65, .65, BP, "xXyYzZ", t, "x") for v in (-1.3, 1.25)]; [B.tube([r.p(1.2, .75, z), r.p(2.7, .35, z * .7)], .045, "kit_poutre", 6) for z in (-.5, .5)]; B.bloc(r, -1.3, 1.3, 0, 1.25, -.8, .8)
    for z in (-.82, .82):
        c = r.p(-.1, .62, z); n = 16 if not B.loin else 8; B.tube([c + r.x * math.cos(2 * math.pi * k / n) * .58 + r.y * math.sin(2 * math.pi * k / n) * .58 for k in range(n + 1)], .045, "kit_poutre", 6); B.loin or [B.tube([c - r.x * math.cos(k * math.pi / 5) * .56 - r.y * math.sin(k * math.pi / 5) * .56, c + r.x * math.cos(k * math.pi / 5) * .56 + r.y * math.sin(k * math.pi / 5) * .56], .025, BP, 5, t) for k in range(5)]
    B.loin or [botte(B, *r.p(v, 0, 0)[:2], .85, a + math.pi / 2) for v in (-.8, -.2, .4)]
def linge(B, a, b, tons=(0, 11, 12, 10, 4)):
    r, L = fr(a, b); g = random.Random(2)
    for v in (-L / 2, L / 2): B.boite(r, v - .05, v + .05, -.5, 2.1, -.05, .05, BP, "xXYzZ", 0, "y"); B.bloc(r, v - .06, v + .06, 0, 2.1, -.06, .06)
    B.tube([r.p(-L / 2 + L * k / 6, 2.02 - .12 * math.sin(k * math.pi / 6), 0) for k in range(7)], .012, "kit_fer", 4); n = max(3, int(L / 1.1))
    for i in range(n):
        x = -L / 2 + L * (i + .5) / n; w = g.uniform(.3, .48); h = g.uniform(.7, 1.25); y = 2.02 - .12 * math.sin((x + L / 2) / L * math.pi); k = 5 if not (B.loin or B.moyen) else 1
        for j in range(k): p, q = -w + 2 * w * j / k, -w + 2 * w * (j + 1) / k; f = lambda v, d: .07 * math.sin(v * 9 + i) * d; Q = [(x + p, y - h, f(p, 1)), (x + q, y - h, f(q, 1)), (x + q, y, 0), (x + p, y, 0)]; B.face(r, Q, BP, tons[i % len(tons)], "y"); B.face(r, Q[::-1], BP, tons[i % len(tons)], "y")
def potager(B, x0, y0, x1, y1, tons=(11, 12, 3)):
    g = random.Random(x0); n = max(1, round((y1 - y0) / .95))
    for i in range(n): y = y0 + (y1 - y0) * (i + .5) / n; r = R(((x0 + x1) / 2, y, 0), (1, 0, 0), (0, 0, 1)); w = (x1 - x0) / 2; B.boite(r, -w, w, -.2, .12, -.27, .27, "kit_poutre", "xXYzZ", 0, "x"); m = max(1, round(w * 2 / .8)); [touffe(B, r.p(-w + 2 * w * (k + .5) / m, .1, 0), 2 * w / m, .4, (.3, .5, .85)[i % 3], g, (tons[i % len(tons)],), 14, 5) for k in range(m)]
def pots(B, x, y, n=3, t=(11, 3, 4)):
    """Milk cans in colours, side by side."""
    for i in range(n): o = (x + .42 * i, y + .1 * (i % 2), 0); B.tour(o, [(.17, 0), (.18, .42), (.10, .56), (.10, .64), (.13, .66), (.0, .70)], BP, 12, t[i % len(t)]); r = R(o, (1, 0, 0), (0, 0, 1)); B.bloc(r, -.16, .16, 0, .7, -.16, .16)
def niche(B, x, y, a=0., t=11, w=.55, h=.75):
    r = R((x, y, 0), (math.cos(a), math.sin(a), 0), (0, 0, 1)); B.boite(r, -w, w, 0, h, -.6, .6, BP, "xXzZ", t, "y"); B.bloc(r, -w, w, 0, h + .3, -.6, .6); B.face(r, [(-w, h, .6), (w, h, .6), (0, h + .42, .6)], BP, t); B.face(r, [(-w, h, -.6), (w, h, -.6), (0, h + .42, -.6)][::-1], BP, t); B.boite(r, -.24, .24, .02, .52, .6, .61, "kit_poutre", "Z"); q = math.hypot(w + .12, .5)
    for g in (-1, 1): B.face(r, [(g * (w + .14), h - .1, .72), (0, h + .45, .72), (0, h + .45, -.72), (g * (w + .14), h - .1, -.72)][::-g], BP, 0); B.face(r, [(g * (w + .14), h - .1, .72), (0, h + .45, .72), (0, h + .45, -.72), (g * (w + .14), h - .1, -.72)][::g], BP, 0)
def fontaine(B, x, y):
    P = lambda k, q, z: (x + math.cos(2 * math.pi * k / 12) * q, y + math.sin(2 * math.pi * k / 12) * q, z)
    for k in range(12):
        z = np.array([math.cos(2 * math.pi * (k + .5) / 12), math.sin(2 * math.pi * (k + .5) / 12), 0]); u = np.array([-z[1], z[0], 0]); l = 2 * 2.2 * math.sin(math.pi / 12); q = R(np.array([x, y, 0]) + z * 2.2 * math.cos(math.pi / 12), u, (0, 0, 1), z); B.boite(q, -l / 2 - .03, l / 2 + .03, -.4, .55, -.28, 0, PT, "zZY", 0, "x"); B.boite(q, -l / 2 - .05, l / 2 + .05, .55, .66, -.34, .07, PT, "yYzZ", 0, "x", .02); B.face(SOL, [P(k, 1.95, .42), P(k + 1, 1.95, .42), (x, y, .42)], "kit_zinc", 0); B.bute(q.P(np.array([(-l / 2, -.4, 0), (l / 2, -.4, 0), (l / 2, .66, 0), (-l / 2, .66, 0)], float)))
    B.bute([P(k, 2.2, .66) for k in range(12)]); B.tour((x, y, 0), [(.34, 0), (.30, .9), (.2, 1.1), (.24, 1.2), (.95, 1.42), (1.0, 1.52), (.2, 1.5), (.14, 2.1), (.45, 2.25), (.47, 2.32), (0, 2.36)], PT, 14)
def topiaire(B, x, y, h=1.7, genre=0):
    k = 9; B.tour((x, y, 0), [(.42, 0), (.44, .25), (.5, .35), (.4, .36), (.0, .36)], BP, 8, 11 if genre else 12); B.tour((x, y, .3), [(.1, 0), (.42, .15), (.45, .5), (.3, h * .6), (.12, h * .92), (0, h)] if genre == 0 else [(.05, 0), (.05, .5), (.4, .65), (.5, 1.0), (.38, 1.32), (0, 1.5)], BP, 10, 7); r = R((x, y, 0), (1, 0, 0), (0, 0, 1)); B.bloc(r, -.36, .36, 0, h, -.36, .36)
def cour_21(B):
    for a, b in (((-21, -9), (-2.6, -9)), ((2.6, -9), (20, -9)), ((20, -9), (20, 1.4)), ((-21, -9), (-21, 8))): murette(B, a, b)
    [pilier(B, x, -9, 2.0, .55, MO) for x in (-2.4, 2.4)]; portail(B, 0, -9, 4.3, 1.45, 4); puits(B, 4.6, 1.6, MO, V_); bac(B, -8.6, -5.6, 2.6, .8, .62, a=1.57); charrette(B, 9.2, -5.4, .5, 4); [rouleau(B, x, y, .1) for x, y in ((-17.6, -8.0), (-17.5, -6.7))]; rouleau(B, -17.5, -7.35, .1, z=1.08); potager(B, 12.6, 8.6, 18.6, 12.4); pots(B, -3.6, 8.4)
def cour_22(B):
    for a, b in (((-19, -9.5), (-7, -9.5)), ((-2, -9.5), (18, -9.5)), ((18, -9.5), (18, 3)), ((-19, -9.5), (-19, 6))): murette(B, a, b, .7, .35, BR, 0); cloture(B, a, b, 1.35, 0, 2.4, 3) if 0 else None
    [pilier(B, x, -9.5, 2.2, .6, BR) for x in (-6.8, -2.2)]; portail(B, -4.5, -9.5, 4.2, 1.6, 11); bac(B, 3.2, 4.6, 2.2, .7); linge(B, (-16.5, 4.6), (-16.5, 10.6)); potager(B, 5.4, -7.6, 15.6, -4.6, (11, 3, 12)); [botte(B, 5.2 + .1 * k, 6.4 + .55 * (k % 3), .42 * (k // 3), .1) for k in range(6)]; niche(B, -2.2, 6.4, .2, 11); pots(B, -13.2, .4, 3, (12, 11, 0))
def cour_23(B):
    for a, b in (((-20, -8.5), (-.6, -8.5)), ((4.6, -8.5), (20, -8.5)), ((20, -8.5), (20, 15)), ((-20, -8.5), (-20, -3))): cloture(B, a, b, 1.2, 0, 2.4)
    [pilier(B, x, -8.5, 1.9, .3, BP, 0) for x in (-.6, 4.6)]; portail(B, 2, -8.5, 4.8, 1.3, 0); [rouleau(B, x, y, 1.5, .7, 1.25) for x, y in ((-6, -5.8), (-7.7, -5.6), (-4.4, -5.9))]; charrette(B, 9.8, 4.4, 2.6, 3); linge(B, (10.6, 9.6), (16.8, 9.6)); bac(B, -6.8, 10.6, 2.4, .7, .6, PL_); potager(B, 13.2, -7.4, 18.8, -4.5, (12, 11, 12)); pots(B, -4.6, 7.6, 3, (3, 0, 3))
def cour_24(B):
    for a, b in (((-19, -9), (-2.5, -9)), ((2.5, -9), (20, -9)), ((-19, -9), (-19, 9))): murette(B, a, b, 1.5, .4, BC, 0, PT)
    [pilier(B, x, -9, 2.5, .65, PT) for x in (-2.5, 2.5)]; portail(B, 0, -9, 4.3, 1.8, 6, "fer"); fontaine(B, 0, 1.); haie(B, (-10.5, 7), (-5.6, 7), .9, .6, (3, 0)); haie(B, (5.6, 7), (10, 7), .9, .6, (3, 0)); [topiaire(B, x, 6.6, 1.6, 0) for x in (-1.9, 1.9)]; bac(B, 9.4, -5.2, 2.6, .8, a=1.57); pots(B, -9.8, -1.6, 4, (10, 0, 10)); [botte(B, 8.6, 5. + .55 * k, 0, 0.) for k in range(3)]
def cour_25(B):
    for a, b in (((-19, -9), (-5, -9)), ((0, -9), (18.5, -9)), ((18.5, -9), (18.5, -1)), ((-19, -9), (-19, -6))): murette(B, a, b, .9, .5, CU, 12, "kit_pierre_seuil")
    [pilier(B, x, -9, 2.1, .7, CU, 12, False) for x in (-4.8, -.2)]; portail(B, -2.5, -9, 4.1, 1.4, 10); puits(B, 3.2, 1.2, CU, V_); potager(B, 5, -7.6, 16, -3.8, (15, 12, 15)); charrette(B, -12.6, 6.2, -.6, 10); [topiaire(B, x, y, 1.9, 1) for x, y in ((-8.4, 6.4), (-5.4, 6.4), (.6, 6.4))]; linge(B, (-17.6, 3.6), (-17.6, 9.2), (12, 11, 0, 15)); pots(B, 7.6, 1.4, 3, (10, 12, 11))
def cour_26(B):
    for a, b in (((-20, -9.4), (-2.6, -9.4)), ((2.6, -9.4), (19, -9.4)), ((19, -9.4), (19, 10)), ((-20, -9.4), (-20, -8.6))): palis(B, a, b, 1.05, 0)
    [pilier(B, x, -9.4, 1.7, .22, BP, 2, True) for x in (-2.5, 2.5)]; portail(B, 0, -9.4, 4.4, 1.2, 2); haie(B, (-9, 6.6), (-1.6, 6.6), .8, .6, (15, 0, 14)); [topiaire(B, x, 6.8, 1.4, 1) for x in (3.6, 6.4)]; rouleau(B, -7.4, -5.4, .3); rouleau(B, -8.8, -4.2, 1.2); niche(B, 9.6, 7.4, -.4, 2); linge(B, (10.4, -6.6), (16.6, -6.6), (0, 2, 12, 4)); bac(B, -6.2, 2.6, 2.2, .7, a=1.57); potager(B, 4.6, -7.8, 9, -4.9, (11, 3, 12)); pots(B, 10.4, 2.6, 3, (2, 0, 2))
def parc_man_21(B):
    """The wall of the park, its gate, the drive between clipped trees, the fountain. The manor stands at (0, 10)."""
    X, Y0, Y1 = 26, -24, 26
    for a, b in (((-X, Y0), (-3.4, Y0)), ((3.4, Y0), (X, Y0)), ((X, Y0), (X, Y1)), ((-X, Y0), (-X, Y1)), ((-X, Y1), (-2, Y1)), ((2, Y1), (X, Y1))):
        murette(B, a, b, 2.2, .5, MO, 0, PT); L = math.dist(a, b); n = max(1, round(L / 8)); [pilier(B, a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, 2.5, .75, PT, 0, i % 2 == 0) for i in range(1, n)]
    [pilier(B, x, Y0, 3.4, .95, PT) for x in (-3.2, 3.2)]; [pilier(B, x, Y1, 2.6, .7, PT) for x in (-1.9, 1.9)]; portail(B, 0, Y0, 5.4, 2.5, 6, "fer"); portail(B, 0, Y1, 3.1, 1.9, 6, "fer", 1.9 + 3.0 if 0 else 1.2); fontaine(B, 0, -7)
    [topiaire(B, g * 4.2, y, 2.2, k % 2) for g in (-1, 1) for k, y in enumerate((-21, -17.5, -14, -1.5, 1))]; [haie(B, (g * 6.5, -19.5), (g * 18, -19.5), 1., .7, (3, 0)) for g in (-1, 1)]; [haie(B, (g * 18, -19.5), (g * 18, -9), 1., .7, (3, 0)) for g in (-1, 1)]; [potager(B, *sorted((g * 7.5, g * 16.5))[:1], -17.6, sorted((g * 7.5, g * 16.5))[1], -13.8, (3, 12, 15)) for g in (-1, 1)]
    r = R((0, Y0 - .5, 0), (1, 0, 0), (0, 0, 1)); enseigne(B, r.a(0, 0, 0), 6.2, 1.2, 10, 3.6, .45, False)
COURS = dict(cour_fer_21=cour_21, cour_fer_22=cour_22, cour_fer_23=cour_23, cour_fer_24=cour_24, cour_fer_25=cour_25, cour_fer_26=cour_26, parc_man_21=parc_man_21)
def fais(nom, rayons=14):
    P = Paquet(); a = dict(parts={}, lamps=[], plein=1); N = {}
    for couche, loin, moyen in (("near", 0, 0), ("moyen", 0, 1), ("far", 1, 0)):
        B = Bati(1, bool(loin), bool(moyen)); COURS[nom](B); [B.T.__setitem__((l, "kit_enseigne26"), B.T.pop((l, m))) for l, m in list(B.T) if m == "kit_enseigne"]; K, coul = couleurs(B, 7, rayons if couche == "near" else 8); a["parts"][couche] = [P.part(m, T, coul[(l, m)]) for (l, m), T in sorted(K.items(), key=lambda q: q[0][1])]; N[couche] = sum(p["i"] // 3 for p in a["parts"][couche])
        if couche == "near": Q = np.concatenate([v[..., :3].reshape(-1, 3) for v in K.values()]); col = np.array(B.col, np.float32)
    a["col"] = dict(n=len(col), p=P.store(col.reshape(-1))); a["taille"] = [round(float(v), 2) for v in (*Q.min(0), *Q.max(0))]; a["pied"] = [a["taille"][i] for i in (0, 1, 3, 4)]; P.assets[nom] = a
    MM = {**MATS, "kit_enseigne26": {k: v.replace("kit_enseigne", "kit_enseigne26") if isinstance(v, str) else v for k, v in MATS["kit_enseigne"].items()}}; P.ecrit(f"{SORTIE}/{nom}", MM); print("COUR", nom, N, "col", len(col), f"{len(P.blob) / 1e6:.2f} Mo", a["taille"], flush=True)
if __name__ == "__main__":
    [fais(n) for n in sys.argv[1:] or COURS]
