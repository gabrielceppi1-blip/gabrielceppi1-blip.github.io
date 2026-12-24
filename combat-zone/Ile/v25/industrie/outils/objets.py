"""The things of the work: crates, racks, drums, sacks, benches, lockers, machines, a forklift, a travelling crane, bunks… Each stands straight, in the layer 'meuble' unless told. a in degrees."""
from kiti import *
def fr(x, y, z, a=0.):
    """Standing frame: x right, y up, z towards the south (the front) at a = 0."""
    g = math.radians(a); return R((x, y, z), (math.cos(g), math.sin(g), 0), (0, 0, 1))
def sols(x, y, z, a=0.): g = math.radians(a); return R((x, y, z), (math.cos(g), math.sin(g), 0), (-math.sin(g), math.cos(g), 0))   # lying frame, z up
def couche(l):
    def dec(f):
        def g(B, *a, **k):
            o = B.couche; B.couche = k.pop("couche", l)
            try: return f(B, *a, **k)
            finally: B.couche = o
        return g
    return dec
M = couche("meuble")
@M
def palette(B, x, y, z, a=0, w=1.2, d=.8, bute=False, simple=False):
    r = sols(x, y, z, a)
    if B.loin: return
    if B.moyen: B.boite(r, -w / 2, w / 2, -d / 2, d / 2, 0, .14, PL, "xXyYZ"); return
    if simple:
        B.boite(r, -w / 2, w / 2, -d / 2, d / 2, .11, .144, PL, "xXyYzZ", fil="x"); [B.boite(r, -w / 2, w / 2, v - .05, v + .05, 0, .11, PL, "xXyY", fil="x") for v in (-d / 2 + .05, 0, d / 2 - .05)]; return
    for i in range(3): v = -d / 2 + .05 + (d - .1) * i / 2; B.boite(r, -w / 2, w / 2, v - .05, v + .05, 0, .02, PL, "xXyYz", fil="x"); [B.boite(r, u - .06, u + .06, v - .05, v + .05, .02, .10, PL, "xXyY") for u in (-w / 2 + .06, 0, w / 2 - .06)]
    for i in range(3): u = -w / 2 + .06 + (w - .12) * i / 2; B.boite(r, u - .06, u + .06, -d / 2, d / 2, .10, .122, PL, "xXyYz", fil="y")
    for i in range(5): v = -d / 2 + .055 + (d - .11) * i / 4; B.boite(r, -w / 2, w / 2, v - .055, v + .055, .122, .144, PL, "xXyYZ", fil="x")
    if bute: B.bloc(r, -w / 2, w / 2, -d / 2, d / 2, 0, .144)
@M
def caisse(B, x, y, z, a=0, w=1.1, d=.75, h=.75, t=None, k=None, bute=True, simple=False):
    """A nailed crate with battens; k: mark painted on it."""
    r = sols(x, y, z, a); m, tt = (PL, 0) if t is None else (BO, t)
    if B.loin: return
    e = .03; b = .085
    B.boite(r, -w / 2 + e, w / 2 - e, -d / 2 + e, d / 2 - e, .02, h - e, m, "xXyYZ", tt, "z" if B.pres else None)
    if simple and B.pres:
        for f, W in ((R(r.p(0, -d / 2, 0), r.x, r.z), w), (R(r.p(0, d / 2, 0), -r.x, r.z), w)): [B.boite(f, *q, -e, 0, m, "xXyYZ", tt) for q in ((-W / 2, W / 2, 0, b), (-W / 2, W / 2, h - b, h), (-W / 2, -W / 2 + b, b, h - b), (W / 2 - b, W / 2, b, h - b))]
        if k: s_ = min(w * .5, h * .42); B.signe(R(r.p(0, -d / 2, 0), r.x, r.z), k, -s_ / 2, s_ / 2, h / 2 - s_ / 2, h / 2 + s_ / 2, -e + .006)
    elif B.pres:
        for f, W in ((R(r.p(0, -d / 2, 0), r.x, r.z), w), (R(r.p(w / 2, 0, 0), r.y, r.z), d), (R(r.p(0, d / 2, 0), -r.x, r.z), w), (R(r.p(-w / 2, 0, 0), -r.y, r.z), d)):
            for u0, u1, v0, v1 in ((-W / 2, W / 2, .0, b), (-W / 2, W / 2, h - b, h), (-W / 2, -W / 2 + b, b, h - b), (W / 2 - b, W / 2, b, h - b)): B.boite(f, u0, u1, v0, v1, -e, 0, m, "xXyYZ", tt, "x" if u1 - u0 > v1 - v0 else "y")
            if W > .6 and h > .5: B.barre(f.p(-W / 2 + b, b, -e * .5), f.p(W / 2 - b, h - b, -e * .5), f.z, b * .9, e * .8, m, tt, False)
        for u0, u1, v0, v1 in ((-w / 2, w / 2, -d / 2, -d / 2 + b), (-w / 2, w / 2, d / 2 - b, d / 2), (-w / 2, -w / 2 + b, -d / 2 + b, d / 2 - b), (w / 2 - b, w / 2, -d / 2 + b, d / 2 - b)): B.boite(r, u0, u1, v0, v1, h - e, h, m, "xXyYZ", tt, "x" if u1 - u0 > v1 - v0 else "y")
        if k: s_ = min(w * .5, h * .42); B.signe(R(r.p(0, -d / 2, 0), r.x, r.z), k, -s_ / 2, s_ / 2, h / 2 - s_ / 2, h / 2 + s_ / 2, -e + .006)
    if bute: B.bloc(r, -w / 2, w / 2, -d / 2, d / 2, 0, h, "xXyYZ")
@M
def carton(B, x, y, z, a=0, w=.6, d=.4, h=.4):
    if B.loin or B.moyen and h < .5: return
    r = sols(x, y, z, a); B.boite(r, -w / 2, w / 2, -d / 2, d / 2, 0, h, TI, "xXyYZ", OCRE); B.pres and B.boite(r, -w / 2 - .001, w / 2 + .001, -.03, .03, h - .12, h + .002, TI, "xXZ", CREME)
def pile(B, r, u, v, z, w, d, h, n, q):
    """A column of cartons in one box, its seams drawn."""
    if n < 1: return
    e = q.uniform(-.012, .012); B.boite(r, u - w / 2, u + w / 2, v - d / 2 + e, v + d / 2 + e, z, z + n * h, TI, "xXyYZ", OCRE); g = -1 if v < 0 else 1; f = R(r.p(u, v + e + g * (d / 2 + .003), z), r.x * -g, r.z)
    [B.face(f, [(-w / 2, k * h - .006), (w / 2, k * h - .006), (w / 2, k * h + .006), (-w / 2, k * h + .006)], TI, BRUN) for k in range(1, n)]; [B.face(f, [(-.03, k * h + h - .14), (.03, k * h + h - .14), (.03, k * h + h - .01), (-.03, k * h + h - .01)], TI, CREME) for k in range(n)]
@M
def fut(B, x, y, z, t=BLEU, bute=True, n=14):
    if B.loin: return
    R_ = .29; B.tour((x, y, z), [(R_ + .008, 0), (R_ + .008, .03), (R_, .035), (R_, .28), (R_ + .012, .295), (R_, .31), (R_, .57), (R_ + .012, .585), (R_, .60), (R_, .845), (R_ + .008, .85), (R_ + .008, .88), (R_ - .015, .88), (R_ - .02, .855), (0, .855)] if B.pres else [(R_, 0), (R_, .88), (0, .88)], PE, n, t)
    B.pres and B.tour((x + .15, y + .08, z + .855), [(.035, 0), (.035, .02), (0, .02)], FE, 6)
    if bute: B.bloc(SOL, x - .25, x + .25, y - .25, y + .25, z, z + .88, "xXyYZ")
def coussin(B, r, w, d, h, mat=TI, t=0, n=4, m=2, puiss=.42, simple=False):
    """A sack: a box with round sides."""
    A = np.linspace(0, 2 * math.pi, 10 if B.pres and not simple else 8 if B.pres else 6, endpoint=False); L = [(.9, .02), (1., .45), (.82, .92), (0, 1.)] if simple else [(.66, .0), (1., .30), (1., .66), (.66, .95), (.0, 1.)] if B.pres else [(.9, 0), (1., .5), (.6, 1.), (0, 1.)]; P, N, U, X = [], [], [], []; s = lambda v: math.copysign(abs(v) ** puiss, v)
    for f, z in L:
        for a in A: P.append(r.p(s(math.cos(a)) * w / 2 * f, s(math.sin(a)) * d / 2 * f, z * h)); q = V3(math.cos(a) * f, math.sin(a) * f, (z - .45) * 1.6); N.append(N3(r.x * q[0] + r.y * q[1] + r.z * q[2])); U.append((s(math.cos(a)) * w / 2 * max(f, .5) / .8, (s(math.sin(a)) * d / 2 + z * h) / .8))
    k = len(A); X = [q for i in range(len(L) - 1) for j in range(k) for q in ((i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k), (i * k + j, (i + 1) * k + (j + 1) % k, (i + 1) * k + j))]; B.tri(mat, np.array(P), np.array(N), np.array(U), t, X)
@M
def sacs(B, x, y, z, a=0, nx=2, ny=2, nz=5, w=.62, d=.40, h=.15, t=CREME, pal=True, bute=True, simple=False):
    """Sacks of grain or cement laid crosswise on a pallet."""
    if B.loin: return
    r = sols(x, y, z, a)
    if pal: palette(B, x, y, z, a, nx * w + .02, ny * d + .06); z0 = .144
    else: z0 = 0
    if B.moyen: B.boite(r, -nx * w / 2, nx * w / 2, -ny * d / 2, ny * d / 2, z0, z0 + nz * h, TI, "xXyYZ", t)
    else:
        for k in range(nz):
            for i in range(nx):
                for j in range(ny): q = B.r; coussin(B, r.a((i - (nx - 1) / 2) * w + q.uniform(-.015, .015), (j - (ny - 1) / 2) * d + q.uniform(-.012, .012), z0 + k * h * .93).rz(q.uniform(-.03, .03)), w * .99, d * .98, h, TI, t, 2 if simple else 3, simple=simple)
    if bute: B.bloc(r, -nx * w / 2, nx * w / 2, -ny * d / 2, ny * d / 2, 0, z0 + nz * h * .93, "xXyYZ")
@M
def mur_sacs(B, P, h=1.1, z=0., t=OCRE, bute=True, ep=.38):
    """A wall of sandbags along points (x, y)."""
    n = max(1, round(h / .155)); hh = h / n
    for (x0, y0), (x1, y1) in zip(P[:-1], P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0)); r = sols(x0, y0, z, a)
        if B.pres:
            for k in range(n):
                m = max(1, round(L / .56)); dec = .28 if k % 2 else 0; X = [i * L / m + dec for i in range(m)]; e = ep * (1.12 - .22 * k / n)
                for u in X: w = min(L / m, L - u + .06); coussin(B, r.a(u + w / 2, B.r.uniform(-.02, .02), k * hh).rz(B.r.uniform(-.05, .05)), w * 1.03, e, hh * 1.12, TI, B.r.choice([t, t, CREME, BRUN]) if t == OCRE else t, 3)
                if dec: coussin(B, r.a(.13, 0, k * hh), .27, e, hh * 1.12, TI, t, 3)
        elif B.moyen: B.boite(r, 0, L, -ep / 2, ep / 2, 0, h, TI, "xXyYZ", t)
        elif h > .8: B.boite(r, 0, L, -ep / 2, ep / 2, 0, h, TI, "xXyYZ", t)
        if bute: B.bloc(r, 0, L, -ep / 2, ep / 2, 0, h, "xXyYZ")
@M
def rack(B, x, y, z=0., a=0, L=5.4, prof=1.05, niv=(0.12, 1.75, 3.35), haut=4.6, trav=2, t=BLEU, tl=ORANGE, plein=.85, bute=True, col=None):
    """Pallet racking, goods straight on their pallets."""
    r = sols(x, y, z, a); q = random.Random(int(x * 13 + y * 7) + B.seed); w = L / trav
    if B.loin: return
    for i in range(trav + 1):
        u = -L / 2 + i * w
        for v in (-prof / 2, prof / 2): B.boite(r, u - .045, u + .045, v - .035, v + .035, 0, haut, PE, "xXyYZ", t); B.pres and B.boite(r, u - .08, u + .08, v - .07, v + .07, 0, .012, PE, "xXyYZ", t)
        if B.pres:
            n = int(haut / .8); [B.barre(r.p(u, -prof / 2 if k % 2 else prof / 2, .25 + k * .8), r.p(u, prof / 2 if k % 2 else -prof / 2, .25 + (k + 1) * .8), r.x, .035, .03, PE, t, False) for k in range(n) if .25 + (k + 1) * .8 < haut]
    for k, h in enumerate(niv):
        for i in range(trav):
            u0, u1 = -L / 2 + i * w + .045, -L / 2 + (i + 1) * w - .045; hh = (niv[k + 1] if k + 1 < len(niv) else haut + 1.1) - h - .25
            if h > .3:
                for v in (-prof / 2, prof / 2): B.boite(r, u0, u1, v - .025, v + .025, h - .11, h, PE, "yYzZ", tl)
                if B.pres: B.nappe(r, u0, u1, -prof / 2 + .03, prof / 2 - .03, GR, 0, "plat", dz=h - .02, pas=1.3, rangs=(0,))
            m = 2 if w > 2.3 else 1
            for j in range(m):
                if q.random() > plein: continue
                uu = u0 + (u1 - u0) * (j + .5) / m; g = q.random(); p = r.p(uu, 0, h); Hc = min(hh, q.uniform(.85, 1.25)); W = min(1.15, (u1 - u0) / m - .08)
                if B.moyen: B.boite(r, uu - W / 2, uu + W / 2, -.42, .42, h, h + Hc, TI if g > .4 else PL, "xXyYZ", OCRE if g > .4 else 0); continue
                palette(B, *p, a, min(1.2, W), .85, simple=True); z1 = h + .144
                if g < .34: nn = 2 if Hc > 1. and W > 1. else 1; [caisse(B, *r.p(uu + (e - (nn - 1) / 2) * W / nn, 0, z1), a, W / nn - .02, .80, min(Hc - .15, .85), q.choice([None, None, OLIVE, VERT]), q.choice([None, "ecusson" if B.k_mil else "n%d" % q.randrange(1, 9)]), bute=False, simple=True) for e in range(nn)]
                elif g < .72:
                    cx = max(2, round(W / .42)); nz = max(1, int((Hc - .1) / .34)); [pile(B, r, uu + (e - (cx - 1) / 2) * W / cx, (f - .5) * .42, z1, W / cx - .012, .40, .335, nz - (q.random() < .28), q) for e in range(cx) for f in range(2)]
                elif g < .86 and W > 1.1: [fut(B, *r.p(uu + e, f, z1)[:2], z + z1, q.choice([BLEU, VERT, ROUGE, SOMBRE]), False, 12) for e in (-.29, .29) for f in (-.2,)]
                else: sacs(B, *r.p(uu, 0, h + .144)[:2], z + h + .144, a, 2, 2, max(2, int(Hc / .25)), W / 2 - .01, .40, .235, q.choice([CREME, OCRE]), False, False, True)
    if B.pres: B.signe(R(r.p(-L / 2, -prof / 2 - .036, 0), r.x, r.z), "n%d" % (1 + int(abs(x * 3 + y)) % 9), -.045, .045, 1.95, 2.09, .004)
    if bute:
        B.bloc(r, -L / 2, L / 2, -prof / 2, prof / 2, 0, haut, "xXyYZ")
@M
def etagere(B, x, y, z=0., a=0, L=1.8, prof=.5, h=2.0, n=5, t=GRIS, plein=.8, bute=True):
    """Steel shelves with boxes, tins, tools."""
    r = sols(x, y, z, a); q = random.Random(int(x * 11 + y * 17))
    if B.loin: return
    for u in (-L / 2 + .02, L / 2 - .02):
        for v in (-prof / 2 + .02, prof / 2 - .02): B.boite(r, u - .02, u + .02, v - .02, v + .02, 0, h, PE, "xXyYZ", t)
    for k in range(n):
        zz = .10 + (h - .14) * k / (n - 1); B.boite(r, -L / 2, L / 2, -prof / 2, prof / 2, zz - .025, zz, PE, "xXyYzZ", t)
        if B.moyen or k == n - 1: continue
        u = -L / 2 + .06; e = (h - .14) / (n - 1) - .05
        while u < L / 2 - .15:
            w = q.uniform(.14, .42)
            if u + w > L / 2 - .05: break
            if q.random() < plein:
                g = q.random(); hh = q.uniform(.45, .85) * e; cx = u + w / 2
                if g < .45: carton(B, *r.p(cx, 0, zz), a + q.uniform(-4, 4), w, prof * .8, hh)
                elif g < .7: B.boite(r, u, u + w, -prof * .38, prof * .38, zz, zz + hh * .7, PE, "xXyYZ", q.choice([OLIVE, ROUGE, BLEU, MACHINE]))
                else: [B.tour(r.p(u + .08 + i * .15, q.uniform(-.08, .08), zz), [(.06, 0), (.06, .19), (.045, .2), (0, .2)], PE, 8, q.choice([JAUNE, CREME, ROUGE, SOMBRE, VERT])) for i in range(max(1, int(w / .15)))]
            u += w + .03
    if bute: B.bloc(r, -L / 2, L / 2, -prof / 2, prof / 2, 0, h, "xXyYZ")
@M
def etabli(B, x, y, z=0., a=0, L=2.4, d=.75, t=MACHINE, outils=True, bute=True):
    """A bench: steel legs, thick wooden top, drawers, vice, tools on the wall behind."""
    r = sols(x, y, z, a); h = .90
    if B.loin: return
    B.boite(r, -L / 2, L / 2, -d / 2, d / 2, h - .06, h, PL, "xXyYzZ", fil="x")
    for u in (-L / 2 + .06, L / 2 - .06):
        for v in (-d / 2 + .06, d / 2 - .06): B.boite(r, u - .03, u + .03, v - .03, v + .03, 0, h - .06, PE, "xXyY", t)
    B.boite(r, -L / 2 + .06, L / 2 - .06, -d / 2 + .06, d / 2 - .06, .18, .20, PE, "xXyYzZ", t)
    B.boite(r, L / 2 - .62, L / 2 - .10, -d / 2 + .03, d / 2 - .06, .30, h - .06, PE, "xXyz", t)
    if B.pres:
        for k in range(3): zz = .32 + k * .175; B.boite(R(r.p(0, -d / 2 + .03, 0), r.x, r.z), L / 2 - .60, L / 2 - .12, zz, zz + .16, 0, .012, PE, "xXyYZ", t); B.boite(R(r.p(0, -d / 2 + .03, 0), r.x, r.z), L / 2 - .44, L / 2 - .28, zz + .07, zz + .09, .012, .035, FE, "xXyYZ")
        p = r.a(-L / 2 + .35, -d / 2 + .10, h); B.boite(p, -.07, .07, -.10, .12, 0, .05, PE, "xXyYZ", BLEU); B.boite(p, -.08, .08, -.02, .10, .05, .16, PE, "xXyYZ", BLEU); B.boite(p, -.08, .08, -.12, -.06, .05, .16, PE, "xXyYzZ", BLEU); B.tube([p.p(0, -.26, .09), p.p(0, -.12, .09)], .015, FE, 6); B.tube([p.p(-.11, -.25, .09), p.p(.11, -.25, .09)], .009, FE, 5)
        q = random.Random(int(x * 5 + y)); B.boite(r, -.25, .20, -.12, .14, h, h + .20, PE, "xXyYZ", ROUGE); B.barre(r.p(-.20, .01, h + .26), r.p(.15, .01, h + .26), r.z, .03, .02, FE)
        for i in range(5): u = q.uniform(-L * .2, L * .45); v = q.uniform(-d * .3, d * .3); B.barre(r.p(u, v, h + .012), r.p(u + q.uniform(.12, .28), v + q.uniform(-.08, .08), h + .012), r.z, .025, .018, FE)
        if outils:
            f = R(r.p(0, d / 2, 0), r.x, r.z); B.boite(f, -L / 2 + .05, L / 2 - .05, 1.15, 2.0, -.03, 0, PL, "xXyYZ", fil="x")
            for i in range(int(L / .17)):
                u = -L / 2 + .16 + i * .17; l = q.uniform(.18, .42); k = q.random(); y1 = 1.90; B.boite(f, u - .012, u + .012, y1 - l, y1, .004, .022, FE if k > .35 else PL, "xXyYZ"); B.boite(f, u - (.05 if k > .5 else .025), u + (.05 if k > .5 else .025), y1 - l - .05, y1 - l + .02, .002, .028, FE if k > .5 else PE, "xXyYZ", ROUGE)
    if bute: B.bloc(r, -L / 2, L / 2, -d / 2, d / 2, 0, h, "xXyYZ")
@M
def casiers(B, x, y, z=0., a=0, n=4, t=MACHINE, h=1.8, bute=True):
    r = sols(x, y, z, a); w = .38; d = .5; L = n * w
    if B.loin: return
    B.boite(r, -L / 2, L / 2, -d / 2, d / 2, .08, h, PE, "xXyYZ", t); B.boite(r, -L / 2 + .02, L / 2 - .02, -d / 2 + .03, d / 2 - .02, 0, .08, PE, "xXyY", SOMBRE)
    if B.pres:
        f = R(r.p(0, -d / 2, 0), r.x, r.z)
        for i in range(n):
            u = -L / 2 + i * w; B.boite(f, u + .012, u + w - .012, .10, h - .02, 0, .016, PE, "xXyYZ", t); [B.boite(f, u + .09, u + w - .09, zz, zz + .012, .016, .022, PE, "xXyYZ", SOMBRE) for zz in (.30, .34, .38, h - .30, h - .26, h - .22)]; B.boite(f, u + w - .08, u + w - .05, .95, 1.10, .016, .04, FE, "xXyYZ"); B.signe(f, "n%d" % (i % 9 + 1), u + w / 2 - .035, u + w / 2 + .035, h - .46, h - .355, .020)
    if bute: B.bloc(r, -L / 2, L / 2, -d / 2, d / 2, 0, h, "xXyYZ")
@M
def table(B, x, y, z=0., a=0, L=1.6, d=.8, h=.76, mat=PL, t=0, tp=SOMBRE, bute=True):
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -L / 2, L / 2, -d / 2, d / 2, h - .04, h, mat, "xXyYzZ", t, fil="x")
    for u in (-L / 2 + .06, L / 2 - .06):
        for v in (-d / 2 + .06, d / 2 - .06): B.boite(r, u - .022, u + .022, v - .022, v + .022, 0, h - .04, PE, "xXyY", tp)
    B.pres and [B.boite(r, -L / 2 + .08, L / 2 - .08, v - .012, v + .012, h - .11, h - .04, PE, "xXyYz", tp) for v in (-d / 2 + .06, d / 2 - .06)]
    if bute: B.bloc(r, -L / 2, L / 2, -d / 2, d / 2, 0, h, "xXyYZ")
@M
def chaise(B, x, y, z=0., a=0, t=SOMBRE):
    """A steel chair; it looks towards the south at a = 0."""
    if not B.pres: return
    r = sols(x, y, z, a); B.boite(r, -.21, .21, -.21, .21, .43, .455, PL, "xXyYzZ", fil="x"); B.boite(r, -.21, .21, .19, .215, .68, .88, PL, "xXyYzZ", fil="x")
    for u in (-.19, .19): B.tube([r.p(u, -.19, 0), r.p(u, -.19, .43)], .013, PE, 5, t); B.tube([r.p(u, .24, 0), r.p(u, .19, .44), r.p(u, .22, .90)], .013, PE, 5, t); B.tube([r.p(u, -.19, .20), r.p(u, .21, .20)], .009, PE, 4, t)
@M
def lit(B, x, y, z=0., a=0, deux=True, t=OLIVE, couv=OLIVE, bute=True):
    """Army bunk, 0.85 x 2.0, one or two high; the pillow to the north at a = 0."""
    r = sols(x, y, z, a); L, w = 2.0, .85; H = 1.75 if deux else 1.0
    if B.loin: return
    for u in (-w / 2, w / 2):
        for v in (-L / 2, L / 2): B.tube([r.p(u, v, 0), r.p(u, v, H)], .022, PE, 8, t)
    for zz in ((.42, 1.32) if deux else (.42,)):
        B.boite(r, -w / 2, w / 2, -L / 2, L / 2, zz - .03, zz, PE, "xXyYz", t); B.boite(r, -w / 2 + .03, w / 2 - .03, -L / 2 + .03, L / 2 - .03, zz, zz + .12, TI, "xXyYZ", CREME, ch=.03); B.boite(r, -w / 2 - .005, w / 2 + .005, -L / 2 + .02, L / 2 - .62, zz + .03, zz + .135, TI, "xXyYZ", couv, ch=.03); B.pres and B.boite(r, -w / 2, w / 2, L / 2 - .78, L / 2 - .60, zz + .03, zz + .142, TI, "xXyYZ", CREME)
        if B.pres: coussin(B, r.a(0, L / 2 - .30, zz + .11), .62, .36, .11, TI, CREME, 3)
    if B.pres:
        for v in (-L / 2, L / 2): [B.tube([r.p(-w / 2, v, h), r.p(w / 2, v, h)], .014, PE, 6, t) for h in ((.70, 1.0, 1.60) if deux else (.70, .95))]
        deux and [B.tube([r.p(w / 2, v, .42), r.p(w / 2, v, 1.32)], .012, PE, 5, t) for v in (-L / 2 + .28, -L / 2 + .62)]; deux and [B.tube([r.p(w / 2, -L / 2 + .28, h), r.p(w / 2, -L / 2 + .62, h)], .010, PE, 5, t) for h in (.65, .88, 1.10)]
    if bute: B.bloc(r, -w / 2, w / 2, -L / 2, L / 2, 0, H if deux else .56, "xXyYZ")
@M
def armoire_elec(B, x, y, z=0., a=0, w=2.0, h=1.9, d=.45, k="armoire", t=GRIS, bute=True):
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -w / 2, w / 2, -d / 2, d / 2, 0, h, PE, "xXyYZ", t); f = R(r.p(0, -d / 2, 0), r.x, r.z); B.signe(f, k, -w / 2 + .05, w / 2 - .05, h - .15 - (w - .1) / 2, h - .15, .004)
    if B.pres: n = max(1, round(w / .5)); [B.boite(f, -w / 2 + .03 + i * (w - .06) / n + .01, -w / 2 + .03 + (i + 1) * (w - .06) / n - .01, .10, h - .25 - (w - .1) / 2, 0, .015, PE, "xXyYZ", t) for i in range(n)]; [B.tube([r.p(u, 0, h), r.p(u, 0, h + 1.6)], .03, FE, 6) for u in (-w * .3, -w * .15, w * .3)]
    if bute: B.bloc(r, -w / 2, w / 2, -d / 2, d / 2, 0, h, "xXyYZ")
@M
def pupitre(B, x, y, z=0., a=0, w=2.2, t=GRIS, k="pupitre", bute=True):
    """A sloping desk of dials."""
    r = sols(x, y, z, a)
    if B.loin: return
    B.boite(r, -w / 2, w / 2, -.35, .35, 0, .80, PE, "xXyY", t); p = R(r.p(0, -.35, .80), r.x, N3(r.y * .7 + r.z * .42)); l = .7 / .7 * math.hypot(.7, .42); B.face(p, [(-w / 2, 0), (w / 2, 0), (w / 2, l), (-w / 2, l)], PE, t)
    for u, g in ((-w / 2, -1), (w / 2, 1)): f = R(r.p(u, 0, 0), r.y * g, r.z); B.face(f, [(-.35 * g, .80), (.35 * g, .80), (.35 * g, 1.22)][::g], PE, t)
    B.face(R(r.p(0, .35, 0), -r.x, r.z), [(-w / 2, .8), (w / 2, .8), (w / 2, 1.22), (-w / 2, 1.22)], PE, t); n = max(1, round(w / 1.3)); [B.signe(p, k, -w / 2 + .05 + i * (w - .1) / n, -w / 2 + .05 + (i + 1) * (w - .1) / n - .03, .10, min(l - .04, .10 + (w - .1) / n / 2), .004) for i in range(n)]
    if bute: B.bloc(r, -w / 2, w / 2, -.35, .35, 0, 1.2, "xXyYZ")
@M
def extincteur(B, r, a, b=.75):
    if not B.pres: return
    p = r.p(a, b, .13); B.tour(p, [(.0, 0), (.075, .01), (.08, .05), (.08, .40), (.05, .47), (.025, .49), (.025, .54), (0, .54)], PE, 10, ROUGE); B.boite(r, a - .03, a + .03, b + .5, b + .56, .08, .20, FE, "xXyYzZ"); B.boite(r, a - .02, a + .02, b + .1, b + .5, 0, .06, FE, "xXyYZ")
@M
def chariot(B, x, y, z=0., a=0, t=JAUNE, charge=0, bute=True):
    """A forklift of our own; the forks look to the south at a = 0."""
    if B.loin: return
    r = sols(x, y, z, a); W = .56
    B.boite(r, -W, W, -.55, 1.05, .28, .72, PE, "xXyYzZ", t, ch=0); B.boite(r, -W + .02, W - .02, .35, 1.18, .30, 1.06, PE, "xXyYzZ", t, ch=0); B.boite(r, -W + .06, W - .06, 1.18, 1.24, .42, .95, PE, "xXyYZ", SOMBRE)
    for u in (-W, W):
        for v, rr in ((-.42, .34), (.78, .28)): c = r.p(u, v, rr); e = r.x * (.11 if u > 0 else -.11); B.tube([c - e, c + e], rr, PE, 16 if B.pres else 8, NOIR); B.tube([c + e, c + e * 1.001], [rr, 0], PE, 16 if B.pres else 8, NOIR); B.tube([c + e, c + e * 1.08], [rr * .55, .02], PE, 10, CREME)
    B.boite(r, -.24, .24, .05, .50, 1.0 - .16, 1.0, TI, "xXyYzZ", NOIR); B.boite(r, -.24, .24, .46, .56, 1.0, 1.42, TI, "xXyYzZ", NOIR)
    for u in (-W + .05, W - .05): B.barre(r.p(u, -.50, .70), r.p(u, -.30, 2.08), r.x, .05, .05, PE, SOMBRE); B.barre(r.p(u, .95, 1.05), r.p(u, .70, 2.08), r.x, .05, .05, PE, SOMBRE); B.barre(r.p(u, -.30, 2.08), r.p(u, .70, 2.08), r.x, .05, .05, PE, SOMBRE)
    for i in range(6): v = -.30 + i * .2; B.barre(r.p(-W + .05, v, 2.08), r.p(W - .05, v, 2.08), r.z, .035, .03, PE, SOMBRE) if B.pres or i in (0, 5) else None
    for u in (-.30, .30): B.barre(r.p(u, -.72, .06), r.p(u, -.72, 2.15), r.y, .09, .13, PE, SOMBRE); B.boite(r, u - .06, u + .06, -1.98, -.80, .05, .09, FE, "xXyYzZ"); B.boite(r, u - .06, u + .06, -.84, -.79, .05, .62, FE, "xXyYzZ")
    for zz in (.12, .55, 1.2, 2.10): B.barre(r.p(-.30, -.72, zz), r.p(.30, -.72, zz), r.y, .05, .08, PE, SOMBRE, False)
    if B.pres:
        [B.tube([r.p(u, -.70, .1), r.p(u, -.70, 1.9)], .022, FE, 6) for u in (-.10, .10)]; [B.barre(r.p(u, -.79, .64), r.p(u, -.79, 1.35), r.y, .025, .02, PE, SOMBRE) for u in (-.36, -.18, 0, .18, .36)]; [B.barre(r.p(-.38, -.79, zz), r.p(.38, -.79, zz), r.y, .03, .03, PE, SOMBRE) for zz in (.62, 1.35)]
        c = r.p(-.05, -.22, 1.12); A = np.linspace(0, 2 * math.pi, 13); u, v = r.x, N3(r.y * .5 + r.z); B.tube([c + (u * math.cos(k) + v * math.sin(k)) * .16 for k in A], .014, PE, 5, NOIR); B.tube([r.p(-.05, -.45, .72), c], .025, PE, 6, NOIR); f = R(r.p(0, 1.24, 0), -r.x, r.z); B.signe(f, "raies", -W + .07, W - .07, .84, .94, .004); f = R(r.p(W, 0, 0), r.y, r.z); B.signe(f, "n3", .52, .72, .60, .90, -.014); [B.tube([r.p(u, -.52, 1.95), r.p(u, -.58, 1.95)], .06, LA_, 8) for u in (-.4, .4)]
    if bute: B.bloc(r, -W - .1, W + .1, -.80, 1.24, 0, 1.1, "xXyYZ"); B.bloc(r, -W, W, -.5, .75, 1.1, 2.1); B.bloc(r, -.36, .36, -1.98, -.8, 0, .10, "xXyYZ")
    if charge: palette(B, *r.p(0, -1.40, .09), a); caisse(B, *r.p(0, -1.40, .234), a, 1.1, .75, .8, k="charge", bute=False); B.bloc(r, -.6, .6, -1.85, -.98, .09, 1.03)
@M
def transpalette(B, x, y, z=0., a=0, t=ROUGE):
    if not B.pres: return
    r = sols(x, y, z, a); [B.boite(r, u - .08, u + .08, -1.15, 0, .05, .11, PE, "xXyYzZ", t) for u in (-.19, .19)]; B.boite(r, -.27, .27, 0, .16, .06, .42, PE, "xXyYzZ", t); B.tube([r.p(0, .12, .4), r.p(0, .42, 1.15)], .022, PE, 6, SOMBRE); B.tube([r.p(-.14, .42, 1.15), r.p(0, .45, 1.24), r.p(.14, .42, 1.15), r.p(-.14, .42, 1.15)], .016, PE, 5, SOMBRE); [B.tube([r.p(u, .16, .10), r.p(u + .06, .16, .10)], .10, PE, 10, NOIR) for u in (-.10, .04)]; B.bloc(r, -.27, .27, -1.15, .2, 0, .42, "xXyYZ")
@M
def diable(B, x, y, z=0., a=0, t=VERT):
    if not B.pres: return
    r = sols(x, y, z, a); [B.tube([r.p(u, 0, .12), r.p(u * .9, .28, 1.25)], .016, PE, 6, t) for u in (-.2, .2)]; [B.tube([r.p(-.2, .28 * f, .12 + 1.13 * f), r.p(.2, .28 * f, .12 + 1.13 * f)], .012, PE, 5, t) for f in (.1, .4, .7, 1.)]; B.boite(r, -.22, .22, -.24, 0, .02, .035, FE, "xXyYzZ"); [B.tube([r.p(u, .08, .13), r.p(u + .07, .08, .13)], .13, PE, 12, NOIR) for u in (-.30, .23)]
def pont_roulant(B, x0, x1, y0, y1, zr, pos, chariot_=.35, t=JAUNE, crochet=3.2, k="lignes_s", couche="near"):
    """Runway beams along x at y0 and y1, a bridge at x = pos, its trolley and its hook. zr: top of the rails."""
    o = B.couche; B.couche = couche
    for y in (y0, y1): B.ipe((x0, y, zr - .22), (x1, y, zr - .22), (0, 0, 1), .40, .20, PE, SOMBRE); B.loin or B.barre((x0, y, zr + .005), (x1, y, zr + .005), (0, 0, 1), .06, .05, FE)
    if not B.loin:
        for e in (-.62, .62): r = R((pos + e, 0, 0), (0, 1, 0), (0, 0, 1)); B.boite(r, y0 - .05, y1 + .05, zr + .12, zr + .62, -.13, .13, PE, "xXyYzZ", t); B.barre((pos + e, y0, zr + .645), (pos + e, y1, zr + .645), (0, 0, 1), .05, .05, FE)
        for y in (y0, y1): B.boite(SOL, pos - 1.25, pos + 1.25, y - .15, y + .15, zr + .06, zr + .44, PE, "xXyYzZ", t); [B.tube([(pos + e, y - .06, zr + .14), (pos + e, y + .06, zr + .14)], .15, FE, 12) for e in (-.95, .95)]
        yc = y0 + (y1 - y0) * chariot_; B.boite(SOL, pos - .85, pos + .85, yc - .60, yc + .60, zr + .72, zr + .84, PE, "xXyYzZ", ROUGE); B.tube([(pos - .45, yc, zr + 1.05), (pos + .45, yc, zr + 1.05)], .20, PE, 12, SOMBRE, bouts=True); B.boite(SOL, pos + .5, pos + .80, yc - .25, yc + .3, zr + .84, zr + 1.2, PE, "xXyYZ", MACHINE); zc = zr - crochet
        for u in (-.09, .09): B.tube([(pos + u, yc, zr + .95), (pos + u * .7, yc, zc + .45)], .011, FE, 4)
        B.boite(SOL, pos - .14, pos + .14, yc - .09, yc + .09, zc + .12, zc + .48, PE, "xXyYzZ", t); A = np.linspace(-1.9, 2.6, 12); B.tube([(pos + .09 * math.sin(a_), yc, zc - .03 - .09 * math.cos(a_)) for a_ in A], np.linspace(.03, .016, 12), FE, 6); B.tube([(pos, yc, zc + .12), (pos, yc, zc + .05)], .022, FE, 6)
        if B.pres: f = R((pos - .62 - .13, 0, 0), (0, -1, 0), (0, 0, 1)); m = -(y0 + y1) / 2; B.signe(f, "raies", m - 1.4, m - .4, zr + .18, zr + .32); B.signe(f, k, m, m + 1.05, zr + .17, zr + .56); f = R((pos + .75, 0, 0), (0, 1, 0), (0, 0, 1)); B.signe(f, k, -m - .5, -m + .55, zr + .17, zr + .56); B.boite(SOL, pos - .25, pos + .25, y0 + 1., y0 + 1.6, zr - .15, zr + .12, PE, "xXyYzZ", GRIS); B.cable((pos + .3, y0 + 1.3, zr - .1), (pos + .3, y0 + 1.3, zr - 2.4), 0, .012); B.boite(SOL, pos + .26, pos + .34, y0 + 1.25, y0 + 1.35, zr - 2.75, zr - 2.4, PE, "xXyYzZ", JAUNE)
    B.couche = o
def bureau_vitre(B, x0, y0, x1, y1, z, h, porte, t=CREME, vit=("s", "e", "n", "w"), toit=True):
    """A foreman's office: low walls of steel, panes above. porte: (side, u0, u1). Walls stop people; walks in."""
    F = dict(s=(R((0, y0, 0), (1, 0, 0), (0, 0, 1)), x0, x1), n=(R((0, y1, 0), (-1, 0, 0), (0, 0, 1)), -x1, -x0), e=(R((x1, 0, 0), (0, 1, 0), (0, 0, 1)), y0, y1), w=(R((x0, 0, 0), (0, -1, 0), (0, 0, 1)), -y1, -y0))
    if B.loin: return
    for c, (r, a0, a1) in F.items():
        T = []
        if porte and porte[0] == c: u = porte[1:3] if c in "se" else (-porte[2], -porte[1]); T = [(*u, z, z + 2.1)]
        X = [(a0, a1)] if not T else [q for q in ((a0, T[0][0]), (T[0][1], a1)) if q[1] - q[0] > .05]; v = c in vit; zb = z + (1.0 if v else h)
        for q0, q1 in X:
            B.boite(r, q0, q1, z, zb, -.08, 0, PE, "xXyYzZ", t); B.bloc(r, q0, q1, z, z + h, -.08, 0)
            if v:
                n = max(1, round((q1 - q0) / 1.1)); [B.boite(r, q0 + (q1 - q0) * i / n - .025, q0 + (q1 - q0) * i / n + .025, zb, z + h, -.07, -.01, PE, "xXzZ", SOMBRE) for i in range(n + 1)]; [B.face(r, [(q0 + (q1 - q0) * i / n + .025, zb, -.04), (q0 + (q1 - q0) * (i + 1) / n - .025, zb, -.04), (q0 + (q1 - q0) * (i + 1) / n - .025, z + h - .3, -.04), (q0 + (q1 - q0) * i / n + .025, z + h - .3, -.04)], VE) for i in range(n)]
        B.boite(r, a0, a1, z + h - .3, z + h, -.08, 0, PE, "xXyYzZ", t)
        if T: B.boite(r, T[0][0], T[0][1], z + 2.1, z + h - .3, -.08, 0, PE, "xXyYzZ", t); B.bloc(r, T[0][0], T[0][1], z + 2.1, z + h, -.08, 0)
    if toit: B.boite(SOL, x0 - .06, x1 + .06, y0 - .06, y1 + .06, z + h, z + h + .08, PE, "xXyYzZ", GRIS); B.bloc(SOL, x0 - .06, x1 + .06, y0 - .06, y1 + .06, z + h, z + h + .08)
