"""Three buildings for the quarter of the high houses: « LES ARCADES » (6 storeys, flats, cream render, balconies), « VOLLAIRE » (9 storeys, offices, brick), « BELVÉDÈRE » (12 storeys, hotel, white and ochre, pool on the roof).
Each has its shops, a hall, stone stairs from the street to the roof, a steel stair outside at the east end, one storey out of two or three one walks in. Origin: middle of the building, street at 0, front to the south (-y)."""
from base27 import *
HR, HE_, F0 = 4.2, 3.3, .12
def zk(k): return F0 if k == 0 else HR + (k - 1) * HE_
def lampe(B, x, y, z, f=1.25, port=8.): B.lampes.append((x, y, z - .25, (1.42 * f, 1.25 * f, .98 * f), port, False)); B.pres and B.boite(SOL, x - .28, x + .28, y - .28, y + .28, z - .09, z - .01, LA_, "xXyYz")
# ---------- things of today, drawn light; back at +y
def meuble_(f):
    def g(B, x, y, z=0., a=0, *p, **k):
        if not B.pres: return
        o = B.couche; B.couche = "meuble"; r = sols(x, y, z, a); w, d, h, nom = f(B, r, *p, **k); B.bloc(r, -w, w, -d, d, 0, h, "xXyYZ"); note(B, nom, x, y, z, a, w, d); B.couche = o
    return g
bx = lambda B, r, q, m, t=0, f="xXyYZ", fil=None: B.boite(r, *q, m, f, t, fil=fil)
@meuble_
def canape(B, r, L=1.9, t=BLEU):
    w = L / 2; bx(B, r, (-w, w, -.42, .20, .08, .42), TI, t); bx(B, r, (-w, w, .20, .42, .08, .84), TI, t); [bx(B, r, (*sorted((s_ * w, s_ * (w - .18))), -.42, .20, .42, .62), TI, t) for s_ in (-1, 1)]; [bx(B, r, (u - .3, u + .3, -.02, .22, .44, .72), TI, CREME, "xXyZ") for u in (-w * .5, w * .5)]; return w, .42, .8, "canape"
@meuble_
def tele(B, r, L=1.4):
    w = L / 2; bx(B, r, (-w, w, -.2, .2, 0, .48), PL, fil="x"); bx(B, r, (-.5, .5, .04, .10, .56, 1.16), PE, NOIR); bx(B, r, (-.15, .15, 0, .14, .48, .56), PE, NOIR); B.boite(r, -.47, .47, .034, .04, .59, 1.13, PE, "y", CIEL); return w, .2, 1.1, "tele"
@meuble_
def cuisine(B, r, L=2.4, t=CREME):
    w = L / 2; bx(B, r, (-w, w, -.28, .30, .08, .88), PE, t); bx(B, r, (-w, w, -.32, .30, .88, .93), PL, fil="x"); bx(B, r, (-w, w, -.05, .30, 1.45, 2.1), PE, t, "xXyYzZ"); n = max(2, round(L / .6)); [B.boite(r, -w + L * i / n - .006, -w + L * i / n + .006, -.286, -.28, .1, .86, PE, "y", SOMBRE) for i in range(1, n)]; [B.boite(r, -w + L * i / n - .006, -w + L * i / n + .006, -.056, -.05, 1.47, 2.08, PE, "y", SOMBRE) for i in range(1, n)]; B.boite(r, -w + .25, -w + .8, -.2, .2, .93, .935, FE, "Z"); B.boite(r, w - .75, w - .2, -.22, .2, .93, .94, PE, "Z", NOIR); return w, .3, .93, "cuisine"
@meuble_
def frigo(B, r, t=CREME): bx(B, r, (-.31, .31, -.30, .30, .03, 1.75), PE, t); B.boite(r, -.31, .31, -.303, -.3, 1.18, 1.19, PE, "y", SOMBRE); bx(B, r, (.22, .25, -.34, -.3, .7, 1.1), FE); return .31, .3, 1.75, "frigo"
@meuble_
def armoire(B, r, L=1.3, h=2.05, t=None):
    w = L / 2; m, tt = (PL, 0) if t is None else (PE, t); bx(B, r, (-w, w, -.28, .30, .04, h), m, tt, fil=None if t else "z"); B.boite(r, -.008, .008, -.286, -.28, .1, h - .06, PE, "y", NOIR); [bx(B, r, (s_ * .07 - .015, s_ * .07 + .015, -.31, -.28, 1.0, 1.15), FE) for s_ in (-1, 1)]; return w, .3, h, "armoire"
@meuble_
def bureau(B, r, L=1.4, t=GRIS):
    w = L / 2; bx(B, r, (-w, w, -.35, .35, .71, .75), PL, fil="x"); [bx(B, r, (*sorted((s_ * w, s_ * (w - .04))), -.33, .33, 0, .71), PE, t, "xXyY") for s_ in (-1, 1)]; bx(B, r, (w - .46, w - .06, -.3, .3, .1, .69), PE, t); bx(B, r, (-.42, .12, .10, .14, .86, 1.2), PE, NOIR, "xXyYZz"); B.boite(r, -.40, .10, .094, .10, .88, 1.18, PE, "y", CIEL); bx(B, r, (-.22, -.08, .04, .2, .75, .86), PE, NOIR); B.boite(r, -.4, .05, -.2, -.05, .75, .765, PE, "yZ", CREME); return w, .35, 1.0, "bureau"
@meuble_
def biblio(B, r, L=1.2, h=2.0, n=5, t=None):
    w = L / 2; m, tt = (PL, 0) if t is None else (PE, t); q = B.loc(r.o); [bx(B, r, (*sorted((s_ * w, s_ * (w - .04))), -.16, .16, 0, h), m, tt, "xXyZ") for s_ in (-1, 1)]; bx(B, r, (-w, w, .14, .16, 0, h), m, tt, "y"); H = [.08 + (h - .12) * i / n for i in range(n + 1)]; [B.boite(r, -w, w, -.16, .14, z - .03, z, m, "yzZ", tt) for z in H]
    for z in H[:-1]: u = -w + .06; l = q.uniform(.35, .9) * (L - .12); e = u + l; k = q.randrange(4); [B.boite(r, u + l * i / 3, u + l * (i + 1) / 3 - .01, -.08, .1, z, z + (h - .12) / n * q.uniform(.55, .8), PE, "xXyZ", (BLEU, ROUGE, VERT, CREME, OCRE)[(k + i) % 5]) for i in range(3)]
    return w, .16, h, "bibliotheque"
@meuble_
def commode(B, r, L=1.0, h=.85):
    w = L / 2; bx(B, r, (-w, w, -.22, .22, .05, h), PL, fil="x"); [B.boite(r, -w + .03, w - .03, -.226, -.22, .1 + i * (h - .1) / 3, .08 + (i + 1) * (h - .1) / 3, PL, "y", fil="x") for i in range(3)]; bx(B, r, (-.14, .14, -.1, .1, h, h + .3), LA_, 0) if 0 else None; return w, .22, h, "commode"
@meuble_
def lavabo(B, r, t=CREME): bx(B, r, (-.45, .45, -.24, .24, .1, .82), PE, t); bx(B, r, (-.48, .48, -.26, .24, .82, .88), EN); B.boite(r, -.4, .4, .215, .235, 1.15, 1.9, PE, "yxXZz", CIEL); return .48, .24, .9, "lavabo"
@meuble_
def wc(B, r): bx(B, r, (-.2, .2, .10, .28, 0, .82), EN); bx(B, r, (-.19, .19, -.34, .10, 0, .42), EN); return .2, .3, .8, "wc"
@meuble_
def douche(B, r): bx(B, r, (-.5, .5, -.5, .5, 0, .12), EN); B.face(R(r.p(0, -.5, 0), r.x, r.z), [(-.5, .12), (.1, .12), (.1, 2.0), (-.5, 2.0)], VE); B.tube([r.p(0, .44, 1.0), r.p(0, .44, 2.1), r.p(0, .2, 2.15)], .02, FE, 4); return .5, .5, .5, "douche"
@meuble_
def lave_linge(B, r, t=CREME): bx(B, r, (-.32, .32, -.3, .3, .03, .9), PE, t); f = R(r.p(0, -.3, .48), r.x, r.z); B.tour if 0 else None; A = [math.pi * i / 4 for i in range(8)]; B.face(f, [(math.cos(g) * .2, math.sin(g) * .2, .008) for g in A], PE, NOIR); B.boite(r, -.28, .28, -.304, -.3, .78, .86, PE, "y", BLEU); return .32, .3, .9, "lave-linge"
@meuble_
def comptoir(B, r, L=3., t=BORDEAUX, h=1.08): w = L / 2; bx(B, r, (-w, w, -.26, .26, 0, h - .06), PE, t); bx(B, r, (-w - .05, w + .05, -.34, .30, h - .06, h), PL, 0, "xXyYzZ", "x"); bx(B, r, (w - .75, w - .35, -.15, .15, h, h + .28), PE, NOIR); return w, .3, h, "comptoir"
@meuble_
def rayon(B, r, L=2., h=1.95, n=4, t=GRIS):
    w = L / 2; q = B.loc(r.o); bx(B, r, (-w, w, .16, .20, 0, h), PE, t); [B.boite(r, -w, w, -.2, .16, z - .03, z, PE, "yzZxX", t) for z in [.12 + (h - .2) * i / n for i in range(n)]]
    for i in range(n):
        z = .12 + (h - .2) * i / n; m = 5; e = (h - .2) / n
        for j in range(m): u = -w + .04 + (L - .08) * j / m; B.boite(r, u, u + (L - .08) / m - .03, -.15, .12, z, z + e * q.uniform(.45, .75), TI, "xXyZ", (ROUGE, JAUNE, VERT, BLEU, CREME, ORANGE, CIEL)[q.randrange(7)])
    return w, .2, h, "rayon"
@meuble_
def fauteuil(B, r, t=ROUGE): bx(B, r, (-.36, .36, -.34, .14, .1, .42), TI, t); bx(B, r, (-.36, .36, .14, .34, .1, .86), TI, t); [bx(B, r, (*sorted((s_ * .36, s_ * .24)), -.34, .14, .42, .6), TI, t) for s_ in (-1, 1)]; return .36, .34, .8, "fauteuil"
@meuble_
def plante(B, r):
    B.tour(r.o, [(.14, 0), (.20, .38), (.17, .38), (0, .34)], TU, 7); c = r.p(0, 0, .3)
    for g in (0., 1.05, 2.1): d = V3(math.cos(g), math.sin(g), 0) * .42; B.tri(FEU, np.array([c - d, c + d, c + d + V3(0, 0, 1.0), c - d + V3(0, 0, 1.0)]), V3(0, -.5, .8), np.array([(.26, .488), (.49, .488), (.49, .31), (.26, .31)]), 0, [(0, 1, 2), (0, 2, 3)])
    return .2, .2, 1., "plante"
def tapis(B, x, y, z, w, d, t=ROUGE): B.pres and (quad(B, [(x - w / 2, y - d / 2, z + .012), (x + w / 2, y - d / 2, z + .012), (x + w / 2, y + d / 2, z + .012), (x - w / 2, y + d / 2, z + .012)], (0, 0, 1), TI, t), quad(B, [(x - w / 2 + .15, y - d / 2 + .15, z + .016), (x + w / 2 - .15, y - d / 2 + .15, z + .016), (x + w / 2 - .15, y + d / 2 - .15, z + .016), (x - w / 2 + .15, y + d / 2 - .15, z + .016)], (0, 0, 1), TI, CREME))
FILE, COULOIR = [], []
class Piece:
    """A room between a wall of the corridor and a front. G, D: left and right walls (seen on the plan), F: the front, C: the corridor. t: metres from the corridor (G, D) or from the left wall (F, C)."""
    def __init__(s, B, x0, x1, yc, yf, z, h): s.B, s.x0, s.x1, s.yc, s.yf, s.z, s.s = B, x0, x1, yc, yf, z, 1 if yf > yc else -1; s.w, s.d, s.h = x1 - x0, abs(yf - yc), h; lampe(B, (x0 + x1) / 2, (yc + yf) / 2, z + h); B.dedans.append((x0, min(yc, yf), x1, max(yc, yf), z - .05, z + h))
    def m(s, f, mur_, t, d, *p, **k):
        x, y, a = dict(G=(s.x0 + d + .02, s.yc + s.s * t, 90), D=(s.x1 - d - .02, s.yc + s.s * t, -90), F=(s.x0 + t, s.yf - s.s * (d + .02), 0 if s.s > 0 else 180), C=(s.x0 + t, s.yc + s.s * (d + .02), 180 if s.s > 0 else 0))[mur_]; f(s.B, x, y, s.z, a, *p, **k)
    def cadre(s, g, t, k=0, w=.8, h=.6):
        """A picture on a side wall."""
        r = R((s.x0 + .02, 0, 0), (0, 1, 0), (0, 0, 1)) if g == "G" else R((s.x1 - .02, 0, 0), (0, -1, 0), (0, 0, 1)); y = s.yc + s.s * t; u = y if g == "G" else -y; z = s.z + 1.35; c = (BLEU, OCRE, VERT, ROUGE, CIEL)[k % 5]; s.B.boite(r, u - w / 2, u + w / 2, z, z + h, 0, .03, PL, "xXyYZ"); s.B.face(r, [(u - w / 2 + .05, z + .05, .034), (u + w / 2 - .05, z + .05, .034), (u + w / 2 - .05, z + h - .05, .034), (u - w / 2 + .05, z + h - .05, .034)], TI, CREME); s.B.face(r, [(u - w * .3, z + .1, .038), (u + w * .3, z + .1, .038), (u + w * .12, z + h * .62, .038), (u - w * .1, z + h * .45, .038)], TI, c)
    def butin(s, u, v): s.B.pres and s.L.append([round(s.x0 + u, 2), round(s.yc + s.s * v, 2), s.z])
# ---------- rooms by kind (each knows its width w and depth d)
def sejour(p, t=BLEU):
    B = p.B; p.m(cuisine, "G", p.d - 1.9, .31, 2.2, (CREME, VERT, CIEL)[int(p.x0 * 7) % 3]); p.m(frigo, "G", p.d - 3.4, .31) if p.d > 4.6 else None; p.m(canape, "D", p.d - 1.35, .42, 1.9, t); p.m(tele, "C", p.w - .95, .21, 1.3); tapis(B, (p.x0 + p.x1) / 2 + .5, (p.yc + p.yf) / 2 + p.s * .4, p.z, 1.9, 1.5, t); p.m(plante, "F", p.w / 2 - .0, .21); p.cadre("D", p.d - 1.35, 1, 1.0); p.butin(p.w - 1.4, p.d - 1.4); p.butin(1.3, p.d - 2.)
def chambre(p, t=ROUGE):
    p.m(lambda B, x, y, z, a: lit_bois(B, x, y, z, a, t, 2.0, 1.4), "D", p.d - 1.35, 1.0); p.m(armoire, "G", p.d - 1.1, .3, 1.4); p.m(commode, "C", p.w - .75, .22, 1.0); p.cadre("D", p.d - 1.35, 2); p.butin(1.0, p.d - 1.1 - .9)
def studio(p, t=VERT):
    p.m(lambda B, x, y, z, a: lit_bois(B, x, y, z, a, t, 2.0, 1.4), "D", p.d - 1.2, 1.0); p.m(cuisine, "G", p.d - 1.5, .31, 1.8, CREME); p.m(armoire, "C", p.w - 1.0, .3, 1.2); p.m(lambda B, x, y, z, a: (table(B, x, y, z, a, 1.0, .7), chaise(B, x, y + (.6 if p.s < 0 else -.6), z, a)), "F", p.w * .42, .36); p.butin(p.w / 2, p.d / 2)
def bain(p): p.m(douche, "D", p.d - .55, .5); p.m(lavabo, "G", p.d - .95, .25); p.m(wc, "G", p.d - 2.1, .3); p.butin(p.w / 2 + .2, 1.9)
def bureaux(p, t=GRIS):
    n = max(1, int((p.d - 1.7) / 1.65))
    for i in range(n): v = p.d - .85 - i * 1.65; [p.m(lambda B, x, y, z, a: (bureau(B, x, y, z, a, 1.4, t), chaise(B, x + (.72 if g == "G" else -.72), y, z, a + 180)), g, v, .36) for g in "GD"]
    p.m(armoire, "C", p.w - .85, .3, 1.2, 1.9, CREME); p.m(plante, "F", p.w / 2, .21); [p.cadre(g, p.d - 1.67, k, .9, .6) for k, g in enumerate("GD")]; p.butin(p.w / 2, p.d - 1.2); p.butin(p.w / 2 + .3, 1.6)
def reunion(p):
    B = p.B; p.m(lambda B, x, y, z, a: (table(B, x, y, z, a, 2.6, .95), [chaise(B, x + (.78 if 1 else 0), y + k, z, -90) for k in (-.8, 0, .8)]), "G", p.d - 1.7, .48); p.m(biblio, "D", p.d - 1., .17, 1.4); p.m(commode, "D", p.d - 2.6, .22, 1.2); p.m(plante, "F", p.w - .5, .21); f = R((p.x1 - .02, 0, 0), (0, -1, 0), (0, 0, 1)); p.butin(p.w - 1.3, p.d / 2)
def repos(p): p.m(cuisine, "G", p.d - 1.5, .31, 1.8, CIEL); p.m(frigo, "G", p.d - 2.8, .31); p.m(canape, "D", p.d - 1.3, .42, 1.9, ORANGE); p.m(lambda B, x, y, z, a: (table(B, x, y, z, a, 1.2, .7), chaise(B, x, y - p.s * .65, z, a)), "F", p.w / 2, .36); p.butin(p.w / 2, p.d / 2)
def archives(p): [p.m(biblio, g, v, .17, 1.3, 2.1, 6, GRIS) for g in "GD" for v in (p.d - .8, p.d - 2.2)]; p.m(lambda B, x, y, z, a: caisse(B, x, y, z, a, .9, .6, .6), "F", p.w / 2, .31); p.butin(p.w / 2, p.d / 2)
def hotel(p, t=BORDEAUX):
    p.m(lambda B, x, y, z, a: lit_bois(B, x, y, z, a, t, 2.05, 1.7), "D", p.d - 1.75, 1.03); p.m(commode, "D", p.d - 2.95, .22, .55, .55); p.m(bureau, "C", p.w - .78, .36, 1.3, BRUN); p.m(armoire, "G", p.d - 3.75, .3, 1.2); p.cadre("D", p.d - 1.75, int(p.x0) % 5, 1.0); p.cadre("G", p.d - 1.75, 1 + int(p.x0) % 5); tapis(p.B, p.x0 + p.w * .22, p.yc + p.s * (p.d - 1.75), p.z, 1.0, 2.0, t); p.butin(.75, p.d - 1.9)
def suite(p): hotel(p, BLEU); p.B.pres and p.L.pop(); p.m(canape, "G", p.d - 1.4, .42, 1.7, CREME); p.butin(2.0, p.d - 1.4)
def laverie(p): [p.m(lave_linge, "G", .95 + i * .7, .31, CREME) for i in range(int((p.d - 1.) / .7))]; [p.m(lave_linge, "D", 1.0 + i * .7, .31, CIEL) for i in range(3)]; p.m(lambda B, x, y, z, a: banc(B, x, y, z, a, 1.8, .4), "C", p.w - 1.2, .21); p.butin(p.w / 2, p.d / 2); p.butin(1.4, p.d - 1.)
def epicerie(p): [p.m(rayon, "G", v, .2, 1.9) for v in np.arange(1.2, p.d - .8, 1.95)]; p.m(rayon, "C", p.w - 1.5, .2, 2.0); p.m(comptoir, "D", p.d - 1.5, .30, 1.8, VERT); p.m(frigo, "D", p.d - 3.0, .31, BLEU); p.butin(p.w / 2, p.d / 2); p.butin(1.2, p.d - .9)
def presse(p): [p.m(rayon, g, v, .2, 1.7, 1.8, 5) for g in "GD" for v in np.arange(1.9, p.d - .8, 1.8)]; p.m(comptoir, "C", p.w - 1.3, .3, 1.8, ROUGE); p.butin(p.w / 2, p.d / 2)
def restaurant(p):
    p.m(comptoir, "C", p.w - 1.9, .30, 2.8, BORDEAUX); p.m(biblio, "C", 0, 0) if 0 else None
    for g in "GD":
        for v in np.arange(2.0, p.d - .5, 1.5): k = 1 if g == "G" else -1; p.m(lambda B, x, y, z, a: (table(B, x, y, z, a, .8, .8), chaise(B, x + k * .72, y, z, a + 180)), g, v, .41); p.cadre(g, v, int(v * 2))
    p.butin(p.w / 2, p.d / 2); p.butin(p.w / 2, p.d - .8)
def accueil(p): p.m(comptoir, "D", p.d - 2.2, .3, 2.2, BLEU); p.m(canape, "G", p.d - 1.6, .42, 1.8, BORDEAUX); p.m(plante, "G", p.d - 3.0, .21); p.cadre("G", p.d - 1.6, 0, 1.2, .8); p.cadre("D", p.d - 2.2, 3, 1.4, .7); p.butin(p.w / 2, p.d / 2)
def sport(p): [p.m(lambda B, x, y, z, a: (B.boite(sols(x, y, z, a), -.35, .35, -.7, .7, .05, .22, PE, "xXyYZ", NOIR), B.boite(sols(x, y, z, a), -.35, .35, .55, .65, .22, 1.25, PE, "xXyYZ", GRIS), B.bloc(sols(x, y, z, a), -.35, .35, -.7, .7, 0, .9, "xXyYZ"), note(B, "tapis de course", x, y, z, a, .35, .7)), "F", u, .72) for u in np.arange(.9, p.w - .5, 1.2)] if 0 else [p.m(casiers, "G", v, .26, 4, BLEU) for v in (p.d - 1.1, p.d - 2.8)]; p.m(lambda B, x, y, z, a: banc(B, x, y, z, a, 1.8, .4), "D", p.d - 1.2, .21); p.butin(p.w / 2, p.d / 2)
def reserve(p): p.m(lambda B, x, y, z, a: caisse(B, x, y, z, a, 1.1, .8, .8), "D", p.d - .8, .41); p.m(lambda B, x, y, z, a: etagere(B, x, y, z, a, 1.7, .45), "G", p.d - 1.2, .24); p.m(lambda B, x, y, z, a: caisse(B, x, y, z, a, .9, .7, .6), "F", 1.25, .36); p.butin(p.w / 2, p.d / 2)
def vitre(B, r, t, ferme, tc=CREME, nv=1, fond=OCRE, ep=.3, garde=0):
    """A window: frame, glass; on the storeys that stay shut a curtain stands behind."""
    if B.loin: return
    a0, a1, b0, b1 = t; f = r.a(0, 0, -.13); g = "Z" if ferme else "zZ"; w = .06
    if B.pres: [B.boite(f, *q, -.03, .03, PE, g, tc) for q in ((a0, a0 + w, b0, b1), (a1 - w, a1, b0, b1), (a0 + w, a1 - w, b0, b0 + w), (a0 + w, a1 - w, b1 - w, b1), *[(a0 + (a1 - a0) * i / (nv + 1) - .025, a0 + (a1 - a0) * i / (nv + 1) + .025, b0 + w, b1 - w) for i in range(1, nv + 1)])]
    B.face(f, [(a0, b0), (a1, b0), (a1, b1), (a0, b1)], VE); B.bloc(r, *t, -.16, -.10, "zZ")
    if ferme:
        q = B.loc(r.p(a0, b0)); e = (a1 - a0) * q.choice((.22, .3, .5, .16)); h = f.a(0, 0, -.12); B.face(h, [(a0, b0), (a1, b0), (a1, b1), (a0, b1)], "ind_noir"); c = q.choice((CREME, fond, CREME)); B.pres and [B.face(h, [(u, b0, .02), (v, b0, .02), (v, b1, .02), (u, b1, .02)], TI, c) for u, v in ((a0, a0 + e), (a1 - e, a1))]
def balcon(B, x0, x1, y, z, p=1.15, style="fer", t=SOMBRE, sg=-1):
    """A balcony on the front y (sg: the way it sticks out)."""
    a, b_ = sorted((y, y + sg * p)); B.boite(SOL, x0, x1, a, b_, z - .18, z, BE if style != "fer" else SE, "xXyYzZ"); B.bloc(SOL, x0, x1, a, b_, z - .18, z)
    e = y + sg * (p - .05); C = [(x0 + .05, y), (x0 + .05, e), (x1 - .05, e), (x1 - .05, y)]; [B.bute([(*c, z), (*d, z), (*d, z + 1.02), (*c, z + 1.02)][::k]) for c, d in zip(C[:-1], C[1:]) for k in (1, -1)]
    if B.loin: return B.boite(SOL, x0, x1, *sorted((e - .02, e + .02)), z, z + 1., GR if style == "fer" else PE, "yY", t)
    for c, d in zip(C[:-1], C[1:]):
        r, L = repere(c, d); B.boite(r, 0, L, z + .98, z + 1.03, -.03, .03, PE, "yYzZ", t)
        if style == "fer" and B.pres: B.boite(r, 0, L, z + .08, z + .11, -.012, .012, PE, "zZY", t); n = max(2, round(L / .17)); [B.boite(r, L * i / n - .009, L * i / n + .009, z + .1, z + .98, -.009, .009, PE, "xzZ", t) for i in range(n + 1)]
        elif style == "fer": B.face(r, [(0, z), (L, z), (L, z + 1), (0, z + 1)], GR)
        else: B.boite(r, 0, L, z + .06, z + .92, -.015, .015, PE, "zZ", t) if style == "plein" else B.face(r, [(0, z + .06), (L, z + .06), (L, z + .96), (0, z + .96)], VE)
def climatiseur(B, x, y, z, w=1.1, d=.8, h=.95, t=GRIS):
    B.boite(SOL, x - w, x + w, y - d, y + d, z + .12, z + h, PE, "xXyYZ", t); B.bloc(SOL, x - w, x + w, y - d, y + d, z, z + h, "xXyYZ"); B.pres and [(B.tour((x + u, y, z + h), [(.38, 0), (.38, .08), (.34, .08), (.34, .02), (0, .02)], PE, 12, SOMBRE)) for u in (-w / 2, w / 2)]; B.pres and [B.boite(SOL, x - w + .1, x + w - .1, y - d - .012, y - d, z + .25 + i * .15, z + .32 + i * .15, PE, "yZ", SOMBRE) for i in range(4)]
def antenne(B, x, y, z, h=5.): B.loin or B.tube([(x, y, z), (x, y, z + h)], .045, PE, 5, GRIS); B.bloc(SOL, x - .06, x + .06, y - .06, y + .06, z, z + 2.2, "xXyY"); B.pres and [B.barre((x - l, y, z + h * k), (x + l, y, z + h * k), (0, 0, 1), .03, .03, PE, GRIS, False) for l, k in ((.8, .95), (.6, .86), (.7, .77), (.35, .6))]
def mat_cable(B, x, y, z, nom):
    """The post of the flying line, its hook at z + 3.6; the game stretches the cable."""
    B.barre((x, y, z), (x, y, z + 3.75), (1, 0, 0), .18, .18, PE, JAUNE, True); B.bloc(SOL, x - .09, x + .09, y - .09, y + .09, z, z + 3.7, "xXyY"); B.loin or [B.barre((x, y, z + 2.2), (x + u, y + v, z + .05), (0, 0, 1), .08, .08, PE, JAUNE, False) for u, v in ((.8, 0), (-.8, 0), (0, .8))]; B.pres and B.tour((x, y, z + 3.75), [(.16, 0), (.16, .06), (0, .08)], PE, 8, ROUGE)
def porte_close(B, r, z, t, k):
    """The shut door of a storey nobody visits: frame, panels, lock, a sealed notice and the number of the floor."""
    B.cadre(r, -.55, .55, z, z + 2.12, .08, .04, PE, SOMBRE); B.boite(r, -.55, .55, z, z + 2.12, -.02, .02, PE, "xXYZ", t); [B.boite(r, u, v, z + a, z + b_, .02, .035, PE, "xXyYZ", t) for u, v in ((-.44, -.05), (.05, .44)) for a, b_ in ((.15, .85), (1.0, 1.95))]; B.boite(r, .36, .48, z + 1.0, z + 1.05, .02, .09, FE, "xXyYZ"); B.boite(r, .37, .46, z + .82, z + .94, .02, .04, FE, "xXyYZ"); B.boite(r, -.2, .2, z + 1.42, z + 1.68, .035, .042, PE, "xXyYZ", 8); texte(B, r, "FERMÉ", 0, z + 1.505, .078, ROUGE, .046); [B.boite(r, -.62, .62, z + h_, z + h_ + .05, .04, .05, PE, "xXyYZ", JAUNE) for h_ in (.62, 1.22)]
    B.boite(r, .72, 1.0, z + 1.55, z + 1.85, 0, .03, PE, "xXyYZ", BLEU); texte(B, r, str(k), .86, z + 1.62, .17, CREME, .034)
def immeuble(B, c):
    W, D, n, vis, st = c["W"], c["D"], c["n"], c["vis"], c["style"]; X, Y, e = W / 2, D / 2, .3; xi, yi = X - e, Y - e; c1 = yi - 5.1; c0 = c1 - 1.55; yc = (c0 + c1) / 2; ZT = zk(n); me, te, tf = c["mur"], c.get("te", 0), c["cadre"]; Piece.L = c["butin"]; B.pres and c["butin"].clear(); NIVEAUX.clear(); NIVEAUX.update([zk(k) for k in vis] + [ZT, 0.]); B.sol_ext = 0.
    ti = CREME if st == "logis" else 0; LS, LN, sh = c["S"], c["N"], 2.45 if st != "bureaux" else 2.5; V = set(vis); top = lambda k: zk(k + 1) - .3
    # ---- the four fronts, all their openings
    baies = c["baies"]; T = dict(s=[], n=[], e=[], w=[]); I = dict(s=[], n=[], e=[], w=[])
    for k in range(1, n):
        z = zk(k)
        for x, w, pf in baies: t = (x - w / 2 + X, x + w / 2 + X, z + (.02 if pf else c["app"]), z + c["lin"]); T["s"].append(t); I["s"].append((t, k, pf))
        for x, w in c["dos"]: t = (X - x - w / 2, X - x + w / 2, z + c["app"], z + c["lin"]); T["n"].append(t); I["n"].append((t, k, 0))
        for y, w in c["cotes"]:
            t = (y - w / 2 + Y, y + w / 2 + Y, z + c["app"], z + c["lin"]); T["e"].append(t); I["e"].append((t, k, 0)); t = (Y - y - w / 2, Y - y + w / 2, z + c["app"], z + c["lin"]); T["w"].append(t); I["w"].append((t, k, 0))
        t = (yc - .55 + Y, yc + .55 + Y, z, z + 2.15); T["e"].append(t); I["e"].append((t, k, 2)); t = (Y - yc - .5, Y - yc + .5, z + .9, z + 2.1); T["w"].append(t); I["w"].append((t, k, 0))
    for k in range(n): z = (zk(k) + zk(k + 1)) / 2; t = (X - .55, X + .55, z + .95, z + 2.1); T["n"].append(t) if z + 2.1 < ZT + 2.4 else None; I["n"].append((t, -1, 0)) if z + 2.1 < ZT + 2.4 else None
    for q in c["rdc"]: T["s"].append((q[0] + X, q[1] + X, q[2], q[3])); I["s"].append((T["s"][-1], 0, q[4]))
    t = (yc - .6 + Y, yc + .6 + Y, F0, F0 + 2.25); T["e"].append(t); I["e"].append((t, 0, 2))
    for x in c["porte_n"]: t = (X - x - .6, X - x + .6, F0, F0 + 2.25); T["n"].append(t); I["n"].append((t, 0, 2))
    P = dict(s=((-X, -Y), (X, -Y)), e=((X, -Y), (X, Y)), n=((X, Y), (-X, Y)), w=((-X, Y), (-X, -Y)))
    B.vis = [(zk(k) - .12, zk(k + 1) - .28) for k in vis]
    for s_ in "senw":
        r = mur(B, *P[s_], -.5, ZT, e, me, EN, te, ti, T[s_]); L = math.dist(*P[s_])
        for t, k, pf in I[s_]:
            if pf == 2:                                   # a door: open on the storeys one visits, shut on the others
                if B.loin: continue
                B.cadre(r, *t, .08, .03, PE, tf); fer = not (k in V)
                if fer: B.boite(r, *t, -.12, -.06, PE, "Zz", tf); B.bloc(r, *t, -.14, -.04, "zZ")
                else: B.porte(r, *t, tf, 170, 1, hublot=False, cadre=False)
            elif pf == 3:                                 # the door of the hall or of a shop: a glass leaf standing open
                B.loin or (B.cadre(r, *t, .10, .05, PE, tf), B.pres and [B.face(R(r.p(u, 0, -e), r.x * k_ * .12 - r.z, r.y), [(0, t[2] + .03), (min(1.1, (t[1] - t[0]) / 2 + .4), t[2] + .03), (min(1.1, (t[1] - t[0]) / 2 + .4), t[3] - .05), (0, t[3] - .05)], VE) for u, k_ in ((t[0] + .03, 1),)])
            elif pf == 1 and k in V: B.loin or (B.cadre(r, *t, .07, .03, PE, tf), B.pres and B.face(R(r.p(t[1] - .02, 0, -e), r.x * -.12 - r.z, r.y), [(0, t[2]), (1.0, t[2]), (1.0, t[3] - .04), (0, t[3] - .04)], VE))
            else:
                vitre(B, r, t, not (k in V or k == -1 or k == 0), tf, 2 if t[1] - t[0] > 1.8 else 1, c.get("rideau", OCRE))
                if B.pres and st == "logis" and k > 0 and not pf: baie(B, r, *t, ep=.04, l=.12, m=EN); 
                elif B.pres and st == "bureaux" and k > 0: B.boite(r, t[0] - .1, t[1] + .1, t[2] - .12, t[2], 0, .08, BE, "xXyYZ")
                if B.pres and k == 0 and t[1] - t[0] > 2: B.boite(r, t[0] - .1, t[1] + .1, t[2] - .1, t[2], 0, .10, PI, "xXYZ")
        # ---- dress of the front
        if st == "logis":
            B.boite(r, 0, L, -.3, .6, 0, .06, PI, "xXYZ"); [B.boite(r, -.08, L + .08, z - .28, z - .05, 0, .10, SE, "xXyYZ") for z in (HR, ZT)]
            if s_ in "sn" and B.pres:
                for t, k, pf in I[s_]:
                    if k > 0 and (pf == 0 or 1): h0, h1 = t[2] + .02, t[3]; l = min(.52, (t[1] - t[0]) / 2); [B.boite(r, *q, h0, h1, .0, .05, PE, "xXYZ", c["volet"]) for q in ((t[0] - l - .13, t[0] - .13), (t[1] + .13, t[1] + l + .13))] if s_ == "n" or not pf else None
        elif st == "bureaux":
            B.boite(r, 0, L, -.3, .9, 0, .08, BE, "xXYZ"); [B.boite(r, -.06, L + .06, zk(k) - .32, zk(k) - .02, 0, .09, BE, "xXyYZ") for k in range(1, n + 1)]; B.pres and [B.boite(r, u - .28, u + .28, .9, ZT, 0, .12, me, "xXZ") for u in ((.28, L - .28) + (tuple(L * i / 4 for i in (1, 2, 3)) if s_ == "s" and 0 else ()))]
        else:
            B.boite(r, 0, L, -.3, .5, 0, .05, BE, "xXYZ"); [B.boite(r, .02, L - .02, zk(k) - .30, zk(k) + c["app"] - .12, 0, .05, EN, "xXyYZ", CIEL) for k in range(1, n) if s_ in "ew"]; B.boite(r, -.06, L + .06, ZT - .25, ZT + .02, 0, .12, BE, "xXyYZ")
        # parapet, with the gap of the outside stair
        ga = [(yc + 1.95 + Y, yc + 3.15 + Y)] if s_ == "e" else []; u = 0.
        for g0, g1 in ga + [(L, L)]: g0 - u > .1 and (B.boite(r, u, g0, ZT, ZT + 1.05, -.25, .0, me, "xXzZ", te), B.boite(r, u - .04, g0 + .04, ZT + 1.05, ZT + 1.13, -.30, .06, SE, "xXyYzZ"), B.bloc(r, u, g0, ZT, ZT + 1.13, -.25, 0, "xXzZY")); u = g1
    B.vis = ()
    if B.pres: r, _ = repere(*P["n"]); B.nappe(r, X - 1.36, X + 1.36, F0, ZT, EN, 0, "plat", T["n"], rangs=tuple(zk(k) for k in range(n)), dz=-e - .004, envers=True)      # the stairs keep their wall on every storey
    # ---- floors of the storeys one visits, ceilings above them, roof
    hole = (-1.35, 1.35, c1, yi)
    for k in range(0, n + 1):
        if k and k != n and k not in V and k - 1 not in V: continue
        z = zk(k); f = c["sol"].get(k, PL) if k < n else BE
        if k == n: plancher(B, -xi, xi, -yi, yi, z, .3, BU, 0, EN, 0, trous=[hole], bords="", pas=3.); continue
        plancher(B, -xi, xi, -yi, yi, z, .30 if k else .1, f, 0, EN, 0, trous=[hole] if k else [], bords="", pas=3.) if B.pres else None
    # ---- the stairs
    h1 = c1 + 1.2; h2 = c1 + 3.9; fw = [(1.5 - .6, 1.5 + .6, zk(k), zk(k) + 2.2) for k in vis] + [(.9, 2.1, ZT, ZT + 2.2)]; B.pres and (mur(B, (-1.5, c1), (1.5, c1), -.1, ZT + 2.7, .15, EN, EN, ti, 0, fw), [mur(B, *q, -.1, ZT + 2.7, .15, EN, EN, ti, 0) for q in (((1.5, c1), (1.5, yi)), ((-1.5, yi), (-1.5, c1)))], B.boite(SOL, -.06, .06, h1, h2, F0, ZT + 1., EN, "xXyYZ", 0), B.bloc(SOL, -.06, .06, h1, h2, F0, ZT + 1., "xXyYZ"))
    if B.pres:
        for k in range(n):
            z, z2 = zk(k), zk(k + 1); H = (z2 - z) / 2; marches(B, (.70, h1, z), (0, 1), h2 - h1, H, 1.26, SE, EN, plein=False); plancher(B, -1.35, 1.35, h2, yi, z + H, .18, SE, 0, EN, 0, bords="y"); marches(B, (-.70, h2, z + H), (0, -1), h2 - h1, H, 1.26, SE, EN, plein=False); plancher(B, -1.35, 1.35, c1, h1, z2, .18, SE, 0, EN, 0, bords="Y"); lum(B, 0, h1 - .6, z + 2.75, 1.15, 7) if k % 2 == 0 else lum(B, 0, yi - .5, z + H + 2.2, 1.0, 7); B.boite(SOL, -.15, .15, c1 + .16, c1 + .22, z + 2.45, z + 2.6, LA_, "xXYz")
            if k and k not in V: porte_close(B, R((0, c1 + .152, 0), (-1, 0, 0), (0, 0, 1)), z, tf, k)
        rambarde(B, [(.08, h1 + .02, ZT), (1.33, h1 + .02, ZT)], 1.0, SOMBRE, PE)
    B.dedans.append((-1.35, c1, 1.35, yi, 0, ZT + 2.5))
    # head of the stairs on the roof
    ze = ZT + 2.7; r = mur(B, (1.65, Y), (-1.65, Y), ZT, ze, .3, me, EN, te, CREME); [mur(B, *q, ZT, ze, .15, me, EN, te, CREME) for q in (((1.65, c1 - .15), (1.65, Y)), ((-1.65, Y), (-1.65, c1 - .15)))]; mur(B, (-1.65, c1 - .15), (1.65, c1 - .15), ZT, ze, .15, me, EN, te, CREME, [(1.05, 2.25, ZT, ZT + 2.2)]); B.boite(SOL, -1.8, 1.8, c1 - .3, Y + .1, ze, ze + .16, SE, "xXyYzZ"); B.bloc(SOL, -1.8, 1.8, c1 - .3, Y + .1, ze, ze + .16); lum(B, 0, c1 + .7, ZT + 2.3, .8, 5)
    # ---- the steel stair outside, at the east end
    ya, yb = yc - 1.9, yc + 1.9; x1, x2 = X + 1.15, X + 2.3; ts = c["fer"]
    for k in range(n):
        z, z2 = 0. if k == 0 else zk(k), zk(k + 1); B.escalier(((x1 + x2) / 2, ya, z), (0, 1), yb - ya, z2 - z, 1.1, ts, ts, marche=.21 if B.pres else .4, gardes=(1, 1), dessous=k == 0)
        q = z2; plancher(B, X, x1, ya - 1.25, yb + 1.25, q, .08, LM, mb=PE, tb=ts, pas=3.); [plancher(B, x1, x2, *g_, q, .08, LM, mb=PE, tb=ts, pas=3.) for g_ in ((yb, yb + 1.25), *(((ya - 1.25, ya),) if k < n - 1 else ()))]
        g = lambda *Pp: B.garde([(*p_, q) for p_ in Pp], 1.05, ts, pas=2.4, plinthe=False); g((x1, yb), (x1, ya if k < n - 1 else ya - 1.21)); g((x2 - .04, yb), (x2 - .04, yb + 1.21), (X, yb + 1.21)); g((X, ya - 1.21), (x2 - .04 if k < n - 1 else x1, ya - 1.21), *(((x2 - .04, ya),) if k < n - 1 else ()))
        for y in (ya - 1.2, yb + 1.2): B.loin or B.barre((X, y, q - .9), (x2, y, q - .1), (0, 1, 0), .07, .07, PE, ts, False)
    [(B.barre((x2 - .05, y, 0), (x2 - .05, y, ZT), (1, 0, 0), .10, .10, PE, ts, False), B.bloc(SOL, x2 - .1, x2, y - .05, y + .05, 0, ZT, "xXyY")) for y in (ya - 1.2, yb + 1.2)]
    # ---- balconies
    for x0, x1_, ks in c["balcons"]: [balcon(B, x0, x1_, -Y, zk(k), 1.15, c["bal"], c["tb"]) for k in ks]
    # ---- the storeys one visits
    if B.pres:
        for k in vis:
            z, h = zk(k), top(k) - zk(k); Ls, Ln = (LS[0], LN[0]) if k == 0 else (LS[k] if k in LS else LS[1], LN[k] if k in LN else LN[1]); hh = z + h
            por = lambda L: [q for p_ in L for q in p_[3]]
            cloison(B, "y", c0, -xi, xi, z, hh, por(Ls), .12, EN, ti, tf, 2.15); [cloison(B, "y", c1 + .12, *q, z, hh, [v for v in por(Ln) if q[0] < (v if not isinstance(v, tuple) else v[0]) < q[1]], .12, EN, ti, tf, 2.15) for q in ((-xi, -1.5), (1.5, xi))]
            for L, y0, y1 in ((Ls, -yi, c0 - .12), (Ln, c1 + .12, yi)):
                for i, (a, b_, f, _, *l) in enumerate(L):
                    if i and abs(L[i - 1][1] - a) < .01: v = l[0] if l else None; cloison(B, "x", a + .05, y0, y1, z, hh, [v] if v is not None else [], .10, EN, ti, tf, 2.15)
                    p = Piece(B, a + (.05 if i else 0), b_ - (.05 if i < len(L) - 1 else 0), c0 - .12 if L is Ls else c1 + .12, -yi if L is Ls else yi, z, h); f and FILE.append((f, p))
            NIV = (c, z, h, xi, yi, c0, c1); [f_(p_) for f_, p_ in FILE]; FILE.clear(); COULOIR and COULOIR[0](B, *NIV)
            [lampe(B, x, yc, hh, 1.0, 6.5) for x in (-xi * .62, 0, xi * .62)]; B.dedans.append((-xi, c0, xi, c1, z - .05, hh)); f = R((0, c1, 0), (1, 0, 0), (0, 0, 1)); B.boite(f, -2.75, -1.75, z, z + 2.1, 0, .03, PE, "xXYZ", TURQ); B.boite(f, -2.26, -2.24, z, z + 2.1, .03, .035, PE, "Z", NOIR); B.boite(f, -1.66, -1.58, z + 1.05, z + 1.2, 0, .03, PE, "xXyYZ", JAUNE); k and plante(B, -xi + .5, c1 - .24, z, 0)
    # ---- roof: things to fight behind
    B.pres and c["butin"].extend([[x, y, round(ZT + dz, 2)] for x, y, dz in c["haut"]]); c["toit"](B, X, Y, ZT, c0, c1); c.get("cable") and mat_cable(B, *c["cable"], ZT, "")
    # ---- signs of the shops
    if not B.loin: f = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); [(ecriteau(B, f, [s], x, 3.62, w, .62, t, tt, ht=.34, ep=.09), sr and [quad(B, [(x - w / 2, -Y - 1.0, 3.0), (x + w / 2, -Y - 1.0, 3.0), (x + w / 2, -Y, 3.28), (x - w / 2, -Y, 3.28)][::1], (0, -.2, s1), TI, t if s1 > 0 else CREME) for s1 in (1, -1)]) for s, x, w, t, tt, sr in c["enseignes"]]
# ---------------------------------------------------------------- the three
def toit_a(B, X, Y, z, c0, c1):
    climatiseur(B, -5.6, -3.4, z); climatiseur(B, 5.8, 3.6, z, .9, .7); antenne(B, 3.2, 5.0, z); antenne(B, -7.6, 4.6, z, 4.); [(B.boite(SOL, x - .5, x + .5, y - .5, y + .5, z, z + 1.35, BR, "xXyY"), B.boite(SOL, x - .58, x + .58, y - .58, y + .58, z + 1.35, z + 1.5, SE, "xXyYzZ"), B.bloc(SOL, x - .5, x + .5, y - .5, y + .5, z, z + 1.5, "xXyYZ"), B.pres and [B.tour((x + u, y, z + 1.5), [(.12, 0), (.10, .35)], TU, 7) for u in (-.24, .24)]) for x, y in ((-3.8, 2.6), (4.2, -3.6))]
    # the water tank on its feet
    c = (-6.0, 1.6); B.tube([(*c, z + 1.1), (*c, z + 3.0)], [1.15, 1.15], PL, 12 if B.pres else 6); B.tour((*c, z + 3.0), [(1.25, 0), (0, .7)], FE, 12 if B.pres else 6); quad(B, [(c[0] - .8, c[1] - .8, z + 1.1), (c[0] + .8, c[1] - .8, z + 1.1), (c[0] + .8, c[1] + .8, z + 1.1), (c[0] - .8, c[1] + .8, z + 1.1)], (0, 0, -1), PL); [B.barre((c[0] + u, c[1] + v, z), (c[0] + u, c[1] + v, z + 1.1), (1, 0, 0), .14, .14, PO, 0, False) for u in (-.75, .75) for v in (-.75, .75)]; B.bloc(SOL, c[0] - .95, c[0] + .95, c[1] - .95, c[1] + .95, z, z + 3.1, "xXyYZ")
    if B.pres: [B.barre((x, -4.9, z), (x, -4.9, z + 1.9), (1, 0, 0), .07, .07, PE, GRIS, False) for x in (.2, 3.2)]; [B.tube([(.2, -4.9, z + h), (3.2, -4.9, z + h)], .012, TI, 4) for h in (1.85,)]; [quad(B, [(x, -4.9 + k * .01, z + .75), (x + .7, -4.9 + k * .01, z + .75), (x + .7, -4.9 + k * .01, z + 1.82), (x, -4.9 + k * .01, z + 1.82)], (0, k, 0), TI, t) for x, t in ((.4, CREME), (1.3, CIEL), (2.2, ROUGE)) for k in (-1, 1)]
    caisse(B, 7.6, -4.8, z, 0, 1.1, .8, .8)
def toit_b(B, X, Y, z, c0, c1):
    climatiseur(B, -6.4, 3.8, z, 1.4, .9, 1.2); climatiseur(B, -2.8 - .6, -3.9, z, 1.4, .9, 1.2); climatiseur(B, 6.6, -3.0, z, 1.0, .8); antenne(B, 8.6, 5.2, z, 6.); antenne(B, -8.8, -5.0, z, 4.5)
    for s_ in (0,):                                       # big letters on the roof, above the front
        [(B.barre((x, -Y + 1.0, z), (x, -Y + 1.0, z + 3.0), (0, 1, 0), .10, .10, PE, SOMBRE, False), B.loin or B.barre((x, -Y + 1.0, z + 2.4), (x, -Y + 2.0, z), (1, 0, 0), .07, .07, PE, SOMBRE, False), B.bloc(SOL, x - .06, x + .06, -Y + .94, -Y + 1.06, z, z + 3., "xXyY")) for x in (-4.5, -1.5, 1.5, 4.5)]; B.boite(SOL, -5., 5., -Y + .9, -Y + .98, z + 1.45, z + 3.05, PE, FACE, BORDEAUX); B.bloc(SOL, -5., 5., -Y + .9, -Y + .98, z + 1.45, z + 3.05); f = R((0, -Y + .9, 0), (1, 0, 0), (0, 0, 1)); B.loin or texte(B, f, "VOLLAIRE", 0, z + 1.75, 1.0, CREME, .015)
    [(B.boite(SOL, *q, z, z + .55, BE, "xXyY"), B.loin or quad(B, [(q[0], q[2], z + .55), (q[1], q[2], z + .55), (q[1], q[3], z + .8), (q[0], q[3], z + .8)], (0, -.2, 1), VE), B.boite(SOL, q[0], q[1], q[3] - .06, q[3], z + .55, z + .8, BE, "xXyYZ"), B.bloc(SOL, *q, z, z + .7, "xXyYZ")) for q in ((2.6, 4.8, -2.6, -.9), (4.6, 6.8, 2.6, 4.4))]; caisse(B, -9., 1.2, z, 90, 1.1, .8, .8); caisse(B, 3.2, 5.4, z, 0, 1.1, .8, .8)
def toit_c(B, X, Y, z, c0, c1):
    # the pool, raised, with its deck and steps
    x0, x1, y0, y1, h = -9.6, -2.6, -5.2, -1.2, 1.25; d = .35; E = (x0 - 1.0, x1 + 1.3, y0 - .9, y1 + 1.0)
    for q in ((E[0], E[1], E[2], y0), (E[0], E[1], y1, E[3]), (E[0], x0, y0, y1), (x1, E[1], y0, y1)): B.boite(SOL, *q, z, z + h, PL, "Z", fil="x"); B.bloc(SOL, *q, z, z + h, "xXyYZ")
    B.boite(SOL, *E, z, z + h, PE, "xXyY", CREME); B.boite(SOL, x0, x1, y0, y1, z + .05, z + .1, PE, "Z", CIEL); B.bloc(SOL, x0, x1, y0, y1, z, z + .1, "Z"); [quad(B, [(*p, z + .1), (*q, z + .1), (*q, z + h), (*p, z + h)], n, PE, CIEL) for p, q, n in (((x0, y0), (x1, y0), (0, 1, 0)), ((x0, y1), (x1, y1), (0, -1, 0)), ((x0, y0), (x0, y1), (1, 0, 0)), ((x1, y0), (x1, y1), (-1, 0, 0)))]; B.loin or quad(B, [(x0, y0, z + h - .16), (x1, y0, z + h - .16), (x1, y1, z + h - .16), (x0, y1, z + h - .16)], (0, 0, 1), VE)
    [B.boite(SOL, *q, z + h, z + h + .08, SE, "xXyYZ") for q in ((x0 - .3, x1 + .3, y0 - .3, y0), (x0 - .3, x1 + .3, y1, y1 + .3), (x0 - .3, x0, y0, y1), (x1, x1 + .3, y0, y1))]; marches(B, (E[1] + 1.9, -3.2, z), (-1, 0), 1.9, h, 1.6, SE, EN, z0=z); marches(B, (-6.1, E[3] + 1.9, z), (0, -1), 1.9, h, 1.6, SE, EN, z0=z); marches(B, (x1 - 1.6, y1 - .5, z + .1), (1, 0), 1.6, h - .1, .9, SE, PE, z0=z + .05)
    if B.pres: [(B.boite(sols(x, y0 - .52, z + h, 0), -.95, .95, -.3, .3, .22, .30, PL, "xXyYZz", fil="x"), B.bloc(SOL, x - .95, x + .95, y0 - .82, y0 - .22, z + h, z + h + .3, "xXyYZ")) for x in (-8.4, -6.0, -3.6)]; [B.tube([(x0 - .02 + 1.2, y1 + k, z + h), (x0 + 1.18, y1 + k, z + h + .8), (x0 + 1.18, y1 + k - .5, z + h + .8)], .02, FE, 4) for k in (.15,)]
    climatiseur(B, 8.2, 4.6, z, 1.3, .9, 1.2); climatiseur(B, 8.4, -4.8, z, 1.1, .8); antenne(B, -9.6, 5.2, z, 7.); antenne(B, 4.6, 5.4, z, 5.)
    # the bar of the roof under its wooden shade
    a = (2.6, 7.2, -5.9, -3.2); [(B.barre((x, y, z), (x, y, z + 2.6), (1, 0, 0), .14, .14, PO, 0, False), B.bloc(SOL, x - .07, x + .07, y - .07, y + .07, z, z + 2.6, "xXyY")) for x in a[:2] for y in a[2:]]; B.boite(SOL, a[0] - .3, a[1] + .3, a[2] - .1, a[3] + .3, z + 2.6, z + 2.74, PL, "xXyYzZ", fil="x"); B.bloc(SOL, a[0] - .3, a[1] + .3, a[2] - .1, a[3] + .3, z + 2.6, z + 2.74); comptoir(B, 4.9, -5.45, z, 180, 3.2, OCRE); lampe(B, 4.9, -4.4, z + 2.6, 1., 7)
def vit(a, b_): return (a, b_, .62, 3.1, 0)
def por(x, w=1.4, h=2.75): return (x - w / 2, x + w / 2, F0, F0 + h, 3)
LG = lambda x0, x1, f, P=(), *l: (x0, x1, f, list(P), *l)
A = dict(W=18., D=12., n=6, vis=(0, 2, 4), style="logis", mur=EN, te=CREME, cadre=BRUN, volet=VERT, rideau=OCRE, app=.95, lin=2.35, bal="fer", tb=SOMBRE, fer=SOMBRE, butin=[], sol={0: SE},
    baies=[(-6.9, 1.1, 1), (-4.2, 1.1, 1), (-1.3, 1.0, 0), (1.3, 1.0, 0), (4.2, 1.1, 1), (6.9, 1.1, 1)], dos=[(-7.0, 1.1), (-4.0, 1.1), (4.0, 1.1), (7.0, 1.1)], cotes=[(-3.6, 1.1), (3.4, 1.1)], porte_n=[-5.2], rdc=[vit(-8.0, -5.4), por(-4.3), vit(-3.4, -2.3), por(0, 2.0, 2.9), vit(2.3, 3.4), por(4.3), vit(5.4, 8.0)], balcons=[(-7.9, -3.2, range(1, 6)), (3.2, 7.9, range(1, 6))],
    S={0: [LG(-8.7, -2.1, laverie, [-3.]), LG(-2.1, 2.1, accueil, [(-1.2, 1.2)]), LG(2.1, 8.7, epicerie, [3.])], 1: [LG(-8.7, -5.1, chambre, [-7.9]), LG(-5.1, 0., sejour, [-4.2], -2.0 - .0), LG(0., 5.1, sejour, [.9]), LG(5.1, 8.7, chambre, [6.], -2.0)]},
    N={0: [LG(-8.7, -1.5, reserve, [-3.4]), LG(1.5, 8.7, reserve, [2.6])], 1: [LG(-8.7, -6.3, bain, [-7.6]), LG(-6.3, -1.5, studio, [-5.4]), LG(1.5, 6.3, studio, [2.4]), LG(6.3, 8.7, bain, [7.2])]},
    enseignes=[("LAVERIE DU COIN", -5.4, 5.6, BLEU, CREME, True), ("LES ARCADES", 0, 3.4, BRUN, CREME, False), ("ÉPICERIE MIRABEL", 5.4, 5.6, VERT, CREME, True)], toit=toit_a, haut=[(2.0, -2.4, 0), (-3.0, 4.9, 0), (6.4, 1.6, 0)], cable=(-7.6, -1.0))
Bb = dict(W=20., D=13., n=9, vis=(0, 2, 5, 8), style="bureaux", mur=BR, te=0, cadre=SOMBRE, rideau=GRIS, app=.85, lin=2.55, bal="verre", tb=SOMBRE, fer=BORDEAUX, butin=[], sol={0: SE, 2: SE, 5: PL, 8: SE},
    baies=[(-8.0, 2.2, 0), (-4.8, 2.2, 0), (-1.6, 2.2, 0), (1.6, 2.2, 0), (4.8, 2.2, 0), (8.0, 2.2, 0)], dos=[(-7.6, 2.0), (-4.2, 2.0), (4.2, 2.0), (7.6, 2.0)], cotes=[(-3.6, 2.0), (4.0, 1.6)], porte_n=[5.6], rdc=[vit(-9.2, -6.2), por(-5.0), vit(-4.0, -2.7), por(0, 2.4, 3.0), vit(2.7, 4.0), por(5.0), vit(6.2, 9.2)], balcons=[],
    S={0: [LG(-9.7, -2.4, presse, [-3.4]), LG(-2.4, 2.4, accueil, [(-1.3, 1.3)]), LG(2.4, 9.7, restaurant, [3.4])], 1: [LG(-9.7, -3.2, bureaux, [-8.4, -4.4]), LG(-3.2, 3.2, bureaux, [-2.2], -2.0), LG(3.2, 9.7, reunion, [4.4, 8.6], -2.0)], 5: [LG(-9.7, -3.2, reunion, [-8.6, -4.4]), LG(-3.2, 3.2, bureaux, [2.0]), LG(3.2, 9.7, bureaux, [4.4, 8.6], -2.0)], 8: [LG(-9.7, 0., bureaux, [-8.4, -1.2]), LG(0., 9.7, bureaux, [1.2, 8.4], -2.0)]},
    N={0: [LG(-9.7, -1.5, archives, [-3.6]), LG(1.5, 9.7, reserve, [3.0])], 1: [LG(-9.7, -5.4, archives, [-7.6]), LG(-5.4, -1.5, repos, [-3.4]), LG(1.5, 5.6, bureaux, [2.6]), LG(5.6, 9.7, repos, [7.6], 3.0)]},
    enseignes=[("PRESSE ET TABAC", -6.0, 6.2, ROUGE, CREME, True), ("VOLLAIRE", 0, 3.6, SOMBRE, CREME, False), ("LE COMPTOIR", 6.0, 6.2, BORDEAUX, CREME, True)], toit=toit_b, haut=[(0., -1.8, 0), (8.0, 1.4, 0), (-8.6, 2.2, 0), (0., -5.0, 0)], cable=(-9.0, 4.0))
Cc = dict(W=22., D=13., n=12, vis=(0, 3, 6, 9), style="hotel", mur=EN, te=0, cadre=GRIS, rideau=ORANGE, app=.9, lin=2.45, bal="plein", tb=OCRE, fer=GRIS, butin=[], sol={0: SE, 3: TI and PL, 6: PL, 9: PL},
    baies=[(-9.0, 1.2, 1), (-5.4, 1.2, 1), (-1.8, 1.2, 1), (1.8, 1.2, 1), (5.4, 1.2, 1), (9.0, 1.2, 1)], dos=[(-8.6, 1.4), (-4.8, 1.4), (4.8, 1.4), (8.6, 1.4)], cotes=[(-3.8, 1.3), (4.0, 1.3)], porte_n=[-6.0], rdc=[vit(-10.2, -7.0), por(-5.8), vit(-4.8, -3.0), por(0, 2.6, 3.0), vit(3.0, 4.8), por(5.8), vit(7.0, 10.2)], balcons=[(-10.6, -3.7, range(1, 12)), (-3.4, 3.4, range(1, 12)), (3.7, 10.6, range(1, 12))],
    S={0: [LG(-10.7, -2.7, restaurant, [-3.8]), LG(-2.7, 2.7, accueil, [(-1.4, 1.4)]), LG(2.7, 10.7, presse, [3.8])], 1: [LG(-10.7, -7.2, hotel, [-9.6]), LG(-7.2, -3.6, hotel, [-6.2]), LG(-3.6, 0., hotel, [-2.6]), LG(0., 3.6, hotel, [1.]), LG(3.6, 7.2, hotel, [4.6]), LG(7.2, 10.7, hotel, [8.2])], 9: [LG(-10.7, -3.6, suite, [-9.6, -4.6]), LG(-3.6, 3.6, suite, [-2.6]), LG(3.6, 10.7, suite, [4.6, 9.4])]},
    N={0: [LG(-10.7, -1.5, reserve, [-3.8]), LG(1.5, 10.7, sport, [3.2, 9.4])], 1: [LG(-10.7, -6.6, hotel, [-9.6]), LG(-6.6, -1.5, repos, [-5.6]), LG(1.5, 6.6, hotel, [2.6]), LG(6.6, 10.7, hotel, [7.7])]},
    enseignes=[("LA VÉRANDA", -6.8, 6.2, ORANGE, CREME, True), ("HÔTEL BELVÉDÈRE", 0, 5.2, BLEU, CREME, False), ("SOUVENIRS", 6.8, 6.2, OCRE, CREME, True)], toit=toit_c, haut=[(3.6, 1.0, 0), (4.9, -4.4, 0), (-1.7, -3.2, 1.25), (-10.1, -3.2, 1.25), (-6.0, 4.6, 0)], cable=(-9.8, 1.6))
def fait(c): return lambda B: immeuble(B, c)
PIECES = {}
