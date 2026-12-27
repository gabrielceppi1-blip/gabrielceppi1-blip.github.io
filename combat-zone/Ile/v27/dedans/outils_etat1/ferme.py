"""BOTTE-D'OR: grande_serre (24 m of glass, tomatoes in rows), silos_ferme (two silos, a stair to the walk on top), champ_laboure (furrows, a tile of 20 x 16 m that repeats)."""
from base272 import *
LS_, LI, LH = [], [], []; b.MATS["ind_terre"] = dict(couleur="nat_sol3.webp", rugosite=.98, metal=0., verre=False); COTE["ind_terre"] = 3.; b.MATS["ind_neige"] = dict(couleur="nat_sol9.webp", rugosite=.8, metal=0., verre=False); COTE["ind_neige"] = 4.
def rang(B, x, y0, y1, g, h=1.9):
    """A row of tomato plants on its bed, tied to wires."""
    B.boite(SOL, x - .30, x + .30, y0, y1, 0, .32, BE, "xXyY"); B.boite(SOL, x - .27, x + .27, y0 + .03, y1 - .03, .24, .29, "ind_terre", "Z"); B.bloc(SOL, x - .30, x + .30, y0, y1, 0, 1.25, "xXyYZ"); n = round((y1 - y0) / .62); q = B.loc((x, y0, 0))
    if not B.pres: return B.boite(SOL, x - .22, x + .22, y0 + .1, y1 - .1, .29, h * .93, HE2, "xXyYZ", 0)
    [B.tube([(x, y, .2), (x, y, h + .15)], .02, PE, 4, GRIS) for y in np.linspace(y0 + .1, y1 - .1, 5)]; B.tube([(x, y0 + .1, h + .1), (x, y1 - .1, h + .1)], .008, PE, 3, GRIS)
    for i in range(n):
        y = y0 + (y1 - y0) * (i + .5) / n; e = q.uniform(.30, .40); hh = h * q.uniform(.86, 1.05); d = V3(.24, e, 0); u = (.26, .49) if (i + g) % 2 else (.49, .26)
        for d in (V3(.10, e, 0), V3(.26, -.12, 0)): c = V3(x, y, .28); B.tri(FEU, np.array([c - d, c + d, c + d + V3(0, 0, hh - .28), c - d + V3(0, 0, hh - .28)]), V3(0, 0, 1), np.array([(u[0], .488), (u[1], .488), (u[1], .31), (u[0], .31)]), 0, [(0, 1, 2), (0, 2, 3), (0, 2, 1), (0, 3, 2)])
        for k in range(3): s_ = 1 if (i + k) % 2 else -1; B.tour((x + s_ * .17, y + q.uniform(-.2, .2), .55 + k * .42 + q.uniform(-.1, .1)), [(0, 0), (.055, .03), (.05, .08), (0, .1)], PE, 5, (TOMATE, TOMATE, ORANGE, FRAIS)[(i * 3 + k + g) % 4])
@meuble_
def rempotage(B, r, L=1.8):
    w = L / 2; bx(B, r, (-w, w, -.35, .35, .80, .86), PL, 0, "xXyYzZ", "x"); [bx(B, r, (*sorted((s_ * w, s_ * (w - .07))), -.33, .33, 0, .8), PO, 0, "xXyY") for s_ in (-1, 1)]; bx(B, r, (-w, w, -.3, .3, .25, .29), PL, 0, "xXyYzZ", "x")
    for i in range(6): B.tour(r.p(-w + .2 + i * .28, (i % 2) * .2 - .05, .86 if i < 4 else .29), [(.07, 0), (.10, .16), (.085, .16), (0, .14)], TU, 7); i < 4 and i % 2 == 0 and B.tour(r.p(-w + .2 + i * .28, (i % 2) * .2 - .05, 1.0), [(.05, 0), (.12, .1), (.02, .25)], PE, 5, FRAIS)
    return w, .35, .9, "table de rempotage"
def serre(B):
    X, Y, he, hf = 4.85, 11.85, 2.9, 4.75; t = BLANC; B.sol_ext = 0.; q_ = math.hypot(X, hf - he); nb = 10
    if B.pres: LS_.clear()
    T = {"s": [(-.95, .95)], "n": [(-.95, .95)], "e": [(-6.2, -4.8)], "w": [(4.8, 6.2)]}
    for c, p, q, f in (("s", (-X, -Y), (X, -Y), lambda v: v + X), ("e", (X, -Y), (X, Y), lambda v: v + Y), ("n", (X, Y), (-X, Y), lambda v: X - v), ("w", (-X, Y), (-X, -Y), lambda v: Y - v)):
        r, L = repere(p, q); u = 0.; O = sorted(tuple(sorted((f(a), f(b_)))) for a, b_ in T[c]); H = (lambda a: he + (hf - he) * (1 - abs(2 * a / L - 1))) if c in "sn" else (lambda a: he)
        for a, b_ in O + [(L, L)]: a - u > .05 and (B.boite(r, u, a, -.4, .55, -.18, 0, BR, "xXyYzZ"), B.boite(r, u - .02, a + .02, .55, .62, -.2, .03, SE, "xXyYZz"), B.bloc(r, u, a, -.4, .62, -.18, 0)); u = b_
        A = [L * i / (4 if c in "sn" else nb) for i in range((4 if c in "sn" else nb) + 1)]; A = sorted({*A, *([L / 2] if c in "sn" else []), *[v for o in O for v in o]})
        for a, b_ in zip(A[:-1], A[1:]):
            o = any(p_[0] <= a + .01 and b_ - .01 <= p_[1] for p_ in O); z0 = 2.3 if o else .62; g = [(a, z0, -.08), (b_, z0, -.08), (b_, H(b_), -.08), (a, H(a), -.08)]; B.face(r, g, VE); B.bute([r.p(*v) for v in g]); B.bute([r.p(*v) for v in g][::-1])
            if not B.loin and not o: B.boite(r, a, b_, 1.75, 1.80, -.11, -.05, PE, "yYzZ", t)
        for a in A: B.loin or B.boite(r, a - .035, a + .035, .0 if any(abs(a - v) < .02 for o in O for v in o) else .6, H(a), -.13, -.02, PE, "xXzZ", t)
        for a, b_ in O:
            B.loin or B.boite(r, a, b_, 2.3, 2.38, -.13, .0, PE, "yYzZ", t)
            if B.pres: [B.boite(R(r.p(u_, 0, -.05), r.x * k_ * .1 + r.z, r.y), *w_, -.02, .02, PE if len(w_) > 4 else VE, "xXyYzZ", t) for u_, k_ in ((a + .03, -1), (b_ - .03, 1)) for w_ in ((0, .06, .03, 2.25), ((b_ - a) / 2 - .1, (b_ - a) / 2 - .04, .03, 2.25), (.06, (b_ - a) / 2 - .1, .03, .10), (.06, (b_ - a) / 2 - .1, 1.05, 1.12), (.06, (b_ - a) / 2 - .1, 2.18, 2.25))] if 0 else None
    for s_ in (-1, 1):
        r = R((s_ * (X + .12), -s_ * Y, he - .05), (0, s_, 0), N3(V3(-s_ * X, 0, hf - he))); l = q_ + .12; B.face(r, [(0, 0), (2 * Y, 0), (2 * Y, l), (0, l)], VE); B.loin or B.face(r, [(0, 0, -.02), (0, l, -.02), (2 * Y, l, -.02), (2 * Y, 0, -.02)], VE); Q = [r.p(0, 0), r.p(2 * Y, 0), r.p(2 * Y, l), r.p(0, l)]; B.bute(Q); B.bute(Q[::-1])
        for i in range(nb + 1): u = 2 * Y * i / nb; B.boite(r, u - .035, u + .035, 0, l, -.02 if B.pres else 0, .06, PE, "xXZz", t)
        for v in (0.02, l / 3, 2 * l / 3): B.loin or B.boite(r, 0, 2 * Y, v - .025, v + .025, .0, .05, PE, "yYZ", t)
        if B.pres: [B.face(R(r.p(2 * Y * (i + .5) / nb, l * .70, .05), r.x, N3(r.y - r.z * -.35)), [(-1.1, 0), (1.1, 0), (1.1, 1.3), (-1.1, 1.3)], VE) for i in (2, 5, 8)]
    B.barre((0, -Y, hf + .03), (0, Y, hf + .03), (0, 0, 1), .12, .10, PE, t, False)
    if not B.loin: [(B.barre((-X + .1, y, he), (X - .1, y, he), (0, 0, 1), .06, .08, PE, t, False), B.barre((0, y, he), (0, y, hf), (1, 0, 0), .05, .05, PE, t, False)) for y in np.linspace(-Y + 2 * Y / 5, Y - 2 * Y / 5, 4)]
    B.boite(SOL, -X, X, -Y, Y, -.3, .03, SE, "Z", 0) if not B.pres else B.nappe(SOL.a(0, 0, .03), -X, X, -Y, Y, SE, 0, "plat", rangs=tuple(np.linspace(-Y, Y, 7)), pas=2.5); B.bute([(-X, -Y, .03), (X, -Y, .03), (X, Y, .03), (-X, Y, .03)])
    for i, x in enumerate((-2.55, 2.55, -1.35 if 0 else -4.3, 4.3)):
        for y0, y1 in (((-9.2, -.8), (.8, 9.2)) if abs(x) < 3 else ((-4.2 if x > 0 else -9.2, 9.2 if x > 0 else 4.2),)): rang(B, x, y0, y1, i)
    if not B.pres: return
    [lampe(B, 0, y, 3.2, 1.0, 8) for y in (-8, 0, 8)]; B.lampes[:] = [(*l[:3], tuple(v * .6 for v in l[3]), *l[4:]) for l in B.lampes]
    s = Salle(B, LS_, -X + .2, -Y + .2, X - .2, Y - .2, .03, 1.6, 2, None, None, pris=[(-2.9, -9.2, -2.2, 9.2), (2.2, -9.2, 2.9, 9.2), (-4.65, -9.2, -3.95, 4.2), (3.95, -4.2, 4.65, 9.2), (-.95, -Y, .95, -Y + 1.2), (-.95, Y - 1.2, .95, Y), (3.6, -6.3, X, -4.7), (-X, 4.7, -3.6, 6.3)]); import tours
    s.fait(rempotage, 1.85, .72, 1.1, "sn", devant=.5); s.fait(rempotage, 1.85, .72, 1.1, "sn", devant=.5, dit=False); s.fait(tours.cagettes, 1.3, .7, .8, "ew", devant=.3, dit=False); s.fait(tours.cagettes, 1.3, .7, .8, "sn", devant=.3, dit=False); s.mur("d_tonneau", "nw", devant=0., dit=False); s.mur("d_seau", "se", devant=0., dit=False); s.fait(caisse, .95, .65, .6, "sn", devant=.2, dit=False, w=.9, d=.6, h=.6); s.butin(4)
def silos(B):
    t = BLANC; B.sol_ext = 0.; zp = 9.6; H = 10.6
    if B.pres: LI.clear(); NIVEAUX.update([zp])
    B.boite(SOL, -4.9, 4.9, -4.9, 4.4, -.4, .12, BE, "xXyYZ"); B.bloc(SOL, -4.9, 4.9, -4.9, 4.4, -.4, .12)
    for i, x in enumerate((-2.45, 2.45)):
        R_, c, n = 2.2, (x, 1.9), 20 if B.pres else 10 if B.moyen else 8; A = [2 * math.pi * k / n for k in range(n + 1)]
        P = lambda a, r_, z_: (c[0] + r_ * math.cos(a), c[1] + r_ * math.sin(a), z_)
        for a, b_ in zip(A[:-1], A[1:]):
            r, l = repere(P(a, R_, 0)[:2], P(b_, R_, 0)[:2]); B.nappe(r, 0, l, .12, H, TO, (BLANC, CREME)[i], "plat", rangs=tuple(np.linspace(.12, H, 7 if B.pres else 3)), pas=3.); B.bute([r.p(0, 0), r.p(l, 0), r.p(l, H), r.p(0, H)]); m = V3(math.cos((a + b_) / 2), math.sin((a + b_) / 2), 0)
            quad(B, [P(a, R_ + .12, H - .05), P(b_, R_ + .12, H - .05), P(b_, .35, H + 1.7), P(a, .35, H + 1.7)], m + V3(0, 0, 1.2), "ind_zinc", bute=True)
        B.tour((*c, H + 1.65), [(.42, 0), (.42, .3), (.5, .32), (0, .55)], "ind_zinc", 8)
        for z_ in ((.3, 2.3, 4.3, 6.3, 8.3, H - .1) if B.pres else ()): B.tube([P(a, R_ + .01, z_) for a in A], .045, PE, 5, GRIS)
        if not B.loin: f = R((x, 1.9 - R_ - .02, 0), (1, 0, 0), (0, 0, 1)); B.boite(f, -.5, .5, .5, 1.7, -.2, .12, PE, "xXyYZ", (TOMATE, VERT)[i]); B.pres and texte(B, R((x, 1.9 - R_ - .03, 0), (1, 0, 0), (0, 0, 1)), "AB"[i], 0, 5.2, 1.5, (TOMATE, VERT)[i], .05, gras=1.3)
    B.barre((-2.45, 1.9, H + 1.9), (2.45, 1.9, H + 1.9), (0, 0, 1), .4, .4, PE, GRIS, False); B.barre((0, 3.6, .3), (0, 1.9, H + 1.9), (1, 0, 0), .3, .3, PE, GRIS, False); B.bute_barre((0, 3.6, .3), (0, 1.9, H + 1.9), .15)
    # three flights in front, then the walk on top
    f_ = ((-1.9, -4.35, .12, 1), (1.9, -3.3, 3.28, -1), (-1.9, -4.35, 6.44, 1)); L, h = 4.0, 3.16
    for x, y, z_, d in f_: B.escalier((x - d * .1, y, z_), (d, 0), L, h, .98, JAUNE, SOMBRE, marche=.2, gardes=(1, 1), dessous=z_ < 1); RAIDES.append((38.3, .98))
    for x0, x1, z_, op in ((2.0, 3.3, 3.28, 1), (-3.3, -2.0, 6.44, -1)): plancher(B, x0, x1, -4.88, -2.78, z_, .08, LM, mb=PE, tb=SOMBRE); u = x1 - .04 if op > 0 else x0 + .04; B.garde([((x0 if op > 0 else x1), -4.86, z_), (u, -4.86, z_), (u, -2.80, z_), ((x0 if op > 0 else x1), -2.80, z_)], 1.05, JAUNE)
    plancher(B, -4.6, 4.6, -2.3 if 0 else -2.4, -.45, zp, .1, LM, mb=PE, tb=SOMBRE); plancher(B, 2.0, 3.3, -4.88, -2.4, zp, .08, LM, mb=PE, tb=SOMBRE); G = lambda *P_: B.garde([(*p, zp) for p in P_], 1.05, JAUNE); G((2.0, -4.86), (3.26, -4.86), (3.26, -2.36), (4.56, -2.36), (4.56, -.48)); G((-4.56, -.48), (-4.56, -2.36), (2.04, -2.36)); G((2.04, -2.36), (2.04, -3.75))
    [(B.barre((x, y, 0), (x, y, z_), (1, 0, 0), .12, .12, PE, SOMBRE, False), B.bloc(SOL, x - .07, x + .07, y - .07, y + .07, 0, z_, "xXyY")) for x, y, z_ in ((3.25, -4.83, zp), (3.25, -2.45, zp), (-3.25, -4.83, 6.4), (-3.25, -2.85, 6.4), (-4.5, -2.35, zp), (4.5, -2.35, zp))]
    if B.pres: sacs(B, -4.1, -1.9, .12, 90, 2, 1, 4) if 0 else None; s = Salle(B, LI, -4.8, -4.8, 4.8, 4.3, .12, 3., 3, None, None, murs="we", pris=[(-4.65, -.35, 4.65, 4.2), (-2.2, -4.9, 2.4, -2.7), (3.1, -4.9, 3.4, -4.7), (3.1, -2.6, 3.4, -2.3), (-3.4, -4.95, -3.1, -4.7), (-3.4, -3., -3.1, -2.7)]); s.mur("d_fut", "we", devant=0., dit=False); s.mur("d_tonneau", "we", devant=0., dit=False); LI.extend([[-4.0, -4.0, .12], [0., -1.6, .12], [-3.8, -1.4, zp], [2.6, -3.6, zp]])
def champ(B):
    """Furrows along y; seen from the side one row follows the other at the same step."""
    X, Y, p = 10., 8., .8; n = round(2 * X / p); h = .17
    if B.pres: LH.clear()
    ys = np.linspace(-Y, Y, 9 if B.pres else 2)
    if 1:
        for i in range(n):
            x = -X + p * i; Q = ((x, .0), (x + .22, h), (x + .42, h), (x + .64, 0.), (x + p, 0.))
            for (a, za), (b_, zb) in zip(Q[:-1], Q[1:]): m = N3(V3(-(zb - za), 0, b_ - a)); [quad(B, [(a, y0, za), (b_, y0, zb), (b_, y1, zb), (a, y1, za)], m, "ind_terre") for y0, y1 in zip(ys[:-1], ys[1:])]
            if B.pres and i % 2 == 0: q = B.loc((x, 0, 0)); [B.tour((x + .32, y + q.uniform(-.2, .2), h - .02), [(.05, 0), (.10, .07), (.02, .16)], PE, 4, FRAIS) for y in np.arange(-Y + .6, Y, 1.25)]
        [B.boite(SOL, -X, X, *q, -.2, .0, "ind_terre", f) for q, f in (((-Y - .01, -Y), "y"), ((Y, Y + .01), "Y"))]
    B.bute([(-X, -Y, .06), (X, -Y, .06), (X, Y, .06), (-X, Y, .06)]); B.pres and LH.extend([[-6., 3., .06], [5., -4., .06]])
PIECES = {"grande_serre": dict(vieux="maison", f=serre, pied=(-5., -12., 5., 12.), butin=LS_, plus=dict(marge=3.)), "silos_ferme": dict(vieux="maison", f=silos, pied=(-5., -5., 5., 5.), butin=LI, plus=dict(marge=3.)), "champ_laboure": dict(vieux="maison", f=champ, pied=(-10., -8., 10., 8.), butin=LH, plus=dict(marge=3., pas=[20, 16], a_poser=[["tracteur_rouge", 3.2, 1.0, .1, 180]]))}
