"""CLAIR-ALLÉE: four detached houses, all different, with garage (pavillon_1..4), and their gardens (jardin_1..4), to be placed at the same x, y, z, tour. Front to the south, the street at y = -17 or so."""
from base272 import *
V = lambda f, v: (lambda s: f(s, v))
def garage_(s, v=0):
    s.fait(etabli, 2.3, .8, 1.3, devant=.7, dit=False, L=2.2, d=.7); s.mur("d_rack", dit=False); [s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(3)]; s.mur("d_boite_outils", devant=.2, dit=False); s.mur("pneu", devant=0., dit=False); s.mur("d_bidon", devant=0., dit=False); s.butin(2)
def buanderie(s, v=0): s.papier(BLANC); s.mur("d_lave_linge"); s.fait(lave_linge, .68, .62, .9, devant=.4, dit=False, t=BLANC); s.mur("d_etagere_a", devant=.2, dit=False); s.mur("d_seau", devant=0., dit=False); s.butin(1)
def entree(s, v=0): s.papier((SABLE, AMANDE, PAILLE)[v % 3]); s.mur(("d_console", "d_banc", "d_commode_a")[v % 3], devant=.4, dit=False); plante_(s); s.cadres("ile", "tableau0", w=.9, h=.55)
def cuisine_1(s): s.papier(PAILLE, TI, 1.1, tb=AMANDE); s.fait(cuisine, 2.5, .64, .95, devant=.7, fenetre=True, L=2.4, t=AMANDE); s.mur("d_frigo_a"); s.fait(cuisine_haute, .9, .4, 2.05, devant=.3, dit=False); s.mur("d_etagere_a", devant=.2, dit=False); s.mur("d_poubelle", devant=0., k=.75, dit=False); s.cadres("menu", w=.62, h=.62); s.tapis(8, e=.7); s.butin(1)
def salle_a_manger(s, v=0): s.papier((AMANDE, PAILLE, ROSE)[v % 3]); m = s.repas("d_table_e", "d_chaise_ecole", 3); s.sur(m, "d_vase_a"); s.mur("d_buffet_b"); s.tapis((9, 6)[v % 2], a=90 * (s.x1 - s.x0 > s.y1 - s.y0)); tableaux(s, 2); plante_(s); s.butin(1)
def pavillon_1(B):
    LEGER[0] = True
    L = LO[0]; X0, XG, X1, Y0, Y1 = -7.5, 2.9, 7.5, -5., 6.; Z = [.15, 3.05]; ZT = 5.8; te = PAILLE; o = dict(tc=BLANC, volet=BLEU, jambe=0); p = dict(tc=BLANC, tp=BLEU); B.sol_ext = 0.
    if B.pres: L.clear(); NIVEAUX.update(Z + [.05])
    T = [("s", -.65, .45, .15, 2.35, "p", dict(p, cote=-1, jambe=0)), ("s", -6.6, -5.2, 1.0, 2.4, "f", dict(o, fleurs=1)), ("s", -4.4, -3.0, 1.0, 2.4, "f", dict(o, fleurs=1)), ("s", 1.2, 2.2, 1.2, 2.3, "f", dict(o, volet=None)), ("w", -3.6, -2.2, 1.0, 2.4, "f", o), ("w", 2.6, 4.0, 1.0, 2.4, "f", o), ("n", -3.9, -2.5, .15, 2.4, "b", dict(tc=BLANC, jambe=0)), ("n", -.6, .5, .15, 2.3, "p", dict(p, cote=1)), ("n", 1.1, 2.3, 1.1, 2.3, "f", dict(o, volet=None)), ("e", .7, 1.8, .15, 2.25, "p", dict(p, cote=1, ouvre=100))] + [("s", x - .6, x + .6, 3.95, 5.25, "f", dict(o, fleurs=1)) for x in (-5.9, -3.7, .2)] + [("n", x - .6, x + .6, 3.95, 5.25, "f", o) for x in (-5.6, -3.4, .4)] + [("w", -2.9, -1.7, 3.95, 5.25, "f", o), ("e", -3.0, -2.0, 4.3, 5.25, "f", dict(o, volet=None))]
    murs4(B, X0, XG, Y0, Y1, -.6, ZT, T, .28, EN, te, EN, CREME); soubassement(B, X0, XG, Y0, Y1, T, .6, BR, "e"); seuils(B, [t for t in T if t[0] != "e"], X0, XG, Y0, Y1, .15)
    Tg = [("s", 3.7, 6.7, 0.05, 2.35, "g", dict(tc=BLANC, tp=BLANC)), ("n", 5.6, 6.7, .05, 2.2, "p", dict(p, cote=1)), ("e", -3.2, -2.0, 1.3, 2.2, "f", dict(tc=BLANC, jambe=0))]
    murs4(B, XG, X1, -6., 2.5, -.6, 2.8, Tg, .22, EN, te, EN, 0, sauf="w"); soubassement(B, XG, X1, -6., 2.5, Tg, .6, BR, "w"); mur(B, (XG, Y0), (XG, -6.), -.6, 2.8, .22, EN, EN, te, 0)
    toit(B, X0, XG, Y0, Y1, ZT, 8.45, "x", .45, .30, TU, EN, te, goutt=BLANC); toit(B, XG, X1 + .0, -6., 2.5, 2.8, 4.1, "y", .3, .25, TU, EN, te, ep=.22, goutt=BLANC); cheminee_toit(B, -5.6, 2.2, 7., 9.2)
    f = R((0, Y0, 0), (1, 0, 0), (0, 0, 1)); applique(B, f, .75, 2.2); applique(B, R((0, Y1, 0), (-1, 0, 0), (0, 0, 1)), -.85, 2.1); B.boite(SOL, -1.1, .9, Y0 - 1.1, Y0, 2.62, 2.72, PL, FACE); B.bloc(SOL, -1.1, .9, Y0 - 1.1, Y0, 2.62, 2.72); [B.loin or B.barre((x, Y0 - 1.0, 2.62), (x, Y0, 1.95), (1, 0, 0), .08, .08, PO, 0, False) for x in (-1., .8)]
    if not B.pres: return
    H = montee(B, (-1.32, -1.8), (0, 1), 3.7, 1.1, Z[0], Z[1], True, True, -1, BLANC); plancher(B, X0 + .28, XG - .28, Y0 + .28, Y1 - .28, Z[0], .1, PL, 0, EN, 0, bords=""); plancher(B, X0 + .28, XG - .28, Y0 + .28, Y1 - .28, Z[1], .25, PL, 0, EN, 0, trous=[H], bords="", pas=2.4); plancher(B, X0 + .28, XG - .28, Y0 + .28, Y1 - .28, ZT, .2, EN, 0, EN, 0, bords="", pas=2.4); plancher(B, XG, X1 - .22, -5.78, 2.28, .05, .1, BE, 0, EN, 0, bords=""); B.bute([(XG, -6, .05), (X1, -6, .05), (X1, -5.7, .05), (XG, -5.7, .05)])
    h = 2.65; hh = 2.55
    etage(B, L, Z[0], h, [("x", -1.9, -4.72, 5.72, [-3.3, 4.4]), ("x", .7, -4.72, 3.0, [-3.4, .4]), ("y", 3.0, -1.9, 2.62, [0.]), ("y", .8, -7.22, -2.0, [(-4.6, -2.6)]), ("y", -1.6, .7, 2.62)],
        [(-7.22, -4.72, -2.0, .8, V(m_sejour, 1)), (-7.22, .9, -2.0, 5.72, V(salle_a_manger, 0)), (-1.9, 3.1, 2.62, 5.72, cuisine_1), (.7, -4.72, 2.62, -1.6, V(m_wc, 0)), (.7, -1.5, 2.62, 3.0, buanderie), (-1.9, -4.72, .6, -2.2, V(entree, 0), dict(murs="swe"))], g=1)
    etage(B, L, Z[1], hh, [("x", -1.9, -4.72, 5.72, [-3.2, 2.5]), ("x", .7, -4.72, 3.0, [-3.3]), ("y", 3.0, -1.9, 2.62, [.0]), ("y", .3, -7.22, -2.0)],
        [(-7.22, -4.72, -2.0, .3, V(m_chambre, 0)), (-7.22, .4, -2.0, 5.72, V(m_enfant, 0)), (.7, -4.72, 2.62, 3.0, V(m_bain, 0)), (-1.9, 3.1, 2.62, 5.72, lambda s: m_grenier(s, 0)), (-1.9, -4.72, .6, -2.4, V(m_palier, 1), dict(murs="swe"))], g=2)
    s = Salle(B, L, XG, -5.78, X1 - .22, 2.28, .05, 2.6, 3, plinthe=None); garage_(s, 0)
def pavillon_2(B):
    LEGER[0] = True
    L = LO[1]; Z = [.15, 3.0]; te = AZUR; o = dict(tc=BLANC, volet=BLANC, jambe=0); p = dict(tc=BLANC, tp=TOMATE); B.sol_ext = 0.; X0, XM, X1, YA, YB, Y1 = -7., -.2, 7., -5.5, -2.5, 5.5; ZE = 5.3
    if B.pres: L.clear(); NIVEAUX.update(Z + [.05])
    T = [("s", -5.0, -2.2, .75, 2.45, "f", dict(o, volet=None, fleurs=1)), ("w", -4.0, -2.6, 1.0, 2.35, "f", o), ("w", 3.2, 4.4, 1.0, 2.3, "f", o), ("n", -5.2, -4.1, .15, 2.3, "p", dict(p, cote=-1)), ("n", -2.8, -1.6, 1.05, 2.3, "f", o), ("s", -4.4, -2.8, 3.9, 5.2, "f", dict(o, fleurs=1)), ("n", -4.4, -3.0, 3.9, 5.1, "f", o), ("e", -4.2, -3.2, 1.0, 2.3, "f", dict(o, volet=None))]
    murs4(B, X0, XM, YA, Y1, -.6, ZE, T, .28, EN, te, EN, CREME); soubassement(B, X0, XM, YA, Y1, T, .55, BRC, "e"); seuils(B, [t for t in T if t[0] != "e"], X0, XM, YA, Y1, .15)
    Tb = [("s", .5, 1.7, .15, 2.35, "p", dict(p, cote=1)), ("s", 3.6, 6.4, .05, 2.3, "g", dict(tc=BLANC, tp=BLANC)), ("n", .6, 1.8, 1.05, 2.3, "f", o), ("n", 4.6, 5.7, .05, 2.2, "p", dict(p, cote=1)), ("e", 1.0, 2.2, 1.2, 2.2, "f", dict(tc=BLANC, jambe=0))]
    murs4(B, XM, X1, YB, Y1, -.6, 2.9, Tb, .28, BRC, 0, EN, 0, sauf="w"); seuils(B, [t for t in Tb if t[3] > .1], XM, X1, YB, Y1, .15)
    toit(B, X0, XM, YA, Y1, ZE, 7.95, "y", .4, .35, TU2 if 0 else TU, PL, 0, goutt=BLANC)
    # the low wing and its porch under one long slope, leaning on the high part
    r_ = R((XM, YA - .1, 2.55), (1, 0, 0), N3(V3(0, 8.6, 2.2))); l = math.hypot(8.6, 2.2); W = X1 + .3 - XM; B.nappe(r_, 0, W, 0, l, TU, 0, "plat", rangs=(0, l / 2), pas=2.4); B.loin or B.nappe(r_, 0, W, 0, l, PL, 0, "plat", rangs=(0, l / 2), pas=2.4, dz=-.14, envers=True); B.bute([r_.p(0, 0), r_.p(W, 0), r_.p(W, l), r_.p(0, l)]); B.bute([r_.p(0, l, -.14), r_.p(W, l, -.14), r_.p(W, 0, -.14), r_.p(0, 0, -.14)]); B.pres and (B.boite(r_, 0, W, -.02, .03, -.16, .04, PO, "xXyZz"), B.boite(r_, W - .08, W + .02, 0, l, -.17, .05, PO, "xXyZz"))
    y2 = YA - .1 + 8.6; z2 = 4.75; r2 = R((X1 + .3, Y1 + .3, 3.0), (-1, 0, 0), N3(V3(0, -(Y1 + .3 - y2), z2 - 3.0))); l2 = math.hypot(Y1 + .3 - y2, z2 - 3.0); B.nappe(r2, 0, W, 0, l2, TU, 0, "plat", rangs=(0,), pas=2.4); B.loin or B.nappe(r2, 0, W, 0, l2, PL, 0, "plat", rangs=(0,), pas=2.4, dz=-.14, envers=True); B.bute([r2.p(0, 0), r2.p(W, 0), r2.p(W, l2), r2.p(0, l2)]); B.boite(SOL, XM, X1 + .3, y2 - .1, y2 + .1, z2 - .04, z2 + .08, SE, "xXyYZ")
    for q in ([(X1, YB, 2.9), (X1, Y1, 2.9), (X1, y2, z2 - .1), (X1, YB, 3.18)],): quad(B, q, (1, 0, 0), PL, bute=True); B.loin or quad(B, [(X1 - .28, *p[1:]) for p in q], (-1, 0, 0), PL, bute=True)
    [(B.barre((x, YA + .1, 0), (x, YA + .1, 2.5), (1, 0, 0), .16, .16, BO, BLANC, False), B.bloc(SOL, x - .08, x + .08, YA + .02, YA + .18, 0, 2.5, "xXyY")) for x in (.1, 3.3, 6.8)]; B.boite(SOL, XM, X1 + .1, YA + .02, YA + .18, 2.34, 2.52, BO, "xXyYzZ", BLANC); B.boite(SOL, XM, 3.2, YA, YB, -.3, .12, PL, "xXyZ", 0, "x"); B.bloc(SOL, XM, 3.2, YA, YB, -.3, .12, "xXyZ")
    f = R((0, YB, 0), (1, 0, 0), (0, 0, 1)); applique(B, f, 2.05, 2.1); applique(B, R((0, Y1, 0), (-1, 0, 0), (0, 0, 1)), 3.75, 2.1); cheminee_toit(B, -5.2, 1.5, 6.2, 8.7, BRC)
    if B.pres: banc(B, 2.6, YB - .3, .12, 0, 1.0, .4); garni(B, "d_fauteuil_b", .55, YA + .75 + .3, .12, 90, mur=False) if 0 else None; jardiniere_(B, 1.6, YA + .3, .12)
    if not B.pres: return
    H = montee(B, (-6.14, -1.4), (0, 1), 3.7, 1.1, Z[0], Z[1], True, True, -1, BLANC); plancher(B, X0 + .28, XM - .28, YA + .28, Y1 - .28, Z[0], .1, PL, 0, EN, 0, bords=""); plancher(B, X0 + .28, XM - .28, YA + .28, Y1 - .28, Z[1], .25, PL, 0, EN, 0, trous=[H], bords="", pas=2.4); plancher(B, X0 + .28, XM - .28, YA + .28, Y1 - .28, ZE, .15, EN, 0, EN, 0, bords="", pas=2.4)
    plancher(B, XM, 3.0, YB + .28, Y1 - .28, .15, .1, SE, 0, EN, 0, bords="X"); plancher(B, 3.0, X1 - .28, YB + .02, Y1 - .28, .05, .1, BE, 0, EN, 0, bords=""); plancher(B, XM, X1 - .28, YB + .28, Y1 - .28, 2.9, .12, EN, 0, EN, 0, bords="")
    mur(B, (XM - .28, -3.0), (XM - .28, -2.9), 0, 2., .01, EN, EN, bute=False) if 0 else None
    etage(B, L, Z[0], 2.6, [("y", .4, -5.55, -.48, [-1.2]), ("x", -5.45, .5, 2.3)], [(-6.72, -5.22, -.48, .4, V(m_sejour, 1), dict(pris=[(-6.72, -2.4, -5.5, .4)])), (-5.45, .5, -.48, 5.22, V(m_cuisine, 0), dict(murs="nse")), (-6.72, 2.3, -5.45, 5.22, None, dict(murs="nw", lampe_=None))], g=4)
    etage(B, L, Z[1], 2.15, [("x", -4.25, -5.22, 5.22, [-2.2, 3.2]), ("y", .2, -4.25, -.48)], [(-4.25, -5.22, -.48, .2, V(m_chambre, 1)), (-4.25, .3, -.48, 5.22, V(m_bain, 1)), (-6.72, -5.22, -4.35, -2.4, V(m_palier, 0), dict(murs="swe", lampe_=1.)), (-6.72, 3.4, -4.35, 5.22, V(m_palier, 1), dict(murs="nw", lampe_=None))], g=5)
    mur(B, (3.0, YB + .28), (3.0, Y1 - .28), .05, 2.8, .12, EN, EN, 0, 0, [(3.0, 4.1, .05, 2.2)]); retient(R((2.94, YB + .28, 0), (0, 1, 0), (0, 0, 1)), [(3.0, 4.1, .1, 2.2)])
    retient(R((XM - .14, 0, 0), (0, 1, 0), (0, 0, 1)), [(1.2, 2.3, .15, 2.3)])
    s = Salle(B, L, XM, YB + .28, 2.88, Y1 - .28, .15, 2.6, 6); entree(s, 1); s.mur("d_bureau_bois", "ne", devant=.2, fenetre=True); s.mur("d_etagere_a", dit=False); s.tapis(2); s.butin(1); s = Salle(B, L, 3.0, YB + .28, X1 - .28, Y1 - .28, .05, 2.7, 7, plinthe=None); garage_(s, 1)
BRC = "ind_brique_claire"
def jardiniere_(B, x, y, z, a=0): import village; village.jardiniere(B, x, y, z, a, 1.6)
def pavillon_3(B):
    LEGER[0] = True
    L = LO[2]; X0, XG, X1, Y0, Y1 = -8., 3.6, 8., -5., 5.; z = .15; ZT = 3.1; te = BLANC; o = dict(tc=SOMBRE, jambe=None); p = dict(tc=SOMBRE, tp=AMANDE); B.sol_ext = 0.
    if B.pres: L.clear(); NIVEAUX.update([z, .05])
    T = [("s", -7.0, -4.9, z, 2.65, "v", dict(tc=SOMBRE)), ("s", -4.9, -3.7, z, 2.65, "q", dict(tc=SOMBRE, cote=1)), ("s", -3.7, -2.2, z, 2.65, "v", dict(tc=SOMBRE)), ("s", -.95, .15, z, 2.35, "p", dict(p, cote=1)), ("s", 1.2, 2.8, 1.05, 2.3, "f", dict(o, fleurs=1)), ("w", -.05, 1.0, z, 2.3, "p", dict(p, cote=1)), ("w", -3.6, -1.6, 1.0, 2.4, "f", o), ("n", -6.6, -5.0, 1.0, 2.35, "f", o), ("n", -2.5, -.9, 1.0, 2.35, "f", o), ("n", 1.4, 2.4, 1.4, 2.35, "f", o), ("e", -.1, .95, z, 2.25, "p", dict(p, cote=1, ouvre=100))]
    murs4(B, X0, XG, Y0, Y1, -.6, ZT, T, .28, EN, te, EN, CREME); seuils(B, [t for t in T if t[0] != "e"], X0, XG, Y0, Y1, z); [B.boite(R((0, Y0, 0), (1, 0, 0), (0, 0, 1)), a, b_, .1 if 0 else -.3, ZT - .05, 0, .05, PL, "xXYZ", 0, "y") for a, b_ in ((-1.95, -1.05), (.25, .95))]
    soubassement(B, X0, XG, Y0, Y1, T, .35, "ind_pierre" if 0 else PI, "e")
    Tg = [("s", 4.4, 7.2, .05, 2.35, "g", dict(tc=SOMBRE, tp=AMANDE)), ("n", 5.9, 7.0, .05, 2.2, "p", dict(p, cote=1)), ("e", -.6, .8, 1.3, 2.2, "f", dict(tc=SOMBRE))]
    murs4(B, XG, X1, -4.2, 4.2, -.6, 2.75, Tg, .22, PL, 0, EN, 0, sauf="w")
    toit(B, X0, XG, Y0, Y1, ZT, 5.5, "x", .6, .5, AR, EN, te, goutt=SOMBRE); B.boite(SOL, XG, X1 + .25, -4.45, 4.45, 2.75, 2.95, BE, "XyYzZ"); B.bloc(SOL, XG, X1 + .25, -4.45, 4.45, 2.75, 2.95); cheminee_toit(B, -6.3, 1.6, 4.2, 6.1, "ind_moellon"); applique(B, R((0, Y0, 0), (1, 0, 0), (0, 0, 1)), -1.3, 2.1)
    plancher(B, -7.4, -1.8, Y0 - 3.0, Y0, .12, .3, PL, 0, None, 0, bords="xXy")                   # the wooden deck before the great window
    if B.pres: jardiniere_(B, -7.1, Y0 - 1.6, .12, 90); garni(B, "d_table_c", -2.4, Y0 - 1.6, .12, 90, mur=False) if 0 else banc(B, -2.1, Y0 - 1.6, .12, -90, 1.8, .4, mur=False)
    if not B.pres: return
    plancher(B, X0 + .28, XG - .28, Y0 + .28, Y1 - .28, z, .1, PL, 0, EN, 0, bords=""); plancher(B, X0 + .28, XG - .28, Y0 + .28, Y1 - .28, ZT, .2, EN, 0, EN, 0, bords="", pas=2.4); plancher(B, XG, X1 - .22, -3.98, 3.98, .05, .1, BE, 0, EN, 0, bords=""); B.bute([(XG, -4.2, .05), (X1, -4.2, .05), (X1, -3.9, .05), (XG, -3.9, .05)])
    etage(B, L, z, 2.75, [("y", -.4, -7.72, 3.32, [(-3.6, -2.0), (-.9, .2), 2.2]), ("x", -1.3, -4.72, -.4, []), ("x", .6, -4.72, -.4, [-3.2]), ("y", 1.05, -7.72, 3.32, [-4.6, -2.6, 1.2]), ("x", -3.6, 1.15, 4.72), ("x", .4, 1.15, 4.72)],
        [(-7.72, -4.72, -1.4, -.4, V(m_sejour, 3)), (-1.3, -4.72, .5, -.4, V(entree, 2)), (.6, -4.72, 3.32, -.4, lambda s: m_cuisine(s, 1, False)), (-7.72, -.3, 3.32, 1.05, lambda s: (s.papier(SABLE), tableaux(s, 4))), (-7.72, 1.15, -3.7, 4.72, V(m_chambre, 2)), (-3.6, 1.15, .3, 4.72, V(m_enfant, 0)), (.4, 1.15, 3.32, 4.72, V(m_bain, 0))], g=3)
    s = Salle(B, L, XG, -3.98, X1 - .22, 3.98, .05, 2.55, 3, plinthe=None); garage_(s, 2)
def lucarne(B, x, s_, yf, he, k, zl, te, w=.75, tc=BLANC, m=TU, z0=None):
    """A dormer standing on the front wall y = yf (s_: -1 south, 1 north): its window, cheeks, ceiling and small roof. The slope goes up by k."""
    yl = yf - s_ * (zl - he) / k; r = R((0, yf, 0), (-s_, 0, 0), (0, 0, 1)); u = -s_ * x; t = (u - .5, u + .5, z0, zl - .22)
    r = mur(B, (x + s_ * w, yf), (x - s_ * w, yf), he, zl, .24, EN, EN, te, 0, () if B.loin else [(w - .5, w + .5, max(z0, he), zl - .22)]); habille(B, r, (w - .5, w + .5, max(z0, he), zl - .22), "f", dict(tc=tc, jambe=0, fleurs=0), .24)
    for g in (-1, 1): a = x + g * w; quad(B, [(a, yf, he), (a, yf, zl), (a, yl, zl)], (g, 0, 0), EN, te, bute=True); B.loin or quad(B, [(a - g * .1, yf, he), (a - g * .1, yf, zl), (a - g * .1, yl, zl)], (-g, 0, 0), EN, 0, bute=True)
    B.loin or quad(B, [(x - w, yf, zl), (x + w, yf, zl), (x + w, yl, zl), (x - w, yl, zl)], (0, 0, -1), EN, 0, bute=True); yr = yf - s_ * (zl + .65 - he) / k; toit2(B, x - w, x + w, min(yf, yr), max(yf, yr), zl, zl + .65, "y", .18, .12, m=m, bute=False); P = ((x - w, yf), (x + w, yf)) if s_ < 0 else ((x + w, yf), (x - w, yf)); pig(B, P, zl, .65, .1, EN, te)
def pavillon_4(B):
    LEGER[0] = True
    L = LO[3]; X0, XG, X1, Y0, Y1 = -6.5, 1.9, 6.5, -5., 5.; Z = [.15, 3.0]; he, hf = 4.35, 8.9; k = (hf - he) / 5.; te = ROSE; o = dict(tc=BLANC, volet=VERT, jambe=0); p = dict(tc=BLANC, tp=VERT); B.sol_ext = 0.; zl = 5.35
    if B.pres: L.clear(); NIVEAUX.update(Z + [.05])
    T = [("s", -2.85, -1.75, .15, 2.35, "p", dict(p, cote=1, jambe=0)), ("s", -5.6, -4.2, 1.0, 2.35, "f", dict(o, fleurs=1)), ("s", -.6, .8, 1.0, 2.35, "f", dict(o, fleurs=1)), ("w", -3.6, -2.2, 1.0, 2.35, "f", o), ("w", 2.4, 3.6, 1.05, 2.3, "f", o), ("n", -4.2, -3.1, .15, 2.3, "p", dict(p, cote=1)), ("n", -2.4, -1.2, 1.05, 2.3, "f", o), ("n", .2, 1.1, 1.3, 2.25, "f", dict(o, volet=None)), ("w", -2.6, -1.4, 3.95, 5.2, "f", o), ("w", 1.9, 3.0, 3.95, 5.2, "f", o)]
    murs4(B, X0, XG, Y0, Y1, -.6, he, [t for t in T if t[4] < he], .28, EN, te, EN, CREME, sauf="w"); soubassement(B, X0, XG, Y0, Y1, T, .6, "ind_moellon", "e"); seuils(B, T, X0, XG, Y0, Y1, .15)
    # west gable with its upper windows, in one wall cut by the slopes
    murs4(B, X0, XG, Y0, Y1, -.6, he, [t if t[4] < he else (*t[:4], he, "o") for t in T if t[0] == "w"] if 0 else [t for t in T if t[0] == "w" and t[4] < he], .28, EN, te, EN, CREME, sauf="sne")
    for a0, a1, h_ in ((0., 10., 0),): pig(B, ((X0, Y1), (X0, Y0)), he, hf - he, .28, EN, te); pig(B, ((XG, Y0), (XG, Y1)), he, hf - he, .28, EN, te)
    LS, LN = (-4.3, -.4), (-4.6, .2)
    # the slopes, open under the dormers
    for s_, Lx in ((-1, LS), (1, LN)):
        yb = s_ * (5. + .35); n = N3(V3(0, -s_ * 1., k)); x = V3(-s_, 0, 0); r = R((X0 - .3 if s_ < 0 else XG + .3, yb, he - .35 * k), x, n); W = XG - X0 + .6; lp = 5.35 * math.hypot(1, k); l0 = .35 * math.hypot(1, k); l1 = (.35 + (zl - he) / k) * math.hypot(1, k); q = [tuple(sorted(((v - .75 - (X0 - .3)) if s_ < 0 else (XG + .3 - v - .75), (v + .75 - (X0 - .3)) if s_ < 0 else (XG + .3 - v + .75)))) + (l0, l1) for v in Lx]
        for m_, dz, en in ((TU, 0., False),) + (((EN, -.16, True),) if not B.loin else ()): B.nappe(r, 0, W, 0, lp, m_, 0, "plat", [] if B.loin else q, rangs=(0, lp / 2), pas=2.4, dz=dz, envers=en)
        A = sorted({0., W, *[v for c in q for v in c[:2]]})
        for a, b_ in zip(A[:-1], A[1:]):
            v0 = l1 if any(c[0] < (a + b_) / 2 < c[1] for c in q) else 0.; B.bute([r.p(a, v0), r.p(b_, v0), r.p(b_, lp), r.p(a, lp)]); B.bute([r.p(a, lp, -.16), r.p(b_, lp, -.16), r.p(b_, v0, -.16), r.p(a, v0, -.16)])
        if B.pres: [B.boite(r, *c, -.02, .03, -.16, .03, PO, "xXyYz") for c in ((0, W),)]; [B.boite(r, *c, 0, lp, -.16, .04, PO, "xXyZ") for c in ((-.02, .08), (W - .08, W + .02))]
        [lucarne(B, v, s_, s_ * 5., he, k, zl, te, z0=3.95 if 0 else he + .02) for v in Lx]
    B.loin or B.barre((X0 - .3, 0, hf + .02), (XG + .3, 0, hf + .02), (0, 0, 1), .26, .10, SE, 0, True); cheminee_toit(B, -5.4, 1.2, 7.2, 9.6)
    Tg = [("s", 2.6, 5.6, .05, 2.35, "g", dict(tc=BLANC, tp=VERT)), ("n", 4.6, 5.7, .05, 2.2, "p", dict(p, cote=1)), ("e", -2.8, -1.6, 1.3, 2.2, "f", dict(tc=BLANC, jambe=0))]; murs4(B, XG, X1, -6., 1.6, -.6, 2.7, Tg, .22, EN, te, EN, 0, sauf="w"); mur(B, (XG, Y0), (XG, -6.), -.6, 2.7, .22, EN, EN, te, 0); soubassement(B, XG, X1, -6., 1.6, Tg, .6, "ind_moellon", "w"); toit(B, XG, X1, -6., 1.6, 2.7, 4.2, "y", .3, .25, TU, EN, te, ep=.22, goutt=BLANC)
    applique(B, R((0, Y0, 0), (1, 0, 0), (0, 0, 1)), -3.2, 2.15)
    if not B.pres: return
    H = montee(B, (-4.4, -.24), (1, 0), 3.7, 1.1, Z[0], Z[1], True, True, 1, BLANC); xi0, xi1, yi = X0 + .28, XG - .28, 4.72
    plancher(B, xi0, xi1, -yi, yi, Z[0], .1, PL, 0, EN, 0, bords=""); plancher(B, xi0, xi1, -yi, yi, Z[1], .25, PL, 0, EN, 0, trous=[H], bords="", pas=2.4); zc = 5.7; yc = 5. - (zc + .1 - he) / k; plancher(B, xi0, xi1, -yc, yc, zc, .12, EN, 0, EN, 0, bords="", pas=2.4); plancher(B, XG, X1 - .22, -5.78, 1.38, .05, .1, BE, 0, EN, 0, bords=""); B.bute([(XG, -6, .05), (X1, -6, .05), (X1, -5.7, .05), (XG, -5.7, .05)])
    etage(B, L, Z[0], 2.6, [("y", -.9, xi0, xi1, [(-6.1, -4.7), .5]), ("y", 1.4, xi0, xi1, [-5.0, .6]), ("x", -.9, 1.5, yi)], [(xi0, -yi, xi1, -.9, V(m_sejour, 2)), (xi0, 1.5, -1.0, yi, V(m_cuisine, 0)), (-.9, 1.5, xi1, yi, V(m_bain, 1)), (xi0, .35, xi1, 1.4, lambda s: (s.papier(PAILLE), tableaux(s, 3)), dict(murs="ns", lampe_=1.))], g=8)
    # upstairs: partitions stop at the slopes
    z, h = Z[1], 2.58; zt = lambda y: he + k * (5. - abs(y)) - .17
    for v, a0, a1 in ((-2.3, -yi, -.9), (-.9, 1.5, yi)):
        n = 6
        for i in range(n): y0_, y1_ = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; t_ = min(zc - .1, zt(y0_), zt(y1_)) + .06; mur(B, (v, y0_), (v, y1_), z, t_, .1, EN, EN, CREME, CREME)
    etage(B, L, z, h, [("y", -.9, xi0, xi1, [-5.3, .7]), ("y", 1.4, xi0, xi1, [-4.9, .9])], [], g=9)
    for q, f in (((xi0, -4.1, -2.4, -.9), V(m_chambre, 0)), ((-2.3, -4.1, xi1, -.9), V(m_enfant, 1)), ((xi0, 1.5, -1.0, 4.1), V(m_bureau, 1)), ((-.9, 1.5, xi1, 4.1), V(m_grenier, 0))): s = Salle(B, L, *q, z, h - .3, 9, 1.2, BLANC, murs="nwe" if q[1] < 0 else "swe"); pa = s.papier; s.papier = lambda *a, **k_: None; f(s)
    s = Salle(B, L, XG, -5.78, X1 - .22, 1.38, .05, 2.5, 3, plinthe=None); garage_(s, 1)
# ---------------------------------------------------------------- gardens
def haie(B, p, q, h=1.15, e=.55):
    r, L = repere(p, q); n = max(1, round(L / 2.2)); g = B.loc((*p, 0))
    for i in range(n): d = g.uniform(-.05, .05); B.boite(r, L * i / n, L * (i + 1) / n, -.2, h + d, -e / 2, e / 2, HE2, "yYzZxX" if i in (0, n - 1) else "zZYx", FRAIS if 0 else 0, ch=.1)
    B.bloc(r, 0, L, -.2, h, -e / 2, e / 2)
def palissade(B, p, q, h=.95, t=BLANC):
    r, L = repere(p, q)
    if L < .2: return
    B.bute([r.p(0, -.3), r.p(L, -.3), r.p(L, h), r.p(0, h)]); B.bute([r.p(0, h), r.p(L, h), r.p(L, -.3), r.p(0, -.3)])
    if not B.pres: return B.boite(r, 0, L, .24, h - .24, -.02, .02, BO, "xXYzZ", t)
    [B.boite(r, 0, L, y, y + .09, -.05, -.02, BO, "yYzZ", t) for y in (.22, h - .32)]; n = max(2, round(L / .30)); [B.boite(r, L * (i + .5) / n - .06, L * (i + .5) / n + .06, .06, h - .05 * (i % 2), -.02, .015, BO, "xXYzZ", t) for i in range(n)]
def allee(B, x0, x1, y0, y1, m=GV, z=.03): B.boite(SOL, x0, x1, y0, y1, -.05, z, m, "xXyYZ")
def jardin(B, c):
    L = c["butin"]; X, YA, YB = 11.4, -13.2, 12.6; gx, px = c["garage"], c["porte"]; t = c["t"]; B.sol_ext = 0.; B.pres and (L.clear(), NIVEAUX.update([-9.]))
    u = -X
    for a, b_ in sorted(((gx - 1.9, gx + 1.9), (px - .8, px + .8))) + [(X, X)]:
        palissade(B, (u, YA), (a, YA), .95, t); [B.loin or (B.boite(SOL, v - .16, v + .16, YA - .16, YA + .16, -.4, 1.2, BR if c["pil"] else EN, "xXyYZ", 0), B.boite(SOL, v - .21, v + .21, YA - .21, YA + .21, 1.2, 1.28, SE, "xXyYzZ"), B.bloc(SOL, v - .16, v + .16, YA - .16, YA + .16, -.4, 1.28, "xXyYZ")) for v in (a, b_) if a < X]; u = b_
    for x in (-X, X): haie(B, (x, YA + .3), (x, -1.0)); haie(B, (x, .8), (x, YB))
    haie(B, (-X, YB), (c["fond"] - .9, YB)); haie(B, (c["fond"] + .9, YB), (X, YB))
    allee(B, gx - 1.6, gx + 1.6, YA, c["yg"]); allee(B, px - .65, px + .65, YA, c["yp"], SE, .05); c["extra"](B, L)
    if B.pres: B.boite(SOL, px + 1.0, px + 1.08, YA - .05, YA + .03, 0, 1.05, PO, "xXyY"); B.boite(SOL, px + .88, px + 1.2, YA - .2, YA + .16, 1.05, 1.32, PE, FACE, TOMATE); garni(B, "bac_vert", gx - 2.3, YA + .6, 0, 180)
def barbecue(B, x, y, a=0): r = sols(x, y, 0, a); B.loin or (B.boite(r, -.7, .7, -.35, .35, 0, .8, BR, "xXyYZ"), B.boite(r, -.7, .7, .15, .35, .8, 1.5, BR, "xXyYZ"), B.boite(r, -.35, .35, .1, .35, 1.5, 2.2, BR, "xXyYZ"), B.boite(r, -.6, .6, -.32, .12, .80, .84, FE, "xXyYZ")); B.bloc(r, -.7, .7, -.35, .35, 0, 1.5, "xXyYZ"); note(B, "barbecue", x, y, 0, a, .7, .35, False)
def balancoire(B, x, y, a=0, t=TOMATE):
    r = sols(x, y, 0, a)
    if B.loin: return
    B.tube([r.p(-1.7, 0, 2.2), r.p(1.7, 0, 2.2)], .05, PE, 6, t); [(B.tube([r.p(s_ * 1.7, 0, 2.2), r.p(s_ * 1.9, v, 0)], .045, PE, 5, t), B.bute_barre(r.p(s_ * 1.7, 0, 2.2), r.p(s_ * 1.9, v, 0))) for s_ in (-1, 1) for v in (-.8, .8)]
    if B.pres: [([B.tube([r.p(u + d, 0, 2.2), r.p(u + d, .1, .5)], .012, TI, 4, CREME) for d in (-.22, .22)], B.boite(r, u - .26, u + .26, .0, .2, .46, .5, PL, FACE)) for u in (-.75, .75)]
def table_jardin(B, x, y, a=0, t=TOMATE):
    r = sols(x, y, 0, a)
    if B.loin: return
    B.boite(r, -.9, .9, -.4, .4, .70, .75, PL, "xXyYzZ", 0, "x"); [B.boite(r, *sorted((s_ * .7, s_ * .62)), -.75, .75, .0, .70, PO, "xXyY") for s_ in (-1, 1)] if B.pres else None; [B.boite(r, -.9, .9, *sorted((s_ * .85, s_ * .58)), .42, .46, PL, "xXyYzZ", 0, "x") for s_ in (-1, 1)]; B.bloc(r, -.9, .9, -.85, .85, 0, .46, "xXyYZ"); B.bloc(r, -.9, .9, -.4, .4, .46, .75, "xXyYZ")
    if t: B.tube([r.p(0, 0, 0), r.p(0, 0, 2.5)], .03, PE, 5, BLANC); n = 8; [quad(B, [r.p(0, 0, 2.6), r.p(1.4 * math.cos(6.283 * i / n), 1.4 * math.sin(6.283 * i / n), 2.15), r.p(1.4 * math.cos(6.283 * (i + 1) / n), 1.4 * math.sin(6.283 * (i + 1) / n), 2.15)], (0, 0, s_), TI, t if i % 2 else BLANC) for i in range(n) for s_ in (1, -1)]
def potager(B, x0, x1, y0, y1, n=3):
    for i in range(n):
        a = y0 + (y1 - y0) * i / n; b_ = a + (y1 - y0) / n - .55; B.boite(SOL, x0, x1, a, b_, -.1, .24, PL, "xXyY", 0, "x"); B.boite(SOL, x0 + .03, x1 - .03, a + .03, b_ - .03, .1, .2, PE, "Z", TERRE); B.bloc(SOL, x0, x1, a, b_, -.1, .3, "xXyYZ"); m = round((x1 - x0) / .45); B.pres and [B.tour((x0 + (x1 - x0) * (j + .5) / m, (a + b_) / 2, .2), [(.10, 0), (.16, .14), (.03, .30 + .1 * (i % 2))], PE, 6, FRAIS if (i + j) % 3 else AMANDE) for j in range(m)]
def cabanon(B, x, y, a=0, t=AZUR):
    r = sols(x, y, 0, a); B.boite(r, -1.1, 1.1, -.9, .9, -.2, 2.0, PL, "xXyY", 0, "z"); B.bloc(r, -1.1, 1.1, -.9, .9, -.2, 2.6, "xXyYZ"); f = R(r.p(0, -.9, 0), r.x, r.z); B.loin or B.boite(f, -.45, .45, .05, 1.85, 0, .04, BO, "xXYZ", t); c = r.p(0, 0); [quad(B, [r.p(-1.25, s_ * 1.1, 1.95), r.p(1.25, s_ * 1.1, 1.95), r.p(1.25, 0, 2.7), r.p(-1.25, 0, 2.7)], (0, 0, 1), AR) for s_ in (-1, 1)]; [quad(B, [r.p(s_ * 1.1, -.9, 2.0), r.p(s_ * 1.1, .9, 2.0), r.p(s_ * 1.1, 0, 2.65)], r.x * s_, PL) for s_ in (-1, 1)]
def j1(B, L): balancoire(B, -8.2, -9.4, 20); barbecue(B, 6.6, 7.6, 0); table_jardin(B, 3.2, 9.0, 0, BLEU); potager(B, -10.6, -7.8, 8.0, 11.6, 2); cabanon(B, 9.6, 10.8); jardiniere_(B, -5.0, -6.0, 0); B.pres and L.extend([[-8.4, -7.4, 0], [4.8, 7.4, 0], [9.6, 9.0, 0], [-6.6, 9.8, 0]])
def j2(B, L): table_jardin(B, -8.6, 8.4, 90, TOMATE); barbecue(B, -4.2, 11.3, 0); potager(B, 7.4, 10.6, -4.0, .4, 3); cabanon(B, 9.4, 10.9, 0, ROSE); balancoire(B, 3.4, 9.0, 0, AZUR); B.pres and L.extend([[-9.8, -9.0, 0], [6.2, -2.0, 0], [9.2, 9.0, 0], [-6.6, 9.8, 0]])
def j3(B, L): balancoire(B, 8.2, 9.2, 0, JAUNE); table_jardin(B, -8.0, 8.0, 0, AMANDE); barbecue(B, -10.2, 4.6, 90); cabanon(B, -2.2, 11.2, 0, AMANDE); [jardiniere_(B, x, -8.4, 0) for x in (-6.8, -4.6)]; B.pres and L.extend([[-9.6, -10.4, 0], [-9.0, 5.8, 0], [-2.2, 9.4, 0], [9.6, 6.2, 0]])
def j4(B, L): potager(B, -10.6, -7.4, 6.0, 10.6, 3); table_jardin(B, 5.2, 7.2, 0, JAUNE); barbecue(B, 9.8, 4.4, -90); cabanon(B, 9.4, 10.9, 0, VERT); balancoire(B, -8.4, -8.0, 90, BLEU); B.pres and L.extend([[-9.4, -4.6, 0], [9.4, 9.0, 0], [-6.4, 8.6, 0], [7.6, 5.4, 0]])
LO = [[], [], [], []]; PIECES = {}
for i, (f, q, plus) in enumerate(((pavillon_1, (-7.8, -6.2, 7.6, 6.4), 5.2), (pavillon_2, (-7.3, -5.8, 7.4, 5.9), 5.), (pavillon_3, (-8.4, -5.4, 8.3, 5.4), 5.8), (pavillon_4, (-6.8, -6.2, 6.7, 5.4), 4.1))): PIECES[f"pavillon_{i + 1}"] = dict(vieux="maison", f=f, pied=q, butin=LO[i], plus=dict(marge=4., a_poser=[["voiture", plus, -9.6, 0, 0]]))
J_ = [dict(garage=5.2, porte=-.1, yg=-6., yp=-5.3, fond=0., t=BLANC, pil=1, extra=j1), dict(garage=5., porte=1.1, yg=-5.4, yp=-5.4, fond=-7., t=BLEU, pil=0, extra=j2), dict(garage=5.8, porte=-.4, yg=-4.2, yp=-5.3, fond=6., t=SOMBRE, pil=0, extra=j3), dict(garage=4.1, porte=-2.3, yg=-6., yp=-5.3, fond=0., t=BLANC, pil=1, extra=j4)]
for i, c in enumerate(J_): c["butin"] = []; PIECES[f"jardin_{i + 1}"] = dict(vieux="maison", f=(lambda c: lambda B: jardin(B, c))(c), pied=(-11.7, -13.5, 11.7, 12.9), butin=c["butin"], plus=dict(marge=2.))
