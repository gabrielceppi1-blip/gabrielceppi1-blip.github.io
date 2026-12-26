"""Aciérie Corvanne (invented), the tank farm, the sawmill hall, the toll hall, the control tower."""
from halles import *
from objets import *
from bases2 import cloison, plafonnier, interieur, banc, groupe
from entrepots import caisson
AV = json.load(open(S + "/plus21/butin_2.json"))
def P(k, f, pied, **o): return dict(vieux=k, f=f, pied=pied, butin=AV.get(k), **o)
FEU = (1., .50, .16)
def braise(B, r, x0, x1, y0, y1, z=.0):
    """Glowing metal: the material of the lamps, seen at the bottom of a furnace or in a ladle."""
    B.face(r, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], "ind_braise")
@M
def bobine(B, x, y, z, a=0, d=1.95, l=1.6, t=GRIS, bute=True):
    """A coil of sheet standing on its cradle, axis along its own y."""
    if B.loin: return
    r = sols(x, y, z, a); c = r.p(0, 0, d / 2 + .10); ax = r.y; n = 24 if B.pres else 10; e0, e1 = c - ax * l / 2, c + ax * l / 2
    B.tube([e0, e1], d / 2, ON if t == GRIS else PQ, n); B.tube([e1, e0], d * .26, PQ, n if B.pres else 6); [B.tube([p, p + ax * g * .002], [d / 2, d * .26], PQ, n) for p, g in ((e1, 1), (e0, -1))]
    if B.pres: [B.tube([p + ax * g * .004, p + ax * g * .012], [d * f, d * f - .02], FE, n) for p, g in ((e1, 1), (e0, -1)) for f in (.32, .38, .44)]; [B.tube([c + ax * v - ax * .02, c + ax * v + ax * .02], d / 2 + .008, FE, n) for v in (-l * .3, l * .3)]
    [B.boite(r, u - .12, u + .12, -l * .55, l * .55, 0, .26, PO, "xXyYzZ", fil="y") for u in (-d * .30, d * .30)]
    if bute: B.bloc(r, -d / 2, d / 2, -l / 2, l / 2, 0, d + .05, "xXyYZ")
@M
def presse(B, x, y, z, a=0, t=MACHINE):
    """A forging press: base, four columns, moving beam, great cylinder, desk."""
    if B.loin: return
    r = sols(x, y, z, a); w = 1.55
    B.boite(r, -w, w, -w, w, 0, .85, PE, "xXyYZ", t); B.boite(r, -w + .3, w - .3, -w + .3, w - .3, .85, 1.12, PQ, "xXyYZ"); [B.tube([r.p(u, v, .85), r.p(u, v, 3.9)], .15, FE, 14) for u in (-1.2, 1.2) for v in (-1.2, 1.2)]
    B.boite(r, -w + .05, w - .05, -w + .05, w - .05, 2.35, 2.85, PE, "xXyYzZ", JAUNE); B.boite(r, -w, w, -w, w, 3.9, 4.75, PE, "xXyYzZ", t); B.tour(r.p(0, 0, 4.75), [(.62, 0), (.62, .7), (.50, .75), (.30, .95), (0, .97)], PE, 18, t); B.tube([r.p(0, 0, 2.85), r.p(0, 0, 3.9)], .30, FE, 16); B.boite(r, -.45, .45, -.45, .45, 1.12, 1.32, PQ, "xXyYZ"); braise(B, R(r.p(0, 0, 1.325), r.x, r.y), -.42, .42, -.42, .42)
    if B.pres:
        f = R(r.p(0, -w, 0), r.x, r.z); B.signe(f, "raies", -w + .1, 0, .60, .78, .004); B.signe(f, "raies", 0, w - .1, .60, .78, .004); B.signe(f, "charge", w - .75, w - .35, .12, .52, .004); [B.tuyau([r.p(.9 + k * .12, w - .25, .85), r.p(.9 + k * .12, w - .25, 3.9)], .028, FE, brides=False, n=6) for k in range(3)]
        for u, v in ((-1.2, -1.2), (1.2, -1.2), (-1.2, 1.2), (1.2, 1.2)): B.tour(r.p(u, v, 4.75), [(.20, 0), (.20, .14), (0, .15)], FE, 6)
    B.lampes.append((*r.p(0, -.9, 1.7), tuple(c * .9 for c in FEU), 6., False)); B.bloc(r, -w, w, -w, w, 0, 1.12, "xXyYZ"); [B.bloc(r, u - .17, u + .17, v - .17, v + .17, 1.12, 3.9, "xXyY") for u in (-1.2, 1.2) for v in (-1.2, 1.2)]; B.bloc(r, -w, w, -w, w, 2.35, 4.75, "xXyYzZ")
@M
def cuve(B, x, y, z, t=MACHINE, H=5.2):
    """A vat on four legs with its ladder and valves; one walks round and under its edge."""
    if B.loin: return
    n = 24 if B.pres else 10; R_ = 1.5; B.tour((x, y, z), [(.18, .55), (.9, .95), (R_, 1.45), (R_, 1.5), (R_ + .03, 1.52), (R_ + .03, 1.60), (R_, 1.62), (R_, H - .1), (R_ + .05, H - .08), (R_ + .05, H), (R_ - .3, H + .22), (.3, H + .40), (0, H + .42)], PQ if t == 0 else PE, n, t); [B.tube([(x + math.cos(a) * 1.28, y + math.sin(a) * 1.28, z), (x + math.cos(a) * 1.28, y + math.sin(a) * 1.28, z + 1.6)], .09, PE, 8, SOMBRE) for a in (.785, 2.356, 3.927, 5.498)]
    B.tuyau([(x, y, z + .56), (x, y, z + .28), (x + 1.9, y, z + .28)], .09, PE, SOMBRE); B.pres and (B.tour((x + 1.1, y, z + .37), [(.02, 0), (.02, .28)], FE, 6), B.tube([(x + 1.1 + math.cos(k) * .13, y + math.sin(k) * .13, z + .65) for k in np.linspace(0, 6.29, 13)], .014, PE, 5, ROUGE), [B.tube([(x + e, y - R_ - .06, z + .3), (x + e, y - R_ - .06, z + H)], .018, PE, 5, JAUNE) for e in (-.2, .2)], [B.tube([(x - .2, y - R_ - .06, h), (x + .2, y - R_ - .06, h)], .012, PE, 4, JAUNE) for h in np.arange(z + .5, z + H, .32)], B.signe(R((x, y - R_ - .012, 0), (1, 0, 0), (0, 0, 1)), "tension" if 0 else "fumer", .45, .85, z + 2.4, z + 2.8, .05))
    A = np.linspace(0, 2 * math.pi, 13); [B.bute([(x + math.cos(a) * R_, y + math.sin(a) * R_, z + 1.0), (x + math.cos(b) * R_, y + math.sin(b) * R_, z + 1.0), (x + math.cos(b) * R_, y + math.sin(b) * R_, z + H), (x + math.cos(a) * R_, y + math.sin(a) * R_, z + H)]) for a, b in zip(A[:-1], A[1:])]; B.bute([(x + math.cos(a) * R_, y + math.sin(a) * R_, z + H + .2) for a in A[:-1]]); [B.bloc(SOL, x + math.cos(a) * 1.28 - .1, x + math.cos(a) * 1.28 + .1, y + math.sin(a) * 1.28 - .1, y + math.sin(a) * 1.28 + .1, z, z + 1.4, "xXyY") for a in (.785, 2.356, 3.927, 5.498)]; B.bloc(SOL, x - .55, x + .55, y - .55, y + .55, z, z + 1.0, "xXyY")
@M
def rouleaux(B, x0, x1, y, z, w=1.5, h=.86):
    """A roller table: beams, legs, rollers that shine, guards."""
    if B.loin: return
    for e in (-1, 1): B.ipe((x0, y + e * w / 2, z + h - .14), (x1, y + e * w / 2, z + h - .14), (0, 0, 1), .28, .14, PE, MACHINE)
    for x in np.arange(x0 + .4, x1, 2.8):
        for e in (-1, 1): B.boite(SOL, x - .07, x + .07, y + e * w / 2 - .06, y + e * w / 2 + .06, z, z + h - .28, PE, "xXyY", MACHINE); B.bloc(SOL, x - .07, x + .07, y + e * w / 2 - .06, y + e * w / 2 + .06, z, z + h - .28, "xXyY")
        B.pres and B.barre((x, y - w / 2, z + .25), (x, y + w / 2, z + .25), (0, 0, 1), .08, .08, PE, MACHINE, False)
    [B.tube([(x, y - w / 2 + .05, z + h), (x, y + w / 2 - .05, z + h)], .085, FE, 10 if B.pres else 5) for x in np.arange(x0 + .2, x1, .55 if B.pres else 1.65)]; B.bloc(SOL, x0, x1, y - w / 2 - .06, y + w / 2 + .06, z + h - .3, z + h + .06)
def eventer(B, r, a, b, d=1.0, t=GRIS):
    """An extractor fan in the wall, its blades and grid."""
    if B.loin: return
    B.boite(r, a - d / 2 - .1, a + d / 2 + .1, b - d / 2 - .1, b + d / 2 + .1, 0, .06, PE, "xXyYZ", t); c = r.p(a, b, .062); n = r.z; B.tube([c, c + n * .16], d / 2, PE, 18, SOMBRE); B.tube([c + n * .16, c + n * .002], d / 2 - .02, PE, 18, SOMBRE); B.tube([c + n * .002, c + n * .003], [d / 2 - .02, .001], "ind_noir", 18)
    B.pres and ([B.face(R(c + n * .08, r.x * math.cos(k) + r.y * math.sin(k), r.y * math.cos(k) - r.x * math.sin(k)).rx(0), [(.06, -.05, -.03), (d / 2 - .05, -.12, -.05), (d / 2 - .05, .12, .05), (.06, .05, .03)], PE, GRIS) for k in np.arange(5) * 1.2566], [B.tube([c + n * .15 + (r.x * math.cos(k) * f + r.y * math.sin(k) * f) * d / 2 for k in np.linspace(0, 6.29, 17)], .008, FE, 4) for f in (.35, .7)], [B.tube([c + n * .15 - v * d / 2, c + n * .15 + v * d / 2], .008, FE, 4) for v in (r.x, r.y)])
# ---------- works: forge and rolling ----------
PU = [("s", -14.42, -9.62, 4.0), ("s", 9.58, 14.38, 4.0), ("n", -12.67, -11.37, 2.23), ("n", 9.33, 10.63, 2.23), ("e", -2.42, 2.38, 4.5), ("w", -5.67, -4.32, 2.23)]
FU = [(c, a, b, 6.7, 8.1, 5, 2) for c, L in dict(s=[(-20.75, -17.7), (-8.4, -5.4), (-4.25, -1.2), (1.25, 4.3), (5.4, 8.4), (17.75, 20.8)], n=[(-20.75, -17.7), (-9.8, -6.7), (-4.25, -1.2), (1.25, 4.3), (12.2, 15.25), (17.75, 20.8)], e=[(-11.25, -8.2), (8.25, 11.25)], w=[(-11.25, -8.2), (1.75, 4.75), (8.25, 11.25)]).items() for a, b in L]
def usine(B):
    B.k_mil = False; h = Halle(B, x0=-22., y0=-13., x1=22., y1=13., he=8.75, hr=12.6, portes=PU, fen=FU, mur="brique", acier=VERT, tp=SOMBRE, casse=.18, lignes=[-21.5, -16.1, -5.35, 0., 5.4 - .3, 16.1, 21.5], jours=[("s", -19.4, -13.6, 6., 9.4), ("s", -3., 2.8, 6., 9.4), ("s", 8., 13.8, 6., 9.4), ("n", -11.2, -5.4, 6., 9.4), ("n", 5.2, 11., 6., 9.4), ("n", 15.4, 20.6, 6., 9.4)]); F = h.F
    h.murs(); h.toit(); h.portiques(hauteur=1.5); h.sol(); ps, pn, pe, pw = (F[c] for c in "snew"); fi, fn = R((0, -12.72, 0), (-1, 0, 0), (0, 0, 1)), R((0, 12.72, 0), (1, 0, 0), (0, 0, 1)); fw, fe = R((-21.72, 0, 0), (0, 1, 0), (0, 0, 1)), R((21.72, 0, 0), (0, -1, 0), (0, 0, 1))
    for f, a0, a1 in ((ps, -16.95, -14.45), (ps, -9.6, -7.1), (ps, 7.05, 9.55), (ps, 14.4, 16.95), (pe, -4.95, -2.45), (pe, 2.4, 4.95)): B.vantail(f, a0, a1, .12, 4.2 if f is ps else 4.7, TO, ROUGE, SOMBRE, z=.13)
    B.rail_porte(ps, -17.05, -7.0, 4.30, .17); B.rail_porte(ps, 6.95, 17.05, 4.30, .17); B.rail_porte(pe, -5.05, 5.05, 4.80, .17)
    B.porte(pn, 11.37, 12.67, .1, 2.33, ROUGE, 110, -1); B.porte(pn, -10.63, -9.33, .1, 2.33, ROUGE, 110, -1); B.porte(pw, 4.32, 5.67, .1, 2.33, ROUGE, 110, 1)
    B.panneau(ps, "corvanne", -12.0, 5.5, 7.2, SOMBRE, .12); B.panneau(pe, "corvanne", 0, 6.4, 8.0, SOMBRE, .12); [B.hublot(f, a, z, f=1.4) for f, a, z in ((ps, -6.6, 3.7), (ps, 6.5, 3.7), (pe, -5.6, 3.9), (pe, 5.6, 3.9), (pn, 10.9, 2.7), (pn, -11.1, 2.7), (pw, 6.1, 2.7))]
    for f, k, a in ((ps, "casque", -5.9), (ps, "tension", 5.8), (pe, "casque", 6.2), (pn, "sortie", 8.8), (pw, "fumer", 3.4)): B.panneau(f, k, a, 1.95, .5, GRIS, .07)
    B.signe(ps, "n1", -2.4, -.9, 1.5, 3.75, .006); B.signe(ps, "affiche1", 1.6, 2.4, 1.3, 2.45, .006); B.signe(ps, "affiche2", 2.5, 3.3, 1.35, 2.5, .006); [B.signe(f, k, a0, a1, z0, z1, .008) for f, k, a0, a1, z0, z1 in ((ps, "noir", -20.6, -18.4, 4.0, 6.6), (ps, "rouille1", 18., 20., 4.2, 6.6), (pn, "noir", -4., -1.6, 4.0, 6.6), (pn, "rouille1", 6.8, 8.9, 4.2, 6.6), (pe, "rouille1", 8.4, 10.6, 4.2, 6.6), (pw, "noir", -4.4, -2.2, 4., 6.6), (pw, "fissure", 7., 9.6, .8, 2.7))]
    eventer(B, pw, 0., 9.9, 1.3); eventer(B, pe, 0., 9.9, 1.3); eventer(B, pw, -2.2, 9.6, .9)
    # outside pipes on the north wall, two smoke pipes on the roof
    B.tuyau([(-20.8, 13.4, .1), (-20.8, 13.4, 5.6), (20.6, 13.4, 5.6), (20.6, 13.4, 3.2)], .11, PE, GRIS, coude=.35); B.tuyau([(-18.5, 13.35, .1), (-18.5, 13.35, 5.2), (14., 13.35, 5.2), (14., 13.35, .1)], .07, PE, ROUGE, coude=.25); [B.tour((x, 6., 11.0), [(.42, 0), (.42, 2.7), (.48, 2.72), (.48, 2.86), (.40, 2.88), (.40, 2.6)], PE, 14, SOMBRE) for x in (-16.9, -8.2)]
    # galleries, bridge, stairs
    for s_ in (-1, 1): y0, y1 = (-12.74, -9.62) if s_ < 0 else (9.62, 12.74); B.tablier(-21.7, y0, 21.7, y1, 4.2, LM, t=VERT); ye = s_ * 9.7; [B.poteau(x, ye, .1, 4.06, "x", .22, .17, VERT) for x in (-21.4, -16.1, -5.4, 0., 5.4, 16.1, 21.4)] if s_ > 0 else [B.poteau(x, ye, .1, 4.06, "x", .22, .17, VERT) for x in (-21.4, -16.1, -5.4, 0., 5.4, 16.1, 21.4)]; B.ipe((-21.7, ye, 3.92), (21.7, ye, 3.92), (0, 0, 1), .28, .16, PE, VERT); B.tuyau([(-21.3, s_ * 12.3, 3.75), (21.3, s_ * 12.3, 3.75)], .05, PE, GRIS)
    B.tablier(-1.2, -9.62, 1.2, 9.62, 4.2, LM, t=VERT); [B.poteau(0, y, .1, 4.06, "y", .22, .17, VERT) for y in (-6.4, .9 - 0., 6.6)] if 0 else [B.barre((e * 1.1, -9.6, 3.96), (e * 1.1, 9.6, 3.96), (0, 0, 1), .14, .36, PE, VERT) for e in (-1, 1)]
    G = lambda *p: B.garde([(*q, 4.2) for q in p], 1.08, JAUNE); G((-21.6, -9.62), (-1.2, -9.62)); G((1.2, -9.62), (12.3, -9.62)); G((13.9, -9.62), (21.6, -9.62)) if 0 else G((13.75, -9.62), (21.6, -9.62)); G((-21.6, 9.62), (-13.75, 9.62)); G((-12.3, 9.62), (-1.2, 9.62)); G((1.2, 9.62), (21.6, 9.62)); [G((e * 1.2, -9.6), (e * 1.2, 9.6)) for e in (-1, 1)]
    B.tablier(12.3, -9.62, 13.9, -8.1, 4.2, LM, t=VERT); G((12.3, -9.62), (12.3, -8.12), (13.88, -8.12)); B.escalier((20.2, -8.86, .1), (-1, 0), 6.3, 4.1, 1.45, JAUNE, VERT, gardes=(1, 1)); B.tablier(-13.9, 8.1, -12.3, 9.62, 4.2, LM, t=VERT); G((-12.3, 9.62), (-12.3, 8.12), (-13.88, 8.12)); B.escalier((-20.2, 8.86, .1), (1, 0), 6.3, 4.1, 1.45, JAUNE, VERT, gardes=(1, 1))
    # crane over the hall
    pont_roulant(B, -21.3, 21.3, -9.2, 9.2, 6.75, 7.4, .60, JAUNE, 3.0); [B.barre((x, s_ * 9.75 + s_ * .0, 6.05), (x, s_ * 9.2, 6.33), (1, 0, 0), .16, .16, PE, VERT) for x in (-16.1, -5.4, 0., 5.4, 16.1) for s_ in (-1, 1)]; [B.poteau(x, s_ * 9.72, 4.2, 6.35, "y", .2, .16, VERT) for x in (-21.4, -16.1, -5.4, 0., 5.4, 16.1, 21.4) for s_ in (-1, 1)]
    # the work: vats, presses, roller table with its billets
    [cuve(B, x, 5.8, .1, t) for x, t in ((-16.8, MACHINE), (-12.4, MACHINE), (-8., CREME))]; [presse(B, x, 5.7, .1) for x in (6.3, 11.8, 17.2)]; rouleaux(B, -19., 9., -3.8, .1)
    B.couche = "meuble"
    for i, x in enumerate((-17.4, -14.4, -11.2, -8.2, -3.8, 1.2, 4.6)):
        ch_ = i in (3, 4); B.boite(SOL, x - 1.15, x + 1.15, -3.95 - .28, -3.95 + .0, 1.05, 1.33, PQ, "xXyYzZ"); B.boite(SOL, x - 1.10, x + 1.10, -3.62, -3.34, 1.05, 1.33, PQ, "xXyYzZ")
        if ch_: B.boite(SOL, x - 1.16, x + 1.16, -3.96 - .28, -3.94, 1.052, 1.34, "ind_braise", "xXyYZ"); B.lampes.append((x, -3.8, 1.9, tuple(c * 1.2 for c in FEU), 7., False))
    B.couche = "near"; B.bloc(SOL, -18.5, 5.7, -4.25, -3.3, 1.02, 1.34, "xXyYZ")
    # the reheating oven at the head of the table: brick, iron bands, a mouth that glows
    B.couche = "near"; B.boite(SOL, -21.6, -19.5, -5.4, -2.2, .1, 2.6, BR, "xXyYZ"); [B.boite(SOL, -21.62, -19.44, y - .07, y + .07, .1, 2.68, FE, "XyYZ") for y in (-5.2, -3.8, -2.4)] if 0 else [B.boite(SOL, -19.52, -19.44, y - .07, y + .07, .1, 2.68, FE, "XyY") for y in (-5.25, -2.35)]; B.boite(SOL, -19.54, -19.42, -4.7, -2.9, 1.86, 2.0, FE, "XyYzZ"); B.boite(SOL, -19.54, -19.42, -4.7, -2.9, .90, 1.0, FE, "XyYzZ"); braise(B, R((-19.49, 0, 0), (0, 1, 0), (0, 0, 1)), -4.6, -3.0, 1.0, 1.86); B.lampes.append((-18.4, -3.8, 1.6, tuple(c * 3.2 for c in FEU), 10., False)); B.tuyau([(-20.6, -3.8, 2.6), (-20.6, -3.8, 5.6), (-20.6, -1., 5.6), (-20.6, -1., 9.0)], .30, PE, SOMBRE, 14); B.bloc(SOL, -21.6, -19.45, -5.4, -2.2, .1, 2.6, "xXyYZ")
    # benches, cabinets, racks, crates
    armoire_elec(B, -21.3, 1.0, .1, 90, 4.0, 2.1, .6); [etabli(B, x, 12.25, .1, 0, 2.6) for x in (-5.4, -2.4)]; etagere(B, .4, 12.35, .1, 0, 2.2, .55); casiers(B, 5.0, 12.4, .1, 0, 8, MACHINE); etagere(B, 14.5, 12.35, .1, 0, 2.4, .55); banc(B, 5.0, 11.75, .1, 2.6)
    rack(B, -4.4, -11.6, .1, 0, 5.4, 1.0, haut=3.3, niv=(.12, 1.8), t=BLEU); rack(B, 3.6, -11.6, .1, 0, 5.4, 1.0, haut=3.3, niv=(.12, 1.8), t=BLEU)
    for x, y, a, n, k in ((-3.6, 4.0, 90, 2, "n6"), (4.6, -7.4, 0, 2, "n1"), (3.2, -7.4, 0, 1, None), (20.6, 5.2, 90, 2, "n8"), (20.6, 3.6, 90, 1, None), (-19.4, -8.6, 0, 1, "n3"), (-3.6, -7.2, 90, 1, "n4")): palette(B, x, y, .1, a); [caisse(B, x, y, .244 + .78 * i, a, 1.15 - .08 * i, .8, .76, None if i or n == 1 else VERT, k) for i in range(n)]
    [fut(B, x, y, .1, c) for x, y, c in ((-14.6, 8.9 - .4, BLEU), (-14.0, 8.5, BLEU), (-7.6, 8.7, ROUGE), (-7.0, 8.7, SOMBRE), (-7.3, 9.25 - .0, BLEU), (15.4, -11.9, VERT), (16.0, -11.9, VERT), (15.7, -11.35, ROUGE))]; chariot(B, 12.2, -5.9, .1, 185, JAUNE, 1); diable(B, 8.4, 12.2, .1, 0); transpalette(B, 7.4, -5.4, .1, 60); bobine(B, 13.6, -1.0, .1, 90); bobine(B, 15.8, -1.0, .1, 90)
    [caisse(B, x, y, 4.2, a, 1.1, .75, .6) for x, y, a in ((-8.5, 12.1, 0), (17.5, 12.1, 0), (-10., -12.1, 0))]; etagere(B, 8., 12.35, 4.2, 0, 2.2, .5); casiers(B, -18., -12.35, 4.2, 180, 5, MACHINE); etabli(B, 18.8, -12.25, 4.2, 180, 2.4); pupitre(B, 6.0, -12.15, 4.2, 180, 2.6)
    # floor
    z = .106; [B.ligne(*q, z, .10, "jaune") for q in ((-19.2, -2.4, 21., -2.4), (-19.2, -5.3, 11., -5.3), (-21., 2.6, 21., 2.6), (4.2, 2.6, 4.2, 9.), (9.1, 2.6, 9.1, 9.), (14.6, 2.6, 14.6, 9.))]; [B.au_sol("fleche", x, .1, 1.3, 1.6, a, z) for x, a in ((-14., 90), (6., 90), (17., 90))]; [B.au_sol("pneus", x, y, 8., 1., a, z, .004) for x, y, a in ((-10., -.4, 3), (4., .6, 178), (12., -8., 88), (13.2, -8.4, 92), (-12.4, -9., 90))]
    [B.au_sol(k, x, y, w, l, a, z, .005) for k, x, y, w, l, a in (("huile1", 6.3, 3.2, 3., 1.8, 0), ("huile2", 11.8, 3.3, 2.8, 1.6, 10), ("huile1", 17.2, 3.2, 3.2, 1.6, 0), ("huile1", -12., 3.4, 4., 2.2, 5), ("huile2", -4., -1.2, 3., 2., 40), ("huile1", 8., -7.6, 2.6, 2.2, 60), ("fissure", 0., 1.4, 4., 2.8, 200), ("fissure2", -16., -7.4, 3., 2.4, 30))]; B.au_sol("huile1", -10.4, 3.6, 3.8, 2.2, 0, z, .007, "ind_flaque"); B.au_sol("huile2", 11.6, -11.0, 3.6, 2.4, 0, z, .007, "ind_flaque"); B.au_sol("hachures", 0., 6., 2.2, .55, 90, z)
    [B.lampe(x, y, 11., 6.3 if 0 else 7.9, VERT, 7.5, .38, 17.) for x in (-14.5, -3., 11.) for y in (-3.6, 3.6)]; [B.lampe(x, y, 4.0, 3.55, VERT, 1.5, .24, 8.) for x in (-18., -8.5, 2.8, 11., 18.5) for y in (-11.2, 11.2)]
    [extincteur(B, f, a) for f, a in ((fi, -8.3), (fi, 17.6), (fn, -14.), (fw, -7.2), (fe, -6.4))]; [B.panneau(f, k, a, 2.0, .42, GRIS, .015) for f, k, a in ((fi, "fumer", -8.3), (fn, "sortie", -13.6), (fw, "sortie", -6.5), (fe, "charge", -6.4), (fn, "tension", 12.8))]; B.panneau(fn, "tableau", 11.6, 1.7, 1.5, BRUN, .02)
def halle_loin(k, m, t, portes, fen, toit=(ON, 0), ens=None):
    def f(B):
        h = Halle(B, **k); caisson(B, h, m, t, toit, portes, [q[:5] for q in fen]); r = h.F["s"]; ens and B.signe(h.F[ens[0]], *ens[1:], .06)
    return f
# ---------- melting shop ----------
PA = [("s", -1.02, 1.03, 2.5), ("e", -4.17, 4.18, 6.5), ("w", -4.17, 4.18, 6.5)]; FA = [(c, a, b, 7.35, 9.65, 6, 3) for c in "sn" for a, b in ((-18.4, -12.6), (-10.8, -6.4 + .0), (1.6, 6.0), (7.8, 12.2) if c == "s" else (6.4, 10.8), (14.0, 18.4) if c == "s" else (12.6, 17.0))]
def acierie(B):
    B.k_mil = False; h = Halle(B, x0=-20., y0=-12., x1=20., y1=12., z0=.02, he=11.1, hr=13.9, portes=PA, fen=FA, mur="tole", t=GRIS, ti=GRIS, tc=JAUNE, acier=SOMBRE, tp=SOMBRE, soub=1.1, casse=.14, bas=-1.2, lignes=[-19.7, -15., -9.1, -3., 3., 9.0, 15., 19.7], jours=[("s", -17., -11., 3.5, 7.), ("n", -8., -2., 3.5, 7.), ("n", 4., 10., 3.5, 7.)]); F = h.F; h.murs(); h.toit(); h.portiques(hauteur=1.6); h.sol(); ps, pn, pe, pw = (F[c] for c in "snew")
    for r in (pe, pw):                                    # great openings framed with yellow portals, roller curtain drawn up
        [B.boite(r, *q, -.24, .30, PE, "xXyYzZ", JAUNE) for q in ((-4.62, -4.17, .02, 7.1), (4.18, 4.62, .02, 7.1), (-4.17, 4.18, 6.55, 7.1))]; B.boite(r, -4.17, 4.18, 6.1, 6.55, -.14, .22, PE, "xXyYzZ", GRIS); [B.signe(r, "raies", a, a + .43, z0, z0 + 1.1, .304, tour=1) for a in (-4.61, 4.19) for z0 in (.05, 1.15)]; B.panneau(r, "corvanne", 0, 8.4, 8.4, SOMBRE, .10); [B.hublot(r, a, 5.4, f=1.8) for a in (-5.6, 5.6)]; [B.bloc(r, a, a + .45, .02, 7.1, -.24, .30, "xXyYZ") for a in (-4.62, 4.18)]
    B.boite(ps, -1.55, 1.55, 2.70, 2.85, 0, 1.4, PE, "xXyYzZ", JAUNE); B.pres and [B.barre(ps.p(e * 1.45, 2.85, 1.3), ps.p(e * 1.45, 3.9, .02), ps.x, .04, .04, PE, SOMBRE, False) for e in (-1, 1)]; B.bloc(ps, -1.5, 1.5, 2.7, 2.85, 0, 1.4); B.hublot(ps, 1.9, 2.3); B.panneau(ps, "corvanne", 0, 5.2, 9.6, SOMBRE, .08); [B.panneau(ps, k, a, 2.0, .55, GRIS, .06) for k, a in (("casque", -2.2), ("charge", 2.9), ("fumer", -2.9))]
    [B.signe(f, k, a0, a1, z0, z1, .012) for f, k, a0, a1, z0, z1 in ((ps, "rouille1", -17.6, -15.4, 4.4, 7.2), (ps, "noir", 8.6, 11., 4.2, 7.2), (ps, "rouille2", 15.6, 17., 4.6, 7.2), (pn, "rouille1", 7.6, 9.6, 4.4, 7.2), (pn, "noir", -16., -13.6, 4.2, 7.2), (pe, "rouille1", 7., 9., 4.6, 7.4), (pw, "rouille1", -9., -7., 4.6, 7.4))]; [eventer(B, pn, a, 5.6, 1.2) for a in (-13.4, 1.2)]
    # roof lantern: a raised box of louvres along the ridge
    for x in (-10.5, 0., 10.5) if not B.loin else ():
        B.boite(SOL, x - 3.2, x + 3.2, -1.3, 1.3, 13.3, 14.7, PE, "xX", GRIS); [B.boite(R((x, s_ * 1.3, 0), (-s_, 0, 0), (0, 0, 1)), -3.2, 3.2, z, z + .05, -.12, .06, PE, "yYZz", GRIS) for s_ in (-1, 1) for z in (np.arange(13.6, 14.7, .22) if B.pres else (13.8, 14.3))]
        for s_ in (-1, 1): r = R((x, s_ * 1.65, 14.62), (-s_, 0, 0), N3(V3(0, -s_ * 1.65, .52))); l = math.hypot(1.65, .52); B.nappe(r, -3.4, 3.4, 0, l, ON, 0, "onde", rangs=(0,)); B.nappe(r, -3.4, 3.4, 0, l, ON, 0, "plat", dz=-.012, envers=True, rangs=(0,))
    # ---- the arc furnace on its rockers, three electrodes, hood, duct; pit with a glowing spout
    c = (13.5, -5.95); n = 28 if B.pres else 12; B.couche = "near"; B.boite(SOL, 10.45, 16.55, -8.5, -3.4, .02, .95, BE, "xXyYZ"); B.boite(SOL, 10.4, 16.6, -8.55, -3.35, .95, 1.05, LM, "xXyYZ"); B.garde([(10.45, -3.45, 1.05), (10.45, -8.45, 1.05), (16.5, -8.45, 1.05), (16.5, -3.45, 1.05)], 1.0, JAUNE, bute=False)
    B.tour((*c, 1.0), [(1.1, 0), (1.9, .35), (2.25, .9), (2.3, 1.6), (2.3, 1.7), (2.42, 1.72), (2.42, 1.95), (2.3, 1.97), (2.3, 3.3), (2.45, 3.32), (2.45, 3.6), (2.3, 3.62), (1.9, 4.15), (1.0, 4.45), (.95, 4.45)], PQ, n); B.tour((*c, 1.0), [(1.0, 4.45), (1.0, 4.62), (.2, 4.66), (0, 4.66)], PE, n, SOMBRE)
    for k in (0, 2.094, 4.189): e = (c[0] + math.cos(k) * .5, c[1] + math.sin(k) * .5); B.tube([(*e, 5.5), (*e, 8.3)], .16, FE, 14, bouts=True); B.barre((*e, 7.4), (c[0] + 2.7, c[1] + math.sin(k) * .7, 7.4), (0, 0, 1), .22, .28, PE, ORANGE); B.pres and B.tube([(e[0], e[1], 7.15), (e[0], e[1], 7.65)], .24, PE, 12, ORANGE)
    B.boite(SOL, c[0] + 2.55, c[0] + 3.05, c[1] - 1.0, c[1] + 1.0, 1.05, 8.0, PE, "xXyYZ", SOMBRE); B.pres and [B.cable((c[0] + 2.8, c[1] + y, 7.6), (19.6, c[1] + y * 1.4, 8.6), .7, .035) for y in (-.7, 0, .7)]
    d = R((c[0] - 2.32, c[1], 0), (0, -1, 0), (0, 0, 1)); B.boite(d, -.75, .75, 2.55, 3.65, -.35, .16, PE, "xXyYZ", SOMBRE); braise(B, d, -.52, .52, 2.72, 3.48, .165); B.boite(d, -.8, .8, 3.65, 3.8, -.3, .30, PE, "xXyYzZ", JAUNE); B.lampes.append((c[0] - 3.4, c[1], 3.0, tuple(q * 6.5 for q in FEU), 15., False)); f_ = R((c[0], c[1] + 2.35, 0), (-1, 0, 0), (0, 0, 1)); B.boite(f_, -.4, .4, 1.9, 2.15, -.4, 1.1, PQ, "xXyzZ"); braise(B, R((c[0], c[1] + 2.4, 2.06), (-1, 0, 0), (0, 1, 0)), -.26, .26, 0, 1.0, .10)
    B.tour((*c, 0), [(2.0, 9.2), (1.2, 9.9), (.75, 10.3), (.75, 15.6), (.85, 15.62), (.85, 15.8)], PE, 18, GRIS); B.tuyau([(c[0] - .6, c[1], 10.0), (c[0] - 3.6, c[1], 10.0), (c[0] - 3.6, -11.0, 10.0)], .38, PE, GRIS, 14)
    A = np.linspace(0, 2 * math.pi, 13); [B.bute([(c[0] + math.cos(a) * 2.4, c[1] + math.sin(a) * 2.4, 1.0), (c[0] + math.cos(b) * 2.4, c[1] + math.sin(b) * 2.4, 1.0), (c[0] + math.cos(b) * 2.2, c[1] + math.sin(b) * 2.2, 5.5), (c[0] + math.cos(a) * 2.2, c[1] + math.sin(a) * 2.2, 5.5)]) for a, b in zip(A[:-1], A[1:])]; B.bute([(c[0] + math.cos(a) * 2.2, c[1] + math.sin(a) * 2.2, 5.55) for a in A[:-1]]); B.bloc(SOL, 10.4, 16.6, -8.55, -3.35, .02, 2.05, "xXyYZ"); B.bloc(SOL, c[0] + 2.5, c[0] + 3.1, c[1] - 1, c[1] + 1, 2., 8.)
    # crane with its ladle full of steel
    pont_roulant(B, -19.5, 19.5, -10.2, 10.2, 9.0, 4.4, .60, JAUNE, 2.2); [B.barre((x, s_ * 11.45, 8.4), (x, s_ * 10.2, 8.62), (1, 0, 0), .2, .24, PE, SOMBRE) for x in (-15., -9.1, -3., 3., 9., 15.) for s_ in (-1, 1)]
    yc = -10.2 + 20.4 * .60; L_ = (4.4, yc, 4.35); B.tour(L_, [(.0, 0), (.75, .02), (.85, .10), (1.05, 1.75), (1.12, 1.77), (1.12, 1.92), (1.0, 1.93), (.93, 1.72), (0, 1.72)], PQ, n); B.tour((L_[0], L_[1], L_[2] + 1.70), [(.93, 0), (0, .03)], "ind_braise", n); B.lampes.append((L_[0], L_[1], L_[2] + 2.6, tuple(q * 2.6 for q in FEU), 10., False)); [B.barre((4.4 + e * 1.16, yc, L_[2] + 1.0), (4.4 + e * 1.16, yc, 6.75), (0, 1, 0), .10, .16, PE, SOMBRE) for e in (-1, 1)]; B.barre((3.1, yc, 6.75), (5.7, yc, 6.75), (0, 0, 1), .22, .26, PE, JAUNE); B.bloc(SOL, 3.3, 5.5, yc - 1.05, yc + 1.05, 4.35, 6.3)
    # row of ingot moulds under the ladle's path, coils, benches
    [(B.boite(sols(x, y, .02), -.34, .34, -.34, .34, 0, 1.15, PQ, "xXyY"), B.boite(sols(x, y, .02), -.38, .38, -.38, .38, 1.15, 1.28, PQ, "xXyYzZ"), braise(B, sols(x, y, .02), -.24, .24, -.24, .24, 1.284) if lit_ else B.face(sols(x, y, .02), [(-.24, -.24, 1.284), (.24, -.24, 1.284), (.24, .24, 1.284), (-.24, .24, 1.284)], "ind_noir"), B.bloc(sols(x, y, .02), -.38, .38, -.38, .38, 0, 1.28, "xXyYZ")) for x, y, lit_ in ((9.6, 2.6, 1), (10.7, 2.6, 1), (11.8, 2.6, 0), (12.9, 2.6, 0), (14.0, 2.6, 0))]; B.lampes.append((10.15, 2.6, 2.3, tuple(q * 1.3 for q in FEU), 7., False))
    [bobine(B, -6.35 + i * 2.12, 3.02, .02, 0, 1.95, 1.65) for i in range(4)]; [bobine(B, -11.7 + i * 2.12, -8.6, .02, 0, 1.95, 1.65) for i in range(4)]; B.couche = "meuble"; [bobine(B, -10.64 + i * 2.12, -8.6, 1.62, 0, 1.95, 1.65) for i in range(3)]; B.couche = "near"
    etabli(B, -.8, -8.55, .02, 180, 3.4, 1.1, outils=False); etabli(B, 5.2, -8.55, .02, 180, 3.4, 1.1, outils=False); etagere(B, 2.6, -11.3, .02, 180, 2.2, .55); casiers(B, 6.6, -11.35, .02, 180, 7, MACHINE); [caisse(B, x, y, .02, a, 1.2, .85, hh, k=k) for x, y, a, hh, k in ((-18.6, -9.6, 90, .9, "n7"), (-18.6, -8., 90, .9, None), (17.8, 9.6, 90, .9, "n2"), (17.8, 8., 90, 1.7, None))]; chariot(B, -13.2, .9, .02, 95, JAUNE); [fut(B, x, y, .02, c_) for x, y, c_ in ((-18.8, 6.6, BLEU), (-18.8, 7.3, BLEU), (-18.1, 7., ROUGE))]
    # slag bins and scrap boxes
    for x, y in ((8.2, 8.9), (4.9, 8.9 - .0)): r = sols(x, y, .02); [B.boite(r, *q, 0, 1.2, PE, "xXyYZ", ORANGE) for q in ((-1.3, 1.3, -.9, -.82), (-1.3, 1.3, .82, .9), (-1.3, -1.22, -.82, .82), (1.22, 1.3, -.82, .82))]; B.boite(r, -1.22, 1.22, -.82, .82, .0, .75, PQ, "Z"); B.pres and [B.boite(r.a(B.r.uniform(-.9, .9), B.r.uniform(-.55, .55), .78).ry(B.r.uniform(-.5, .5)).rz(B.r.uniform(0, 3)), -.35, .35, -.06, .06, -.05, .05, FE) for _ in range(14)]; B.bloc(r, -1.3, 1.3, -.9, .9, 0, 1.2, "xXyYZ")
    # gallery, control room with its glass, stairs
    B.tablier(-17., 9.4, 13., 11.45, 4.2, LM, t=SOMBRE); B.tablier(6.5, 6.6, 13., 9.4, 4.2, LM, t=SOMBRE); [B.poteau(x, 9.5, .02, 4.06, "x", .22, .17, SOMBRE) for x in (-16.8, -9.1, -3., 3.)]; [B.poteau(x, 6.75, .02, 4.06, "x", .22, .17, SOMBRE) for x in (6.7, 12.8)]; G = lambda *p: B.garde([(*q, 4.2) for q in p], 1.08, JAUNE); G((-16.05, 9.4), (6.5, 9.4)); G((-17., 9.45), (-17., 11.4)); G((6.5, 9.4), (6.5, 6.6), (6.9, 6.6)) ; G((13., 9.4), (13., 11.4))
    bureau_vitre(B, 7.2, 6.62, 12.98, 9.5, 4.2, 2.9, ("n", 8.0, 9.0), CREME, ("s", "e", "w")); pupitre(B, 10.2, 7.05, 4.2, 180, 4.2, MACHINE); [chaise(B, x, 7.95, 4.2, 0) for x in (9.4, 11.)]; B.lampes.append((10., 8., 6.8, (1.9, 1.5, 1.), 7., False)); B.pres and B.tour((10., 8., 7.09), [(0, -.09), (.14, -.07), (.17, 0)], LA_, 10); G((6.5, 6.62), (7.2, 6.62)) if 0 else None
    B.escalier((-16.7, 3.85, .02), (0, 1), 5.55, 4.18, 1.2, JAUNE, SOMBRE); armoire_elec(B, -11.6, 11.15, 4.2, 0, 2.6, 1.9, .45); caisse(B, -5., 10.9, 4.2, 0, 1.1, .75, .7); armoire_elec(B, 16.4, 11.4, .02, 0, 3.6, 2.2, .6)
    z = .026; [B.ligne(*q, z, .12, "jaune") for q in ((-19.6, -1.6, 9.2, -1.6), (-19.6, 1.6, 19.6, 1.6), (9.2, -1.6, 9.2, -9.2), (9.2, -9.2, 17.6, -9.2))]; [B.au_sol("fleche", x, 0, 1.4, 1.7, a, z) for x, a in ((-15., 90), (-4., 90), (6., 90))]; [B.au_sol("hachures", x, -2.4, 3.4, .8, 0, z) for x in (11.4, 15.4)]; [B.au_sol("pneus", x, y, 10., 1.1, a, z, .004) for x, y, a in ((-13., -.5, 2), (-3., .5, 178), (8., -.2, 3))]; [B.au_sol(k, x, y, w, l, a, z, .005, mt) for k, x, y, w, l, a, mt in (("huile1", 7.6, -5.6, 3.6, 3., 20, SI), ("huile2", -9., -5.4, 4., 2.6, 0, SI), ("huile1", 1., 5.6, 3.6, 2.4, 60, SI), ("huile1", 11.6, 5., 5., 2.6, 0, SI), ("fissure", -4., -4., 4.4, 3., 20, SI), ("fissure2", 6., 5., 3.4, 2.8, 200, SI), ("huile2", -17., 0.2, 4.6, 2.4, 90, "ind_flaque"), ("huile1", 17.8, .4, 4., 2.4, 80, "ind_flaque"))]
    [B.lampe(x, y, 12.4, 8.0 if 0 else 10.2, SOMBRE, 11., .40, 20.) for x in (-14., -3., 8.) for y in (-4., 5.)]; [B.lampe(x, 10.6, 4.0, 3.5, SOMBRE, 1.6, .24, 8.) for x in (-13., -5., 1.)]
# ---------- sawmill ----------
def scierie(B):
    """The sawmill hall: timber posts and trusses, boards on three sides, the great saw, stacks of planks, logs on their rail."""
    X, Y, he, hr = 13., 6., 4.55, 6.75; B.dedans.append((-X, -Y, X, Y, -.2, he + 1.2)); up = V3(0, 0, 1); Xp = (-13., -7.8, -2.6, 2.6, 7.8, 13.)
    for x in Xp:
        for y in (-Y, Y): B.boite(SOL, x - .15, x + .15, y - .15, y + .15, .12, 4.4, PO, "xXyY"); B.boite(SOL, x - .26, x + .26, y - .26, y + .26, -.6, .14, BE, "xXyYZ"); B.bloc(SOL, x - .15, x + .15, y - .15, y + .15, 0, 4.4, "xXyY"); [B.barre((x, y * .985, 3.3), (x, y * .80, 4.38), (1, 0, 0), .11, .13, PO)]; [B.barre((x, y, 3.4), (x + e * 1.05, y, 4.36), (0, 1, 0), .11, .13, PO) for e in (-1, 1) if abs(x + e * 1.05) < 13.2]
        if B.loin: continue
        B.boite(SOL, x - .09, x + .09, -Y - .1, Y + .1, 4.36, 4.62, PO, "xXyYzZ", fil="y"); [B.barre((x, s_ * (Y + .2), 4.62), (x, 0, hr - .14), up, .14, .20, PO) for s_ in (-1, 1)]; B.boite(SOL, x - .08, x + .08, -.09, .09, 4.62, hr - .2, PO, "xXyY"); [B.barre((x, 0, 4.8), (x, s_ * 3., 5.55), up, .11, .13, PO) for s_ in (-1, 1)]; B.pres and [B.boulon((x + e * .092, y, 4.5), (e, 0, 0), .03, FE) for e in (-1, 1) for y in (-5.9, -5.6, 5.6, 5.9, -.1, .1)]
    [B.boite(SOL, -13.3, 13.3, y - .1, y + .1, 4.40, 4.62, PO, "xXyYzZ", fil="x") for y in (-Y, Y)]
    for s_ in (-1, 1):
        l = math.hypot(Y + .42, hr - he + .0); r = R((0, s_ * (Y + .42), he - .02), (-s_, 0, 0), N3(V3(0, -s_ * (Y + .42), hr - he))); T = [(-1.7, 1.7, 2.6, 4.8)] if s_ < 0 else []; B.nappe(r, -13.4, 13.4, 0, l, ON, 0, "onde", T, rangs=(0, 3.)); B.loin or B.nappe(r, -13.4, 13.4, 0, l, ON, 0, "plat", T, dz=-.014, envers=True, rangs=(0, 3.), pas=1.6); B.bute([r.p(-13.4, 0), r.p(13.4, 0), r.p(13.4, l), r.p(-13.4, l)]); B.bute([r.p(-13.4, l, -.05), r.p(13.4, l, -.05), r.p(13.4, 0, -.05), r.p(-13.4, 0, -.05)]); B.pres and [B.barre(r.p(-13.3, v, -.09), r.p(13.3, v, -.09), r.z, .09, .10, PO, 0, False) for v in (.4, 1.6, 2.55, 4.85, 6.1, 6.75)]; Hh = Halle.__new__(Halle); Hh.B = B; Hh.tc = SOMBRE; [Hh.verriere(r, *q) for q in T]
        B.loin or B.tube([r.p(-13.4, -.05, -.05), r.p(13.4, -.05, -.05)], .075, ON, 7, 0, a0=math.pi / 2, a1=1.5 * math.pi, ref=(0, 0, 1))
    B.loin or B.tube([(-13.4, 0, hr), (13.4, 0, hr)], .10, ON, 8, 0, a0=-math.pi / 2, a1=math.pi / 2, ref=(0, 0, 1))
    B.boite(SOL, -13.1, 13.1, -6.1, 6.1, -.5, 0., BU, "xXyY"); B.dalle(-13.1, -6.1, 13.1, 6.1, 0., BU, 1.3)
    def planches(r, a0, a1, h, bas=.12):                   # boards that shrank: light passes between them
        if B.loin: B.nappe(r, a0, a1, bas, h, PL); return
        n = max(1, round((a1 - a0) / .24)); q = B.r
        for i in range(n):
            u = a0 + (a1 - a0) * i / n; v = u + (a1 - a0) / n - (.022 if B.pres else 0)
            if B.pres and q.random() < .035: continue
            B.boite(r, u, v, bas + q.uniform(-.03, .03), h + q.uniform(-.06, .05), -.015, .015, PL, "xXzZY" if B.pres else "zZ", fil="y")
        [B.boite(r, a0, a1, z - .06, z + .06, -.075, -.015, PO, "xXyYz", fil="x") for z in (.6, h * .55, h - .35)]; B.bloc(r, a0, a1, 0, h, -.05, .03)
    planches(R((0, 6.14, 0), (-1, 0, 0), (0, 0, 1)), -13.0, -5.4, 2.8); planches(R((0, 6.14, 0), (-1, 0, 0), (0, 0, 1)), 3.0, 13.0, 2.8); planches(R((-13.14, 0, 0), (0, -1, 0), (0, 0, 1)), -6., 1.5, 3.3); planches(R((13.14, 0, 0), (0, 1, 0), (0, 0, 1)), -6., -1., 2.9); planches(R((0, -6.14, 0), (1, 0, 0), (0, 0, 1)), -13., -7.9, 1.15)
    # the saw: bench of iron, blade, carriage with its log, belt and motor, heap of sawdust
    B.couche = "near"; [B.ipe((-4.6, y, .52), (4.6, y, .52), up, .20, .12, PE, VERT) for y in (-.5, .5)]; [B.boite(SOL, x - .07, x + .07, y - .06, y + .06, 0, .42, PE, "xXyY", VERT) for x in (-4.2, -1.4, 1.4, 4.2) for y in (-.5, .5)]; B.pres and [B.tube([(x, -.44, .66), (x, .44, .66)], .05, FE, 8) for x in np.arange(-4.4, 4.5, .5)]; B.bloc(SOL, -4.6, 4.6, -.6, .6, 0, .72, "xXyYZ")
    n = 40 if B.pres else 14; bl = [(math.cos(2 * math.pi * i / n) * (.60 if i % 2 else .545), math.sin(2 * math.pi * i / n) * (.60 if i % 2 else .545)) for i in range(n)]
    for g in (1, -1): r = R((0, .06 * 0 + g * .006, .90), (g * -1. if 0 else g * -1, 0, 0), (0, 0, 1)); B.tri(FE, np.array([r.p(0, 0)] + [r.p(*q) for q in bl]), r.z, np.array([(0, 0)] + [(a, -b) for a, b in bl]), 0, [(0, i + 1, (i + 1) % n + 1) for i in range(n)])
    B.boite(SOL, -.35, .45, -.12, .12, 1.42, 1.62, PE, "xXyYzZ", ORANGE); B.barre((.40, .10, 1.52), (.40, .85, .9), (1, 0, 0), .06, .06, PE, VERT); B.bloc(SOL, -.6, .6, -.05, .05, .7, 1.5)
    B.tube([(-4.3, .22, .98), (-.75, .20, .98)], [.27, .25], PO, 14 if B.pres else 7); B.bloc(SOL, -4.3, -.75, -.05, .48, .7, 1.24); [B.tube([(x, .22, .98), (x - .002, .22, .98)], [.27, .01], PL, 14) for x in (-4.3,)]; B.boite(SOL, .7, 3.9, -.30, -.22, .72, 1.1, PL, "xXyYzZ", fil="x"); B.boite(SOL, .7, 3.6, .10, .40, .72, .78, PL, "xXyYzZ", fil="x")
    B.boite(SOL, -1.05, 1.05, .85, 1.6, .02, .55, PE, "xXyYZ", MACHINE); B.tube([(-.55, 1.0, .78), (-.55, 1.5, .78)], .24, PE, 14, MACHINE, bouts=True); B.tube([(.45, .80, .82), (.45, .92, .82)], .26, FE, 16, bouts=True); B.bloc(SOL, -1.1, 1.1, .8, 1.65, 0, 1.05, "xXyYZ"); B.pres and [B.tube([(-.55, .86, .78 + e * .13), (.45, .86, .82 + e * .22)], .02, TI, 4, BRUN) for e in (-1, 1)]
    r = R((1.4, -1.6, 0), (1, 0, 0), (0, 1, 0)); B.loin or B.tour((1.6, -1.5, 0), [(1.15, .0), (.85, .16), (.45, .38), (.12, .52), (0, .54)], TI, 14, OCRE); B.pres and B.tour((2.7, -1.2, 0), [(.7, 0), (.45, .14), (.1, .27), (0, .28)], TI, 12, OCRE)
    # stacks of planks with their battens, logs on the rail, table, tools
    @M
    def pile_planches(B, x, y, a, L=3.2, n=6, m=5):
        if B.loin: return
        r = sols(x, y, 0, a); w = .19
        for k in range(n):
            z = .12 + k * .085; B.pres and [B.boite(r, u - .025, u + .025, -m * w / 2, m * w / 2, z - .035, z, PO, "xXyY") for u in (-L * .4, 0, L * .4)]
            for i in range(m if B.pres else 1): e = B.r.uniform(-.06, .06); B.boite(r, -L / 2 + e, L / 2 + e, -m * w / 2 + i * w + .004, -m * w / 2 + (i + 1 if B.pres else m) * w - .004, z, z + .05, PL, "xXyYZ", fil="x")
        [B.boite(r, u - .06, u + .06, -m * w / 2, m * w / 2, 0, .10, PO, "xXyY") for u in (-L * .4, L * .4)]; B.bloc(r, -L / 2, L / 2, -m * w / 2, m * w / 2, 0, .12 + n * .085, "xXyYZ")
    pile_planches(B, -9.6, 3.4, 0, 3.6, 11); pile_planches(B, -9.6, 4.8, 0, 3.6, 7); pile_planches(B, 9.6, 3.7, 0, 4., 12); pile_planches(B, 9.6, 4.95, 0, 4., 18); pile_planches(B, 10.8, -4.4, 90, 2.6, 8); pile_planches(B, 5.4, 4.7, 0, 3., 5)
    [B.barre((x0, y, .05), (x1, y, .05), up, .07, .10, FE) for x0, x1, y in ((-12.6, -5.4, -2.0), (-12.6, -5.4, -2.95))]; B.couche = "meuble"
    for i, (y, z, rr) in enumerate(((-2.0, .37, .27), (-2.6, .38, .28), (-3.2, .36, .26), (-2.3, .86, .26), (-2.88, .85, .25))): B.tube([(-11.9 + .2 * (i % 3), y, z), (-7.2 + .25 * (i % 2), y, z)], [rr, rr * .9], PO, 13); [B.tube([(x_, y, z), (x_ + g * .002, y, z)], [q_, .01], PL, 13) for x_, g, q_ in ((-7.2 + .25 * (i % 2), 1, rr * .9), (-11.9 + .2 * (i % 3), -1, rr))]
    B.couche = "near"; B.bloc(SOL, -12., -6.9, -3.5, -1.72, 0, 1.08, "xXyYZ"); etabli(B, 6.9, -2.45, 0, 0, 2.6, .9, VERT, outils=False); etagere(B, -12.6, 4.0, 0, 90, 1.8, .45); fut(B, 12.4, 1.6, 0, ROUGE); fut(B, 12.4, 2.3, 0, BLEU); diable(B, 4.0, -4.6, 0, 200); caisse(B, -5., 4.9, 0, 0, 1.2, .8, .85, k="n4")
    r = R((0, -6.17, 0), (1, 0, 0), (0, 0, 1)); B.panneau(r, "scierie", -1.2, 4.05 if 0 else 4.12, 4.6, SOMBRE, .05); [B.lampe(x, 0, 6., 4.05, VERT, 3.0, .32, 13.) for x in (-9.2, 0., 9.2)]; B.panneau(R((7.8, -6.16, 0), (1, 0, 0), (0, 0, 1)), "casque", 0, 1.9, .42, GRIS, .02); B.panneau(R((-2.6, -6.16, 0), (1, 0, 0), (0, 0, 1)), "fumer", 0, 1.9, .42, GRIS, .02)
    [B.au_sol(*q, .004) for q in (("huile1", 3.4, 2., 2.4, 2., 20), ("huile2", -3.4, 2.4, 2.6, 1.8, 0), ("fissure", 9.6, .4, 3.6, 2.4, 30), ("fissure2", -6.2, -4.6, 3., 2.4, 200), ("pneus", 5.4, 1., 7., 1., 4))]; B.au_sol("huile1", -4.6, -4.7, 3.4, 2.2, 0, .006, .004, "ind_flaque")
# ---------- toll ----------
def peage(B):
    """Toll of the pass: a canopy of steel over two roads, four islands, glass booths, barriers, signals."""
    B.dedans.append((-5.3, -10.5, 5.3, 10.5, .5, 5.8)); Yi = (-9.1, -5.75 if 0 else -5.55, 0, 0); YI = (-9.05, -5.7, 0, 0); ISL = PEY
    for k, y in enumerate(ISL):
        B.boite(SOL, -6.5, 6.5, y - .80, y + .80, -.4, .17, BE, "xXyYZ", ch=0); B.bloc(SOL, -6.5, 6.5, y - .80, y + .80, -.4, .17, "xXyYZ")
        if not B.loin:
            for e in (-1, 1): B.boite(SOL, *sorted((e * 6.5, e * 6.15)), y - .74, y + .74, .17, .82, PE, "xXyYZ", JAUNE); f = R((e * 6.505, y, 0), (0, e, 0), (0, 0, 1)); B.signe(f, "raies", -.70, .70, .22, .62, .004); B.bloc(SOL, *sorted((e * 6.5, e * 6.15)), y - .74, y + .74, .17, .82, "xXyYZ"); B.signe(R((0, y + e * .801, 0), (-e, 0, 0), (0, 0, 1)), "raies", -6.4, -4.6, -.0, .15, .002)
        for x in (-4.6, 4.6): B.boite(SOL, x - .16, x + .16, y - .16, y + .16, .17, 5.8, PE, "xXyY", CREME); B.boite(SOL, x - .24, x + .24, y - .24, y + .24, .17, 1.0, PE, "xXyYZ", JAUNE); B.platine(R((x, y, .17), (1, 0, 0), (0, 1, 0)), .62, .62, .03, PE, SOMBRE); B.bloc(SOL, x - .22, x + .22, y - .22, y + .22, .17, 5.8, "xXyY"); B.pres and [B.barre((x, y, 5.0), (x + e * .8, y, 5.76), (0, 1, 0), .09, .09, PE, CREME) for e in (-1, 1)]
        # booth
        x0, x1, y0, y1, z = -1.32, 1.32, y - .60, y + .60, .17; B.bloc(SOL, x0, x1, y0, y1, z, 2.66); B.loin and B.boite(SOL, x0, x1, y0, y1, z, 2.6, PE, "xXyYZ", BLEU)
        if not B.loin:
            for r, a0, a1 in ((R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), (R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), (R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), (R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0)):
                B.boite(r, a0, a1, z, 1.12, -.05, 0, PE, "xXyYzZ", BLEU); B.boite(r, a0, a1, 1.12, 1.17, -.07, .06, FE, "xXyYzZ"); n = max(1, round((a1 - a0) / .85)); [B.boite(r, a0 + (a1 - a0) * i / n - .025, a0 + (a1 - a0) * i / n + .025, 1.17, 2.5, -.05, 0, PE, "xXzZ", SOMBRE) for i in range(n + 1)]; B.face(r, [(a0, 1.17, -.025), (a1, 1.17, -.025), (a1, 2.5, -.025), (a0, 2.5, -.025)], VE)
            B.boite(SOL, x0 - .16, x1 + .16, y0 - .16, y1 + .16, 2.5, 2.66, PE, "xXyYzZ", CREME); pupitre(B, .1, y + .05, z, 0, .9, GRIS, bute=False) if 0 else None; B.boite(SOL, -.9, .9, y0 + .05, y0 + .35, .95, 1.0, PL, "xXyYzZ"); chaise(B, .1, y + .12, z, 180); B.lampes.append((0, y, 2.38, (1.0, .8, .55), 5., False)); B.pres and B.tour((0, y, 2.49), [(0, -.07), (.10, -.05), (.12, 0)], LA_, 8); B.signe(R((0, y0 - .003, 0), (1, 0, 0), (0, 0, 1)), f"n{k + 1}", -.18, .18, .40, .95, .004); B.signe(R((0, y1 + .003, 0), (-1, 0, 0), (0, 0, 1)), f"n{k + 1}", -.18, .18, .40, .95, .004)
            # barrier, signal, ticket post
            e = 1 if k % 2 == 0 else -1; b = (2.55, y + .25 * e); B.boite(SOL, b[0] - .16, b[0] + .16, b[1] - .16, b[1] + .16, .17, 1.15, PE, "xXyYZ", ORANGE); lev = True; p1 = (b[0], b[1] + e * (.35 if lev else 2.9), 3.75 if lev else 1.0); B.barre((b[0], b[1], 1.0), p1, (1, 0, 0), .05, .11, PE, CREME); L = np.linalg.norm(V3(*p1) - V3(b[0], b[1], 1.0)); d_ = N3(V3(*p1) - V3(b[0], b[1], 1.0)); [B.barre(V3(b[0], b[1], 1.0) + d_ * (.35 + i * .8), V3(b[0], b[1], 1.0) + d_ * (.75 + i * .8), (1, 0, 0), .056, .116, PE, ROUGE) for i in range(int((L - .3) / .8))]; B.bloc(SOL, b[0] - .16, b[0] + .16, b[1] - .16, b[1] + .16, .17, 1.15, "xXyYZ"); lev or B.bloc(SOL, b[0] - .04, b[0] + .04, *sorted((b[1], p1[1])), .92, 1.08, "xXyYzZ")
            B.boite(SOL, -2.6, -2.25, y - .15, y + .15, .17, 1.45, PE, "xXyYZ", BLEU); B.boite(SOL, -2.62, -2.23, y - .17, y + .17, 1.45, 1.52, PE, "xXyYzZ", CREME); B.bloc(SOL, -2.6, -2.25, y - .15, y + .15, .17, 1.5, "xXyYZ"); B.tube([(3.4, y, .17), (3.4, y, 2.6)], .045, PE, 8, SOMBRE); B.boite(SOL, 3.33, 3.5, y - .16, y + .16, 2.05, 2.75, PE, "xXyYzZ", NOIR); f = R((3.33, y, 0), (0, -1, 0), (0, 0, 1)); B.tube([f.p(0, 2.24, .0), f.p(0, 2.24, .02)], .09, LA_, 10) if k in (0, 3) else B.tube([f.p(0, 2.55, .0), f.p(0, 2.55, .02)], .09, PE, 10, ROUGE)
    # canopy: beams, tray of sheet, lit ceiling lamps, letters on the edge, gutter
    for x in (-4.6, 4.6): B.ipe((x, -10.4, 5.62), (x, 10.4, 5.62), (0, 0, 1), .36, .18, PE, CREME)
    if not B.loin: [B.ipe((-5.3, y, 5.78), (5.3, y, 5.78), (0, 0, 1), .20, .12, PE, CREME) for y in np.linspace(-10.3, 10.3, 9)]; B.nappe(R((0, 0, 5.90), (0, 1, 0), (-1, 0, 0)), -10.6, 10.6, -5.4, 5.4, TO, CREME, "plat", envers=True, rangs=(-5.4, 0), pas=2.)
    B.nappe(R((0, 0, 6.05), (0, 1, 0), (-1, 0, 0)), -10.7, 10.7, -5.5, 5.5, ON, 0, "onde", rangs=(-5.5,)); B.bute([(-5.5, -10.7, 6.45), (5.5, -10.7, 6.45), (5.5, 10.7, 6.45), (-5.5, 10.7, 6.45)]); B.bute([(-5.5, 10.7, 5.75), (5.5, 10.7, 5.75), (5.5, -10.7, 5.75), (-5.5, -10.7, 5.75)])
    for r, a in ((R((0, -10.7, 0), (1, 0, 0), (0, 0, 1)), 5.5), (R((0, 10.7, 0), (-1, 0, 0), (0, 0, 1)), 5.5), (R((5.5, 0, 0), (0, 1, 0), (0, 0, 1)), 10.7), (R((-5.5, 0, 0), (0, -1, 0), (0, 0, 1)), 10.7)): B.boite(r, -a, a, 5.72, 6.55, -.06, 0, PE, "xXyYzZ", CREME); B.boite(r, -a, a, 5.72, 5.86, 0, .02, PE, "yYZ", BLEU); B.bloc(r, -a, a, 5.72, 6.55, -.06, 0); a > 6 and B.panneau(r, "peage", 0, 6.36 if 0 else 6.75, 7.2, SOMBRE, .06, False)
    for y in ((ISL[0] + ISL[1]) / 2, 0., (ISL[2] + ISL[3]) / 2):
        for x in (-2.6, 2.6): B.lampes.append((x, y, 5.5, (3.6, 2.9, 2.0), 11., True)); B.loin or B.boite(SOL, x - .55, x + .55, y - .12, y + .12, 5.60, 5.70, PE, "xXyYZ", GRIS); B.loin or B.face(R((x, y, 5.598), (1, 0, 0), (0, -1, 0)), [(-.5, -.09, 0), (.5, -.09, 0), (.5, .09, 0), (-.5, .09, 0)], LA_)
    if B.pres: caisse(B, -4.0, ISL[1] + .0, .17, 0, .8, .5, .5, couche="near") if 0 else None; mur_sacs(B, [(-6.4, ISL[2] + 1.0), (-6.4, ISL[2] + 2.6)], .95, 0, couche="near") if 0 else None
PEY = (-8.9, -4.1, 4.1, 8.9)
# ---------- tanks, silos, stack, pipe bridge ----------
def silo(B, t=0, num=1):
    """A bin of ribbed rings, cone roof, ladder in its cage, chute at the foot."""
    n = 28 if B.pres else 12; B.boite(SOL, -2.7, 2.7, -2.7, 2.7, -1.5, .25, BE, "xXyYZ"); rr = 2.3; Zr = np.linspace(.25, 10.2, 9)
    for i in range(8):
        z0, z1 = Zr[i], Zr[i + 1]; m = 4 if B.pres else 1; pr = [];
        for k in range(m * 2 + 1 if B.pres else 2): z = z0 + (z1 - z0) * k / ((m * 2) if B.pres else 1); pr.append((rr + (.022 if k % 2 else 0) if B.pres else rr, z))
        B.tour((0, 0, 0), pr, ON, n); B.tour((0, 0, 0), [(rr + .015, z1 - .05), (rr + .05, z1 - .04), (rr + .05, z1 + .03), (rr + .015, z1 + .04)], PE, n, GRIS) if not B.loin else None
    B.tour((0, 0, 0), [(rr + .12, 10.18), (rr + .12, 10.24), (.35, 11.45), (.35, 11.6), (0, 11.62)], ON, n); 
    if B.pres: [B.barre((math.cos(a) * (rr + .03), math.sin(a) * (rr + .03), .25), (math.cos(a) * (rr + .03), math.sin(a) * (rr + .03), 10.2), (math.cos(a), math.sin(a), 0), .07, .06, PE, GRIS, False) for a in np.arange(10) * .6283 + .3]
    x = 0.; y = -rr - .12
    if not B.loin:
        [B.tube([(x + e, y, .35), (x + e, y, 11.0)], .02, PE, 5, JAUNE) for e in (-.22, .22)]; B.pres and [B.tube([(x - .22, y, z), (x + .22, y, z)], .012, PE, 4, JAUNE) for z in np.arange(.6, 10.9, .32)]; B.pres and [B.tube([(x + math.cos(h) * .36, y - .32 + math.sin(h) * .36 - .04, z) for h in np.linspace(2.5, 6.92, 8)], .012, PE, 4, JAUNE) for z in np.arange(2.6, 11., .8)]; B.pres and [B.tube([(x + math.cos(h) * .36, y - .36 + math.sin(h) * .36, 2.6), (x + math.cos(h) * .36, y - .36 + math.sin(h) * .36, 10.8)], .010, PE, 4, JAUNE) for h in (3.6, 4.71, 5.8)]
        f = R((0, -rr - .03, 0), (1, 0, 0), (0, 0, 1)); B.signe(f, f"n{num}", .55, 1.35, 5.6, 6.8, .0) if 0 else None; r = R((math.cos(-1.05) * (rr + .06), math.sin(-1.05) * (rr + .06), 0), (math.sin(1.05), math.cos(1.05), 0), (0, 0, 1)); B.signe(r, f"n{num}", -.42, .42, 6.2, 7.45, .02); B.signe(r, "raies", -.8, .8, 1.0, 1.2, .02)
        B.boite(SOL, 1.5, 2.65, -.55, .55, .25, 1.35, PE, "xXyYZ", ORANGE); B.tuyau([(2.1, 0, 1.35), (2.1, 0, 2.2), (3.2, 0, 2.2)], .14, PE, ORANGE)
    A = np.linspace(0, 2 * math.pi, 13); q = lambda a, r_, z: (math.cos(a) * r_, math.sin(a) * r_, z); [B.bute([q(a, rr, .25), q(b, rr, .25), q(b, rr, 10.2), q(a, rr, 10.2)]) for a, b in zip(A[:-1], A[1:])]; [B.bute([q(a, rr, 10.2), q(b, rr, 10.2), (0, 0, 11.6)]) for a, b in zip(A[:-1], A[1:])]; B.bloc(SOL, -2.7, 2.7, -2.7, 2.7, -1.5, .25, "xXyYZ"); B.bloc(SOL, 1.5, 2.65, -.55, .55, .25, 1.35, "xXyYZ")
def cheminee(B):
    """31 m of brick, belts of iron, crown with its ladder, soot."""
    n = 24 if B.pres else 10; H = 31.; rz = lambda z: 1.9 - .68 * (z - 1.2) / (H - 1.2); B.boite(SOL, -2.6, 2.6, -2.6, 2.6, -1.5, 1.2, BE, "xXyYZ", ch=0); B.boite(SOL, -2.2, 2.2, -2.2, 2.2, 1.2, 1.5, BE, "xXyYZ")
    A = np.linspace(0, 2 * math.pi, n + 1); Zs = np.linspace(1.2, H - 1.2, 15 if B.pres else 4); m = n + 1; Pp, N, U, X = [], [], [], []
    for z in Zs: r_ = rz(z); Pp += [(math.cos(a) * r_, math.sin(a) * r_, z) for a in A]; N += [(math.cos(a), math.sin(a), .02) for a in A]; U += [(a * 1.6 / 2, -z / 2) for a in A]
    X = [q for i in range(len(Zs) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]; B.tri(BR, np.array(Pp), np.array(N), np.array(U), 0, X); r1 = rz(H - 1.2); B.tour((0, 0, 0), [(r1, H - 1.2), (r1 + .14, H - 1.1), (r1 + .22, H - .7), (r1 + .22, H - .35), (r1 + .10, H - .3), (r1 + .10, H), (r1 - .22, H), (r1 - .25, H - 2.)], BR, n)
    if not B.loin: [B.tour((0, 0, 0), [(rz(z) + .01, z - .07), (rz(z) + .035, z - .065), (rz(z) + .035, z + .065), (rz(z) + .01, z + .07)], FE, n) for z in np.arange(3.6, H - 1.4, 2.7)]
    [B.tour((0, 0, 0), [(rz(z0) + .012, z0), (rz(z1) + .012, z1)], PE, n, ROUGE) for z0, z1 in ((24.6, 26.0), (27.6, 29.0))]
    if not B.loin:
        P0, P1 = V3(rz(1.5) + .16, 0, 1.6), V3(rz(30.5) + .30, 0, 31.2); [B.tube([P0 + V3(0, e, 0), P1 + V3(0, e, 0)], .02, PE, 5, SOMBRE) for e in (-.22, .22)]; B.pres and [B.tube([P0 + (P1 - P0) * f + V3(0, -.22, 0), P0 + (P1 - P0) * f + V3(0, .22, 0)], .012, PE, 4, SOMBRE) for f in np.linspace(.01, .99, 84)]; B.tube([(-r1 - .1, 0, H - .5), (-r1 - .1, 0, H + 1.6)], .02, FE, 5); B.tube([(-r1 - .1, 0, H - .5), (-1.95, 0, 1.3)], .012, FE, 4)
        d = R((0, -2.02, 0), (1, 0, 0), (0, 0, 1)); B.boite(d, -.5, .5, 1.5, 2.7, -.25, .12, PQ, "xXyYZ"); B.boite(d, -.62, .62, 2.7, 2.85, -.2, .16, FE, "xXyYZ"); B.panneau(R((0, -2.6, 0), (1, 0, 0), (0, 0, 1)), "corvanne", 0, .55, 3.0, SOMBRE, .03); B.panneau(R((0, 2.6, 0), (-1, 0, 0), (0, 0, 1)), "tension", 0, .6, .7, GRIS, .03)
    A = np.linspace(0, 2 * math.pi, 13); q = lambda a, z: (math.cos(a) * rz(z), math.sin(a) * rz(z), z); [B.bute([q(a, z0), q(b, z0), q(b, z1), q(a, z1)]) for a, b in zip(A[:-1], A[1:]) for z0, z1 in ((1.2, 14.), (14., 31.))]; B.bute([q(a, 31.) for a in A[:-1]]); B.bloc(SOL, -2.6, 2.6, -2.6, 2.6, -1.5, 1.2, "xXyYZ"); B.bloc(SOL, -.5, .5, -2.14, -1.5, 1.2, 2.8, "xXyYZ")
def citerne(B, t=CREME, num=1):
    """A great tank of plates, stairs that wind round it to the roof, railing, pipes and valve. Same stairs as before."""
    n = 40 if B.pres else 16; r0 = 6.; H = 8.55; B.tour((0, 0, 0), [(6.7, -1.4), (6.7, .28), (6.68, .30), (0, .30)], BE, n); A = np.linspace(0, 2 * math.pi, n + 1); m = n + 1; Zs = (.3, 2.35, 4.4, 6.45, H) if not B.loin else (.3, H); Pp, N, U = [], [], []
    for z in Zs: Pp += [(math.cos(a) * r0, math.sin(a) * r0, z) for a in A]; N += [(math.cos(a), math.sin(a), 0) for a in A]; U += [(a * r0 / 2.5, -z / 2.5) for a in A]
    B.tri(PE if t else PQ, np.array(Pp), np.array(N), np.array(U) * (2.5 / COTE[PE]), t, [q for i in range(len(Zs) - 1) for j in range(n) for q in ((i * m + j, i * m + j + 1, (i + 1) * m + j + 1), (i * m + j, (i + 1) * m + j + 1, (i + 1) * m + j))]); B.tour((0, 0, 0), [(r0 + .12, H - .02), (r0 + .12, H + .06), (3., H + .62), (0, H + .80)], PE, n, t); B.tour((0, 0, 0), [(r0 + .015, 6.6), (r0 + .015, 7.7)], PE, n, ROUGE)
    if not B.loin: [B.tour((0, 0, 0), [(r0, z - .05), (r0 + .035, z - .045), (r0 + .035, z + .045), (r0, z + .05)], PE, n, t) for z in Zs[1:-1]]; B.pres and [B.barre((math.cos(a) * (r0 + .012), math.sin(a) * (r0 + .012), .3), (math.cos(a) * (r0 + .012), math.sin(a) * (r0 + .012), H), (math.cos(a), math.sin(a), 0), .05, .025, PE, t, False) for a in np.arange(12) * .5236 + .2]
    r = R((0, -r0 - .02, 0), (1, 0, 0), (0, 0, 1)); q = lambda a, rr, z: V3(math.cos(a) * rr, math.sin(a) * rr, z)
    for a_, w in ((math.radians(-52), 1.5), (math.radians(150), 1.5)): f = R(q(a_, r0 + .03, 0), (-math.sin(a_), math.cos(a_), 0), (0, 0, 1)); B.signe(f, f"n{num}", -.55, .55, 3.2 if 0 else 4.4 - .4, 5.6, .04); B.signe(f, "fumer", 1.4, 2.1, 1.3, 2.0, .06)
    for a_, k, w, z0, z1 in ((.3, "rouille1", 1.4, 3.2, 6.5), (1.9, "rouille2", 1.0, 2.2, 4.4), (-2.6, "rouille1", 1.6, 4.6, 8.4), (2.6, "noir", 1.4, 5., 8.5)): f = R(q(a_, r0 + .02, 0), (-math.sin(a_), math.cos(a_), 0), (0, 0, 1)); B.signe(f, k, -w / 2, w / 2, z0, z1, .05)
    # winding stairs, from -98 degrees, 34 steps of 24.4 cm, up to the edge of the roof
    a0, da, ns, dz = math.radians(-101.), math.radians(6.62), 34, .2442; r1, r2 = 6.05, 7.02
    for i in range(ns):
        a, b, z = a0 + i * da, a0 + (i + 1) * da, .30 + (i + 1) * dz
        if B.loin: continue
        Q = [q(a, r1, z), q(a, r2, z), q(b + .01, r2, z), q(b + .01, r1, z)]; 
        if B.pres or i % 2 == 0:
            B.tri(LM, np.array(Q), (0, 0, 1), np.array([(p[0], -p[1]) for p in Q])); B.pres and B.tri(PE, np.array([q(a, r1, z - .16), q(a, r2, z - .16), q(a, r2, z), q(a, r1, z)]), N3(V3(math.sin(a), -math.cos(a), 0)), np.array([(0, 0), (.5, 0), (.5, -.1), (0, -.1)]), SOMBRE); B.tri(LM, np.array(Q)[::-1] - [0, 0, .03], (0, 0, -1), np.array([(p[0], -p[1]) for p in Q[::-1]]))
    for i in range(0, ns, 1): a, b = a0 + i * da, a0 + (i + 1) * da; z0, z1 = .30 + i * dz, .30 + (i + 1) * dz; B.bute([q(a, r1 - .05, z0), q(a, r2, z0), q(b, r2, z1), q(b, r1 - .05, z1)]); B.bute([q(b, r1 - .05, z1 - .2), q(b, r2, z1 - .2), q(a, r2, z0 - .2), q(a, r1 - .05, z0 - .2)]); [B.bute([q(a, r2, z0), q(b, r2, z1), q(b, r2, z1 + 1.05), q(a, r2, z0 + 1.05)][::g]) for g in (1, -1)]
    if not B.loin:
        L = [q(a0 + i * da, r2 + .01, .30 + i * dz) for i in range(ns + 1)]; B.tube([p + V3(0, 0, 1.05) for p in L[::1 if B.pres else 3]], .024, PE, 6, JAUNE); B.tube([p + V3(0, 0, .02) for p in L[::1 if B.pres else 3]], [.06] * len(L[::1 if B.pres else 3]), PE, 4, SOMBRE); B.pres and (B.tube([p + V3(0, 0, .55) for p in L], .015, PE, 5, JAUNE), [B.tube([p, p + V3(0, 0, 1.05)], .019, PE, 5, JAUNE) for p in L[::2]], [B.barre(q(a0 + i * da, r1 - .05, .25 + i * dz), q(a0 + i * da, r2, .25 + i * dz), (0, 0, 1), .06, .08, PE, SOMBRE, False) for i in range(2, ns + 1, 4)])
    # top landing, railing round the roof with its gap
    ae = a0 + ns * da; zl = .30 + ns * dz; Q = [q(ae - .02, 5.6, zl), q(ae - .02, r2, zl), q(ae + .19, r2, zl), q(ae + .19, 5.6, zl)]; B.loin or (B.tri(LM, np.array(Q), (0, 0, 1), np.array([(p[0], -p[1]) for p in Q])), B.tri(LM, np.array(Q)[::-1] - [0, 0, .05], (0, 0, -1), np.array([(p[0], -p[1]) for p in Q[::-1]]))); B.bute(Q); B.bute([p - V3(0, 0, .1) for p in Q[::-1]]); B.garde([q(ae, r2, zl), q(ae + .19, r2, zl), q(ae + .19, 6.0, zl)], 1.05, JAUNE)
    G = [q(ae + .20 + (2 * math.pi - .27) * i / 30, 5.85, H + .10) for i in range(31)]; B.loin or (B.tube([p + V3(0, 0, 1.05) for p in G], .024, PE, 6, JAUNE), B.pres and B.tube([p + V3(0, 0, .55) for p in G], .015, PE, 5, JAUNE), B.pres and [B.tube([p, p + V3(0, 0, 1.05)], .019, PE, 5, JAUNE) for p in G]); [[B.bute([a, b, b + V3(0, 0, 1.05), a + V3(0, 0, 1.05)][::g]) for g in (1, -1)] for a, b in zip(G[:-1], G[1:])]
    if not B.loin: B.tour((2.2, 1.4, H + .5), [(.42, 0), (.42, .22), (.5, .23), (.5, .28), (0, .30)], PE, 16, GRIS); B.tour((-1.6, -1.9, H + .45), [(.10, 0), (.10, .7), (.22, .72), (.16, .84), (0, .9)], PE, 10, GRIS); B.lampes.append((*q(ae, 6.6, zl + 2.), (.9, .7, .45), 6., False))
    A2 = np.linspace(0, 2 * math.pi, 25); [B.bute([q(a, r0, .3), q(b, r0, .3), q(b, r0, H), q(a, r0, H)]) for a, b in zip(A2[:-1], A2[1:])]; [B.bute([q(a, r0 + .1, H + .04), q(b, r0 + .1, H + .04), (0, 0, H + .80)]) for a, b in zip(A2[:-1], A2[1:])]; [B.bute([q(a, 6.7, .3), q(b, 6.7, .3), (0, 0, .3)]) for a, b in zip(A2[:-1], A2[1:])]; [B.bute([q(a, 6.7, -1.4), q(b, 6.7, -1.4), q(b, 6.7, .3), q(a, 6.7, .3)]) for a, b in zip(A2[:-1], A2[1:])]
    # foot of the stairs: a step of concrete; outlet pipe with its wheel
    p = q(a0 - .10, 6.9, 0); B.boite(sols(p[0], p[1], 0, math.degrees(a0) + 90), -.75, .35, -.55, .5, -.4, .30, BE, "xXyYZ"); r_ = sols(p[0], p[1], 0, math.degrees(a0) + 90); B.bute([r_.p(-1.6, -.55, -.05), r_.p(-1.6, .5, -.05), r_.p(-.7, .5, .30), r_.p(-.7, -.55, .30)][::-1]); B.bute([r_.p(-.7, -.55, .30), r_.p(.4, -.55, .30), r_.p(.4, .5, .30), r_.p(-.7, .5, .30)]); B.loin or B.boite(R(r_.p(-1.35, 0, .0), N3(r_.x * .62 + V3(0, 0, .28)), r_.y), 0, .72, -.52, .48, -.10, .0, LM, "xXyYZ")
    if not B.loin: B.tuyau([(5.9, -1.6, .9), (9.3, -1.6, .9)], .24, PE, SOMBRE, 14); B.tuyau([(9.0, -1.6, .9), (9.0, -1.6, -.6)], .20, PE, SOMBRE, 12, brides=False) if 0 else None; B.tour((7.15, -1.6, 1.1), [(.16, 0), (.16, .22), (.04, .24), (.04, .55)], PE, 10, ROUGE); B.tube([(7.15 + math.cos(k) * .24, -1.6 + math.sin(k) * .24, 1.62) for k in np.linspace(0, 6.29, 17)], .02, PE, 5, ROUGE); B.boite(SOL, 8.4, 8.8, -1.95, -1.25, -.4, .66, BE, "xXyYZ")
    B.bloc(SOL, 5.9, 9.4, -1.85, -1.35, .3, 1.2, "xXyYzZ"); B.bloc(SOL, 6.9, 7.4, -1.85, -1.35, 1.2, 1.66, "xXyYZ")
def tuyaux(B):
    """Twelve metres of pipes on two portals, 6 m up, with a walkway for the fitters and lagging in tin."""
    for x in (-4.6, 4.6):
        for y in (-1.85, 1.85): B.boite(SOL, x - .32, x + .32, y - .32, y + .32, -.6, .30, BE, "xXyYZ"); B.ipe((x, y, .30), (x, y, 7.6), (1, 0, 0), .26, .18, PE, VERT); B.platine(R((x, y, .30), (1, 0, 0), (0, 1, 0)), .44, .44, .025, PE, VERT); B.bloc(SOL, x - .32, x + .32, y - .32, y + .32, -.6, .30, "xXyYZ"); B.bloc(SOL, x - .13, x + .13, y - .10, y + .10, .3, 7.6, "xXyY")
        [B.ipe((x, -1.95, z), (x, 1.95, z), (0, 0, 1), .26, .16, PE, VERT) for z in (5.82, 7.52)]; [B.barre((x, s_ * 1.75, 3.6), (x, 0, 5.68), (1, 0, 0), .10, .10, PE, VERT) for s_ in (-1, 1)]
    if not B.loin: [B.barre((-4.6, s_ * 1.85, .6 + 0), (4.6, s_ * 1.85, 5.6), (0, 1, 0), .05, .05, PE, VERT) for s_ in (-1, 1)] if 0 else None
    for y, z, r, m, t in ((-1.05, 6.48, .52, PE, JAUNE), (0., 6.40, .44, ON, 0), (1.08, 6.50, .52, PQ, 0), (-.55, 7.80, .16, PE, ROUGE), (.10, 7.80, .16, PE, VERT), (.70, 7.82, .19, PE, GRIS)):
        B.tube([(-6., y, z), (6., y, z)], r, m, 18 if B.pres else 7 if B.moyen else 5, t); B.loin or [B.tube([(x - .05, y, z), (x + .05, y, z)], r + .07, m, 16 if B.pres else 7, t) for x in (-5.9, -2., 2., 5.9)]; B.bloc(SOL, -6, 6, y - r * .8, y + r * .8, z - r * .85, z + r * .85)
        if B.pres: [B.tube([(x, y, z), (x + g * .002, y, z)], [r, .01], m, 14, t) for x, g in ((6., 1), (-6., -1))]; [B.boulon((x + .05, y + math.cos(k) * (r + .035), z + math.sin(k) * (r + .035)), (1, 0, 0), .014, FE) for x in (-2., 2.) for k in np.arange(8) * .785] if r > .3 else None
    if B.pres: B.nappe(R((0, 0, 5.98), (1, 0, 0), (0, 1, 0)), -6., 6., 1.65, 2.15, GR, 0, "plat", rangs=(1.65,), pas=1.5) if 0 else None; f = R((0, -1.05 - .53, 0), (1, 0, 0), (0, 0, 1)); B.signe(f, "fleche", -.6, .6, 6.3, 6.7, .01, tour=1); B.cable((-6, 1.7, 7.6), (6, 1.7, 7.6), .1, .03); B.signe(R((0, -.55 - .165, 0), (1, 0, 0), (0, 0, 1)), "raies", 2.6, 3.6, 7.70, 7.90, .004)
# ---------- control tower at the checkpoints and airfield ----------
def controle(B):
    """A shaft of concrete with stairs in nine flights and a glass cabin 13.5 m up, balcony, mast. The same landings as before."""
    c, ep = 3.1, .28; H = 13.56; F = dict(s=R((0, -c, 0), (1, 0, 0), (0, 0, 1)), n=R((0, c, 0), (-1, 0, 0), (0, 0, 1)), e=R((c, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-c, 0, 0), (0, -1, 0), (0, 0, 1))); B.dedans += [(-c + .1, -c + .1, c - .1, c - .1, 0, 13.3), (-3.4, -3.4, 3.4, 3.4, 13.5, 16.3)]
    B.boite(SOL, -3.9, 3.9, -3.9, 3.9, -2., .06, BE, "xXyYZ"); B.bloc(SOL, -3.9, 3.9, -3.9, 3.9, -2., .06, "xXyYZ"); SL = {k: [(-.45, .45, z, z + .75) for z in ((4.2, 7.2, 10.2) if k != "s" else (4.0, 7.0, 10.0))] for k in "snew"}
    for k, r in F.items():
        T = ([(-.78, .78, .06, 2.46)] if k == "s" else []) + SL[k]; B.nappe(r, -c, c, .06, 13.28, BE, 0, "plat", T, rangs=(.06, .6, 1.6, 3., 5., 7.6, 10.4), pas=1.2); B.loin or B.nappe(r, -c + ep, c - ep, .06, 13.28, EN_, CREME, "plat", T, dz=-ep, envers=True, rangs=(.06, 3., 6., 9.), pas=2.)
        if B.loin: [B.face(r, [(q[0], q[2], .02), (q[1], q[2], .02), (q[1], q[3], .02), (q[0], q[3], .02)], "ind_noir") for q in T]
        else: [B.tableau(r, *q, ep, BE) for q in T]; [B.fenetre(r, *q, 2, 1, t=GRIS, prof=.14, casse=0, ep=.05) for q in SL[k]]; [B.boite(r, u - .22, u + .22, .06, 13.28, 0, .12, BE, "xXZ") for u in (-c + .22, c - .22)]; [B.boite(r, -c, c, z, z + .10, 0, .05, BE, "yYZ") for z in (3.0, 6.0, 9.0, 12.0)]
        B.bloc(r, -c, c, 2.46, 13.28, -ep, .0); [B.bloc(r, *q, .06, 2.46, -ep, 0, "xXyYzZ") for q in (((-c, -.78), (.78, c)) if k == "s" else ((-c, c),))]; B.signe(r, "noir", -2.4, -.9, 9.0, 13.2, .006); B.signe(r, "rouille1", .9, 2.3, 10.4, 13.2, .006)
    B.cadre(F["s"], -.78, .78, .06, 2.46, .10, .07, PE, SOMBRE); B.boite(F["s"], -1.2, 1.2, 2.75, 2.88, 0, 1.1, BE, "xXyYzZ"); B.hublot(F["s"], 1.3, 2.3); B.panneau(F["s"], "zone", 0, 3.5, 3.2, GRIS, .06); [B.panneau(F[k], "camp", 0, 12.55, 5.0, SOMBRE, .13) for k in "sn"]; B.porte(F["s"], -.78, .78, .06, 2.44, OLIVE, 105, 1, cadre=False)
    # flights and landings
    for i in range(9):
        z = .06 + 1.5 * i; w_ = i % 2 == 0; x = -1.35 if w_ else 1.35
        if not B.loin: B.escalier((x, -1.9 if w_ else 1.9, z), (0, 1) if w_ else (0, -1), 3.1, 1.5, 1.25, JAUNE, SOMBRE, marche=.19, gardes=(0, 1) if w_ else (0, 1), dessous=i == 0)
        zl = z + 1.5
        if i < 8 and not B.loin: y0, y1 = (1.2, 2.8) if w_ else (-2.8, -1.2); B.tablier(-2.8, y0, 2.8, y1, zl, LM, t=SOMBRE); f_ = 1.2 if w_ else -1.2; B.garde([(-.68, f_, zl), (.68, f_, zl)], 1.05, JAUNE)
    # cabin floor with its stairwell, balcony, windows that lean outwards, roof, mast
    b = 4.4; T = (-2.05, 2.05, -2.8, .05); T2 = (-2.05, -.68, .05, 1.22); r = R((0, 0, H), (1, 0, 0), (0, 1, 0)); B.nappe(r, -b, b, -b, b, LM if not B.loin else BE, 0, "plat", [T, T2], rangs=tuple(np.linspace(-b, b, 8)), pas=1.3); B.nappe(R((0, 0, 13.26), (1, 0, 0), (0, 1, 0)), -b, b, -b, b, EN_, CREME, "plat", [T, T2], envers=True, rangs=tuple(np.linspace(-b, b, 5)), pas=2.2)
    for x0, x1, y0, y1 in ((-b, b, -b, -2.8), (-b, b, 1.22, b), (-b, -2.05, -2.8, 1.22), (2.05, b, -2.8, 1.22), (-.68, 2.05, .05, 1.22)): B.bute([(x0, y0, H), (x1, y0, H), (x1, y1, H), (x0, y1, H)]); B.bute([(x0, y1, 13.26), (x1, y1, 13.26), (x1, y0, 13.26), (x0, y0, 13.26)])
    for q in ([(-2.05, -2.8), (2.05, -2.8)], [(2.05, -2.8), (2.05, .05)], [(2.05, .05), (-.68, .05)], [(-.68, .05), (-.68, 1.22)], [(-.68, 1.22), (-2.05, 1.22)], [(-2.05, 1.22), (-2.05, -2.8)]): B.loin or B.barre((*q[0], 13.41), (*q[1], 13.41), (0, 0, 1), .05, .30, PE, SOMBRE)
    B.garde([(-.68, 1.22, H), (-.68, .05, H), (2.05, .05, H), (2.05, -2.8, H), (-2.05, -2.8, H), (-2.05, 1.22, H)], 1.0, JAUNE)
    for r in (R((0, -b, 0), (1, 0, 0), (0, 0, 1)), R((0, b, 0), (-1, 0, 0), (0, 0, 1)), R((b, 0, 0), (0, 1, 0), (0, 0, 1)), R((-b, 0, 0), (0, -1, 0), (0, 0, 1))): B.boite(r, -b, b, 13.24, 13.58, -.05, .03, PE, "xXyYZ", CREME); B.garde([r.p(-b + .05, H, -.05), r.p(b - .05, H, -.05)], 1.05, JAUNE)
    d = 3.45
    for k, r in dict(s=R((0, -d, 0), (1, 0, 0), (0, 0, 1)), n=R((0, d, 0), (-1, 0, 0), (0, 0, 1)), e=R((d, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((-d, 0, 0), (0, -1, 0), (0, 0, 1))).items():
        P_ = [(-.55, .55)] if k == "n" else []; X = [-d, *[v for q in P_ for v in q], d]
        for i in range(0, len(X), 2): B.boite(r, X[i], X[i + 1], H, 14.50, -.10, 0, PE, "xXyYzZ", CREME); B.bloc(r, X[i], X[i + 1], H, 16.3, -.10, 0)
        B.boite(r, -d, d, 16.10, 16.32, -.12, .04, PE, "xXyYzZ", CREME); n = 6; [B.boite(r, -d + 2 * d * i / n - .035, -d + 2 * d * i / n + .035, 14.5, 16.1, -.09, -.01, PE, "xXzZ", SOMBRE) for i in range(n + 1)]; B.loin and B.face(r, [(-d, 14.5, 0), (d, 14.5, 0), (d, 16.1, 0), (-d, 16.1, 0)], "ind_noir")
        for i in range(n):
            a0, a1 = -d + 2 * d * i / n + .035, -d + 2 * d * (i + 1) / n - .035
            if P_ and a0 < .5 and a1 > -.5: continue
            B.loin or B.face(r, [(a0, 14.5, -.05), (a1, 14.5, -.05), (a1, 16.1, -.05), (a0, 16.1, -.05)], VE)
        if P_: B.boite(r, -.6, -.55, H, 16.1, -.1, 0, PE, "xXzZ", SOMBRE); B.boite(r, .55, .6, H, 16.1, -.1, 0, PE, "xXzZ", SOMBRE); B.bloc(r, -.55, .55, 15.8, 16.3, -.1, 0)
    B.boite(SOL, -b, b, -b, b, 16.32, 16.62, PE, "xXyYzZ", CREME); [B.boite(R((*p, 0), x, (0, 0, 1)), -b, b, 16.40, 16.56, 0, .012, PE, "Z", ROUGE) for p, x in (((0, -b), (1, 0, 0)), ((0, b), (-1, 0, 0)), ((b, 0), (0, 1, 0)), ((-b, 0), (0, -1, 0)))]; B.bloc(SOL, -b, b, -b, b, 16.32, 16.62)
    B.tube([(2.6, 2.6, 16.6), (2.6, 2.6, 21.2)], .05, PE, 8, ROUGE); B.tube([(2.6, 2.6, 21.2), (2.6, 2.6, 21.4)], .09, LA_, 8); B.loin or (B.tour((-2.4, 2.4, 16.62), [(.10, 0), (.10, .6), (.18, .62), (.18, .8), (0, .84)], PE, 10, GRIS), B.boite(sols(-2.4, 2.4, 17.5, 35), -1.1, 1.1, -.08, .08, 0, .16, PE, "xXyYzZ", CREME), B.boite(SOL, .6, 1.9, -2.6, -1.4, 16.62, 17.5, PE, "xXyYZ", GRIS), [B.tube([(x, 2.6, 18.4 + k * .8), (x + 0, 3.4 - k * .1, 18.4 + k * .8)], .014, PE, 5, SOMBRE) for k, x in enumerate((2.6, 2.6, 2.6))])
    if not B.loin:
        pupitre(B, 3.02, -1.6, H, -90, 2.4, MACHINE); pupitre(B, -3.02, -1.6, H, 90, 2.0, MACHINE); table(B, 2.5, 2.2, H, 90, 1.8, .9); chaise(B, 1.6, 2.2, H, -90); B.signe(sols(2.5, 2.2, H + .765, 90), "carte", -.8, .8, -.4, .4, .003); casiers(B, -2.9, 2.6, H, 90, 2, OLIVE); B.lampes.append((.8, 0, 16.0, (2.4, 1.9, 1.3), 8., False)); B.pres and B.tour((.8, 0, 16.32), [(0, -.09), (.14, -.07), (.17, 0)], LA_, 10); [B.hublot(R((c - ep, 0, 0), (0, -1, 0), (0, 0, 1)), 0, z, f=.9, dehors=False) for z in (2.3, 5.6, 8.6, 11.6)]; caisse(B, 2.2, 2.2, .06, 0, 1., .8, .7, OLIVE, "ecusson"); extincteur(B, R((-c + ep, 0, 0), (0, 1, 0), (0, 0, 1)), 2.2, .8)
EN_ = "ind_enduit"
KU = dict(x0=-22., y0=-13., x1=22., y1=13., he=8.75, hr=12.6, tc=SOMBRE); KA = dict(x0=-20., y0=-12., x1=20., y1=12., z0=.02, he=11.1, hr=13.9, tc=JAUNE, bas=-1.2)
def acier_loin(B): halle_loin(KA, TO, GRIS, PA, FA, ens=("s", "corvanne", -4.8, 4.8, 4.3, 6.1))(B); [B.boite(SOL, x - 3.2, x + 3.2, -1.3, 1.3, 13.3, 15., PE, "xXyYZ", GRIS) for x in (-10.5, 0., 10.5)]; B.tube([(13.5, -5.95, 10), (13.5, -5.95, 15.8)], .8, PE, 6, GRIS); [B.boite(R((g * 20., 0, 0), (0, g, 0), (0, 0, 1)), a, a + .45, 0, 7.1, 0, .3, PE, "xXyYZ", JAUNE) for g in (-1, 1) for a in (-4.62, 4.18)]
def usine_loin(B): halle_loin(KU, BR, 0, PU, FU, ens=("s", "corvanne", -15.6, -8.4, 4.8, 6.2))(B); [B.tube([(x, 6., 10.5), (x, 6., 13.8)], .45, PE, 5, SOMBRE) for x in (-16.9, -8.2)]; h = Halle(B, **KU); [B.boite(h.F[c], a0, a1, .1, z1, .1, .18, TO, "xXyYZ", ROUGE) for c, a0, a1, z1 in (("s", -16.95, -14.45, 4.2), ("s", -9.6, -7.1, 4.2), ("s", 7.05, 9.55, 4.2), ("s", 14.4, 16.95, 4.2), ("e", -4.95, -2.45, 4.7), ("e", 2.4, 4.95, 4.7))]
PIECES = dict(
    usine_ind=P("usine", usine, (-22, -13, 22, 13), loin=usine_loin), hall_acier_ind=P("hall_acier", acierie, (-20, -12, 20, 12), loin=acier_loin), halle_scierie_ind=P("halle_scierie", scierie, (-13.1, -6.1, 13.1, 6.1)), halle_peage_ind=P("halle_peage", peage, (-6.5, -9.7, 6.5, 9.7)),
    **{f"silo_ind_{i}": P("silo", lambda B, i=i: silo(B, 0, i), (-2.7, -2.7, 2.7, 2.7)) for i in (1, 2, 3, 4)}, cheminee_ind=P("cheminee", cheminee, (-2.6, -2.6, 2.6, 2.6)),
    citerne_ind_1=P("citerne", lambda B: citerne(B, CREME, 1), (-6.7, -6.7, 6.7, 6.7)), citerne_ind_2=P("citerne", lambda B: citerne(B, CIEL, 2), (-6.7, -6.7, 6.7, 6.7)), citerne_ind_3=P("citerne", lambda B: citerne(B, OCRE, 3), (-6.7, -6.7, 6.7, 6.7)), tuyaux_haut_ind=P("tuyaux_haut", tuyaux, (-6, -2.1, 6, 2.1)),
    controle_ind=P("controle", controle, (-3.9, -3.9, 3.9, 3.9)),
)
