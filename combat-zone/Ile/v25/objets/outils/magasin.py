"""VALGRAIN, the supermarket of Clervallon: 24 x 32 m, front to the south. python3 magasin.py : builds, writes what the light needs (cuisson/) and, once baked, the pack."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mlib import *
S0 = .15; H = 3.3; X0, X1, Y0, YH, YS, Y1 = -11.7, 11.7, -15.7, 9.5, 9.7, 15.7; F = Forme(25); r = F.r; U = lambda a, b: r.uniform(a, b)
PLACES = []                                                  # [x0, y0, x1, y1] taken on the ground
def dur(lo, hi, f="xXyYZ", sol=True):
    F.bute(lo, hi, f)
    if sol: q = F.P([(lo[0], lo[1], 0), (hi[0], lo[1], 0), (hi[0], hi[1], 0), (lo[0], hi[1], 0)]); PLACES.append([*q[:, :2].min(0), *q[:, :2].max(0)])
def trous(R, T):
    L = [R]
    for a, c, b, d in T:
        N = []
        for x0, y0, x1, y1 in L:
            if a >= x1 or b <= x0 or c >= y1 or d <= y0: N.append((x0, y0, x1, y1)); continue
            a_, b_, c_, d_ = max(a, x0), min(b, x1), max(c, y0), min(d, y1); N += [q for q in ((x0, y0, a_, y1), (b_, y0, x1, y1), (a_, y0, b_, c_), (a_, d_, b_, y1)) if q[2] - q[0] > .004 and q[3] - q[1] > .004]
        L = N
    return L
# ------------------------------------------------------------------ products
CAT = dict(conserves="tomates pois carottes mais haricots soupe_t soupe_p champignons".split(), petites="thon pate_c miettes sardines".split(), bocaux="confit_f confit_c miel cornich sauce_t".split(), pates="spag farf riz flocons farine sucre".split(), matin="cereales cereales_c flocons the cafe cafe_d".split(), eaux="eau eau_p soda_c soda_o soda_k".split(), jus="jus_p jus_c jus_g canette canette_g lait lait_d".split(), vins="vin_r vin_b huile vinaigre".split(), maison="lessive adouc javel vaisselle".split(), hygiene="savon_l shamp papier vaisselle".split(), betes="croq_chat croq_chien papier".split(), gouters="biscuits gouter choco choco_l the cafe cafe_d".split(), chips="chips chips_o cereales biscuits".split(), frais="lait lait_d beurre fromage yaourt jambon oeufs jus_p jus_g".split(), froid="pizza glace pois_s poisson_s".split())
def objet(n, x, y, z, a=0., e=1.):
    q = F.P([(x, y, z), (x + math.cos(math.radians(a)), y + math.sin(math.radians(a)), z)]); F.garni.append([n, *[round(float(v), 4) for v in q[0]], round(math.degrees(math.atan2(q[1][1] - q[0][1], q[1][0] - q[0][0])), 1), e, e, e])
def couche(n, x, y, z=0., a=0., tour=90.):
    """A product lying on its side: real shape, not a copy."""
    q = PROD["prod"][n]; A = produit(n, r.random() < .3); w, h = (q["d"] if q["k"] in ("boite", "sachet", "flacon") else q["w"]) / 200, q["h"] / 100
    with F(x, y, z + w, a, -90 if q["k"] != "conserve" or r.random() < .9 else 0): F.tri("mag_produits", A[:, :3] - [0, 0, h / 2], A[:, 3:6], A[:, 6:8], np.arange(len(A)), (120, 0, 10))
def remplir(L, z, ecart, cats, plein, prof=.42, y0=.03, large=None):
    """Fills one board, L metres long, front at y = 0."""
    ids = [i for c in cats for i in CAT[c] if PROD["prod"][i]["h"] / 100 < ecart - .015]; x = .02; der = None
    if not ids: return
    while x < L - .06:
        n = r.choice([i for i in ids if i != der] or ids); der = n; q = PROD["prod"][n]; w, d, h = q["w"] / 100 + .004, q["d"] / 100 + .006, q["h"] / 100; k = min(int((L - x) / w), max(2, int(U(.28, .62) / w)))
        if k < 1:
            if (L - x) < .10: break
            x += .03; continue
        vide = r.random() < .10 + (1 - plein) * .5; et = 2 if h * 2 + .015 < ecart and q["k"] in ("conserve", "boite") and (h < .13) and n != "sardines" else 4 if n == "sardines" else 1; rang = min(int(prof / d), 3)
        for i in range(k):
            s = 0 if r.random() < (.75 if vide else (1 - plein) * .55 + .04) else 1; p0 = 0 if r.random() < .82 else 1; cx = x + w * (i + .5)
            if not s: continue
            for j in range(p0, max(p0 + 1, min(rang, 2 if q["k"] != "boite" or d > .05 else 3))):
                if j >= rang: break
                et_ = et if r.random() < .9 else max(1, et - 1)
                for t in range(et_):
                    if j > p0 and t < et_ - 1: continue                # hidden behind the first row
                    objet(("d_mag_" if j == p0 and not (t == 0 and et > 1 and j) else "d_mags_") + n, cx + U(-.002, .002), y0 + d * (j + .5) + U(0, .012), z + t * h, U(-4, 4) if q["k"] in ("boite", "brique") else U(-26, 26) if q["k"] != "sachet" else U(-7, 7))
        x += w * k + U(.0, .02)
# ------------------------------------------------------------------ shelves
Z5, Z4 = [.16, .53, .87, 1.19, 1.49], [.16, .56, .96, 1.36]
def rayon(L, cats, haut=False, plein=.8, h=1.82, prof=.44, n=0):
    """One side of a run of shelves, 1.2 m long, front at y = 0, back at y = prof."""
    Z = Z4 if haut else Z5
    F.boite((0, .03, 0), (L, .06, .13), "anthracite", "y", (150, 0, 60)); F.boite((0, prof - .012, .1), (L, prof, h), {"y": "=perfo"} if False else "blanc", "", (120, 60, 20))
    zz = Z + [h]
    for a, b in zip(zz, zz[1:]): F.quad("mag_fiche", [(0, prof - .006, a), (L, prof - .006, a), (L, prof - .006, b), (0, prof - .006, b)], FICHE["perfo"], (110, 40, 30))
    for i, z in enumerate(Z):
        p = prof if i else prof; y = 0 if i else -.03; F.boite((.004, y, z - .028), (L - .004, prof, z), "blanc", "Z" + ("z" if z > .9 else ""), (100, 60, 25), 1.6)
        F.quad("mag_fiche", [(.004, y - .014, z - .046), (L - .004, y - .014, z - .046), (L - .004, y - .002, z + .012), (.004, y - .002, z + .012)], FICHE["prix%d" % r.randrange(8)], (90, 0, 10)); F.quad("mag_fiche", [(.004, y - .002, z + .012), (L - .004, y - .002, z + .012), (L - .004, y + .006, z + .006), (.004, y + .006, z + .006)], F.coupe(FICHE["blanc"], 1, .02, 2), (90, 0, 10))
        remplir(L, z + .002, zz[i + 1] - z, cats[i % len(cats)], plein, prof - .06, y + .02)
def gondole(x, y0, n, cw, ce, hw=False, he=False, plein=.8, tete=None):
    """Two sides back to back, n x 1.2 m from y0 northwards, centre line at x. cw, ce: what stands on the west and the east side."""
    L = 1.2; h = 1.82; pr = .44; t = pr + .015
    for k in range(n):
        y = y0 + k * L; pl = plein * (U(.35, .7) if r.random() < .16 else U(.9, 1.08))
        with F(x + t, y, 0, 90): rayon(L, ce, he, pl)
        with F(x - t, y + L, 0, 270): rayon(L, cw, hw, pl)
    for k in range(n + 1): y = y0 + k * L; F.boite((x - .03, y - .018, 0), (x + .03, y + .018, h), "gris", "xXyYZ", (100, 160, 20))
    for y in (y0 - .012, y0 + n * L + .012): F.boite((x - t + .02, y - .012, .02), (x + t - .02, y + .012, h), "vert" if r.random() < .5 else "creme", "xXyYZ", (110, 0, 20), 2)
    F.boite((x - .09, y0, h), (x + .09, y0 + n * L, h + .02), "blanc", "xXZ", (110, 40, 60), 2); dur((x - t - .01, y0 - .03, 0), (x + t + .01, y0 + n * L + .03, h))
    if tete:
        with F(x - .5, y0 - .46, 0, 0): rayon(1.0, tete, True, .85, 1.62, .42)
        for q in (x - .5, x + .5): F.boite((q - .012, y0 - .46, 0), (q + .012, y0 - .03, 1.62), "vert", "xXyYZ", (110, 0, 20), 2)
        F.quad("mag_fiche", [(x - .5, y0 - .45, 1.62), (x + .5, y0 - .45, 1.62), (x + .5, y0 - .40, 1.98), (x - .5, y0 - .40, 1.98)], FICHE["prix3"][:2] + FICHE["prix3"][2:] if False else F.coupe(FICHE["jaune"], 1, .4, 1), (110, 0, 0)); F.quad("mag_fiche", [(x - .26, y0 - .452, 1.635), (x + .26, y0 - .452, 1.635), (x + .26, y0 - .405, 1.965), (x - .26, y0 - .405, 1.965)], [FICHE["tract"][0], FICHE["tract"][1], FICHE["tract"][2], FICHE["tract"][3] * .245], (110, 0, 0)); dur((x - .52, y0 - .5, 0), (x + .52, y0, 1.7))
# ------------------------------------------------------------------ things
def chariot(x, y, a=0., ay=0., z=0., plein=0):
    with F(x, y, z, a, 0, ay):
        c = (60, 230, 10); L, b, h0, h1 = .80, .46, .52, .98; t = lambda *p, rad=.0045, n=3, g="gris", cc=c: F.tube(p, rad, g, n, cc); bas = lambda s, u: (-.28 + .56 * u if False else -.30 + L * .86 * u, s * (b / 2 - .05), h0 + .05 * u); hau = lambda s, u: (-.34 + L * u, s * (b / 2 - .03 * u), h1 - .10 * u)
        for s in (-1, 1):
            t(hau(s, 0), hau(s, 1), rad=.010, n=5); t(bas(s, 0), bas(s, 1), rad=.007, n=4)
            for u in (.0, .125, .25, .375, .5, .625, .75, .875, 1.): t(bas(s, u), hau(s, u))
            for q in (.33, .66): A, B = np.array(bas(s, 0)), np.array(hau(s, 0)); C, D = np.array(bas(s, 1)), np.array(hau(s, 1)); t(A + (B - A) * q, C + (D - C) * q)
            t((-.42, s * .22, 1.02), (-.36, s * .23, .62), (-.30, s * .23, .22), (.42, s * .17, .16), rad=.012, n=5); t((-.30, s * .23, .22), (-.32, s * .23, .12), rad=.012, n=4)
            for wx, wy in ((-.32, .23), (.40, .17)):
                with F(wx, s * wy, .055, 0, 90): F.tour([(.052, -.014), (.055, 0), (.052, .014)], "noir", 8, (170, 0, 30), lid="noir"); 
        for u in (0, 1): t(hau(-1, u), hau(1, u), rad=.009, n=4); t(bas(-1, u), bas(1, u), rad=.007, n=4)
        for k in range(1, 5): v = -1 + k * .4; t(bas(v, 0), bas(v, 1)); t(bas(v, 1), hau(v, 1))
        for u in (.2, .4, .6, .8): t(bas(-1, u), bas(1, u))
        F.tube([(-.42, -.24, 1.02), (-.42, .24, 1.02)], .017, "rouge", 7, (90, 0, 10), bouts=True); F.quad("mag_fiche", [(-.43, .13, 1.035), (-.43, -.13, 1.035), (-.39, -.13, 1.045), (-.39, .13, 1.045)], F.coupe(FICHE["enseigne"], .26, .04, .3) if False else [FICHE["enseigne"][0] + .12, FICHE["enseigne"][1], .36, FICHE["enseigne"][3] * .8], (90, 0, 0))
        if plein:
            for i in range(plein): n = r.choice(["cereales", "farf", "lait", "chips", "papier", "eau", "pois", "biscuits"]); q = PROD["prod"][n]; A = produit(n)
            for i, n in enumerate(r.sample(["cereales", "papier", "lait", "chips_o", "riz", "tomates", "biscuits", "croq_chat"], plein)):
                A = produit(n)
                with F(-.18 + i % 4 * .15, U(-.09, .09), h0 + .035 + (i // 4) * .1, U(0, 360), U(-25, 25), U(-20, 20)): F.tri("mag_produits", A[:, :3], A[:, 3:6], A[:, 6:8], np.arange(len(A)), (120, 0, 10))
def panier(x, y, z, a, anse=True):
    with F(x, y, z, a):
        c = (110, 0, 10); A = [(-.17, -.12), (.17, -.12), (.17, .12), (-.17, .12)]
        for i in range(4):
            p, q = A[i], A[(i + 1) % 4]; n = 3
            for k in range(3): f0, f1, z0, z1 = [(1, 1.10, 0, .10), (1.10, 1.16, .125, .185), (1.18, 1.24, .20, .23)][k]; F.quad("mag_fiche", [(p[0] * f0, p[1] * f0, z0), (q[0] * f0, q[1] * f0, z0), (q[0] * f1, q[1] * f1, z1), (p[0] * f1, p[1] * f1, z1)], F.coupe(FICHE["rouge"], .4, .1, 1.), c); F.quad("mag_fiche", [(q[0] * f0 * .98, q[1] * f0 * .98, z0), (p[0] * f0 * .98, p[1] * f0 * .98, z0), (p[0] * f1 * .98, p[1] * f1 * .98, z1), (q[0] * f1 * .98, q[1] * f1 * .98, z1)], F.coupe(FICHE["rouge"], .4, .1, 1.), (130, 0, 50))
        F.quad("mag_fiche", [(-.17, -.12, .004), (.17, -.12, .004), (.17, .12, .004), (-.17, .12, .004)], F.coupe(FICHE["rouge"], .4, .3, 1.), c)
        if anse: F.tube([(-.205, 0, .22), (-.19, 0, .36), (-.06, 0, .42), (.06, 0, .42), (.19, 0, .36), (.205, 0, .22)], .007, "noir", 5, (120, 0, 10))
def cageot(x, y, z, a=0., quoi=None, ax=0., n2=9, w=.56, d=.36, h=.15):
    """A slatted crate with its heap."""
    with F(x, y, z, a, ax):
        c = (190, 0, 30)
        for s in (-1, 1):
            for k in range(2): F.boite((-w / 2, s * d / 2 - .006, .01 + k * .075), (w / 2, s * d / 2 + .006, .07 + k * .075), "bois", "yYZ", c, .8); F.boite((s * w / 2 - .006, -d / 2, .01 + k * .075), (s * w / 2 + .006, d / 2, .07 + k * .075), "bois", "xXZ", c, .8)
            for t in (-1, 1): F.boite((s * (w / 2 - .02) - .014, t * (d / 2 - .02) - .014, 0), (s * (w / 2 - .02) + .014, t * (d / 2 - .02) + .014, h + .015), "bois", "xXyYZ", c, .8)
        F.quad("mag_fiche", [(-w / 2, -d / 2, .02), (w / 2, -d / 2, .02), (w / 2, d / 2, .02), (-w / 2, d / 2, .02)], F.coupe(FICHE["carton"], .5, .3, 1), c)
        if quoi:
            P = FRAIS[quoi + "_P"]; D = max(np.ptp(P[:, 0]), np.ptp(P[:, 1])) * .94
            if quoi == "bananas":
                for k in range(3):
                    with F(-.02 + k * .03, -.10 + k * .10, .05 + k * .01, U(-12, 12)): F.modele("bananas", e=.72)
                return
            nx, ny = int((w - .03) / D), int((d - .03) / D)
            for q, (mx, my) in enumerate(((nx, ny), (nx - 1, ny - 1))):
                for i in range(mx):
                    for j in range(my):
                        if q and r.random() < .55: continue
                        with F((i - (mx - 1) / 2) * D + U(-.006, .006), (j - (my - 1) / 2) * D + U(-.006, .006), h * .62 + q * D * .62 + U(-.01, .008), U(0, 360), U(-70, 70), U(-40, 40)): F.modele(quoi, centre=True, c=(90, 0, 6))
def carton(x, y, z, a=0., w=.6, d=.4, h=.38, f="yxXYZ"):
    with F(x, y, z, a): F.boite((-w / 2, -d / 2, 0), (w / 2, d / 2, h), {"y": "=carton_f", "Y": "=carton_f", "*": "carton"}, f, (220, 0, 20), .9)
def palette(x, y, a=0., z=0.):
    with F(x, y, z, a):
        for k in range(5): F.boite((-.6, -.4 + k * .175, .115), (.6, -.4 + k * .175 + .1, .137), "bois", "xXyYZ", (220, 0, 60), .9)
        for s in (-.36, 0, .36): F.boite((-.6, s - .045, .02), (.6, s + .045, .113), "bois", "xXyY", (220, 0, 90), .9)
def pile(x, y, a, nz, seed=0):
    palette(x, y, a)
    with F(x, y, .137, a):
        for k in range(nz):
            for i in range(2):
                for j in range(2):
                    if k == nz - 1 and r.random() < .35: continue
                    carton(-.3 + i * .6 + U(-.012, .012), -.2 + j * .4 + U(-.01, .01), k * .381, U(-1.5, 1.5) + (180 if r.random() < .5 else 0), f="yxXY" + ("Z" if k >= nz - 2 else ""))
        dur((-.62, -.42, -.137), (.62, .42, nz * .381 - .1))
def baguette(x, y, z, a=0., L=.55, R_=.033, ax=0., m="croissant"):
    u, v, w, h = FRAISCELL[m]; n = 7; K = [(-.5, .12), (-.44, .72), (-.3, 1.), (0, 1.04), (.3, 1.), (.44, .72), (.5, .12)]; V, N, Uu = [], [], []
    for t, q in K:
        for j in range(n + 1): b = j / n * 6.2832; V.append((t * L, math.cos(b) * q * R_, math.sin(b) * q * R_ * .82)); N.append((t * .6 * (1 if abs(t) > .4 else 0), math.cos(b), math.sin(b))); Uu.append((u + w * (.32 + .36 * (t + .5)), v + h * (.36 + .3 * abs(2 * j / n - 1))))
    X = [q for i in range(len(K) - 1) for j in range(n) for q in ((i * 8 + j, (i + 1) * 8 + j, (i + 1) * 8 + j + 1), (i * 8 + j, (i + 1) * 8 + j + 1, i * 8 + j + 1))]
    with F(x, y, z, a, 0, ax): F.tri("mag_frais", V, N, Uu, X, (170, 0, 0))
FRAISCELL = {n: ((i % 4) * .125 + .002, (i // 4) * .25 + .004, .121, .242) for i, n in enumerate("food_apple_01 food_avocado_01 food_kiwi_01 food_lime_01 lemon food_pears_asian_01 food_pomegranate_01 yellow_onion sweet_potato bananas food_ginger_01 croissant hamburger_buns strawberry_chocolate_cake carrot_cake wicker_basket_02".split())}
def caisse(x, num, allume=True):
    """A checkout: people walk south along its west side; the belt starts in the north."""
    with F(x, -10.3, 0):
        F.boite((0, -3.1, .06), (.62, 0, .80), "creme", "xXyY", (110, 0, 25), 2, ch=.02); F.boite((.02, -3.08, 0), (.60, -.02, .07), "noir", "xXyY", (150, 0, 60)); F.boite((-.012, -3.1, .30), (0, 0, .38), "vert", "xyYZ", (100, 0, 10), 2); F.boite((-.02, -3.12, .80), (.64, .02, .835), "inox", "xXyYZ", (70, 220, 15), 2)
        F.boite((.05, -1.55, .835), (.50, -.03, .848), "caoutchouc", "xXyYZ", (170, 0, 40), 1.6); F.boite((.05, -1.60, .835), (.50, -1.56, .852), "inox", "xXyYZ", (60, 230, 10)); F.boite((.10, -1.92, .835), (.44, -1.64, .845), "noir", "xXyYZ", (20, 0, 0)); F.quad("mag_fiche", [(.17, -1.86, .8465), (.37, -1.86, .8465), (.37, -1.70, .8465), (.17, -1.70, .8465)], F.coupe(FICHE["bleu"], .1, .1, 1), (15, 0, 0))
        with F(.05, -2.0, .84, 0, 5): F.boite((0, -1.05, 0), (.5, 0, .012), "inox", "Z", (50, 230, 10), 1.6)
        F.boite((-.02, -3.1, .84), (.0, -1.95, .93), "gris", "xXyYZ", (90, 160, 10)); F.boite((.5, -3.1, .84), (.52, -1.95, .93), "gris", "xXyYZ", (90, 160, 10))
        F.tube([(.57, -1.75, .83), (.57, -1.75, 1.22)], .018, "anthracite", 6, (100, 90, 10))
        with F(.55, -1.75, 1.33, 90, 12): F.boite((-.17, .0, -.13), (.17, .035, .13), "noir", "xXyYZz", (90, 0, 10)); F.couche = "near"; F.quad("mag_lueur", [(-.155, -.002, -.115), (.155, -.002, -.115), (.155, -.002, .115), (-.155, -.002, .115)], FICHE["ecran"], (95 if allume else 5, 0, 0)); F.couche = "meuble"
        with F(.50, -1.52, .84, 90, 8): F.boite((-.17, -.10, 0), (.17, .10, .035), {"Z": "=touches", "*": "noir"}, "xXyYZ", (110, 0, 10))
        F.boite((.52, -2.10, .84), (.62, -1.94, .98), "noir", "xXyYZ", (120, 0, 10)); F.quad("mag_fiche", [(.535, -2.105, .97), (.60, -2.105, .97), (.60, -2.14, 1.10), (.535, -2.14, 1.10)], FICHE["ticket"], (220, 0, 0))
        with F(.06, -2.05, .84, -20, 20): F.boite((-.04, -.07, 0), (.04, .07, .05), {"Z": "=touches", "*": "noir"}, "xXyYZ", (90, 0, 0))
        F.boite((.0, -.045, .0), (.62, .33, .0), "noir", "", ()) if False else None
        # a rack of small things at the end of the queue
        for z in (.30, .55, .80, 1.05): F.boite((.03, .03, z - .015), (.59, .24, z), "gris", "xXyYZ", (90, 160, 10), 2)
        for q in (.03, .59): [F.boite((q - .01, y, 0), (q + .01, y + .02, 1.28), "gris", "xXyYZ", (90, 160, 10), 2) for y in (.02, .23)]
        for z in (.30, .55, .80, 1.05):
            with F(.62, .25, z, 180): remplir(.58, 0, .24, ["gouters", "petites"], 1. if num != 3 else .3, .2, .01)
        F.tube([(.60, -.30, .83), (.60, -.30, 2.15)], .016, "gris", 5, (70, 220, 10)); F.boite((.44, -.36, 2.15), (.76, -.24, 2.47), "anthracite", "xXZz", (100, 0, 10)); F.couche = "near"
        for s in (0, 1):
            with F(.60, -.30, 2.31, 180 * s): F.quad("mag_lueur" if num != 3 else "mag_fiche", [(-.15, -.062, -.15), (.15, -.062, -.15), (.15, -.062, .15), (-.15, -.062, .15)], FICHE[f"caisse{num}"], (90, 0, 0))
        F.couche = "meuble"; dur((-.03, -3.13, 0), (.65, .26, .86)); dur((.42, -1.95, .86), (.66, -1.5, 1.45), sol=False)
        with F(1.02, -1.72, 0, U(60, 120)): F.boite((-.2, -.2, .47), (.2, .2, .53), "bleu", "xXyYZz", (200, 0, 10), 1, ch=.02); F.boite((-.19, .17, .62), (.19, .22, .95), "bleu", "xXyYZ", (200, 0, 10), 1, ch=.02); F.tube([(0, 0, .06), (0, 0, .47)], .025, "noir", 6, (90, 120, 10)); F.tube([(0, .12, .5), (0, .24, .55), (0, .22, .75)], .014, "noir", 5, (90, 120, 10)); [F.tube([(0, 0, .09), (math.cos(k * 1.2566) * .25, math.sin(k * 1.2566) * .25, .04)], .016, "noir", 4, (90, 120, 10)) for k in range(5)]; dur((-.2, -.2, 0), (.2, .22, .6))
        F.boite((1.30, -2.6, 0), (1.34, -.3, .92), "vert", "xXyYZ", (110, 0, 25), 2); F.boite((1.29, -2.62, .92), (1.35, -.28, .95), "inox", "xXyYZ", (70, 220, 10), 2); dur((1.29, -2.62, 0), (1.35, -.28, .95))
        if num in (1, 2):
            for i, n in enumerate(["farine", "pois", "lait", "chips_o", "biscuits"] if num == 2 else ["eau", "farf"]): objet("d_mag_" + n, .26 + U(-.10, .10), -.18 - i * .22, .849, U(0, 360))
def frigo(x0, n, y=8.68, casse=(), ouvert=(), vide=()):
    """Fridges with glass doors, front to the south, n doors of 0.9 m."""
    p = .80; L = n * .9
    with F(x0, y, 0):
        F.boite((0, 0, 0), (L, .06, .16), "=grille", "y", (140, 60, 40)); F.boite((0, .02, 1.98), (L, .10, 2.22), "blanc", "yZ", (80, 0, 10), 2); F.quad("mag_fiche", [(0, .012, 1.99), (L, .012, 1.99), (L, .012, 2.21), (0, .012, 2.21)], F.coupe(FICHE["bleu"], 2, .3, 4), (80, 0, 10))
        F.quad("mag_fiche", [(L / 2 - 1.3, -.01, 2.0), (L / 2 + 1.3, -.01, 2.0), (L / 2 + 1.3, -.01, 2.296), (L / 2 - 1.3, -.01, 2.296)], FICHE["f_frais"], (80, 0, 0)); F.boite((0, 0, .10), (.03, p, 2.22), "blanc", "xyZ", (80, 0, 10), 2); F.boite((L - .03, 0, .10), (L, p, 2.22), "blanc", "XyZ", (80, 0, 10), 2); F.boite((0, 0, 2.2), (L, p, 2.22), "blanc", "Z", (80, 0, 60), 2)
        for k in range(n):
            a = k * .9; F.quad("mag_fiche", [(a, p - .1, .16), (a + .9, p - .1, .16), (a + .9, p - .1, 1.98), (a, p - .1, 1.98)], F.coupe(FICHE["blanc"], .9, 1.1, 2), (90, 0, 0)); F.quad("mag_fiche", [(a, .06, .165), (a + .9, .06, .165), (a + .9, p - .1, .165), (a, p - .1, .165)], F.coupe(FICHE["blanc"], .9, .6, 2), (90, 0, 20)); F.quad("mag_fiche", [(a, p - .1, 1.975), (a + .9, p - .1, 1.975), (a + .9, .06, 1.975), (a, .06, 1.975)], F.coupe(FICHE["blanc"], .9, .6, 2), (90, 0, 0))
            Z = [.17, .56, .93, 1.29, 1.63]
            for i, z in enumerate(Z):
                if i: F.boite((a + .01, .16, z - .02), (a + .89, p - .1, z), "gris", "yZz", (70, 150, 0), 2); F.quad("mag_fiche", [(a + .01, .15, z - .035), (a + .89, .15, z - .035), (a + .89, .156, z + .006), (a + .01, .156, z + .006)], FICHE["prix%d" % r.randrange(8)], (90, 0, 0))
                with F(a + .02, .17 if i else .10, 0): remplir(.86, z, (Z + [1.95])[i + 1] - z, ["frais"], .25 if k in vide else .86, .46, .0)
            F.couche = "near"; F.quad("mag_lueur", [(a + .03, .085, .20), (a + .055, .075, .20), (a + .055, .075, 1.94), (a + .03, .085, 1.94)], [FICHE["neon"][0] + .02, FICHE["neon"][1] + .008, .1, .004], (0 if k in vide else 150, 0, 0)); F.couche = "meuble"
            e = -72 if k in ouvert else 0
            with F(a + .012, .012, .19, e):
                w, h = .876, 1.77
                for q0, q1 in (((0, 0), (w, .045)), ((0, h - .045), (w, h)), ((0, 0), (.04, h)), ((w - .04, 0), (w, h))): F.boite((q0[0], -.02, q0[1]), (q1[0], .02, q1[1]), "gris", "xXyYZz", (60, 200, 5), 2)
                F.boite((w - .075, -.062, .55), (w - .055, -.045, 1.25), "inox", "xXyYZ", (50, 230, 0)); F.boite((w - .07, -.05, .58), (w - .06, -.02, .62), "inox", "xXZ", (50, 230, 0)); F.boite((w - .07, -.05, 1.18), (w - .06, -.02, 1.22), "inox", "xXZ", (50, 230, 0))
                if k not in casse: F.quad("Vitrage glass", [(.04, 0, .045), (w - .04, 0, .045), (w - .04, 0, h - .045), (.04, 0, h - .045)], (0, 0, 1, 1), (10, 0, 0))
                else:
                    for q in ([(.04, .045), (.40, .045), (.10, .42), (.04, .30)], [(w - .04, .045), (w - .04, .75), (w - .12, .30), (w - .33, .045)], [(.04, h - .045), (.04, h - .5), (.2, h - .045)]): F.tri("Vitrage glass", [(u, 0, v) for u, v in q], (0, -1, 0), [(0, 0)] * len(q), None, (10, 0, 0))
                if e: dur((0, -.03, 0), (w, .03, h), sol=False)
        dur((0, -.03, 0), (L, p, 2.22))
def bac(x, y, a=0., vide=False, casse=False):
    """A freezer chest, 2 m, its length along x."""
    with F(x, y, 0, a):
        F.boite((-1, -.46, .05), (1, .46, .80), "blanc", "xXyY", (70, 0, 20), 2.4, ch=.03); F.boite((-.98, -.44, 0), (.98, .44, .06), "noir", "xXyY", (150, 0, 60)); F.boite((-1.01, -.47, .62), (1.01, .47, .70), "bleu", "xXyY", (70, 0, 10), 2.4)
        for s in (-1, 1): F.boite((-1.02, s * .45 - .035, .78), (1.02, s * .45 + .035, .87), "anthracite", "xXyYZ", (100, 40, 10), 2); F.boite((s * .985 - .035, -.42, .78), (s * .985 + .035, .42, .87), "anthracite", "xXyYZ", (100, 40, 10), 2)
        for f_ in ([(-.95, -.415, .30), (.95, -.415, .30), (.95, .415, .30), (-.95, .415, .30)], [(-.95, .415, .30), (.95, .415, .30), (.95, .415, .8), (-.95, .415, .8)], [(.95, -.415, .30), (-.95, -.415, .30), (-.95, -.415, .8), (.95, -.415, .8)], [(-.95, -.415, .3), (-.95, .415, .3), (-.95, .415, .8), (-.95, -.415, .8)], [(.95, .415, .3), (.95, -.415, .3), (.95, -.415, .8), (.95, .415, .8)]): F.quad("mag_fiche", f_, F.coupe(FICHE["blanc"], 1, .5, 2.4), (60, 0, 0))
        cx = -.93
        for n in r.sample(CAT["froid"], 4):
            q = PROD["prod"][n]; w, d, h = q["w"] / 100, q["d"] / 100, q["h"] / 100; w, d = w + .012, d + .014; W_ = .46
            while cx + w < .95 and W_ > 0:
                yy = -.40
                while yy + d < .41:
                    if r.random() < (.2 if vide else .9):
                        for t in range(max(1, min(int(.34 / h) - r.randrange(2), 6))):
                            if t * h + h < .16 and not vide and n != "pois_s": continue
                            objet(("d_mag_" if t * h > .18 else "d_mags_") + n, cx + w / 2, yy + d / 2, .305 + t * h, U(-2, 2))
                    yy += d
                cx += w; W_ -= w
        for s, u in ((-1, 0.), (1, .02)):
            if casse and s > 0: continue
            g = -.48 if s < 0 else (.48 if not vide else -.30); F.quad("Vitrage glass", [(g - .46, -.41, .845 + u), (g + .46, -.41, .845 + u), (g + .46, .41, .845 + u), (g - .46, .41, .845 + u)], (0, 0, 1, 1), (10, 0, 0)); F.boite((g - .47, -.41, .838 + u), (g - .445, .41, .852 + u), "gris", "xXZ", (70, 180, 0)); F.boite((g + .445, -.41, .838 + u), (g + .47, .41, .852 + u), "gris", "xXZ", (70, 180, 0))
        dur((-1.02, -.48, 0), (1.02, .48, .88))
def touffes(n):
    """Leaves and heads of flowers, standing in a tub 1.1 x 0.4 m."""
    for i in range(n):
        x, y, a, h = U(-.52, .52), U(-.17, .17), U(0, 360), U(.10, .24)
        with F(x, y, .42, a):
            for s in (-1, 1): F.quad("mag_fiche", [(0, 0, 0), (s * .05, .03, h * .5), (s * .10, 0, h), (s * .03, -.03, h * .55)], F.coupe(FICHE["herbe_f"], .1, .1, 1), (220, 0, 0)); F.quad("mag_fiche", [(s * .03, -.03, h * .55), (s * .10, 0, h), (s * .05, .03, h * .5), (0, 0, 0)], F.coupe(FICHE["herbe_f"], .1, .1, 1), (220, 0, 0))
            c = r.choice(["rouge", "jaune", "blanc", "rouge", "orange"])
            for k in range(5): b = k * 1.2566; F.quad("mag_fiche", [(0, 0, h + .03), (math.cos(b - .5) * .022, math.sin(b - .5) * .022, h + .035), (math.cos(b) * .042, math.sin(b) * .042, h + .025), (math.cos(b + .5) * .022, math.sin(b + .5) * .022, h + .035)], F.coupe(FICHE[c], .05, .05, 1), (190, 0, 0))
# ==================================================================== the building
def pan(n, o, ax, L, h, trs=(), reg=None, dens=12., nx=1.2):
    """A wall seen from inside, in panels of 1.2 m; o: its bottom left corner seen from the front; ax: direction along it."""
    o, ax = np.array(o, float), np.array(ax, float); g = dict(o=F.P(o), ax=ax, ay=np.array([0, 0, 1.]), w=L, h=h, d=dens, id=n); up = np.array([0, 0, 1.]); k = 0
    while k * nx < L - 1e-6:
        a, b = k * nx, min(L, (k + 1) * nx); R = FICHE[reg or r.choice(["mur0", "mur0", "mur1", "mur2"])]
        for x0, z0, x1, z1 in trous((a, 0, b, h), trs):
            q = [o + ax * x0 + up * z0, o + ax * x1 + up * z0, o + ax * x1 + up * z1, o + ax * x0 + up * z1]; F.face("mag_fiche", q, uv=[(R[0] + R[2] * (x - a) / nx, R[1] + R[3] * (1 - z / 3.3)) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], c=(150, 0, 30)); F.quads[-1]["g"] = g
        k += 1
def exterieur(o, ax, n, L, trs, h=4.55):
    """The skin outside: brick low, plaster above, damp at the foot."""
    o, ax, n = np.array(o, float), np.array(ax, float), np.array(n, float); up = np.array([0, 0, 1.]); F.couche = "near"; Z = [-.65, -.1, .3, .95, 1.8, 3.2, h]; hum = {-.65: 200, -.1: 190, .3: 90, .95: 25, 1.8: 8, 3.2: 12, h: 60}; nx = max(1, round(L / 1.6))
    for i in range(nx):
        for a, b in zip(Z, Z[1:]):
            for x0, z0, x1, z1 in trous((L * i / nx, a, L * (i + 1) / nx, b), trs):
                m = "kit_brique" if b <= .96 else "kit_crepi"; e = .03 if m == "kit_brique" else 0.; q = [(o + ax * x + up * z + n * e) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]; k = {"kit_brique": 2, "kit_crepi": 3}[m]; hz = lambda z: float(np.interp(z, list(hum), list(hum.values()))) * (.75 + .5 * abs(math.sin(z * 3 + x0)))
                F.quad(m, q, None, [(min(255, hz(z)), 60 if z > 3 else 0, 40 if z < 0 else 0, 0 if m == "kit_brique" else 8) for z in (z0, z0, z1, z1)], uv=[(x / k, -z / k) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]); F.T[("near", m)][-1][..., 11] = 0 if m == "kit_brique" else 8
    F.couche = "meuble"
def kit(m, lo, hi, f="xXyYZ", t=0, k=1., hum=20):
    F.couche = "near"; (x0, y0, z0), (x1, y1, z1) = lo, hi; Q = {"y": ([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], 0, 2), "Y": ([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], 0, 2), "x": ([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], 1, 2), "X": ([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], 1, 2), "Z": ([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], 0, 1), "z": ([(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)], 0, 1)}
    for g in f: q, a, b = Q[g]; F.quad(m, q, None, (hum, 0, 0), uv=[(p[a] / k, -p[b] / k) for p in q]); F.T[("near", m)][-1][..., 11] = t
    F.couche = "meuble"
PORTE = (-8.8, -6.2); BAIES = [(-5.6, -1.4), (-1.4, 2.8), (2.8, 7.0), (7.0, 11.2)]; BRECHE = (8.1, 10.2); QUAI = (1.6, 4.8); SERV = (12.0, 13.1); PASS = (7.3, 9.1)
def batiment():
    # ---- outside ----
    sud = [(PORTE[0] + 12, -.02, PORTE[1] + 12, 2.55), (BAIES[0][0] + 12, .45, BAIES[-1][1] + 12, 2.75), (BRECHE[0] + 12, -.02, BRECHE[1] + 12, 1.)]
    exterieur((-12, -16, 0), (1, 0, 0), (0, -1, 0), 24, sud); exterieur((12, -16, 0), (0, 1, 0), (1, 0, 0), 32, []); exterieur((12, 16, 0), (-1, 0, 0), (0, 1, 0), 24, [(12 - QUAI[1], -.02, 12 - QUAI[0], 2.75)]); exterieur((-12, 16, 0), (0, -1, 0), (-1, 0, 0), 32, [(16 - SERV[1], -.02, 16 - SERV[0], 2.2)])
    kit("sol_gravier", (-11.75, -15.75, 3.7), (11.75, 15.75, 3.75), "Z", 0, 2.)
    for lo, hi in (((-12.08, -16.08, 4.55), (12.08, -15.7, 4.62)), ((-12.08, 15.7, 4.55), (12.08, 16.08, 4.62)), ((-12.08, -15.7, 4.55), (-11.7, 15.7, 4.62)), ((11.7, -15.7, 4.55), (12.08, 15.7, 4.62))): kit("kit_zinc", lo, hi, "xXyYZz", 0, 2.)
    for lo, hi, f in (((-11.7, -15.72, 3.75), (11.7, -15.7, 4.55), "Y"), ((-11.7, 15.7, 3.75), (11.7, 15.72, 4.55), "y"), ((-11.72, -15.7, 3.75), (-11.7, 15.7, 4.55), "X"), ((11.7, -15.7, 3.75), (11.72, 15.7, 4.55), "x")): kit("kit_crepi", lo, hi, f, 7, 3., 60)
    F.couche = "near"
    for x, y in ((-7, 6), (-3.6, 6), (5, -4)): F.boite((x, y, 3.9), (x + 1.5, y + 1.1, 4.9), {"y": "=grille", "Y": "=grille", "*": "gris"}, "xXyYZ", (130, 60, 60), 2); F.boite((x + .1, y + .1, 3.75), (x + 1.4, y + 1., 3.9), "noir", "xXyY", (180, 0, 60)); dur((x, y, 3.75), (x + 1.5, y + 1.1, 4.9), sol=False)
    # the canopy and the name
    F.boite((-10, -18.3, 3.0), (11.4, -16.0, 3.22), {"z": "blanc", "*": "vert"}, "xXyYZz", (110, 0, 40), 6); F.boite((-10.02, -18.32, 3.16), (11.42, -18.28, 3.24), "jaune", "xXyYZ", (110, 0, 20), 6)
    for x in (-9.6, -4.4, 2.8, 11.0): F.tube([(x, -18.0, 0), (x, -18.0, 3.0)], .055, "anthracite", 10, (100, 120, 40)); F.boite((x - .14, -18.14, -.02), (x + .14, -17.86, .03), "anthracite", "xXyYZ", (120, 120, 60)); dur((x - .06, -18.06, 0), (x + .06, -17.94, 3))
    F.bute((-10, -18.3, 3.0), (11.4, -16, 3.22), "xXyYZz"); F.boite((-4.8, -16.28, 3.30), (4.8, -16.02, 4.52), "vert", "xXYZz", (110, 0, 40), 6); F.quad("mag_fiche", [(-4.8, -16.285, 3.30), (4.8, -16.285, 3.30), (4.8, -16.285, 4.52), (-4.8, -16.285, 4.52)], FICHE["enseigne"], (110, 0, 20))
    for x in (-8, -3, 2, 7): F.quad("mag_lueur", [(x + 1.2, -17.3, 2.995), (x, -17.3, 2.995), (x, -17.05, 2.995), (x + 1.2, -17.05, 2.995)], FICHE["neon"], (110, 2 if x == 2 else 0, 0))
    # under the canopy: trolleys, tubs of flowers, a rack of gas bottles, a bench
    F.couche = "near"
    for k in range(3): F.couche = "near"; chariot(-10.6 + k * .26, -16.75, 180 + U(-1, 1))
    dur((-11.4, -17.1, 0), (-9.3, -16.4, 1.0), sol=False)
    for x in (-5.9, 5.0):
        with F(x, -16.55, 0): F.boite((-.62, -.26, 0), (.62, .26, .46), "bois", "xXyY", (200, 0, 40), 1.2); F.boite((-.65, -.29, .42), (.65, -.23, .50), "bois", "xXyYZ", (200, 0, 30), 1.2); F.boite((-.65, .23, .42), (.65, .29, .50), "bois", "xXyYZ", (200, 0, 30), 1.2); F.quad("mag_fiche", [(-.6, -.24, .43), (.6, -.24, .43), (.6, .24, .43), (-.6, .24, .43)], F.coupe(FICHE["brun"], .5, .3, 1), (250, 0, 60)); touffes(26); dur((-.65, -.29, 0), (.65, .29, .6), sol=False)
    with F(1.2, -16.45, 0):                                  # cage of gas bottles
        for x in (-.8, 0, .8): F.boite((x - .02, -.36, 0), (x + .02, .3, 1.55), "gris", "xXyYZ", (120, 160, 40), 2)
        for z in (.04, .80, 1.53): F.boite((-.82, -.38, z), (.82, .32, z + .03), "gris", "xXyYZz", (120, 160, 40), 2)
        for i in range(5):
            for z in (.07, .83):
                if r.random() < .85: F.tour([(.13, 0), (.14, .03), (.14, .42), (.09, .52), (.05, .54)], "bleu" if i % 2 else "orange", 9, (110, 40, 30), o=(-.65 + i * .325, -.05, z)); F.tour([(.075, .53), (.075, .62)], "gris", 7, (120, 100, 30), o=(-.65 + i * .325, -.05, z))
        dur((-.82, -.38, 0), (.82, .32, 1.56), sol=False)
    for s_, x in ((1, -12.07), (-1, 12.07)):                 # rain pipes and boxes on the long sides
        for y in (-9.0, 1.0, 9.5):
            F.tube([(x, y, -.2), (x, y, 4.35)], .05, "gris", 7, (120, 140, 50)); F.boite((x - .12, y - .14, 4.3), (x + .12, y + .14, 4.56), "gris", "xXyYZz", (120, 140, 50), 2); [F.boite((x - .06, y - .07, z), (x + .06, y + .07, z + .04), "anthracite", "xXyYZz", (120, 140, 50), 2) for z in (.6, 2.0, 3.4)]
        for y, z in ((-4.5, 2.4), (5.2, 2.4)): F.boite((x - .02, y - .45, z), (x + .02, y + .45, z + .55), {"x": "=grille", "X": "=grille", "*": "gris"}, "xXyYZz", (140, 60, 60), 2)
    for k, y in enumerate((-13.6, -12.5, -11.4)): F.quad("mag_fiche", [(-12.045, y + .42, 1.1), (-12.045, y - .42, 1.1), (-12.045, y - .42, 2.28), (-12.045, y + .42, 2.28)], FICHE[f"affiche{(k * 2 + 1) % 6}"], (200, 0, 60))
    # apron, ramps
    F.couche = "meuble"
    for lo, hi in (((-12, -18.7, -.6), (12, -16.0, 0)), ((QUAI[0] - .3, 16., -.6), (QUAI[1] + .3, 17.0, 0)), ((-13.0, SERV[0] - .3, -.6), (-12., SERV[1] + .3, 0))): kit("sol_trottoir", lo, hi, "xXyYZ", 0, 2., 60); F.bute(lo, hi, "xXyYZ")
    F.pente([(-12, -20.2, -.35), (12, -20.2, -.35), (12, -18.7, 0), (-12, -18.7, 0)]); F.pente([(QUAI[1] + .3, 18.4, -.3), (QUAI[0] - .3, 18.4, -.3), (QUAI[0] - .3, 17., 0), (QUAI[1] + .3, 17., 0)]); F.pente([(-14.2, SERV[1] + .3, -.3), (-14.2, SERV[0] - .3, -.3), (-13., SERV[0] - .3, 0), (-13., SERV[1] + .3, 0)])
    # thickness of the openings + window frames
    F.couche = "near"; an = (100, 120, 25)
    def tableau_(x0, x1, z0, z1, y0=-16, y1=-15.7): F.boite((x0 - .001, y0, z1), (x1 + .001, y1, z1 + .001), "creme", "z", (180, 0, 20), 2); F.quad("mag_fiche", [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], F.coupe(FICHE["creme"], .3, 1, 2), (180, 0, 20)); F.quad("mag_fiche", [(x1, y1, z0), (x1, y0, z0), (x1, y0, z1), (x1, y1, z1)], F.coupe(FICHE["creme"], .3, 1, 2), (180, 0, 20))
    tableau_(PORTE[0], PORTE[1], 0, 2.55); tableau_(BAIES[0][0], BAIES[-1][1], .45, 2.75); kit("kit_pierre_seuil", (BAIES[0][0], -16.06, .41), (BRECHE[0], -15.68, .455), "yYZXx"); kit("kit_pierre_seuil", (BRECHE[1], -16.06, .41), (BAIES[-1][1], -15.68, .455), "yYZXx")
    F.couche = "near"
    for x in (BRECHE[0], BRECHE[1]): F.quad("mag_fiche", [(x, -16.02, 0), (x, -15.7, 0), (x, -15.7, .45), (x, -16.02, .45)][:: 1 if x == BRECHE[0] else -1], F.coupe(FICHE["mur_r"], .3, .4, 2), (230, 0, 60)); F.quad("mag_fiche", [(x, -15.7, 0), (x, -16.02, 0), (x, -16.02, .45), (x, -15.7, .45)], F.coupe(FICHE["mur_r"], .3, .4, 2), (230, 0, 60))
    for i, (a, b) in enumerate(BAIES):
        for lo, hi in (((a, -15.9, .45), (b, -15.82, .52)), ((a, -15.9, 2.68), (b, -15.82, 2.75)), ((a, -15.9, 2.1), (b, -15.82, 2.15)), ((a, -15.9, .45), (a + .06, -15.82, 2.75)), ((b - .06, -15.9, .45), (b, -15.82, 2.75)), (((a + b) / 2 - .03, -15.9, .45), ((a + b) / 2 + .03, -15.82, 2.1))):
            if i == 3 and (lo[2] < .5 and hi[2] < .6 or hi[0] - lo[0] < .1 and abs(lo[0] - 9.07) < .1): lo = (BRECHE[1] + .1, lo[1], lo[2]) if hi[0] - lo[0] > .2 else lo; hi = hi if hi[0] - lo[0] > .2 else (hi[0], hi[1], lo[2] + .12)
            if i == 3 and hi[2] - lo[2] < .2 and hi[0] - lo[0] < .1: F.boite(lo, hi, "anthracite", "xXyYZz", an, 4); del F.T[("near", "mag_fiche")][-6:]; continue      # nothing left in the middle of the breach (drawn, then thrown away: the light is baked for this very order)
            F.boite(lo, hi, "anthracite", "xXyYZz", an, 4); F.bute(lo, hi) if i == 3 and hi[2] - lo[2] < .3 else None
        G = [(a + .06, .52, (a + b) / 2 - .03, 2.1), ((a + b) / 2 + .03, .52, b - .06, 2.1), (a + .06, 2.15, b - .06, 2.68)]
        for x0, z0, x1, z1 in G[:2] if i == 3 else G:
            if i == 3:
                P = [[(x0, z0), (x0 + .5, z0), (x0 + .22, z0 + .5), (x0 + .3, z0 + .9), (x0, z0 + 1.2)], [(x0, z1), (x0, z1 - .35), (x0 + .4, z1 - .18), (x0 + .8, z1 - .3), (x0 + 1.1, z1)]] if x0 < 8 else [[(x1, z0), (x1, z0 + 1.1), (x1 - .3, z0 + .7), (x1 - .45, z0)], [(x1, z1), (x1 - .7, z1), (x1 - .3, z1 - .4), (x1, z1 - .3)]]
                for q in P: F.tri("Vitrage glass", [(u, -15.86, v) for u, v in q], (0, -1, 0), [(0, 0)] * len(q), None, (10, 0, 0))
            else: F.quad("Vitrage glass", [(x0, -15.86, z0), (x1, -15.86, z0), (x1, -15.86, z1), (x0, -15.86, z1)], (0, 0, 1, 1), (10, 0, 0)); F.bute((x0, -15.88, z0), (x1, -15.84, z1), "yY")
        if i < 3: F.bute((a, -15.92, .45), (b, -15.8, 2.75), "yYxX")
    # posters on the glass, seen from both sides
    for k, x in enumerate((-5.3, -4.5, -1.0, 1.7, 3.2, 5.9)):
        q = [(x, -15.878, 1.05 + .1 * (k % 2)), (x + .62, -15.878, 1.05 + .1 * (k % 2)), (x + .62, -15.878, 1.92 + .1 * (k % 2)), (x, -15.878, 1.92 + .1 * (k % 2))]; F.quad("mag_fiche", q, FICHE[f"affiche{k}"], (140, 0, 20)); q = [(a, -15.842, c) for a, b, c in (q[1], q[0], q[3], q[2])]; F.couche = "meuble"; F.quad("mag_fiche", q, FICHE[f"affiche{(k + 3) % 6}"], (170, 0, 20)); F.couche = "near"
    # the frame of the sliding doors
    F.boite((PORTE[0], -15.95, 2.32), (PORTE[1], -15.62, 2.55), "anthracite", "xXyYz", an, 4); F.boite((PORTE[0], -15.95, 0), (PORTE[0] + .06, -15.62, 2.32), "anthracite", "xXyY", an, 4); F.boite((PORTE[1] - .06, -15.95, 0), (PORTE[1], -15.62, 2.32), "anthracite", "xXyY", an, 4); F.boite((-7.6, -16.0, 2.38), (-7.4, -15.94, 2.44), "noir", "xXyZz", (30, 0, 0))
    # roller shutter (up), service door frame
    F.boite((QUAI[0] - .1, 15.62, 2.62), (QUAI[1] + .1, 15.95, 3.05), "gris", "xXyYz", (130, 100, 40), 4); F.quad("mag_fiche", [(QUAI[1], 15.86, 2.35), (QUAI[0], 15.86, 2.35), (QUAI[0], 15.86, 2.8), (QUAI[1], 15.86, 2.8)], [FICHE["rideau"][0], FICHE["rideau"][1], FICHE["rideau"][2], FICHE["rideau"][3] * .15], (130, 100, 60)); F.quad("mag_fiche", [(QUAI[0], 15.84, 2.35), (QUAI[1], 15.84, 2.35), (QUAI[1], 15.84, 2.8), (QUAI[0], 15.84, 2.8)], [FICHE["rideau"][0], FICHE["rideau"][1], FICHE["rideau"][2], FICHE["rideau"][3] * .15], (130, 100, 60))
    for x in QUAI: F.boite((x - .05, 15.68, 0), (x + .05, 16.03, 2.75), "jaune", "xXyY", (130, 40, 60), 3)
    F.boite((QUAI[0], 15.7, 2.74), (QUAI[1], 16., 2.75), "creme", "z", (180, 0, 20), 3)
    for y in SERV: F.boite((-12.02, y - .05, 0), (-11.68, y + .05, 2.2), "gris", "xXyY", (130, 40, 40), 3)
    F.boite((-12.02, SERV[0], 2.15), (-11.68, SERV[1], 2.2), "gris", "xXz", (130, 40, 40), 3); F.boite((-12.1, SERV[0] + .35, 2.45), (-12.0, SERV[1] - .35, 2.6), "gris", "xyYZz", (110, 40, 10)); F.quad("mag_lueur", [(-12.101, SERV[1] - .37, 2.46), (-12.101, SERV[0] + .37, 2.46), (-12.101, SERV[0] + .37, 2.58), (-12.101, SERV[1] - .37, 2.58)], [FICHE["neon"][0] + .02, FICHE["neon"][1] + .008, .1, .004], (120, 0, 0)); F.couche = "meuble"
    # ---- walls that stop ----
    for lo, hi, T in (((-12, -16), (12, -15.7), [(PORTE[0], 0, PORTE[1], 2.55), (BAIES[0][0], .45, BAIES[-1][1], 2.75), (BRECHE[0], 0, BRECHE[1], 1.)]), ((-12, 15.7), (12, 16), [(QUAI[0], 0, QUAI[1], 2.75)])):
        for a, b, c, d in trous((lo[0], -.6, hi[0], 4.6), [(x0, z0 - .7 if z0 == 0 else z0, x1, z1) for x0, z0, x1, z1 in T]): F.bute((a, lo[1], b), (c, hi[1], d), "yYxXZz")
    F.bute((11.7, -16, -.6), (12, 16, 4.6), "xXZ")
    for a, b, c, d in trous((-16, -.6, 16, 4.6), [(SERV[0], -.7, SERV[1], 2.2)]): F.bute((-12, a, b), (-11.7, c, d), "xXyYZz")
    F.bute((-11.75, -15.75, 3.3), (11.75, 15.75, 3.75), "Z"); F.bute((-11.75, -15.75, H), (11.75, 15.75, H + .02), "z") if False else F.pente([(-11.75, 15.75, H), (11.75, 15.75, H), (11.75, -15.75, H), (-11.75, -15.75, H)])
    F.bute((-11.75, -16.0, -.3), (11.75, 16.0, 0), "Z"); F.pente([(-12, SERV[0], 0), (-11.7, SERV[0], 0), (-11.7, SERV[1], 0), (-12, SERV[1], 0)])
    for a, b, c, d in trous((-11.7, 0, 11.7, H), [(PASS[0], -.1, PASS[1], 2.35)]): F.bute((a, YH, b), (c, YS, d), "yYxXz")
    # ---- inside faces ----
    pan("sud", (11.7, Y0, 0), (-1, 0, 0), 23.4, H, [(11.7 - PORTE[1], 0, 11.7 - PORTE[0], 2.55), (11.7 - BAIES[-1][1], .45, 11.7 - BAIES[0][0], 2.75), (11.7 - BRECHE[1], 0, 11.7 - BRECHE[0], 1.)]); pan("ouest", (-11.7, Y0, 0), (0, 1, 0), YH - Y0, H); pan("est", (11.7, YH, 0), (0, -1, 0), YH - Y0, H); pan("nord", (-11.7, YH, 0), (1, 0, 0), 23.4, H, [(PASS[0] + 11.7, 0, PASS[1] + 11.7, 2.35)])
    q = dict(reg="mur_r", dens=9.); pan("r_s", (11.7, YS, 0), (-1, 0, 0), 23.4, H, [(11.7 - PASS[1], 0, 11.7 - PASS[0], 2.35)], **q); pan("r_o", (-11.7, YS, 0), (0, 1, 0), 6, H, [(SERV[0] - YS, 0, SERV[1] - YS, 2.2)], **q); pan("r_e", (11.7, Y1, 0), (0, -1, 0), 6, H, (), **q); pan("r_n", (-11.7, Y1, 0), (1, 0, 0), 23.4, H, [(QUAI[0] + 11.7, 0, QUAI[1] + 11.7, 2.75)], **q)
    for x, s in ((PASS[0], 1), (PASS[1], -1)): F.quad("mag_fiche", [(x, YH, 0), (x, YS, 0), (x, YS, 2.35), (x, YH, 2.35)][::s], F.coupe(FICHE["gris"], .2, 1, 2), (140, 60, 40))
    F.quad("mag_fiche", [(PASS[0], YS, 2.35), (PASS[1], YS, 2.35), (PASS[1], YH, 2.35), (PASS[0], YH, 2.35)], F.coupe(FICHE["gris"], 1, .2, 2), (140, 60, 40))
    F.face("mag_sol", [(X0, -16.0, 0), (X1, -16.0, 0), (X1, YS, 0), (X0, YS, 0)], uv=[(X0 / 2.4, 16.0 / 2.4), (X1 / 2.4, 16.0 / 2.4), (X1 / 2.4, -YS / 2.4), (X0 / 2.4, -YS / 2.4)], c=(60, 0, 80)); F.quads[-1]["g"] = dict(o=F.P((X0, -16.0, 0)), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=23.4, h=16 + YS, d=20., id="sol")
    g = dict(o=F.P((X0 - .3, YS, 0)), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=23.7, h=6.3, d=14., id="r_sol")
    for i in range(20):
        for j in range(5): x, y = X0 - .3 + i * 1.185, YS + j * 1.26; F.face("mag_fiche", [(x, y, 0), (x + 1.185, y, 0), (x + 1.185, y + 1.26, 0), (x, y + 1.26, 0)], F.coupe(FICHE["beton"], 1.185, 1.26, 1.4), c=(190, 0, 90)); F.quads[-1]["g"] = g
# ---- ceiling and lamps ----
LX = [-10.2, -6.6, -3.0, .6, 4.2, 7.8]; LY = [-13.9 + 2.4 * j for j in range(10)]; ETAT = {}
def plafond():
    q = random.Random(9); morts = {(5, 0), (5, 1), (2, 6), (0, 4), (3, 3), (1, 8), (4, 7)}; clign = {(4, 1), (1, 3), (3, 8)}; g = dict(o=F.P((X0, YH, H)), ax=np.array([1., 0, 0]), ay=np.array([0, -1., 0]), w=23.4, h=YH - Y0, d=9., id="plafond"); trou = set()
    for i in range(6):
        for j in range(10): ETAT[(i, j)] = 0 if (i, j) in morts else 2 if (i, j) in clign else 1
    manque = {(32, 2), (33, 2), (33, 3), (34, 3), (31, 1), (34, 1), (35, 2), (15, 14), (16, 14), (5, 9), (21, 6), (22, 17), (28, 12), (36, 4), (30, 3)}
    for a in range(39):
        for b in range(21):
            x, y = X0 + .6 * a, Y0 + 1.2 * b; i = (a - 2) / 6; j = (b - 1) / 2; k = (int(i), int(j)) if i == int(i) and j == int(j) and 0 <= i < 6 and 0 <= j < 10 else None
            if k:
                F.couche = "near"; e = ETAT[k]; m = .035
                F.quad("mag_lueur" if e else "mag_fiche", [(x + .6 - m, y + m, H + .03), (x + .6 - m, y + 1.2 - m, H + .03), (x + m, y + 1.2 - m, H + .03), (x + m, y + m, H + .03)][::-1], None, (200, e - 1 if e else 0, 0) if e else (120, 40, 60), uv=[(lambda R: (R[0] + R[2] * u, R[1] + R[3] * v))(FICHE["neon" if e else "mort"]) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))][::1] if False else [(FICHE["neon" if e else "mort"][0] + FICHE["neon" if e else "mort"][2] * u, FICHE["neon" if e else "mort"][1] + FICHE["neon" if e else "mort"][3] * v) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]); F.couche = "meuble"
                for lo, hi in (((x, y, H), (x + m, y + 1.2, H + .03)), ((x + .6 - m, y, H), (x + .6, y + 1.2, H + .03)), ((x, y, H), (x + .6, y + m, H + .03)), ((x, y + 1.2 - m, H), (x + .6, y + 1.2, H + .03))): F.boite(lo, hi, "blanc", "zxXyY", (110, 0, 5), 2)
                continue
            if (a, b) in manque:
                F.quad("mag_fiche", [(x, y + 1.2, H + .32), (x + .6, y + 1.2, H + .32), (x + .6, y, H + .32), (x, y, H + .32)], F.coupe(FICHE["noir"], .5, .5, 2), (230, 0, 90))
                for p, w in (((x, y), (x + .6, y)), ((x + .6, y), (x + .6, y + 1.2)), ((x + .6, y + 1.2), (x, y + 1.2)), ((x, y + 1.2), (x, y))): F.quad("mag_fiche", [(*p, H), (*w, H), (*w, H + .32), (*p, H + .32)], F.coupe(FICHE["anthracite"], .5, .3, 2), (230, 0, 90))
                if q.random() < .5: c = [(x + .3 + q.uniform(-.2, .2), y + .6 + q.uniform(-.4, .4), H + .3 - t * .75) for t in (0, .5, 1)]; c[1] = (c[1][0], c[1][1], H - .1); F.tube(c, .006, "noir", 4, (120, 0, 10))
                if q.random() < .4:
                    with F(x + .02, y + .6, H, 0, 0, 68): F.quad("mag_fiche", [(0, .58, 0), (.58, .58, 0), (.58, -.58, 0), (0, -.58, 0)], FICHE["plafond1"], (230, 0, 60)); F.quad("mag_fiche", [(0, -.58, .012), (.58, -.58, .012), (.58, .58, .012), (0, .58, .012)], FICHE["plafond2"], (230, 0, 60))
                continue
            n = 1 if q.random() < .10 else 3 if (a % 13 == 6 and b % 7 == 3) else q.choice([0, 2]); R = FICHE[f"plafond{n}"]
            for t in (0, 1): F.face("mag_fiche", [(x, y + .6 * (t + 1), H), (x + .6, y + .6 * (t + 1), H), (x + .6, y + .6 * t, H), (x, y + .6 * t, H)], R, c=(220, 0, 10)); F.quads[-1]["g"] = g
    for i in range(20):                                      # the raw ceiling of the store
        for j in range(5): x, y = X0 + i * 1.17, YS + j * 1.2; F.face("mag_fiche", [(x, y + 1.2, H), (x + 1.17, y + 1.2, H), (x + 1.17, y, H), (x, y, H)], F.coupe(FICHE["beton"], 1.17, 1.2, 1.4), c=(220, 0, 30)); F.quads[-1]["g"] = dict(o=F.P((X0, Y1, H)), ax=np.array([1., 0, 0]), ay=np.array([0, -1., 0]), w=23.4, h=6., d=7., id="r_plafond")
    for i, x in enumerate((-7.2, 0., 6.8)):
        F.boite((x - .62, 12.55, 2.92), (x + .62, 12.85, 3.0), "blanc", "xXyYZ", (110, 0, 20), 2); [F.tube([(x + s, 12.7, 3.0), (x + s, 12.7, H)], .006, "gris", 3) for s in (-.5, .5)]; F.couche = "near"; F.quad("mag_lueur" if i != 1 else "mag_fiche", [(x - .6, 12.84, 2.918), (x + .6, 12.84, 2.918), (x + .6, 12.56, 2.918), (x - .6, 12.56, 2.918)], FICHE["neon" if i != 1 else "mort"], (190, 1 if i == 2 else 0, 0) if i != 1 else (120, 40, 60)); F.couche = "meuble"
# ==================================================================== what stands in it
def hall():
    C = CAT; con, pet, boc = ["conserves"], ["petites"], ["bocaux"]
    ya, yb = -7.6, -1.3
    for y0, n in ((ya, 4), (yb, 5)):
        t = y0 == ya; gondole(-4.6, y0, n, [["vins"], ["vins"], ["bocaux", "vins"], ["bocaux"]], [con, con, con, boc, pet], True, False, .86, [["chips"], ["eaux"], ["gouters"], ["gouters"]] if t else None)
        gondole(-1.0, y0, n, [boc, con, con, pet, boc], [["pates"], ["pates"], ["matin"], ["matin"]], False, True, .84, [["matin"], ["matin"], ["matin"], ["matin"]] if t else None)
        if t: gondole(2.6, y0, n, [["pates"], ["matin"], ["matin"], ["pates"]], [["eaux"], ["eaux"], ["jus"], ["jus"]], True, True, .82, [["eaux"], ["eaux"], ["jus"], ["jus"]])
        else: gondole(2.6, y0, 4, [["pates"], ["matin"], ["matin"], ["pates"]], [["eaux"], ["jus"], ["eaux"], ["jus"]], True, True, .62)
        gondole(6.2, y0, n, [["eaux"], ["jus"], ["eaux"], ["vins"]], [["maison"], ["maison"], ["hygiene"], ["betes", "hygiene"]], True, True, .8, [["maison"], ["hygiene"], ["hygiene"], ["hygiene"]] if t else None)
    # the end of the third row lies on its side, its goods on the floor
    with F(2.15, 3.95, .06, 0, 0, 86):
        x_ = 0
        for k in range(1):
            with F(0, 0, 0, 90):
                F.boite((0, .40, .1), (1.2, .44, 1.82), "blanc", "yY", (120, 60, 30), 2); [F.boite((.004, 0, z - .028), (1.196, .44, z), "blanc", "yZzxX", (100, 60, 30), 1.6) for z in Z4]; [F.quad("mag_fiche", [(.004, -.014, z - .046), (1.196, -.014, z - .046), (1.196, -.002, z + .012), (.004, -.002, z + .012)], FICHE["prix2"], (90, 0, 10)) for z in Z4]
                for q in (-.02, 1.2): F.boite((q, .38, 0), (q + .03, .46, 1.84), "gris", "xXyYZ", (100, 160, 20))
    F.bute((2.1, 3.95, 0), (3.95, 5.2, .5)); PLACES.append([2.05, 3.9, 4.0, 5.25])
    for k in range(26): couche(r.choice(["eau", "soda_o", "soda_c", "jus_p", "canette", "canette_g", "cereales", "vin_r", "eau_p"]), 2.2 + abs(r.gauss(0, 1.0)) + .1, 4.9 + r.gauss(0, .75) - (.9 if r.random() < .4 else 0), 0, U(0, 360))
    # east wall
    for k in range(11):
        with F(11.24, -8.0 + k * 1.2, 0, 90, 0): pass
        with F(11.24, -8.0 + (k + 1) * 1.2, 0, 270): rayon(1.2, [["gouters"], ["chips"], ["chips"], ["gouters"]] if k < 6 else [["betes"], ["maison"], ["hygiene"], ["hygiene"]], True, .8 if k not in (4, 9) else .2, 2.0, .45)
    dur((11.22, -8.03, 0), (11.7, 5.23, 2.0)); F.boite((11.22, -8.03, 0), (11.7, -8.0, 2.0), "vert", "xyYZ", (110, 0, 20), 2); F.boite((11.22, 5.2, 0), (11.7, 5.23, 2.0), "vert", "xyYZ", (110, 0, 20), 2)
    # freezer chests
    bac(8.95, -6.4, 90); bac(8.95, -4.3, 90); bac(8.95, .1, 90, vide=True); bac(8.95, 2.2, 90, casse=True)
    # signs
    for n, x in ((1, -2.8), (2, .8), (3, 4.4), (4, 8.6)):
        for y in (-6.6, .9):
            for s in (0, 1):
                with F(x, y, 2.62, 180 * s, 0): F.quad("mag_fiche", [(-.62, -.016, -.31), (.62, -.016, -.31), (.62, -.016, .31), (-.62, -.016, .31)], FICHE[f"rayon{n}"], (110, 0, 5))
            with F(x, y, 2.62): F.boite((-.63, -.015, -.32), (.63, .015, .32), "vert", "xXZz", (110, 0, 10)); [F.tube([(q, 0, .32), (q, 0, H - 2.62)], .003, "gris", 3) for q in (-.5, .5)]
    # fridges
    frigo(-4.7, 12, casse=(4,), ouvert=(7,), vide=(4, 5))
    # ---- fruit and vegetables ----
    qs = ["food_apple_01", "yellow_onion", "lemon", "food_kiwi_01", "food_lime_01", "sweet_potato", "food_pomegranate_01", "bananas", "food_avocado_01"]
    k = 0
    for i in range(3):                                       # along the west wall: two sloping boards
        y = -8.6 + i * 2.1
        with F(-10.55, y, 0, 270 + 180):
            F.boite((0, 0, 0), (2.06, .04, .62), "contreplaque", "xXyZ", (150, 0, 30), 1.4); F.boite((-.02, 0, 0), (.0, 1.1, 1.0), "contreplaque", "xXyZ", (150, 0, 30), 1.4); F.boite((2.06, 0, 0), (2.08, 1.1, 1.0), "contreplaque", "xXyZ", (150, 0, 30), 1.4)
            for (y0, z0, y1, z1) in ((.0, .60, .50, .78), (.50, .92, 1.0, 1.14)):
                F.quad("mag_fiche", [(0, y0, z0), (2.06, y0, z0), (2.06, y1, z1), (0, y1, z1)], F.coupe(FICHE["herbe_f"], 2, .5, 2.2), (240, 0, 10)); F.quad("mag_fiche", [(0, y0, z0 - .32 if y0 else z0 - .3), (2.06, y0, z0 - .32 if y0 else z0 - .3), (2.06, y0, z0), (0, y0, z0)], F.coupe(FICHE["contreplaque"], 2, .3, 2.2), (150, 0, 20)); F.quad("mag_fiche", [(0, y0 - .008, z0 - .05), (2.06, y0 - .008, z0 - .05), (2.06, y0 - .008, z0 + .015), (0, y0 - .008, z0 + .015)], FICHE["prix%d" % r.randrange(8)], (90, 0, 0))
                for j in range(3):
                    v = r.random() < .16; cageot(.36 + j * .67, y0 + .24, z0 + .10, 0, None if v else qs[k % len(qs)], 19.8); k += 1
            dur((-.02, 0, 0), (2.08, 1.12, 1.15))
    F.quad("mag_fiche", [(-11.68, -8.6, 2.28), (-11.68, -2.4, 2.28), (-11.68, -2.4, 2.985), (-11.68, -8.6, 2.985)], FICHE["f_fruits"], (110, 0, 5))
    for y in (-7.0, -2.4):                                   # two islands
        with F(-8.0, y, 0):
            F.boite((-.72, -1.35, 0), (.72, 1.35, .10), "noir", "xXyY", (180, 0, 60)); F.boite((-.78, -1.4, .10), (.78, 1.4, .58), "contreplaque", "xXyY", (150, 0, 30), 1.4); F.boite((-.80, -1.42, .56), (.80, 1.42, .62), "bois", "xXyYZ", (170, 0, 30), 1.2)
            for s in (-1, 1):
                for j in range(4):
                    with F(s * .40, -1.03 + j * .69, .66, 90 * s): cageot(0, 0, .03, 0, None if r.random() < .12 else qs[k % len(qs)], 14); k += 1
            F.tube([(0, -1.2, .6), (0, -1.2, 1.75)], .015, "anthracite", 5); F.tube([(0, 1.2, .6), (0, 1.2, 1.75)], .015, "anthracite", 5); F.boite((-.01, -1.25, 1.42), (.01, 1.25, 1.80), "vert", "xXyYZ", (120, 0, 10), 3)
            for s in (-1, 1): R = FICHE["f_fruits"]; F.quad("mag_fiche", [(s * .013, -1.2 * s, 1.45), (s * .013, 1.2 * s, 1.45), (s * .013, 1.2 * s, 1.72), (s * .013, -1.2 * s, 1.72)], R, (110, 0, 0))
            dur((-.80, -1.42, 0), (.80, 1.42, .85))
    # ---- bakery, in the north west corner ----
    with F(-11.0, 5.5, 0):
        F.boite((0, 0, 0), (4.0, .80, .10), "noir", "xXyY", (180, 0, 60)); F.boite((-.02, -.02, .10), (4.02, .82, .55), "bois", "xXyY", (140, 0, 30), 1.6); F.boite((-.04, -.04, .55), (4.04, .84, .60), "contreplaque", "xXyYZ", (110, 0, 20), 1.6)
        for z in (.92,): F.quad("Vitrage glass", [(.02, .12, z), (3.98, .12, z), (3.98, .62, z), (.02, .62, z)], (0, 0, 1, 1), (10, 0, 0))
        F.quad("Vitrage glass", [(.02, .0, .60), (3.98, .0, .60), (3.98, .10, 1.28), (.02, .10, 1.28)], (0, 0, 1, 1), (10, 0, 0)); F.boite((0, .06, 1.28), (4.0, .80, 1.31), "inox", "xXyYZz", (60, 220, 10), 2)
        for x in (0, 1.99, 3.98):
            F.quad("Vitrage glass", [(x + .01, .06, .60), (x + .01, .78, .60), (x + .01, .78, 1.28), (x + .01, .10, 1.28)], (0, 0, 1, 1), (10, 0, 0)); [F.boite((x, y, .60), (x + .02, y + .02, 1.28), "inox", "xXyY", (60, 220, 10), 2) for y in (.09, .76)]
        for i in range(9):
            for j in (0, 1):
                if r.random() < .86:
                    with F(.24 + i * .205, .26 + j * .26, .612, U(70, 110)): F.modele("croissant", e=.95, c=(150, 0, 0))
            if i < 4:
                with F(2.25 + i * .45, .42, .612, U(-9, 9)): F.modele("hamburger_buns", e=.95, c=(150, 0, 0))
        for i, n in enumerate(("strawberry_chocolate_cake", "carrot_cake")):
            with F(.55 + i * 1.7, .36, .925): F.modele(n, c=(90, 0, 0)); F.tour([(.15, -.004), (.15, .004)], "blanc", 14, (60, 0, 0), lid="blanc")
        for i in range(6): baguette(3.3 + U(-.02, .02), .20 + i * .075, .965, U(-4, 4), .62)
        for i in range(3): F.boite((.06 + i * 1.32, .22, .601), (1.28 + i * 1.32 if i < 2 else 3.94, .74, .610), "paille", "Z", (200, 0, 10), 1.)
        dur((-.04, -.04, 0), (4.04, .84, 1.31))
        with F(2.9, .55, 1.31, 10): F.boite((-.2, -.16, 0), (.2, .16, .09), "blanc", "xXyYZ", (80, 0, 5)); F.boite((-.17, -.13, .09), (.17, .13, .10), "inox", "xXyYZ", (50, 220, 0)); F.tube([(-.15, .16, .05), (-.15, .16, .34)], .012, "blanc", 5); F.boite((-.24, .14, .30), (.0, .17, .42), "noir", "xXyYZ", (70, 0, 0))
    with F(-11.6, 9.44, 0):                                  # shelves of bread behind
        F.boite((0, -.40, 0), (4.6, 0, .55), "bois", "yXZ", (150, 0, 30), 1.6); F.boite((0, -.03, .55), (4.6, 0, 2.15), "contreplaque", "y", (150, 0, 20), 1.6)
        for z in (.95, 1.35, 1.75, 2.15): F.boite((0, -.36, z - .025), (4.6, 0, z), "bois", "yXZz", (150, 0, 20), 1.6)
        for x in (0, 1.15, 2.3, 3.45, 4.57): F.boite((x, -.36, .55), (x + .03, 0, 2.15), "bois", "xXy", (150, 0, 20), 1.6)
        for z in (.56, .96, 1.36, 1.76):
            for b in range(4):
                if r.random() < .22: continue
                x = .10 + b * 1.15
                if z in (.56, 1.36):
                    with F(x + .48, -.19, z): F.modele("wicker_basket_01", e=1.35 if False else 1.2, c=(200, 0, 20))
                    for i in range(6): baguette(x + .26 + i * .085, -.17, z + .24, 90 + U(-8, 8), .50, .034, -28 + U(-6, 6))
                else:
                    for i in range(4):
                        if r.random() < .85: baguette(x + .13 + i * .25, -.18, z + .06, 90 + U(-10, 10), U(.22, .30), U(.085, .10))
        dur((0, -.40, 0), (4.6, 0, 2.15))
    R = FICHE["f_pain"]; F.quad("mag_fiche", [(-11.4, 9.485, 2.35), (-7.0, 9.485, 2.35), (-7.0, 9.485, 2.85), (-11.4, 9.485, 2.85)], R, (110, 0, 0))
    with F(-11.68, 7.6, 0, 90):                              # the oven
        F.boite((-.55, -.80, .10), (.55, 0, 1.9), "inox", "xXyYZ", (70, 220, 25), 2, ch=.02); F.boite((-.5, -.78, 0), (.5, 0, .1), "noir", "xXyY", (180, 0, 60))
        for z in (.55, 1.15): F.boite((-.45, -.835, z - .24), (.45, -.80, z + .24), "noir", "xXyYZz", (25, 0, 10)); F.tube([(-.38, -.87, z + .2), (.38, -.87, z + .2)], .012, "inox", 6, (50, 230, 0))
        F.boite((-.5, -.81, 1.5), (.5, -.80, 1.75), "anthracite", "y", (100, 0, 10)); dur((-.55, -.85, 0), (.55, 0, 1.9))
    with F(-7.35, 6.35, 0): F.boite((0, 0, .02), (.03, .5, 0.95), "ardoise", "", ()); F.quad("mag_fiche", [(.42, -.92, .02), (1.02, -.92, .02), (1.02, -.72, .92), (.42, -.72, .92)], FICHE["ardoise"], (200, 0, 20)); F.quad("mag_fiche", [(1.02, -.52, .02), (.42, -.52, .02), (.42, -.72, .92), (1.02, -.72, .92)], F.coupe(FICHE["bois"], .6, .9, 1), (200, 0, 20)); dur((.42, -.94, 0), (1.02, -.5, .92))
    # ---- checkouts, trolleys, baskets ----
    for i, x in enumerate((-2.9, .3, 3.5, 6.4)): caisse(x, i + 1, i in (0, 1, 3))
    for k in range(8): chariot(-11.05 + U(-.01, .01), -15.0 + .3 + k * .26, 90 + U(-.6, .6))
    dur((-11.4, -15.3, 0), (-10.7, -11.9, 1.0)); F.tube([(-10.6, -15.4, .0), (-10.6, -15.4, .5), (-10.6, -11.9, .5), (-10.6, -11.9, 0)], .022, "gris", 8, (60, 220, 20))
    chariot(-2.6, -8.9, 28, plein=6); chariot(4.9, -1.9, 100, plein=0); chariot(9.6, -11.9, -30, 90, .28); chariot(-9.8, 1.2, 200, plein=5)
    for x, y in ((-2.6, -8.9), (4.9, -1.9), (-9.8, 1.2)): dur((x - .42, y - .36, 0), (x + .42, y + .36, .95))
    dur((9.2, -12.3, 0), (10.0, -11.5, .5))
    for k in range(6): panier(-5.45 + U(-.006, .006), -14.9, .02 + k * .055, 90 + U(-2, 2), k == 5)
    panier(-3.0, -5.6, 0, 40); dur((-5.65, -15.1, 0), (-5.25, -14.7, .5))
    # promotions in the open floor
    pile(-5.9, -10.4, 5, 2); pile(8.9, -9.3, 88, 3)
    with F(-5.9, -10.4, .137 + .762, 5): [objet("d_mag_eau", -.5 + i * .09, -.3 + j * .09, 0) for i in range(7) for j in range(5) if r.random() < .85]
    palette(-1.0, 6.4, 0); dur((-1.6, 6.0, 0), (-.4, 6.8, 1.0))
    with F(-1.0, 6.4, .137):                                 # a pyramid of tins, half fallen
        for t in range(6):
            for i in range(12 - t):
                for j in range(7 - t):
                    if (0 < i < 11 - t and 0 < j < 6 - t and t < 5) or (j == 6 - t and i % 2 and t < 5 and False) or (t > 2 and i > 6 and r.random() < .75): continue
                    objet("d_mag_" + ("tomates" if t % 2 else "pois"), -.48 + (i + t / 2) * .0775, -.28 + (j + t / 2) * .0775, t * .1105, U(-30, 30))
    for k in range(12): couche(r.choice(["tomates", "pois"]), -.2 + r.gauss(0, .55), 5.6 + r.gauss(0, .3), 0, U(0, 360))
    with F(1.7, 6.9, 0, 200): F.modele("WetFloorSign_01", c=(90, 0, 10))
    # goods on the floor, here and there
    for x, y, n, L_ in ((-2.8, -4.6, 12, ["tomates", "soupe_t", "sauce_t", "pois", "thon"]), (-2.6, 1.9, 7, ["haricots", "mais", "confit_f"]), (.8, -3.4, 13, ["cereales", "farf", "riz", "spag", "farine", "cereales_c"]), (.7, 2.6, 8, ["flocons", "sucre", "spag"]), (7.6, -2.0, 9, ["lessive", "papier", "javel", "vaisselle"]), (10.4, -1.2, 10, ["chips", "chips_o", "biscuits", "choco"]), (-7.0, -4.7, 5, ["eau"]), (4.4, -6.2, 6, ["canette", "canette_g", "jus_p"]), (.4, 7.9, 8, ["yaourt", "lait", "beurre", "jus_g"]), (8.6, -13.6, 5, ["chips", "canette"])):
        for k in range(n): couche(r.choice(L_), x + r.gauss(0, .42), y + r.gauss(0, .55), 0, U(0, 360))
    for x, y, q, n in ((-9.4, -4.8, "food_apple_01", 9), (-9.3, -8.9, "lemon", 6), (-6.6, -2.6, "yellow_onion", 6)):
        for k in range(n):
            with F(x + r.gauss(0, .35), y + r.gauss(0, .4), .035, U(0, 360), U(0, 360)): F.modele(q, centre=True, c=(100, 0, 20))
    # marks
    m = F.marque
    for x, y, a, w in ((-2.8, -5, 90, 4.2), (-2.7, .4, 90, 4.2), (.8, -2, 90, 4.2), (4.4, -4.4, 90, 4), (-7.5, -12.4, 80, 4.4), (-6.2, -9.4, 60, 4.4), (1.5, 7.4, 4, 4.4), (-4, -14.6, 2, 4.6), (4.5, -14.8, 178, 4.6), (9.9, -4, 90, 4), (-9.6, -10.8, 40, 4), (8.2, 7.4, 85, 4), (-7, 2.6, 20, 4.4)): m("roues", x, y, w, None, a)
    for x, y, a in ((-7.6, -14.6, 90), (-7.2, -12.0, 95), (9.2, -14.6, 80), (8.8, -12.6, 100), (-1.6, -9.0, 10), (4.2, 1.2, 90), (7.6, 8.4, 60), (-6.2, 1.2, 40)): m("pas", x, y, 2.2, None, a)
    m("sauce", -2.9, -4.5, .8, None, 30); m("sauce", -2.4, -5.0, .5, None, 200); m("flaque_v", 4.3, 4.0, 1.3, None, 20); m("flaque_l", .3, 7.7, 1.1, None, 70); m("eau", 9.9, 1.7, 2.2, 1.2, 80); m("eau", 1.8, 8.0, 2.6, 1.1, 3); m("verre", -.6, 8.2, 1.2, None, 0); m("verre", 9.1, -14.8, 2.4, 1.6, 0); m("verre", 7.8, -14.0, 1.4, None, 120); m("brule", 9.0, -14.4, 2.6, None, 0); m("platras", 9.2, -13.8, 3.0, None, 10); m("platras", 8.2, -11.4, 1.8, None, 70); m("platras", -2.4, 1.6, 1.6, None, 40); m("platras", 1.3, -8.4, 1.6, None, 0); m("poussiere", -9.6, -13.0, 3.4, None, 80); m("poussiere", 10.6, 7.4, 3.0, None, 90); m("poussiere", 6.2, 7.6, 3.0, None, 0); m("poussiere", -6.4, 4.2, 2.6, None, 30); m("verre", 9.7, 2.4, .9, None, 0)
    for x in (-4.6, -1.0, 2.6, 6.2):                          # dirt at the foot of the shelves
        for y0, L_ in ((ya, 4.8), (yb, 6.0 if x != 2.6 else 4.8)):
            for s in (-1, 1): e = x + s * .43; R = TRACES["salete"]; F.quad("mag_traces", [(e + s * .20, y0 if s > 0 else y0 + L_, .005), (e + s * .20, y0 + L_ if s > 0 else y0, .005), (e, y0 + L_ if s > 0 else y0, .005), (e, y0 if s > 0 else y0 + L_, .005)], (R[0], R[1] + R[3], R[2], -R[3]) if False else R, (220, 0, 0), uv=[(R[0], R[1]), (R[0] + R[2], R[1]), (R[0] + R[2], R[1] + R[3]), (R[0], R[1] + R[3])])
    for (x0, y0), (x1, y1), nx, ny in (((-11.69, YH), (-11.69, Y0), 1, 0), ((11.69, Y0), (11.69, YH), -1, 0), ((11.7, 9.49), (9.1, 9.49), 0, -1), ((-11.7, -15.69), (-8.8, -15.69), 0, 1), ((-6.2, -15.69), (8.1, -15.69), 0, 1)):
        R = TRACES["salete"]; n_ = max(1, round(math.hypot(x1 - x0, y1 - y0) / 4))
        for k in range(n_): a, b = k / n_, (k + 1) / n_; p, q = (x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b); w = [(R[0], R[1] + R[3]), (R[0] + R[2], R[1] + R[3]), (R[0] + R[2], R[1]), (R[0], R[1])]; pts = [(*p, .0), (*q, .0), (*q, .34), (*p, .34)]; F.quad("mag_traces", pts if (np.cross(np.array([q[0] - p[0], q[1] - p[1], 0]), [0, 0, 1.]) @ [nx, ny, 0]) > 0 else pts[::-1], None, (220, 0, 0), uv=w if (np.cross(np.array([q[0] - p[0], q[1] - p[1], 0]), [0, 0, 1.]) @ [nx, ny, 0]) > 0 else w[::-1])
    for x, z, y, s in ((-10.6, 1.4, -15.69, 1), (11.69, 1.9, -11.5, 2), (-11.69, 1.7, 2.6, 3)):
        R = TRACES["impacts"]; F.quad("mag_traces", {1: [(x + .6, y, z), (x - .6, y, z), (x - .6, y, z + 1.2), (x + .6, y, z + 1.2)], 2: [(x, y + .6, z - .4), (x, y - .6, z - .4), (x, y - .6, z + .8), (x, y + .6, z + .8)][::1], 3: [(x, y - .6, z - .4), (x, y + .6, z - .4), (x, y + .6, z + .8), (x, y - .6, z + .8)]}[s] if s != 3 else [(x, y + .6, z - .4), (x, y - .6, z - .4), (x, y - .6, z + .8), (x, y + .6, z + .8)][::-1], R, (220, 0, 0))
    # the breach: bricks, broken plaster, a frame hanging, soot
    for k in range(64):
        x, y = 9.15 + r.gauss(0, .85), -15.5 + abs(r.gauss(0, .62)) - (.9 if r.random() < .34 else 0); e = U(.6, 1.)
        with F(x, y, U(0, .03) + (.06 if r.random() < .3 else 0), U(0, 360), U(-25, 25), U(-18, 18)): F.boite((-.11 * e, -.052, 0), (.11 * e, .052, .062), "brique_c" if False else "orange" if False else "mur_r" if r.random() < .35 else "terre", "xXyYZz", (235, 0, 60), .5)
    for k in range(9):
        with F(9.1 + U(-1.2, 1.2), -14.9 + U(-.6, .9), .01, U(0, 360), U(-12, 12), U(-12, 12)): a_ = U(.10, .24); F.tri("mag_fiche", [(-a_, -a_ * .7, .03), (a_ * .8, -a_, .03), (a_, a_ * .5, .03), (0, a_, .03), (-a_ * .9, a_ * .4, .03)], (0, 0, 1), [(FICHE["mur0"][0] + .03 + .02 * i, FICHE["mur0"][1] + .06 + .008 * i) for i in range(5)], None, (230, 0, 50))
    F.tube([(8.2, -15.86, 2.1), (8.5, -15.7, 1.6), (8.75, -15.35, .9), (8.8, -15.2, .5)], .028, "anthracite", 5, (110, 120, 30)); F.tube([(10.1, -15.86, .5), (9.9, -15.5, .42), (9.5, -15.2, .10)], .028, "anthracite", 5, (110, 120, 30))
    # banners above the checkouts, posters on the ends of the shelves
    for k, x in enumerate((-4.3, -.9, 2.3, 5.4)):
        for s in (0, 1):
            with F(x, -14.5, 2.72, 180 * s): F.quad("mag_fiche", [(-.34, -.004, -.48), (.34, -.004, -.48), (.34, -.004, .48), (-.34, -.004, .48)], FICHE[f"affiche{(k + 1) % 6}"], (200, 0, 5))
        for q in (-.3, .3): F.tube([(x + q, -14.5, 3.2), (x + q, -14.5, H)], .003, "gris", 3)
    for k, x in enumerate((-4.6, -1.0, 2.6, 6.2)):
        for y in (-7.6 + 4.8 + .03, -1.3 + (4.8 if x == 2.6 else 6.0) + .03):
            with F(x, y, .98, 180): F.quad("mag_fiche", [(-.27, -.002, -.38), (.27, -.002, -.38), (.27, -.002, .38), (-.27, -.002, .38)], FICHE[f"affiche{(k * 2 + int(y > 0)) % 6}"], (120, 0, 10))
    # walls: posters, exit, clock of the shop, extinguisher, cameras
    for k, (x, y, a) in enumerate(((-11.69, -11.0, 90), (-11.69, -12.6, 90), (11.69, -10.2, 270), (11.69, 7.0, 270), (-11.69, 3.6, 90))):
        with F(x, y, 1.35, a): F.boite((-.40, -.025, -.02), (.40, .0, 1.10), "anthracite", "xXZz", (100, 80, 5)); F.quad("mag_fiche", [(-.40, -.026, -.02), (.40, -.026, -.02), (.40, -.026, 1.10), (-.40, -.026, 1.10)], FICHE[f"affiche{k}"], (60, 0, 10))
    F.couche = "near"; F.boite((-8.0, -15.60, 2.62), (-7.0, -15.55, 3.07), "vert", "xXyZz", (100, 0, 5)); F.quad("mag_lueur", [(-7.0, -15.545, 2.62), (-8.0, -15.545, 2.62), (-8.0, -15.545, 3.07), (-7.0, -15.545, 3.07)], FICHE["sortie"], (85, 0, 0)); F.quad("mag_lueur", [(7.8, 9.48, 2.5), (8.6, 9.48, 2.5), (8.6, 9.48, 2.86), (7.8, 9.48, 2.86)], FICHE["sortie"], (85, 0, 0)); F.couche = "meuble"
    for x, y, a in ((-11.62, 4.6, 90), (10.0, 9.42, 0)):
        with F(x, y, .55, a): F.tour([(.0, .0), (.07, .0), (.075, .02), None, (.075, .40), (.055, .47), (.025, .50)], "rouge", 12, (50, 0, 10), o=(0, -.09, 0)); F.tour([(.03, .50), (.03, .56)], "noir", 8, (90, 0, 5), o=(0, -.09, 0), lid="noir"); F.tube([(.03, -.09, .53), (.11, -.12, .45), (.10, -.12, .18)], .011, "noir", 5, (140, 0, 5)); F.quad("mag_fiche", [(-.10, .02 - .02, .75), (.10, 0, .75), (.10, 0, .95), (-.10, 0, .95)], F.coupe(FICHE["rouge"], .1, .1, 1), (90, 0, 0))
    for x, y, a in ((-11.6, -15.5, 45), (11.6, 9.3, 225), (-5.0, 9.3, 180)):
        with F(x, y, 2.9, a + 180): F.modele("security_camera_02", e=.8, c=(90, 0, 5))
def reserve():
    for i, x in enumerate((-10.3, -7.7, -5.1)):              # racks along the north wall
        with F(x, 15.65, 0):
            for q in (-1.25, 1.25):
                for y in (-.9, -.04): F.boite((q - .035, y - .035, 0), (q + .035, y + .035, 2.75), "bleu", "xXyYZ", (120, 40, 40), 2)
                F.tube([(q, -.9, .3), (q, -.04, 1.1), (q, -.9, 1.9), (q, -.04, 2.6)], .012, "bleu", 4)
            for z in (.18, 1.05, 1.92):
                for y in (-.9, -.05): F.boite((-1.22, y - .025, z - .10), (1.22, y + .025, z), "orange", "xXyYZz", (120, 40, 40), 2)
                F.boite((-1.22, -.88, z), (1.22, -.07, z + .02), "bois", "yZz", (200, 0, 40), 1.6); c = -1.15
                while c < .75:
                    w, d, h = r.choice([(.6, .4, .38), (.45, .4, .30), (.6, .4, .30), (.4, .3, .25)])
                    if r.random() < .8:
                        for t in range(r.choice([1, 1, 2]) if h < .35 else 1): carton(c + w / 2, -.62 + U(-.03, .03), z + .02 + t * h, U(-4, 4), w, d, h)
                    if r.random() < .5: carton(c + w / 2, -.25, z + .02, U(-3, 3), w, .34, h)
                    c += w + U(.02, .12)
            dur((-1.29, -.95, 0), (1.29, 0, 2.7))
    for x, y, a, n in ((-1.6, 14.9, 0, 3), (-3.1, 11.0, 90, 2), (6.6, 14.8, 3, 3), (10.6, 14.6, 92, 2), (10.7, 12.4, 88, 3)): pile(x, y, a, n)
    palette(-.4, 10.3, 0, 0); palette(-.4, 10.3, 2, .137); palette(-.42, 10.28, -2, .274); dur((-1.05, 9.85, 0), (.25, 10.75, .41))
    with F(5.6, 10.6, 0, 20): F.modele("hand_truck", c=(120, 60, 30)); dur((-.3, -.3, 0), (.3, .3, 1.2))
    for k, (x, y, a) in enumerate(((1.0, 10.2, 12), (1.25, 10.25, -30), (4.4, 10.15, 5), (-6.6, 10.6, 60), (-7.3, 11.0, 15))): carton(x, y, .0, a, .5, .38, .34); dur((x - .28, y - .25, 0), (x + .28, y + .25, .34))
    with F(-11.68, 10.7, 0, 90): F.boite((-.35, -.18, 1.1), (.35, 0, 1.95), {"y": "=tableau", "*": "gris"}, "xXyZz", (110, 40, 20)); F.tube([(.2, -.06, 1.95), (.2, -.06, H)], .02, "gris", 6); F.tube([(.1, -.06, 1.95), (.1, -.06, H)], .02, "gris", 6); F.quad("mag_fiche", [(.42, -.004, 1.35), (.92, -.004, 1.35), (.92, -.004, 1.70), (.42, -.004, 1.70)], FICHE["danger"], (110, 0, 10))
    with F(10.2, 10.35, 0):                                  # a desk in the corner
        F.boite((-.7, -.35, .72), (.7, .35, .75), "contreplaque", "xXyYZ", (110, 0, 20), 1.6); [F.boite((q - .02, -.33, 0), (q + .02, .33, .72), "anthracite", "xXyY", (110, 80, 20), 2) for q in (-.65, .65)]; F.boite((-.2, .05, .75), (.2, .09, 1.05), "noir", "xXyYZ", (60, 0, 10)); F.boite((-.55, -.1, .75), (-.33, .2, .80), "blanc", "xXyYZ", (200, 0, 10)); F.boite((.32, -.2, .75), (.5, .05, .78), "rouge", "xXyYZ", (150, 0, 10)); dur((-.7, -.35, 0), (.7, .35, .78))
    with F(PASS[0] + .02, 9.6, 0):                           # strips of clear plastic pushed aside
        for k in range(4): F.quad("Vitrage glass", [(k * .10, .0 + (k % 2) * .02, .06), (k * .10 + .14, .0 + (k % 2) * .02, .06), (k * .10 + .14, 0, 2.33), (k * .10, 0, 2.33)], (0, 0, 1, 1), (10, 0, 0))
    m = F.marque; m("roues", 3.2, 12.8, 4.4, None, 90); m("roues", 7.0, 11.6, 4.4, None, 30); m("eau", -8.5, 12.4, 2.6, None, 0); m("poussiere", .5, 13, 4, None, 0); m("poussiere", -9.4, 11.2, 3, None, 90); m("pas", 3.0, 14.6, 2.2, None, 90); m("pas", 8.2, 10.6, 2.2, None, 100); m("platras", -4.8, 12.6, 2, None, 0)
def feuille(sx):
    """One leaf of the sliding doors, 1.24 m wide, hung at its outer edge."""
    G = Forme(3); G.couche = "near"; w, h = 1.27, 2.30; x0, x1 = (0, w) if sx > 0 else (-w, 0); c = (60, 200, 10)
    for lo, hi in (((x0, -.022, 0), (x1, .022, .12)), ((x0, -.022, h - .08), (x1, .022, h)), ((x0, -.022, 0), (x0 + .06, .022, h)), ((x1 - .06, -.022, 0), (x1, .022, h)), ((x0, -.022, 1.0), (x1, .022, 1.05))): G.boite(lo, hi, "gris", "xXyYZz", c, 3)
    for z0, z1 in ((.12, 1.0), (1.05, h - .08)): G.quad("Vitrage glass", [(x0 + .06, 0, z0), (x1 - .06, 0, z0), (x1 - .06, 0, z1), (x0 + .06, 0, z1)], (0, 0, 1, 1), (10, 0, 0))
    q = (x0 + x1) / 2
    for s in (-1, 1): p = [(q - .18 * s, .004 * s, 1.2), (q + .18 * s, .004 * s, 1.2), (q + .18 * s, .004 * s, 1.62), (q - .18 * s, .004 * s, 1.62)]; p = p if s < 0 else p; G.quad("mag_fiche", [(a if s < 0 else a, b, c_) for a, b, c_ in ([(q - .18, -.004, 1.2), (q + .18, -.004, 1.2), (q + .18, -.004, 1.62), (q - .18, -.004, 1.62)] if s < 0 else [(q + .18, .004, 1.2), (q - .18, .004, 1.2), (q - .18, .004, 1.62), (q + .18, .004, 1.62)])], FICHE["horaires" if sx > 0 else "affiche5"], (120, 0, 10))
    return G
def service():
    G = Forme(4); G.couche = "near"; w, h = 1.10, 2.14; G.boite((0, -.025, 0), (w, .025, h), "gris", "xXyYZ", (120, 90, 50), 3); [G.boite((.08, s * .027 - .002, .1), (w - .08, s * .027 + .002, .95), "gris", "xXyYZ", (120, 90, 60), 3) for s in (-1, 1)]; G.boite((.08, -.030, 1.05), (w - .08, .030, 1.12), "inox", "xXyYZz", (60, 220, 20), 2); G.quad("mag_fiche", [(.32, -.027, 1.35), (.78, -.027, 1.35), (.78, -.027, 1.67), (.32, -.027, 1.67)], FICHE["danger"], (120, 0, 20)); return G
def tout():
    with F(0, 0, S0): batiment(); plafond(); hall(); reserve()
if __name__ == "__main__":
    import sortie; tout(); D0 = lambda t, x, y, a, w, h, sens, d, v, o, **k: dict(x=x, y=y, z=S0 + .004, a=a, w=w, h=h, s=sens, o=o, m="porte_supermarche_" + t, t="metal", d=d, v=v, marches=0., av=0., **k); m = (PORTE[0] + PORTE[1]) / 2
    B = [D0("coulisse_g", PORTE[0] + .06, -15.79, 0, 1.24, 2.30, 1, [m, -15.85], "s", 0, gl=-1.18, auto=1), D0("coulisse_d", PORTE[1] - .06, -15.79, 0, 1.24, 2.30, -1, [m, -15.85], "s", 0, gl=1.18, auto=1), D0("service", -11.86, SERV[0] + .0, 90, 1.10, 2.14, 1, [-11.86, (SERV[0] + SERV[1]) / 2], "w", 100)]
    blocs = [[x - .46, y0, x + .46, y0 + n * 1.2, 1.84] for x in (-4.6, -1.0, 2.6, 6.2) for y0, n in ((-7.6, 4), (-1.3, 4 if x == 2.6 else 5))] + [[-4.7, 8.7, 6.1, 9.5, 2.22], [8.47, -7.4, 9.43, -3.3, .87], [8.47, -.9, 9.43, 3.2, .87], [-11.0, 5.5, -7.0, 6.3, 1.3]]
    L = dict(LX=LX, LY=LY, ETAT=ETAT, H=H + S0, blocs=blocs, frigos=[[-4.7 + .9 * k + .45, 8.68 + .09, 1.05 + S0, .8, 1.7, 9] for k in range(12) if k not in (4, 5)], sols=[[X0, Y0, X1, YH, S0], [X0, YS, X1, Y1, S0]], portes=[[m, -16.0, "s"], [9.15, -16.0, "s"], [3.2, 16.0, "n"], [-12.0, 12.55, "w"]], lamps=[[x, y, H + S0 - .1] for i, x in enumerate(LX) for j, y in enumerate(LY) if (i + j) % 3 == 0 and ETAT[(i, j)]], plus=dict(battants=B, pied=[-12, -16, 12, 16], taille=[-12.1, -18.7, -.6, 12.1, 17., 5.05]))
    sortie.ecrit("supermarche", F, S0, PLACES, L, [("coulisse_g", feuille(1)), ("coulisse_d", feuille(-1)), ("service", service())], sys.argv[1:])
