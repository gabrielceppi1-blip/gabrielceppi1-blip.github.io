# Dernier Acte: a small Italian-style theatre dressed for a ball. The great chandelier has come down on the parquet, half of it still burns; true stage lights cross the haze.
LIEU = 'Théâtre de Sainte-Orle · 23 h 40, soir de fête'
def plan(C):
    R = C.R; Zv = V(0, 0, 1)
    # ---------- Materials (most of them are pictures the game already has) ----------
    P_ = 'plus_dedans_'; matiere('rouge', None, 1.15, (.62, .074, .088), .85, jeu='esct_theatre_damas_d.webp', relief_jeu='esct_theatre_damas_n.webp', relief=.7); matiere('creme', None, 2.6, (1.45, 1.36, 1.18), .8, jeu='plus_ville_painted_plaster_wall_d.webp', relief_jeu='plus_ville_painted_plaster_wall_n.webp'); matiere('creme_or', None, 2.6, (1.30, 1.02, .58), .6, jeu='plus_ville_painted_plaster_wall_d.webp', relief_jeu='plus_ville_painted_plaster_wall_n.webp')
    matiere('or', None, 1, (.78, .50, .17), .34, metal=1); matiere('or_mat', None, 1, (.66, .44, .17), .42); matiere('parquet', None, 2.4, (1.15, 1.35, 1.9), .5, jeu=P_ + 'herringbone_parquet_d.webp', relief_jeu=P_ + 'herringbone_parquet_n.webp'); matiere('velours', None, 1.2, (1.12, .062, .060), .95, jeu=P_ + 'rough_linen_d.webp', relief_jeu=P_ + 'rough_linen_n.webp', double=1); matiere('velours_dur', None, 1.2, (1.12, .062, .060), .95, jeu=P_ + 'rough_linen_d.webp', relief_jeu=P_ + 'rough_linen_n.webp')
    matiere('ballon', None, 1, (.88, .82, .72), .22); matiere('ballon_or', None, 1, (.86, .56, .19), .24, metal=1); matiere('ballon_nuit', None, 1, (.06, .11, .42), .22)
    matiere('drap', None, 1.2, (2.5, 1.65, 1.0), .95, jeu=P_ + 'rough_linen_d.webp', relief_jeu=P_ + 'rough_linen_n.webp', double=1); matiere('tapis', None, 1.4, (11., 1.5, 1.9), .95, jeu='plus_finale_dirty_carpet_d.webp', relief_jeu='plus_finale_dirty_carpet_n.webp')
    matiere('marbre', None, 2.7, (1.12, 1.1, 1.06), .34, jeu='esct_theatre_marbre_d.webp', relief_jeu='esct_theatre_marbre_n.webp'); matiere('marbre_uni', None, 2.6, (1.30, 1.24, 1.14), .4, jeu='plus_ville_painted_plaster_wall_d.webp'); matiere('marbre_noir', None, 1, (.10, .095, .10), .3); matiere('scene', None, 2.2, (3.4, 3.1, 2.9), .62, jeu='plus_ville_old_wood_floor_d.webp', relief_jeu='plus_ville_old_wood_floor_n.webp'); matiere('bois', None, 2.2, (3.3, 2.5, 1.9), .7, jeu='plus_ville_old_wood_floor_d.webp', relief_jeu='plus_ville_old_wood_floor_n.webp'); matiere('brique_s', None, 1.5, (1.75, 1.45, 1.35), jeu='plus_grenade_red_brick_03_d.webp')
    matiere('noir', None, 1, (.050, .050, .058), .55); matiere('fer', None, 1, (.13, .13, .15), .5); matiere('nuit_or', None, 1, (.055, .085, .24), .9); matiere('miroir', None, 1, (.24, .27, .31), .08, metal=1); matiere('blanc', None, 1, (.80, .76, .70), .8); matiere('fleur', None, 1, (.95, .90, .82), .8, double=1); matiere('vert', None, 1, (.10, .19, .075), .8, double=1); matiere('toile', None, 1.2, (2.6, 1.9, 1.15), .95, jeu=P_ + 'rough_linen_d.webp', relief_jeu=P_ + 'rough_linen_n.webp'); matiere('peinture', None, 1, (1.5, 1.5, 1.5), .85, jeu='esct_theatre_toiles_d.webp', double=1)
    matiere('cuir', None, 1.2, (.50, .17, .075), .55, jeu=P_ + 'rough_linen_d.webp'); matiere('cristal', None, 1, (.86, .92, 1.), .04, verre=1, opacite=.55); matiere('vitre', None, 1, (.30, .38, .55), .06, verre=1, opacite=.25); matiere('ampoule', None, 1, emission=(6.5, 3.7, 1.5)); matiere('ampoule_f', None, 1, emission=(2.6, 1.35, .5)); matiere('abatjour', None, 1, emission=(1.7, .72, .24)); matiere('l_bleu', None, 1, emission=(1.1, 2.0, 7.0)); matiere('l_violet', None, 1, emission=(3.2, 1.6, 7.0)); matiere('l_ambre', None, 1, emission=(6.8, 3.8, 1.5)); matiere('fenetre_ville', None, 1, emission=(1.6, .85, .32)); matiere('facade_nuit', None, 1, (.10, .12, .19), 1.)
    FO_ = dict(bleu=.17, ambre=.15, violet=.15)
    for n, c in (('bleu', (.16, .34, 1.15)), ('ambre', (1.10, .62, .24)), ('violet', (.55, .28, 1.10))):
        matiere(f'f_{n}', None, 1, (0, 0, 0), 1., verre=1, emission=tuple(v * 1.25 for v in c), opacite=FO_[n], jeu='esct_theatre_faisceau_d.webp')
    for i, c in enumerate(((.75, .12, .10), (.14, .28, .72), (.86, .62, .14), (.82, .80, .76), (.42, .16, .55))): matiere(f'conf{i}', None, 1, c, .9, double=1)
    warm = (1, .62, .30); BLEU, VIOLET, AMBRE = (.12, .28, 1.), (.46, .22, 1.), (1, .58, .24)
    # ---------- Small tools ----------
    def quad(a, b, c_, d, mat, c='gros', dur=False): C.tri([[tuple(a), tuple(b), tuple(c_)], [tuple(a), tuple(c_), tuple(d)]], mat, c=c, dur=dur)
    def fil(a, b, fleche=.3, r=.012, mat='noir', n=9):
        a, b = V(a), V(b); n = n if fleche > .02 else 1; pt = [a.lerp(b, i / n) - V(0, 0, 4 * fleche * i / n * (1 - i / n)) for i in range(n + 1)]; ruban(pt, r, mat, 3)
    def ruban(pt, r, mat, n=5, c='menu'):
        """A tube through points, few triangles."""
        P = []; pt = [V(p) for p in pt]
        for i, p in enumerate(pt):
            d = (pt[min(i + 1, len(pt) - 1)] - pt[max(i - 1, 0)]).normalized(); w = d.cross(Zv); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); P.append([p + w * math.cos(2 * pi * j / n) * r + u * math.sin(2 * pi * j / n) * r for j in range(n)])
        C.tri([t for i in range(len(P) - 1) for j in range(n) for t in ([P[i][j], P[i + 1][(j + 1) % n], P[i][(j + 1) % n]], [P[i][j], P[i + 1][j], P[i + 1][(j + 1) % n]])], mat, c=c)
    def boite(x0, y0, z0, x1, y1, z1, mat, c='gros', dur=True): C.sol(rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), z1, mat, z1 - z0, '', None, dur, c=c)
    def barre(a, b, N, l, ep, mat='or_mat', bouts=False):
        """A thin moulding laid on something: front and two edges only. a, b: the line it covers, N: where it looks, l: width, ep: thickness."""
        a, b, N = V(a), V(b), V(N).normalized(); d = (b - a).normalized(); w = N.cross(d) * (l / 2); n = N * ep; q = lambda p, x, y: p + w * x + n * y; T = []
        for (x0, y0), (x1, y1) in (((-1, 0), (-1, 1)), ((-1, 1), (1, 1)), ((1, 1), (1, 0))): A_, B_, D_, E_ = q(a, x0, y0), q(b, x0, y0), q(b, x1, y1), q(a, x1, y1); T += [[A_, B_, D_], [A_, D_, E_]]
        if bouts: T += [[q(a, -1, 0), q(a, -1, 1), q(a, 1, 1)], [q(a, -1, 0), q(a, 1, 1), q(a, 1, 0)], [q(b, -1, 1), q(b, -1, 0), q(b, 1, 0)], [q(b, -1, 1), q(b, 1, 0), q(b, 1, 1)]]
        g = np.array([[tuple(v) for v in t] for t in T], np.float32); s_ = np.cross(g[2, 1] - g[2, 0], g[2, 2] - g[2, 0]); C.tri(g if float(np.dot(s_, np.array(tuple(N)))) > 0 else g[:, ::-1], mat, c='menu')
    def ligne(a, b, e): return LineString([a[:2], b[:2]]).buffer(e, cap_style=2)
    def bande(M, v, h, l, mat, c='menu', cote=1, u0=0., u1=None):
        """A moulding that runs along a wall at the height v (from its foot)."""
        u1 = M['L'] if u1 is None else u1; o = M['o'] + M['N'] * cote * (M['ep'] / 2 + l / 2 - .002); g = [q.bounds for q in polys(M['poly'].intersection(rect(u0, v, u1, v + h))) if q.bounds[2] - q.bounds[0] > .06]
        o = M['o'] + M['N'] * cote * (M['ep'] / 2 - .002)
        for a, _, b, _ in g: barre(o + M['X'] * a + Zv * (v + h / 2), o + M['X'] * b + Zv * (v + h / 2), M['N'] * cote, h, l, mat, l > .09)
    def cadre(M, u, v, l, h, mat='or_mat', cote=1, e=.045, ep=.03):
        """A panel drawn by four thin gilt mouldings."""
        o = M['o'] + M['N'] * cote * (M['ep'] / 2 + ep / 2 + .001); X = M['X']; q = lambda a, b: o + X * a + Zv * b
        if not M['poly'].buffer(.02).contains(rect(u, v, u + l, v + h)): return
        o = M['o'] + M['N'] * cote * (M['ep'] / 2 - .001); n = M['N'] * cote; k = e / 2
        for a, b in ((q(u - k, v), q(u + l + k, v)), (q(u - k, v + h), q(u + l + k, v + h)), (q(u, v), q(u, v + h)), (q(u + l, v), q(u + l, v + h))): barre(a, b, n, e, ep, mat)
    def drape(a, b, z0, z1, plis, amp=.11, mat='velours', c='menu', n=None, m=5, serre=0., bas=.0):
        """Heavy cloth between a and b (x, y): folds deeper at the bottom; serre: how much it is drawn in at the waist."""
        a, b = V(*a, 0), V(*b, 0); X = (b - a); L = X.length; X /= L; N = X.cross(Zv); n = n or plis * 4; P = []; f0 = R.uniform(0, 6)
        for j in range(m + 1):
            t = j / m; k = 1 - serre * math.sin(min(1, t * 1.35) * pi) ** 2; row = []
            for i in range(n + 1): u = i / n; w = math.sin(u * plis * 2 * pi + f0 + .5 * math.sin(t * 3 + u * 5)); row.append(a + X * (L * ((u - .5) * k + .5)) + N * (w * amp * (1.1 - .35 * t) + .03 * math.sin(u * 9 + t * 4)) + Zv * (z0 + (z1 - z0) * t + (bas * math.sin(u * pi) if j == 0 else 0)))
            P.append(row)
        C.tri([t for j in range(m) for i in range(n) for t in ([P[j][i], P[j][i + 1], P[j + 1][i + 1]], [P[j][i], P[j + 1][i + 1], P[j + 1][i]])], mat, c=c)
    def oct_(p, r, h, mat='cristal'):
        p = V(p); n = 3 if mat == 'cristal' else 4; q = [p + V(math.cos(a) * r, math.sin(a) * r, 0) for a in np.arange(n) * 2 * pi / n + (R.uniform(0, 2) if n == 3 else 0)]; hi, lo = p + Zv * h * .4, p - Zv * h; C.tri([t for i in range(n) for t in ([q[i], q[(i + 1) % n], hi], [q[(i + 1) % n], q[i], lo])], mat, c='menu')
    def guirlande_or(a, b, f, N, r=.022):
        """A gilt garland of leaves and its two knots, on the front of the boxes."""
        a, b = V(a), V(b); pt = [a.lerp(b, i / 8) - Zv * 4 * f * (i / 8) * (1 - i / 8) + V(N) * .02 for i in range(9)]; ruban(pt[::2], r * 1.25, 'or', 4); [oct_(p + V(N) * .012, .044 * (1 + .5 * math.sin(i / 8 * pi)), .055, 'or') for i, p in enumerate(pt) if i % 2 == 0 or i in (3, 5)]
        C.tour(a.x + N[0] * .02, a.y + N[1] * .02, a.z - .06, [(0, 0), (.055, .03), (.055, .09), (0, .12)], 'or', 6, 'menu', False)
    def rose(p, r, mat='fleur'):
        """An open flower: five petals that lie, four that stand."""
        p = V(p); T = []; a0 = R.uniform(0, 6)
        for n, inc, k, dz in ((5, .35, 1., 0), (4, 1.05, .72, r * .10)):
            for i in range(n): a = a0 + 2 * pi * i / n + k; o = V(math.cos(a), math.sin(a), 0); q = V(-o.y, o.x, 0); b_ = p + Zv * dz; e = b_ + (o * math.cos(inc) + Zv * math.sin(inc)) * r * k; c_ = b_ + (o * math.cos(inc * 1.3) + Zv * math.sin(inc * 1.3)) * r * k * .62; T += [[b_, c_ - q * r * k * .52, e], [b_, e, c_ + q * r * k * .52]]
        C.tri(T, mat, c='menu')
    def feuille_(p, r):
        p = V(p); a = R.uniform(0, 6.28); o = V(math.cos(a), math.sin(a), R.uniform(-.5, .5)).normalized(); q = o.cross(Zv).normalized(); e = p + o * r * 2.2; m_ = p + o * r + Zv * r * .25; C.tri([[p, m_ - q * r * .5, e], [p, e, m_ + q * r * .5]], 'vert', c='menu')
    def globe(x, y, z, r=.045, mat='ampoule'):
        if r < .08: C.tour(x, y, z - r, [(0, 0), (r * .95, r * .8), (r * .72, r * 1.6), (0, r * 2)] if r > .035 else [(0, 0), (r, r * .8), (0, r * 2.2)], mat, 6 if r > .035 else 5, 'menu', False)
        else: C.tour(x, y, z - r, [(r * math.sin(a), r - r * math.cos(a)) for a in np.linspace(0, pi, 9)], mat, 16, 'menu', False)
    def applique(x, y, z, N, watt=0):
        """A wall light: gilt plate, two arms, two candles of glass."""
        N = V(N); W_ = N.cross(Zv); o = V(x, y, z); C.poutre(o - Zv * .16 + N * .02, o + Zv * .18 + N * .02, .10, .03, 'or', 'menu')
        for s_ in (-1, 1): p = o + N * .16 + W_ * s_ * .15; ruban([o + N * .03 - Zv * .04, o + N * .12 + W_ * s_ * .08 - Zv * .10, p - Zv * .02], .011, 'or', 5); C.tour(p.x, p.y, p.z - .02, [(.03, 0), (.012, .02), (.012, .10)], 'creme', 6, 'menu', False); globe(p.x, p.y, p.z + .125, .024, 'ampoule')
        if watt: C.lampe(*(o + N * .34 + Zv * .12), warm, watt, .15)
    # ---------- The stage lights: a body, a lens, a beam in the haze, a true lamp ----------
    def projecteur(p, vers, coul, watt, cone, faisc, L=9., grand=1., corps=True, rayon=.12):
        p, vers = V(p), V(vers); d = (vers - p).normalized(); w = d.cross(Zv).normalized(); u = w.cross(d)
        def anneau_(s_, r, n): return [p + d * s_ + w * math.cos(2 * pi * i / n) * r + u * math.sin(2 * pi * i / n) * r for i in range(n)]
        if corps:
            k = grand; an = [anneau_(s_ * k, r * k, 10) for s_, r in ((-.34, .06), (-.30, .11), (-.05, .12), (-.02, .14), (.02, .14), (.02, .115))]; C.tri([t for A_, B_ in zip(an, an[1:]) for i in range(10) for t in ([A_[i], B_[(i + 1) % 10], A_[(i + 1) % 10]], [A_[i], B_[i], B_[(i + 1) % 10]])], 'noir', c='menu'); e = anneau_(.012 * k, .114 * k, 10); C.tri([[p + d * .012 * k, e[i], e[(i + 1) % 10]] for i in range(10)] + [[p + d * .012 * k, e[(i + 1) % 10], e[i]] for i in range(10)], 'l_' + faisc, c='menu'); C.poutre(p - w * .15 * k, p - w * .15 * k + Zv * .30 * k, .03, .015, 'noir', 'menu'); C.poutre(p + w * .15 * k, p + w * .15 * k + Zv * .30 * k, .03, .015, 'noir', 'menu'); C.poutre(p - w * .15 * k + Zv * .30 * k, p + w * .15 * k + Zv * .30 * k, .03, .02, 'noir', 'menu')
        C.lampe(*(p + d * .06), coul, watt, rayon, cone, tuple(d)); t_ = math.tan(rad(cone / 2)) * .80
        T, U = [], []; m = 5; e = [.03 + (L - .03) * (k / m) ** 1.35 for k in range(m + 1)]
        for q_ in range(6):
            a = pi * q_ / 6 + .13; h = w * math.cos(a) + u * math.sin(a)
            for k in range(m):
                r0, r1 = .10 * grand + e[k] * t_ * 1.18, .10 * grand + e[k + 1] * t_ * 1.18; v0, v1 = e[k] / L, e[k + 1] / L
                for g0, g1, x0, x1 in ((-1, 0, .02, .5), (0, 1, .5, .98)): A_, B_, D_, E_ = p + d * e[k] + h * r0 * g0, p + d * e[k] + h * r0 * g1, p + d * e[k + 1] + h * r1 * g1, p + d * e[k + 1] + h * r1 * g0; T += [[A_, B_, D_], [A_, D_, E_]]; U += [[(x0, v0), (x1, v0), (x1, v1)], [(x0, v0), (x1, v1), (x0, v1)]]
        C.tri(T, f'f_{faisc}', U, c='verre')
    # ---------- The seats of the house, in iron and velvet ----------
    def sieges(x, y, d, n):
        X = V(math.cos(rad(d)), math.sin(rad(d)), 0); Y = V(-X.y, X.x, 0); o = V(x, y, 0) - X * (n * .56 / 2)          # they look towards Y
        def bl(u0, u1, v0, v1, z0, z1, mat, pen=0.): q = [(u0, v0, z0), (u1, v0, z0), (u1, v1, z0), (u0, v1, z0), (u0, v0 - pen, z1), (u1, v0 - pen, z1), (u1, v1 - pen, z1), (u0, v1 - pen, z1)]; q = [o + X * a + Y * b + Zv * c_ for a, b, c_ in q]; C.tri([[q[k] for k in t] for f in ((0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (2, 3, 7), (2, 7, 6), (1, 2, 6), (1, 6, 5), (0, 4, 7), (0, 7, 3)) for t in (f,)], mat, c='menu')
        for i in range(n):
            u = i * .56; bl(u + .04, u + .52, -.02, .07, .40, .90, 'velours_dur', .10); bl(u + .03, u + .53, -.045, -.015, .34, .93, 'bois', .11)
            if R.random() < .3: bl(u + .05, u + .51, .06, .46, .38, .46, 'velours_dur')
            else: bl(u + .05, u + .51, .10, .19, .40, .80, 'velours_dur', -.02)
        for i in range(n + 1): u = i * .56; bl(u - .022, u + .022, -.05, .40, .60, .64, 'bois'); bl(u - .014, u + .014, .0, .30, .02, .60, 'fer'); bl(u - .02, u + .02, -.06, .38, .0, .03, 'fer')
        a, b = o - X * .03, o + X * (n * .56 + .03); p = [a - Y * .16, b - Y * .16, b + Y * .30, a + Y * .30]; T = []
        for i in range(4): u0, u1 = p[i], p[(i + 1) % 4]; T += [[u0, u1, u1 + Zv * .92], [u0, u1 + Zv * .92, u0 + Zv * .92]]
        T += [[p[0] + Zv * .92, p[1] + Zv * .92, p[2] + Zv * .92], [p[0] + Zv * .92, p[2] + Zv * .92, p[3] + Zv * .92]]; C.dur(T)

    # ==================== THE SHELL ====================
    EP = .45; SALLE = Polygon([(-9.4, 3.2), (-9.4, -4.2), (-7.9, -7.6), (-3.6, -11.0), (3.6, -11.0), (7.9, -7.6), (9.4, -4.2), (9.4, 3.2)]); COIN = Polygon([(-9.5, -4.2), (-8.05, -7.75), (-3.55, -11.3), (-3.4, -11.3), (-3.4, -12.5), (-9.5, -12.5)]); HAUT = 11.1
    def paroi(a, b, h, mat='rouge', bas=0., ouv=(), ep=EP, rab=.10, **k):
        """A wall whose INNER face goes from a to b (the inside on the right hand when one walks)."""
        a, b = V(*a, 0), V(*b, 0); X = (b - a).normalized(); N = X.cross(Zv); p, q = a - N * ep / 2 - X * rab, b - N * ep / 2 + X * rab; ou = [affinity.translate(o_, rab, 0) for o_ in ouv]; return C.mur((p.x, p.y), (q.x, q.y), h, ep, mat, bas, ouv=ou, **k)
    r = C.repere()
    # ---------- The house: walls, the west half ----------
    b = -1.5; H_ = HAUT - b
    W1 = paroi((-9.4, -4.2), (-9.4, 11.8), H_, bas=b, ouv=[surbaisse(3.6, 1.7, 2.45 - b, .22, 0 - b), rect(.3, 3.4 - b, 1.9, 5.65 - b), rect(9.45, 1.0 - b, 11.15, 3.2 - b), rect(11.5, -1.36 - b, 13.1, .80 - b)]); W2 = paroi((-7.9, -7.6), (-9.4, -4.2), HAUT, ouv=[]); L3 = math.hypot(4.3, 3.4); W3 = paroi((-3.6, -11.0), (-7.9, -7.6), HAUT, ouv=[surbaisse(L3 / 2, 1.7, 2.45, .22, 0)])
    for M, dz in ((W1, -b), (W2, 0), (W3, 0)):
        L = M['L'] if M is not W1 else 7.6                                                   # the stage begins at 7.4
        for v, h, l, mt in ((0, .16, .05, 'marbre_noir'), (.92, .09, .06, 'or_mat'), (3.02, .12, .10, 'creme'), (9.02, .20, .22, 'creme'), (9.22, .14, .34, 'or_mat'), (9.36, .24, .44, 'creme')): bande(M, v + dz, h, l, mt, u1=L)
        for v, h, l, mt in ((0, .16, .05, 'marbre_noir'), (.98, .08, .05, 'or_mat'), (2.86, .22, .12, 'creme')): bande(M, v + dz, h, l, mt, cote=-1, u1=L)
        C.plaque(M['o'] + M['N'] * (EP / 2 + .012) + Zv * dz, M['X'], Zv, affinity.translate(M['poly'], 0, -dz).intersection(rect(0, .16, L, .92)), .022, 'creme', '', 'creme', dur=False)
        n = max(1, round(L / 1.15)); [cadre(M, .12 + i * (L - .12) / n, .26 + dz, (L - .12) / n - .14, .54, 'or_mat') for i in range(n)]; n = max(1, round(L / 1.9)); [cadre(M, .16 + i * (L - .16) / n, 1.18 + dz, (L - .16) / n - .24, 1.62, 'or_mat') for i in range(n)]
        # the upper order: an arcade of plaster in front of the red wall, velvet in the arches
        g = rect(0, 5.95, L, 9.05); k = max(1, int((L - .5) / 1.75)); us = [L * (i + .5) / k for i in range(k)]; ar = [arc(u, 1.15, 8.65, 6.35) for u in us]; C.plaque(M['o'] + M['N'] * (EP / 2 + .085) + Zv * dz, M['X'], Zv, g.difference(unary_union(ar)), .17, 'creme', '', 'creme', dur=False)
        for u in us:
            o_ = M['o'] + M['X'] * u + M['N'] * (EP / 2 + .06) + Zv * dz; e = M['X'] * .56; drape(((o_ - e).x, (o_ - e).y), ((o_ + e).x, (o_ + e).y), 6.36, 8.6, 4, .028, n=12, m=3); t = np.linspace(0, pi, 11); ruban([o_ + M['N'] * .11 + M['X'] * math.cos(a) * .62 + Zv * (8.075 + math.sin(a) * .62) for a in t], .028, 'or_mat', 5)
        for u in [0.12] + [L * i / k for i in range(1, k)] + [L - .12]: o_ = M['o'] + M['X'] * u + M['N'] * (EP / 2 + .20) + Zv * dz; C.poutre(o_ + Zv * 6.05, o_ + Zv * 8.86, .20, .07, 'creme', 'menu'); C.poutre(o_ + Zv * 8.86, o_ + Zv * 9.0, .28, .12, 'or_mat', 'menu'); C.poutre(o_ + Zv * 5.97, o_ + Zv * 6.09, .28, .12, 'or_mat', 'menu')
    # ---------- The balcony: a ring of boxes on iron columns ----------
    S2 = SALLE.union(rect(-9.4, 3, 9.4, 9)); INT = S2.buffer(-2.3, join_style=2); BAL = S2.difference(INT).intersection(rect(-9.5, -11.2, -1.9, 3.34)); C.sol(BAL, 3.4, 'parquet', .24, 'creme', 'creme'); q = [V(x, y, 0) for x, y in INT.exterior.coords[:-1] if x < -1 and y < 2.9]; q = sorted(q, key=lambda p: -p.y); q = [V(-7.1, 3.30, 0)] + q + [V(-1.9, -8.7, 0)]
    trous_ = [(-7.1, -.6, .72)]
    def devant(a, b):
        """The front of the boxes from a to b: cream panels, gilt garlands, a red velvet rail."""
        d = (b - a); L = d.length; X = d / L; N = Zv.cross(X) * -1 if (Zv.cross(X)).dot(V(0, -2, 0) - (a + b) / 2) < 0 else Zv.cross(X); o = a - N * .08; C.mur((a.x - N.x * .08, a.y - N.y * .08), (b.x - N.x * .08, b.y - N.y * .08), .90, .14, 'creme', 3.4); C.poutre(o + Zv * 4.34, o + X * L + Zv * 4.34, .22, .10, 'velours_dur', 'menu', dur=True)
        for z, h, l, m_ in ((3.20, .10, .22, 'or_mat'), (3.34, .16, .16, 'creme'), (3.50, .05, .20, 'or_mat'), (4.24, .06, .20, 'or_mat')): C.poutre(a + N * (l / 2 - .06) + Zv * z, b + N * (l / 2 - .06) + Zv * z, l, h, m_, 'menu')
        n = max(1, round(L / 1.05))
        for i in range(n): p0, p1 = a.lerp(b, (i + .06) / n) + Zv * 4.10, a.lerp(b, (i + .94) / n) + Zv * 4.10; guirlande_or(p0, p1, .26, tuple(N))
        k = max(1, round(L / 1.25)); oi = a - N * .15       # the side of the spectators: velvet panels in gilt frames
        for i in range(k):
            p0, p1 = oi.lerp(oi + X * L, i / k) + X * .07, oi.lerp(oi + X * L, (i + 1) / k) - X * .07; [barre(p0 + Zv * z, p1 + Zv * z, -N, .035, .02) for z in (3.62, 4.16)]; [barre(p_ + Zv * 3.62, p_ + Zv * 4.16, -N, .035, .02) for p_ in (p0, p1)]; quad(*[(p_ - N * .006 + Zv * z) for p_, z in ((p0, 3.64), (p1, 3.64), (p1, 4.14), (p0, 4.14))], 'rouge', 'menu')
        barre(oi + Zv * 3.47, oi + X * L + Zv * 3.47, -N, .14, .02, 'marbre_noir'); return N
    for a, b_ in zip(q, q[1:]):
        if abs(a.x + 7.1) < .01 and abs(b_.x + 7.1) < .01: devant(a, V(-7.1, .12, 0)); devant(V(-7.1, -1.32, 0), b_)
        else: devant(a, b_)
    C.mur((-1.98, -11.0), (-1.98, -9.95), .92, .14, 'creme', 3.4); C.poutre((-1.98, -11.0, 4.36), (-1.98, -9.9, 4.36), .2, .1, 'velours_dur', 'menu', dur=True)
    for y in (.18, -1.38): C.sol(rect(-7.32, y - .16, -7.0, y + .16), 4.42, 'creme', 1.02); C.tour(-7.16, y, 4.42, [(.05, 0), (.10, .03), (.05, .07), (.13, .20), (.17, .34), (.14, .36)], 'or', 10, 'menu', False); [rose((-7.16 + R.uniform(-.17, .17), y + R.uniform(-.17, .17), 4.80 + R.uniform(-.03, .14)), R.uniform(.075, .11)) for _ in range(11)]; [feuille_((-7.16 + R.uniform(-.12, .12), y + R.uniform(-.12, .12), 4.77), .085) for _ in range(12)]
    for x, y in ((-7.22, 2.3), (-7.22, -3.0), (q[1].x - .05, q[1].y - .16), (-3.1, -8.86)):
        C.tour(x, y, 0, [(.16, 0), (.16, .10), (.11, .16), (.13, .30), (.092, .40), (.085, 2.55), (.12, 2.60), (.09, 2.68), (.13, 2.78), (.19, 2.98), (.19, 3.16)], 'creme', 14, 'menu', True); [C.tour(x, y, z, [(r_ - .02, 0), (r_ + .018, .015), (r_ + .018, .045), (r_ - .02, .06)], 'or', 12, 'menu', False) for z, r_ in ((.10, .15), (.38, .098), (2.56, .11), (2.72, .11), (2.95, .185))]
    for e, m_, z in ((.22, 'or_mat', 3.150), (.34, 'or_mat', 3.152), (1.02, 'creme', 3.14)):          # mouldings under the balcony, where one walks
        for p in polys(BAL.buffer(-e, join_style=2)): c_ = [V(*k, z) for k in p.exterior.coords]; [barre(a, b, (0, 0, -1), .05 if m_ == 'or_mat' else .16, .022, m_) for a, b in zip(c_, c_[1:])]
    # partitions of the boxes, their little lamps
    CL = [((-9.4, 1.1), (1, 0)), ((-9.4, -1.75), (1, 0))]; m2 = V(-8.65, -5.9, 0); n2 = V(3.4, 1.5, 0).normalized() * -1; n2 = -n2 if n2.x < 0 else n2; n3 = V(3.4, 4.3, 0).normalized(); CL += [((-8.72, -5.75), (n2.x, n2.y)), ((-6.75, -8.51), (n3.x, n3.y)), ((-4.55, -10.25), (n3.x, n3.y))]
    for (x, y), n_ in CL:
        n_ = V(*n_, 0); a, b_ = V(x, y, 0), V(x, y, 0) + n_ * .98; C.mur((a.x, a.y), (b_.x, b_.y), 1.9, .09, 'rouge', 3.4); C.poutre(a + Zv * 5.33, b_ + n_ * .03 + Zv * 5.33, .15, .07, 'or_mat', 'menu'); C.poutre(b_ + n_ * .03 + Zv * 3.4, b_ + n_ * .03 + Zv * 5.33, .12, .06, 'or_mat', 'menu'); t = V(-n_.y, n_.x, 0); p = a + n_ * .42 + t * .16 + Zv * 4.75; C.poutre(p - t * .13, p, .02, .02, 'or', 'menu'); C.tour(p.x, p.y, p.z - .02, [(.105, 0), (.06, .15)], 'abatjour', 10, 'menu', False); C.tour(p.x, p.y, p.z - .10, [(.012, 0), (.012, .08)], 'or', 5, 'menu', False); C.lampe(p.x, p.y, p.z - .12, warm, 130, .1)
        C.objet('d_chaise_a', *(a + n_ * .75 + t * .85)[:2], 3.4, math.degrees(math.atan2(n_.y, n_.x)) + R.uniform(60, 120)) if R.random() < .45 else None
    # the other side of these walls, in the foyer: velvet paper in gilt frames, lights between them
    for M, dz in ((W1, -b), (W3, 0)):
        L = M['L'] if M is not W1 else 16.2; n = max(1, round(L / 1.7)); [cadre(M, .16 + i * (L - .16) / n, 1.24 + dz, (L - .16) / n - .26, 1.44, 'or_mat', cote=-1) for i in range(n)]; [cadre(M, .16 + i * (L - .16) / n, .26 + dz, (L - .16) / n - .26, .56, 'or_mat', cote=-1) for i in range(n)]
    for y in (-3.1, 1.35, 5.0): applique(-9.85, y, 1.95, (-1, 0, 0), 60)
    affiche_ = (-8.35, 3.31)
    for (x, y), N in (((-9.4, .55), (1, 0, 0)), ((-9.4, -1.75), (1, 0, 0)), ((-8.62, -5.97), tuple(n2)), ((-7.0, -8.31), tuple(n3)), ((-4.4, -10.37), tuple(n3))): applique(x, y, 1.98, N, 80)
    # ---------- Seats left along the walls and pushed together ----------
    sieges(-7.6, -4.7, -66, 4); sieges(-7.75, 1.35, -90, 4); sieges(-4.3, .15, 0, 4); sieges(-4.3, .78, 180, 4); sieges(-3.6, -7.75, 0, 4); sieges(-3.6, -7.12, 180, 4)
    # ---------- Great urns of papier mache, white flowers ----------
    x, y = -3.4, -4.4; boite(x - .55, y - .55, 0, x + .55, y + .55, .10, 'creme'); boite(x - .47, y - .47, .10, x + .47, y + .47, .84, 'creme'); boite(x - .55, y - .55, .84, x + .55, y + .55, .95, 'creme')
    for s_ in (-1, 1): [C.poutre((x + s_ * .485, y - .36, z), (x + s_ * .485, y + .36, z), .03, .04, 'or_mat', 'menu') for z in (.22, .72)]; [C.poutre((x - .36, y + s_ * .485, z), (x + .36, y + s_ * .485, z), .03, .04, 'or_mat', 'menu') for z in (.22, .72)]
    C.tour(x, y, .95, [(.26, 0), (.26, .05), (.12, .10), (.10, .20), (.22, .30), (.42, .50), (.47, .72), (.40, .80), (.44, .86), (.50, .88), (.42, .86), (.30, .80)], 'creme_or', 18); C.dur([[(x - .4, y - .4, .9), (x + .4, y - .4, .9), (x + .4, y - .4, 2.2)], [(x - .4, y - .4, .9), (x + .4, y - .4, 2.2), (x - .4, y - .4, 2.2)], [(x + .4, y + .4, .9), (x - .4, y + .4, .9), (x - .4, y + .4, 2.2)], [(x + .4, y + .4, .9), (x - .4, y + .4, 2.2), (x + .4, y + .4, 2.2)], [(x + .4, y - .4, .9), (x + .4, y + .4, .9), (x + .4, y + .4, 2.2)], [(x + .4, y - .4, .9), (x + .4, y + .4, 2.2), (x + .4, y - .4, 2.2)], [(x - .4, y + .4, .9), (x - .4, y - .4, .9), (x - .4, y - .4, 2.2)], [(x - .4, y + .4, .9), (x - .4, y - .4, 2.2), (x - .4, y + .4, 2.2)]])
    for _ in range(46): a, e = R.uniform(0, 6.28), R.uniform(0, 1); rr = .52 * math.sqrt(R.random()); z = 1.80 + (.62 - rr * .7) * R.uniform(.5, 1); rose((x + math.cos(a) * rr, y + math.sin(a) * rr, z), R.uniform(.09, .15)) if R.random() < .70 else feuille_((x + math.cos(a) * rr, y + math.sin(a) * rr, z), .13)
    for _ in range(9): a = R.uniform(0, 6.28); C.touffe(x + math.cos(a) * .3, y + math.sin(a) * .3, 1.70, 'fougere', R.uniform(.4, .6), 1)
    # ---------- The stage: floor, the space below, ways up ----------
    SC = rect(-9.4, 3.2, 0, 11.85); fentes = [rect(-6.2, 4.6, -4.9, 4.72), rect(-3.4, 5.3, -1.6, 5.42), rect(-5.4, 6.6, -4.2, 6.72), rect(-2.6, 7.5, -1.3, 7.62), rect(-6.0, 8.0, -4.6, 8.12)]; TR = rect(-.7, 5.5, 0, 6.9); C.sol(SC.difference(TR).difference(unary_union(fentes)), 1.0, 'scene', .12, dur=False); C.dur([[(p[0], p[1], 1.0) for p in t] for t in triangule(SC.difference(TR))]); C.dur([[(p[0], p[1], .88) for p in t[::-1]] for t in triangule(SC.difference(TR))])
    C.mur((-9.4, 3.31), (0, 3.31), 2.5, .22, 'bois', -1.5, ouv=[]); C.poutre((-5.1, 3.18, .96), (0, 3.18, .96), .12, .10, 'or_mat', 'menu'); [C.poutre((-5.0 + i * .83, 3.185, .12), (-5.0 + i * .83, 3.185, .90), .05, .03, 'or_mat', 'menu') for i in range(7)]
    C.escalier(-6.35, 1.88, 0, 1.0, 90, 1.7, .22, 'bois', use=.004); C.poutre((-7.2, 1.9, .04), (-7.2, 3.2, 1.04), .06, .08, 'or_mat', 'menu')
    C.sol(unary_union([rect(-7.1, 3.5, 0, 9.1), rect(-9.5, 7.2, -7.0, 9.0)]), -1.35, 'scene', .15); paroi((0, 3.55), (-7.0, 3.55), 2.3, 'brique_s', -1.4, ep=.1, rab=0); paroi((-9.4, 9.0), (0, 9.0), 2.3, 'brique_s', -1.4, ep=.2, rab=0); paroi((-7.0, 3.5), (-7.0, 7.25), 2.3, 'brique_s', -1.4, ep=.2, rab=0); paroi((-6.9, 7.2), (-9.4, 7.2), 2.3, 'brique_s', -1.4, ep=.2, rab=0)
    for x in (-5.8, -3.5, -1.2):
        for y in (4.7, 7.6): C.poutre((x, y, -1.35), (x, y, .88), .16, .16, 'bois', use=.006, dur=True)
        C.poutre((x, 3.6, .80), (x, 9.0, .80), .14, .16, 'bois', 'menu')
    C.tour(-4.6, 6.0, -.75, [(.0, 0), (.42, 0), (.42, .04), (.30, .06), (.30, .9), (.42, .92), (.42, .96), (0, .96)], 'bois', 16, 'menu', True, penche=(0, 0)); C.poutre((-4.6, 6.0, -1.35), (-4.6, 6.0, .88), .10, .10, 'bois', 'menu'); ruban([V(-4.6 + math.cos(a) * .325, 6.0 + math.sin(a) * .325, -.62 + a * .026) for a in np.linspace(0, 25, 60)], .018, 'toile', 4)
    C.escalier(-9.3, 8.1, -1.35, 0, 180, 1.6, .30, 'marbre_noir', use=.003); [C.garde((-11.7, y, 0), (-9.9, y, 0), .95, 'or_mat', 1.2, .02) for y in (7.2, 9.0)]
    C.escalier(-11.53, 6.1, 0, 1.0, 0, 1.7, .28, 'marbre_noir', use=.003); C.garde((-11.5, 5.2, .02), (-9.86, 5.2, 1.0), .92, 'or_mat', 1.2, .02)
    # Proscenium: plaster, gold, two small doors; the red curtain drawn to the side
    pass
    # ---------- The foyer: ground floor ----------
    FO = unary_union([rect(-18.5, -12.5, -9.75, 12.0), COIN]); TROU_E = rect(-11.7, 7.25, -9.7, 8.95); CAGE = rect(-13.1, -10.6, -10.9, -4.4); C.sol(unary_union([FO, rect(-9.9, -1.45, -9.35, .25), Polygon([(-5.0, -9.75), (-6.5, -8.55), (-6.9, -9.0), (-5.4, -10.2)])]).difference(TROU_E), 0, 'marbre', .2)
    F1 = paroi((-18.5, -12.5), (-18.5, 12.0), 3.3, 'rouge', ouv=[fen_arc(3.6, 1.35, .75, 2.0), fen_arc(16.2, 1.35, .75, 2.0), fen_arc(21.6, 1.35, .75, 2.0)]); F2 = paroi((-3.4, -12.5), (-18.5, -12.5), 3.3, 'rouge'); F3 = paroi((-18.5, 12.0), (-9.85, 12.0), 3.3, 'rouge'); F4 = paroi((-3.4, -11.3), (-3.4, -12.5), 3.3, 'rouge', ep=.2, rab=.1)
    C.sol(FO.difference(CAGE), 3.4, 'parquet', .30, 'creme')
    for M in (F1, F2, F3):
        for v, h, l, mt in ((0, .16, .05, 'marbre_noir'), (.98, .08, .05, 'or_mat'), (2.86, .24, .14, 'creme')): bande(M, v, h, l, mt)
        C.plaque(M['o'] + M['N'] * (M['ep'] / 2 + .012), M['X'], Zv, M['poly'].intersection(rect(0, .16, M['L'], .98)), .022, 'creme', '', 'creme', dur=False); n = round(M['L'] / 1.6); [cadre(M, .2 + i * (M['L'] - .2) / n, .28, (M['L'] - .2) / n - .2, .56, 'or_mat') for i in range(n)]; n = round(M['L'] / 2.4); [cadre(M, .2 + i * (M['L'] - .2) / n, 1.24, (M['L'] - .2) / n - .3, 1.42, 'or_mat') for i in range(n)]
    for u in (3.6, 16.2, 21.6):
        y = -12.5 + u; quad((-18.74, y - .7, .7), (-18.74, y + .7, .7), (-18.74, y + .7, 2.8), (-18.74, y - .7, 2.8), 'vitre', 'verre'); C.dur([[(-18.6, y - .8, .6), (-18.6, y + .8, .6), (-18.6, y + .8, 3)], [(-18.6, y - .8, .6), (-18.6, y + .8, 3), (-18.6, y - .8, 3)]]); C.poutre((-18.72, y, .75), (-18.72, y, 2.75), .06, .06, 'creme', 'menu'); [C.poutre((-18.72, y - .67, z), (-18.72, y + .67, z), .06, .05, 'creme', 'menu') for z in (1.35, 2.05)]
        for s_ in (-1, 1): drape((-18.36, y + s_ * .52), (-18.36, y + s_ * 1.05), .06, 2.85, 3, .05, n=10, m=4, serre=.35)
        C.poutre((-18.38, y - 1.2, 2.86), (-18.38, y + 1.2, 2.86), .06, .06, 'or', 'menu')
    # beams of the ceiling, chandeliers
    for y in (-8.0, -3.4, 1.6, 6.4, 10.0): C.poutre((-18.4, y, 3.02), (-13.2 if y < -1.2 else -9.9, y, 3.02), .24, .16, 'creme', 'menu')
    for x, y, m_ in ((-16.2, -5.6, 'd_lustre_c'), (-14.6, 4.0, 'd_lustre_c'), (-15.4, 9.2, 'd_lustre_c')): C.objet(m_, x, y, 2.30, R.uniform(0, 90), .92, dur=False); fil((x, y, 3.05), (x, y, 2.9), 0, .012, 'or'); C.lampe(x, y, 2.16, (1, .74, .48), 330, .22); [globe(x + math.cos(a) * .27, y + math.sin(a) * .27, 2.72, .022) for a in np.arange(0, 6.2, 1.05)]
    # the wall that hides the start, its great mirror
    M = C.mur((-14.2, -5.1), (-14.2, .3), 2.62, .30, 'rouge'); C.sol(rect(-14.42, -5.17, -13.98, .37), 2.72, 'creme', .10); [bande(M, v, h, l, mt, cote=s_) for s_ in (-1, 1) for v, h, l, mt in ((0, .16, .05, 'marbre_noir'), (.90, .07, .05, 'or_mat'))]
    for s_, y in ((-1, -2.4), (1, -2.4)):
        X = V(0, s_, 0); o = V(-14.2 + s_ * .165, y, 0)
        if s_ > 0: C.plaque(o + Zv * 1.62, X, Zv, rect(-1.35, -.62, 1.35, .72), .02, 'miroir', '', 'miroir', dur=False)
        [C.poutre(o + X * a + Zv * (1.62 + b_) + V(s_ * .02, 0, 0), o + X * c_ + Zv * (1.62 + d) + V(s_ * .02, 0, 0), .11, .06, 'or', 'menu') for a, b_, c_, d in ((-1.42, -.66, 1.42, -.66), (-1.42, .76, 1.42, .76))]; [C.poutre(o + X * a + Zv * .92 + V(s_ * .02, 0, 0), o + X * a + Zv * 2.42 + V(s_ * .02, 0, 0), .11, .06, 'or', 'menu') for a in (-1.38, 1.38)]; applique(-14.2 + s_ * .15, y - s_ * 1.85, 1.9, (s_, 0, 0), 85); applique(-14.2 + s_ * .15, y + s_ * 1.85, 1.9, (s_, 0, 0), 85)
    # ---------- The stairs of honour, the hall above them ----------
    C.dur([[(-13.0, -10.3 + z * 1.6, z), (-11.0, -10.3 + z * 1.6, z), (-11.0, -4.3, z)] for z in (.9, 1.8, 2.7)] + [[(-13.0, -10.3 + z * 1.6, z), (-11.0, -4.3, z), (-13.0, -4.3, z)] for z in (.9, 1.8, 2.7)]); C.escalier(-12.0, -10.4, 0, 3.4, 90, 1.9, .30, 'marbre_uni', use=.003); quad((-12.5, -10.45, .012), (-11.5, -10.45, .012), (-11.5, -10.4, .012), (-12.5, -10.4, .012), 'tapis', 'menu')
    n = 19; h = 3.4 / n
    for i in range(n): y, z = -10.4 + .3 * i, h * (i + 1); C.tri([[(-12.55, y - .012, z - h), (-11.45, y - .012, z - h), (-11.45, y - .012, z + .008)], [(-12.55, y - .012, z - h), (-11.45, y - .012, z + .008), (-12.55, y - .012, z + .008)], [(-12.55, y - .012, z + .008), (-11.45, y - .012, z + .008), (-11.45, y + .3, z + .008)], [(-12.55, y - .012, z + .008), (-11.45, y + .3, z + .008), (-12.55, y + .3, z + .008)]], 'tapis')
    for x in (-13.02, -10.98): C.mur((x, -10.45), (x, -4.75), 4.3, .13, 'creme', haut=[(0, .86), (.1, .86), (5.7, 4.24)]); C.poutre((x, -10.5, .90), (x, -4.7, 4.30), .19, .08, 'marbre_noir', 'gros', dur=True); C.sol(rect(x - .19, -10.85, x + .19, -10.42), 1.25, 'creme', 1.25); C.tour(x, -10.63, 1.25, [(.15, 0), (.15, .025), (.10, .045), (.055, .10), (.030, .16), (.026, .34), (.052, .37), (.052, .40), (.024, .43), (.020, .60), (.045, .66), (.10, .69), (.105, .71), (0, .71)], 'or', 16, 'menu', False); globe(x, -10.63, 2.06, .115, 'ampoule_f')
    C.lampe(-13.02, -10.63, 2.25, warm, 130, .15); C.lampe(-9.0, -11.7, 2.3, warm, 220, .2); C.lampe(-10.6, 8.2, 2.2, warm, 150, .2); C.lampe(-11.4, 3.4, 2.5, warm, 150, .2)
    # the cheeks of the great stair: dark foot, velvet paper and gilt mouldings that climb with the steps
    for x, s_ in ((-13.02 - .067, -1), (-10.98 + .067, 1)):
        N = (s_, 0, 0); h_ = lambda y: .86 + (y + 10.35) * 3.38 / 5.6; barre((x, -10.44, .10), (x, -4.76, .10), N, .20, .02, 'marbre_noir', True); y0 = -10.0
        while y0 < -5.2:
            y1 = min(y0 + 1.02, -4.95); a, b_, c_, d = V(x, y0, .30), V(x, y1, .30), V(x, y1, min(3.05, h_(y1) - .20)), V(x, y0, min(3.05, h_(y0) - .20)); [barre(p, q, N, .045, .022) for p, q in ((a, b_), (b_, c_), (c_, d), (d, a))]; n_ = V(s_ * .006, 0, 0); q = [a + n_, b_ + n_, c_ + n_, d + n_]; q = q if s_ > 0 else q[::-1]; quad(*q, 'rouge', 'menu'); y0 += 1.14
    def verdure(x, y, h=1.25, z=0.):
        """A big plant in a gilt pot."""
        C.tour(x, y, z, [(.17, 0), (.18, .03), (.14, .06), (.20, .22), (.235, .38), (.215, .40), (.18, .36)], 'creme_or', 14, 'menu', False); [C.touffe(x + R.uniform(-.05, .05), y + R.uniform(-.05, .05), z + .34, g, h * R.uniform(.72, 1.05), 3) for g in ('plante', 'plante', 'fougere')]
    for x, y in ((-18.0, 11.4), (-18.0, -11.9), (-10.35, 11.5), (-10.3, 3.7), (-13.55, -11.0), (-14.45, .85)): verdure(x, y)
    # a round settee of velvet in the middle of the foyer: one sits, one hides
    x, y = -14.6, 7.3; C.tour(x, y, 0, [(.86, 0), (.88, .08), (.94, .13), (.96, .36), (.90, .43), (.50, .45), (.45, .80), (.38, .98), (.30, 1.03), (0, 1.03)], 'velours_dur', 22); ruban([(x + math.cos(a) * .885, y + math.sin(a) * .885, .05) for a in np.linspace(0, 2 * pi, 23)], .05, 'or_mat', 4); ruban([(x + math.cos(a) * .33, y + math.sin(a) * .33, 1.03) for a in np.linspace(0, 2 * pi, 17)], .03, 'or_mat', 4); verdure(x, y, 1.0, 1.03)
    U1 = paroi((-13.1, -10.6), (-13.1, -1.2), 3.0, 'rouge', 3.4, ep=.2); U2 = paroi((-13.1, -1.2), (-9.85, -1.2), 3.0, 'rouge', 3.4, ep=.2, rab=.0); U3 = paroi((-10.9, -10.6), (-13.1, -10.6), 3.4, 'rouge', 3.0, ep=.2); U4 = paroi((-10.9, -4.4), (-10.9, -10.6), 3.4, 'rouge', 3.0, ep=.2, rab=.0); U5 = paroi((-9.85, -4.4), (-10.95, -4.4), 3.0, 'rouge', 3.4, ep=.2, rab=.0); C.sol(rect(-13.3, -10.8, -9.4, -1.0), 6.62, 'creme', .22, 'creme')
    for M in (U1, U2, U4):
        for v, h_, l, mt in ((.0, .14, .05, 'marbre_noir'), (2.55, .22, .14, 'creme'), (.92, .07, .05, 'or_mat')): bande(M, v + (.4 if M is U4 else 0), h_, l, mt)
        [cadre(M, .3 + i * 2.1, 1.2 + (.4 if M is U4 else 0), 1.7, 1.2, 'or_mat') for i in range(int((M['L'] - .4) / 2.1))]
    C.objet('d_lustre_c', -12.0, -7.2, 5.0, 20, 1.35, dur=False); fil((-12, -7.2, 6.4), (-12, -7.2, 5.9), 0, .014, 'or'); C.lampe(-12.0, -7.2, 4.85, (1, .74, .48), 430, .25); [globe(-12 + math.cos(a) * .33, -7.2 + math.sin(a) * .33, 5.52, .025) for a in np.arange(0, 6.2, 1.05)]; C.lampe(-11.4, -2.6, 5.3, (1, .74, .48), 150, .2); applique(-13.1 + .0, -2.8, 5.2, (1, 0, 0), 0)
    # ---------- Light of the west half (blue; the east half is made violet below) ----------
    NL = len(C.lampes)
    C.miroir(r)
    # The mirror also doubles the coloured lamps when they are put before it: they are put after, by hand, each side its colour.

    # ==================== THE MIDDLE ====================
    C.sol(unary_union([SALLE.intersection(rect(-20, -20, 20, 3.25)), rect(-2.4, -11.4, 2.4, -10.9)]), 0, 'parquet', .2)
    # marquetry of the ball floor: a compass star and three rings, round the place where the chandelier hung
    matiere('bois_rose', None, 2.2, (1.7, .85, .50), .5, jeu='plus_ville_old_wood_floor_d.webp'); matiere('bois_clair', None, 2.4, (2.0, 2.2, 2.6), .5, jeu=P_ + 'herringbone_parquet_d.webp'); c0 = Point(0, -1.9); an = lambda a, b_: c0.buffer(b_, 32).difference(c0.buffer(a, 32))
    for g, m_, z in ((an(4.10, 4.32), 'bois_rose', .006), (an(3.98, 4.04), 'bois_clair', .006), (an(4.38, 4.44), 'bois_clair', .006)): C.sol(g, z, m_, .006, '', '', dur=False)
    for k in range(16): a = k * pi / 8; e = 3.86 if k % 2 == 0 else 2.95; f = pi / 16; p = [(math.cos(a) * e, math.sin(a) * e - 1.9), (math.cos(a + f) * 1.75, math.sin(a + f) * 1.75 - 1.9), (math.cos(a) * 1.2, math.sin(a) * 1.2 - 1.9), (math.cos(a - f) * 1.75, math.sin(a - f) * 1.75 - 1.9)]; C.sol(Polygon([p[0], p[1], p[2]]), .006, 'bois_rose', .006, '', '', dur=False); C.sol(Polygon([p[0], p[2], p[3]]), .006, 'bois_clair', .006, '', '', dur=False)
    S = paroi((3.6, -11.0), (-3.6, -11.0), HAUT, ouv=[surbaisse(3.6, 3.4, 4.6, .55)])
    for v, h, l, mt in ((0, .16, .05, 'marbre_noir'), (.92, .09, .06, 'or_mat'), (9.02, .20, .22, 'creme'), (9.22, .14, .34, 'or_mat'), (9.36, .24, .44, 'creme')): bande(S, v, h, l, mt)
    C.plaque(S['o'] + S['N'] * (EP / 2 + .012), S['X'], Zv, S['poly'].intersection(rect(0, .16, 7.4, .92)), .022, 'creme', '', 'creme', dur=False); co = [p for p in np.array(surbaisse(3.7, 3.5, 4.66, .56, 0).exterior.coords) if p[1] > .0]; co = sorted(co, key=lambda p: p[0])
    k = [(1.95, .0), (1.95, 4.1)] + [(3.7 + 1.75 * math.sin(a), 4.1 + .56 * math.cos(a)) for a in np.linspace(-pi / 2, pi / 2, 13)] + [(5.45, 4.1), (5.45, 0)]; ruban([S['o'] + S['X'] * u + Zv * v + S['N'] * (EP / 2 + .05) for u, v in k], .10, 'or_mat', 6)
    # its leaves of mirror, shut
    for s_ in (-1, 1):
        x0, x1 = (.02, 1.68) if s_ > 0 else (-1.68, -.02); C.plaque((0, -11.18, 0), (-1, 0, 0), Zv, rect(x0, .02, x1, 4.05), .07, 'creme'); xm = (x0 + x1) / 2
        for z0, z1 in ((.95, 1.95), (2.05, 3.05), (3.15, 3.9)): [C.plaque((0, -11.135, 0), (-1, 0, 0), Zv, rect(xm + k_ * .37 - .33, z0, xm + k_ * .37 + .33, z1), .02, 'miroir', '', 'miroir', dur=False) for k_ in (-1, 1)]; [C.poutre((-(xm + k_ * .74), -11.12, z0), (-(xm + k_ * .74), -11.12, z1), .05, .04, 'or_mat', 'menu') for k_ in (-1, 0, 1)]; C.poutre((-x0, -11.12, z0 - .05), (-x1, -11.12, z0 - .05), .04, .06, 'or_mat', 'menu')
        C.tour(-s_ * .12, -11.06, 1.12, [(.0, 0), (.035, .02), (.035, .06), (0, .08)], 'or', 8, 'menu', False)
    C.plaque((0, -11.16, 4.33), (-1, 0, 0), Zv, Polygon([(-1.72, -.3), (1.72, -.3), (1.72, -.22)] + [(1.72 * math.cos(a), -.22 + .5 * math.sin(a)) for a in np.linspace(0, pi, 12)] + [(-1.72, -.22)]).buffer(0), .06, 'velours_dur', dur=True)
    g = rect(0, 5.95, 7.4, 9.05); us = [1.25, 2.9, 4.5, 6.15]; ar = [arc(u, 1.15, 8.65, 6.35) for u in us]; C.plaque(S['o'] + S['N'] * (EP / 2 + .085), S['X'], Zv, g.difference(unary_union(ar)), .17, 'creme', '', 'creme', dur=False)
    for u in us: o_ = S['o'] + S['X'] * u + S['N'] * (EP / 2 + .06); drape(((o_ + V(.56, 0, 0)).x, o_.y), ((o_ - V(.56, 0, 0)).x, o_.y), 6.36, 8.6, 4, .028, n=12, m=3); ruban([o_ + S['N'] * .11 + S['X'] * math.cos(a) * .62 + Zv * (8.075 + math.sin(a) * .62) for a in np.linspace(0, pi, 11)], .028, 'or_mat', 5)
    # Ceiling, dome of night with stars of gold, the torn rose
    cx, cy, rc = 0, -2.9, 5.6; C.sol(SALLE.buffer(.3).difference(Point(cx, cy).buffer(rc, 24)), 9.85, 'creme', .22, 'creme', 'creme', dur=False); prof = [(rc, 0), (rc - .25, .45), (4.6, .95), (3.2, 1.45), (1.6, 1.75), (1.0, 1.80)]; A_ = np.linspace(0, 2 * pi, 49); Q = [[(cx + math.cos(a) * r_, cy + math.sin(a) * r_, 9.66 + z) for a in A_] for r_, z in prof]
    C.tri([t for i in range(len(prof) - 1) for j in range(48) for t in ([Q[i][j], Q[i + 1][j + 1], Q[i][j + 1]], [Q[i][j], Q[i + 1][j], Q[i + 1][j + 1]])], 'nuit_or')
    for r_, z, e, m_ in ((rc + .05, 9.60, .07, 'or_mat'), (rc + .28, 9.58, .05, 'or_mat')): ruban([(cx + math.cos(a) * r_, cy + math.sin(a) * r_, z) for a in A_], e, m_, 5)
    for i in range(12): a = i * pi / 6; ruban([(cx + math.cos(a) * r_, cy + math.sin(a) * r_, 9.62 + z) for r_, z in prof[:-1]], .035, 'or_mat', 4)
    for _ in range(150):
        r_, a = 1.3 + 4.0 * math.sqrt(R.random()), R.uniform(0, 6.28); z = 9.60 + float(np.interp(r_, [p[0] for p in prof[::-1]], [p[1] for p in prof[::-1]])); e = R.uniform(.03, .085); p = V(cx + math.cos(a) * r_, cy + math.sin(a) * r_, z); u, w = V(math.cos(a), math.sin(a), -.25).normalized(), V(-math.sin(a), math.cos(a), 0); T = []
        for q_ in range(4): d0, d1 = [(u, w), (w, -u), (-u, -w), (-w, u)][q_]; T += [[p, p + (d0 + d1).normalized() * e * .3, p + d0 * e], [p, p + d1 * e, p + (d0 + d1).normalized() * e * .3]]
        C.tri(T + [t[::-1] for t in T], 'or', c='menu')
    C.sol(tache(cx, cy, 1.05, R, .35, 26).difference(tache(cx + .05, cy, .55, R, .6, 22)), 11.42, 'creme', .10, 'creme', 'bois', dur=False, casse=.04); C.sol(Point(cx, cy).buffer(1.2, 8), 12.1, 'bois', .1, dur=False, c='menu'); fil((cx + .1, cy, 12.0), (cx + .22, cy - .1, 10.1), 0, .028, 'fer'); ruban([(cx + .22, cy - .1, 10.1), (cx + .30, cy - .05, 9.8), (cx + .18, cy + .1, 9.62)], .02, 'fer', 5)
    decor(C, locals())

    # ---------- Light, air, places ----------
    C.ciel((.05, .07, .14), (.05, .06, .10), .05)
    C.air(image='gris', dens=.016, brume=[.055, .065, .125], chaud=[.05, .03, .02], base=0, fonte=.02, rase=1, rais=0, lum=.8, teinte=[.55, .60, .95], sous=[.05, .05, .07], mouille=0, plancher=[.10, .10, .16], film=dict(expo=1.9, sat=1.03, chaud=[1.05, 1, .91], froid=[-.006, 0, .018], ct=.18, pied=.26))
    C.limites([(-18.5, -12.5), (18.5, -12.5), (18.5, 12), (-18.5, 12)]); C.departs([-16.4, -2.5, 0, 0], [16.4, -2.5, 0, 180], [0, -4.7, 0]); C.priorite += [rect(-9.4, 3.3, 9.4, 11.8), rect(-13.1, -10.6, -10.9, -4.3), rect(10.9, -10.6, 13.1, -4.3)]
    C.camera('lustre', (-6.6, -6.4, 1.5), (1, -1.2, 1.7), 68); C.camera('balcon', (-8.2, -3.0, 4.9), (3, 4, 1.2), 70); C.camera('scene', (.55, 9.7, 3.95), (-.6, -4, 1.5), 72)

def decor(C, L):
    R = C.R; barre, rose = L['barre'], L['rose']; quad, fil, ruban, boite, ligne, bande, cadre, drape, oct_, guirlande_or, globe, applique, projecteur, sieges, paroi, warm, BLEU, VIOLET, AMBRE, HAUT, EP, W1 = [L[k] for k in 'quad fil ruban boite ligne bande cadre drape oct_ guirlande_or globe applique projecteur sieges paroi warm BLEU VIOLET AMBRE HAUT EP W1'.split()]; Zv = V(0, 0, 1)
    # ==================== THE STAGE HOUSE ====================
    AV = surbaisse(9.4, 10.6, 7.0, 1.1, 0); P = C.mur((-9.4, 3.56), (9.4, 3.56), HAUT - 1.0, .5, 'creme', 1.0, ouv=[AV, porte(9.4 - 6.35, 1.62, 2.15), porte(9.4 + 6.35, 1.62, 2.15)], dos='brique_s')
    o = P['o'] + P['N'] * .25; co = [(4.1 - .0, .0)]; pt = [(4.1, 0), (4.1, 5.9)]; g = np.array(AV.exterior.coords); g = g[(g[:, 1] > 5.85)]; g = g[np.argsort(g[:, 0])]; pt = [(4.1, .02)] + [tuple(p) for p in g] + [(14.7, .02)]; F = lambda u, v, n=0.: o + P['X'] * u + Zv * v + P['N'] * n
    ruban([F(u, v, .05) for u, v in pt], .10, 'or_mat', 7); ruban([F(9.4 + (u - 9.4) * 1.045, v + (.16 if v > 5 else 0), .03) for u, v in pt], .045, 'or', 5); ruban([F(9.4 + (u - 9.4) * 1.085, v + (.32 if v > 5 else 0), .02) for u, v in pt], .03, 'or_mat', 4)
    for s_ in (-1, 1):
        u0 = 9.4 + s_ * 6.35; ruban([F(u0 - .86, .02, .03), F(u0 - .86, 2.2, .03), F(u0 + .86, 2.2, .03), F(u0 + .86, .02, .03)], .05, 'or_mat', 5); C.plaque(F(u0, 2.55, .02), P['X'], Zv, Polygon([(-.8, -.2), (.8, -.2), (.8, 0)] + [(.8 * math.cos(a), .34 * math.sin(a)) for a in np.linspace(0, pi, 11)] + [(-.8, 0)]).buffer(0), .06, 'creme_or', dur=False); C.tour(*F(u0, 2.52, .10), [(0, -.14), (.10, -.08), (.13, .02), (.10, .12), (0, .17)], 'or', 10, 'menu', False)
        for v0, h in ((3.05, 2.1), (5.35, 1.5)): cadre(P, u0 - .78, v0, 1.56, h, 'or_mat', e=.05, ep=.04); C.plaque(F(u0, v0 + h / 2, .008), P['X'], Zv, rect(-.70, -h / 2 + .08, .70, h / 2 - .08), .014, 'rouge', '', 'rouge', dur=False)
        guirlande_or(F(u0 - .6, 4.95, .02), F(u0 + .6, 4.95, .02), .32, (0, -1, 0), .03); ruban([F(u0, 4.7, .05), F(u0, 3.4, .05)], .02, 'or', 4); [oct_(F(u0 + R.uniform(-.10, .10), 3.4 + i * .13, .06), .055, .06, 'or') for i in range(9)]
        for du in (-1.05, 1.05): C.poutre(F(u0 + du, .02, .06), F(u0 + du, 7.75, .06), .22, .10, 'creme', 'menu'); C.poutre(F(u0 + du, 7.75, .08), F(u0 + du, 7.98, .08), .34, .18, 'or_mat', 'menu'); C.poutre(F(u0 + du, .02, .07), F(u0 + du, .24, .07), .30, .15, 'or_mat', 'menu')
    for v, h, l, mt in ((8.02, .20, .22, 'creme'), (8.22, .14, .34, 'or_mat'), (8.36, .24, .44, 'creme')): bande(P, v, h, l, mt)
    # the shield of the house over the arch: a mask and its laurels
    c0 = F(9.4, 7.42, .10); C.plaque(c0, P['X'], Zv, Point(0, 0).buffer(.62, 10), .10, 'or', dur=False); C.plaque(c0 + P['N'] * .07, P['X'], Zv, Point(0, 0).buffer(.50, 10), .06, 'rouge', dur=False); C.plaque(c0 + P['N'] * .12, P['X'], Zv, Polygon([(-.26, .24), (0, .30), (.26, .24), (.27, 0), (.14, -.26), (0, -.34), (-.14, -.26), (-.27, 0)]).difference(unary_union([affinity.scale(Point(-.12, .08).buffer(.07, 5), 1, .6), affinity.scale(Point(.12, .08).buffer(.07, 5), 1, .6), affinity.scale(Point(0, -.14).buffer(.12, 6), 1, .4)])), .05, 'or', dur=False)
    for s_ in (-1, 1):
        for i in range(11): a = rad(-70 + i * 14); p = c0 + P['X'] * s_ * math.cos(a) * .80 + Zv * math.sin(a) * .74 + P['N'] * .04; oct_(p, .10, .10, 'or')
    # brick behind the plaster, all round the stage
    C.plaque(W1['o'] + W1['N'] * (EP / 2 + .012), W1['X'], Zv, W1['poly'].intersection(rect(8.1, 0, 17, 13)), .022, 'brique_s', '', 'brique_s', dur=False); E_ = dict(W1); m = C.repere(); C.plaque(V(9.4 - .012 + .0, 0, 0) + V(0, 0, 0), (0, -1, 0), Zv, affinity.scale(affinity.translate(W1['poly'].intersection(rect(8.1, 0, 17, 13)), W1['o'].y, -1.5), -1, 1, origin=(0, 0)), .022, 'brique_s', '', 'brique_s', dur=False)
    B = paroi((-9.4, 11.8), (9.4, 11.8), HAUT + 1.5, 'brique_s', -1.5); C.sol(rect(-9.7, 3.3, 9.7, 12.2), 11.4, 'noir', .3, 'fer', dur=False)
    for i in range(11): x = -8.4 + i * 1.68; C.poutre((x, 3.9, 9.6), (x, 11.8, 9.6), .10, .18, 'fer', 'menu')
    for y in (5.2, 7.0, 8.8, 10.6): C.tuyau([(-8.8, y, 8.6), (8.8, y, 8.6)], .03, 'fer', 6, 'menu'); [fil((x, y, 8.62), (x, y, 9.6), 0, .010, 'toile') for x in (-7.4, -3.7, 0, 3.7, 7.4)]
    # the red curtain, drawn to both sides, its swags and its fringe
    for s_ in (-1, 1):
        a, b = (s_ * 5.42, 4.12), (s_ * 4.05, 4.12); drape(a, b, 1.03, 8.15, 6, .17, n=30, m=6); C.dur([[(a[0], 4.12, 1), (b[0], 4.12, 1), (b[0], 4.12, 4)], [(a[0], 4.12, 1), (b[0], 4.12, 4), (a[0], 4.12, 4)]]); ruban([V(s_ * (5.42 - i * .137), 4.12, 1.09) for i in range(11)], .035, 'or_mat', 4); ruban([V(s_ * (5.46 - i * .15), 3.90 - .06 * math.sin(i / 10 * pi), 3.6 - .25 * math.sin(i / 10 * pi)) for i in range(11)], .035, 'or', 5); C.tour(s_ * 4.75, 3.84, 2.95, [(.0, 0), (.07, .02), (.05, .30), (.08, .36), (.02, .46)], 'or', 8, 'menu', False)
    for i in range(5):
        x0 = -5.3 + i * 2.12; x1 = x0 + 2.12; n = 14; mm = 5; T = []; Pp = [[V(x0 + 2.12 * u / n, 3.96 - .10 * math.sin(j / mm * pi) - .05 * math.sin(j * 2.4 + i), 8.1 - (j / mm) * (.55 + .85 * math.sin(u / n * pi)) - .10 * abs(math.cos(j / mm * pi * 2.5)) * math.sin(u / n * pi)) for u in range(n + 1)] for j in range(mm + 1)]
        C.tri([t for j in range(mm) for u in range(n) for t in ([Pp[j][u], Pp[j + 1][u], Pp[j + 1][u + 1]], [Pp[j][u], Pp[j + 1][u + 1], Pp[j][u + 1]])], 'velours', c='menu'); ruban([p + V(0, -.02, -.02) for p in Pp[mm]], .035, 'or', 5); C.tour(x0, 3.88, 6.95, [(.0, 0), (.08, .03), (.05, .34), (.09, .42), (.03, .55)], 'or', 8, 'menu', False)
    # flats: a garden at night, painted; their wooden backs
    def chassis(x, y, u0, u1, l=3.0, h=4.0):
        a_, b_ = 5, 6; g = lambda i, j, dy: V(x - l / 2 + l * i / a_, y + dy, 1.02 + h * j / b_); w = lambda i, j: (u0 + (u1 - u0) * i / a_, .5 + .495 * j / b_); T, U = [], []
        for i in range(a_):
            for j in range(b_): T += [[g(i, j, 0), g(i + 1, j, 0), g(i + 1, j + 1, 0)], [g(i, j, 0), g(i + 1, j + 1, 0), g(i, j + 1, 0)]]; U += [[w(i, j), w(i + 1, j), w(i + 1, j + 1)], [w(i, j), w(i + 1, j + 1), w(i, j + 1)]]
        C.tri(T, 'peinture', U, 'menu', dur=True); C.tri([[p + V(0, .018, 0) for p in t[::-1]] for t in T], 'toile', c='menu')
        n = 4
        for a, b in (((x - l / 2, 1.02), (x - l / 2, 1.02 + h)), ((x + l / 2, 1.02), (x + l / 2, 1.02 + h)), ((x, 1.02), (x, 1.02 + h)), ((x - l / 2, 1.06), (x + l / 2, 1.06)), ((x - l / 2, 1 + h), (x + l / 2, 1 + h)), ((x - l / 2, 1.02 + h / 2), (x + l / 2, 1.02 + h / 2)), ((x - l / 2, 1.1), (x, 1.02 + h / 2)), ((x + l / 2, 1.1), (x, 1.02 + h / 2))): C.poutre((a[0], y + .045, a[1]), (b[0], y + .045, b[1]), .07, .05, 'bois', 'menu')
        for s_ in (-1, 1): C.poutre((x + s_ * l * .3, y + .06, 3.6), (x + s_ * l * .3, y + 1.15, 1.03), .05, .05, 'bois', 'menu'); boite(x + s_ * l * .3 - .14, y + .95, 1.0, x + s_ * l * .3 + .14, y + 1.25, 1.16, 'fer', 'menu', False)
    chassis(-4.75, 5.35, .0, .36); chassis(4.75, 5.35, .64, 1.); chassis(-3.75, 8.3, .30, .60); chassis(3.75, 8.3, .42, .74)
    # the staircase of an old opera, painted like marble, and the paper moon
    for s_ in (-1, 1): C.escalier(s_ * 2.25, 9.45, 1.0, 2.2, 0 if s_ < 0 else 180, 1.5, .26, 'creme', use=.002)
    boite(-.45, 8.7, 1.0, .45, 10.2, 2.2, 'creme'); C.sol(rect(-.52, 8.64, .52, 10.26), 2.24, 'creme_or', .06); [C.poutre((x, 8.68, 1.25 + .0 * i), (x, 8.68, 2.05), .03, .03, 'or_mat', 'menu') for i, x in enumerate((-.32, 0, .32))]
    C.plaque((1.9, 10.9, 6.0), (1, 0, 0), (0, 0, 1), Point(0, 0).buffer(.95, 16).difference(Point(-.42, .18).buffer(.86, 16)), .05, 'creme_or', dur=False); fil((2.3, 10.9, 6.7), (2.3, 10.9, 9.6), 0, .008, 'toile'); [C.plaque((x, 10.95, z), (1, 0, 0), (0, 0, 1), Polygon([(math.cos(a) * (e if k % 2 else e * .42), math.sin(a) * (e if k % 2 else e * .42)) for k, a in enumerate(np.arange(10) * pi / 5 + pi / 10 - pi / 5)]), .03, 'or', c='menu', dur=False) or fil((x, 10.95, z + e), (x, 10.95, 9.6), 0, .005, 'toile') for x, z, e in ((-2.6, 6.6, .22), (-1.2, 5.4, .16), (.2, 7.0, .18), (3.9, 5.6, .15), (-4.4, 5.9, .17))]
    # property trunks, a rack of costumes, ropes and counterweights, a ladder
    for s_ in (-1, 1):
        x, y = s_ * 2.05, 6.35; boite(x - .55, y - .40, 1.0, x + .55, y + .40, 1.62, 'bois'); boite(x - .47, y - .33, 1.62, x + .47, y + .33, 2.0, 'cuir'); [C.poutre((x + e * .475, y - .34, z), (x + e * .475, y + .34, z), .045, .045, 'or_mat', 'menu') for e in (-1, 1) for z in (1.65, 1.98)]; [barre((x - .47, y + k * .33, z), (x + .47, y + k * .33, z), (0, k, 0), .05, .012) for k in (-1, 1) for z in (1.66, 1.88)]; barre((x - .47, y, 2.0), (x + .47, y, 2.0), (0, 0, 1), .06, .012, 'bois'); C.tour(x, y - .345, 1.86, [(.0, -.03), (.03, -.02), (.03, .02), (.0, .03)], 'or', 8, 'menu', False); [C.poutre((x + e * .555, y - .41, z), (x + e * .555, y + .41, z), .05, .05, 'or_mat', 'menu') for e in (-1, 1) for z in (1.04, 1.58)]; [C.poutre((x + e, y - .42, 1.0), (x + e, y - .42, 1.62), .07, .02, 'marbre_noir', 'menu') for e in (-.3, .3)]; [C.poutre((x + e, y - .37, 1.62), (x + e, y - .37, 2.02), .05, .02, 'or_mat', 'menu') for e in (-.42, .42)]
        x = s_ * 8.95
        for i in range(8): fil((x, 9.6 + i * .24, 1.1), (x, 9.6 + i * .24, 9.6), 0, .013, 'toile')
        C.poutre((x, 9.5, 2.1), (x, 11.5, 2.1), .08, .10, 'bois', 'menu'); [boite(x - .14, 9.55 + i * .5, 1.0, x + .14, 9.85 + i * .5, 1.0 + .13 * k, 'fer', 'menu', False) for i, k in enumerate((5, 3, 6, 4))]; C.dur([[(x - s_ * .2, 9.5, 1), (x - s_ * .2, 11.8, 1), (x - s_ * .2, 11.8, 2.6)], [(x - s_ * .2, 9.5, 1), (x - s_ * .2, 11.8, 2.6), (x - s_ * .2, 9.5, 2.6)]])
        # costumes on their rail
        a, b = V(s_ * 8.5, 4.5, 0), V(s_ * 7.3, 4.5, 0); C.tuyau([(s_ * 8.6, 4.5, 2.75), (s_ * 7.2, 4.5, 2.75)], .018, 'fer', 6, 'menu'); [C.poutre((x_, 4.5, 1.0), (x_, 4.5, 2.75), .04, .04, 'fer', 'menu') for x_ in (s_ * 8.6, s_ * 7.2)]
        for i in range(8): x_ = s_ * (7.35 + i * .15); drape((x_, 4.28), (x_ + .02, 4.72), 1.35 + R.uniform(0, .25), 2.66, 2, .03, R.choice(('velours', 'drap', 'conf1', 'conf3', 'conf4', 'velours')), n=6, m=2)
    e0 = V(6.7, 11.62, 1.0); [C.poutre(e0 + V(k, -.5, 0), e0 + V(k, 0, 5.2), .05, .08, 'bois', 'menu') for k in (-.24, .24)]; [C.poutre(e0 + V(-.24, -.5 + .5 * i / 17, 5.2 * i / 17), e0 + V(.24, -.5 + .5 * i / 17, 5.2 * i / 17), .035, .035, 'bois', 'menu') for i in range(1, 17)]
    for x, l in ((-6.4, 1.3), (3.2, 1.2)): [C.poutre((x + i * .11, 11.70, 1.12), (x + i * .11, 11.70, 1.86), .075, .11, 'creme', 'menu') for i in range(int(l / .11))]
    C.objet('d_tableau_noir', -8.4, 10.9, 1.0, 120, dur=False) if False else None; C.objet('d_chaise_a', -7.6, 11.0, 1.0, 200); C.objet('d_chaise_a', 7.9, 7.3, 1.0, 80); C.objet('d_gueridon', -8.6, 7.6, 1.0, 0); C.objet('valises', 5.0, 10.9, 1.0, 20)
    # footlights under their shades
    for i in range(10):
        x = -4.5 + i * 1.0; C.tour(x, 3.42, 1.0, [(.035, 0), (.035, .04), (.0, .05)], 'fer', 6, 'menu', False); globe(x, 3.44, 1.10, .038, 'ampoule'); T = [[V(x + math.cos(a) * .11, 3.40 + math.sin(a) * .10, 1.0) for a in np.linspace(pi, 2 * pi, 7)], [V(x + math.cos(a) * .09, 3.40 + math.sin(a) * .08, 1.20) for a in np.linspace(pi, 2 * pi, 7)]]; C.tri([t for j in range(6) for t in ([T[0][j], T[0][j + 1], T[1][j + 1]], [T[0][j], T[1][j + 1], T[1][j]], [T[0][j + 1], T[0][j], T[1][j + 1]], [T[1][j + 1], T[0][j], T[1][j]])], 'or_mat', c='menu')
    for x in (-3.6, -1.2, 1.2, 3.6): C.lampe(x, 3.62, 1.16, warm, 46, .12)
    # the rail of the orchestra
    for x0, x1 in ((-5.0, -3.9), (-2.1, 2.1), (3.9, 5.0)): C.mur((x0, 2.55), (x1, 2.55), .84, .10, 'bois'); C.poutre((x0 - .03, 2.55, .89), (x1 + .03, 2.55, .89), .20, .08, 'velours_dur', 'menu', dur=True); [C.poutre((x, 2.49, .10), (x, 2.49, .80), .06, .04, 'or_mat', 'menu') for x in np.arange(x0 + .05, x1, .52)]; C.poutre((x0, 2.48, .08), (x1, 2.48, .08), .05, .12, 'or_mat', 'menu')

    # ==================== THE CHANDELIER THAT FELL ====================
    cx, cy = 0., -1.9; C.tour(cx, cy, 0, [(1.02, 0), (1.05, .10), (1.12, .16), (1.14, .40), (1.06, .47), (.60, .50), (.54, .96), (.44, 1.20), (.36, 1.27), (.16, 1.32), (0, 1.32)], 'velours_dur', 28); ruban([(cx + math.cos(a) * 1.05, cy + math.sin(a) * 1.05, .06) for a in np.linspace(0, 2 * pi, 29)], .055, 'or_mat', 5); ruban([(cx + math.cos(a) * .40, cy + math.sin(a) * .40, 1.25) for a in np.linspace(0, 2 * pi, 21)], .035, 'or_mat', 5)
    Mt = Matrix.Rotation(rad(13), 3, 'X') @ Matrix.Rotation(rad(-9), 3, 'Y'); TF = lambda x, y, z: V(cx, cy, .04) + Mt @ V(x, y, z)
    def ronde(r, z, e, mat, n=36, b=0.): ruban([TF(math.cos(a) * r * (1 + b * math.sin(a * 3)), math.sin(a) * r, z + b * .5 * math.sin(a * 2 + 1)) for a in np.linspace(0, 2 * pi, n + 1)], e, mat, 6)
    ronde(1.45, .62, .050, 'or', 40, .03); ronde(1.38, .74, .022, 'or_mat', 40, .03); ronde(.82, 1.42, .036, 'or', 28, .02); ronde(.40, 2.02, .030, 'or', 18)
    pr = [(.05, 1.30), (.16, 1.34), (.20, 1.44), (.10, 1.54), (.07, 1.66), (.14, 1.76), (.17, 1.86), (.08, 1.98), (.05, 2.10), (.09, 2.18), (.05, 2.26), (.0, 2.30)]; n = 12; Q = [[TF(math.cos(2 * pi * j / n) * r_, math.sin(2 * pi * j / n) * r_, z) for j in range(n)] for r_, z in pr]; C.tri([t for i in range(len(pr) - 1) for j in range(n) for t in ([Q[i][j], Q[i][(j + 1) % n], Q[i + 1][(j + 1) % n]], [Q[i][j], Q[i + 1][(j + 1) % n], Q[i + 1][j]])], 'or', c='menu')
    for i in range(20):
        a = 2 * pi * i / 20; u, v = math.cos(a), math.sin(a); tord = R.uniform(-.10, .10) if i % 4 == 1 else 0; ruban([TF(u * r_, v * r_, z + tord * k) for k, (r_, z) in enumerate(((.12, 1.50), (.42, 1.30), (.80, .96), (1.16, .66), (1.45, .62)))], .020, 'or', 5)
        p = TF(u * 1.52, v * 1.52, .66 + tord); q = TF(u * 1.52, v * 1.52, .86 + tord); C.tour(p.x, p.y, p.z, [(.015, -.05), (.055, 0), (.06, .025), (.02, .03)], 'or', 7, 'menu', False); C.poutre(p, q, .030, .030, 'creme', 'menu'); globe(*(q + Zv * .035), .030, 'ampoule' if i % 2 == 0 or i % 5 == 0 else 'cristal')
        for j in range(3): oct_(TF(u * 1.45, v * 1.45, .54 - j * .10) if TF(u * 1.45, v * 1.45, .54 - j * .10).z > .05 else TF(u * 1.45, v * 1.45, .60), .026, .055)
    for i in range(10): a = 2 * pi * (i + .5) / 10; p, q = TF(math.cos(a) * .88, math.sin(a) * .88, 1.44), TF(math.cos(a) * .88, math.sin(a) * .88, 1.62); C.poutre(p, q, .028, .028, 'creme', 'menu'); globe(*(q + Zv * .035), .030, 'ampoule' if i % 2 else 'cristal')
    for i in range(26):          # strings of crystal between the crown, the small ring and the great one
        a = 2 * pi * i / 26; b_ = a + .10
        for (r0, z0), (r1, z1), n, s_ in (((.40, 2.02), (.82, 1.42), 5, .10), ((.82, 1.42), (1.42, .66), 8, .16)):
            for j in range(n): t = (j + .5) / n; r_ = r0 + (r1 - r0) * t; z = z0 + (z1 - z0) * t - s_ * 4 * t * (1 - t); oct_(TF(math.cos(a + (b_ - a) * t) * r_, math.sin(a + (b_ - a) * t) * r_, z), .024, .042)
    ruban([TF(0, 0, 2.30), TF(.05, .02, 2.42), V(cx + .3, cy + .2, 2.28), V(cx + .75, cy + .5, 1.55), V(cx + 1.3, cy + .9, .75), V(cx + 1.75, cy + 1.2, .05)] + [V(cx + 2.1 + math.cos(a) * (.42 - a * .010), cy + 1.35 + math.sin(a) * (.36 - a * .008), .035 + a * .004) for a in np.linspace(0, 19, 46)], .022, 'fer', 6)
    for _ in range(120): a, r_ = R.uniform(0, 6.28), 1.25 + 1.9 * R.random() ** 1.3; oct_((cx + math.cos(a) * r_, cy + math.sin(a) * r_, .035), R.uniform(.016, .036), .03)
    for i in range(7): a, r_ = R.uniform(0, 6.28), R.uniform(1.3, 2.4); C.eclats(Point(cx + math.cos(a) * r_, cy + math.sin(a) * r_).buffer(.4), 7, ('creme', 'or_mat'), .0, (.02, .10))
    C.dur([t for i in range(12) for a, b in [(2 * pi * i / 12, 2 * pi * (i + 1) / 12)] for p, q in [(V(cx + math.cos(a) * 1.42, cy + math.sin(a) * 1.42, 0), V(cx + math.cos(b) * 1.42, cy + math.sin(b) * 1.42, 0))] for t in ([p, q, q + Zv * 1.9], [p, q + Zv * 1.9, p + Zv * 1.9], [p + Zv * 1.9, q + Zv * 1.9, V(cx, cy, 1.9)])])
    C.lampe(cx, cy, 2.45, (1, .64, .32), 900, .3); C.lampe(cx - 1.85, cy - .3, 1.0, (1, .62, .30), 170, .2); C.lampe(cx + 1.85, cy + .3, 1.0, (1, .62, .30), 170, .2)
    # what the feast left on the floor
    for i in range(420):
        x, y = R.uniform(-8.6, 8.6), R.uniform(-10.4, 2.2)
        if L['SALLE'].buffer(-.3).contains(Point(x, y)) and abs(x) + abs(y + 1.9) > 1.7: a = R.uniform(0, 6.28); e = R.uniform(.018, .034); u, v = V(math.cos(a), math.sin(a), 0) * e, V(-math.sin(a), math.cos(a), R.uniform(-.3, .3)) * e; p = V(x, y, .012); C.tri([[p - u - v, p + u - v, p + u + v], [p - u - v, p + u + v, p - u + v]], f'conf{R.randrange(5)}', c='menu')
    for i in range(16):
        x, y = R.uniform(-7.5, 7.5), R.uniform(-9.5, 1.8); a = R.uniform(0, 6.28); k = R.uniform(.10, .22); P0 = [V(x + math.cos(a) * j * .10 + math.sin(j * .9) * k, y + math.sin(a) * j * .10 + math.cos(j * .9) * k, .012 + .02 * abs(math.sin(j * .9))) for j in range(16)]; C.tri([t for p, q in zip(P0, P0[1:]) for w in [V(0, 0, 1).cross(q - p).normalized() * .012 + V(0, 0, .012)] for t in ([p - w, q - w, q + w], [p - w, q + w, p + w])], f'conf{R.randrange(5)}', c='menu')
    for x, y, a in ((-1.6, 1.0, .4), (4.9, -3.6, 2.), (-5.6, -6.2, 1.1), (2.4, -8.8, 3.)): C.tour(x, y, .035, [(.035, 0), (.004, .01), (.004, .09), (.03, .12), (.036, .17), (.034, .19)], 'cristal', 8, 'menu', False, penche=(82, a * 40))
    # high tables under white cloth, along the walls; balloons that nobody holds any more
    def ballon(p, r_, mat, corde=0.):
        p = V(p); a, b = R.uniform(-9, 9), R.uniform(-9, 9); C.tour(p.x, p.y, p.z, [(0, -.02), (r_ * .10, -.02), (r_ * .06, .01), (r_ * .55, r_ * .42), (r_ * .92, r_ * .95), (r_, r_ * 1.35), (r_ * .88, r_ * 1.85), (r_ * .52, r_ * 2.22), (0, r_ * 2.36)], mat, 10, 'menu', False, penche=(a, b))
        if corde: ruban([p + V(math.sin(i * 1.3) * .02 * i, math.cos(i * 1.1) * .02 * i, -.02 - corde * i / 5) for i in range(6)], .0035, 'blanc', 3)
    BC = ('ballon', 'ballon', 'ballon_or', 'ballon_or', 'ballon_nuit')
    for x, y in ((-8.72, -2.75), (8.72, -2.75), (-2.55, -10.42), (2.55, -10.42)):
        C.tour(x, y, 0, [(.40, .01), (.33, .30), (.25, .80), (.27, .98), (.37, 1.05), (.38, 1.09), (0, 1.10)], 'drap', 14, 'menu', False); ruban([(x + math.cos(a) * .262, y + math.sin(a) * .262, .86) for a in np.linspace(0, 2 * pi, 13)], .018, 'or_mat', 4); C.dur([t for i in range(8) for a, b in [(pi * i / 4, pi * (i + 1) / 4)] for p, q in [(V(x + math.cos(a) * .32, y + math.sin(a) * .32, 0), V(x + math.cos(b) * .32, y + math.sin(b) * .32, 0))] for t in ([p, q, q + Zv * 1.1], [p, q + Zv * 1.1, p + Zv * 1.1], [p + Zv * 1.1, q + Zv * 1.1, V(x, y, 1.1)])])
        for i in range(4): a = R.uniform(0, 6.28); C.tour(x + math.cos(a) * .22, y + math.sin(a) * .22, 1.10, [(.03, 0), (.004, .008), (.004, .10), (.026, .13), (.030, .20)], 'cristal', 7, 'menu', False)
        C.tour(x + .04, y - .05, 1.10, [(.042, 0), (.044, .18), (.016, .25), (.016, .31), (0, .315)], 'vert', 8, 'menu', False)
        [ballon((x + R.uniform(-.28, .28), y + R.uniform(-.2, .2), 1.95 + .26 * i + R.uniform(-.05, .05)), R.uniform(.13, .165), BC[(i * 2 + int(x > 0)) % 5], .8 + .26 * i) for i in range(4)] if abs(x) > 5 else None
    for x, y in ((-8.6, -4.6), (-6.6, -7.9), (-4.9, -9.2), (8.5, -4.9), (6.9, -7.4), (1.5, -10.3), (-8.9, 2.4), (8.8, 2.2), (-.9, -10.5), (3.1, 1.7), (-2.4, 1.9), (5.4, -6.1)): ballon((x, y, .03), R.uniform(.13, .17), R.choice(BC))
    for i in range(16): a, r_ = R.uniform(0, 6.28), R.uniform(5.9, 7.6); x, y = math.cos(a) * r_, -2.6 + math.sin(a) * r_ * .95; (ballon((x, y, 9.24), .155, BC[i % 5], R.uniform(.5, 1.1)) if L['SALLE'].buffer(-.7).contains(Point(x, y)) else None)
    # streamers thrown from the boxes
    for x, y, z in ((-7.0, 1.7, 4.4), (-6.9, -3.6, 4.4), (7.0, .9, 4.4), (6.2, -5.7, 4.4), (-3.0, -8.6, 4.4), (4.2, -8.0, 4.4), (7.0, 2.2, 4.4), (-5.2, -6.6, 4.4)):
        d = V(-x, -1.9 - y, 0).normalized() * .12; m_ = f'conf{R.randrange(5)}'; k = R.uniform(1.2, 2.8); P0 = [V(x, y, z) + d + V(math.sin(j * .7 + x) * .05, math.cos(j * .7) * .05, -j * k / 14) for j in range(15)]; C.tri([t for p, q in zip(P0, P0[1:]) for w in [V(d.y, -d.x, 0).normalized() * .014] for t in ([p - w, q - w, q + w], [p - w, q + w, p + w])], m_, c='menu')

    # ==================== THE FOYERS, EACH ITS OWN ====================
    def table(x, y, l, p, h=.92, nappe='drap'): boite(x - l / 2, y - p / 2, h - .05, x + l / 2, y + p / 2, h, nappe if False else 'creme'); [drape(a, b, .04, h - .02, max(3, int(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5 / .28)), .035, nappe, m=3) for a, b in (((x - l / 2, y - p / 2), (x + l / 2, y - p / 2)), ((x + l / 2, y - p / 2), (x + l / 2, y + p / 2)), ((x + l / 2, y + p / 2), (x - l / 2, y + p / 2)), ((x - l / 2, y + p / 2), (x - l / 2, y - p / 2)))]; C.dur([[(x + sx * l / 2, y + sy * p / 2, z) for sx, sy, z in t] for t in (((-1, -1, 0), (1, -1, 0), (1, -1, h)), ((-1, -1, 0), (1, -1, h), (-1, -1, h)), ((1, -1, 0), (1, 1, 0), (1, 1, h)), ((1, -1, 0), (1, 1, h), (1, -1, h)), ((1, 1, 0), (-1, 1, 0), (-1, 1, h)), ((1, 1, 0), (-1, 1, h), (1, 1, h)), ((-1, 1, 0), (-1, -1, 0), (-1, -1, h)), ((-1, 1, 0), (-1, -1, h), (-1, 1, h)))])
    def verres(x, y, l, p, z, n):
        for _ in range(n): C.tour(x + R.uniform(-l, l) / 2, y + R.uniform(-p, p) / 2, z, [(.035, 0), (.004, .008), (.004, .09), (.03, .12), (.036, .19)], 'cristal', 7, 'menu', False)
    def bouteilles(x, y, l, p, z, n):
        for _ in range(n): C.tour(x + R.uniform(-l, l) / 2, y + R.uniform(-p, p) / 2, z, [(.042, 0), (.044, .18), (.016, .25), (.016, .31), (0, .315)], 'vert', 8, 'menu', False)
    def affiche(x, y, z, k, N, h=1.5):
        N = V(N); X = Zv.cross(N); l = h / 2; o = V(x, y, z) + N * .03; p = [o + X * a * l / 2 + Zv * b * h / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; u0, u1 = k / 4 + .004, k / 4 + .246; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'peinture', [[(u0, .004), (u1, .004), (u1, .496)], [(u0, .004), (u1, .496), (u0, .496)]], 'menu'); [C.poutre(p[i], p[(i + 1) % 4], .05, .05, 'or_mat', 'menu') for i in range(4)]
    def tableau(x, y, z, N, l=2.7, u0=.02, u1=.98):
        N = V(N); X = Zv.cross(N); h = l / 2; o = V(x, y, z) + N * .02; p = [o + X * a * l / 2 + Zv * b * h / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'peinture', [[(u0, .505), (u1, .505), (u1, .995)], [(u0, .505), (u1, .995), (u0, .995)]], 'menu')
    for s_ in (-1, 1): tableau(s_ * (14.2 + .172), -2.4, 1.67, (s_, 0, 0), 2.66)
    # west: the ticket desk, coats, posters
    boite(-12.6, 1.05, 0, -10.9, 1.75, .98, 'bois'); C.sol(rect(-12.7, .95, -10.8, 1.85), 1.04, 'marbre_noir', .06); [C.poutre((x, 1.02, .1), (x, 1.02, .92), .05, .03, 'or_mat', 'menu') for x in np.arange(-12.5, -10.9, .4)]; C.objet('d_lampe_bureau', -12.3, 1.45, 1.04, 200, .7, dur=False); C.lampe(-12.2, 1.35, 1.75, warm, 90, .1)
    def vestiaire(x, y0, y1, sg):
        C.tuyau([(x, y0, 1.85), (x, y1, 1.85)], .02, 'or_mat', 6, 'menu'); [C.poutre((x, y, 0), (x, y, 1.86), .05, .05, 'bois', 'menu') for y in (y0, (y0 + y1) / 2, y1)]; n = int((y1 - y0) / .17); [drape((x - .22, y0 + .1 + i * .17), (x + .22, y0 + .12 + i * .17), R.uniform(.55, .85), 1.74, 2, .035, R.choice(('noir', 'fer', 'conf1', 'velours', 'drap', 'noir')), n=6, m=3) for i in range(n) if R.random() < .85]; C.dur([[(x, y0, 0), (x, y1, 0), (x, y1, 1.8)], [(x, y0, 0), (x, y1, 1.8), (x, y0, 1.8)]])
    vestiaire(-16.6, 9.0, 11.2, 1); vestiaire(16.2, -11.4, -9.2, 1); affiche(-18.5, .6, 1.95, 0, (1, 0, 0)); affiche(-18.5, 6.3, 1.95, 1, (1, 0, 0)); affiche(-13.6, 12.0, 1.95, 2, (0, -1, 0)); affiche(18.5, .6, 1.95, 3, (-1, 0, 0)); affiche(18.5, 6.3, 1.95, 1, (-1, 0, 0)); affiche(13.6, 12.0, 1.95, 0, (0, -1, 0)); affiche(-15.6, -12.5, 1.95, 3, (0, 1, 0)); affiche(15.6, -12.5, 1.95, 2, (0, 1, 0)); affiche(-13.1, -1.95, 5.15, 1, (1, 0, 0)); affiche(13.1, -1.95, 5.15, 0, (-1, 0, 0)); affiche(-8.35, 3.31, 2.15, 1, (0, -1, 0), 1.35); affiche(8.35, 3.31, 2.15, 3, (0, -1, 0), 1.35)
    # east: the buffet of the interval
    table(11.75, 1.4, 1.8, .7, .98); verres(11.75, 1.4, 1.5, .5, .98, 16); bouteilles(11.75, 1.4, 1.5, .5, .98, 6); table(16.9, 9.8, .8, 2.4, .95); verres(16.9, 9.8, .6, 2.1, .95, 12); bouteilles(16.9, 9.8, .6, 2.1, .95, 5)
    for x, y, d, n in ((-17.6, -6.6, 90, 'd_fauteuil_a'), (17.6, -6.6, -90, 'd_fauteuil_a'), (-17.5, 2.0, 80, 'd_fauteuil_a'), (17.4, 2.6, -100, 'd_canape_a')): C.objet(n, x, y, 0, d)
    C.objet('d_gueridon', -17.6, .9, 0, 0); C.objet('d_gueridon', 17.6, -5.4, 0, 0); C.objet('d_chaise_a', 13.0, 1.9, 0, 200); C.objet('d_chaise_a', -10.4, 2.5, 0, 160); C.objet('d_tapis_1', -16.4, -2.4, .004, 0, 1.15, dur=False); C.objet('d_tapis_1', 16.4, -2.4, .004, 0, 1.15, dur=False)
    MO = O + '/modeles/'
    for s_ in (-1, 1): x, y = s_ * 16.9, 5.0 if False else 4.3; boite(x - .42, y - .42, 0, x + .42, y + .42, .95, 'creme'); C.sol(rect(x - .5, y - .5, x + .5, y + .5), 1.02, 'marbre_noir', .08)
    C.modele(MO + 'marble_bust_01/marble_bust_01.gltf', -16.9, 4.3, 1.02, 90, taille=.72, tris=1300, dur=None, m_tex=512); C.modele(MO + 'marble_bust_01/marble_bust_01.gltf', 16.9, 4.3, 1.02, -90, taille=.72, tris=1300, dur=None, m_tex=512)
    # beyond the windows: the street of the theatre at night
    for s_ in (-1, 1):
        x = s_ * 27; quad((x, -20, -1), (x, 20, -1), (x, 20, 9), (x, -20, 9), 'facade_nuit', 'menu') if s_ < 0 else quad((x, 20, -1), (x, -20, -1), (x, -20, 9), (x, 20, 9), 'facade_nuit', 'menu'); C.sol(rect(min(s_ * 18.9, x), -20, max(s_ * 18.9, x), 20), -.25, 'facade_nuit', .1, c='menu', dur=False)
        for i in range(12):
            for z in (.4, 3.4, 6.2):
                y = -17 + i * 3; m_ = 'fenetre_ville' if R.random() < .4 else 'nuit_or'; p = [(x - s_ * .06, y - .5, z), (x - s_ * .06, y + .5, z), (x - s_ * .06, y + .5, z + 1.7), (x - s_ * .06, y - .5, z + 1.7)]; p = p if s_ < 0 else p[::-1]; quad(*p, m_, 'menu'); C.poutre((x - s_ * .08, y, z), (x - s_ * .08, y, z + 1.7), .05, .05, 'facade_nuit', 'menu')
        for y in (-8.9, 3.7, 9.1): C.poutre((s_ * 22.5, y, -.2), (s_ * 22.5, y, 3.4), .09, .09, 'noir', 'menu'); globe(s_ * 22.5, y, 3.6, .16, 'ampoule_f'); C.lampe(s_ * 22.5, y, 3.3, warm, 260, .2)
    # ==================== UNDER THE STAGE ====================
    for x, y in ((-6.2, 4.4), (3.0, 8.5)): boite(x - .55, y - .30, -1.35, x + .55, y + .30, -.80, 'cuir'); [C.poutre((x + e, y - .31, -1.33), (x + e, y - .31, -.80), .06, .02, 'or_mat', 'menu') for e in (-.4, .4)]; [barre((x + e, y - .30, -.80), (x + e, y + .30, -.80), (0, 0, 1), .06, .012) for e in (-.4, .4)]; barre((x - .55, y - .30, -.93), (x + .55, y - .30, -.93), (0, -1, 0), .03, .014)
    C.objet('valise', 5.9, 4.2, -1.35, 40); C.objet('echelle', 1.9, 8.6, -1.35, 0, .85, dur=False); [C.tour(x, 6.2, -.35, [(0, -.03), (.62, -.03), (.62, .03), (0, .03)], 'bois', 18, 'menu', False, penche=(90, 0)) for x in (-2.6, 2.6)]; [C.tuyau([(x, 5.2, -.35), (x, 7.2, -.35)], .05, 'fer', 7, 'menu') for x in (-2.6, 2.6)]
    for s_ in (-1, 1): fil((s_ * 3.5, 6.2, .8), (s_ * 3.5, 6.2, .52), 0, .006); globe(s_ * 3.5, 6.2, .46, .045, 'ampoule'); C.lampe(s_ * 3.5, 6.2, .30, (1, .66, .36), 330, .1); C.lampe(s_ * 8.3, 8.1, .45, (1, .66, .36), 130, .1); globe(s_ * 8.3, 8.1, .60, .04, 'ampoule')
    C.lampe(0, 6.2, .4, (.35, .5, 1), 200, .3); C.lampe(-6.3, 4.4, .1, (.45, .55, 1), 60, .2); C.lampe(6.3, 4.4, .1, (.45, .55, 1), 60, .2)

    # ==================== THE LIGHTS OF THE FEAST: west blue, east violet, the stage amber ====================
    for s_, coul, nom in ((-1, BLEU, 'bleu'), (1, VIOLET, 'violet')):
        for (x, y, z), (a, b, c_), l in (((6.82, -2.4, 3.95), (-9.0, -3.4, 1.0), 13.5), ((5.9, -5.55, 3.95), (-8.2, 1.4, 1.1), 13.0)): projecteur((s_ * x, y, z), (s_ * a, b, c_), coul, 5600 if s_ < 0 else 4300, 26, nom, l)
        projecteur((s_ * 5.2, 11.2, 4.9), (s_ * .6, 2.2, 1.0), BLEU, 3000, 34, 'bleu', 8.2); projecteur((s_ * 7.15, -5.0, 5.75), (0, -1.9, .9), (1, .74, .46), 1500, 15, 'ambre', 7.6, .9)
    for i in range(6): x = -4.5 + i * 1.8; projecteur((x, 4.55, 6.75), (x * .92, 2.1 if i % 2 else 5.6, 0 if i % 2 else 1), AMBRE, 1500, 30, 'ambre', 6.2 if i % 2 else 5.3)
    C.tuyau([(-5.2, 4.55, 7.08), (5.2, 4.55, 7.08)], .028, 'fer', 7, 'menu'); [fil((x, 4.55, 7.1), (x, 4.55, 9.6), 0, .009, 'fer') for x in (-5, -1.7, 1.7, 5)]; ruban([V(-5.1 + i * .5, 4.60, 7.04 - .05 * (i % 2)) for i in range(21)], .012, 'noir', 4)
    for s_ in (-1, 1): C.poutre((s_ * 5.2, 11.35, 1.0), (s_ * 5.2, 11.35, 5.3), .05, .05, 'fer', 'menu')
    # what comes from everywhere: nobody hides in black
    C.lampe(0, -3.0, 8.6, (.72, .72, 1.), 1500, 1.6); C.lampe(0, 7.6, 8.2, (.50, .60, 1.), 1500, 1.4)
    # working lights behind the scenery: a bulb in its cage on a stand, one each side; they make the flats glow from behind
    for s_ in (-1, 1):
        x, y = s_ * 7.6, 9.9; C.poutre((x, y, 1.0), (x, y, 3.25), .035, .035, 'noir', 'menu'); [C.poutre((x, y, 1.5), (x + math.cos(a) * .42, y + math.sin(a) * .42, 1.02), .025, .025, 'noir', 'menu') for a in (.3, 2.4, 4.5)]; globe(x, y, 3.36, .06, 'ampoule'); [ruban([(x + math.cos(a) * .03, y + math.sin(a) * .03, 3.24), (x + math.cos(a) * .10, y + math.sin(a) * .10, 3.32), (x + math.cos(a) * .10, y + math.sin(a) * .10, 3.46), (x, y, 3.54)], .006, 'fer', 3) for a in (0, 1.57, 3.14, 4.71)]; C.lampe(x, y, 3.36, (1, .72, .44), 620, .12)
        C.lampe(s_ * 2.9, 11.2, 4.2, (1, .74, .46), 330, .2); C.poutre((s_ * 2.9, 11.76, 4.35), (s_ * 2.9, 11.30, 4.35), .03, .03, 'fer', 'menu'); C.tour(s_ * 2.9, 11.25, 4.26, [(.17, 0), (.05, .10), (.02, .14)], 'noir', 12, 'menu', False); globe(s_ * 2.9, 11.25, 4.22, .045, 'ampoule')
