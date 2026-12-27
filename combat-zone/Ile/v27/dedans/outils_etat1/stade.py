"""The football ground of a small town, « STADE DES TILLEULS »: striped pitch 80 x 50 m, two covered stands one climbs, changing rooms, players' tunnel, bar, ticket office, four light masts, boards of invented makes, car park. All pieces share one origin: middle of the pitch, ground at 0."""
from base27 import *
from radio import treillis
F0 = .08; W_ = lambda a, b_, z, h: (a, b_, z, z + h); BL = EN; FB = 'ind_filet_but_wire'; b.MATS[FB] = dict(couleur='ind_grille_col.webp', rugosite=.7, metal=0., verre=False); COTE[FB] = 1.5; VX, VY = 55., 41.; YS = -44.; NIVEAUX.update((F0, 5.2, 3.7, 0.))
MARQ = ["GARAGE MORVEL", "LAITERIE OSTAL", "CAFÉ PELLUZ", "SCIERIE LORMET", "RADIO MONTAMBRE", "MIEL ARBOZ", "TUILES BRANDAC", "VÉLOS TIRCAN", "CIDRE DU VALLON", "ASSURANCES NOVIAL", "PAIN LEVANT", "PNEUS CORDIER"]
COULB = [(BLEU, CREME), (CREME, ROUGE), (ROUGE, CREME), (CREME, VERT), (ORANGE, CREME), (CREME, BLEU), (VERT, CREME), (JAUNE, NOIR)]
def sol(B, x0, y0, x1, y1, z, m, bute=True, pas=6.): B.dalle(x0, y0, x1, y1, z, m, pas, bute=bute)
def ligne(B, a, b_, z=.03, l=.11):
    if B.loin: return
    a, b_ = V3(*a, z), V3(*b_, z); d = N3(b_ - a); n = V3(-d[1], d[0], 0) * l / 2; quad(B, [a - n, b_ - n, b_ + n, a + n], (0, 0, 1), BL)
def cercle(B, c, r_, a0=0., a1=360., n=32):
    n = n if B.pres else n // 3; P = [(c[0] + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r_, c[1] + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r_) for i in range(n + 1)]; [ligne(B, p, q) for p, q in zip(P[:-1], P[1:])]
def cage(B, x, s_):
    """A goal with its net. s_: side where the net hangs (+1: towards +x)."""
    w, h, d = 3.66, 2.44, 1.9; P = [(x, -w, 0), (x, -w, h), (x, w, h), (x, w, 0)]; n = 8 if B.pres else 4
    if B.loin: return B.barre((x, -w, h), (x, w, h), (0, 0, 1), .12, .12, PE, CREME, False)
    [B.tube([p, q], .06, EN, n, bouts=True) for p, q in zip(P[:-1], P[1:])]; [B.tube([(x, k * w, h), (x + s_ * .8, k * w, h - .02), (x + s_ * d, k * w, .05), (x, k * w, .05)], .022, PE, 5, GRIS) for k in (-1, 1)]; B.tube([(x + s_ * d, -w, .05), (x + s_ * d, w, .05)], .022, PE, 5, GRIS)
    a, b_ = x + s_ * .8, x + s_ * d
    for no in (1, -1)[:1]: quad(B, [(x, -w, h), (x, w, h), (a, w, h), (a, -w, h)], (0, 0, 1), FB, CREME); quad(B, [(a, -w, h), (a, w, h), (b_, w, .05), (b_, -w, .05)], (s_, 0, .4), FB, CREME); [quad(B, [(x, k * w, 0), (x, k * w, h), (a, k * w, h), (b_, k * w, .05)], (0, k, 0), FB, CREME) for k in (-1, 1)]
    [B.bloc(SOL, x - .07, x + .07, k * w - .07, k * w + .07, 0, h, "xXyY") for k in (-1, 1)]; B.bloc(SOL, *sorted((a + s_ * .3, b_ - s_ * .1)), -w, w, 0, 1.2, "xXyYZ"); [B.bloc(SOL, *sorted((x, b_ - s_ * .1)), k * w - .04, k * w + .04, 0, 1.4, "xXyYZ") for k in (-1, 1)]
def abri_touche(B, x, y, t):
    """A dugout: bench under a curved glazed roof, open towards the pitch (+y)."""
    r = sols(x, y, 0, 0); L = 3.0
    if B.loin: return B.boite(r, -L, L, -.5, .5, 0, 2., PE, "xXyYZ", t)
    A = [(-.62, .05), (-.62, 1.5), (-.35, 1.95), (.15, 2.12), (.62, 2.1)]
    for a, b_ in zip(A[:-1], A[1:]): no = (0, -(b_[1] - a[1]), b_[0] - a[0]); P = [r.p(-L, *a), r.p(L, *a), r.p(L, *b_), r.p(-L, *b_)]; m = PE if a[1] < .1 else VE; quad(B, P, no, m, t); m == PE and quad(B, [np.array(p) - N3(V3(*no)) * .03 for p in P], [-v for v in no], m, t); B.bute(P); B.bute(P[::-1])
    for s_ in (-1, 0, 1): [B.barre(r.p(s_ * L, *a), r.p(s_ * L, *b_), r.x, .06, .06, PE, SOMBRE, False) for a, b_ in zip(A[:-1], A[1:])]
    for s_ in (-1, 1): quad(B, [r.p(s_ * L, -.62, .05), r.p(s_ * L, .1, .05), r.p(s_ * L, .15, 2.1), r.p(s_ * L, -.35, 1.95), r.p(s_ * L, -.62, 1.5)], (s_, 0, 0), VE); B.bloc(r, s_ * L - .03, s_ * L + .03, -.62, .1, 0, 2., "xXyY")
    banc(B, x, y - .34, 0, 180, 5.6, .4, True, mur=True)
def terrain(B):
    B.sol_ext = -.1; X, Y = 40., 25.; n = 16
    for i in range(n): a, b_ = -X + 2 * X * i / n, -X + 2 * X * (i + 1) / n; sol(B, a, -Y - 1.6, b_, Y + 1.6, .02, (HE, HE2)[i % 2], False, 9.)
    [sol(B, *q, .02, HE2, False, 9.) for q in ((-44.4, -Y - 1.6, -X, Y + 1.6), (X, -Y - 1.6, 44.4, Y + 1.6))]; [sol(B, *q, .02, DA, False, 9.) for q in ((-44.4, -29.2, 44.4, -Y - 1.6), (-44.4, Y + 1.6, 44.4, 29.2))]; B.bute([(-44.4, -29.2, .02), (44.4, -29.2, .02), (44.4, 29.2, .02), (-44.4, 29.2, .02)])
    [ligne(B, *q) for q in (((-X, -Y), (X, -Y)), ((X, -Y), (X, Y)), ((X, Y), (-X, Y)), ((-X, Y), (-X, -Y)), ((0, -Y), (0, Y)))]; cercle(B, (0, 0), 8.2); cercle(B, (0, 0), .12, n=9)
    for s_ in (-1, 1):
        x = s_ * X; [ligne(B, (x, k * 17.), (x - s_ * 14.5, k * 17.)) for k in (-1, 1)]; ligne(B, (x - s_ * 14.5, -17.), (x - s_ * 14.5, 17.)); [ligne(B, (x, k * 8.), (x - s_ * 5., k * 8.)) for k in (-1, 1)]; ligne(B, (x - s_ * 5., -8.), (x - s_ * 5., 8.)); cercle(B, (x - s_ * 10., 0), .12, n=9); g = 0 if s_ < 0 else 180; cercle(B, (x - s_ * 10., 0), 8.2, g - 56, g + 56, 12); cage(B, x, s_)
        for k in (-1, 1): B.loin or B.tube([(x, k * Y, 0), (x, k * Y, 1.5)], .02, EN, 5); B.pres and quad(B, [(x, k * Y, 1.5), (x - s_ * .4, k * Y, 1.35), (x, k * Y, 1.15)], (0, -1, 0), TI, ROUGE); B.pres and quad(B, [(x, k * Y, 1.5), (x - s_ * .4, k * Y, 1.35), (x, k * Y, 1.15)], (0, 1, 0), TI, ROUGE)
    # ---- the rail round the pitch and its boards
    xr, yr = 42.6, 26.6; M = 0
    for a, b_, gaps in (((-xr, -yr), (xr, -yr), [(-41.6, -39.4), (-21., -13.4), (-1.6, 1.6), (13.4, 21.), (39.4, 41.6)]), ((xr, -yr), (xr, yr), [(-25., -23.), (23., 25.)]), ((xr, yr), (-xr, yr), [(-41.6, -39.4), (-1.2, 1.2), (39.4, 41.6)]), ((-xr, yr), (-xr, -yr), [(-25., -23.), (-1.3, 1.3), (23., 25.)])):
        r, L = repere(a, b_); u = 0.; mid = L / 2
        for g0, g1 in [(q[0] + mid, q[1] + mid) for q in gaps] + [(L, L)]:
            if g0 - u > .4:
                p, q = r.p(u, 0, 0), r.p(g0, 0, 0); B.loin or (B.tube([p + V3(0, 0, 1.02), q + V3(0, 0, 1.02)], .032, PE, 6, CREME), B.pres and [B.tube([r.p(v, 0, 0), r.p(v, 1.02, 0)], .028, PE, 5, CREME) for v in np.linspace(u, g0, max(2, round((g0 - u) / 2.6) + 1))]); B.bloc(r, u, g0, 0, 1.04, -.04, .04, "zZxXY"); k = int((g0 - u) / 5.2)
                for i in range(k):
                    c = u + (g0 - u) * (i + .5) / k; t, tt = COULB[M % len(COULB)]; f = R(r.p(0, 0, -.05), -r.x, r.y); w = min(4.9, (g0 - u) / k - .2)
                    if B.loin: B.boite(f, -c - w / 2, -c + w / 2, .08, .92, 0, .05, PE, "Z", t)
                    else: ecriteau(B, f, [MARQ[M % len(MARQ)]], -c, .5, w, .84, t, tt, ht=min(.42, (w - .5) * 6 / larg(MARQ[M % len(MARQ)])))
                    M += 1
            u = g1
    abri_touche(B, -7.5, -26.0 + .1, BLEU); abri_touche(B, 7.5, -25.9, ROUGE)
    # ---- the masts of light
    for x in (-47.5, 47.5):
        for y in (-34., 34.):
            B.boite(SOL, x - .9, x + .9, y - .9, y + .9, -.5, .35, BE, "xXyYZ"); B.bloc(SOL, x - .9, x + .9, y - .9, y + .9, -.5, .35, "xXyYZ"); treillis(B, (x, y), .35, 20., .62, .30, 2.0 if B.pres else 4., .05, (GRIS, GRIS)); B.bloc(SOL, x - .55, x + .55, y - .55, y + .55, .35, 18., "xXyY"); s_ = -1 if y > 0 else 1; f = R((x, y, 20.), N3(V3(-s_ * -1 * 1., -(-1 if x < 0 else 1) * 0, 0)), N3(V3(0, -s_ * .30, 1.))); f = R((x, y, 20.), (float(s_ * -1 * -1), 0, 0), N3(V3(0, -s_ * -.28, 1.))); d = 1 if f.z[1] * s_ > 0 else -1
            B.boite(f, -1.9, 1.9, -.2, 2.3, -.06, .06, PE, FACE, GRIS)
            if not B.loin: [B.boite(f, u - .26, u + .26, v - .2, v + .2, *sorted((.06 * d, .26 * d)), LA_ if 0 else PE, FACE, SOMBRE) or B.boite(f, u - .22, u + .22, v - .16, v + .16, *sorted((.262 * d, .275 * d)), LA_, "Z" if d > 0 else "z") for u in (-1.5, -.75, 0, .75, 1.5) for v in (.2, .95, 1.7)]
def gradins(B, xa, xb, y0, s_, n, z0, dy, dz, m=BE, fond=0., sous=True):
    """Rows of a stand: y0 the front, s_ the way they climb. Fronts closed; steps one climbs."""
    f = "y" if s_ > 0 else "Y"
    for i in range(n): a, c = sorted((y0 + s_ * dy * i, y0 + s_ * dy * (i + 1))); z = z0 + dz * i; zb = z - dz if i else fond; B.boite(SOL, xa, xb, a, c, zb, z, m, ("Z" if B.loin and i % 3 else f + "Z")); B.bloc(SOL, xa, xb, a, c, zb, z, f + "Z")
def siege(B, x, y, z, s_, t):
    """One plastic seat, looking at the pitch."""
    w = .21; q = lambda u, v, h: (x + u, y + s_ * v, z + h); quad(B, [q(-w, .02, .40), q(w, .02, .40), q(w, .38, .38), q(-w, .38, .38)], (0, 0, 1), PE, t); quad(B, [q(-w, .36, .38), q(w, .36, .38), q(w, .44, .76), q(-w, .44, .76)], (0, -s_, .1), PE, t); quad(B, [q(-w, .37, .16), q(w, .37, .16), q(w, .45, .76), q(-w, .45, .76)], (0, s_, 0), PE, t); quad(B, [q(-w, .02, .26), q(w, .02, .26), q(w, .02, .40), q(-w, .02, .40)], (0, -s_, 0), PE, t)
def toiture(B, x0, x1, ya, yb, za, zb, poteaux, t=BLEU, n=9, zp=5.2, avant=None):
    """The roof of a stand: beams, purlins, wavy sheets. ya: back, yb: front."""
    c = [(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)]; L = math.hypot(yb - ya, zb - za); s_ = 1 if yb > ya else -1; r = R((x0 if s_ > 0 else x1, ya, za), (s_ * 1., 0, 0), N3(V3(0, yb - ya, zb - za))); B.nappe(r, 0, x1 - x0, 0, L, ON, t, "onde" if B.pres and 0 else "plat", rangs=(0, L / 2), pas=3.); B.nappe(r, 0, x1 - x0, 0, L, ON, CREME, "plat", rangs=(0, L / 2), pas=3., dz=-.05, envers=True); quad(B, c, (0, 0, 1), ON, bute=True) if 0 else (B.bute([r.p(0, 0), r.p(x1 - x0, 0), r.p(x1 - x0, L), r.p(0, L)]), B.bute([r.p(0, L, -.06), r.p(x1 - x0, L, -.06), r.p(x1 - x0, 0, -.06), r.p(0, 0, -.06)]))
    B.boite(SOL, x0 - .05, x1 + .05, *sorted((yb, yb + s_ * .08)), zb - .55, zb + .12, PE, "xXyYzZ", t)
    if B.loin: return
    for x in np.linspace(x0 + .15, x1 - .15, n):
        B.ipe((x, ya, za - .22), (x, yb - s_ * .1, zb - .22), (0, 0, 1), .30, .14, PE, SOMBRE)
        for y, z in poteaux: h = za + (zb - za) * (y - ya) / (yb - ya) - .36; B.barre((x, y, z), (x, y, h), (1, 0, 0), .16, .16, PE, SOMBRE, False); B.bloc(SOL, x - .08, x + .08, y - .08, y + .08, z, h, "xXyY")
    if B.pres: [B.barre(r.p(0, v, -.10), r.p(x1 - x0, v, -.10), r.z, .06, .10, PE, GRIS, False) for v in np.linspace(.5, L - .4, 5)]
def tribune_sud(B):
    B.sol_ext = -.1; X, y0, dy, dz, z0, n = 24., -29.2, .75, .40, 1.2, 10; y1 = y0 - n * dy; yb = -38.9; g = 1.9; zc = 5.2; al = (-19., -9.5, 9.5, 19.)
    for a, b_, i0 in ((-X, -g, 0), (g, X, 0)): gradins(B, a, b_, y0, -1, 4, z0, dy, dz)
    gradins(B, -X, X, y0 - 4 * dy, -1, n - 4, z0 + 4 * dz, dy, dz, fond=z0 + 3 * dz); 
    # ---- seats, by blocks of colour; steps of the gangways
    if B.pres:
        for i in range(n - 1):
            y, z = y0 - dy * i - .28, z0 + dz * i; k = 0
            for x in np.arange(-X + .45, X - .3, .50):
                k += 1
                if min(abs(x - a) for a in al) < .86 or (i < 4 and abs(x) < g + .3): continue
                siege(B, x, y, z, -1, BLEU if (int((x + X) // 2.5) + i) % 5 else CREME)
    elif not B.loin: [B.boite(SOL, a, b_, y0 - dy * i - .68, y0 - dy * i - .3, z0 + dz * i, z0 + dz * i + .55, PE, "xXYZ", BLEU) for i in range(n - 1) for a, b_ in ((-X + .2, al[0] - .7), (al[0] + .7, al[1] - .7), (al[1] + .7, -g - .3 if i < 4 else al[2] - .7), *(((g + .3, al[2] - .7),) if i < 4 else ()), (al[2] + .7, al[3] - .7), (al[3] + .7, X - .2))]
    if not B.loin: [(B.boite(SOL, a - .6, a + .6, y0 - dy * (i + 1), y0 - dy * (i + 1) + .36, z0 + dz * i, z0 + dz * i + .2, BE, "xXYZ"), B.bloc(SOL, a - .6, a + .6, y0 - dy * (i + 1), y0 - dy * (i + 1) + .36, z0 + dz * i, z0 + dz * i + .2, "xXYZ")) for a in al for i in range(n)]
    plancher(B, -X, X, yb, y1, zc, .3, BE, bords="y"); B.boite(SOL, -X, X, y1 - .02, y1, z0 + (n - 1) * dz, zc, BE, "Y"); B.bloc(SOL, -X, X, y1 - .05, y1, z0 + (n - 1) * dz, zc, "Y")
    for s_ in (-1, 1):                                    # side walls, tunnel side walls
        Q = [(y0, 0), (y0, z0 + .95), (y1, zc + .95), (y1, 0)]; x = s_ * X; r = R((x, 0, 0), (0, float(s_), 0), (0, 0, 1)); [B.face(q_, [(q[0] * k, q[1], 0) for q in Q][::k2], BE, t) for q_, k, k2, t in ((r, s_, 1 if s_ < 0 else -1, 0), (R((x - s_ * .2, 0, 0), (0, -float(s_), 0), (0, 0, 1)), -s_, -1 if s_ < 0 else 1, 0))]; [B.bute([(x - o, *q) for q in Q][::d]) for o, d in ((0, s_ * -1), (s_ * .2, s_))]; quad(B, [(x, y0, z0 + .95), (x, y1, zc + .95), (x - s_ * .2, y1, zc + .95), (x - s_ * .2, y0, z0 + .95)], (0, .3, 1), BE)
        xg = s_ * g; h = z0 + 3 * dz + 1.0; B.boite(SOL, *sorted((xg, xg + s_ * .16)), y0 - 4 * dy, y0, 0, h, BE, "xXyYZ"); B.bloc(SOL, *sorted((xg, xg + s_ * .16)), y0 - 4 * dy, y0, 0, h, "xXyYZ")
        marches(B, (s_ * 13.6, y0 + .56, .02), (s_, 0), 2.1, z0 - .02, 1.05, BE, BE, z0=0); xx = sorted((s_ * 15.7, s_ * 17.0)); B.boite(SOL, *xx, y0, y0 + 1.08, 0, z0, BE, "xXyYZ"); B.bloc(SOL, *xx, y0, y0 + 1.08, 0, z0, "xXyYZ"); B.garde([(s_ * 15.7, y0 + 1.05, z0), (s_ * 16.97, y0 + 1.05, z0), (s_ * 16.97, y0, z0)], 1.0, CREME)
        B.escalier((s_ * (X + 8.7), -37.8, 0), (-s_, 0), 7.4, zc, 1.7, CREME, SOMBRE, marche=.2); xx = sorted((s_ * X, s_ * (X + 1.32))); plancher(B, *xx, yb, y1, zc, .16, LM, mb=PE, tb=GRIS); B.garde([(s_ * (X + 1.28), -36.92, zc), (s_ * (X + 1.28), y1 - .04, zc), (s_ * X, y1 - .04, zc)], 1.05, CREME); B.garde([(s_ * X, yb + .04, zc), (s_ * (X + 1.28), yb + .04, zc), (s_ * (X + 1.28), -38.68, zc)], 1.05, CREME); [(B.barre((s_ * (X + 1.2), y, 0), (s_ * (X + 1.2), y, zc - .16), (1, 0, 0), .12, .12, PE, SOMBRE, False), B.bloc(SOL, s_ * (X + 1.2) - .06, s_ * (X + 1.2) + .06, y - .06, y + .06, 0, zc, "xXyY")) for y in (yb + .1, y1 - .1)]
        B.garde([(s_ * 15.6, y0 - .04, z0), (s_ * (g + .2), y0 - .04, z0)], .95, CREME); B.garde([(s_ * 17.1, y0 - .04, z0), (s_ * (X - .2), y0 - .04, z0)], .95, CREME)
    B.garde([(-g - .1, y0 - 4 * dy - .05, z0 + 4 * dz), (g + .1, y0 - 4 * dy - .05, z0 + 4 * dz)], 1.0, CREME)
    # back wall of the walkway: sheets with a long opening
    r = mur(B, (-X, yb), (X, yb), zc, 8.2, .12, TO, TO, BLEU, CREME, [(2 + i * 6.4, 6.6 + i * 6.4, zc + 1.1, zc + 2.1) for i in range(7)], prof="tole", mt=PE); toiture(B, -X - .4, X + .4, yb - .5, -29.6, 8.5, 9.9, [(yb + .22, zc)], BLEU, 9); [B.lampes.append((x, -36.5, 8.0, (1.4, 1.2, .9), 9., False)) for x in (-18, -9, 0, 9, 18)]; B.pres and [B.boite(SOL, x - .6, x + .6, -36.56, -36.44, 8.05, 8.12, LA_, "xXyYz") for x in (-18, -9, 0, 9, 18)]
    f = R((0, -29.52, 0), (-1, 0, 0), (0, 0, 1)); texte(B, f, "STADE DES TILLEULS", 0, 9.42, .5, CREME, .02) if not B.loin else None
    # ---- the rooms below
    yi, yc, yr = -33.0, -34.5, yb; h = 3.0; ti = CREME
    dv = {-20.6: 1.15, 0.: 1.6, 14.9: 1.15, 20.8: 1.3}; T = [(x - w / 2 + X, x + w / 2 + X, F0, F0 + 2.2) for x, w in dv.items()] + [(-23.4 + X, -21.6 + X, 1.05, 2.35)] + [(x + X, x + 1.5 + X, 1.7, 2.5) for x in (-16.8, -14.6, -11., -7.4, 5.6, 9.6, 22. - .1)] + [(x + X, x + 1.2 + X, 1.3, 2.4) for x in (-3.7, 2.5, 18.2)]
    r = mur(B, (-X, yb), (X, yb), -.3, zc - .3, .3, BR, EN, 0, ti, T); [(B.fenetre(r, *t, 3, 1, t=CREME, prof=.12, casse=0, entr=-1, appui=BE, ep=.06), B.bloc(r, *t, -.14, -.10, "zZ")) for t in T if t[2] > 1.2 and not B.loin]; [B.cadre(r, *t, .08, .03, PE, BLEU) for t in T if t[2] == F0 and not B.loin]; B.loin or B.boite(r, 0, 2 * X, .0, .45, 0, .04, BE, "xXYZ")
    for t in T:
        if t[2] == F0 and t[1] - t[0] < 1.5: B.porte(r, *t, BLEU, 168, 1, hublot=False, cadre=False)
    plancher(B, -X + .2, X - .2, yb + .3, yi, F0, 0, SE, bords=""); [mur(B, *q, 0, zc - .3, .22, BR, EN, 0, ti) for q in (((X, yb), (X, y1 + .02)), ((-X, y1 + .02), (-X, yb)))]; plancher(B, -1.5, 1.5, yi, y0, .05, 0, DA, bords=""); B.boite(SOL, -X, X, yb, yi, h, h + .1, EN, "z", CREME); B.bloc(SOL, -X, X, yb, yi, h, h + .1, "z")
    mur(B, (X, yi), (-X, yi), 0, h, .2, BE, EN, 0, ti, [(X - 1.5, X + 1.5, .05, 2.4)]); [mur(B, *q, 0, h, .2, EN, EN, ti, ti) for q in (((-X + .2, yi), (-X + .2, yb + .3)), ((X - .2, yb + .3), (X - .2, yi)))]
    B.boite(SOL, -1.9, 1.9, yi, y0 - 4 * dy, 2.45, 2.75, BE, "Yz"); B.bloc(SOL, -1.9, 1.9, yi, y0 - 4 * dy, 2.45, 2.75, "Yz"); [mur(B, *q, 0, 2.6, .4, BE, BE) for q in (((-1.5, yi), (-1.5, y0 - 3 * dy)), ((1.5, y0 - 3 * dy), (1.5, yi)))]
    ys = yb + .3; C = lambda x, P, t=ti, ta=None: cloison(B, "x", x, ys, yi - .2, F0, h, P, .16, EN, t, BLEU, 2.12)
    C(-17.4, [(-34.4, -33.25)]) ; C(-12.4, [(-34.4, -33.25)]); C(12.5, [(-34.4, -33.25)]); C(17.5, [(-34.4, -33.25)])
    for x in (-4.6, -1.6, 1.7, 4.7): cloison(B, "x", x, ys, yc, F0, h, [], .16, EN, ti, BLEU)
    cloison(B, "y", yc, -12.4, -1.6 - .16, F0, h, [(-11.8, -10.65), (-6.4, -5.25), (-3.7, -2.55)], .14, EN, ti, BLEU, 2.12); cloison(B, "y", yc, 1.7, 12.5 - .16, F0, h, [(2.5, 3.65), (5.2, 6.35), (10.6, 11.75)], .14, EN, ti, ROUGE, 2.12)
    [B.dedans.append((a, ys, b_, yi - .2, 0, h)) for a, b_ in ((-X + .2, -17.5), (-17.4, -12.5), (-12.4, 12.4), (12.5, 17.4), (17.5, X - .2))]; B.dedans.append((-1.5, yi, 1.5, y0 - 3 * dy, 0, 2.5))
    for x, y in ((-20.8, -36.), (-15, -36), (-10.4, -36.6), (-6.6, -36.6), (-3.2, -36.6), (0, -36.8), (0, -33.8), (3.2, -36.6), (6.8, -36.6), (10.4, -36.6), (15., -36), (19.4, -36), (22., -36), (-8, -33.8), (8, -33.8), (0, -31.2)):
        zl = h if y < yi + .1 else 2.45; B.lampes.append((x, y, zl - .3, (1.5, 1.32, 1.05), 6.5, False)); B.pres and B.boite(SOL, x - .5, x + .5, y - .09, y + .09, zl - .08, zl - .01, LA_, "xXyYz")
    if B.loin: return
    f = R((0, yb, 0), (1, 0, 0), (0, 0, 1)); ecriteau(B, f, ["BUVETTE DE LA MI-TEMPS"], -21., 2.95, 5.2, .62, ROUGE, CREME, ht=.3); ecriteau(B, f, ["TOILETTES"], -15., 2.95, 2.2, .44, BLEU, CREME); ecriteau(B, f, ["ENTRÉE DES JOUEURS"], 0, 2.95, 3.8, .5, BLEU, CREME); ecriteau(B, f, ["SALLE DU CLUB"], 20.8, 2.95, 3.2, .5, BLEU, CREME); ecriteau(B, f, ["MATÉRIEL"], 14.9, 2.95, 1.9, .44, GRIS, NOIR)
    # bar: counter, shelves, fridge
    B.boite(SOL, -23.5, -21.5, yb - .28, yb + .55, .98, 1.05, PL, "xXyYzZ", fil="x"); B.boite(SOL, -23.45, -21.55, yb + .3, yb + .5, F0, .98, PE, "xXY", ROUGE); B.bloc(SOL, -23.5, -21.5, yb - .28, yb + .55, .98, 1.05); quad(B, [(-23.7, yb - 1.1, 2.35), (-21.3, yb - 1.1, 2.35), (-21.3, yb, 2.62), (-23.7, yb, 2.62)], (0, 0, 1), TI, ROUGE); quad(B, [(-23.7, yb - 1.1, 2.33), (-21.3, yb - 1.1, 2.33), (-21.3, yb, 2.60), (-23.7, yb, 2.60)], (0, 0, -1), TI, CREME)
    garni(B, "d_frigo_a", -23.2, yi - .62, F0, 0); garni(B, "d_vitrine", -21.4, yi - .56, F0, 0); etagere(B, -19.3, yi - .48, F0, 0, 1.7, .45); garni(B, "machine_cafe", -18.0, -37.9, F0, 180) if 0 else tonneau(B, -18.1, -38.1, F0); caisse(B, -18.05, -37.2, F0, 90, .9, .7, .7)
    # toilets: three boxes, basins
    for i in range(3): x = -16.6 + i * 1.35; garni(B, "d_toilettes", x, ys + .36, F0, 180); cloison(B, "x", x + .72, ys, ys + 1.5, F0, 2.1, [], .05, PE, BLEU, BLEU)
    garni(B, "d_lavabo", -16.2, yi - .42, F0, 0); garni(B, "d_lavabo", -15.2, yi - .42, F0, 0)
    # the two changing rooms: benches along the walls, hooks, lockers, showers in an alcove
    for s_, t, x0, x1 in ((-1, BLEU, -12.3, -4.76), (1, ROUGE, 4.8, 12.3)):
        g_ = R((0, ys, 0), (-1, 0, 0), (0, 0, 1)); xm = (x0 + x1) / 2; banc(B, xm - 1.0 * s_ * 0, ys + .22, F0, 180, 4.6, .38); B.boite(g_, -xm - 2.3, -xm + 2.3, 1.62, 1.76, 0, .03, PL, "xXyYZ", fil="x"); B.pres and [B.boite(g_, -xm - 2.2 + i * .44, -xm - 2.17 + i * .44, 1.66, 1.7, .03, .11, FE, "xXyYZ") for i in range(11)]; B.pres and [quad(B, [g_.p(-xm - 2.1 + i * .88 - .2, .95, .08), g_.p(-xm - 2.1 + i * .88 + .2, .95, .08), g_.p(-xm - 2.1 + i * .88 + .24, 1.66, .08), g_.p(-xm - 2.1 + i * .88 - .24, 1.66, .08)], (0, 1, 0), TI, t) for i in range(5)]
        casiers(B, x0 + .32 if s_ < 0 else x1 - .32, -36.6, F0, 90 if s_ < 0 else -90, 4, t); xw = x1 - .3 if s_ < 0 else x0 + .3; banc(B, xw - .0, -36.4, F0, -90 if s_ < 0 else 90, 2.4, .38); B.signe(R((xw + (.3 if s_ < 0 else -.3) * .98, 0, 0), (0, float(-s_ * -1) * 1, 0) if s_ > 0 else (0, -1., 0), (0, 0, 1)), "tableau", *((36.0, 37.2) if s_ < 0 else (-37.2, -36.0)), 1.3, 2.1, .02)
    lit_bois(B, -2.35, ys + 1.05, F0, 180, CREME); casiers(B, -4.05, ys + .32, F0, 180, 2, CREME); table(B, 2.45, ys + .42, F0, 180, 1.2, .7); casiers(B, 4.1, ys + .32, F0, 180, 2, NOIR)
    # store of the club: balls, nets, mower
    etagere(B, 13.2, ys + .32, F0, 180, 1.4, .5) if 0 else etagere(B, 16.4, ys + .32, F0, 180, 1.7, .5); B.pres and [B.tour((13.0 + .3 * (i % 3) + .15 * (i // 3 % 2), ys + .35 + .1 * (i // 3), F0 + .12 + .2 * (i // 3)), [(0, -.11), (.08, -.08), (.11, 0), (.08, .08), (0, .11)], EN, 7) for i in range(6)]; B.bloc(SOL, 12.8, 13.9, ys, ys + .6, F0, .6, "xXyYZ"); chariot(B, 13.6, -35.2, F0, 0, VERT) if 0 else caisse(B, 13.0, -35.3, F0, 90, 1.1, .8, .7, VERT)
    # club room: cups in their glass case, sofa, bar table
    garni(B, "d_vitrine", 19.2, yi - .56, F0, 0); garni(B, "d_vitrine", 21.6, yi - .56, F0, 0); garni(B, "d_canape_b", 23.3, -36.2, F0, -90); garni(B, "d_table_basse_a", 22.2, -36.2, F0, 90, mur=False) if 0 else None; table(B, 18.0, -37.2, F0, 90, 1.5, .75); garni(B, "d_meuble_tv", 0, 0, 0, 0) if 0 else None; f = R((X - .4, 0, 0), (0, -1, 0), (0, 0, 1)); banniere(B, f, 36.2, 1.3, 2.7, 1.0, BLEU, JAUNE, 0, .04)
def tribune_nord(B):
    B.sol_ext = -.1; X, y0, dy, dz, z0, n, zc = 20., 29.2, .8, .40, .9, 7, 3.7; y1 = y0 + n * dy; yb = 36.7; al = (-13., 0., 13.)
    gradins(B, -X, X, y0, 1, n, z0, dy, dz, PL, fond=.35)
    for i in range(n - (0)):
        y, z = y0 + dy * i, z0 + dz * i
        for a, b_ in zip((-X + .1, *[v + .7 for v in al]), (*[v - .7 for v in al], X - .1)): B.loin or (B.boite(SOL, a, b_, y + .34, y + .62, z + .38, z + .43, PL, "xXyYzZ", fil="x"), B.pres and [B.boite(SOL, x - .03, x + .03, y + .38, y + .58, z, z + .38, PE, "xXyY", SOMBRE) for x in np.arange(a + .3, b_, 2.2)])
        i < n and not B.loin and [(B.boite(SOL, a - .6, a + .6, y + dy - .38, y + dy, z, z + .2, PL, "xXyZ"), B.bloc(SOL, a - .6, a + .6, y + dy - .38, y + dy, z, z + .2, "xXyZ")) for a in al]
    plancher(B, -X, X, y1, yb, zc, .2, PL, mb=PE, tb=CREME, bords="yYxX"); B.bloc(SOL, -X, X, y1 - .02, y1 + .05, z0 + (n - 1) * dz, zc, "y"); quad(B, [(-X, y0 + .1, z0 - .25), (X, y0 + .1, z0 - .25), (X, y1, zc - .3), (-X, y1, zc - .3)], (0, .4, -1), PE, CREME, bute=True)
    for x in np.linspace(-X, X, 8): [(B.loin or B.barre((x, y, 0), (x, y, z), (1, 0, 0), .14, .14, PE, SOMBRE, False), B.bloc(SOL, x - .07, x + .07, y - .07, y + .07, 0, z, "xXyY")) for y, z in ((32.4, 2.2), (yb - .1, zc - .2))]
    B.boite(SOL, -X, X, y0, y0 + .12, 0, z0, PL, "xXyY", fil="y"); B.bloc(SOL, -X, X, y0, y0 + .12, 0, z0, "xXyYZ"); mur(B, (X, 31.3), (-X, 31.3), 0, 1.75, .08, PE, PE, CREME, CREME); G = [-X, -12.2, -10.8, 10.8, 12.2, X]
    for s_ in (-1, 1):
        r = R((s_ * X, 0, 0), (0, 1, 0), (0, 0, 1)); Q = [(y0, .0), (y1, .0), (y1, zc + 1.0), (y0, z0 + 1.0)]; B.loin or ([B.barre((s_ * X, a[0], a[1]), (s_ * X, b_[0], b_[1]), (1, 0, 0), .06, .06, PE, CREME, False) for a, b_ in (((y0, z0 + 1.), (y1, zc + 1.)), ((y0, z0 + .5), (y1, zc + .5)))], [B.barre((s_ * X, y0 + dy * i, z0 + dz * i - .4), (s_ * X, y0 + dy * i, z0 + dz * i + .98), (1, 0, 0), .05, .05, PE, CREME, False) for i in range(0, n + 1, 2)]); [B.bute([(s_ * X, y0, z0 - .4), (s_ * X, y1, zc - .4), (s_ * X, y1, zc + 1.), (s_ * X, y0, z0 + 1.)][::k]) for k in (1, -1)]
        B.escalier((s_ * (X + 6.6), 35.75, 0), (-s_, 0), 5.3, zc, 1.6, CREME, SOMBRE, marche=.2); xx = sorted((s_ * X, s_ * (X + 1.32))); plancher(B, *xx, y1, yb, zc, .16, LM, mb=PE, tb=GRIS); B.garde([(s_ * X, y1 + .04, zc), (s_ * (X + 1.28), y1 + .04, zc), (s_ * (X + 1.28), 34.93, zc)], 1.05, CREME); B.garde([(s_ * (X + 1.28), 36.57, zc), (s_ * (X + 1.28), yb - .04, zc), (s_ * X, yb - .04, zc)], 1.05, CREME); [(B.barre((s_ * (X + 1.2), y, 0), (s_ * (X + 1.2), y, zc - .16), (1, 0, 0), .12, .12, PE, SOMBRE, False), B.bloc(SOL, s_ * (X + 1.2) - .06, s_ * (X + 1.2) + .06, y - .06, y + .06, 0, zc, "xXyY")) for y in (y1 + .1, yb - .1)]
        marches(B, (s_ * 6.4, y0 - .56, .02), (s_, 0), 1.7, z0 - .02, 1.05, PL, PL, z0=0); xx = sorted((s_ * 8.1, s_ * 9.4)); B.boite(SOL, *xx, y0 - 1.08, y0, 0, z0, PL, "xXyZ"); B.bloc(SOL, *xx, y0 - 1.08, y0, 0, z0, "xXyYZ"); B.garde([(s_ * 8.1, y0 - 1.05, z0), (s_ * 9.37, y0 - 1.05, z0), (s_ * 9.37, y0, z0)], 1., CREME); B.garde([(s_ * 8.0, y0 + .05, z0), (0, y0 + .05, z0)], .95, CREME); B.garde([(s_ * 9.5, y0 + .05, z0), (s_ * X, y0 + .05, z0)], .95, CREME)
    mur(B, (X, yb), (-X, yb), zc, 6.6, .1, TO, TO, VERT, CREME, [(2 + i * 6.2, 6.4 + i * 6.2, zc + 1.05, zc + 2.0) for i in range(6)], prof="tole", mt=PE); toiture(B, -X - .4, X + .4, yb + .5, 29.6, 6.9, 7.9, [(yb - .2, zc), (31.0, z0 + 2 * dz)], VERT, 8)
    [B.lampes.append((x, 34.8, 6.6, (1.3, 1.1, .85), 8., False)) for x in (-14, -5, 5, 14)]; [B.lampes.append((x, 33.6, 2.5, (2.2, 1.9, 1.5), 8., False)) for x in (-16, -8, 0, 8, 16)]; B.dedans.append((-X, 31.5, X, yb, 0, 3.4))
    f = R((0, 29.52, 0), (1, 0, 0), (0, 0, 1)); B.loin or texte(B, f, "ALLEZ LES TILLEULS", 0, 7.42, .5, CREME, .02)
    [caisse(B, x, 31.8 + .1, 0, 0, 1.1, .8, .8, t) for x, t in ((-16, VERT), (4.2, None))]; [foin(B, x, 31.7, 0, 0, 1) for x in ()]; [fut(B, x, 31.7, 0, t) for x, t in ((-8.4, BLEU), (-7.7, ROUGE))]; B.loin or [B.barre((8.6 + i * .25, 31.45, 0.1), (8.6 + i * .25, 31.95, 2.0), (1, 0, 0), .05, .05, PE, (ROUGE, CREME)[i % 2], False) for i in range(6)]
def mur_ext(B, p, q, trous=(), h=2.3, t=0):
    r = mur(B, p, q, -.4, h, .2, BE, BE, t, 0, trous); L = math.dist(p, q); B.boite(r, 0, L, h, h + .08, -.25, .05, BE, "xXyYzZ"); B.pres and [B.boite(r, x - .15, x + .15, -.3, h, 0, .08, BE, "xXYZ") for x in np.linspace(.2, L - .2, max(2, round(L / 4.4)))]; return r
def ouest(B):
    B.sol_ext = -.1; [sol(B, *q, .02, DA, True, 8.) for q in ((-VX - 1.2, -6., -44.4, 6.), (-VX, YS, -44.4, -6.), (-VX, 6., -44.4, 39.))]; sol(B, -44.4, YS, 0, -29.2, .02, DA, True, 8.); sol(B, -44.4, 29.2, 0, 39., .02, HE2, True, 8.)
    # ---- the front: brick, three gates, the name
    r = mur(B, (-VX, 39.), (-VX, YS), -.4, 2.7, .3, BR, BR, trous=[(39 - 5., 39 - 2.6, .02, 2.45), (39 - 1.8, 39 + 1.8, .02, 2.7), (39 + 2.6, 39 + 5., .02, 2.45), (39 + 34., 39 + 36., .02, 2.45)]); L = 39 - YS; B.boite(r, 0, L, 2.7, 2.82, -.36, .06, BE, "xXyYzZ"); B.pres and [B.boite(r, x - .24, x + .24, -.3, 2.7, 0, .10, BC, "xXYZ") for x in list(np.linspace(.3, 33., 9)) + list(np.linspace(45., L - .3, 10))]
    for y in (-5.6, -2.2, 2.2, 5.6): B.boite(SOL, -VX - .1, -VX + .4, y - .28, y + .28, -.3, 4.3, BC, "xXyY"); B.boite(SOL, -VX - .16, -VX + .46, y - .34, y + .34, 4.3, 4.45, BE, "xXyYzZ"); B.bloc(SOL, -VX - .1, -VX + .4, y - .28, y + .28, -.3, 4.4, "xXyYZ")
    B.boite(SOL, -VX - .32, -VX - .17, -5.7, 5.7, 3.0, 4.15, PE, FACE, BLEU); B.boite(SOL, -VX + .47, -VX + .6, -5.7, 5.7, 3.0, 4.15, PE, FACE, BLEU); [B.bloc(SOL, *q, -5.7, 5.7, 3., 4.15) for q in ((-VX - .32, -VX - .17), (-VX + .47, -VX + .6))]; f = R((-VX - .32, 0, 0), (0, -1, 0), (0, 0, 1)); B.loin or (texte(B, f, "STADE DES TILLEULS", 0, 3.38, .56, CREME, .015), texte(B, R((-VX + .6, 0, 0), (0, 1, 0), (0, 0, 1)), "MERCI ET À BIENTÔT", 0, 3.42, .42, CREME, .015))
    if not B.loin:
        for y, a in ((1.8, 100), (-1.8, 80)): q = R((-VX + .3, y, 0), N3(V3(1., .05 if y > 0 else -.05, 0)), (0, 0, 1)); grille(B, q, .05, 1.8, .08, 2.4, 0, .16)
        # turnstiles on both sides
        for y in (-3.8, 3.8):
            for k in (-.62, .62): B.boite(SOL, -VX + 1.0, -VX + 2.2, y + k * 1.0 - .07, y + k * 1.0 + .07, .02, 1.02, PE, "xXyYZ", GRIS); B.bloc(SOL, -VX + 1.0, -VX + 2.2, y + k - .07, y + k + .07, 0, 1.02, "xXyYZ")
            B.pres and [B.barre((-VX + 1.6, y - .55, .95), (-VX + 1.6 + .42 * math.cos(g), y - .55 + .42, .95 + .42 * math.sin(g)), (0, 0, 1), .035, .035, FE) for g in (0.1, 2.2, 4.3)]
    # ---- the ticket office: two windows, a room one enters
    x0, x1, y0, y1, h = -53.2, -49., 8., 12.2, 2.9
    for k, p, q, T in (("s", (x0, y0), (x1, y0), [(.5, 1.6, 1.05, 2.1), (2.5, 3.6, 1.05, 2.1)]), ("e", (x1, y0), (x1, y1), [(1.6, 2.7, F0, 2.2)]), ("n", (x1, y1), (x0, y1), [(1.4, 2.6, F0, 2.2)]), ("w", (x0, y1), (x0, y0), [(1.4, 2.8, 1.2, 2.1)])):
        r = mur(B, p, q, -.3, h, .2, EN, EN, CREME, CREME, T)
        if B.loin: continue
        [B.cadre(r, *t, .07, .03, PE, BLEU, bas=t[2] > 1) for t in T]; B.boite(r, 0, 4.2, 0, .5, 0, .02, PE, "xXYZ", BLEU)
        if k == "s": [B.boite(r, t[0] - .1, t[1] + .1, .98, 1.05, -.45, .28, PL, "xXyYzZ", fil="x") for t in T]; ecriteau(B, r, ["GUICHETS"], 2.1, 2.52, 2.6, .5, BLEU, CREME)
        elif k == "w": B.fenetre(r, *T[0], 2, 1, t=CREME, prof=.1, casse=0, entr=-1, appui=BE); B.bloc(r, *T[0], -.12, -.08, "zZ")
        else: B.porte(r, *T[0], BLEU, 170, 1, hublot=False, cadre=False)
    plancher(B, x0 - .5, x1 + .5, y0 - .9, y1 + .4, h + .18, .18, BE, mb=EN, tb=CREME); plancher(B, x0 + .2, x1 - .2, y0 + .2, y1 - .2, F0, 0, SE, bords=""); B.dedans.append((x0 + .2, y0 + .2, x1 - .2, y1 - .2, 0, h)); B.lampes.append((-51.1, 10.1, 2.6, (1.5, 1.3, 1.), 6., False)); B.pres and B.boite(SOL, -51.6, -50.6, 10., 10.2, 2.82, 2.9, LA_, "xXyYz")
    if not B.loin: chaise(B, -52.0, 9.0, F0, 0); chaise(B, -50.1, 9.0, F0, 0); casiers(B, x0 + .5, 11.0, F0, 90, 3, BLEU); etagere(B, x1 - .45, 11.4, F0, -90, 1.0, .4) if 0 else caisse(B, x1 - .62, 11.6, F0, 0, .8, .6, .6)
    # ---- walls of the west half, notices, benches
    mur_ext(B, (-VX, YS), (0, YS), [(20., 23.6, .02, 2.3)]); mur_ext(B, (0, 39.), (-VX, 39.)); f = R((0, YS + .0, 0), (-1, 0, 0), (0, 0, 1))
    if not B.loin: [ecriteau(B, R((0, YS + .2, 0), (-1, 0, 0), (0, 0, 1)), [m], x, 1.4, 4.2, .8, *COULB[i], ht=.36) for i, (m, x) in enumerate((("CIDRE DU VALLON", 6.), ("MIEL ARBOZ", 12.), ("PAIN LEVANT", 41.)))]; f = R((-VX + .3, 0, 0), (0, 1, 0), (0, 0, 1)); [ecriteau(B, f, L, y, 1.5, 2.6, 1.2, BLEU, CREME) for y, L in ((-10., ["TRIBUNE SUD", "BUVETTE"]), (16., ["TRIBUNE NORD", "SORTIE"]))]; [banc(B, x, YS + .45, 0, 180, 2.4, .42, True) for x in (-16., -22.)]; [banc(B, -VX + .55, y, 0, 90, 2.4, .42, True) for y in (-14., 20.)]; [tonneau(B, x, YS + .5, 0) for x in (-26.2, -27.)]
def est(B):
    B.sol_ext = -.1; sol(B, 44.4, YS, VX, 39., .02, HE2, True, 8.); sol(B, 0, YS, 44.4, -29.2, .02, DA, True, 8.); sol(B, 0, 29.2, 44.4, 39., .02, HE2, True, 8.)
    mur_ext(B, (0, YS), (VX, YS), [(30., 33.6, .02, 2.3)]); r = mur_ext(B, (VX, YS), (VX, 39.), [(68., 71.6, .02, 2.3), (12., 13.4, .02, 2.2)]); mur_ext(B, (VX, 39.), (0, 39.), [(22., 24., .02, 2.3)])
    P = [(46., .0), (48.4, 1.5), (51.2, 1.7), (53.8, .0)]                    # the grass bank behind the goal
    for a, b_ in zip(P[:-1], P[1:]): quad(B, [(a[0], -20, a[1]), (b_[0], -20, b_[1]), (b_[0], 20, b_[1]), (a[0], 20, a[1])], (a[1] - b_[1], 0, 2.), HE2, bute=True)
    for s_ in (-1, 1): quad(B, [(P[0][0], s_ * 20, 0), (P[1][0], s_ * 20, 1.5), (46.9, s_ * 23.6, 0)], (0, s_, 1), HE2, bute=True); quad(B, [(P[1][0], s_ * 20, 1.5), (P[2][0], s_ * 20, 1.7), (52.6, s_ * 23.6, 0), (46.9, s_ * 23.6, 0)], (0, s_, 1), HE2, bute=True); quad(B, [(P[2][0], s_ * 20, 1.7), (P[3][0], s_ * 20, 0), (52.6, s_ * 23.6, 0)], (0, s_, 1), HE2, bute=True)
    # the score board
    f = R((52.4, 0, 0), (0, -1, 0), (0, 0, 1)); [(B.barre((52.6, y, 0), (52.6, y, 6.6), (1, 0, 0), .22, .22, PE, SOMBRE, False), B.bloc(SOL, 52.49, 52.71, y - .11, y + .11, 0, 6.6, "xXyY")) for y in (-3.4, 3.4)]; B.boite(f, -4.6, 4.6, 3.4, 6.9, 0, .3 * -1 if 0 else .12, PE, FACE, VERT); B.bloc(f, -4.6, 4.6, 3.4, 6.9, 0, .12); B.boite(f, -4.7, 4.7, 6.9, 7.05, -.3, .3, PE, FACE, CREME)
    if not B.loin: [texte(B, f, s, x, y, h, t, .135) for s, x, y, h, t in (("TILLEULS", -2.35, 6.1, .46, CREME), ("VISITEURS", 2.35, 6.1, .46, CREME), ("2", -2.2, 4.3, 1.35, JAUNE), ("1", 2.2, 4.3, 1.35, JAUNE), ("MI-TEMPS 2", 0, 3.62, .34, CREME))]; B.boite(f, -.05, .05, 4.2, 6.7, .12, .14, PE, "xXyYZ", CREME); [banc(B, 54.4, y, 0, -90, 2.4, .42, True) for y in (-26., 32.)]; f = R((VX - .2, 0, 0), (0, -1, 0), (0, 0, 1)); [ecriteau(B, f, [m], y, 1.4, 4.2, .8, *COULB[i], ht=.36) for i, (m, y) in enumerate((("TUILES BRANDAC", 17.), ("RADIO MONTAMBRE", 0.), ("VÉLOS TIRCAN", -12.)))]; [caisse(B, 54.2, y, 0, 90, 1.1, .8, .8, t) for y, t in ((-37., VERT), (-35.6, None))]
    # shed of the groundsman, open on two sides
    x0, x1, y0, y1, h = 47.6, 53.6, -42.8, -38.4, 2.7
def parking(B):
    B.sol_ext = -.1; x0, x1, y0, y1 = -99., -VX - 1.2, -15., 15.; sol(B, x0, y0, x1, y1, .02, DA, True, 8.)
    if B.loin: return
    for s_ in (-1, 1):
        [ligne(B, (x, s_ * y1), (x, s_ * (y1 - 5.2)), .035) for x in np.arange(x0 + 2, x1 - 5.9, 2.7)]
    [ligne(B, (x0 + 8 + i * 6, 0), (x0 + 11 + i * 6, 0), .035) for i in range(5)]
    for q in ((x0, x1 - 0, y1, y1 + .2), (x0, x1, y0 - .2, y0), (x0 - .2, x0, y0, -3.), (x0 - .2, x0, 3., y1)): B.boite(SOL, *q, -.1, .16, BE, "xXyYZ"); B.bloc(SOL, *q, -.1, .16, "xXyYZ")
    for x in (-90., -76., -62.): garni(B, "lampadaire", x, y1 + .6, 0, -90, bute=False); B.bloc(SOL, x - .08, x + .08, y1 + .52, y1 + .68, 0, 5, "xXyY")
    for i in range(6): B.pres and B.tube([(-59.4, 9.0 + i * .8, 0), (-59.4, 9.0 + i * .8, .8), (-58.6, 9.0 + i * .8, .8), (-58.6, 9.0 + i * .8, 0)], .025, PE, 5, CREME); B.bloc(SOL, -59.4, -58.6, 8.98 + i * .8, 9.02 + i * .8, 0, .8, "xXyYZ")
    r = R((-97., -15.5, 0), (-1, 0, 0), (0, 0, 1)); [B.barre((x, -15.56, 0), (x, -15.56, 3.), (1, 0, 0), .10, .10, PE, SOMBRE, False) for x in (-96., -92.)]; f = R((-94., -15.5, 0), (-1, 0, 0), (0, 0, 1)); ecriteau(B, f, ["PARKING", "DU STADE"], 0, 2.2, 4.2, 1.5, BLEU, CREME); B.bloc(SOL, -96.1, -91.9, -15.6, -15.46, 0, 3., "xXyYZ")
BUT = dict(terrain=[(-7.5, -25.4, .02), (7.5, -25.4, .02), (40.6, 2., .02), (-40.6, -2., .02), (0, 0, .02)], sud=[(-22.4, -35.8, F0), (-19.4, -34.9, F0), (-15.2, -35.2, F0), (-10., -36.9, F0), (-7., -36.4, F0), (-3.1, -35.6, F0), (3.2, -36.4, F0), (7., -36.4, F0), (10.2, -36.9, F0), (15., -36.2, F0), (19.6, -35.0, F0), (22.2, -37.4, F0), (0, -31., .05), (-12., -37.6, 5.2), (0, -37.6, 5.2), (12., -37.6, 5.2), (-22., -29.5, 1.2), (22., -29.5, 1.2)], nord=[(-16., 32.9, 0), (4.2, 32.9, 0), (14., 34.6, 0), (-10., 35.6, 3.7), (10., 35.6, 3.7), (0, 29.5, .9)], ouest=[(-51., 10.6, F0), (-51.8, 9.8, F0), (-22., -42.6, .02), (-26.6, -42.3, .02), (-53., -14., .02), (-46., 24., .02)], est=[(54., -34., .02), (50., 4., 1.6), (20., 37., .02), (30., -42., .02)], parking=[(-60.4, 11., .02), (-94., -13.6, .02)])
PIE = dict(terrain=(-49, -36, 49, 36), sud=(-33, -40, 33, -28), nord=(-27, 28, 27, 37.4), ouest=(-VX - 1.2, YS, 0, 39.), est=(0, YS, VX, 39.), parking=(-99., -16., -VX - 1.2, 16.))
PIECES = {f"stade_{k}": dict(vieux="gare_basse" if k == "sud" else "maison", f=f, pied=PIE[k], butin=[list(p) for p in BUT[k]]) for k, f in (("terrain", terrain), ("sud", tribune_sud), ("nord", tribune_nord), ("ouest", ouest), ("est", est), ("parking", parking))}
PIECES["stade_parking"]["plus"] = dict(a_poser=[["auto_bleue", -92.8, 12.3, 0, 0], ["auto_rouge", -84.7, 12.3, 0, 180], ["camionnette", -76.6, -12.3, 0, 0], ["auto_blanche", -68.5, -12.3, 0, 180]])
