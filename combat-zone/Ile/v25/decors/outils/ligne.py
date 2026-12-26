"""The line of Montambre: true rails, sleepers, ballast with weeds (same pieces, same places as today), the siding of km 0.5, the halt of Val-Cendré, points, buffer stop, signals."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from meubles import *
import voie_2 as voie, rail as RL
from carte import sol as SOL_
J = json.load(open(S + "/v17/carte2/fab/terrain.json")); VT = voie.Track(J); at, side, d = VT.at, VT.side, VT.d; CROSS = VT.cross; P2 = json.load(open(S + "/v17/carte2/fab/plan2.json")); va, vb = [np.array(p, float) for p in P2["viaduc"]]; vk = float(d[np.hypot(*(VT.R[:, :2] - (va + vb) / 2).T).argmin()]); B0, B1 = vk - 66, vk + 66; UP = np.array((0, 0, 1.)); PART = 48.; RJ = json.load(open(S + "/v17/carte2/fab/rail.json"))
RAIL = [(-.07, .172), (.07, .172), (.07, .182), (.012, .200), (.012, .285), (.036, .298), (.036, .322), (.028, .331), (-.028, .331), (-.036, .322), (-.036, .298), (-.012, .285), (-.012, .200), (-.07, .182)]
GR = [(.518, .598), (.842, .908), (.918, .992), (.012, .112), (.518, .598), (.842, .908)]
def gravel(s): k = VT.ballast(s); xt, zt, xo = 1.6 + .5 * k, .10 + .15 * k, 2.5 + .5 * k; return (2.66, -.30, 2.62, .06) if B0 < s < B1 else (xo, -.35, xt, zt)
def rails(b, P, V, us=.35, e=(-.76, .76), dz=0.):
    """P: places of the axis, V: to the left."""
    for x in e:
        L = [p + v * x + UP * dz for p, v in zip(P, V)]
        if b.loin: b.suit([(-.036, .17), (.036, .17), (.036, .33), (-.036, .33)], L, "dec_lisse", bouts=False, t=ACIERM, us=.6); continue
        b.suit([q for q in RAIL if q[1] < .325], L, "dec_lisse", ferme=False, t=ACIERM, us=.85, sa=.5, lisse=50); b.suit([(-.028, .3305), (.028, .3305)][::-1], L, "dec_lisse", ferme=False, t=ACIER, us=.0, sa=0)
        [b.suit([a, c][::-1], L, "dec_lisse", ferme=False, t=ACIER, us=.1, sa=.05) for a, c in (((.028, .3305), (.036, .3215)), ((-.036, .3215), (-.028, .3305)))]
def traverse(b, c, v, L=1.28, us=.5, xs=(-.76, .76)):
    a = math.degrees(math.atan2(v[1], v[0])); r = b.r
    with b(T(*c), Rz(a + r.uniform(-.8, .8))):
        b.box(-L + r.uniform(-.04, .04), L + r.uniform(-.04, .04), -.12, .12, .0, .172, "dec_poutre", 0, "xXyYZ", fil=0, us=us * r.uniform(.6, 1.5), sa=.4)
        for x in xs:
            b.box(x - .13, x + .13, -.075, .075, .170, .186, "dec_lisse", 0, "xXyYZ", t=ACIERM, us=.9)
def lit(b, S_, P, V, G, gauche=None):
    """The bed of stones, a little uneven."""
    m = 9; r = np.random.default_rng(int(S_[0]) + 3)
    for i in range(len(S_) - 1):
        pass
    Q, U, X = [], [], []
    for s, p, v in zip(S_, P, V):
        xo, zo, xt, zt = G(s); zg = zo if gauche is None else gauche; L = [(xo * 1.0, zg), (xt + (xo - xt) * .35, zt + (zg - zt) * .22), (xt, zt), (xt * .55, zt + .012), (0, zt), (-xt * .55, zt + .012), (-xt, zt), (-xt - (xo - xt) * .35, zt + (zo - zt) * .22), (-xo, zo)]
        for k, (x, z) in enumerate(L): n = (r.random() - .5) * (.07 if k in (1, 2, 6, 7) else .02 if k in (3, 4, 5) else .10) * (0 if xo - xt < .2 or VT.ballast(s) > .4 else 1); Q.append(p + v * x + UP * (z + n * (1 if k not in (0, 8) else 0))); U.append((x / 3, s / 3))
    n = len(S_)
    for i in range(n - 1):
        for k in range(m - 1): a = i * m + k; X += [(a, a + m, a + m + 1), (a, a + m + 1, a + 1)]
    Q = np.array(Q); X = np.array(X); N = np.zeros_like(Q); F = np.cross(Q[X[:, 1]] - Q[X[:, 0]], Q[X[:, 2]] - Q[X[:, 0]])
    if F[:, 2].sum() < 0: X = X[:, ::-1]; F = -F
    for k in range(3): np.add.at(N, X[:, k], F)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); us = [(.25 if k % 8 else .7) for i in range(n) for k in range(m)]; b.tri("dec_ballast", Q, N, U, X, STRAT, us, 0); b.bute(Q, X)
def pierres(b, P, V, S_, n, G, bord=1.0):
    if b.loin: return
    for _ in range(n): i = b.r.randrange(len(P) - 1); t = b.r.random(); p = P[i] * (1 - t) + P[i + 1] * t; xo, zo, xt, zt = G(S_[i]); e = b.r.choice((-1, 1)); q = b.r.random(); x = xt - .3 + (xo - xt + .5) * q; z = zt + (zo - zt) * max(0, min(1, (x - xt) / max(xo - xt, .01))); r_ = b.r.uniform(.022, .055); b(T(*(p + V[i] * e * x + UP * (z + r_ * .3))), Rz(b.r.random() * 360), E(1, .75, .7)).__enter__(); b.tour([(0, -r_ * .6), (r_, 0), (0, r_)], "dec_ballast", 5, lisse=5, us=.1, t=STRAT); b.__exit__()
def troncon(n):
    def f(b):
        a, e = n * PART, min(d[-1], (n + 1) * PART); c = at((a + e) / 2); b.M = T(*-c); pas = 2 if not b.loin else 4; more = [q[2] + k for q in CROSS for k in np.arange(-10, 10.1, .5 if not b.loin else 2)] + [B0 - .8, B0, B0 + .01, B1 - .01, B1, B1 + .8]; S_ = np.array(sorted(set(np.linspace(a, e, max(2, int((e - a) / pas) + 1)).round(3)) | {round(float(k), 3) for k in more if a < k < e})); P, V = [at(s) for s in S_], [side(s) for s in S_]; lit(b, S_, P, V, gravel); rails(b, P, V)
        if not b.loin:
            for s in np.arange(a + .3, e, .62):
                if VT.ballast(s) <= .75: traverse(b, at(s), side(s))
            for x in (-.76, .76):                                # a joint each 12 m, with its fish plates
                for s in np.arange(a + 6, e, 12): p, v = at(s), side(s); b(T(*(p + v * x)), Rz(math.degrees(math.atan2(v[1], v[0])))).__enter__(); [b.box(k * .018 - .008, k * .018 + .008, -.30, .30, .205, .28, "dec_lisse", .003, t=ACIERM, us=.9) for k in (-1, 1)]; [boulon(b, k * .028, y, .243, .011, "x" if k > 0 else "X") for k in (-1, 1) for y in (-.2, -.07, .07, .2)]; b.box(-.0365, .0365, -.004, .004, .28, .3315, "dec_lisse", t=NOIR); b.__exit__()
            if not (B0 - 2 < (a + e) / 2 < B1 + 2): pierres(b, P, V, S_, 130, gravel)
        L = []; r = b.r
        for _ in range(46 if not b.loin else 0):
            s = r.uniform(a + .5, e - .5)
            if VT.ballast(s) > .2 or B0 - 3 < s < B1 + 3: continue
            k = r.random(); x = r.choice((-1, 1)) * (r.uniform(1.75, 2.35) if k < .8 else r.uniform(.05, .55)); xo, zo, xt, zt = gravel(s); q = at(s) + side(s) * x + UP * (zt + (zo - zt) * max(0, (abs(x) - xt) / (xo - xt)) - .02); L.append((*q, r.uniform(.45, 1.05) if k < .8 else r.uniform(.3, .5), r.choice(("herbe", "herbe", "herbe", "pissenlit", "dock"))))
        herbes(b, L)
        for q in CROSS:                                          # the deck of the crossings, as today: level with the rails and the road
            if not a <= q[2] < e: continue
            G = random.Random(int(q[2])); I_ = [-.675, -.405, -.135, .135, .405, .675]; O_ = [.845, 1.08, 1.315, 1.55, 1.785, voie.DECK]
            for k, (x0, x1) in enumerate(list(zip(I_, I_[1:])) + [(u * x, u * y) for u in (-1, 1) for x, y in zip(O_, O_[1:])]):
                x0, x1 = min(x0, x1) + .006, max(x0, x1) - .006; (a0, a1), (b0, b1) = VT.edges(q, x0), VT.edges(q, x1); N_ = max(2, int(math.ceil((max(a1, b1) - min(a0, b0)) / 1.2))); z = voie.TOP - G.random() * .006; K = [((a0 + (a1 - a0) * i / N_), (b0 + (b1 - b0) * i / N_)) for i in range(N_ + 1)]; Q = [(at(p) + side(p) * x0 + UP * z, at(p_) + side(p_) * x1 + UP * z) for p, p_ in K]; w = G.random()
                for i in range(N_): (k0, l0), (m0, n0) = Q[i], Q[i + 1]; b.poly("dec_planches", [l0, k0, m0, n0], (0, 0, 1), [(u_ / 2 + w, v_ / 2) for u_, v_ in ((x1, K[i][1] - a0), (x0, K[i][0] - a0), (x0, K[i + 1][0] - a0), (x1, K[i + 1][1] - a0))], us=.55, sa=.6); b.bute([l0, k0, m0, n0])
                for (k0, l0) in (Q[0], Q[-1]): b.poly("dec_planches", [k0 - UP * .10, l0 - UP * .10, l0, k0], None, two=True, us=.6)
                for i in range(N_ + 1):
                    if i % 2 == k % 2 and not b.loin: p = (K[i][0] + K[i][1]) / 2 + (.14 if i == 0 else -.14 if i == N_ else 0); h = at(p) + side(p) * (x0 + x1) / 2 + UP * (z + .001); boulon(b, *h, .013)
            for u in (-1, 1):
                x0, x1 = u * voie.DECK, u * (voie.DECK + .16); (a0, a1), (b0, b1) = VT.edges(q, x0), VT.edges(q, x1); K = 6
                for i in range(K): j, l = i / K, (i + 1) / K; k = [a0 + (a1 - a0) * j, b0 + (b1 - b0) * j, b0 + (b1 - b0) * l, a0 + (a1 - a0) * l]; P_ = [at(k[0]) + side(k[0]) * x0 + UP * voie.TOP, at(k[1]) + side(k[1]) * x1 + UP * .255, at(k[2]) + side(k[2]) * x1 + UP * .255, at(k[3]) + side(k[3]) * x0 + UP * voie.TOP]; b.poly("dec_planches", P_ if u < 0 else P_[::-1], None, us=.6); b.bute(P_ if u < 0 else P_[::-1])
    return f
# ---------- the siding, to the right of the line (south), 4.4 m from it, from s = 498 to the points at 562 ----------
SG0, SG1, SG2, DEC = 500., 540., 564., -4.4
def dec(s): t = min(1, max(0, (SG2 - s) / (SG2 - SG1))); return DEC * (t * t * t * (t * (6 * t - 15) + 10))
def axe(s): return at(s) + side(s) * dec(s)
def cap(s): a, c = axe(s - .5), axe(s + .5); t = (c - a)[:2]; t /= np.linalg.norm(t); return np.array((-t[1], t[0], 0))
CG = at(530.)
def garage(b):
    b.M = T(*-CG); S_ = np.linspace(SG0, SG2, 65 if not b.loin else 17); P, V = [axe(s) for s in S_], [cap(s) for s in S_]; G = lambda s: (2.5, -.9 if s < SG1 + 6 else -.4, 1.6, .10 if s < SG1 + 6 else .088)
    k = int(np.argmax(S_ > SG1 + 17)); lit(b, S_[:k + 1], P[:k + 1], V[:k + 1], G, .03)
    R0 = [i for i, s in enumerate(S_) if s < SG2 - 1.2]; i1 = R0[-1] + 1
    rails(b, P[:i1], V[:i1], .6, (-.76,), -.001); j = next(i for i, s in enumerate(S_) if s > SG2 - 1.2) ; rails(b, P[:i1], V[:i1], .6, (.76,), -.001)
    if not b.loin:
        for s in np.arange(SG0 + .3, SG2 - .5, .62):
            o = abs(dec(s))
            if o > 2.75: traverse(b, axe(s), cap(s), us=.7)
            elif o > .35: q = at(s) + side(s) * dec(s) * .5; traverse(b, q + UP * .003, side(s), 1.30 + o / 2, .6, ())
        # check rails, frog, points lever
        for s0, s1, x, m in ((547.6, 551.2, .67, 0), (546.8, 550.4, -.67, 1)): L = [((at(s) + side(s) * x) if m == 0 else (axe(s) + cap(s) * x)) for s in np.linspace(s0, s1, 6)]; b.suit([(-.03, .18), (.03, .18), (.03, .335), (-.03, .335)], L, "dec_lisse", t=ACIERM, us=.6)
        q = at(561.5) - side(561.5) * 2.35; a = math.degrees(math.atan2(side(561.5)[1], side(561.5)[0]))
        with b(T(*q), Rz(a)): levier(b)
        b.tube([at(561.5) - side(561.5) * 2.2 + UP * .13, at(561.5) - side(561.5) * .6 + UP * .13], .018, "dec_lisse", 6, t=ACIERM, us=.6); pierres(b, P[:k], V[:k], S_, 150, G)
    r = b.r; L = []
    for _ in range(120 if not b.loin else 0): s = r.uniform(SG0 + .3, SG1 + 6); x = r.uniform(-2.3, 2.3); L.append((*(axe(s) + cap(s) * x + UP * (.10 - max(0, abs(x) - 1.6) * .9 - .02)), r.uniform(.4, 1.1), r.choice(("herbe", "herbe", "herbe", "dock", "pissenlit", "ortie"))))
    herbes(b, L); M = vers2(axe(SG0 + .6), cap(SG0 + .6))
    with b(M): heurtoir(b)
def vers2(p, v): return T(*p) @ Rz(math.degrees(math.atan2(v[1], v[0])) + 180)          # x to the right, y forward along the line (towards the growing s)
def levier(b):
    b.box(-.30, .30, -.22, .22, -.1, .22, "dec_poutre", .012, fil=0, us=.5); b.box(-.10, .10, -.14, .14, .22, .34, "dec_peint", .02, t=GRISF, us=.5); b(T(0, 0, .30), Ry(-32)).__enter__(); b.tube([(0, 0, 0), (0, 0, .78)], .016, "dec_peint", 8, t=JAUNE, us=.4); b.boule(.03, "dec_peint", 8, 4, t=NOIR); b(T(.0, 0, .55), Rx(90)).__enter__(); b.tour([(0, -.03), (.12, -.03), (.12, .03), (0, .03)], "dec_peint", 14, t=NOIR); b.__exit__(); b.__exit__(); b.tube([(0, .1, .3), (0, .1, 1.15)], .014, "dec_lisse", 6, t=GALVA); b(T(0, .1, 1.2)).__enter__(); b.box(-.14, .14, -.006, .006, -.10, .10, "dec_peint", .004, t=BLANC, us=.4); b.box(-.10, .10, -.009, .009, -.02, .02, "dec_peint", 0, t=NOIR); b.__exit__(); b.bloc(-.3, .3, -.2, .2, 0, .9)
def heurtoir(b):
    """A buffer stop of old rails, its red and white beam; y forward: the wagons come from +y."""
    for x in (-.76, .76): b.tube([(x, -1.6, .0), (x, -.05, 1.42)], .06, "dec_peint", 6, t=NOIR, us=.7); b.tube([(x, .12, .1), (x, .02, 1.5)], .06, "dec_peint", 6, t=NOIR, us=.7)
    b.box(-1.32, 1.32, .0, .24, 1.18, 1.58, "dec_poutre", .02, fil=0, us=.4); q = PA["bandes"]; b.poly("dec_panneaux", [(1.30, .243, 1.20), (-1.30, .243, 1.20), (-1.30, .243, 1.56), (1.30, .243, 1.56)], (0, 1, 0), [(q[0], q[3]), (q[2], q[3]), (q[2], q[1]), (q[0], q[1])], us=.5, sa=.6)
    for x in (-.875, .875): b(T(x, .24, 1.385), Rx(-90)).__enter__(); b.tour([(.13, 0), (.12, .16), (.20, .17), (.20, .20), (0, .21)], "dec_peint", 16, t=NOIR, us=.6); b.__exit__()
    for y in (-1.5, -.8): b.box(-1.3, 1.3, y - .12, y + .12, 0, .17, "dec_poutre", .01, fil=0, us=.6)
    b.nappe(lambda u, v: ((u - .5) * 3.4, -3.4 + 2.4 * v, -.2 + 1.05 * math.sin(u * math.pi) ** .7 * math.sin(min(1, v * 1.15) * math.pi) ** .6), 12, 8, "dec_terre", us=.3); herbes(b, [(b.r.uniform(-1.3, 1.3), b.r.uniform(-3.1, -1.4), .45, b.r.uniform(.6, 1.2), "herbe") for _ in range(16)]); b.bloc(-1.3, 1.3, -.2, .25, 0, 1.58); b.bloc(-1.3, 1.3, -3.0, -1.2, 0, .75)
def signal_feux(b):
    """A light signal of the line: green, red, both out of order today: the red one still glows. Looks to -y."""
    b.box(-.30, .30, -.30, .30, -.5, .12, "kit_pierre_seuil", .03); b.tube([(0, 0, .1), (0, 0, 3.9)], .062, "dec_lisse", 12, t=GALVA, us=.35, sa=.5); b.box(-.16, .16, .05, .24, .55, 1.25, "dec_peint", .02, t=GRISC, us=.3); P = rond(-.28, 2.75, .28, 3.85, .27, 7); b(T(0, -.12, 0)).__enter__(); b.prisme(P, .10, "dec_peint", .01, t=NOIR, us=.2)
    for z, c in ((3.55, HERBE), (3.05, ROUGE)):
        b(T(0, -.005, z), Rx(90)).__enter__(); b.tour([(.115, 0), (.115, .22), (.105, .22), (.105, .0)], "dec_peint", 16, 0, 360, t=NOIR); b.tour([(0, .02), (.06, .016), (.10, .004)], "dec_lisse" if c == HERBE else "dec_lampe", 16, t=c); b.__exit__()
    b.__exit__(); image(b, "vm_logo_v", .22, None, T(0, -.066, 2.35), us=.1); b.box(-.13, .13, -.066, -.06, 2.22, 2.48, "dec_peint", t=NOIR)
    for x in (.18, .46): b.tube([(x, .10, .1), (x, .10, 3.5)], .014, "dec_lisse", 6, t=GALVA)
    [b.tube([(.18, .10, z), (.46, .10, z)], .011, "dec_lisse", 5, t=GALVA) for z in np.arange(.4, 3.5, .32)]; b.box(-.1, .55, .02, .55, 2.45, 2.49, "dec_zinc", 0, us=.4); b.lamps.append((0, -.3, 3.05)); b.bcyl([(0, 0, 0), (0, 0, 3.8)], .16)
# ---------- the halt ----------
ESC = (-16.8, 7.2); HL = 26.; HS = 591.                                             # half length, the middle of it along the line
def quai_point(u, v): s = HS + u; p = at(s) + side(s) * (1.72 + v); return p + UP * 1.24
CQ = at(HS)
def halte(b):
    """The platform of « Val-Cendré », on the north side: 52 m long, .93 above the track, 3.3 m deep; ramps at both ends, stairs up to the terrace."""
    b.M = T(*-CQ); n = 27 if not b.loin else 7; U_ = np.linspace(-HL, HL, n); W = 2.7; q = lambda u, v, z=0: quai_point(u, v) + UP * z
    b.nappe(lambda i, j: q(-HL + 2 * HL * i, .34 + (W - .34) * j), n - 1, 3, "dec_dalle", us=.35, sa=.15, uv=lambda i, j: ((-HL + 2 * HL * i) / 2, -(W * j) / 2))
    P, V = [q(u, 0) for u in U_], [side(HS + u) for u in U_]; L0 = [p + v * .17 for p, v in zip(P, V)]
    m = 52 if not b.loin else 7
    for i in range(m):                                           # the white edge, stone by stone
        u0, u1 = -HL + 2 * HL * i / m + .006, -HL + 2 * HL * (i + 1) / m - .006; dz = b.r.uniform(-.006, .006); A = [q(u0, -.02, dz), q(u1, -.02, dz), q(u1, .34, dz), q(u0, .34, dz)]; B_ = [p - UP * .14 for p in A]; b.poly("kit_pierre_seuil", A, None, us=.2); b.poly("kit_pierre_seuil", [B_[1], A[1], A[0], B_[0]][::-1] if False else [A[0], B_[0], B_[1], A[1]], None, us=.3)
    b.poly("dec_souple", [q(u, .20, .004) for u in U_] + [q(u, .30, .004) for u in U_[::-1]], (0, 0, 1), None, [(i, i + 1, 2 * n - 2 - i) for i in range(n - 1)] + [(i, 2 * n - 2 - i, 2 * n - 1 - i) for i in range(n - 1)], t=JAUNE, us=.55)
    for u0, u1 in zip(U_, U_[1:]): b.poly("kit_moellon", [q(u0, .06, -1.9), q(u1, .06, -1.9), q(u1, .06, -.14), q(u0, .06, -.14)], None, [(u0 / 2, .8), (u1 / 2, .8), (u1 / 2, .07), (u0 / 2, .07)], us=.55, sa=.4); b.bute([q(u0, 0), q(u1, 0), q(u1, W), q(u0, W)]); b.bute([q(u0, 0, -1.8), q(u1, 0, -1.8), q(u1, 0), q(u0, 0)]); b.bute([q(u1, W, -1.8), q(u0, W, -1.8), q(u0, W), q(u1, W)]); b.poly("kit_moellon", [q(u1, W, -1.9), q(u0, W, -1.9), q(u0, W), q(u1, W)], None, [(u1 / 2, .8), (u0 / 2, .8), (u0 / 2, 0), (u1 / 2, 0)], us=.5)
    H_ = [max(.02, max(SOL_(*q(u, W + d_)[:2]) for d_ in (.25, .6)) - q(u, W)[2] + .12) for u in U_]
    for i, (u0, u1) in enumerate(zip(U_, U_[1:])):
        h0, h1 = H_[i], H_[i + 1]; um = (u0 + u1) / 2
        if any(abs(um - e_) < 1.15 for e_ in ESC): continue
        A, B_ = [q(u0, W), q(u1, W), q(u1, W, h1), q(u0, W, h0)], [q(u0, W, h0), q(u1, W, h1), q(u1, W + .32, h1), q(u0, W + .32, h0)]; b.poly("kit_moellon", A, None, [(u0 / 2, 0), (u1 / 2, 0), (u1 / 2, -h1 / 2), (u0 / 2, -h0 / 2)], us=.5, sa=.4); b.poly("kit_pierre_seuil", [p + UP * .001 for p in B_], None, us=.45); b.poly("kit_moellon", [q(u1, W + .32, h1 - .6), q(u0, W + .32, h0 - .6), q(u0, W + .32, h0), q(u1, W + .32, h1)], None, us=.6); b.bute(A); b.bute(B_)
    for e in (-1, 1):                                            # ramps
        A = [q(e * HL, .06), q(e * HL, W), q(e * (HL + 6.5), W, -1.36), q(e * (HL + 6.5), .06, -1.36)]; A = A if e < 0 else A[::-1]; b.poly("dec_dalle", A, None, [(a[0] / 2, a[1] / 2) for a in A], us=.5); b.bute(A)
        for v in (.06, W): K = [q(e * HL, v), q(e * HL, v, -1.9), q(e * (HL + 6.5), v, -2.0), q(e * (HL + 6.5), v, -1.36)]; b.poly("kit_moellon", K, None, [(0, 0), (0, .8), (3.2, 1.0), (3.2, .68)], two=True, us=.6); b.bute(K); b.bute(K[::-1])
    R = lambda u, v: T(*q(u, v)) @ Rz(math.degrees(math.atan2(side(HS + u)[1], side(HS + u)[0])) - 90)       # x along the platform, y away from the rails
    with b(R(1.5, 1.62)): abri_quai(b)
    with b(R(-9, 2.3) @ Rz(180)): banc(b, np.eye(4), casse=())
    with b(R(12, 2.3) @ Rz(180)): banc(b, np.eye(4), casse=(2,))
    for u in (-19.5, -6.5, 9.0, 20.5):
        with b(R(u, 2.42)): lampadaire(b, 0, 3.9)
    for u, a in ((-14.5, 0), (16.2, 0)):
        with b(R(u, 2.3)): nom_gare(b)
    with b(R(-3.6, 2.42)): poubelle(b, np.eye(4))
    with b(R(-12.0, 2.3)): horloge(b)
    with b(R(5.4, 2.62)): image(b, "avis", .55, None, T(0, -.05, 1.5), us=.1); [b.box(x - .03, x + .03, -.04, .02, 0, 1.95, "dec_peint", .006, t=VERT) for x in (-.32, .32)]; b.box(-.32, .32, -.045, .0, 1.05, 1.95, "dec_peint", .006, t=VERT)
    for (u, v, a, k) in ((-9.6, 1.5, 25, 1.0), (-8.9, 1.4, -10, .8), (2.6, 1.9, 80, .9), (11.3, 1.5, 50, 1.)): b(R(u, v) @ Rz(a) @ E(k)).__enter__(); b.objet("vintage_suitcase"); b.__exit__()
    b(R(-21.8, 1.9) @ Rz(200)).__enter__(); b.objet("hand_truck"); b.bloc(-.3, .3, -.3, .1, 0, 1.2); b.__exit__(); b(R(-20.6, 2.05) @ Rz(12)).__enter__(); RL.caisse(b, 0, 0, .9, 0); b.__exit__(); b(R(-20.7, 2.0) @ T(0, 0, .83) @ Rz(30)).__enter__(); b.objet("wooden_crate_01"); b.bloc(-.4, .4, -.2, .2, 0, .33); b.__exit__(); b(R(21.8, 1.75) @ Rz(100)).__enter__(); RL.caisse(b, 0, 0, 1.0, 0); RL.caisse(b, 1.05, .1, .8, 0); b.__exit__()
    # stairs from the platform to the terrace, 1.6 m wide, at u = 4 (north)
    for u0 in ESC:
        M = R(u0, W); z1 = (M @ (0, 3.2, 0, 1))[:3]; h = SOL_(z1[0], z1[1]) - z1[2]; N_ = max(3, int(round(h / .18))); lg = 3.1
        if h < .3: continue
        with b(M):
            for i in range(N_): b.box(-.85, .85, i * lg / N_, lg + .6, i * h / N_ - .02, (i + 1) * h / N_, "kit_pierre_seuil", .012, "xXyZ", us=.35, sa=.3)
            b.bute([(-.85, -.05, 0), (.85, -.05, 0), (.85, lg - lg / N_, h), (-.85, lg - lg / N_, h)]); b.bute([(-.85, lg - .3, h), (.85, lg - .3, h), (.85, lg + .6, h), (-.85, lg + .6, h)])
            for x in (-.92, .92): b.prisme([(-.10, -.6), (lg + .6, -.6), (lg + .6, h + .10), (lg - .2, h + .10), (-.10, .12)], .14, "kit_pierre_taille") if False else b(T(x, 0, 0), Rz(90), T(0, -.07, 0)).__enter__(); b.prisme([(-.15, -.7), (lg + .6, -.7), (lg + .6, h + .12), (lg - .1, h + .12), (-.15, .16)], .14, "kit_pierre_seuil", .012, us=.4); b.__exit__(); b.tube(cintre([(x, -.05, .1), (x, -.05, 1.0), (x, lg, h + .95), (x, lg + .5, h + .95), (x, lg + .5, h + .1)], .10), .022, "dec_peint", 8, t=VERT, us=.35); b.bloc(x - .07, x + .07, -.1, lg + .5, -.5, h + .05) if False else None
def abri_quai(b):
    """The shelter: iron posts, glass on three sides, a roof of zinc, a bench, the timetable."""
    w, p = 2.6, .85
    for x in (-w, 0, w):
        for y in (-p, p) if x else (p,): b.tour([(.09, 0), (.09, .04), (.055, .08), (.042, .14), (.042, 2.35), (.06, 2.40), (.075, 2.46)], "dec_peint", 12, t=VERT, us=.3) if False else b(T(x, y)).__enter__(); b.tour([(.09, 0), (.09, .04), (.055, .08), (.042, .14), (.042, 2.35), (.06, 2.40), (.075, 2.46)], "dec_peint", 12, t=VERT, us=.3); b.__exit__(); b.bcyl([(x, y, 0), (x, y, 2.4)], .06)
    for y in (-p, p): b.box(-w - .1, w + .1, y - .04, y + .04, 2.42, 2.54, "dec_peint", .008, t=VERT, us=.3)
    for x in np.linspace(-w, w, 7): b.box(x - .02, x + .02, -p - .45, p + .15, 2.54, 2.60, "dec_peint", .004, t=VERT); b.poly("dec_peint", [(x, -p, 2.42), (x, -p - .40, 2.55), (x, -p, 2.55)], None, two=True, t=VERT)
    b.suit([(.60, .14), (.30, .10), (0, .02), (-.75, .16), (-.75, .20), (0, .06), (.30, .14), (.60, .18)] if False else [(1.10, 0), (1.10, .035), (-1.45, .20), (-1.45, .165)], [(-w - .25, 0, 2.58), (w + .25, 0, 2.58)], "dec_zinc", us=.35, sa=.6, lisse=10)
    for x0, x1 in ((-w, 0), (0, w)):
        b.box(x0 + .05, x1 - .05, p - .02, p + .02, .10, .75, "dec_peint", .006, t=VERT, us=.3); b.quad("Vitrage glass", (x1 - .06, p, .80), (x0 + .06, p, .80), (x0 + .06, p, 2.38), (x1 - .06, p, 2.38)) if x0 < 0 else None; [b.box(x0 + .05, x1 - .05, p - .02, p + .02, z - .02, z + .02, "dec_peint", .005, t=VERT) for z in (.78, 1.6, 2.38)]
    b.bloc(-w, w, p - .04, p + .04, 0, 2.4)
    for x in (-w, w): b.box(x - .02, x + .02, -p * .5, p, .10, .75, "dec_peint", .006, t=VERT, us=.3); b.quad("Vitrage glass", (x, -p * .5, .8), (x, p, .8), (x, p, 2.38), (x, -p * .5, 2.38)); [b.box(x - .02, x + .02, -p * .5, p, z - .02, z + .02, "dec_peint", .005, t=VERT) for z in (.78, 2.38)]; b.bloc(x - .04, x + .04, -p * .5, p, 0, 2.4)
    with b(T(-1.2, .52)): banc(b, Rz(0), False)
    image(b, "horaires", .60, None, T(.75, p - .03, 1.55), us=.05); image(b, "carte", .62, None, T(1.62, p - .03, 1.50), us=.08); image(b, "vm_long_c", 2.6, .26, T(0, -p - .455, 2.66) , us=.12); b.box(-1.32, 1.32, -p - .45, -p - .42, 2.52, 2.80, "dec_peint", .006, t=VERT); b(T(0, 0, 2.52)).__enter__(); b.box(-.5, .5, -.06, .06, -.07, 0, "dec_lampe", .01, t=LAIT); b.__exit__(); b.lamps.append((0, 0, 2.3))
def nom_gare(b):
    for x in (-1.05, 1.05): b(T(x, 0)).__enter__(); b.tour([(.05, 0), (.04, .05), (.035, 2.35), (.05, 2.37), (0, 2.45)], "dec_peint", 10, t=VERT, us=.3); b.__exit__(); b.bcyl([(x, 0, 0), (x, 0, 2.4)], .05)
    b.box(-1.03, 1.03, -.02, .02, 1.66, 2.25, "dec_peint", .008, t=VERT, us=.25)
    for a in (0, 180): b(Rz(a)).__enter__(); image(b, "valcendre", 1.96, .36, T(0, -.024, 2.04), us=.10, sa=.4); image(b, "valcendre_s", 1.96, .19, T(0, -.024, 1.765), us=.10, sa=.4); b.__exit__()
def horloge(b):
    """A clock with two faces, stopped at ten past four."""
    b.tour([(.15, 0), (.15, .05), (.09, .12), (.07, .60), (.09, .64), (.05, .72), (.045, 2.7), (.07, 2.74), (.03, 2.80)], "dec_peint", 14, t=VERT, us=.3); b.bcyl([(0, 0, 0), (0, 0, 2.7)], .10)
    with b(T(0, 0, 3.12), Rx(90)): b.tour([(0, -.115), (.33, -.115), (.36, -.09), (.36, .09), (.33, .115), (0, .115)], "dec_peint", 30, t=VERT, us=.25); b.tour([(.30, .10), (.33, .13), (.335, .10)], "dec_lisse", 30, t=OCRE); b.tour([(.335, -.10), (.33, -.13), (.30, -.10)], "dec_lisse", 30, t=OCRE)
    q = PA["horloge"]
    for a in (0, 180):
        with b(T(0, 0, 3.12), Rz(a)):
            n = 28; P = [(.305 * math.cos(t), -.119, .305 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]]; b.poly("dec_panneaux", P, (0, -1, 0), [((q[0] + q[2]) / 2 + (q[2] - q[0]) * .485 * p[0] / .305, (q[1] + q[3]) / 2 - (q[3] - q[1]) * .485 * p[2] / .305) for p in P], us=.02, sa=.2)
            for ang, l, e in ((125, .15, .014), (60, .23, .009)): c, s_ = math.sin(math.radians(ang)), math.cos(math.radians(ang)); b.quad("dec_lisse", (-c * .04 - s_ * e, -.126, -s_ * .04 + c * e), (-c * .04 + s_ * e, -.126, -s_ * .04 - c * e), (c * l + s_ * e * .6, -.126, s_ * l - c * e * .6), (c * l - s_ * e * .6, -.126, s_ * l + c * e * .6), two=True, t=NOIR)
if __name__ == "__main__":
    P = Paquet(); ou = {}
    for n in range(1, 17): P.ajoute(f"voie2_{n}", troncon(n), n, porte=1.0, sol=False, seuil=.6)
    P.ajoute("voie_garage", garage, 40, porte=1.2, sol=False, seuil=.6); P.ajoute("halte_valcendre", halte, 41, porte=2.0, sol=False, seuil=.5); P.ajoute("signal_voie", signal_feux, 1); P.ecrit("plus_ligne")
    c = lambda p: [round(float(x), 3) for x in p]; A = lambda s, f=axe: round(math.degrees(math.atan2(cap(s)[1], cap(s)[0])) + 180, 2)
    json.dump(dict(garage=c(CG), halte=c(CQ), axe={str(s): c(axe(s)) + [A(s)] for s in np.arange(500, 566, 1)}, ligne={str(s): c(at(s)) + [round(math.degrees(math.atan2(side(s)[1], side(s)[0])) + 180, 2)] for s in range(80, 800, 2)}), open(ICI + "/log/ligne.json", "w"))
