"""The pieces of a house and the six families. A front is a frame: X to the right seen from outside, Y up, Z towards the street, origin at the middle of the wall on the ground."""
from base import *
EP = .35
# how many tiles one picture holds (across, up) and where they start: a tile of the model wears one tile of the picture
TUILES = dict(kit_tuile=dict(nx=6, ny=8, ox=.5 / 12, oy=-.005, prof="plate", dec=.25), kit_tuile_vieille=dict(nx=11, ny=6, ox=.058, oy=.055, prof="canal"), kit_ardoise=dict(nx=13 / 6, ny=20.33, ox=0., oy=.0088, prof="plate"), kit_zinc=dict(nx=4, ny=1, ox=0., oy=0., prof="joint"), kit_planches=dict(nx=9, ny=5, ox=0., oy=0., prof="plate"))
try: TUILES.update(json.load(open(ICI + "/outils/tuiles.json")))
except FileNotFoundError: pass
def vitre(B, r, x0, x1, y0, y1, z, genre=0, num=None, mat="kit_vitre"):
    """One pane for a whole window. UV: metres from its lower left corner. Colours: number of the window, width / 4 m, height / 4 m, kind."""
    B.nvit += 1; q = r.P([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]); w, h = x1 - x0, y1 - y0
    if mat != "kit_vitre": return B.tri(mat, q, r.z, [(0, 0), (w, 0), (w, h), (0, h)]), B.tri(mat, q[::-1], -r.z, [(0, 0), (w, 0), (w, h), (0, h)][::-1])
    if B.dep is not None: q = B.dep(q)
    n = num or (B.nvit * 37 + B.r.randrange(200)) % 254 + 1; c = [n, min(255, w / 4 * 255), min(255, h / 4 * 255), genre]
    A = np.concatenate([q, np.tile(r.z, (4, 1)), [(0, 0), (w, 0), (w, h), (0, h)], np.zeros((4, 1)), np.tile(c, (4, 1))], 1); B.T.setdefault((B.couche, mat), []).append(A[[(0, 1, 2), (0, 2, 3)]])
def mur(B, r, x0, x1, y0, y1, mat, t=0, trous=(), plans=(), pas=.5):
    """A wall in small squares (its corners carry the damp and the streaks), with holes and leaning tops: plans = [(a, b, c)] keeps a x + b y <= c."""
    if B.loin: pas = 3.
    if B.moyen: pas = 1.3
    def lignes(a, b, coins):
        L = sorted({round(v, 4) for v in [a, b, *[c for c in coins if a < c < b]]}); o = [L[0]]
        for v in L[1:]:
            n = max(1, round((v - o[-1]) / pas)); d = o[-1]; o += [d + (v - d) * i / n for i in range(1, n + 1)]
        return o
    gx = lignes(x0, x1, [] if B.loin else [c for h in trous for c in (h[0], h[2])]); gy = lignes(y0, y1, [] if B.loin else [c for h in trous for c in (h[1], h[3])] + [.0, .4])
    for a, b in zip(gx, gx[1:]):
        for c, d in zip(gy, gy[1:]):
            m = ((a + b) / 2, (c + d) / 2)
            if not B.loin and any(h[0] < m[0] < h[2] and h[1] < m[1] < h[3] for h in trous): continue
            q = [(a, c), (b, c), (b, d), (a, d)]
            for p in plans: q = coupe(q, *p) if q else q
            if len(q) > 2: B.face(r, q, mat, t)
def nappe(B, r, poly, z, mat, dessus=True, pas=1.1, fil="x"):
    """A large flat sheet in squares, so that it bends with the roof."""
    X, Y = [p[0] for p in poly], [p[1] for p in poly]; nx, ny = (1, 1) if B.loin else (max(1, round((max(X) - min(X)) / pas)), max(1, round((max(Y) - min(Y)) / pas)))
    for i in range(nx):
        for j in range(ny):
            a, b, c, d = min(X) + (max(X) - min(X)) * i / nx, min(X) + (max(X) - min(X)) * (i + 1) / nx, min(Y) + (max(Y) - min(Y)) * j / ny, min(Y) + (max(Y) - min(Y)) * (j + 1) / ny; q = list(poly)
            for h in ((1, 0, b), (-1, 0, -a), (0, 1, d), (0, -1, -c)): q = coupe(q, *h) if q else q
            if len(q) > 2: q = [(*v, z) for v in q]; B.face(r, q if dessus else q[::-1], mat, 0, fil)
def coule(B, r, x0, x1, y, long, f=.8):
    """Rain streaks under something."""
    a, b = r.p(x0, 0, -.4), r.p(x1, 0, .5); B.coul.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]), r.o[2] + y - long, r.o[2] + y, f))
def tableau(B, r, h, mat, t, prof):
    """The four sides of a hole."""
    a, b, c, d = h; F = lambda q: B.face(r, q, mat, t)
    F([(a, b, 0), (a, b, -prof), (a, d, -prof), (a, d, 0)]); F([(c, b, -prof), (c, b, 0), (c, d, 0), (c, d, -prof)]); F([(a, d, -prof), (c, d, -prof), (c, d, 0), (a, d, 0)]); F([(a, b, 0), (c, b, 0), (c, b, -prof), (a, b, -prof)])
def arc(B, r, h, f, mat, t, prof):
    """The top of a hole becomes a low arch: f = its rise."""
    a, b, c, d = h; w = (c - a) / 2; R_ = (w * w + f * f) / (2 * f); m = (a + c) / 2; n = 8 if w < 1. or B.moyen else 18; X = [m - w * math.cos(math.pi * i / n) if n > 8 else a + (c - a) * i / n for i in range(n + 1)]; Y = [d - f + math.sqrt(max(0, R_ * R_ - (x - m) ** 2)) - (R_ - f) for x in X]
    for i in range(n): B.face(r, [(X[i], Y[i], 0), (X[i + 1], Y[i + 1], 0), (X[i + 1], d, 0), (X[i], d, 0)], mat, t); B.face(r, [(X[i], Y[i], -prof), (X[i + 1], Y[i + 1], -prof), (X[i + 1], Y[i + 1], 0), (X[i], Y[i], 0)], mat, t)
    return X, Y
def volet(B, r, w, h, g, genre, t, ang, manque=0):
    """A shutter, its hinge at the origin; g: +1 opens to the right, -1 to the left; ang: how far it is from the wall (radians)."""
    q = r.ry(-g * ang); e = .035; X = lambda a, b: (a, b) if g > 0 else (-b, -a); m = "kit_bois_peint"; b = lambda a, c, y0, y1, z0, z1, f="xXyYzZ", fil="y": B.boite(q, *X(a, c), y0, y1, z0, z1, m, f, t, fil)
    if B.loin or B.moyen: return b(0, w, 0, h, 0, e, "Zz" if B.loin else "xXZz")
    if genre == "planches":
        n = max(3, round(w / .13))
        for i in range(n):
            if manque and i == n - 1: continue
            dy = B.r.uniform(-.012, .012); b(w * i / n + .003, w * (i + 1) / n - .003, dy, h + dy, 0, .024)
        for y in (h * .14, h * .82): b(.03, w - .03, y, y + .085, .024, .045, "xXyYZ", "x")
        x0, y0, x1, y1 = .05, h * .14 + .085, w - .05, h * .82; l = math.hypot(x1 - x0, y1 - y0); s = R(q.p(x0 * g, y0, .024), (q.x * g * (x1 - x0) + q.y * (y1 - y0)) / l, (q.y * (x1 - x0) - q.x * g * (y1 - y0)) / l * 1.); s = s if s.z @ q.z > 0 else R(s.o, s.x, -s.y); B.boite(s, 0, l, -.04, .04, 0, .02, m, "xXyYZ", t, "x")
    else:
        c = .062
        for a, d, y0, y1 in ((0, c, 0, h), (w - c, w, 0, h)): b(a, d, y0, y1, 0, e)
        for y in (0, h * .47, h - c * 1.2): b(c, w - c, y, y + c * 1.2, 0, e, "yYzZ", "x")
        for y0, y1 in ((c * 1.2, h * .47), (h * .47 + c * 1.2, h - c * 1.2)):
            if genre == "persiennes":
                n = max(4, int((y1 - y0) / .062))
                for i in range(n):
                    if manque and B.r.random() < .3: continue
                    y = y0 + (y1 - y0) * i / n; x0, x1 = X(c, w - c); p = (y1 - y0) / n; k = B.r.uniform(-.008, .008)
                    B.face(q, [(x0, y + k, e * .85), (x1, y - k, e * .85), (x1, y + p * .95, e * .2), (x0, y + p * .95, e * .2)], m, t, "x"); B.face(q, [(x1, y - k, e * .8), (x0, y + k, e * .8), (x0, y + p * .95, e * .15), (x1, y + p * .95, e * .15)], m, t, "x")
            else: b(c, w - c, y0, y1, .010, .022, "zZ"); b(c + .035, w - c - .035, y0 + .035, y1 - .035, .004, .031, "xXyYzZ")
    for y in (h * .16, h * .84): B.boite(q, *X(-.02, w * .55), y, y + .03, e, e + .006, "kit_fer", "xXyYZ")
def fenetre(B, r, x, y, w, h, o, vrai=False):
    B.simple = bool(o.get("leger"))
    try: return fenetre_(B, r, x, y, w, h, o, vrai)
    finally: B.simple = False
def fenetre_(B, r, x, y, w, h, o, vrai=False):
    """A window with its hole. o: materials and manner. Gives the hole back."""
    a, b, c, d = x - w / 2, y, x + w / 2, y + h; H = (a, b, c, d); prof = EP if vrai else .24; rr = B.loc(r.p(x, y)); m, t = o["mur"], o.get("t", 0); bois, tb = "kit_bois_peint", o.get("tb", 8); u = o.get("tour", "pierre"); pi = o.get("pierre", "kit_pierre_taille"); tp = o.get("tp", 0); g = o.get("genre", 0)
    vm = "Vitrage glass" if vrai else "kit_vitre"
    if B.loin:
        B.boite(r, a, c, b, d, 0, .015, "kit_bois_peint", "Z", o.get("tb", 8)); k = .07; vitre(B, r, a + k, c - k, b + k, d - k, .02, g)
        if u != "rien": B.boite(r, a - .14, c + .14, d, d + .2, 0, .03, pi if u != "bois" else "kit_poutre", "Z", tp); B.boite(r, a - .1, c + .1, b - .1, b, 0, .06, pi, "Z", tp)
        if o.get("volets"): [volet(B, r.a(a if s < 0 else c, b, .04), w / 2, h, s, "", o.get("tv", 1), 0) for s in (-1, 1)]
        return H
    f = o.get("arc", 0.); tab = pi if u in ("pierre", "bloc") else m; tableau(B, r, H, tab, tp if u in ("pierre", "bloc") else t, prof); f and arc(B, r, H, f, m, t, prof)
    # frame, two leaves, bars
    q = r.a(0, 0, -.225 if not vrai else -min(.20, EP - .06)); k = .05; n = 2 if w > .72 else 1; e = lambda *v: B.boite(q, *v, tb and tb or 0)
    lg = o.get("leger")
    def bx(x0, x1, y0, y1, z0, z1, ff="xXyYzZ" if vrai else "xXyYZ", fil="y", ch=0.):
        """lg: a window high up or shut for good: no bevels, thin bars without sides."""
        if lg: ch = 0; ff = ("Z" if min(x1 - x0, y1 - y0) < .03 else "xXZ" if fil == "y" else "yYZ") + ("z" if vrai else "")
        B.boite(q, x0, x1, y0, y1, z0, z1, bois, ff, tb, fil, ch)
    bx(a, a + k, b, d, -.03, .035); bx(c - k, c, b, d, -.03, .035); bx(a + k, c - k, d - k - f * .5, d, -.03, .035, fil="x"); bx(a + k, c - k, b, b + k, -.03, .045, fil="x")
    y1 = d - k - f * .5; imp = o.get("imposte") and h > 1.7
    if imp: yi = b + h * .74; bx(a + k, c - k, yi, yi + .06, -.03, .045, fil="x")
    ouv = o.get("ouvert", 0) and not vrai
    if B.moyen:                                              # from 45 m on: the bars are flat
        for z in np.linspace(b, d - f * .5, o.get("bars", 2) + 2)[1:-1]: B.boite(q, a + k, c - k, z - .018, z + .018, 0, .012, bois, "Z", tb, "x")
        n == 2 and B.boite(q, x - .04, x + .04, b, d, 0, .02, bois, "Z", tb, "y")
    else:
        for i in range(n):
            x0, x1 = a + k + (w - 2 * k) * i / n, a + k + (w - 2 * k) * (i + 1) / n; s = .042
            for lo, hi, nb in ([(b + k, yi, o.get("bars", 2)), (yi + .06, y1, 0)] if imp else [(b + k, y1, o.get("bars", 2))]):
                bx(x0, x0 + s, lo, hi, -.012, .022, ch=.008); bx(x1 - s, x1, lo, hi, -.012, .022, ch=.008); bx(x0 + s, x1 - s, lo, lo + s * 1.35, -.012, .022, fil="x", ch=.008); bx(x0 + s, x1 - s, hi - s, hi, -.012, .022, fil="x", ch=.008)
                for j in range(1, nb + 1): z = lo + s + (hi - lo - 2 * s) * j / (nb + 1); bx(x0 + s, x1 - s, z - .011, z + .011, -.004, .014, "yYzZ" if vrai else "yYZ", "x")
                if o.get("croix") and nb: z = (x0 + x1) / 2; bx(z - .011, z + .011, lo + s, hi - s, -.004, .014, "xXzZ" if vrai else "xXZ")
    if n == 2 and not B.moyen: bx((a + c) / 2 - .024, (a + c) / 2 + .024, b + k, yi if imp else y1, .02, .036); B.boite(q, (a + c) / 2 - .012, (a + c) / 2 + .012, b + h * .42, b + h * .42 + .11, .036, .055, "kit_fer", "xXyYZ")
    vitre(B, q, a + k * .6, c - k * .6, b + k * .6, d - k * .6, .004, g, mat=vm)
    # sill
    sm = o.get("appui", pi); B.boite(r, a - .07, c + .07, b - .075, b + .012, 0, .085, sm, "xXyYZ", tp, "x", .012); B.face(r, [(a, b + .012, 0), (c, b + .012, 0), (c, b + .035, -.19), (a, b + .035, -.19)], sm, tp); coule(B, r, a - .05, c + .05, b - .07, 1.25 + B.r.random() * .8, .95)
    # what surrounds it
    if u == "pierre":                                        # jambs of cut stone, long and short, and a lintel in one piece or with a key
        y0 = b; i = B.r.randrange(2); lim = d if not f else d - f * .4
        while y0 < lim - .05:
            if B.moyen: [B.boite(r, *((a - .2, a) if s < 0 else (c, c + .2)), b, lim, 0, .024, pi, "Z", tp) for s in (-1, 1)]; break
            z = min(lim, y0 + .27 + B.r.random() * .07); z = lim if lim - z < .12 else z; l = .26 if i % 2 else .15
            for s in (-1, 1): x0, x1 = (a - l, a) if s < 0 else (c, c + l); B.boite(r, x0, x1, y0 + .003, z - .003, -.01, .022 + B.r.random() * .008, pi, "Z", tp, "x", .012, cz=.05)
            y0 = z; i += 1
        if o.get("clef"):
            for x0, x1, s_ in ((a - .24, x - .11, 0), (x - .11, x + .11, 1), (x + .11, c + .24, 0)): B.boite(r, x0 + .003, x1 - .003, d - .001, d + .27 + .05 * s_, -.01, .026 + .02 * s_, pi, "xXyYZ", tp, "x", .014)
        else: B.boite(r, a - .24, c + .24, d - .001, d + .25, -.01, .028, pi, "xXyYZ", tp, "x", .014)
    elif u == "bois":
        B.boite(r, a - .22, c + .22, d - .005, d + .19, -.02, .035, "kit_poutre", "xXyYZ", 0, "x", .012)
    elif u == "bloc":                                        # a plain moulded band
        for x0, x1, y0, z in ((a - .13, a, b, d), (c, c + .13, b, d), (a - .13, c + .13, d, d + .14)): B.boite(r, x0, x1, y0, z, 0, .03, pi, "xXyYZ" if B.simple else "Z", tp, "x", .012, cz=.05)
        if o.get("corniche"): B.boite(r, a - .2, c + .2, d + .14, d + .2, 0, .10, pi, "xXyYZ", tp, "x", .02); B.boite(r, a - .16, c + .16, d + .2, d + .235, 0, .06, pi, "xXYZ", tp, "x", .02)
    elif u == "brique" and B.moyen: B.boite(r, a - .12, c + .12, d - .02, d + .22, 0, .02, o.get("brique", "kit_brique"), "Z")
    elif u == "brique":                                      # bricks on end over the hole
        mb = o.get("brique", "kit_brique"); n_ = max(6, int((w + .3) / .078)); R_ = (w * w / 4 + (f or .05) ** 2) / (2 * (f or .05)); top = d
        for i in range(n_ + 1):
            p = (i / n_ - .5); an = p * (w + .24) / R_ if f else p * .28; xx = x + (math.sin(an) * R_ if f else p * (w + .22)); yy = top - (R_ - math.cos(an) * R_ if f else 0); B.boite(R(r.p(xx, yy, 0), r.x, r.y, r.z).rz(-an), -.034, .034, -.004, .215 + (.02 if i % 2 else 0), -.01, .014 + B.r.random() * .01, mb, "Z", o.get("tbr", 0), "y", .006, None, .04)
    # shutters
    if o.get("volets"):
        for s in (-1, 1):
            if o.get("perdu") == s: 
                B.boite(r.a(a - .06 if s < 0 else c + .02, b + h * .8, 0), 0, .04, 0, .05, 0, .05, "kit_fer"); continue
            an = rr.uniform(.03, .16) if rr.random() < .72 else rr.uniform(.5, 1.5); q = r.a(a - .01 if s < 0 else c + .01, b + .01, .045); q = q.rz(rr.uniform(.05, .09) * s) if o.get("penche") == s else q; volet(B, q, w / 2, h - .02 - f * .6, s, o["volets"], o.get("tv", 1), an, rr.random() < .16)
    if o.get("planches"):                                    # nailed up
        for i in range(3): z = b + h * (.2 + .28 * i); B.boite(r.a(x, z, .0).rz(rr.uniform(-.14, .14)), -w / 2 - .16, w / 2 + .16, -.08, .08, .03 + .02 * (i % 2), .055 + .02 * (i % 2), "kit_planches", "xXyYZ", 0, "x")
    if o.get("grille"):                                      # iron bars
        nb = max(3, int(w / .14))
        for i in range(1, nb): z = a + w * i / nb; B.tube([r.p(z, b + .02, -.06), r.p(z, d - f - .01, -.06)], .009, "kit_fer", 5)
        for y0 in (b + h * .3, b + h * .7): B.boite(r, a, c, y0, y0 + .03, -.068, -.055, "kit_fer", "yYZz")
    if o.get("jardiniere"):
        B.boite(r, a + .02, c - .02, b + .02, b + .19, .0, .17, "kit_bois_peint" if o["jardiniere"] == 1 else "kit_zinc", "xXyYZz", o.get("tv", 1), "x"); B.boite(r, a + .05, c - .05, b + .15, b + .172, .03, .14, "kit_poutre", "Y")
    return H
def marches(B, r, x, w, haut, mat="kit_pierre_seuil", t=0, giron=.32, prof=.0, coll=True, murs=False, sous=0):
    """Steps in front of a door whose sill is haut above the ground. The top one is a landing."""
    n = max(1, math.ceil(haut / .175 - .02)); h = haut / n; pal = .62; n0 = n; n += sous
    for i in range(n):
        y1 = haut - i * h; z1 = pal + i * giron; e = .10 * i; B.boite(r, x - w / 2 - e, x + w / 2 + e, y1 - h - (.0 if i < n - 1 else .25), y1 - .002, 0, z1, mat, "xXZ" if B.loin else "xXZ", t, "x", .0)
        if not B.loin and not B.moyen:                       # the nose of the step, round and a little worn
            B.face(r, [(x - w / 2 - e, y1, 0 if i == 0 else z1 - giron - .05), (x - w / 2 - e, y1, z1 - .01), (x + w / 2 + e, y1, z1 - .01), (x + w / 2 + e, y1, 0 if i == 0 else z1 - giron - .05)], mat, t); B.boite(r, x - w / 2 - e - .02, x + w / 2 + e + .02, y1 - .055, y1, z1 - .02, z1 + .025, mat, "xXyYZ", t, "x", .018)
        else: B.face(r, [(x - w / 2 - e, y1, 0), (x - w / 2 - e, y1, z1), (x + w / 2 + e, y1, z1), (x + w / 2 + e, y1, 0)], mat, t)
    if coll:                                                 # a gentle slope under the feet, two closed sides
        z0, z1 = pal, pal + n * giron + .12; k = .02; yb = haut - n * h - .05; q = lambda *a: r.P(np.array(a, float)); a, b = x - w / 2, x + w / 2; B.bute(q((a, haut, -.05), (a, haut, z0), (b, haut, z0), (b, haut, -.05))); B.bute(q((a, haut, z0), (a, yb, z1), (b, yb, z1), (b, haut, z0)))
        for s in (a, b): B.bute(q((s, yb - .2, 0), (s, haut, 0), (s, haut, z0), (s, yb, z1), (s, yb - .2, z1)))
    return pal + n * giron
def panneau(B, q, w, h, style, t, mat="kit_bois_peint", dos=False):
    """The leaf of a door lying in the frame q (0..w, 0..h), its front at z = 0."""
    ff = "xXyYzZ" if dos else "xXyYZ"; b = lambda x0, x1, y0, y1, z0, z1, fil="y", ch=0., m=mat, tt=t: B.boite(q, x0, x1, y0, y1, z0, z1, m, ff, tt, fil, ch)
    if B.loin or B.moyen: return b(0, w, 0, h, -.04, 0, m=mat)
    if style == "planches":
        n = max(4, round(w / .15))
        for i in range(n): b(w * i / n + .002, w * (i + 1) / n - .002, 0, h, -.045, B.r.uniform(-.004, .002), ch=.006)
        for y in (h * .16, h * .80): B.boite(q, .02, w * .82, y, y + .055, 0, .010, "kit_fer", "xXyYZ"); [B.boite(q, z - .012, z + .012, y + .015, y + .04, .01, .018, "kit_fer", "xXyYZ") for z in (w * .15, w * .4, w * .7)]
    elif style == "cloutee":
        n = max(3, round(w / .24))
        for i in range(n): b(w * i / n + .002, w * (i + 1) / n - .002, 0, h, -.05, 0, ch=.008)
        for i in range(n * 2 + 1):
            for j in range(9): z = B.r.uniform(-.004, .004); B.boite(q, .05 + (w - .1) * i / (n * 2) - .014, .05 + (w - .1) * i / (n * 2) + .014, .14 + (h - .28) * j / 8 - .014 + z, .14 + (h - .28) * j / 8 + .014 + z, 0, .016, "kit_fer", "Z", ch=.008, cz=.03)
    else:
        c = .115; b(0, c, 0, h, -.045, 0, ch=.006); b(w - c, w, 0, h, -.045, 0, ch=.006); Y = [0, .22, h * .42, h * .42 + .12, h - .12, h]
        for y0, y1 in ((Y[0], Y[1]), (Y[2], Y[3]), (Y[4], Y[5])): b(c, w - c, y0, y1, -.045, 0, "x", .006)
        m = w / 2; vitr = style == "vitree"
        for k, (y0, y1) in enumerate(((Y[1], Y[2]), (Y[3], Y[4]))):
            if k and vitr:
                vitre(B, q, c, w - c, y0, y1, -.022, 40)
                for z in (y0 + (y1 - y0) / 3, y0 + (y1 - y0) * 2 / 3): b(c, w - c, z - .013, z + .013, -.03, -.006, "x")
                b(m - .013, m + .013, y0, y1, -.03, -.006); continue
            b(c, w - c, y0, y1, -.035, -.02)
            for x0, x1 in (((c + .035, m - .055), (m + .055, w - c - .035)) if w > .8 else ((c + .035, w - c - .035),)): b(x0, x1, y0 + .035, y1 - .035, -.02, -.004, ch=.014)
            if w > .8: b(m - .05, m + .05, y0, y1, -.045, 0, ch=.006)
    B.boite(q, w - .095, w - .045, 1., 1.16, 0, .008, "kit_fer", "xXyYZ"); B.tube([q.p(w - .07, 1.09, .0), q.p(w - .07, 1.09, .05), q.p(w - .1, 1.09, .058), q.p(w - .19, 1.085, .055)], .009, "kit_fer", 6, 0, True)
def porte(B, r, x, seuil, w, h, o, vrai=False, battants=1):
    """A front door in its hole: jambs, frame, leaf (left out when it is a true one, M.porte_la hangs it), sill, steps."""
    a, b, c, d = x - w / 2, seuil, x + w / 2, seuil + h; H = (a, b, c, d); u = o.get("tour", "pierre"); pi = o.get("pierre", "kit_pierre_taille"); tp = o.get("tp", 0); m, t = o["mur"], o.get("t", 0); imp = o.get("imposte", 0); f = o.get("arc", 0.); rec = .16
    if B.loin:
        panneau(B, r.a(a, b, .03), w, h, "", o.get("tpo", 3)); u != "rien" and B.boite(r, a - .2, c + .2, d, d + .22, 0, .04, pi if u != "bois" else "kit_poutre", "Z", tp); seuil > .06 and not o.get("sansm") and marches(B, r, x, w + .5, seuil, coll=False, sous=o.get("sous", 0)); return H
    tableau(B, r, H, pi if u in ("pierre", "bloc") else m, tp if u in ("pierre", "bloc") else t, EP if vrai else rec + .06); f and arc(B, r, H, f, m, t, EP if vrai else .24)
    oo = dict(o); oo.pop("volets", 0)
    if u == "pierre":
        y0 = b; i = 0; lim = d - f * .4
        while y0 < lim - .05:
            if B.moyen: [B.boite(r, *((a - .25, a) if s < 0 else (c, c + .25)), b, lim, 0, .036, pi, "Z", tp) for s in (-1, 1)]; break
            z = min(lim, y0 + .36 + B.r.random() * .1); z = lim if lim - z < .16 else z; l = .32 if i % 2 else .19
            for s in (-1, 1): x0, x1 = (a - l, a) if s < 0 else (c, c + l); B.boite(r, x0, x1, y0 + .003, z - .003, -.01, .035 + B.r.random() * .01, pi, "Z", tp, "x", .016, cz=.06)
            y0 = z; i += 1
        for x0, x1, s_ in ((a - .3, x - .14, 0), (x - .14, x + .14, 1), (x + .14, c + .3, 0)): B.boite(r, x0 + .003, x1 - .003, d - .001, d + .3 + .06 * s_, -.01, .04 + .025 * s_, pi, "xXyYZ", tp, "x", .018)
        if o.get("corniche"): B.boite(r, a - .36, c + .36, d + .3, d + .36, 0, .12, pi, "xXyYZ", tp, "x", .02)
    elif u == "bois": 
        for x0, x1 in ((a - .16, a), (c, c + .16)): B.boite(r, x0, x1, b - .02, d, -.02, .04, "kit_poutre", "xXyYZ", 0, "y", .012)
        B.boite(r, a - .28, c + .28, d - .002, d + .22, -.02, .05, "kit_poutre", "xXyYZ", 0, "x", .014)
    elif u == "bloc":
        for x0, x1, y0, z in ((a - .16, a, b, d), (c, c + .16, b, d), (a - .16, c + .16, d, d + .18)): B.boite(r, x0, x1, y0, z, 0, .04, pi, "xXyYZ", tp, "x", .012)
        B.boite(r, a - .24, c + .24, d + .18, d + .26, 0, .13, pi, "xXyYZ", tp, "x", .025)
    elif u == "brique" and B.moyen: B.boite(r, a - .12, c + .12, d, d + .22, 0, .02, o.get("brique", "kit_brique"), "Z")
    elif u == "brique":
        n_ = int((w + .3) / .078); mb = o.get("brique", "kit_brique")
        for i in range(n_ + 1): p = i / n_ - .5; B.boite(r.a(x + p * (w + .24), d, 0).rz(-p * .2), -.034, .034, -.004, .22, -.01, .014 + B.r.random() * .01, mb, "Z", 0, "y", .006, None, .04)
    tb = o.get("tcadre", o.get("tb", 8)); q = r.a(0, 0, -rec); k = .06; yp = d - f * .6 - k
    if not vrai:
        for x0, x1 in ((a, a + k), (c - k, c)): B.boite(q, x0, x1, b, d, -.05, .05, "kit_bois_peint", "xXZ", tb, "y", .008)
        B.boite(q, a + k, c - k, yp, d, -.05, .05, "kit_bois_peint", "yYZ", tb, "x")
        if imp: yi = b + h - .46; B.boite(q, a + k, c - k, yi, yi + .06, -.05, .05, "kit_bois_peint", "yYZ", tb, "x", .008); vitre(B, q, a + k, c - k, yi + .06, yp, 0, 40); [B.boite(q, z - .012, z + .012, yi + .06, yp, 0, .015, "kit_bois_peint", "xXZ", tb, "y") for z in ((a * 2 + c) / 3, (a + c * 2) / 3)]; yp = yi
        ww = (w - 2 * k) / battants
        for i in range(battants): panneau(B, q.a(a + k + ww * i + .002, b + .015, -.01), ww - .004, yp - b - .02, o.get("porte", "panneaux"), o.get("tpo", 3))
    B.boite(r, a - .02, c + .02, b - .10, b + .012, -EP, .06, o.get("seuilm", "kit_pierre_seuil"), "xXyYZ", 0, "x", .015)
    if seuil > .06: o.get("sansm") or marches(B, r, x, w + (.5 if u != "brique" else .4), seuil, sous=o.get("sous", 0))
    return H
def auvent(B, r, x, y, w, prof, genre, o):
    """What keeps the rain off a door."""
    if genre == "zinc":
        for s in (-1, 1):
            xx = x + s * (w / 2 - .12); P = [r.p(xx, y - .55, .02)] + [r.p(xx, y - .55 + .5 * math.sin(k * math.pi / 12), .02 + (prof - .15) * (1 - math.cos(k * math.pi / 12))) for k in range(1, 7)]; B.tube(P, .012, "kit_fer", 5); B.tube([r.p(xx, y - .6, .02), r.p(xx, y + .02, .02)], .012, "kit_fer", 5); B.tube([r.p(xx, y, .02), r.p(xx, y - .06, prof - .05)], .012, "kit_fer", 5)
        B.boite(r, x - w / 2, x + w / 2, y + .0, y + .03, 0, .06, "kit_zinc", "xXyYZ"); q = R(r.p(x, y + .05, 0), r.x, r.z * math.cos(.13) - r.y * math.sin(.13)); B.boite(q, -w / 2, w / 2, 0, prof, -.018, .0, "kit_zinc", "xXyYzZ"); [B.boite(q, z - .012, z + .012, 0, prof, 0, .022, "kit_zinc", "xXYZ") for z in np.linspace(-w / 2 + .02, w / 2 - .02, 4)]; B.boite(q, -w / 2, w / 2, prof - .01, prof + .01, -.09, .004, "kit_zinc", "xXyYzZ")
    else:                                                    # a small roof of tiles on wooden brackets
        for s in (-1, 1):
            xx = x + s * (w / 2 - .16); B.boite(r, xx - .055, xx + .055, y - .72, y + .02, 0, .11, "kit_poutre", "xXyYZ", 0, "y", .01); B.boite(r, xx - .05, xx + .05, y - .08, y + .03, .0, prof - .1, "kit_poutre", "xXyYZ", 0, "z", .01); q = R(r.p(xx, y - .62, .08), r.x, (r.y * .55 + r.z * (prof - .32)) / math.hypot(.55, prof - .32)); B.boite(q, -.04, .04, 0, math.hypot(.55, prof - .32), -.04, .04, "kit_poutre", "xXzZ", 0, "y")
        q = R(r.p(x, y + .06, prof), r.x, (r.y * .55 - r.z) / math.hypot(.55, 1)); q = R(q.o, r.x, q.y, np.cross(r.x, q.y)); q = q if q.z[2] > 0 else R(q.o, -r.x, q.y); L = prof * 1.12
        B.boite(q, -w / 2 - .05, w / 2 + .05, -.02, L, -.06, -.03, "kit_planches", "xXyz", 0, "y"); tuiles(B, q, [(-w / 2 - .08, -.06), (w / 2 + .08, -.06), (w / 2 + .08, L), (-w / 2 - .08, L)], o["toit"], usure=.2, t=o.get("tt", 0))
def tuiles(B, r, poly, mat, usure=1., t=0, evite=None, pct=.004):
    """A slope covered with true tiles. poly: its outline in the frame (X along the gutter, Y up the slope), turning left."""
    T = TUILES[mat]; k = COTE[mat]; W, H = k / T["nx"], k / T["ny"]; P = T["prof"]; X, Y = [p[0] for p in poly], [p[1] for p in poly]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y); rnd = B.r
    if B.loin or B.moyen or P == "joint":
        q = [np.array(p) for p in poly]; nappe(B, r, poly, .0 if B.loin or P == "joint" else .04, mat, True, 2.4)
        if B.moyen: xs = [p[0] for p in poly if p[1] < y0 + .02]; B.boite(r, min(xs), max(xs), y0 - .01, y0 + .03, -.02, .045, mat, "yZ", t)
        if P == "joint" and not B.loin and not B.moyen:
            i = math.ceil(x0 / W)
            while i * W < x1:
                x = i * W; s = [p[1] for p in coupe(coupe(poly, 1, 0, x + .001), -1, 0, -x + .001)]
                if len(s) > 1 and max(s) - min(s) > .1: B.boite(r, x - .013, x + .013, min(s), max(s), 0, .038, mat, "xXyYZ", t)
                i += 1
        return
    PR = dict(romane=[(0, .0), (.07, .030), (.17, .046), (.29, .040), (.39, .006), (.97, .002), (1., .0)], canal=[(0, .004), (.30, .036), (.62, .034), (1., .0)], plate=[(0, 0), (1, 0)])[P]; ep = dict(romane=.022, canal=.018, plate=.016 if mat == "kit_tuile" else .009)[P]; rec = .045 if P != "plate" else .06
    if mat == "kit_ardoise" and (x1 - x0) * (y1 - y0) > 45: T = {**T, "ny": T["ny"] / 2}; H = k / T["ny"]          # a large roof: two rows of the picture on each row in relief
    j0, j1 = math.floor((y0 - .001) / H), math.ceil(y1 / H); PR0 = PR; nk = len(PR); px = np.array([p[0] for p in PR]) * W; pz = np.array([p[1] for p in PR]); nx = np.gradient(pz, px); acc = {}
    V, N, U, F = [], [], [], []
    for j in range(j0, j1):
        ya, yb = y0 + (j - j0) * H, y0 + (j - j0 + 1) * H + rec; dc = T.get("dec", .5); dec = (W * dc if (P == "plate" and j % 2) else 0)
        if ya > y1 - .04: break
        L = coupe(coupe(poly, 0, -1, -(ya + .01)), 0, 1, min(yb, y1)); 
        if not L: continue
        a, b = min(p[0] for p in L), max(p[0] for p in L); PR = PR0 if j < j0 + 2 or P != "canal" else [(0, .004), (.45, .037), (1., .0)]; nk = len(PR); px = np.array([p[0] for p in PR]) * W; pz = np.array([p[1] for p in PR]); nx = np.gradient(pz, px)
        for i in range(math.floor((a - x0 - dec) / W), math.ceil((b - x0 - dec) / W) + 1):
            xa = x0 + dec + i * W; xm, ym = xa + W / 2, (ya + yb) / 2
            q = [(xa, ya), (xa + W, ya), (xa + W, min(yb, y1)), (xa, min(yb, y1))]; plein = True; e = len(poly)
            for z in range(e):
                p, s = poly[z], poly[(z + 1) % e]; A, C = s[1] - p[1], -(s[0] - p[0]); cc = A * p[0] + C * p[1]; l = math.hypot(A, C)
                if any(A * v[0] + C * v[1] > cc + .012 * l for v in q): plein = False; q = coupe(q, A, C, cc) if q else q
            if not q or len(q) < 3 or (evite and evite(xm, ym)): continue
            if rnd.random() < pct * usure and plein and j > j0: continue
            up = rnd.uniform(0, .006) * usure; tl = rnd.gauss(0, .010) * usure; gl = 0.; 
            if rnd.random() < .02 * usure and plein: tl = rnd.uniform(-.09, .09); up = .014; gl = -rnd.uniform(.02, .07)
            u0, v0 = ((i + (dc if dec else 0)) / T["nx"]) % 1 + T["ox"], 1 - (j % int(T["ny"]) + 1) / T["ny"] + T["oy"]; n0 = len(V)
            if plein:
                for (yy, zz) in ((ya + gl, ep + .012 + up), (yb + gl, .004 + up)):
                    for m in range(nk): xx = xa + px[m] - (yy - ya) * tl; V.append((xx, yy, zz + pz[m])); N.append((-nx[m], (ep + .008) / H, 1.)); U.append((u0 + px[m] / k, v0 + (1 - (yy - ya - gl) / (H + rec)) / T["ny"] * .999))
                for m in range(nk - 1): F += [(n0 + m, n0 + m + 1, n0 + nk + m + 1), (n0 + m, n0 + nk + m + 1, n0 + nk + m)]
                n1 = len(V)                                  # the lower edge one sees from the street
                if nk == 3: V += [(V[n0][0], ya + gl, .004), (V[n0 + 2][0], ya + gl, .004), V[n0 + 2], V[n0 + 1], V[n0]] if j < j0 + 5 else [(V[n0][0], ya + gl, .012), (V[n0 + 2][0], ya + gl, .012), V[n0 + 1]]; m_ = 5 if j < j0 + 5 else 3; N += [(0, -1., .15)] * m_; U += [(U[n0 + m][0], v0 + e / T["ny"]) for m, e in ((0, .93), (2, .93), (2, .985), (1, .985), (0, .985))[:m_]]; F += [(n1, n1 + 1, n1 + 2)] + ([(n1, n1 + 2, n1 + 3), (n1, n1 + 3, n1 + 4)] if m_ == 5 else []); continue
                for m in range(nk): x_, z_ = V[n0 + m][0], V[n0 + m][2]; V.append((x_, ya + gl, z_)); N.append((0, -1., .15)); U.append((U[n0 + m][0], v0 + .985 / T["ny"])); V.append((x_, ya + gl, z_ - ep if P != "canal" or j > j0 else pz[m] * .55)); N.append((0, -1., .15)); U.append((U[n0 + m][0], v0 + .93 / T["ny"]))
                for m in range(nk - 1): z = n1 + 2 * m; F += [(z + 1, z + 3, z + 2), (z + 1, z + 2, z)]
                if P == "plate" and abs(tl) > .03: V += [(xa, ya, 0), V[n0], V[n0 + nk], (xa, yb, 0)]; N += [(-1, 0, .2)] * 4; U += [U[n0]] * 4; z = len(V) - 4; F += [(z, z + 1, z + 2), (z, z + 2, z + 3)]
            else:
                for (x_, y_) in q: V.append((x_, y_, .004 + (ep + .010) * (1 - (y_ - ya) / (H + rec)) + float(np.interp(x_ - xa, px, pz)))); N.append((0, .06, 1.)); U.append((u0 + (x_ - xa) / k, v0 + (1 - (y_ - ya) / (H + rec)) / T["ny"]))
                F += [(n0, n0 + m, n0 + m + 1) for m in range(1, len(q) - 1)]
    if not V: return
    N = np.array(N); N /= np.linalg.norm(N, axis=1, keepdims=True); B.tri(mat, r.P(np.array(V)), N[:, :1] * r.x + N[:, 1:2] * r.y + N[:, 2:] * r.z, np.array(U), t, F)
def faitiere(B, p, q, mat, t=0, rad=.115, evite=None):
    """The round tiles along a ridge from p to q, each a little over the next."""
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); u = (q - p) / L
    if B.loin or L < .1: return
    if mat == "kit_ardoise": mat = "kit_zinc"
    if mat == "kit_zinc": B.tube([p + u * L * i / 8 for i in range(9)], .06, "kit_zinc", 8, t, True); s = np.cross(u, (0, 0, 1)); s /= np.linalg.norm(s); [B.tri("kit_zinc", [p + g * s * .05, q + g * s * .05, q + g * s * .2 - np.array([0, 0, .14]), p + g * s * .2 - np.array([0, 0, .14])][::-g], (g * s * .6 + np.array([0, 0, .8])), [(0, 0), (L / 2, 0), (L / 2, .1), (0, .1)][::-g], t) for g in (-1, 1)]; return
    n = max(1, round(L / (.36 if not B.moyen else 2.)))
    for i in range(n):
        a, b = p + u * (L * i / n - .03), p + u * (L * (i + 1) / n); e = np.array([0, 0, B.r.uniform(-.006, .008)]); B.tube([a + e, b + e], [rad + .012, rad - .006], mat, 8, t, True, -1.75, 1.75, (0, 0, 1))
def gouttiere(B, a, b, mat="kit_zinc", rad=.072, retour=0):
    """A half round gutter from a to b with its hooks."""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; n = max(2, int(L / 1.2)); pen = np.array([0, 0, -.03]); P = [a + (b - a) * i / n + pen * i / n + np.array([0, 0, B.r.uniform(-.006, .004) if 0 < i < n else 0]) for i in range(n + 1)]
    if B.loin: return
    if B.moyen: return B.tube([P[0], P[-1]], rad, mat, 8)
    B.tube(P, rad, mat, 8, 0, False, math.pi / 2, math.pi * 1.5); B.tube(P, rad - .006, mat, 8, 0, False, math.pi * 1.5, math.pi / 2)
    for p, g in ((P[0], -1), (P[-1], 1)): A = np.linspace(math.pi / 2, math.pi * 1.5, 9); e = np.array([0, 0, 1.]); s = np.cross(u, e); Q = [p + (e * math.cos(z) + s * math.sin(z)) * rad for z in A]; B.tri(mat, Q[::g], u * g, np.zeros((9, 2)), 0); B.tri(mat, Q[::-g], -u * g, np.zeros((9, 2)), 0)
    s = np.cross(u, (0, 0, 1.)); B.tube([p + s * rad for p in P], .011, mat, 5); B.tube([p - s * rad for p in P], .008, mat, 4)
    for i in range(max(2, int(L / 1.1))): z = a + u * (L * (i + .5) / max(2, int(L / 1.1))); B.tube([z + (np.array([0, 0, 1.]) * math.cos(k) + s * math.sin(k)) * (rad + .006) + pen * .5 for k in np.linspace(math.pi / 2, math.pi * 1.5, 5)], .008, "kit_fer", 3)
def descente(B, r, x, y, recul, mat="kit_zinc", bas=.0, casse=False):
    """A down pipe from the gutter (y, at recul in front of the wall) along the wall to the ground."""
    if B.loin: return
    z = .085; P = [(x, y, recul), (x, y - .10, recul), (x, y - .28 - recul * .4, z + .03), (x, y - .4 - recul * .4, z)]; yb = .28 + bas; P += [(x, yb + .12, z), (x, yb, z + .02), (x, yb - .12, z + .16)]; B.tube([r.p(*p) for p in P], .046, mat, 9, 0, True)
    B.tour(r.p(x, y - .1, recul), [(.05, -.07), (.085, .02), (.09, .06)], mat, 9)
    n = 0 if B.moyen else max(2, int((y - 1) / 1.9))
    for i in range(n): h = .8 + (y - 1.6) * i / max(1, n - 1); B.tube([r.p(x, h, z), r.p(x, h + .045, z)], .054, mat, 9, 0, True); B.boite(r, x - .015, x + .015, h + .01, h + .035, 0, z, "kit_fer", "xXyYZ")
    a, b = r.p(x - .28, 0, -.1), r.p(x + .28, 0, .5); B.humide.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]), 0 if not casse else 0, y, .75 if casse else .45))
def coin(B, r, x, g, y0, y1, mat, t=0, l0=.44, l1=.26, h=.31, saillie=.026):
    """Corner stones up an edge of a front: g = +1 the edge is on the left (stones go right), -1 on the right. Two fronts meet: the long and the short ones alternate."""
    if B.loin: return B.boite(r, *((x, x + .34) if g > 0 else (x - .34, x)), y0, y1, 0, .02, mat, "Z", t)
    if B.moyen: h *= 2
    n = max(1, round((y1 - y0) / h)); h = (y1 - y0) / n
    for i in range(n):
        l = (l0 if (i + (g > 0)) % 2 else l1) + ((i * 7919) % 5) * .012; a, b = (x - saillie, x + l) if g > 0 else (x - l, x + saillie); B.boite(r, a, b, y0 + h * i + .004, y0 + h * (i + 1) - .004, -.01, saillie, mat, "Z", t, "x", .014, cz=.05)
def bandeau(B, r, x0, x1, y, h, s, mat, t=0, moulure=True):
    B.boite(r, x0, x1, y, y + h, 0, s, mat, "xXyYZ", t, "x", .012)
    if moulure and not B.loin: B.boite(r, x0 - .01, x1 + .01, y + h, y + h + .035, 0, s + .035, mat, "xXyYZ", t, "x", .02)
def cheminee(B, x, y, zb, zt, w, d, mat, t=0, pots=2, tourne=0.):
    """A stack from zb to zt."""
    r = R((x, y, 0), (1, 0, 0), (0, 0, 1)).ry(tourne)       # X east, Y up, Z south
    if B.loin: B.boite(r, -w / 2, w / 2, zb, zt, -d / 2, d / 2, mat, "xXYzZ", t); return
    n = max(1, round((zt - zb) / .5)); 
    for i in range(n): B.boite(r, -w / 2, w / 2, zb + (zt - zb) * i / n, zb + (zt - zb) * (i + 1) / n, -d / 2, d / 2, mat, "xXzZ", t, dec=(0, 0))
    for k, (y0, y1) in enumerate(((zt - .30, zt - .22), (zt - .10, zt - .03))): e = .035 + .02 * k; B.boite(r, -w / 2 - e, w / 2 + e, y0, y1, -d / 2 - e, d / 2 + e, mat, t=t)
    B.boite(r, -w / 2 - .08, w / 2 + .08, zt - .03, zt + .045, -d / 2 - .08, d / 2 + .08, "kit_pierre_taille", t=0, ch=.0)
    for i in range(pots):
        q = r.p((i - (pots - 1) / 2) * w / max(1, pots) * .95, zt + .04, 0); k = B.r.random(); h = .34 + .2 * k
        if k < .3: B.tour(q, [(.09, 0), (.09, h + .1), (.092, h + .1)], "kit_zinc", 9); B.tour(q + np.array([0, 0, h + .16]), [(.16, 0), (.10, .06), (.0, .10)], "kit_zinc", 9); [B.boite(R(q, (1, 0, 0), (0, 0, 1)).ry(z), -.01, .01, h + .06, h + .18, .08, .09, "kit_fer") for z in (0, 2.1, 4.2)]
        else: B.tour(q, [(.13, 0), (.13, .05), (.10, .08), (.092, h - .06), (.115, h - .04), (.12, h), (.095, h), (.08, h - .1)], "kit_tuile", 10)
    for g, fr in ((1, r), (-1, r.ry(math.pi))): B.boite(fr, -w / 2 - .06, w / 2 + .06, zb, zb + .02, d / 2, d / 2 + .05, "kit_zinc", "xXYZ")
def lucarne(B, r, F, x, y, w, h, o, cote=.18):
    """A dormer standing on the slope of the frame F (X along the gutter, Y up). r: the front under it. x along the front, y: height of its sill; its face stands where the slope reaches that height."""
    n, u = F.z, F.y; hz = lambda P: F.o[2] - (n[0] * (P[0] - F.o[0]) + n[1] * (P[1] - F.o[1])) / n[2]           # height of the slope over a place
    d = 0.; z0 = y - .12; q = r.p(x, 0, 0)
    while hz(q - r.z * d) < z0 + r.o[2] and d < 6: d += .02
    f = R(q - r.z * d, r.x, r.y, r.z); a, b = -w / 2 - cote, w / 2 + cote; pt = .62; ht = y + h + .16; faite = ht + (w / 2 + cote) * pt; m, t = o.get("ml", o["mur"]), o.get("tl", o.get("t", 0)); oo = {**o, "mur": m, "t": t}
    H = fenetre(B, f, 0, y, w, h, oo); mur(B, f, a, b, z0 - .3, faite, m, t, [H], [(pt, 1, ht + b * pt), (-pt, 1, ht + b * pt)], .4); pf = 0.
    while hz(f.p(0, 0, -pf)) < faite + f.o[2] + .3 and pf < 7: pf += .03
    # cheeks, cut by the slope
    ps = 0.
    while hz(f.p(0, 0, -ps)) < ht + f.o[2] and ps < 7: ps += .03
    for g in (-1, 1): X = b * g; Q = [(X, z0 - .3, 0), (X, ht, 0), (X, ht, -ps - .1), (X, z0 - .3, -.1)]; B.face(f, Q if g < 0 else Q[::-1], m, t, n=f.x * g)
    # its own little roof
    e = .16; av = .22; L = pf + av
    for g in (-1, 1):
        s = math.hypot(1, pt); Y = (-f.x * g + f.y * pt) / s; X = f.z * g if True else f.z; X = -f.z * -g; o_ = f.p((b + e) * g, ht - e * pt + .05, 0); q_ = R(o_, X, Y); q_ = q_ if q_.z[2] > 0 else R(o_, -X, Y); sg = 1 if q_.x @ f.z > 0 else -1; l = (b + e) * s; xa, xb = (-L + av, av) if sg > 0 else (-av, L - av)
        ev = lambda xx, yy, q_=q_: hz(q_.p(xx, yy, .0)) > q_.p(xx, yy, .0)[2] + .09
        tuiles(B, q_, [(xa, 0), (xb, 0), (xb, l), (xa, l)], o["toit"], .6, o.get("tt", 0), ev); s0, s1 = (av - .05, av) if sg > 0 else (-av, -av + .05)
        if not B.loin: B.boite(q_, *((-.0 - .02, av) if sg > 0 else (-av, .02)), 0, l, -.04, -.012, "kit_planches", "xXyz", 0, "y"); B.boite(q_, *sorted((s0, s1)), -.02, l + .02, -.13, .015, "kit_bois_peint", "xXyYzZ", o.get("tb", 8), "y"); B.boite(q_, *((-L + av, av) if sg > 0 else (-av, L - av)), -.012, .012, -.05, 0, "kit_bois_peint", "yz", o.get("tb", 8), "x")
    faitiere(B, f.p(0, faite + .06, av), f.p(0, faite + .06, -pf + .05), o["toit"], o.get("tt", 0), .095); 
    if not B.loin: B.boite(f, a - .1, b + .1, z0 - .10, z0 + .03, 0, .05, "kit_zinc", "xXyYZ")
    a_, b_ = f.p(a + .13, 0, -.12), f.p(b - .13, 0, -pf); return lambda P: ((min(a_[0], b_[0]) < P[0] < max(a_[0], b_[0])) and (min(a_[1], b_[1]) < P[1] < max(a_[1], b_[1])) and hz(P) > z0 + f.o[2] - .1 and hz(P) < (faite - abs((P - f.o) @ f.x) * pt) + f.o[2] - .12)
def garde(B, r, x0, x1, y, z, h=1., genre="fer", t=0):
    """A railing along X at depth z."""
    if B.loin and genre == "fer": return [B.boite(r, x0, x1, y + a, y + a + .03, z - .03, z, "kit_fer", "Zz") for a in (h - .03, h * .5)]
    if B.loin: return B.boite(r, x0, x1, y, y + h, z - .02, z, ("kit_bois_peint" if t else "kit_planches") if genre != "fer" else "kit_fer", "Zz", t, "y")
    L = x1 - x0
    if genre == "fer":
        B.boite(r, x0, x1, y + h - .015, y + h + .015, z - .025, z + .025, "kit_fer"); B.boite(r, x0, x1, y + .08, y + .10, z - .01, z + .01, "kit_fer"); n = max(2, int(L / (.12 if not B.moyen else .3)))
        for i in range(n + 1): x = x0 + L * i / n; k = .014 if i in (0, n) else .007; B.boite(r, x - k, x + k, y if i in (0, n) else y + .1, y + h, z - k, z + k, "kit_fer", "xXzZ")
        for i in range(0 if B.moyen else n):
            if i % 3 == 1: x = x0 + L * (i + .5) / n; B.tube([r.p(x + math.cos(a) * .045, y + h * .55 + math.sin(a) * .045, z) for a in np.linspace(0, 2 * math.pi, 9)], .006, "kit_fer", 4)
    else:                                                    # boards with a cut-out, as on the chalets
        if B.moyen: return B.boite(r, x0, x1, y + .06, y + h, z, z + .024, "kit_bois_peint" if t else "kit_planches", "xXzZY", t, "y")
        B.boite(r, x0, x1, y + h - .05, y + h + .02, z - .06, z + .05, "kit_poutre", fil="x", ch=.01); B.boite(r, x0, x1, y + .06, y + .13, z - .035, z + .0, "kit_poutre", fil="x"); n = max(3, round(L / .155)); w = L / n
        for i in range(n):
            x = x0 + w * i; e = w * .13; dc = (B.r.random() * 3, B.r.random() * 3)
            for a, b, c, d in ((x + .006, x + w - .006, y, y + h * .30), (x + .006, x + w / 2 - e, y + h * .30, y + h * .62), (x + w / 2 + e, x + w - .006, y + h * .30, y + h * .62), (x + .006, x + w - .006, y + h * .62, y + h - .03)): B.boite(r, a, b, c, d, z, z + .024, "kit_bois_peint" if t else "kit_planches", "xXzZyY", t, "y", 0, dc)
def balcon(B, r, x, y, w, prof, genre="fer", t=0, mat="kit_pierre_taille", bras=0):
    """A balcony: slab on brackets (or beams), railing on three sides, solid under the feet."""
    a, b = x - w / 2, x + w / 2; bois = genre != "fer"
    if bois:
        for i in range(max(2, round(w / 1.1)) + 1): z = a + .1 + (w - .2) * i / max(2, round(w / 1.1)); B.boite(r, z - .07, z + .07, y - .22, y - .04, 0, prof + .08, "kit_poutre", "xXyYZ", 0, "z", .015)
        n = max(2, int(prof / .15)); [B.boite(r, a, b, y - .04, y, prof * i / n + .003, prof * (i + 1) / n - .003, "kit_planches", "xXyYzZ" if i in (0, n - 1) else "yYzZ", 0, "x") for i in range(n)]
        for z in (x - (bras or w / 2 - .1), x + (bras or w / 2 - .1)): L = math.hypot(.7, prof - .2); q = R(r.p(z, y - .9, .02), r.x, (r.y * .7 + r.z * (prof - .2)) / L); B.boite(q, -.06, .06, 0, L, -.06, .06, "kit_poutre", "xXzZ", 0, "y")
    else:
        B.boite(r, a, b, y - .13, y, 0, prof, mat, "xXyYZ", 0, "x", .02); B.loin or B.boite(r, a + .04, b - .04, y - .19, y - .13, 0, prof - .05, mat, "xXyZ", 0, "x", .02)
        for z in np.linspace(a + .18, b - .18, max(2, round(w / 1.3))):
            for k, (h, p) in enumerate(((.10, prof * .82), (.10, prof * .58), (.10, prof * .32))): B.boite(r, z - .07, z + .07, y - .19 - .1 * (k + 1), y - .19 - .1 * k, 0, p, mat, "xXyZ", 0, "x", .03)
    g = "bois" if bois else "fer"; garde(B, r, a + .03, b - .03, y, prof - .04, .98, g, t)
    for s, X in ((-1, a + .04), (1, b - .04)): q = R(r.p(X, 0, 0), r.z * s, r.y); garde(B, q, *((0.02, prof - .05) if s > 0 else (-prof + .05, -.02)), y, 0. if not bois else -.0, .98, g, t)
    B.bloc(r, a, b, y - .2, y, 0, prof); B.bloc(r, a, b, y, y + 1., prof - .07, prof); B.bloc(r, a, a + .06, y, y + 1., 0, prof); B.bloc(r, b - .06, b, y, y + 1., 0, prof); coule(B, r, a, b, y - .2, 1.6, .8)
def lanterne(B, r, x, y, t=0):
    if B.loin or B.moyen: return
    B.boite(r, x - .04, x + .04, y - .02, y + .16, 0, .02, "kit_fer"); B.tube([r.p(x, y + .10, .02), r.p(x, y + .17, .10), r.p(x, y + .19, .2), r.p(x, y + .13, .24)], .008, "kit_fer", 5); q = r.p(x, y - .14, .24); B.tour(q, [(.0, .27), (.03, .25), (.10, .20), (.10, .185), (.075, .185)], "kit_fer", 6); B.tour(q, [(.055, 0), (.075, .185)], "Vitrage glass", 6); [B.tube([q + np.array([math.cos(a) * .056, math.sin(a) * .056, 0]), q + np.array([math.cos(a) * .076, math.sin(a) * .076, .185])], .006, "kit_fer", 4) for a in np.arange(6) * math.pi / 3]; B.tube([q + np.array([0, 0, .0]), q + np.array([0, 0, .11])], .016, "kit_bois_peint", 6, 8, True); B.tour(q, [(.0, -.03), (.06, -.015), (.06, .01)], "kit_fer", 6)
def cable(B, P, Q, mou=.12, rad=.009, n=10):
    P, Q = np.array(P, float), np.array(Q, float); B.loin or B.tube([P + (Q - P) * i / n - np.array([0, 0, mou * 4 * (i / n) * (1 - i / n)]) for i in range(n + 1)], rad, "kit_fer", 4)
def manque_crepi(B, r, x, y, rx, ry, m, t, dessous="kit_moellon"):
    """Plaster that fell: the stones behind, the broken edge of the plaster around."""
    if B.loin: return
    n = 15; A = [(math.cos(i * 2 * math.pi / n), math.sin(i * 2 * math.pi / n), B.r.uniform(.72, 1.12)) for i in range(n)]; I = [(x + c * rx * k, y + s * ry * k) for c, s, k in A]; O = [(x + c * (rx * k + .055), y + s * (ry * k + .055)) for c, s, k in A]
    B.face(r, [(*p, .0035) for p in I], dessous)
    for i in range(n): j = (i + 1) % n; e = .017; m0, m1 = [tuple(a + (b - a) * .25 for a, b in zip(I[k], O[k])) for k in (i, j)]; B.face(r, [(*I[i], .0035), (*I[j], .0035), (*m1, e), (*m0, e)][::-1], m, t); B.face(r, [(*m0, e), (*m1, e), (*O[j], 0), (*O[i], 0)][::-1], m, t)
def enseigne(B, r, x, y, num, w=.0, h=.0, potence=True):
    """An invented sign from our own picture kit_enseigne (4 across, 8 up for the wide ones; the round ones below). potence: hanging from an iron arm."""
    if potence:
        c = 16 + num % 4; u0, v0 = (num % 4) / 4, .75; d = .30; B.boite(r, x - .03, x + .03, y - .3, y + .12, 0, .02, "kit_fer"); B.tube([r.p(x, y, 0), r.p(x, y, .92)], .013, "kit_fer", 6, 0, True); B.tube([r.p(x, y - .26, .02), r.p(x, y - .10, .16), r.p(x, y - .02, .38), r.p(x, y, .55)], .009, "kit_fer", 5)
        for z in (.34, .78): B.tube([r.p(x, y, z), r.p(x, y - .10, z)], .005, "kit_fer", 4)
        q = R(r.p(x, y - .10 - 2 * d, .56), r.z, r.y); A = [(math.cos(i * math.pi / 10) * d, d + math.sin(i * math.pi / 10) * d) for i in range(20)]
        for g in (-1, 1): P = [q.p(a, b, .012 * g) for a, b in A][::g]; B.tri("kit_enseigne", P, q.z * g, [(u0 + .125 + a / d * .118 * g, v0 + .125 - (b - d) / d * .118) for a, b in A][::g], 0)
        for i in range(20): (a, b), (c_, e) = A[i], A[(i + 1) % 20]; B.face(q, [(a, b, .016), (a, b, -.016), (c_, e, -.016), (c_, e, .016)], "kit_fer")
    else:
        u0, v0 = (num % 2) / 2, (num // 2) / 8; B.boite(r, x - w / 2 - .05, x + w / 2 + .05, y - .05, y + h + .05, 0, .05, "kit_bois_peint", "xXyYZ", 13, "x", .012); B.face(r, [(x - w / 2, y, .055), (x + w / 2, y, .055), (x + w / 2, y + h, .055), (x - w / 2, y + h, .055)], "kit_enseigne", uv=[(u0 + .003, v0 + .122), (u0 + .497, v0 + .122), (u0 + .497, v0 + .003), (u0 + .003, v0 + .003)])
