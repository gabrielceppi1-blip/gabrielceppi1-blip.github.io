"""EAU-QUI-DORT and CLAQUE-DENTS: guinguette on its piles, loge_ile (cabin of the island), ponton_ile, chalet_ski (great chalet), belvedere_bois (wooden lookout of 11.5 m)."""
from base272 import *
import ferme
NG = "ind_neige"; GU, IL, PO_, CH, BV = [], [], [], [], []
def pieu(B, x, y, z0, z1, r=.13): B.loin or B.tube([(x, y, z0), (x, y, z1)], r, PO, 7 if B.pres else 4, 0); B.bloc(SOL, x - r, x + r, y - r, y + r, z0, z1, "xXyY")
def guirlande(B, p, q, n=9, mou=.35):
    p, q = V3(*p), V3(*q); P = [p + (q - p) * i / n - V3(0, 0, mou * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]; B.lampes.append((*((p + q) / 2 - V3(0, 0, mou + .1)), (1.6, 1.2, .7), 6., False))
    if B.pres: B.tube(P, .012, PE, 3, NOIR); [B.tour(tuple(v - V3(0, 0, .15)), [(0, 0), (.05, .04), (.04, .11), (0, .14)], LA_, 5) for v in P[1:-1]]
def garde_bois(B, Q, z, t=BLANC): rambarde(B, [(*q, z) for q in Q], 1.0, t, BO, pas=1.4)
_pl = json.load(open(ICI2 + "/../plan/plan27.json")); _gz = [b_["z"] for q in _pl["quartiers"] + _pl["petits_lieux"] for b_ in q.get("batiments", []) if b_["n"] == "guinguette"] or [11.53]; JZ = round(max(-2.15, min(-.45, _pl["eau"]["lacs"][0]["niveau"] - _gz[0] + .38)), 2)     # the low jetty, a hand above the water of the lake
def guinguette(B):
    X, z, ZE, ZF = 7.6, .25, 3.3, 5.6; y0, y1 = .4, 4.8; B.sol_ext = -.6; t = TURQ; P = dict(tc=BLANC, tp=TOMATE)
    if B.pres: GU.clear(); NIVEAUX.update([z])
    # floor of boards on piles, the deck over the water, the low jetty
    for q, zz in (((-X, X, -9.0, y1 + .2), z), ((-1.2, 1.2, -13.4, -8.4 - 1.25 * (.25 - JZ)), JZ)): plancher(B, *q, zz, .14, PL, 0, PL, 0, bords="xXyY", pas=3.); [pieu(B, x, y, -5.2, zz - .02) for x in np.linspace(q[0] + .25, q[1] - .25, 5 if q[1] > 3 else 2) for y in np.linspace(q[2] + .3, q[3] - .3, 5 if q[1] > 3 else 2)]
    B.escalier((0, -8.95 - 1.25 * (z - JZ), JZ), (0, 1), 1.25 * (z - JZ), z - JZ, 1.3, BLANC, BRUN, marche=.2, gardes=(1, 1), dessous=False)
    B.boite(SOL, -1.5, 1.5, y1 + .2, y1 + .75, -.6, .12, PL, "xXYZ", 0, "x"); B.bloc(SOL, -1.5, 1.5, y1 + .2, y1 + .75, -.6, .12, "xXYZ")
    # the bar: walls of painted boards, wide openings on the lake
    T = [("s", x - 1.5, x + 1.5, z + (.95 if abs(x) > 3 else 0), z + 2.45, "o") for x in (-5.4, 0, 5.4)] + [("n", -.7, .7, z, z + 2.3, "p", P), ("n", -5.8, -4.4, z + 1., z + 2.2, "f", dict(tc=BLANC, volet=TOMATE)), ("n", 4.2, 5.6, z + 1., z + 2.2, "f", dict(tc=BLANC, volet=TOMATE)), ("w", 1.8, 3.0, z, z + 2.3, "p", dict(P, ouvre=100)), ("e", 1.8, 3.0, z, z + 2.3, "p", dict(P, ouvre=100))]
    murs4(B, -X, X, y0, y1, z - .05, ZE, T, .16, BO, t, EN, BLANC, prof="tole"); f = R((0, y0, 0), (1, 0, 0), (0, 0, 1))
    for x in (-5.4, 5.4): B.loin or (B.boite(f, x - 1.6, x + 1.6, z + .9, z + .97, -.25, .3, PL, "xXyYzZ", 0, "x"), [B.boite(R(f.p(x, z + 2.5, .02), f.x, N3(f.z + f.y * .25)), -1.5, 1.5, 0, 1.0, -.03, .02, BO, "xXyYzZ", TOMATE)])
    toit2(B, -X, X, y0, y1, ZE, ZF - .5, "x", .5, .35, m=TU, ms=PL); [pig(B, q, ZE, ZF - .5 - ZE, .16, BO, t) for q in (((-X, y1), (-X, y0)), ((X, y0), (X, y1)))]
    enseigne(B, R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), "guinguette", 0, 2.98, 3.6, .42, TURQ, .08); enseigne(B, f, "guinguette", 0, 2.98, 3.6, .42, TURQ, .08)
    # deck: posts, garlands, dance floor, rails
    yp = -8.6; PT = [(x, y) for x in (-7.3, -2.6, 2.6, 7.3) for y in (yp, -3.6)]; [(pieu(B, x, y, z, 3.1, .07)) for x, y in PT]; [guirlande(B, (x, yp, 3.0), (x, -3.6, 3.0)) for x in (-7.3, -2.6, 2.6, 7.3)]; [guirlande(B, (x, -3.6, 3.0), (x * .95, y0, 3.1)) for x in (-7.3, -2.6, 2.6, 7.3)]; [guirlande(B, (a, yp, 3.0), (b_, yp, 3.0)) for a, b_ in ((-7.3, -2.6), (-2.6, 2.6), (2.6, 7.3))]
    garde_bois(B, [(-X + .05, y0), (-X + .05, -8.95), (-.75, -8.95)], z); garde_bois(B, [(.75, -8.95), (X - .05, -8.95), (X - .05, y0)], z); [pieu(B, x, -13.2, -4., JZ + .95, .1) for x in (-1.05, 1.05)]
    if B.pres: [B.boite(SOL, -1.8 + i * .6, -1.2 + i * .6, -7.4 + j * .6, -6.8 + j * .6, z, z + .02, PE, "Z", (CREME, BORDEAUX)[(i + j) % 2]) for i in range(6) for j in range(6)]
    if not B.pres: return
    B.dedans.append((-X, y0, X, y1, 0, ZE + 1.)); [lampe(B, x, 2.6, ZE - .1, 1.2, 8) for x in (-5, 0, 5)]; plancher(B, -X + .16, X - .16, y0 + .16, y1 - .16, ZE, .06, BO, BLANC, BO, BLANC, bords="", pas=3.); import tours
    s = Salle(B, GU, -X + .16, y0 + .16, X - .16, y1 - .16, z, 2.9, 2, None, BLANC); s.fait(comptoir, 3.3, .7, 1.1, "n", devant=1.0, L=3.2, t=TOMATE); s.mur("d_frigo_a", "n", dit=False); s.fait(cuisine, 1.9, .64, .95, "n", devant=.6, dit=False, L=1.8, t=BLANC); s.mur("d_etagere_a", dit=False); s.fait(tours.cagettes, 1.3, .7, .8, "ewn", devant=.3, dit=False); s.mur("d_tonneau", "ewn", devant=0., dit=False); [s.mur("d_tabouret_d", "s", devant=.1, dit=False, fenetre=True) for _ in range(4)]; s.cadres("menu", "tableau6", w=.7, h=.7); s.butin(2)
    s = Salle(B, GU, -X + .1, -8.9, X - .1, y0 - .1, z, 2.6, 3, None, None, murs="sew", pris=[(-.9, -8.9, .9, -7.9), (-2., -7.6, 2., -3.4)]); [s.repas("d_table_f", "d_chaise_ecole", 2, "sew") for i in range(5)]; [s.fait(banc, 2.0, .45, .5, "ew", devant=.3, dit=False, L=1.9, d=.4) for _ in range(2)]; s.mur("d_tonneau", "sew", devant=0., dit=False); plante_(s, 4); s.mur("d_radio", "ew", devant=0., dit=False) if 0 else None; s.butin(4); GU.append([0., -12.6, JZ])
def loge(B):
    X0, X1, Y0, Y1 = -3.6, 3.6, -1.9, 3.6; z, ZE, ZF = .35, 3.1, 5.6; P = dict(tc=BLANC, tp=TURQ); B.sol_ext = 0.
    if B.pres: IL.clear(); NIVEAUX.update([z])
    T = [("s", -.6, .6, z, z + 2.2, "p", P), ("s", -2.9, -1.6, z + .9, z + 2.1, "f", dict(tc=BLANC, volet=TURQ, fleurs=1)), ("s", 1.6, 2.9, z + .9, z + 2.1, "f", dict(tc=BLANC, volet=TURQ, fleurs=1)), ("w", .4, 1.7, z + .9, z + 2.1, "f", dict(tc=BLANC, volet=TURQ)), ("e", -1.2, .0, z, z + 2.2, "p", dict(P, ouvre=100)), ("n", -2.6, -1.3, z + 1., z + 2.1, "f", dict(tc=BLANC, volet=TURQ)), ("n", 1.0, 2.3, z + 1., z + 2.1, "f", dict(tc=BLANC, volet=TURQ))]
    B.boite(SOL, X0 - .05, X1 + .05, Y0 - .05, Y1 + .05, -.6, z - .06, "ind_moellon", "xXyY"); B.bloc(SOL, X0, X1, Y0, Y1, -.6, z, "xXyY"); murs4(B, X0, X1, Y0, Y1, z - .06, ZE, T, .2, BO, BOISC, EN, CREME, prof="tole"); plancher(B, X0 - .1, X1 + .1, -3.9, Y0, z, .14, PL, 0, PL, 0, bords="xXyY"); plancher(B, X0 + .2, X1 - .2, Y0 + .2, Y1 - .2, z, .1, PL, 0, None, 0, bords="") if B.pres else None
    B.boite(SOL, X1, X1 + .4, -1.4, .2, -.3, .16, SE, "xXyYZ"); B.bloc(SOL, X1, X1 + .4, -1.4, .2, -.3, .16, "xXyYZ"); B.boite(SOL, -1., 1., -4.25, -3.9, -.3, .16, PL, "xXyZ", 0, "x"); B.bloc(SOL, -1., 1., -4.25, -3.9, -.3, .16, "xXyZ")
    toit2(B, X0, X1, Y0, Y1, ZE, ZF, "x", .3, .35, m="ind_tuile2", ms=PL); [pig(B, q, ZE, ZF - ZE, .2, BO, BOISC) for q in (((X0, Y1), (X0, Y0)), ((X1, Y0), (X1, Y1)))]
    for n_, m_ in ((1, "ind_tuile2"), (-1, PL)): quad(B, [(X0 - .35, -4.1, 2.62), (X1 + .35, -4.1, 2.62), (X1 + .35, Y0 - .2, 3.02), (X0 - .35, Y0 - .2, 3.02)], (0, -.1, n_), m_, bute=True)
    [pieu(B, x, -3.75, -.4, 2.62, .08) for x in (X0 + .1, -1.1, 1.1, X1 - .1)]; [garde_bois(B, q, z, BLANC) for q in ([(X0 - .02, Y0), (X0 - .02, -3.8), (-1.1, -3.8)], [(1.1, -3.8), (X1 + .02, -3.8), (X1 + .02, Y0)])]; cheminee_toit(B, -2.4, 2.2, 3.8, 6.4, "ind_moellon"); applique(B, R((0, Y0, 0), (1, 0, 0), (0, 0, 1)), .95, 2.3)
    if B.pres:                                           # firewood and an oar by the wall
        [B.tube([(X0 - .55, 1.9 + .17 * i, .10 + .16 * k), (X0 - .08, 1.9 + .17 * i, .10 + .16 * k)], .075, PO, 6, 0, True) for i in range(8) for k in range(5)]; B.bloc(SOL, X0 - .55, X0, 1.8, 3.2, 0, .85, "xyYZ")
    if not B.pres: return
    B.dedans.append((X0, Y0, X1, Y1, 0, ZE + .5)); plancher(B, X0 + .2, X1 - .2, Y0 + .2, Y1 - .2, ZE, .06, PL, 0, BO, CREME, bords="", pas=3.)
    s = Salle(B, IL, X0 + .2, Y0 + .2, X1 - .2, Y1 - .2, z, 2.6, 5, 1.25, BRUN); s.mur("d_divan", devant=.5); s.mur("d_poele", devant=.4); s.repas("d_table_f", "d_chaise_c", 2); s.fait(cuisine, 1.7, .64, 2.1, devant=.6, dit=False, L=1.6, t=TURQ); s.mur("d_etagere_c", devant=.1, dit=False); s.mur("d_malle", devant=.1, dit=False); s.mur("d_commode_c", dit=False); s.mur("d_lanterne", dit=False) if 0 else None; s.tapis(7); s.cadres("ile", "tableau6", ("t", 1), w=.8, h=.55); s.butin(2); s = Salle(B, IL, X0, -3.8, X1, Y0, z, 2.2, 6, None, None, murs="n", pris=[(-.8, -3.8, .8, Y0)]); s.fait(banc, 1.5, .4, .5, "n", devant=.2, dit=False, L=1.4, d=.36, fenetre=True); s.mur("d_bac_fleurs", "n", devant=0., dit=False); IL.append([2.4, -3.0, z])
def abri(B):
    """A fisherman's hut on its piles, nets drying, the boat below."""
    X0, X1, Y0, Y1 = -3.4, 1.7, -.9, 3.1; z, ZE, ZF = .45, 2.95, 4.75; t = MARINE; P = dict(tc=BLANC, tp=TOMATE); B.sol_ext = -.6
    if B.pres: AB.clear(); NIVEAUX.update([z])
    plancher(B, -3.9, 3.9, -3.4, 3.4, z, .14, PL, 0, PL, 0, bords="xXyY", pas=3.); [pieu(B, x, y, -4.5, z - .02) for x in (-3.7, 0., 3.7) for y in (-3.2, 0., 3.2)]; B.escalier((3.9 + 1.5, 2.2, -.75), (-1, 0), 1.5, z + .75, 1.3, BLANC, BRUN, marche=.2, gardes=(1, 1), dessous=False); marches(B, (-4.9, -2.2, -.6), (1, 0), 1.0, z + .6, 1.3, PL, PO, plein=True, z0=-1.2)
    T = [("s", -1.4, -.2, z, z + 2.15, "p", dict(P, cote=1)), ("s", -3.0, -1.9, z + .85, z + 1.95, "f", dict(tc=BLANC, volet=TOMATE, fleurs=1)), ("e", .6, 1.7, z, z + 2.15, "p", dict(P, ouvre=100)), ("w", .5, 1.7, z + .85, z + 1.95, "f", dict(tc=BLANC, volet=TOMATE)), ("n", -1.6, -.4, z + .85, z + 1.95, "f", dict(tc=BLANC, volet=TOMATE))]
    murs4(B, X0, X1, Y0, Y1, z - .05, ZE, T, .16, BO, AZUR, EN, BLANC, prof="tole"); toit2(B, X0, X1, Y0, Y1, ZE, ZF, "x", .4, .3, m=TO if 0 else "ind_zinc", ms=PL); [pig(B, q, ZE, ZF - ZE, .16, BO, AZUR) for q in (((X0, Y1), (X0, Y0)), ((X1, Y0), (X1, Y1)))]; garde_bois(B, [(-3.86, -1.4), (-3.86, 3.36), (3.86, 3.36), (3.86, 2.95)], z); garde_bois(B, [(3.86, 1.45), (3.86, -3.36), (-3.86, -3.36), (-3.86, -2.95)], z)
    [pieu(B, x, -3.1, z, 2.7, .06) for x in (.3, 3.6)]; B.loin or (B.barre((.2, -3.1, 2.65), (3.7, -3.1, 2.65), (0, 0, 1), .07, .07, PO, 0, False), [quad(B, [(.35, -3.05 + .02 * n, .7), (3.5, -3.05 + .02 * n, .7), (3.5, -3.1, 2.62), (.35, -3.1, 2.62)], (0, n, 0), "ind_filet_wire") for n in (1, -1)])
    applique(B, R((0, Y0, 0), (1, 0, 0), (0, 0, 1)), .3, 2.45)
    if not B.pres: return
    [B.tour((x, -3.0, zz), [(0, -.12), (.11, -.05), (.12, .05), (0, .13)], PE, 7, c_) for x, zz, c_ in ((.8, 1.9, TOMATE), (1.7, 1.6, BLANC), (2.8, 1.8, ORANGE))]; B.dedans.append((X0, Y0, X1, Y1, 0, ZE + .5)); plancher(B, X0 + .16, X1 - .16, Y0 + .16, Y1 - .16, ZE, .06, EN, 0, EN, 0, bords="", pas=3.); LEGER[0] = True
    s = Salle(B, AB, X0 + .16, Y0 + .16, X1 - .16, Y1 - .16, z, 2.4, 5, 1.2, BRUN); s.mur("d_divan", devant=.4, dit=False); s.mur("d_poele", devant=.3, dit=False); s.repas("d_table_f", "d_chaise_ecole", 2); s.fait(cuisine, 1.5, .64, .95, devant=.6, dit=False, L=1.4, t=AZUR); s.mur("d_etagere_c", devant=.1, dit=False); s.mur("d_seau", devant=0., dit=False); s.tapis(11, e=.8); s.cadres("tableau6", "ile", w=.7, h=.5); s.butin(1)
    s = Salle(B, AB, X1 + .1, -3.2, 3.75, 3.2, z, 2.2, 6, None, None, murs="e", pris=[(X1, -3.2, 3.7, -2.7)]); s.mur("d_tonneau", "e", devant=0., dit=False); s.mur("d_caisse_b", "e", devant=0., dit=False); s.fait(banc, 1.5, .4, .5, "e", devant=.2, dit=False, L=1.4, d=.36); AB.append([2.6, -.6, z]); AB.append([-2.4, -2.2, z])
AB = []
def ponton(B):
    """The jetty of the island: from the bank (y = 0, ground at 0) out over the water; its boards at .30."""
    if B.pres: PO_.clear(); NIVEAUX.update([.3])
    plancher(B, -1.1, 1.1, -11., .6, .30, .12, PL, 0, PL, 0, bords="xXyY", pas=3.); plancher(B, -3.4, 3.4, -13.2, -11., .30, .12, PL, 0, PL, 0, bords="xXyY", pas=3.); [pieu(B, x, y, -4.2, .28 if y > -10 else 1.0) for x, y in [(s_ * 1.0, y) for s_ in (-1, 1) for y in (-1.5, -4.5, -7.5)] + [(x, y) for x in (-3.3, 0 if 0 else 3.3) for y in (-13.1, -11.1)]]; marches(B, (0, 1.7, 0.), (0, -1), 1.1, .30, 2.2, PL, PO, plein=True, z0=-.4)
    if B.pres: banc(B, 0., -12.9, .3, 180, 2.2, .4); garni(B, "d_tonneau", 2.8, -11.6, .3); garni(B, "d_caisse_a", -2.8, -11.5, .3, 20); PO_.extend([[0., -12.1, .3], [2.0, -12.2, .3]])
@meuble_
def skis(B, r):
    bx(B, r, (-.7, .7, .10, .16, 1.0, 1.08), PO); [B.boite(r, -.6 + i * .24, -.52 + i * .24, .02, .06, .04, 1.75, PE, "xXyYZ", (TOMATE, AZUR, JAUNE, TURQ, BLANC, ORANGE)[i]) for i in range(6)]; return .7, .16, 1.75, "skis"
@meuble_
def buches(B, r, n=6): [B.tube([r.p(-.5 + .16 * i, -.2, .09 + .15 * k), r.p(-.5 + .16 * i, .2, .09 + .15 * k)], .072, PO, 6, 0, True) for i in range(n) for k in range(4)]; return .55, .22, .7, "bois de chauffe"
def chalet(B):
    LEGER[0] = True; X, Y, z, z1, ZE, ZF = 8.7, 5.8, .5, 3.65, 5.35, 9.75; te = BOISC; P = dict(tc=BLANC, tp=TOMATE); W = dict(tc=BLANC, volet=VERT, fleurs=0); B.sol_ext = 0.; k = (ZF - ZE) / X; xm = -1.8
    if B.pres: CH.clear(); NIVEAUX.update([z, z1])
    T = [("s", 3.6, 4.9, z, z + 2.35, "p", dict(P, cote=1)), ("s", -7.4, -5.2, z + .7, z + 2.5, "v", dict(tc=BLANC)), ("s", -4.4, -2.2, z + .7, z + 2.5, "v", dict(tc=BLANC)), ("s", 6.2, 7.6, z + .9, z + 2.3, "f", W), ("n", -6.9, -5.5, z + .9, z + 2.4, "f", W) if 0 else ("n", -.6, .6, z, z + 2.25, "p", dict(P, cote=-1)), ("n", 4.4, 6.0, z + 1.0, z + 2.3, "f", W), ("e", 1.8, 3.2, z + 1.0, z + 2.3, "f", W), ("w", -4.6, -3.2, z + .9, z + 2.4, "f", W), ("w", 2.6, 3.8, z, z + 2.25, "p", dict(P, ouvre=100)), ("e", -3.6, -2.2, z + 1.0, z + 2.3, "f", W)]
    B.boite(SOL, -X - .06, X + .06, -Y - .06, Y + .06, -.7, z - .02, "ind_moellon", "xXyYZ"); B.bloc(SOL, -X, X, -Y, Y, -.7, z, "xXyYZ"); murs4(B, -X, X, -Y, Y, z, ZE, T, .24, BO, te, EN, CREME, prof="tole")
    # gables with the windows and doors of the upper floor
    for s_, q, O in ((-1, ((-X, -Y), (X, -Y)), [(xm + X + 1.2, xm + X + 2.6, z1 - ZE, .75, "b"), (X + 4.0, X + 5.4, z1 - ZE, .75, "b"), (X - 4.6, X - 2.2, .55, 2.0, "f")]), (1, ((X, Y), (-X, Y)), [(X - 5.6, X - 4.3, -.75, .65, "f"), (X + 3.0, X + 4.4, .55, 1.7, "f")])):
        r, L = repere(*q); H_ = lambda a: ZE + (ZF - ZE) * (1 - abs(2 * a / L - 1)) + 1e-4; tr = [(a, b_, max(ZE, ZE + c), ZE + d) for a, b_, c, d, kk in O]
        [B.nappe(r, u, v, ZE, H_, m_, t_, "plat" if en else "tole", () if B.loin else tr, rangs=(ZE, ZE + 1.6), pas=1.5, dz=dz, envers=en) for u, v in ((0, L / 2), (L / 2, L)) for m_, t_, dz, en in ((BO, te, 0., False), (EN, CREME, -.24, True))[:1 if B.loin else 2]]
        U = sorted({0., L / 2, L, *[v for t in tr for v in t[:2]]})
        for a, b_ in zip(U[:-1], U[1:]):
            I = [(ZE, None)]
            for t in tr:
                if t[0] < (a + b_) / 2 < t[1]: I = ([(ZE, t[2])] if t[2] > ZE + .02 else []) + [(t[3], None)]
            for lo, hi in I: q4 = [(a, lo), (b_, lo), (b_, hi or max(lo, H_(b_))), (a, hi or max(lo, H_(a)))]; [(B.bute([r.p(*p, d) for p in q4][::g])) for d, g in ((0, 1), (-.24, -1))]
        retient(r, [(a, b_, ZE + c, ZE + d) for a, b_, c, d, kk in O]); [habille(B, r, (a, b_, max(ZE, ZE + c), ZE + d), kk if c >= 0 else "f", dict(tc=BLANC), .24) for a, b_, c, d, kk in O if c >= 0]
        for a, b_, c, d, kk in O:
            if c < 0: habille(B, r, (a, b_, ZE + c, ZE + d), "b" if kk == "b" else "f", dict(tc=BLANC, cote=1), .24)
    toit2(B, -X, X, -Y, Y, ZE, ZF, "y", 1.0, 1.1, m=AR, ms=PL)
    for s_ in (-1, 1):                                   # the snow on the slopes
        o = V3(s_ * (X + .96), -s_ * (Y + 1.06), ZE - .96 * k + .16); up = N3(V3(-s_ * X, 0, ZF - ZE)); r = R(o, (0, s_, 0), up); l = (X + .96) * math.hypot(1, k); W2 = 2 * Y + 2.12; B.nappe(r, 0, W2, 0, l + .05, NG, 0, "plat", rangs=(0, l / 2), pas=2.4); B.loin or [quad(B, [r.p(*p) for p in q], n_, NG) for q, n_ in (([(0, 0, 0), (W2, 0, 0), (W2, -.05, -.14), (0, -.05, -.14)], -up), ([(0, 0, 0), (0, l, 0), (0, l, -.14), (0, 0, -.14)], (0, -s_, 0)), ([(W2, 0, 0), (W2, l, 0), (W2, l, -.14), (W2, 0, -.14)], (0, s_, 0)))]
    cheminee_toit(B, -6.6, 1.0, 6.4, 10.0, "ind_moellon"); B.boite(SOL, -7.05, -6.15, .6, 1.4, 10.1, 10.25, NG, "xXyYZ")
    # corner posts, beams of the gables, a hem of snow on the two verges
    if not B.loin:
        for y, s_ in ((-Y, -1), (Y, 1)):
            r = R((0, y, 0), (-s_, 0, 0), (0, 0, 1)); [B.boite(r, u - .14, u + .14, z, ZE, 0, .10, PO, "xXZ", 0, "y") for u in (-X + .14, X - .14)]; B.boite(r, -X, X, ZE - .12, ZE + .12, 0, .12, PO, "xXyYZ", 0, "x"); [B.barre(r.p(u * .52, ZE + (ZF - ZE) * .48 - .2, .08), r.p(0, ZF - .35, .08), r.z, .16, .16, PO, 0, False) for u in (-X, X)]; [B.barre(r.p(u, ZE - .96 * k + .20 - .04, .98 + .1), r.p(0, ZF + .20, .98 + .1), r.z, .10, .24, NG, 0, True) for u in (-X - .96, X + .96)]
    # balcony, steps, sign
    f = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); balcon(B, -1.6, X - .1, -Y, z1, 1.2, "fer", VERT); B.pres and [B.barre((x, -Y - 1.1, z1 - .15), (x, -Y, z1 - 1.1), (1, 0, 0), .12, .12, PO, 0, False) for x in (-1.4, 1.8, 5.2, 8.4)]; enseigne(B, f, "chalet", -4.8, 3.75, 4.2, .56, BRUN, .08); applique(B, f, 3.2, 2.7, 1.2); applique(B, f, 5.3, 2.7, 1.2)
    [(marches(B, (*p, 0.), d, .62, z, w, SE, "ind_moellon", plein=True, z0=-.5)) for p, d, w in (((4.25, -Y - .6), (0, 1), 1.9), ((0, Y + .6), (0, -1), 1.7), ((-X - .6, 3.2), (1, 0), 1.7))]
    if not B.pres: return
    xi, yi = X - .24, Y - .24; B.dedans.append((-X, -Y, X, Y, 0, ZE + 2.2)); H = (-6.0, xm, 4.35, yi)
    plancher(B, -xi, xi, -yi, yi, z, .1, PL, 0, None, 0, bords="", pas=3.); plancher(B, xm, xi, -yi, yi, z1, .22, PL, 0, EN, 0, bords="x", pas=2.6)
    marches(B, (-6.1, 4.98, z), (1, 0), 4.3, z1 - z, 1.1, PL, PO, plein=True, z0=z); garde_bois(B, [(xm + .05, -yi), (xm + .05, 4.4)], z1, BLANC); rambarde(B, [(-6.0, 4.4, z + .1), (xm, 4.4, z1)], .95, BLANC, BO); [fermes(B, y, 0., X - .3, ZE + .9 if 0 else ZE + 1.95, ZF - .2, "y", .2) if 0 else (B.barre((-X + .3, y, ZE - .05 + .15), (0, y, ZF - .22), (0, 1, 0), .18, .22, PO, 0, False), B.barre((X - .3, y, ZE + .1), (0, y, ZF - .22), (0, 1, 0), .18, .22, PO, 0, False), B.barre((-3.6, y, ZE + 2.35), (3.6, y, ZE + 2.35), (0, 0, 1), .16, .2, PO, 0, False)) for y in (-2.9, 0., 2.9)]
    import gare; [gare.lustre_(B, x, y, 6.2) for x, y in ((-5.2, -2.2),)]; [lampe(B, x, y, z1 - .22, 1.2, 8) for x, y in ((0.2, -3.), (.2, 2.4))]; [lampe(B, x, y, ZE + 2.2, 1.4, 9) for x, y in ((.4, -2.6), (.4, 2.6))]
    s = Salle(B, CH, -xi, -yi, 2.4, yi, z, 2.8, 3, None, BRUN, murs="nsw", pris=[(-7.3, 4.3, xm, yi)]); s.papier(CREME, PL, 1.1, murs="nsw"); c = s.mur("d_cheminee_c", "w", devant=.8); s.mur("d_canape_c", "sw", devant=.6, dit=False, fenetre=True); s.mur("d_fauteuil_b", "sw", devant=.4, dit=False, fenetre=True); s.fait(buches, 1.15, .46, .7, "w", devant=.1, dit=False); s.repas("d_table_e", "d_chaise_ecole", 3, "s"); s.mur("d_buffet_b", "nw", dit=False); s.mur("d_horloge", "nw", devant=.1, dit=False); s.tapis(1, -5.6, -.6, 90, 1.1); s.tapis(3, .2, -.4, 0); s.cadres("tableau3", "film3", "tableau0", w=1.1, h=.8); plante_(s, 1); s.butin(3)
    etage(B, CH, z, 2.8, [("x", 2.5, -yi, yi, [-2.2, 3.0]), ("y", .3, 2.5, xi, [])], [(2.5, -yi, xi, .3, vestiaire), (2.5, .4, xi, yi, lambda s: m_cuisine(s, 1))], tc=BRUN, g=4)
    zt = lambda x: ZE + k * (X - abs(x)) - .16
    for v0, v1 in ((2.5, 5.6), (5.6, xi)): mur(B, (v0, .0), (v1, .0), z1, min(zt(v0), zt(v1)) + (.5 if v0 < 3 else .1), .1, EN, EN, CREME, CREME)
    r = mur(B, (2.5, -yi), (2.5, yi), z1, zt(2.5), .1, EN, EN, CREME, CREME, [(yi - 2.6, yi - 1.5, z1, z1 + 2.1), (yi + 1.5, yi + 2.6, z1, z1 + 2.1)]); retient(r, [(yi - 2.6, yi - 1.5, z1, z1 + 2.1), (yi + 1.5, yi + 2.6, z1, z1 + 2.1)])
    for q, g_, f_ in (((2.5, -yi, xi - .3, -.1), 5, lambda s: m_chambre(s, 1)), ((2.5, .0, xi - .3, yi), 6, lambda s: m_enfant(s, 0))): s = Salle(B, CH, *q, z1, 1.75, g_, 1.2, None, murs="nsw"); s.papier = lambda *a, **k_: None; f_(s)
    s = Salle(B, CH, xm + .1, -yi, 2.4, yi, z1, 2.4, 7, None, None, murs="nse", pris=[(xm + .1, 4.1, xm + 1.5, yi)]); s.mur("d_divan", "se", devant=.5, dit=False); s.mur("d_etagere_b", "ne", dit=False); s.mur("d_fauteuil_b", "ne", devant=.3, dit=False); s.tapis(13, .4, -.6); plante_(s, 1); s.cadres("tableau3", w=.8, h=.6, cotes="e"); s.butin(2)
def vestiaire(s): s.fait(comptoir, 2.0, .7, 1.1, "ew", devant=.9, dit=False, L=1.9, t=VERT); [s.fait(skis, 1.45, .36, 1.8, devant=.3, dit=False) for _ in range(2)]; s.mur("d_banc", devant=.5, dit=False); s.fait(casiers, 1.3, .55, 1.85, devant=.5, dit=False, n=4, t=AZUR); s.mur("d_malle", devant=0., dit=False); s.cadres("ile", w=1., h=.6); s.tapis(2, e=.9); s.butin(2)
def belvedere(B):
    c, z, H, n = 2.55, 0., 2.3, 5; zp = H * n; w = .96; B.sol_ext = 0.; q = c - .5; W_ = [(-q, -q), (q, -q), (q, q), (-q, q)]
    if B.pres: BV.clear(); NIVEAUX.update([zp])
    for x in (-c, c):
        for y in (-c, c): B.barre((x, y, -4.5), (x, y, zp + 2.35), (1, 0, 0), .24, .24, PO, 0, False); B.bloc(SOL, x - .13, x + .13, y - .13, y + .13, -4.5, zp + 2.35, "xXyY")
    for k in range(n + 1): zz = H * k - .1; [B.barre((*a, zz), (*b_, zz), (0, 0, 1), .14, .22, PO, 0, False) for a, b_ in (((-c, -c), (c, -c)), ((c, -c), (c, c)), ((c, c), (-c, c)), ((-c, c), (-c, -c)))] if k and not B.loin else None
    if not B.loin:
        for k in range(n): (p, r_) = (W_[k % 4], W_[(k + 1) % 4]) if 0 else ((0, 0), (0, 0)); u = [((-c, -c), (c, -c)), ((c, -c), (c, c)), ((c, c), (-c, c)), ((-c, c), (-c, -c))][(k + 2) % 4]; B.barre((*u[0], H * k + .1), (*u[1], H * (k + 1) - .2), (0, 0, 1), .10, .14, PO, 0, False); B.barre((*u[1], H * k + .1), (*u[0], H * (k + 1) - .2), (0, 0, 1), .10, .14, PO, 0, False)
    D = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for k in range(n):
        a = W_[k % 4]; d = D[k % 4]; p0 = (a[0] + d[0] * .5, a[1] + d[1] * .5, H * k + (.0 if k else 0.)); L = 2 * q - 1.0; out = 1 if 0 else -1
        marches(B, p0, d, L, H, w, PL, PO, plein=False, gardes=(1, 1), h_=.2)
        e = W_[(k + 1) % 4]
        if k < n - 1: plancher(B, e[0] - .5, e[0] + .5, e[1] - .5, e[1] + .5, H * (k + 1), .14, PL, 0, PO, 0, bords="xXyY"); g = lambda *P_: garde_bois(B, P_, H * (k + 1), BOISC); s_ = lambda v: 1 if v > 0 else -1; ox, oy = e[0] + s_(e[0]) * .46, e[1] + s_(e[1]) * .46; g((e[0] - s_(e[0]) * .5, oy), (ox, oy), (ox, e[1] - s_(e[1]) * .5))
    # platform with the hole of the last flight, roof
    hole = (-q + .5 + .35, q - .5, -c + .02, -q + .5); plancher(B, -c - .1, c + .1, -c - .1, c + .1, zp, .16, PL, 0, PL, 0, trous=[hole], bords="xXyY"); R4 = lambda Q: garde_bois(B, Q, zp, BOISC); R4([(-c, -c), (c, -c), (c, c), (-c, c), (-c, -c)]); R4([(hole[0] - .04, -c + .1), (hole[0] - .04, hole[3] + .05), (hole[1], hole[3] + .05)])
    zr = zp + 2.35; e = c + .55; [quad(B, [(e * i, e * j, zr), (e * k_, e * l, zr), (0, 0, zr + 1.35)], (i + k_, j + l, 1.6 * s_), AR if s_ > 0 else PL, bute=s_ > 0) for i, j, k_, l in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)) for s_ in (1, -1)]; B.loin or [B.barre((*a, zr - .1), (*b_, zr - .1), (0, 0, 1), .16, .2, PO, 0, False) for a, b_ in (((-c, -c), (c, -c)), ((c, -c), (c, c)), ((c, c), (-c, c)), ((-c, c), (-c, -c)))]
    if B.pres: banc(B, .4, c - .32, zp, 0, 2.6, .4); garni(B, "d_caisse_a", -1.9, 1.7, zp, 90); lum(B, 0, 0, zr - .2, .7, 5); BV.extend([[1.4, .6, zp], [-1.4, -.2, zp]])
def comme_moyen(f):
    """The far level drawn as the middle one (light things of posts and boards)."""
    def g(B): B.loin, B.moyen = False, True; base27.fini(f)(B)
    return g
PIECES = {n: dict(vieux="maison", f=f, **(dict(loin=comme_moyen(f)) if n in ("ponton_ile", "belvedere_bois") else {}), pied=p, butin=l, plus=dict(marge=m, **x)) for n, f, p, l, m, x in (("guinguette", guinguette, (-7.9, -13.4, 7.9, 5.6), GU, 3., {}), ("loge_ile", loge, (-4., -4.3, 4., 4.), IL, 3., {}), ("ponton_ile", ponton, (-3.6, -13.3, 3.6, 1.8), PO_, 2., {}), ("abri_peche", abri, (-4.9, -3.5, 5.4, 3.5), AB, 3., dict(a_poser=[["barque", 1.6, -5.4, -.4, 80]])), ("chalet_ski", chalet, (-9.8, -7., 9.8, 7.), CH, 3., {}), ("belvedere_bois", belvedere, (-2.7, -2.7, 2.7, 2.7), BV, 3., {}))}
