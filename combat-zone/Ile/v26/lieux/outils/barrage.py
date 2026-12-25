"""The dam of Malrive: crest road, two towers, gallery at -7 m with its doors on both faces, stairs down to the river, gated spillway. z = 0 is the crest (31.4 in the valley), +y the empty basin, -y the gorge; the water of the gorge is at -31.4."""
from base26 import *
from radio import tambour
from chantiers import touret
EN = "ind_enduit"; ZB, ZG, HG = -37., -7., 2.4; yf = lambda z: -4.7 - max(0., -2.6 - z) * .34
SX = (0., 11.); G1, G2, N1, N2 = (-12.6, -11.4), (12.2, 13.4), (-4.7, -3.5), (13.35, 14.45)
def face_aval(B, x0, x1, za, zb):
    """The great sloping face towards the gorge."""
    Zs = sorted({za, zb, *[z for z in (-2.6, -7., -12., -18., -25., -31.) if za < z < zb and not B.loin or z == -2.6 and za < z < zb]}); n = max(1, round((x1 - x0) / (4. if B.pres else 12. if B.moyen else 99)))
    for a, b in zip(Zs[:-1], Zs[1:]):
        [quad(B, [(x0 + (x1 - x0) * i / n, yf(a), a), (x0 + (x1 - x0) * (i + 1) / n, yf(a), a), (x0 + (x1 - x0) * (i + 1) / n, yf(b), b), (x0 + (x1 - x0) * i / n, yf(b), b)], (0, -1, .2), BE if a > -20 else BU) for i in range(n)]
    for a, b in ([(za, zb)] if zb <= -2.6 or za >= -2.6 else [(za, -2.6), (-2.6, zb)]): B.bute([(x0, yf(a), a), (x1, yf(a), a), (x1, yf(b), b), (x0, yf(b), b)])
def couloir(B, axe, v0, v1, a0, a1, z, h, t0=(), t1=(), bouts="", m=BE, t=0, ti=GRIS, sol=DA):
    """A passage inside the concrete: seen from inside only. axe 'x' runs along x, between y = v0 and v1. t0, t1: doorways (a, b) in the low and the high wall."""
    P = (lambda a, v: (a, v)) if axe == "x" else (lambda a, v: (v, a)); e = .06; H = z + 2.15; lo, hi = [(P(a0, v0 - e), P(a1, v0 - e), t0), (P(a1, v1 + e), P(a0, v1 + e), t1)], None
    for (p, q, T), inv in zip(lo, (0, 1)):
        if axe == "y": p, q = q, p; inv = 1 - inv
        T_ = [((a1 - b, a1 - a) if inv else (a - a0, b - a0)) + (z, H) for a, b in T]; mur(B, p, q, z, z + h, e, m, EN if m == EN else m, t, t, T_, bute=True)
    for a, s_ in ((a0, 1), (a1, -1)):
        if (s_ > 0 and "0" in bouts) or (s_ < 0 and "1" in bouts): p, q = P(a - s_ * 0, v0), P(a, v1); quad(B, [(*p, z), (*q, z), (*q, z + h), (*p, z + h)], (*P(s_, 0), 0), m, t, bute=True)
    x0, x1 = (a0, a1) if axe == "x" else (v0, v1); y0, y1 = (v0, v1) if axe == "x" else (a0, a1); plancher(B, x0, x1, y0, y1, z, 0., sol, bords=""); B.loin or B.nappe(R((0, 0, z + h), (1, 0, 0), (0, 1, 0)), x0, x1, y0, y1, m, t, envers=True, rangs=(y0,), pas=3.); B.bute([(x0, y1, z + h), (x1, y1, z + h), (x1, y0, z + h), (x0, y0, z + h)])
def parapet(B, x0, x1, s_, h=1.05):
    """The wall along the crest, its cap; thick enough to hide a man who kneels."""
    y0, y1 = (4.55, 4.9) if s_ > 0 else (-4.9, -4.55); B.boite(SOL, x0, x1, y0, y1, .1, .1 + h, BE, "xXyY"); B.boite(SOL, x0 - .03, x1 + .03, y0 - .05, y1 + .05, .1 + h, .22 + h, PE, FACE, CREME); B.bloc(SOL, x0, x1, y0, y1, .1, .22 + h, "xXyYZ")
def tour(B, xa, xb, A=True):
    """One tower on the basin side: base in the rock, room on the crest, stairs down, stairs up."""
    ya, yb, g = 5., 11., lambda x: x if A else xa + xb - x; e = .3; bas = -17. if A else -14.; c = BLEU if A else ORANGE; X0, X1, Y1 = xa + e, xb - e, yb - e; L = 3.55 * 3.1 / 3.55; h1, h2 = -3.45, -7.
    pt = (9.45, 10.6, h2, h2 + 2.1) if A else (9.45, 10.6, h1, h1 + 2.1); quatre(B, xa, xb, ya, yb, bas, .1, {"w" if A else "e": [pt]}, ep=e, me=BE, mi=BE, sauf="s", cadre=c)
    # down: first flight along the north wall, landing, second flight
    xt, xl = g(xa + 4.6), g(xa + 1.5); d = 1 if A else -1; D = lambda a, b: (min(a, b), max(a, b)); wall_ = g(X0) if A else X1; raide(B, (xl, 10.05, h1), (d, 0), .1 - h1, 1.1, JAUNE, pente=48.9, dessous=not A); hole = (*D(xt, g(xa + 2.7)), 9.45, Y1)
    up = (*D(g(X0), g(X0 + 1.18)), 6.47, 8.35); plancher(B, X0, X1, ya, Y1, .1, .2, DA, 0, BE, trous=[hole], bords=""); B.garde([(xt, 9.42, .1), (g(xa + 2.7), 9.42, .1), (g(xa + 2.7), Y1 - .02, .1)], 1.0, JAUNE)
    if A:
        plancher(B, *D(X0, xl), ya, Y1, h1, .2, DA, 0, BE, bords="X"); raide(B, (xt, 8.75, h2), (-1, 0), h1 - h2, 1.1, JAUNE, pente=48.9); plancher(B, X0, X1, ya, Y1, h2, .2, DA, 0, BE, bords=""); B.garde([(xl - .02, ya + .1, h1), (xl - .02, 8.15, h1)], 1.0, JAUNE)
        plancher(B, xa - 2.1, xa, 9.2, 10.85, h2, .5, BE); B.loin or (armoire_elec(B, -2.4, 5.35, h2, 180, 1.4, 1.8, .45), caisse(B, -2.3, 10.1, h2, 0, 1.1, .7, .7, ORANGE)); globe(B, -4.2, 6.4, h1 - .02, port=9.) if 0 else globe(B, -4.2, 6.4, -.12, port=9.)
    else:
        plancher(B, X0, X1, ya, Y1, h1, .2, DA, 0, BE, trous=[(*D(xl, xl - 1.95), ya, 6.6)], bords=""); raide(B, (xt, 5.95, h2), (1, 0), h1 - h2, 1.1, JAUNE, pente=48.9); plancher(B, X0, xl, ya, 6.6, h2, .2, DA, 0, BE, bords=""); mur(B, (X0, 6.6), (xl + 1.2, 6.6), h2, h1 - .2, .1, BE, BE) if 0 else mur(B, (xl + 1.2, 6.6), (X0, 6.6), h2, h1 - .2, .1, BE, BE); B.garde([(xl - 1.98, ya + .08, h1), (xl - 1.98, 6.62, h1), (xl, 6.62, h1)], 1.0, JAUNE)
        plancher(B, xb, xb + 1.4, 9.2, 10.85, h1, .5, BE); plancher(B, xb + 1.4, xb + 2.2, 9.2, 10.85, h1 - .22, .5, BE); globe(B, 15., 8.2, -.12, port=8.); globe(B, 14., 5.8, h1 - .22, port=5.); B.loin or [fut(B, x, y, h1, t) for x, y, t in ((13.8, 7.4, BLEU), (13.8, 8.05, ROUGE))]
    # room on the crest
    f, z2 = .1, 3.3; mid = (xa + xb) / 2; W = lambda a, b, z=f: (a, b, z + .95, z + 2.0); k = dict(ep=e, me=EN, mi=EN, te=CREME, ti=CREME, mt=BE, fen=c, cadre=c); dd = (mid - .6, mid + .6, f, f + 2.15); G = quatre(B, xa, xb, ya, yb, f, z2 - .2, dict(s=[dd] + [W(*sorted((g(xa + 4.1), g(xa + 5.4))))], n=[W(*sorted((g(xa + 3.2), g(xa + 5.2))))], w=[W(8.4, 10.) if A else W(9.0, 10.2)], e=[W(6.2, 8.8)]), **k); vt = dict(z=c)
    if not B.loin: g_, T = G["s"]; B.porte(g_, *next(t for t in T if t[2] < f + .1), c, 172, 1, cadre=False); [B.boite(r_, 0, l, f, f + .5, .0, .03, BE, "xXyYZ") for r_, l in ((G["n"][0], 6.), (G["e"][0], 6.), (G["w"][0], 6.))]
    raide(B, (g(X0 + .6), 8.9, f), (0, -1), z2 - f, 1.1, JAUNE); globe(B, mid + d * .6, 7.6, z2 - .22)
    if A:
        plancher(B, xa - .1, xb + .1, ya, yb + .1, z2, .2, DA, 0, EN, CREME, trous=[up]); plancher(B, xa, xb, 3.55, ya, z2, .16, PE, BLEU, PE, CREME, bords="xXy"); B.garde([(xa + .03, ya, z2), (xa + .03, 3.58, z2), (xb - .03, 3.58, z2), (xb - .03, ya, z2)], 1.05, BLEU); V = lambda a, b: (a, b, z2 + .85, z2 + 2.1); G = quatre(B, xa, xb, ya, yb, z2, 6.2, dict(s=[V(xa + .4, xa + 2.2), (xa + 2.4, xa + 3.55, z2, z2 + 2.1), V(xa + 3.8, xb - .4)], n=[V(xa + .4, xa + 2.8), V(xa + 3.2, xb - .4)], w=[V(5.5, 7.8), V(8.2, 10.6)], e=[V(5.5, 7.8), V(8.2, 10.6)]), **k)
        if not B.loin: g_, T = G["s"]; B.porte(g_, *next(t for t in T if t[2] < z2 + .1), c, 172, 1, cadre=False)
        B.garde([(-5.70, 6.5, z2), (-5.70, 8.38, z2), (-6.86, 8.38, z2)], 1.0, JAUNE); plancher(B, xa - .5, xb + .5, ya - .5, yb + .5, 6.4, .2, PE, BLEU, EN, CREME); B.boite(SOL, xa + .8, xb - .8, ya + .8, yb - .8, 6.4, 6.75, PE, "xXyYZ", CREME); B.loin or (B.tube([(-2.2, 9.8, 6.7), (-2.2, 9.8, 10.2)], .05, PE, 7, ORANGE), tambour(B, (-2.2, 9.8, 9.0), 160, .5), B.tour((-2.2, 9.8, 10.2), [(.07, 0), (.07, .16), (0, .2)], LA_, 8))
        B.loin or (pupitre(B, -3.2, 10.2, z2, 0, 2.2, MACHINE), chaise(B, -3.2, 9.3, z2, 0), table(B, -2.4, 6.6, z2, 90, 1.4, .8), casiers(B, -6.4, 9.6, z2, 90, 3, BLEU), B.signe(sols(-2.4, 6.6, z2 + .765, 90), "carte", -.62, .62, -.31, .31, .004), table(B, -2.3, 7.6, f, 90, 1.5, .75), chaise(B, -3.1, 7.6, f, 90), B.signe(R((-1.5, 0, 0), (0, -1, 0), (0, 0, 1)), "tableau", -5.9, -5.25, f + 1.1, f + 1.45, .01)); globe(B, -3.4, 8., 6.2); B.dedans.append((X0, ya + .3, X1, Y1, z2 - .02, 6.2))
    else:
        plancher(B, xa - .15, xb + .15, ya - .1, yb + .15, z2, .2, DA, 0, EN, CREME, trous=[up]); [(B.boite(SOL, *q, z2, z2 + .95, EN, "xXyYZ", CREME), B.bloc(SOL, *q, z2, z2 + .95, "xXyYZ")) for q in ((xa, xb, ya, ya + .2), (xa, xb, yb - .2, yb), (xa, xa + .2, ya + .2, yb - .2), (xb - .2, xb, ya + .2, 7.2), (xb - .2, xb, 8.6, yb - .2))]; B.garde([(xb - .1, 7.2, z2), (xb - .1, 8.6, z2)], 1.0, ORANGE); u = g(X0 + 1.2); B.garde([(u, 6.5, z2), (u, 8.38, z2), (g(X0 + .02), 8.38, z2)], 1.0, JAUNE); caisse(B, 17.6, 9.8, z2, 10, 1.1, .8, .8, BLEU)
        if not B.loin: B.tube([(13.9, 5.9, z2), (13.9, 5.9, z2 + 1.3)], .06, PE, 7, GRIS); B.tube([(14.0, 5.4, z2 + 1.55), (13.9, 5.8, z2 + 1.5), (13.88, 6.05, z2 + 1.47)], [.30, .28, .10], PE, 14, ORANGE); B.tube([(14.0, 5.40, z2 + 1.55), (14.0, 5.395, z2 + 1.55)], [.27, .0], LA_, 14); etabli(B, 13.7, 7.1, f, 90, 2.0, .7, ORANGE, outils=False); etagere(B, 13.6, 8.9, f, 90, 1.0, .45, 1.9, 4, BLEU)
    B.dedans += [(X0, ya + .3, X1, Y1, f - .02, z2 - .2), (X0, ya, X1, Y1, h2 - .02, -.1)]; ecriteau(B, G["s"][0] if 0 else R((0, ya, 0), (1, 0, 0), (0, 0, 1)), ["VANNES" if A else "GALERIE"], g(xa + 4.75), 2.62, 1.3, .36, c); ecriteau(B, R((xa, 0, 0), (0, -1, 0), (0, 0, 1)) if A else R((xb, 0, 0), (0, 1, 0), (0, 0, 1)), ["BARRAGE", "DE MALRIVE"], -6.9 if A else 10.0 if 0 else 5.75 if 0 else 9.6, 2.15 if A else 2.0, 1.7, .8, BLEU) if A else ecriteau(B, R((xb, 0, 0), (0, 1, 0), (0, 0, 1)), ["BARRAGE", "DE MALRIVE"], 9.85, 2.1, 1.7, .8, BLEU)
def barrage(B):
    B.sol_ext = -99.; a, b = SX; zc = -3.
    plancher(B, -46., 46., -4.9, 5., .1, .66, DA, 0, BE, pas=2.6); [B.boite(SOL, -46., 46., s_ * 4.05 - .1, s_ * 4.05 + .1 if s_ > 0 else s_ * 4.05 + .1, .1, .20, BE, "xXyYZ") for s_ in (-1, 1)]; B.loin or [B.ligne(x, 0, x + 2.4, 0, .1, .13, "blanc") for x in np.arange(-44., 44., 5.)]; B.loin or [B.ligne(-45.6, s_ * 3.8, 45.6, s_ * 3.8, .1, .10, "jaune") for s_ in (-1, 1)]
    # faces
    [face_aval(B, *q) for q in ((-46., G1[0], ZB, -.56), (*G1, ZB, ZG), (*G1, ZG + HG, -.56), (G1[1], a, ZB, -.56), (b, G2[0], ZB, -.56), (*G2, ZB, ZG), (*G2, ZG + HG, -.56), (G2[1], 46., ZB, -.56))]; mur(B, (46., 5.), (-46., 5.), -20., -.56, .3, BE, BE, trous=[(46 - q[1], 46 - q[0], ZG, ZG + 2.15) for q in (N1, N2)] + [(46 - 10., 46 - 1., zc, -.561)])
    B.pres and [quad(B, [(x - .03, yf(za) - .012, za), (x + .03, yf(za) - .012, za), (x + .03, yf(zb) - .012, zb), (x - .03, yf(zb) - .012, zb)], (0, -1, .2), BU, GRIS) for x in (-38.5, -31., -23.5, -16., 19., 26.5, 34., 41.5) for za, zb in ((-31., -2.6), (-2.6, -.56))]; B.loin or [B.coul.append((x - w, yf(-30) - 1, x + w, -4.6, -26., -1., f)) for x, w, f in ((-34., 2.5, .8), (-21., 3.5, .6), (16.5, 1.5, .9), (30., 3., .7))]; texte(B, R((0, -4.7, 0), (1, 0, 0), (0, 0, 1)), "BARRAGE DE MALRIVE", -29.5, -2.35, 1.4, BLEU, .02)
    # the spillway: notch under the road, two gates, chute between its walls, spoon at the foot
    for x0, x1 in ((a, a + 1.), (b - 1., b)):
        o = 1.7; Zw = (-.56, -2.6, -14., -28.) if not B.loin else (-.56, -28.); top = [V3(0, yf(z) - (o if z < -.6 else .0), z) for z in Zw]; back = [V3(0, yf(z), z) for z in Zw]
        for i in range(len(Zw) - 1):
            P, Q, S1, S2 = top[i], top[i + 1], back[i], back[i + 1]; X = lambda x, p: (x, p[1], p[2]); quad(B, [X(x0, P), X(x1, P), X(x1, Q), X(x0, Q)], (0, -1, .3), BE, bute=True); [quad(B, [X(x, P), X(x, Q), X(x, S2), X(x, S1)], (s_, 0, 0), BE, bute=True) for x, s_ in ((x0, -1), (x1, 1))]
        q = [(yf(-28.) - o, -28.), (-18.9, -29.2), (-18.9, ZB), (yf(-28.), ZB), (yf(-28.), -28.)]; [quad(B, [(x, y, z) for y, z in q], (s_, 0, 0), BE, bute=True) for x, s_ in ((x0, -1), (x1, 1))]; quad(B, [(x0, *q[0]), (x1, *q[0]), (x1, *q[1]), (x0, *q[1])], (0, -.2, 1), BE, bute=True); quad(B, [(x0, *q[1]), (x1, *q[1]), (x1, *q[2]), (x0, *q[2])], (0, -1, 0), BE, bute=True)
        [quad(B, [(x, -4.7, zc), (x, 5., zc), (x, 5., -.56), (x, -4.7, -.56)], (s_, 0, 0), BE, bute=True) for x, s_ in (((x1, 1),) if x0 == a else ((x0, -1),))]; B.bute([(x0, -4.7, -.56), (x1, -4.7, -.56), (x1, -4.7, -2.6), (x0, -4.7, -2.6)]); quad(B, [(x0, -4.7, -.56), (x1, -4.7, -.56), (x1, -4.7, -2.6), (x0, -4.7, -2.6)], (0, -1, 0), BE)
    PC = [(5., zc), (-4.2, zc), (-4.9, -3.4), (yf(-6.), -6.), (yf(-14.), -14.), (yf(-24.), -24.), (-13.3, -28.), (-14.9, -30.2), (-16.8, -30.9), (-18.9, -30.3)]
    for (y0, z0), (y1, z1) in zip(PC[:-1], PC[1:]): n = V3(0, z1 - z0, y0 - y1) * (1 if y0 - y1 > 0 else -1); [quad(B, [(xa, y0, z0), (xb, y0, z0), (xb, y1, z1), (xa, y1, z1)], n, BU) for xa, xb in ((1., 4.), (4., 7.), (7., 10.))]; B.bute([(1., y0, z0), (1., y1, z1), (10., y1, z1), (10., y0, z0)])
    quad(B, [(1., -18.9, -30.3), (10., -18.9, -30.3), (10., -18.9, ZB), (1., -18.9, ZB)], (0, -1, 0), BU, bute=True); B.boite(SOL, 5.2, 5.8, -4.6, 5.9, zc, -.56, BE, "xXyY"); B.bloc(SOL, 5.2, 5.8, -4.6, 5.9, zc, -.56, "xXyY")
    for x0, x1 in ((1.05, 5.15), (5.85, 9.95)):
        B.boite(SOL, x0, x1, 4.1, 4.3, zc + .10, -.62, PE, FACE, BLEU); B.bloc(SOL, x0, x1, 4.1, 4.3, zc + .1, -.6, "xXyY"); B.pres and [B.boite(SOL, x0, x1, 4.3, 4.42, z, z + .1, PE, "xXyYZz", BLEU) for z in (-2.7, -2.0, -1.3)]; B.pres and [B.boite(SOL, x, x + .1, 4.3, 4.45, zc + .1, -.62, PE, "xXyY", BLEU) for x in (x0 + .3, (x0 + x1) / 2, x1 - .4)]
    # crest: walls, rails over the spillway, the gantry for the gates
    for s_ in (-1, 1):
        G = [(-46., .4), (10.6, 46.)] if s_ < 0 else [(-46., -7.2), (-1.2, .4), (10.6, 13.), (19., 46.)]; [parapet(B, *q, s_) for q in G]; B.garde([(.4, s_ * 4.75, .1), (10.6, s_ * 4.75, .1)], 1.1, BLEU, pas=1.3)
    for x in (3.6, 7.4):
        for s_ in (-1, 1): B.barre((x, s_ * 4.3, .1), (x, s_ * 4.3, 5.4), (1, 0, 0), .26, .26, PE, JAUNE); B.bloc(SOL, x - .13, x + .13, s_ * 4.3 - .13, s_ * 4.3 + .13, .1, 5.4, "xXyY"); B.loin or B.boite(SOL, x - .3, x + .3, s_ * 4.3 - .2, s_ * 4.3 + .2, .1, .42, PE, "xXyYZ", ORANGE)
        B.ipe((x, -4.6, 5.55), (x, 6.6, 5.55), (0, 0, 1), .44, .24, PE, JAUNE)
    [B.barre((3.6, y, 5.3), (7.4, y, 5.3), (0, 0, 1), .16, .22, PE, JAUNE) for y in (-4.3, 4.3)]; B.boite(SOL, 3.3, 7.7, 4.6, 5.9, 5.8, 6.5, PE, FACE, ORANGE); B.pres and [B.cable((x, 5.2, 5.8), (x, 5.2, .9), 0, .02) for x in (4.4, 6.6)]; B.loin or B.signe(R((0, 4.58, 0), (1, 0, 0), (0, 0, 1)), "charge", 5.1, 5.9, 5.85, 6.45, .01) if 0 else None
    # a few covers along the parapets: the middle of the road stays free
    caisse(B, -30., 3.45, .1, 0, 1.6, .9, 1.0, BLEU); fut(B, -28.8, 3.6, .1, ORANGE); parpaings(B, -18.5, -3.5, .1, 0, nz=4); touret(B, 22.5, 3.45, .1, 0, 1.2, .8); caisse(B, 36.5, -3.5, .1, 0, 1.4, .9, .9, ORANGE); sacs(B, -39.5, -3.5, .1, 0, 2, 1, 5, t=CREME)
    # gallery and its passages
    gx0, gx1 = -13.2, 14.6; couloir(B, "x", -1.2, 1.2, gx0, gx1, ZG, HG, [G1, G2], [N1, N2], "01"); [couloir(B, "y", *q, yf(ZG) + .02, -1.2, ZG, HG) for q in (G1, G2)]; [couloir(B, "y", *q, 1.2, 5.0, ZG, 2.15) for q in (N1, N2)]
    if not B.loin:
        B.tuyau([(gx0 + .1, 1.0, ZG + 2.1), (gx1 - .1, 1.0, ZG + 2.1)], .13, PE, BLEU, bute=False); B.tuyau([(gx0 + .1, -1.02, ZG + 2.16), (gx1 - .1, -1.02, ZG + 2.16)], .09, PE, ROUGE); armoire_elec(B, -9.0, .95, ZG, 0, 1.6, 1.8, .4); armoire_elec(B, 4.6, .95, ZG, 0, 2.0, 1.8, .4); caisse(B, .6, -.8, ZG, 0, 1.1, .7, .7, ORANGE); [fut(B, x, .8, ZG, t) for x, t in ((9.0, BLEU), (9.65, VERT))]; caisse(B, -7.0, -.85, ZG, 0, 1.0, .6, .6, k="n1"); B.signe(R((0, -1.2, 0), (-1, 0, 0), (0, 0, 1)), "sortie", 10.6, 11.2, ZG + 1.3, ZG + 1.9, .01); B.signe(R((0, 1.2, 0), (1, 0, 0), (0, 0, 1)), "sortie", 11.9, 12.5, ZG + 1.3, ZG + 1.9, .01)
    [globe(B, x, 0, ZG + HG, port=8.) for x in (-10.8, -5.2, .4, 6., 11.6)]; B.dedans.append((gx0, -1.2, gx1, 1.2, ZG - .02, ZG + HG))
    tour(B, -7.2, -1.2, True); tour(B, 13., 19., False)
    # downstream: footbridges to both banks at the level of the gallery, stairs to the river
    y0, y1 = -8.75, yf(ZG) + .15; passer = lambda x0, x1, ya, yb: plancher(B, x0, x1, ya, yb, ZG, .12, LM, 0, PE, GRIS); passer(-23.4, -13.2, -7.75, y1); passer(-13.2, -8.6, y0, y1); passer(11.3, 26.2, -7.75, y1); g = lambda z, *p: B.garde([(*q, z) for q in p], 1.05, JAUNE); g(ZG, (-23.2, -7.7), (-13.2, -7.7), (-13.2, y0 + .05), (-8.65, y0 + .05)); g(ZG, (-8.62, y1 - .5), (-8.62, -7.5)); g(ZG, (11.35, y1 - .4), (11.35, -7.7), (26., -7.7))
    [B.barre((x, yf(ZG - 1.3) + .05, ZG - 1.3), (x, -7.6, ZG - .1), (1, 0, 0), .10, .12, PE, GRIS, False) for x in (-22., -19., -16., -13.2, -9.2, 11.8, 15., 18.2, 21.4, 24.6)] if not B.loin else None; n, h = 6, 3.6; xa, xb = -8.6, -5.5; lane = lambda i: yf(ZG - h * (i + 1)) - .65
    for i in range(n):
        z1 = ZG - h * i; z0 = z1 - h; e = i % 2 == 0; raide(B, (xb if e else xa, lane(i), z0), (-1 if e else 1, 0), h, 1.1, JAUNE, pente=math.degrees(math.atan(h / 3.1)), dessous=False)
        if i < n - 1: u0, u1 = (xb, xb + 1.25) if e else (xa - 1.25, xa); v0, v1 = lane(i + 1) - .58, lane(i) + .62; plancher(B, u0, u1, v0, v1, z0, .12, LM, 0, PE, GRIS); o = u1 - .04 if e else u0 + .04; q = u0 if e else u1; g(z0, (q, v1 - .03), (o, v1 - .03), (o, v0 + .03), (q, v0 + .03)); B.loin or B.barre((o, yf(z0 - 1.5) + .1, z0 - 1.5), (o, v0 + .1, z0 - .1), (1, 0, 0), .10, .12, PE, GRIS, False)
    zq = ZG - h * n; yq = yf(zq) + .1; plancher(B, -12.6, -3.2, -17.6, yq, zq, 1.2, BE); B.garde([(-3.25, yq, zq), (-3.25, -17.55, zq), (-4.55, -17.55, zq)], 1.05, JAUNE); B.garde([(-5.85, -17.55, zq), (-10.2, -17.55, zq)], 1.05, JAUNE); L = raide(B, (-5.2, -17.6 - 3.2 / math.tan(math.radians(53)), zq - 3.2), (0, 1), 3.2, 1.2, JAUNE, dessous=False); caisse(B, -8.9, -16.6, zq, 8, 1.2, .8, .8, ORANGE); caisse(B, -4.1, -14.6, zq, 80, 1.0, .7, .7, BLEU)
BB = [(-10.0, 0, ZG), (-2.0, .2, ZG), (7.4, .2, ZG), (12.8, -4.0, ZG), (-12.0, -3.6, ZG), (-4.1, 3.0, ZG), (-4.0, 6.4, ZG), (-2.2, 9.0, ZG), (17.9, 7.4, -3.45), (15.6, 8.4, -3.45), (-3.6, 7.6, .1), (-5.0, 9.0, .1), (15.6, 7.4, .1), (17.2, 6.1, .1), (-3.6, 8.0, 3.3), (-4.6, 4.3, 3.3), (16.0, 9.6, 3.3), (15.4, 6.0, 3.3), (-20.0, -7.0, ZG), (20.0, -7.0, ZG), (-7.4, -15.6, -28.6), (-4.9, -11.6, -17.8), (-31.6, 3.4, .1), (34.0, -3.4, .1), (9.4, 3.2, .1)]
yq = [[1.2, 9.8, y, z + .06] for y, z in ((-4.2, -3.), (yf(-6.), -6.), (yf(-14.), -14.), (yf(-24.), -24.), (-13.3, -28.), (-14.9, -30.2), (-16.8, -30.9), (-18.9, -30.3))]
PIECES = dict(barrage_malrive=dict(vieux="digue", f=barrage, pied=(-46., -20.2, 46., 13.5), butin=[list(p) for p in BB], plus=dict(eau=[dict(lieu="coursier", genre="filet qui coule", bande=yq), dict(lieu="fosse", genre="eau de la gorge", rect=[-6., -36., 14., -18.9], z=-31.4)], depart=[-44., 0., 3.])))
