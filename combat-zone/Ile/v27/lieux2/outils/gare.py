"""GARE-MINUIT: the main station in five pieces that share ONE origin, the one of gare_centrale in the plan (50, -35, 15.5, tour 0): gare_hall, gare_ouest (café, press, offices), gare_est (tickets, waiting room, luggage, head of the underpass), gare_quais (two platforms along the true line of the rail, underpass, bed of the track), gare_verriere (glass roof one walks on, footbridge)."""
from base272 import *
_p = json.load(open(ICI2 + "/outils/rail_gare.json")); RAIL = np.array(_p["ligne"]); POSE = _p["pose"]      # the line of the track seen from the station: rail_gare.py
ax = lambda x: float(np.interp(x, RAIL[:, 0], RAIL[:, 1])); zr = lambda x: float(np.interp(x, RAIL[:, 0], RAIL[:, 2])); zq = lambda x: zr(x) + .60
Z0, Z1, XA, XB, E0, E1_ = .15, 4.4, 8., 22.6, 1.75, 6.6; X0, X1 = -35., 29.; ZF = -2.55; LQ = {k: [] for k in "hoeqv"}
V = lambda f, v: (lambda s: f(s, v))
P_ = dict(tc=MARINE, tp=BORDEAUX); W_ = dict(tc=MARINE, jambe=0, jm=PI)
def cadran(B, r, x, y, R_, h=10, m=10):
    """A clock: the dial and its two hands."""
    n = 24 if B.pres else 10; A = [2 * math.pi * i / n for i in range(n)]; u = [v / 2048 for v in (CEL["cadran"][0] + 128, CEL["cadran"][1] + 128)]
    B.face(r, [(x + R_ * math.cos(a), y + R_ * math.sin(a), .10) for a in A], AF, 0, uv=np.array([(u[0] + .0595 * math.cos(a), u[1] - .0595 * math.sin(a)) for a in A]))
    if B.loin: return
    B.tube([r.p(x + R_ * math.cos(a), y + R_ * math.sin(a), .10) for a in A + A[:1]], .07 * R_ + .03, PE, 5, LAITON)
    for a, l, w in ((math.pi / 2 - (h + m / 60) * math.pi / 6, .52, .08), (math.pi / 2 - m * math.pi / 30, .80, .05)): B.barre(r.p(x, y, .13), r.p(x + math.cos(a) * l * R_, y + math.sin(a) * l * R_, .13), r.z, w * R_, .02, PE, NOIR, True)
def valises_(s, n=2): [s.mur(("d_valise", "d_caisse_b", "d_valise")[i % 3], devant=0., dit=False) for i in range(n)]
def hall(B):
    L = LQ["h"]; B.sol_ext = 0.; X, Y = XA, 7.; ZT, ZH = 10.2, 13.4
    if B.pres: L.clear(); NIVEAUX.update([Z0, Z1])
    T = [("s", x - 1.05, x + 1.05, Z0, 3.15, "q", dict(W_, cote=1 if x <= 0 else -1)) for x in (-4.4, 0, 4.4)] + [("s", x - 1.25, x + 1.25, 5.2, 9.0, "f", dict(W_, nv=3)) for x in (-4.4, 0, 4.4)] + [("n", x - 1.1, x + 1.1, Z0, 3.1, "q", dict(W_, cote=1 if x < 0 else -1)) for x in (-2.4, 2.4)] + [("n", -.6, .6, Z1, Z1 + 2.3, "p", dict(P_, cote=1)), *[("n", x - 1.1, x + 1.1, 5.4, 9.0, "f", dict(W_, nv=2)) for x in (-4.4, 4.4)]]
    T += [("w", -5.9, -4.4, Z0, 2.65, "o"), ("w", 2.95, 4.05, Z1, Z1 + 2.15, "o"), ("e", .9, 2.7, Z0, 2.75, "o"), ("e", 4.65, 5.75, Z1, Z1 + 2.15, "o")] + [("e", y - .6, y + .6, 1.15, 2.3, "o") for y in (-5.2, -3.6, -2.0)]
    murs4(B, -X, X, -Y, Y, -.6, ZT, T, .3, EN, CREME, EN, CREME); soubassement(B, -X, X, -Y, Y, T, .7, PI, "ew"); seuils(B, [t for t in T if t[0] in "sn" and t[3] < 1], -X, X, -Y, Y, Z0)
    toit(B, -X, X, -Y, Y, ZT, ZH, "y", .5, .35, AR, EN, CREME, goutt=SOMBRE); f = R((0, -Y, 0), (1, 0, 0), (0, 0, 1)); g = R((0, Y, 0), (-1, 0, 0), (0, 0, 1))
    for r in (f, g):
        [B.boite(r, *q, -.1, ZT, 0, .10, PI, "xXZ") for q in ((-X, -X + .7), (X - .7, X))] if B.pres else B.loin or [B.boite(r, *q, -.1, ZT, 0, .10, PI, "xXZ") for q in ((-X, -X + .7), (X - .7, X))]; [B.boite(r, -X - .1, X + .1, z, z + .22, 0, .16, SE, "xXyYZ") for z in (4.55, ZT - .1)]
    cadran(B, f, 0, 11.35, 1.15); enseigne(B, f, "gare", 0, 4.05, 7.0, .82, MARINE, .12)
    # the glass canopy over the doors
    for i in range(6): a, b_ = -7.2 + i * 2.4, -4.8 + i * 2.4; B.loin or [quad(B, [(a, -Y - 2.0, 3.25), (b_, -Y - 2.0, 3.25), (b_, -Y, 3.5), (a, -Y, 3.5)], (0, 0, s_), VE) for s_ in (1,)]; B.pres and B.barre((a, -Y - 2.0, 3.24), (a, -Y, 3.49), (0, 0, 1), .07, .10, PE, MARINE, False)
    B.boite(SOL, -7.25, 7.25, -Y - 2.06, -Y - 1.98, 3.14, 3.30, PE, FACE, MARINE); B.bloc(SOL, -7.25, 7.25, -Y - 2.0, -Y, 3.2, 3.4); [(B.barre((x, -Y - 1.9, -.2), (x, -Y - 1.9, 3.2), (1, 0, 0), .12, .12, PE, MARINE, False), B.bloc(SOL, x - .08, x + .08, -Y - 1.98, -Y - 1.82, 0, 3.2, "xXyY")) for x in (-7.1, -2.2, 2.2, 7.1)]
    [applique(B, f, x, 2.6, 1.2) for x in (-6.4, -2.2, 2.2, 6.4)]; [applique(B, g, x, 2.6, 1.) for x in (-4.4, 0, 4.4)]
    # the little tower of the clock
    c, w = (0, -3.2), 1.35; B.boite(SOL, -w, w, c[1] - w, c[1] + w, 12.2, 14.9, EN, "xXyY", CREME); B.boite(SOL, -w - .15, w + .15, c[1] - w - .15, c[1] + w + .15, 14.9, 15.1, SE, FACE); B.bloc(SOL, -w, w, c[1] - w, c[1] + w, 12, 15.); [quad(B, [(c[0] + (w + .2) * a, c[1] + (w + .2) * b_, 15.1), (c[0] + (w + .2) * a2, c[1] + (w + .2) * b2, 15.1), (0, c[1], 17.)], (a + a2, b_ + b2, .8), AR, bute=True) for a, b_, a2, b2 in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]
    for d in ((0, -1), (1, 0), (0, 1), (-1, 0)): r = R((d[0] * w, c[1] + d[1] * w, 0), (-d[1], d[0], 0), (0, 0, 1)); cadran(B, r, 0, 13.8, .85)
    if not B.pres: return
    xi, yi = X - .3, Y - .3; plancher(B, -xi, xi, -yi, yi, Z0, .1, SE, 0, EN, 0, bords="", pas=3.); [B.boite(SOL, *q, Z0, Z0 + .012, PE, "Z", BORDEAUX) for q in ((-5.6, 5.6, -5.6, -5.45), (-5.6, 5.6, 3.6, 3.75), (-5.6, -5.45, -5.45, 3.6), (5.45, 5.6, -5.45, 3.6))]
    [fermes(B, y, 0, xi, ZT - .1, ZH - .3, "y", .2) for y in (-4.4, -1.4, 1.6, 4.6)]; B.dedans.append((-xi, -yi, xi, yi, 0, ZH))
    # stairs and gallery
    marches(B, (-6.9, -3.4, Z0), (0, 1), 6.2, Z1 - Z0, 1.5, SE, EN, plein=True, z0=Z0); [plancher(B, *q, Z1, .22, PL, 0, EN, 0, bords="xXyY", pas=2.4) for q in ((-xi, xi, 4.3, yi), (-xi, -6.1, 2.8, 4.3))]; ga = lambda *P: B.garde([(*p, Z1) for p in P], 1.05, MARINE, pas=1.9); ga((-6.1, 2.85), (-6.1, 4.3), (xi, 4.3)); B.garde([(-6.12, -3.3, Z0 + .1), (-6.12, 2.8, Z1)], 1.0, MARINE, pas=1.8, plinthe=False); [(B.barre((x, 4.4, Z0), (x, 4.4, Z1 - .2), (1, 0, 0), .2, .2, PE, MARINE, False), B.bloc(SOL, x - .1, x + .1, 4.3, 4.5, Z0, Z1, "xXyY")) for x in (-3.9, 0, 3.9)]
    [lustre_(B, x, y, 8.2) for x in (-3.4, 3.4) for y in (-3., 2.)]; [lampe(B, x, 5.5, Z1 - .2, 1.1, 7) for x in (-5, 0, 5)]
    s = Salle(B, L, -xi, -yi, xi, yi, Z0, 9., 3, None, None, pris=[(-xi, -4.4, -6.1, 3.), (6.6, -6.2, xi, -1.2), (-4.2, 4.2, -3.6, 4.6), (-.3, 4.2, .3, 4.6), (3.6, 4.2, 4.2, 4.6)]); s.papier(PAILLE, TI, 1.3, tb=AMANDE, murs="ew"); 
    for m in ("n",): s.fait(banc, 2.3, .5, .9, "n", 0., L=2.2, d=.45, dos=True)
    s.fait(banc, 2.3, .5, .9, "e", 4.6, L=2.2, d=.45, dos=True, dit=False); s.fait(distributeur, .95, .8, 1.9, "n", devant=.6); plante_(s, 3); s.fait(banc, 2.3, .5, .9, "s", L=2.2, d=.45, dos=True, dit=False); valises_(s, 2); s.mur("d_poubelle", devant=0., k=.8)
    e = s.r("e"); enseigne(B, e, "guichets", 3.6, 2.72, 4.2, .5, MARINE); cadre(B, e, "departs", 3.6, 3.65, 2.9, 1.5, NOIR); cadre(B, e, "reseau", -5.4 if 0 else -.2 + .0, 1.9, 1.4, .8); enseigne(B, e, "souterrain", -1.8, 3.2, 3.0, .36, MARINE); w_ = s.r("w"); cadre(B, w_, "film3", -3.6 if 0 else 5.4, 2.0, 1.1, 1.6); enseigne(B, w_, "cafe", -5.15, 3.05, 2.6, .42, BORDEAUX); cadre(B, w_, "ile", 0., 7.2, 4.4, 2.2); cadre(B, e, "tableau0", 0., 7.2, 3.6, 2.4); n_ = s.r("n"); cadran(B, n_, 0, 8.4, .9); enseigne(B, n_, "fleche_quais", 0, 3.45, 2.0, .5, MARINE); s.butin(3)
    for t in ("e",): [B.boite(SOL, 7.62, 8.35, y - .66, y + .66, 1.09, 1.15, PL, FACE, 0, "y") for y in (-5.2, -3.6, -2.0)]
    G = Salle(B, L, -6., 4.4, xi, yi, Z1, 2.4, 4, None, None, murs="n"); G.fait(banc, 2.3, .5, .9, "n", L=2.2, d=.45, dos=True); plante_(G, 2); G.fait(banc, 1.9, .4, .5, "n", L=1.8, d=.36, dit=False); G.butin(2)
@meuble_
def distributeur(B, r): bx(B, r, (-.45, .45, -.38, .38, .04, 1.9), PE, TOMATE); B.boite(r, -.38, .20, -.385, -.38, .55, 1.75, PE, "y", MARINE); [B.boite(r, -.34 + i * .13, -.25 + i * .13, -.395, -.385, .65 + k * .28, .84 + k * .28, PE, "yZ", (JAUNE, FRAIS, BLANC, AZUR)[(i + k) % 4]) for i in range(4) for k in range(4)]; B.boite(r, .25, .40, -.40, -.38, 1.0, 1.4, PE, "yxXZ", GRIS); B.boite(r, -.3, .1, -.386, -.38, .15, .4, PE, "y", NOIR); return .45, .38, 1.9, "distributeur"
def lustre_(B, x, y, z): B.lampes.append((x, y, z - .3, (3.4, 2.9, 2.2), 13., False)); B.pres and (B.tube([(x, y, z + 3.4), (x, y, z + .2)], .02, PE, 4, NOIR), B.tour((x, y, z), [(.55, 0), (.5, .10), (.1, .26), (0, .28)], PE, 12, MARINE), B.tour((x, y, z), [(0, -.12), (.4, -.03), (.52, 0)], LA_, 12))
def dehors_(B, sg, L, ye):
    """The steel stair at the gable of a wing: x = sg * 22.6, from the first floor to the street."""
    x0, x1 = sorted((sg * (XB + .05), sg * (XB + 1.3))); xm = (x0 + x1) / 2; B.escalier((xm, ye - 6.2, 0.), (0, 1), 5.4, Z1, 1.1, MARINE, MARINE, marche=.2, gardes=(1, 1)); plancher(B, x0, x1, ye - .8, ye + .9, Z1, .08, LM, mb=PE, tb=MARINE, pas=3.); o = sg * (XB + 1.27); B.garde([(xm - .6, ye + .88, Z1), (xm + .6, ye + .88, Z1)], 1.05, MARINE, plinthe=False); B.garde([(o, ye - .8, Z1), (o, ye + .88, Z1)], 1.05, MARINE, plinthe=False); [B.barre((o, y, 0), (o, y, Z1), (1, 0, 0), .1, .1, PE, MARINE, False) for y in (ye - .7, ye + .85)]; [B.bloc(SOL, o - .06, o + .06, y - .06, y + .06, 0, Z1, "xXyY") for y in (ye - .7, ye + .85)]
def aile(B, sg, T, key):
    L = LQ[key]; B.sol_ext = 0.; Y = 6.2; ZT = 7.8; x0, x1 = (-XB, -XA) if sg < 0 else (XA, XB)
    if B.pres: L.clear(); NIVEAUX.update([Z0, Z1, ZF])
    c = "w" if sg < 0 else "e"; T = T + [(c, 2.45, 3.55, Z1, Z1 + 2.15, "p", dict(P_, cote=1, ouvre=100)), (c, -3.6, -2.4, 5.3, 6.9, "f", W_)] + [(s_, x - .65, x + .65, 5.3, 7.0, "f", dict(W_)) for s_ in "sn" for x in ([-20.6, -17.6, -14.0, -10.6] if sg < 0 else [10.6, 14.0, 17.4, 20.6])]
    murs4(B, x0, x1, -Y, Y, -.6, ZT, T, .3, EN, CREME, EN, CREME, sauf="e" if sg < 0 else "w"); soubassement(B, x0, x1, -Y, Y, T, .7, PI, "e" if sg < 0 else "w"); seuils(B, [t for t in T if t[3] < .2], x0, x1, -Y, Y, Z0)
    for y, s_ in ((-Y, 1), (Y, -1)): r = R((0, y, 0), (s_, 0, 0), (0, 0, 1)); a, b_ = sorted((s_ * x0, s_ * x1)); [B.boite(r, a, b_, z, z + h, 0, .13, SE, "xXyYZ") for z, h in ((4.1, .2), (ZT - .2, .22))]
    toit(B, x0, x1, -Y, Y, ZT, 10.1, "x", .45, 0., AR, EN, CREME, goutt=SOMBRE); cheminee_toit(B, sg * 18.6, 1.6, 8.6, 11.2); dehors_(B, sg, L, 3.0)
    if B.pres: B.dedans.append((x0 + (.3 if sg < 0 else 0), -Y + .3, x1 - (.3 if sg > 0 else 0), Y - .3, 0, ZT - .1)); plancher(B, x0 + (.3 if sg < 0 else 0), x1 - (.3 if sg > 0 else 0), -Y + .3, Y - .3, ZT, .2, EN, 0, EN, 0, bords="", pas=3.); plancher(B, x0 + (.3 if sg < 0 else 0), x1 - (.3 if sg > 0 else 0), -Y + .3, Y - .3, Z1, .3, PL, 0, EN, 0, bords="", pas=3.)
    return L
def cafe(s):
    s.papier(PAILLE, PL, 1.1); m = s.fait(comptoir, 4.1, .7, 1.1, "n", devant=1.1, L=4.0, t=BORDEAUX); s.mur("d_vitrine", devant=.5); [s.repas("d_table_f", "d_chaise_ecole", 2) for i in range(3)]; s.cadres("menu", "film5", "tableau4", "tableau2", w=.95, h=.95); plante_(s, 2); s.tapis(15, e=1.2); s.butin(3)
def cuisine_cafe(s): s.papier(BLANC, TI, 1.2, tb=TURQ); s.fait(cuisine, 3.1, .64, .95, devant=.8, fenetre=True, L=3.0, t=GRIS); s.mur("d_frigo_a"); s.fait(cuisine, 1.9, .64, 2.1, devant=.6, dit=False, L=1.8, t=GRIS); s.mur("d_etagere_a"); s.mur("d_poubelle", devant=0., k=.8, dit=False); s.cadres("menu", w=.7, h=.7); s.butin(1)
def presse_(s): s.papier(AMANDE); [s.fait(rayon, 1.75, .42, 1.8, devant=.6, dit=False, L=1.7, h=1.8, n=5) for _ in range(3)]; s.fait(comptoir, 1.7, .7, 1.1, devant=.9, dit=False, L=1.6, t=ROUGE); s.cadres("film0", "film1", w=.8, h=1.15); s.butin(1)
def toilettes_(s): s.papier(BLANC, TI, 1.4, tb=TURQ); [s.fait(lavabo, 1.0, .5, .9, devant=.5) for _ in range(2)]; [s.fait(wc, .42, .64, .8, devant=.4, dit=False) for _ in range(2)]; s.butin(1)
def attente(s): s.papier(AZUR, PL, 1.0); [s.mur("d_banc", devant=.5) for i in range(3)]; valises_(s, 2); plante_(s, 2); s.cadres("reseau", "film2", "tableau6", w=1.1, h=.8); s.tapis(3, a=90); s.butin(2)
def guichet_(s): s.papier(SABLE); [s.libre_en("d_chaise_ecole", s.x0 + .75, y, 90) for y in (-5.2, -3.6, -2.)]; s.mur("d_rack", "en"); s.mur("d_commode_c", "en", dit=False); m = s.mur("d_table_d", "sen", devant=.6, fenetre=True); s.sur(m, "d_portable"); s.mur("d_etagere_a", "en", dit=False); s.cadres("annonces", cotes="nse", w=1.2, h=.7); s.butin(1)
def consigne(s): s.papier(BLANC); [s.fait(casiers, 1.3, .55, 1.85, devant=.6, dit=False, n=4, t=MARINE) for _ in range(3)]; s.mur("d_rack", dit=False); valises_(s, 2); s.mur("d_caisse_b", devant=0., dit=False); s.fait(caisse, .95, .65, .6, devant=.2, dit=False, w=.9, d=.6, h=.6);  s.cadres("tableau3", w=.8, h=.6); s.butin(2)
def ouest(B):
    LEGER[0] = True
    T = [("s", -20.9, -19.1, Z0, 2.9, "q", dict(W_)), *[("s", x - .9, x + .9, .95, 3.0, "f", dict(W_, nv=2)) for x in (-17.2, -14.0)], ("s", -11.2, -9.6, .95, 3.0, "f", W_), ("n", -21.4, -20.3, Z0, 2.35, "p", dict(P_)), *[("n", x - .6, x + .6, 1.2, 2.6, "f", W_) for x in (-18.2, -14., -10.4)], ("w", -4.4, -2.6, .95, 3.0, "f", dict(W_, nv=2))]
    L = aile(B, -1, T, "o"); f = R((0, -6.2, 0), (1, 0, 0), (0, 0, 1)); enseigne(B, f, "cafe", -17.4, 3.55, 4.6, .56, BORDEAUX)
    if B.loin: quad(B, [(-21.3, -7.6, 2.75), (-12.2, -7.6, 2.75), (-12.2, -6.25, 3.2), (-21.3, -6.25, 3.2)], (0, -.3, 1), TI, ROSE)
    if not B.loin: [quad(B, [(-21.3 + i * 1.3, -7.6, 2.75), (-20.0 + i * 1.3, -7.6, 2.75), (-20.0 + i * 1.3, -6.25, 3.2), (-21.3 + i * 1.3, -6.25, 3.2)], (0, -.3, s_), TI, BORDEAUX if i % 2 else CREME) for i in range(7) for s_ in (1, -1)]
    if not B.pres: return
    plancher(B, -XB + .3, -XA, -5.9, 5.9, Z0, .1, SE, 0, EN, 0, bords="", pas=3.); h = 3.9
    etage(B, L, Z0, h, [("x", -12.0, -5.9, 5.9, [-3.0]), ("y", 2.0, -22.3, -8., [-19.6, -13.4, -10.0]), ("x", -15.9, 2.1, 5.9)], [(-22.3, -5.9, -12.1, 2.0, cafe), (-12.0, -5.9, -8.0, 2.0, presse_), (-22.3, 2.1, -16.0, 5.9, cuisine_cafe), (-15.9, 2.1, -12.1, 5.9, toilettes_), (-12., 2.1, -8., 5.9, V(m_reserve, 0))], tc=MARINE, g=2)
    etage(B, L, Z1, 3.2, [("x", -14.0, -5.9, 5.9, [-3., 3.0]), ("y", 0., -22.3, -14.1, [-15.2])], [(-14., -5.9, -8., 5.9, lambda s: m_bureau(s, 1, 2)), (-22.3, -5.9, -14.1, 0., V(m_chambre, 0)), (-22.3, .1, -14.1, 5.9, V(m_grenier, 0))], tc=MARINE, g=3)
def est(B):
    LEGER[0] = True
    T = [("s", x - .7, x + .7, 1.1, 2.9, "f", W_) for x in (10.8, 15.6, 19.4)] + [("n", 9.4, 11.2, .95, 3.0, "f", dict(W_, nv=2)), ("n", 13.0, 14.2, Z0, 2.5, "q", W_), ("e", -.9, .3, Z0, 2.5, "p", dict(P_, cote=1, ouvre=100)), ("n", 17.6, 20.4, 1.3, 3.0, "f", dict(W_, nv=3))]
    L = aile(B, 1, T, "e")
    if not B.pres: return
    H = (17.2, 20.8, .6, 5.9); plancher(B, XA, XB - .3, -5.9, 5.9, Z0, .15, SE, 0, EN, 0, trous=[H], bords="", pas=3.); h = 3.9
    marches(B, (19., 4.9, ZF), (0, -1), 4.3, Z0 - ZF, 3.6, SE, EN, plein=True, z0=ZF - .1); [mur(B, *q, ZF - .1, Z0, .25, EN, EN, BLANC, BLANC) for q in (((17.2, 5.9), (17.2, .6)), ((20.8, .6), (20.8, 5.9)))] if 0 else [quad(B, [(x, .6, ZF), (x, 5.95, ZF), (x, 5.95, Z0), (x, .6, Z0)], (s_, 0, 0), EN, BLANC, bute=True) for x, s_ in ((17.2, 1), (20.8, -1))]; quad(B, [(17.2, 4.9, ZF), (20.8, 4.9, ZF), (20.8, 6.0, ZF), (17.2, 6.0, ZF)], (0, 0, 1), SE); B.bute([(17.2, 4.9, ZF), (20.8, 4.9, ZF), (20.8, 6.0, ZF), (17.2, 6.0, ZF)]); quad(B, [(17.2, 5.9, -.15), (20.8, 5.9, -.15), (20.8, 5.9, Z0), (17.2, 5.9, Z0)], (0, -1, 0), EN, BLANC, bute=True)
    g_ = lambda *P: B.garde([(*p, Z0) for p in P], 1.05, MARINE, pas=1.6); g_((17.15, .7), (17.15, 5.88)); g_((20.85, 5.88), (20.85, .7)); g_((17.2, 5.84), (20.8, 5.84)); [B.garde([(x, 4.8, ZF), (x, .6, Z0)], .95, MARINE, pas=2., plinthe=False) for x in (17.32, 20.68)]
    # openings of the wall shared with the hall
    retient(R((XA, 0, 0), (0, 1, 0), (0, 0, 1)), [(.9, 2.7, Z0, 2.75), (-5.8, -4.6, 1.15, 2.3), (-4.2, -3., 1.15, 2.3), (-2.6, -1.4, 1.15, 2.3)]); retient(R((XA, 0, 0), (0, 1, 0), (0, 0, 1)), [(4.65, 5.75, Z1, Z1 + 2.15)])
    etage(B, L, Z0, h, [("y", -.1 - .0, XA, 14.0, [12.8]), ("x", 14.0, -5.9, -1.5, []), ("x", 15.5, -1.5, 5.9, [(.4, 2.2)]), ("y", -1.5, 13.9, 22.3, [(16.0, 17.2)]), ("x", 14.0, -1.5, -.1)], [(XA, -5.9, 13.9, -.1, guichet_), (XA, 0., 15.4, 5.9, attente), (14., -5.9, 22.3, -1.5, consigne)], tc=MARINE, g=5)
    s = Salle(B, L, 15.5, -1.4, 22.3, 5.9, Z0, h, 6, 1.2, MARINE, pris=[(17.0, .3, 21.0, 5.9)]); s.papier(BLANC, TI, 1.3, tb=AMANDE); s.mur("d_banc", "se", devant=.4, dit=False); plante_(s, 2); enseigne(B, s.r("n"), "souterrain", 19., 3.45, 3.2, .4, MARINE); s.cadres("reseau", "film4", cotes="ws", w=1., h=.8); s.butin(1); lampe(B, 19., 3.2, Z0 + h, 1.4, 9)
    etage(B, L, Z1, 3.2, [("x", 14.0, -5.9, 5.9, [-3., 3.0]), ("y", 0., 14., 22.3, [15.2])], [(XA, -5.9, 13.9, 5.9, controle_), (14., -5.9, 22.3, 0., V(m_reserve, 1)), (14., .1, 22.3, 5.9, archives_)], tc=MARINE, g=7)
def archives_(s): s.papier(SABLE); [s.fait(biblio, 1.32, .36, 2.1, devant=.6, dit=False, L=1.3, h=2.1, n=6, t=GRIS) for _ in range(4)]; [s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(4)]; s.fait(bureau, 1.42, .72, .75, devant=.9, fenetre=True, L=1.4, t=GRIS); s.tapis(2); s.cadres("annonces", "tableau4", w=.9, h=.6); s.butin(1)
def controle_(s): s.papier(AMANDE); s.fait(pupitre, 2.3, .8, 1.2, "s", devant=.9, fenetre=True, w=2.2, t=MACHINE); s.fait(armoire_elec, 2.1, .5, 1.9, devant=.5, dit=False); s.mur("d_etagere_a"); m = s.mur("d_bureau", devant=.8, fenetre=True); s.sur(m, "d_radio", .3); s.cadres("reseau", "annonces", w=1.5, h=.8); s.fait(plante, .44, .44, 1.1, devant=0.); s.tapis(17); s.butin(2)
# ---------- platforms ----------
def bande(B, xs, lo, hi, z, m, t=0, bute=True, up=1):
    """A ribbon between two lines y = lo(x), hi(x), at the height z(x)."""
    for a, b_ in zip(xs[:-1], xs[1:]): quad(B, [(a, lo(a), z(a)), (b_, lo(b_), z(b_)), (b_, hi(b_), z(b_)), (a, hi(a), z(a))], (0, 0, up), m, t, bute=bute)
def paroi(B, xs, y, z0, z1, s_, m, t=0): [quad(B, [(a, y(a), z0(a)), (b_, y(b_), z0(b_)), (b_, y(b_), z1(b_)), (a, y(a), z1(a))], (0, s_, 0), m, t, bute=True) for a, b_ in zip(xs[:-1], xs[1:])]
CX = round(ax(13.5), 2); HQ = {-1: (10., 16.95, CX - 5.8, CX - 4.0), 1: (10., 16.95, CX + 4.0, CX + 5.8)}; YF = CX - 6.4; Y9 = CX + 6.2; CREUSER = [[16.0, 0.2, 22.0, round(YF - .3, 1), -2.7], [9.0, round(YF - .3, 1), 22.0, round(Y9 + .7, 1), -2.7]]
def quais(B):
    L = LQ["q"]; B.sol_ext = 0.; pas = 4. if B.pres else 8. if B.moyen else 16.; g0 = lambda x: -.4
    if B.pres: L.clear(); NIVEAUX.update([ZF])
    for s_ in (-1, 1):
        f, k = (lambda x, s_=s_: ax(x) + s_ * E0), (lambda x, s_=s_: ax(x) + s_ * E1_); h = HQ[s_]; xs = sorted({*np.arange(X0, X1 + .01, pas).tolist(), X1, *((h[0], h[1]) if not B.loin else ())}); O = lambda a, b_: (a, b_) if s_ > 0 else (b_, a)
        for a, b_ in zip(xs[:-1], xs[1:]):
            m = (a + b_) / 2; tr = h[0] < m < h[1] and not B.loin; fr = lambda x: f(x) + s_ * .42
            bande(B, [a, b_], *O(f, fr), zq, SE, BLANC if 0 else 0)
            if tr: n0, n1 = ((lambda x: h[3]), (lambda x: h[2])) if s_ < 0 else ((lambda x: h[2]), (lambda x: h[3])); bande(B, [a, b_], *O(fr, n0), zq, DA); bande(B, [a, b_], *O(n1, k), zq, DA)
            else: bande(B, [a, b_], *O(fr, k), zq, DA)
        paroi(B, xs, f, g0, zq, -s_, PI); B.pres and [B.barre((a, f(a) + s_ * .55, zq(a) + .006), (b_, f(b_) + s_ * .55, zq(b_) + .006), (0, 0, 1), .12, .004, PE, JAUNE, False) for a, b_ in zip(xs[:-1], xs[1:])]
        st = (-2.6, 2.6) if s_ < 0 else (-12., -8.); paroi(B, xs, k, g0, zq, s_, BR); [quad(B, [(x, f(x), -.4), (x, k(x), -.4), (x, k(x), zq(x)), (x, f(x), zq(x))], (d, 0, 0), BR, bute=True) for x, d in ((X0, -1), (X1, 1))]
        # stairs to the ground: at the back, at the west end
        xm = (st[0] + st[1]) / 2; H = zq(xm); yk = k(xm); marches(B, (xm, yk + s_ * H * 1.9, 0.), (0, -s_), H * 1.9 + .06, H, st[1] - st[0], SE, BR, plein=True, z0=-.4); xe = [x for x in xs if x <= st[0]] + [st[0]]; xd = [st[1]] + [x for x in xs if x > st[1]]; H0 = zq(X0); ym = (f(X0) + k(X0)) / 2; marches(B, (X0 - H0 * 2., ym, 0.), (1, 0), H0 * 2., H0, 3.2, SE, BR, plein=True, z0=-.4)
        for q in (xe, xd): B.garde([(x, k(x) - s_ * .08, zq(x)) for x in q], 1.05, MARINE, pas=2.4, plinthe=False) if len(q) > 1 else None
        for y0, y1 in ((ym - s_ * 1.6 if 0 else min(f(X0), k(X0)), ym - 1.6), (ym + 1.6, max(f(X0), k(X0)))): B.garde([(X0 + .06, y0, zq(X0)), (X0 + .06, y1, zq(X0))], 1.05, MARINE, plinthe=False)
        B.garde([(X1 - .06, min(f(X1), k(X1)), zq(X1)), (X1 - .06, max(f(X1), k(X1)), zq(X1))], 1.05, MARINE, plinthe=False)
        if B.loin: continue
        # the flight down to the underpass
        zt = zq(h[0]); yc = (h[2] + h[3]) / 2; B.pres and marches(B, (17.0, yc, ZF), (-1, 0), 7., zt - ZF, 1.8, SE, EN, plein=True, z0=ZF - .1)
        if B.pres:
            for y, d in ((h[2], 1), (h[3], -1)): quad(B, [(h[0], y, ZF), (17.05, y, ZF), (17.05, y, zq(17.05)), (h[0], y, zt)], (0, d, 0), EN, BLANC, bute=True); B.garde([(h[0], y - d * .05, zt), (h[1], y - d * .05, zq(h[1]))], 1.05, MARINE, pas=1.8, plinthe=False)
            quad(B, [(16.95, h[2], -.3), (16.95, h[3], -.3), (16.95, h[3], zq(16.95)), (16.95, h[2], zq(16.95))], (-1, 0, 0), EN, BLANC, bute=True); B.garde([(17.0, h[2], zq(17.)), (17.0, h[3], zq(17.))], 1.05, MARINE, plinthe=False); lum(B, 14.5, yc, zt + 1.0, .8, 6)
        # things on the platform
        q = "quai1" if s_ < 0 else "quai2"
        for x in (-26., -4., 22.):
            y = ax(x) + s_ * 4.2; z = zq(x); [(B.barre((x + u, y, z), (x + u, y, z + 2.9), (1, 0, 0), .08, .08, PE, MARINE, False), B.bloc(SOL, x + u - .05, x + u + .05, y - .05, y + .05, z, z + 2.9, "xXyY")) for u in (-1.1, 1.1)]; [enseigne(B, R((x, y, 0), (d, 0, 0), (0, 0, 1)), q, 0, z + 2.65, 2.3, .42, MARINE, .05) for d in (1, -1)]
        if not B.pres: continue
        for x in (-31., -21., -15.5, 4.8 if s_ < 0 else -2., 25.): y = k(x) - s_ * .42; banc(B, x, y, zq(x), 0 if s_ > 0 else 180, 2.2, .45, dos=True)
        for i, x in enumerate((-28.6, -18.4, 7.4, 23.0)): y = k(x) - s_ * .5; garni(B, ("d_poubelle", "d_valise", "d_caisse_b", "d_valise")[(i + (s_ > 0)) % 4], x, y, zq(x), 0 if s_ > 0 else 180, .8 if i + (s_ > 0) == 0 else 1.)
        village_j(B, -24., k(-24.) - s_ * .35, zq(-24.)); L += [[x, round(ax(x) + s_ * 3.4, 2), round(zq(x), 2)] for x in (-29., -12., 6., 21.)]
    # the bed of the track
    xs = np.arange(X0, X1 + .01, pas).tolist(); xs = xs if xs[-1] > X1 - .01 else xs + [X1]; bande(B, xs, lambda x: ax(x) - E0, lambda x: ax(x) + E0, lambda x: zr(x) - .28, GV); [quad(B, [(x, ax(x) - E0, -.4), (x, ax(x) + E0, -.4), (x, ax(x) + E0, zr(x) - .28), (x, ax(x) - E0, zr(x) - .28)], (d, 0, 0), BR, bute=True) for x, d in ((X0, -1), (X1, 1))]
    quad(B, [(X0 - 2., ax(X0) - E0, 0.), (X0, ax(X0) - E0, zr(X0) - .28), (X0, ax(X0) + E0, zr(X0) - .28), (X0 - 2., ax(X0) + E0, 0.)], (0, 0, 1), GV, bute=True)
    # ---- the underpass
    if B.loin: return
    puits = [(18.4, 19.6, y, y + 1.2) for y in (8.2, 11.2, 14.2)]
    plancher(B, 16.95, 21.05, 6.2, YF, .03, .18, SE, 0, EN, 0, trous=puits, bords="xX", pas=3.); [(quad(B, [(q[0], q[2], .03), (q[1], q[2], .03), (q[1], q[3], .03), (q[0], q[3], .03)], (0, 0, 1), VE, bute=True), B.pres and [B.boite(SOL, *w, .0, .06, PE, "xXyYZ", MARINE) for w in ((q[0] - .08, q[1] + .08, q[2] - .08, q[2]), (q[0] - .08, q[1] + .08, q[3], q[3] + .08), (q[0] - .08, q[0], q[2], q[3]), (q[1], q[1] + .08, q[2], q[3]))]) for q in puits]; [B.boite(SOL, *q, -.2, .03, DA, "xXyYZ") for q in ((15.2, 16.95, 6.2, YF + .05), (21.05, 22.6, 6.2, YF + .05))]; [B.bloc(SOL, *q, -.2, .03, "Z") for q in ((15.2, 16.95, 6.2, YF + .05), (21.05, 22.6, 6.2, YF + .05))]
    if not B.pres: return
    x0, x1, y0, y1 = 17.2, 20.8, 6.0, Y9; n = 9; [quad(B, [(x0, y0 + (y1 - y0) * i / n, ZF), (x1, y0 + (y1 - y0) * i / n, ZF), (x1, y0 + (y1 - y0) * (i + 1) / n, ZF), (x0, y0 + (y1 - y0) * (i + 1) / n, ZF)], (0, 0, 1), SE, bute=True) for i in range(n)]
    mur(B, (x0 - .2, y1), (x0 - .2, y0), ZF, -.15, .2, EN, EN, 0, BLANC, [(y1 - h[3], y1 - h[2], ZF, -.35) for h in (HQ[1], HQ[-1])]); mur(B, (x1 + .2, y0), (x1 + .2, y1), ZF, -.15, .2, EN, EN, 0, BLANC); mur(B, (x1, y1 + .2), (x0, y1 + .2), ZF, -.15, .2, EN, EN, 0, BLANC); quad(B, [(x0, YF, -.15), (x1, YF, -.15), (x1, y1, -.15), (x0, y1, -.15)], (0, 0, -1), EN, 0, bute=True)
    [quad(B, [(16.9, h[2], ZF), (x0, h[2], ZF), (x0, h[3], ZF), (16.9, h[3], ZF)], (0, 0, 1), SE, bute=True) for h in HQ.values()]
    w_, e_ = R((x0, 0, 0), (0, 1, 0), (0, 0, 1)), R((x1, 0, 0), (0, -1, 0), (0, 0, 1)); B.nappe(w_, y0, y1, ZF, ZF + 1.15, TI, TURQ, "plat", [(h[2], h[3], ZF, 0.) for h in HQ.values()], rangs=(ZF,), pas=3., dz=.01); B.nappe(e_, -y1, -y0, ZF, ZF + 1.15, TI, TURQ, "plat", rangs=(ZF,), pas=3., dz=.01); [cadre(B, r, k, u, ZF + 1.45, .95, 1.45, MARINE) for r, k, u in ((w_, "film0", 9.), (w_, "film2", 13.), (w_, "film5", 16.6), (e_, "film1", -8.), (e_, "film4", -12.), (e_, "film3", -16.), (w_, "film1", CX))]; cadre(B, e_, "reseau", -25.3, ZF + 1.5, 2.2, 1.1, MARINE); enseigne(B, w_, "quai1", CX - 4.9, -.27 + .0, 1.5, .18, MARINE); enseigne(B, w_, "quai2", CX + 4.9, -.27, 1.5, .18, MARINE)
    [lampe(B, 19., y, -.15, 1.35, 7.5) for y in (7.2, 10.3, 13.3, 16.8, 20.4, 24., 27.4, Y9 - 1.1)]; B.dedans.append((x0, y0, x1, y1, ZF - .1, -.1)); [banc(B, x1 - .3, y, ZF, -90, 2., .4) for y in (10., 21.)]; garni(B, "d_poubelle", x1 - .4, 14., ZF, -90, .8); L += [[19., 12.4, ZF], [19.4, 24.8, ZF]]
    [descente_(B, a, b_) for a, b_ in ()]
def village_j(B, x, y, z): import village; village.jardiniere(B, x, y, z, 0, 1.8)
def descente_(*a): pass
def verriere(B):
    """The glass roof: posts on the platforms, a gable of glass over the track, a grated walk along the south side, stairs from the platform and from the gallery of the hall."""
    L = LQ["v"]; B.sol_ext = 0.; ZE, ZF_ = 7.4, 10.; D = 6.3; ZC = 7.25
    if B.pres: L.clear()
    xs = np.arange(X0 + 1., X1 - .9, 8. if not B.loin else 16.).tolist(); xs = xs if xs[-1] > X1 - 1.1 else xs + [X1 - 1.]
    for s_ in (-1, 1):
        for a, b_ in zip(xs[:-1], xs[1:]):
            n = 4 if B.pres else 1
            Q = [(a, ax(a) + s_ * D, ZE), (b_, ax(b_) + s_ * D, ZE), (b_, ax(b_), ZF_), (a, ax(a), ZF_)]; quad(B, Q, (0, s_, 1), VE, bute=True); B.bute(Q[::-1]); quad(B, [(*q[:2], q[2] - .02) for q in Q], (0, -s_, -1), VE) if B.pres else None
            for i in range(n): u = i / n; x = a + (b_ - a) * u; B.loin or B.barre((x, ax(x) + s_ * D, ZE + .03), (x, ax(x), ZF_ + .03), (0, 0, 1), .10 if i == 0 else .06, .12 if i == 0 else .07, PE, MARINE, False)
            for v in ((0., 1 / 3, 2 / 3) if B.pres else (0.,)): B.barre((a, ax(a) + s_ * D * (1 - v), ZE + (ZF_ - ZE) * v + .03), (b_, ax(b_) + s_ * D * (1 - v), ZE + (ZF_ - ZE) * v + .03), (0, 0, 1), .16 if v == 0 else .06, .18 if v == 0 else .07, PE, MARINE, False)
        for x in xs:
            y = ax(x) + s_ * 5.6
            if HQ[s_][0] - .4 < x < HQ[s_][1] + .4: y = ax(x) + s_ * 5.9
            z = zq(x) - .1; B.barre((x, y, z), (x, y, ZE - .1), (1, 0, 0), .22, .22, PE, MARINE, False); B.bloc(SOL, x - .12, x + .12, y - .12, y + .12, z, ZE, "xXyY"); B.pres and (B.tour((x, y, z + .1), [(.24, 0), (.24, .3), (.14, .4)], PE, 8, MARINE), [B.barre((x, y, ZE - 1.3), (x + d, y, ZE - .15), (0, 1, 0), .08, .08, PE, MARINE, False) for d in (-1.2, 1.2)])
            B.loin or B.barre((x, y, ZE - .1), (x, ax(x) + s_ * 2.2, ZE + 1.35), (1, 0, 0), .10, .16, PE, MARINE, False); B.pres and B.barre((x, y - s_ * .1, ZE - 1.1), (x, ax(x) + s_ * 4.2, ZE + .5), (1, 0, 0), .08, .08, PE, MARINE, False)
        for x in xs[1::2]: B.lampes.append((x, ax(x) + s_ * 4., ZE - .9, (2.4, 2.0, 1.5), 11., True)); B.pres and (B.tube([(x, ax(x) + s_ * 4., ZE + .6), (x, ax(x) + s_ * 4., ZE - .6)], .02, PE, 4, NOIR), B.tour((x, ax(x) + s_ * 4., ZE - .8), [(.34, 0), (.1, .2), (0, .22)], PE, 10, MARINE), B.tour((x, ax(x) + s_ * 4., ZE - .8), [(0, -.08), (.2, -.02), (.3, 0)], LA_, 10))
    B.barre((xs[0], ax(xs[0]), ZF_ + .08), (xs[-1], ax(xs[-1]), ZF_ + .08), (0, 0, 1), .18, .14, PE, MARINE, False) if B.loin else [B.barre((a, ax(a), ZF_ + .08), (b_, ax(b_), ZF_ + .08), (0, 0, 1), .18, .14, PE, MARINE, False) for a, b_ in zip(xs[:-1], xs[1:])]
    # the walk along the south side
    e = lambda x: ax(x) - D - .06; w = lambda x: ax(x) - D - 1.36
    for a, b_ in zip(xs[:-1], xs[1:]): quad(B, [(a, w(a), ZC), (b_, w(b_), ZC), (b_, e(b_), ZC), (a, e(a), ZC)], (0, 0, 1), LM, bute=True); quad(B, [(a, w(a), ZC - .1), (b_, w(b_), ZC - .1), (b_, e(b_), ZC - .1), (a, e(a), ZC - .1)], (0, 0, -1), PE, MARINE, bute=True); B.barre((a, w(a), ZC - .06), (b_, w(b_), ZC - .06), (0, 0, 1), .06, .16, PE, MARINE, False)
    if B.loin: return
    [B.pres and B.barre((x, ax(x) - 5.6, ZC - 1.4), (x, w(x) + .1, ZC - .1), (1, 0, 0), .08, .08, PE, MARINE, False) for x in xs]
    xp, xq = -1.0, 1.0; ye = w(0.); b0 = lambda P: B.garde([(*p[:2], p[2]) for p in P], 1.05, MARINE, pas=2.2, plinthe=False); xw = [x for x in xs if x < xp] + [xp]; xz = [xq] + [x for x in xs if x > xq]; b0([(x, w(x) + .04, ZC) for x in xw]); b0([(x, w(x) + .04, ZC) for x in xz]); b0([(xs[-1] - .04, w(xs[-1]), ZC), (xs[-1] - .04, e(xs[-1]), ZC)])
    # footbridge from the gallery of the hall
    plancher(B, xp, xq, 7.0, 10.6, Z1, .12, LM, mb=PE, tb=MARINE, pas=3.); yl = ye - 10.6 - .02; B.escalier((0., 10.6, Z1), (0, 1), yl if yl < 5.4 else 5.4, ZC - Z1, 2.0, MARINE, MARINE, marche=.2, gardes=(1, 1), dessous=False); yl > 5.4 and plancher(B, xp, xq, 16., ye + .05, ZC, .12, LM, mb=PE, tb=MARINE); [b0([(x, 7.05, Z1), (x, 10.6, Z1)]) for x in (xp + .03, xq - .03)]; [(B.barre((x, 10.4, 0), (x, 10.4, Z1), (1, 0, 0), .16, .16, PE, MARINE, False), B.bloc(SOL, x - .08, x + .08, 10.32, 10.48, 0, Z1, "xXyY")) for x in (xp + .1, xq - .1)]
    # the steep stair from platform 1, at the west end
    xb = X0 + 7.2; H = ZC - zq(xb); l = H / math.tan(math.radians(50.)); yb = (w(xb) + e(xb)) / 2; B.escalier((X0 + 1.1 - .0 - 1.2 + l + .1, yb, zq(xb) - .02), (-1, 0), l, H, 1.15, MARINE, MARINE, marche=.24, gardes=(1, 1), dessous=False) if 0 else None
    xt = xs[0]; zb = 0.; H = ZC; l = H / math.tan(math.radians(42.)); yb = (w(xt) + e(xt)) / 2; B.escalier((xt - l, yb, 0.), (1, 0), l, H, 1.25, MARINE, MARINE, marche=.21, gardes=(1, 1)); RAIDES.append((42., 1.25))
    if B.pres: L += [[-20., round((w(-20.) + e(-20.)) / 2, 2), ZC], [14., round((w(14.) + e(14.)) / 2, 2), ZC]]
PIECES = {}
for n, f, k, q in (("gare_hall", hall, "h", (-8.3, -9.2, 8.3, 7.4)), ("gare_ouest", ouest, "o", (-24., -6.5, -8., 6.5)), ("gare_est", est, "e", (8., -6.5, 24., 6.5)), ("gare_quais", quais, "q", (-38., 6.3, 29.2, 36.)), ("gare_verriere", verriere, "v", (-41., 7.2, 29.2, 34.))): PIECES[n] = dict(vieux="gare_basse", f=f, pied=q, butin=LQ[k], plus=dict(marge=3., **(dict(creuser=CREUSER, pose=POSE) if n == "gare_quais" else {})))
