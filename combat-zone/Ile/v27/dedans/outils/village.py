"""COUDE-À-COUDE: houses built wall to wall. mitoyenne_1 (3 storeys), _2 (roof terrace), _3 (shop below), _f1 and _f2 (shut, one only sees the front), porche_village (a way through under a house). Each in several colours (b, c)."""
from base272 import *
def pied_de_mur(B, X, Y, h=.55, m=PI, portes=()):
    for y, s_ in ((-Y, 1), (Y, -1)):
        r = R((0, y, 0), (s_, 0, 0), (0, 0, 1)); u = -X
        for a, b_ in sorted([tuple(sorted((s_ * p[1], s_ * p[2]))) for p in portes if p[0] == ("s" if s_ > 0 else "n")]) + [(X, X)]: a - u > .05 and B.boite(r, u, a, -.4, h, 0, .05, m, "xXYZ"); u = b_
def corniche(B, X, y, z, s_=1, h=.18, p=.14, t=0): r = R((0, y, 0), (s_, 0, 0), (0, 0, 1)); B.boite(r, -X, X, z, z + h, 0, p, SE, "xXyYZ", t); B.pres and B.boite(r, -X, X, z - .1, z, 0, p * .5, SE, "xXyZ", t)
def fresque(B, X, k, z=4.1, w=2.9):
    """A poster painted on the blank side walls: hidden between two houses, seen at the end of a row."""
    [image(B, R((s_ * X, 0, 0), (0, s_, 0), (0, 0, 1)), k, -w / 2, w / 2, z - w * .75, z + w * .75, .015) for s_ in (-1, 1)]
def mitoyenne(B, c):
    LEGER[0] = True; fresque(B, c["W"] / 2, "film%d" % (c.get("g", 0) % 6), 4.0 if c["toit"] == "terrasse" else 4.6)
    X, Y, e = c["W"] / 2, 5., .28; xi, yi = X - e, Y - e; Z = c["Z"]; ZT = c["ZT"]; n = len(Z); L = c["butin"]; te = c["te"]; tc, vo, tp = c.get("tc", BLANC), c["volet"], c.get("tp", BRUN); g = c.get("g", 0); B.sol_ext = 0.
    if B.pres: L.clear(); NIVEAUX.update(Z)
    s0, sw = -xi, 1.12; y0, y1 = -1.35, 2.35; xc = s0 + 2.38; yc = .5; o = dict(tc=tc, volet=vo, jambe=c.get("jambe", 0)); T = []
    # ---- openings
    if c["rdc"] == "logis":
        T += [("s", s0 + .35, s0 + 1.45, Z[0], Z[0] + 2.2, "p", dict(tc=tc, tp=tp, cote=1, jambe=0)), *[("s", x - .6, x + .6, 1.0, 2.35, "f", dict(o, fleurs=1)) for x in c["fr"]]]
    else: xm = (s0 + 1.9 + xi) / 2; T += [("s", s0 + .3, s0 + 1.5, Z[0], Z[0] + 2.6, "q", dict(tc=c["boiserie"], cote=1)), ("s", s0 + 1.9, xm - .1, .62, 2.8, "v", dict(tc=c["boiserie"])), ("s", xm + .1, xi - .1, .62, 2.8, "v", dict(tc=c["boiserie"]))]
    T += [("n", .2, 1.3, Z[0], Z[0] + 2.15, "p", dict(tc=tc, tp=tp, cote=-1)), ("n", xi - 1.75, xi - .55, 1.0, 2.3, "f", o)]
    for k in range(1, n):
        for i, x in enumerate(c["fe"]): bal = c.get("balcon") == (k, i); T.append(("s", x - (.6 if bal else .55), x + (.6 if bal else .55), Z[k] + (.02 if bal else .9), Z[k] + 2.25, "b" if bal else "f", dict(o, fleurs=0 if bal else (i + k + g) % 2, cote=1)))
        for x in c["fd"]: T.append(("n", x - .55, x + .55, Z[k] + .9, Z[k] + 2.2, "f", o))
    murs4(B, -X, X, -Y, Y, -.6, ZT + (1.0 if c["toit"] == "terrasse" else 0), T, e, EN, te, EN, c.get("ti", CREME))
    P_ = [t for t in T if t[5] in "pq"]; pied_de_mur(B, X, Y, .55, PI, P_)
    for t in P_: s_ = -1 if t[0] == "s" else 1; B.boite(SOL, t[1] - .1, t[2] + .1, *sorted((s_ * Y, s_ * (Y + .32))), -.3, Z[0], SE, "xXyYZ"); B.bloc(SOL, t[1] - .1, t[2] + .1, *sorted((s_ * Y, s_ * (Y + .32))), -.3, Z[0], "xXyYZ")
    f = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); applique(B, f, s0 + 1.75 if c["rdc"] == "logis" else s0 + .12, 2.35)
    [corniche(B, X, *q) for q in ((-Y, ZT - .2, 1), (Y, ZT - .2, -1))]
    if c.get("bandeau"): corniche(B, X, -Y, Z[1] - .22, 1, .14, .08)
    if c.get("balcon"): k, i = c["balcon"]; balcon(B, c["fe"][i] - 1.15, c["fe"][i] + 1.15, -Y, Z[k], .8, "fer", SOMBRE)
    descente(B, X - .15, -Y - .1, 0, ZT - .2)
    # ---- the front of the shop
    if c["rdc"] == "boutique":
        w = xi * 2 - .3; B.boite(f, -xi + .1, xi - .1, 2.86, 3.5, 0, .10, BO, "xXyYZ", c["boiserie"]); enseigne(B, f, c["enseigne"], .4, 3.18, 2.5, .52, c["boiserie"], .13)
        if not B.loin: tt = c["store"]; m = 7; [quad(B, [(-xi + .1 + w * i / m, -Y - 1.05, 2.62), (-xi + .1 + w * (i + 1) / m, -Y - 1.05, 2.62), (-xi + .1 + w * (i + 1) / m, -Y - .1, 2.95), (-xi + .1 + w * i / m, -Y - .1, 2.95)], (0, -.3, s_), TI, tt if i % 2 else BLANC) for i in range(m) for s_ in (1, -1)]; [quad(B, [(-xi + .1 + w * i / m, -Y - 1.05, 2.44), (-xi + .1 + w * (i + 1) / m, -Y - 1.05, 2.44), (-xi + .1 + w * (i + 1) / m, -Y - 1.05, 2.62), (-xi + .1 + w * i / m, -Y - 1.05, 2.62)], (0, -1, 0), TI, tt if i % 2 else BLANC) for i in range(m)]
        else: quad(B, [(-xi + .1, -Y - 1.05, 2.5), (xi - .1, -Y - 1.05, 2.5), (xi - .1, -Y - .1, 2.95), (-xi + .1, -Y - .1, 2.95)], (0, -.3, 1), TI, c["store"])
    # ---- floors, stairs
    h = [(Z[k + 1] if k < n - 1 else ZT) - Z[k] - .25 for k in range(n)]; hole = (s0, s0 + sw + .06, y0 + .45, y1); ter = c["toit"] == "terrasse"; F_ = Z[1:] + [ZT]
    if B.pres:
        plancher(B, -xi, xi, -yi, yi, Z[0], .1, c.get("sol", SE), 0, EN, 0, bords="")
        for k in range(1, n): plancher(B, -xi, xi, -yi, yi, Z[k], .25, PL, 0, EN, 0, trous=[hole], bords="", pas=2.4)
        for k in range(n if ter else n - 1):
            H = F_[k] - Z[k]; escalier(B, s0 + sw / 2 + .02, y0, Z[k], (0, 1), y1 - y0, H, sw, PL, EN if k == 0 else PO, bas=k == 0, gardes=(0, 1) if k else (0, 0))
            if not (ter and k == n - 1): x = s0 + sw + .12; rambarde(B, [(x, y0 + .45, F_[k]), (x, y1, F_[k])], 1.0, tp, BO, pas=.42 if 0 else 1.)
        if not ter: rambarde(B, [(s0 + .04, y0 + .42, Z[-1]), (s0 + sw + .12, y0 + .42, Z[-1])], 1.0, tp, BO)
        B.dedans.append((-xi, -yi, xi, yi, 0, ZT - .1))
        for k in range(n): lum(B, s0 + .8, y0 - .9 if k % 2 == 0 else y1 + .9, Z[k] + h[k] - .3, 1.0, 6)
    plancher(B, -xi, xi, -yi, yi, ZT, .25, DA if ter else EN, 0, EN, 0, trous=[hole] if ter else [], bords="", pas=2.4) if B.pres or ter else None
    # ---- roof
    if not ter:
        toit(B, -X, X, -Y, Y, ZT, ZT + c["pt"], "x", .35, 0., c.get("tuile", TU), EN, te)
        for x, y in c["chem"]: zc = ZT + c["pt"] * (1 - abs(y) / Y); B.boite(SOL, x - .35, x + .35, y - .28, y + .28, zc - .5, ZT + c["pt"] + .7, BR, "xXyY"); B.boite(SOL, x - .42, x + .42, y - .35, y + .35, ZT + c["pt"] + .7, ZT + c["pt"] + .82, SE, "xXyYzZ"); B.bloc(SOL, x - .35, x + .35, y - .28, y + .28, zc - .5, ZT + c["pt"] + .8); B.pres and [B.tour((x + u, y, ZT + c["pt"] + .82), [(.11, 0), (.09, .3)], TU, 7) for u in (-.16, .16)]
    else:
        zt = ZT; xe = s0 + sw + .3; ze = zt + 2.4; [B.boite(R((*p, 0), d, (0, 0, 1)), 0, l, zt + 1., zt + 1.08, -.33, .05, SE, "xXyYzZ") for p, d, l in (((-X, -Y), (1, 0, 0), 2 * X), ((X, -Y), (0, 1, 0), 10.), ((X, Y), (-1, 0, 0), 2 * X), ((-X, Y), (0, -1, 0), 10.))]
        murs4(B, -X + .02, xe, y0 + .2, y1 + 1.3, zt, ze, [("e", y1 + .1, y1 + 1.15, zt, zt + 2.05, "p", dict(tc=tc, tp=tp, cote=1, ouvre=100))], .2, EN, te, EN, 0); B.boite(SOL, -X - .05, xe + .15, y0 + .05, y1 + 1.45, ze, ze + .14, SE, "xXyYzZ"); B.bloc(SOL, -X, xe + .15, y0 + .05, y1 + 1.45, ze, ze + .14)
        px0, px1, py0, py1 = .2, xi - .3, 1.2, 4.2; [(B.barre((x, y, zt), (x, y, zt + 2.3), (1, 0, 0), .11, .11, PO, 0, False), B.bloc(SOL, x - .06, x + .06, y - .06, y + .06, zt, zt + 2.3, "xXyY")) for x in (px0, px1) for y in (py0, py1)]; B.loin or [B.boite(SOL, px0 - .3, px1 + .3, y - .05, y + .05, zt + 2.3, zt + 2.46, PO, FACE) for y in (py0, py1)]; B.pres and [B.boite(SOL, px0 - .2 + i * (px1 - px0 + .4) / 7 - .035, px0 - .2 + i * (px1 - px0 + .4) / 7 + .035, py0 - .3, py1 + .3, zt + 2.46, zt + 2.56, PO, "xXyYzZ") for i in range(8)]
        S_ = Salle(B, L, xe + .1, -yi, xi, yi, zt, 2.3, g, None, None, murs="nse"); S_.repas("d_table_f", "d_chaise_c", 2, "n"); [S_.fait(plante, .44, .44, 1., "sen", devant=0.) for _ in range(4)]; S_.fait(banc, 1.9, .4, .45, "e", L=1.8, d=.36); S_.fait(lambda B, x, y, z, a: jardiniere(B, x, y, z, a, 1.6), 1.7, .5, .8, "s", devant=0.); S_.fait(lambda B, x, y, z, a: jardiniere(B, x, y, z, a, 1.6), 1.7, .5, .8, "se", devant=0.); S_.butin(2)
    # ---- rooms
    if not B.pres: return
    st = (s0, y0 - 1.0, s0 + sw + .1, yc)
    cloison(B, "y", yc, s0 + sw + .12, xi, Z[0], Z[0] + h[0], [c.get("pi", xc + 1.0)], .10, EN, CREME, tc); cloison(B, "x", s0 + sw + .2, yc + .1, y1, Z[0], Z[0] + h[0], [], .10, EN, CREME)
    A_ = Salle(B, L, -xi, -yi, xi, yc, Z[0], h[0], g, 1.2, tc, pris=[st]); K_ = Salle(B, L, s0 + sw + .2, yc + .1, xi, yi, Z[0], h[0], g, 1.2, tc, murs="nse"); N_ = Salle(B, L, -xi, y1, s0 + sw + .18, yi, Z[0], h[0], g, None, tc, murs="nw"); c["bas"](A_); c["cui"](K_); N_.mur("d_etagere_a", "w", devant=.3, dit=False); N_.mur("d_seau", devant=0., dit=False)
    for k in range(1, n):
        z = Z[k]; cloison(B, "x", xc, -yi, yi, z, z + h[k], [-2.0, 3.2], .10, EN, CREME, tc); cloison(B, "y", 0., xc, xi, z, z + h[k], [], .10, EN, CREME)
        Q = Salle(B, L, -xi, -yi, xc - .1, y0 - .85, z, h[k], g, None, tc, murs="swe"); m_palier(Q, g + k); Q = Salle(B, L, -xi, y1 + .95, xc - .1, yi, z, h[k], g, None, tc, murs="nw"); tableaux(Q, 1)
        a, b_ = c["haut"][k - 1]; a(Salle(B, L, xc, -yi, xi, 0., z, h[k], g, 1.2, tc)); b_(Salle(B, L, xc, .1, xi, yi, z, h[k], g, 1.2, tc))
def jardiniere(B, x, y, z, a, L=1.6, g=0):
    """A box of planks full of leaves and flowers."""
    if B.loin: return
    r = sols(x, y, z, a); w = L / 2; B.boite(r, -w, w, -.22, .22, 0, .42, PL, "xXyY", 0, "x"); B.bloc(r, -w, w, -.22, .22, 0, .55, "xXyYZ"); B.boite(r, -w + .04, w - .04, -.18, .18, .36, .38, PE, "Z", TERRE); q = B.loc((x, y, z)); n = max(3, round(L / .26))
    for i in range(n):
        p = r.p(-w + L * (i + .5) / n, q.uniform(-.06, .06), .38); B.tour(p, [(.12, 0), (.17, .12), (.04, .30)], PE, 6 if B.pres else 4, FRAIS); B.pres and B.tour(p + r.x * .05, [(.07, .24), (.06, .31), (0, .33)], PE, 5, (TOMATE, JAUNE, ROSE, BLANC, LILAS)[(i + g) % 5])
    note(B, "jardiniere", x, y, z, a, w, .22)
def clos(B, c):
    """A house nobody enters: its two fronts, shutters, curtains, a lamp behind some of them."""
    fresque(B, c["W"] / 2, "film%d" % ((c.get("g", 0) + 3) % 6), 3.7)
    X, Y, ZT = c["W"] / 2, 5., c["ZT"]; te, tc, vo, tp = c["te"], c.get("tc", BLANC), c["volet"], c.get("tp", BRUN); B.vis = ((-9., -8.),); B.sol_ext = 0.; o = dict(tc=tc, volet=vo, jambe=c.get("jambe", 0)); T = [("s", c["px"] - .55, c["px"] + .55, .15, 2.4, "P", dict(tc=tc, tp=tp, jambe=0)), ("n", -.5, .6, .15, 2.3, "P", dict(tc=tc, tp=tp))]; k_ = 0
    for i, x in enumerate(c["fr"]): T.append(("s", x - .55, x + .55, 1.05, 2.4, "F", dict(o, fleurs=1, lum=1 if i == 0 else 0, fond=c["rideau"])))
    for k, z in enumerate(c["Z"]):
        for i, x in enumerate(c["fe"]): bal = c.get("balcon") == (k, i); T.append(("s", x - .55, x + .55, z + (.02 if bal else .85), z + 2.2, "F", dict(o, fleurs=0 if bal else (i + k) % 2, lum=1 if (i * 2 + k) % 3 == 1 else 0, clos=1 if (i + 2 * k + c.get("g", 0)) % 4 == 3 else 0, fond=c["rideau"])))
        for x in c["fd"]: T.append(("n", x - .55, x + .55, z + .85, z + 2.15, "F", dict(o, lum=1 if k else 0, fond=c["rideau"])))
    murs4(B, -X, X, -Y, Y, -.6, ZT, T, .28, EN, te, EN, 0); pied_de_mur(B, X, Y, c.get("hp", .55), c.get("mp", PI), [t for t in T if t[5] == "P"]); [corniche(B, X, *q) for q in ((-Y, ZT - .2, 1), (Y, ZT - .2, -1))]; f = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); applique(B, f, c["px"] + .85, 2.3); B.boite(SOL, c["px"] - .7, c["px"] + .7, -Y - .34, -Y, -.3, .15, SE, "xXyYZ"); B.bloc(SOL, c["px"] - .7, c["px"] + .7, -Y - .34, -Y, -.3, .15, "xXyYZ"); descente(B, X - .15, -Y - .1, 0, ZT - .2)
    if c.get("bandeau"): corniche(B, X, -Y, c["Z"][0] - .25, 1, .14, .08)
    if c.get("balcon"): k, i = c["balcon"]; x0, x1 = c["bx"]; balcon(B, x0, x1, -Y, c["Z"][k], .8, "fer", c.get("tb", SOMBRE)); B.pres and [B.boite(R((0, -Y, 0), (1, 0, 0), (0, 0, 1)), x - .05, x + .05, c["Z"][k] - .5, c["Z"][k] - .18, 0, .5, SE, "xXyzZ") for x in (x0 + .25, x1 - .25)]
    if c.get("lucarne"):                                 # dormers on the slope of the street
        for x in c["lucarne"]:
            zl = ZT + .35; yb = -Y + .9; B.boite(SOL, x - .7, x + .7, yb, yb + 2.2, zl - .3, zl + 1.35, EN, "xXy", te); fl = R((0, yb, 0), (1, 0, 0), (0, 0, 1)); vitre(B, fl, (x - .42, x + .42, zl + .2, zl + 1.15), True, tc, 1, c["rideau"]) if B.pres else B.face(fl, [(x - .42, zl + .2, .02), (x + .42, zl + .2, .02), (x + .42, zl + 1.15, .02), (x - .42, zl + 1.15, .02)], PE, VI); toit2(B, x - .7, x + .7, yb - .1, yb + 2.4, zl + 1.35, zl + 1.95, "y", .15, .1, m=c.get("tuile", TU), bute=False)
    toit(B, -X, X, -Y, Y, ZT, ZT + c["pt"], "x", .35, 0., c.get("tuile", TU), EN, te); x, y = c["chem"]; zc = ZT + c["pt"] * (1 - abs(y) / Y); B.boite(SOL, x - .35, x + .35, y - .28, y + .28, zc - .5, ZT + c["pt"] + .7, BR, "xXyY"); B.boite(SOL, x - .42, x + .42, y - .35, y + .35, ZT + c["pt"] + .7, ZT + c["pt"] + .82, SE, "xXyYzZ"); B.bloc(SOL, x - .35, x + .35, y - .28, y + .28, zc - .5, ZT + c["pt"] + .8)
def porche(B, c):
    X, Y = 3., 5.; a, zs, zv, ZT = 1.75, 2.35, 3.25, 6.55; te, tc, vo = c["te"], BLANC, c["volet"]; B.sol_ext = 0.; B.vis = ((-9., -8.),); o = dict(tc=tc, volet=vo, jambe=0, fond=PAILLE)
    T = [(s_, x - .5, x + .5, 4.3, 5.75, "F", dict(o, fleurs=1, lum=1 if (x > 0) == (s_ == "s") else 0)) for s_ in "sn" for x in (-1.25, 1.25)]; murs4(B, -X, X, -Y, Y, zv + .3, ZT, T, .28, EN, te, EN, 0); B.vis = ()
    for s_, y in ((1, -Y), (-1, Y)):
        r = mur(B, (-X * s_, y), (X * s_, y), -.6, zv + .3, .5, EN, EN, te, te, () if B.loin else [(X - a, X + a, 0., zv)]); B.loin and B.face(r, [(X - a, 0, .02), (X + a, 0, .02), (X + a, zv, .02), (X - a, zv, .02)], PE, OCRE); arc(B, r, X - a, X + a, zs, zv, .5, EN, te, n=8, mv=PI, l=.30, jamb=0., rel=.05)
        B.boite(r, 0, X - a - .3, -.4, .55, 0, .05, PI, "xXYZ"); B.boite(r, X + a + .3, 2 * X, -.4, .55, 0, .05, PI, "xXYZ"); corniche(B, X, y, ZT - .2, s_); corniche(B, X, y, zv + .42, s_, .14, .08)
    for s_ in (-1, 1): p, q = ((s_ * a, Y - .5), (s_ * a, -Y + .5)); p, q = (p, q) if s_ < 0 else (q, p); B.loin or mur(B, q, p, -.6, zv + .1, .2, EN, EN, te, te); u = (-a, -X) if s_ < 0 else (a, X); mur(B, *(((-X, Y), (-X, -Y)) if s_ < 0 else ((X, -Y), (X, Y))), -.6, zv + .3, .2, EN, EN, te, te)
    if not B.loin:
        B.boite(SOL, -a, a, -Y + .5, Y - .5, zv + .08, zv + .1, PL, "z", 0, "y"); B.bloc(SOL, -X, X, -Y, Y, zv, zv + .2, "zZ"); [B.boite(SOL, -a, a, y - .11, y + .11, zv - .16, zv + .09, PO, "yYz", 0, "x") for y in (-3.4, -1.7, 0, 1.7, 3.4)]; B.boite(SOL, -a, a, -Y, Y, 0., .03, SE, "yYZ"); B.boite(SOL, -a, -a + .02, -Y + .5, Y - .5, 0, 1.1, PI, "XY"); B.boite(SOL, a - .02, a, -Y + .5, Y - .5, 0, 1.1, PI, "xY")
        w = R((-a, 0, 0), (0, 1, 0), (0, 0, 1)); habille(B, w, (.4, 1.5, .03, 2.25), "P", dict(tc=tc, tp=c["tp"], jambe=0), .2); [applique(B, R((s_ * a, 0, 0), (0, -s_, 0), (0, 0, 1)), u, 2.2, 1.1) for s_, u in ((-1, -1.6), (1, 1.6), (1, -2.8))]; B.pres and (banc(B, a - .24, 1.4, .03, -90, 2.2, .4), jardiniere(B, -a + .25, -2.6, .03, 90, 1.5), garni(B, "d_tonneau", a - .42, -2.6, .03), cadre(B, w, "annonces", 3.0 if 0 else -1.2, 1.55, 1.5, .8))
        c["butin"][:] = [[.2, -.6, .03], [-.3, 2.8, .03]]; B.dedans.append((-a, -Y + .5, a, Y - .5, 0, zv))
    toit(B, -X, X, -Y, Y, ZT, ZT + 1.7, "x", .35, 0., TU, EN, te)
# ---------- rooms of the shops ----------
def boulangerie(s):
    s.papier(PAILLE, PL, 1.0)
    m = s.fait(comptoir, 2.7, .7, 1.1, "ne", devant=1.1, L=2.6, t=c_[0]); m and [pains(s.B, (m[2][0] + m[2][2]) / 2 + u * (m[0] in "ns"), (m[2][1] + m[2][3]) / 2 + u * (m[0] in "ew"), s.z + m[3], TOURNE[m[0]]) for u in (-.7, .2)]; s.mur("d_vitrine", "new"); s.mur("d_rayon_c", "new"); s.mur("d_rayon_a", "ew", dit=False); s.fait(plante, .44, .44, 1.1, devant=0.); s.repas("d_table_b", "d_chaise_c", 2, "se") if 0 else s.repas("d_table_f", "d_chaise_ecole", 2); s.cadres("menu", "tableau0", w=.8, h=.8); s.tapis(8); s.butin(2)
c_ = [TOMATE]
def fleuriste(s):
    s.papier(BLANC, PL, .9)
    m = s.fait(comptoir, 2.3, .7, 1.1, "ne", devant=1.1, L=2.2, t=AMANDE); s.sur(m, "d_vase_a", -.6); s.mur("d_rayon_b", dit=False); s.mur("d_plante_a", devant=0.); [s.fait(lambda B, x, y, z, a, g=i: jardiniere(B, x, y, z, a, 1.4, g), 1.5, .5, .75, devant=.3, dit=False) for i in range(4)]; [s.fait(plante, .44, .44, 1.1, devant=0.) for _ in range(5)]; s.cadres("tableau7", "tableau1", w=.8, h=.6); s.tapis(5); s.butin(2)
def librairie(s): s.papier(AMANDE, PL, 1.0); m = s.fait(comptoir, 2.1, .7, 1.1, "ne", devant=1.1, L=2.0, t=MARINE); s.sur(m, "d_livres_a", -.4); [s.mur("d_biblio_a", "new", devant=.7, dit=False) for _ in range(3)]; s.mur("d_etagere_a", dit=False); m = s.mur("d_table_d", devant=.7, fenetre=True); s.sur(m, "d_livres_a", .1); s.fait(plante, .44, .44, 1.1, devant=0.); s.cadres("ile", "tableau4", w=.9, h=.6); s.tapis(6, a=90); s.butin(2)
V = lambda f, v: (lambda s: f(s, v))
base = lambda **k: dict(butin=[], **k)
M1 = dict(W=8., Z=[.15, 2.95, 5.75], ZT=8.4, pt=1.95, rdc="logis", toit="toit", fr=[-.3, 2.2], fe=[-2.5, .3, 2.5], fd=[-2.5, 2.2], chem=[(2.6, 1.6)], balcon=(1, 1), sol=PL, haut=[(V(m_chambre, 0), V(m_bain, 0)), (V(m_enfant, 1), V(m_grenier, 0))], bas=V(m_sejour, 0), cui=V(m_cuisine, 0))
M2 = dict(W=7., Z=[.15, 3.0], ZT=5.85, rdc="logis", toit="terrasse", fr=[-.2, 1.9], fe=[-2.1, 1.0], fd=[-2.0, 1.6], haut=[(V(m_chambre, 1), V(m_bain, 1))], bas=V(m_sejour, 1), cui=V(m_cuisine, 1), sol=PL, bandeau=True)
M3 = dict(W=9., Z=[.15, 3.6, 6.4], ZT=9.05, pt=1.9, rdc="boutique", toit="toit", fe=[-3.0, 0., 2.8], fd=[-3.0, 2.4], chem=[(-1.0, 2.0)], sol=SE, haut=[(V(m_sejour, 2), V(m_cuisine, 0)), (V(m_chambre, 2), V(m_bain, 0))], cui=V(m_reserve, 1))
F1 = dict(W=7., Z=[3.1, 5.95], ZT=8.5, pt=1.6, px=-2.3, fr=[-.2, 2.0], fe=[-2.2, 0., 2.2], fd=[-1.6, 1.6], chem=(-2.4, 1.5), rideau=CREME)
F2 = dict(W=8., Z=[3.0], ZT=5.75, pt=2.9, px=2.7, fr=[-2.5, -.2], fe=[-2.6, 0., 2.6], fd=[-2., 2.], chem=(2.6, 1.2), balcon=(0, 1), bx=(-3.3, 3.3), lucarne=(-1.7, 1.7), rideau=ROSE, tuile=AR)
D_ = dict(mitoyenne_1=dict(M1, te=ROSE, volet=VERT, tp=VERT), mitoyenne_1b=dict(M1, te=AZUR, volet=BLANC, tp=MARINE, g=3, balcon=(2, 1), haut=[(V(m_chambre, 0), V(m_bain, 1)), (V(m_bureau, 1), V(m_chambre, 2))], bas=V(m_sejour, 1), cui=V(m_cuisine, 1)),
    mitoyenne_2=dict(M2, te=PAILLE, volet=TURQ, tp=TURQ), mitoyenne_2b=dict(M2, te=BLANC, volet=BLEU, tp=BLEU, g=2, haut=[(V(m_enfant, 0), V(m_bain, 0))], bas=V(m_sejour, 2), cui=V(m_cuisine, 0)),
    mitoyenne_3=dict(M3, te=PECHE, volet=BRUN, tp=BRUN, boiserie=BORDEAUX, store=TOMATE, enseigne=("e2", 0, 0), bas=boulangerie), mitoyenne_3b=dict(M3, te=AMANDE, volet=BLANC, tp=VERT, boiserie=VERT, store=ROSE, enseigne="fleurs", bas=fleuriste, g=2, haut=[(V(m_chambre, 1), V(m_bain, 1)), (V(m_bureau, 0), V(m_grenier, 1))]), mitoyenne_3c=dict(M3, te=CREME, volet=MARINE, tp=MARINE, boiserie=MARINE, store=AZUR, enseigne=("e1", 1, 3), bas=librairie, g=4, tuile=AR))
G_ = dict(mitoyenne_f1=dict(F1, te=SABLE, volet=BORDEAUX, tp=BORDEAUX), mitoyenne_f1b=dict(F1, te=LILAS, volet=BLANC, tp=BLEU, g=1, tuile=AR), mitoyenne_f1c=dict(F1, te=TURQ if 0 else BLANC, volet=TURQ, tp=TURQ, g=2, bandeau=True), mitoyenne_f2=dict(F2, te=PAILLE, volet=BRUN, tp=BRUN), mitoyenne_f2b=dict(F2, te=ROSE, volet=GRIS, tp=GRIS, g=1), mitoyenne_f2c=dict(F2, te=AMANDE, volet=VERT, tp=VERT, g=2, tuile=TU))
PIECES = {}
for n, c in D_.items(): c["butin"] = []; PIECES[n] = dict(vieux="maison", f=(lambda c: lambda B: mitoyenne(B, c))(c), pied=(-c["W"] / 2, -5.4, c["W"] / 2, 5.4), butin=c["butin"], plus=dict(marge=2.5))
for n, c in G_.items(): PIECES[n] = dict(vieux="maison", f=(lambda c: lambda B: clos(B, c))(c), pied=(-c["W"] / 2, -5.4, c["W"] / 2, 5.4), plus=dict(marge=2.5))
cp = dict(te=CREME, volet=BLEU, tp=BLEU, butin=[]); PIECES["porche_village"] = dict(vieux="maison", f=lambda B: porche(B, cp), pied=(-3., -5.4, 3., 5.4), butin=cp["butin"], plus=dict(marge=2.5))
