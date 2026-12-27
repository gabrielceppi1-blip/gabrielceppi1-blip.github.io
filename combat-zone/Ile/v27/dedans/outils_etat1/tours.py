"""VERTIGE: the three towers of v27/lieux furnished for real (Arcades, Vollaire, Belvédère), and two more buildings drawn by the same hand: immeuble_zinc (5 storeys under a zinc roof with a loft) and immeuble_coin (corner house with its round turret and a café).
Each building = its shell + one piece of furniture per storey one visits (<name>_m0, _m2 …), all with the same origin: the game draws the furniture of a storey only when somebody is near."""
from base272 import *
import immeubles as im
im.mur = lambda B, *a, **k: _mur2(B, *a, **k); im.cloison = lambda B, *a, **k: cloison(B, *a, **k)
def _mur2(B, p0, p1, z0, z1, ep=.2, me=BE, mi=None, te=0, ti=0, trous=(), *a, **k):
    r = mur(B, p0, p1, z0, z1, ep, me, mi, te, ti, () if B.loin else trous, *a, **k); B.pres and retient(r, trous); return r
def vitre2(B, r, t, ferme, tc=CREME, nv=1, fond=OCRE, ep=.3, garde=0):
    """From the middle distance on a pane is one plain plate of the mean colour: no jump."""
    if B.pres: return _v(B, r, t, ferme, tc, nv, fond, ep, garde)
    a0, a1, b0, b1 = t; e = .02 if B.loin else -.1; B.face(r, [(a0, b0, e), (a1, b0, e), (a1, b1, e), (a0, b1, e)], PE, GRIS if ferme else VITRE)
_v = im.vitre; im.vitre = vitre2
S_ = lambda f, **o: (lambda p: f(Salle(p.B, p.L, p.x0, min(p.yc, p.yf), p.x1, max(p.yc, p.yf), p.z, p.h, 1, None, o.get("pl", BLANC)), int(abs(p.x0) * 3 + p.z)))
def appart(s, v):
    s.papier((AMANDE, PAILLE, ROSE, AZUR, SABLE)[v % 5]); s.fait(cuisine, 2.1, .64, 2.1, devant=.7, L=2.0, t=(BLANC, TURQ, AMANDE)[v % 3]); s.mur("d_frigo_b"); c = s.mur(("d_canape_a", "d_canape_b", "d_divan")[v % 3], devant=.6, coin=False, dit=False); m = s.mur(("d_commode_b", "d_buffet_a")[v % 2], coin=False, dit=False); s.sur(m, ("d_tele_b", "d_tele_a")[v % 2]); s.repas("d_table_f", "d_chaise_ecole", 2); s.mur(("d_etagere_a", "d_etagere_b")[v % 2], devant=.2, dit=False); plante_(s); s.tapis((0, 6, 9, 3, 12)[v % 5]); s.cadres("menu", TAB[v % 12], TAB[(v + 5) % 12], w=.7, h=.6); s.butin(2)
def chambre2(s, v): m_chambre(s, v % 3); s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4)
def studio2(s, v): s.papier((SABLE, LILAS, PAILLE)[v % 3]); s.mur("d_lit_gothique" if v % 2 else "d_divan", devant=.5); s.fait(cuisine, 1.7, .64, 2.1, devant=.6, dit=False, L=1.6, t=BLANC); s.fait(armoire, 1.2, .6, 2.0, devant=.5, dit=False, L=1.2, h=2.0); s.repas("d_table_f", "d_chaise_ecole", 2); s.mur("d_etagere_c", devant=.1, dit=False); plante_(s); s.tapis((5, 10, 14)[v % 3], a=90); tableaux(s, 2); s.butin(1)
def bain2(s, v): s.papier(BLANC, TI, 1.3, tb=(TURQ, AZUR, AMANDE)[v % 3]); s.fait(douche, 1.0, 1.0, .5, devant=.4, fenetre=True); s.fait(lavabo, 1.0, .5, .9, devant=.5); s.fait(wc, .42, .64, .8, devant=.4, fenetre=True); s.mur("d_lave_linge", devant=.4, dit=False); s.tapis(12, e=.45); s.butin(1)
@meuble_
def copieur(B, r): bx(B, r, (-.3, .3, -.28, .28, .02, .85), PE, BLANC); bx(B, r, (-.32, .32, -.3, .28, .85, 1.0), PE, GRIS); bx(B, r, (.05, .28, -.3, -.2, 1.0, 1.04), PE, NOIR); B.boite(r, -.24, .24, -.285, -.28, .12, .30, PE, "y", GRIS); B.boite(r, -.24, .24, -.285, -.28, .34, .52, PE, "y", GRIS); return .32, .3, 1., "copieur"
def poste(s, i, vrai=False):
    """A desk somebody works at: screen or portable, chair, papers."""
    c = s.place(1.4, .74, .75, None, None, 1.05, True)
    if c is None: return
    c, a, q = c; m = s.mur("d_bureau", c and [c], a, k=(.8, .8, 1.), devant=1.0, fenetre=True) if 0 else s.fait(bureau, 1.42, .72, .75, [c], a, devant=.95, fenetre=True, L=1.4, t=(GRIS, BLANC, SOMBRE)[i % 3])
    if m: g = math.radians(TOURNE[m[0]]); X, Y = (m[2][0] + m[2][2]) / 2, (m[2][1] + m[2][3]) / 2; s.libre_en("d_chaise_ecole", X + .72 * math.sin(g) - .1 * math.cos(g), Y - .72 * math.cos(g) - .1 * math.sin(g), TOURNE[m[0]] + 180, m=-.05); i % 3 == 0 and s.sur(m, "d_livres_a", .45, .1)
    return m
def bureaux2(s, v):
    s.papier((AZUR, SABLE, AMANDE, BLANC)[v % 4]); n = max(2, min(6, int((s.x1 - s.x0) * (s.y1 - s.y0) / 7.5))); [poste(s, i + v) for i in range(n)]; s.fait(armoire, 1.2, .6, 1.9, devant=.5, dit=False, L=1.2, h=1.9, t=GRIS); s.fait(copieur, .66, .62, 1.0, devant=.4, dit=False); s.mur("d_etagere_a", devant=.2, dit=False); s.mur("d_poubelle", devant=0., k=.6, dit=False); plante_(s, 2); s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4); s.tapis((17, 10, 12)[v % 3]); s.cadres("annonces", w=1.3, h=.7); tableaux(s, 2); s.butin(2)
def reunion2(s, v): s.papier(PAILLE if v % 2 else AMANDE); m = s.repas("d_table_e", "d_chaise_ecole", 3); s.sur(m, "d_portable"); s.repas("d_table_e", "d_chaise_ecole", 3) if (s.x1 - s.x0) > 5.5 else None; s.mur("d_tableau_noir", devant=.3, dit=False); s.mur("d_biblio_a", devant=.4, dit=False); s.fait(commode, 1.2, .46, .85, devant=.4, dit=False, L=1.2); plante_(s, 2); s.tapis(9 if v % 2 else 3, a=90); s.cadres("annonces", w=1.4, h=.7); s.cadres("ile", w=1.2, h=.6); s.butin(2)
def repos2(s, v): s.papier(PECHE if v % 2 else AZUR); s.fait(cuisine, 1.9, .64, 2.1, devant=.6, L=1.8, t=BLANC); s.mur("d_frigo_b"); s.mur("d_divan" if v % 2 else "d_canape_b", devant=.6, coin=False, dit=False); s.repas("d_table_f", "d_chaise_ecole", 2); plante_(s); s.mur("d_poubelle", devant=0., k=.7, dit=False); s.tapis(16); s.cadres("menu", TAB[v % 12], w=.7, h=.65); s.butin(1)
def archives2(s, v): [s.fait(biblio, 1.32, .36, 2.1, devant=.6, dit=False, L=1.3, h=2.1, n=6, t=GRIS) for _ in range(4)]; s.mur("d_rack", devant=.3, dit=False); [s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(5)]; s.fait(caisse, .95, .65, .6, devant=.2, dit=False, w=.9, d=.6, h=.6); s.mur("escabeau", devant=0., dit=False) if 0 else None; s.cadres("annonces", w=1., h=.6); s.butin(1)
def hotel2(s, v):
    s.papier((ROSE, AZUR, PAILLE, AMANDE, LILAS)[v % 5], PL if v % 2 else None, .9); s.mur("d_lit_gothique", devant=.55, coin=False); s.mur("d_chevet_b", devant=.05, dit=False); s.fait(armoire, 1.1, .6, 2.0, devant=.5, dit=False, L=1.1, h=2.0); m = s.fait(bureau, 1.12, .72, .75, devant=.7, fenetre=True, dit=False, L=1.1, t=BRUN); s.sur(m, "d_vase_b", .4); s.mur("d_valise", devant=0., dit=False) if v % 2 else plante_(s); s.tapis((4, 13, 1, 14, 7, 9)[v % 6]); s.cadres(TAB[v % 12], TAB[(v * 5 + 3) % 12], w=.8, h=.6); s.butin(1)
def suite2(s, v): hotel2(s, v); s.mur("d_canape_b" if v % 2 else "d_canape_a", devant=.6, coin=False, dit=False); s.mur("d_buffet_a", devant=.5, dit=False); m = s.mur("d_table_basse_b", devant=.4, dit=False) if 0 else None; s.butin(1)
def laverie2(s, v): s.papier(BLANC, TI, 1.2, tb=AZUR); [s.mur("d_lave_linge", "wne", devant=.7, dit=False) for _ in range(4)]; [s.fait(lave_linge, .68, .62, .9, "wne", devant=.7, dit=False, t=CREME) for _ in range(5)]; s.fait(banc, 2.0, .45, .5, devant=.5, dit=False, L=1.9, d=.4); s.fait(tablette, 1.7, .6, .9, devant=.5, dit=False); s.fait(distrib, .95, .8, 1.9, devant=.5, dit=False); plante_(s, 2); s.cadres("annonces", "tableau2", w=.9, h=.6); s.tapis(15); s.butin(2)
@meuble_
def tablette(B, r, L=1.6): w = L / 2; bx(B, r, (-w, w, -.28, .28, .82, .87), PL, 0, "xXyYzZ", "x"); [bx(B, r, (*sorted((s_ * w, s_ * (w - .05))), -.25, .25, 0, .82), PE, GRIS, "xXyY") for s_ in (-1, 1)]; bx(B, r, (-.6, -.15, -.18, .18, .87, 1.0), TI, AZUR); bx(B, r, (.1, .5, -.2, .1, .87, .97), TI, ROSE); return w, .28, .95, "table a linge"
def distrib(B, *a, **k): import gare; gare.distributeur(B, *a, **k)
def epicerie2(s, v): s.papier(PAILLE, PL, .9); s.fait(comptoir, 2.0, .7, 1.1, devant=1., L=1.9, t=VERT); [s.fait(rayon, 2.05, .42, 1.95, devant=.7, dit=False, L=2.) for _ in range(4)]; s.mur("d_frigo_a", dit=False); s.mur("d_rayon_a", dit=False); s.fait(cagettes, 1.3, .7, .8, devant=.5, dit=False); s.fait(cagettes, 1.3, .7, .8, devant=.5, dit=False); s.mur("d_tonneau", devant=0., dit=False); s.cadres("menu", w=.7, h=.7); s.tapis(8); s.butin(3)
@meuble_
def cagettes(B, r):
    q = B.loc(r.o)
    for i, (z, y) in enumerate(((.10, -.12), (.45, .10))): bx(B, r, (-.6, .6, y - .2, y + .22, z, z + .22), PL, 0, "xXyY", "x"); bx(B, r, (-.58, .58, y - .18, y + .2, z + .1, z + .14), PE, TERRE, "Z"); [B.tour(r.p(-.48 + j * .19, y + .02 * (j % 2) , z + .12), [(.08, 0), (.09, .08), (0, .16)], PE, 5, ((TOMATE, FRAIS, JAUNE), (ORANGE, AMANDE, ROUGE))[i][j // 2]) for j in range(6)]
    bx(B, r, (-.6, .6, -.1, .33, 0, .45), PL, 0, "xXyZ"); return .62, .33, .8, "cagettes"
def presse2(s, v): s.papier(AZUR); s.fait(comptoir, 2.0, .7, 1.1, devant=1., L=1.9, t=ROUGE); [s.fait(rayon, 1.75, .42, 1.8, devant=.7, dit=False, L=1.7, h=1.8, n=5) for _ in range(4)]; s.mur("d_rayon_c", dit=False); s.mur("d_tableau_noir", devant=.2, dit=False); plante_(s); s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4); s.cadres("film0", "film5", "ile", w=.8, h=1.); s.tapis(17); s.butin(2)
def restaurant2(s, v): s.papier(PECHE, PL, 1.0); s.fait(comptoir, 2.9, .7, 1.1, devant=1.1, L=2.8, t=BORDEAUX); s.mur("d_vitrine", devant=.4, dit=False); n = 4 if s.x1 - s.x0 > 7 else 3; [s.repas("d_table_f", "d_chaise_ecole", 2) for i in range(n)]; plante_(s, 3); s.mur("d_horloge", devant=.1, dit=False); s.tapis(1, a=90); s.tapis(1, s.x0 + 1.9, a=0) if 0 else None; s.cadres("menu", TAB[1], TAB[4], TAB[9], w=.8, h=.7); s.butin(3)
def accueil2(s, v): s.papier(SABLE, PL, 1.1); s.fait(comptoir, 1.9, .7, 1.1, "ew", devant=1.0, L=1.8, t=MARINE); s.mur("d_canape_b", "ew", devant=.7, dit=False); s.mur("d_console", devant=.3, dit=False); plante_(s, 2); s.fait(boites, 1.2, .3, 1.8, devant=.4, dit=False); s.tapis(0, a=0, e=.9); s.cadres("ile", TAB[v % 12], w=.95, h=.65); s.butin(1)
@meuble_
def boites(B, r): bx(B, r, (-.6, .6, -.05, .14, .7, 1.75), PE, GRIS); [B.boite(r, -.56 + i * .28, -.32 + i * .28, -.056, -.05, .76 + k * .24, .96 + k * .24, PE, "y", BLANC) for i in range(4) for k in range(4)]; return .6, .14, 1.75, "boites aux lettres"
def sport2(s, v): s.papier(BLANC, TI, 1.2, tb=TURQ); [s.fait(casiers, 1.3, .55, 1.85, devant=.6, dit=False, n=4, t=BLEU) for _ in range(2)]; [s.fait(banc, 1.9, .4, .5, devant=.5, dit=False, L=1.8, d=.36) for _ in range(2)]; s.fait(lavabo, 1., .5, .9, devant=.5, dit=False); s.fait(douche, 1.0, 1.0, .5, devant=.4, dit=False); s.fait(tapis_course, .85, 1.6, 1.2, devant=.5, dit=False); s.fait(tapis_course, .85, 1.6, 1.2, devant=.5, dit=False); plante_(s); s.butin(2)
@meuble_
def tapis_course(B, r): bx(B, r, (-.36, .36, -.78, .75, .05, .20), PE, NOIR); bx(B, r, (-.38, .38, .55, .66, .2, 1.1), PE, GRIS); bx(B, r, (-.3, .3, .48, .66, 1.1, 1.3), PE, NOIR); return .38, .78, .9, "tapis de course"
RE = {im.sejour: appart, im.chambre: chambre2, im.studio: studio2, im.bain: bain2, im.bureaux: bureaux2, im.reunion: reunion2, im.repos: repos2, im.archives: archives2, im.hotel: hotel2, im.suite: suite2, im.laverie: laverie2, im.epicerie: epicerie2, im.presse: presse2, im.restaurant: restaurant2, im.accueil: accueil2, im.sport: sport2, im.reserve: lambda s, v: m_reserve(s, v)}
def convertit(c): return dict(c, butin=[], **{q: {k: [(l[0], l[1], S_(RE.get(l[2], l[2])) if l[2] else None, *l[3:]) for l in L] for k, L in c[q].items()} for q in "SN"})
def couloir(B, c, z, h, xi, yi, c0, c1):
    """The corridor and the landing: runner, pictures, a console, shoes and boxes against the walls."""
    if c.get("sobre"): return
    s = Salle(B, c["butin"], -xi, c0, xi, c1, z, h, 5, None, None, murs="ns"); s.papier((SABLE, PAILLE, AZUR)[int(z) % 3], PL if c["style"] == "hotel" else None, 1.0); [garni(B, f"d_tapis_{k}", x, (c0 + c1) / 2, z + .006, 90, (.42, 1.25, .35), bute=False) for x, k in ((-xi * .5, 3), (xi * .5, 3))]; s.cadres(*[TAB[(int(z) + i * 5) % 12] for i in range(3)], w=.6, h=.5); s.cadres("ile", w=.8, h=.45)
im.COULOIR.append(couloir)
def leger(f):
    def g(B): LEGER[0] = True; im.FILE.clear(); f(B)
    return g
LG, vit, por = im.LG, im.vit, im.por
# ---------- the zinc roof and its loft ----------
def toit_zinc(B, X, Y, z, c0, c1):
    xl, zt, d = 3.6, z + 3.05, .85; p = 1.13; ZIc = "ind_zinc"
    B.boite(SOL, -X + d, xl, -Y + d, Y - d, zt, zt + .16, ZIc, "xXyYZ"); B.bloc(SOL, -X + d, xl, -Y + d, Y - d, zt - .05, zt + .16); B.pres and B.boite(SOL, -X + d, xl, -Y + d, Y - d, zt - .05, zt, EN, "z")
    xs = (-6.2, -3.2, -.2, 2.2)
    for s_ in (-1, 1):
        r = R((-X if s_ < 0 else xl, s_ * Y, z + p), (-s_, 0, 0), N3(V3(0, -s_ * d, zt + .16 - z - p))); W = xl + X; l = math.hypot(d, zt + .16 - z - p); q = [tuple(sorted(((v - .55 + X) if s_ < 0 else (xl - v - .55), (v + .55 + X) if s_ < 0 else (xl - v + .55)))) + (.05, 1.55) for v in (xs if s_ < 0 else (-6.2, -3.4, 2.4))]
        B.nappe(r, 0, W, 0, l, ZIc, 0, "plat", [] if B.loin else q, rangs=(0,), pas=2.); B.loin or B.nappe(r, 0, W, 0, l, EN, BLANC, "plat", q, rangs=(0,), pas=3., dz=-.12, envers=True); B.pres and [B.boite(r, u - .02, u + .02, 0, l, 0, .05, ZIc, "xXZ") for u in np.arange(.6, W, .6) if not any(a - .02 < u < b_ + .02 for a, b_, *_ in q)]
        A = sorted({0., W, *[v for c in q for v in c[:2]]}); [B.bute([r.p(a, 0 if not (dd := any(c[0] < (a + b_) / 2 < c[1] for c in q)) else 1.55), r.p(b_, 1.55 if dd else 0), r.p(b_, l), r.p(a, l)][::k]) for a, b_ in zip(A[:-1], A[1:]) for k in (1, -1)]
        for v in (xs if s_ < 0 else (-6.2, -3.4, 2.4)):    # upright dormers in the slope
            f = R((v, s_ * (Y - .03), 0), (-s_, 0, 0), (0, 0, 1)); t = (-.55, .55, z + p + .05, z + p + 1.5); habille(B, f, t, "f", dict(tc=BLANC, jambe=0, fleurs=1 if s_ < 0 else 0), .12); yi_ = lambda h_: s_ * (Y - d * (h_ - z - p) / (zt + .16 - z - p)); h1 = z + p + 1.52
            for g in (-1, 1): quad(B, [(v + g * .57, s_ * Y, z + p), (v + g * .57, s_ * Y, h1), (v + g * .57, yi_(h1), h1)], (g, 0, 0), ZIc, bute=True); B.loin or quad(B, [(v + g * .53, s_ * Y, z + p), (v + g * .53, s_ * Y, h1), (v + g * .53, yi_(h1), h1)], (-g, 0, 0), EN, BLANC)
            [quad(B, [(v - .68, s_ * (Y + .12), h1), (v + .68, s_ * (Y + .12), h1), (v + .68, yi_(h1) , h1 + .12), (v - .68, yi_(h1), h1 + .12)], (0, 0, n), ZIc) for n in (1, -1)]; B.bute([(v - .6, s_ * Y, h1), (v + .6, s_ * Y, h1), (v + .6, yi_(h1), h1 + .1), (v - .6, yi_(h1), h1 + .1)])
    r = R((-X, Y, z + p), (0, -1, 0), N3(V3(d, 0, zt + .16 - z - p))); B.nappe(r, 0, 2 * Y, 0, math.hypot(d, zt + .16 - z - p), ZIc, 0, "plat", rangs=(0,), pas=2.); B.loin or B.nappe(r, 0, 2 * Y, 0, math.hypot(d, zt + .16 - z - p), EN, BLANC, "plat", rangs=(0,), pas=3., dz=-.12, envers=True); [B.bute([r.p(0, 0), r.p(2 * Y, 0), r.p(2 * Y, l), r.p(0, l)][::k]) for k in (1, -1)]
    # the glazed wall towards the terrace
    w = mur(B, (xl, -Y + .02), (xl, Y - .02), z, zt, .2, PE, EN, SOMBRE, BLANC, () if B.loin else [(Y - 4.6, Y - 3.4, z, z + 2.3), (Y - 6.4, Y - 4.8, z + .5, z + 2.5), (Y + 1.6, Y + 2.8, z, z + 2.3), (Y + 3.1, Y + 5.0, z + .5, z + 2.5)]); T_ = [(Y - 4.6, Y - 3.4, z, z + 2.3), (Y - 6.4, Y - 4.8, z + .5, z + 2.5), (Y + 1.6, Y + 2.8, z, z + 2.3), (Y + 3.1, Y + 5.0, z + .5, z + 2.5)]; retient(w, T_); [habille(B, w, t, "q" if t[2] < z + .1 else "v", dict(tc=SOMBRE, vl=VITRE), .2) for t in T_]
    [(B.boite(SOL, x - .5, x + .5, y - .3, y + .3, zt + .1, zt + 1.0, BR, "xXyY"), B.boite(SOL, x - .57, x + .57, y - .37, y + .37, zt + 1.0, zt + 1.12, SE, "xXyYzZ"), B.bloc(SOL, x - .5, x + .5, y - .3, y + .3, zt, zt + 1.1)) for x, y in ((-6.4, 2.8), (-2.6, -4.2))]
    if not B.pres: return
    yi, xi = Y - .3, X - .3; B.dedans.append((-X, -Y, xl - .2, Y, z, zt)); [quad(B, [(a, c_, z + .015), (b_, c_, z + .015), (b_, d_, z + .015), (a, d_, z + .015)], (0, 0, 1), PL) for x0_, x1_, c_, d_ in ((-xi, xl - .2, -yi, c1 - .16), (-xi, -1.66, c1 - .16, yi), (1.66, xl - .2, c1 - .16, yi)) for a, b_ in ([(x0_ + (x1_ - x0_) * i / 4, x0_ + (x1_ - x0_) * (i + 1) / 4) for i in range(4)] if x1_ - x0_ > 6 else [(x0_, x1_)])]; [lampe(B, x, y, zt - .05, 1.2, 8) for x, y in ((-5.8, -3.6), (-1.4, -3.8), (1.8, -3.8), (-5.4, 2.6), (2.6 if 0 else -3.0, .2))]; L = CZ["butin"]
    s = Salle(B, L, -xi + .3, -yi + .55, xl - .2, c1 - .75, z, 1.6, 7, None, None, pris=[(-1.8, c1 - 1.6, 1.8, c1)]); s.mur("d_canape_b", "s", devant=.7, coin=False); s.mur("d_commode_a", "swn", dit=False); poste(s, 0); s.mur("d_malle", devant=.2, dit=False); s.fait(chevalet, .8, .7, 1.5, "swn", devant=.2, dit=False); s.mur("d_etagere_c", "swn", dit=False); [s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(3)]; plante_(s, 2); s.tapis(11, -5.6, -3.2, 0); s.tapis(16, 1.2, -3.4, 90); s.butin(3)
    s = Salle(B, L, -xi + .3, c1 - .6, -1.75, yi - .55, z, 1.6, 8, None, None, murs="wne"); s.mur("d_divan", "wn", devant=.4); s.mur("d_etagere_a", "we", dit=False); s.mur("d_table_d", "nw", dit=False); s.tapis(2); s.butin(1)
    t = Salle(B, L, xl + .05, -yi + .1, X - .3, yi - .1, z, 2.2, 9, None, None, murs="sne"); t.repas("d_table_f", "d_chaise_ecole", 2, "s"); [t.fait(plante, .44, .44, 1., "sne", devant=0.) for _ in range(4)]; t.fait(banc, 1.9, .4, .5, "n", devant=.3, dit=False, L=1.8, d=.36); t.butin(1)
@meuble_
def chevalet(B, r): [B.barre(r.p(u, -.2, 0), r.p(u * .3, .1, 1.7), (1, 0, 0), .04, .04, PO, 0, False) for u in (-.35, .35)]; B.barre(r.p(0, .32, 0), r.p(0, .1, 1.6), (1, 0, 0), .04, .04, PO, 0, False); f = R(r.p(0, -.12, .75), r.x, N3(r.z + r.y * .18)); B.boite(f, -.36, .36, 0, .56, 0, .03, PE, "xXyYZz", BLANC); image(B, f, "tableau7", -.34, .34, .02, .54, .034); return .38, .33, 1.4, "chevalet"
def toit_coin(B, X, Y, z, c0, c1):
    climatiseur(B, -4.6, -4.4, z); climatiseur(B, 5.6, 5.0, z, .9, .7); antenne(B, 3.4, 6.2, z, 4.); [(B.boite(SOL, x - .5, x + .5, y - .5, y + .5, z, z + 1.35, BR, "xXyY"), B.boite(SOL, x - .58, x + .58, y - .58, y + .58, z + 1.35, z + 1.5, SE, "xXyYzZ"), B.bloc(SOL, x - .5, x + .5, y - .5, y + .5, z, z + 1.5, "xXyYZ")) for x, y in ((4.6, -4.8), (-6.4, 3.8))]; caisse(B, 7.4, -6.2, z, 0, 1.1, .8, .8)
    # the round corner: a turret hung on the south-west angle
    c = (-X + .55, -Y + .55); R_ = 1.75; n = 12 if B.pres else 8 if B.moyen else 6; zb = 4.35; zh = z + 1.5; A = [math.radians(135 + 270 * i / n) for i in range(n + 1)]; P = [(c[0] + R_ * math.cos(a), c[1] + R_ * math.sin(a)) for a in A]
    for p, q in zip(P[:-1], P[1:]):
        r, l = repere(p, q); m = ((p[0] + q[0]) / 2 - c[0], (p[1] + q[1]) / 2 - c[1]); on = m[0] < .7 and m[1] < .7; B.nappe(r, 0, l, zb, zh, EN, SABLE, "plat", rangs=(zb, 8., 12., 16.), pas=3.); B.bute([r.p(0, zb), r.p(l, zb), r.p(l, zh), r.p(0, zh)])
        for k in range(1, 6):
            t = (l / 2 - .33, l / 2 + .33, im.zk(k) + .75, im.zk(k) + 2.45)
            if on and not B.loin: B.face(r, [(t[0], t[2], .012), (t[1], t[2], .012), (t[1], t[3], .012), (t[0], t[3], .012)], PE, BLANC); B.face(r, [(t[0] + .06, t[2] + .06, .018), (t[1] - .06, t[2] + .06, .018), (t[1] - .06, t[3] - .06, .018), (t[0] + .06, t[3] - .06, .018)], VE if 0 else PE, VITRE)
            elif on: B.face(r, [(t[0] + .04, t[2], .02), (t[1] - .04, t[2], .02), (t[1] - .04, t[3], .02), (t[0] + .04, t[3], .02)], PE, VITRE)
        [B.boite(r, 0, l, h_, h_ + .16, 0, .09, SE, "yYZ") for h_ in ([zb] + ([im.zk(k) - .1 for k in range(2, 6)] if B.pres else []) + [zh - .16])]
        quad(B, [(*c, zb - .9), (*p, zb), (*q, zb)], (m[0], m[1], -1.2), SE, bute=True)
        T3 = [(R_ + .15, zh), (R_ * .92, zh + .7), (R_ * .55, zh + 1.35), (.12, zh + 1.9)]
        for (r0, h0), (r1, h1) in zip(T3[:-1], T3[1:]): g0, g1 = math.atan2(p[1] - c[1], p[0] - c[0]), math.atan2(q[1] - c[1], q[0] - c[0]); w_ = lambda g, ra, h_: (c[0] + ra * math.cos(g), c[1] + ra * math.sin(g), h_); quad(B, [w_(g0, r0, h0), w_(g1, r0, h0), w_(g1, r1, h1), w_(g0, r1, h1)], (m[0], m[1], .8), "ind_zinc", bute=True)
    B.tour((*c, zh + 1.85), [(.12, 0), (.2, .15), (.05, .35), (.03, .8), (0, .82)], "ind_zinc", 6)
def cafe_(s, v): import gare; gare.cafe(s)
def galerie(s, v): s.papier(BLANC); [s.fait(presentoir, .62, .62, 1.2, devant=.5, dit=False) for _ in range(4)]; s.mur("d_buste", devant=.1, dit=False) if 0 else None; s.cadres(*TAB[:8], w=1.1, h=.8, z=1.3); s.mur("d_banc", devant=.5, dit=False); plante_(s, 2); s.fait(comptoir, 1.7, .7, 1.1, devant=.9, dit=False, L=1.6, t=GRIS); s.tapis(17); s.butin(2)
@meuble_
def presentoir(B, r): bx(B, r, (-.28, .28, -.28, .28, 0, .95), PE, BLANC); B.tour(r.p(0, 0, .95), [(.10, 0), (.16, .15), (.07, .3), (.1, .4), (0, .42)], PE, 7, (LAITON, TURQ, TOMATE)[int(abs(r.o[0]) * 3) % 3]); return .28, .28, 1.3, "presentoir"
CZ = dict(W=17.4, D=13.6, n=5, vis=(0, 2, 4), style="logis", mur=EN, te=BLANC, cadre=BLANC, volet=AZUR, rideau=OCRE, app=.95, lin=2.45, bal="fer", tb=NOIR, fer=SOMBRE, butin=[], sol={0: SE},
    baies=[(-7.2, 1.1, 0), (-4.6, 1.1, 1), (-1.5, 1.1, 0), (1.5, 1.1, 0), (4.6, 1.1, 1), (7.2, 1.1, 0)], dos=[(-6.9, 1.1), (-3.8, 1.1), (3.8, 1.1), (6.9, 1.1)], cotes=[(-4.0, 1.1), (4.4, 1.1)], porte_n=[-5.0], rdc=[vit(-8.0, -5.2), por(-4.1), vit(-3.3, -2.0), por(0, 2.0, 2.9), vit(2.0, 3.3), por(4.1), vit(5.2, 8.0)], balcons=[(-8.0, 8.0, (1, 3)), (-5.4, -3.8, (2, 4)), (3.8, 5.4, (2, 4))],
    S={0: [LG(-8.4, -2.0, S_(galerie), [-3.0]), LG(-2.0, 2.0, S_(accueil2), [(-1.2, 1.2)]), LG(2.0, 8.4, S_(bureaux2), [3.0])], 1: [LG(-8.4, -4.4, S_(chambre2), [-7.4]), LG(-4.4, .4, S_(appart), [-3.4], -2.6), LG(.4, 4.8, S_(appart), [1.4]), LG(4.8, 8.4, S_(chambre2), [5.8], -2.6)]},
    N={0: [LG(-8.4, -1.5, S_(lambda s, v: m_reserve(s, v)), [-3.4]), LG(1.5, 8.4, S_(archives2), [2.6])], 1: [LG(-8.4, -5.6, S_(bain2), [-7.4]), LG(-5.6, -1.5, S_(studio2), [-4.6]), LG(1.5, 5.6, S_(studio2), [2.6]), LG(5.6, 8.4, S_(bain2), [6.6])]},
    enseignes=[("GALERIE OCRE", -5.0, 5.6, SOMBRE, CREME, True), ("ZINC ET CIE", 0, 3.4, SOMBRE, CREME, False), ("AGENCE DU TOIT", 5.0, 5.6, BLEU, CREME, True)], toit=toit_zinc, haut=[], cable=None)
CC = dict(W=17.4, D=15., n=6, vis=(0, 1, 3, 5), style="logis", mur="ind_brique_claire", te=0, cadre=VERT, volet=VERT, rideau=CREME, app=.9, lin=2.4, bal="fer", tb=VERT, fer=VERT, butin=[], sol={0: SE},
    baies=[(-4.4, 1.2, 1), (-1.5, 1.2, 0), (1.5, 1.2, 0), (4.4, 1.2, 1), (7.2, 1.2, 1)], dos=[(-6.6, 1.2), (-3.6, 1.2), (3.6, 1.2), (6.6, 1.2)], cotes=[(-3.4, 1.2), (4.8, 1.2)], porte_n=[-5.0], rdc=[vit(-8.1, -5.6), por(-4.4), vit(-3.5, -2.2), por(0, 2.0, 2.9), vit(2.2, 3.5), por(4.4), vit(5.6, 8.1)], balcons=[(-5.6, -3.2, range(1, 6)), (3.2, 8.4, range(1, 6))],
    S={0: [LG(-8.4, -2.0, S_(cafe_), [-3.0]), LG(-2.0, 2.0, S_(accueil2), [(-1.2, 1.2)]), LG(2.0, 8.4, S_(epicerie2), [3.0])], 1: [LG(-8.4, -4.0, S_(chambre2), [-7.4]), LG(-4.0, .4, S_(appart), [-3.0], -3.6), LG(.4, 4.4, S_(appart), [1.4]), LG(4.4, 8.4, S_(chambre2), [5.4], -3.6)], 3: [LG(-8.4, -2.0, S_(bureaux2), [-7.4, -3.0]), LG(-2.0, 3.0, S_(reunion2), [-1.0], -3.6), LG(3.0, 8.4, S_(bureaux2), [4.0], -3.6)]},
    N={0: [LG(-8.4, -1.5, S_(lambda s, v: m_cuisine(s, 0)), [-3.4]), LG(1.5, 8.4, S_(lambda s, v: m_reserve(s, v)), [2.6])], 1: [LG(-8.4, -5.4, S_(bain2), [-7.2]), LG(-5.4, -1.5, S_(studio2), [-4.4]), LG(1.5, 5.4, S_(studio2), [2.6]), LG(5.4, 8.4, S_(bain2), [6.4])]},
    enseignes=[("CAFÉ DE L'ANGLE", -5.0, 5.6, VERT, CREME, True), ("LE COIN VERT", 0, 3.4, BRUN, CREME, False), ("ÉPICERIE ROSSIGNOL", 5.2, 5.8, ORANGE, CREME, True)], toit=toit_coin, haut=[(0., -4.4, 0), (-3.4, 5.2, 0), (6.4, 1.0, 0)], cable=None)
def decale(f, dx):
    """The whole building moved along x (its outside stair keeps inside the ground planned for it)."""
    def g(B):
        n = (len(B.lampes), len(B.dedans), len(base27.MEUB), len(base27.PORTES)); import base_d; base_d.DXV[0] = dx; nm = len(base_d.MARCHES); f(B); base_d.DXV[0] = 0.; base_d.MARCHES[:] = [(p[0] + dx, *p[1:]) for p in base_d.MARCHES]
        for s in base_d.K.SALLES:                      # the rooms move with their walls (before, all that was added afterwards stood 1.15 m aside)
            if s.B is not B: continue
            s.x0 += dx; s.x1 += dx; s.pris = [(q[0] + dx, q[1], q[2] + dx, q[3]) for q in s.pris]; s.noeuds = [(x + dx, y) for x, y in s.__dict__.get('noeuds', [])]; s.tap = [(q[0] + dx, q[1], q[2] + dx, q[3]) for q in s.__dict__.get('tap', [])]; s.vb = [[p[0] + dx, *p[1:]] for p in s.__dict__.get('vb', [])]
            for c in 'ns': s.cad[c] = [(a + dx, b_ + dx) for a, b_ in s.cad[c]]
            s.port = [(q[0], q[1] + dx if q[0] in 'ns' else q[1], *q[2:]) for q in s.port]; s.fen = [(q[0], q[1] + dx if q[0] in 'ns' else q[1], *q[2:]) for q in s.fen]
            s.poses = [(k, (m[0], m[1] + dx if m[0] in 'ns' else m[1], (m[2][0] + dx, m[2][1], m[2][2] + dx, m[2][3]), *m[3:]) if isinstance(m, tuple) and len(m) > 3 else m) for k, m in s.__dict__.get('poses', [])]
        for q in B.T.values(): [v.__setitem__((..., 0), v[..., 0] + dx) for v in q]
        mc = B.__dict__.get("mcol", []); B.col[:] = [[V3(p[0] + dx, p[1], p[2]) for p in t] for t in B.col]; mc[:] = [[V3(p[0] + dx, p[1], p[2]) for p in t] for t in mc]; B.lampes[:] = [(l[0] + dx, *l[1:]) for l in B.lampes]; B.dedans[:] = [(d[0] + dx, d[1], d[2] + dx, *d[3:]) for d in B.dedans]; [q.__setitem__(1, q[1] + dx) for q in B.garni]
        if B.pres: base27.MEUB[:] = [(m[0], m[1] + dx, *m[2:]) for m in base27.MEUB]; base27.PORTES[:] = [[p[0] + dx, *p[1:]] for p in base27.PORTES]; [q.__setitem__(0, round(q[0] + dx, 2)) for q in g.butin]
    return g
PIECES = {}
A2, B2, C2 = convertit(im.A), convertit(im.Bb), convertit(im.Cc)
for n, c, dx in (("immeuble_arcades", A2, 0), ("immeuble_vollaire", B2, 0), ("immeuble_belvedere", C2, 0), ("immeuble_zinc", CZ, -1.15), ("immeuble_coin", CC, -1.15)):
    f = leger((lambda c: lambda B: im.immeuble(B, c))(c))
    if dx: f = decale(f, dx); f.butin = c["butin"]
    zs = [im.zk(k) for k in c["vis"]]; niv = {k: (im.zk(k), im.zk(k + 1)) for k in c["vis"]}
    if n == "immeuble_zinc": niv[5] = (im.zk(5), 40.)
    plus = dict(etages=[[k, round(im.zk(k), 2)] for k in c["vis"]] + [["toit", round(im.zk(c["n"]), 2)]], marge=3.)
    if c.get("cable"): plus["tyrolienne"] = [c["cable"][0], c["cable"][1], round(im.zk(c["n"]) + 3.6, 2)]
    if n == "immeuble_belvedere": plus["eau"] = [-9.6, -5.2, -2.6, -1.2, round(im.zk(12) + 1.09, 2)]
    PIECES.update(morceaux(n, f, dict(vieux="immeuble", pied=(-c["W"] / 2 + dx, -c["D"] / 2 - 1.2, c["W"] / 2 + 2.4 + dx, c["D"] / 2), butin=c["butin"], plus=plus), niv))
ENS_T = {n: [p for p in PIECES if p == n or p.startswith(n + "_m")] for n in ("immeuble_arcades", "immeuble_vollaire", "immeuble_belvedere", "immeuble_zinc", "immeuble_coin")}
