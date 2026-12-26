# La Grande Serre · Jardin botanique de Clairval · 11 h 10, ciel blanc. A white iron greenhouse standing in still water; the plants have won.
Z0 = -.18; SOL = .06                                            # flooded floor, dry floors
RD, ZD, HD = 6.0, 5.6, 5.9                                      # dome: radius, spring, rise
def H(y): return 4.2 + 4.0 * math.sqrt(max(0., 1 - (y / 6.) ** 2))
def dans_dome(x, y, z): return math.hypot(x, y) < (RD if z <= ZD else RD * math.sqrt(max(0., 1 - ((z - ZD) / HD) ** 2))) - .02
def dans_nef(y, z): return abs(y) < 5.98 and z < H(y) - .03

def plan(C):
    R = C.R; N3 = np.array
    J_ = lambda n, m, t, rug=1., suf='', **k: dict(tex=None, m=m, teinte=t, rug=rug, jeu=n + '_d.webp', relief_jeu=n + '_n.webp', **k)
    matiere('fonte', None, 1.5, (1.02, 1.06, 1.0), .9, jeu='esct_rusty_metal_02_g4_d.webp', relief_jeu='rusty_metal_02_n.webp'); matiere('fonte2', None, 1.5, (.98, 1.02, .96), .9, jeu='esct_rusty_metal_02_g4_d.webp', double=1); matiere('fonte_noire', **J_('rusty_metal_02', 1.5, (.34, .32, .31), .8)); matiere('platre_s', **J_('grey_plaster_02', 2.6, (1.42, 1.44, 1.28), .9)); matiere('mousse', None, 1.7, (.88, 1.40, .56), 1., jeu='leafy_grass_d.webp'); matiere('vase', None, 2.6, (.98, 1.0, .80), jeu='esct_brown_mud_02_d_768q74.webp', relief_jeu='esct_brown_mud_02_n_512q74.webp', arm_jeu='esct_brown_mud_02_a_384q70.webp')
    matiere('carrelage', **J_('floor_tiles_06', 2.2, (.95, .97, .92), .6, dessus='vase', mouille=.5)); matiere('pierre_s', None, 3., (1.16, 1.21, 1.17), jeu='esct_old_stone_wall_02_d_768q74.webp', relief_jeu='esct_old_stone_wall_02_n_512.webp', arm_jeu='esct_old_stone_wall_02_a.webp', dessus='mousse', mouille=.4); matiere('mur_b', **J_('plus_grenade_red_brick_03', 1.5, (1.46, 1.40, 1.20), .95, dessus='mousse')); matiere('roche_s', None, 2.4, (.66, .70, .60), relief=1.2, lisse_n=68, jeu='esct_rock_pitted_mossy_g7_d_768q74.webp', relief_jeu='esct_rock_pitted_mossy_n_640q74.webp', arm_jeu='esct_rock_pitted_mossy_a_384q70.webp', dessus='mousse', mouille=.35)
    matiere('dalle_t', None, 2.6, (1.25, 1.26, 1.20), jeu='esct_cobblestone_pavement_d_512.webp', relief_jeu='esct_cobblestone_pavement_n_512.webp', arm_jeu='esct_cobblestone_pavement_a.webp', dessus='mousse', mouille=.9); matiere('larmee', **J_('metal_plate', 1.4, (1.7, 1.7, 1.6), .7)); matiere('tole_s', **J_('corrugated_iron_03', 2.4, (.80, .82, .78), .6)); matiere('bois_s', **J_('plus_dedans_old_wood_floor', 2.2, (2.50, 2.45, 2.20), .9))
    matiere('vitre', None, 1, (1, 1, 1), .20, jeu='esct_serre_vitres_d.webp', verre=1, opacite=1.); matiere('feuilles_s', None, 1, (1.95, 1.80, 1.36), .8, jeu='esct_serre_feuilles_d.webp', relief_jeu='esct_serre_feuilles_n.webp', feuille=1, coupe=.42)
    matiere('eau', None, 3., (.060, .078, .050), .16, eau=1, opacite=.80); matiere('tronc', None, .8, (2.1, 1.95, 1.6), .95, jeu='n_ecorce_chene.webp'); matiere('stipe', None, .7, (1.2, 1.36, .74), .9, jeu='n_ecorce_chene.webp'); matiere('tige_s', None, 1, (.10, .16, .05), .8); matiere('terreau', None, 2.6, (.95, .86, .70), jeu='esct_brown_mud_02_d_768q74.webp', relief_jeu='esct_brown_mud_02_n_512q74.webp', arm_jeu='esct_brown_mud_02_a_384q70.webp'); matiere('herbe_s', None, 3.2, (.38, .62, .48), .95, jeu='leafy_grass_d.webp'); matiere('argile', None, 1, (.40, .17, .09), .85); matiere('noir_s', None, 1.2, (.25, .54, .15), .95, jeu='leafy_grass_d.webp')
    LOIN = dict(chene=(15.6, 1., 2, 4), erable=(13.5, 1., 2, 4), hetre=(14.8, .5, 2, 4), bouleau=(12.8, .5, 2, 4), peuplier=(19.8, .5, 2, 4)); [matiere('loin ' + k, None, 1, (1.3, 1.3, 1.25), .9, jeu=f'arbre_{k}_loin.webp', feuille=1, coupe=.35) for k in LOIN]
    def loin(n, x, y, z, t=1.):
        h, q, li, co = LOIN[n]; a0 = C.R.uniform(0, 180)
        for i in range(2): a = rad(a0 + 90 * i); u, v = C.R.randrange(4), C.R.randrange(2); C.carte_feuille((x, y, z), (math.cos(a), math.sin(a), 0), (0, 0, 1), h * q * t, h * t, (u / 4 + .003, v / 2 + .003, u / 4 + .247, v / 2 + .497), 'loin ' + n)

    # ---------- Small tools of this map ----------
    B, VI, VU, B3 = [], [], [], []                                       # bars, panes and their picture
    def barre(a, b, n, l=.036, h=.05):
        a, b, n = V(a), V(b), V(n).normalized(); d = b - a
        if d.length < .01: return
        w = d.cross(n).normalized() * l / 2; i = -n * h; P, Q = [a - w, a + w, a + i], [b - w, b + w, b + i]
        for k in range(3): e = (k + 1) % 3; B.extend([[P[k], P[e], Q[e]], [P[k], Q[e], Q[k]]])
    def tige(a, b, r=.012, n=3, B=B):                            # a thin round-ish rod
        a, b = V(a), V(b); d = (b - a).normalized(); w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); q = [w * math.cos(2 * pi * k / n) * r + u * math.sin(2 * pi * k / n) * r for k in range(n)]
        for k in range(n): e = (k + 1) % n; B.extend([[a + q[k], b + q[e], a + q[e]], [a + q[k], b + q[k], b + q[e]]])
    B2 = []
    def ruban(a, b, n, l=.020):
        a, b, n = V(a), V(b), V(n); w = (b - a).cross(n).normalized() * l / 2; B2.extend([[a - w, a + w, b + w], [a - w, b + w, b - w]])
    def carreau(etat=None, rn=R):
        k = rn.random() if etat is None else etat
        return None if k > .80 else rn.randrange(0, 8) if k < .50 else rn.randrange(8, 11) if k < .62 else rn.randrange(11, 16)
    def vitre(p, uv=None, etat=None):                            # p: corners in space (convex, counter-clockwise from outside), uv: their place 0..1 in the pane
        c = carreau(etat)
        if c is None: return
        uv = uv or [(0, 0), (1, 0), (1, 1), (0, 1)]; f = R.random() < .5; i, j = c % 4, c // 4; q = [((i + .01 + .98 * ((1 - u) if f else u)) / 4, 1 - (j + .01 + .98 * (1 - v)) / 4) for u, v in uv]
        for k in range(1, len(p) - 1): VI.append([p[0], p[k], p[k + 1]]); VU.append([q[0], q[k], q[k + 1]])
    def nappe(F, us, vs, vu, etat=lambda p: None, un=1, vn=1, Nf=None, droit=False):
        """Panes and their bars on any surface F(u, v); vu(p): is this place drawn."""
        P = [[V(F(u, v)) for v in vs] for u in us]; no = lambda i, j: Nf(us[i], vs[j]) if Nf else (0, -1, 0)
        if droit:
            for j in range(0, len(vs), vn):
                i = 0
                while i < len(us) - 1:
                    k = i
                    while k < len(us) - 1 and vu((P[k][j] + P[k + 1][j]) / 2): k += 1
                    if k > i:
                        for q in range(i, k, 5): barre(P[q][j], P[min(k, q + 5)][j], no(i, j), .03, .035)
                    i = k + 1
        for i in range(len(us)):
            for j in range(len(vs)):
                if j + 1 < len(vs) and i % un == 0 and vu((P[i][j] + P[i][j + 1]) / 2): barre(P[i][j], P[i][j + 1], no(i, j))
                if not droit and i + 1 < len(us) and j % vn == 0 and vu((P[i][j] + P[i + 1][j]) / 2): barre(P[i][j], P[i + 1][j], no(i, j), .03, .035)
                if i + 1 < len(us) and j + 1 < len(vs):
                    m = (P[i][j] + P[i + 1][j + 1] + P[i + 1][j] + P[i][j + 1]) / 4
                    if vu(m): vitre([P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]], None, etat(m))
    def paroi(o, X, forme, us, vs, etat=lambda p: None):
        """An upright wall of panes cut by any flat shape (u v), with its openings already taken out."""
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); f = lambda u, v: o + X * u + V(0, 0, v)
        for i, u in enumerate(us):
            g = forme.intersection(LineString([(u, -1), (u, 14)]))
            for l in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])):
                if l.length > .05: a, b = l.coords[0], l.coords[-1]; barre(f(*a), f(*b), N)
        for v in vs:
            g = forme.intersection(LineString([(us[0] - 1, v), (us[-1] + 1, v)]))
            for l in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])):
                if l.length > .05: a, b = l.coords[0], l.coords[-1]; barre(f(*a), f(*b), N, .03, .035)
        for u0, u1 in zip(us, us[1:]):
            for v0, v1 in zip(vs, vs[1:]):
                for q in polys(forme.intersection(rect(u0, v0, u1, v1))):
                    if q.area < .03: continue
                    c = list(shapely.geometry.polygon.orient(q.convex_hull, 1.).exterior.coords)[:-1]; m = q.centroid; vitre([f(*k) + N * .004 for k in c], [((k[0] - u0) / (u1 - u0), (k[1] - v0) / (v1 - v0)) for k in c], etat(f(m.x, m.y)))
    def murdur(a, b, z0, z1): a, b = V(*a, 0), V(*b, 0); C.dur([[a + V(0, 0, z0), b + V(0, 0, z0), b + V(0, 0, z1)], [a + V(0, 0, z0), b + V(0, 0, z1), a + V(0, 0, z1)]])
    # leaves: a frond is a bent strip folded along its rib
    RANG = dict(palme=(0, .25), banane=(.25, .5), morte=(.75, 1.))
    def fronde(p, cap, L, leve, chute, genre='palme', larg=None, n=5):
        """From p towards cap (degrees), rises at the angle leve and bends down by chute (degrees) along its length."""
        v0, v1 = RANG[genre]; vm = (v0 + v1) / 2; larg = larg or L * .25 * (1.25 if genre == 'palme' else 1.); d = V(math.cos(rad(cap)), math.sin(rad(cap)), 0); w = V(-d.y, d.x, 0); q = V(p); rib = [q]; a = leve
        for i in range(n): q = q + (d * math.cos(rad(a)) + V(0, 0, 1) * math.sin(rad(a))) * L / n; a -= chute / n * (1 + .5 * i / n); rib.append(q)
        T, U = [], []; pli = -.30 if genre != 'banane' else .22; g = R.uniform(-.25, .25)
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            for s, va in ((1, v0 + .004), (-1, v1 - .004)):
                e = (w * s + V(0, 0, 1) * (pli + g * s)).normalized() * larg / 2; A, D, D2, A2 = rib[i], rib[i + 1], rib[i + 1] + e, rib[i] + e; ua = [(u0, 1 - vm), (u1, 1 - vm), (u1, 1 - va), (u0, 1 - va)]; t = [[A, D, D2], [A, D2, A2]]; k = [[ua[0], ua[1], ua[2]], [ua[0], ua[2], ua[3]]]
                if s < 0: t = [x[::-1] for x in t]; k = [x[::-1] for x in k]
                T += t; U += k
        C.tri(T, 'feuilles_s', U, 'feuil')
    def carte(p, X, Y, l, h, i, j=2, plie=0.): C.carte_feuille(p, X, Y, l, h, (i / 4 + .002, j / 4 + .002, i / 4 + .248, j / 4 + .248), 'feuilles_s')
    def palmier(x, y, z, h, n=15, L=2.5, r=.13, penche=0., cap=0., dur=True):
        d = V(math.cos(rad(cap)), math.sin(rad(cap)), 0); K = max(5, int(h / .55)); pr = V(x, y, z)
        for i in range(K):
            t0, t1 = i / K, (i + 1) / K; q0 = V(x, y, z + h * t0) + d * penche * t0 * t0; q1 = V(x, y, z + h * t1) + d * penche * t1 * t1; r0, r1 = r * (1.35 - .5 * t0), r * (1.15 - .5 * t1); C.tuyau([q0, q1], (r0 + r1) / 2, 'tronc', 9, 'menu', dur and i < 5); C.tuyau([q0 - V(0, 0, .02), q0 + V(0, 0, .03)], r0 * 1.06, 'tronc', 9, 'menu')
        for i in range(n): a = i * 137.5 + R.uniform(-15, 15); k = i / n; fronde(q1 + V(0, 0, .02 + .12 * (1 - k)), a, L * R.uniform(.82, 1.08), 74 - 62 * k, 78 + 44 * k + R.uniform(-10, 14), 'palme')
        for i in range(4): fronde(q1 - V(0, 0, .06), R.uniform(0, 360), L * R.uniform(.55, .8), -30, 60, 'morte')
    def bananier(x, y, z, h=1.5, n=8, L=1.9, dur=False):
        C.tuyau([(x, y, z), (x + R.uniform(-.05, .05), y + R.uniform(-.05, .05), z + h)], .085, 'stipe', 9, 'menu', dur)
        for i in range(n): k = i / n; fronde((x, y, z + h * (1 - .22 * k)), i * 137.5 + R.uniform(-20, 20), L * R.uniform(.72, 1.1), 80 - 40 * k, 74 + 50 * k + R.uniform(-14, 14), 'banane', L * .30)
    def massif(x, y, z, n=9, t=(.45, .9), r=.35):                # big split leaves on their stems
        for _ in range(n):
            a = R.uniform(0, 6.28); k = R.uniform(*t); q = R.uniform(.05, r); p = V(x + math.cos(a) * q * .4, y + math.sin(a) * q * .4, z); e = V(x + math.cos(a) * (q + .25 * k), y + math.sin(a) * (q + .25 * k), z + k * R.uniform(.6, 1.25)); tige(p, e, .007, 3, B3); Y = (V(math.cos(a), math.sin(a), 0) * .8 + V(0, 0, R.uniform(-.55, .25))).normalized(); carte(e, Y.cross(V(0, 0, 1)).normalized(), Y, k * .72, k * .80, 0)
    def pend(p, X, l, h): carte(p, X, V(0, 0, -1), l, h, 3)
    def lianes(a, b, n, h=(.6, 1.6)):                            # creepers hanging from a line
        a, b = V(a), V(b)
        for _ in range(n): p = a.lerp(b, R.random()); an = R.uniform(0, 6.28); k = R.uniform(*h); pend(p + V(R.uniform(-.06, .06), R.uniform(-.06, .06), .03), V(math.cos(an), math.sin(an), 0), k * .62, k)
    def grimpe(pts, n, t=(.30, .55), r=.10):                     # ivy round a column, a rib, a beam
        if 'lierre' not in MAT: lierre_matiere()
        L = LineString([tuple(p) for p in pts]); pts = [V(p) for p in pts]; seg = [(b - a).length for a, b in zip(pts, pts[1:])]; T = sum(seg)
        for _ in range(n):
            s = R.random() ** 1.15 * T; k = 0
            while s > seg[k] and k < len(seg) - 1: s -= seg[k]; k += 1
            d = (pts[k + 1] - pts[k]).normalized(); p = pts[k] + d * s; a = R.uniform(0, 6.28); w = d.cross(V(.3, .2, 1)).normalized(); o = (w * math.cos(a) + d.cross(w) * math.sin(a)); X0 = o.cross(V(0, 0, 1)); X0 = V(1, 0, 0) if X0.length < .05 else X0.normalized(); Y = (V(0, 0, -1) + o * R.uniform(.1, .7) + X0 * R.uniform(-.6, .6)).normalized(); e = R.uniform(*t); i = R.randrange(4)
            C.carte_feuille(p + o * r * R.uniform(.5, 1.2) - Y * e * .4, Y.cross(o).normalized() * -1, Y, e, e, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), 'lierre')
    def nenuphars(shape, n):
        x0, y0, x1, y1 = shape.bounds
        for _ in range(n):
            x, y = R.uniform(x0, x1), R.uniform(y0, y1)
            if shape.contains(Point(x, y)): a = R.uniform(0, 6.28); X, Y = V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0); g = R.random() < .55; t = R.uniform(.8, 1.3) if g else R.uniform(.9, 1.9); carte(V(x, y, .012 + R.uniform(0, .010) + (.012 if g else 0)) - Y * t / 2, X, Y, t, t, 1 if g else 2)
    def pot(x, y, z, r=.13, h=.22, penche=(0, 0)): C.tour(x, y, z, [(r * .62, 0), (r * .94, h * .78), (r * 1.08, h * .80), (r * 1.06, h), (0, h * .80)], 'argile', 7, 'menu', False, penche=penche)
    def colonne_f(x, y, z1, r=.09, base=True, n=9):
        if base: C.plaque((x, y, Z0 + .34), (1, 0, 0), (0, 1, 0), rect(-.225, -.225, .225, .225), .68, 'pierre_s', use if False else None) if False else C.plaque((x, y, Z0 + .34), (1, 0, 0), (0, 1, 0), rect(-.225, -.225, .225, .225), .68, 'pierre_s', casse=.0)
        b = Z0 + .68; C.tour(x, y, 0, [(r * 2.1, b), (r * 2.1, b + .06), (r * 1.1, b + .24), (r, 1.7), (r * 1.35, 1.75), (r * .95, 1.84), (r * .86, z1 - .62), (r * 1.25, z1 - .57), (r * .95, z1 - .50), (r * 2.1, z1 - .09), (r * 2.1, z1)], 'fonte', n, 'menu', False); q = .11; C.dur([[(x + a * q, y + b_ * q, b), (x + c * q, y + d * q, b), (x + c * q, y + d * q, z1)] for a, b_, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))] + [[(x + a * q, y + b_ * q, b), (x + c * q, y + d * q, z1), (x + a * q, y + b_ * q, z1)] for a, b_, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))])
    def console(p, d, l, h, r=.022):                             # a curved bracket from a column (at p) reaching out by l and up by h
        p, d = V(p), V(d).normalized(); q = [p + d * l * (1 - math.cos(t * pi / 2)) + V(0, 0, h * math.sin(t * pi / 2)) for t in (0, .25, .5, .75, 1)]
        for a, b in zip(q, q[1:]): tige(a, b, r, 4)
        c = p + d * l * .30 + V(0, 0, h * .80); z = [c + (d * math.cos(t) + V(0, 0, 1) * math.sin(t)) * min(l, h) * .17 for t in np.linspace(0, 2 * pi, 8)]
        nr = d.cross(V(0, 0, 1))
        for a, b in zip(z, z[1:]): ruban(a, b, nr, r * 1.3)
    def treillis(a, b, h=.42, pas=.45):                          # a lattice girder, a to b: its lower edge
        a, b = V(a), V(b); L = (b - a).length; n = max(1, round(L / pas)); up = V(0, 0, h)
        for z in (V(0, 0, 0), up): C.poutre(a + z, b + z, .06, .05, 'fonte', 'menu')
        for i in range(n): p, q = a.lerp(b, i / n), a.lerp(b, (i + 1) / n); nr = (b - a).cross(V(0, 0, 1)); ruban(p, q + up, nr, .026); ruban(p + up, q, nr, .026)

    # ================= WEST HALF (then its mirror) =================
    r = C.repere()
    # end wall of the nave, x = -14: the front looks west (walk from north to south)
    contour = Polygon([(-6, SOL)] + [(y, H(y)) for y in np.linspace(-6, 6, 41)] + [(6, SOL)]); op = unary_union([rect(-5.35, -1, -3.45, 2.62), rect(3.4, -1, 5.4, 2.70)]); pl = rect(-7, -1, 7, .75); f = affinity.scale(contour.difference(op).difference(pl), -1, 1, origin=(0, 0))
    W = C.mur((-14, 6), (-14, -6), .75, .36, 'pierre_s', bas=0, ouv=[rect(.6, -1, 2.6, 3), rect(9.45, -1, 11.35, 3)], casse=0); C.plaque((-14, 0, .78), (0, -1, 0), (-1, 0, 0), unary_union([rect(-6, -.22, -5.4, .22), rect(-3.4, -.22, 3.45, .22), rect(5.35, -.22, 6, .22)]), .08, 'pierre_s')
    trouee = lambda p: .95 if (p.x < -13.9 and 2.9 < p.y < 6.0 and p.z < 3.8 and R.random() < .8) else None
    paroi((-14, 0, 0), (0, -1, 0), f, list(np.linspace(-6, 6, 17)), [.80 + .86 * i for i in range(10)], trouee)
    for y0, y1, z in ((3.36, 5.44, 2.70), (-5.40, -3.40, 2.62)): C.poutre((-14, y0, z + .05), (-14, y1, z + .05), .10, .12, 'fonte', 'menu'); C.poutre((-14, y0, .0), (-14, y0, z), .09, .09, 'fonte', 'menu'); C.poutre((-14, y1, .0), (-14, y1, z), .09, .09, 'fonte', 'menu')
    for a, b in ((-6, -5.40), (-3.40, 3.36), (5.44, 6)): murdur((-14, b), (-14, a), .7, 8)
    for y, l in ((-4.4, 1.9), (4.4, 2.0)): C.plaque((-14, y, -.09), (1, 0, 0), (0, 1, 0), rect(-.32, -l / 2 - .02, .32, l / 2 + .02), .30, 'pierre_s', casse=.0)
    def battant(x, y, cap, l=.92, h=2.45, penche=0.):            # a glazed door leaf
        X = V(math.cos(rad(cap)), math.sin(rad(cap)), 0); up = (V(0, 0, 1) + X.cross(V(0, 0, 1)) * math.tan(rad(penche))).normalized(); o = V(x, y, SOL + .02)
        for a, b in ((0, 0), (l, 0)): C.poutre(o + X * a, o + X * a + up * h, .06, .05, 'fonte', 'menu')
        for z in (.05, .62, 1.24, 1.84, h - .03): C.poutre(o + up * z, o + X * l + up * z, .045, .05 if z != .62 else .10, 'fonte', 'menu')
        C.poutre(o + X * l / 2 + up * .62, o + X * l / 2 + up * h, .03, .035, 'fonte', 'menu'); C.plaque(o + X * l / 2 + up * .33, X, up, rect(-l / 2, -.28, l / 2, .28), .018, 'fonte', c='menu', dur=False)
        for z0, z1 in ((.62, 1.24), (1.24, 1.84), (1.84, h)):
            for a in (0, .5): vitre([o + X * l * a + up * z0, o + X * l * (a + .5) + up * z0, o + X * l * (a + .5) + up * z1, o + X * l * a + up * z1])
        C.dur([[o, o + X * l, o + X * l + up * h], [o, o + X * l + up * h, o + up * h]])
    battant(-14.02, -5.33, 197); 
    # side wall y = -6 with its two broken bays
    ou = [rect(4.25, -1, 6.25, 3), rect(11.25, -1, 13.25, 3)]; W = C.mur((-14, -6), (0, -6), .75, .36, 'pierre_s', ouv=ou); C.plaque((0, -6, .78), (1, 0, 0), (0, 1, 0), unary_union([rect(-14, -.22, -9.8, .22), rect(-7.7, -.22, -2.8, .22), rect(-.70, -.22, 0, .22)]), .08, 'pierre_s')
    f = rect(-14, .8, 0, 4.2).difference(unary_union([rect(-9.75, 0, -7.75, 2.62), rect(-2.75, 0, -.75, 2.62)])); manq = lambda p: .9 if abs(abs(p.x) - 8.75) < 1.5 and p.z < 3.6 and R.random() < .7 or abs(abs(p.x) - 1.75) < 1.6 and p.z < 3.8 and R.random() < .75 else None
    paroi((0, -6, 0), (1, 0, 0), f, [-14 + .7 * i for i in range(21)], [.80 + .85 * i for i in range(5)], manq)
    for a, b in ((-9.8, -7.7), (-2.8, -.7)):
        C.poutre((a, -6, 2.67), (b, -6, 2.67), .10, .10, 'fonte', 'menu')
        for x in (a, b): C.poutre((x, -6, 0), (x, -6, 4.2), .08, .10, 'fonte', 'menu')
        C.plaque(((a + b) / 2, -6, -.09), (1, 0, 0), (0, 1, 0), rect(-1.06, -.34, 1.06, .34), .30, 'pierre_s')
    for a, b in ((-14, -9.8), (-7.7, -2.8), (-.7, 0)): murdur((a, -6), (b, -6), .7, 6)
    for x in (-14, -10.5, -7, -3.5): C.poutre((x, -6, .8), (x, -6, 4.2), .11, .11, 'fonte', 'menu'); console((x, -5.94, 3.5), (0, 1, 0), .5, .62)
    C.poutre((-14, -6, 4.24), (0, -6, 4.24), .20, .13, 'fonte', dur=False)
    # north side: the brick wall of the potting house, panes above
    W = C.mur((0, 6.05), (-14, 6.05), 3.4, .42, 'mur_b', ouv=[surbaisse(2.35, 1.7, 2.35, .2), surbaisse(7.75, 1.7, 2.35, .2)], claveaux=(.22, .02, 'mur_b')); C.enduit(W, 'g', 'platre_s', manque=.5, r=(.35, .95)); C.corniche(W, 3.26, 'gd', .07, .14, 'pierre_s'); C.lierre(W, 'g', zone=rect(9, 1.0, 14, 3.5), dens=7)
    paroi((0, 6, 0), (1, 0, 0), rect(-14, 3.44, 0, 4.2), [-14 + .7 * i for i in range(21)], [3.44, 4.2]); C.poutre((-14, 6, 4.24), (0, 6, 4.24), .20, .13, 'fonte', dur=False)
    for x in (-14, -10.5, -7, -3.5): console((x, 5.80, 3.5), (0, -1, 0), .5, .62)
    # the vault: panes, bars, ribs
    ts = np.linspace(0, pi, 19); vu = lambda p: not dans_dome(p.x, p.y, p.z); F = lambda x, t: (x, -6 * math.cos(t), 4.2 + 4.0 * math.sin(t)); No = lambda x, t: (0, -math.cos(t) / 6, math.sin(t) / 4)
    nappe(F, [-14 + .7 * i for i in range(21)], list(ts), vu, lambda p: .9 if float(fbm(p.x * .35 + 4, p.y * .35, 0, 2)) > .62 else None, 1, 2, No, True)
    for x in (-14, -10.5, -7):
        C.tuyau([F(x, t) for t in np.linspace(0, pi, 17)], .055, 'fonte', 6, 'menu'); q = [V(F(x, t)) * 1. for t in np.linspace(.22, pi - .22, 15)]; q = [V(x, p.y * .93, 4.2 + (p.z - 4.2) * .90) for p in q]
        for a, b in zip(q, q[1:]): tige(a, b, .020, 4)
        for i in range(0, 15, 1): p = V(F(x, np.linspace(.22, pi - .22, 15)[i])); ruban(p, q[i], (1, 0, 0), .02)
    # inner columns and their girder
    for y in (-3.2, 3.2):
        for x in (-10.5, -7.): colonne_f(x, y, 4.9); [console((x + s * .09, y, 4.2), (s, 0, 0), .8, .7) for s in (-1, 1)]; C.poutre((x, y, 5.35), (x, y, H(3.2) - .1), .06, .06, 'fonte', 'menu'); console((x, y + (.05 if y > 0 else -.05), 5.4), (0, 1 if y > 0 else -1, 0), 1.3, .95, .018); console((x, y + (-.05 if y > 0 else .05), 6.1), (0, -1 if y > 0 else 1, 0), 1.2, 1.7, .018)
        treillis((-14, y, 4.9), (-5.15, y, 4.9))
    # stairs of the north aisle and gallery
    C.escalier(-12.4, 4.5, SOL, 3.4, 0, 1.6, .30, 'larmee', False, limon='fonte', ep=.04); C.plaque((-12.75, 4.5, -.06), (1, 0, 0), (0, 1, 0), rect(-.6, -.95, .45, .95), .24, 'pierre_s')
    for y in (3.68, 5.32):
        a, b = V(-12.4, y, SOL), V(-6.7, y, 3.4); up = V(0, 0, .95); tige(a + up, b + up, .024, 6); tige(a + up * .5, b + up * .5, .014, 4); C.dur([[a, b, b + up], [a, b + up, a + up]])
        for i in range(11): p = a.lerp(b, i / 10); tige(p, p + up, .013, 4)
        for i in range(10): p, q = a.lerp(b, i / 10), a.lerp(b, (i + 1) / 10); ruban(p + up * .05, q + up * .5, (0, 1, 0), .016); ruban(p + up * .5, q + up * .05, (0, 1, 0), .016)
    C.tour(-12.4, 3.68, SOL, [(.05, 0), (.05, .9), (.09, .98), (.10, 1.08), (.05, 1.17), (0, 1.19)], 'fonte', 8, 'menu', False); C.tour(-12.4, 5.32, SOL, [(.05, 0), (.05, .9), (.09, .98), (.10, 1.08), (.05, 1.17), (0, 1.19)], 'fonte', 8, 'menu', False)
    # paths out of the water
    for i in range(10):
        for j in range(2):
            if (i, j) in ((3, 1), (7, 0)): continue
            x = -13.65 + i * .87; y = -4.4 + (j - .5) * .74; C.plaque((x + .43, y, -.05), (1, R.uniform(-.02, .02), R.uniform(-.012, .012)), (0, 1, R.uniform(-.015, .015)), rect(-.42, -.355, .42, .355), .27, 'dalle_t', casse=.0)
    # beds of plants between the bays
    def bac(x0, y0, x1, y1, h=.46, e=.14):
        for a, b, c, d in ((x0, y0, x1, y0 + e), (x0, y1 - e, x1, y1), (x0, y0 + e, x0 + e, y1 - e), (x1 - e, y0 + e, x1, y1 - e)): C.plaque(((a + c) / 2, (b + d) / 2, (h + Z0) / 2), (1, 0, 0), (0, 1, 0), rect(-(c - a) / 2, -(d - b) / 2, (c - a) / 2, (d - b) / 2), h - Z0, 'pierre_s')
        C.terre(rect(x0 + e, y0 + e, x1 - e, y1 - e), lambda x, y: h - .10 + .10 * fbm(x * 2, y * 2), 'terreau', .5)
    bac(-7.2, -5.78, -3.3, -4.75); bac(-13.6, .6, -12.75, 3.0, .5); bac(-10.3, 2.0, -8.0, 2.95, .46)
    # stone tubs: low cover
    for x, y in ((-9.4, .2), (-11.7, -2.2)): C.tour(x, y, Z0, [(.62, 0), (.62, .10), (.50, .16), (.54, .30), (.74, .62), (.80, 1.02), (.86, 1.04), (.86, 1.14), (.74, 1.14), (.70, 1.02), (0, 1.0)], 'pierre_s', 18); C.tour(x, y, Z0, [(.71, 1.03), (.40, 1.07), (0, 1.09)], 'terreau', 14, 'menu', False)
    # lobby: floor, walls, slanted glass
    C.sol(rect(-18.5, -6.35, -14.3, 6.35), SOL, 'carrelage', .3); W = C.mur((-18.62, 6.2), (-18.62, -6.2), 3.2, .36, 'mur_b', ouv=[fen_arc(3.0, 1.3, 1.2, 1.5), fen_arc(9.4, 1.3, 1.2, 1.5)]); C.enduit(W, 'g', 'platre_s', manque=.4, r=(.35, .95)); C.corniche(W, 3.02, 'g', .08, .16, 'pierre_s')
    for u in (3.0, 9.4): paroi((-18.62, 6.2, 0), (0, -1, 0), fen_arc(u, 1.3, 1.2, 1.5), [u - .65, u - .217, u + .217, u + .65], [1.2, 1.7, 2.2, 2.75]); murdur((-18.5, 6.2 - u + .7), (-18.5, 6.2 - u - .7), 1, 3)
    W = C.mur((-14.1, 6.05), (-18.6, 6.05), 3.6, .42, 'mur_b', ouv=[surbaisse(2.2, 1.8, 2.4, .2)], haut=[(0, 4.1), (4.5, 3.2)], claveaux=(.22, .02, 'mur_b')); C.enduit(W, 'g', 'platre_s', manque=.45, r=(.35, .95))
    W = C.mur((-18.6, -6.0), (-14.1, -6.0), 3.6, .42, 'mur_b', ouv=[surbaisse(2.3, 1.8, 2.4, .2)], haut=[(0, 3.2), (4.5, 4.1)], claveaux=(.22, .02, 'mur_b')); C.enduit(W, 'g', 'platre_s', manque=.45, r=(.35, .95)); C.lierre(W, 'd', dens=6)
    nappe(lambda x, y: (x, y, 3.25 + (x + 18.6) * .19), [-18.6 + .767 * i for i in range(7)], [-6 + .75 * i for i in range(17)], lambda p: True, (lambda p: None), 1, 1, lambda a, b: (-.19, 0, 1), True)
    for y in (-3, 0, 3): C.poutre((-18.5, y, 3.18), (-14, y, 4.03), .07, .13, 'fonte', 'menu'); console((-18.4, y, 2.5), (1, 0, 0), .7, .66)
    # store north of the lobby, then the potting house
    C.sol(unary_union([rect(-18.6, 6.36, 0, 12.2), rect(-14.3, 6.2, 0, 6.4)]), SOL - .015, 'dalle_t', .3); [C.plaque((x, 6.0, -.075), (1, 0, 0), (0, 1, 0), rect(-.9, -.34, .9, .34), .30, 'pierre_s') for x in (-2.35, -7.75)]; C.mur((-18.62, 12.3), (-18.62, 6.2), 3.2, .36, 'mur_b'); W = C.mur((0, 12.1), (-18.6, 12.1), 3.0, .4, 'mur_b', ouv=[fenetre(3.6, 1.5, 1.35, .95), fenetre(8.6, 1.5, 1.35, .95), fenetre(12.6, 1.5, 1.35, .95), fenetre(16.6, 1.5, 1.35, .95)], claveaux=None); C.enduit(W, 'g', 'platre_s', manque=.5, r=(.35, .95))
    for u in (3.6, 8.6, 12.6, 16.6): paroi((0, 12.1, 0), (-1, 0, 0), fenetre(u, 1.5, 1.35, .95), [u - .75, u - .375, u, u + .375, u + .75], [1.35, 1.825, 2.30]); murdur((-u + .8, 11.95), (-u - .8, 11.95), 1, 2.6); C.plaque((-u, 11.94, 1.32), (1, 0, 0), (0, 1, 0), rect(-.85, -.13, .85, .13), .06, 'pierre_s')
    W = C.mur((-14.1, 12.0), (-14.1, 6.2), 3.1, .36, 'mur_b', ouv=[surbaisse(2.85, 1.8, 2.3, .2)], haut=[(0, 2.95), (5.8, 3.4)], claveaux=(.22, .02, 'mur_b')); C.enduit(W, 'g', 'platre_s', manque=.55, r=(.35, .95))
    W = C.mur((-5.1, 12.0), (-5.1, 6.2), 3.1, .32, 'mur_b', ouv=[surbaisse(2.85, 1.8, 2.3, .2)], haut=[(0, 2.95), (5.8, 3.4)], claveaux=(.22, .02, 'mur_b')); C.enduit(W, 'd', 'platre_s', manque=.55, r=(.35, .95))
    for z in (.42, .78): C.tuyau([(-13.8, 11.72, z), (0, 11.72, z)], .085, 'fonte_noire', 9); [C.tour(x, 11.72, z, [(0, -.03), (.14, -.03), (.14, .03), (0, .03)], 'fonte_noire', 10, 'menu', False, penche=(0, 90)) for x in (-12.4, -9.4, -6.4, -3.2)]
    C.dur([[(-13.8, 11.6, 0), (0, 11.6, 0), (0, 11.6, .9)], [(-13.8, 11.6, 0), (0, 11.6, .9), (-13.8, 11.6, .9)], [(-13.8, 11.6, .9), (0, 11.6, .9), (0, 11.9, .9)], [(-13.8, 11.6, .9), (0, 11.9, .9), (-13.8, 11.9, .9)]])
    C.lampe(-9.4, 9.0, 2.45, (1, .74, .48), 300); C.lampe(-2.6, 10.2, 2.35, (1, .68, .40), 190); C.lampe(-16.4, 9.2, 2.4, (1, .76, .52), 170); matiere('ampoule', None, 1, (1, 1, 1), .4, emission=(3.2, 2.3, 1.3))
    for x_, y_, z_ in ((-9.4, 9.0, 2.58), (-2.6, 10.2, 2.48), (-16.4, 9.2, 2.53)):   # bulbs under their tin shades
        C.tour(x_, y_, z_ - .02, [(0, 0), (.032, .02), (.042, .06), (.020, .12), (0, .13)], 'ampoule', 9, 'menu', False); C.tour(x_, y_, z_ + .02, [(.20, 0), (.19, .02), (.09, .10), (.045, .13), (.035, .20), (0, .21)], 'fonte', 14, 'menu', False); C.cable((x_, y_, z_ + .22), (x_, y_, 3.0), 0, .008, 'fonte_noire', 2)
    # terrace
    C.terre(rect(-18.6, -11.7, 0, -6.2), lambda x, y: -.03 + (fbm(x * .7, y * .7) - .5) * .12, 'terreau', .6); C.dallage(rect(-18.5, -11.45, 0, -6.25), SOL, 'dalle_t', (1.0, .72), .13, dur=False, ep=.09); C.dur([[(-18.6, -11.7, .04), (0, -11.7, .04), (0, -6.0, .04)], [(-18.6, -11.7, .04), (0, -6.0, .04), (-18.6, -6.0, .04)]])
    W = C.mur((-18.62, -6.0), (-18.62, -11.8), 2.6, .40, 'mur_b', haut=[(0, 2.9), (2, 2.7), (5.8, 1.5)], casse=.22, couronne=2); C.lierre(W, 'g', dens=8, pend=.8)
    for a, b in ((-18.4, -14.9), (-14.5, -11.0), (-10.6, -7.1), (-6.7, -3.2), (-2.8, 0)):
        C.plaque(((a + b) / 2, -11.6, .10), (1, 0, 0), (0, 1, 0), rect(-(b - a) / 2, -.17, (b - a) / 2, .17), .16, 'pierre_s'); C.plaque(((a + b) / 2, -11.6, .92), (1, 0, 0), (0, 1, 0), rect(-(b - a) / 2, -.17, (b - a) / 2, .17), .12, 'pierre_s')
        for i in range(int((b - a) / .31)):
            if R.random() < .1: continue
            C.tour(a + .16 + i * .31, -11.6, .18, [(.075, 0), (.05, .07), (.088, .27), (.042, .52), (.07, .68)], 'pierre_s', 9, 'menu', False)
    for x in (-14.7, -10.8, -6.9, -3.0): C.plaque((x, -11.6, .58), (1, 0, 0), (0, 1, 0), rect(-.22, -.22, .22, .22), 1.12, 'pierre_s'); C.plaque((x, -11.6, 1.17), (1, 0, 0), (0, 1, 0), rect(-.27, -.27, .27, .27), .09, 'pierre_s')
    murdur((-18.6, -11.5), (0, -11.5), 0, 3)
    # cold frames and planters: low cover
    for x, y in ((-10.0, -9.6), (-14.9, -8.9)):
        for a, b, c, d, h in ((-1., -.45, 1., -.37, .34), (-1., .37, 1., .45, .62), (-1., -.37, -.92, .37, .48), (.92, -.37, 1., .37, .48)): C.plaque((x + (a + c) / 2, y + (b + d) / 2, h / 2 + .05), (1, 0, 0), (0, 1, 0), rect(-(c - a) / 2, -(d - b) / 2, (c - a) / 2, (d - b) / 2), h, 'mur_b', c='menu', dur=False)
        nappe(lambda u, v: (x + u, y + v, .50 + (v + .45) * .33), [-1, -.5, 0, .5, 1], [-.47, 0, .47], lambda p: True, lambda p: None, 1, 1, lambda a, b: (0, -.33, 1)); C.terre(rect(x - .92, y - .37, x + .92, y + .37), lambda a, b: .22 + 0 * a, 'terreau', .5, False, 'menu'); q = [(x + i, y + j) for i, j in ((-1, -.45), (1, -.45), (1, .45), (-1, .45))]; [murdur(q[i], q[(i + 1) % 4], 0, .8) for i in range(4)]; C.dur([[(x - 1, y - .45, .6), (x + 1, y - .45, .6), (x + 1, y + .45, .8)], [(x - 1, y - .45, .6), (x + 1, y + .45, .8), (x - 1, y + .45, .8)]]); massif(x - .4, y, .25, 3, (.2, .35), .2); massif(x + .5, y, .25, 3, (.2, .4), .2)
    bac(-3.7, -10.5, -1.5, -9.5, .95, .16)
    def verse():
        for L_, m_ in ((B, 'fonte'), (B2, 'fonte2'), (B3, 'tige_s')):
            if L_: C.tri(np.array([[list(p) for p in t] for t in L_], np.float32), m_, None, 'menu'); L_.clear()
        if VI: C.tri(np.array([[list(p) for p in t] for t in VI], np.float32), 'vitre', np.array(VU, np.float32), 'verre'); VI.clear(); VU.clear()
    verse(); C.miroir(r)

    # ================= THE MIDDLE =================
    C.sol(rect(-14.2, -6.1, 14.2, 6.0), Z0, 'carrelage', .3)
    eau = rect(-13.82, -5.82, 13.82, 5.84); C.sol(eau, 0., 'eau', 0, dos='', dur=False)
    # the dome
    vd = lambda p: not dans_nef(p.y, p.z); FD = lambda a, e: (RD * math.cos(e) * math.cos(a), RD * math.cos(e) * math.sin(a), ZD + HD * math.sin(e)); ND = lambda a, e: (math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)); az = [2 * pi * i / 36 for i in range(37)]; el = [math.asin(k) if False else k for k in np.linspace(0, 1.42, 9)]
    nappe(FD, az, el, vd, lambda p: .9 if p.y < 0 and p.x > 1 and p.z > 8 and R.random() < .5 else None, 1, 1, ND); nappe(lambda a, z: (RD * math.cos(a), RD * math.sin(a), z), az, [4.2, 4.9, 5.6], vd, lambda p: None, 1, 1, lambda a, z: (math.cos(a), math.sin(a), 0))
    for i in range(12):
        a = rad(15 + 30 * i); q = [V(FD(a, e)) for e in np.linspace(0, 1.42, 13)]; q = [p for p in q if vd(p)]
        if len(q) > 1: C.tuyau(q, .05, 'fonte', 6, 'menu')
        x, y = 5.86 * math.cos(a), 5.86 * math.sin(a); colonne_f(x, y, 5.55); d = V(-math.cos(a), -math.sin(a), 0)
        if not 240 < 15 + 30 * i < 300: console(V(x, y, 2.35) + d * .08, d, 1.15, .95, .026); tige(V(x, y, 3.28), V(x, y, 3.28) + d * 1.3, .03, 4)
        console(V(x, y, 4.6) + d * .05, V(-d.y, d.x, 0), 1.0, .95, .02); console(V(x, y, 4.6) + d * .05, V(d.y, -d.x, 0), 1.0, .95, .02)
    for z, k in ((ZD, .06), (ZD - .42, .04)): C.tuyau([(RD * math.cos(a) * .985, RD * math.sin(a) * .985, z) for a in az], k, 'fonte', 6, 'menu')
    for i in range(72): a, b = 2 * pi * i / 72, 2 * pi * (i + 1) / 72; g = lambda t, z: (RD * .985 * math.cos(t), RD * .985 * math.sin(t), z); nr = V(math.cos(a), math.sin(a), 0); ruban(g(a, ZD - .42), g(b, ZD), nr, .026); ruban(g(a, ZD), g(b, ZD - .42), nr, .026)
    zl = ZD + HD * math.sin(1.42); rl = RD * math.cos(1.42); C.tuyau([(rl * math.cos(a), rl * math.sin(a), zl) for a in np.linspace(0, 2 * pi, 17)], .07, 'fonte', 6, 'menu')
    for i in range(8): a = pi / 4 * i; p = V(rl * math.cos(a), rl * math.sin(a), zl); tige(p, p + V(0, 0, .9), .03, 5); tige(p + V(0, 0, .9), (0, 0, zl + 1.5), .03, 5)
    C.tour(0, 0, zl + 1.4, [(.10, 0), (.12, .1), (.04, .2), (.10, .34), (.10, .42), (.02, .5), (0, .95)], 'fonte', 8, 'menu', False)
    # the gallery, a horseshoe open to the south
    an = Point(0, 0).buffer(5.88, 24).difference(Point(0, 0).buffer(4.5, 24)); ec = Polygon([(0, 0)] + [(12 * math.cos(rad(a)), 12 * math.sin(rad(a))) for a in (237, 250, 270, 290, 303)]); pal = [rect(-6.72, 3.72, -2, 5.28).difference(Point(0, 0).buffer(5.6, 24)), rect(2, 3.72, 6.72, 5.28).difference(Point(0, 0).buffer(5.6, 24))]; g = unary_union([an.difference(ec), *pal]); C.sol(g, 3.4, 'larmee', .05, casse=0)
    def ronde(rr, a0, a1, garde=True, z=3.4):
        n = max(1, round((a1 - a0) / 7.5)); A = [rad(a0 + (a1 - a0) * i / n) for i in range(n + 1)]; P = [V(rr * math.cos(a), rr * math.sin(a), z) for a in A]; up = V(0, 0, 1.)
        for i, (p, q) in enumerate(zip(P, P[1:])):
            C.poutre(p - V(0, 0, .12), q - V(0, 0, .12), .06, .18, 'fonte', 'menu')
            if garde: tige(p + up, q + up, .024, 6); tige(p + up * .10, q + up * .10, .012, 3); tige(p, p + up, .014, 4); nr = p - V(0, 0, z); ruban(p + up * .10, q + up * .92, nr, .018); ruban(p + up * .92, q + up * .10, nr, .018); C.dur([[p, q, q + up], [p, q + up, p + up]])
        if garde: tige(P[-1], P[-1] + up, .016, 4)
    ronde(4.53, -57, 237); ronde(5.84, -57, 39.3); ronde(5.84, 64.5, 115.5); ronde(5.84, 140.7, 237)
    for s in (-1, 1):
        for y, x1 in ((3.75, 4.50), (5.25, 2.55)):
            a, b = V(s * 6.7, y, 3.4), V(s * x1, y, 3.4); up = V(0, 0, 1); tige(a + up, b + up, .024, 6); C.poutre(a - V(0, 0, .12), b - V(0, 0, .12), .06, .18, 'fonte', 'menu'); C.dur([[a, b, b + up], [a, b + up, a + up]]); m = round((a - b).length / .55)
            for i in range(m + 1): p = a.lerp(b, i / m); tige(p, p + up, .014, 4)
            for i in range(m): p, q = a.lerp(b, i / m), a.lerp(b, (i + 1) / m); ruban(p + up * .1, q + up * .92, (0, 1, 0), .018); ruban(p + up * .92, q + up * .1, (0, 1, 0), .018)
        C.poutre((s * 6.72, 3.72, 3.28), (s * 6.72, 5.28, 3.28), .06, .18, 'fonte', 'menu')
        for y in (3.8, 5.2): colonne_f(s * 6.62, y, 3.3, .06)
    # ring path under the gallery: flat stones out of the water
    for i in range(30):
        a0, a1 = rad(i * 12 + .5), rad(i * 12 + 11.5)
        if i in (4, 10, 17, 22, 26): continue
        for r0, r1 in ((4.42, 5.08), (5.11, 5.82)): C.plaque((0, 0, -.05 + R.uniform(-.012, .012)), (1, 0, R.uniform(-.004, .004)), (0, 1, R.uniform(-.004, .004)), Polygon([(r0 * math.cos(a), r0 * math.sin(a)) for a in np.linspace(a0, a1, 4)] + [(r1 * math.cos(a), r1 * math.sin(a)) for a in np.linspace(a1, a0, 4)]), .27, 'dalle_t')
    # the rockery: one mass of artificial rock, carved by code
    def rocaille(pas=.26):
        xs, ys, zs = np.arange(-5.4, 5.41, pas), np.arange(-2.9, 4.75, pas), np.arange(-.75, 3.9, pas); X, Y, Z = np.meshgrid(xs, ys, zs, indexing='ij'); X, Y, Z = [q.astype(np.float32) for q in (X, Y, Z)]; D = np.full(X.shape, 9., np.float32); A = np.abs(X)
        for cx, cy, cz, rx, ry, rz in ((0, .7, .2, 3.6, 2.9, 2.5), (3.0, -.3, .1, 1.5, 1.6, 2.7), (1.9, -1.3, .0, 1.5, 1.1, 2.9), (3.4, 1.35, .0, 1.35, 1.1, 2.2), (0, -1.35, .0, 1.5, 1.05, 2.5), (1.5, 4.0, -.2, 2.2, .55, 3.0), (3.6, 4.05, -.2, 1.3, .5, 1.7), (0, 4.05, .0, 1.2, .5, 2.9)):
            k = np.sqrt(((A - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 + ((Z - cz) / rz) ** 2); D = np.minimum(D, (k - 1) * min(rx, ry, rz))
        n = fbm(X * .9, Y * .9, Z * 1.3, 4) - .5; n2 = np.abs(fbm(X * 1.7 + 9, Y * 1.7, Z * .6, 3) - .5); D = D + n * 1.15 - n2 * .5
        # stairs over it
        pente = Z0 + (5.2 - A) * (2.3 - Z0) / 4.2; pente = np.minimum(pente, 2.3); lit = np.maximum(np.abs(Y - 3.1) - .86, pente - .10 - Z); D = np.maximum(D, -lit)
        # the place on top, one step lower than its edge of rocks
        D = np.maximum(D, -np.maximum.reduce([A - 1.25, np.maximum(Y - 3.2, -.45 - Y), 2.24 - Z]))
        # the grotto: one goes through, one never sees through
        yc = -1.15 + 2.35 * np.exp(-(X / 1.55) ** 4); t = np.sqrt(((Y - yc) / 1.02) ** 2 + ((np.maximum(Z, .75) - .75) / 1.16) ** 2) - 1 + n * .22; t = np.where(Z < .75, np.abs(Y - yc) / 1.02 - 1 + n * .22, t); D = np.maximum(D, -np.maximum(t, Z0 - .12 - Z) * .8)
        D = np.where(Z > 2.16, np.where((A < 1.25) & (Y > -.45) & (Y < 3.2), np.maximum(D, Z - 2.24), D), D); S = D < 0
        # a net laid on the surface
        c = [S[i:S.shape[0] - 1 + i, j:S.shape[1] - 1 + j, k:S.shape[2] - 1 + k] for i in (0, 1) for j in (0, 1) for k in (0, 1)]; tot = sum(q.astype(int) for q in c); act = (tot > 0) & (tot < 8); som = np.zeros(act.shape + (3,), np.float32); w = np.zeros(act.shape, np.float32); G = np.stack([X, Y, Z], 3)
        co = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]; sl = lambda A_, o: A_[o[0]:A_.shape[0] - 1 + o[0], o[1]:A_.shape[1] - 1 + o[1], o[2]:A_.shape[2] - 1 + o[2]]
        for p in range(8):
            for q in range(p + 1, 8):
                if sum(abs(a - b) for a, b in zip(co[p], co[q])) != 1: continue
                d0, d1 = sl(D, co[p]), sl(D, co[q]); m = (d0 < 0) != (d1 < 0); t = np.clip(d0 / np.where(np.abs(d0 - d1) < 1e-6, 1e-6, d0 - d1), 0, 1); som += np.where(m[..., None], sl(G, co[p]) + (sl(G, co[q]) - sl(G, co[p])) * t[..., None], 0); w += m
        som /= np.maximum(w, 1)[..., None]; T = []
        for ax in range(3):
            o = [0, 0, 0]; o[ax] = 1; u, v = [(1, 2), (2, 0), (0, 1)][ax]; a = S[:-1 if ax == 0 else None, :-1 if ax == 1 else None, :-1 if ax == 2 else None]; b = S[1 if ax == 0 else 0:, 1 if ax == 1 else 0:, 1 if ax == 2 else 0:]; I = np.argwhere(a != b)
            for i in I:
                if i[u] < 1 or i[v] < 1 or i[u] >= act.shape[u] or i[v] >= act.shape[v] or i[ax] >= act.shape[ax]: continue
                e = []
                for du, dv in ((0, 0), (-1, 0), (-1, -1), (0, -1)): k = list(i); k[u] += du; k[v] += dv; e.append(som[tuple(k)])
                if not a[tuple(i)]: e = e[::-1]
                T += [[e[0], e[1], e[2]], [e[0], e[2], e[3]]]
        T = np.array(T); T = T[(T[..., 2].max(1) > Z0 - .05)]
        for h in (.35, 1.25):
            k = int(np.argmin(np.abs(zs - h))); I = np.argwhere(S[:-1, :-1, k] & S[1:, :-1, k] & S[1:, 1:, k] & S[:-1, 1:, k] & S[:-1, :-1, k + 1]); q = np.array([[[xs[i], ys[j], h], [xs[i] + pas, ys[j], h], [xs[i] + pas, ys[j] + pas, h], [xs[i], ys[j] + pas, h]] for i, j in I]); C.dur(np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]))
        return T
    RO = rocaille(); C.tri(RO, 'roche_s', None, 'gros', True, 2.4)
    C.escalier(-5.2, 3.1, Z0, 2.3, 0, 1.62, .30, 'dalle_t', use=.02); C.escalier(5.2, 3.1, Z0, 2.3, 180, 1.62, .30, 'dalle_t', use=.02); C.dallage(rect(-1.2, -.4, 1.2, 3.85), 2.30, 'dalle_t', (.62, .5), .05, ep=.08, dur=True)
    C.priorite.append(rect(-1.1, -.2, 1.1, 3.6))
    palmier(-.55, .15, 2.2, 3.5, 17, 2.7, .15, .5, 200); palmier(1.55, -1.45, 1.4, 1.5, 11, 1.7, .10, .25, 300, False); C.tour(.75, .25, 2.2, [(.24, 0), (.21, .3), (.23, .5), (.19, .9), (.21, 1.1), (.15, 1.35), (0, 1.4)], 'tronc', 9, 'menu', penche=(6, -9)); [fronde((.95, .30, 3.5), a, .9, 10, 95, 'morte') for a in (20, 95, 170, 250, 320)]
    # boiler
    x, y = 0, 9.1; C.tour(x, y, SOL, [(1.02, 0), (1.02, .16), (.90, .18), (.90, .62), (.95, .64), (.95, .70), (.90, .72), (.90, 1.42), (.95, 1.44), (.95, 1.50), (.90, 1.52), (.90, 2.02), (.80, 2.22), (.42, 2.36), (.20, 2.40), (.20, 3.6)], 'fonte_noire', 20); C.plaque((x, y - .93, .95), (1, 0, 0), (0, 0, 1), rect(-.30, -.24, .30, .24), .10, 'fonte_noire', dur=False); C.plaque((x, y - .92, .42), (1, 0, 0), (0, 0, 1), rect(-.24, -.13, .24, .13), .09, 'fonte_noire', dur=False); C.tour(x + .42, y - .86, 1.72, [(0, -.03), (.09, -.03), (.09, .03), (0, .03)], 'fonte', 12, 'menu', False, penche=(90, 0))
    for s in (-1, 1): C.tuyau([(s * .85, 9.1, .42), (s * 1.35, 9.6, .42), (s * 1.35, 11.7, .42)], .085, 'fonte_noire', 9, 'gros', True); C.tuyau([(s * .5, 9.6, 2.1), (s * .5, 9.9, 2.55), (s * .5, 11.7, 2.75)], .06, 'fonte_noire', 8, 'gros')
    # roof of the potting house
    t = [(6.0, 3.2, 1.0), (13.2, 1.6, .8), (18.0, 3.9, 1.2), (24.4, 1.7, .9), (29.6, 3.5, 1.05), (34.2, 1.8, .6), (2.2, 2.2, .8)]; C.toit((18.8, 12.35, 2.98), (-18.8, 12.35, 2.98), (-18.8, 6.26, 3.52), (18.8, 6.26, 3.52), 'tole_s', .02, unary_union([trou(u, v, q, i) for i, (u, v, q) in enumerate(t)]), 1.2, 'bois_s', dos='tole_s', liteaux=.9, casse=.02)
    for x in (-16.3, -11.6, -7.2, -2.4, 2.4, 7.2, 11.6, 16.3): C.poutre((x, 6.2, 3.02), (x, 12.0, 2.78), .16, .20, 'bois_s', use=.012)

    # ================= WHAT LIVES THERE (each side its own) =================
    for x, y, h, p, c in ((-13.2, 1.9, 4.4, .6, 80), (13.2, 1.7, 4.8, .5, 200), (-3.9, -5.3, 2.9, .5, 100), (6.2, -5.3, 3.5, .4, 60)): palmier(x, y, Z0 + .2, h, 15, 2.3, .12, p, c)
    for x, y, h in ((-9.4, .2, .9), (9.4, .2, .7)): bananier(x, y, .85, h, 7, 1.5)
    for x, y, h in ((-6.4, -5.25, 1.7), (-5.3, -5.3, 1.2), (4.2, -5.25, 1.6), (5.2, -5.3, 1.1), (-9.6, 2.5, 1.5), (-8.6, 2.5, 1.0), (9.0, 2.5, 1.7), (9.8, 2.5, .9), (-13.2, 1.2, 1.6), (-13.2, 2.4, 1.9), (13.2, 1.0, 1.8), (13.2, 2.3, 1.5)): bananier(x, y, .38, h, 7, 1.7)
    for x, y, z, n in ((-6.9, -5.3, .4, 7), (-4.6, -5.2, .4, 9), (6.9, -5.2, .4, 9), (3.8, -5.3, .4, 7), (-10.0, 2.5, .4, 7), (-8.2, 2.4, .4, 8), (8.3, 2.5, .4, 9), (10.0, 2.4, .4, 6), (-13.2, 1.8, .4, 8), (13.2, 1.7, .4, 8), (-2.9, -1.3, 1.9, 9), (2.6, -1.5, 1.8, 8), (-3.3, 1.4, 1.7, 8), (3.4, 1.3, 1.6, 9), (0, 4.2, 2.4, 9), (-2.2, 4.1, 2.0, 7), (2.3, 4.1, 2.1, 7), (.9, -.9, 2.3, 7), (11.7, -2.2, .95, 7), (-2.6, -10.0, .85, 7), (2.7, -10.0, .85, 8)): massif(x, y, z, n)
    lianes((-14, -3.2, 4.9), (-5.2, -3.2, 4.9), 16); lianes((-14, 3.2, 4.9), (-5.2, 3.2, 4.9), 12); lianes((5.2, -3.2, 4.9), (14, -3.2, 4.9), 11); lianes((5.2, 3.2, 4.9), (14, 3.2, 4.9), 15)
    for i in range(46):
        a = R.uniform(-55, 235); q = 4.5 if R.random() < .7 else 5.86
        if 150 < a < 185: continue
        pend((q * math.cos(rad(a)), q * math.sin(rad(a)), 3.36), V(-math.sin(rad(a)), math.cos(rad(a)), 0), R.uniform(.5, .9), R.uniform(.6, 1.5))
    for i in range(20): a = R.uniform(0, 360); pend((5.9 * math.cos(rad(a)), 5.9 * math.sin(rad(a)), 5.6), V(-math.sin(rad(a)), math.cos(rad(a)), 0), R.uniform(.6, 1.0), R.uniform(.8, 1.9))
    lianes((-14, -5.9, 4.2), (14, -5.9, 4.2), 20, (.5, 1.2))
    for x, y, h, n in ((-10.5, 3.2, 5, 46), (-7, -3.2, 5, 34), (10.5, -3.2, 5, 40), (7, 3.2, 5, 44), (-10.5, -3.2, 2.2, 14)): grimpe([(x, y, 0), (x, y, h)], n, r=.13)
    for i, n in ((0, 20), (2, 40), (4, 36), (7, 40), (9, 24), (11, 30)): a = rad(15 + 30 * i); grimpe([(5.86 * math.cos(a), 5.86 * math.sin(a), 0), (5.86 * math.cos(a), 5.86 * math.sin(a), 5.5)] + [V(FD(a, e)) * 1. for e in (.2, .5, .8) if vd(V(FD(a, e)))], n, r=.14)
    for x, n in ((-10.5, 46), (7, 52), (-7, 30), (14, 26)): grimpe([F(x, k) for k in np.linspace(.0, 1.5 if n % 4 else 2.6, 10)], n, (.35, .6), .14)
    grimpe([(-14, -6, 4.25), (0, -6, 4.25)], 60, r=.16); grimpe([(2, -6, 4.25), (13, -6, 4.25)], 46, r=.16); grimpe([(-13.9, 3.3, 2.8), (-13.9, 5.4, 2.8)], 14); grimpe([(13.9, 3.3, 2.8), (13.9, 5.4, 2.8)], 18)
    lac = eau.difference(Point(0, 0).buffer(5.9)).difference(rect(-14, -5.2, -5, -3.6)).difference(rect(5, -5.2, 14, -3.6)); nenuphars(lac.union(Point(0, 0).buffer(4.3).difference(rect(-3.8, -2.2, 3.8, 5))), 150)
    C.herbes(rect(-18.3, -11.4, 18.3, -6.4), 190, ('herbe', 'plante', 'ortie', 'herbe', 'fougere'), (.14, .42), z=.02); C.herbes(rect(-18.3, 6.4, 18.3, 11.8), 30, ('fougere', 'herbe'), (.15, .35), z=.04); C.herbes(unary_union([rect(-14, -5.9, -5, -3.4), rect(5, -5.9, 14, -3.4)]), 46, ('fougere', 'plante', 'herbe'), (.18, .4), z=-.02)
    for _ in range(46): x = R.uniform(-18, 18); y = R.uniform(-11.3, -6.4) if R.random() < .6 else R.uniform(6.6, 11.6); C.litiere(x, y, .075, R.uniform(.6, 1.1))
    # hornbeams gone wild: high cover of the terrace
    if 'lierre' not in MAT: lierre_matiere()
    def charme(x, y, rx, ry, h, n):
        k = 14; T = []; f = R.uniform(0, 9); P = []
        for j in range(8):
            t = j / 7; w = (1 - .30 * t ** 4) * (.86 + .14 * math.sin(min(1, t * 2.4) * pi / 2)) if j < 7 else .46
            P.append([V(x + math.copysign(abs(math.cos(a)) ** .6, math.cos(a)) * rx * w * (1 + .16 * (float(fbm(a * 1.3 + f, t * 3)) - .5)), y + math.copysign(abs(math.sin(a)) ** .6, math.sin(a)) * ry * w * (1 + .16 * (float(fbm(a * 1.3 + f + 4, t * 3)) - .5)), h * t * (1 + (.12 * math.sin(a * 2 + f) if j == 7 else 0))) for a in np.linspace(0, 2 * pi, k + 1)])
        for j in range(7):
            for i in range(k): T += [[P[j][i], P[j][i + 1], P[j + 1][i + 1]], [P[j][i], P[j + 1][i + 1], P[j + 1][i]]]
        for i in range(k): T.append([P[7][i], P[7][i + 1], V(x, y, h * 1.02)])
        C.tri([[list(q) for q in t] for t in T], 'noir_s', None, 'menu', True)
        for _ in range(n):
            j = R.randrange(0, 7); i = R.randrange(k); u, v = R.random(), R.random(); p = P[j][i].lerp(P[j][i + 1], u).lerp(P[j + 1][i].lerp(P[j + 1][i + 1], u), v); o = (V(p.x - x, p.y - y, 0).normalized() * (1 if j < 6 else .4) + V(0, 0, .1 if j < 6 else 1.)).normalized(); X = o.cross(V(0, 0, 1)); X = X.normalized() if X.length > .05 else V(1, 0, 0); Y = (V(0, 0, -1 if j < 6 else -.2) + o * R.uniform(.25, .95) + X * R.uniform(-.8, .8)).normalized(); e = R.uniform(.24, .42); q = R.randrange(4)
            C.carte_feuille(p + o * .05 - Y * e * .4, X, Y, e, e, ((q % 2) * .5 + .004, (q // 2) * .5 + .004, (q % 2) * .5 + .496, (q // 2) * .5 + .496), 'lierre')
    def pousses(x, y, rx, ry, h, n):                             # the crown and its wild shoots
        for i in range(n):
            a = R.uniform(0, 6.28); k = math.sqrt(R.random()) * .92; p = V(x + math.cos(a) * rx * k * .85, y + math.sin(a) * ry * k * .85, h * (1.0 - .10 * k * k)); lo = i % 5 == 0; o = (V(math.cos(a), math.sin(a), 0) * k + V(0, 0, 1.3 if lo else .5)).normalized(); X = o.cross(V(math.cos(a + 1.3), math.sin(a + 1.3), .1)).normalized(); e = R.uniform(.45, .75) if lo else R.uniform(.30, .46); q = R.randrange(4); u, v = (q % 2) * .5, (q // 2) * .5
            C.carte_feuille(p - o * e * .25, X, o, e * (.7 if lo else 1), e, (u + .004, v + .496, u + .496, v + .004), 'lierre')
    pousses(-5.6, -8.9, .62, 1.15, 2.45, 190); pousses(5.6, -8.9, .66, 1.1, 2.6, 190)
    charme(-5.6, -8.9, .62, 1.15, 2.45, 1250); charme(5.6, -8.9, .66, 1.1, 2.6, 1250)
    # objects of the gardeners
    M = O + '/modeles/'; mod = lambda n, *a, **k: C.modele(f'{M}{n}/{n}.gltf', *a, m_tex=512, **k)
    for x, y, d in ((-16.0, -5.2, 0), (15.6, -5.3, 0), (-18.05, .2, 90), (18.05, -.6, 90)): C.objet('d_banc', x, y, SOL, d, 1.25)
    def etagere(x, y, l=1.5, h=1.95, p_=.34):              # planks, pots, jars: what a gardener keeps
        for i in (-1, 1):
            for j in (-1, 1): C.poutre((x + i * (l / 2 - .03), y + j * (p_ / 2 - .03), SOL), (x + i * (l / 2 - .03), y + j * (p_ / 2 - .03), h), .05, .05, 'bois_s', 'menu')
        for k in range(4):
            z = .18 + k * .52; C.plaque((x, y, SOL + z), (1, 0, 0), (0, 1, 0), rect(-l / 2, -p_ / 2, l / 2, p_ / 2), .032, 'bois_s', c='menu', dur=False); u = -l / 2 + .12
            while u < l / 2 - .1 and k < 4:
                r_ = R.uniform(.05, .10); g = R.random()
                if g < .52: pot(x + u + r_, y + R.uniform(-.05, .05), SOL + z + .018, r_, r_ * R.uniform(1.6, 2.1))
                elif g < .72: C.tour(x + u + r_, y, SOL + z + .018, [(r_ * .7, 0), (r_ * .72, r_ * 1.8), (r_ * .40, r_ * 2.1), (r_ * .40, r_ * 2.5), (0, r_ * 2.5)], 'verre_v', 8, 'menu', False)
                elif g < .84: C.plaque((x + u + r_, y, SOL + z + .075), (1, 0, 0), (0, 1, 0), rect(-r_, -.10, r_, .10), .11, 'bois_s', c='menu', dur=False)
                u += r_ * 2 + R.uniform(.01, .10)
        q = [(x + i, y + j) for i, j in ((-l / 2, -p_ / 2), (l / 2, -p_ / 2), (l / 2, p_ / 2), (-l / 2, p_ / 2))]; [murdur(q[i], q[(i + 1) % 4], 0, h) for i in range(4)]
    matiere('verre_v', None, 1, (.16, .30, .22), .15)
    for x, y in ((-12.9, 11.25), (-7.0, 11.35), (-3.4, 6.5), (3.6, 6.5), (7.8, 11.35), (13.0, 11.25), (-17.2, 11.6), (17.0, 11.6), (-16.2, 6.55), (16.4, 6.55)): etagere(x, y)
    for x, y in ((-11.6, 8.0), (-11.6, 9.6), (-7.2, 7.6), (-7.2, 9.9), (7.2, 8.3), (11.6, 7.7), (11.6, 9.9), (-2.4, 8.0), (2.4, 7.7), (7.2, 10.2)):   # herbs that dry under the beams
        for i in range(3): yy = y + i * .30; tige((x, yy, 2.88), (x, yy, 2.62), .006, 3); [fronde((x, yy, 2.64), a + R.uniform(-20, 20), R.uniform(.42, .66), -62, 22, R.choice(('morte', 'morte', 'morte', 'palme')), .20, 2) for a in (0, 60, 120, 180, 240, 300)]
    FL = {}
    def fleurs(pts, n, m, r=.16, t=(.05, .085), pend=0.):       # flowers that climb and hang: three folded petals each
        pts = [V(p) for p in pts]; seg = [(b - a).length for a, b in zip(pts, pts[1:])]; Lt = sum(seg)
        for _ in range(n):
            s = R.random() * Lt; k = 0
            while s > seg[k] and k < len(seg) - 1: s -= seg[k]; k += 1
            a = R.uniform(0, 6.28); c = pts[k].lerp(pts[k + 1], s / seg[k]) + V(math.cos(a), math.sin(a), 0) * r * R.uniform(.55, 1.25) + V(0, 0, R.uniform(-.06, .06) - pend * R.random() ** 1.6); N = (V(math.cos(a), math.sin(a), R.uniform(-.2, .7))).normalized(); X = N.cross(V(0, 0, 1)).normalized(); Y = N.cross(X); e = R.uniform(*t); g = R.uniform(0, 6)
            for i in range(3): b = g + i * 2.094; d = X * math.cos(b) + Y * math.sin(b); w = X * math.cos(b + 1.57) + Y * math.sin(b + 1.57); FL.setdefault(m, []).extend([[c, c + d * e * .62 + w * e * .46 + N * e * .3, c + d * e * 1.15 + N * e * .12], [c, c + d * e * 1.15 + N * e * .12, c + d * e * .62 - w * e * .46 + N * e * .3]])
    for m_, c_ in (('fl_rose', (.80, .16, .36)), ('fl_rose2', (.92, .42, .55)), ('fl_blanc', (.92, .90, .80)), ('fl_orange', (.90, .36, .07)), ('fl_jaune', (.95, .72, .14))): matiere(m_, None, 1, c_, .75, double=1)
    G_ = lambda a0, a1, z: [(5.86 * math.cos(rad(a)), 5.86 * math.sin(rad(a)), z) for a in np.linspace(a0, a1, 9)]
    for m_, k_ in (('fl_rose', 420), ('fl_rose2', 260)): fleurs(G_(176, 222, 3.45), k_, m_, .20, pend=.75); fleurs([(-7, 3.2, .8), (-7, 3.2, 4.9), (-10.4, 3.2, 5.0)], k_ // 2, m_, .24)
    fleurs(G_(-46, -8, 3.45), 420, 'fl_blanc', .20, pend=.8); fleurs([(10.5, -3.2, .8), (10.5, -3.2, 4.9), (7.2, -3.2, 5.0)], 300, 'fl_blanc', .22); fleurs([(-14, -5.9, 4.1), (-9.6, -5.9, 4.1)], 260, 'fl_jaune', .16, pend=.6); fleurs([(7.5, -6.1, 4.1), (13.5, -6.1, 4.1)], 300, 'fl_rose2', .18, pend=.7)
    for x, y, z in ((-6.4, -5.2, .9), (-4.4, -5.2, .9), (6.7, -5.2, .9), (4.0, -5.2, .9), (-9.9, 2.5, .9), (8.6, 2.5, .9), (-13.2, 2.0, .95), (13.2, 1.4, .95), (-2.5, -10.0, 1.2), (2.7, -10.0, 1.2), (-2.6, 1.5, 2.6), (2.9, 1.4, 2.5)):   # tall stems with one bright head
        for i in range(4): a = R.uniform(0, 6.28); p0 = V(x, y, z - .5); p1 = p0 + V(math.cos(a) * .30, math.sin(a) * .22, R.uniform(.55, .95)); tige(p0, p1, .007, 3, B3); fleurs([p1, p1 + V(0, 0, .05)], 5, R.choice(('fl_orange', 'fl_orange', 'fl_jaune')), .03, (.09, .14))
    for x, y in ((-7.6, 1.2), (-5.9, -2.9), (-11.0, -.9), (-12.6, -3.0), (8.1, 1.0), (6.2, -2.8), (11.2, .6), (12.4, -3.1), (-2.6, -3.9), (2.9, -3.6), (-10.9, 1.4), (9.9, -1.2)):   # water lilies
        g = R.uniform(0, 6); m_ = R.choice(('fl_blanc', 'fl_blanc', 'fl_rose2'))
        for rg, (n_, l_, h_) in enumerate(((8, .15, .045), (7, .11, .085), (5, .06, .10))):
            for i in range(n_): b = g + rg * .4 + i * 6.283 / n_; d = V(math.cos(b), math.sin(b), 0); w = V(-d.y, d.x, 0); c = V(x, y, .035); FL.setdefault(m_, []).extend([[c, c + d * l_ * .55 - w * l_ * .26 + V(0, 0, h_ * .7), c + d * l_ + V(0, 0, h_)], [c, c + d * l_ + V(0, 0, h_), c + d * l_ * .55 + w * l_ * .26 + V(0, 0, h_ * .7)]])
        for i in range(6): a = R.uniform(0, 6.28); FL.setdefault('fl_jaune', []).append([V(x, y, .04), V(x + math.cos(a) * .035, y + math.sin(a) * .035, .10), V(x + math.cos(a + .6) * .035, y + math.sin(a + .6) * .035, .10)])
    for m_ in FL: C.tri(np.array([[list(p_) for p_ in t] for t in FL[m_]], np.float32), m_, None, 'menu')
    for s, y0 in ((-1, 8.0), (1, 8.0)):                          # potting benches
        for x, y, l in ((s * 11.2, 6.75, 2.6), (s * 7.4 + s * 3.0, 11.0, .01)):
            if l < .1: continue
            C.plaque((x, y, .90), (1, 0, 0), (0, 1, 0), rect(-l / 2, -.36, l / 2, .36), .05, 'bois_s'); C.plaque((x, y, .30), (1, 0, 0), (0, 1, 0), rect(-l / 2, -.32, l / 2, .32), .04, 'bois_s', c='menu', dur=False); [C.poutre((x + i * (l / 2 - .08), y + j * .29, SOL), (x + i * (l / 2 - .08), y + j * .29, .88), .08, .08, 'bois_s', 'menu') for i in (-1, 1) for j in (-1, 1)]; q = [(x + i, y + j) for i, j in ((-l / 2, -.36), (l / 2, -.36), (l / 2, .36), (-l / 2, .36))]; [murdur(q[i], q[(i + 1) % 4], 0, .92) for i in range(4)]
            for k in range(6): pot(x + R.uniform(-l / 2 + .15, l / 2 - .15), y + R.uniform(-.25, .25), .925, R.uniform(.07, .13), R.uniform(.12, .20), (0, 0) if R.random() < .75 else (90, R.uniform(0, 360)))
            for k in range(4): pot(x + R.uniform(-l / 2 + .2, l / 2 - .2), y + R.uniform(-.2, .2), .32, R.uniform(.10, .15), R.uniform(.16, .26))
    for x, y, n in ((-13.4, 7.0, 6), (-8.9, 11.2, 5), (6.6, 11.3, 6), (13.4, 6.8, 5), (-16.9, 11.4, 7), (16.2, 11.2, 6), (-4.7 + .3, 11.2, 5), (4.3, 11.2, 5), (-17.8, 5.2, 4), (17.9, 4.9, 5)):
        for k in range(n):
            a, b = x + R.uniform(-.5, .5), y + R.uniform(-.25, .25)
            for q in range(R.randrange(1, 4)): pot(a + R.uniform(-.01, .01), b, SOL + q * .07, .15, .24)
    [(C.tour(x, -2.4, 1.17, [(.24, 0), (.24, .05), (.15, .09), (.09, .16), (.10, .20), (.075, .24), (.16, .32), (.30, .42), (.33, .52), (.31, .66), (.33, .80), (.44, .90), (.46, .94), (.42, .95), (.32, .86), (0, .82)], 'fonte', 20, 'menu', False), massif(x, -2.4, 2.0, 12, (.5, .95), .3), [fronde((x, -2.4, 2.0), a, .95, 62, 120, 'palme') for a in range(10, 360, 45)]) for x in (-15.4, 15.4)]
    for s in (-1, 1): C.plaque((s * 15.4, -2.4, .60), (1, 0, 0), (0, 1, 0), rect(-.5, -.5, .5, .5), 1.08, 'pierre_s'); C.plaque((s * 15.4, -2.4, 1.13), (1, 0, 0), (0, 1, 0), rect(-.57, -.57, .57, .57), .09, 'pierre_s'); C.plaque((s * 15.4, -2.4, .14), (1, 0, 0), (0, 1, 0), rect(-.6, -.6, .6, .6), .18, 'pierre_s')
    mod('garden_hose_wall_mounted_01', -9.0, 5.62, 1.1, 180, taille=.62, tris=600, dur=None); mod('garden_hose_wall_mounted_01', 12.6, 5.62, 1.1, 180, taille=.62, tris=600, dur=None)
    for x, y, z, t in ((-17.6, -4.9, SOL, 1.1), (17.7, 2.6, SOL, 1.2), (-1.2, -1.6, 2.1, 1.1), (1.0, 4.2, 2.3, 1.2), (-4.4, 1.9, .9, 1.2), (4.5, 1.7, .8, 1.2), (-16.9, 5.3, SOL, 1.0), (17.2, 5.2, SOL, 1.0), (-6.0, -4.95, .4, .9), (3.4, -1.3, 1.4, 1.1)): C.modele(f'{M}fern_02/fern_02.gltf', x, y, z, R.uniform(0, 360), taille=t, tris=420, dur=None, m_tex=512, garde='02_b')
    for x, y, z, n in ((-16.9, -5.4, SOL, 7), (-3.0, 1.0, 2.0, 7), (17.2, 5.2, SOL, 7), (3.2, .4, 1.9, 7), (-14.7, 5.4, SOL, 6), (14.7, 5.3, SOL, 6), (-3.7, -.3, 1.5, 7), (3.8, -1.0, 1.2, 7)): massif(x, y, z, n, (.4, .8), .25)
    C.objet('sacs_ciment', -12.6, 9.6 + 1.6, SOL, 10);  C.objet('d_seau', -8.0, 6.7, SOL, 30); C.objet('d_seau', 6.4, 6.6, SOL, 70)
    C.objet('table_pique', -6.5, -1.6, Z0, 24, penche=(0, 0)); C.objet('table_pique', 6.5, -1.6, Z0, 156)
    C.gravats(-16.6, 10.3, .95, .55, 70, ('noir_s', 'fonte_noire'), (.05, .16), SOL, 'terreau', 0); C.gravats(16.8, 9.8, .9, .5, 70, ('noir_s', 'fonte_noire'), (.05, .16), SOL, 'terreau', 0)
    C.eclats(rect(-13.6, 6.4, 13.6, 11.6), 150, ('argile', 'mur_b', 'platre_s'), SOL, (.03, .09)); C.eclats(rect(-18.4, -11.3, 18.4, -6.3), 90, ('mur_b', 'pierre_s'), SOL, (.03, .09)); C.eclats(rect(-18.3, -5.7, 18.3, 5.7).difference(rect(-14.2, -9, 14.2, 9)), 60, ('argile', 'platre_s'), SOL, (.03, .08))
    # the fallen piece of the gallery
    C.plaque((-.6, -5.0, .06), (1, .10, .02), (-.1, 1, .10), Polygon([(-1.5, -.6), (1.2, -.5), (1.4, .4), (.2, .72), (-1.3, .5)]), .05, 'larmee', casse=.04)
    for a, b in (((-2.0, -4.5, .12), (-.3, -4.2, .22)), ((-.3, -4.2, .22), (.9, -4.5, .16)), ((-1.6, -4.5, .12), (-1.5, -4.2, .62)), ((-1.0, -4.35, .15), (-.8, -4.1, .55)), ((-1.5, -4.2, .62), (-.2, -3.95, .50))): tige(a, b, .016, 4)
    # outside: the park in the mist
    parc = Polygon([(-60, -11.8), (60, -11.8), (60, -60), (-60, -60)]); C.terre(parc, lambda x, y: -.10 - lisse(-11.8, -26, y) * 1.5 + (fbm(x * .12, y * .12) - .5) * .9 * lisse(-12, -18, y), 'herbe_s', 5., False, 'menu')
    C.terre(unary_union([rect(-60, -11.8, -18.8, 40), rect(18.8, -11.8, 60, 40), rect(-18.8, 12.3, 18.8, 40)]), lambda x, y: -.12 + (fbm(x * .12, y * .12) - .5) * .4, 'herbe_s', 5., False, 'menu')
    for n, x, y, t in (('chene', -15, -23, 1.), ('hetre', -4, -31, 1.05), ('erable', 8, -22, .95), ('chene', 21, -28, 1.1), ('peuplier', -27, -36, 1.), ('peuplier', -23, -37, .9), ('bouleau', 2, -40, 1.), ('hetre', 31, -20, 1.), ('erable', -29, -16, .9), ('bouleau', 14, -36, 1.05), ('erable', -12, -44, 1.1), ('chene', 38, -40, 1.2), ('hetre', -40, -28, 1.1), ('hetre', -10, 24, 1.), ('chene', 12, 26, 1.), ('bouleau', -27, 14, 1.), ('erable', 28, 12, 1.), ('chene', 27, -2, .9), ('hetre', -28, 0, 1.), ('peuplier', 24, 24, 1.), ('peuplier', 27, 22, .95)): loin(n, x, y, -1.4 if y < -20 else -.6 if y < -12 else -.2, t)
    for i in range(70): a = R.uniform(-34, 34); C.touffe(a, R.uniform(-19, -12.2), -.45, R.choice(('fougere', 'ortie', 'fougere_rousse')), R.uniform(.7, 1.5), 3)
    verse()
    for (c, m) in [k for k in C.T if k[0] == 'gros']:
        g, p = [], []
        for P, U in C.T[c, m]: (g if np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1).sum() / 2 > (.42 if m != 'dalle_t' else .30) else p).append((P, U))
        C.T[c, m] = g
        if p: C.T.setdefault(('menu', m), []).extend(p)
        if not g: del C.T[c, m]
    C.soleil((.15, -.55, .8), (1, .97, .92), 1.6); C.ciel((.86, .92, .98), (.90, .94, .92), 1.35)
    C.air(image='gris', lum=2.4, dens=.0085, brume=[.92, .97, .95], haut=[-.02, .85, .78], chaud=[.20, .20, .17], base=0, fonte=.12, rase=.6, mouille=1, flaques=.4, rais=.5, teinte=[1, 1.03, 1], sous=[.10, .12, .08], film=dict(expo=1.86, sat=1.12, ct=.13, pied=.55))
    C.releve = (1.5, .32, .085, (1.02, 1.02, .95)); C.eau_clair = .42; C.soleil_faible = True
    C.masque(lambda P, N, clair: np.where(P[..., 2] < -.10, lisse(.40, .62, fbm(P[..., 0] * .55, P[..., 1] * .55, 3.)) * .9, lisse(.55, .72, fbm(P[..., 0] * 1.1, P[..., 1] * 1.1, P[..., 2] * 1.1) + .10 * lisse(.8, -.1, P[..., 2]) + .09 * lisse(.5, .9, N[..., 2]) - .12 * (np.abs(P[..., 1] - 9.1) < 2.9))))
    C.limites([(-18.45, -11.45), (18.45, -11.45), (18.45, 11.95), (-18.45, 11.95)]); C.departs([-16.4, 2, SOL, 0], [16.4, 2, SOL, 180], [0, -3.6, Z0])
    C.camera('nef', (-13.2, -1.15, 1.75), (0, .3, 2.55), 70); C.camera('galerie', (-5.0, 1.3, 5.05), (3.2, -3, .3), 68); C.camera('terrasse', (-1.7, -10.9, 1.65), (.4, 0, 3.3), 68)
