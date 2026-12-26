"""Two petrol stations of our own: « Corvanne », of today, and « Huiles Granval », closed for a long time. The road is to the south."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from batir import *
ALIM = [["eau", "eau_p", "soda_c", "soda_o", "soda_k"], ["chips", "chips_o", "biscuits"], ["cereales", "cereales_c", "gouter"], ["cafe", "the", "choco", "riz", "sucre"]]; ALIM2 = [["lessive", "papier", "javel"], ["tomates", "haricots", "huile"], ["spag", "farine", "riz", "confit_f"], ["choco", "choco_l", "biscuits"]]
def pistolet(b, M, t=NOIR):
    """A nozzle: grip, trigger guard, spout."""
    with b(M): b.box(-.016, .016, -.02, .02, -.02, .14, "dec_lisse", .012, t=t); b(T(0, 0, .13), Rx(-52)).__enter__(); b.box(-.018, .018, -.022, .022, -.02, .13, "dec_lisse", .012, t=t); b.tube([(0, 0, .12), (0, 0, .20), (0, -.03, .32)], (.013, .011, .010), "dec_lisse", 8, t=ACIER); b.__exit__(); b.tube(cintre([(0, -.02, -.01), (0, -.075, .02), (0, -.07, .12), (0, -.02, .14)], .02), .005, "dec_lisse", 5, t=t)
def pompe(b, M, pendu=False):
    """A pump of today: two faces, three hoses on each side."""
    with b(M):
        b.box(-.52, .52, -.29, .29, 0, .10, "dec_peint", .01, t=GRISF, us=.4, sa=.6); b.box(-.50, .50, -.27, .27, .10, 1.62, "dec_peint", .03, t=BLANC, us=.16, sa=.4); b.box(-.52, .52, -.29, .29, 1.60, 1.86, "dec_peint", .04, t=ORANGE, us=.16, sa=.4); b.box(-.505, .505, -.275, .275, .10, .42, "dec_peint", .01, t=GRISF, us=.35, sa=.6)
        for s in (0, 180):
            with b(Rz(s)):
                image(b, "cor_pompe", .62, 1.00, T(-.14, -.274, 1.07), us=.06, sa=.3); image(b, "cor_logo", .15, None, T(.0, -.294, 1.73), us=.05) if False else None; b.quad("Vitrage glass", (-.44, -.281, 1.22), (.16, -.281, 1.22), (.16, -.281, 1.56), (-.44, -.281, 1.56))
                for i, c in enumerate((ORANGE, HERBE, JAUNE)):
                    x = .235 + i * .095; b.box(x - .038, x + .038, -.31, -.265, .78, 1.10, "dec_lisse", .008, t=NOIR); ici = not (pendu and s == 0 and i == 0)
                    if ici: pistolet(b, T(x, -.335, .84), (NOIR, HERBE, JAUNE)[i] if i else ORANGE)
                    if not b.loin and ici: b.tube(cintre([(x, -.335, .82), (x + .01, -.36, .40), (x + .03 + i * .02, -.40, .20), (x + .07 + i * .03, -.36, .45), (.56 + i * .012, -.12, 1.30 - i * .06), (.53, -.06, 1.70)], .16, 6), .012, "dec_lisse", 7, t=NOIR, us=.2, sa=.4)
                    elif not ici: b.tube(cintre([(.53, -.06, 1.70), (.60, -.14, 1.2), (.66, -.55, .30), (.55, -.95, .03), (.05, -1.25, .03), (-.5, -1.05, .03), (-.62, -1.45, .03)], .22, 6), .012, "dec_lisse", 7, t=NOIR, us=.2); pistolet(b, T(-.62, -1.46, .05) @ Rz(20) @ Rx(80), ORANGE)
        b.bloc(-.52, .52, -.29, .29, 0, 1.86)
def ilot(b, M, L, pend=False):
    with b(M):
        P = rond(-L / 2, -.62, L / 2, .62, .60, 6); b(Rx(90) @ T(0, 0, 0)).__enter__(); b.__exit__(); b(T(0, 0, .22), Rx(-90)).__enter__(); b.prisme([(x, y) for x, y in P], .5, "kit_pierre_seuil", .02, us=.35, sa=.4); b.__exit__(); b.bloc(-L / 2 + .15, L / 2 - .15, -.62, .62, -.2, .22)
        q = PA["bandes_j"]
        for e in (-1, 1): pompe(b, T(e * L * .27, 0, .22) @ Rz(0 if e > 0 else 180), pend and e > 0)
        for e in (-1, 1): b.tube(cintre([(e * (L / 2 - .22), -.42, .1), (e * (L / 2 - .22), -.42, 1.0), (e * (L / 2 - .22), .42, 1.0), (e * (L / 2 - .22), .42, .1)], .16), .045, "dec_peint", 12, t=JAUNE, us=.45, sa=.5); b.bloc(e * (L / 2 - .22) - .05, e * (L / 2 - .22) + .05, -.45, .45, .2, 1.03)
        poubelle(b, T(.55, .0, .22) @ Rz(90), GRISF, col=True); b(T(-.52, .05, .22)).__enter__(); b.box(-.10, .10, -.13, .13, 0, .55, "dec_peint", .02, t=BLEU, us=.3); b.box(-.08, .08, -.10, .10, .55, .57, "dec_lisse", t=HUILE); b.tube([(.0, .0, .5), (.03, -.02, .82)], .008, "dec_lisse", 5, t=NOIR); b.__exit__()
def colonne(b, x, y, h, t=BLANC): b(T(x, y, 0)).__enter__(); b.box(-.17, .17, -.17, .17, .1, h, "dec_peint", .025, t=t, us=.18, sa=.45); b.box(-.175, .175, -.175, .175, .1, 1.1, "dec_peint", .02, t=ORANGE, us=.4, sa=.5); b.bloc(-.18, .18, -.18, .18, 0, h); b.__exit__()
def bouche(b, x, y, z, c, r=.21): b(T(x, y, z)).__enter__(); b.tour([(r + .07, 0), (r + .07, .006), (r + .02, .010), (r, .010), (r, .004), (0, .006)], "dec_peint", 22, t=GRISF, us=.5, sa=.4); b.tour([(r + .055, .0095), (r + .025, .0125)], "dec_peint", 22, t=c, us=.35) if False else b.tour([(r - .02, .008), (r - .06, .008)][::-1], "dec_peint", 22, t=c, us=.4); b.__exit__()
def corvanne(b):
    r = b.r; Z = .12; X0, X1, Y0, Y1 = -11, 11, -9.6, 9.4; ZP = Z + .10; h0 = 4.65
    taches = [(2.4, -4.2, .8), (-2.0, -4.6, .5), (1.4, -.6, .6), (-2.8, -.3, .5), (3.0, -8.3, .5), (8.6, 4.4, .7), (-1.0, -7.9, .4), (5.4, -3.0, .35)]
    huile = lambda x, y: sum(.85 * math.exp(-((x - a) ** 2 + (y - c) ** 2) / q ** 2) for a, c, q in taches)
    dalle(b, X0, X1, Y0, Y1, Z, "dec_bitume", huile, .5, us=.03, sa=.35)
    for i in range(6): x = -6.6 + i * 2.2; [dalle(b, x + .012, x + 2.188, y + .012, y + 2.188, Z + .012, "kit_pierre_seuil", None, 1.1, us=.25, sa=.4, col=False) for y in (-8.9, -6.7, -4.5, -2.3)] if False else None
    b.poly("dec_dalle", [(-6.7, -8.7, Z + .010), (6.7, -8.7, Z + .010), (6.7, .2, Z + .010), (-6.7, .2, Z + .010)], (0, 0, 1), us=.35, sa=.3) if b.loin else dalle(b, -6.7, 6.7, -8.7, .2, Z + .010, "dec_dalle", lambda x, y: huile(x, y) * .9, .5, us=.12, sa=.35, col=False)
    # gutter with its grate round the concrete
    for x0, x1, y0, y1 in ((-6.95, 6.95, -8.95, -8.72), (-6.95, 6.95, .22, .45), (-6.95, -6.72, -8.72, .22), (6.72, 6.95, -8.72, .22)): b.box(x0, x1, y0, y1, Z - .02, Z + .014, "dec_lisse", 0, "Z", t=NOIR); n = int(max(x1 - x0, y1 - y0) / .09); [b.box(*((x0 + i * .09, x0 + i * .09 + .05, y0, y1) if x1 - x0 > y1 - y0 else (x0, x1, y0 + i * .09, y0 + i * .09 + .05)), Z + .012, Z + .018, "dec_lisse", 0, "Z", t=ACIERM, us=.6) for i in range(n)] if not b.loin else None
    for x0, x1, y0, y1 in ((X0 - .14, X0, Y0, Y1), (X1, X1 + .14, Y0, Y1), (X0 - .14, X1 + .14, Y1, Y1 + .14)): L = max(x1 - x0, y1 - y0); n = round(L); [b.box(*((x0 + i * L / n + .004, x0 + (i + 1) * L / n - .004, y0, y1) if x1 - x0 > y1 - y0 else (x0, x1, y0 + i * L / n + .004, y0 + (i + 1) * L / n - .004)), -1.2, Z + .13, "kit_pierre_seuil", .012, us=.35, sa=.3) for i in range(n)]
    b.poly("dec_bitume", [(X0, Y0, Z), (X0, Y0 - 1.6, -.25), (X1, Y0 - 1.6, -.25), (X1, Y0, Z)], None, us=.03, sa=.6); b.bute([(X0, Y0, Z), (X0, Y0 - 1.6, -.25), (X1, Y0 - 1.6, -.25), (X1, Y0, Z)]); b.bloc(X0 - .14, X1 + .14, Y0, Y1 + .14, -1.2, Z, "xXY"); [b.bloc(*q, -1.2, Z + .13) for q in ((X0 - .14, X0, Y0, Y1), (X1, X1 + .14, Y0, Y1), (X0 - .14, X1 + .14, Y1, Y1 + .14))]
    # road markings: bays, arrows
    def ligne(x0, y0, x1, y1, w=.12): d_ = np.array((x1 - x0, y1 - y0)); d_ = d_ / np.linalg.norm(d_); n_ = np.array((-d_[1], d_[0])) * w / 2; b.poly("dec_souple", [(x0 + n_[0], y0 + n_[1], Z + .006), (x0 - n_[0], y0 - n_[1], Z + .006), (x1 - n_[0], y1 - n_[1], Z + .006), (x1 + n_[0], y1 + n_[1], Z + .006)], (0, 0, 1), t=BLANC, us=.62, sa=.5)
    for x in (7.2, 9.6): ligne(x, 5.0, x, 9.2)
    for x in (-8.9, 8.9): ligne(x, -8.4, x, -6.2, .14); b.poly("dec_souple", [(x - .28, -6.3, Z + .006), (x + .28, -6.3, Z + .006), (x, -5.4, Z + .006)], (0, 0, 1), t=BLANC, us=.6, sa=.5)
    ligne(-6.2, -4.4, 6.2, -4.4, .10)
    # islands, canopy
    ilot(b, T(0, -2.1, Z), 5.6, False); ilot(b, T(0, -6.7, Z), 5.6, True); [colonne(b, 0, y, h0) for y in (-2.1, -6.7)]
    cx, cy0, cy1 = 6.6, -8.9, .35; b.box(-cx, cx, cy0, cy1, h0, h0 + .10, "dec_peint", 0, "z", t=BLANC, us=.22, sa=.5); b.box(-cx + .1, cx - .1, cy0 + .1, cy1 - .1, h0 + .10, h0 + .72, "dec_zinc", 0, "Z", us=.4, sa=.7)
    for i in range(1, 11): x = -cx + 2 * cx * i / 11; b.box(x - .008, x + .008, cy0, cy1, h0 - .006, h0, "dec_lisse", 0, "z", t=GRISC) if not b.loin else None
    q, u = PA["cor_bande"], PA["cor_fronton"]
    for M, L in ((T(0, cy0, 0), cx), (T(0, cy1, 0) @ Rz(180), cx), (T(-cx, (cy0 + cy1) / 2, 0) @ Rz(-90), (cy1 - cy0) / 2), (T(cx, (cy0 + cy1) / 2, 0) @ Rz(90), (cy1 - cy0) / 2)):
        with b(M):
            z0, z1 = h0 - .05, h0 + .80; w = 7.4 if L > 5 else 0; b.box(-L, L, 0, .10, z0, z1, "dec_peint", 0, "YzZ", t=ORANGE, us=.2, sa=.6)
            if w: b.poly("dec_panneaux", [(-w / 2, 0, z0), (w / 2, 0, z0), (w / 2, 0, z1), (-w / 2, 0, z1)], (0, -1, 0), [(u[0], u[3]), (u[2], u[3]), (u[2], u[1]), (u[0], u[1])], us=.10, sa=.45)
            for xa, xb in ((-L, -w / 2), (w / 2, L)) if w else ((-L, L),): b.poly("dec_panneaux", [(xa, 0, z0), (xb, 0, z0), (xb, 0, z1), (xa, 0, z1)], (0, -1, 0), [(q[0] + .002, q[3]), (q[2] - .002, q[3]), (q[2] - .002, q[1]), (q[0] + .002, q[1])], us=.10, sa=.5)
    b.bloc(-cx, cx, cy0, cy1, h0 - .05, h0 + .72)
    for x in (-4.6, -1.7, 1.7, 4.6):
        for y in (-1.0, -4.4, -7.8): b(T(x, y, h0)).__enter__(); b.box(-.34, .34, -.34, .34, -.03, 0, "dec_lisse", .008, t=GALVA); b.box(-.28, .28, -.28, .28, -.038, -.028, "dec_lampe", 0, "z", t=LAIT); b.__exit__(); b.lamps.append((x, y, h0 - .2)) if y == -4.4 else None
    # the shop: glass front, parapet with the name, two other doors
    sx0, sx1, sy0, sy1, hs = -7.8, 5.8, 2.9, 8.9, 3.15; w, p = sx1 - sx0, sy1 - sy0; b.box(sx0, sx1, sy0, sy1, -.4, ZP, "kit_pierre_seuil", .0, "xXyY", us=.35); dalle(b, sx0, sx1, sy0, sy1, ZP, "dec_dalle", lambda x, y: .25 * math.exp(-((x + 1) ** 2 + (y - 3.4) ** 2) / 1.2), .8, us=.08, sa=.3)
    M = T(0, sy0, ZP); po = (-1.9, .1); vit = [(-7.4, -5.1), (-4.95, -2.05), (.25, 2.55), (2.7, 5.4)]
    mur(b, M, sx0, sx1, 0, hs, .22, [(*po, 0, 2.35)] + [(a, c, .55, 2.55) for a, c in vit], "dec_peint", "dec_peint", BLANC, CREME, us=.12, bas=("dec_peint", GRISF, .55))
    with b(M):
        for i, (a, c) in enumerate(vit): fenetre(b, a, c, .55, 2.55, .08, GRISF, 2, 1, casse=(1,) if i == 3 else 0)
        for x in (po[0] + .03, po[1] - .03): b.box(x - .03, x + .03, .02, .20, 0, 2.35, "dec_lisse", .006, t=GALVA)
        b.box(po[0], po[1], -.03, .24, 2.30, 2.48, "dec_lisse", .01, t=GALVA); b(T(po[0] - .98, .24)).__enter__(); b.box(0, .98, -.02, .02, .02, .10, "dec_lisse", .004, t=GALVA); b.box(0, .98, -.02, .02, 2.18, 2.28, "dec_lisse", .004, t=GALVA); [b.box(x - .03, x + .03, -.02, .02, .02, 2.28, "dec_lisse", .004, t=GALVA) for x in (.03, .95)]; b.quad("Vitrage glass", (.05, 0, .1), (.93, 0, .1), (.93, 0, 2.2), (.05, 0, 2.2)); b.__exit__()
        image(b, "cor_boutique", 3.3, None, T(-4.1, -.10, hs + .38), us=.08, sa=.4); image(b, "cor_ouvert", .42, None, T(-2.45, .03, 2.05), us=.05); image(b, "fumer", .24, None, T(.42, -.005, 1.9), us=.05) if False else None; image(b, "cor_affiche", .62, None, T(1.4, .055, 1.55), us=.03); image(b, "cor_affiche", .62, None, T(-6.3, .055, 1.55), us=.03)
        b.box(-6.0, -2.2, -.10, -.0, hs + .08, hs + .68, "dec_peint", .01, t=NOIR); b.box(sx0 - .05, sx1 + .05, -.55, .1, hs - .18, hs - .06, "dec_peint", .015, t=ORANGE, us=.2, sa=.6)
    mur(b, T(sx1, 0, ZP) @ Rz(90), sy0, sy1, 0, hs, .22, [(4.2, 5.2, 0, 2.15)], "dec_peint", "dec_peint", BLANC, CREME, us=.16); mur(b, T(sx0, 0, ZP) @ Rz(-90), -sy1, -sy0, 0, hs, .22, [(-6.4, -5.0, 1.15, 2.1)], "dec_peint", "dec_peint", BLANC, CREME, us=.18); mur(b, T(0, sy1, ZP) @ Rz(180), -sx1, -sx0, 0, hs, .22, [(5.3, 6.35, 0, 2.15), (-3.6, -2.2, 1.5, 2.2)], "dec_peint", "dec_peint", BLANC, CREME, us=.2)
    with b(T(sx0, 0, ZP) @ Rz(-90)): fenetre(b, -6.4, -5.0, 1.15, 2.1, .08, GRISF, 2, 1)
    with b(T(0, sy1, ZP) @ Rz(180)): fenetre(b, -3.6, -2.2, 1.5, 2.2, .08, GRISF, 2, 1); [b.box(x - .01, x + .01, .0, .02, 1.5, 2.2, "dec_lisse", 0, t=NOIR, us=.5) for x in np.arange(-3.5, -2.2, .13)]
    for Mx, xa, xb, a in ((T(sx1, 0, ZP) @ Rz(90), 4.2, 5.2, 100), (T(0, sy1, ZP) @ Rz(180), 5.3, 6.35, 96)):       # service doors, open
        with b(Mx): [b.box(x - .035, x + .035, -.01, .24, 0, 2.18, "dec_peint", .008, t=GRISF, us=.35) for x in (xa, xb)]; b.box(xa, xb, -.01, .24, 2.12, 2.20, "dec_peint", .008, t=GRISF); b(T(xa + .02, .02), Rz(-a)).__enter__(); b.box(0, xb - xa - .06, -.02, .02, .01, 2.10, "dec_peint", .006, t=GRISF, us=.4, sa=.5); b.tube([(xb - xa - .18, -.05, 1.0), (xb - xa - .30, -.05, 1.0)], .011, "dec_lisse", 6, t=ACIER); b.bloc(0, xb - xa - .06, -.03, .03, 0, 2.1); b.__exit__()
    b.box(sx0 + .2, sx1 - .2, sy0 + .2, sy1 - .2, ZP + 2.72, ZP + 2.76, "dec_peint", 0, "z", t=BLANC, us=.10, sa=.15); b.box(sx0 + .2, sx1 - .2, sy0 + .2, sy1 - .2, ZP + hs - .3, ZP + hs - .1, "dec_ballast", 0, "Z", us=.3); b.bloc(sx0, sx1, sy0, sy1, ZP + 2.72, ZP + hs - .1)
    for x0, x1, y0, y1 in ((sx0 - .04, sx1 + .04, sy0 - .04, sy0 + .26), (sx0 - .04, sx1 + .04, sy1 - .26, sy1 + .04), (sx0 - .04, sx0 + .26, sy0 + .26, sy1 - .26), (sx1 - .26, sx1 + .04, sy0 + .26, sy1 - .26)): b.box(x0, x1, y0, y1, ZP + hs, ZP + hs + .06, "dec_zinc", .01, us=.3, sa=.6)
    for x, y in ((-5.5, 6.4), (2.6, 6.8)): b.box(x - .6, x + .6, y - .4, y + .4, ZP + hs - .1, ZP + hs + .75, "dec_peint", .03, t=GRISC, us=.35, sa=.6); b(T(x, y, ZP + hs + .75)).__enter__(); b.tour([(.32, 0), (.32, .05), (.05, .06), (0, .06)], "dec_lisse", 18, t=NOIR); b.__exit__(); b.bloc(x - .6, x + .6, y - .4, y + .4, ZP + hs - .1, ZP + hs + .75)
    # ceiling lamps
    for x in (-5.8, -2.8, .2, 3.6): b.box(x - .62, x + .62, 5.3, 5.6, ZP + 2.70, ZP + 2.72, "dec_lampe", 0, "zxXyY", t=LAIT); b.lamps.append((x, 5.4, ZP + 2.5))
    if not b.loin: b.couche = "meuble"
    with b(T(0, 0, ZP)):                                         # inside: the counter to the right of the door, shelves, cold cabinets, coffee; a store behind
        mur(b, T(3.3, 0, 0) @ Rz(90), 5.9, sy1 - .22, 0, 2.72, .10, [(6.6, 7.5, 0, 2.1)], "dec_peint", "dec_peint", CREME, CREME, us=.12); mur(b, T(0, 5.9, 0), 3.3, sx1 - .22, 0, 2.72, .10, [], "dec_peint", "dec_peint", CREME, CREME, us=.12)
        b.box(1.7, 2.3, 3.7, 5.6, 0, .94, "dec_peint", .02, t=ORANGE, us=.22, sa=.4); b.box(1.62, 2.38, 3.62, 5.66, .94, .99, "dec_lisse", .012, t=GRISF, us=.2); b.bloc(1.65, 2.35, 3.65, 5.65, 0, .99); b(T(2.0, 4.5, .99), Rz(-90), E(.62)).__enter__(); b.objet("CashRegister_01") if False else None; b.__exit__(); b.box(1.86, 2.16, 4.3, 4.66, .99, 1.07, "dec_lisse", .012, t=NOIR); b(T(1.98, 4.48, 1.07), Ry(-22)).__enter__(); b.box(-.015, .015, -.17, .17, .02, .28, "dec_lisse", .006, t=NOIR); b.quad("dec_lampe", (-.017, .15, .05), (-.017, -.15, .05), (-.017, -.15, .25), (-.017, .15, .25), t=CIEL); b.__exit__()
        with b(T(1.68, 4.9, 0) @ Rz(-90)): b.box(-.55, .55, -.17, 0, .10, .86, "dec_lisse", .01, t=GRISF) if False else None; [rangee(b, [["choco", "choco_l", "gouter"]][0], -1.0, .6, -.13, z, .12, .9) or b.box(-1.0, .6, -.15, 0, z - .015, z, "dec_lisse", 0, t=GRISC) for z in (.30, .58)]
        gondole(b, T(5.56, 4.35) @ Rz(-90), 2.2, 5, [[["cafe", "the"], ["choco", "choco_l", "biscuits"], ["chips", "chips_o"], ["sucre", "riz", "farine"], ["canette", "canette_g"]]], 2.0, .75)
        gondole(b, T(-2.6, 5.05), 2.9, 4, [ALIM, ALIM2], 1.45, .78); gondole(b, T(-2.6, 7.0), 2.9, 4, [ALIM2, ALIM[1:]], 1.45, .55)
        with b(T(-6.1, 4.0), Rz(8)): presentoir(b)
        for i in range(4):                                       # cold cabinets along the back
            with b(T(-6.7 + i * .94 * 1.0, sy1 - .24, 0)): frigo(b, .92, i, casse=i == 2)
        with b(T(.9, sy1 - .24)): cafe(b)
        gondole(b, T(sx0 + .26, 6.0) @ Rz(90), 2.4, 5, [[["papier", "lessive"], ["javel", "lessive"], ["croq_chien"], ["cereales", "cereales_c"], ["tomates", "haricots"]]], 2.0, .7)
        r2 = b.r
        for _ in range(14): n = r2.choice(("canette", "canette_g", "chips", "choco", "biscuits", "eau")); b(T(r2.uniform(-4.6, 1.2), r2.uniform(3.4, 8.2), .045), Rz(r2.random() * 360), Rx(90)).__enter__(); produit(b, n, 0, 0, 0); b.__exit__()
        with b(T(4.9, 8.0), Rz(180)): b.objet("worn_metal_rack"); b.bloc(-.46, .46, -.3, .3, 0, 1.9)
        for x, y, z, a in ((4.0, 8.2, 0, 10), (4.02, 8.2, .35, 24), (5.1, 6.6, 0, 80)): b(T(x, y, z), Rz(a)).__enter__(); casier(b, (ROUGE, BLEU, VERT)[int(b.r.random() * 3)]); b.bloc(-.26, .26, -.13, .13, 0, .27); b.__exit__()
        with b(T(3.75, 6.35), E(.9)): b.objet("trashbag")
    b.couche = "near"
    # what stands in front: gas bottles in their cage, bags of coal and wood, ice, air and water, totem
    with b(T(4.5, 2.35, Z)): cage_gaz(b)
    poubelle(b, T(-1.98 - .45, 2.45, Z), GRISF); poubelle(b, T(.55, 2.45, Z), GRISF)
    with b(T(-6.3, 2.45, Z)): [b(T(i % 4 * .42 - .6, 0, i // 4 * .30), Rz(90 + r.uniform(-6, 6))).__enter__() or casier(b, (ROUGE, BLEU, VERT)[int(b.r.random() * 3)]) or b.__exit__() for i in range(7)]; b.bloc(-.8, .9, -.26, .26, 0, .55)
    with b(T(9.6, 2.2, Z)): air_eau(b)
    with b(T(-9.7, -8.6, Z)): totem(b)
    for i, c in enumerate((ORANGE, HERBE, JAUNE, BLEU)): bouche(b, 8.1 + (i % 2) * .8, -2.6 - (i // 2) * .8, Z + .001, c)
    b.box(7.3, 9.7, -4.2, -1.8, Z, Z + .010, "kit_pierre_seuil", .0, "Z", us=.4, sa=.4)
    for i in range(3): b.tube(cintre([(-8.6 - i * .22, 8.8, Z), (-8.6 - i * .22, 8.8, 3.3), (-8.6 - i * .22, 8.6, 3.45), (-8.6 - i * .22, 8.5, 3.35)], .10), .035, "dec_peint", 8, t=BLANC, us=.4); b.bloc(-9.2, -8.5, 8.7, 8.9, 0, 3.4) if i == 0 else None
    herbes(b, [(X0 + .1, r.uniform(-8, 9), Z, r.uniform(.4, .9), "herbe") for _ in range(12)] + [(X1 - .1, r.uniform(-8, 9), Z, r.uniform(.4, .9), "herbe") for _ in range(12)] + [(r.uniform(-7.8, 5.8), 9.05, Z, r.uniform(.4, .9), r.choice(("herbe", "ortie", "dock"))) for _ in range(14)])
    # a barrier of sandbags left by soldiers between the shop and the road: cover on the way in
    b.lamps = b.lamps[:12]
def presentoir(b):
    for k, z in enumerate((.35, .75, 1.15)): b.box(-.33, .33, -.22, .22, z - .015, z, "dec_lisse", .003, t=NOIR); rangee(b, [["chips", "chips_o"], ["gouter", "biscuits"], ["chips_o", "chips"]][k], -.31, .31, -.18, z, .3, .8)
    [b.tube([(x, y, 0), (x, y, 1.5)], .010, "dec_lisse", 6, t=NOIR) for x in (-.33, .33) for y in (-.22, .22)]; b.bloc(-.33, .33, -.22, .22, 0, 1.3)
def frigo(b, w, i, casse=False):
    """A cold cabinet with a glass door, its back at y = 0."""
    b.box(-w / 2, w / 2, -.68, 0, 0, 2.05, "dec_peint", 0, "xXYZ", t=BLANC, us=.15); b.box(-w / 2 + .03, w / 2 - .03, -.05, -.04, .2, 1.8, "dec_lisse", 0, "y", t=PBLANC); b.box(-w / 2, w / 2, -.70, -.60, 0, .20, "dec_peint", .01, t=GRISF, us=.3); b.box(-w / 2, w / 2, -.71, -.60, 1.80, 2.05, "dec_lampe" if i % 2 == 0 else "dec_peint", .01, t=CIEL if i % 2 == 0 else BLEU)
    for k in range(4): z = .24 + k * .40; b.box(-w / 2 + .03, w / 2 - .03, -.58, -.05, z - .012, z, "dec_lisse", 0, "yZz", t=GALVA); rangee(b, [["eau", "eau_p"], ["soda_c", "soda_o", "soda_k"], ["canette", "canette_g"], ["lait", "jus_p"]][(k + i) % 4], -w / 2 + .05, w / 2 - .05, -.56, z, .3, .72)
    with b(T(-w / 2, -.70), Rz(-64 if casse else 0)):
        for x in (.03, w - .03): b.box(x - .03, x + .03, -.03, .01, .20, 1.80, "dec_lisse", .006, t=NOIR)
        for z in (.23, 1.77): b.box(.0, w, -.03, .01, z - .03, z + .03, "dec_lisse", .006, t=NOIR)
        b.quad("Vitrage glass", (.05, -.01, .25), (w - .05, -.01, .25), (w - .05, -.01, 1.75), (.05, -.01, 1.75)); b.tube([(w - .06, -.06, .8), (w - .06, -.06, 1.3)], .012, "dec_lisse", 6, t=ACIER)
    b.bloc(-w / 2, w / 2, -.70, 0, 0, 2.05)
def cafe(b):
    b.box(-.9, .9, -.62, 0, 0, .90, "dec_planches", .01, fil=0, us=.15); b.box(-.94, .94, -.66, 0, .90, .94, "dec_lisse", .01, t=GRISF); b.bloc(-.94, .94, -.66, 0, 0, .94); b.box(-.6, .0, -.5, -.05, .94, 1.52, "dec_lisse", .03, t=NOIR); b.box(-.56, -.04, -.505, -.49, 1.30, 1.46, "dec_lampe", 0, t=CIEL); b.box(-.45, -.15, -.54, -.2, .95, .99, "dec_lisse", .004, t=ACIER); [b.tube([(x, -.42, 1.24), (x, -.42, 1.16)], .02, "dec_lisse", 8, t=ACIER) for x in (-.40, -.2)]
    for i in range(9): b(T(.25 + (i % 3) * .10, -.3 - (i // 3) * .10, .94)).__enter__(); b.tour([(.026, 0), (.038, .10 + .05 * (i % 2)), (.036, .10 + .05 * (i % 2)), (0, .02)], "dec_lisse", 8, t=PBLANC); b.__exit__()
def cage_gaz(b):
    """Gas bottles behind bars."""
    w = 1.15
    for x in (-w, 0, w): b.box(x - .02, x + .02, -.30, -.26, 0, 1.55, "dec_peint", .004, t=BLEU, us=.3); b.box(x - .02, x + .02, .26, .30, 0, 1.55, "dec_peint", .004, t=BLEU, us=.3)
    for z in (.05, .80, 1.55): b.box(-w, w, -.30, .30, z - .02, z, "dec_zinc", .004, us=.35, sa=.5)
    [b.box(x - .006, x + .006, -.295, -.285, .05, 1.53, "dec_lisse", 0, t=BLEU) for x in np.linspace(-w, w, 17)] if not b.loin else None
    for z in (.05, .80):
        for x in np.linspace(-w + .22, w - .22, 6):
            if b.r.random() < .8: b(T(x, 0, z), Rz(b.r.random() * 360), E(1.05)).__enter__(); bouteille(b, (BLEU, ROUGE)[int(b.r.random() * 1.4)]); b.__exit__()
    b.bloc(-w, w, -.3, .3, 0, 1.55)
def air_eau(b):
    b.box(-.8, .8, -.45, .45, -.05, .12, "kit_pierre_seuil", .02, us=.35, col=True); b.box(-.28, .28, -.17, .17, .12, 1.45, "dec_peint", .03, t=BLEU, us=.28, sa=.5, col=True); image(b, "air_eau", .40, None, T(0, -.174, 1.16), us=.08); b(T(0, -.18, .80), Rx(90)).__enter__(); b.tour([(.11, 0), (.11, .03), (0, .035)], "dec_lisse", 18, t=BLANC); b.__exit__(); b.quad("dec_lisse", (-.004, -.218, .79), (.004, -.218, .79), (.05, -.218, .87), (.044, -.218, .876), t=ROUGE)
    for e, c in ((-1, NOIR), (1, HERBE)): b(T(e * .30, 0, .72), Ry(90)).__enter__(); [b.tore(.15 + .008 * k, .011, "dec_lisse", 20, 5, t=c) for k in range(3)]; b.__exit__(); b.tube(cintre([(e * .32, -.12, .60), (e * .36, -.30, .14), (e * .62, -.62, .02), (e * .95, -.75, .02), (e * 1.15, -.35, .02)], .2), .011, "dec_lisse", 6, t=c)
    b.tour([(.05, 1.45), (.05, 1.50), (0, 1.52)], "dec_lisse", 10, t=GRISF)
def totem(b):
    """The price sign by the road, 5.4 m."""
    for x in (-.62, .62): b.box(x - .08, x + .08, -.12, .12, -.6, 5.2, "dec_peint", .02, t=GRISF, us=.3, sa=.6); b.bloc(x - .1, x + .1, -.14, .14, 0, 5.3)
    b.box(-.70, .70, -.15, .15, 1.75, 5.40, "dec_peint", .04, t=NUIT_T, us=.15, sa=.5); b.box(-.72, .72, -.17, .17, 5.36, 5.46, "dec_peint", .02, t=ORANGE)
    for a in (0, 180): b(Rz(a)).__enter__(); image(b, "cor_logo", 1.24, 1.80, T(0, -.154, 4.42), us=.05, sa=.4); image(b, "cor_prix", 1.28, 1.42, T(0, -.154, 2.66), us=.04, sa=.3); b.__exit__()
    b.box(-.95, .95, -.35, .35, -.4, .14, "kit_pierre_seuil", .02, us=.4); b.lamps.append((0, -.8, 3.0))
NUIT_T = GRISF
# ---------- the old one ----------
def vieille_pompe(b, M, penche=0):
    """A pump of long ago: round shoulders, a dial, a glass globe on top, a hose that hangs."""
    with b(M, Rx(penche)):
        P = [(-.27, 0), (.27, 0), (.25, .5), (.24, 1.2), (.20, 1.42), (.10, 1.52), (-.10, 1.52), (-.20, 1.42), (-.24, 1.2), (-.25, .5)]; b(T(0, -.20, 0)).__enter__(); b.prisme(P, .40, "dec_peint", .05, t=ROUGE, us=.62, sa=.6); b.__exit__(); b.box(-.31, .31, -.26, .26, -.1, .08, "kit_pierre_seuil", .02, us=.5)
        for a in (0, 180): b(Rz(a)).__enter__(); image(b, "gra_pompe", .36, .52, T(0, -.204, 1.02), us=.35, sa=.5); b.box(-.20, .20, -.215, -.198, .74, .765, "dec_lisse", .004, t=CHROME, us=.6); b.box(-.17, .17, -.206, -.198, .2, .62, "dec_peint", .01, t=CREME, us=.6); b.__exit__()
        b(T(0, 0, 1.52)).__enter__(); b.tour([(.10, 0), (.10, .03), (.07, .05)], "dec_lisse", 14, t=CHROME, us=.5); b.__exit__()
        with b(T(0, 0, 1.76), Rx(90)): b.tour([(0, -.075), (.16, -.07), (.195, -.04), (.195, .04), (.16, .07), (0, .075)], "dec_lisse", 22, t=LAIT)
        q = PA["gra_rond"]
        for a in (0, 180): b(T(0, 0, 1.76), Rz(a)).__enter__(); b.poly("dec_panneaux", [(.158 * math.cos(t), -.077, .158 * math.sin(t)) for t in np.linspace(0, 6.283, 19)[:-1]], (0, -1, 0), [((q[0] + q[2]) / 2 + (q[2] - q[0]) * .47 * math.cos(t), (q[1] + q[3]) / 2 - (q[3] - q[1]) * .47 * math.sin(t)) for t in np.linspace(0, 6.283, 19)[:-1]], us=.1, sa=.4); b.__exit__()
        b.tube(cintre([(.26, 0, 1.15), (.34, 0, 1.15), (.40, -.02, .5), (.36, -.12, .10), (.32, -.20, .12), (.30, -.10, .85)], .12), .016, "dec_lisse", 8, t=GOMME, us=.4, sa=.5); pistolet(b, T(.30, -.06, .82), CUIVRE); b.bloc(-.27, .27, -.2, .2, 0, 1.6)
def granval(b):
    """« Huiles Granval »: a small house with its porch on two pillars, two old pumps, closed for ever; nature has come back."""
    r = b.r; Z = .10; X0, X1, Y0, Y1 = -10.4, 10.4, -7.4, 4.2; hx, hy0, hy1, h = 5.2, -.6, 4.0, 3.2; ZP = .24
    dalle(b, X0, X1, Y0, Y1, Z, "dec_bitume", lambda x, y: .6 * math.exp(-((x - 1.4) ** 2 + (y + 3.9) ** 2) / .5) + .5 * math.exp(-((x + 2.6) ** 2 + (y + 3.4) ** 2) / .4) + .5 * math.exp(-((x - 7.5) ** 2 + (y - 1) ** 2) / .8), .6, us=.05, sa=.85)
    b.bloc(X0, X1, Y0, Y1, -1.2, Z, "xXyY"); [b.poly("dec_bitume", [q0, q1, q2, q3], None, us=.1, sa=.9) or b.bute([q0, q1, q2, q3]) for q0, q1, q2, q3 in (((X0, Y0, Z), (X0 - .8, Y0 - .9, -.6), (X1 + .8, Y0 - .9, -.6), (X1, Y0, Z)), ((X1, Y0, Z), (X1 + .8, Y0 - .9, -.6), (X1 + .8, Y1 + .9, -.6), (X1, Y1, Z)), ((X1, Y1, Z), (X1 + .8, Y1 + .9, -.6), (X0 - .8, Y1 + .9, -.6), (X0, Y1, Z)), ((X0, Y1, Z), (X0 - .8, Y1 + .9, -.6), (X0 - .8, Y0 - .9, -.6), (X0, Y0, Z)))]
    b.box(-hx, hx, hy0, hy1, -.4, ZP, "kit_pierre_seuil", 0, "xXyY", us=.5); dalle(b, -hx, hx, hy0, hy1, ZP, "dec_dalle", None, .9, us=.45, sa=.7)
    K = dict(us=.42, sa=.6, bas=("kit_moellon", 0, .85))
    mur(b, T(0, hy0, ZP), -hx, hx, 0, h, .30, [(-1.0, .1, 0, 2.2), (.9, 4.3, .85, 2.25), (-4.4, -1.9, .85, 2.25)], "kit_crepi_use", "kit_crepi", 2, 6, **K); mur(b, T(0, hy1, ZP) @ Rz(180), -hx, hx, 0, h, .30, [(-3.6, -2.55, 0, 2.15), (1.6, 2.8, 1.0, 2.1)], "kit_crepi_use", "kit_crepi", 2, 6, **K); mur(b, T(hx, 0, ZP) @ Rz(90), hy0, hy1, 0, h, .30, [(1.0, 2.5, .9, 2.15)], "kit_crepi_use", "kit_crepi", 2, 6, **K); mur(b, T(-hx, 0, ZP) @ Rz(-90), -hy1, -hy0, 0, h, .30, [(-2.6, -1.5, 0, 2.2)], "kit_crepi_use", "kit_crepi", 2, 6, **K)
    with b(T(0, hy0, ZP)):
        fenetre(b, .9, 4.3, .85, 2.25, .12, VERT, 3, 1, casse=(0, 2)); fenetre(b, -4.4, -1.9, .85, 2.25, .12, VERT, 2, 1, casse=(1,)); [b(T(.9 + i * .62, .02, 1.05 + .3 * i), Ry(-r.uniform(4, 14))).__enter__() or b.box(-.2, 1.9, -.03, 0, 0, .17, "dec_planches", .005, fil=0, us=.6) or b.__exit__() for i in range(2)]; [b.box(a - .10, c + .10, -.06, .02, .78, .85, "kit_pierre_seuil", .012, us=.5) for a, c in ((.9, 4.3), (-4.4, -1.9))]
        for x in (-1.0, .1): b.box(x - .05, x + .05, -.02, .32, 0, 2.24, "dec_planches", .01, fil=2, us=.5)
        b.box(-1.05, .15, -.02, .32, 2.18, 2.28, "dec_planches", .01, fil=0, us=.5); b(T(-.95, .30), Rz(74)).__enter__(); b.box(0, .98, -.022, .022, .01, .95, "dec_peint", .01, t=VERT, us=.6, sa=.5); [b.box(x0, x1, -.022, .022, a, c, "dec_peint", .008, t=VERT, us=.6) for x0, x1, a, c in ((0, .12, .95, 2.12), (.86, .98, .95, 2.12), (.12, .86, 2.0, 2.12))]; b.bloc(0, .98, -.03, .03, 0, 2.1); b.__exit__()
        image(b, "a_vendre", .85, None, T(-3.15, .085, 1.5), us=.25, sa=.5); image(b, "gra_rond", .78, None, T(4.72, -.012, 2.0) @ np.eye(4), us=.5, sa=.5) if False else None
    with b(T(hx, 0, ZP) @ Rz(90)): fenetre(b, 1.0, 2.5, .9, 2.15, .12, VERT, 2, 1, casse=(0, 1))
    with b(T(0, hy1, ZP) @ Rz(180)): fenetre(b, 1.6, 2.8, 1.0, 2.1, .12, VERT, 2, 1, casse=(1,))
    # flat roof that goes out over the pumps, on two round pillars, with the name on its edge
    zr = ZP + h; px = 5.6; y0 = -5.6; P = [(-px, hy1 + .3), (-px, y0 + 1.2), (-px + 1.2, y0), (px - 1.2, y0), (px, y0 + 1.2), (px, hy1 + .3)]; Pc = rond(-px, y0, px, hy1 + .3, 1.3, 6)
    b(T(0, 0, zr + .42), Rx(-90)).__enter__(); b.prisme(Pc, .42, "kit_crepi_use", .03, t=0, us=.55, sa=.8); b.__exit__(); b.bloc(-px, px, y0 + .4, hy1 + .3, zr, zr + .42); b(T(0, 0, zr + .44), Rx(-90)).__enter__(); b.prisme(rond(-px + .15, y0 + .15, px - .15, hy1 + .15, 1.2, 5), .02, "dec_ballast", 0, us=.6); b.__exit__()
    b.box(-3.3, 3.3, y0 - .10, y0 + .02, zr + .02, zr + .98, "dec_peint", .02, t=CUIR, us=.5, sa=.6); image(b, "gra_fronton", 6.3, .90, T(0, y0 - .104, zr + .50), us=.38, sa=.6); [b.box(x - .03, x + .03, y0, y0 + .6, zr + .42, zr + .5, "dec_lisse", 0, t=NOIR, us=.6) for x in (-2.8, 2.8)]
    for x in (-3.6, 3.6):
        with b(T(x, -4.4, 0)): b.tour([(.30, 0), (.30, .30), (.22, .36), (.20, .5), (.18, zr - .25), (.26, zr - .08), (.30, zr)], "kit_crepi_use", 20, t=0, us=.55, sa=.7); b.tour([(.225, .5), (.215, .95)], "dec_peint", 20, t=ROUGE, us=.7) if False else None; b.bcyl([(0, 0, 0), (0, 0, zr)], .24, 8)
    b(T(0, -4.4, Z + .16), Rx(-90)).__enter__(); b.prisme(rond(-2.6, -.55, 2.6, .55, .5, 5), .4, "kit_pierre_seuil", .02, us=.6, sa=.5); b.__exit__(); b.bloc(-2.5, 2.5, -4.95, -3.85, -.2, Z + .16); vieille_pompe(b, T(-1.3, -4.4, Z + .16)); vieille_pompe(b, T(1.3, -4.4, Z + .16) @ Rz(8), 4)
    for x in (-2.1, 2.1): b(T(x, -2.6, zr)).__enter__(); b.tour([(0, -.16), (.10, -.13), (.14, -.05), (.12, 0)], "dec_lampe", 14, t=LAIT) if x < 0 else b.tube([(0, 0, 0), (.02, 0, -.25)], .006, "dec_lisse", 5, t=NOIR); b.__exit__()
    if not b.loin: b.couche = "meuble"
    with b(T(0, 0, ZP)):
        mur(b, T(-1.4, 0, 0) @ Rz(90), hy0 + .3, hy1 - .3, 0, h, .12, [(2.2, 3.1, 0, 2.1)], "kit_crepi", "kit_crepi", 6, 9, us=.4, sa=.5)
        b.box(1.0, 3.2, 1.5, 2.05, 0, .95, "dec_planches", .02, fil=0, us=.5, sa=.5); b.box(.92, 3.28, 1.42, 2.12, .95, 1.0, "dec_planches", .012, fil=0, us=.6); b.bloc(.95, 3.25, 1.45, 2.1, 0, 1.0); b(T(1.7, 1.8, 1.0), Rz(8), E(.85)).__enter__(); b.objet("CashRegister_01"); b.__exit__()
        for x0, x1, y, z in [(.6, 4.6, hy1 - .32, z) for z in (.5, .95, 1.4, 1.85)]: b.box(x0, x1, y - .28, y, z - .03, z, "dec_planches", .005, fil=0, us=.5); [rangee(b, ["huile", "tomates", "haricots"], x0 + r.uniform(0, 3), x0 + 3.6, y - .26, z, .2, .16)]
        [b.box(x - .02, x + .02, hy1 - .60, hy1 - .32, 0, 2.0, "dec_planches", .005, fil=2, us=.5) for x in (.6, 2.6, 4.6)]; b.bloc(.6, 4.6, hy1 - .6, hy1 - .3, 0, 1.9)
        with b(T(-3.9, 3.0)): b.objet("barrel_stove"); b.bcyl([(0, 0, 0), (0, 0, .86)], .3)
        b.tube(cintre([(-3.9, 3.0, .85), (-3.9, 3.0, 2.4), (-3.9, 3.9, 2.4)], .15), .07, "dec_lisse", 10, t=ACIERM, us=.8); b(T(-3.6, .8), Rz(20)).__enter__(); b.objet("vintage_day_bed"); b.bloc(-1.0, 1.0, -.4, .4, 0, .5); b.__exit__()
        for x, y, z, a in ((-2.2, 3.3, 0, 0), (-2.2, 3.3, .17, 30)): pneu(b, T(x, y, z) @ Rz(a), col=z == 0)
        with b(T(.6, .5, .40), Rz(40), Rx(-90)): b.objet("plastic_monobloc_chair_01") if False else None
        with b(T(3.9, .7), Rz(200)): b.objet("wooden_bucket_01")
        image(b, "calendrier", .34, None, T(-1.41 + .0, 1.6, 1.6) @ Rz(-90), us=.15, sa=.5) if False else None
    b.couche = "near"
    # outside: tyres, drums, a sign fallen, weeds everywhere, a wall of tyres for cover
    for i, (x, y) in enumerate(((7.2, 2.6), (7.9, 2.7), (7.5, 3.3), (6.5, 3.2))): [pneu(b, T(x + r.uniform(-.05, .05), y + r.uniform(-.05, .05), Z + k * .165) @ Rz(r.random() * 360), col=k == 0) for k in range((6, 4, 5, 2)[i])]; b.bcyl([(x, y, Z), (x, y, Z + (6, 4, 5, 2)[i] * .165)], .30, 8)
    for x, y, a in ((-7.4, 2.9, 0), (-6.8, 3.2, 40), (-7.3, 3.6, 80)): b(T(x, y, Z), Rz(a)).__enter__(); b.objet("Barrel_01", .5, .6); b.bcyl([(0, 0, 0), (0, 0, .9)], .3, 8); b.__exit__()
    with b(T(-8.0, 1.2, Z + .3), Rz(60), Rx(90)): b.objet("Barrel_01", .5, .6)
    with b(T(-8.0, 1.2, Z), Rz(60)): b.bloc(-.3, .3, -.45, .45, 0, .58)
    with b(T(8.3, -5.2, Z), Ry(4)):                              # the round sign on its mast, by the road
        poteau(b, 4.0, .05, -.5, NOIR, .7); q = PA["gra_rond"]
        for a in (0, 180): b(T(0, 0, 4.1), Rz(a)).__enter__(); b.poly("dec_panneaux", [(.62 * math.cos(t), -.035, .62 * math.sin(t)) for t in np.linspace(0, 6.283, 25)[:-1]], (0, -1, 0), [((q[0] + q[2]) / 2 + (q[2] - q[0]) * .47 * math.cos(t), (q[1] + q[3]) / 2 - (q[3] - q[1]) * .47 * math.sin(t)) for t in np.linspace(0, 6.283, 25)[:-1]], us=.42, sa=.6); b.__exit__()
        b(T(0, 0, 4.1), Rx(90)).__enter__(); b.tour([(.60, -.033), (.66, -.03), (.66, .03), (.60, .033)], "dec_peint", 24, t=CUIR, us=.6); b.__exit__()
    herbes(b, [(r.uniform(X0, X1), Y0 + r.uniform(0, .5), Z, r.uniform(.5, 1.3), r.choice(("herbe", "herbe", "dock", "ortie"))) for _ in range(26)] + [(r.choice((-1, 1)) * r.uniform(5.4, 10.2), r.uniform(-7, 4), Z, r.uniform(.5, 1.4), r.choice(("herbe", "herbe", "pissenlit", "ortie", "dock"))) for _ in range(60)] + [(r.uniform(-5, 5), -.75, Z, r.uniform(.4, .9), r.choice(("herbe", "dock", "ortie"))) for _ in range(20)] + [(r.uniform(-2.6, 2.6), r.choice((-3.75, -5.05)), Z, r.uniform(.4, .9), "herbe") for _ in range(16)])
if __name__ == "__main__":
    P = Paquet(); q = sys.argv[1:]
    for n, f in (("station_corvanne", corvanne), ("vieille_station_granval", granval)):
        if not q or n in q: P.ajoute(n, f, 21, porte=2.4, seuil=.9, sol=False, pied=dict(station_corvanne=[-11.1, -9.6, 11.1, 9.5], vieille_station_granval=[-10.4, -7.4, 10.4, 4.2])[n], butin=dict(station_corvanne=[[x, y, .22] for x, y in ((-4.6, 4.2), (-.6, 7.9), (4.6, 5.3), (4.2, 7.2), (-5.2, 5.9), (1.0, 4.6))], vieille_station_granval=[[x, y, .24] for x, y in ((.2, .6), (-3.0, 1.6), (2.2, 2.7), (4.4, 1.2))])[n], portes=dict(station_corvanne=[[-.9, 2.9, "s"], [5.8, 4.7, "e"], [-5.8, 8.9, "n"]], vieille_station_granval=[[-.45, -.6, "s"], [3.1, 4.0, "n"], [-5.2, 2.05, "w"]])[n])
    P.ecrit("plus_stations")
