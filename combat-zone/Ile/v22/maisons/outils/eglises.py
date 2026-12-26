"""Our churches: rubble stone, round arches, a square tower with a slate cap. Own design. python eglises.py [vite] <name> …"""
import pickle
from ruines import *
from montambre import *
def baie(B, C, side, x, y, w, h, ep_, genre=200, tour=PT, bars=1):
    """A round-headed window through a thick wall, with its ring of cut stones outside and a sloping sill."""
    r = C.F[side]; a, b, c, d = H = (x - w / 2, y, x + w / 2, y + h); C.H[side].append(H); f = w / 2 - .001; pr = ep_ * .55
    if B.loin: vitre(B, r, a, c, b, d - .1, .02, genre); return H
    m, t = C.murs_.get(side, (C.mur_, C.t)); tableau(B, r, H, tour, 0, pr); arc(B, r, H, f, m, t, pr); q = r.a(0, 0, -pr); vitre(B, q, a, c, b, d, 0, genre); n = 9; R_ = w / 2; yc = d - R_
    if not B.moyen:
        for i in range(n):
            an = math.pi * (i + .5) / n - math.pi / 2; l = .30 + (.07 if i == n // 2 else 0); u = R(r.p(x + math.sin(an) * R_, yc + math.cos(an) * R_, 0), r.x, r.y, r.z).rz(-an); k = math.pi * R_ / n / 2 + .012 * l; B.boite(u, -k, k, -.002, l, -.01, .035, tour, "Z", 0, "x", .014, cz=.06)
        y0 = b; i = 0
        while y0 < yc - .05:
            z = min(yc, y0 + .34); z = yc if yc - z < .14 else z; l = .30 if i % 2 else .18
            for s in (-1, 1): u, v = (a - l, a) if s < 0 else (c, c + l); B.boite(r, u, v, y0 + .003, z - .003, -.01, .03, tour, "Z", 0, "x", .014, cz=.06)
            y0 = z; i += 1
        for j in range(1, max(2, round(h / .55))): z = b + h * j / max(2, round(h / .55)); B.boite(q, a, c, z - .012, z + .012, .0, .025, "kit_fer", "yYZ")
        w > .9 and B.boite(q, x - .014, x + .014, b, d, .0, .028, "kit_fer", "xXZ")
    B.boite(r, a - .1, c + .1, b - .12, b, 0, .10, tour, "xXyYZ", 0, "x", .015); B.face(r, [(a, b, 0), (c, b, 0), (c, b + .16, -pr), (a, b + .16, -pr)], tour); coule(B, r, a, c, b - .1, 1.8, 1.)
    q = R(r.p(0, 0, -ep_), -r.x, r.y); H2 = (-c, b, -a, d); tableau(B, q, H2, CR, 0, ep_ - pr); arc(B, q, H2, f, CR, 0, ep_ - pr); C.dedans_[side].append(H2); return H
def portail(B, C, side, x, s0, w, h, ep_, anneaux=3):
    """A deep doorway with three receding arches, two carved leaves standing open against the walls."""
    r = C.F[side]; a, b, c, d = H = (x - w / 2, s0, x + w / 2, s0 + h); m, t = C.mur_, C.t; C.ouvert[side].append((H, True)); C.H[side].append(H)
    if B.loin: B.boite(r, a - .4, c + .4, s0, d + .3, 0, .05, PT, "Z"); B.boite(r, a, c, s0, d, .0, .06, "kit_bois_peint", "Z", 9); return H
    f = w / 2 - .001; tableau(B, r, H, PT, 0, ep_); arc(B, r, H, f, m, t, ep_); R0 = w / 2; yc = d - R0; q = R(r.p(0, 0, -ep_), -r.x, r.y); H2 = (-c, b, -a, d); C.dedans_[side].append(H2); arc(B, q, H2, f, CR, 0, .001)
    for k in range(anneaux if not B.moyen else 1):                 # rings one over the other, each standing further out
        R1, z = R0 + .02 + .24 * k, .10 + .09 * k; n = 11 + 2 * k
        for i in range(n): an = math.pi * (i + .5) / n - math.pi / 2; u = R(r.p(x + math.sin(an) * R1, yc + math.cos(an) * R1, 0), r.x, r.y, r.z).rz(-an); e = math.pi * R1 / n / 2 + .010; B.boite(u, -e, e, 0, .25, -.02, z, PT, "xXyYZ", 0, "x", .02)
        for s in (-1, 1):
            X = x + s * (R1 + .125)
            if k == 1: B.tour(r.p(X, s0, z - .05), [(.15, 0), (.15, .14), (.10, .22), (.095, yc - s0 - .38), (.12, yc - s0 - .34), (.10, yc - s0 - .30), (.16, yc - s0 - .06), (.17, yc - s0)], PT, 10); B.boite(r, X - .125, X + .125, s0, yc, -.02, z - .12, PT, "xXZ", 0, "y", .01)
            else: B.boite(r, X - .125, X + .125, s0 - .02, yc, -.02, z, PT, "xXyYZ", 0, "x", .02)
            B.boite(r, X - .16, X + .16, yc - .10, yc + .02, -.02, z + .05, PT, "xXyYZ", 0, "x", .02)
    for s in (-1, 1):                                        # the leaves, folded back inside
        o = q.a(-x + s * w / 2, s0 + .01, .02); u = R(o.o, r.z * -1, r.y) if s > 0 else R(o.o + r.z * -w / 2, r.z, r.y); panneau(B, u, w / 2 - .02, yc - s0, "cloutee", 9, dos=True)
    B.boite(r, a - .02, c + .02, s0 - .4, s0 + .004, -ep_ - .05, .05, "kit_pierre_seuil", "YZ", 0, "x"); B.bute(r.P([(a, s0, .06), (c, s0, .06), (c, s0, -ep_ - .06), (a, s0, -ep_ - .06)]))
    marches(B, r, x, w + 1.2, s0, sous=3); return H
def contrefort(B, r, x, w, h, s, bas=-1.4, mat=MO):
    """A buttress in two steps with sloping caps."""
    for y0, y1, z in ((bas, h * .55, s), (h * .55, h, s * .6)):
        n = 1 if B.loin else max(1, round((y1 - y0) / .9))
        for i in range(n): B.boite(r, x - w / 2, x + w / 2, y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n, 0, z, mat, "xXZ", 0, None, 0, (0, 0))
        z2 = 0 if y1 == h else s * .6; t = z - z2 + .05; q = R(r.p(x, y1 + t * .8, z2), r.x, (r.y * -.8 - r.z * -1) * -1 / math.hypot(.8, 1)); q = R(r.p(x, y1, z + .05), r.x, (r.y * .8 - r.z) / math.hypot(.8, 1)); L = t * math.hypot(.8, 1); B.boite(q, -w / 2 - .05, w / 2 + .05, 0, L, -.10, .0, PT, "xXyYZ", 0, "x", .02)
        for g in (-1, 1): X = x + g * w / 2; p = [(X, y1, z2), (X, y1, z), (X, y1 + (z - z2) * .8, z2)]; B.face(r, p if g < 0 else p[::-1], mat)
        if not B.loin and not B.moyen and y1 == h: [B.boite(r, x + g * (w / 2 - .15), x + g * (w / 2 + .02), y, y + .3, z * .1, z + .02, PT, "xXyYZ", 0, "x", .012) if g > 0 else B.boite(r, x - w / 2 - .02, x - w / 2 + .15, y, y + .3, z * .1, z + .02, PT, "xXyYZ", 0, "x", .012) for g in (-1, 1) for y in (np.arange(h * .58, h - .3, .62) if s > .92 else [])]
    B.bloc(r, x - w / 2, x + w / 2, bas, h * .55, 0, s, "xXYZ"); B.bloc(r, x - w / 2, x + w / 2, h * .55, h, 0, s * .6, "xXYZ")
class Vaisseau(Corps):
    """A part of a church: thick walls with an inner face."""
    def __init__(s, B, pied, ep_=.7, **k): x0, y0, x1, y1 = pied; super().__init__(B, x1 - x0, y1 - y0, cx=(x0 + x1) / 2, cy=(y0 + y1) / 2, **k); s.dedans_ = dict(s=[], n=[], e=[], w=[]); s.e = ep_
    def f(s, side, v): return dict(s=v - s.cx, n=s.cx - v, e=v - s.cy, w=s.cy - v)[side]
    def bati(s, s0, haut, sans=(), arcades={}, sans_dedans=(), mi=CR):
        """The walls: outside, inside up to haut, arches from one part to the next (arcades: {side: (x0, x1, height)})."""
        B = s.B; per = {k: [(a, s.bas, b, h)] for k, (a, b, h) in arcades.items()}; murs(s, [(0, s.mur_, s.t)], sans, per); [s.H[k].extend(v) for k, v in per.items()]
        for side, r in s.F.items():
            if side in sans_dedans: continue
            w = s.lg[side] / 2 - s.e; q = R(r.p(0, 0, -s.e), -r.x, r.y); H = s.dedans_[side] + [(-b, s0 - .01, -a, h) for a, b, _, h in [(v[0], v[2], 0, v[3]) for v in per.get(side, [])]]
            if not B.loin and not B.moyen: mur(B, q, -w, w, s0, haut, mi, 0, H, [], .9)
            for a, b, c, d in [v for v in per.get(side, [])]:  # the big arch between two parts
                if B.loin or B.moyen: continue
                K = (a, s0, c, d); f = (c - a) / 2 - .001; tableau(B, r, K, PT, 0, s.e); arc(B, r, K, min(f, d - s0 - 1.5), s.mur_, s.t, s.e); arc(B, q, (-c, s0, -a, d), min(f, d - s0 - 1.5), mi, 0, .001)
def dalle(B, x0, y0, x1, y1, z, mat="kit_pierre_seuil", pas=1.):
    if B.loin or B.moyen: return
    nappe(B, SOL.a(0, 0, z), [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, mat, True, pas); B.bute([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
def voute(B, x0, x1, y0, y1, z, fl, axe="y", n=12):
    """A round vault with stone ribs. z: where it springs, fl: its rise."""
    if B.loin or B.moyen: return
    L = (y0, y1) if axe == "y" else (x0, x1); W = (x0, x1) if axe == "y" else (y0, y1); m, w = (W[0] + W[1]) / 2, (W[1] - W[0]) / 2; P = lambda k, v, e=0.: (lambda a: (m - math.cos(a) * (w - e), z + math.sin(a) * (fl - e)))(math.pi * k / n); g = max(1, round((L[1] - L[0]) / 1.4))
    for i in range(g):
        for k in range(n):
            a, b = L[0] + (L[1] - L[0]) * i / g, L[0] + (L[1] - L[0]) * (i + 1) / g; (u0, z0), (u1, z1) = P(k, 0), P(k + 1, 0); q = [(u0, a, z0), (u0, b, z0), (u1, b, z1), (u1, a, z1)]; q = q if axe == "y" else [(b_, a_, c_) for a_, b_, c_ in q][::-1]; B.face(SOL, q, CR, uv=[((v[1] if axe == "y" else v[0]) / 3, (k + (j in (2, 3))) * .45 / 3) for j, v in enumerate(q)])
    for i in range(1, g, 2 if g > 5 else 1):
        c = L[0] + (L[1] - L[0]) * i / g; T_ = [(P(k, 0, .06)[0], c, P(k, 0, .06)[1]) for k in range(n + 1)]; T_ = T_ if axe == "y" else [(b_, a_, c_) for a_, b_, c_ in T_]; B.tube(T_, .13, PT, 6, ref=(0, 1, 0) if axe == "y" else (1, 0, 0))
def fleche(B, cx, cy, w, z, h, toit=A_, n=4, croix=True):
    """A pyramid of slates with a slight kick at its foot, a cross on top."""
    e = w / 2 + .32
    for k in range(4):
        g = k * math.pi / 2; d = np.array([math.sin(g), -math.cos(g), 0.]); x = np.array([math.cos(g), math.sin(g), 0.]); o = np.array([cx, cy, z]); L = math.hypot(h, e); u = (np.array([0, 0, h]) - d * e) / L; r = R(o + d * e, x, u); tuiles(B, r, [(-e, 0), (e, 0), (0, L)], toit, .6); nappe(B, r, [(-e, 0), (e, 0), (0, L)], -.04, "kit_planches", False, 3.)
        if not B.loin: B.tube([o + d * e - x * e + [0, 0, .03], o + [0, 0, h + .03]], .075, "kit_zinc", 6)
        B.bute([o + d * e - x * e, o + d * e + x * e, o + [0, 0, h]])
    if croix: o = np.array([cx, cy, z + h]); B.tour(o, [(.10, -.1), (.17, .10), (.0, .30)], "kit_zinc", 8); r = R(o, (1, 0, 0), (0, 0, 1)); B.boite(r, -.035, .035, .2, 1.55, -.035, .035, "kit_fer"); B.boite(r, -.36, .36, 1.02, 1.09, -.035, .035, "kit_fer")
def cadran(B, r, x, y, d=1.0):
    """Our clock face, from the picture of the signs, in a ring of stone."""
    A = [(x + math.cos(i * math.pi / 14) * d, y + math.sin(i * math.pi / 14) * d) for i in range(28)]; B.tri("kit_enseigne", [r.p(a, b, .07) for a, b in A], r.z, [(.5 + .125 + (a - x) / d * .118, .75 + .125 - (b - y) / d * .118) for a, b in A])
    if not B.loin: B.tube([r.p(a, b, .05) for a, b in A + A[:1]], .10, PT, 6)
def abat_sons(B, C, side, x, y, w, h):
    """A belfry opening: round arch, sloping boards."""
    r = C.F[side]; H = (x - w / 2, y, x + w / 2, y + h); C.H[side].append(H)
    if B.loin: return B.boite(r, x - w / 2, x + w / 2, y, y + h, 0, .02, "kit_planches", "Z", 0, "x")
    tableau(B, r, H, PT, 0, .45); arc(B, r, H, w / 2 - .001, C.mur_, C.t, .45); n = max(4, round(h / .24)); B.boite(r, x - w / 2, x + w / 2, y, y + h, -.46, -.44, "kit_planches", "Z", 0, "x")
    for i in range(n if not B.moyen else n // 2): q = r.a(x, y + h * i / (n if not B.moyen else n // 2), -.36); B.face(q, [(-w / 2, 0, .24), (w / 2, 0, .24), (w / 2, .17, 0), (-w / 2, .17, 0)], "kit_planches", 0, "x"); B.face(q, [(w / 2, -.02, .24), (-w / 2, -.02, .24), (-w / 2, .15, 0), (w / 2, .15, 0)], "kit_planches", 0, "x")
    k = 9; yc = y + h - w / 2
    if not B.moyen:
        for i in range(k): an = math.pi * (i + .5) / k - math.pi / 2; u = R(r.p(x + math.sin(an) * w / 2, yc + math.cos(an) * w / 2, 0), r.x, r.y, r.z).rz(-an); e = math.pi * w / 2 / k / 2 + .008; B.boite(u, -e, e, 0, .28, -.01, .04, PT, "Z", 0, "x", .014, cz=.07)
        for s in (-1, 1): B.boite(r, *sorted((x + s * w / 2, x + s * (w / 2 + .22))), y, yc, -.01, .04, PT, "Z", 0, "y", .014, cz=.07)
    B.boite(r, x - w / 2 - .12, x + w / 2 + .12, y - .16, y, 0, .12, PT, "xXyYZ", 0, "x", .02)
def grande(B):
    """The church of the valley: tower in front, nave, short arms, round choir with five sides."""
    k = dict(mur=MO, pierre=PT, bas=-1.9, usure=.7, tb=9, g=random.Random(2)); s0 = .42
    N = Vaisseau(B, (-6, -9.5, 6, 3.5), .7, axe="y", HA=7.2, pente=1.02, ov=.45, og=.2, toit=A_, sag=.03, **k); T = Vaisseau(B, (-9.2, 3.5, 9.2, 9.2), .7, axe="x", HA=7.6, pente=1.15, ov=.4, og=.25, toit=A_, sag=.02, **k); O = Vaisseau(B, (-3, -15.5, 3, -9.5), .7, axe="x", HA=22.4, plat=True, **k)
    for y in (-7.4, -4.6, -1.8, 1.0):
        for sd in "ew": baie(B, N, sd, N.f(sd, y), 2.6, 1.05, 3.1, .7)
    for x in (-6.2, 6.2): baie(B, T, "s", x, 2.6, 1.05, 3.4, .7); baie(B, T, "n", -x, 2.6, 1.05, 3.4, .7)
    for sd in "ew": baie(B, T, sd, 0, 5.2, 1.5, 3.0, .7); portail(B, T, sd, T.f(sd, 6.), s0, 1.4, 2.75, .7)
    portail(B, O, "s", 0, s0, 1.8, 3.4, .7); baie(B, O, "s", 0, 6.2, 1.2, 2.6, .7); [baie(B, O, sd, 0, 6.2, .8, 2.2, .7) for sd in "ew"]; [abat_sons(B, O, sd, x, 16.4, 1.15, 3.6) for sd in "snew" for x in (-1.15, 1.15)]
    N.bati(s0, 7.2, sans=("n",), arcades={"s": (-1.6, 1.6, 4.6)}, sans_dedans=("n",)); T.bati(s0, 7.6, arcades={"s": (-4.9, 4.9, 7.0), "n": (-3.1, 3.1, 6.6)}); O.bati(s0, 6.6, arcades={"n": (-1.6, 1.6, 4.6)})
    N.coins(h=.36); T.coins(h=.36); O.coins(h=.55, haut=22.3); [c.soubassement(1.0, PT, e=.10) for c in (N, T, O)]
    for y in (-8.9, -6.0, -3.2, -.4, 2.4):
        for sd in "ew": contrefort(B, N.F[sd], N.f(sd, y), .7, 6.2, .95, -1.9)
    for x in (-2.6, 2.6):
        for sd in "sew": sd == "s" and contrefort(B, O.F[sd], x, .8, 11.5, 1.0, -1.9); sd != "s" and x * (1 if sd == "e" else -1) < 0 and contrefort(B, O.F[sd], x, .8, 11.5, .8, -1.9)
    # choir with five sides
    P = [(-3.75, 9.2), (-3.75, 11.7), (-2.0, 14.3), (2.0, 14.3), (3.75, 11.7), (3.75, 9.2)][::-1]; hc = 6.4; top = np.array([0, 9.4, 11.2])
    for i, ((ax, ay), (bx, by)) in enumerate(zip(P, P[1:])):
        L = math.hypot(bx - ax, by - ay); d = np.array([(bx - ax) / L, (by - ay) / L, 0]); r = R(((ax + bx) / 2, (ay + by) / 2, 0), d, (0, 0, 1)); C = Corps.__new__(Corps); C.F = {"s": r}; C.H = {"s": []}; C.murs_ = {}; C.mur_, C.t = MO, 0; C.dedans_ = {"s": []}
        baie(B, C, "s", 0, 2.8, 1.0, 3.0, .6); mur(B, r, -L / 2, L / 2, -1.9, hc, MO, 0, C.H["s"]); B.bute(r.P([(-L / 2, -1.9, 0), (L / 2, -1.9, 0), (L / 2, hc, 0), (-L / 2, hc, 0)])); q = R(r.p(0, 0, -.6), -r.x, r.y); w = L / 2 - (.2 if i in (0, 4) else .30)
        if not B.loin and not B.moyen: mur(B, q, -w, w, .74, 6.2, CR, 0, C.dedans_["s"], [], .9); coin(B, r, -L / 2, 1, 0, hc, PT, h=.36, l0=.34, l1=.24); coin(B, r, L / 2, -1, 0, hc, PT, h=.36, l0=.34, l1=.24); B.bute(q.P([(-w, 0, 0), (w, 0, 0), (w, 6, 0), (-w, 6, 0)]))
        B.boite(r, -L / 2 - .05, L / 2 + .05, hc - .22, hc, 0, .16, PT, "xXyYZ", 0, "x", .02); B.boite(r, -L / 2 - .04, L / 2 + .04, -1.9, 1.0, 0, .10, PT, "xXYZ", 0, "x", .02); m_ = r.p(0, hc + .02, .38); u = top - m_; u -= d * (u @ d); l = np.linalg.norm(u); rt = R(m_, d, u / l); rt = rt if rt.z[2] > 0 else R(m_, -d, u / l); e = L / 2 + .16; tx = (top - m_) @ rt.x; tuiles(B, rt, [(-e, 0), (e, 0), (tx, l)], A_, .6); nappe(B, rt, [(-e, 0), (e, 0), (tx, l)], -.05, "kit_planches", False, 3.); B.bute(rt.P([(-e, 0, 0), (e, 0, 0), (tx, l, 0)])); B.loin or faitiere(B, rt.p(-e, 0, .03), top + [0, 0, .04], A_)
        if 0 < i: contrefort(B, R((ax, ay, 0), np.cross((0, 0, 1.), (lambda v: v / np.linalg.norm(v))(np.array([ax, ay - 10.2, 0]))) , (0, 0, 1)), 0, .55, 5.2, .7, -1.9)
    dalle(B, -5.3, -9.5, 5.3, 3.5, s0); dalle(B, -8.5, 3.5, 8.5, 8.5, s0); dalle(B, -2.3, -14.8, 2.3, -9.5, s0); dalle(B, -3.3, 8.5, 3.3, 13.7, .74)
    if not B.loin and not B.moyen: B.boite(R((0, 8.5, 0), (1, 0, 0), (0, 0, 1)), -3.3, 3.3, s0, .74, -.02, .02, PT, "Z", 0, "x"); [B.boite(R((0, 8.2, 0), (1, 0, 0), (0, 0, 1)), -3.0, 3.0, s0, .58, 0, .32, PT, "xXYZ", 0, "x", .012)]; B.bute([(-3.1, 7.86, s0), (3.1, 7.86, s0), (3.1, 8.52, .74), (-3.1, 8.52, .74)])
    voute(B, -5.3, 5.3, -9.5, 3.55, 5.72, 1.9); voute(B, -8.5, 8.5, 4.2, 8.5, 5.9, 1.9, "x"); voute(B, -3.35, 3.35, 8.6, 13.7, 5.6, 1.3); 
    if not B.loin and not B.moyen: B.face(SOL.a(0, 0, 6.6), [(-2.3, -9.5), (2.3, -9.5), (2.3, -14.8), (-2.3, -14.8)][::1], "kit_planches")
    bande(O, 11.6, .22, .10); bande(O, 15.6, .20, .08); corniche(O, 22.1, s=.26); [cadran(B, O.F[sd], 0, 13.7, .95) for sd in "snew"]; fleche(B, 0, -12.5, 6., 22.5, 11.0)
    for C, a in ((N, 1), (T, 1)): C.toit(descentes={C.A: [], C.Bs: [], **{q: [] for q in "snew" if q not in (C.A, C.Bs)}}, rive="kit_zinc", pannes=False)
    for sd in "ew": lanterne(B, T.F[sd], T.f(sd, 6.) + 1.6, 3.0)
    return (-9.2, -15.5, 9.2, 14.3)
def chapelle(B):
    """A low mountain chapel: long, thick walls, a bell in an arch of stone on the gable."""
    s0 = .05; C = Vaisseau(B, (-8.2, -2.95, 8.2, 3.05), .6, axe="x", HA=2.75, pente=.82, ov=.42, og=.22, toit=A_, sag=.09, usure=1.4, mur=MO, pierre=PT, bas=-2.4, tb=9, g=random.Random(5)); portail(B, C, "s", -2.39, s0, 1.16, 2.2, .6, 1); portail(B, C, "s", 3.36, s0, 1.16, 2.2, .6, 1); [baie(B, C, "s", x, 1.05, .6, 1.25, .6) for x in (-5.6, .5, 5.9)]; [baie(B, C, "n", x, 1.05, .6, 1.25, .6) for x in (-5.6, -1.9, 1.9, 5.6)]; baie(B, C, "w", 0, 1.3, .8, 1.9, .6); baie(B, C, "e", 0, 3.0, .7, 1.0, .6)
    C.bati(s0, 2.72); C.coins(h=.34); [contrefort(B, C.F[sd], x, .6, 2.1, .6, -2.4) for sd in "sn" for x in ((-7.5, 7.5) if sd == "s" else (-7.6, 0., 7.6))]; dalle(B, -7.6, -2.35, 7.6, 2.45, s0)
    if not B.loin and not B.moyen:                           # open timber inside: planks on the slopes, trusses
        for g in (-1, 1): L = math.hypot(2.7, 2.7 * .82); r = R((0, .05 + g * -2.7, 2.62), (g * 1., 0, 0), (0, g * 1 / math.hypot(1, .82), .82 / math.hypot(1, .82))); nappe(B, r, [(-7.6, 0), (7.6, 0), (7.6, L), (-7.6, L)], 0, "kit_planches", False, 1.6)
        for x in np.arange(-6., 6.1, 2.4): poutre(B, (x, -2.4, 2.75), (x, 2.5, 2.75), .09, dur=False); [poutre(B, (x, .05 + g * 2.45, 2.75), (x, .05, 4.72), .08, dur=False) for g in (-1, 1)]; poutre(B, (x, .05, 2.8), (x, .05, 4.6), .07, dur=False)
        for x, g in ((-7.6, 1), (7.6, -1)): r = R((x, .05, 0), (0, g * -1, 0), (0, 0, 1)); r = R(r.o, (0, -g, 0), (0, 0, 1)); mur(B, R(r.o, r.x if (np.cross(r.x, r.y) @ [g, 0, 0]) > 0 else -r.x, r.y), -2.4, 2.4, 2.7, 4.9, CR, 0, [], [(.82, 1, 4.70), (-.82, 1, 4.70)], .9)
    C.toit(gout=False, rive="kit_zinc", pannes=False); z = C.Z; r = R((7.85, .05, 0), (0, 1, 0), (0, 0, 1))
    for a, b in ((-.75, -.38), (.38, .75)): B.boite(r, a, b, z - .9, z + 1.25, -.25, .25, MO, "xXzZ", 0, None, 0, (0, 0))
    B.boite(r, -.85, .85, z + 1.25, z + 1.42, -.32, .32, PT, "xXyYzZ", 0, "x", .02); B.boite(r, -.75, .75, z - .95, z - .8, -.3, .3, PT, "xXyYzZ", 0, "x"); [tuiles(B, R((7.85, .05 + g * .9, z + 1.40), (-g * 1., 0, 0), (0, -g * .8, .6)), [(-.42, 0), (.42, 0), (.42, 1.12), (-.42, 1.12)], A_) for g in (-1, 1)]; B.loin or B.tour((7.85, .05, z + .28), [(.0, .62), (.08, .60), (.13, .45), (.16, .2), (.24, .0), (.22, -.02)], "kit_fer", 10); q = R((7.85, .05, z + 2.05), (0, 1, 0), (0, 0, 1)); B.boite(q, -.03, .03, 0, .8, -.03, .03, "kit_fer"); B.boite(q, -.22, .22, .48, .54, -.03, .03, "kit_fer")
    return (-8.2, -2.95, 8.2, 3.05)
def oratoire(B):
    """The old chapel by the stream: plastered walls, a tile roof, a slim bell tower at the back."""
    k = dict(pierre=PT, bas=-2.4, usure=2.2, tb=9, toit=V_, g=random.Random(8)); s0 = .10; N = Vaisseau(B, (-3.2, -4.85, 2.3, 1.7), .5, axe="y", HA=6.0, pente=.62, ov=.4, og=.45, sag=.10, mur=CU, t=12, **k); O = Vaisseau(B, (-2.6, 1.4, 1.6, 5.35), .5, axe="y", HA=4.9, pente=.6, ov=.35, og=.35, sag=.05, mur=CU, t=12, **k); S = Vaisseau(B, (1.4, 2.6, 3.7, 5.3), .45, axe="x", HA=2.55, pente=.5, ov=.3, og=.25, sag=.03, mur=MO, **k); T = Vaisseau(B, (-4.3, 3.0, -2.5, 4.8), .4, axe="x", HA=9.2, plat=True, mur=MO, **k)
    portail(B, N, "s", N.f("s", -.51), s0, 1.16, 2.35, .5); baie(B, N, "s", N.f("s", -.51), 3.75, .85, 1.35, .5); [baie(B, N, sd, N.f(sd, y), 2.6, .75, 1.9, .5) for sd in "ew" for y in (-3.1, -.4)]; baie(B, O, "n", 0, 2.3, .8, 1.8, .5); baie(B, S, "e", 0, 1.0, .5, .9, .45); [abat_sons(B, T, sd, 0, 7.0, .8, 1.7) for sd in "snew"]
    N.bati(s0, 5.9, arcades={"n": (N.f("n", 1.0), N.f("n", -2.0), 4.4)}); O.bati(s0, 4.8, sans=("s",), sans_dedans=("s",), arcades={"e": (O.f("e", 3.2), O.f("e", 4.2), 2.25)}); S.bati(s0, 2.5, sans=("w",), sans_dedans=("w",)); T.bati(s0, 0.2, sans_dedans="snew"); N.coins(h=.33); T.coins(h=.33, haut=9.1); [c.soubassement(.7, MO) for c in (N, O, S)]
    dalle(B, -2.7, -4.35, 1.8, 1.75, s0); dalle(B, -2.1, 1.2, 1.7, 4.85, s0); dalle(B, 1.1, 3.0, 3.25, 4.85, s0); voute(B, -2.7, 1.8, -4.35, 1.2, 4.0, 1.7); voute(B, -2.1, 1.1, 1.2, 4.85, 3.4, 1.2); 
    if not B.loin and not B.moyen: B.face(SOL.a(0, 0, 2.5), [(1.3, 4.9), (3.3, 4.9), (3.3, 3.0), (1.3, 3.0)], "kit_planches", 0, "x")
    for c in (N, O, S): c.toit(gout=c is N, descentes={c.A: [1], c.Bs: []}, casse=c.A)
    corniche(T, 8.95, s=.16, modillons=0); fleche(B, -3.4, 3.9, 1.8, 9.3, 1.4, V_, croix=False); cadran(B, N.F["s"], N.f("s", -.51), 6.15, .42); return (-3.2, -4.85, 2.3, 5.35)
def ruine_eglise(B):
    """What the old war left of the church of the upper village: walls, half a tower, an arch against the sky."""
    s0 = .12; e = .7; P = dict(w=(-6.3, -11.9, 13.3), e=(6.3, -11.9, 13.3)); C = Corps.__new__(Corps); C.F = dict(e=R((6.3, .7, 0), (0, 1, 0), (0, 0, 1)), w=R((-6.3, .7, 0), (0, -1, 0), (0, 0, 1)), n=R((0, 13.3, 0), (-1, 0, 0), (0, 0, 1)), s=R((0, -11.9, 0), (1, 0, 0), (0, 0, 1)))
    for k, (sd, r) in enumerate(C.F.items()):
        L = 12.6 if sd in "ew" else 6.3; g = 1 if sd == "e" else -1; tr = []
        if sd in "ew": tr = [(g * (y - .7) - .75, 3.0, g * (y - .7) + .75, 6.6) for y in (-8.6, -5.0, 2.6, 6.2, 9.8)] + [(g * (-2 - .7) - .8, s0 - .02, g * (-2 - .7) + .8, 3.1)]
        elif sd == "n": tr = [(-1.0, 2.6, 1.0, 6.8), (-4.4, 2.6, -3.2, 5.6), (3.2, 2.6, 4.4, 5.6)]
        else: tr = [(-1.7, s0 - .02, 1.7, 4.6)]
        h = (lambda x, g=g: 5.6 + 4.4 * bruit1(x * .55, .7 + g) - 2.2 * math.exp(-((x * g - 1.) / 2.2) ** 2)) if sd in "ew" else (lambda x: 4.6 + 6.2 * max(0, 1 - abs(x) / 6.6) + 1.6 * bruit1(x, 2.2)) if sd == "n" else (lambda x: 7.2 + 1.6 * bruit1(x, 4.))
        mur_casse(B, r, -L, L, -1.5, h, e, MO, CU, 0, tr, .5)
        for a, b, c, d in tr:                                # the round heads of the openings, as far as the wall is there
            if h((a + c) / 2) > d + .3 and not B.loin: arc(B, r, (a, b, c, d), min((c - a) / 2 - .001, d - b - .8), MO, 0, e); q = R(r.p(0, 0, -e), -r.x, r.y); arc(B, q, (-c, b, -a, d), min((c - a) / 2 - .001, d - b - .8), CU, 0, .001)
            for s in (-1, 1):
                y0 = max(b, -.1); lim = d - (c - a) / 2; i = 0
                while y0 < lim - .1 and not B.loin and not B.moyen: z = min(lim, y0 + .36); l = .32 if i % 2 else .2; u, v = (a - l, a) if s < 0 else (c, c + l); h((u + v) / 2) > z + .1 and B.boite(r, u, v, y0 + .003, z - .003, -.01, .03, PT, "Z", 0, "x", .014, cz=.06); y0 = z; i += 1
            b > 1 and B.boite(r, a - .1, c + .1, b - .12, b + .01, -e, .1, PT, "xXyYZ", 0, "x", .015)
    for sd in "ew": g = 1 if sd == "e" else -1; [contrefort(B, C.F[sd], g * (y - .7), .8, 5.2, .9, -1.5) for y in (-10.4, -6.8, -3.4, .4, 4.4, 8.0, 11.8)]
    # tower: three sides stand
    T = dict(s=R((0, -17.1, 0), (1, 0, 0), (0, 0, 1)), w=R((-3, -14.5, 0), (0, -1, 0), (0, 0, 1)), e=R((3, -14.5, 0), (0, 1, 0), (0, 0, 1)))
    for k, (sd, r) in enumerate(T.items()):
        L = 3. if sd == "s" else 2.6; h = {"s": lambda x: 15.6 + 1.6 * bruit1(x, 1.) - (4.5 if x > 1.6 else 0), "w": lambda x: 16.2 + 1.2 * bruit1(x, 3.), "e": lambda x: 9.4 + 2.6 * bruit1(x, 2.) - x * 1.2}[sd]; tr = [(-1.1, s0 - .02, 1.1, 4.0), (-.6, 11.2, .6, 14.2)] if sd == "s" else [(-.5, 11.2, .5, 14.0)] if sd == "w" else []
        mur_casse(B, r, -L, L, -1.5, h, e, MO, MO, 0, tr, .5)
        for a, b, c, d in tr:
            if not B.loin: arc(B, r, (a, b, c, d), (c - a) / 2 - .001, MO, 0, e); q = R(r.p(0, 0, -e), -r.x, r.y); arc(B, q, (-c, b, -a, d), (c - a) / 2 - .001, MO, 0, .001)
    marches(B, T["s"], 0, 2.8, s0, sous=2); dalle(B, -5.6, -11.9, 5.6, 12.6, s0); dalle(B, -2.3, -16.4, 2.3, -11.9, s0)
    if B.moyen or B.loin: B.face(SOL.a(0, 0, s0), [(-5.6, -11.9), (5.6, -11.9), (5.6, 12.6), (-5.6, 12.6)], "kit_pierre_seuil")
    for o, rx, ry, h in (((-4.0, 5.6), 1.4, 1.9, 1.0), ((4.2, -5.6), 1.3, 1.6, .9), ((3.9, 8.6), 1.5, 1.4, .8), ((-4.2, -8.8), 1.2, 1.4, .7), ((-7.8, 1.6), .9, 1.6, .6)): tas(B, (*o, s0 if abs(o[0]) < 6 else -.1), rx, ry, h, (MO, PT))
    for a, b in (((-5.4, 10.8, 6.2), (-1.6, 8.9, .3)), ((5.4, 2.8, 5.6), (2.0, 4.6, .3)), ((-5.5, -3.8, 5.4), (-2.6, -6.3, .3)), ((-5.6, 11.6, 6.9), (5.6, 11.6, 6.9)), ((-5.5, 11.6, 6.9), (0, 11.6, 10.6)), ((5.5, 11.6, 6.9), (0, 11.6, 10.6))): poutre(B, a, b, .13)
    return (-6.3, -17.1, 6.3, 13.3)
ENTREES = dict(eglise_val_01=[(0, -15.5, "s", .42), (9.2, 6., "e", .42), (-9.2, 6., "w", .42)], chapelle_val_01=[(-2.39, -2.95, "s", .05), (3.36, -2.95, "s", .05)], chapelle_val_02=[(-.51, -4.85, "s", .10)], eglise_val_02=[(0, -17.1, "s", .12), (6.3, -2., "e", .12), (-6.3, -2., "w", .12)])
BUTS = dict(eglise_val_01=[(0, -6, .42), (0, 6, .42), (0, 11, .74), (4.6, 2, .42)], chapelle_val_01=[(-6.6, 1.5, .05), (6.8, 1, .05)], chapelle_val_02=[(-.5, 3, .10), (2.4, 3.8, .10)], eglise_val_02=[(0, 9, .12), (0, -8, .12)])
E_ = dict(eglise_val_01=("eglise", grande), chapelle_val_01=("chapelle", chapelle), chapelle_val_02=("chapelle_lierre", oratoire), eglise_val_02=("eglise_creuse", ruine_eglise))
def fait_eglise(nom, vite=False):
    t0 = time.time(); ep(.35); P = Paquet(); a = dict(parts={}, lamps=[], plein=1); N = {}; vieux, f = E_[nom]
    for couche, loin, moyen in (("near", 0, 0), ("moyen", 0, 1), ("far", 1, 0)):
        B = Bati(1, bool(loin), bool(moyen)); pied = f(B); K, coul = couleurs(B, 7, 4 if vite else 18 if couche == "near" else 12); a["parts"][couche] = [P.part(m, T, coul[(l, m)]) for (l, m), T in sorted(K.items(), key=lambda q: q[0][1])]; N[couche] = sum(p["i"] // 3 for p in a["parts"][couche])
        if couche == "near": col = np.array(B.col, np.float32); Q = np.concatenate([v[..., :3].reshape(-1, 3) for v in K.values()]); print({m: len(v) for (l, m), v in K.items() if len(v) > 2500})
    a["col"] = dict(n=len(col), p=P.store(col.reshape(-1))); a["pied"] = list(pied); a["entrees"] = ENTREES[nom]; P.butin[nom] = BUTS[nom]; a["taille"] = [round(float(v), 2) for v in (*Q.min(0), *Q.max(0))]; P.assets[nom] = a; P.ecrit(f"{SORTIE}/{nom}", MATS); print(f"FAIT {nom} ({vieux}) near {N['near']} middle {N['moyen']} far {N['far']} col {len(col)} size {a['taille']} {len(P.blob) / 1e6:.2f} Mo {time.time() - t0:.0f} s", flush=True)
if __name__ == "__main__":
    for n in [v for v in sys.argv[1:] if v != "vite"] or E_:
        try: fait_eglise(n, "vite" in sys.argv)
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-800:], flush=True)
