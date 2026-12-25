"""The radio mast of the high ground: a stair tower to a platform at 12 m, the thin mast above (40 m), its little building, generator, fences. x, y: as on the map (turn 0)."""
from base26 import *
from chantiers import touret, cone
EN = "ind_enduit"
def treillis(B, c, z0, z1, h0, h1, pas, r=.05, bandes=(ORANGE, CREME), hb=6., diag=True):
    """A square lattice, narrowing upwards, painted in bands."""
    n = max(1, round((z1 - z0) / pas)); h = lambda z: h0 + (h1 - h0) * (z - z0) / (z1 - z0); t = lambda z: bandes[int(z // hb) % 2]; K = ((-1, -1), (1, -1), (1, 1), (-1, 1)); p = lambda k, z: V3(c[0] + K[k][0] * h(z), c[1] + K[k][1] * h(z), z)
    if B.loin: m = max(1, round((z1 - z0) / hb)); [B.barre((c[0], c[1], z0 + (z1 - z0) * i / m), (c[0], c[1], z0 + (z1 - z0) * (i + 1) / m), (1, 0, 0), 1.5 * h((z0 + z1) / 2), 1.5 * h((z0 + z1) / 2), PE, t(z0 + (z1 - z0) * (i + .5) / m), False) for i in range(m)]; return
    for i in range(n):
        a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; q = t((a + b) / 2)
        for k in range(4):
            B.tube([p(k, a), p(k, b)], r, PE, 6, q); l = (k + 1) % 4
            if B.pres or i % 2 == 0: B.barre(p(k, b), p(l, b), (0, 0, 1), r * 1.2, r * 1.2, PE, q, False)
            if diag and B.pres: B.barre(p(k, a) if (i + k) % 2 else p(l, a), p(l, b) if (i + k) % 2 else p(k, b), (0, 0, 1), r * .9, r * .9, PE, q, False)
def tambour(B, p, a, r=.6, t=CREME, bras=.5):
    """A drum of a radio link, looking towards the angle a."""
    g = math.radians(a); d = V3(math.cos(g), math.sin(g), 0); p = V3(*p); c = p + d * bras; B.loin or B.tube([p, c], .05, PE, 6, GRIS); B.tube([c, c + d * .10, c + d * .42], [r * .75, r, r], PE, 16 if B.pres else 8, t, bouts=True); B.pres and B.tube([c + d * .30, c + d * .36], [r + .012, r + .012], PE, 16, ORANGE)
def groupe_elec(B, x, y, z=0., a=0, t=JAUNE):
    """The generator in its case, exhaust, tank, board."""
    r = sols(x, y, z, a); B.boite(r, -1.35, 1.35, -.55, .55, .18, 1.45, PE, "xXyYzZ", t); B.boite(r, -1.4, 1.4, -.6, .6, 0, .18, PE, "xXyYZ", GRIS); B.bloc(r, -1.4, 1.4, -.6, .6, 0, 1.47, "xXyYZ")
    if B.loin: return
    f = R(r.p(0, -.55, 0), r.x, (0, 0, 1)); B.pres and ([B.boite(f, -1.2, -.4, .5 + i * .11, .56 + i * .11, 0, .03, PE, "xXyYZ", GRIS) for i in range(7)], B.boite(f, .3, 1.15, .55, 1.2, 0, .03, PE, "xXyYZ", GRIS), B.signe(f, "tension", -.25, .15, .75, 1.15, .012)); B.signe(f, "pupitre", .36, 1.09, .62, .98, .034); B.tuyau([r.p(-.9, .2, 1.45), r.p(-.9, .2, 2.0), r.p(-1.5, .2, 2.0)], .06, FE, 0, brides=False)
def radio(B):
    cx, cy, a, S = -4.2, 1.5, 2.45, 3.; L = S / math.tan(math.radians(53)); m = L / 2; w = 1.1; ya, yb = cy - 1.25, cy + 1.25; ZP = 12.
    # ---- the stair tower
    for i in (-1, 1):
        for j in (-1, 1):
            x, y = cx + i * a, cy + j * a; B.boite(SOL, x - .4, x + .4, y - .4, y + .4, -1., .2, BE, "xXyYZ"); B.bloc(SOL, x - .4, x + .4, y - .4, y + .4, -1., .2, "xXyYZ")
            for k in range(4): t = (ORANGE, CREME)[k % 2]; B.barre((x, y, .2 if k == 0 else k * S), (x, y, (k + 1) * S), (1, 0, 0), .17, .17, PE, t, False)
            B.bloc(SOL, x - .085, x + .085, y - .085, y + .085, .2, ZP, "xXyY"); B.platine(R((x, y, .2), (1, 0, 0), (0, 1, 0)), .42, .42, .02, PE, GRIS)
    P4 = [(cx - a, cy - a), (cx + a, cy - a), (cx + a, cy + a), (cx - a, cy + a)]
    for k in range(4):
        z0, z1, t = k * S, (k + 1) * S, (ORANGE, CREME)[k % 2]
        for s_ in range(4):
            p, q = P4[s_], P4[(s_ + 1) % 4]; B.loin or B.barre((*p, z1 - .18), (*q, z1 - .18), (0, 0, 1), .10, .12, PE, t, False)
            if k == 0 and s_ in (0, 2): B.loin or [B.barre((*(p if e else q), 2.1), ((p[0] + (q[0] - p[0]) * (.25 if e else .75)), p[1], z1 - .2), (0, 1, 0), .07, .07, PE, t, False) for e in (0, 1)]; continue
            if k == 0 and s_ == 3: continue
            B.loin or (B.barre((*p, z0 + .2), (*q, z1 - .2), (0, 0, 1), .06, .06, PE, t, False), B.barre((*q, z0 + .2), (*p, z1 - .2), (0, 0, 1), .06, .06, PE, t, False)); k == 0 and (B.bute_barre((*p, .2), (*q, z1 - .2), .05), B.bute_barre((*q, .2), (*p, z1 - .2), .05))
    treillis(B, (cx, cy), 0., ZP, .42, .42, 1.0, .04, hb=3.); B.bloc(SOL, cx - .46, cx + .46, cy - .46, cy + .46, 0, ZP, "xXyY")
    plancher(B, cx - a - .1, cx + a + .1, cy - a - .1, cy + a + .1, .06, .06, BU)
    for k in range(4):
        z = k * S + (.06 if k == 0 else 0.); d = 1 if k % 2 == 0 else -1; y = ya if d > 0 else yb; raide(B, (cx - d * m, y, z), (d, 0), (k + 1) * S - z, w, JAUNE, dessous=k == 0)
        if k < 3:
            zz = (k + 1) * S; u0, u1 = sorted((cx + d * m, cx + d * (a - .08))); plancher(B, u0, u1, cy - a + .08, cy + a - .08, zz, .10, LM, 0, PE, GRIS); e = cx + d * (a - .12); i_ = cx + d * m; yl, yh = cy - a + .1, cy + a - .1
            if k == 0: B.garde([(i_, yl, zz), (e, yl, zz)], 1.05, JAUNE); B.garde([(e, cy - a + 1.75, zz), (e, yh, zz), (i_, yh, zz)], 1.05, JAUNE)      # the way to the roof stays open
            else: B.garde([(i_, yl, zz), (e, yl, zz), (e, yh, zz), (i_, yh, zz)], 1.05, JAUNE)
            B.garde([(i_, cy - .62, zz), (i_, cy + .62, zz)], 1.05, JAUNE, plinthe=False)
    # ---- the platform at 12 m
    h = 3.15; H_ = (cx - m, cx + .50, yb - .58, yb + .58); plancher(B, cx - h, cx + h, cy - h, cy + h, ZP, .14, LM, 0, PE, GRIS, trous=[H_]); z = ZP; e = h - .05; B.garde([(cx + .54, yb + .6, z), (cx + .54, yb - .6, z), (cx - m, yb - .6, z)], 1.0, JAUNE); B.garde([(cx + .54, yb + .62, z), (cx - m, yb + .62, z)], 1.0, JAUNE)
    for s_ in range(4):                                  # plates that stop bullets on half of each side, rails on the other
        q = [(-e, -e), (e, -e), (e, e), (-e, e)]; p, n = V3(cx + q[s_][0], cy + q[s_][1], z), V3(cx + q[(s_ + 1) % 4][0], cy + q[(s_ + 1) % 4][1], z); mid = p + (n - p) * .48; B.garde([mid, n], 1.08, JAUNE); r, l = repere(p, mid); B.boite(r, 0, l, z + .02, z + 1.12, -.05, 0, PE, FACE, (CREME, ORANGE)[s_ % 2]); B.bloc(r, 0, l, z, z + 1.12, -.05, 0)
        B.loin or B.barre((cx + q[s_][0] * .8, cy + q[s_][1] * .8, z - 1.5), (cx + q[s_][0], cy + q[s_][1], z - .12), (1, 0, 0), .08, .08, PE, GRIS, False)
    armoire_elec(B, cx + 1.9, cy - 2.6, z, 180, 1.4, 1.7, .5); caisse(B, cx - 2.3, cy - 1.7, z, 10, .9, .6, .6, ORANGE); B.loin or touret(B, cx + 2.4, cy + 1.6, z, 80, .7, .45)
    # ---- the thin mast above
    treillis(B, (cx, cy), ZP, 34., .42, .20, 1.1, .035); B.bloc(SOL, cx - .44, cx + .44, cy - .44, cy + .44, ZP, 34., "xXyY"); B.tube([(cx, cy, 34.), (cx, cy, 40.)], [.07, .03], PE, 7, ORANGE); [tambour(B, (cx + math.cos(math.radians(g)) * .35, cy + math.sin(math.radians(g)) * .35, zz), g, r_, t) for zz, g, r_, t in ((15.6, -60, .85, CREME), (17.2, 40, .65, CREME), (19.0, 170, .75, CIEL), (21.4, -110, .55, CREME), (23.0, 80, .55, ORANGE), (25.4, -20, .45, CREME))]
    if B.pres: [[B.tube([(cx + i * .3, cy + j * .3, zz), (cx + i * 1.15, cy + j * 1.15, zz)], .025, PE, 5, GRIS), B.tube([(cx + i * 1.15, cy + j * 1.15, zz - .7), (cx + i * 1.15, cy + j * 1.15, zz + .7)], .025, PE, 5, CREME)] for zz in (28., 30., 32.) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    B.loin or [B.tour((cx + x, cy + y, zz), [(.09, 0), (.09, .2), (.05, .27), (0, .28)], LA_, 8) for x, y, zz in ((0, 0, 40.), (.36, .36, 26.6), (-.36, -.36, 26.6))]
    # ---- the building, its roof one walks on, the footbridge
    x0, x1, y0, y1, f, zr = 1.2, 7.4, -6.7, -1.7, .16, 3.2; B.boite(SOL, x0 - .1, x1 + .1, y0 - .1, y1 + .1, -1., f, BE, "xXyY"); plancher(B, x0 - .1, x1 + .1, y0 - .1, y1 + .1, f, .3, DA, 0, BE); D = lambda c: (c - .56, c + .56, f, f + 2.1); W = lambda a_, b_: (a_, b_, f + 1.0, f + 2.0)
    G = quatre(B, x0, x1, y0, y1, f, zr - .2, dict(w=[D(-3.0)], e=[D(-5.2), W(-3.9, -2.4)], s=[W(1.9, 3.7), W(5.0, 6.5)], n=[W(2.9, 4.0), D(5.9)]), ep=.2, me=EN, mi=EN, te=CREME, ti=CREME, mt=EN, fen=ORANGE, cadre=ORANGE)
    if not B.loin:
        for g, T in G.values(): [B.porte(g, *o, ORANGE, 172, 1, hublot=False, cadre=False) for o in T if o[2] < f + .1]
    plancher(B, x0 - .15, x1 + .15, y0 - .15, y1 + .15, zr, .2, BU, 0, EN, CREME)
    for q in ((x0 - .15, x1 + .15, y0 - .15, y0), (x0 - .15, x0, y0, y1 + .15), (x1, x1 + .15, y0, y1 + .15), (x0, 1.45, y1, y1 + .15), (2.7, 3.95, y1, y1 + .15), (5.05, x1, y1, y1 + .15)): B.boite(SOL, *q, zr, zr + .55, PE, "xXyYZ", ORANGE); B.bloc(SOL, *q, zr, zr + .55, "xXyYZ")
    xt = cx + a - .08; plancher(B, xt, 2.65, cy - a + .1, cy - a + 1.35, 3.0, .10, LM, 0, PE, GRIS); plancher(B, 1.45, 2.65, y1 + .15, cy - a + .1, 3.0, .10, LM, 0, PE, GRIS); yb_ = cy - a + 1.33; B.garde([(xt, yb_, 3.), (2.63, yb_, 3.), (2.63, y1 + .17, 3.)], 1.05, JAUNE); B.garde([(xt, cy - a + .12, 3.), (1.47, cy - a + .12, 3.), (1.47, y1 + .17, 3.)], 1.05, JAUNE)
    ye = y1 + .15 + .62; L2 = 3.2 / math.tan(math.radians(53)); raide(B, (5.05 + L2, ye, 0), (-1, 0), 3.2, 1.15, JAUNE); plancher(B, 3.95, 5.05, y1 + .15, ye + .58, 3.2, .10, LM, 0, PE, GRIS); B.garde([(5.03, ye + .56, 3.2), (3.97, ye + .56, 3.2), (3.97, y1 + .17, 3.2)], 1.05, JAUNE)
    B.loin or (B.barre((4.0, ye + .5, 0), (4.0, ye + .5, 3.1), (1, 0, 0), .09, .09, PE, GRIS), B.barre((2.55, yb_ - .1, 0), (2.55, yb_ - .1, 2.9), (1, 0, 0), .09, .09, PE, GRIS)); [B.bloc(SOL, x - .05, x + .05, y - .05, y + .05, 0, 3., "xXyY") for x, y in ((4.0, ye + .5), (2.55, yb_ - .1))]
    tambour(B, (6.6, -5.9, zr + 1.2), -70, .7); B.bloc(SOL, 6.4, 7.35, -6.95, -5.8, zr + .5, zr + 1.9); B.loin or B.tube([(6.6, -5.9, zr), (6.6, -5.9, zr + 1.9)], .06, PE, 7, GRIS); B.boite(SOL, 3.0, 4.6, -5.6, -4.4, zr, zr + 1.05, PE, "xXyYZ", CIEL); B.bloc(SOL, 3.0, 4.6, -5.6, -4.4, zr, zr + 1.05, "xXyYZ"); B.pres and [B.boite(SOL, 2.98, 3.0, -5.4 + i * .25, -5.28 + i * .25, zr + .2, zr + .85, PE, FACE, GRIS) for i in range(4)]; ecriteau(B, R((0, y0, 0), (1, 0, 0), (0, 0, 1)), ["RADIO VAL-CENDRÉ"], 4.35, 2.62, 3.4, .5, BLEU); ecriteau(B, R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), ["RADIO VAL-CENDRÉ", "RELAIS DU GRAND-DUC"], 5.15, 1.7, 2.3, .75, BLEU)
    cloison(B, "x", 4.5, y0 + .2, y1 - .2, f, zr - .2, [-3.3], tc=ORANGE)
    if not B.loin:
        pupitre(B, 2.6, -6.1, f, 180, 2.0, MACHINE); chaise(B, 2.6, -5.2, f, 0); table(B, 3.6, -2.35, f, 0, 1.3, .7); chaise(B, 3.4, -3.0, f, 180); B.signe(R((x0 + .21, 0, 0), (0, 1, 0), (0, 0, 1)), "tableau", -5.9, -4.9, f + 1.1, f + 1.6, .01); c = V3(2.2, -5.75, f + 1.15); B.pres and (B.tube([c, c + V3(0, .12, .32), c + V3(0, .34, .36)], .012, FE, 5), B.tube([c + V3(0, .34, .36), c + V3(0, .46, .33)], [.03, .035], PE, 8, ORANGE, bouts=True)); armoire_elec(B, 5.35, -6.2, f, 180, 1.3, 1.9, .5); etagere(B, 4.85, -2.4, f, 90, 1.0, .45, 1.9, 4, ORANGE); [fut(B, x, y, f, t) for x, y, t in ((6.9, -2.2, BLEU),)]; extincteur(B, R((0, y0 + .2, 0), (-1, 0, 0), (0, 0, 1)), -4.3)
    [(globe(B, x, -4.3, zr - .2)) for x in (2.8, 6.0)]; B.dedans.append((x0 + .2, y0 + .2, x1 - .2, y1 - .2, f - .02, zr - .2))
    # ---- the generator under its roof, the tank, the yard
    for x in (3.4, 7.3):
        for y in (3.2, 6.6): B.barre((x, y, -.3), (x, y, 2.6 if y < 4 else 3.0), (1, 0, 0), .10, .10, PE, GRIS); B.bloc(SOL, x - .05, x + .05, y - .05, y + .05, 0, 2.6, "xXyY")
    P_ = [(3.0, 2.8, 2.62), (7.7, 2.8, 2.62), (7.7, 7.0, 3.08), (3.0, 7.0, 3.08)]; quad(B, P_, (0, 0, 1), ON, bute=True); quad(B, [(p[0], p[1], p[2] - .03) for p in P_], (0, 0, -1), ON, bute=True); plancher(B, 3.1, 7.6, 2.9, 6.9, .06, .3, DA, 0, BE); groupe_elec(B, 5.3, 5.2, .06, 0); B.loin or (B.face(R((7.3, 0, 0), (0, 1, 0), (0, 0, 1)), [(3.25, .1), (6.55, .1), (6.55, 2.5), (3.25, 2.5)], GR), B.face(R((0, 6.6, 0), (1, 0, 0), (0, 0, 1)), [(3.45, .1), (7.25, .1), (7.25, 2.5), (3.45, 2.5)], GR)); B.bloc(SOL, 7.28, 7.32, 3.25, 6.55, 0, 2.5, "xX"); B.bloc(SOL, 3.45, 7.25, 6.58, 6.62, 0, 2.5, "yY")
    B.tube([(.2, 6.0, .95), (2.4, 6.0, .95)], .55, PE, 16 if B.pres else 8, CIEL, bouts=True); B.loin or [B.boite(SOL, x - .08, x + .08, 5.55, 6.45, 0, .55, BE, "xXyY") for x in (.6, 2.0)]; B.bloc(SOL, .2, 2.4, 5.5, 6.5, 0, 1.5, "xXyYZ"); B.tuyau([(2.4, 6.0, .7), (3.2, 6.0, .7), (4.0, 5.6, .7)], .04, PE, ROUGE, brides=False) if B.pres else None; [fut(B, x, y, .06, t) for x, y, t in ((6.9, 3.45, ROUGE), (4.0, 3.5, BLEU))]; caisse(B, -.6, 4.4, 0, 25, 1.2, .8, .8, BLEU); caisse(B, -6.9, -4.6, 0, 80, 1.3, .9, .9, k="n5"); touret(B, -5.2, -5.2, 0, 20, 1.2, .8); touret(B, -3.7, -5.6, 0, 100, 1.0, .7); caisse(B, .1, -6.0, 0, 5, 1.0, .7, .7, ORANGE)
    B.lampes.append((5.3, 4.4, 2.5, (1.4, 1.08, .7), 7., True)); B.pres and B.tour((5.3, 4.4, 2.62), [(0, -.10), (.12, -.08), (.15, -.01)], LA_, 9)
    # ---- the fence: two gates and a cut
    cloture(B, [(8., 1.6), (8., 7.5), (1.0, 7.5)], H=2.1); cloture(B, [(-.5, 7.5), (-8., 7.5), (-8., -1.6)], H=2.1); cloture(B, [(-8., -3.8), (-8., -7.4), (8., -7.4), (8., -.9)], H=2.1); [cone(B, x, y) for x, y in ((7.6, 1.9),)]; r = R((8.04, 0, 0), (0, 1, 0), (0, 0, 1)); B.loin or (B.signe(r, "tension", 2.0, 2.6, 1.0, 1.6, .03), B.signe(r, "fumer", 2.7, 3.3, 1.0, 1.6, .03)); r = R((-8.04, 0, 0), (0, -1, 0), (0, 0, 1)); B.loin or B.signe(r, "tension", 4.2, 4.8, 1.0, 1.6, .03)
BR_ = [(2.6, -4.4, .16), (3.4, -3.6, .16), (6.0, -4.4, .16), (6.6, -5.2, .16), (5.4, -3.2, .16), (2.0, -4.6, 3.2), (5.6, -3.4, 3.2), (6.4, -4.6, 3.2), (-6.6, .4, 12.), (-1.8, .6, 12.), (-4.2, 4.2, 12.), (-2.3, 2.6, 3.), (-6.1, 1.4, 6.), (-2.3, 1.4, 9.), (5.4, 4.0, .06), (6.6, 6.1, .06), (-.6, 5.6, 0), (-6.8, -5.8, 0), (-1.4, -4.4, 0), (7.6, .3, 0)]
PIECES = dict(mat_radio=dict(vieux="antenne", f=radio, pied=(-8.1, -7.5, 8.1, 7.6), butin=[list(p) for p in BR_], plus=dict(depart=[-9.6, -2.7])))
