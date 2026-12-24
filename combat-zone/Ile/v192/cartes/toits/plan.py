# Toits Blancs: the roofs of an old town under fresh snow, at the blue hour. West half first, then the mirror, then each half is dressed by hand.
LIEU = 'Vieille ville d’Ormont · 17 h 10, il neige'
def plan(C):
    R = C.R; Zv = V(0, 0, 1); T57 = math.tan(rad(57))
    # ---------- Materials ----------
    matiere('neige', 'toits_neige', 2.6, (5.9, 6.05, 6.5), relief=.8, taille=512)
    k = dict(dessus='neige'); mi = lambda n: dict(jeu=image(n, '_d', 1024), relief_jeu=image(n, '_n', 512), arm_jeu=image(n, '_a', 512))      # fine colour, relief at half the size: light to send
    matiere('pierre', None, 2.6, (1.12, 1.13, 1.16), relief=1.2, **mi('castle_wall_slates'), **k); matiere('taille', 'old_stone_wall_02', 3.2, (.92, .94, .98), gris=.6, taille=512, **k)
    matiere('enduit_o', 'yellow_plaster_02', 3.4, (2.5, 2.3, 2.1), taille=512, **k); matiere('enduit_g', None, 3., (1.40, 1.36, 1.32), **mi('worn_plaster_wall'), **k); matiere('enduit_r', None, 3.3, (1.75, 1.22, .98), **mi('worn_plaster_wall'), **k)
    matiere('brique', None, 1.5, (1.05, .92, .88), jeu='plus_grenade_red_brick_03_d.webp', relief_jeu='plus_grenade_red_brick_03_n.webp', **k); matiere('ardoises', None, 2.2, (.80, .87, 1.0), relief=1.2, **mi('grey_roof_tiles_02'), **k)
    matiere('zinc', 'metal_plate_02', 2.4, (4.2, 4.6, 5.1), gris=.9, metal=0, rug=.75, **k); matiere('planches', 'toits_bois', 2.0, (2.5, 2.4, 2.3), **k); matiere('bois', 'toits_bois', 2.0, (2.7, 2.2, 1.75)); matiere('bois_vert', 'toits_bois', 1.6, (.85, 1.5, 1.5)); matiere('bois_blanc', 'toits_bois', 1.6, (5.2, 6.6, 8.2), relief=.6)
    matiere('dalles', 'cobblestone_pavement', 2.4, (1.15, 1.12, 1.08), taille=512, **k); matiere('terre_cuite', None, 1, (.27, .125, .08), .9); matiere('drap', None, 1, (.62, .66, .72), .95, double=1); matiere('toile', None, 1, (.50, .44, .34), .95)
    matiere('lueur', None, 1, emission=(3.1, 1.62, .56)); matiere('lueur_b', None, 1, emission=(1.35, .62, .19)); matiere('lueur_c', None, 1, emission=(.46, .23, .085)); matiere('ampoule', None, 1, emission=(6., 3.6, 1.6)); matiere('vitre_bleue', None, 1, (.05, .08, .13), .12)
    matiere('glace', None, 1, (.62, .76, .92), .10, verre=1, opacite=.62); matiere('carreau', None, 1, (.62, .72, .80), .07, verre=1, opacite=.20); matiere('fumee', None, 1, (.62, .68, .80), 1., verre=1, opacite=.62, jeu='esct_fumee_d.webp'); matiere('bronze', None, 1, (.30, .20, .09), .45, metal=1)
    warm = (1, .62, .28)
    matiere('noir', None, 1, (.055, .057, .064), .7)
    # ---------- Small tools ----------
    def quad(a, b, c_, d, mat, c='gros', dur=False): C.tri([[tuple(a), tuple(b), tuple(c_)], [tuple(a), tuple(c_), tuple(d)]], mat, c=c, dur=dur)
    def anneau(a, b, za, zb, mat, c):
        for p in polys(a.difference(b)):
            t = triangule(p)
            if len(t): e = shapely.distance(shapely.points(t[..., 0], t[..., 1]), a.boundary) < 1e-6; C.tri(np.concatenate([t, np.where(e, za, zb)[..., None]], 2), mat, t / MAT[mat]['m'], c)
    def cap(p, z, h=.10, mat='neige', c='menu', bord=.03):
        """A cushion of snow on something flat."""
        for g in polys(p):
            a = g.buffer(bord, quad_segs=1).simplify(.004); b = g.buffer(-h * .22, quad_segs=1); d = g.buffer(-h * .85, quad_segs=1)
            if b.is_empty: continue
            anneau(a, b, z - .008, z + h * .72, mat, c)
            if d.is_empty: t = triangule(b) if b.geom_type == 'Polygon' else np.concatenate([triangule(q) for q in polys(b)]); C.tri(np.concatenate([t, np.full(t.shape[:2] + (1,), z + h * .72)], 2), mat, t / MAT[mat]['m'], c); continue
            anneau(b, d, z + h * .72, z + h, mat, c)
            for q in polys(d): t = triangule(q); C.tri(np.concatenate([t, np.full(t.shape[:2] + (1,), z + h)], 2), mat, t / MAT[mat]['m'], c)
    def ligne(a, b, e): return LineString([a[:2], b[:2]]).buffer(e, cap_style=2)
    def fil(a, b, fleche=.3, r=.012, mat='noir', n=9):
        a, b = V(a), V(b); n = n if fleche > .02 else 1; pt = [a.lerp(b, i / n) - V(0, 0, 4 * fleche * i / n * (1 - i / n)) for i in range(n + 1)]; T = []
        for p, q in zip(pt, pt[1:]):
            d = (q - p).normalized(); w = d.cross(Zv); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); o = [w * math.cos(t) * r * 1.3 + u * math.sin(t) * r * 1.3 for t in (1.57, 3.66, 5.76)]
            for i in range(3): e = (i + 1) % 3; T += [[p + o[i], q + o[e], p + o[e]], [p + o[i], q + o[i], q + o[e]]]
        C.tri(T, mat, c='menu')
    def boite(x0, y0, z0, x1, y1, z1, mat, c='gros', dur=True): C.sol(rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), z1, mat, z1 - z0, '', None, dur, c=c)
    def muret(a, b, h=.45, ep=.30, mat='enduit_g', n=.11, z=0., couv='taille', dur=True):
        """A low wall with its coping stones and its snow."""
        C.mur(a, b, h - .06, ep, mat, z, dur=dur); C.sol(ligne(a, b, ep / 2 + .05), z + h, couv, .07, dur=dur); cap(ligne(a, b, ep / 2 + .015), z + h, n * R.uniform(.85, 1.15), c='gros')
    def glacons(a, b, n, l=(.08, .34)):
        a, b = V(a), V(b)
        for _ in range(n):
            p = a.lerp(b, R.random()); h = R.uniform(*l) * R.uniform(.5, 1); r = .010 + h * .045; q = [p + V(math.cos(t) * r, math.sin(t) * r, 0) for t in (0, 2.1, 4.2)]; e = p - V(0, 0, h); C.tri([[q[i], e, q[(i + 1) % 3]] for i in range(3)], 'glace', c='menu')
    def fen(o, X, l=1.0, h=1.5, lum='lueur', volets='bois_vert', c='menu', neige=True, garde=0):
        """A window on a front that nobody passes: light, frame, glazing bars, sill, shutters. o: middle of its foot, X: along the wall (X x Z looks outside)."""
        o, X = V(o), V(X).normalized(); N = X.cross(Zv); q = lambda u, v, n: o + X * u + Zv * v + N * n
        quad(q(-l / 2, 0, .012), q(l / 2, 0, .012), q(l / 2, h, .012), q(-l / 2, h, .012), lum, c='menu')
        for a, b, w, d in ((q(-l / 2, 0, .03), q(-l / 2, h, .03), .09, .08), (q(l / 2, 0, .03), q(l / 2, h, .03), .09, .08), (q(-l / 2, h, .03), q(l / 2, h, .03), .08, .10), (q(0, 0, .03), q(0, h, .03), .05, .06), (q(-l / 2, h * .36, .025), q(l / 2, h * .36, .025), .05, .035), (q(-l / 2, h * .70, .025), q(l / 2, h * .70, .025), .05, .035)): C.poutre(a, b, w, d, 'bois_blanc', c)
        C.poutre(q(-l / 2 - .10, -.05, .07), q(l / 2 + .10, -.05, .07), .20, .08, 'taille', c)
        if neige: C.poutre(q(-l / 2 - .08, .02, .09), q(l / 2 + .08, .02, .09), .15, .07, 'neige', c)
        if volets:
            for s_ in (-1, 1): C.plaque(q(s_ * (l / 2 + .05 + l * .24), h / 2, .035), X, Zv, rect(-l * .235, -h / 2 - .02, l * .235, h / 2 + .02), .035, volets, c='menu', dur=False); [C.poutre(q(s_ * (l / 2 + .05 + l * .02), v, .06), q(s_ * (l / 2 + .05 + l * .46), v, .06), .07, .02, volets, 'menu') for v in (h * .18, h * .82)]
        if lum == 'lueur' and R.random() < .55:       # a curtain half drawn
            for s_ in (-1, 1): quad(q(s_ * l / 2, 0, .017), q(s_ * l * R.uniform(.20, .34), 0, .017), q(s_ * l * R.uniform(.12, .30), h, .017), q(s_ * l / 2, h, .017), 'lueur_b', c='menu') if s_ < 0 else quad(q(l * R.uniform(.20, .34), 0, .017), q(l / 2, 0, .017), q(l / 2, h, .017), q(l * R.uniform(.12, .30), h, .017), 'lueur_b', c='menu')
        if garde:
            for v in (.12, .85): C.poutre(q(-l / 2, v, .16), q(l / 2, v, .16), .03, .03, 'noir', 'menu')
            for i in range(9): C.poutre(q(-l / 2 + l * i / 8, .12, .16), q(-l / 2 + l * i / 8, .85, .16), .016, .016, 'noir', 'menu')
    def fenl(o, X, l, h, lum, volets=True):
        """The same seen from far: flat, a few triangles."""
        o, X = V(o), V(X).normalized(); N = X.cross(Zv); q = lambda u, v, n: tuple(o + X * u + Zv * v + N * n); r_ = lambda u0, v0, u1, v1, n, m: quad(q(u0, v0, n), q(u1, v0, n), q(u1, v1, n), q(u0, v1, n), m, 'menu')
        r_(-l / 2 - .09, -.05, l / 2 + .09, h + .09, .012, 'bois_blanc'); w = l / 2 - .03
        for u0 in (-w, .03):
            for v0, v1 in ((.04, h * .33), (h * .37, h * .67), (h * .71, h - .03)): r_(u0, v0, u0 + w - .03, v1, .024, lum)
        quad(q(-l / 2 - .14, .0, .02), q(-l / 2 - .14, -.02, .20), q(l / 2 + .14, -.02, .20), q(l / 2 + .14, .0, .02), 'neige', 'menu'); r_(-l / 2 - .14, -.12, l / 2 + .14, -.02, .20, 'neige')
        if volets: [r_(s_ * (l / 2 + .08 + l * .24) - l * .235, -.03, s_ * (l / 2 + .08 + l * .24) + l * .235, h + .04, .03, 'bois_vert') for s_ in (-1, 1)]
    def fumee(x, y, z, h=5., l=2.4):
        for a in (R.uniform(0, 90), R.uniform(90, 180)): X = V(math.cos(rad(a)), math.sin(rad(a)), 0); p = V(x, y, z); C.tri([[p - X * l * .30, p + X * l * .70, p + X * l * .70 + Zv * h], [p - X * l * .30, p + X * l * .70 + Zv * h, p - X * l * .30 + Zv * h]], 'fumee', [[(0, 0), (1, 0), (1, 1)], [(0, 0), (1, 1), (0, 1)]], 'verre')
    def souche(x, y, z0, z1, lx=1.2, ly=.6, pots=3, fum=0, mat='brique', c='gros', dur=True):
        """A chimney stack: corbelled bricks, crown, pots, snow."""
        boite(x - lx / 2, y - ly / 2, z0, x + lx / 2, y + ly / 2, z1 - .34, mat, c, dur)
        for i, (e, h) in enumerate(((.04, .10), (.08, .10), (.045, .08))): z = z1 - .34 + (0, .10, .20)[i]; C.sol(rect(x - lx / 2 - e, y - ly / 2 - e, x + lx / 2 + e, y + ly / 2 + e), z + h, mat, h, None, None, False, c=c)
        C.sol(rect(x - lx / 2 - .11, y - ly / 2 - .11, x + lx / 2 + .11, y + ly / 2 + .11), z1, 'taille', .06, dur=dur, c=c); cap(rect(x - lx / 2 - .08, y - ly / 2 - .08, x + lx / 2 + .08, y + ly / 2 + .08), z1, .13, c='menu')
        C.plaque((x, y - ly / 2 - .006, z0 + .16), (1, 0, 0), Zv, rect(-lx / 2 - .01, -.16, lx / 2 + .01, .10), .012, 'zinc', c='menu', dur=False)
        for i in range(pots):
            a = x + ((i + .5) / pots - .5) * (lx - .1) if lx >= ly else x; b = y if lx >= ly else y + ((i + .5) / pots - .5) * (ly - .1); h = R.uniform(.34, .55); C.tour(a, b, z1 + .02, [(.12, 0), (.095, h - .06), (.12, h), (.07, h - .06)], 'terre_cuite', 8, 'menu', False)
            if i == 0 and R.random() < .6: C.tour(a, b, z1 + h + .02, [(.012, 0), (.012, .16), (.17, .15), (.02, .26)], 'zinc', 8, 'menu', False)
        if fum: fumee(x, y, z1 + .45, fum)
    def pente(p, q, r, t, mat='ardoises', ep=.07, trous=None, dur=True, c='gros'):
        p, q, r, t = [V(k_) for k_ in (p, q, r, t)]; X = (q - p).normalized(); n = (q - p).cross(t - p).normalized(); Y = n.cross(X); f = lambda k_: ((k_ - p).dot(X), (k_ - p).dot(Y)); G = Polygon([f(k_) for k_ in (p, q, r, t)]); G = G.difference(trous) if trous is not None else G; C.plaque(p, X, Y, G, ep, mat, '', mat, c, dur)
    def bourrelet(a, b, r=.10, c='menu', mat='neige', apl=.75, n=5):
        """A long roll of snow (edge of a roof, ridge, wire)."""
        a, b = V(a), V(b); d = (b - a); L = d.length; d /= L; w = d.cross(Zv).normalized(); u = w.cross(d); loin = max(abs(a.x), abs(b.x)) > 19.5 or min(a.y, b.y) < -11.6 or max(a.y, b.y) > 12.2; n = 4 if loin else n; m = max(2, int(L / (2.4 if loin else 1.0))); P = []
        for i in range(m + 1): k_ = r * R.uniform(.72, 1.18) * (.35 if i in (0, m) else 1); o = a + d * (L * i / m); P.append([o + w * math.cos(2 * pi * j / n) * k_ + u * math.sin(2 * pi * j / n) * k_ * apl for j in range(n)])
        C.tri([t for i in range(m) for j in range(n) for t in ([P[i][j], P[i + 1][(j + 1) % n], P[i][(j + 1) % n]], [P[i][j], P[i + 1][j], P[i + 1][(j + 1) % n]])], mat, None, c)
    def gouttiere(a, b, r=.07, desc=None):
        C.tuyau([a, b], r, 'zinc', 7, 'menu')
        if desc is not None: p = V(a).lerp(V(b), desc); C.tuyau([p, p - V(0, 0, .25), p - V(0, 0, 1.36)], .045, 'zinc', 6, 'menu')
    def lucarne(xc, y, z, sg=-1, l=1.3, h=1.25, prof=1.3, lum='lueur', watt=170, m='enduit_g'):
        """A dormer window; sg: which way it looks (-1 south, 1 north)."""
        X = V(-sg, 0, 0); a, b = (xc + sg * l / 2, y), (xc - sg * l / 2, y); hp = l / 2 * 1.19; W = C.mur(a, b, h, .14, m, z, ouv=[surbaisse(l / 2, l * .60, h * .93, .10, h * .12)], haut=[(0, h), (l / 2, h + hp), (l, h)])
        o = V(xc, y + sg * .02, z + h * .12); q = lambda u, v, n_: o + X * u + Zv * v + V(0, sg, 0) * n_; w, hh = l * .60, h * .81; quad(q(-w / 2, 0, -.05), q(w / 2, 0, -.05), q(w / 2, hh, -.05), q(-w / 2, hh, -.05), lum, c='menu')
        for a_, b_, e, d in ((q(0, 0, -.02), q(0, hh, -.02), .06, .05), (q(-w / 2, hh * .35, -.02), q(w / 2, hh * .35, -.02), .05, .035), (q(-w / 2, hh * .70, -.02), q(w / 2, hh * .70, -.02), .05, .035), (q(-w / 2 + .03, 0, -.01), q(-w / 2 + .03, hh * .95, -.01), .07, .06), (q(w / 2 - .03, 0, -.01), q(w / 2 - .03, hh * .95, -.01), .07, .06)): C.poutre(a_, b_, e, d, 'bois_blanc', 'menu')
        C.poutre(q(-w / 2 - .12, -.04, .10), q(w / 2 + .12, -.04, .10), .22, .08, 'taille', 'menu'); bourrelet(q(-w / 2 - .10, .03, .12), q(w / 2 + .10, .03, .12), .07)
        for s_ in (-1, 1): C.mur((xc + s_ * (l / 2 - .05), y - sg * .07), (xc + s_ * (l / 2 - .05), y - sg * prof), h, .10, 'ardoises', z)
        e = .14; yf, yb = y + sg * (.07 + e), y - sg * prof; zb = z + h - e * 1.19; zr = z + h + hp + .06
        for s_ in (-1, 1): p0, p1 = V(xc + s_ * (l / 2 + e), yf, zb), V(xc + s_ * (l / 2 + e), yb, zb); r0, r1 = V(xc, yf, zr), V(xc, yb, zr); (pente(p0, p1, r1, r0) if s_ * -sg > 0 else pente(p1, p0, r0, r1)); bourrelet(p0 + V(-s_ * .06, 0, .13), p1 + V(-s_ * .06, 0, .13), .11)
        bourrelet((xc, yf, zr + .06), (xc, yb, zr + .06), .15); glacons((xc - l / 2 - e, yf, zb), (xc - l / 2 - e, yb, zb), 5); glacons((xc + l / 2 + e, yf, zb), (xc + l / 2 + e, yb, zb), 5)
        for s_ in (-1, 1): C.poutre((xc + s_ * (l / 2 + e), yf + sg * .01, zb), (xc, yf + sg * .01, zr), .05, .15, 'bois_blanc', 'menu')
        if watt: C.lampe(xc, y + sg * .55, z + h * .62, warm, watt, .15)
    def rail(a, b, h=.95): C.garde(a, b, h, 'noir', 1.3, .018, 0)
    def baie(x, y0, y1, h, sens): pass
    # Where people have walked: the snow is thin there and the floor shows.
    pistes = [LineString(p) for p in ([(-16.3, -4), (-15.8, .4), (-13, 1.4), (-10.6, 1.0), (-7.2, 1.2), (-4.6, .4), (-3.6, -1.4)], [(-16.3, -4), (-15.6, -6.6), (-14.6, -8.9)], [(-10.8, -8.7), (-10, -7.0), (-9.2, -4.4), (-7.2, -4.2), (-5.2, -4.6), (-3.8, -8.4), (0, -10.4)], [(-13.6, 4.6), (-13.4, 2.0)], [(-4.4, 4.6), (-4.4, 1.0)], [(-4.4, 3.8), (0, 3.8)], [(-5, -4.5), (-4.6, -1.5)], [(-1.2, -8.6), (0, -8.2)])]; tr = unary_union(pistes + [affinity.scale(p, -1, 1, origin=(0, 0)) for p in pistes])
    def neige(poly, z, base=.085, amp=.12, seuil=0., pas=.40, piste=True, ouvert=.28, seed=0.):
        """Real snow, with its waves and its paths, on a flat floor."""
        bd = poly.boundary
        def f(x, y):
            s_ = np.shape(x); x, y = np.ravel(x), np.ravel(y); P = shapely.points(x, y); d = base + (fbm(x * .55 + seed, y * .55, 0, 3) - .5) * 2 * amp + (fbm(x * 2.1, y * 2.1 + seed, 4., 2) - .5) * .05; b = shapely.distance(bd, P)
            if piste: d = d - .20 * np.exp(-(shapely.distance(tr, P) / .62) ** 2) * (.55 + .8 * fbm(x * 1.3, y * 1.3 + 9, 2., 2))
            return (z - .02 + np.maximum(d + .02, -.01) * np.clip(b / ouvert, 0, 1)).reshape(s_)
        if not piste: C.terre(poly, f, 'neige', pas, dur=False); return
        b_ = tr.buffer(.95, quad_segs=2).simplify(.05); C.terre(poly.difference(b_), f, 'neige', pas, dur=False); C.terre(poly.intersection(b_), f, 'neige', .24, dur=False)

    # ==================== THE WEST HALF ====================
    r = C.repere()
    # ---------- Terrace of the west house ----------
    TRAPPE = rect(-10.02, -9.5, -8.2, -7.9); JARDIN = rect(-14.4, -10.6, -11.2, -7.4)
    ouest = rect(-18.6, -11.2, -8.3, 4.7); C.sol(ouest.difference(TRAPPE).difference(rect(-18.6, -11.2, -12.7, 1.2)).difference(JARDIN), 0, 'zinc', .3); C.sol(rect(-18.6, -11.2, -12.7, 1.2).difference(JARDIN), 0, 'planches', .3); C.sol(JARDIN, .0, 'dalles', .3)
    for i in range(9): y = -6.9 + i * 1.32; C.poutre((-12.6, y, .02), (-8.5, y, .02), .035, .045, 'zinc', 'menu')
    neige(ouest.difference(rect(-10.3, -9.75, -8.2, -7.65)).difference(JARDIN.buffer(.1)).difference(rect(-13.1, -5.9, -12.5, -1.4)).difference(rect(-18.6, 4.45, -8.3, 4.8)).difference(rect(-8.62, -11.2, -8.2, 4.7)), 0, seed=3.)
    # Parapets along the street
    muret((-8.46, -11), (-8.46, -9.75), .95, mat='enduit_o'); muret((-8.46, -7.62), (-8.46, -5.55), .55, mat='enduit_o'); muret((-8.46, -2.85), (-8.46, .28), .55, mat='enduit_o'); rail((-8.42, 2.1, 0), (-8.42, 4.6, 0)); muret((-8.46, 2.12), (-8.46, 4.6), .22, .22, 'enduit_o')
    C.mur((-8.46, -2.0), (-8.46, -.9), 1.05, .34, 'enduit_o'); cap(ligne((-8.46, -2.0), (-8.46, -.9), .17), 1.05, .14, c='gros')
    muret((-18.5, -11.12), (-8.3, -11.12), 1.0, .34, mat='enduit_g')
    # The chimney wall that hides the start
    W = C.mur((-12.8, -5.75), (-12.8, -1.55), 2.62, .52, 'brique', haut=[(0, 2.62), (1.3, 2.62), (1.31, 2.25), (2.9, 2.25), (2.91, 2.62), (4.2, 2.62)]); C.enduit(W, 'd', 'enduit_g', manque=.5, seed=5); C.enduit(W, 'g', 'enduit_g', manque=.35, seed=9)
    for y0, y1, z in ((-5.75, -4.45, 2.62), (-4.44, -2.85, 2.25), (-2.84, -1.55, 2.62)): C.sol(rect(-13.13, y0 - .04, -12.47, y1 + .04), z + .07, 'taille', .07); cap(rect(-13.10, y0 - .02, -12.50, y1 + .02), z + .07, .15, c='gros')
    for y in (-5.4, -4.95, -2.4, -1.95): h = R.uniform(.4, .6); C.tour(-12.8, y, 2.7, [(.125, 0), (.10, h - .06), (.125, h), (.075, h - .06)], 'terre_cuite', 8, 'menu', False)
    # ---------- Winter garden ----------
    x0, y0, x1, y1 = JARDIN.bounds; PO = [(-9.8, -8.2), (-9.5, -7.9)]                                      # doors: west side, east side
    def pan(a, b, haut0, haut1, portes=()):
        """One glass side: plinth, posts, bars, panes."""
        a, b = V(*a, 0), V(*b, 0); L = (b - a).length; X = (b - a) / L; H = lambda u: haut0 + (haut1 - haut0) * u / L; su = unary_union([rect(p, 0, q, .5) for p, q in portes]) if portes else Polygon()
        C.plaque(a, X, Zv, rect(0, 0, L, .46).difference(su.buffer(.001)), .16, 'brique'); [C.poutre(a + X * u0 + Zv * .49, a + X * u1 + Zv * .49, .22, .06, 'bois_blanc') for g in polys(rect(0, 0, L, .1).difference(su)) for u0, _, u1, _ in [g.bounds]]
        n = round(L / .8); us = sorted(set([0., L] + [p for q in portes for p in q] + [L * i / n for i in range(n + 1) if not any(p - .25 < L * i / n < q + .25 for p, q in portes)]))
        for u in us: C.poutre(a + X * u, a + X * u + Zv * H(u), .075, .075, 'bois_blanc', dur=False)
        C.poutre(a + Zv * H(0), b + Zv * H(L), .11, .11, 'bois_blanc'); 
        for u, w in zip(us, us[1:]):
            if any(p - .01 <= u and w <= q + .01 for p, q in portes): C.poutre(a + X * u + Zv * 2.12, a + X * w + Zv * 2.12, .07, .08, 'bois_blanc'); s0 = 2.16
            else:
                s0 = .52; C.dur([[a + X * u, a + X * w, a + X * w + Zv * H(w)], [a + X * u, a + X * w + Zv * H(w), a + X * u + Zv * H(u)]]); C.poutre(a + X * u + Zv * 1.35, a + X * w + Zv * 1.35, .045, .045, 'bois_blanc', 'menu')
            if R.random() < .9: quad(a + X * u + Zv * s0, a + X * w + Zv * s0, a + X * w + Zv * H(w), a + X * u + Zv * H(u), 'carreau', c='verre')
    hb, hh = 2.35, 3.05
    pan((x0, y1), (x0, y0), hh, hb, [(y1 - PO[0][1], y1 - PO[0][0])]); pan((x0, y0), (x1, y0), hb, hb); pan((x1, y0), (x1, y1), hb, hh, [(PO[1][0] - y0, PO[1][1] - y0)]); pan((x1, y1), (x0, y1), hh, hh)
    for i in range(5): x = x0 + (x1 - x0) * i / 4; C.poutre((x, y0 - .15, hb), (x, y1 + .05, hh + .03), .055, .09, 'bois_blanc', 'gros')
    C.dur([[(x0, y0, hb + .06), (x1, y0, hb + .06), (x1, y1, hh + .08)], [(x0, y0, hb + .06), (x1, y1, hh + .08), (x0, y1, hh + .08)]])
    for i in range(4):
        a, b = x0 + (x1 - x0) * i / 4, x0 + (x1 - x0) * (i + 1) / 4
        quad((a, y0 - .15, hb + .06), (b, y0 - .15, hb + .06), (b, y1, hh + .09), (a, y1, hh + .09), 'carreau', c='verre'); e = (.0, .55, .25, .0)[i]; m_ = R.uniform(.3, .75)
        z = lambda y: hb + .075 + (hh - hb) * (y - y0) / (y1 - y0); g = tache((a + b) / 2, y0 + 1.6 * m_ + .1, .8, R, .5, 18).intersection(rect(a + .02, y0 - .16, b - .02, y1)); t = np.concatenate([triangule(q) for q in polys(g)]); C.tri(np.concatenate([t, (z(t[..., 1]) + .05)[..., None]], 2), 'neige', t / 2.6, 'menu'); C.tri(np.concatenate([t[:, ::-1], (z(t[:, ::-1][..., 1]) + .01)[..., None]], 2), 'neige', t[:, ::-1] / 2.6, 'menu')
    bourrelet((x0, y0 - .12, hb + .08), (x1, y0 - .12, hb + .08), .10); glacons((x0, y0 - .16, hb + .02), (x1, y0 - .16, hb + .02), 26); bourrelet((x0, y1 + .02, hh + .12), (x1, y1 + .02, hh + .12), .12)
    C.lampe(-12.8, -8.9, 2.0, warm, 210, .12); C.tour(-12.8, -8.9, 2.02, [(.0, 0), (.06, .03), (.07, .09), (.03, .15), (.0, .16)], 'ampoule', 8, 'menu', False); fil((-12.8, -8.9, 2.18), (-12.8, -8.9, 2.75), 0, .006); C.tour(-12.8, -8.9, 2.12, [(.20, 0), (.05, .14), (.02, .16)], 'zinc', 12, 'menu', False)
    # ---------- Stair down to the attic: a covered wooden bridge over the street ----------
    C.escalier(-5.52, -8.7, -2.6, 0, 180, 1.6, mat='bois', use=.006); q = [(-8.42, 1.18), (-6.0, .02)]
    for y, s_ in ((-9.56, 1), (-7.84, -1)):
        P = Polygon([(-8.42, -3.0), (-5.98, -3.0), (-5.98, .06), (-8.42, 1.20)]); fe_ = rect(-7.62, -.72, -6.86, -.12); C.plaque((0, y, 0), (1, 0, 0), Zv, P.difference(fe_), .10, 'planches'); quad((-7.62, y - .01, -.72), (-6.86, y - .01, -.72), (-6.86, y - .01, -.12), (-7.62, y - .01, -.12), 'carreau', c='verre'); C.poutre((-7.24, y, -.72), (-7.24, y, -.12), .04, .05, 'bois_blanc', 'menu'); C.dur([[(-7.7, y, -.8), (-6.8, y, -.8), (-6.8, y, 0)], [(-7.7, y, -.8), (-6.8, y, 0), (-7.7, y, 0)]])
        for x in (-8.3, -7.72, -6.76, -6.1): z = 1.18 - (x + 8.42) * .479; C.poutre((x, y - s_ * .075, -2.95), (x, y - s_ * .075, z), .07, .05, 'bois', 'menu')
        rail((-10.0, y, 0), (-8.45, y, 0)); C.poutre((-10.0, y, .0), (-10.0, y, 1.05), .09, .09, 'bois')
    pente((-6.0, -9.72, .02), (-6.0, -7.68, .02), (-8.5, -7.68, 1.24), (-8.5, -9.72, 1.24), 'zinc', .05); bourrelet((-8.45, -9.6, 1.30), (-8.45, -7.8, 1.30), .10); C.sol(rect(-8.42, -9.6, -5.98, -7.8), -3.0, 'planches', .08); C.poutre((-8.6, -9.4, -3.3), (-5.8, -9.4, -3.3), .16, .3, 'bois', 'menu'); C.poutre((-8.6, -8.0, -3.3), (-5.8, -8.0, -3.3), .16, .3, 'bois', 'menu')
    pl_ = rect(-8.40, -9.60, -6.10, -7.80); bp_ = pl_.boundary           # the roof of the hatch: deep snow that slides, the seams of the zinc come through
    def fp_(x, y):
        s_ = np.shape(x); x, y = np.ravel(x), np.ravel(y); d = shapely.distance(bp_, shapely.points(x, y)); k_ = (-x - 6.0) / 2.5; e = .10 + (fbm(x * .9 + 3, y * .9, 0, 3) - .5) * .26 + (fbm(x * 3.1, y * 3.1, 2., 2) - .5) * .07 - .10 * np.exp(-((y + 8.72) / .10) ** 2) - .07 * np.exp(-((y + 9.2) / .08) ** 2) - .07 * np.exp(-((y + 8.22) / .08) ** 2); return (.02 + 1.22 * k_ + .03 + np.maximum(e, -.05) * np.clip(d / .16, 0, 1)).reshape(s_)
    C.terre(pl_, fp_, 'neige', .20, dur=False); [C.poutre((-6.04, y, .085), (-8.48, y, 1.285), .035, .05, 'zinc', 'menu') for y in (-9.2, -8.72, -8.22)]
    o_ = V(-8.5, -8.7, 1.27); X_ = V(0, 1, 0); Y_ = V(-2.5, 0, 1.22).normalized() * -1; Pn = Polygon([(-1.0, .0), (1.0, .0)] + [(1.0 - 2.0 * i / 10, 2.52 - (R.uniform(.02, .12) if i % 4 else R.uniform(.3, .75))) for i in range(11)])
    N_ = X_.cross(Y_); sg_ = 1 if N_.z > 0 else -1; C.plaque(o_ + N_ * sg_ * .07, X_ * sg_, Y_, Pn if sg_ > 0 else affinity.scale(Pn, -1, 1, origin=(0, 0)), .12, 'neige', '', 'neige', dur=False)
    C.sol(rect(-8.45, -9.62, -8.28, -7.78), .0, 'taille', .1, dur=False)
    # ---------- The bridges ----------
    P = rect(-1.2, -2.0, 1.2, -.02).difference(Point(0, -2.35).buffer(1.55, 20)); C.plaque((-7.2, -4.2, 0), (1, 0, 0), Zv, P, 2.5, 'pierre'); C.sol(rect(-8.35, -5.45, -6.05, -2.95), 0.0, 'dalles', .12)
    for y in (-5.42, -2.98): W = C.mur((-8.62, y), (-5.8, y), .50, .26, 'pierre'); C.sol(ligne((-8.66, y), (-5.76, y), .17), .56, 'taille', .08); cap(ligne((-8.62, y), (-5.8, y), .14), .56, .12, c='gros')
    neige(rect(-8.4, -5.28, -6.0, -3.12), 0, .03, .07, seed=7., pas=.3)
    for i in range(7): y = .46 + i * .245; e = R.uniform(-.09, .09); C.poutre((-8.68 + e, y, .065 + R.uniform(-.008, .008)), (-5.72 + e, y, .065 + R.uniform(-.008, .008)), .225, .045, 'planches', 'gros', use=.004)
    C.sol(rect(-8.7, .34, -5.7, 2.06), .085, 'bois', .05, c='menu', dur=True); C.T[('menu', 'bois')].pop() if False else None
    for y in (.55, 1.85): C.poutre((-8.8, y, -.06), (-5.6, y, -.06), .14, .18, 'bois', 'menu')
    for x in (-8.5, -7.2, -5.9): C.poutre((x, 2.03, -.1), (x, 2.03, 1.0), .07, .07, 'bois', 'menu')
    fil((-8.5, 2.03, .92), (-7.2, 2.03, .92), .06, .012, 'toile'); fil((-7.2, 2.03, .92), (-5.9, 2.03, .92), .06, .012, 'toile'); fil((-8.5, 2.03, .52), (-7.2, 2.03, .52), .05, .012, 'toile'); fil((-7.2, 2.03, .52), (-5.9, 2.03, .52), .05, .012, 'toile'); C.dur([[(-8.5, 2.06, 0), (-5.9, 2.06, 0), (-5.9, 2.06, .95)], [(-8.5, 2.06, 0), (-5.9, 2.06, .95), (-8.5, 2.06, .95)]])
    for i in range(7):
        y = .46 + i * .245
        if i not in (2, 3, 4): cap(rect(-8.45, y - .10, -5.95, y + .10).difference(unary_union([Point(R.uniform(-8.3, -6.1), y + R.uniform(-.1, .1)).buffer(R.uniform(.05, .16), 3) for _ in range(4)])), .088, R.uniform(.03, .055), bord=.0)
    # ---------- Terrace of the middle house ----------
    centre = rect(-6.1, -11.2, 0, 4.7); CIEL_ = rect(-2.8, -8.0, -1.6, -6.4); tour_in = rect(-2.4, -2.4, 0, 2.4)
    C.sol(centre.difference(CIEL_).difference(rect(-.9, -7.6, 0, -3.1)), 0, 'dalles', .25, 'enduit_g'); neige(centre.difference(CIEL_.buffer(.24)).difference(rect(-3.05, -3.05, 0, 3.05)).difference(rect(-6.2, -11.2, -5.75, 4.7)).difference(rect(-1.3, -7.9, 0, -3)).difference(rect(-6.2, 4.45, 0, 4.8)).difference(rect(-.75, -9.55, 0, -8.75)), 0, seed=11.)
    muret((-5.94, -11), (-5.94, -9.75), .95, mat='enduit_r'); muret((-5.94, -7.62), (-5.94, -5.55), .55, mat='enduit_r'); muret((-5.94, -2.85), (-5.94, .28), .55, mat='enduit_r'); muret((-5.94, 2.12), (-5.94, 3.1), .55, mat='enduit_r'); muret((-6.1, -11.12), (0, -11.12), 1.0, .34, mat='enduit_g')
    # Skylight over the studio, open: light comes out, grenades go in
    for a, b in (((-2.86, -8.0), (-2.86, -6.4)), ((-1.54, -8.0), (-1.54, -6.4)), ((-2.92, -8.06), (-1.48, -8.06)), ((-2.92, -6.34), (-1.48, -6.34))): C.mur(a, b, .42, .12, 'zinc')
    o = V(-2.2, -6.34, .44); Y = V(0, math.cos(rad(62)) * -1, math.sin(rad(62)))
    for u in (-.66, 0, .66): C.poutre(o + V(u, 0, 0), o + V(u, 0, 0) + Y * 1.7, .06, .05, 'noir', 'menu')
    for v in (0, .85, 1.7): C.poutre(o + V(-.66, 0, 0) + Y * v, o + V(.66, 0, 0) + Y * v, .06, .05, 'noir', 'menu')
    quad(o + V(-.64, 0, 0), o + V(.64, 0, 0), o + V(.64, 0, 0) + Y * 1.7, o + V(-.64, 0, 0) + Y * 1.7, 'carreau', c='verre'); fil((-2.86, -7.9, .42), tuple(o + V(-.66, 0, 0) + Y * 1.65), 0, .008); bourrelet(o + V(-.66, 0, 0) + Y * 1.73, o + V(.66, 0, 0) + Y * 1.73, .05)
    # Glazed box, shut: low cover, lit from below
    boite(-5.8, -7.35, 0, -4.6, -5.85, .62, 'zinc')
    for s_ in (-1, 1): p = [(-5.86, -6.6 + s_ * .8, .62), (-4.54, -6.6 + s_ * .8, .62), (-4.54, -6.6, .96), (-5.86, -6.6, .96)]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]] if s_ < 0 else [[p[1], p[0], p[3]], [p[1], p[3], p[2]]], 'lueur_b', c='menu', dur=True); [C.poutre(V(x, -6.6 + s_ * .8, .64), V(x, -6.6, .98), .05, .04, 'noir', 'menu') for x in (-5.84, -5.42, -4.98, -4.56)]
    C.tri([[(-5.86, -7.4, .62), (-5.86, -6.6, .96), (-5.86, -5.8, .62)], [(-4.54, -5.8, .62), (-4.54, -6.6, .96), (-4.54, -7.4, .62)]], 'zinc', c='menu'); C.poutre((-5.9, -6.6, .98), (-4.5, -6.6, .98), .08, .05, 'zinc', 'menu'); bourrelet((-5.8, -6.6, 1.02), (-4.6, -6.6, 1.02), .07); C.lampe(-5.2, -6.6, 1.35, warm, 80, .25)
    # Chimneys that cut the view, planter, wood store
    souche(-5.0, -1.0, 0, 2.45, .62, 1.25, 3, 0); souche(-9.6, 2.7, 0, 2.5, 1.35, .66, 3, 4.5); souche(-5.46, 3.86, 0, 3.0, .98, 1.36, 4, 5.5)
    boite(-11.3, -2.0, 0, -9.6, -1.3, .80, 'planches'); [C.poutre((x, y, 0), (x, y, .86), .09, .09, 'bois', 'menu') for x in (-11.3, -9.6) for y in (-2.0, -1.3)]; cap(rect(-11.25, -1.95, -9.65, -1.35), .78, .20, c='gros')
    # ---------- North: a row of steep roofs, the zinc walk behind it ----------
    Zh = 1.4; yr = 5.75; zr = Zh + 1.12 * T57
    def rang(xa, xb, ga=True, gb=True, lu=None, m='enduit_o'):
        """A piece of the row of roofs between the terraces and the walk."""
        pente((xa, 4.52, Zh - .16), (xb, 4.52, Zh - .16), (xb, yr, zr), (xa, yr, zr)); pente((xb, 6.88, Zh), (xa, 6.88, Zh), (xa, yr, zr), (xb, yr, zr)); C.tuyau([(xa - .03, yr, zr + .02), (xb + .03, yr, zr + .02)], .075, 'zinc', 7, 'menu')
        W = C.mur((xb, 4.66) if False else (xa, 4.7), (xb, 4.7), Zh, .28, m); bourrelet((xa, 4.50, Zh - .02), (xb, 4.50, Zh - .02), .13); bourrelet((xa, yr, zr + .09), (xb, yr, zr + .09), .17); glacons((xa, 4.40, Zh - .14), (xb, 4.40, Zh - .14), int((xb - xa) * 9)); gouttiere((xa - .05, 4.42, Zh - .16), (xb + .05, 4.42, Zh - .16), .07, .94 if xb - xa > 2 else None)
        for x, on, s_ in ((xa, ga, -1), (xb, gb, 1)):
            if on: X = V(0, -s_, 0) if s_ < 0 else V(0, 1, 0); P = Polygon([(4.58, 0), (6.8, 0), (6.8, Zh - .06), (yr, zr - .1), (4.58, Zh - .16)]); C.plaque((x - s_ * .12, 0, 0), (0, 1, 0), Zv, P, .24, m)
    rang(-18.6, -14.5, False, True); rang(-12.7, -8.3, True, True); rang(-6.1, -5.24, True, True, m='enduit_r'); rang(-3.56, -1.1, True, True, m='enduit_r')
    marche = unary_union([rect(-16.9, 6.8, -8.3, 9.3), rect(-8.3, 6.8, -6.1, 10.5), rect(-6.1, 6.8, -4.3, 9.3), rect(-4.3, 6.8, 0, 10.3)]); trou_e = [rect(-14.5, 4.5, -12.7, 6.8), rect(-5.24, 4.5, -3.56, 6.8)]; C.sol(unary_union([marche, rect(-1.1, 4.7, 0, 6.82)]), Zh, 'zinc', .22)
    C.escalier(-13.6, 4.6, 0, Zh, 90, 1.8, .275, 'taille'); C.escalier(-4.4, 4.6, 0, Zh, 90, 1.68, .275, 'taille')
    neige(marche.buffer(-.05).difference(rect(-10.9, 8.42, -9.6, 9.4)).difference(rect(-3.5, 6.7, -1.9, 8.45)).difference(rect(-.9, 8.5, 0, 10.4)).difference(rect(-7.9, 8.95, -6.5, 10.25)), Zh, .05, .09, piste=False, seed=21.)
    for i in range(16):         # duckboards, half under the snow
        x = -13.0 + i * .52
        if x < -8.5: C.poutre((x, 7.0, Zh + .05), (x, 8.2, Zh + .05), .11, .035, 'planches', 'menu', use=.004)
    # The great north roof, its gutter wall, its dormers
    for xa, xb, yb in ((-18.6, -8.3, 9.3), (-6.1, -4.3, 9.3), (-4.3, 0, 10.3)):
        boite(xa, yb, Zh - .2, xb, yb + .2, Zh + .34, 'enduit_o' if xa < -8 else 'enduit_r'); zt = Zh + .30 + (12.4 - yb - .1) * T57; pente((xa, yb + .06, Zh + .30), (xb, yb + .06, Zh + .30), (xb, 12.4, zt), (xa, 12.4, zt)); pente((xb, 14.4, zt - 2 * T57), (xa, 14.4, zt - 2 * T57), (xa, 12.4, zt), (xb, 12.4, zt), c='menu', dur=False); bourrelet((xa, yb + .06, Zh + .44), (xb, yb + .06, Zh + .44), .15); bourrelet((xa, 12.4, zt + .08), (xb, 12.4, zt + .08), .2); C.tuyau([(xa, 12.4, zt), (xb, 12.4, zt)], .09, 'zinc', 7, 'menu')
        for x, s_ in ((xa, -1), (xb, 1)):
            if xa > -18 or x == xb:
                if x != 0: P = Polygon([(yb + .02, Zh - .2), (12.4, Zh - .2), (12.4, zt - .1), (yb + .02, Zh + .2)]); C.plaque((x - s_ * .1, 0, 0), (0, 1, 0), Zv, P, .2, 'enduit_o' if xa < -8 else 'enduit_r')
    lucarne(-14.9, 9.34, Zh + .05, -1); lucarne(-12.0, 9.34, Zh + .05, -1, lum='lueur_c', watt=0); lucarne(-5.15, 9.30, Zh + .05, -1, l=1.2)
    souche(-10.25, 8.86, Zh, Zh + 2.5, 1.2, .72, 3, 5.); souche(-2.7, 7.6, Zh, Zh + 2.35, 1.35, 1.55, 4, 0)
    # Water tank on a brick foot, at the end of the walk
    boite(-17.0, 7.4, Zh - .1, -15.7, 8.8, Zh + .55, 'brique'); C.tour(-16.35, 8.1, Zh + .55, [(.70, 0), (.70, .06), (.66, .08), (.66, 1.5), (.70, 1.53), (.70, 1.58), (.10, 1.85), (0, 1.88)], 'zinc', 18); [C.tour(-16.35, 8.1, Zh + .55 + z, [(.675, 0), (.69, .02), (.675, .05)], 'noir', 18, 'menu', False) for z in (.35, .8, 1.2)]; cap(Point(-16.35, 8.1).buffer(.52, 5), Zh + 2.24, .17); C.tuyau([(-15.6, 8.1, Zh + .2), (-15.72, 8.1, Zh + .75)], .04, 'zinc', 6, 'menu'); C.dur([[(-18.6, 6.8, 0), (-16.9, 6.8, 0), (-16.9, 6.8, 6)], [(-16.9, 6.8, 0), (-16.9, 9.4, 0), (-16.9, 9.4, 6)], [(-16.9, 6.8, 0), (-16.9, 9.4, 6), (-16.9, 6.8, 6)]])
    pente((-18.7, 6.9, Zh), (-16.95, 6.9, Zh), (-16.95, 9.4, Zh + 2.2), (-18.7, 9.4, Zh + 2.2))
    # The flat roof that joins the two houses over the street: skylight, railing on the north, lit windows under it
    muret((-8.3, 10.42), (-6.1, 10.42), .95, .24, 'brique', z=Zh); boite(-7.85, 9.02, Zh, -6.55, 10.2, Zh + .55, 'zinc')
    p = [(-7.9, 8.97, Zh + .55), (-6.5, 8.97, Zh + .55), (-6.5, 10.25, Zh + .92), (-7.9, 10.25, Zh + .92)]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'lueur', c='menu', dur=True); boite(-7.9, 10.2, Zh + .3, -6.5, 10.26, Zh + .93, 'zinc', 'menu'); [C.poutre(V(x, 8.97, Zh + .57), V(x, 10.25, Zh + .94), .05, .04, 'noir', 'menu') for x in (-7.88, -7.42, -6.96, -6.52)]; C.tri([[(-7.9, 8.97, Zh + .55), (-7.9, 10.25, Zh + .92), (-7.9, 10.25, Zh + .55)], [(-6.5, 8.97, Zh + .55), (-6.5, 10.25, Zh + .55), (-6.5, 10.25, Zh + .92)]], 'zinc', c='menu'); C.lampe(-7.2, 9.3, Zh + 1.35, warm, 110, .25)
    W = C.mur((-8.3, 6.94), (-6.1, 6.94), 4.6, .28, 'enduit_o', -3.2, ouv=[surbaisse(1.1, 1.9, 1.0, .4)]); muret((-8.3, 6.86), (-6.1, 6.86), .30, .2, 'enduit_o', z=Zh - .02, n=.09); [fen((-7.75 + i * 1.1, 6.80, -1.55), (1, 0, 0), .62, 1.5, 'lueur' if i else 'lueur_b', None) for i in range(2)]; C.corniche(W, 4.05, 'd', .10, .14, 'taille'); C.sol(rect(-8.3, 6.94, -6.1, 10.5), -2.2, 'planches', .2, c='menu', dur=False)
    # ---------- The end on the west: the neighbour's roof ----------
    muret((-18.62, -11.2), (-18.62, 4.7), .85, .3, 'enduit_r'); pente((-18.78, -11.4, .72), (-18.78, 4.6, .72), (-22.3, 4.6, .72 + 3.5 * 1.30), (-22.3, -11.4, .72 + 3.5 * 1.30)); bourrelet((-18.86, 4.5, .95), (-18.86, -11.3, .95), .16); bourrelet((-22.3, 4.6, 5.4), (-22.3, -11.4, 5.4), .22); C.tri([[(-18.78, -11.4, .72), (-18.78, -11.4, -3), (-22.3, -11.4, -3)], [(-18.78, -11.4, .72), (-22.3, -11.4, -3), (-22.3, -11.4, 5.27)]], 'enduit_r', c='menu')
    for y, lu, wt in ((-2.0, 'lueur', 170), (-7.6, 'lueur_b', 60)):  # dormers that look east
        l, h = 1.3, 1.2; z = 1.05; x = -19.0; hp = l / 2 * 1.19; C.mur((x, y - l / 2), (x, y + l / 2), h, .14, 'enduit_r', z, ouv=[fenetre(l / 2, .8, .16, .95)], haut=[(0, h), (l / 2, h + hp), (l, h)]); fen((x + .045, y, z + .16), (0, 1, 0), .72, .93, lu, None, neige=False); C.poutre((x + .14, y - .56, z + .12), (x + .14, y + .56, z + .12), .2, .07, 'taille', 'menu'); bourrelet((x + .16, y - .52, z + .19), (x + .16, y + .52, z + .19), .07)
        for s_ in (-1, 1): C.mur((x - .07, y + s_ * (l / 2 - .05)), (x - 1.6, y + s_ * (l / 2 - .05)), h, .1, 'ardoises', z); p0, p1 = V(x + .2, y + s_ * (l / 2 + .14), z + h - .16), V(x - 1.7, y + s_ * (l / 2 + .14), z + h - .16); r0, r1 = V(x + .2, y, z + h + hp + .06), V(x - 1.7, y, z + h + hp + .06); (pente(p1, p0, r0, r1) if s_ < 0 else pente(p0, p1, r1, r0)); bourrelet(p0 + V(0, -s_ * .07, .13), p1 + V(0, -s_ * .07, .13), .11); glacons(p0, p1, 6); C.poutre((x + .21, y + s_ * (l / 2 + .14), z + h - .16), (x + .21, y, z + h + hp + .06), .05, .15, 'bois_blanc', 'menu')
        bourrelet((x + .2, y, z + h + hp + .12), (x - 1.7, y, z + h + hp + .12), .15)
        if wt: C.lampe(x + .6, y, z + .75, warm, wt, .15)
    # ---------- The fronts over the street ----------
    def facade(x, s_, ya, yb, zt, zb, m, trous=()):
        """The upper storeys down to the dark street: s_ = 1 looks east. Big squares lit at their corners, windows."""
        n, k_ = max(1, round((yb - ya) / 1.5)), max(1, round((zt - zb) / 1.6)); ys, zs = np.linspace(ya, yb, n + 1), np.linspace(zb, zt, k_ + 1); T = []
        for i in range(n):
            for j in range(k_):
                a, b, c_, d = [(x, ys[i], zs[j]), (x, ys[i + 1], zs[j]), (x, ys[i + 1], zs[j + 1]), (x, ys[i], zs[j + 1])]; T += [[a, b, c_], [a, c_, d]] if s_ > 0 else [[a, c_, b], [a, d, c_]]
        C.tri(T, m, c='menu', dur=True); y = ya + 1.3
        while y < yb - .9:
            for z in (-5.6, -8.6, -11.4):
                if z > zb: fenl((x, y, z), (0, s_, 0), .95, 1.55, R.choice(('lueur', 'lueur_b', 'lueur_c', 'vitre_bleue', 'vitre_bleue')), R.random() < .7)
            y += R.uniform(2.3, 2.8)
        C.poutre((x + s_ * .06, ya, -3.55), (x + s_ * .06, yb, -3.55), .14, .16, 'taille', 'menu')
    facade(-8.3, 1, -11.2, 12.4, -3.6, -14.2, 'enduit_o'); facade(-6.1, -1, -11.2, 12.4, -3.6, -14.2, 'enduit_r')
    W1 = C.mur((-8.43, -11.2), (-8.43, 7.0), 3.4, .26, 'enduit_o', -3.6, ouv=[rect(1.65, .6, 3.35, 4)], dos=''); W2 = C.mur((-5.85, 7.0), (-5.85, -11.2), 3.45, .5, 'enduit_r', -3.6, ouv=[rect(14.85, .98, 16.5, 4), fenetre(12.75, 1.0, 1.95, .95)])
    for y in (-6.6, -.6, 3.6): fen((-8.29, y, -2.7), (0, 1, 0), .9, 1.45, R.choice(('lueur', 'lueur_b', 'vitre_bleue')))
    for y in (-3.6, .2, 3.2): fen((-6.11, y, -2.7), (0, -1, 0), .9, 1.45, R.choice(('lueur', 'lueur_b', 'vitre_bleue')))
    for x, a, b in ((-8.24, -11.2, 7), (-6.16, -11.2, 7)): C.poutre((x, a, -.33), (x, b, -.33), .22, .12, 'taille', 'menu')
    # ---------- The studio under the terrace (west half) ----------
    C.sol(rect(-6.1, -9.95, 0, -4.45), -2.6, 'bois', .2); C.T[('gros', 'bois')][-1] = C.T[('gros', 'bois')][-1]
    C.mur((0, -9.88), (-5.6, -9.88), 2.36, .2, 'enduit_g', -2.6, dos=''); C.mur((-5.6, -4.52), (0, -4.52), 2.36, .2, 'enduit_g', -2.6, dos='')
    for x in (-5.3, -3.6, -1.2): C.poutre((x, -9.8, -.36), (x, -4.6, -.36), .16, .20, 'bois', dur=False, use=.01)
    C.poutre((-5.6, -7.2, -.40), (-2.9, -7.2, -.40), .18, .26, 'bois', dur=False, use=.01); C.poutre((-3.6, -7.2, -2.6), (-3.6, -7.2, -.5), .17, .17, 'bois', dur=True, use=.01); [C.poutre((-3.6, -7.2, -.95), (-3.6 + s_ * .5, -7.2, -.45), .10, .12, 'bois', 'menu') for s_ in (-1, 1)]
    C.lampe(-3.7, -6.0, -1.05, (1, .72, .46), 330, .12); C.lampe(-4.9, -8.7, -.75, (1, .70, .42), 150, .1); C.lampe(-1.5, -8.9, -.9, (1, .72, .46), 230, .15)
    C.miroir(r)

    # ==================== THE MIDDLE ====================
    S = C.mur((-3, -2.7), (3, -2.7), 4.3, .6, 'pierre', ouv=[surbaisse(1.5, 1.05, 2.35, .18, 1.05), surbaisse(4.5, 1.05, 2.35, .18, 1.05), rect(2.05, 3.3, 3.95, 9)], claveaux=(.26, .03, 'taille')); N = C.mur((3, 2.7), (-3, 2.7), 4.3, .6, 'pierre', ouv=[surbaisse(1.5, 1.05, 2.35, .18, 1.05), surbaisse(4.5, 1.05, 2.35, .18, 1.05), rect(2.15, 3.3, 3.85, 9)], claveaux=(.26, .03, 'taille'))
    Wo = C.mur((-2.7, 2.4), (-2.7, -2.4), 4.3, .6, 'pierre', ouv=[surbaisse(3.8, 1.62, 2.30, .28)], claveaux=(.30, .035, 'taille')); E = C.mur((2.7, -2.4), (2.7, 2.4), 4.3, .6, 'pierre', ouv=[surbaisse(1.0, 1.62, 2.30, .28)], claveaux=(.30, .035, 'taille'))
    for M in (S, N, Wo, E): C.corniche(M, 3.18, 'd', .10, .16, 'taille')
    C.sol(rect(-2.42, -2.42, 2.42, 2.42), 3.3, 'planches', .10, 'bois'); [C.poutre((x, -2.4, 3.09), (x, 2.4, 3.09), .17, .22, 'bois', dur=False, use=.012) for x in (-2.0, -1.0, 0, 1.0, 2.0)]
    G = C.mur((0, -2.4), (0, -.42), 3.0, .66, 'pierre'); C.enduit(G, 'd', 'enduit_g', manque=.4, zone=rect(0, 0, 9, 2.7)); C.enduit(G, 'g', 'enduit_g', manque=.5, zone=rect(0, 0, 9, 2.7))
    C.enduit(N, 'g', 'enduit_g', manque=.45, zone=rect(.6, 0, 5.4, 2.95), seed=3); C.enduit(S, 'g', 'enduit_g', manque=.55, zone=rect(.6, 0, 5.4, 2.95), seed=4); C.enduit(E, 'g', 'enduit_g', manque=.4, zone=rect(0, 0, 9, 2.95), seed=6); C.enduit(Wo, 'g', 'enduit_g', manque=.5, zone=rect(0, 0, 9, 2.95), seed=8)
    # parapet of the platform: coping and snow
    for a, b in (((-3, -2.7), (-.95, -2.7)), ((.95, -2.7), (3, -2.7)), ((-3, 2.7), (-.85, 2.7)), ((.85, 2.7), (3, 2.7)), ((-2.7, -2.4), (-2.7, 2.4)), ((2.7, -2.4), (2.7, 2.4))): C.sol(ligne(a, b, .36), 4.37, 'taille', .08); cap(ligne(a, b, .32), 4.37, .15, c='gros')
    neige(rect(-2.4, -2.4, 2.4, 2.4), 3.3, .028, .05, pas=.26, piste=False, seed=31.)
    # four posts, the pyramid of slates, its bell
    for x in (-2.6, 2.6):
        for y in (-2.6, 2.6): C.poutre((x, y, 4.3), (x, y, 6.15), .24, .24, 'bois', use=.012, dur=True); [C.poutre((x, y, 5.45), (x - math.copysign(.62, x) * i, y - math.copysign(.62, y) * (1 - i), 6.05), .11, .13, 'bois', 'menu') for i in (0, 1)]
    for a, b in (((-2.75, -2.6), (2.75, -2.6)), ((-2.75, 2.6), (2.75, 2.6)), ((-2.6, -2.75), (-2.6, 2.75)), ((2.6, -2.75), (2.6, 2.75))): C.poutre((*a, 6.2), (*b, 6.2), .22, .24, 'bois', use=.01)
    e = 3.45; zt = 9.7
    for i in range(4): p = [V(x, y, 6.16) for x, y in ((-e, -e), (e, -e), (e, e), (-e, e))]; a, b = p[i], p[(i + 1) % 4]; t = V(0, 0, zt); m_ = (a + b) / 2; X = (b - a).normalized(); n = (b - a).cross(t - a).normalized(); Y_ = n.cross(X); f = lambda k_: ((k_ - a).dot(X), (k_ - a).dot(Y_)); C.plaque(a, X, Y_, Polygon([f(a), f(b), f(t)]), .07, 'ardoises', 'bois', 'ardoises'); bourrelet(a + V(0, 0, .16) - n * 0 + (t - a) * .02, b + V(0, 0, .16), .16); bourrelet(a + V(0, 0, .10), t + V(0, 0, .02), .09); glacons(a - V(0, 0, .02), b - V(0, 0, .02), 26, (.12, .55))
    C.tour(0, 0, zt - .15, [(.16, 0), (.10, .2), (.13, .32), (.05, .42), (.03, 1.5), (0, 1.55)], 'zinc', 10, 'menu', False); C.poutre((-.55, 0, zt + 1.05), (.5, 0, zt + 1.05), .02, .03, 'noir', 'menu'); C.plaque((.5, 0, zt + 1.05), (1, 0, 0), Zv, Polygon([(-.05, -.13), (.42, 0), (-.05, .13), (.04, 0)]), .012, 'noir', c='menu', dur=False)
    C.poutre((-2.6, 0, 6.12), (2.6, 0, 6.12), .2, .24, 'bois', use=.01); C.tour(0, 0, 5.28, [(.46, 0), (.43, .05), (.35, .18), (.29, .40), (.26, .56), (.20, .66), (.05, .72), (.04, .84)], 'bronze', 20, 'menu', False); C.tour(0, 0, 5.28, [(.40, .02), (.30, .3), (.2, .6)], 'noir', 16, 'menu', False); C.tour(0, 0, 5.18, [(0, 0), (.06, .04), (.05, .12), (.015, .16), (.015, .5)], 'noir', 8, 'menu', False)
    for x, y in ((-1.75, -1.75), (1.75, 1.75)): fil((x, y, 6.1), (x, y, 5.72), 0, .007); C.tour(x, y, 5.30, [(.05, 0), (.11, .03), (.125, .30), (.02, .42)], 'noir', 6, 'menu', False); C.tour(x, y, 5.34, [(.112, 0), (.126, .22)], 'lueur', 6, 'menu', False); C.lampe(x, y, 5.15, warm, 120, .12)
    # two lanterns at the doors, one in the room
    for s_ in (-1, 1):
        x = s_ * 3.38; C.poutre((s_ * 3.0, -.02, 2.72), (x, -.02, 2.72), .03, .03, 'noir', 'menu'); C.poutre((s_ * 3.0, -.02, 2.42), (x, -.02, 2.70), .02, .02, 'noir', 'menu'); C.tour(x, -.02, 2.26, [(.05, 0), (.10, .02), (.12, .30), (.02, .42), (.01, .46)], 'noir', 6, 'menu', False); C.tour(x + s_ * .012, -.02, 2.30, [(.105, 0), (.118, .22)], 'lueur', 6, 'menu', False); C.lampe(x + s_ * .22, -.02, 2.32, warm, 170, .10)
    fil((0, .9, 2.98), (0, .9, 2.42), 0, .007); C.tour(0, .9, 2.06, [(.05, 0), (.09, .02), (.105, .26), (.02, .36), (.01, .4)], 'noir', 6, 'menu', False); C.tour(0, .9, 2.10, [(.095, 0), (.107, .18)], 'ampoule', 6, 'menu', False); C.lampe(0, .9, 1.96, warm, 250, .12); C.lampe(1.7, -1.5, 2.3, warm, 110, .2); C.lampe(-1.7, -1.5, 2.3, warm, 110, .2)
    # The great stair of the south, between two walls of stone
    C.escalier(0, -7.78, 0, 3.3, 90, 1.86, .25, 'taille')
    for s_ in (-1, 1):
        x = s_ * 1.07; a, b = ((x, -8.0), (x, -3.0)); W = C.mur(a, b, 4.2, .28, 'pierre', haut=[(0, .98), (.25, .98), (5.0, 4.28)]); d = V(0, 5.0 - .25, 3.3).normalized(); C.poutre((x, -8.06, 1.02), (x, -7.72, 1.02), .38, .08, 'taille', dur=True); C.poutre((x, -7.76, 1.01), (x, -3.0, 4.32), .38, .08, 'taille', dur=True); bourrelet((x, -7.8, 1.06), (x, -3.05, 4.38), .15, 'gros', apl=.6); C.sol(rect(x - .22, -8.3, x + .22, -7.86), 1.22, 'taille', 1.22); cap(rect(x - .2, -8.28, x + .2, -7.88), 1.22, .16, c='gros')
    # The light flight of the north, from the walk to the platform, over the alley
    C.escalier(0, 6.78, Zh, 3.3, -90, 1.62, .345, 'planches', plein=False, limon='bois', ep=.06)
    for s_ in (-1, 1): rail((s_ * .84, 6.7, Zh), (s_ * .84, 3.0, 3.3)); C.poutre((s_ * .84, 4.75, 0 + Zh * 0), (s_ * .84, 4.75, 2.3), .14, .14, 'bois', dur=True)
    for i in range(11): y = 6.78 - .345 * (i + .5); z = Zh + 1.9 * (i + 1) / 11; [bourrelet((s_ * .72, y, z + .02), (s_ * .34, y, z + .02), .075, apl=.4, n=5) for s_ in (-1, 1)]
    # The chimney of the studio and its breast
    souche(0, -9.15, 0, 2.45, 1.3, .66, 3, 5.); boite(-.55, -9.8, -2.6, .55, -7.62, -.25, 'brique')
    # The dormer in the middle of the walk
    lucarne(0, 8.75, Zh + .02, -1, l=1.7, h=1.75, prof=2.4, watt=190, m='enduit_r')
    decor(C, locals())

    # ---------- Light, air, places ----------
    C.ciel((.26, .35, .56), (.52, .58, .72), 1.15)
    C.air(image='gris', dens=.013, brume=[.20, .27, .39], chaud=[.02, .02, .03], base=-6, fonte=.03, rase=.4, haut=[-.02, .4, .95], lum=1.5, teinte=[.42, .55, .85], sous=[.10, .13, .19], rais=.1, mouille=0, plancher=[.17, .19, .26], film=dict(expo=2.5, froid=[-.008, 0, .022], chaud=[1.08, 1, .86], sat=1.12, ct=.16, pied=.30))
    def masque(P, N, clair):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; dedans = (np.abs(x) < 2.42) & (np.abs(y) < 2.42) & (z < 3.25) | (z < -.28) & (np.abs(x) < 8.4) & (y < -4.4) & (y > -9.9) | (np.abs(np.abs(x) - 12.8) < 1.6) & (y < -7.35) & (y > -10.65) & (z < 3.5); toit = (N[..., 2] > .30) & (N[..., 2] < .68)
        n = fbm(x * .8, y * .8, z * .8, 4); f = fbm(x * 3.1, y * 3.1, z * 3.1, 3); plat = lisse(.62, .86, N[..., 2] + (f - .5) * .3); pentu = lisse(.40, .52, n * .75 + f * .25 + .06) * lisse(.34, .50, N[..., 2] + (f - .5) * .2)
        m = np.where(toit, pentu, plat) + lisse(.55, .72, f) * .35 * (N[..., 2] > .02) * (N[..., 2] <= .3); sol = (np.abs(z) < .05) & (N[..., 2] > .8); d = shapely.distance(tr, shapely.points(x.ravel(), y.ravel())).reshape(x.shape); m = np.where(sol, m * np.clip(lisse(.12, .62, d + (f - .5) * .9), .12, 1), m); return np.where(dedans, 0, m)
    C.masque(masque); C.infos.update(meteo='neige', vide=-6, fond=-14.6)
    C.limites([(-18.5, -11), (18.5, -11), (18.5, 11.5), (-18.5, 11.5)], bas=-16); C.departs([-16.3, -4, 0, 0], [16.3, -4, 0, 180], [0, 0, 0])
    C.camera('tour', (-10.6, -7.1, 1.75), (-.5, -1.6, 2.7), 64); C.camera('pont', (-10.4, .2, 1.6), (0, .4, 1.7), 66); C.camera('grenier', (-5.0, -8.6, -1.0), (2.5, -5.6, -1.6), 74); C.priorite.append(rect(-5.7, -11, 5.7, -3.1))

def decor(C, L):
    R = C.R; fenl, fil = L['fenl'], L['fil']; cap, ligne, boite, fen, fumee, souche, pente, bourrelet, glacons, gouttiere, rail, quad, muret, warm, Zh = [L[k] for k in ('cap', 'ligne', 'boite', 'fen', 'fumee', 'souche', 'pente', 'bourrelet', 'glacons', 'gouttiere', 'rail', 'quad', 'muret', 'warm', 'Zh')]; Zv = V(0, 0, 1)
    matiere('foret', None, 1, (.030, .040, .046), 1.); matiere('nuit', None, 1, (.045, .055, .075), 1.); matiere('peintures', None, 1, (1.25, 1.25, 1.25), .7, jeu='esct_toits_toiles_d.webp')
    # ==================== THE TOWN ALL ROUND (nobody goes there) ====================
    def maison(x, y, l, p, ang, ze, hr, m='enduit_o', nc=1, fum=0, zb=-14.4, vers=None):
        """A house: walls, steep roof under a thick blanket of snow torn at the bottom, chimneys, a few lit windows on the side that looks at the map."""
        X = V(math.cos(rad(ang)), math.sin(rad(ang)), 0); Y = V(-X.y, X.x, 0); o = V(x, y, 0); P = lambda u, v, z: o + X * u + Y * v + Zv * z; a, b = l / 2, p / 2; T = []
        for (u0, v0), (u1, v1) in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))): T += [[P(u0, v0, zb), P(u1, v1, zb), P(u1, v1, ze)], [P(u0, v0, zb), P(u1, v1, ze), P(u0, v0, ze)]]
        T += [[P(a, -b, ze), P(a, b, ze), P(a, 0, ze + hr)], [P(-a, b, ze), P(-a, -b, ze), P(-a, 0, ze + hr)]]; C.tri(T, m, c='menu'); e = .35; k = hr / b; ze_ = ze - e * k
        for s_ in (-1, 1):
            p0, p1, r1, r0 = P(-a - e, s_ * (b + e), ze_ + .05), P(a + e, s_ * (b + e), ze_ + .05), P(a + e, 0, ze + hr + .05), P(-a - e, 0, ze + hr + .05)
            if s_ > 0: p0, p1, r0, r1 = p1, p0, r1, r0
            pente(p0, p1, r1, r0, dur=False, c='menu', ep=.12); q = 9; n_ = (p1 - p0).cross(r0 - p0).normalized() * .17; bas = [p0.lerp(p1, i / q).lerp(r0.lerp(r1, i / q), R.uniform(.03, .16) if R.random() < .8 else R.uniform(.2, .5)) + n_ for i in range(q + 1)]; ht = [r0.lerp(r1, i / q) + n_ for i in range(q + 1)]
            C.tri([t for i in range(q) for t in ([bas[i], bas[i + 1], ht[i + 1]], [bas[i], ht[i + 1], ht[i]])] + [t for i in range(q) for t in ([bas[i] - n_ * .9, bas[i + 1] - n_ * .9, bas[i + 1]], [bas[i] - n_ * .9, bas[i + 1], bas[i]])], 'neige', c='menu')
        bourrelet(P(-a - e, 0, ze + hr + .2), P(a + e, 0, ze + hr + .2), .26, n=5)
        for i in range(nc):
            u = R.uniform(-a * .8, a * .8); v = R.choice((-1, 1)) * R.uniform(.05, .35) * b; z0 = ze + hr * (1 - abs(v) / b) - .5; q = P(u, v, 0); w = R.uniform(.45, .75); h = R.uniform(1.3, 2.3); r_ = [q + X * i_ * w + Y * j_ * .32 for i_, j_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; zt = max(z0 + h + .6, ze + hr + .5)
            C.tri([t for i_ in range(4) for t in ([r_[i_] + Zv * z0, r_[(i_ + 1) % 4] + Zv * z0, r_[(i_ + 1) % 4] + Zv * zt], [r_[i_] + Zv * z0, r_[(i_ + 1) % 4] + Zv * zt, r_[i_] + Zv * zt])], 'brique', c='menu'); cap(Polygon([(t.x, t.y) for t in r_]).buffer(.05, join_style=2), zt, .16)
            for j_ in range(2): C.tour(q.x + X.x * (j_ - .5) * w, q.y + X.y * (j_ - .5) * w, zt, [(.12, 0), (.10, .45), (.07, .45)], 'terre_cuite', 6, 'menu', False)
            if fum and i == 0: fumee(q.x, q.y, zt + .4, R.uniform(5, 8), 3.)
        vx, vy = vers or (0, 0); d = V(vx - x, vy - y, 0)
        for N, U, demi, larg in ((Y, -X, b, a), (-Y, X, b, a), (X, Y, a, b), (-X, -Y, a, b)):
            if N.dot(d) < .25 * d.length: continue
            z = ze - 2.3
            while z > max(zb, ze - 8):
                u = -larg + 1.2
                while u < larg - .8:
                    k = R.random(); lu = 'lueur' if k < .20 else 'lueur_b' if k < .38 else 'lueur_c' if k < .5 else 'nuit'; c0 = o + N * (demi + .03) + U * u + Zv * z; fenl(c0, U, .96, 1.45, lu, R.random() < .4); u += R.uniform(1.9, 2.7)
                z -= 2.9
    M = ('enduit_o', 'enduit_g', 'enduit_r')
    for i, (x, y, l, p, a, ze, hr) in enumerate([(-30, -26, 11, 9, 4, -5.5, 5.4), (-18, -24.5, 10, 8.5, -3, -4.2, 5.2), (-6.5, -25.5, 9, 9, 90, -5.6, 5.8), (4.5, -24.5, 11, 8, 2, -4.6, 5.0), (16.5, -26, 10, 9, -4, -6.0, 5.6), (29, -25, 12, 9, 6, -5.0, 5.4), (-38, -41, 12, 9, -8, -7, 5.5), (-23, -40, 12, 10, 88, -6.4, 6.2), (-9, -42, 13, 9, 3, -7.6, 5.4), (6, -40, 11, 10, 92, -6.8, 6.4), (20, -42, 13, 9, -5, -7.8, 5.6), (36, -40, 12, 10, 12, -6.6, 5.8), (-30, -58, 14, 10, 5, -9, 5.8), (-10, -60, 15, 10, -6, -9.6, 6), (12, -58, 13, 10, 86, -9, 6.4), (32, -60, 14, 10, 4, -9.4, 6)]): maison(x, y, l, p, a, ze, hr, M[i % 3], 1 + i % 2, i in (0, 3, 4, 8, 11))
    for i, (x, y, l, p, a, ze, hr) in enumerate([(-34, -6, 13, 10, 92, 1.5, 7.4), (-33, 11, 12, 9, 84, 3., 7.6), (35, -8, 12, 10, 88, 1., 7.8), (33.5, 9, 13, 9, 95, 2.6, 7.4), (-27, 27, 12, 9, 12, 5., 7.), (13, 25, 13, 9, -6, 4.4, 7.4), (27, 28, 12, 10, 10, 5.4, 7.8), (-44, 24, 14, 10, 40, 4, 8)]): maison(x, y, l, p, a, ze, hr, M[(i + 1) % 3], 2, i in (0, 3, 5))
    # The church: square tower, slate spire with the snow on the side of the wind
    cx, cy = -8.5, 33.
    for s_ in range(4):
        a = rad(90 * s_); X = V(-math.sin(a), math.cos(a), 0); N = V(math.cos(a), math.sin(a), 0); o = V(cx, cy, 0) + N * 3.1; quad(o - X * 3.1 - Zv * 10, o + X * 3.1 - Zv * 10, o + X * 3.1 + Zv * 16.5, o - X * 3.1 + Zv * 16.5, 'pierre', 'menu')
        for u in (-1.15, 1.15):
            g = np.array(arc(u, 1.25, 14.6, 10.9).exterior.coords)[:-1]; c0 = o + N * .03; t = triangule(Polygon(g)); C.tri([[c0 + X * p[0] + Zv * p[1] for p in q] for q in t], 'lueur_b', c='menu'); [C.plaque(c0 + N * .06 + X * u + Zv * z, X, (Zv - N * .5).normalized(), rect(-.62, -.13, .62, .13), .04, 'ardoises', c='menu', dur=False) for z in np.arange(11.2, 14.3, .42)]
        C.poutre(o - X * 3.3 + Zv * 10.1, o + X * 3.3 + Zv * 10.1, .3, .3, 'taille', 'menu'); C.poutre(o - X * 3.4 + Zv * 16.5, o + X * 3.4 + Zv * 16.5, .5, .4, 'taille', 'menu'); bourrelet(o - X * 3.3 + Zv * 16.8, o + X * 3.3 + Zv * 16.8, .24)
    ap = [V(cx + math.cos(rad(22.5 + 45 * i)) * 3.45, cy + math.sin(rad(22.5 + 45 * i)) * 3.45, 16.8) for i in range(8)]; top = V(cx, cy, 34)
    for i in range(8): a, b = ap[i], ap[(i + 1) % 8]; C.tri([[a, b, top]], 'ardoises', c='menu'); [C.tri([[a.lerp(top, k) + V(0, 0, .06) + (a - V(cx, cy, a.z)) * .02, b.lerp(top, k + .02) + (b - V(cx, cy, b.z)) * .02, a.lerp(top, min(.98, k + R.uniform(.16, .30))) + (a - V(cx, cy, a.z)) * .02]], 'neige', c='menu') for k in ((.0, .22, .45, .66) if i in (0, 1, 2, 3) else (.1, .6))]
    C.poutre(top - Zv * .4, top + Zv * 2.2, .09, .09, 'noir', 'menu'); C.poutre(top + V(-.6, 0, 1.4), top + V(.6, 0, 1.4), .08, .08, 'noir', 'menu')
    maison(cx + 1, cy + 17, 26, 13, 90, 7.5, 8.5, 'pierre', 0)
    # Ground of the streets, two lamps, tracks of wheels
    T = []; g = np.arange(-60, 61, 6.)
    for x in g[:-1]:
        for y in g[:-1]: T += [[(x, y, -14.3), (x + 6, y, -14.3), (x + 6, y + 6, -14.3)], [(x, y, -14.3), (x + 6, y + 6, -14.3), (x, y + 6, -14.3)]]
    C.tri(T, 'neige', c='menu')
    for s_ in (-1, 1):
        x = s_ * 7.2; C.sol(rect(x - .7, -60, x + .7, 12), -14.22, 'dalles', .05, c='menu', dur=False)
        for y in np.arange(-12, 12, 2.): quad((x - 1.1, y, -14.26), (x + 1.1, y, -14.26), (x + 1.1, y + 2, -14.26), (x - 1.1, y + 2, -14.26), 'neige', 'menu')
        for y in (-1.4, -13.):
            if y > -12: fil((x - 1.1, y, -7.6), (x + 1.1, y, -7.6), .12, .012)
            else: C.poutre((x + 1.6, y, -14), (x + 1.6, y, -8.0), .1, .1, 'noir', 'menu'); C.poutre((x + 1.6, y, -8.1), (x, y, -7.7), .05, .05, 'noir', 'menu')
            C.tour(x, y, -8.25, [(.05, 0), (.20, .42), (.24, .44), (.04, .62)], 'noir', 6, 'menu', False); C.tour(x, y, -8.2, [(.165, 0), (.205, .36)], 'lueur', 6, 'menu', False); C.lampe(x, y, -8.6, warm, 1100, .2)
    # Hills behind the haze
    A = np.radians(np.arange(0, 361, 7.5)); RR = (74, 96, 122, 156, 200, 260); H = lambda a, r_: -14 + (r_ - 74) / 186 * (62 if math.sin(a) > -.2 else 34) * (.55 + .9 * float(fbm(math.cos(a) * 2.3 + 5, math.sin(a) * 2.3 + 5, r_ * .012, 3))); T1, T2 = [], []
    for i in range(len(A) - 1):
        for r0, r1 in zip(RR, RR[1:]):
            q = [V(math.cos(a) * r_, math.sin(a) * r_, H(a, r_)) for a, r_ in ((A[i], r0), (A[i], r1), (A[i + 1], r1), (A[i + 1], r0))]; (T1 if float(fbm(q[0].x * .03, q[0].y * .03, 2., 3)) > .5 else T2).extend([[q[0], q[1], q[2]], [q[0], q[2], q[3]]])
    C.tri(T1, 'foret', c='menu'); C.tri(T2, 'neige', c='menu')
    # ==================== THINGS ON THE ROOFS ====================
    for x, y, z, a in ((-9.2, 2.7, 2.5, 20), (5.6, 3.6, 3.0, 200), (-11.6, 12.4, 6.2, 70), (13.4, 12.4, 6.2, 10), (-3., 12.4, 4.8, 120), (12.8, -5.1, 2.7, 80)): C.objet('antenne_tv', x, y, z + .3, a, dur=False)
    for a, b, f in (((-12.8, -1.8, 3.0), (-9.6, 2.7, 3.0), .5), ((-9.6, 2.7, 2.9), (-5.4, 3.7, 3.5), .35), ((-3, 2.9, 5.6), (-5.4, 3.8, 3.4), .2), ((3, -2.9, 5.8), (12.8, -5.2, 3.1), .9), ((3, 2.9, 5.8), (9.6, 2.7, 3.0), .6), ((-8.3, -11, -1.6), (-6.1, -11, -1.2), .1), ((8.3, 5.4, -2.1), (6.1, 5.4, -1.7), .1), ((-8.3, 4.2, -1.4), (-6.1, 3.2, -.9), .1), ((8.3, -2.0, -1.2), (6.1, -2.2, -1.5), .08)): fil(a, b, f, .009)
    def guirlande(a, b, f, n):
        """Bulbs on a wire, left from the feast."""
        a, b = V(a), V(b); fil(a, b, f, .007, n=12)
        for i in range(1, n): t = i / n; p = a.lerp(b, t) - Zv * (4 * f * t * (1 - t) + .05); C.tour(p.x, p.y, p.z - .07, [(0, 0), (.026, .02), (.03, .045), (.014, .075), (.014, .10)], 'ampoule', 5, 'menu', False)
    guirlande((-12.8, -5.6, 2.9), (-18.6, -6.4, 2.7), .45, 11); guirlande((-12.8, -1.7, 2.9), (-18.6, -.6, 2.7), .45, 11); guirlande((12.8, -5.6, 2.9), (18.6, -6.4, 2.7), .45, 11); guirlande((12.8, -1.7, 2.9), (18.6, -.6, 2.7), .45, 11); C.lampe(-15.9, -5.9, 2.2, warm, 95, .3); C.lampe(15.9, -5.9, 2.2, warm, 95, .3); C.lampe(-15.9, -1.2, 2.2, warm, 95, .3); C.lampe(15.9, -1.2, 2.2, warm, 95, .3)
    def drap(a, b, h, n=12, larg=1.5):
        """A sheet frozen stiff on its line: folds, a hem that is not straight."""
        a, b = V(a), V(b); d = (b - a).normalized(); w = d.cross(Zv); f0 = R.uniform(0, 6); T = []; m = 4; P = [[a.lerp(b, i / n) + w * (math.sin(i * .85 + f0) * .055 * (.3 + j / m) + .05 * j / m * math.sin(f0)) - Zv * (h * j / m * (1 + .03 * math.sin(i * .6 + f0))) for j in range(m + 1)] for i in range(n + 1)]
        for i in range(n):
            for j in range(m): T += [[P[i][j], P[i][j + 1], P[i + 1][j + 1]], [P[i][j], P[i + 1][j + 1], P[i + 1][j]]]
        C.tri(T, 'drap', c='menu'); bourrelet(a + Zv * .015, b + Zv * .015, .028, n=4)
    def etendage(x0, x1, y, z, ls):
        for x in (x0, x1): C.poutre((x, y, 0), (x, y, z + .12), .09, .09, 'bois', 'menu', dur=True); C.poutre((x, y - .45, z), (x, y + .45, z), .07, .07, 'bois', 'menu'); cap(rect(x - .05, y - .05, x + .05, y + .05), z + .12, .06)
        for k in (-.4, .4): fil((x0, y + k, z + .03), (x1, y + k, z + .03), .05, .006)
        for u, l, h, k in ls: drap((x0 + u, y + k, z), (x0 + u + l, y + k, z), h)
    etendage(-5.6, -1.7, -10.1, 2.05, [(.3, 1.5, 1.45, -.4), (2.1, 1.4, 1.3, -.4), (1.1, 1.2, 1.0, .4)]); etendage(1.7, 5.6, -10.1, 2.05, [(.5, 1.6, 1.35, .4), (2.4, 1.2, 1.5, .4), (1.4, 1.3, 1.1, -.4)])
    def echelle(a, b, l=.42):
        a, b = V(a), V(b); d = (b - a).normalized(); w = d.cross(Zv).normalized() * l / 2; [C.poutre(a + w * k, b + w * k, .045, .07, 'bois', 'menu') for k in (-1, 1)]; n = int((b - a).length / .29); [C.poutre(a.lerp(b, (i + .6) / n) - w, a.lerp(b, (i + .6) / n) + w, .035, .035, 'bois', 'menu') for i in range(n)]
    def table_ronde(x, y, h=.72, r=.48):
        C.tour(x, y, 0, [(.24, .02), (.03, .06), (.03, h - .03), (r, h - .02), (r, h), (0, h)], 'noir', 14, 'menu'); cap(Point(x, y).buffer(r - .03, 5), h, .15)
    # West start: a terrace left at the first flakes
    MO = O + '/modeles/'
    table_ronde(-16.9, -8.9); C.objet('d_chaise_c', -17.5, -8.3, .02, 40); cap(rect(-17.7, -8.5, -17.3, -8.1), .47, .10); C.objet('stere', -16.4, 3.3, 0, 0); cap(rect(-17.9, 2.75, -14.9, 3.85), .86, .2, c='gros'); C.objet('d_chaise_c', -15.0, -5.6, .02, 200); cap(rect(-15.2, -5.8, -14.8, -5.4), .47, .09)
    echelle((-13.75, -3.1, .02), (-13.12, -3.1, 2.66)); C.objet('d_seau', -13.5, -5.1, .02, 30); C.objet('d_caisse_b', -14.2, .0, .02, 12); cap(rect(-14.7, -.22, -13.7, .22), .44, .10)
    C.poutre((-14.35, 1.05, .1), (-14.05, 1.0, 1.35), .035, .035, 'bois', 'menu'); C.plaque((-14.40, 1.06, .16), (.1, 1, 0), (-.23, .02, -1), rect(-.14, -.05, .14, .32), .012, 'noir', c='menu', dur=False); C.poutre((-14.05, .92, 1.36), (-14.05, 1.08, 1.36), .03, .03, 'bois', 'menu')
    def corbeau(x, y, z, d):
        X = V(math.cos(rad(d)), math.sin(rad(d)), 0); W_ = V(-X.y, X.x, 0); c = V(x, y, z + .13); q = lambda a, b, h: tuple(c + X * a + W_ * b + Zv * h); an = [(-.14, .02, .045), (-.02, -.0, .075), (.10, .07, .055), (.155, .125, .045), (.20, .13, .02)]; P = [[q(u, math.cos(t) * r_, h + math.sin(t) * r_) for t in np.arange(6) * pi / 3] for u, h, r_ in an]; T = [t for i in range(4) for j in range(6) for t in ([P[i][j], P[i][(j + 1) % 6], P[i + 1][(j + 1) % 6]], [P[i][j], P[i + 1][(j + 1) % 6], P[i + 1][j]])]; T += [[q(-.13, -.04, .03), q(-.13, .04, .03), q(-.33, .0, -.03)], [q(-.13, .04, .03), q(-.13, -.04, .03), q(-.33, 0, -.03)], [q(.19, -.015, .14), q(.19, .015, .14), q(.265, 0, .115)], [q(.19, .015, .14), q(.19, -.015, .14), q(.265, 0, .115)]]; C.tri([t[::-1] for t in T[:48]] + T[48:], 'noir', c='menu'); C.tri(T[:48], 'noir', c='menu'); [C.poutre(q(0, s_ * .03, -.13), q(0, s_ * .03, -.05), .008, .008, 'noir', 'menu') for s_ in (-1, 1)]
    for x, y, z, d in ((-12.8, -3.7, 2.42, 200), (-11.5, 5.75, 3.3, 30), (-11.0, 5.75, 3.3, 170), (4.6, 5.75, 3.3, 100), (10.3, 5.75, 3.3, 250), (2.7, .8, 4.52, 40), (12.9, -11.1, 1.14, 60), (-3.6, -11.1, 1.14, 100)): corbeau(x, y, z, d)
    # East start: a pigeon house, cases, a sledge
    boite(15.2, 2.3, .95, 17.3, 3.7, 2.0, 'planches'); [C.poutre((x, y, 0), (x, y, 1.0), .1, .1, 'bois', 'menu') for x in (15.3, 17.2) for y in (2.4, 3.6)]; pente((15.05, 2.15, 2.0), (17.45, 2.15, 2.0), (17.45, 3.0, 2.55), (15.05, 3.0, 2.55), 'zinc', .04, dur=False); pente((17.45, 3.85, 2.0), (15.05, 3.85, 2.0), (15.05, 3.0, 2.55), (17.45, 3.0, 2.55), 'zinc', .04, dur=False); bourrelet((15.05, 3.0, 2.62), (17.45, 3.0, 2.62), .15); C.dur([[(15.2, 2.3, 0), (17.3, 2.3, 0), (17.3, 2.3, 1)], [(15.2, 2.3, 0), (17.3, 2.3, 1), (15.2, 2.3, 1)]]); [C.poutre((15.5 + i * .32, 2.27, 1.45 + .3 * j), (15.68 + i * .32, 2.27, 1.45 + .3 * j), .14, .16, 'noir', 'menu') for i in range(6) for j in (0, 1)]; C.poutre((15.2, 2.12, 1.32), (17.3, 2.12, 1.32), .22, .04, 'planches', 'menu'); C.tri([[(15.3, 2.3, 2.0), (17.2, 2.3, 2.0), (17.2, 3.0, 2.5)]], 'planches', c='menu')
    C.objet('caisse', 16.9, -8.6, .06, 100); C.objet('caisse_b', 16.0, -9.4, .02, 20); cap(rect(16.65, -9.15, 17.15, -8.05), .60, .13); C.objet('d_tonneau', 14.0, -.2, .02, 0); cap(Point(14.0, -.2).buffer(.33, 4), .88, .15); C.objet('escabeau', 13.55, -3.0, .02, 90)
    # Low covers of the middle terraces, each side its own
    C.objet('d_caisse_a', -10.9, -4.9, .02, 20, 1.35); C.objet('d_caisse_b', -10.9, -4.9, .47, 8, 1.15); cap(rect(-11.4, -5.15, -10.4, -4.65), .98, .12); C.objet('caisse', 10.9, -4.9, .06, 95); C.objet('d_caisse_b', 10.85, -5.0, .56, 80, 1.1); cap(rect(10.65, -5.45, 11.1, -4.45), 1.06, .12)
    for s_ in (-1, 1):
        x = s_ * 4.45; boite(x - .75, .55, 0, x + .75, 1.15, .66, 'zinc'); cap(rect(x - .72, .58, x + .72, 1.12), .66, .22, c='gros'); [C.touffe(x + R.uniform(-.6, .6), .85 + R.uniform(-.15, .15), .74, 'seche', R.uniform(.3, .5), 2) for _ in range(5)]
        for i in range(3): p = V(s_ * (9.0 + i * .5), 4.4 - .3 * (i % 2), 0); C.tour(p.x, p.y, .02, [(.13, 0), (.19, .3), (.21, .3), (.17, .28)], 'terre_cuite', 9, 'menu', False); cap(Point(p.x, p.y).buffer(.15, 3), .28, .09)
        C.objet('gouttiere', s_ * 3.08, -2.2 * 1.0, .1, 90 * s_, dur=False)
    # Winter gardens
    for s_ in (-1, 1):
        C.objet('d_plante_a', s_ * 13.95, -7.85, .02, R.uniform(0, 360), 1.12, dur=False)
        for x, y, g, h in ((-12.1, -7.75, 'fougere', .85), (-11.6, -10.2, 'plante', .9), (-11.75, -7.8, 'plante', .6)): C.tour(s_ * abs(x), y, .02, [(.15, 0), (.21, .34), (.18, .30)], 'terre_cuite', 9, 'menu', False); [C.touffe(s_ * abs(x), y, .28, g, h * R.uniform(.8, 1.1), 3) for _ in range(2)]
        boite(s_ * 14.2, -10.45, .78, s_ * 12.6, -9.95, .84, 'bois', 'menu'); [C.poutre((s_ * x, y, 0), (s_ * x, y, .8), .06, .06, 'bois', 'menu') for x in (14.15, 12.65) for y in (-10.4, -10.0)]
        for i in range(6): x, h = s_ * (12.75 + i * .27), R.uniform(.14, .24); C.tour(x, -10.2 + R.uniform(-.1, .1), .84, [(h * .45, 0), (h * .62, h), (h * .7, h), (h * .55, h - .02)], 'terre_cuite', 8, 'menu', False); [C.touffe(x, -10.2, .84 + h, R.choice(('plante', 'fougere')), R.uniform(.25, .42), 2) for _ in (0,)] if i % 3 else None
    C.objet('d_chaise_c', -13.6, -8.4, .02, 30); C.objet('d_gueridon', 13.4, -8.2, .02, 0); C.objet('d_tabouret_b', 12.5, -8.0, .02, 200)
    # ==================== THE ROOM OF THE TOWER ====================
    C.objet('d_table_f', -1.75, 1.75, .02, 90); C.objet('d_tabouret_b', -1.1, 1.6, .02, 0); C.objet('d_banc', 1.85, 1.35, .02, 90); C.objet('d_tonneau', -2.0, .1, .02, 0); echelle((.95, 1.55, .02), (.95, 2.28, 3.15)); C.objet('d_caisse_b', -.75, -2.0, .02, 90); C.objet('d_seau', .75, -2.05, .02, 0)
    for i in range(5): C.poutre((2.32, -.2 + i * .13, .02), (2.38 - .02 * i, -.25 + i * .12, 2.2 + .1 * (i % 2)), .035, .035, 'bois', 'menu')
    for x in (-1.9, 1.9): cap(rect(x - .45 + (.6 if x < 0 else -.6), -2.72, x + .3 + (.6 if x < 0 else -.6), -2.42), 1.05, .07)
    C.eclats(rect(-2.3, -.3, 2.3, 2.3), 60, ('pierre', 'enduit_g'), 0.01, (.02, .07)); C.gravats(-1.9, -.55, .35, .10, 26, ('pierre', 'enduit_g'), (.03, .12), fond='pierre', dur=False)
    # ==================== THE STUDIO ====================
    zs = -2.6
    def chevalet(x, y, d, k, l=.95, h=.78):
        X = V(math.cos(rad(d)), math.sin(rad(d)), 0); N = V(X.y, -X.x, 0); Y = (Zv - N * .16).normalized(); o = V(x, y, zs)
        for s_ in (-1, 1): C.poutre(o + X * s_ * .36 + N * .16, o + X * s_ * .10 + Zv * 1.75, .035, .05, 'bois', 'menu')
        C.poutre(o - N * .55, o + Zv * 1.7, .035, .05, 'bois', 'menu'); C.poutre(o + X * -.42 + N * .17 + Zv * .72, o + X * .42 + N * .17 + Zv * .72, .06, .035, 'bois', 'menu'); tableau(o + N * .185 + Zv * (.76 + h / 2), X, Y, l, h, k)
    def tableau(o, X, Y, l, h, k, bord='toile'):
        u, v = (k % 2) * .5, .5 - (k // 2) * .5; N = V(X).cross(V(Y)).normalized(); p = [V(o) + V(X) * a * l / 2 + V(Y) * b * h / 2 + N * .014 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'peintures', [[(u, v), (u + .5, v), (u + .5, v + .5)], [(u, v), (u + .5, v + .5), (u, v + .5)]], 'menu'); C.plaque(o, X, Y, rect(-l / 2, -h / 2, l / 2, h / 2), .025, bord, c='menu', dur=False)
    chevalet(-2.0, -5.5, 20, 0); chevalet(2.6, -5.35, -25, 2, .7, .95); chevalet(4.3, -9.2, 160, 3, .8, .62)
    for x, y, d, k, l, h, t in ((-4.6, -4.68, 0, 1, .9, .7, 8), (-3.5, -4.70, 0, 3, .7, .9, 10), (5.0, -4.70, 0, 0, 1.0, .75, 9), (3.9, -4.70, 0, 2, .6, .8, 11), (-1.7, -9.70, 180, 2, .75, .95, 9), (-2.7, -9.72, 180, 0, .8, .6, 12), (1.6, -9.70, 180, 1, .95, .72, 9)): X = V(math.cos(rad(d)), math.sin(rad(d)), 0); N = V(X.y, -X.x, 0); Y = (Zv - N * math.tan(rad(t))).normalized(); tableau(V(x, y, zs + h / 2 + .01) + N * (.05 + h / 2 * math.tan(rad(t))), X, Y, l, h, k)
    for x, y, d, k in ((-4.2, -4.60, 0, 0), (2.0, -4.60, 0, 3), (-3.4, -9.76, 180, 1), (3.2, -9.76, 180, 0)): X = V(math.cos(rad(d)), math.sin(rad(d)), 0); tableau((x, y, -1.05), X, Zv, .8, .62, k, 'bois')
    C.objet('d_table_f', -4.35, -5.35, zs, 0); C.objet('d_lampe_bureau', -4.6, -5.3, zs + .8, 30, .8, dur=False); C.objet('d_tabouret_b', -1.35, -6.1, zs, 0); C.objet('d_malle', -4.7, -7.3, zs, 90); C.objet('valise', 4.5, -5.4, zs, 30); C.objet('d_livres_a', 4.1, -5.0, zs, 80); C.objet('d_canape_b', 3.0, -9.2 + .05, zs, 180) if False else C.objet('d_fauteuil_b', 2.6, -9.1, zs, 160); C.objet('d_tapis_3', -2.4, -7.0, zs + .005, 90, .8, dur=False); C.objet('d_tapis_1', 2.7, -7.0, zs + .005, 80, .95, dur=False); C.objet('d_poele', .95, -8.6, zs, -90); C.tuyau([(.95, -8.6, zs + .82), (.95, -8.6, -1.0), (.5, -8.6, -.85)], .07, 'noir', 8, 'menu')
    for x, y in ((-4.15, -5.15), (-4.0, -5.4), (-4.55, -5.6), (-4.2, -5.6)): C.tour(x, y, zs + .8, [(.035, 0), (.035, .14), (.013, .19), (.013, .25)], R.choice(('glace', 'terre_cuite')), 8, 'menu', False)
    for i in range(9): x, y = R.uniform(-3.2, -1.0), R.uniform(-6.3, -5.2); quad((x, y, zs + .012), (x + .25, y + .06, zs + .012), (x + .2, y + .38, zs + .012), (x - .05, y + .32, zs + .012), 'toile', 'menu')
    for s_ in (-1, 1): C.tour(s_ * 3.7, -6.0, -.98, [(.0, 0), (.05, .03), (.055, .08), (.02, .13), (.0, .14)], 'ampoule', 8, 'menu', False); fil((s_ * 3.7, -6.0, -.84), (s_ * 3.7, -6.0, -.26), 0, .006); C.tour(s_ * 3.7, -6.0, -.90, [(.22, 0), (.06, .12), (.02, .14)], 'zinc', 12, 'menu', False)
    # Snow that falls through the open skylights, and what the wind brings on the stairs
    for s_ in (-1, 1): C.terre(tache(s_ * 2.2, -7.2, .75, R, .4), lambda x, y: zs + .004 + .07 * np.clip(1 - ((x - s_ * 2.2) ** 2 + (y + 7.2) ** 2) / .55, 0, 1), 'neige', .25, dur=False)
    # Snow and moss on the far side of the walk, a cat's bowl… and the bridges between the houses
    for x, y, z in ((-12.0, 7.3, Zh), (12.6, 8.9, Zh), (4.9, 9.0, Zh)): C.objet('d_seau', x, y, z, R.uniform(0, 360))
    C.objet('exterieur', 0, 0) if False else None
