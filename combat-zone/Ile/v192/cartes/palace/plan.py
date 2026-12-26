# Lendemain de Bal · Grand Hôtel des Embruns · 9 h 10, matin d'hiver. The great hall the morning after the ball: snow on the parquet, the fountain has frozen.
def plan(C):
    R = C.R
    J_ = lambda n, m, t, rug=1., d='_d', r=True, **k: dict(tex=None, m=m, teinte=t, rug=rug, jeu=n + d + '.webp', relief_jeu=(n + '_n.webp') if r else None, **k)
    matiere('neige', None, 2.4, (1.12, 1.15, 1.20), .95, jeu='esct_snow_02_d.webp', relief_jeu='esct_toits_neige_n_512.webp'); matiere('neige_t', None, 2.4, (1.10, 1.14, 1.20), .95, jeu='esct_snow_02_d.webp', relief_jeu='esct_toits_neige_n_512.webp', passe=.62, luit=(.62, .70, .82)); matiere('ivoire', **J_('painted_plaster_wall', 3.0, (1.62, 1.61, 1.44), .85, relief=.45)); matiere('stuc', **J_('painted_plaster_wall', 1.7, (1.80, 1.78, 1.62), .7, relief=.25)); matiere('plafond', **J_('painted_plaster_wall', 3.6, (1.70, 1.72, 1.60), .95, relief=.3))
    matiere('damas', None, .95, (.72, 1.0, .88), .8, jeu='plus_dedans_papier_damas.webp'); matiere('raye', None, 1.3, (.92, .84, .68), .85, jeu='plus_dedans_papier_raye.webp'); matiere('marbre', 'marble_01', 2.8, (1.02, 1.03, 1.0), .75, gris=.6, dessus='neige'); matiere('damier', **J_('floor_tiles_06', 2.2, (1.55, 1.52, 1.40), .5))
    matiere('parquet', **J_('plus_dedans_herringbone_parquet', 1.7, (1.34, 1.26, 1.04), .50, dessus='neige')); matiere('plancher', **J_('plus_dedans_wood_floor', 2.0, (1.30, 1.16, .92), .6)); matiere('acajou', **J_('plus_dedans_dark_wooden_planks', 1.5, (3.0, 1.85, 1.12), .45)); matiere('bois_e', **J_('plus_dedans_wood_floor_worn', 1.6, (.8, .66, .52), .75))
    matiere('or', None, 1, (.85, .62, .28), .36, metal=1); matiere('fer', None, 1, (.22, .27, .24), .6); matiere('bronze', None, 1.5, (.46, .37, .20), .42, jeu='green_metal_rust_gris.webp', relief_jeu='green_metal_rust_n.webp'); matiere('laque', None, 1, (.045, .036, .034), .10); matiere('blanc', None, 1, (.82, .80, .72), .5)
    matiere('drap', **J_('plus_dedans_rough_linen', .9, (2.65, 1.80, 1.06), .95, lisse_n=88)); matiere('drap2', **J_('plus_dedans_rough_linen', .9, (2.65, 1.80, 1.06), .95, double=1)); matiere('lin', **J_('plus_dedans_rough_linen', .8, (2.3, 1.50, .80), .95, double=1)); matiere('tapis', **J_('plus_dedans_rough_linen', .5, (.24, .42, .22), 1.)); matiere('tapis_b', **J_('plus_dedans_rough_linen', .5, (1.3, .62, .16), 1.))
    matiere('gris_v', None, 1, (1, 1, 1), .12, jeu='esct_palace_givre_d.webp', verre=1, opacite=1.); matiere('glace', None, .8, (.74, .95, 1.06), .10, relief=1.5, jeu='esct_snow_02_d.webp', relief_jeu='esct_toits_neige_n_512.webp', lisse_n=86, luit=(.95, 1.05, 1.12)); matiere('glace_sol', None, 2.4, (.40, .54, .60), .10, jeu='painted_plaster_wall_d.webp'); matiere('globe', None, 1, (1, 1, 1), .4, emission=(2.2, 1.6, .95)); matiere('feuilles_s', None, 1, (1.75, 1.64, 1.30), .75, jeu="esct_serre_feuilles_d.webp", relief_jeu='esct_serre_feuilles_n.webp', feuille=1, coupe=.42); matiere('stipe', None, .7, (.95, .92, .72), .9, jeu='n_ecorce_chene.webp')
    matiere('terreau', None, 1.2, (.12, .09, .06), .95); [matiere('conf' + str(i), None, 1, c, .6, double=1) for i, c in enumerate(((.80, .58, .22), (.86, .82, .70), (.62, .30, .28)))]; [matiere('drap_m' + str(i), **J_('plus_dedans_rough_linen', .45, (c[0] * 2.95, c[1] * 2.0, c[2] * 1.18), .95, lisse_n=86, relief=1.3)) for i, c in enumerate(((.17, .15, .14), (.42, .30, .17), (.16, .25, .21), (.52, .47, .38), (.30, .075, .070)))]; matiere('fourrure', None, .5, (.92, .84, .70), 1., jeu='esct_snow_02_d.webp', lisse_n=80); matiere('tableau', None, 1, (1, 1, 1), .55, jeu='esct_palace_tableaux_d.webp'); matiere('cuir', None, 1, (.19, .085, .035), .5); matiere('facade', **J_('plus_dedans_white_stucco_02', 3., (.82, .80, .76), .95)); matiere('volet', None, 1, (.11, .17, .16), .8)

    # ---------- Small tools ----------
    L = {}                                                       # thin things gathered by material
    VI, VU = [], []
    def met(m, T): L.setdefault(m, []).extend(T)
    def barre(a, b, n, l=.036, h=.05, m='blanc'):
        a, b, n = V(a), V(b), V(n).normalized(); d = b - a
        if d.length < .01: return
        w = d.cross(n).normalized() * l / 2; i = -n * h; P, Q = [a - w, a + w, a + i], [b - w, b + w, b + i]
        for k in range(3): e = (k + 1) % 3; met(m, [[P[k], P[e], Q[e]], [P[k], Q[e], Q[k]]])
    def tige(a, b, r=.012, n=3, m='or', r2=None):
        a, b = V(a), V(b); d = (b - a).normalized(); w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); r2 = r if r2 is None else r2; q = [w * math.cos(2 * pi * k / n) + u * math.sin(2 * pi * k / n) for k in range(n)]
        for k in range(n): e = (k + 1) % n; met(m, [[a + q[k] * r, b + q[e] * r2, a + q[e] * r], [a + q[k] * r, b + q[k] * r2, b + q[e] * r2]])
    def ruban(a, b, n, l=.020, m='or2'): a, b, n = V(a), V(b), V(n); w = (b - a).cross(n).normalized() * l / 2; met(m, [[a - w, a + w, b + w], [a - w, b + w, b - w]])
    matiere('or2', None, 1, (.85, .62, .28), .36, metal=1, double=1)
    def boite(x, y, z, l, p, h, m, d=0., dur=False, c='menu', mz=None): X = V(math.cos(rad(d)), math.sin(rad(d)), 0); C.plaque((x, y, z + h / 2), X, V(-X.y, X.x, 0), rect(-l / 2, -p / 2, l / 2, p / 2), h, m, c=c, dur=dur)
    def murdur(a, b, z0, z1): a, b = V(*a, 0), V(*b, 0); C.dur([[a + V(0, 0, z0), b + V(0, 0, z0), b + V(0, 0, z1)], [a + V(0, 0, z0), b + V(0, 0, z1), a + V(0, 0, z1)]])
    def boitedur(x, y, z, l, p, h, d=0.): boite_ = V(math.cos(rad(d)), math.sin(rad(d)), 0); w = V(-boite_.y, boite_.x, 0); q = [V(x, y, z) + boite_ * i * l / 2 + w * j * p / 2 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = V(0, 0, h); [C.dur([[q[i], q[(i + 1) % 4], q[(i + 1) % 4] + up], [q[i], q[(i + 1) % 4] + up, q[i] + up]]) for i in range(4)]; C.dur([[q[0] + up, q[1] + up, q[2] + up], [q[0] + up, q[2] + up, q[3] + up]])
    def vitre(p, uv=None, etat=None):
        k = R.random() if etat is None else etat
        if k > .93: return
        c = R.randrange(2) if k < .80 else 2 if k < .87 else 3; uv = uv or [(0, 0), (1, 0), (1, 1), (0, 1)]; f = R.random() < .5; i, j = c % 2, c // 2; q = [((i + .01 + .98 * ((1 - u) if f else u)) / 2, 1 - (j + .01 + .98 * (1 - v)) / 2) for u, v in uv]
        for k in range(1, len(p) - 1): VI.append([p[0], p[k], p[k + 1]]); VU.append([q[0], q[k], q[k + 1]])
    def paroi(o, X, forme, us, vs, l=.05, h=.06, m='blanc', etat=None):
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); f = lambda u, v: o + X * u + V(0, 0, v)
        for u in us:
            g = forme.intersection(LineString([(u, -1), (u, 14)]))
            for k in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])):
                if k.length > .05: a, b = k.coords[0], k.coords[-1]; barre(f(*a), f(*b), N, l, h, m); barre(f(*a), f(*b), -N, l, h, m)
        for v in vs:
            g = forme.intersection(LineString([(us[0] - 1, v), (us[-1] + 1, v)]))
            for k in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])):
                if k.length > .05: a, b = k.coords[0], k.coords[-1]; barre(f(*a), f(*b), N, l * .8, h, m); barre(f(*a), f(*b), -N, l * .8, h, m)
        for u0, u1 in zip(us, us[1:]):
            for v0, v1 in zip(vs, vs[1:]):
                for q in polys(forme.intersection(rect(u0, v0, u1, v1))):
                    if q.area < .02: continue
                    c = list(shapely.geometry.polygon.orient(q.convex_hull, 1.).exterior.coords)[:-1]; vitre([f(*k) for k in c], [((k[0] - u0) / (u1 - u0), (k[1] - v0) / (v1 - v0)) for k in c], etat)
    def fenetre_g(o, X, u, l, v, h, n=4, m='blanc', etat=None):  # a tall arched window: frame, bars, frosted panes
        X = V(X).normalized(); g = fen_arc(u, l, v, h); k = [v + (h - l / 2) * i / 3 for i in range(4)] + [v + h]; paroi(o, X, g, [u - l / 2 + l * i / n for i in range(n + 1)], k, .045, .05, m, etat); c = np.array(g.exterior.coords); q = [V(o) + X * a + V(0, 0, b) for a, b in c]; N = X.cross(V(0, 0, 1))
        for a, b in zip(q, q[1:]): barre(a, b, N, .10, .10, m)
        a, b = V(o) + X * (u - l / 2), V(o) + X * (u + l / 2); murdur((a.x, a.y), (b.x, b.y), v, v + h)
    def panneaux(o, X, Lg, trous, z0, z1, pas=1.5, mat='damas', cadre='or', marge=.15):
        """Framed panels on a wall between its openings. The wall is seen with X to the right."""
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); t = sorted([(a - .16, b + .16) for a, b in trous]); x = 0; lib = []
        for a, b in t + [(Lg, Lg)]:
            if a - x > .55: lib.append((x, a))
            x = max(x, b)
        for a, b in lib:
            k = max(1, round((b - a) / pas)); e = (b - a) / k
            for i in range(k):
                u0, u1 = a + e * i + marge / 2, a + e * (i + 1) - marge / 2
                if mat: C.plaque(o + N * .008, X, V(0, 0, 1), rect(u0 + .03, z0 + .03, u1 - .03, z1 - .03), .012, mat, '', dur=False)
                f = lambda u, v: o + X * u + V(0, 0, v) + N * .012
                for p, q in ((f(u0, z0), f(u1, z0)), (f(u0, z1), f(u1, z1)), (f(u0, z0), f(u0, z1)), (f(u1, z0), f(u1, z1))): barre(p + N * .02, q + N * .02, N, .055, .03, cadre)
    def pilastre(x, y, N, z0, z1, l=.42, p=.10):
        N = V(N); X = N.cross(V(0, 0, 1)); d = math.degrees(math.atan2(X.y, X.x)); q = V(x, y, 0) + N * p / 2; boite(q.x, q.y, z0, l, p, z1 - z0, 'stuc', d, c='gros'); boite(q.x, q.y, z0, l + .10, p + .10, .22, 'marbre', d); boite(q.x, q.y, z1 - .34, l + .08, p + .08, .06, 'or', d); boite(q.x, q.y, z1 - .16, l + .14, p + .14, .16, 'stuc', d)
    def archivolte(W, q, cotes='dg', l=.16, e=.045):           # a smooth moulding round an opening
        x0, y0, x1, y1 = q.bounds
        for k, (l0, l1, ee, m) in enumerate(((.0, l, e, 'stuc'), (l, l + .035, e * .7, 'or'))):
            an = q.simplify(.006).buffer(l1, 3).difference(q.simplify(.006).buffer(l0 - .004, 3) if l0 else q.simplify(.006)).intersection(rect(x0 - 1, max(y0 + .22, .22) if y0 < 0 else y0 - 1, x1 + 1, y1 + 1))
            for c in cotes:
                sg = 1 if c == 'd' else -1; o = W['o'] + W['N'] * sg * (W['ep'] / 2 + ee / 2)
                if sg > 0: C.plaque(o, W['X'], W['Y'], an, ee, m, '', c='menu', dur=False)
                else: C.plaque(o + W['X'] * W['L'], -W['X'], W['Y'], affinity.translate(affinity.scale(an, -1, 1, origin=(0, 0)), W['L'], 0), ee, m, '', c='menu', dur=False)
        cx = (x0 + x1) / 2
        if y0 < 0:
            for c in cotes: sg = 1 if c == 'd' else -1; o = W['o'] + W['N'] * sg * (W['ep'] / 2 + .05) + W['X'] * cx + V(0, 0, y1 + .10); C.plaque(o, W['X'] * sg, W['Y'], Polygon([(-.09, -.20), (.09, -.20), (.14, .20), (-.14, .20)]), .12, 'stuc', '', c='menu', dur=False)
    def ballon(x, y, z, r=.15, m='bal0', d=0., mou=1.):         # what is left of the balloons
        C.tour(x, y, z, [(0, 0), (r * .42, r * .10 * mou), (r * .78, r * .42 * mou), (r * .98, r * .95 * mou), (r * .92, r * 1.42 * mou), (r * .62, r * 1.86 * mou), (r * .16, r * 2.12 * mou), (r * .05, r * 2.18 * mou), (r * .10, r * 2.30 * mou)], m, 12, 'menu', False, penche=(d, d * .4))
    def rampe(a, b, h=1.0, pas=.13, sol_='or'):                  # gilt iron railing, bullets pass
        a, b = V(a), V(b); up = V(0, 0, h); D = b - a; Lg = D.length; N = D.cross(V(0, 0, 1)).normalized(); n = max(1, round(Lg / 1.3)); C.poutre(a + up, b + up, .07, .05, 'acajou', 'menu'); C.poutre(a + V(0, 0, .09), b + V(0, 0, .09), .03, .03, 'or', 'menu'); C.poutre(a + V(0, 0, h - .16), b + V(0, 0, h - .16), .025, .025, 'or', 'menu')
        for i in range(n + 1): p = a.lerp(b, i / n); tige(p, p + up, .022, 4)
        k = max(1, int(Lg / pas))
        for i in range(k): p = a.lerp(b, (i + .5) / k); ruban(p + V(0, 0, .09), p + V(0, 0, h - .16), N, .020)
        for i in range(0, k - 1, 2):
            p, q = a.lerp(b, (i + .5) / k), a.lerp(b, (i + 1.5) / k); m = p.lerp(q, .5)
            for s, e in ((p + V(0, 0, h * .30), m + V(0, 0, h * .46)), (m + V(0, 0, h * .46), q + V(0, 0, h * .30)), (p + V(0, 0, h * .62), m + V(0, 0, h * .46)), (m + V(0, 0, h * .46), q + V(0, 0, h * .62))): ruban(s, e, N, .016)
        C.dur([[a, b, b + up], [a, b + up, a + up]])
    def balustre(x, y, z, h=.62, r=.062, n=9): C.tour(x, y, z, [(r, 0), (r * .62, .05), (r * 1.12, h * .30), (r * .50, h * .70), (r * .95, h)], 'stuc', n, 'menu', False)
    def meuble(boites, x, y, z, d=0., renverse=False, penche=0.):  # boxes (cx, cy, cz, l, p, h, material) in the axes of the piece
        M = Matrix.Rotation(rad(d), 3, 'Z') @ (Matrix.Rotation(rad(180), 3, 'X') if renverse else Matrix.Rotation(rad(penche), 3, 'X')); o = V(x, y, z)
        for cx, cy, cz, l, p, h, m in boites:
            q = [o + M @ V(cx + i * l / 2, cy + j * p / 2, cz + k * h / 2) for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)]; met(m, [[q[a], q[b], q[c]] for a, b, c, e in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)) for a, b, c in ((a, b, c), (a, c, e))])
    CH = [(sx * .185, sy * .185, .225, .024, .024, .45, 'or') for sx in (-1, 1) for sy in (-1, 1)] + [(0, 0, .470, .39, .39, .045, 'tapis'), (0, 0, .440, .42, .42, .025, 'or'), (0, .185, .22, .36, .014, .014, 'or'), (0, -.185, .22, .36, .014, .014, 'or'), (.185, 0, .26, .014, .36, .014, 'or'), (-.185, 0, .26, .014, .36, .014, 'or')] + [(sx * .185, -.20, .69, .022, .022, .46, 'or') for sx in (-1, 1)] + [(0, -.20, .90, .40, .03, .05, 'or'), (0, -.20, .56, .37, .022, .03, 'or')] + [(sx * .08, -.20, .73, .016, .016, .32, 'or') for sx in (-1, 0, 1)]
    def chaise(x, y, z=0., d=0., renverse=False, penche=0.): meuble(CH, x, y, z, d, renverse, penche)
    def drap(bs, z=0., marge=.27, pas=.12, mat='drap', dur=True):
        """A sheet thrown over boxes (x, y, l, p, h, degrees): its top a little slack, its sides in real folds, its hem lying on the floor."""
        for x, y, l, p, h, d in bs:
            ro = min(.10, l * .3, p * .3); co = rect(-l / 2 + ro, -p / 2 + ro, l / 2 - ro, p / 2 - ro).buffer(ro, 5).exterior; T_ = co.length; n = max(28, int(T_ / .074)); f0 = R.uniform(0, 6); k1 = max(5, round(T_ / .30)); k2 = max(7, round(T_ / .19)); c, s = math.cos(rad(d)), math.sin(rad(d)); m_ = MAT[mat]['m']; rows = []; hv = h - .012
            pts = [co.interpolate(T_ * (1 - i / n)) for i in range(n)]; an = [math.atan2(q.y, q.x) for q in pts]; nx = [];
            for i in range(n): a, b = pts[i - 1], pts[(i + 1) % n]; e = math.hypot(b.x - a.x, b.y - a.y) or 1; nx.append(((b.y - a.y) / e, -(b.x - a.x) / e))
            on = [math.sin(2 * pi * k1 * i / n + f0 + 1.3 * math.sin(6 * pi * i / n)) * .62 + math.sin(2 * pi * k2 * i / n + 2 * f0) * .38 for i in range(n)]; hem = [float(fbm(math.cos(6.28 * i / n) * 2 + f0, math.sin(6.28 * i / n) * 2, 0, 2)) for i in range(n)]
            am = min(.052, marge * .2)
            for t_, of, am_ in ((0, 0, 0), (.04, .022, .05), (.14, .034, .25), (.40, .046, .60), (.75, .064, .95), (1., .085, 1.25)): rows.append([(pts[i].x + nx[i][0] * (of + am * am_ * on[i]), pts[i].y + nx[i][1] * (of + am * am_ * on[i]), h - hv * t_ + (.0 if t_ < .9 else .010 * hem[i])) for i in range(n)])
            rows.append([(pts[i].x + nx[i][0] * (.085 + am * 1.25 * on[i] + marge * (.10 + .55 * hem[i])), pts[i].y + nx[i][1] * (.085 + am * 1.25 * on[i] + marge * (.10 + .55 * hem[i])), .006) for i in range(n)])
            haut = [[(pts[i].x * e, pts[i].y * e, h + g + .022 * (float(fbm(pts[i].x * e * 3 + f0, pts[i].y * e * 3, 0, 2)) - .5)) for i in range(n)] for e, g in ((.86, .006), (.56, -.004), (.26, -.006))]
            def mo(q): return V(x + q[0] * c - q[1] * s, y + q[0] * s + q[1] * c, z + q[2])
            T, U = [], []; al = haut[::-1] + rows
            for j_ in range(len(al) - 1):
                for i in range(n):
                    e = (i + 1) % n; q4 = [al[j_][i], al[j_ + 1][i], al[j_ + 1][e], al[j_][e]]; pl = j_ < 3; u4 = [(q_[0] / m_, q_[1] / m_) for q_ in q4] if pl else [(T_ * (i + (k_ in (2, 3))) / n / m_, (q_[2] - (0 if j_ + 1 < len(al) - 1 or k_ in (0, 3) else marge * .4)) / m_) for k_, q_ in enumerate(q4)]; w4 = [mo(q_) for q_ in q4]; T += [[w4[0], w4[1], w4[2]], [w4[0], w4[2], w4[3]]]; U += [[u4[0], u4[1], u4[2]], [u4[0], u4[2], u4[3]]]
            ce = (0, 0, h - .008); [(T.append([mo(ce), mo(al[0][i]), mo(al[0][(i + 1) % n])]), U.append([(0, 0), (al[0][i][0] / m_, al[0][i][1] / m_), (al[0][(i + 1) % n][0] / m_, al[0][(i + 1) % n][1] / m_)])) for i in range(n)]
            C.tri([[list(q_) for q_ in t_] for t_ in T], mat, U, 'menu')
        if dur: [boitedur(x, y, z, l, p, h, d) for x, y, l, p, h, d in bs]
    def fantome(x, y, h=2.1, r=.34, dur=True):                   # a statue under a sheet
        n = 40; A = np.linspace(0, 2 * pi, n + 1); prof = [(r * 1.30, .012), (r * 1.12, .35), (r * .92, h * .38), (r * .78, h * .62), (r * .80, h * .76), (r * .50, h * .84), (r * .36, h * .90), (r * .34, h * .96), (r * .16, h), (0, h * 1.004)]; f0 = R.uniform(0, 6); P = []
        for k, (q, z) in enumerate(prof): w = max(0, 1 - z / (h * .86)); P.append([V(x + math.cos(a) * q * (1 + w * (.16 * math.sin(a * 7 + f0) + .07 * math.sin(a * 13 + 1))), y + math.sin(a) * q * (1 + w * (.16 * math.sin(a * 7 + f0) + .07 * math.sin(a * 13 + 1))), z) for a in A])
        C.tri([[list(p) for p in t] for k in range(len(P) - 1) for i in range(n) for t in ([P[k][i], P[k][i + 1], P[k + 1][i + 1]], [P[k][i], P[k + 1][i + 1], P[k + 1][i]])], 'drap', None, 'menu')
        if dur: boitedur(x, y, 0, r * 1.7, r * 1.7, h)
    def table_ronde(x, y, r=.60, h=.76, ch=3):
        n = 66; A = np.linspace(0, 2 * pi, n + 1); f0 = R.uniform(0, 6); P = [[V(x + math.cos(a) * q * (1 + w * (.085 * math.sin(a * 11 + f0) + .04 * math.sin(a * 5 + 2))), y + math.sin(a) * q * (1 + w * (.085 * math.sin(a * 11 + f0) + .04 * math.sin(a * 5 + 2))), z) for a in A] for q, z, w in ((r * 1.24, .012, 1.3), (r * 1.13, .03, 1), (r * 1.08, h * .42, .8), (r * 1.045, h * .75, .45), (r * 1.018, h - .035, .1), (r, h - .004, 0), (r * .93, h, 0), (0, h, 0))]
        C.tri([[list(p) for p in t] for k in range(7) for i in range(n) for t in ([P[k][i], P[k][i + 1], P[k + 1][i + 1]], [P[k][i], P[k + 1][i + 1], P[k + 1][i]])], 'drap', None, 'menu'); boitedur(x, y, 0, r * 1.6, r * 1.6, 1.08, 20)
        for i in range(ch): a = i * 360 / ch + R.uniform(-20, 20); chaise(x + math.cos(rad(a)) * r * .46, y + math.sin(rad(a)) * r * .46, h + .50, a + 90 + R.uniform(-20, 20), True)
    def rideau(p, X, l, h, amp=.07, k=None, mat='lin'):          # a hanging cloth, folded
        p, X = V(p), V(X).normalized(); N = X.cross(V(0, 0, 1)); n = max(8, int(l / .055)); k = k or l / .19; T, U = [], []; f = R.uniform(0, 6); g = lambda i, z, s: p + X * (l * i / n) * s + N * (amp * math.sin(k * 2 * pi * i / n + f) * (.6 + .4 * s)) - V(0, 0, z)
        for i in range(n):
            for z0, z1, s0, s1 in ((0, h * .5, 1., .90), (h * .5, h, .90, 1.02)): a, b, c, d = g(i, z1, s1), g(i + 1, z1, s1), g(i + 1, z0, s0), g(i, z0, s0); T += [[a, b, c], [a, c, d]]; e = 1 / .8; U += [[(l * i / n * e, -z1 * e), (l * (i + 1) / n * e, -z1 * e), (l * (i + 1) / n * e, -z0 * e)], [(l * i / n * e, -z1 * e), (l * (i + 1) / n * e, -z0 * e), (l * i / n * e, -z0 * e)]]
        C.tri([[list(q) for q in t] for t in T], mat, U, 'feuil')
    def fronde(p, cap, Lg, leve, chute, larg=None, n=5):
        vm = .125; larg = larg or Lg * .31; d = V(math.cos(rad(cap)), math.sin(rad(cap)), 0); w = V(-d.y, d.x, 0); q = V(p); rib = [q]; a = leve
        for i in range(n): q = q + (d * math.cos(rad(a)) + V(0, 0, 1) * math.sin(rad(a))) * Lg / n; a -= chute / n * (1 + .5 * i / n); rib.append(q)
        T, U = [], []; g = R.uniform(-.25, .25)
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            for s, va in ((1, .004), (-1, .246)):
                e = (w * s + V(0, 0, 1) * (-.30 + g * s)).normalized() * larg / 2; A, D, D2, A2 = rib[i], rib[i + 1], rib[i + 1] + e, rib[i] + e; ua = [(u0, 1 - vm), (u1, 1 - vm), (u1, 1 - va), (u0, 1 - va)]; t = [[A, D, D2], [A, D2, A2]]; k = [[ua[0], ua[1], ua[2]], [ua[0], ua[2], ua[3]]]
                if s < 0: t = [x[::-1] for x in t]; k = [x[::-1] for x in k]
                T += t; U += k
        C.tri(T, 'feuilles_s', U, 'feuil')
    def palmier(x, y, z, h=.6, Lg=1.25, n=13, bac=.30, hb=.50, dur=True):
        C.tour(x, y, z, [(bac * .72, 0), (bac * .80, .04), (bac * .92, hb * .8), (bac * 1.04, hb * .84), (bac * 1.04, hb), (bac * .86, hb), (bac * .8, hb * .9), (0, hb * .9)], 'bronze', 16, 'menu', False); C.tuyau([(x, y, z + hb * .85), (x + R.uniform(-.04, .04), y, z + hb + h)], .05, 'stipe', 9, 'menu')
        for i in range(n): k = i / n; fronde((x, y, z + hb + h * (1 - .15 * k)), i * 137.5 + R.uniform(-15, 15), Lg * R.uniform(.8, 1.08), 78 - 50 * k, 70 + 44 * k)
        if dur: boitedur(x, y, z, bac * 1.7, bac * 1.7, hb + h)
    def lampe_g(x, y, z, r=.15, w=0, c=(1, .77, .52)):           # a globe of opal on a brass stem
        C.tour(x, y, z - r, [(0, 0), (r * .62, r * .22), (r * .97, r * .75), (r * .97, r * 1.25), (r * .62, r * 1.78), (r * .4, r * 1.95)], 'globe', 12, 'menu', False); C.tour(x, y, z + r * .86, [(r * .5, 0), (r * .5, .04), (.02, .08), (.018, .40)], 'or', 9, 'menu', False)
        if w: C.lampe(x, y, z - r - .12, c, w)
    def cadre_tableau(o, X, l, h, mat='damas', ep=.07):
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); C.plaque(o + N * .02, X, V(0, 0, 1), rect(-l / 2, -h / 2, l / 2, h / 2), .02, mat, dur=False, c='menu')
        for a, b, c, d in ((-1, -1, 1, -1), (-1, 1, 1, 1), (-1, -1, -1, 1), (1, -1, 1, 1)): C.poutre(o + N * .035 + X * a * l / 2 + V(0, 0, b * h / 2), o + N * .035 + X * c * l / 2 + V(0, 0, d * h / 2), ep, .05, 'or', 'menu')
    def tableau(o, X, l, h, k):                                  # one of our four seascapes in its gilt frame
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); a = o + N * .03; u, v = (k % 2) * .5, (k // 2) * .5; r_ = min(1, h / l); e = .25 * (1 - r_); c_ = [a - X * l / 2 - V(0, 0, h / 2), a + X * l / 2 - V(0, 0, h / 2), a + X * l / 2 + V(0, 0, h / 2), a - X * l / 2 + V(0, 0, h / 2)]; t = [(u + .004, 1 - (v + .496 - e)), (u + .496, 1 - (v + .496 - e)), (u + .496, 1 - (v + .004 + e)), (u + .004, 1 - (v + .004 + e))]
        C.tri([[list(c_[i]) for i in g_] for g_ in ((0, 1, 2), (0, 2, 3))], 'tableau', [[t[i] for i in g_] for g_ in ((0, 1, 2), (0, 2, 3))], 'menu')
        for a_, b_, c1, d_ in ((-1, -1, 1, -1), (-1, 1, 1, 1), (-1, -1, -1, 1), (1, -1, 1, 1)): C.poutre(o + N * .035 + X * a_ * (l / 2 + .03) + V(0, 0, b_ * (h / 2 + .03)), o + N * .035 + X * c1 * (l / 2 + .03) + V(0, 0, d_ * (h / 2 + .03)), .10, .06, 'or', 'menu')
    def lambris(o, X, Lg, trous=(), h=1.02):                     # oak panelling at the foot of a wall
        o, X = V(o), V(X).normalized(); N = X.cross(V(0, 0, 1)); x = 0
        for a, b in sorted(trous) + [(Lg, Lg)]:
            if a - x > .25:
                C.plaque(o + X * x + N * .012, X, V(0, 0, 1), rect(0, 0, a - x, h), .024, 'acajou', '', dur=False, c='gros'); n = max(1, round((a - x) / .92)); e = (a - x) / n
                for z, l_, d_ in ((h, .06, .06), (.10, .20, .045), (h - .12, .09, .038)): C.plaque(o + X * ((x + a) / 2) + N * d_ / 2 + V(0, 0, z), X, V(0, 0, 1), rect(-(a - x) / 2, -l_ / 2, (a - x) / 2, l_ / 2), d_, 'acajou', '', c='menu', dur=False)
                for i in range(n + 1): C.plaque(o + X * (x + min(max(e * i, .05), a - x - .05)) + N * .019 + V(0, 0, h / 2), X, V(0, 0, 1), rect(-.05, -h / 2 + .19, .05, h / 2 - .1), .038, 'acajou', '', c='menu', dur=False)
            x = max(x, b)
    def verse():
        for m in list(L): C.tri(np.array([[list(p) for p in t] for t in L[m]], np.float32), m, None, 'menu'); del L[m]
        if VI: C.tri(np.array([[list(p) for p in t] for t in VI], np.float32), 'gris_v', np.array(VU, np.float32), 'verre'); VI.clear(); VU.clear()

    VX, VS, VN = 9.5, -5.2, 4.3; vide = rect(-VX, VS, VX, VN)
    # ================= WEST HALF =================
    r = C.repere()
    # wall between lobby and hall (front = lobby)
    W = C.mur((-12.25, 12.25), (-12.25, -12.25), 8.3, .5, 'ivoire', ouv=[arc(13.15, 1.9, 2.9), porte(2.45, 1.7, 2.4), porte(22.05, 1.7, 2.4), rect(15.15, 3.6, 16.75, 5.9)], claveaux=None); archivolte(W, arc(13.15, 1.9, 2.9)); C.corniche(W, 7.45, 'g', .26, .34, 'stuc', 4.6, 19.8); C.corniche(W, 7.20, 'g', .08, .10, 'or', 4.6, 19.8); C.corniche(W, 6.1, 'd', .22, .30, 'stuc'); C.corniche(W, .0, 'g', .03, .20, 'marbre', 4.6, 12.1); C.corniche(W, .0, 'g', .03, .20, 'marbre', 14.2, 19.8); C.corniche(W, 0, 'd', .03, .20, 'marbre', 3.4, 12.1); C.corniche(W, 0, 'd', .03, .20, 'marbre', 14.2, 21.1)
    panneaux((-12.0, -7.5, 0), (0, 1, 0), 15.1, [(5.65, 7.55)], .34, 2.95, 1.7); panneaux((-12.0, -7.5, 0), (0, 1, 0), 15.1, [(2.9, 4.7)], 4.0, 6.9, 1.7); panneaux((-12.5, 12.05, 0), (0, -1, 0), 24.1, [(1.4, 3.1), (12.0, 13.9), (21.0, 22.7), (7.4, 10.4)], .34, 2.9, 1.6, 'raye'); panneaux((-12.5, 12.05, 0), (0, -1, 0), 24.1, [(14.7, 16.7)], 3.95, 5.8, 1.8, None, 'stuc')
    for y in (-2.05, .25): pilastre(-12.0, y, (1, 0, 0), 0, 3.25); pilastre(-12.5, y, (-1, 0, 0), 0, 3.25)
    for y0, y1 in ((-4.55, -4.55), (-2.85, -2.85)): boite(-12.25, y0, 3.6, .62, .10, 2.35, 'stuc')
    boite(-12.25, -3.7, 5.92, .66, 1.9, .16, 'stuc')
    for y in (9.8, -9.8):
        for s in (-1, 1): boite(-12.25, y + s * .90, 0, .60, .12, 2.46, 'acajou')
        boite(-12.25, y, 2.42, .64, 2.0, .14, 'acajou')
    # floors
    C.sol(rect(-18.6, -12.1, -12.25, 12.1), 0, 'damier', .3); C.sol(rect(-12.25, 7.85, 0, 12.1), 0, 'damier', .3); C.sol(rect(-12.25, -12.1, 0, -7.75), 0, 'plancher', .3)
    C.sol(rect(-12.25, -7.75, 0, 7.85).difference(rect(-9.1, -4.8, 0, 3.9)), 0, 'marbre', .3); C.sol(rect(-9.1, -4.8, 0, 3.9).difference(rect(-8.75, -4.45, 0, 3.55)), 0, 'acajou', .3); C.sol(rect(-8.75, -4.45, 0, 3.55), 0, 'parquet', .3)
    # columns of the void, low arches, second row
    for x, y in ((-1.6, VS), (-4.8, VS), (-8.0, VS), (-9.5, VS), (-9.5, -2.0), (-9.5, 1.2), (-9.5, VN), (-8.0, VN), (-4.8, VN), (-1.6, VN)):
        C.colonne(x, y, 0, 3.3, .15, 'stuc', n=14, c='menu'); C.tour(x, y, 2.98, [(.165, 0), (.185, .02), (.165, .04)], 'or', 12, 'menu', False); C.tour(x, y, 3.6, [(.20, 0), (.20, .95), (.13, 1.02), (.105, 1.2), (.095, 3.9), (.13, 3.95), (.11, 4.0), (.20, 4.3), (.22, 4.4)], 'stuc', 12, 'menu', False); C.tour(x, y, 7.42, [(.115, 0), (.135, .02), (.115, .04)], 'or', 10, 'menu', False)
    def arcs(a, b, us):
        a_, b_ = V(*a, 0), V(*b, 0); Lg = (b_ - a_).length; o = []
        for u0, u1 in zip(us, us[1:]): o.append(surbaisse((u0 + u1) / 2, u1 - u0 - .30, .50, min(.40, (u1 - u0) * .2)))
        Q = C.mur(a, b, .62, .20, 'stuc', bas=2.68, ouv=o); return Q
    arcs((-9.5, VS), (0, VS), [0, 1.5, 4.7, 7.9, 11.1]); arcs((-9.5, VN), (0, VN), [0, 1.5, 4.7, 7.9, 11.1]); arcs((-9.5, VS), (-9.5, VN), [0, 3.2, 6.4, 9.5])
    # gallery: rails, gilt edge
    for a, b in (((-9.5, VS, 3.6), (-7.05, VS, 3.6)), ((-5.75, VS, 3.6), (0, VS, 3.6)), ((-9.5, VS, 3.6), (-9.5, VN, 3.6)), ((-9.5, VN, 3.6), (-3.05, VN, 3.6)), ((-3.0, 2.2, 3.6), (0, 2.2, 3.6))): rampe(a, b)
    for a, b, n in (((-9.38, VS + .12), (0, VS + .12), (0, 1, 0)), ((-9.38, VN - .12), (-3.1, VN - .12), (0, -1, 0)), ((-9.38, VS + .12), (-9.38, VN - .12), (1, 0, 0))):
        for z, l in ((3.52, .07), (3.36, .04)): barre((*a, z), (*b, z), n, l, .03, 'or')
    for i in range(7): y = VS + .3; x = -7.0 + i * .2; ruban((x, VS, 4.5 - .10 * abs(math.sin(i))), (x + .2, VS + .02, 4.42 - .12 * abs(math.sin(i + 1))), (0, 1, 0), .12, 'drap2')
    rideau((-7.0, VS + .10, 3.9), (1, 0, 0), .55, 1.7, .05, 3, 'drap2')
    # stairs
    g = 6. / 21; C.escalier(-9.0, 3.2, 0, 3.6, 0, 1.8, g, 'marbre', True, use=.0); h = 3.6 / 21; T = []; w0, w1 = 3.2 - .56, 3.2 + .56; U = []
    for i in range(21):
        x0, x1, z0, z1 = -9 + g * i - .010, -9 + g * (i + 1) - .010, h * i + .010, h * (i + 1) + .010; T += [[(x0, w0, z1), (x1, w0, z1), (x1, w1, z1)], [(x0, w0, z1), (x1, w1, z1), (x0, w1, z1)], [(x0, w1, z0), (x0, w0, z0), (x0, w0, z1)], [(x0, w1, z0), (x0, w0, z1), (x0, w1, z1)]]; tige((x0 + .012, w0 - .05, z0 + .012), (x0 + .012, w1 + .05, z0 + .012), .009, 4)
        for y in (2.36, 4.04): balustre(-9 + g * (i + .5), y, h * (i + 1), .60, .058)
    C.tri(T, 'tapis', None, 'menu')
    for y in (2.36, 4.04):
        a, b = V(-9.05, y, .80 + h * .5), V(-3.0, y, 3.6 + .80 + h * .1); C.poutre(a, b, .20, .13, 'stuc', 'menu'); up = V(0, 0, .95); C.dur([[(-9, y, 0), (-3, y, 3.6), (-3, y, 4.55)], [(-9, y, 0), (-3, y, 4.55), (-9, y, .95)]]); boite(-9.15, y, 0, .34, .34, 1.12, 'stuc', dur=True); boite(-9.15, y, 1.12, .42, .42, .07, 'marbre'); C.tour(-9.15, y, 1.19, [(.05, 0), (.05, .30), (.12, .36), (.12, .40), (.03, .42)], 'or', 10, 'menu', False); lampe_g(-9.15, y, 1.80, .16)
    fl = unary_union([rect(-9 + g * i, 0, -3.0, h * (i + 1) - .015) for i in range(21)]); C.plaque((0, 2.33, 0), (1, 0, 0), (0, 0, 1), fl, .11, 'ivoire', dur=False); C.plaque((0, 4.07, 0), (-1, 0, 0), (0, 0, 1), affinity.scale(fl, -1, 1, origin=(0, 0)), .11, 'ivoire', dur=False); C.plaque((-3.02, 3.2, 1.6), (0, 1, 0), (0, 0, 1), rect(-.9, -1.6, .9, 1.7), .08, 'ivoire', dur=False)
    for z in (.45, 1.15, 1.9): C.dur([[(-9 + z / .6 + .1, 2.4, z), (-3.1, 2.4, z), (-3.1, 4.0, z)], [(-9 + z / .6 + .1, 2.4, z), (-3.1, 4.0, z), (-9 + z / .6 + .1, 4.0, z)]])
    f = Polygon([(-8.35, .12), (-3.25, .12), (-3.25, 2.95)]); q = [V(x, 2.262, z) for x, z in list(f.exterior.coords)]
    for a, b in zip(q, q[1:]): barre(a, b, (0, -1, 0), .07, .04, 'or')
    for x in (-4.8, -6.4): z = (x + 9) * .6; barre((x, 2.262, .12), (x, 2.262, z - .30), (0, -1, 0), .07, .04, 'or')
    # lobby: outer walls and tall windows
    f = [(21.25, 1.5, 1.3, 3.4), (16.65, 1.5, 1.3, 3.4), (11.65, 1.5, 1.3, 3.4), (3.6, 1.3, 4.2, 1.9)]; W = C.mur((-18.75, -12.25), (-18.75, 12.25), 6.9, .4, 'ivoire', ouv=[fen_arc(*k) for k in f]); C.corniche(W, 6.1, 'd', .22, .30, 'stuc'); C.corniche(W, 0, 'd', .03, .20, 'marbre', 8.6, 24.3); [fenetre_g((-18.75, -12.25, 0), (0, 1, 0), *k) for k in f]; panneaux((-18.55, -3.55, 0), (0, 1, 0), 15.6, [(11.75, 13.35), (7.15, 8.75), (2.15, 3.75)], 1.14, 4.5, 1.5, 'damas')
    W = C.mur((-18.95, 12.25), (-12.0, 12.25), 6.9, .4, 'ivoire'); C.corniche(W, 6.1, 'd', .22, .30, 'stuc'); panneaux((-18.55, 12.05, 0), (1, 0, 0), 6.0, [], .34, 2.9, 1.9, 'raye'); W = C.mur((-12.0, -12.25), (-18.95, -12.25), 6.9, .4, 'ivoire', ouv=[fen_arc(2.4, 1.6, .9, 3.6)]); fenetre_g((-12.0, -12.25, 0), (-1, 0, 0), 2.4, 1.6, .9, 3.6)
    C.sol(rect(-18.95, -12.45, -12.0, 12.45), 6.7, 'plafond', .3, 'plafond')
    lambris((-18.55, -12.05, 0), (0, 1, 0), 24.1); lambris((-18.55, 12.05, 0), (1, 0, 0), 6.05); lambris((-12.5, -12.05, 0), (-1, 0, 0), 6.05, [(1.25, 2.95)])
    for i, (y, z, l_, h_) in enumerate(((11.0, 2.5, 1.35, 1.0), (6.7, 2.55, 1.35, 1.0), (2.1, 2.55, 1.35, 1.0), (-2.45, 2.5, 1.45, 1.05), (-5.3, 2.9, 1.3, .95))): tableau((-18.52, y, z), (0, 1, 0), l_, h_, i % 4)
    for i, (x, l_) in enumerate(((-16.7, 1.5), (-14.2, 1.2))): tableau((x, 12.02, 3.75), (1, 0, 0), l_, l_ * .72, (i + 1) % 4)
    for y in (-10.2, -7.0, -1.2, 2.4, 6.0, 9.6): boite(-15.55, y, 6.42, 6.4, .24, .28, 'stuc')
    # service stair and passage upstairs
    C.escalier(-17.5, -10.6, 0, 3.6, 90, 1.7, 6. / 21, 'bois_e', False, limon='acajou', ep=.045); C.sol(unary_union([rect(-18.55, -4.62, -12.5, -2.9), rect(-12.5, -4.5, -12.0, -2.9)]), 3.6, 'parquet', .26, 'plafond', 'stuc'); rampe((-16.6, -10.6, 0), (-16.6, -4.6, 3.6), .95, .16); rampe((-16.6, -4.6, 3.6), (-12.5, -4.6, 3.6), .95); rampe((-18.5, -2.92, 3.6), (-12.5, -2.92, 3.6), .95)
    for x in (-16.55, -13.6):
        for y in (-4.45, -3.05): C.colonne(x, y, 0, 3.34, .11, 'stuc', n=12, c='menu')
    # screen of the start: a panelled wall with its mirror
    W = C.mur((-14.4, 5.6), (-14.4, .4), 2.7, .24, 'acajou'); C.corniche(W, 2.52, 'gd', .06, .18, 'acajou'); C.corniche(W, 0, 'gd', .03, .22, 'acajou')
    for X, x in (((0, -1, 0), -14.52), ((0, 1, 0), -14.28)): panneaux((x, 5.6 if X[1] < 0 else .4, 0), X, 5.2, [], .34, 2.42, 1.3, 'damas')
    boite(-14.4, .4, 0, .34, .16, 2.78, 'acajou'); boite(-14.4, 5.6, 0, .34, .16, 2.78, 'acajou')
    # desk: low cover (reception in the west, reading table in the east: same volume)
    boitedur(-14.2, -3.4 - 2.1, 0, .72, 2.2, 1.06)
    # tea room and cloakroom: end walls are the wall above; ceilings with their beams
    C.sol(rect(-12.0, -12.45, 0, -8.0), 4.5, 'plafond', .3, 'plafond'); C.sol(rect(-12.0, 8.1, 0, 12.45), 3.5, 'plafond', .3, 'plafond')
    for x in (-10.3, -6.86, -3.43): boite(x, -10.0, 4.02, .22, 4.0, .20, 'stuc')
    panneaux((-12.0, -12.05, 0), (0, 1, 0), 4.0, [(1.4, 3.1)], .34, 3.6, 1.4, 'raye')
    # hall upstairs and cloakroom furniture
    for x in (-10.3, -6.86, -3.43):
        for s in (-1, 1): rideau((x + s * .98 - (.0 if s > 0 else .42), -11.92, 3.55), (1, 0, 0), .42, 3.4, .06)
        C.poutre((x - 1.45, -11.92, 3.6), (x + 1.45, -11.92, 3.6), .05, .05, 'or', 'menu')
    boite(-5.0, 9.15, 0, 2.8, .46, .98, 'acajou', c='gros', dur=True); boite(-5.0, 9.15, .98, 2.96, .60, .06, 'marbre', dur=True)
    for i in range(5): boite(-6.12 + i * .56, 8.905, .16, .44, .03, .66, 'acajou')
    for x in (-8.2, -9.3, -10.4):
        for y in (8.4, 11.6): tige((x, y, 0), (x, y, 1.86), .022, 6); tige((x - .25, y, .02), (x + .25, y, .02), .022, 4)
        tige((x, 8.4, 1.84), (x, 11.6, 1.84), .020, 6)
    # south hall wall arches: half drawn linen
    for s in (0, 1): rideau((-5.18 + s * 1.30, -7.42, 2.95), (1, 0, 0), .66, 2.85, .07)
    C.poutre((-5.4, -7.42, 3.0), (-3.0, -7.42, 3.0), .05, .05, 'or', 'menu')
    verse(); C.miroir(r)

    # ================= ACROSS THE MIDDLE =================
    N_ = C.mur((-12.25, 7.85), (12.25, 7.85), 8.3, .5, 'ivoire', ouv=[porte(9.85, 1.7, 2.4), porte(14.65, 1.7, 2.4)]); C.corniche(N_, 7.45, 'd', .26, .34, 'stuc'); C.corniche(N_, 7.20, 'd', .08, .10, 'or'); panneaux((-12, 7.6, 0), (1, 0, 0), 24, [(8.7, 10.5), (13.5, 15.3)], .34, 2.95, 1.7); panneaux((-12, 7.6, 0), (1, 0, 0), 24, [(3.4, 4.9), (11.1, 12.9), (19.1, 20.6)], 4.0, 6.9, 1.7); C.corniche(N_, 0, 'd', .03, .20, 'marbre', .4, 8.7); C.corniche(N_, 0, 'd', .03, .20, 'marbre', 15.8, 24.1)
    for x in (-2.4, 2.4):
        for s in (-1, 1): boite(x + s * .90, 7.85, 0, .12, .60, 2.46, 'acajou')
        boite(x, 7.85, 2.42, 2.0, .64, .14, 'acajou')
    for x in (-7.85, 7.85): boite(x, 7.57, 3.6, 1.12, .07, 2.36, 'acajou'); boite(x, 7.52, 3.95, .80, .03, .85, 'acajou'); boite(x, 7.52, 4.95, .80, .03, .80, 'acajou'); boite(x, 7.56, 5.96, 1.36, .16, .14, 'stuc'); C.tour(x + .42, 7.50, 4.62, [(0, -.03), (.035, 0), (0, .03)], 'or', 8, 'menu', False)
    ar = [12.25 - x for x in (0, 4.2, -4.2, 8.4, -8.4)]; S_ = C.mur((12.25, -7.75), (-12.25, -7.75), 8.3, .5, 'ivoire', ouv=[arc(u, 2.0, 2.9) for u in ar] + [fen_arc(u, 1.5, 5.1, 2.0) for u in ar], claveaux=None); [archivolte(S_, arc(u, 2.0, 2.9)) for u in ar]; [archivolte(S_, fen_arc(u, 1.5, 5.1, 2.0), 'd', .12) for u in ar]; C.corniche(S_, 7.45, 'd', .26, .34, 'stuc'); C.corniche(S_, 7.28, 'd', .06, .08, 'or'); [fenetre_g((12.25, -7.75, 0), (-1, 0, 0), u, 1.5, 5.1, 2.0) for u in ar]
    for x in (-10.2, -6.3, -2.1, 2.1, 6.3, 10.2): pilastre(x, -7.5, (0, 1, 0), 0, 3.25, .46); pilastre(x, -8.0, (0, -1, 0), 0, 4.1, .46); pilastre(x, -7.5, (0, 1, 0), 3.6, 7.3, .40)
    fa = [12.25 - x for x in (0, 3.43, -3.43, 6.86, -6.86, 10.29, -10.29)]; F_ = C.mur((12.25, -12.25), (-12.25, -12.25), 4.6, .4, 'ivoire', ouv=[fen_arc(u, 1.9, .45, 3.05) for u in fa]); [fenetre_g((12.25, -12.25, 0), (-1, 0, 0), u, 1.9, .45, 3.05) for u in fa]; C.corniche(F_, 3.95, 'd', .14, .24, 'stuc')
    for x in (0,):
        for s in (-1, 1): rideau((x + s * .98 - (.0 if s > 0 else .42), -11.92, 3.55), (1, 0, 0), .42, 3.4, .06)
    A_ = C.mur((-12.25, 12.25), (12.25, 12.25), 3.6, .4, 'ivoire', ouv=[fenetre(12.25 + x, 1.3, 1.75, .95) for x in (-9.3, -5, 5, 9.3)]); [paroi((-12.25, 12.25, 0), (1, 0, 0), fenetre(12.25 + x, 1.3, 1.75, .95), [12.25 + x + k for k in (-.65, -.217, .217, .65)], [1.75, 2.225, 2.70]) for x in (-9.3, -5, 5, 9.3)]; [murdur((x - .7, 12.2), (x + .7, 12.2), 1, 3) for x in (-9.3, -5, 5, 9.3)]
    # gallery floor, its landing, the ceiling round the glass roof
    hall = rect(-12.0, -7.5, 12.0, 7.6); G_ = unary_union([hall.difference(vide), rect(-3.0, 2.2, 3.0, 4.35)]); C.sol(G_, 3.6, 'parquet', .3, 'plafond', 'stuc'); C.priorite += [rect(-3, 2.2, 3, 4.3)]
    C.sol(rect(-12.0, -7.5, 12.0, 7.6).difference(vide), 8.3, 'plafond', .3, 'plafond', 'stuc'); [boite(x, y, 7.86, l, p, .14, 'or') for x, y, l, p in ((0, VS - .06, 19.2, .12), (0, VN + .06, 19.2, .12), (-VX - .06, -.45, .12, 9.6), (VX + .06, -.45, .12, 9.6))]
    # the glass roof
    trou_ = lambda p: abs(p.x - 1.4) < 1.2 and abs(p.y + 2.2) < .92; xs = [-9.5 + 1.1875 * i for i in range(17)]; ys = [-.45 + 0 * i for i in range(1)]
    for sg, y0 in ((-1, VS), (1, VN)):
        FF = lambda x, t: V(x, y0 + (-.45 - y0) * t, 8.3 + 1.2 * t); nn = (0, sg * .25, 1); ts = [0, .2, .4, .6, .8, 1.]
        for i, x in enumerate(xs):
            for a, b in zip(ts, ts[1:]):
                if not trou_((FF(x, a) + FF(x, b)) / 2): barre(FF(x, a), FF(x, b), nn, .06, .12, 'fer')
        for t in ts[:-1]:
            for i in range(0, 16, 4):
                if not any(trou_(FF((xs[i] * (4 - k) + xs[i + 4] * k) / 4, t)) for k in range(5)): barre(FF(xs[i], t), FF(xs[i + 4], t), nn, .045, .05, 'fer')
                else: [barre(FF(xs[i + k], t), FF(xs[i + k + 1], t), nn, .045, .05, 'fer') for k in range(4) if not trou_(FF((xs[i + k] + xs[i + k + 1]) / 2, t))]
        for x0, x1 in zip(xs, xs[1:]):
            for t0, t1 in zip(ts, ts[1:]):
                p = [FF(x0, t0), FF(x1, t0), FF(x1, t1), FF(x0, t1)]; m = (p[0] + p[2]) / 2
                if not trou_(m): vitre(p if sg < 0 else p[::-1], None, None if abs(m.x - 1.4) < 2.6 and abs(m.y + 2.2) < 2 else R.random() * .82)
    C.poutre((-9.5, -.45, 9.52), (9.5, -.45, 9.52), .12, .16, 'fer', 'menu')
    for x in (-9.5, 9.5): paroi((x, VS, 0), (0, 1, 0), Polygon([(0, 8.3), (9.5, 8.3), (4.75, 9.5)]), [1.1875 * i for i in range(9)], [8.3, 8.9, 9.5], .05, .05, 'fer')
    for x in xs[1::3]:
        tige((x, VS, 8.36), (x, VN, 8.36), .022, 5, 'fer'); tige((x, -.45, 8.36), (x, -.45, 9.5), .022, 5, 'fer')
        for s in (-1, 1): tige((x, -.45, 8.42), (x, -.45 + s * 2.4, 8.90), .018, 4, 'fer')
    Lp = math.hypot(4.75, 1.2)
    for o, X, Y, bl in (((-9.5, VS, 8.36), (1, 0, 0), (0, 4.75, 1.2), [(2.4, 1.1, 1.5), (3.6, 3.9, 1.3), (15.5, 1.6, 1.7), (17.6, 4.0, 1.4), (6.8, .5, .9)]), ((9.5, VN, 8.36), (-1, 0, 0), (0, -4.75, 1.2), [(1.5, 2.2, 2.0), (4.6, 1.6, 2.2), (4.2, 4.2, 1.5), (8.4, 3.6, 1.9), (9.3, .9, 1.5), (12.9, 2.0, 2.3), (15.2, 4.1, 1.7), (17.6, 1.8, 2.0)])):
        q = unary_union([tache(u, v, q_, R, .32, 22) for u, v, q_ in bl]).intersection(rect(.1, .05, 18.9, Lp - .05))
        if o[1] < 0: q = q.difference(rect(9.2, 1.6, 12.6, 4.4))
        C.plaque(V(o) + V(0, 0, .05), X, Y, q, .09, 'neige_t', c='menu', dur=False)
    for a, b, c in (((.25, -3.05, 8.86), (.55, -2.5, 8.35), (.62, -2.35, 7.6)), ((2.6, -2.2, 9.05), (2.35, -2.1, 8.4), (2.5, -1.8, 7.9)), ((1.45, -3.1, 8.83), (1.4, -2.9, 8.2), (1.2, -2.85, 7.75))): barre(a, b, (1, 0, 0), .06, .10, 'fer'); barre(b, c, (1, 0, 0), .06, .10, 'fer')
    # the fountain, frozen
    fx, fy = 0., -.6; C.tour(fx, fy, 0, [(2.72, 0), (2.72, .08), (2.62, .12), (2.62, .38), (2.72, .42), (2.76, .46), (2.76, .52), (2.16, .52), (2.20, .44), (2.22, .20)], 'marbre', 48); C.plaque((fx, fy, .35), (1, 0, 0), (0, 1, 0), Point(0, 0).buffer(2.23, 20), .04, 'glace_sol', '')
    C.tour(fx, fy, .36, [(.62, 0), (.62, .10), (.40, .18), (.28, .42), (.34, .48), (1.05, .54), (1.44, .62), (1.50, .70), (1.44, .70), (1.0, .60), (.30, .58), (.20, .72), (.17, 1.10), (.24, 1.22), (.60, 1.27), (.82, 1.33), (.86, 1.40), (.80, 1.40), (.5, 1.32), (.18, 1.32), (.13, 1.50), (.11, 1.84), (.18, 1.94), (.36, 2.00), (.40, 2.06), (.35, 2.06), (.12, 2.0), (.08, 2.10)], 'bronze', 26)
    def glacon(x, y, z, l, q): C.tour(x, y, z, [(0, -l), (q * .55, -l * .42), (q, 0)], 'glace', 6, 'menu', False)
    def voile_glace(rr, z0, z1, k, am, n=96, trou_a=(), J=9):   # curtains of ice: ribs, bulges, ragged mouths near the water
        A = np.linspace(0, 2 * pi, n + 1); f0 = R.uniform(0, 6); P = []
        def ray(a, t):
            g = float(fbm(math.cos(a) * 2.4 + 5, math.sin(a) * 2.4, t * 1.1 + rr, 3)) - .5; rb = abs(math.sin(k * a * .5 + f0 + .5 * math.sin(a * 3 + t * 2))) ** .7 - .55; return rr * (1.03 - .12 * math.sin(pi * min(1, t * 1.05)) + .14 * (1 - t) ** 3 + am * (rb * 1.3 + g * 1.7))
        for j in range(J + 1): t = j / J; P.append([V(fx + math.cos(a) * ray(a, t), fy + math.sin(a) * ray(a, t), z0 + (z1 - z0) * t) for a in A[:-1]]); P[-1].append(P[-1][0])
        ouvre = lambda i, j: any(abs((i + .5) / n - q) < w * math.sqrt(max(0., 1 - ((j + .5) / J / h_) ** 2)) for q, w, h_ in trou_a)
        C.tri([[list(p) for p in t] for j in range(J) for i in range(n) if not ouvre(i, j) for t in ([P[j][i], P[j][i + 1], P[j + 1][i + 1]], [P[j][i], P[j + 1][i + 1], P[j + 1][i]])], 'glace', None, 'menu')
        C.tri([[list(p) for p in t] for j in range(J) for i in range(n) if not ouvre(i, j) and any(ouvre((i + e) % n, j) for e in (-2, -1, 0, 1, 2)) for t in ([P[j + 1][i + 1], P[j][i + 1], P[j][i]], [P[j + 1][i], P[j + 1][i + 1], P[j][i]])], 'glace', None, 'menu')
    voile_glace(1.42, .36, 1.07, 22, .055, 144, ((.16, .040, .60), (.62, .045, .66)), 11); voile_glace(.80, .98, 1.77, 15, .07, 84, ((.36, .05, .5),), 9)
    for a0, w_, z_, rr in ((.16, .040, .80, 1.40), (.62, .045, .84, 1.40), (.36, .05, 1.38, .76)): [glacon(fx + math.cos(6.283 * a) * rr * 1.02, fy + math.sin(6.283 * a) * rr * 1.02, z_ + R.uniform(-.02, .05), R.uniform(.16, .40), R.uniform(.022, .042)) for a in np.linspace(a0 - w_ * 1.1, a0 + w_ * 1.1, 12)]; voile_glace(.36, 1.70, 2.43, 9, .08, 40, (), 6)
    for rr, z, n, lm in ((1.50, 1.04, 54, .42), (.86, 1.76, 34, .5), (.40, 2.42, 16, .36)):
        for i in range(n): a = (i + R.random()) / n * 2 * pi; glacon(fx + math.cos(a) * rr, fy + math.sin(a) * rr, z, lm * R.uniform(.25, 1), R.uniform(.018, .038))
    for rr, z in ((1.40, 1.05), (.76, 1.76), (.33, 2.42)): C.tour(fx, fy, z, [(rr, 0), (rr * .8, .05), (rr * .35, .06), (0, .05)], 'neige', 20, 'menu', False)
    lierre_matiere()
    def guirlande(a, b, fl):
        a, b = V(a), V(b); Lg = (b - a).length; n = int(Lg / .085)
        for i in range(n + 1):
            t = i / n; p = a.lerp(b, t) - V(0, 0, 4 * fl * t * (1 - t)); an = R.uniform(0, 6.28); X = V(math.cos(an), math.sin(an), 0); e = R.uniform(.17, .26); k = R.randrange(4); Y = (V(0, 0, -1) + V(R.uniform(-.6, .6), R.uniform(-.6, .6), 0)).normalized(); X = Y.cross(X.cross(Y)).normalized(); u, v = (k % 2) * .5, (k // 2) * .5; C.carte_feuille(p - Y * e * .5, X, Y, e, e, (u + .004, v + .004, u + .496, v + .496), 'lierre')
            if i % 9 == 4: C.tour(p.x, p.y, p.z - .10, [(0, 0), (.035, .02), (.045, .045), (.035, .07), (0, .09)], 'or', 7, 'menu', False)
        for q in (a, b): C.plaque(q - V(0, 0, .02), (b - a).normalized(), V(0, 0, 1), Polygon([(0, 0), (-.16, .09), (-.17, -.07), (0, 0), (.17, -.07), (.16, .09)]).buffer(.006, 1), .02, 'conf1', c='menu', dur=False); C.tri([[q + V(0, 0, 0), q + V(.05, .02, -.34), q + V(-.03, .02, -.36)]], 'conf1', None, 'menu')
    for x0, x1 in ((-8.0, -4.8), (-4.8, -1.6), (-1.6, 1.6), (1.6, 4.8), (4.8, 8.0)): guirlande((x0, VS + .13, 3.44), (x1, VS + .13, 3.44), R.uniform(.30, .38))
    for s in (-1, 1): [guirlande((s * 9.37, y0, 3.44), (s * 9.37, y1, 3.44), .34) for y0, y1 in ((VS, -2.0), (-2.0, 1.2), (1.2, VN))]
    for s in (-1, 1): guirlande((s * 3.05, 2.15, 3.44), (s * .02, 2.15, 3.44), .30)
    # its bronze heron
    tige((fx + .05, fy - .02, 2.40), (fx + .04, fy - .02, 2.78), .012, 6, 'bronze'); tige((fx - .05, fy + .02, 2.40), (fx - .02, fy + .02, 2.80), .012, 6, 'bronze'); C.tour(fx - .20, fy, 2.68, [(0, 0), (.045, .05), (.095, .15), (.115, .27), (.085, .40), (.03, .50), (0, .52)], 'bronze', 12, 'menu', False, penche=(0, 58)); C.tuyau([(fx + .20, fy, 2.93), (fx + .30, fy, 3.02), (fx + .30, fy, 3.12), (fx + .22, fy, 3.20), (fx + .23, fy, 3.30), (fx + .30, fy, 3.36)], .026, 'bronze', 8, 'menu'); tige((fx + .28, fy, 3.355), (fx + .56, fy, 3.33), .026, 6, 'bronze', .003); tige((fx - .22, fy, 2.74), (fx - .42, fy, 2.60), .035, 6, 'bronze', .01)
    for a in (45, 135, 225, 315): palmier(fx + 2.44 * math.cos(rad(a)), fy + 2.44 * math.sin(rad(a)), .52, .62, 1.15, 13, .24, .40)
    # the snow that came in
    px, py = 1.7, -2.6
    def tas(x, y): d = np.hypot(np.asarray(x) - px, (np.asarray(y) - py) * 1.1) / 1.75; return .008 + .36 * np.clip(1 - d ** 1.6, 0, 1) * (.75 + .5 * fbm(np.asarray(x) * 1.6, np.asarray(y) * 1.6)) - .05 * (fbm(np.asarray(x) * 4.2 + 3, np.asarray(y) * 4.2) > .62) * (d < .8)
    C.terre(tache(px, py, 1.72, R, .22, 34), tas, 'neige', .20, True, 'menu')
    for _ in range(46): a = R.uniform(0, 6.28); q = R.uniform(.2, 2.6); x, y = px + math.cos(a) * q, py + math.sin(a) * q; t = R.uniform(.05, .20); z = float(tas(x, y)) if q < 1.6 else .012; X = V(math.cos(a * 3), math.sin(a * 3), R.uniform(-.25, .25)); C.plaque((x, y, z + .02), X, X.cross(V(0, 0, 1)).cross(X), Polygon([(-t, -t * .5), (t * .8, -t * .3), (t * .2, t * .7)]), .005, 'glace', c='menu', dur=False)
    barre((.6, -3.4, .10), (2.4, -2.4, .34), (0, 0, 1), .06, .10, 'fer'); barre((2.3, -3.5, .05), (1.9, -2.2, .40), (0, 0, 1), .05, .08, 'fer'); barre((2.4, -2.4, .34), (2.9, -2.0, .08), (0, 0, 1), .06, .10, 'fer')
    # ================= FURNITURE (each side its own, the same volumes) =================
    # piano in the west
    def piano(x, y, d):
        c = [(-.77, -1.0), (.77, -1.0), (.77, -.15)] + [(.77 - .62 * (1 - math.cos(t)) * .5 - .10 * t, -.15 + 1.05 * t / pi + .0) for t in np.linspace(.3, pi, 9)] + [(-.05, 1.0), (-.45, 1.03), (-.77, .92)]; P = Polygon(c).buffer(0); X = V(math.cos(rad(d)), math.sin(rad(d)), 0); Y = V(-X.y, X.x, 0); o = V(x, y, 0); C.plaque(o + V(0, 0, .77), X, Y, P, .34, 'laque', c='menu', dur=False); C.plaque(o + V(0, 0, .965), X, Y, P.buffer(.03), .03, 'laque', c='menu', dur=False)
        f = lambda a, b, z: o + X * a + Y * b + V(0, 0, z); k = f(0, -1.12, .66); boite(k.x, k.y, .62, 1.5, .30, .09, 'laque', d); k = f(0, -1.13, .71); boite(k.x, k.y, .71, 1.30, .16, .02, 'blanc', d)
        for i in range(36):
            if i % 7 in (0, 1, 3, 4, 5): k = f(-.62 + i * .036 + .018, -1.09, .73); boite(k.x, k.y, .73, .016, .09, .012, 'laque', d)
        for a, b in ((-.60, -.85), (.60, -.85), (-.35, .75)): k = f(a, b, 0); C.tour(k.x, k.y, 0, [(.05, 0), (.035, .06), (.06, .35), (.075, .62)], 'laque', 10, 'menu', False)
        k = f(0, 0, 0); boitedur(k.x, k.y, 0, 1.5, 2.1, 1.0, d)
    piano(-6.4, -2.6, 25); a = rad(25); drap([(-6.4 - math.sin(a) * .52 - math.cos(a) * .02, -2.6 + math.cos(a) * .52, 1.64, 1.10, 1.02, 25)], 0, .30, .12, dur=False); boite(-5.72, -3.95, .42, .62, .32, .06, 'tapis', 25); [tige((-5.72 + i * .22, -3.95 + j * .12, 0), (-5.72 + i * .2, -3.95 + j * .1, .42), .016, 5, 'laque') for i in (-1, 1) for j in (-1, 1)]
    # gilded chairs stacked under a sheet in the east
    drap([(6.4, -2.6, 1.45, 1.9, .94, -25), (6.15, -2.35, .5, .5, 1.10, 10)], 0, .28, .12); [chaise(6.4 + i, -2.6 + j, z, k) for i, j, z, k in ((-1.15, -.75, 0, 40), (-.95, .85, 0, 130), (1.05, -.65, 0, -60), (1.10, .75, 0, 200))]
    for s in (-1, 1): drap([(s * 8.2 - s * .10, .6, .78, 1.9, .46, 0), (s * 8.55, .6, .22, 1.95, .92, 0)], 0, .26, .12); fantome(s * 4.9, -6.4, 2.1, .36)
    for s in (-1, 1):
        boite(s * 4.6, 6.1, 0, 2.0, 1.9, .30, 'acajou', c='gros', dur=True); barre((s * 4.6 - 1.0, 5.14, .28), (s * 4.6 + 1.0, 5.14, .28), (0, -1, 0), .05, .02, 'or')
        for i, (dx, dy, d) in enumerate(((-.6, -.4, 200), (.2, -.5, 180), (.7, .2, 150), (-.2, .4, 185))): x, y = s * 4.6 + dx, 6.1 + dy; tige((x, y, .30), (x, y, 1.28), .012, 5, 'fer'); [tige((x, y, .42), (x + math.cos(rad(k)) * .24, y + math.sin(rad(k)) * .24, .31), .009, 3, 'fer') for k in (0, 120, 240)]; q = V(math.cos(rad(d)), math.sin(rad(d)), 0); C.plaque((x, y, 1.36), q, V(q.y * .5, -q.x * .5, 1), rect(-.24, -.15, .24, .17), .012, 'fer', c='menu', dur=False); C.plaque(V(x, y, 1.385) + V(q.y, -q.x, 0) * -.018, q, V(q.y * .5, -q.x * .5, 1), rect(-.19, -.12, .20, .15), .004, 'blanc', c='menu', dur=False) if i % 2 == 0 else None
        chaise(s * 4.6 + .35, 6.5, .30, 170); chaise(s * 4.6 - .55, 6.35, .30, 190)
    # the cello and the double bass that nobody came back for
    matiere('vernis', **J_('plus_dedans_wood_floor', 1.1, (1.75, .80, .36), .30, relief=.3))
    def corde(x, y, z, d, e, pen):
        M = Matrix.Rotation(rad(d), 3, 'Z') @ Matrix.Rotation(rad(-pen), 3, 'X'); o = V(x, y, z); f = lambda a, b, c: o + M @ (V(a, b, c) * e); X, Z, N = M @ V(1, 0, 0), M @ V(0, 0, 1), M @ V(0, -1, 0)
        co = unary_union([affinity.scale(Point(0, .34).buffer(.225, 9), 1, .92), affinity.scale(Point(0, .72).buffer(.175, 9), 1, .95), rect(-.125, .3, .125, .75)]).difference(unary_union([Point(-.235, .555).buffer(.095, 7), Point(.235, .555).buffer(.095, 7)])).simplify(.004); co = affinity.scale(co, e, e, origin=(0, 0))
        C.plaque(f(0, 0, 0), X, Z, co, .17 * e, 'vernis', c='menu', dur=False); C.plaque(f(0, -.092, 0), X, Z, co.buffer(.012 * e, 2), .012 * e, 'vernis', c='menu', dur=False)
        C.poutre(f(0, -.10, .80), f(0, -.075, 1.42), .042 * e, .035 * e, 'laque', 'menu'); C.poutre(f(0, -.07, 1.36), f(0, -.02, 1.52), .05 * e, .05 * e, 'vernis', 'menu'); C.poutre(f(0, -.115, .16), f(0, -.13, .38), .05 * e, .018 * e, 'laque', 'menu'); C.plaque(f(0, -.125, .47), X, Z, rect(-.05 * e, -.045 * e, .05 * e, .045 * e), .012 * e, 'plancher', c='menu', dur=False); tige(f(0, 0, -.16), f(0, 0, .14), .008, 5, 'or')
        for i in range(4): tige(f(-.018 + i * .012, -.135, .38), f(-.012 + i * .008, -.095, 1.40), .0018, 3, 'or')
        [tige(f(s * .10, -.104, .50), f(s * .085, -.104, .62), .006 * e, 3, 'laque') for s in (-1, 1)]
    corde(-5.35, 6.72, .48, 12, 1.0, 14); corde(5.45, 6.74, .58, -14, 1.28, 12)
    # tea room
    for s in (-1, 1): table_ronde(s * 2.4, -9.0); table_ronde(s * 5.6, -10.4, ch=2 if s > 0 else 3); table_ronde(s * 9.4, -8.95, ch=3 if s > 0 else 2)
    for x, y, d in ((-3.4, -9.7, 30), (-1.7, -8.2 - .2, 200), (3.5, -9.6, -40), (6.8, -10.0, 80), (-6.9, -10.2, 270), (10.6, -9.4, 60), (-10.5, -9.5, 300), (-8.3, -11.2, 10), (8.0, -11.2, 170)): chaise(x, y, 0, d)
    chaise(4.0, -10.9, .22, 40, False, 90)
    boite(0, -11.35, 0, 3.4, .56, .92, 'acajou', c='gros', dur=True); boite(0, -11.35, .92, 3.52, .66, .05, 'marbre', dur=True)
    for i in range(4): boite(-1.26 + i * .84, -11.055, .14, .70, .03, .62, 'acajou')
    for i in range(22): x, y = R.uniform(-1.6, 1.6), R.uniform(-11.55, -11.15); C.tour(x, y, .97, [(.07, 0), (.075, .012), (.03, .015), (.035, .03), (.045, .07), (.04, .07), (0, .03)], 'blanc', 9, 'menu', False) if i % 3 else C.tour(x, y, .97, [(.038, 0), (.040, .19), (.015, .24), (.014, .31), (0, .31)], 'volet', 9, 'menu', False)
    for i in range(4):                                           # folding screen
        y0 = -10.55 + i * .53; q = V((-1) ** i * .32, 1, 0).normalized(); C.plaque((0 + 0, y0 + .265, 1.02), q, V(0, 0, 1), rect(-.27, -.94, .27, .94), .03, 'damas', dur=True, c='menu'); [C.poutre(V(0, y0 + .265, .08 if k < 2 else .08) + q * j * .275, V(0, y0 + .265, 1.98) + q * j * .275, .05, .05, 'acajou', 'menu') for k, j in enumerate((-1, 1))]; [C.poutre(V(0, y0 + .265, z) - q * .275, V(0, y0 + .265, z) + q * .275, .05, .06, 'acajou', 'menu') for z in (.10, 1.96)]
    # cloakroom: coats, wall of trunks, brass numbers
    def manteau(x, y, z, d, m, l=1.0):
        n = 13; A = np.linspace(0, 2 * pi, n + 1); M = Matrix.Rotation(rad(d), 3, 'Z'); f0 = R.uniform(0, 6); P = [[V(x, y, z) + M @ V(math.cos(a) * lx * (1 + .10 * math.sin(a * 4 + f0) * w), math.sin(a) * ly * (1 + .22 * math.sin(a * 5 + f0) * w), -h) for a in A] for lx, ly, h, w in ((.03, .03, .0, 0), (.10, .055, .035, 0), (.19, .08, .09, 0), (.235, .10, .17, .15), (.225, .10, .55 * l, .6), (.265, .13, 1.12 * l, 1))]; met(m, [t for k in range(5) for i in range(n) for t in ([P[k + 1][i], P[k + 1][i + 1], P[k][i + 1]], [P[k + 1][i], P[k][i + 1], P[k][i]])])
        for s in (-1, 1): p = V(x, y, z) + M @ V(s * .20, 0, -.14); q = V(x, y, z) + M @ V(s * .30, .04, -.72 * l); tige(p, q, .060, 9, m, .046)
        if R.random() < .45: P2 = [[V(x, y, z) + M @ V(math.cos(a) * lx, math.sin(a) * ly, -h) for a in A] for lx, ly, h in ((.06, .05, .0), (.135, .10, .03), (.16, .12, .09), (.11, .09, .14))]; met('fourrure', [t for k in range(3) for i in range(n) for t in ([P2[k + 1][i], P2[k + 1][i + 1], P2[k][i + 1]], [P2[k + 1][i], P2[k][i + 1], P2[k][i]])])
        for s in (-1, 1):
            f_ = lambda a, b, h: V(x, y, z) + M @ V(a, s * b, -h)
            for g_ in (-1, 1): t = [f_(g_ * .012, .118, .13), f_(g_ * .115, .108, .20), f_(g_ * .02, .128, .58 * l)]; met(m, [t, t[::-1]])
            [met('or', [[f_(.021, .136 + .012 * k_, h_ + .014), f_(.049, .136 + .012 * k_, h_ + .014), f_(.049, .136 + .012 * k_, h_ - .014)], [f_(.021, .136 + .012 * k_, h_ + .014), f_(.049, .136 + .012 * k_, h_ - .014), f_(.021, .136 + .012 * k_, h_ - .014)]][::1] + [[f_(.049, .136 + .012 * k_, h_ - .014), f_(.049, .136 + .012 * k_, h_ + .014), f_(.021, .136 + .012 * k_, h_ + .014)], [f_(.021, .136 + .012 * k_, h_ - .014), f_(.049, .136 + .012 * k_, h_ - .014), f_(.021, .136 + .012 * k_, h_ + .014)]]) for k_ in range(3) for h_ in ((.62 + .14 * k_) * l,)]
        tige(V(x, y, z), V(x, y, z + .07), .006, 3)
    for s in (-1, 1):
        for x in (8.2, 9.3, 10.4):
            y = 8.55
            while y < 11.5: manteau(s * x, y, 1.77, 0 + R.uniform(-12, 12), 'drap_m' + str(R.randrange(5)), R.uniform(.82, 1.05)); y += R.choice((.24, .3, .3, .42, .75))
    y = 8.45
    for z, h, bl in ((0, .62, ((.88, .60), (.92, .62), (.76, .58))), (.63, .52, ((.80, .56), (.95, .58), (.80, .54))), (1.16, .46, ((.96, .54), (.74, .52), (.84, .56))), (1.63, .36, ((.72, .46), (.9, .5), (.5, .42)))):
        y = 8.42 + R.uniform(0, .05)
        for lg, p in bl:
            m = R.choice(('cuir', 'acajou', 'drap_m1', 'cuir')); boite(R.uniform(-.05, .05), y + lg / 2, z, p, lg - .03, h - .01, m, 0); [boite(0, y + lg * k, z - .002, p + .03, .045, h + .004, 'drap_m0') for k in (.24, .76)]; [boite(sx * (p / 2 + .012), y + lg / 2, z + h * .56, .02, .10, .07, 'or') for sx in (-1, 1)]; y += lg
    boitedur(0, 9.72, 0, .62, 2.6, 2.0)
    for s in (-1, 1):
        boite(s * 5.0, 12.02, 1.0, 2.4, .04, .62, 'acajou')
        for i in range(30): x, z = s * 5.0 - 1.05 + (i % 10) * .233, 1.12 + (i // 10) * .19; C.tour(x, 11.985, z, [(0, -.008), (.036, -.008), (.036, .008), (0, .008)], 'or', 8, 'menu', False, penche=(90, 0))
        for k in range(3): boite(s * (4.2 + k * .5), 9.15, 1.04, .34, .26, R.uniform(.10, .2), R.choice(('cuir', 'drap_m1', 'drap_m2')), R.uniform(-20, 20))
    # lobbies: reception in the west
    boite(-14.2, -5.5, 0, .66, 2.2, .98, 'acajou', c='gros'); boite(-14.2, -5.5, .98, .80, 2.34, .06, 'marbre'); [boite(-14.55, -5.5 + i * .7, .16, .03, .56, .66, 'acajou') for i in (-1, 0, 1)]; C.tour(-14.3, -5.1, 1.04, [(.055, 0), (.055, .012), (.05, .03), (.03, .055), (.008, .06), (.008, .075), (0, .08)], 'or', 12, 'menu', False); lampe_g(-14.15, -6.3, 1.62, .12); C.tour(-14.15, -6.3, 1.04, [(.09, 0), (.09, .02), (.02, .05), (.018, .45)], 'or', 10, 'menu', False); boite(-14.1, -5.5, 1.04, .30, .42, .05, 'cuir', 6)
    boite(-12.54, -6.6, 1.15, .06, 1.7, 1.15, 'acajou')
    for i in range(35): y, z = -7.32 + (i % 7) * .24, 1.32 + (i // 7) * .21; tige((-12.58, y, z), (-12.62, y, z + .01), .006, 3); (R.random() < .7) and (ruban((-12.61, y, z), (-12.61, y, z - .07), (1, 0, 0), .014), ruban((-12.612, y, z - .06), (-12.612, y + .01, z - .13), (1, 0, 0), .04, 'conf1'))
    # reading room in the east
    boite(14.2, -5.5, .70, .84, 2.3, .06, 'acajou', c='gros'); [boite(14.2 + i * .32, -5.5 + j * .95, 0, .09, .09, .70, 'acajou') for i in (-1, 1) for j in (-1, 1)]; boite(14.2, -5.5, .28, .10, 1.9, .10, 'acajou'); [C.objet('d_livres_a', 14.2 + i, -5.5 + j, .76, k, dur=False) for i, j, k in ((.1, -.6, 20), (-.1, .5, 80))]; lampe_g(14.2, -5.0, 1.30, .12); C.tour(14.2, -5.0, .76, [(.09, 0), (.09, .02), (.02, .05), (.018, .42)], 'or', 10, 'menu', False); [chaise(14.2 + i, -5.5 + j, 0, k) for i, j, k in ((-.75, -.4, -90), (-.8, .6, -70), (.8, .1, 95))]
    for i, c_ in enumerate(((.30, .10, .07), (.10, .20, .16), (.42, .30, .16), (.13, .14, .22), (.55, .47, .34))): matiere('livre' + str(i), None, 1, c_, .7)
    def biblio(x, y, sx, l=1.42, h=2.25, p_=.36):                # a book case and its books, some leaning, some lying
        boite(x, y, 0, p_, l, .10, 'acajou'); boite(x, y, h, p_ + .08, l + .08, .07, 'acajou'); boite(x - sx * (p_ / 2 - .015), y, .1, .03, l, h - .1, 'acajou'); [boite(x, y + s * (l / 2 - .02), .1, p_, .04, h - .1, 'acajou') for s in (-1, 1)]; boitedur(x, y, 0, p_, l, h)
        for k in range(6):
            z = .10 + k * .36; boite(x, y, z, p_ - .02, l - .08, .028, 'acajou'); v = -l / 2 + .06
            while v < l / 2 - .10:
                g = R.random()
                if g < .10: v += R.uniform(.05, .16); continue
                if g < .17 and v < l / 2 - .32: [boite(x + sx * .03, y + v + .12, z + .03 + i * .035, .17, .23, .033, 'livre' + str(R.randrange(5)), R.uniform(-8, 8)) for i in range(R.randrange(2, 5))]; v += .27; continue
                e = R.uniform(.022, .052); hh = R.uniform(.19, .29); boite(x + sx * R.uniform(.02, .05), y + v + e / 2, z + .028, .17, e - .002, hh, 'livre' + str(R.randrange(5))); v += e
    for y in (6.95, 8.45): biblio(12.70, y, 1)
    for x, y, d in ((-13.1, 7.4, 90), (13.2, 3.2, -60)): C.objet('d_fauteuil_a', x, y, 0, d)
    C.objet('d_console', -12.85, 5.6, 0, 90); C.objet('d_cheminee_a', 18.25, 2.0, 0, -90); [drap([(s_ * 17.75, y_, .80, 1.85, .47, 0), (s_ * 18.12, y_, .24, 1.9, .93, 0)], 0, .24, .12) for s_, y_ in ((-1, 1.6), (1, 6.6))]; C.objet('d_malle', -16.9, 10.9, 0, 12); C.objet('d_malle', 16.8, 10.9, 0, 160); C.objet('d_horloge', 0, 7.35, 3.6, 0)
    for x, y in ((-15.9, 7.6), (-17.6, 11.2), (15.7, 7.4), (17.8, 11.0), (-13.2, -11.2), (13.2, -11.2)): palmier(x, y, 0, .8, 1.3, 13, .28, .52)
    for x, y in ((-11.2, -6.7), (11.2, -6.7), (-11.2, 6.8), (11.2, 6.8)): palmier(x, y, 0, .7, 1.2, 13, .27, .5)
    for x, y in ((-11.2, 6.7), (11.2, 6.7), (-10.9, -6.7), (10.9, -6.7)): palmier(x, y, 3.6, .7, 1.1, 11, .25, .46)
    # upstairs: mirrors, benches, pictures
    for x in (-10.0, -5.9, -2.0, 2.0, 5.9, 10.0): cadre_tableau((x, 7.6, 5.45), (1, 0, 0), .95 if abs(x) > 3 else .8, 1.7, 'glace_sol' if abs(x) < 7 else 'bois_e', .09)
    for s in (-1, 1): drap([(s * 4.2, 6.9, 1.7, .55, .46, 0)], 3.6, .22, .12); [chaise(s * (10.6 - i * .55), -6.9 + R.uniform(-.1, .1), 3.6, 180 + R.uniform(-15, 15)) for i in range(3)]; chaise(s * 11.4, 1.5, 3.6, s * 90); chaise(s * 11.4, 2.2, 3.6, s * 90)
    C.modele(O + '/modeles/Chandelier_01/Chandelier_01.gltf', 0, -.45, 5.35, 0, taille=2.1, tris=2800, dur=None, m_tex=512); tige((0, -.45, 7.3), (0, -.45, 9.5), .02, 6)
    # carpets
    for s in (-1, 1):
        for x, y, l, p, z in ((s * 13.6, -.9, 2.6, 1.5, .012), (s * 10.6, 3.2, 2.9, 1.5, .014)): C.plaque((x, y, z), (1, 0, 0), (0, 1, 0), rect(-l / 2, -p / 2, l / 2, p / 2), .014, 'tapis', dur=False, c='menu'); [C.plaque((x, y + j * (p / 2 - .10), z + .009), (1, 0, 0), (0, 1, 0), rect(-l / 2, -.03, l / 2, .03), .004, 'tapis_b', '', dur=False, c='menu') for j in (-1, 1)]
    C.objet('d_tapis_1', -16.3, 3.1, .004, 90, 1.2, dur=False); C.objet('d_tapis_1', 16.3, 3.1, .004, 90, 1.2, dur=False)
    for i, c_ in enumerate(((.93, .80, .56), (.95, .92, .84), (.80, .50, .47), (.50, .72, .66))): matiere('bal' + str(i), None, 1, c_, .22, lisse_n=88)
    for i in range(34):
        k = R.random(); x, y = (R.choice((-1, 1)) * R.uniform(9.9, 11.6), R.uniform(-7.0, 6.9)) if k < .45 else (R.uniform(-11, 11), R.uniform(-7.2, -5.6)) if k < .7 else (R.uniform(-11.5, 11.5), R.choice((-11.7, -8.3)))
        if min(math.hypot(x - a_, y - b_) for a_, b_ in ((-11.2, -6.7), (11.2, -6.7), (-11.2, 6.8), (11.2, 6.8), (-4.9, -6.4), (4.9, -6.4), (0, -11.3))) < .55 or abs(x) > 11.75: continue
        ballon(x, y, .0, R.uniform(.11, .17), 'bal' + str(R.choice((0, 0, 1, 1, 2, 3))), R.uniform(-25, 25), R.uniform(.72, 1.))
    for x, y, z in ((-7.2, 6.1, 3.28), (-6.9, 5.9, 3.28), (-7.1, 5.6, 3.28), (7.6, 5.8, 3.28), (7.3, 6.2, 3.28), (-10.8, -.2, 3.28), (-10.6, .2, 3.28), (10.7, 2.6, 3.28), (-3.4, -9.4, 4.18), (-3.1, -9.7, 4.18), (5.1, -9.0, 4.18), (5.4, -9.3, 4.18), (9.0, -10.6, 4.18)):   # the last ones still hold to the ceilings, their string hanging
        r_ = R.uniform(.13, .17); ballon(x, y, z - r_ * 2.05, r_, 'bal' + str(R.choice((0, 1, 1, 2))), R.uniform(-6, 6)); C.cable((x, y, z - r_ * 2.05), (x + R.uniform(-.1, .1), y + R.uniform(-.1, .1), z - R.uniform(1.0, 1.5)), .0, .003, 'blanc', 3)
    for i, (x, z, l_, s_) in enumerate(((-7.2, 2.0, 1.2, 1), (-2.5, 1.95, 1.4, 1), (2.5, 1.95, 1.4, 1), (7.2, 2.0, 1.2, 1), (-9.4, 1.9, 1.3, -1), (-5.6, 1.9, 1.1, -1), (0, 2.3, 1.3, -1), (5.6, 1.9, 1.1, -1), (9.4, 1.9, 1.3, -1))): tableau((x, 12.05 if s_ > 0 else 8.1, z), (s_, 0, 0), l_, l_ * .70, i % 4)
    lambris((-12.0, 12.05, 0), (1, 0, 0), 24.0, h=.92); lambris((12.0, 8.1, 0), (-1, 0, 0), 24.0, [(8.70, 10.50), (13.50, 15.30)], h=.92)
    # what the ball has left: confetti, streamers, masks, glasses
    for i in range(1500):
        if i < 500: a, q = R.uniform(0, 6.28), 2.2 * math.sqrt(R.random()); x, y, z = fx + math.cos(a) * q, fy + math.sin(a) * q, .374
        elif i < 1250: x, y, z = R.gauss(0, 5.2), R.gauss(-1.5, 3.0), .006
        else: x, y, z = R.uniform(-11.5, 11.5), R.uniform(-11.6, -8.2), .006
        if abs(x) > 11.8 or z < .1 and (-11.9 > y or y > 7 or math.hypot(x - fx, y - fy) < 2.8 or 2.2 < y < 4.2 and abs(x) > 2.6 and abs(x) < 9.2): continue
        a = R.uniform(0, 6.28); q = R.uniform(.011, .024); u, v = V(math.cos(a), math.sin(a), R.uniform(-.15, .15)) * q, V(-math.sin(a), math.cos(a), R.uniform(-.15, .15)) * q * R.uniform(.6, 1); p = V(x, y, z + R.uniform(0, .004)); met('conf' + str(R.randrange(3)), [[p - u - v, p + u - v, p + u + v], [p - u - v, p + u + v, p - u + v]])
    def serpentin(p, Lg, m, r0=.05):
        p = V(p); n = int(Lg / .055); a0 = R.uniform(0, 6); q = [p + V(math.cos(a0 + i * .75) * r0 * (1 + i * .02), math.sin(a0 + i * .75) * r0 * (1 + i * .02), -Lg * i / n) for i in range(n + 1)]
        for a, b in zip(q, q[1:]): w = V(0, 0, .011); met(m, [[a - w, b - w, b + w], [a - w, b + w, a + w]])
    for i in range(26): c = R.randrange(3); x, y = (R.uniform(-9.2, 9.2), VS + .05) if c == 0 else (R.uniform(-9.2, 9.2), VN - .05) if c == 1 else (R.choice((-9.45, 9.45)), R.uniform(-4.8, 4)); serpentin((x, y, R.choice((4.6, 3.35, 3.35))), R.uniform(.6, 1.9), 'conf' + str(R.randrange(3)))
    for i in range(18): x, y = R.gauss(0, 5), R.uniform(-6.6, 1.8); a = R.uniform(0, 6); q = [V(x + math.cos(a + k * .5) * .03 * k * .5, y + math.sin(a + k * .5) * .03 * k * .5, .012 + .002 * (k % 3)) for k in range(16)]; (math.hypot(x - fx, y - fy) > 3) and [ruban(b, c, (0, 0, 1), .02, 'conf' + str(i % 3)) for b, c in zip(q, q[1:])]
    masque_ = Polygon([(math.cos(a) * .10 * (1 + .25 * math.cos(2 * a)), math.sin(a) * .055 + (.02 if abs(math.cos(a)) > .6 else 0)) for a in np.linspace(0, 6.28, 18)]).buffer(0).difference(unary_union([Point(-.045, .005).buffer(.018, 3), Point(.045, .005).buffer(.018, 3)]))
    for x, y, z, d in ((.9, -3.05, .535, 20), (-2.35, -1.4, .535, 80), (-6.0, -2.3, 1.05, 40), (4.2, -8.7, .02, 130), (-14.0, -4.8, 1.05, 100)): C.plaque((x, y, z), (math.cos(rad(d)), math.sin(rad(d)), .05), (-math.sin(rad(d)), math.cos(rad(d)), .12), masque_, .006, R.choice(('or', 'conf1')), c='menu', dur=False)
    for x, y, z in ((-1.9, -2.3, .52), (-2.05, -2.2, .52), (2.4, .4, .52), (-.6, -3.1, .52), (-6.9, -3.1, .98), (4.9, -3.4, 0)): C.tour(x, y, z, [(.034, 0), (.034, .004), (.005, .010), (.004, .10), (.026, .125), (.030, .17), (.027, .17), (.02, .13), (0, .122)], 'glace', 10, 'menu', False)
    C.terre(tache(7.4, 1.6, .42, R, .25, 18), lambda x, y: .004 + .10 * np.clip(1 - (np.hypot(np.asarray(x) - 7.4, np.asarray(y) - 1.6) / .42) ** 1.4, 0, 1), 'conf1', .14, False, 'menu')
    for _ in range(160): a, q = R.uniform(0, 6.28), .55 * R.random() ** .8; x, y = 7.4 + math.cos(a) * q, 1.6 + math.sin(a) * q; w = R.uniform(.014, .028); z = .012 + .10 * max(0, 1 - (q / .42) ** 1.4); u, v = V(math.cos(a * 5), math.sin(a * 5), R.uniform(-.4, .4)) * w, V(-math.sin(a * 5), math.cos(a * 5), R.uniform(-.4, .4)) * w; p = V(x, y, z); met('conf' + str(R.randrange(3)), [[p - u - v, p + u - v, p + u + v], [p - u - v, p + u + v, p - u + v]])
    C.poutre((8.05, 1.35, .10), (9.32, 1.18, 1.42), .032, .032, 'plancher', 'menu'); C.plaque((7.98, 1.36, .07), (.13, 1, 0), (-.25, .03, 1), Polygon([(-.20, -.07), (.20, -.07), (.15, .07), (-.15, .07)]), .06, 'cuir', c='menu', dur=False)
    # lamps
    for s in (-1, 1): lampe_g(s * 9.3, 10.0, 2.72, .15, 60); lampe_g(s * 4.4, 10.2, 2.72, .15, 46); lampe_g(s * 15.6, 6.2, 4.7, .19, 120); lampe_g(s * 15.4, -1.2, 4.7, .19, 110); lampe_g(s * 6.2, 6.0, 2.85, .13, 34); lampe_g(s * 2.6, 7.35, 5.6, .12, 22); lampe_g(s * 15.0, -8.0, 4.7, .19, 90)
    [tige((s * x, y, 5.2), (s * x, y, 6.4), .012, 5) for s in (-1, 1) for x, y in ((15.6, 6.2), (15.4, -1.2), (15.0, -8.0))]
    # ================= OUTSIDE =================
    C.terre(Polygon([(-70, -12.6), (70, -12.6), (70, -40), (-70, -40)]), lambda x, y: -.35 - lisse(-23, -30, y) * 2.2 + (fbm(x * .25, y * .25) - .5) * .25, 'neige', 4., False, 'menu'); C.terre(unary_union([rect(-70, -12.6, -19.0, 45), rect(19.0, -12.6, 70, 45), rect(-19.0, 12.5, 19.0, 45)]), lambda x, y: -.30 + (fbm(x * .2, y * .2) - .5) * .3, 'neige', 5., False, 'menu')
    # the sea, its foam, a headland and its lighthouse
    matiere('mer_p', None, 17., (.075, .150, .175), .22, relief=.75, relief_jeu='esct_toits_neige_n_512.webp', jeu='esct_snow_02_d.webp'); matiere('roche_p', None, 9., (.42, .40, .38), .95, jeu='esct_snow_02_d.webp', relief_jeu='esct_toits_neige_n_512.webp')
    for x0, x1 in zip(np.linspace(-420, 420, 13), np.linspace(-420, 420, 13)[1:]): [C.tri([[(x0, b_, -2.32), (x0, a_, -2.32), (x1, a_, -2.32)], [(x0, b_, -2.32), (x1, a_, -2.32), (x1, b_, -2.32)]], 'mer_p', None, 'menu') for a_, b_ in ((-60, -27), (-120, -60), (-420, -120))]
    for k in range(5): xs_ = np.linspace(-80, 80, 41); ys_ = [-28.9 - k * 1.9 - 1.1 * math.sin(x * .21 + k * 2) - .7 * math.sin(x * .53 + k) for x in xs_]; w_ = [(.30 + .34 * abs(math.sin(x * .37 + k * 1.3))) * (1 - k * .13) for x in xs_]; C.tri([t for i in range(40) for t in ([(xs_[i], ys_[i], -2.28), (xs_[i + 1], ys_[i + 1], -2.28), (xs_[i + 1], ys_[i + 1] + w_[i + 1], -2.28)], [(xs_[i], ys_[i], -2.28), (xs_[i + 1], ys_[i + 1] + w_[i + 1], -2.28), (xs_[i], ys_[i] + w_[i], -2.28)])], 'neige', None, 'menu')
    def cap_(x, y): x, y = np.asarray(x), np.asarray(y); d = np.hypot((x - 46) / 26., (y + 78) / 13.); return -2.9 + 8.5 * np.clip(1 - d ** 2.4, 0, 1) ** .55 * (.78 + .44 * fbm(x * .13, y * .13))
    C.terre(affinity.scale(Point(46, -78).buffer(26, 16), 1, .52), cap_, 'neige', 2.6, False, 'menu'); C.terre(affinity.scale(Point(46, -78).buffer(27, 16), 1, .54), lambda x, y: np.minimum(cap_(x, y) + .5, 1.6 + 1.5 * fbm(np.asarray(x) * .3, np.asarray(y) * .3)), 'roche_p', 2.6, False, 'menu')
    zc = float(cap_(33., -77.)); C.tour(33, -77, zc - .5, [(1.35, 0), (1.25, 1.0), (.98, 7.6), (1.30, 7.9), (1.30, 8.2), (.80, 8.2), (.80, 9.5), (1.0, 9.6), (.1, 10.4), (0, 10.9)], 'facade', 14, 'menu', False); C.tour(33, -77, zc + 7.75, [(.70, 0), (.70, 1.2)], 'globe', 10, 'menu', False); boite(36.5, -77.5, float(cap_(36.5, -77.5)) - .5, 4.2, 2.6, 2.6, 'facade')
    for i in range(12): a = -36 + i * 6.05; C.plaque((a + 3, -22.4, .02), (1, 0, 0), (0, 1, 0), rect(-2.95, -.2, 2.95, .2), .20, 'facade', c='menu', dur=False); C.plaque((a + 3, -22.4, .62), (1, 0, 0), (0, 1, 0), rect(-2.95, -.18, 2.95, .18), .14, 'facade', c='menu', dur=False); boite(a, -22.4, -.4, .5, .5, 1.25, 'facade'); C.plaque((a + 3, -22.4, .72), (1, 0, 0), (0, 1, 0), rect(-2.95, -.2, 2.95, .2), .07, 'neige', c='menu', dur=False); [boite(a + .55 + k * .54, -22.4, .1, .14, .14, .48, 'facade') for k in range(10)]
    for x in (-22, -13, -4.4, 4.4, 13, 22): C.tour(x, -20.6, -.35, [(.16, 0), (.16, .3), (.07, .5), (.05, 3.4), (.10, 3.45), (.02, 3.6)], 'fer', 9, 'menu', False); C.tour(x, -20.6, 3.25, [(.05, 0), (.17, .16), (.17, .42), (.04, .56), (0, .7)], 'blanc', 9, 'menu', False); C.tour(x, -20.6, 3.82, [(.20, 0), (.10, .08), (0, .10)], 'neige', 9, 'menu', False)
    for i, x in enumerate((-10.6, -8.2, 8.6, 11.0, 13.4)): m = ('volet', 'blanc', 'volet', 'raye', 'blanc')[i]; boite(x, -19.0, -.3, 1.6, 1.5, 2.1, m); C.tri([[(x - .95, -19.9, 1.75), (x, -19.9, 2.5), (x, -18.1, 2.5)], [(x - .95, -19.9, 1.75), (x, -18.1, 2.5), (x - .95, -18.1, 1.75)], [(x, -19.9, 2.5), (x + .95, -19.9, 1.75), (x + .95, -18.1, 1.75)], [(x, -19.9, 2.5), (x + .95, -18.1, 1.75), (x, -18.1, 2.5)]], 'neige', None, 'menu'); boite(x, -18.24, -.2, .8, .04, 1.8, 'acajou')
    def aile(x0, y0, x1, y1, h=12.):                             # a wing of the hotel, shutters closed
        a, b = V(x0, y0, 0), V(x1, y1, 0); X = (b - a).normalized(); Lg = (b - a).length; N = X.cross(V(0, 0, 1)); C.plaque(a.lerp(b, .5) + V(0, 0, h / 2 - .4), X, V(0, 0, 1), rect(-Lg / 2, -h / 2, Lg / 2, h / 2), .5, 'facade', dur=False, c='menu')
        for k in range(int(Lg / 2.6)):
            for e in range(3): p = a + X * (1.5 + k * 2.6) + N * .27 + V(0, 0, 1.0 + e * 3.7); C.plaque(p + V(0, 0, .95), X, V(0, 0, 1), rect(-.55, -.95, .55, .95), .06, 'volet', dur=False, c='menu'); C.plaque(p + V(0, 0, -.06) + N * .08, X, V(0, 0, 1), rect(-.75, -.05, .75, .07), .2, 'neige', dur=False, c='menu')
        for z in (3.9, 7.6, 11.3): C.plaque(a.lerp(b, .5) + N * .3 + V(0, 0, z), X, V(0, 0, 1), rect(-Lg / 2, -.12, Lg / 2, .12), .3, 'facade', dur=False, c='menu')
    aile(-27, 30, -27, -10); aile(27, -10, 27, 30); aile(-26, 24, 26, 24)
    verse()
    for (c, m) in [k for k in C.T if k[0] == 'gros']:            # small faces take their light on their corners
        g, p = [], []
        for P, U in C.T[c, m]: (g if np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1).sum() / 2 > .42 else p).append((P, U))
        C.T[c, m] = g
        if p: C.T.setdefault(('menu', m), []).extend(p)
        if not g: del C.T[c, m]
    C.soleil((.30, -.92, .27), (1, .84, .62), 8.6); C.ciel((.66, .74, .88), (.84, .86, .88), 1.6); C.infos['mer'] = 's'
    C.air(image='jour', lum=1.3, dens=.0075, brume=[.34, .37, .41], chaud=[.74, .58, .38], base=0, fonte=.02, rase=1, haut=[-.02, .30, .92], sous=[.13, .125, .115], rais=1.9, teinte=[.90, .97, 1.06], mouille=.15, flaques=0, plancher=[.075, .078, .085], film=dict(expo=1.62, sat=1.10, ct=.13, pied=.5, froid=[-.004, .001, .008], chaud=[1.05, 1, .93]))
    C.releve = (1.3, .30, .07, (1.06, 1., .92))
    C.masque(lambda P, N, clair: lisse(3.3, 1.5, np.hypot(P[..., 0] - 1.7, (P[..., 1] + 2.6) * 1.1) + (fbm(P[..., 0] * 1.4, P[..., 1] * 1.4) - .5) * 2.6) * (N[..., 2] > .6) * (P[..., 2] < 1.) * .95)
    C.limites([(-18.5, -12.0), (18.5, -12.0), (18.5, 12.0), (-18.5, 12.0)]); C.departs([-16.2, 3.0, 0, 0], [16.2, 3.0, 0, 180], [0, -5.3, 0])
    C.camera('fontaine', (-8.2, -4.3, 1.6), (1, 0, 2.0)); C.camera('galerie', (-10.5, 5.6, 5.2), (3, -3, .8), 68); C.camera('the', (-11.2, -11.2, 1.65), (3, -9.0, 1.35), 68)
