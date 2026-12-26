"""The castle on its mound: walls one walks on, four towers (one of 20 m), hall, kitchen, chamber, chapel, light cells, gatehouse, breach. The five pieces share one origin: middle of the court, court at 0, the plain at -4.5."""
from base27 import *
X, Y, EP, XI, YI, ZC, BAS = 21., 18.5, 2.2, 18.8, 16.3, 5., -4.7; F0 = .06; NIVEAUX.update((0., .06, 5., 10., 15., 20., -3.9, -3.86))
DON, TNE, TSO, TSE = (-19.7, 17.2), (19.7, 17.2), (-19.7, -17.2), (19.7, -17.2); TT = (DON[0] + 5.97 * .5, DON[1] - 5.97 * math.sqrt(3) / 2)
P_ = lambda w, z, h, k="p": (w, z, z + h, k)
def courtine(B, p0, p1, bas, trous=(), rail=((0, 1),), bouts=""):
    """A length of the great wall with its walk and its parapet."""
    r, L = repere(p0, p1); mur(B, p0, p1, bas, ZC, EP, MO, MO, 0, 0, trous, bouts=bouts); [arc(B, r, q[0], q[1], q[3] - .4, q[3], EP, MO, jamb=q[2]) for q in trous]
    a, b_ = r.p(0, 0, 0), r.p(L, 0, -EP); x0, x1, y0, y1 = min(a[0], b_[0]), max(a[0], b_[0]), min(a[1], b_[1]), max(a[1], b_[1]); plancher(B, x0, x1, y0, y1, ZC, 0, SE, bords=""); creneaux(B, p0, p1, ZC, sail=.16); [rambarde(B, [r.p(L * f0, ZC, -EP + .08), r.p(L * f1, ZC, -EP + .08)]) for f0, f1 in rail]
    if B.pres: n = int(L / 3.1); [B.boite(r, u - .55, u + .55, bas + .2, bas + 5.2 + (.0 if bas < -3 else -1.7), 0, .0, MO, "") for u in []]; B.boite(r, 0, L, -.9 if bas > -3 else bas, -.25 if bas > -3 else bas + .9, 0, .14, MO, "xXYZ")
def spirale(B, c, g0, niv, cave=False, r1=1.5):
    """A spiral in the middle of a tower, two turns from one floor to the next (from the cellar: a turn and a half); one steps off at the angle where it began."""
    L = [(g0, niv[0])]; rp = []; s_ = g0; G = []
    for i, (a, b_) in enumerate(zip(niv[:-1], niv[1:])): w = 540 if cave and i == 0 else 720; rp.append((s_ + 16, s_ + w - 45)); L += [(s_ + w - 45, b_), (s_ + w, b_)]; s_ += w; G.append((b_, s_))
    colimacon(B, c, .2, r1, L, noyau=(niv[0], niv[-1] + 1.0), rampe=rp); [rond_garde(B, c, r1 + .12, z, g + (4 if i < len(G) - 1 else -2), g + 312) for i, (z, g) in enumerate(G)]
def tourelle(B, c, court, p5, dehors, g0, esc=True, cave=None, z1=9.6):
    """A corner tower: door to the court, doors to the walk of the walls, crown or pointed roof."""
    o = {court: [P_(1.15, F0, 2.3)], **{g: [P_(1.15, ZC, 2.25)] for g in p5}}; [o.setdefault(g, []).extend([P_(.5, 1.5, 1.3, "s"), P_(.6, 6.4, 1.4, "s")]) for g in dehors]
    if cave: o.setdefault(cave, []).append(P_(1.15, -3.86, 2.25))
    F = tour_murs(B, c, 3.5, .9, BAS, z1 - .2, ouv=o, bandes=(-.4, ZC - .25)); t = 1.55 if esc else 0; anneau(B, c, 2.64, F0, trou=t if cave else 0, m=SE, ep=.25)
    if cave: anneau(B, c, 2.64, -3.86, m=SE, ep=0)
    anneau(B, c, 2.64, ZC, trou=t, m=PL, ep=.22)
    if esc: anneau(B, c, 3.5, z1, trou=t, m=SE, mb=PL, ep=.22); couronne(B, c, 3.5, z1); spirale(B, c, g0, ([-3.86] if cave else []) + [F0, ZC, z1], bool(cave))
    else: anneau(B, c, 3.6, z1, m=PL, ep=.2); cone_toit(B, c, 3.5, z1 - .05, 6.4)
    B.dedans += [(c[0] - 2.4, c[1] - 2.4, c[0] + 2.4, c[1] + 2.4, -3.9 if cave else 0, z1 - .2)]; [lum(B, c[0] + 2.1 * math.cos(math.radians(g)), c[1] + 2.1 * math.sin(math.radians(g)), z, .8, 6.5) for z in ([-1.6] if cave else []) + [2.6, 7.4] for g in (g0 + 60, g0 + 240)]
    for z in ([-1.6] if cave else []) + [2.6, 7.4]:
        for g in (g0 + 60, g0 + 240): k = math.radians(round((g % 360) / 30) * 30); d = V3(math.cos(k), math.sin(k), 0); q = V3(*c, 0) + d * 2.58; B.pres and torche_seule(B, R(q, V3(d[1], -d[0], 0) * -1 * -1, (0, 0, 1), -d), z)
    return F
def torche_seule(B, r, z): B.tube([r.p(0, z - .6, .06), r.p(0, z - .13, .20)], [.028, .045], PO, 6); B.boite(r, -.05, .05, z - .47, z - .35, 0, .14, FE, "xXyYZ"); B.tour(r.p(0, z - .13, .20), [(.055, 0), (.07, .06), (.05, .16), (0, .30)], LA_, 6)
# ---------------------------------------------------------------- south: gatehouse, two towers, stables
def sud(B):
    B.sol_ext = -1.; courtine(B, (-16.25, -Y), (-5.2, -Y), -1.6, rail=((0, 1),)); courtine(B, (5.2, -Y), (16.25, -Y), -1.6, rail=((0, .690), (.822, 1)))
    marches(B, (6.4, -15.53, 0), (1, 0), 6.4, ZC, 1.5, z0=-.1, gardes=(1, 0)); B.boite(SOL, 12.8, 14.25, -YI, -14.78, 0, ZC, MO, "xXyY"); B.bloc(SOL, 12.8, 14.25, -YI, -14.78, 0, ZC, "xXyY"); plancher(B, 12.8, 14.25, -YI, -14.78, ZC, 0, SE, bords=""); rambarde(B, [(12.8, -14.84, ZC), (14.2, -14.84, ZC), (14.2, -YI, ZC)])
    tourelle(B, TSO, 60, (0, 90), (180, 240, 270), 40); tourelle(B, TSE, 120, (90, 180), (270, 330, 0), 0, esc=False, z1=8.9)
    # ---- the gatehouse
    G = quatre(B, -5.2, 5.2, -20.7, -15.3, -1.6, 8.15, dict(s=[(-1.8, 1.8, 0, 4.25), (-3.1, -2.2, 5.95, 7.35), (-.75, .15, 5.95, 7.35)], n=[(-1.8, 1.8, 0, 4.25), (2.65, 3.8, F0, 2.4), (-3.8, -2.65, F0, 2.4), (-2.9, -1.9, 5.95, 7.35), (1.9, 2.9, 5.95, 7.35)], e=[(-17.78, -16.62, ZC, 7.2)], w=[(-17.78, -16.62, ZC, 7.2)]), ep=.9, me=MO, mi=EN, ti=CREME, fen=None)
    for k, (r, T) in G.items():
        for q in T: arc(B, r, q[0], q[1], q[3] - (1.3 if q[1] - q[0] > 2 else .4), q[3], .9, MO, jamb=q[2] if q[3] - q[2] > 1.8 else None, n=8 if q[1] - q[0] > 2 else 5, l=.42 if q[1] - q[0] > 2 else .24, rel=.09)
        [(B.loin or B.fenetre(r.a(0, 0, -.5), *q, 2, 3, t=SOMBRE, prof=0, casse=0, entr=-1, appui=None), B.bloc(r, *q, -.52, -.46, "zZ")) for q in T if q[3] - q[2] < 1.8]
        L = 10.4 if k in "sn" else 5.4; r2 = r; B.pres and [B.boite(r2, *u, zz, zz + .42, 0, .06, PI, "xXyYZ") for i, zz in enumerate(np.arange(-.6, 8., .5)) for u in ((-.06, .42 + .2 * (i % 2)), (L - .42 - .2 * (i % 2), L + .06))]
    for s_ in (1, -1):
        p = [(2.2 * s_, -19.8), (2.2 * s_, -16.2)][::s_]; a = (2.45, 3.6) if s_ > 0 else (0., 1.15); a = (2.35, 3.5) if s_ > 0 else (.1, 1.25); r = mur(B, *p, -.1, 4.65, .4, EN, MO, CREME, 0, [(*a, F0, 2.35)]); arc(B, r, *a, 1.95, 2.35, .4, EN, CREME, front=False, l=.22, jamb=None)
        x = 1.72 * s_; B.boite(SOL, *sorted((x, x - .1 * s_)), -19.75, -17.95, .03, 3.5, PL, "xXyYZ"); B.bloc(SOL, *sorted((x, x - .1 * s_)), -19.75, -17.95, 0, 3.5, "xXyYZ"); B.pres and [B.boite(SOL, *sorted((x - .1 * s_, x - .125 * s_)), -19.75, -17.95, z, z + .09, FE, "xXyYZ") for z in (.5, 1.7, 2.9)]
        plancher(B, *sorted((2.2 * s_, 4.3 * s_)), -19.8, -16.2, F0, 0, SE, bords=""); c = 3.25 * s_; B.dedans.append((min(2.2 * s_, 4.3 * s_), -19.8, max(2.2 * s_, 4.3 * s_), -16.2, 0, 4.6)); lanterne(B, c, -18.2, 2.75, 4.6)
        ratelier(B, c, -19.62, F0, 180, 1.6, 5) if s_ > 0 else (tonneau(B, -2.62, -19.4, F0), tonneau(B, -3.3, -19.44, F0), coffre_bois(B, -3.98, -18.6, F0, -90 + 180))
    plancher(B, -1.8, 1.8, -20.72, -15.28, .02, 0, SE, bords=""); lum(B, 0, -18, 3.7, .9, 7); B.pres and grille(B, R((0, -19.95, 0), (1, 0, 0), (0, 0, 1)), -1.8, 1.8, 3.35, 4.6, 0, .3, bute=False, trav=(.25, .75)); B.pres and [B.tour((u, -19.95, 3.35), [(0, -.14), (.03, 0)], FE, 4) for u in np.linspace(-1.8, 1.8, 13)]
    plancher(B, -4.3, 4.3, -19.8, -16.2, ZC, .35, PL, mb=PL, bords=""); plancher(B, -5.2, 5.2, -20.7, -15.3, 8.4, .25, SE, mb=PL, trous=[(.6, 3.0, -19.8, -18.72)]); marches(B, (3.4, -19.26, ZC), (-1, 0), 2.8, 3.4, 1.05, PL, PO, plein=False, gardes=(0, 1))
    rambarde(B, [(.65, -18.68, 8.4), (3.04, -18.68, 8.4), (3.04, -19.8, 8.4)]); C4 = [(-5.2, -20.7), (5.2, -20.7), (5.2, -15.3), (-5.2, -15.3)]; [creneaux(B, C4[i], C4[(i + 1) % 4], 8.4, ep=.4, sail=.18, me=1.0, cr=.72) for i in range(4)]
    B.dedans.append((-4.3, -19.8, 4.3, -16.2, 4.9, 8.2)); [lanterne(B, x, -17.6, 7.2, 8.15) for x in (-2.4, 2.2)]; f = R((0, -20.7, 0), (1, 0, 0), (0, 0, 1)); banniere(B, f, -3.3, 1.6, 4.4, 1.0, ROUGE, CREME, 1, .08); banniere(B, f, 3.3, 1.6, 4.4, 1.0, ROUGE, CREME, 1, .08)
    if not B.loin:                                       # the windlass of the portcullis, table, bed of the guard
        r = sols(-1.2, -19.5, ZC, 0); [B.boite(r, *q, 0, 1.15, PO, "xXyYZ") for q in ((-.8, -.66, -.2, .2), (.66, .8, -.2, .2))]; B.tube([r.p(-.66, 0, .85), r.p(.66, 0, .85)], .13, PL, 8); B.pres and [B.barre(r.p(.86, -.45 * c, .85 - .45 * s), r.p(.86, .45 * c, .85 + .45 * s), r.x, .05, .05, PO) for c, s in ((1, 0), (0, 1))]; B.bloc(r, -.8, .95, -.28, .28, 0, 1.1, "xXyYZ"); note(B, "treuil", -1.2, -19.5, ZC, 0, .85, .28)
        lit_bois(B, -3.6, -18.78, ZC, 180, BLEU); grande_table(B, .1, -16.66, ZC, 0, 1.7, .8); chaise(B, .1, -17.4, ZC, 180); coffre_bois(B, -3.9, -16.5 + .0, ZC, 0) if 0 else None
    # ---- rooms of the round tower
    x, y, a = contre(TSE, 2.6, 30, 1.02); lit_bois(B, x, y, ZC, a, VERT); x, y, a = contre(TSE, 2.6, 300, .27); coffre_bois(B, x, y, ZC, a); x, y, a = contre(TSE, 2.6, 240, .31); garni(B, "d_buffet_a", x, y, ZC, a); x, y, a = contre(TSE, 2.6, 0, .32); [tonneau(B, *contre(TSE, 2.6, g, .31)[:2], F0) for g in (0, 30, 60)]; [caisse(B, *contre(TSE, 2.6, g, .4)[:2], F0, g - 90, .9, .7, .7) for g in (210, 240)]
    # ---- the stables under their lean-to
    x0, x1, y0, y1 = -15., -6.4, -YI, -12.2; h = lambda y: 4.35 + (y - y0) / (y1 - y0) * -1.45; quad(B, [(x0 - .3, y0, h(y0)), (x1 + .3, y0, h(y0)), (x1 + .3, y1 - .0 + .4, h(y1 + .4)), (x0 - .3, y1 + .4, h(y1 + .4))], (0, 0, 1), AR, bute=True); quad(B, [(x0 - .3, y0, h(y0) - .14), (x1 + .3, y0, h(y0) - .14), (x1 + .3, y1 + .4, h(y1 + .4) - .14), (x0 - .3, y1 + .4, h(y1 + .4) - .14)], (0, 0, -1), PL, bute=True); B.loin or B.boite(SOL, x0 - .3, x1 + .3, y1 + .36, y1 + .42, h(y1 + .4) - .16, h(y1 + .4) + .02, PO, "xXyYz")
    for x in np.linspace(x0, x1, 4): B.loin or [B.barre((x, y1, 0), (x, y1, h(y1) - .14), (1, 0, 0), .18, .18, PO, 0, False), B.barre((x, y1, h(y1) - .24), (x, y0, h(y0) - .24), (0, 0, 1), .14, .18, PO, 0, False)]; B.bloc(SOL, x - .09, x + .09, y1 - .09, y1 + .09, 0, 2.8, "xXyY")
    for x in np.linspace(x0, x1, 4)[1:3]: B.loin or B.boite(SOL, x - .05, x + .05, y0, y1 - 1.3, .12, 1.35, PL, "xXyYzZ"); B.bloc(SOL, x - .05, x + .05, y0, y1 - 1.3, 0, 1.35, "xXyYZ")
    B.dedans.append((x0, y0, x1, y1, 0, 2.8)); lanterne(B, -10.7, -13.4, 2.45, 3.2); [foin(B, x, -15.95, 0, 0, n) for x, n in ((-14.3, 2), (-13.2, 1), (-7.2, 3), (-8.3, 2))]; tonneau(B, -11.6, -15.95); tonneau(B, -9.8, -15.95); B.loin or (B.boite(SOL, -11.2, -10.2, -16.28, -15.7, 0, .55, PL, "xXyYZ"), B.bloc(SOL, -11.2, -10.2, -16.28, -15.7, 0, .55, "xXyYZ"))
# ---------------------------------------------------------------- east: wall with its breach, north-east tower
def est(B):
    B.sol_ext = -4.5; b0, b1 = -8.2, -2.4; courtine(B, (X, -13.75), (X, b0), BAS, bouts="X"); courtine(B, (X, b1), (X, 13.75), BAS, bouts="x", rail=((0, (7.42 - b1) / (13.75 - b1)), ((8.78 - b1) / (13.75 - b1), 1)))
    q = random.Random(5)
    for s_, y in ((1, b0), (-1, b1)):                     # the broken ends
        for i, (h, w) in enumerate(((4.1, .5), (3.0, .45), (1.7, .4), (.7, .45))):
            a, c = sorted((y, y + s_ * w)); [(B.boite(SOL, x0, x1, a, c, BAS, h + e, MO, "xXyYZ"), B.bloc(SOL, x0, x1, a, c, BAS, h + e, "xXyYZ")) for x0, x1, e in ((XI, 19.7, q.uniform(-.5, .3)), (19.7, 20.4, q.uniform(-.2, .5)), (20.4, X, q.uniform(-.6, .1)))]; y += s_ * w
    B.boite(SOL, XI, X, b0 + 1.8, b1 - 1.8, -.6, .06, MO, "xXZ"); B.bloc(SOL, XI, X, b0 + 1.8, b1 - 1.8, -.6, .06, "xXyYZ"); tas(B, 19.6, -6.0, 1.3, .42, MO, 0, .02); tas(B, 20.8, -4.5, 1.2, .36, MO, 0, 0.); eboulis(B, 23., -5.3, lambda u, v: -.28 * max(0, u - 21.6), (1.8, 3.0), 18, .75, 3); eboulis(B, 17.7, -3.0, 0, (.7, .8), 6, .7, 2); eboulis(B, 17.9, -7.9, 0, (.6, .7), 6, .8, 9)
    plancher(B, 19.1, 20.5, b0 - .5, b1 + .5, ZC + .07, .07, PL, bords="xXyY"); [B.loin or B.barre((x, b0 - .4, ZC - .1), (x, b1 + .4, ZC - .1), (0, 0, 1), .16, .2, PO, 0, True) for x in (19.3, 20.3)]; [rambarde(B, [(x, b0 - .1, ZC + .07), (x, b1 + .1, ZC + .07)]) for x in (19.14, 20.46)]
    marches(B, (18.05, 1.0, 0), (0, 1), 6.4, ZC, 1.5, z0=-.1, gardes=(1, 0)); B.boite(SOL, 17.3, XI, 7.4, 8.8, 0, ZC, MO, "xXyY"); B.bloc(SOL, 17.3, XI, 7.4, 8.8, 0, ZC, "xXyY"); plancher(B, 17.3, XI, 7.4, 8.8, ZC, 0, SE, bords=""); rambarde(B, [(17.36, 7.4, ZC), (17.36, 8.74, ZC), (XI, 8.74, ZC)])
    tourelle(B, TNE, 240, (180, 270), (0, 60, 90), 210, cave=210)
    [tonneau(B, 18.4, y, 0) for y in (-1.6, -.9)]; caisse(B, 18.25, .2, 0, 90, 1., .75, .7); foin(B, 18.45, -10.4, 0, 90, 2); caisse(B, 18.3, -11.8, 0, 90, 1.1, .8, .8)
# ---------------------------------------------------------------- north: hall, kitchen, chamber, cells
HX0, HX1, KX1, HY = -9., 6.4, 15.4, 7.2
def logis(B):
    B.sol_ext = -4.5; e = .6; W = lambda a, b_, z, h: (a, b_, z, z + h); courtine(B, (16.25, Y), (-15.35, Y), BAS, trous=[W(16.25 - 15.7, 16.25 - 14.4, -3.9, 2.2)], rail=((0, .85 / 31.6), (25.25 / 31.6, 1)))
    he, hf = 7.6, 11.8; ox = HX0
    # ---- walls
    haut = [q for x in (-7.2, -4.9, 1.6, 3.9) for q in [W(x - ox, x + 1.1 - ox, 2.1, 3.6)]]; S_ = haut + [W(-1.95 - ox, -.05 - ox, F0, 2.9), W(9. - ox, 10.2 - ox, F0, 2.35), W(11.7 - ox, 12.9 - ox, 1.2, 1.5), W(8.3 - ox, 9.4 - ox, 5.9, 1.4), W(12.2 - ox, 13.3 - ox, 5.9, 1.4)]
    E_ = [W(1.2, 2.4, 1.2, 1.5), W(2.6, 3.7, 5.9, 1.4)]; W_ = [W(16.3 - 13.2, 16.3 - 12.0, F0, 2.35), W(16.3 - 10.8, 16.3 - 9.6, 5.9, 1.4)]
    M_ = [("s", (HX0, HY), (KX1, HY), 0., S_), ("e", (KX1, HY), (KX1, YI), 0., E_), ("w", (HX0, YI), (HX0, HY), 0., W_), ("n", (KX1, YI), (HX0, YI), ZC, [W(KX1 - 13.8, KX1 - 12.6, ZC, 2.2), W(KX1 + 3.4, KX1 + 4.6, ZC, 2.2), W(KX1 - 9.4, KX1 - 8.4, 5.9, 1.3), W(KX1 - .4, KX1 + .7, 5.9, 1.3)])]
    for k, p, q, z, T in M_:
        r = mur(B, p, q, -.6 if k != "n" else ZC, he, e if k != "n" else .4, MO, EN, 0, CREME, T); ep = e if k != "n" else .4
        for t in T:
            if t[3] - t[2] > 1.8 and t[2] in (F0, ZC): arc(B, r, t[0], t[1], t[3] - (.75 if t[1] - t[0] > 1.5 else .4), t[3], ep, MO, jamb=t[2], n=8 if t[1] - t[0] > 1.5 else 6)
            else: arc(B, r, t[0], t[1], t[3] - .4, t[3], ep, MO, jamb=t[2], l=.2); B.loin or B.fenetre(r.a(0, 0, -.3), *t, 2, 3 if t[3] - t[2] < 2 else 6, t=SOMBRE, prof=0, casse=.03, entr=-1, appui=None, ep=.05); B.bloc(r, *t, -.32, -.28, "zZ"); B.pres and B.boite(r, t[0] - .25, t[1] + .25, t[2] - .14, t[2], -.05, .10, SE, "xXyYZ")
        L = math.dist(p, q); B.pres and k != "n" and [B.boite(r, *u, zz, zz + .42, 0, .05, PI, "xXyYZ") for i, zz in enumerate(np.arange(.0, he - .2, .5)) for u in ((-.05, .36 + .18 * (i % 2)), (L - .36 - .18 * (i % 2), L + .05))]
    pignon(B, (KX1, HY), (KX1, YI), he, hf - he, e, MO, EN); pignon(B, (HX0, YI), (HX0, HY), he, hf - he, e, MO, EN); toit2(B, HX0, KX1, HY, YI, he, hf, deb=.22)
    r = mur(B, (HX1 + e, HY + e), (HX1 + e, YI), 0, he, e, EN, EN, CREME, CREME, [W(2.2, 3.5, F0, 2.4), W(6.8, 7.9, ZC, 2.2)]); [arc(B, r, *t[:2], t[3] - .4, t[3], e, EN, CREME, jamb=t[2]) for t in ((2.2, 3.5, F0, F0 + 2.4), (6.8, 7.9, ZC, ZC + 2.2))]; pignon(B, (HX1 + e, HY), (HX1 + e, YI), he, hf - he - .15, e, EN, EN)
    for x, yb in ((-1., YI - .1), (KX1 + .0, 11.75)):      # chimneys
        B.boite(SOL, x - .55, x + .55, yb - .9, yb - .1, he, hf + 1.3, MO, "xXyY"); B.boite(SOL, x - .65, x + .65, yb - 1., yb, hf + 1.3, hf + 1.5, SE, "xXyYzZ"); B.bloc(SOL, x - .55, x + .55, yb - .9, yb - .1, he, hf + 1.5, "xXyYZ")
    # ---- floors, stairs
    x0, x1, y0 = HX0 + e, HX1, HY + e; plancher(B, x0, x1, y0, YI, F0, 0, SE, bords=""); plancher(B, x1 + e, KX1 - e, y0, YI, F0, .08, TU if 0 else SE, 0, trous=[(8.1, 12.0, 14.95, YI)], bords=""); marches(B, (13.7, 15.62, -3.9), (-1, 0), 5.6, 3.96, 1.35, SE, PI, z0=-3.9); rambarde(B, [(8.15, 14.9, F0), (12.05, 14.9, F0), (12.05, YI, F0)])
    plancher(B, x0, x1, 14.2, YI, ZC, .22, PL, mb=PL, bords="y"); rambarde(B, [(x0 + 1.26, 14.26, ZC), (x1, 14.26, ZC)]); marches(B, (x0 + .62, 8.45, F0), (0, 1), 5.75, ZC - F0, 1.2, PL, PO, plein=False, gardes=(0, 1)); B.loin or [B.barre((x, YI, 3.3), (x, 14.35, ZC - .3), (1, 0, 0), .16, .16, PO, 0, False) for x in (-6.2, -3.6, 1.6, 4.4)]; B.loin or B.barre((x0, 14.3, ZC - .32), (x1, 14.3, ZC - .32), (0, 0, 1), .16, .2, PO, 0, False)
    plancher(B, x1 + e, KX1 - e, y0, YI, ZC, .28, PL, mb=PL, bords=""); B.pres and [B.barre((x1 + e, y, ZC - .38), (KX1 - e, y, ZC - .38), (0, 0, 1), .18, .22, PO, 0, False) for y in np.linspace(y0 + .9, YI - .9, 5)]
    [fermes(B, x, (HY + YI) / 2, (YI - HY) / 2 - .5, he, hf - .25) for x in (-6.2, -3.1, .0, 3.1, 9.6, 12.2)]
    B.dedans += [(x0, y0, x1, YI, 0, 9.5), (x1 + e, y0, KX1 - e, YI, 0, 9.5)]
    # ---- the hall
    cheminee(B, -1., YI - .48, F0, 0, 2.8, .95, 4.55); [lustre(B, x, 11., 4.3, 9., .85, 1.9, 11.) for x in (-4., 3.)]; [lanterne(B, x, 15.2, 6.7, 8., .9) for x in (-3.4, 2.4)]; lum(B, -1, 9.5, 3.4, 1.1, 9); [lum(B, x, 12., 8.2, 1.2, 9) for x in (-5., 2.5)]
    for x in (-5.5, 2.95): grande_table(B, x, y0 + .45, F0, 180, 4.2, .85); banc(B, x, y0 + 1.12, F0, 0, 3.8)
    garni(B, "d_tapis_3", -1., 11.6, F0 + .005, 0, (1.1, 1.2, .3), bute=False); garni(B, "d_buffet_b", x1 - .34, 8.95, F0, -90); trone(B, x1 - .39, 13., F0 + .15, -90); B.loin or B.boite(SOL, x1 - 1.3, x1, 12.2, 13.8, F0, F0 + .15, PL, "xyYZ"); B.bloc(SOL, x1 - 1.3, x1, 12.2, 13.8, F0, F0 + .15, "xyYZ"); ratelier(B, 3.9, YI - .16, F0, 0, 2.4, 7); tonneau(B, 1.6, YI - .36, F0); coffre_bois(B, -4.4, YI - .3, F0, 0)
    f = R((x1, 0, 0), (0, -1, 0), (0, 0, 1)); banniere(B, f, -13., 1.9, 4.6, 1.2, BLEU, JAUNE, 1); banniere(B, f, -10.9, 5.0, 7.4, 1.0, ROUGE, CREME, 0); f = R((0, y0, 0), (-1, 0, 0), (0, 0, 1)); [banniere(B, f, -x, 3.4, 6.2, 1.1, t, CREME, m) for x, t, m in ((-2.95, ROUGE, 0), (.95, BLEU, 2))]; f = R((x0, 0, 0), (0, 1, 0), (0, 0, 1)); [ecu(B, f, y, 6.4, .8, t) for y, t in ((8.9, ROUGE), (12., BLEU))]
    f = R((0, YI, 0), (-1, 0, 0), (0, 0, 1)); [ecu(B, f, -x, 3.5, .8, t) for x, t in ((-4.4, BLEU), (1.7, ROUGE))]
    # ---- the kitchen
    k0, k1 = x1 + e, KX1 - e; cheminee(B, k1 - .48, 12.2, F0, -90, 2.3, .95, 4.4); grande_table(B, k0 + .44, 12.8, F0, 90, 2.3, .85); garni(B, "d_cuisine_vaisselier", 14.1, y0 + .34, F0, 180); grande_table(B, 12.0, y0 + .4, F0, 180, 2.0, .75); tonneau(B, k1 - .36, 14.2, F0); tonneau(B, k1 - .36, 14.9, F0); banc(B, k0 + .2, 8.75, F0, 90, 1.5); sacs(B, 14.2, 15.9, F0, 0, 1, 1, 3, pal=False); [lanterne(B, *p, 3.1, ZC - .28, 1.5, 9.) for p in ((9., 11.), (12.4, 9.6), (10.5, 14.2))]
    B.pres and [B.tour((k0 + .06 + .03, y, 2.6), [(0, -.18), (.13, -.12), (.14, .02), (.12, .02), (0, -.02)], ON, 7, TU and 0) for y in ()]
    # ---- the chamber
    garni(B, "d_lit_gothique", k0 + 1.06, 11.2, ZC, 90, 1.05); garni(B, "d_armoire_a", 10.9, y0 + .46, ZC, 180); garni(B, "d_commode_b", k0 + .34, 13.2, ZC, 90); garni(B, "d_bureau_bois", k1 - dim("d_bureau_bois")[4] - .03, 13.4, ZC, -90); garni(B, "d_chaise_a", k1 - 1.15, 13.4, ZC, 90); garni(B, "d_biblio_a", k1 - .32, 8.75, ZC, -90); coffre_bois(B, 14.0, YI - .75, ZC, 0) if 0 else None; garni(B, "d_tapis_7", 10.8, 11.4, ZC + .005, 90, (1, 1, .3), bute=False); coffre_bois(B, 10.2, YI - .69, ZC, 0); garni(B, "d_fauteuil_a", k0 + .5, 8.4, ZC, 90); [lanterne(B, x, 12., 7.3, 9.5, 1.9, 9.5) for x in (9.2, 12.8)]
    # ---- the cells below
    zb, zh = -3.9, -.42; T4 = (17.35, 18.2, 14.85, YI); mur(B, (4.1, YI), (4.1, 4.), zb - .3, zh, .3, MO, PI); mur(B, (4.1, 4.), (18.5, 4.), zb - .3, zh, .3, MO, PI); mur(B, (18.5, 4.), (18.5, 13.95), zb - .3, zh, .3, MO, PI); PU = [(5.45, 6.65), (8.95, 10.15), (12.45, 13.65), (15.95, 17.15)]
    plancher(B, 4.4, 18.2, 4.3, YI, zb, 0, SE, trous=[T4], bords=""); plancher(B, 4.4, 18.2, 4.3, YI, -.02, .40, PI, mb=PI, trous=[T4, (8.1, 12.0, 14.95, YI)] + [(*p, 5.0, 6.2) for p in PU], bords="")
    for x in (7.8, 11.3, 14.8): mur(B, (x + .1, 4.3), (x + .1, 7.6), zb, zh, .2, PI, PI)
    f = R((0, 7.65, 0), (1, 0, 0), (0, 0, 1)); fronts = [(4.4, 7.7), (7.9, 11.2), (11.4, 14.7), (14.9, 18.2)]
    for i, (a, c) in enumerate(fronts):
        d = a + .25; o = d + 1.2; grille(B, f, o, c + .2, zb, zh); grille(B, f, a - .2 if i else a, d, zb, zh); grille(B, f, d, o, zb + 2.15, zh, bute=False, trav=(.05,)); g = R((d, 7.6, 0), (.12, -.99, 0), (0, 0, 1)); grille(B, g, 0, 1.15, zb + .04, zb + 2.1, trav=(.02, 1., 2.0)); B.dedans.append((a, 4.3, c, 7.6, zb, zh)); lum(B, (a + c) / 2, 5.6, -1.0, 1.15, 6)
        if i % 2 == 0: lit_bois(B, c - .5, 5.35, zb, 180, GRIS, 1.95, .85); note(B, "seau", 0, 0, 0, 0, 0, 0) if 0 else None
        else: banc(B, c - .24, 5.6, zb, -90, 1.9, .42); foin(B, (a + c) / 2 - .6, 4.62, zb)
        B.pres and PORTES.append([round((d + o) / 2, 2), 7.65, zb, 1.2, 2.15])
    r = mur(B, (4.4, 10.5), (13.7, 10.5), zb, zh, .2, PI, PI, 0, 0, [W(1.2, 2.5, zb, 2.2), W(6.2, 7.4, zb, 2.2)]); [arc(B, r, *t, zb + 1.8, zb + 2.2, .2, PI, l=.2) for t in ((1.2, 2.5), (6.2, 7.4))]; r = mur(B, (9.6, 10.7), (9.6, 14.94), zb, zh, .2, PI, PI, 0, 0, [W(.5, 1.7, zb, 2.2)]); arc(B, r, .5, 1.7, zb + 1.8, zb + 2.2, .2, PI, l=.2); r = mur(B, (13.7, 10.5), (13.7, 14.94), zb, zh, .2, PI, PI, 0, 0, [W(1.9, 3.1, zb, 2.2)]); arc(B, r, 1.9, 3.1, zb + 1.8, zb + 2.2, .2, PI, l=.2)
    B.dedans += [(4.4, 7.7, 18.2, YI, zb, zh)]; [tonneau(B, 4.88, y, zb, couche_=True, k=1.25) for y in (11.4, 12.4, 13.4, 14.4)]; [tonneau(B, x, 15.9, zb) for x in (5., 5.8, 6.6)]; garni(B, "d_etagere_a", 8.2, 14.6, zb, 0); grande_table(B, 11.8, 14.45, zb, 0, 1.8, .8); chaise(B, 11.8, 13.7, zb, 180); lit_bois(B, 13.0, 11.75, zb, -90 + 90, ROUGE, 1.95, .9); coffre_bois(B, 9.95, 14.3, zb, 90)
    f = R((0, 10.5, 0), (1, 0, 0), (0, 0, 1)); [torche(B, f, x, zb + 1.9, 1.) for x in (4.9 + .2, 8.9, 13.2)]; f = R((18.2, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0)); torche(B, f, 9.1, zb + 1.9, 1.); [lanterne(B, *p, -1.35, zh, 1.) for p in ((6.6, 12.8), (11.6, 12.6), (15.4, 12.6))]; ratelier(B, 16.6, 10.0 + .4, zb, 0) if 0 else None
    [(B.boite(SOL, *q, SE, "xXYZ"), B.bloc(SOL, *q, "xXYZ")) for q in ((14.1, 16.0, Y, 19.6, BAS, -4.1), (13.8, 16.2, Y, 20.1, BAS, -4.3))]
# ---------------------------------------------------------------- west: the great tower, its stair, the chapel
def ouest(B):
    B.sol_ext = -4.5; y1 = DON[1] - 4.4; W = lambda a, b_, z, h: (a, b_, z, z + h); L = y1 + 13.75; courtine(B, (-X, y1), (-X, -13.75), BAS, trous=[W(y1 - 8.25, y1 - 6.95, 0, 2.35)])
    o = {330: [P_(1.2, F0, 2.35)], 0: [P_(1.15, ZC, 2.25)], 270: [P_(1.15, ZC, 2.25)], 300: [P_(1.15, z, 2.25) for z in (5., 10., 15.)]}
    for g, z in ((120, 1.4), (180, 1.4), (240, 1.4), (120, 6.2), (180, 6.2), (30, 11.2), (120, 11.2), (180, 11.2), (240, 11.2), (0, 16.2), (90, 16.2), (150, 16.2), (210, 16.2), (270, 16.2), (330, 11.2)): o.setdefault(g, []).append((.95, z, z + 1.55, "f"))
    tour_murs(B, DON, 4.4, 1.1, BAS, 19.75, ouv=o, mi=EN, ti=CREME, bandes=(-.4, 4.75, 9.75, 14.75)); [anneau(B, DON, 3.34, z, m=PL if z > 1 else SE, ep=.28 if z > 1 else .06) for z in (F0, 5., 10., 15.)]; anneau(B, DON, 4.4, 20., m=SE, mb=PL, ep=.28); couronne(B, DON, 4.4, 20., sauf=(300,), sail=.42, H=1.75)
    B.pres and [B.barre((DON[0] - 3.3, DON[1] + v, z - .36), (DON[0] + 3.3, DON[1] + v, z - .36), (0, 0, 1), .2, .2, PO, 0, False) for z in (5., 10., 15., 20.) for v in (-1.1, 1.1)]; B.dedans.append((DON[0] - 3.1, DON[1] - 3.1, DON[0] + 3.1, DON[1] + 3.1, 0, 19.7)); [lanterne(B, DON[0], DON[1], z + 2.9, z + 4.7, 2.2, 9.) for z in (0., 5., 10., 15.)]
    # the stair turret
    s_ = {300: [P_(1.1, F0, 2.3)]}; [s_.setdefault(g, []).append(P_(.42, z, 1.2, "s")) for g, z in ((345, 4.2), (30, 6.8), (255, 7.6), (345, 9.4), (255, 12.6), (345, 14.6), (255, 17.6), (345, 19.6))]; s2 = {k: v for k, v in s_.items()}
    tour_murs(B, TT, 2.17, .6, -.6, 23.2, n=8, rot=120., ouv=s2, sauf=(120.,), bandes=(4.75, 9.75, 14.75, 19.75)); p, q = facettes(TT, 2.17, 8, 120.)[0]; l = math.dist(p, q); r = mur(B, p, q, 19.7, 23.2, .6, MO, MO, trous=[(l / 2 - .56, l / 2 + .56, 20., 22.25)]); arc(B, r, l / 2 - .56, l / 2 + .56, 21.85, 22.25, .6, MO, jamb=20.)
    anneau(B, TT, 1.6, F0, n=8, rot=120., m=SE, ep=0); cone_toit(B, TT, 2.17, 23.15, 4.4, n=8, rot=120.); colimacon(B, TT, .2, 1.55, [(330, F0), (810, 5.), (870, 5.), (1530, 10.), (1590, 10.), (2250, 15.), (2310, 15.), (2970, 20.), (3035, 20.)], noyau=(0, 21.)); B.dedans.append((TT[0] - 1.5, TT[1] - 1.5, TT[0] + 1.5, TT[1] + 1.5, 0, 23.)); [lum(B, TT[0] + math.cos(math.radians(g)) * 1.2, TT[1] + math.sin(math.radians(g)) * 1.2, z, .75, 6) for g, z in ((210, 2.4), (30, 5.4), (30, 8.0), (30, 10.8), (30, 13.6), (30, 16.4), (30, 19.2), (30, 22.))]
    g_ = [math.radians(a) for a in (2970 - 0, 3035)]; Q = [V3(TT[0] + math.cos(math.radians(a)) * .9, TT[1] + math.sin(math.radians(a)) * .9, 20.) for a in (3035,)]; e = [V3(TT[0] + math.cos(math.radians(3035)) * k, TT[1] + math.sin(math.radians(3035)) * k, 20.) for k in (.2, 1.55)]; rambarde(B, e)
    # rooms, one above the other
    C = lambda g, d: contre(DON, 3.3, g, d)
    for g in (60, 210): x, y, a = C(g, .18); ratelier(B, x, y, F0, a, 1.7, 5)
    [tonneau(B, *C(g, .33)[:2], F0) for g in (0, 30)]; x, y, a = C(270, .5); caisse(B, x, y, F0, a, 1.2, .8, .8); x, y, a = C(90, .42); grande_table(B, x, y, F0, a, 1.6, .8)
    for g, t in ((60, BLEU), (210, ROUGE)): x, y, a = C(g, 1.02); lit_bois(B, x, y, 5., a, t)
    x, y, a = C(150, .32); garni(B, "d_buffet_a", x, y, 5., a); x, y, a = C(90, .42); grande_table(B, x, y, 5., a, 1.6, .8); x, y, a = C(330, .28); coffre_bois(B, x, y, 5., a)
    for g in (60, 210): x, y, a = C(g, .31); garni(B, "d_biblio_a", x, y, 10., a)
    x, y, a = C(150, dim("d_bureau_bois")[4]); garni(B, "d_bureau_bois", x, y, 10., a); x, y, a = C(270, .4); banc(B, *C(270, .19)[:2], 10., 180, 1.5); garni(B, "d_tapis_5", *DON, 10.005, 30, (1, 1, .3), bute=False); x, y, a = C(0, .27); coffre_bois(B, x, y, 10., a)
    for g in (60, 240): x, y, a = C(g, .42); caisse(B, x, y, 15., a, 1.1, .75, .7)
    x, y, a = C(120, 1.02); lit_bois(B, x, y, 15., a, VERT); x, y, a = C(180, .42); grande_table(B, x, y, 15., a, 1.6, .8); x, y, a = C(30, .33); tonneau(B, x, y, 15.); x, y, a = contre(DON, 3.98, 150, .4); caisse(B, x, y, 20., a, 1., .7, .6); x, y, a = contre(DON, 3.98, 30, .4); caisse(B, x, y, 20., a, 1., .7, .6)
    # ---- the chapel
    x0, x1, y0, y1, e, he, hf = -XI, -11.2, -7., 5.5, .5, 6.4, 10.6; Ls = [W(y - y0, y + .85 - y0, 2.0, 3.2) for y in (-5.3, -2.9, -.5)]; F = [("s", (x0, y0), (x1, y0), [W(2.95, 4.65, F0, 2.95), W(2.35, 3.15, 4.2, 1.8), W(4.45, 5.25, 4.2, 1.8)]), ("e", (x1, y0), (x1, y1), Ls + [W(9.2, 10.4, F0, 2.35)]), ("n", (x1, y1), (x0, y1), [W(2.1, 2.9, 3.0, 2.6), W(3.35, 4.25, 3.0, 3.1), W(4.7, 5.5, 3.0, 2.6)]), ("w", (x0, y1), (x0, y0), [])]
    for k, p, q, T in F:
        r = mur(B, p, q, -.6, he, e, PI if k == "s" else MO, EN, 0, CREME, T); lg = math.dist(p, q)
        for i, t in enumerate(T):
            d = t[2] == F0; w = t[1] - t[0]; arc(B, r, t[0], t[1], t[3] - (.8 if w > 1.5 else .42), t[3], e, MO if k != "s" else PI, jamb=t[2], l=.24, n=8 if w > 1.5 else 6, mv=PI)
            if not d: vitrail(B, r, *t, graine=i)
        k != "w" and B.pres and [B.boite(r, *u, zz, zz + .42, 0, .05, PI, "xXyYZ") for i, zz in enumerate(np.arange(.0, he - .2, .5)) for u in ((-.05, .36 + .18 * (i % 2)), (lg - .36 - .18 * (i % 2), lg + .05))]
        if k == "e" and not B.loin: [(B.boite(r, u - .3, u + .3, -.6, 3.4, 0, .75, MO, "xXyY"), quad(B, [r.p(u - .3, 3.4, .75), r.p(u + .3, 3.4, .75), r.p(u + .3, 4.3, 0), r.p(u - .3, 4.3, 0)], r.z + r.y, SE), [quad(B, [r.p(v, 3.4, 0), r.p(v, 3.4, .75), r.p(v, 4.3, 0)], r.x * s_, MO) for v, s_ in ((u - .3, -1), (u + .3, 1))], B.bloc(r, u - .3, u + .3, -.6, 3.6, 0, .75, "xXyYZ")) for u in (.5, 3.55, 5.95, 8.3)]
    pignon(B, (x0, y0), (x1, y0), he, hf - he, e, PI, EN); pignon(B, (x1, y1), (x0, y1), he, hf - he, e, MO, EN); toit2(B, x0, x1, y0, y1, he, hf, "y", deb=.25); c = (x0 + x1) / 2; [fermes(B, y, c, 3.2, he, hf - .3, "y") for y in (-3.9, -.75, 2.4)]
    for u in (-.62, .42): B.boite(SOL, c + u, c + u + .2, y0 - .05, y0 + .6, hf - .7, hf + 1.5, PI, "xXyY")
    B.boite(SOL, c - .75, c + .75, y0 - .1, y0 + .65, hf + 1.5, hf + 1.7, SE, "xXyYzZ"); [quad(B, [(c - .75, y, hf + 1.7), (c + .75, y, hf + 1.7), (c, y, hf + 2.4)], (0, s_, 0), PI) for y, s_ in ((y0 - .1, -1), (y0 + .65, 1))]; [quad(B, [(c + s_ * .75, y0 - .1, hf + 1.7), (c + s_ * .75, y0 + .65, hf + 1.7), (c, y0 + .65, hf + 2.4), (c, y0 - .1, hf + 2.4)], (s_, 0, 1), SE) for s_ in (-1, 1)]; B.loin or B.tour((c, y0 + .28, hf + .55), [(.30, 0), (.24, .2), (.18, .5), (.05, .62), (0, .62)], FE, 9, OCRE)
    plancher(B, x0 + e, x1 - e, y0 + e, y1 - e, F0, 0, SE, bords=""); plancher(B, x0 + e, x1 - e, 2.7 + .9, y1 - e, F0 + .16, .16, SE, bords="y"); garni(B, "d_autel", c, y1 - e - .36, F0 + .16, 0); B.dedans.append((x0 + e, y0 + e, x1 - e, y1 - e, 0, 8.6)); [lustre(B, c, y, 4.4, 9.5, .7, 1.9, 9.) for y in (-3.9, .6)]; lum(B, c, -1., 7.4, 1.2, 8); lum(B, c, 4.2, 2.6, .8, 6); [torche(B, R((x0 + e, 0, 0), (0, 1, 0), (0, 0, 1)), y, 2.0, .9) for y in (-4.5, -1.2, 2.6)]
    for i in range(5): y = -4.55 + i * 1.32; [banc(B, x, y, F0, 180, 2.0, .36, dos=True) for x in (x0 + e + 1.02, x1 - e - 1.02)]
    f = R((0, y1 - e, 0), (-1, 0, 0), (0, 0, 1)); f = R((x0 + e, 0, 0), (0, 1, 0), (0, 0, 1)); [banniere(B, f, y, 2.9, 5.2, .9, t, CREME, m) for y, t, m in ((-2.9, BLEU, 2), (.7, ROUGE, 0))]; B.loin or (B.tour((x1 - e - .45, -5.9, F0), [(.22, 0), (.13, .1), (.12, .7), (.34, .95), (.34, 1.05), (.28, 1.05), (.2, .97), (0, .95)], PI, 10), B.bloc(SOL, x1 - e - .75, x1 - e - .15, -6.2, -5.6, F0, 1.1, "xXyYZ"))
# ---------------------------------------------------------------- the mound, the court
def hauteur(x, y):
    """Height of the ground of the mound round the walls (the court is 0, the plain -4.5)."""
    qx, qy = min(max(x, -X), X), min(max(y, -Y), Y); ins = min(X - abs(x), Y - abs(y)); d = math.hypot(x - qx, y - qy) if ins < 0 else max(-ins, -.5); l = lambda v, a, b_: min(1., max(0., (v - a) / (b_ - a)))
    k = 1 - l(qy, 6., 18.) if qx < 0 else 1 - l(qy, 0., 11.); g = math.exp(-(qx / 5.5) ** 2) * (qy < 0); D = 4.4 + 6.6 * k + 9.5 * g; d0 = -5. * (1 - k) + .6 * k + 1.9 * g; t = min(1., max(0., (d - d0) / D)); s_ = t * t * (3 - 2 * t); return -4.5 * ((.5 * s_ + .5 * t) * (1 - g) + t * g)
def cour(B):
    B.sol_ext = -4.6; p = 1.5 if B.pres else 3. if B.moyen else 6.; x0, x1, y0, y1 = -33., 33., -42., 21.; nx, ny = round((x1 - x0) / p), round((y1 - y0) / p); q = random.Random(3); V = [[(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny) for i in range(nx + 1)] for j in range(ny + 1)]; r_ = lambda x, y: .16 * math.sin(x * .9 + y * .4) * math.sin(y * .7 - x * .3); H = [[hauteur(*v) for v in l] for l in V]; H = [[h + (r_(*v) if -4.4 < h < -.4 and abs(v[0]) > 3.5 else 0) for h, v in zip(hl, l)] for hl, l in zip(H, V)]
    N = lambda i, j: N3(V3(*(-(hauteur(V[j][i][0] + a, V[j][i][1] + b_) - hauteur(V[j][i][0] - a, V[j][i][1] - b_)) / .8 for a, b_ in ((.4, 0), (0, .4))), 1.)); A = {}
    for j in range(ny):
        for i in range(nx):
            K = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; c = [V[b_][a] for a, b_ in K]; h = [H[b_][a] for a, b_ in K]
            if all(abs(u) < 20.3 and abs(v) < 17.8 for u, v in c) or max(h) < -4.49: continue
            P = [V3(*u, w) for u, w in zip(c, h)]; pente = (max(h) - min(h)) / p; m = RO if pente > .75 and (c[0][1] > 0) else HE2; o = A.setdefault(m, [[], []]); o[0] += [P[0], P[1], P[2], P[0], P[2], P[3]]; n = [N(*k) for k in K]; o[1] += [n[0], n[1], n[2], n[0], n[2], n[3]]; B.bute([P[0], P[1], P[2]]); B.bute([P[0], P[2], P[3]])
    for m, (P, n) in A.items(): P = np.array(P); B.tri(m, P, np.array(n), (P[:, :2] if m != RO else np.stack([P[:, 0] + P[:, 1], P[:, 2] * 1.4], 1)) / COTE[m], 0, np.arange(len(P)).reshape(-1, 3))
    # the road to the gate
    Yr = np.linspace(-20.7, -40.9, 15 if B.pres else 6); w = 1.75; hr = lambda y: hauteur(0, y) + .05
    for a, b_ in zip(Yr[:-1], Yr[1:]):
        quad(B, [(-w, b_, hr(b_)), (w, b_, hr(b_)), (w, a, hr(a)), (-w, a, hr(a))], (0, 0, 1), "ind_cailloux")
        if B.pres: [B.boite(R(((s_ * (w + .12)), a, hr(a) - .12), (1, 0, 0), N3(V3(0, b_ - a, hr(b_) - hr(a)))), -.15, .15, .04, math.dist((a, hr(a)), (b_, hr(b_))) - .04, 0, .24 if s_ > 0 else .2, PI, "xXyYZ") if s_ > 0 else B.boite(R((s_ * (w + .12), b_, hr(b_) - .12), (1, 0, 0), N3(V3(0, a - b_, hr(a) - hr(b_)))), -.15, .15, .04, math.dist((a, hr(a)), (b_, hr(b_))) - .04, 0, .2, PI, "xXyYZ") for s_ in (1, -1)]
    # the court
    PU = [(5.45, 6.65), (8.95, 10.15), (12.45, 13.65), (15.95, 17.15)]; plancher(B, -XI, XI, -YI, YI, 0, 0, GV, trous=[(HX0 + .3, KX1 - .3, HY + .3, YI), (-XI, -11.5, -6.7, 5.2), (17.35, XI, 14.85, YI)] + ([(*p_, 5.0, 6.2) for p_ in PU] if not B.loin else []), bords="", pas=2.2)
    for a, c in PU:
        if B.loin: continue
        B.face(R((0, 0, .01), (1, 0, 0), (0, 1, 0)), [(a, 5.), (c, 5.), (c, 6.2), (a, 6.2)], GR); B.bute([(a, 5., .0), (c, 5., .0), (c, 6.2, .0), (a, 6.2, .0)]); B.bute([(a, 6.2, -.05), (c, 6.2, -.05), (c, 5., -.05), (a, 5., -.05)]); B.pres and [B.boite(SOL, *q_, 0, .07, SE, "xXyYZ") for q_ in ((a - .16, c + .16, 4.84, 5.), (a - .16, c + .16, 6.2, 6.36), (a - .16, a, 5., 6.2), (c, c + .16, 5., 6.2))]
    # paved ways, the well, the woodpile
    w = 1.15; [quad(B, [(a, b_, .012), (c, b_, .012), (c, d, .012), (a, d, .012)], (0, 0, 1), SE) for a, b_, c, d in ((-w, -15.3, w, 7.2), (-11.2, -2., -w, -.4), (w, -6., 18.6, -4.4))] if not B.loin else None
    c = (6.2, -9.6); B.tube([(*c, 0), (*c, .95)], [1.05, 1.05], MO, 12 if B.pres else 6); B.loin or (B.tube([(*c, .95), (*c, .95), (*c, .3)], [1.12, .78, .78], SE, 12), B.boite(SOL, c[0] - .76, c[0] + .76, c[1] - .76, c[1] + .76, .28, .3, "ind_noir", "Z")); B.bloc(SOL, c[0] - .95, c[0] + .95, c[1] - .95, c[1] + .95, 0, .95, "xXyYZ")
    if not B.loin:
        [B.barre((c[0] + s_ * .98, c[1], .9), (c[0] + s_ * .98, c[1], 2.7), (0, 1, 0), .14, .14, PO, 0, False) for s_ in (-1, 1)]; B.tube([(c[0] - .95, c[1], 2.0), (c[0] + .95, c[1], 2.0)], .10, PL, 8); B.pres and B.tube([(c[0], c[1], 2.0), (c[0], c[1], 1.1)], .015, TI, 4, OCRE); toit2(B, c[0] - 1.1, c[0] + 1.1, c[1] - .75, c[1] + .75, 2.65, 3.4, deb=.25, debp=.15, bute=False, pas=9)
        r = sols(-10.85, -9.3 + 1.6, 0, 90) if 0 else sols(3.2, -15.0, 0, 0)
        if B.pres: [[B.tube([(12.2 + i * .30 + .15 * (k % 2), 6.35, .16 + k * .26), (12.2 + i * .30 + .15 * (k % 2), 7.12, .16 + k * .26)], .145, PO, 6, bouts=True) for i in range(9 - (k % 2))] for k in range(4)]
        else: B.boite(SOL, 12.1, 14.8, 6.35, 7.12, 0, 1.05, PO, "xXyYZ")
        B.bloc(SOL, 12.05, 14.8, 6.35, 7.18, 0, 1.1, "xXyYZ"); note(B, "tas de bois", 13.4, 6.75, 0, 0, 1.38, .4)
        banc(B, 4.2, 6.9, 0, 0, 2.2); banc(B, -6.0, 6.9, 0, 0, 2.2); tonneau(B, 7.4, 6.85); tonneau(B, 8.1, 6.85); caisse(B, -10.7, -6.0, 0, 90, 1.0, .75, .7)
    [lum(B, *p_, .9, 8) for p_ in ((0, 5.9, 2.6), (-3.4, 5.9, 2.8))] if 0 else None
BUT = dict(sud=[(3.3, -18.6, F0), (-3.2, -18.4, F0), (-.2, -18.1, ZC), (-2.6, -16.8, ZC), (-3.2, -17.2, 8.4), (3.6, -16.6, 8.4), (-14., -15., 0), (-7.6, -14.9, 0), (-10.7, -15.1, 0), (19.2, -16.0, F0), (20.6, -18.6, F0), (19.2, -18.2, ZC), (19.6, -17.0, ZC), (-17.7, -18., F0), (-21.6, -16.6, ZC), (-17.7, -18.2, 9.6), (-21.7, -18., 9.6), (9., -17.2, ZC), (-12., -17.2, ZC)],
    est=[(17.6, -1.2, 0), (17.4, -10.9, 0), (19.9, 2.5, ZC), (19.9, 11.5, ZC), (19.9, -11.8, ZC), (21.7, 18.2, F0), (21.7, 16.2, ZC), (21.8, 18., 9.6), (18., 19.2, 9.6), (21.6, 17.8, -3.86), (19.8, -5.3, ZC + .07)],
    logis=[(-5.5, 9.7, F0), (2.9, 9.7, F0), (-3.9, 15.2, F0), (3.6, 15.3, F0), (4.6, 13.9, F0), (-7.6, 15.2, F0), (.5, 15., ZC), (-5.6, 15., ZC), (5.2, 15., ZC), (8.3, 13.4, F0), (12.4, 9., F0), (13.8, 14.6, F0), (8.2, 9.6, F0), (9.5, 11.6, ZC), (13.2, 12.4, ZC), (10.9, 9.2, ZC), (9.2, 15.2, ZC), (6., 6.2, -3.9), (9.4, 5.6, -3.9), (12.6, 6.4, -3.9), (16.4, 5.4, -3.9), (6., 13.2, -3.9), (6.4, 15.1, -3.9), (11.4, 13.2, -3.9), (10.6, 12.9, -3.9), (16.6, 12., -3.9), (-12., 17.2, ZC), (6., 17.2, ZC)],
    ouest=[(-19.7, 17.2, F0), (-20.9, 18.6, F0), (-18., 16.2, 5.), (-20.6, 18.4, 5.), (-18.2, 17.8, 10.), (-20.6, 15.6, 10.), (-19.4, 18.4, 15.), (-20.8, 16.2, 15.), (-21.8, 18.6, 20.), (-17.6, 18.6, 20.), (-19.8, 14., 20.), (-19.9, 4., ZC), (-19.9, -9., ZC), (-15., 4., F0 + .16), (-15., 1.2, F0), (-15., -5.6, F0), (-12.6, 3.0, F0), (-14.2, 10.6, 0) , (-16.4, 7.6, 0)],
    cour=[(6.3, -8.2, 0), (4.2, 6.2, 0), (-10.0, -6.6, 0), (13.4, 5.9, 0), (0, -30., -2.2)])
PIE = dict(sud=(-23.6, -21.2, 23.6, -11.8), est=(17., -14., 23.6, 21.), logis=(-15.4, 4., 18.6, 20.), ouest=(-24.6, -14., -11., 22.), cour=(-33, -42, 33, 21))
PIECES = {f"chateau_{k}": dict(vieux="manoir", f=f, pied=PIE[k], butin=[list(p) for p in BUT[k]]) for k, f in (("cour", cour), ("sud", sud), ("est", est), ("logis", logis), ("ouest", ouest))}
