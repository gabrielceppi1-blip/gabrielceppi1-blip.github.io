"""Small things of our own for the map « Ligne 13 »: stops with their names, neon of the motel, guard rails, milestones, snow poles, direction posts, braziers, the edges of the road. python batir26.py l13_…"""
import json, os
from base26 import *
EN = "ind_enduit"; ARRETS = ["LE PÉAGE", "LE MOTEL", "LA SCIERIE", "LE SANATORIUM", "LA CARRIÈRE"]
def rond(B, r, x, y, R0, z, mat, t, n=20): n = n if B.pres else 10; B.face(r, [(x + math.cos(2 * math.pi * i / n) * R0, y + math.sin(2 * math.pi * i / n) * R0, z) for i in range(n)], mat, t)
def arret(B, i):
    """The post of a stop: round 13, name of the place, timetable, a small lamp that is always on."""
    B.boite(SOL, -.22, .22, -.22, .22, -.3, .10, BE, "xXyYZ"); B.tube([(0, 0, .1), (0, 0, 3.05)], .04, PE, 8, CREME); B.bloc(SOL, -.06, .06, -.06, .06, 0, 3., "xXyY")
    for s_ in (1, -1):
        r = R((0, -s_ * .045, 0), (s_, 0, 0), (0, 0, 1)); rond(B, r, 0, 2.78, .30, .0, PE, CREME); rond(B, r, 0, 2.78, .26, .004, PE, ORANGE); texte(B, r, "13", 0, 2.65, .26, CREME, .008); w = max(1.1, larg(ARRETS[i]) * .16 / 6 + .16); B.boite(r, -w / 2, w / 2, 2.12, 2.42, -.02, .0, PE, "xXyYZ", BLEU); texte(B, r, ARRETS[i], 0, 2.19, .16, CREME, .004)
    r = R((0, -.05, 0), (1, 0, 0), (0, 0, 1)); B.boite(r, -.24, .24, 1.05, 1.75, -.02, .02, PE, FACE, BLEU); B.loin or B.boite(r, -.21, .21, 1.08, 1.72, .02, .022, PE, "Z", CREME); B.pres and ([B.boite(r, -.18, .18 - .08 * (k % 3), 1.62 - k * .07, 1.64 - k * .07, .023, .024, PE, "Z", GRIS) for k in range(7)], texte(B, r, "HORAIRES", 0, 1.655, .045, BLEU, .025))
    B.tour((0, 0, 3.05), [(.10, 0), (.13, .05), (.05, .15), (0, .17)], PE, 10, BLEU); B.tour((0, 0, 3.0), [(0, -.02), (.07, 0), (.09, .05)], LA_, 9); B.lampes.append((0, 0, 2.95, (1.6, 1.2, .75), 5., False))
def neon(B):
    """MOTEL DU COL: two masts, a board of colour, letters of light, an arrow."""
    for x in (-1.5, 1.5): B.boite(SOL, x - .28, x + .28, -.28, .28, -.4, .15, BE, "xXyYZ"); B.barre((x, 0, .1), (x, 0, 6.6), (1, 0, 0), .16, .16, PE, CREME); B.bloc(SOL, x - .1, x + .1, -.1, .1, 0, 6.6, "xXyY")
    B.boite(SOL, -2.3, 2.3, -.14, .14, 4.7, 6.5, PE, FACE, BLEU); B.boite(SOL, -1.35, 1.35, -.12, .12, 3.7, 4.5, PE, FACE, ORANGE); B.bloc(SOL, -2.3, 2.3, -.14, .14, 3.7, 6.5)
    for s_ in (1, -1):
        r = R((0, -s_ * .14, 0), (s_, 0, 0), (0, 0, 1)); texte(B, r, "MOTEL", 0, 5.45, .82, 0, .03, LA_, .7); texte(B, r, "DU COL", 0, 4.88, .40, 0, .03, LA_, .7); q = R((0, -s_ * .12, 0), (s_, 0, 0), (0, 0, 1)); texte(B, q, "CHAMBRES", 0, 4.17, .20, CREME, .01); texte(B, q, "OUVERT", 0, 3.84, .20, CREME, .01); B.pres and [B.boite(r, *b, 0, .03, LA_, "xXyYZ") for b in ((-2.24, 2.24, 6.40, 6.44), (-2.24, 2.24, 4.76, 4.80), (-2.24, -2.20, 4.8, 6.4), (2.20, 2.24, 4.8, 6.4))]
    B.lampes += [(0, -1.2, 5.4, (1.7, 1.2, .7), 7., False), (0, 1.2, 5.4, (1.7, 1.2, .7), 7., False)]
def glissiere(B, L=4., casse=False):
    """Four metres of guard rail, one of them hit by a car."""
    f = lambda u: .55 * math.exp(-((u - .4) / .8) ** 2) if casse else 0.; U = np.linspace(-L / 2, L / 2, 13 if B.pres and casse else 2)
    for u in (-L / 2 + .4, L / 2 - .4) + (() if casse else (0,)): B.boite(SOL, u - .05, u + .05, .02, .14, -.4, .72, PE, "xXyYZ", GRIS)
    for a, b in zip(U[:-1], U[1:]): [B.barre((a, f(a) - .02, z), (b, f(b) - .02, z), (0, 0, 1), .05, .13, PE, CREME, False) for z in (.48, .66)]; B.loin or B.barre((a, f(a) + .005, .57), (b, f(b) + .005, .57), (0, 0, 1), .02, .10, PE, GRIS, False)
    B.pres and [B.boite(SOL, u - .05, u + .05, -.055, -.045, .54, .60, PE, "y", ORANGE) for u in (-1.5, 1.5)]; B.bloc(SOL, -L / 2, L / 2, -.07, .14 + f(.4), 0, .74, "xXyYZ")
def borne(B, km):
    """The milestone: white stone, head of colour, name of the road."""
    prisme(B, [(-.24, -.3), (.24, -.3), (.24, .55), (.17, .75), (0, .84), (-.17, .75), (-.24, .55)], -.16, .16, EN, CREME, bute=False); prisme(B, [(-.245, .52), (.245, .52), (.245, .56), (.175, .76), (0, .85), (-.175, .76), (-.245, .56)], -.165, .165, PE, ORANGE, bute=False); B.bloc(SOL, -.24, .24, -.16, .16, 0, .82, "xXyYZ")
    for s_ in (1, -1): r = R((0, -s_ * .165, 0), (s_, 0, 0), (0, 0, 1)); texte(B, r, "D13", 0, .60, .11, CREME, .004); texte(B, r, str(km), 0, .22, .20, BLEU, .002)
def jalon(B): B.tube([(0, 0, -.2), (0, 0, .7)], .035, PE, 7, CREME); B.tube([(0, 0, .7), (0, 0, 1.1)], .036, PE, 7, ORANGE); B.tube([(0, 0, 1.1), (0, 0, 1.5)], .035, PE, 7, CREME, bouts=True); B.pres and B.tube([(0, 0, 1.28), (0, 0, 1.36)], .039, PE, 8, JAUNE)
def poteau_dir(B, L):
    """A direction post: (words, turn, colour) for each arm."""
    B.boite(SOL, -.2, .2, -.2, .2, -.3, .1, BE, "xXyYZ"); B.tube([(0, 0, .1), (0, 0, 2.95)], .05, PE, 8, CREME, bouts=True); B.bloc(SOL, -.06, .06, -.06, .06, 0, 2.9, "xXyY")
    for k, (s, g, t) in enumerate(L):
        r = fr(0, 0, 0, g); w = larg(s) * .19 / 6 + .42; y0 = 2.5 - k * .40
        for f, q in ((r.a(0, 0, .03), 1), (R(r.p(0, 0, -.03), -r.x, r.y), -1)): P = [(.06, y0), (w, y0), (w + .20, y0 + .16), (w, y0 + .32), (.06, y0 + .32)]; P = [(q * a, b) for a, b in P]; B.face(f, P[::q], PE, t); texte(B, f, s, q * (w / 2 + .04), y0 + .065, .19, CREME, .006)
        B.barre(r.p(.06, y0 + .16, 0), r.p(w, y0 + .16, 0), (0, 0, 1), .055, .30, PE, t, False)
def brasero(B):
    """A drum with holes where embers glow: warm points in the mist."""
    B.tour((0, 0, 0), [(.30, 0), (.30, .03), (.285, .04), (.285, .30), (.30, .32), (.285, .34), (.285, .60), (.30, .62), (.285, .64), (.285, .84), (.30, .85), (.27, .85), (.26, .60), (0, .60)], PE, 14, ORANGE); B.tour((0, 0, .70), [(.255, 0), (.12, .05), (0, .03)], "ind_braise", 10); q = B.loc((1, 2, 3)); B.pres and [B.barre((math.cos(a) * .2, math.sin(a) * .2, .72), (-math.cos(a) * .1, -math.sin(a) * .1, 1.0), (0, 0, 1), .06, .05, PO) for a in (.4, 1.9, 3.3, 5.0)]
    B.pres and [B.boite(R((math.cos(a) * .287, math.sin(a) * .287, 0), (-math.sin(a), math.cos(a), 0), (0, 0, 1)), -.05, .05, z, z + .07, 0, .004, "ind_braise", "Z") for a in np.arange(0, 6.2, .785) for z in (.12, .44)]; B.bloc(SOL, -.27, .27, -.27, .27, 0, .85, "xXyYZ"); B.lampes.append((0, 0, 1.1, (2.4, 1.3, .5), 6., False))
# ---------- the edges of the road, laid on the true ground of the map ----------
SOL13 = os.environ.get("SOL13", ""); BORDS = {}
if SOL13 and os.path.exists(SOL13):
    J13 = json.load(open(SOL13)); HH = np.array(J13["haut"]).reshape(J13["h"], J13["w"])
    def h13(x, y): u, v = x - J13["x0"], y - J13["y0"]; i, j = int(math.floor(v)), int(math.floor(u)); a, b = v - i, u - j; return (HH[i, j] * (1 - b) + HH[i, j + 1] * b) * (1 - a) + (HH[i + 1, j] * (1 - b) + HH[i + 1, j + 1] * b) * a
    def troncon(P, k):
        """P: points of the middle of the road; both edges: gravel, stones, tufts of dry earth."""
        m = P[len(P) // 2]; z0 = h13(*m[:2])
        def f(B):
            q = B.loc((k, k * 3, 1)); T = [N3(V3(P[min(i + 1, len(P) - 1)][0] - P[max(0, i - 1)][0], P[min(i + 1, len(P) - 1)][1] - P[max(0, i - 1)][1], 0)) for i in range(len(P))]; pt = lambda i, d, dz: (lambda x, y: (x - m[0], y - m[1], h13(x, y) - z0 + dz))(P[i][0] - T[i][1] * d, P[i][1] + T[i][0] * d); st = 1 if B.pres else 2 if B.moyen else 4; I = list(range(0, len(P) - 1, st)) + [len(P) - 1]
            for s_ in (1, -1):
                W = [4.05 + .35 * math.sin(i * 1.7 + k) + .22 * math.sin(i * .63 + s_) for i in range(len(P))]
                for i, j in zip(I[:-1], I[1:]): quad(B, [pt(i, s_ * 3.22, .045), pt(j, s_ * 3.22, .045), pt(j, s_ * W[j], .02), pt(i, s_ * W[i], .02)], (0, 0, 1), BU)
                if B.pres:
                    for i in range(0, len(P) - 1):
                        for _ in range(3): d = s_ * q.uniform(3.35, 4.5); p = pt(i, d, .0); e = q.uniform(.03, .09); B.boite(sols(*p, q.uniform(0, 180)), -e, e, -e * .8, e * .8, -.03, e, BE, "xXyYZ")
        return f, m
    R13 = J13["routes"][0]; n = 13
    for k, i in enumerate(range(0, len(R13) - 1, n)):
        P = R13[i:i + n + 1]
        if len(P) > 2: f, m = troncon(P, k); BORDS[f"l13_bord_{k + 1:02d}"] = (dict(vieux="mat_route", f=f, pied=(-.2, -.2, .2, .2), butin=None), m)
Q = lambda f, pied, v="mat_route", **k: dict(vieux=v, f=f, pied=pied, butin=None, **k); p_ = (-.3, -.3, .3, .3)
DIR = {1: [("LE PÉAGE", 180, BLEU), ("LE MOTEL", 20, BLEU)], 2: [("LA SCIERIE", 85, VERT), ("LE MOTEL", 265, BLEU)], 3: [("LE SANATORIUM", 180, BLEU), ("LA SCIERIE", 0, VERT)], 4: [("LA CARRIÈRE", 250, OCRE), ("LE SANATORIUM", 30, BLEU)], 5: [("LE PÉAGE", 305, BLEU), ("LA CARRIÈRE", 95, OCRE)]}
PIECES = {**{f"l13_arret_{i + 1}": Q(lambda B, i=i: arret(B, i), p_) for i in range(5)}, "l13_motel": Q(neon, (-2.3, -.3, 2.3, .3)), "l13_glissiere": Q(glissiere, (-2., -.1, 2., .15)), "l13_glissiere_b": Q(lambda B: glissiere(B, casse=True), (-2., -.1, 2., .7)), "l13_borne_13": Q(lambda B: borne(B, 13), p_), "l13_borne_31": Q(lambda B: borne(B, 31), p_), "l13_jalon": Q(jalon, (-.05, -.05, .05, .05)), "l13_brasero": Q(brasero, p_), **{f"l13_dir_{k}": Q(lambda B, L=L: poteau_dir(B, L), p_) for k, L in DIR.items()}, **{k: v[0] for k, v in BORDS.items()}}
