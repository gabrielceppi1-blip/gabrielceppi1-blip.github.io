"""Camp Valtour, the houses: barracks of three floors, huts, bunkers. Same rooms, doors, stairs as before; own walls, own things."""
from bases import *
import json as _j
AC = _j.load(open(ICI + "/actifs.json")); EN = "ind_enduit"; LAME = "ind_verre_wire glass"
def cloison(B, x0, y0, x1, y1, z, h, trous=(), ep=.13, t0=MACHINE, t1=CREME, bas=1.25, mat=EN):
    """An inside wall along x or y, doorways cut, two paints with a line between. trous: (u0, u1, height)."""
    if B.loin: return
    lx = abs(x1 - x0) > abs(y1 - y0); a0, a1 = (min(x0, x1), max(x0, x1)) if lx else (min(y0, y1), max(y0, y1)); c = y0 if lx else x0
    for s_ in (1, -1):
        if lx: r = R((0, c - ep / 2, 0), (1, 0, 0), (0, 0, 1)) if s_ > 0 else R((0, c + ep / 2, 0), (-1, 0, 0), (0, 0, 1))
        else: r = R((c + ep / 2, 0, 0), (0, 1, 0), (0, 0, 1)) if s_ > 0 else R((c - ep / 2, 0, 0), (0, -1, 0), (0, 0, 1))
        u0, u1 = (a0, a1) if s_ > 0 else (-a1, -a0); T = [((q[0], q[1]) if s_ > 0 else (-q[1], -q[0])) + (z, z + q[2]) for q in trous]
        B.nappe(r, u0, u1, z, z + bas, mat, t0, "plat", T, rangs=(z,), pas=1.3); B.nappe(r, u0, u1, z + bas, z + h, mat, t1, "plat", T, rangs=(z + bas,), pas=1.3)
        X = sorted([u0, *[v for q in T for v in q[:2]], u1]); B.pres and [B.boite(r, X[i], X[i + 1], z, z + .10, 0, .015, PE, "Y Z", SOMBRE) for i in range(0, len(X), 2) if X[i + 1] - X[i] > .05]
        if s_ > 0:
            for q in T: B.tableau(r, *q, ep, PE, SOMBRE, False); B.pres and [B.cadre(r if g else R(r.p(0, 0, -ep), -r.x, r.y), *(q[:2] if g else (-q[1], -q[0])), q[2], q[3], .06, .02, PE, SOMBRE) for g in (1, 0)]
            for i in range(0, len(X), 2): B.bloc(r, X[i], X[i + 1], z, z + h, -ep, 0, "xXyYzZ")
            for q in T: B.bloc(r, q[0], q[1], q[3], z + h, -ep, 0)
def interieur(B, r, a0, a1, z0, z1, T, ep, t0=MACHINE, t1=CREME, bas=1.25, mat=EN):
    """The inner face of an outside wall, two paints."""
    if B.loin: return
    B.nappe(r, a0, a1, z0, z0 + bas, mat, t0, "plat", T, dz=-ep, envers=True, rangs=(z0,), pas=1.3); B.nappe(r, a0, a1, z0 + bas, z1, mat, t1, "plat", T, dz=-ep, envers=True, rangs=(z0 + bas,), pas=1.3)
def plafonnier(B, x, y, z, f=.9, col=(1., .84, .62), port=9.):
    B.lampes.append((x, y, z - .20, tuple(c * f for c in col), port, False))
    if B.loin: return
    B.tour((x, y, z - .14), [(0, -.05), (.13, -.04), (.17, .02), (.17, .05)], LA_, 12); B.tour((x, y, z - .10), [(.19, 0), (.19, .10)], PE, 12, SOMBRE)
def bloc_mur(B, r, a0, a1, z0, z1, T, ep):
    """What stops people in a wall with openings."""
    T = [q for q in T if q[3] - q[2] > 1.95]; pg = sorted(q for q in T); Zc = [z0] + sorted({v for q in T for v in q[2:]}) + [z1]; X = sorted({a0, a1, *[v for q in T for v in q[:2]]})
    for i in range(len(X) - 1):
        m = (X[i] + X[i + 1]) / 2; cut = sorted((q[2], q[3]) for q in T if q[0] < m < q[1]); u = z0
        for c0, c1 in cut + [(z1, z1)]:
            if c0 - u > .02: B.bloc(r, X[i], X[i + 1], u, c0, -ep, 0)
            u = max(u, c1)
def caserne(B, mur=BC, tb=0):
    c, ep, F0 = 6., .24, (.15, 3.15, 6.15, 9.15); F = dict(s=R((0, -c, 0), (1, 0, 0), (0, 0, 1)), n=R((0, c, 0), (-1, 0, 0), (0, 0, 1)), e=R((c, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-c, 0, 0), (0, -1, 0), (0, 0, 1))); lo = lambda k, a, b: (a, b) if k in "se" else (-b, -a); B.k_mil = True
    W = [(-5.5, -3.45), (-2.5, -.45), (.45, 2.5), (3.45, 5.5)]; FN = []
    for i in range(3):
        z = F0[i] + .48
        for k, L in (("s", W if i else [W[0], W[1], W[3]]), ("n", [W[0], W[2], W[3]] if i else [W[0], W[3]]), ("e", [W[0], (-2.85, -1.7), W[3]]), ("w", [W[0], (-1.3, -.15), W[3]])): FN += [(k, a, b, z, z + 1.72) for a, b in L]
    DO = [(k, .92, 2.08, .15, 2.35) for k in "sn"]; B.dedans.append((-c + .1, -c + .1, c - .1, c - .1, 0, 9.05))
    for k, r in F.items():
        T = [(*lo(k, q[1], q[2]), q[3], q[4]) for q in FN + DO if q[0] == k]; Pil = [-5.86, -2.98, -.0, 2.98, 5.86]
        if B.loin: B.nappe(r, -c, c, -1.5, 10.0, mur, tb); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T]; [B.boite(r, -c, c, z - .22, z + .10, 0, .06, BE, "yYZ") for z in F0[1:]]; continue
        B.nappe(r, -c, c, .55, 9.15, mur, tb, "plat", T, rangs=(.55, 1.4, 3., 4.4, 6., 7.4), pas=1.1); B.nappe(r, -c, c, -1.5, .55, BE, 0, "plat", [q for q in T if q[2] < .3], dz=.07, rangs=(-1.5, 0, .25), pas=1.2); B.boite(r, -c, c, .52, .56, 0, .075, BE, "Y") if 0 else None
        for i in range(3): interieur(B, r, -c + ep, c - ep, F0[i], F0[i] + 2.86, T, ep)
        # frame of concrete: posts between the windows, belts at the floors, parapet with its cap
        for u in Pil:
            if any(q[0] - .2 < u < q[1] + .2 and q[2] < 1 for q in T): continue
            B.boite(r, u - .18, u + .18, .55, 9.15, 0, .10, BE, "xXZ")
        for z in F0[1:]: B.boite(r, -c - .10, c + .10, z - .24, z + .10, -.02, .12, BE, "xXyYZ")
        B.nappe(r, -c, c, 9.15, 10.0, BE, 0, "plat", rangs=(9.15,), pas=2.); B.nappe(r, -c, c, 9.15, 10.0, BE, 0, "plat", dz=-.22, envers=True, rangs=(9.15,), pas=2.); B.boite(r, -c - .06, c + .06, 9.96, 10.08, -.28, .08, BE, "xXyYzZ")
        bloc_mur(B, r, -c, c, -1.5, 10.0, T, ep)
        for q in T:
            B.tableau(r, *q, ep, BE, 0, q[2] > .3)
            if q[2] > .3: B.fenetre(r, *q, 2 if q[1] - q[0] < 1.5 else 4, 3, t=CREME if tb else OLIVE, prof=.12, casse=.07); B.boite(r, q[0] - .1, q[1] + .1, q[3], q[3] + .16, -.02, .05, BE, "xXyYZ")
        for a, k2, w, h0, h1 in ((-3., "noir", 1.4, 7.2, 8.9), (2.96, "rouille2", .8, 4.4, 5.9), (.1, "noir", 1.2, 1.2, 2.9) if k in "ew" else (5.8, "rouille2", .5, 1., 2.6)): B.signe(r, k2, a - w / 2, a + w / 2, h0, h1, .104)
    # entrances: slab, step, canopy, lamp, sign
    for k in "sn":
        r = F[k]; a0, a1 = lo(k, .92, 2.08); m = (a0 + a1) / 2; B.boite(r, m - .9, m + .9, -.6, .13, 0, .80, BE, "xXyYZ"); B.boite(r, m - .75, m + .75, -.6, -.02, .8, 1.15, BE, "xXYZ"); B.boite(r, m - 1.0, m + 1.0, 2.62, 2.74, 0, 1.0, BE, "xXyYZ"); B.cadre(r, a0, a1, .15, 2.35, .08, .05, PE, SOMBRE); B.bute([r.p(m - .9, -.45, 1.5), r.p(m + .9, -.45, 1.5), r.p(m + .9, -.01, .8), r.p(m - .9, -.01, .8)]); B.bute([r.p(m - .9, -.01, .8), r.p(m + .9, -.01, .8), r.p(m + .9, .15, 0.02), r.p(m - .9, .15, 0.02)]); B.bute([r.p(a0, .15, .05), r.p(a1, .15, .05), r.p(a1, .15, -.3), r.p(a0, .15, -.3)]); B.hublot(r, m - 1.1 if k == "s" else m + 1.1, 2.1); B.bloc(r, m - 1.0, m + 1.0, 2.62, 2.74, 0, 1.0)
        B.pres and [B.barre(r.p(m + e * .92, 2.68, .92), r.p(m + e * .92, 3.5, .02), r.x, .03, .03, PE, SOMBRE, False) for e in (-1, 1)]
    B.panneau(F["s"], "camp", -1.5, 3.02, 4.6, SOMBRE, .14); B.panneau(F["s"], "ecusson", 4.5, 2.74, .5, OLIVE, .13) if 0 else None; B.panneau(F["w"], "zone", 2.3, 2.75, 2.4, GRIS, .12) if 0 else None
    # floors with the stairwell, ceilings
    esc = (-2.7, 2.5, 4.6, 5.78); B.dalle(-c + .1, -c + .1, c - .1, c - .1, .15, DA)
    for i in (1, 2, 3):
        z = F0[i]; H = [(esc[0], esc[1], esc[2], esc[3])]; m_ = (PL if i < 3 else BU)
        if B.loin: B.boite(SOL, -c, c, -c, c, z - .1, z, BU, "Z") if i == 3 else None; continue
        B.nappe(R((0, 0, z), (1, 0, 0), (0, 1, 0)), -c + .1, c - .1, -c + .1, c - .1, m_, 0, "plat", H, rangs=tuple(np.linspace(-c, c, 9)), pas=1.3); B.nappe(R((0, 0, z - .14), (1, 0, 0), (0, 1, 0)), -c + .1, c - .1, -c + .1, c - .1, EN, CREME, "plat", H, envers=True, rangs=tuple(np.linspace(-c, c, 7)), pas=1.8)
        for x0, x1, y0, y1 in ((-c, c, -c, 4.6), (-c, esc[0], 4.6, c), (esc[1], c, 4.6, c)): B.bute([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]); B.bute([(x0, y1, z - .14), (x1, y1, z - .14), (x1, y0, z - .14), (x0, y0, z - .14)])
        B.boite(SOL, esc[0], esc[1], 4.54, 4.6, z - .24, z + .06, PE, "xXyYzZ", SOMBRE); B.boite(SOL, esc[1], esc[1] + .06, 4.6, 5.78, z - .24, z + .004, PE, "xXyYzZ", SOMBRE); B.boite(SOL, esc[0] - .06, esc[0], 4.6, 5.78, z - .24, z + .004, PE, "xXyYzZ", SOMBRE)
        if i == 3: B.garde([(esc[0], 4.57, z), (esc[1], 4.57, z)], 1.05, JAUNE); B.garde([(esc[0], 4.57, z), (esc[0], 5.75, z)], 1.05, JAUNE)
    for i in range(3): B.escalier((-2.7, 5.19, F0[i]), (1, 0), 5.2, 3.0, 1.12, JAUNE, SOMBRE, marche=.20, gardes=(0, 1), dessous=i == 0)
    if B.loin: toit_caserne(B); return
    # rooms: ground floor (guard, workshop, mess), first floor (two dormitories, wash room, common room), second floor (map room, captain, radio)
    cloison(B, -5.76, 1.265, 5.76, 1.265, .15, 2.86, [(-.55, .55, 2.15), (3.65, 4.75, 2.15)]); cloison(B, -.335, -5.76, -.335, 1.2, .15, 2.86, [(-1.95, -.85, 2.15)])
    for i in (1, 2): z = F0[i]; cloison(B, -5.76, -.735, 5.76, -.735, z, 2.86, [(-3.95, -2.85, 2.15), (2.85, 3.95, 2.15)]); cloison(B, .065, -5.76, .065, -.8, z, 2.86, [(-2.55, -1.45, 2.15)] if i == 1 else [(-4.95, -3.85, 2.15)]); cloison(B, -4.035, -.67, -4.035, 3.2, z, 2.86, [(1.15, 2.25, 2.15)]); cloison(B, -5.76, 3.265, -3.97, 3.265, z, 2.86)
    for x, y, i in ((1.4, -3.4, 0), (4.4, -1., 0), (-3.1, -3.6, 0), (-3.1, -.4, 0), (-3.6, 2.9, 0), (3., 2.9, 0), (-2.9, -3.2, 1), (2.9, -3.2, 1), (-5., 1.2, 1), (-.6, 2., 1), (3.9, 2., 1), (-2.9, -3.2, 2), (2.9, -3.2, 2), (-5., 1.2, 2), (-1.4, 1.8, 2), (3.4, 1.8, 2)): plafonnier(B, x, y, F0[i] + 2.86)
    z = .15; ch = lambda x, y, z, a, **k: caisse(B, x, y, z, a, **k)
    # guard room
    comptoir = lambda: (B.boite(SOL, 2.95, 3.65, -4.6, -1.6, z, 1.12, BO, "xXyYZ", OLIVE), B.boite(SOL, 2.87, 3.73, -4.7, -1.5, 1.12, 1.17, PL, "xXyYzZ", fil="y"), B.bloc(SOL, 2.9, 3.7, -4.65, -1.55, z, 1.17, "xXyYZ")); B.couche = "meuble"; comptoir(); B.couche = "near"
    table(B, 5.3, -4.0, z, -90, 1.7, .75); chaise(B, 4.45, -3.9, z, 90); casiers(B, 5.48, -.75, z, -90, 2, OLIVE); fi = R((-.27, 0, 0), (0, 1, 0), (0, 0, 1)); B.panneau(fi, "tableau", -3.9, 1.65, 1.5, BRUN, .02); B.panneau(fi, "affiche4" if 0 else "ecusson", .35, 1.7, .5, OLIVE, .015); B.boite(SOL, -.2, .25, -4.9, -2.9, z + .40, z + .46, PL, "xXyYzZ", fil="y"); [B.boite(SOL, -.12, .18, y - .03, y + .03, z, z + .40, PE, "xXyY", SOMBRE) for y in (-4.7, -3.1)]; B.bloc(SOL, -.2, .25, -4.9, -2.9, z, z + .46, "xXyYZ"); B.boite(sols(3.3, -2.1, 1.17), -.25, .25, -.15, .15, 0, .24, PE, "xXyYZ", OLIVE)
    # workshop of the armourer
    etabli(B, -5.38, -2.45, z, 90, 2.2, .7, OLIVE); etagere(B, -5.45, .55, z, 90, .95, .5, 1.9, 4, OLIVE); etagere(B, -.72, -4.25, z, -90, 2.1, .5, 2.0, 5, OLIVE); ch(-3.0, -2.9, z, 90, w=1.7, d=.9, h=.42, t=OLIVE, k="ecusson"); ch(-2.0, -3.1, z, 90, w=1.0, d=.5, h=.48, t=OLIVE); ch(-2.0, -3.1, z + .48, 90, w=1.0, d=.5, h=.48, t=OLIVE); ch(-4.4, -5.3, z, 0, w=1.7, d=.9, h=.42, t=OLIVE); fut(B, -3.0, -5.42, z, OLIVE); ch(-.8, .55, z, 90, w=1., d=.5, h=.5)
    # mess
    for x in (-4.75, -2.6): table(B, x, 2.95, z, 0, 1.8, .8, .78); [(B.couche.__len__(), banc(B, x, y, z)) for y in (2.25, 3.65)]
    B.couche = "meuble"; B.boite(SOL, 5.1, 5.74, 1.45, 3.4, z, z + .90, PE, "xXyYZ", CREME); B.boite(SOL, 5.06, 5.75, 1.42, 3.45, z + .90, z + .95, FE, "xXyYzZ"); B.tour((5.4, 2.1, z + .95), [(.17, 0), (.17, .24), (.18, .25), (0, .26)], FE, 14); B.tour((5.4, 2.8, z + .95), [(.13, 0), (.13, .16), (0, .17)], PE, 14, ROUGE); B.boite(SOL, 4.9, 5.7, 1.5, 3.3, 2.1, 2.5, PE, "xXyYz", GRIS); B.couche = "near"; B.bloc(SOL, 5.06, 5.75, 1.42, 3.45, z, z + .95, "xXyYZ"); casiers(B, 2.7, 1.66, z, 180, 2, CREME, 1.9); table(B, 5.35, 4.7, z, -90, 1.1, .6)
    fm = R((0, 1.33, 0), (-1, 0, 0), (0, 0, 1)); fm = R((0, 1.33, 0), (-1, 0, 0), (0, 0, 1)); B.panneau(fm, "affiche3", 1.6, 1.8, .5, CREME, .01)
    # dormitories
    z = 3.15
    for x, y, a in ((-4.55, -3.05, 90), (-4.55, -4.75, 90), (4.75, -3.05, -90), (4.75, -4.75, -90)): lit(B, x, y, z, a, True, OLIVE, OLIVE)
    for x, y, a in ((-1.05, -4.75, -90), (1.2, -4.75, 90)): lit(B, x, y, z, a, True, OLIVE, BRUN if x > 0 else OLIVE)
    casiers(B, -1.45, -1.08, z, 0, 6, OLIVE); casiers(B, 1.35, -1.08, z, 0, 5, OLIVE); [ch(x, y, z, a, w=.85, d=.45, h=.42, t=OLIVE, k="ecusson") for x, y, a in ((-3.05, -5.3, 0), (3.05, -5.3, 0), (5.45, -1.6, 90), (-5.45, -1.6, 90))]; table(B, -2.9, -3.7, z, 0, .8, .55, .6)
    # wash room
    B.couche = "meuble"
    for i in (1, 2):
        zf = F0[i]; f = R((-5.76, 0, 0), (0, 1, 0), (0, 0, 1)); B.nappe(f, -.65, 3.2, zf, zf + 1.6, PE, CIEL, "plat", dz=.012, rangs=(zf,), pas=1.4)
        for y in (.2, .95): B.boite(SOL, -5.75, -5.32, y - .25, y + .25, zf + .72, zf + .88, PE, "xXyYzZ", CREME); B.tube([(-5.62, y, zf + .88), (-5.62, y, zf + 1.05), (-5.50, y, zf + 1.05)], .014, FE, 6); B.boite(SOL, -5.75, -5.735, y - .22, y + .22, zf + 1.25, zf + 1.8, FE, "xXyYzZ"); B.bloc(SOL, -5.75, -5.32, y - .25, y + .25, zf, zf + .9, "xXyYZ")
        for y in (1.95, 2.8): B.tour((-5.35, y, zf), [(.12, 0), (.14, .2), (.21, .38), (.22, .42), (.05, .42)], PE, 14, CREME); B.boite(SOL, -5.74, -5.55, y - .2, y + .2, zf + .5, zf + .95, PE, "xXyYzZ", CREME); B.bloc(SOL, -5.74, -5.15, y - .22, y + .22, zf, zf + .45, "xXyYZ")
        B.boite(SOL, -5.74, -4.95, 2.34, 2.38, zf + .15, zf + 1.9, PE, "xXyYzZ", OLIVE); B.bloc(SOL, -5.74, -4.95, 2.34, 2.38, zf, zf + 1.9)
    B.couche = "near"
    # common room, stores, radio, maps
    table(B, -.6, 2.0, z, 0, 1.2, 1.2); [chaise(B, x, y, z, a) for x, y, a in ((-.6, 1.05, 180), (-1.55, 2., -90), (.35, 2., 90), (-.6, 2.95, 0))]; canape(B, 3.9, 3.55, z, 0, 2.4); table(B, 3.9, 2.3, z, 0, 1.2, .6, .42); canape(B, 2.0, 2.1, z, 90, 1.0); etagere(B, 1.55, -.42, z, 180, 1.3, .4, 1.9, 5, BRUN); B.panneau(R((0, -.67, 0), (-1, 0, 0), (0, 0, 1)), "tableau", 1.5, z + 1.5, 1.4, BRUN, .02); table(B, 4.7, -.35, z, 180, 1.4, .5, .6); B.boite(sols(4.7, -.38, z + .6, 180), -.3, .3, -.2, .2, 0, .42, PE, "xXyYZ", SOMBRE) if B.pres else None; ch(-5.0, 3.75, z, 0, w=1., d=.5, h=.5); casiers(B, -5.5, 5.1, z, 90, 2, OLIVE)
    z = 6.15; table(B, 3.0, -3.3, z, 90, 2.4, 1.2); B.couche = "meuble"; B.signe(sols(3.0, -3.3, z + .765, 90), "carte", -1.05, 1.05, -.52, .52, .003); B.couche = "near"; [chaise(B, x, y, z, a) for x in (2.05, 3.95) for y in (-4.1, -3.3, -2.5) for a in [(-90 if x < 3 else 90)]]; fe = R((5.76, 0, 0), (0, -1, 0), (0, 0, 1)); B.panneau(fe, "carte", 3.1 - .8, z + 1.75, 1.5, SOMBRE, .02) if 0 else B.panneau(R((0, -.80, 0), (1, 0, 0), (0, 0, 1)), "carte", 1.5, z + 1.7, 1.7, SOMBRE, .02); etagere(B, 5.2, -1.1, z, 0, .9, .4, 1.6, 4, OLIVE)
    table(B, -3.6, -3.4, z, 90, 1.7, .8); chaise(B, -4.5, -3.4, z, -90); [chaise(B, -2.5, y, z, 90) for y in (-3.9, -2.8)]; casiers(B, -1.35, -1.08, z, 0, 3, OLIVE); etagere(B, -4.95, -1.05, z, 0, 1.2, .4, 1.8, 5, BRUN); B.panneau(R((.0, 0, 0), (0, -1, 0), (0, 0, 1)), "ecusson", 2.3, z + 1.7, .7, OLIVE, .02)
    pupitre(B, .1, -.28, z, 180, 2.4, OLIVE); [chaise(B, x, .55, z, 0) for x in (-.5, .7)]; etagere(B, 2.0, -.42, z, 180, 1.1, .4, 1.9, 5, OLIVE); table(B, .7, 2.6, z, 0, 1.6, .8); table(B, 4.4, 2.6, z, 0, 1.4, .8); [chaise(B, 4.4, y, z, a) for y, a in ((1.8, 180), (3.4, 0))]; ch(1.3 - .9, 2.6, z + .76, 0, w=.5, d=.4, h=.25, t=OLIVE, bute=False); fut(B, -5.3, 3.75, z, OLIVE); fut(B, -5.35, 4.4, z, OLIVE); groupe(B, -5.1, 5.2, z)
    toit_caserne(B)
    fw = R((0, 5.76, 0), (1, 0, 0), (0, 0, 1)); [extincteur(B, R((-.40, 0, 0), (0, -1, 0), (0, 0, 1)), .35, .15 + .75)]
    B.tuyau([(-5.7, 4.2, .15), (-5.7, 4.2, 9.0)], .045, PE, CREME, brides=False)
def toit_caserne(B):
    z = 9.15; B.boite(SOL, -4.9, -3.3, -4.6, -2.8, z + .55, z + 1.95, PE, "xXyYzZ", GRIS); [B.boite(SOL, x - .05, x + .05, y - .05, y + .05, z, z + .55, PE, "xXyY", SOMBRE) for x in (-4.8, -3.4) for y in (-4.5, -2.9)]; B.bloc(SOL, -4.9, -3.3, -4.6, -2.8, z, z + 1.95, "xXyYzZ"); B.tube([(4.6, 3.6, z), (4.6, 3.6, z + 5.2)], .035, PE, 6, SOMBRE); B.bloc(SOL, 4.5, 4.7, 3.5, 3.7, z, z + 5, "xXyY")
    if B.pres:
        [B.tube([(4.6 - e, 3.6, h), (4.6 + e, 3.6, h)], .014, PE, 5, SOMBRE) for h, e in ((13.4, .8), (13.9, .6), (14.2, .4))]; [B.cable((4.6, 3.6, z + 4.4), p, 0, .007) for p in ((5.7, 5.7, z + .9), (2.6, 3., z), (5.7, 1., z + .9))]; B.boite(SOL, .6, 1.9, -4.4, -3.4, z, z + .9, PE, "xXyYZ", CREME); [B.boite(SOL, .7 + k * .12, .76 + k * .12, -4.41, -4.40, z + .15, z + .75, PE, "yZX", SOMBRE) for k in range(10)]; B.tour((1.25, -3.9, z + .9), [(.36, 0), (.36, .05), (.30, .06), (0, .06)], PE, 16, SOMBRE); B.bloc(SOL, .6, 1.9, -4.4, -3.4, z, z + .95, "xXyYZ")
        for x, y in ((-1.4, .6), (3.4, -.6)): B.tour((x, y, z), [(.16, 0), (.16, .5), (.26, .52), (.20, .66), (0, .72)], ON, 10); B.bloc(SOL, x - .2, x + .2, y - .2, y + .2, z, z + .7, "xXyYZ")
        B.au_sol("huile1", 2., 1.6, 4., 3., 20, z + .005, .004, "ind_flaque"); B.au_sol("fissure", -2., -1., 4., 3., 60, z + .005)
        mur_sacs(B, [(3.0, -5.45), (5.4, -5.45)], .95, z, couche="near"); mur_sacs(B, [(-5.45, 1.2), (-5.45, 3.6)], .95, z, couche="near")
@M
def banc(B, x, y, z, L=1.8, a=0):
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -L / 2, L / 2, -.14, .14, .42, .46, PL, "xXyYzZ", fil="x"); [B.boite(r, u - .02, u + .02, -.12, .12, 0, .42, PE, "xXyY", SOMBRE) for u in (-L / 2 + .15, L / 2 - .15)]; B.bloc(r, -L / 2, L / 2, -.14, .14, 0, .46, "xXyYZ")
@M
def canape(B, x, y, z, a=0, L=2., t=BRUN):
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -L / 2, L / 2, -.42, .42, .10, .36, TI, "xXyYz", t); n = max(1, round(L / .8)); [B.boite(r, -L / 2 + .14 + k * (L - .28) / n, -L / 2 + .14 + (k + 1) * (L - .28) / n - .015, -.44, .22, .34, .48, TI, "xXyYZ", t, ch=.04) for k in range(n)]; B.boite(r, -L / 2, L / 2, .20, .44, .36, .82, TI, "xXyYZ", t, ch=.05); [B.boite(r, u, u + .16, -.44, .44, .10, .62, TI, "xXyYZ", t, ch=.04) for u in (-L / 2 - .02, L / 2 - .14)]; B.bloc(r, -L / 2, L / 2, -.44, .44, 0, .48, "xXyYZ"); B.bloc(r, -L / 2, L / 2, .2, .44, .48, .82, "xXyYZ")
@M
def groupe(B, x, y, z, a=0, t=ROUGE):
    """A small generator in its frame of tube."""
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -.28, .28, -.18, .18, .12, .42, PE, "xXyYzZ", SOMBRE); B.boite(r, -.30, .10, -.2, .2, .42, .62, PE, "xXyYzZ", t); B.tube([r.p(.30, 0, .30), r.p(.42, 0, .30)], .13, PE, 10, GRIS, bouts=True)
    if B.pres: [B.tube([r.p(-.45, v, .02), r.p(-.45, v, .68), r.p(.45, v, .68), r.p(.45, v, .02), r.p(-.45, v, .02)], .016, PE, 5, SOMBRE) for v in (-.25, .25)]; [B.tube([r.p(u, -.25, h), r.p(u, .25, h)], .016, PE, 5, SOMBRE) for u in (-.45, .45) for h in (.02, .68)]
    B.bloc(r, -.47, .47, -.27, .27, 0, .7, "xXyYZ")
# ---------- hut ----------
def baraque(B, mat=BO, t=OLIVE, tt=0, num=4):
    """A hut of planks, 21 x 6 m: office, common room, dormitory for eight. Roof of waves, stove pipe, sandbags at the feet."""
    X, Y, z0, he, hr, ep = 10.5, 3., .15, 2.95, 4.25, .22; F = dict(s=R((0, -Y, 0), (1, 0, 0), (0, 0, 1)), n=R((0, Y, 0), (-1, 0, 0), (0, 0, 1)), e=R((X, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-X, 0, 0), (0, -1, 0), (0, 0, 1))); lo = lambda k, a, b: (a, b) if k in "se" else (-b, -a); B.k_mil = True; B.dedans.append((-X + .1, -Y + .1, X - .1, Y - .1, 0, he))
    z1, z2 = .62, 2.32; FEN = [("s", a, b, z1, z2) for a, b in ((-10.05, -7.95), (-4.05, -1.95), (-.58, .48), (1.95, 4.05), (7.95, 10.05))] + [("n", a, b, z1, z2) for a, b in ((-10.05, -7.95), (-4.05, -1.95), (1.95, 4.05), (7.95, 10.05))] + [("e", .9, 2.0, z1, z2), ("w", 1.0, 2.1, z1, z2)]; DO = [("s", -6.58, -5.42, z0, 2.35), ("s", 5.42, 6.58, z0, 2.35), ("n", -.58, .58, z0, 2.35)]; pt = (hr - he) / (Y + .45)
    for k, r in F.items():
        a0, a1 = (-X, X) if k in "sn" else (-Y, Y); T = [(*lo(k, q[1], q[2]), q[3], q[4]) for q in FEN + DO if q[0] == k]; H = he + pt * .45 if k in "sn" else (lambda a: he + pt * (Y + .45 - abs(a)) - .03)
        if B.loin: B.nappe(r, a0, a1, -1.5, he if k in "sn" else he, mat, t); k in "ew" and B.face(r, [(-Y, he), (Y, he), (0, hr)], mat, t); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T]; continue
        B.nappe(r, a0, a1, .22, H, mat, t, "tole" if mat == TO else "plat", T, rangs=(.22, .8, 2.), pas=1.2, amp=.02); B.nappe(r, a0, a1, -1.5, .22, BE, 0, "plat", [q for q in T if q[2] < .3], dz=.03, rangs=(-1.5, 0), pas=1.5); interieur(B, r, a0 + ep, a1 - ep, z0, he, T, ep, MACHINE if t == OLIVE else BLEU); bloc_mur(B, r, a0, a1, -1.5, he + .1, T, ep); k in "ew" and B.bute([r.p(-Y, he, 0), r.p(Y, he, 0), r.p(0, hr, 0)])
        if mat != TO and B.pres: [B.boite(r, u - .02, u + .02, .22, H((u)) if callable(H) else H, 0, .022, mat, "xXZ", t, "y") for u in np.arange(a0 + .35, a1 - .1, .62) if not any(q[0] - .12 < u < q[1] + .12 for q in T)]
        [B.boite(r, u, u + .12, .1, he + .1, 0, .035, mat if mat != TO else PE, "xXZ", CREME if mat != TO else SOMBRE, "y") for u in (a0, a1 - .12)]
        for q in T:
            B.tableau(r, *q, ep, PE, CREME, q[2] > .3); B.cadre(r, *q, .10, .035, BO, CREME, bas=False)
            if q[2] > .3: B.fenetre(r, *q, 2 if q[1] - q[0] < 1.5 else 4, 2, t=CREME, prof=.10, casse=.06, appui=BO); [B.boite(r, *b_, q[2] - .05, q[3] + .05, .035, .06, BO, "xXyYZ", BRUN, "y") for b_ in ((q[0] - .62, q[0] - .11), (q[1] + .11, q[1] + .62))] if q[1] - q[0] > 1.5 else None
    for sg in (-1, 1):
        l = math.hypot(Y + .45, hr - he); r = R((0, sg * (Y + .45), he), (-sg, 0, 0), N3(V3(0, -sg * (Y + .45), hr - he))); B.nappe(r, -X - .4, X + .4, 0, l, ON, 0, "onde", rangs=(0, 1.8)); B.loin or (B.nappe(r, -X - .4, X + .4, 0, l, PL, 0, "plat", dz=-.05, envers=True, rangs=(0,), pas=1.6), B.tube([r.p(-X - .4, -.05, -.05), r.p(X + .4, -.05, -.05)], .06, ON, 7, 0, a0=math.pi / 2, a1=1.5 * math.pi, ref=(0, 0, 1)), [B.boite(r, u, u + .04, 0, l, -.16, .04, BO, "xXyYZz", CREME, "y") for u in (-X - .42, X + .38)]); B.bute([r.p(-X - .4, 0), r.p(X + .4, 0), r.p(X + .4, l), r.p(-X - .4, l)]); B.bute([r.p(-X - .4, l, -.05), r.p(X + .4, l, -.05), r.p(X + .4, 0, -.05), r.p(-X - .4, 0, -.05)])
        B.pres and [B.barre(r.p(u, 0, -.10), r.p(u, l, -.10), r.z, .06, .10, PO, 0, False) for u in np.arange(-X, X + .1, 1.75)]
    B.loin or B.tube([(-X - .4, 0, hr), (X + .4, 0, hr)], .09, ON, 8, 0, a0=-math.pi / 2, a1=math.pi / 2, ref=(0, 0, 1))
    if B.loin: return
    B.dalle(-X + .1, -Y + .1, X - .1, Y - .1, z0, PL, 1.2); B.nappe(R((0, 0, he - .02), (1, 0, 0), (0, 1, 0)), -X + .1, X - .1, -Y + .1, Y - .1, EN, CREME, "plat", envers=True, rangs=tuple(np.linspace(-Y, Y, 4)), pas=1.6); B.bute([(-X, Y, he - .02), (X, Y, he - .02), (X, -Y, he - .02), (-X, -Y, he - .02)])
    [cloison(B, x, -2.78, x, 2.78, z0, he - z0 - .02, [(-.65, .45, 2.15)], t0=MACHINE if t == OLIVE else BLEU) for x in (-5.035, 2.965)]; [plafonnier(B, x, 0, he - .02, .85) for x in (-7.6, -3., .6, 5.2, 8.6)]
    for k, a, b in (("s", -6.58, -5.42), ("s", 5.42, 6.58), ("n", -.58, .58)):
        r = F[k]; a0, a1 = lo(k, a, b); m = (a0 + a1) / 2; B.boite(r, m - .85, m + .85, .02, .13, .02, .80, PL, "xXyYZ", fil="x"); B.boite(r, m - .7, m + .7, -.15, -.04, .8, 1.15, PL, "xXyYZ", fil="x"); [B.boite(r, m + e * .8 - .05, m + e * .8 + .05, -1., .02, .1, .75, PO, "xXZ") for e in (-1, 1)]; B.bute([r.p(m - .85, -.45, 1.5), r.p(m + .85, -.45, 1.5), r.p(m + .85, -.01, .8), r.p(m - .85, -.01, .8)]); B.bute([r.p(m - .85, -.01, .8), r.p(m + .85, -.01, .8), r.p(m + .85, .15, .0), r.p(m - .85, .15, .0)]); B.bute([r.p(a0, .15, .02), r.p(a1, .15, .02), r.p(a1, .15, -.3), r.p(a0, .15, -.3)]); B.hublot(r, m + .95, 2.05); B.boite(r, m - .8, m + .8, 2.55, 2.60, 0, .85, ON, "xXyYzZ"); [B.barre(r.p(m + e * .72, 2.1, .03), r.p(m + e * .72, 2.55, .78), r.x, .04, .04, PO) for e in (-1, 1)]
    B.panneau(F["s"], "camp", -.0, 2.68, 2.6, SOMBRE, .03); B.signe(F["s"], f"n{num}", -7.35, -6.85, 1.2, 1.95, .03); B.signe(F["e"], f"n{num}", -1.4, -.7, 1.1, 2.1, .03); B.panneau(F["w"], "soin", -.2, 1.7, .6, VERT, .03) if num % 2 else None
    # stove: pipe through the roof; gas bottles, wood outside
    B.tube([(1.6, 2.2, 1.0), (1.6, 2.2, 5.0)], .07, PE, 8, NOIR); B.tour((1.6, 2.2, 5.0), [(.07, 0), (.14, .05), (.02, .18)], PE, 8, NOIR); B.tour((1.6, 2.2, z0), [(.26, 0), (.26, .06), (.30, .08), (.30, .78), (.20, .86), (.07, .88)], PE, 14, NOIR, ) ; B.bloc(SOL, 1.28, 1.92, 1.88, 2.52, z0, 1.1, "xXyYZ"); B.boite(SOL, 1.15, 2.05, 1.7, 2.75, z0, z0 + .03, BR, "xXyYZ")
    if B.pres: mur_sacs(B, [(-10.75, -2.9), (-10.75, 2.6)], .62, 0, couche="near", bute=True); [B.tube([(10.62 + .0, -2.2 + k * .34, .15), (11.02, -2.2 + k * .34, .15)], .0, FE, 3) for k in range(0)]; [B.tour((10.85, y, 0), [(.15, 0), (.15, .9), (.09, 1.02), (.04, 1.04), (.04, 1.12), (0, 1.12)], PE, 12, c) for y, c in ((-2.3, BLEU), (-1.95, BLEU), (-1.6, ROUGE))]; B.bloc(SOL, 10.6, 11.0, -2.5, -1.4, 0, 1.1, "xXyYZ")
    # office
    table(B, -8.6, .1, z0, -90, 1.8, .8); chaise(B, -9.5, .1, z0, -90); chaise(B, -7.6, .3, z0, 90); etagere(B, -6.45, 2.45, z0, 0, 2.1, .5, 2.0, 5, OLIVE); casiers(B, -5.4, -1.9, z0, -90, 3, OLIVE); caisse(B, -9.2, -2.3, z0, 0, 1.6, .8, .42, OLIVE, "ecusson"); B.panneau(R((-X + ep, 0, 0), (0, 1, 0), (0, 0, 1)), "carte", -1.0, 1.7, 1.7, SOMBRE, .02); B.panneau(R((-5.10, 0, 0), (0, -1, 0), (0, 0, 1)), "tableau", -1.45, 1.65, 1.3, BRUN, .02)
    # common room
    for x in (-3.5, -1.3): table(B, x, -1.8, z0, 0, 1.8, .8, .78); banc(B, x, -2.5, z0); banc(B, x, -1.1, z0)
    B.couche = "meuble"; B.boite(SOL, -4.93, -4.3, 1.2, 2.72, z0, 1.05, PE, "xXyYZ", CREME); B.boite(SOL, -4.94, -4.26, 1.18, 2.74, 1.05, 1.1, FE, "xXyYzZ"); B.tour((-4.6, 1.6, 1.1), [(.15, 0), (.15, .2), (0, .22)], FE, 12); B.couche = "near"; B.bloc(SOL, -4.94, -4.26, 1.18, 2.74, z0, 1.1, "xXyYZ"); table(B, -3.4, 2.42, z0, 0, 1.3, .55); etagere(B, -1.45, 2.5, z0, 0, 1.0, .42, 1.9, 5, OLIVE); table(B, 2.2, -1.9, z0, 90, 1.0, .8); chaise(B, 1.3, -1.8, z0, -90); extincteur(B, R((2.90, 0, 0), (0, -1, 0), (0, 0, 1)), -.95, .9)
    # dormitory
    for x in (4.55, 5.95, 7.35): lit(B, x, 1.75, z0, 0, True, OLIVE, OLIVE)
    lit(B, 9.65, 1.75, z0, 0, False, OLIVE, BRUN); caisse(B, 8.45, 2.45, z0, 0, .6, .45, .5, OLIVE); casiers(B, 3.35, -1.85, z0, 90, 4, OLIVE); table(B, 8.6, -1.2, z0, 0, 1.1, .7); [chaise(B, x, y, z0, a) for x, y, a in ((8.6, -.4, 0), (9.5, -1.2, 90), (8.6, -2., 180))]; caisse(B, 9.95, -2.3, z0, 90, .9, .5, .45, OLIVE, "ecusson"); caisse(B, 7.2, -2.45, z0, 0, .9, .45, .45, OLIVE)
# ---------- bunker ----------
OUT = [(-5.2, -3.0), (-3.85, -4.4), (3.85, -4.4), (5.2, -3.0), (5.2, 1.05), (2.0, 3.95), (-2.0, 3.95), (-5.2, 1.05)]; INN = [(-4.5, -2.75), (-3.55, -3.8), (3.55, -3.8), (4.5, -2.75), (4.5, .75), (1.7, 3.2), (-1.7, 3.2), (-4.5, .75)]
def bunker(B, neige=False, filet=True):
    """Eight sides of concrete 65 cm thick, buttresses, slits to the north, three double doors, roof loaded with earth and sandbags."""
    H, z0 = 3.16, 0.; n = 8; B.k_mil = True; top = 4.05
    ouv = {1: [(-1.25, 1.33, -.02, 2.9)], 7: [], 3: [(-2.70, -.45, -.02, 2.9)]}   # by side: s = side 1, e = 3, w = 7
    def cote(P, i): a, b = V3(*P[i], 0), V3(*P[(i + 1) % n], 0); L = np.linalg.norm(b - a); return a, (b - a) / L, L
    B.dedans += [(-4.45, -3.75, 4.45, .8, -.2, H), (-3., .7, 3., 2.1, -.2, H), (-1.7, 2., 1.7, 3.15, -.2, H)]
    for i in range(n):
        a, x, L = cote(OUT, i); r = R(a, x, (0, 0, 1)); ai, xi, Li = cote(INN, i); T, Ti = [], []
        if i == 1: T = [(-1.25 - a[0], 1.33 - a[0], -.3, 2.55)]; Ti = [(-1.25 - ai[0], 1.33 - ai[0], -.3, 2.55)]
        if i == 3: T = [(-2.72 - a[1], -.44 - a[1], -.3, 2.55)]; Ti = [(-2.72 - ai[1], -.44 - ai[1], -.3, 2.55)]
        if i == 7: T = [(a[1] - -.44, a[1] - -2.72, -.3, 2.55)]; Ti = [(ai[1] - -.44, ai[1] - -2.72, -.3, 2.55)]
        if i in (4, 5, 6): T = [(.75, L - .75, 1.42, 2.02)]; Ti = [(.45, Li - .45, 1.42, 2.02)]
        if B.loin: B.nappe(r, 0, L, -.4, top, BU); [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T]; continue
        B.nappe(r, 0, L, -1.2, top, BU, 0, "plat", T, rangs=(-1.2, 0, .5, 1.4, 2.4, 3.3), pas=1.0); ri = R(ai, xi, (0, 0, 1)); B.nappe(ri, 0, Li, z0, 1.2, BU, 0, "plat", Ti, envers=True, rangs=(0,), pas=1.1); B.nappe(ri, 0, Li, 1.2, H, EN, CREME, "plat", Ti, envers=True, rangs=(1.2,), pas=1.1); B.boite(r, -.06, L + .06, top - .12, top + .06, -.5, .10, BU, "xXyYZz"); B.pres and [B.boite(r, .02, L - .02, z, z + .03, -.012, -.002, "ind_noir", "Z") for z in ()]
        for q, qi in zip(T, Ti):                         # the depth of the openings joins the two faces
            P4 = [(q[0], qi[0], q[2], q[3]), (q[1], qi[1], q[2], q[3])]; e0, e1 = max(q[2], z0), q[3]
            for (u, v, lo_, hi_), g in zip(P4, (1, -1)): B.tri(BU, *(lambda Q: (Q, N3(np.cross(Q[1] - Q[0], Q[2] - Q[0])), np.array([(0, -lo_ / 2.5), (.3, -lo_ / 2.5), (.3, -hi_ / 2.5), (0, -hi_ / 2.5)])))(np.array([r.p(u, max(lo_, -.3), 0), ri.p(v, max(lo_, -.3), 0), ri.p(v, hi_, 0), r.p(u, hi_, 0)][::g])))
            for h_, g in ((e1, 1), *(((e0, -1),) if q[2] > .5 else ())): Q = np.array([r.p(q[0], h_, 0), r.p(q[1], h_, 0), ri.p(qi[1], h_, 0), ri.p(qi[0], h_, 0)][::-g]); B.tri(BU, Q, N3(np.cross(Q[1] - Q[0], Q[2] - Q[0])), Q[:, :2] / 2.5); B.bute(Q)
            [B.bute([r.p(u, max(lo_, -.3), 0), ri.p(v, max(lo_, -.3), 0), ri.p(v, hi_, 0), r.p(u, hi_, 0)][::g]) for (u, v, lo_, hi_), g in zip(P4, (1, -1))]
            if q[2] > .5: B.boite(r, q[0] - .12, q[1] + .12, q[3], q[3] + .16, 0, .14, BU, "xXyYZ"); B.boite(r, q[0] - .1, q[1] + .1, q[2] - .10, q[2], 0, .08, BU, "xXyYZ")
        for R_, T_, L_, g in ((r, T, L, 1), (ri, Ti, Li, -1)):
            X_ = sorted({0., L_, *[v for q in T_ for v in q[:2]]})
            for u0, u1 in zip(X_[:-1], X_[1:]):
                m = (u0 + u1) / 2; u = -1.2
                for c0, c1 in sorted((q[2], q[3]) for q in T_ if q[0] < m < q[1]) + [(top, top)]: c0 - u > .02 and B.bute([R_.p(u0, u), R_.p(u1, u), R_.p(u1, c0), R_.p(u0, c0)][::g]); u = max(u, c1)
        for a_, k, w, h0, h1 in ((L * .22, "noir", 1.0, 1.9, 3.9), (L * .80, "rouille2", .7, 2.1, 3.9)): (not T or i > 3) and i not in (7,) and B.signe(r, k, a_ - w / 2, a_ + w / 2, h0, h1, .006)
        i in (0, 2, 5) and B.signe(r, "fissure", L * .2, L * .2 + 1.8, .4, 1.7, .006)
    # buttresses that lean against the corners
    for i in (0, 1, 2, 3, 4, 5, 6, 7):
        p = V3(*OUT[i], 0); d = N3(V3(p[0], p[1] * 1.25, 0)); s_ = V3(-d[1], d[0], 0); w = .30; q = [(-.35, -1.2), (.95, -1.2), (.92, .4), (.30, 3.2), (-.35, 3.45)]
        if i in (1, 2): q = [(-.35, -1.2), (.75, -1.2), (.72, .4), (.25, 3.0), (-.35, 3.2)]
        for g in (1, -1): f = R(p + s_ * w * g, d, (0, 0, 1), s_ * g); pts = [(u, v) for u, v in q]; fr_ = R(p + s_ * w * g, d * (1 if np.cross(d, (0, 0, 1)) @ (s_ * g) > 0 else -1), (0, 0, 1)); k = 1 if np.cross(d, (0, 0, 1)) @ (s_ * g) > 0 else -1; B.face(fr_, [(u * k, v) for u, v in pts][::k], BU); B.bute([fr_.p(u * k, v) for u, v in pts][::k])
        for (u0, v0), (u1, v1) in zip(q[1:-1], q[2:]): Q = np.array([p + d * u0 + V3(0, 0, v0) - s_ * w, p + d * u0 + V3(0, 0, v0) + s_ * w, p + d * u1 + V3(0, 0, v1) + s_ * w, p + d * u1 + V3(0, 0, v1) - s_ * w]); nn = N3(np.cross(Q[1] - Q[0], Q[2] - Q[0])); B.tri(BU, Q, nn, np.array([(0, -v0 / 2.5), (.24, -v0 / 2.5), (.24, -v1 / 2.5), (0, -v1 / 2.5)])); B.bute(Q)
    # floor, ceiling, roof with earth, bags, net on poles
    A_ = [(*q, z0) for q in INN]; g_ = [(*q, H) for q in INN]; UV = lambda P, k: np.array([(q[0] / k, -q[1] / k) for q in P])
    if B.loin: B.face(SOL, [(*q, top + .02) for q in OUT], BU, uv=UV(OUT, 2.5)); B.boite(SOL, -3., 3., -2.4, 2., top, top + .45, "ind_toile", "xXyYZ", OLIVE); return
    B.nappe(SOL, -5.1, 5.1, -4.2, 3.3, DA, 0, "plat", rangs=tuple(np.linspace(-4.2, 3.3, 7)), pas=1.2); B.bute([(-5.2, -4.4, z0), (5.2, -4.4, z0), (5.2, 3.9, z0), (-5.2, 3.9, z0)]); B.nappe(R((0, 0, H), (1, 0, 0), (0, 1, 0)), -4.6, 4.6, -3.9, 3.3, EN, CREME, "plat", envers=True, rangs=tuple(np.linspace(-3.9, 3.3, 6)), pas=1.5); B.bute(g_[::-1]); B.bute([(*q, top) for q in OUT]); B.face(SOL, [(*q, top + .02) for q in OUT], BU, uv=UV(OUT, 2.5))
    [B.boite(SOL, -4.55, 4.55, y - .08, y + .08, H - .22, H, PE, "xXyYz", SOMBRE) for y in (-2., .2)]
    if B.pres:
        q = B.r; mur_sacs(B, [(-3.4, -3.2), (3.4, -3.2)], .62, top, couche="near"); mur_sacs(B, [(-3.9, 1.0), (-1.6, 3.0), (1.6, 3.0), (3.9, 1.0)], .62, top, couche="near"); mur_sacs(B, [(-3.9, -2.4), (-3.9, .8)], .5, top, couche="near"); mur_sacs(B, [(3.9, -2.4), (3.9, .8)], .5, top, couche="near")
        P_ = [(-4.6, -4.7, 0), (4.6, -4.7, 0), (4.2, 3.4, 0), (-4.2, 3.4, 0)]
    if filet:                                            # camouflage net, sagging between its poles above the roof
        nx, ny = 8, 7; zf = lambda x, y: 6.0 - .42 * (math.sin((x + 5.4) / 10.8 * math.pi) ** 2 if 0 else 0) - .10 * ((x / 5.4) ** 2 + (y / 5.) ** 2) - .35 * (1 - abs(math.cos(x * math.pi / 3.6))) * .8 - .28 * (1 - abs(math.cos(y * math.pi / 3.3))); G = [[V3(-5.4 + 10.8 * i / nx, -4.9 + 9.4 * j / ny, 0) for i in range(nx + 1)] for j in range(ny + 1)]
        for row in G:
            for p in row: p[2] = zf(p[0], p[1])
        P_, N, U, X = [], [], [], []
        for j in range(ny + 1):
            for i in range(nx + 1): p = G[j][i]; P_.append(p); dx = zf(p[0] + .1, p[1]) - zf(p[0] - .1, p[1]); dy = zf(p[0], p[1] + .1) - zf(p[0], p[1] - .1); N.append(N3(V3(-dx * 5, -dy * 5, 1))); U.append((p[0] / 2.6, -p[1] / 2.6))
        for j in range(ny):
            for i in range(nx): a = j * (nx + 1) + i; X += [(a, a + 1, a + nx + 2), (a, a + nx + 2, a + nx + 1)]
        B.tri(FI, np.array(P_), np.array(N), np.array(U), 0, X)
        for x in (-3.6, 0, 3.6):
            for y in (-3.3, 0, 3.3): B.tube([(x, y, top), (x, y, zf(x, y) + .06)], .035, PO, 6); B.bloc(SOL, x - .06, x + .06, y - .06, y + .06, top, 6., "xXyY")
        if B.pres:
            for x, y, ex, ey in ((-5.4, -4.9, -6.9, -6.0), (5.4, -4.9, 6.9, -6.0), (-5.4, 4.5, -6.8, 5.4), (5.4, 4.5, 6.8, 5.4)): B.tube([(x, y, zf(x, y)), (ex, ey, .05)], .010, TI, 4, OCRE); B.tube([(ex, ey, -.2), (ex, ey, .2)], .025, PO, 5)
    # doors: steel frames; the leaves are true doors
    for c_, w_, k in (((-5.2, -1.58), 1.14, "w"), ((5.2, -1.58), 1.14, "e"), ((.04, -4.4), 1.29, "s")):
        r = R((c_[0], c_[1], 0), dict(w=(0, -1, 0), e=(0, 1, 0), s=(1, 0, 0))[k], (0, 0, 1)); d = -.62 if k == "s" else -.70; [B.boite(r, u, u + .12, 0, 2.55, d - .1, d + .1, PE, "xXyYzZ", OLIVE) for u in (-w_, w_ - .12)] if 0 else None; lw = dict(w=1.13, e=1.13, s=.98)[k]; [B.boite(r, *sorted((g * lw, g * w_)), 0, 2.55, d - .10, d + .10, PE, "xXyYzZ", OLIVE) for g in (-1, 1) if w_ - lw > .015]; B.boite(r, -w_, w_, 2.32, 2.55, d - .10, d + .10, PE, "xXyYzZ", OLIVE); B.bloc(r, -w_, w_, 2.32, 2.55, d - .1, d + .1); [B.bloc(r, *sorted((g * lw, g * w_)), 0, 2.4, d - .1, d + .1) for g in (-1, 1) if w_ - lw > .015]; B.boite(r, -w_ - .1, w_ + .1, -.35, 0, -.1, .55, BU, "xXyYZ"); B.bute([r.p(-w_, -.35, 1.3), r.p(w_, -.35, 1.3), r.p(w_, 0, .45), r.p(-w_, 0, .45)]); B.bute([r.p(-w_, 0, .45), r.p(w_, 0, .45), r.p(w_, 0, -.9), r.p(-w_, 0, -.9)]); B.hublot(r, w_ + .42 if k != "e" else -w_ - .42, 2.25, OLIVE); B.signe(r, "raies", -w_, w_, 2.38, 2.52, d + .104)
    B.panneau(R((0, -4.4, 0), (1, 0, 0), (0, 0, 1)), "zone", 0., 3.35, 2.4, GRIS, .03)
    # inside: bunk, stores, radio, map table, slits with their shelf
    lit(B, -2.75, -3.2, z0, 90, True, OLIVE, OLIVE); etagere(B, 2.6, -3.45, z0, 180, 2.1, .5, 2.0, 5, OLIVE); table(B, 0., -.35, z0, 0, 2.0, 1.1); B.couche = "meuble"; B.signe(sols(0., -.35, z0 + .765), "carte", -.9, .9, -.45, .45, .003); B.couche = "near"; [chaise(B, x, y, z0, a) for x, y, a in ((.5, -1.35, 180), (-.6, .6, 0))]; pupitre(B, 2.65, 1.35, z0, -41 + 0, 1.8, OLIVE); chaise(B, 2.1, .6, z0, 140); caisse(B, -3.0, 1.35, z0, 41, 1.3, .65, .5, OLIVE, "ecusson"); caisse(B, -1.0, 2.8, z0, 0, 1.1, .6, .5, OLIVE); caisse(B, .6, 2.85, z0, 0, .9, .5, .45, OLIVE, "ecusson"); casiers(B, 4.2, .05, z0, -90, 2, OLIVE); fut(B, -4.15, .35, z0, OLIVE); caisse(B, -2.3, -2.15, z0, 90, .7, .5, .42, OLIVE) if 0 else None
    [plafonnier(B, x, y, H - .02, .95, (1., .78, .50)) for x, y in ((-2.6, -1.), (2.6, -1.), (0, 1.6))]; B.tuyau([(-4.35, -2.9, .0), (-4.35, -2.9, 2.9), (-3.4, -3.65, 2.9), (-1.6, -3.65, 2.9)], .05, PE, GRIS, brides=False); extincteur(B, R((0, -3.8, 0), (-1, 0, 0), (0, 0, 1)), -1.55, .75)
    B.pres and [B.tube([(x, 1.9, top - .1), (x, 1.9, top + 1.1), (x + .22, 1.9, top + 1.25)], .09, PE, 8, OLIVE) for x in (-2.4, 2.4)]
PIECES2 = dict(
    caserne_ind_1=P("caserne", lambda B: caserne(B, BC), (-6, -6, 6, 6), battants=OLIVE, sols=[[-.27, -5.78, 5.78, 1.2, .15], [-5.78, -5.78, -.4, 1.2, .15], [-5.78, 1.33, 5.78, 5.78, .15]]),
    baraque_ind_1=P("baraque", lambda B: baraque(B, BO, OLIVE, num=4), (-10.5, -3, 10.5, 3), battants=OLIVE, sols=[[-10.28, -2.78, -5.1, 2.78, .15], [-4.97, -2.78, 2.9, 2.78, .15], [3.03, -2.78, 10.28, 2.78, .15]]), baraque_ind_2=P("baraque", lambda B: baraque(B, BO, CIEL, num=7), (-10.5, -3, 10.5, 3), battants=BLEU, sols=[[-10.28, -2.78, -5.1, 2.78, .15], [-4.97, -2.78, 2.9, 2.78, .15], [3.03, -2.78, 10.28, 2.78, .15]]),
    baraque_ind_3=P("baraque", lambda B: baraque(B, BO, BRUN, num=2), (-10.5, -3, 10.5, 3), battants=OLIVE, sols=[[-10.28, -2.78, -5.1, 2.78, .15], [-4.97, -2.78, 2.9, 2.78, .15], [3.03, -2.78, 10.28, 2.78, .15]]),
    bunker_ind_1=P("bunker", lambda B: bunker(B), (-5.2, -4.4, 5.2, 3.95), battants=OLIVE, sols=[[-4.5, -3.8, 4.5, 3.2, 0.]]), bunker_ind_2=P("bunker", lambda B: bunker(B, filet=False), (-5.2, -4.4, 5.2, 3.95), battants=OLIVE, sols=[[-4.5, -3.8, 4.5, 3.2, 0.]]),
)
PIECES = PIECES2
