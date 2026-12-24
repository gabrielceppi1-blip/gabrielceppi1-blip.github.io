"""The five warehouses of Montambre (three designs) and the three depots (two designs)."""
from halles import *
from objets import *
import plan_avant
AV = json.load(open(S + "/plus21/butin_2.json"))
# places of the old ones: doors, floor, loft and stairs do not move
PE_ = [("s", -5.02, -1.02, 4.0), ("n", -5.62, -4.37, 2.28), ("e", -1.97, 1.98, 4.0), ("w", -3.62, -2.32, 2.28)]
FE_ = [("s", -9.95, -6.85, 3.8, 5.15, 5, 2), ("s", 2.7, 5.7, 3.8, 5.15, 5, 2), ("s", 6.9, 9.9, 3.8, 5.15, 5, 2), ("n", -9.95, -6.85, 3.8, 5.15, 5, 2), ("n", -1.55, 1.5, 3.8, 5.15, 5, 2), ("n", 2.7, 5.7, 3.8, 5.15, 5, 2), ("n", 6.9, 9.9, 3.8, 5.15, 5, 2), ("w", -1.5, 1.55, 3.8, 5.15, 5, 2), ("w", 3.5, 6.55, 3.8, 5.15, 5, 2)]
def entrepot(B, mur="brique", t=VERT, ti=CREME, tp=VERT, enseigne="val", num=2, jours=True, mil=False, toit=(ON, 0), acier=SOMBRE, tg=JAUNE):
    B.k_mil = mil; h = Halle(B, x0=-10.5, y0=-7.5, x1=10.5, y1=7.5, he=5.5, hr=8.1, portes=PE_, fen=FE_, mur=mur, t=t, ti=ti, acier=acier, lignes=[-10.05, -6.05, 0., 5.1, 10.05], jours=[("s", -8.6, -5.2, 3.4, 5.6), ("s", 1.2, 4.6, 3.4, 5.6), ("n", -3.6, -.2, 3.4, 5.6), ("n", 5.6, 9., 3.4, 5.6)] if jours else [])
    r = h.F; h.murs(); h.toit(*toit); h.portiques(sauf=((-10.05, True),) if 0 else ()); h.sol()
    ps = r["s"]; pe = r["e"]; ep = .06
    # big doors standing open on their rails (the leaves stop people outside as before)
    for f, a0, a1, q in ((ps, -7.2, -5.05, 1), (ps, -.98, 1.2, 1), (pe, -4.05, -2.0, 1), (pe, 2.0, 4.1, 1)): B.vantail(f, a0, a1, .12, 4.15, TO, tp, SOMBRE, z=ep)
    B.rail_porte(ps, -7.3, 1.3, 4.24); B.rail_porte(pe, -4.15, 4.2, 4.24)
    B.porte(r["n"], 4.37, 5.62, .1, 2.38, tp, 110, -1); B.porte(r["w"], 2.32, 3.62, .1, 2.38, tp, 112, 1)
    # above the doors: lamp, sign, number, canopy
    if enseigne: B.panneau(ps, enseigne, -3.0, 4.86, 4.4 if mur == "tole" else 4.6, SOMBRE, .05)
    B.signe(ps, f"n{num}", 1.6, 2.4, 1.55, 2.75, .062 if mur != "tole" else .012); B.signe(pe, f"n{num}", 4.5, 5.3, 1.55, 2.75, .062 if mur != "tole" else .012); [B.hublot(f, a, z) for f, a, z in ((ps, 2.0, 3.35), (pe, -4.6, 3.35), (r["n"], 3.9, 2.7), (r["w"], 4.0, 2.7))]
    for f, k, a, z in ((ps, "fumer", 3.2, 2.0), (r["n"], "sortie", 6.2, 1.9), (r["w"], "casque", 1.75, 1.9)): B.panneau(f, k, a, z, .42, GRIS, .02 if mur == "tole" else .07)
    B.signe(ps, "affiche2", 7.6, 8.2, 1.35, 2.21, .014 if mur == "tole" else .006); B.signe(ps, "affiche3", 8.3, 8.9, 1.30, 2.16, .014 if mur == "tole" else .006)
    for f, k, a0, a1, z0, z1 in ((ps, "rouille1", 5.0, 6.4, 2.2, 3.7), (ps, "noir", 8.6, 9.8, 2.1, 3.7), (r["n"], "rouille2", -4.6, -3.6, 2.0, 3.7), (r["w"], "rouille1", -5.6, -4.2, 2.1, 3.7), (pe, "fissure", 4.4, 6.6, .6, 2.1)): B.signe(f, k, a0, a1, z0, z1, .052 if mur == "tole" and z0 < .75 else .010)
    # the loft, its posts, its stairs
    B.tablier(-10.2, 1.3, .3, 7.2, 3.0, LM, t=SOMBRE); [B.ipe((x, 1.36, .1), (x, 1.36, 2.86), (0, 1, 0), .20, .16, PE, acier) for x in (-10.05, -5.2, -.05)]; [B.bloc(SOL, x - .08, x + .08, 1.26, 1.46, .1, 2.86, "xXyY") for x in (-5.2, -.05)]
    B.ipe((-10.2, 1.36, 2.77), (.3, 1.36, 2.77), (0, 0, 1), .24, .14, PE, acier); B.garde([(-10.15, 1.3, 3.0), (.3, 1.3, 3.0)], 1.08, tg); B.garde([(.3, 1.3, 3.0), (.3, 5.88, 3.0)], 1.08, tg)
    B.escalier((5.1, 6.55, .1), (-1, 0), 4.8, 2.9, 1.25, tg, SOMBRE, gardes=(1, 0)); B.signe(R((0, 1.225, 0), (1, 0, 0), (0, 0, 1)), "lignes_s", -5.0, -4.2, 2.70, 3.0, .01)
    # marks on the floor
    z = .106; [B.ligne(*q, z, .09, "jaune") for q in ((-5.3, -7.2, -5.3, .6), (-.7, -7.2, -.7, -2.2), (-.7, -2.2, 10.2, -2.2), (-.6, 2.2, 10.2, 2.2), (-5.3, .6, -.6, .6))]; B.au_sol("fleche", -3.0, -5.2, 1.0, 1.2, 0, z); B.au_sol("fleche", 7.4, 0, 1.0, 1.2, -270, z); B.au_sol("pneus", -3.6, -3.4, 5., .8, 84, z, .005); B.au_sol("pneus", 3.5, .5, 6., .8, 172, z, .005); B.au_sol("huile1", 2.4, -.8, 1.6, 1.4, 20, z, .006); B.au_sol("huile2", -7.6, .2, 1.8, 1.5, 70, z, .006); B.au_sol("huile1", -2.4, -6.2, 2.0, 1.4, 10, z, .006, "ind_flaque"); B.au_sol("fissure", 5.4, -5.4, 2.8, 2.0, 30, z, .006); B.au_sol("hachures", 9.2, -2.9, 1.7, .5, 0, z)
    # lamps, pipes, cables
    [B.lampe(x, y, 6.6, zz, VERT if not mil else OLIVE) for x, y, zz in ((-3.0, -3.6, 4.7), (5.1, 0., 4.9), (5.1, -4.8, 4.7), (-8.0, -4.4, 4.7))]; B.lampe(-5.1, 4.4, 7.0, 5.5, VERT if not mil else OLIVE, 1.8); [B.lampe(x, 4.3, 2.84, 2.55, VERT if not mil else OLIVE, 1.3, .22, 8.) for x in (-7.6, -2.6)]
    B.tuyau([(-10.12, -7.15, .1), (-10.12, -7.15, 3.45), (-10.12, 7.1, 3.45)], .06, PE, ROUGE); B.tuyau([(9.9, 7.25, .1), (9.9, 7.25, 3.5), (6.3, 7.25, 3.5)], .045, PE, GRIS); fi = R((0, -7.5 + (.28 if mur != "tole" else .17), 0), (-1, 0, 0), (0, 0, 1)); fn = R((0, 7.5 - (.28 if mur != "tole" else .17), 0), (1, 0, 0), (0, 0, 1)); fw = R((-10.5 + (.28 if mur != "tole" else .17), 0, 0), (0, 1, 0), (0, 0, 1)); fe = R((10.5 - (.28 if mur != "tole" else .17), 0, 0), (0, -1, 0), (0, 0, 1))
    extincteur(B, fi, .55); B.panneau(fi, "fumer", .55, 1.95, .34, GRIS, .012, pose=True); extincteur(B, fw, .4); B.panneau(fw, "sortie", 3.0 - 5.97, 2.75, .40, VERT, .012); B.panneau(fn, "tableau", -2.9, 1.65, 1.5, BRUN, .02); B.panneau(fn, "charge", 7.6, 2.2, .45, GRIS, .012); B.panneau(fi, "val" if not mil else "camp", -4.2, 2.7, 1.9, GRIS, .012)
    # the work: the places of the old racks and crates stay covers
    rack(B, 3.0, -5.95, .1, 0, 5.4, 1.05, haut=3.6, niv=(.12, 1.7, 3.2), tl=ORANGE, col=mil); rack(B, 8.1, -5.95, .1, 0, 2.7, 1.05, haut=3.6, niv=(.12, 1.7, 3.2), trav=1); etabli(B, -8.7, -6.7, .1, 180, 2.4); etagere(B, -6.35, -6.75, .1, 180, 1.4)
    for x, y, a, n in ((7.6, 4.7, 0, 3), (8.5, 2.7, 90, 2)):
        palette(B, x, y, .1, a); caisse(B, x, y, .244, a, 1.15, .78, .82, k="n%d" % n); n == 3 and caisse(B, x - .02, y + .01, 1.064, a, 1.05, .72, .72, OLIVE if mil else None)
    palette(B, -8.0, 3.0, .1, 90); sacs(B, -8.0, 3.0, .244, 90, 2, 2, 5, .58, .40, pal=False); palette(B, -8.6, 5.4, .1, 0); [caisse(B, -8.6 + e, 5.4, .244, 0, .56, .76, .62, bute=True) for e in (-.29, .29)]
    [fut(B, x, y, .1, c) for x, y, c in ((-9.75, -4.9, BLEU), (-9.1, -4.85, BLEU), (-9.72, -4.25, ROUGE), (9.6, 3.2, VERT), (9.62, 3.86, VERT))]
    chariot(B, 2.1, 3.0, .1, -35, JAUNE if not mil else OLIVE); transpalette(B, -.9, -5.2, .1, 160); diable(B, -6.9, 6.95, .1, 0)
    # up in the loft: the office of the storekeeper and light goods
    table(B, -9.2, 3.2, 3.0, 90, 1.7, .8); chaise(B, -8.5, 3.2, 3.0, -80); casiers(B, -8.6, 6.95, 3.0, 0, 4, GRIS); etagere(B, -5.7, 6.9, 3.0, 0, 2.0, .5); etagere(B, -3.5, 6.9, 3.0, 0, 2.0, .5); caisse(B, -3.0, 4.95, 3.0, 5, 1.1, .75, .55); carton(B, -1.4, 6.8, 3.0, 4, .7, .5, .5); carton(B, -1.4, 6.8, 3.5, -6, .55, .45, .4); B.boite(sols(-9.2, 3.0, 3.76), -.18, .18, -.13, .13, 0, .03, PE, "xXyYZ", CREME) if B.pres else None
    B.tuyau([(-4.3, 7.62 if mur != "tole" else 7.60, .3), (-4.3, 7.62 if mur != "tole" else 7.60, 5.2)], .035, PE, GRIS, brides=False)
def entrepot_loin(mur, t, enseigne, tp, num=2, toit=(ON, 0)):
    m, tt = dict(brique=(BR, 0), claire=(BC, 0), beton=(BE, 0), use=(BU, 0), tole=(TO, t))[mur]
    def f(B):
        h = Halle(B, x0=-10.5, y0=-7.5, x1=10.5, y1=7.5, he=5.5, hr=8.1, tc=SOMBRE); caisson(B, h, m, tt, toit, PE_, FE_); [B.boite(h.F[c], a0, a1, .1, 4.15, .06, .12, TO, "xXyYZ", tp) for c, a0, a1 in (("s", -7.2, -5.05), ("s", -.98, 1.2), ("e", -4.05, -2.0), ("e", 2., 4.1))]; enseigne and B.signe(h.F["s"], enseigne, -5.3, -.7, 4.42, 5.28, .06)
    return f
PD_ = [("s", -3.42, 3.43, 4.48), ("n", -9.67, -8.37, 2.23), ("n", 4.88, 9.13, 3.48), ("e", 4.33, 5.68, 2.23), ("w", 4.33, 5.68, 2.23)]
FD_ = [("s", -11.25, -8.25, 5.8, 7.15, 5, 2), ("s", 8.25, 11.25, 5.8, 7.15, 5, 2), ("s", -6.9, -4.6, 5.8, 7.15, 4, 2), ("s", 4.6, 6.9, 5.8, 7.15, 4, 2), ("n", -4.75, -1.75, 5.8, 7.15, 5, 2), ("n", -11.25, -8.25, 5.8, 7.15, 5, 2), ("n", 8.25, 11.25, 5.8, 7.15, 5, 2), ("e", -7.2, -4.15, 5.8, 7.15, 5, 2), ("e", -1.55, 1.55, 5.8, 7.15, 5, 2), ("w", -7.2, -4.15, 5.8, 7.15, 5, 2), ("w", -1.55, 1.55, 5.8, 7.15, 5, 2)]
def depot(B, mur="tole", t=ROUGE, ti=CREME, tp=GRIS, enseigne="lac", num=1, toit=(ON, 0), acier=SOMBRE, tg=JAUNE, tl=ORANGE, tr=BLEU):
    B.k_mil = False; h = Halle(B, x0=-13., y0=-8.5, x1=13., y1=8.5, he=7.6, hr=10.4, portes=PD_, fen=FD_, mur=mur, t=t, ti=ti, acier=acier, lignes=[-12.6, -7.55, -4.05, 4.05, 9.65, 12.6] if 0 else [-12.6, -7.6, -3.95, 3.95, 9.7, 12.6], jours=[("s", -9.6, -5.4, 4., 6.8), ("s", 5.4, 9.2, 4., 6.8), ("n", -2.8, 1.6, 4., 6.8), ("s", -2., 2.2, 4., 6.8)])
    r = h.F; h.murs(); h.toit(*toit); h.portiques(hauteur=1.3); h.sol(); ps, pn, pe, pw = (r[c] for c in "snew"); e = .062 if mur != "tole" else .014
    # the great doorway: a rolling shutter drawn up, guides with stripes, bumpers of rubber, a dock plate and its canopy
    B.boite(ps, -3.55, 3.55, 4.62, 5.12, -.05, .42, PE, "xXyYZ", tp); B.pres and [B.boite(ps, -3.4, 3.4, 4.36 + k * .06, 4.40 + k * .06, -.02, .05, PE, "yYZ", tp) for k in range(4)]
    for u in (-3.60, 3.44): B.boite(ps, u, u + .17, .1, 4.65, -.05, .20, PE, "xXyYZ", tp); [B.signe(ps, "raies", u, u + .17, z0, z0 + .55, .206, tour=1) for z0 in (.12, .68)]
    B.boite(SOL, -5., 5., -11.9, -8.52, -.6, 0, BU, "xXyY"); B.nappe(R((0, 0, 0), (1, 0, 0), (0, 1, 0)), -5., 5., -11.9, -8.5, BU, 0, "plat", rangs=(-11.9, -10.8, -9.7), pas=1.25); B.bute([(-5, -11.9, 0), (5, -11.9, 0), (5, -8.5, 0), (-5, -8.5, 0)]); B.bute([(-3.4, -9.0, 0), (3.4, -9.0, 0), (3.4, -8.45, .1), (-3.4, -8.45, .1)]); B.boite(R((0, -9.0, -.005), (1, 0, 0), N3(V3(0, .55, .105))), -3.3, 3.3, 0, .60, -.02, .012, LM, "xXyYZ")
    [B.boite(ps, u, u + .28, .25, .85, 0, .16, PE, "xXyYZ", NOIR) for u in (-3.95, 3.67)]; B.panneau(ps, enseigne, 0, 5.95 if 0 else 6.35, 6.4 if 0 else 5.4, SOMBRE, .06) if 0 else B.panneau(ps, enseigne, 0, 5.72, 5.2, SOMBRE, .06); z = .004
    B.ligne(-3.3, -11.7, -3.3, -9.05, z, .12, "jaune"); B.ligne(3.3, -11.7, 3.3, -9.05, z, .12, "jaune"); B.au_sol("fleche", 0, -10.5, 1.3, 1.6, 0, z); B.au_sol("pneus", -1.6, -10.4, 3., .8, 90, z, .005); B.au_sol("huile1", 2.2, -10.9, 1.8, 1.4, 20, z, .006); B.au_sol("huile2", -3.2, -9.9, 2.6, 1.8, 15, z, .008, "ind_flaque"); B.au_sol("fissure", 3.4, -11., 2.6, 1.8, 170, z, .006)
    # small doors, the back doorway with its two sliding leaves
    B.porte(pn, 8.37, 9.67, .1, 2.33, tp, 110, -1); B.porte(pe, 4.33, 5.68, .1, 2.33, tp, 110, -1); B.porte(pw, -5.68, -4.33, .1, 2.33, tp, 110, 1)
    for a0, a1 in ((-11.35, -9.16), (-4.85, -2.62)): B.vantail(pn, a0, a1, .12, 3.7, TO, tp, SOMBRE, z=.06)
    B.rail_porte(pn, -11.45, -2.5, 3.78); [B.hublot(f, a, zz) for f, a, zz in ((ps, -4.6, 3.6), (ps, 4.6, 3.6), (pn, 7.9, 2.75), (pn, -2.1, 3.3), (pe, 6.2, 2.75), (pw, -3.8, 2.75))]
    B.signe(ps, f"n{num}", 7.0, 8.1, 1.4, 3.05, e); B.signe(ps, "quai", -9.6, -6.6, 1.7, 2.85, e); B.signe(ps, f"n{num}", -6.4, -5.65, 1.7, 2.85, e); B.panneau(pn, "sortie", 10.4, 1.9, .42, GRIS, .02 if mur == "tole" else .07); B.panneau(ps, "charge", 5.2, 2.0, .5, GRIS, .02 if mur == "tole" else .07); B.signe(pw, "affiche1", 1.0, 1.7, 1.3, 2.3, e); B.signe(pw, "affiche4", 1.8, 2.5, 1.28, 2.28, e)
    for f, k, a0, a1, z0, z1 in ((ps, "rouille1", -8.8, -7.0, 4.1, 5.75), (ps, "rouille2", 9.6, 10.6, 4., 5.75), (pe, "rouille1", -5.6, -4.4, 4.1, 5.75), (pw, "noir", 5.2, 6.4, 3.6, 5.75), (pn, "rouille1", 1.8, 3.2, 4.1, 5.75)): B.signe(f, k, a0, a1, z0, z1, .012)
    # the mezzanine and its stairs
    B.tablier(-12.78, 3.6, 12.78, 8.2, 3.75, LM, t=SOMBRE); P = (-12.6, -6.4, 0., 5.55, 12.6); [B.ipe((x, 3.68, .1), (x, 3.68, 3.6), (0, 1, 0), .22, .18, PE, acier) for x in P]; [B.bloc(SOL, x - .09, x + .09, 3.57, 3.79, .1, 3.6, "xXyY") for x in P]; B.ipe((-12.78, 3.68, 3.5), (12.78, 3.68, 3.5), (0, 0, 1), .26, .16, PE, acier)
    B.garde([(-12.75, 3.6, 3.75), (5.78, 3.6, 3.75)], 1.08, tg); B.garde([(7.32, 3.6, 3.75), (12.75, 3.6, 3.75)], 1.08, tg); B.escalier((6.55, -3.6, .1), (0, 1), 7.2, 3.65, 1.45, tg, SOMBRE); B.signe(R((0, 3.54, 0), (1, 0, 0), (0, 0, 1)), "lignes_s", -3.6, -2.6, 3.44, 3.80, .02)
    # floor
    z = .106; [B.ligne(*q, z, .09, "jaune") for q in ((-4.4, -8.2, -4.4, 3.4), (3.6, -8.2, 3.6, 3.4), (-12.5, 1.7, -4.4, 1.7), (8.6, -8.1, 8.6, 3.3))]; [B.au_sol("fleche", 0, y, 1.1, 1.4, 0, z) for y in (-6.4, 1.2)]; B.au_sol("pneus", -1.2, -3.2, 6., .85, 88, z, .005); B.au_sol("pneus", 1.4, -2., 6., .85, 93, z, .005); B.au_sol("huile1", 1.9, 2.6, 1.9, 1.5, 40, z, .006); B.au_sol("huile2", -3.2, -1.4, 1.8, 1.4, 0, z, .006); B.au_sol("huile1", .8, -7.4, 2.6, 1.7, 5, z, .008, "ind_flaque"); B.au_sol("fissure", -2.8, .8, 3., 2., 50, z, .006); [B.au_sol("n%d" % (i + 1), x, -4.75, .5, .75, 0, z) for i, x in enumerate((-11.6, -9.2, -7.8, -5.4))]; B.au_sol("hachures", 4.6, 7.9 - 1.1, 2.2, .5, 90, z) if 0 else None
    [B.lampe(x, y, 8.8, 6.2, VERT, 3.4, .34, 15.) for x, y in ((-8.5, -2.), (0., -4.6), (0., 0.6), (9.6, -2.6))]; [B.lampe(x, 6.0, 9., 6.4, VERT, 1.8) for x in (-8., 0., 8.)]; [B.lampe(x, 5.9, 3.6, 3.2, VERT, 1.4, .22, 8.) for x in (-10.6, 1.6, 7.1, 10.9)]
    # racks along both sides, the way in the middle stays free; packing tables; the storekeeper's glass office under the loft
    for i, x in enumerate((-11.6, -9.2, -7.8, -5.4)): rack(B, x, -1.55, .1, 90 if i % 2 else -90, 5.4, .85, haut=4.7, niv=(.12, 1.65, 3.2), t=tr, tl=tl)
    for i, x in enumerate((9.5, 11.9)): rack(B, x, -2.6, .1, -90 if i % 2 == 0 else 90, 5.4, .85, haut=4.7, niv=(.12, 1.65, 3.2), t=tr, tl=tl)
    bureau_vitre(B, -6., 5.3, -1.6, 8.1, .1, 2.9, ("s", -2.9, -1.95), CREME, ("s", "e", "w")); table(B, -5.2, 6.6, .1, -90, 1.7, .8); chaise(B, -4.4, 6.6, .1, 90); casiers(B, -3.6, 7.75, .1, 0, 3, GRIS); etagere(B, -5.3, 7.8, .1, 0, 1.1, .4); B.signe(R((0, 5.3, 0), (1, 0, 0), (0, 0, 1)), "tableau", -5.7, -4.5, 1.2, 1.8, -.028) if 0 else None; B.lampes.append((-3.8, 6.8, 2.85, (1.6, 1.25, .85), 6., False)); B.pres and B.tour((-3.8, 6.8, 2.99), [(0, -.09), (.14, -.07), (.17, 0)], LA_, 10)
    table(B, 1.6, 7.6, .1, 0, 2.6, .9, .88, tp=MACHINE); [carton(B, x, 7.6, .98, a, w, .45, hh) for x, a, w, hh in ((.8, 3, .6, .4), (1.6, -5, .5, .3), (2.3, 2, .55, .45))]; palette(B, 3.2, 5.8, .1, 90); [carton(B, 3.2 + ex, 5.8 + ey, .244 + k * .42, 90, .58, .40, .41) for ex in (-.21, .21) for ey in (-.3, .3) for k in range(2 if ex < 0 else 3)]; B.bloc(SOL, 2.75, 3.65, 5.2, 6.4, .1, 1.45, "xXyYZ"); chariot(B, -1.9, -5.6, .1, 200, JAUNE, 1); transpalette(B, 2.6, 1.4, .1, 30)
    [caisse(B, x, y, .1, a, 1.2, .8, hh, k=k) for x, y, a, hh, k in ((12.0, 1.35, 90, .95, "n5"), (4.6, -7.5, 0, .9, "n2"), (-12.2, -7.4, 90, 1.0, None), (-11.1, -7.5, 0, .8, "n8"))]; caisse(B, 4.65, -7.5, 1.0, 0, 1.0, .7, .7, VERT); [fut(B, x, y, .1, c) for x, y, c in ((12.5, -7.9, BLEU), (11.85, -7.92, BLEU), (12.48, -7.25, ROUGE), (12.4, 2.5, VERT))]
    # up there: light goods, benches
    etagere(B, -9.6, 7.85, 3.75, 0, 2.2, .5); etagere(B, -7.0, 7.85, 3.75, 0, 2.2, .5); etabli(B, 1.2, 7.75, 3.75, 0, 2.6); caisse(B, -3.6, 5.6, 3.75, 0, 1.2, .8, .6); caisse(B, 3.0, 6.6, 3.75, 90, 1.1, .75, .55); caisse(B, 11.0, 6.5, 3.75, 0, 1.3, .85, .60, OLIVE); carton(B, -11.8, 5.2, 3.75, 90, .7, .5, .5); carton(B, -11.8, 5.75, 3.75, 86, .6, .45, .45); casiers(B, 5.2, 7.85, 3.75, 0, 4, VERT)
    fi = R((0, -8.5 + (.28 if mur != "tole" else .17), 0), (-1, 0, 0), (0, 0, 1)); fw = R((-13. + (.28 if mur != "tole" else .17), 0, 0), (0, 1, 0), (0, 0, 1)); fe = R((13. - (.28 if mur != "tole" else .17), 0, 0), (0, -1, 0), (0, 0, 1)); fn = R((0, 8.5 - (.28 if mur != "tole" else .17), 0), (1, 0, 0), (0, 0, 1))
    [extincteur(B, f, a) for f, a in ((fi, 4.25), (fw, 3.4), (fe, -3.6))]; B.panneau(fi, "fumer", 4.25, 1.95, .36, GRIS, .012); B.panneau(fi, "casque", -4.3, 1.95, .36, GRIS, .012); B.panneau(fw, "sortie", 5.0, 2.62, .4, VERT, .012); B.panneau(fe, "sortie", -5.0, 2.62, .4, VERT, .012); B.panneau(fn, "tableau", 3.6, 1.7, 1.4, BRUN, .02); armoire_elec(B, -12.45, 2.6, .1, 90, 1.0, 1.7, .35)
    B.tuyau([(-12.7, 8.15, .1), (-12.7, 8.15, 5.35), (12.6, 8.15, 5.35)], .06, PE, ROUGE); B.tuyau([(12.7, -8.1, .1), (12.7, -8.1, 5.3), (4.2, -8.1, 5.3)], .05, PE, GRIS); B.tuyau([(-12.7, -8.1, 5.3), (-4.2, -8.1, 5.3), (-4.2, -8.1, 3.6)], .05, PE, GRIS)
def depot_loin(mur, t, enseigne, tp, toit=(ON, 0)):
    m, tt = dict(brique=(BR, 0), claire=(BC, 0), beton=(BE, 0), use=(BU, 0), tole=(TO, t))[mur]
    def f(B): h = Halle(B, x0=-13., y0=-8.5, x1=13., y1=8.5, he=7.6, hr=10.4, tc=SOMBRE); caisson(B, h, m, tt, toit, PD_, FD_); B.boite(h.F["s"], -3.55, 3.55, 4.62, 5.12, 0, .42, PE, "xXyYZ", tp); B.signe(h.F["s"], enseigne, -2.6, 2.6, 5.24, 6.2, .06); B.boite(SOL, -5., 5., -11.9, -8.5, -.6, 0, BU, "xXyYZ"); [B.boite(h.F["n"], a0, a1, .1, 3.7, .06, .12, TO, "xXyYZ", tp) for a0, a1 in ((-11.35, -9.16), (-4.85, -2.62))]
    return f
def caisson(B, h, m, t, toit, portes, fen):
    """The far shell: walls with dark openings, roof."""
    for c in "snew":
        r = h.F[c]; a0, a1 = h.bout(c); H = h.sous(c); B.nappe(r, a0, a1, h.bas, H, m, t, "plat", [], rangs=(h.bas,), pas=99) if not callable(H) else [B.nappe(r, u0, u1, h.bas, H, m, t, "plat", [], rangs=(h.bas,), pas=99) for u0, u1 in ((a0, (a0 + a1) / 2), ((a0 + a1) / 2, a1))]
        for p in portes + fen:
            if p[0] == c: u0, u1 = h.lo(c, p[1], p[2]); z0, z1 = (h.z0, h.z0 + p[3]) if p in portes else (p[3], p[4]); B.face(r, [(u0, z0, .03), (u1, z0, .03), (u1, z1, .03), (u0, z1, .03)], "ind_noir")
        B.boite(r, a0, a1, h.bas, h.z0 + .3, 0, .05, BE, "YZ")
    h.toit(*toit)
D3 = dict(vieux="depot", pied=(-13., -8.5, 13., 8.5), butin=AV["depot"])
def D_(loin, **k): return dict(D3, f=lambda B: depot(B, **k), loin=loin)
E3 = dict(vieux="entrepot", pied=(-10.5, -7.5, 10.5, 7.5), butin=AV["entrepot"])
def E_(loin, **k): return dict(E3, f=lambda B: entrepot(B, **k), loin=loin)
PIECES = dict(
    entrepot_ind_1=E_(entrepot_loin("brique", 0, "val", VERT), mur="brique", tp=VERT, enseigne="val", num=2),
    entrepot_ind_2=E_(entrepot_loin("tole", VERT, "fret", JAUNE), mur="tole", t=VERT, ti=CREME, tp=JAUNE, enseigne="fret", num=4, acier=BRUN),
    entrepot_ind_3=E_(entrepot_loin("use", 0, "camp", OLIVE), mur="use", tp=OLIVE, enseigne="camp", num=1, mil=True, tg=OLIVE, acier=OLIVE),
    depot_ind_1=D_(depot_loin("tole", ROUGE, "lac", GRIS), mur="tole", t=ROUGE, tp=GRIS, enseigne="lac", num=3),
    depot_ind_2=D_(depot_loin("claire", 0, "coop", VERT), mur="claire", tp=VERT, enseigne="coop", num=1, tl=JAUNE, tr=VERT),
)
