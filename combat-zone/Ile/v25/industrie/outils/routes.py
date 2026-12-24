"""What closes a road: concrete barriers, hedgehogs of steel, nests of sandbags under their net, and a whole checkpoint with its booth, its lifting bar, its lamp."""
from halles import *
from objets import *
from bases import P
def filet(B, x0, x1, y0, y1, h, nx=6, ny=5, creux=.35, poteaux=True, sol=0.):
    """A net on poles, sagging between them, held by ropes."""
    if B.loin: return
    zf = lambda x, y: h - creux * math.sin((x - x0) / (x1 - x0) * math.pi) ** 2 * math.sin((y - y0) / (y1 - y0) * math.pi) ** 2 + .06 * math.sin(x * 2.3 + y); Pp, N, U, X = [], [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1): x, y = x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny; Pp.append((x, y, zf(x, y))); N.append(N3(V3(-(zf(x + .1, y) - zf(x - .1, y)) * 5, -(zf(x, y + .1) - zf(x, y - .1)) * 5, 1))); U.append((x / 2.6, -y / 2.6))
    X = [q for j in range(ny) for i in range(nx) for a in [j * (nx + 1) + i] for q in ((a, a + 1, a + nx + 2), (a, a + nx + 2, a + nx + 1))]; B.tri(FI, np.array(Pp), np.array(N), np.array(U), 0, X)
    for x, sx in ((x0, -1), (x1, 1)):
        for y, sy in ((y0, -1), (y1, 1)):
            z = zf(x, y); B.tube([(x, y, -.4), (x, y, z + .05)], .035, PO, 7); B.bloc(SOL, x - .05, x + .05, y - .05, y + .05, 0, z, "xXyY"); B.pres and (B.tube([(x, y, z), (x + sx * .9, y + sy * .7, .05)], .009, TI, 4, OCRE), B.tube([(x + sx * .9, y + sy * .7, -.15), (x + sx * .9, y + sy * .7, .16)], .02, PO, 5))
def jersey(B, x, y, a=0, L=1.45, raie=True, z=0.):
    """A concrete road barrier, 1.1 m high, its long side along its own y."""
    r = sols(x, y, z, a); q = [(-.36, -.3), (.36, -.3), (.36, .10), (.17, .38), (.11, 1.08), (-.11, 1.08), (-.17, .38), (-.36, .10)]
    if B.loin: B.boite(r, -.3, .3, -L / 2, L / 2, 0, 1.08, BU, "xXyYZ"); return
    p0, p1 = r.p(0, -L / 2, 0), r.p(0, L / 2, 0); B.profil(p0, p1, (0, 0, 1), q, BU)
    for p, g in ((p1, 1), (p0, -1)):
        f = R(p, r.x * -g, r.z); [B.face(f, [(-a, u), (a, u), (b, v), (-b, v)], BU) for a, u, b, v in ((.36, -.3, .36, .10), (.36, .10, .17, .38), (.17, .38, .11, 1.08))]
    for g in (1, -1):
        d = R(r.p(g * .17, 0, .38), r.y * g, N3(r.z * .70 + r.x * -g * .06)); raie and B.signe(d, "raies", -L / 2 + .06, L / 2 - .06, .36, .58, .010); B.pres and B.signe(d, "noir", -L * .3, L * .1, .02, .66, .008)
    B.pres and [B.tube([r.p(u, 0, 1.06), r.p(u, 0, 1.15), r.p(u + .12, 0, 1.15), r.p(u + .12, 0, 1.06)], .012, FE, 5) for u in (-.06,)]; B.bloc(r, -.30, .30, -L / 2, L / 2, -.3, .42, "xXyYZ"); B.bloc(r, -.15, .15, -L / 2, L / 2, .42, 1.08, "xXyYZ")
def barrage(B): jersey(B, 0, 0, 0, 1.45)
def herisson(B, x, y, a=0, s=1., t=0):
    c = V3(x, y, .62 * s); g = math.radians(a); D = [N3(V3(math.cos(g), math.sin(g), .82)), N3(V3(math.cos(g + 2.094), math.sin(g + 2.094), .82)), N3(V3(math.cos(g + 4.189), math.sin(g + 4.189), .82))]
    for k, d in enumerate(D): B.ipe(c - d * .98 * s, c + d * .98 * s, (0, 0, 1), .15 * s, .13 * s, PQ if t == 0 else PE, t, .022) if not B.loin else B.barre(c - d * .98 * s, c + d * .98 * s, (0, 0, 1), .13 * s, .15 * s, PQ, t, False)
    if B.pres: B.boite(R(c - V3(0, 0, .0), (1, 0, 0), (0, 0, 1)), -.13, .13, -.13, .13, -.13, .13, FE, "xXyYzZ")
    B.bloc(SOL, x - .42 * s, x + .42 * s, y - .42 * s, y + .42 * s, 0, 1.15 * s, "xXyYZ")
def herissons(B):
    herisson(B, -2.15, .55, 12, 1.0); herisson(B, .1, -.35, 50, 1.05); herisson(B, 2.4, .5, 85, .95)
    if B.pres:                                            # a roll of barbed wire laid between them
        for x0, x1, y0, y1 in ((-2.9, 3.1, .35, .35),): n = 150; B.tube([(x0 + (x1 - x0) * i / n, y0 + .25 * math.cos(i * .62) + .12 * math.sin(i * .05), .30 + .26 * math.sin(i * .62)) for i in range(n + 1)], .007, FE, 3)
        B.panneau(R((-.75, -.95, 0), (1, 0, 0), (0, 0, 1)), "halte", 0, 1.05, .5, GRIS, .015, False); B.tube([(-.75, -.93, -.2), (-.75, -.93, 1.3)], .02, PE, 6, SOMBRE)
def sacs_sable(B):
    """Two walls of sandbags and a third that covers the way in; a net, crates, a table."""
    k = dict(couche="near"); mur_sacs(B, [(-1.55, 3.7), (-1.55, -.85)], 1.1, 0, **k); mur_sacs(B, [(-.55, -2.0), (3.35, -2.0)], 1.1, 0, **k); mur_sacs(B, [(-2.95, -1.0), (-1.75, -3.1)], 1.1, 0, **k); mur_sacs(B, [(3.3, -1.75), (3.3, -.2)], .78, 0, **k)
    filet(B, -1.9, 3.3, -2.3, 2.6, 2.45)
    if not B.loin: table(B, 2.3, -1.15, 0, 0, 1.1, .6, .74, couche="near") if 0 else None; caisse(B, .2, -1.35, 0, 0, 1.1, .7, .55, OLIVE, "ecusson", couche="near"); caisse(B, -.85, 2.4, 0, 90, .9, .5, .42, OLIVE, couche="near"); B.pres and [coussin(B, sols(x, y, 0, a), .6, .36, .16, TI, OCRE, 3) for x, y, a in ((.8, .5, 20), (-2.2, 1.6, 70), (3.9, -2.4, 10))]; fut(B, 2.7, 1.9, 0, OLIVE, couche="near")
def poste(B, L=7.0, militaire=True):
    """The checkpoint of a road. The road runs along y, its edge at x = 0 and the other one at x = -L. Booth, bar lifted, chicane of concrete, sandbags, net, lamp."""
    t = OLIVE if militaire else BLEU; k = dict(couche="near"); B.boite(SOL, .55, 4.1, -2.1, 2.1, -1.6, .10, BE, "xXyYZ"); B.bloc(SOL, .55, 4.1, -2.1, 2.1, -1.6, .10, "xXyYZ")
    # booth 1.9 x 1.7, open doorway to the south, windows on three sides
    x0, x1, y0, y1, z = 1.0, 2.9, -.5, 1.3, .10; h = 2.45; F = dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), e=(R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0)); B.dedans.append((x0, y0, x1, y1, 0, z + h))
    for c, (r, a0, a1) in F.items():
        if B.loin: B.nappe(r, a0, a1, 0, z + h, PE, t); continue
        T = [(1.45, 2.45, z, z + 2.1)] if c == "s" else [(a0 + .15, a1 - .15, z + 1.05, z + 2.05)]; n = max(2, round((a1 - a0) / .2)); B.nappe(r, a0, a1, z, z + h, BO, t, "plat", T, rangs=(z, 1.1), pas=.9); B.nappe(r, a0, a1, z, z + h, PL, 0, "plat", T, dz=-.05, envers=True, rangs=(z, 1.1), pas=1.2); [B.tableau(r, *q, .05, BO, CREME, c != "s") for q in T]; [B.boite(r, u, u + .09, z, z + h, -.02, .03, BO, "xXZ", CREME, "y") for u in (a0, a1 - .09)]
        B.pres and [B.boite(r, a0 + (a1 - a0) * i / n - .012, a0 + (a1 - a0) * i / n + .012, z, z + (1.05 if c != "s" else h), 0, .018, BO, "xXZ", t, "y") for i in range(1, n) if c != "s" or not 1.4 < a0 + (a1 - a0) * i / n < 2.5]
        if c == "s": B.bloc(r, a0, 1.45, 0, z + h, -.06, .03); B.bloc(r, 2.45, a1, 0, z + h, -.06, .03); B.bloc(r, 1.45, 2.45, z + 2.1, z + h, -.06, .03)
        else: B.fenetre(r, *T[0], 2, 1, t=CREME, prof=.025, casse=.12, appui=BO, ep=.04); B.bloc(r, a0, a1, 0, z + h, -.06, .03)
    for sg in (-1, 1): yc = (y0 + y1) / 2; l = math.hypot(1.25, .5); r = R((1.95, yc + sg * 1.25, z + h - .02), (-sg, 0, 0), N3(V3(0, -sg * 1.25, .5))); B.nappe(r, -1.3, 1.3, 0, l, ON, 0, "onde", rangs=(0,)); B.loin or B.nappe(r, -1.3, 1.3, 0, l, PL, 0, "plat", dz=-.03, envers=True, rangs=(0,)); B.bute([r.p(-1.3, 0), r.p(1.3, 0), r.p(1.3, l), r.p(-1.3, l)])
    B.loin or [B.face(R((x, 0, 0), (0, g, 0), (0, 0, 1)), [(g * a, b) for a, b in ((y0, z + h - .02), (y1, z + h - .02), ((y0 + y1) / 2, z + h + .42))][::g], BO, t) for x, g in ((x1, 1), (x0, -1))]
    if not B.loin:
        B.boite(SOL, x0 + .06, x1 - .06, y0 + .06, y1 - .06, z, z + .015, PL, "Z"); B.boite(SOL, x0 + .06, x0 + .46, y0 + .3, y1 - .06, 1.0, 1.04, PL, "xXyYzZ"); chaise(B, 2.35, .75, z, 90, couche="near"); B.boite(SOL, x0 + .10, x0 + .38, .5, .85, 1.04, 1.28, PE, "xXyYZ", OLIVE); B.lampes.append((1.95, .4, z + 2.25, (.9, .7, .45), 5., False)); B.pres and B.tour((1.95, .4, z + 2.3), [(0, -.07), (.05, -.04), (.05, .03), (0, .05)], LA_, 8); B.bloc(SOL, x0, x0 + .46, y0 + .3, y1, .95, 1.05)
    # the lifting bar and its counterweight
    B.boite(SOL, .62, .98, -1.45, -1.05, .10, 1.10, PE, "xXyYZ", JAUNE); B.bloc(SOL, .62, .98, -1.45, -1.05, .1, 1.1, "xXyYZ"); g = math.radians(74); d = V3(-math.cos(g), 0, math.sin(g)); o = V3(.80, -1.25, 1.0); B.barre(o - d * 1.0, o + d * L * .93, (0, 1, 0), .09, .12, PE, CREME)
    if not B.loin: [B.barre(o + d * (.8 + i * 1.1), o + d * (1.35 + i * 1.1), (0, 1, 0), .098, .128, PE, ROUGE) for i in range(int((L * .93 - 1.2) / 1.1) + 1)]; B.boite(R(o - d * 1.0, (0, 1, 0), d), -.16, .16, -.2, .25, -.16, .16, FE, "xXyYzZ"); B.boite(SOL, -L - .72, -L - .52, -1.35, -1.15, -.8, .95, PE, "xXyYZ", JAUNE); B.panneau(R((.70, -1.46, 0), (1, 0, 0), (0, 0, 1)), "raies", .1, .75, .33, JAUNE, .003) if 0 else None
    # chicane, sandbags, net, lamp, sign, stove made of a drum
    for x, y, a in ((.15, -4.6, 0), (.15, -6.1, 0), (-L - .15, 3.6, 0), (-L - .15, 5.1, 0), (-L - .15, -4.0, 0)): jersey(B, x, y, a)
    mur_sacs(B, [(.75, -2.75), (3.6, -2.75)], 1.1, 0, **k); mur_sacs(B, [(4.35, -2.2), (4.35, .4)], 1.1, 0, **k); mur_sacs(B, [(-L - 1.3, 1.6), (-L - 1.3, -1.4), (-L - .5, -2.6)], 1.1, 0, **k); filet(B, .75, 4.6, -3.1, 2.4, 3.25, 5, 6, .3)
    if not B.loin:
        caisse(B, 3.55, .9, .10, 90, .9, .55, .5, OLIVE if militaire else VERT, "ecusson" if militaire else None, couche="near"); caisse(B, 3.55, -1.7, .10, 0, .9, .6, .55, OLIVE if militaire else None, couche="near"); fut(B, 3.6, -.55, .10, BRUN, couche="near"); B.tour((3.6, -.55, .96), [(.27, 0), (0, .03)], LA_, 12) if 0 else None
        p = (.45, 2.6); B.tube([(*p, -.8), (*p, 4.6)], .05, PE, 8, SOMBRE); B.bloc(SOL, p[0] - .06, p[0] + .06, p[1] - .06, p[1] + .06, 0, 4.6, "xXyY"); B.boite(R((*p, 4.5), (-1, 0, 0), N3(V3(0, .4, .9))), -.05, .5, -.22, .22, -.10, .10, PE, "xXyYzZ", GRIS); q = R((p[0] - .25, p[1] - .05, 4.42), (1, 0, 0), N3(V3(0, -.9, .4)) * 1.); B.face(R((p[0] - .25, p[1], 4.385), (1, 0, 0), (0, -1, 0)), [(-.2, -.16), (.2, -.16), (.2, .16), (-.2, .16)], LA_); B.lampes.append((p[0] - .3, p[1] - .1, 4.2, (2.2, 1.7, 1.1), 10., True))
        for y, g_ in ((-7.4, -1), (6.6, 1)): f = R((.55, y, 0), (-g_ * -1. if g_ < 0 else -1., 0, 0) if 0 else ((1, 0, 0) if g_ < 0 else (-1, 0, 0)), (0, 0, 1)); B.tube([(.55, y + (.02 if g_ < 0 else -.02), -.6), (.55, y + (.02 if g_ < 0 else -.02), 2.55)], .03, PE, 7, GRIS); B.panneau(f, "halte", 0, 2.1, .85, GRIS, .02, False); B.panneau(f, "zone" if militaire else "peage", 0, 1.42, 1.25, GRIS, .02, False); B.bloc(SOL, .51, .59, y - .04, y + .04, 0, 2.5, "xXyY")
PIECES = dict(barrage_ind=P("barrage", barrage, (-.36, -.73, .36, .73)), herissons_ind=P("herissons", herissons, (-3.2, -1.4, 3.3, 1.5)), sacs_sable_ind=P("sacs_sable", sacs_sable, (-3.2, -3.4, 3.6, 3.8)), poste_route_ind=P("(new)", poste, (-8.6, -8., 4.7, 7.)), poste_route_ind_2=P("(new)", lambda B: poste(B, 7.0, False), (-8.6, -8., 4.7, 7.)))
