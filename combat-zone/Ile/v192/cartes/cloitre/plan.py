# Le Cloître · forêt de Valsonne · 7 h 20, après la pluie. A small Cistercian cloister eaten by the wood.
LIEU = 'Forêt de Valsonne · 7 h 20, après la pluie'
exec(compile(open(S + '/v192/cartes/moi.py').read(), 'moi.py', 'exec'), globals())
def plan(C):
    R = C.R
    dechire_large(C); enduit_simple(C)
    mat_l('mousse', 'aerial_grass_rock', 1.0, (.72, .88, .42), relief=1.3, td=768, tn=512, arm=False)
    mat_l('mur', 'mossy_stone_wall', 2.2, (3.5, 3.4, 3.1), relief=1.3, dessus='mousse', mouille=.3)
    mat_l('taille', 'large_sandstone_blocks_01', 1.7, (1.18, 1.18, 1.10), gris=.3, relief=1.3, dessus='mousse', mouille=.25)
    mat_j('bloc', 'concrete_floor_02', 1.9, (1.70, 1.66, 1.48), relief=1.1, dessus='mousse', mouille=.3)
    mat_l('sol', 'brown_mud_02', 2.4, (2.2, 2.05, 1.8), mouille=1., td=768, tn=512)
    mat_l('sousbois', 'leaves_forest_ground', 2.4, (1.55, 1.42, 1.20), dessus='mousse', mouille=.7, tn=640, qn=70)
    mat_j('pre', 'leafy_grass', 2.2, (.40, .60, .27), relief_de='', dessus='mousse_pre', mouille=.5); mat_l('mousse_pre', 'aerial_grass_rock', 1.3, (.44, .74, .50), relief=1.3, td=768, tn=512, arm=False)
    mat_l('dalle', 'monastery_stone_floor', 2.6, (2.3, 2.26, 2.06), gris=.7, relief=1.4, dessus='mousse', mouille=.85)
    mat_l('chaux', 'worn_mossy_plasterwall', 2.4, (1.38, 1.36, 1.25), arm=False, tn=512)
    mat_j('bois', 'worn_planks', 2.0, (1.5, 1.45, 1.36), relief=1.2); mat_j('planches', 'worn_planks', 2.0, (1.4, 1.36, 1.30)); mat_j('poutres', 'plus_dedans_old_wood_floor', 1.7, (2.5, 2.3, 2.0), relief=1.2); mat_j('rouille', 'rusty_metal_02', 1.6, (.72, .60, .52), arm=True, metal=1)
    matiere('ecorce', None, 1.4, (1.05, 1.07, .92), jeu='n_ecorce_hetre.webp', dessus='mousse')
    lierre_matiere(); MAT['lierre']['teinte'] = [3.3, 3.3, 2.2]; matiere('filet', None, 1, (.80, .88, .90), .05, verre=1, opacite=.17)
    MO = ('mur', 'bloc', 'mur', 'taille')
    matiere('coupe', None, 1, (.36, .26, .15), .9)
    # ---------- The ground ----------
    def sol_f(x, y):
        x, y = np.asarray(x, np.float64), np.asarray(y, np.float64); n = fbm(x * .45 + 3, y * .45 + 9) - .5; n2 = fbm(x * 1.6, y * 1.6 + 4) - .5
        carre = lisse(9.2, 8.7, np.abs(x)) * lisse(-8.3, -7.7, y) * lisse(12., 11.3, y); jardin = lisse(6.05, 5.7, np.abs(x)) * lisse(-5.4, -4.7, y) * lisse(5.15, 4.8, y); puits = lisse(3.5, 3.0, np.hypot(x, y)); axe = lisse(1.0, .6, np.abs(y)) * jardin
        z = (-.03 + n * .17 + n2 * .05) * (1 - carre) + carre * (-.075 + n2 * .03); z = z + jardin * (.075 + n * .16 + n2 * .06) * (1 - puits) * (1 - axe * .9)
        d = np.maximum(np.maximum(np.abs(x) - 18.8, -12.9 - y), y - 12.6); return z + lisse(0, 9, d) * (fbm(x * .09, y * .09 + 2) - .42) * 3.2 - lisse(14, 26, d) * 2.4
    lim = Polygon([(-18.5, -9.5), (-16, -12.5), (16, -12.5), (18.5, -9.5), (18.5, 9), (15, 12), (-15, 12), (-18.5, 9)]); vivier = rect(-5.5, -11.4, 5.5, -8.6); carre = rect(-8.8, -7.75, 8.8, 11.6); garth = rect(-6, -5, 6, 5)
    bord = unary_union([carre] + [tache(x, -7.75 + R.uniform(-.2, .15), R.uniform(.35, .7), R) for x in np.arange(-8.4, 8.6, .8)]).intersection(rect(-8.8, -8.55, 8.8, 11.6)); large = rect(-19.4, -13.2, 19.4, 12.8)
    C.terre(garth, sol_f, 'pre', .55); C.terre(bord.difference(garth).difference(vivier), sol_f, 'sol', .8); C.terre(large.difference(bord).difference(vivier), sol_f, 'sousbois', .95); C.terre(rect(-46, -42, 46, 42).difference(large), sol_f, 'sousbois', 2.9, dur=False, c='menu')
    C.dur([[(-8.6, -7.7, 0), (8.6, -7.7, 0), (8.6, -5, 0)], [(-8.6, -7.7, 0), (8.6, -5, 0), (-8.6, -5, 0)]] + [[(s * a, -5, 0), (s * b, -5, 0), (s * b, 7.6, 0)][::s] for s in (1, -1) for a, b in ((5.8, 8.6),)] + [[(s * 5.8, -5, 0), (s * 8.6, 7.6, 0), (s * 5.8, 7.6, 0)][::s] for s in (1, -1)] + [[(-8.6, 5, 0), (8.6, 5, 0), (8.6, 10.5, 0)], [(-8.6, 5, 0), (8.6, 10.5, 0), (-8.6, 10.5, 0)]])
    # ---------- West half (its brother comes by the mirror) ----------
    r = C.repere()
    # 1. the west range
    WR = C.mur((-13, -12.4), (-13, 11.6), 4.6, .8, 'mur', ouv=[arc(5.8, 2.0, 2.9), arc(17.0, 2.0, 2.9), fen_arc(11.6, 1.2, 1.15, 1.5), trou(9.0, 3.2, .42, 3)], haut=[(0, 2.1), (3, 2.5), (5, 3.5), (8, 3.7), (9.4, 3.3), (13, 4.3), (18, 4.7), (21, 4.1), (24, 4.5)], casse=.4, couronne=2.2); [voussoirs(C, WR, u, z, q, .30, .035, 'bloc', n) for u, z, q, n in ((5.8, 1.9, 1.0, 13), (17.0, 1.9, 1.0, 13), (11.6, 2.05, .6, 9))]
    C.corniche(WR, 3.02, 'gd', .07, .13, 'bloc', 7.2, 21); pierres(C, WR, 'd', 22, 'bloc'); pierres(C, WR, 'g', 22, 'bloc')
    for y in (-9.4, -4.3, 1.9, 7.6):
        for s in (1, -1):
            if s == 1 and y in (1.9, -4.3): continue
            C.plaque((-13 + s * .38, y, 0), (s, 0, 0), (0, 0, 1), Polygon([(0, -.1), (.85, -.1), (.85, 1.5), (.55, 1.75), (.55, 2.35), (0, 2.75)]), .62, 'taille', casse=.02)
            C.plaque((-13 + s * .38, y, 0), (s, 0, 0), (0, 0, 1), Polygon([(0, -.1), (.95, -.1), (.95, .30), (.85, .38), (0, .38)]), .74, 'bloc', dur=False)
    # 2. the outer wall of the west walk, prolonged by the terrace
    W2 = C.mur((-8.8, -7.8), (-8.8, 11.6), 3.3, .6, 'mur', ouv=[arc(1.95, 1.8, 2.5), arc(9.7, 1.8, 2.5), arc(18.05, 1.6, 5.50, 3.3), trou(5.6, 2.35, .30, 8)], haut=[(0, 1.7), (1, 2.9), (3.6, 3.2), (5.6, 2.9), (8, 3.3), (11.6, 3.5), (12.6, 4.25), (16.6, 4.3), (17.0, 5.9), (19.4, 6.5)], casse=.22, couronne=1.6); [voussoirs(C, W2, u, z, q, .28, .035, 'bloc', 11) for u, z, q in ((1.95, 1.6, .9), (9.7, 1.6, .9), (18.05, 4.7, .8))]
    pierres(C, W2, 'd', 14, 'bloc'); pierres(C, W2, 'g', 14, 'bloc'); C.corniche(W2, 3.12, 'd', .08, .14, 'bloc', 12.9, 16.6)
    # 3. the arcade on the garth, west side
    def arcade(a, b, L, trav, haut, casse, h=3.3, corn=None):
        op, vs, col, seuils = [], [], [], []
        for k, u0, u1, n in trav:
            if k == 'porte': q = (u1 - u0) / 2; op.append(arc((u0 + u1) / 2, u1 - u0, 1.72 + q)); vs.append(((u0 + u1) / 2, 1.72, q, .28)); continue
            q = (u1 - u0 - (n - 1) * .26) / (2 * n); zs = min(1.98, 2.62 - q); cs = [u0 + q + i * (2 * q + .26) for i in range(n)]; op.append(unary_union([rect(u0, .95, u1, zs)] + [Point(c, zs).buffer(q, 16).intersection(rect(c - q, zs - .01, c + q, zs + q + 1)) for c in cs])); vs += [(c, zs, q, .22) for c in cs]; col += [(c + q + .13, zs) for c in cs[:-1]]; seuils.append((u0, u1))
        M = mur_nu(C, a, b, h, .5, 'taille', ouv=op, haut=haut, casse=casse); top = lambda u: float(np.interp(u, *zip(*haut)))
        for u, z, q, e in vs:
            if top(u) > z + q + .22: voussoirs(C, M, u, z, q, e, .03, 'bloc', 11 if q > .7 else 9)
        for u, z in col:
            p = M['o'] + M['X'] * u; ax = math.degrees(math.atan2(M['N'].y, M['N'].x))
            if top(u) > z + .1: jumelles(C, p.x, p.y, 1.03, z - 1.03, .098, ax)
            else: jumelles(C, p.x, p.y, 1.03, z - 1.03, .098, ax, casse=(.62, .34))
        for u0, u1 in seuils: C.plaque(M['o'] + V(0, 0, .99), M['X'], M['N'] * -1, rect(u0 - .02, -.32, u1 + .02, .32), .09, 'bloc', casse=.012)
        if corn: C.corniche(M, corn, 'gd', .06, .11, 'bloc')
        return M
    A1 = arcade((-6, -5), (-6, 4.75), 9.75, [('muret', .5, 3.75, 2), ('porte', 4.1, 5.9, 1), ('muret', 6.25, 9.5, 2)], [(0, 1.0), (.9, 1.15), (1.7, 1.7), (2.2, 2.75), (3.2, 3.2), (6, 3.5), (8, 3.4), (9.75, 3.9)], .2)
    for y in (-1.02, 1.02): C.plaque((-6, y, 1.68), (1, 0, 0), (0, 1, 0), rect(-.31, -.18, .31, .18), .10, 'bloc', dur=False)
    # ribs left over the west walk: the vault fell long ago
    for y, t0, t1 in ((1.0 + .12, -1, 1), (3.1, -1, 1), (-1.1, -1, -.25), (-3.0, -1, .1), (-3.0, .62, 1)): nervure(C, (-8.5, y), (-6.25, y), 2.02, .95, .20, .30, 'bloc', 16, t0, t1)
    for y in (1.12, 3.1, -1.1, -3.0): C.tour(-8.47, y, 0, [(.20, 0), (.20, .12), (.15, .2), (.135, .26), (.13, 1.74), (.17, 1.78), (.17, 1.82), (.24, 2.0), (.24, 2.06)], 'bloc', 8, c='menu', dur=False)
    # 5. chapter room (west half of its walls)
    C.mur((-4.6, 7.8), (-4.6, 11.2), 3.0, .5, 'mur')
    # 6. the stair and its landing
    C.escalier(-10.05, 3.9, 0, 3.3, 90, 1.8, mat='bloc', use=.014)
    C.sol(rect(-11.15, 9.55, -8.8, 11.6), 3.3, 'dalle', .3, dos='mur', tranche='bloc', casse=.03); C.mur((-11.0, 11.6), (-11.0, 9.62), 3.02, .3, 'mur'); C.mur((-11.0, 9.75), (-9.1, 9.75), 3.02, .28, 'mur')
    C.plaque((-11.03, 3.9, 0), (0, 1, 0), (0, 0, 1), Polygon([(-.25, 0), (5.8, 0), (5.8, 3.9), (5.4, 3.72), (.3, .72), (-.25, .72)]), .24, 'mur', dos='mur', casse=.03); C.plaque((-11.03, 3.9, 0), (0, 5.1, 3.0), (0, -3.0, 5.1), rect(.62, .56, 6.3, .68), .34, 'bloc', dur=False); C.mur((-11.03, 11.6), (-11.03, 9.65), 1.0, .26, 'mur', bas=3.3, casse=.12)
    # 8. garden: the steps of the pool
    for i, z in enumerate((-.6, -.3)): C.plaque((-5.5 + .0, -10, z - .15), (1, 0, 0), (0, 0, 1), rect(0, -.3, .68 - .34 * i, .15), 2.8, 'bloc', casse=.012)
    # covers
    C.mur((-11.2, -3.5), (-11.2, -1.1), 2.0, .5, 'mur', haut=[(0, 1.7), (.5, 2.0), (1.6, 2.15), (2.4, 1.9)], casse=.14, couronne=3)
    gisant(C, -8.0, -2.6)
    pave(C, -3.9, -2.95, -.05, 1.25, .85, .50, 'taille', tour=14, irr=.03); pave(C, -3.98, -2.92, .45, .98, .72, .50, 'bloc', tour=3, irr=.03); chapiteau(C, -3.15, -2.5, .02, .27, .42, 40, True); C.plaque((-3.98, -3.30, .72), (1, .05, 0), (0, 0, 1), unary_union([Point(0, 0).buffer(.17, 8).difference(Point(0, 0).buffer(.115, 8)), rect(-.025, -.12, .025, .12), rect(-.12, -.025, .12, .025)]), .05, 'bloc', '', 'bloc', 'menu', False)
    PI = C.mur((-4.55, 2.6), (-3.75, 2.6), 2.2, .75, 'taille', haut=[(0, 2.0), (.4, 2.35), (.8, 2.1)], casse=.12)
    pave(C, -4.15, 2.6, -.05, 1.05, 1.0, .28, 'bloc')
    C.mur((-4.1, -7.62), (-3.3, -7.62), 2.3, .75, 'taille', haut=[(0, 2.2), (.4, 2.4), (.8, 2.0)], casse=.12); pave(C, -3.7, -7.62, -.05, 1.05, 1.0, .25, 'bloc')
    pave(C, -10.6, -8.2, -.06, 1.15, 1.10, .28, 'bloc', tour=9, irr=.02); chapiteau(C, -10.6, -8.2, .21, .47, .80, 12)
    for x0, x1, y0, y1 in ((-9.2, -6.9, -10.8, -9.7),):
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): C.mur(a, b, .55, .2, 'bloc', casse=.03)
        C.sol(rect(x0, y0, x1, y1), .48, 'sousbois', .5, dur=True)
    # the wall of the close, seen all round
    for a, b, h in (((-18.75, 9.15), (-18.75, -9.55), 2.2), ((-18.75, -9.6), (-16.15, -12.75), 2.0), ((-16.2, -12.75), (-9.4, -12.75), 1.9), ((-18.75, 9.1), (-15.1, 12.3), 2.3), ((-15.15, 12.2), (-12, 12.0), 3.0)):
        l = math.hypot(b[0] - a[0], b[1] - a[1]); C.mur(a, b, h, .5, 'mur', haut=[(l * t, h + R.uniform(-.55, .45)) for t in np.linspace(0, 1, max(3, int(l / 1.8)))], casse=.28, couronne=1.8, dur=False)
    # stumps of the south arcade
    C.mur((-5.75, -5), (-4.05, -5), .95, .5, 'taille', haut=[(0, 1.05), (.8, .95), (1.7, .6)], casse=.08); jumelles(C, -3.1, -5, -.02, 1., .10, 90, casse=(1.25, .8)); jumelles(C, -1.75, -5, -.02, 1., .10, 90, casse=(.5, .34))
    C.mur((-13, 11.6), (-11.9, 11.6), 4.4, .8, 'mur', haut=[(0, 4.4), (1.1, 5.2)], casse=.2)
    C.miroir(r)
    # ---------- The middle ----------
    # 3. north arcade, 5 bays, its parapet is the one of the terrace
    A2 = arcade((-6.25, 5), (6.25, 5), 12.5, [('muret', .55, 2.35, 2), ('porte', 2.95, 4.75, 1), ('muret', 5.35, 7.15, 2), ('porte', 7.75, 9.55, 1), ('muret', 10.15, 11.95, 2)], [(0, 4.2), (.9, 4.3), (.95, 3.3), (2.25, 3.3), (2.3, 4.2), (4, 4.35), (6.2, 4.25), (8, 4.3), (10.2, 4.3), (10.25, 3.3), (11.55, 3.3), (11.6, 4.1), (12.5, 4.2)], .09, corn=3.08)
    revet(C, A2, 'g', 'chaux', manque=.55, zone=rect(0, 1.9, 12.5, 3.0))
    # ends of the terrace over the two corners of the walk
    for s in (1, -1): WC = C.mur((s * -8.6, 5) if s > 0 else (6.0, 5), (-6.0, 5) if s > 0 else (8.6, 5), 4.25, .5, 'taille', ouv=[arc(1.3, 1.8, 2.6)], haut=[(0, 4.3), (2.6, 4.2)], casse=.1); voussoirs(C, WC, 1.3, 1.7, .9, .26, .03, 'bloc', 11)
    X = [-8.5, -6.0, -3.6, -1.2, 1.2, 3.6, 6.0, 8.5]; trou_v = tache(-4.75, 5.35, .95, random.Random(4), .35); trou_e = tache(4.75, 5.35, .95, random.Random(9), .35)
    for a, b in zip(X, X[1:]): C.voute(a, 5.25, b, 7.5, 2.03, .92, 'mur', arete=True, n=12, trous=(trou_v if a == -6. else trou_e if a == 3.6 else None)); C.col.pop()
    for x in X[1:-1]:
        nervure(C, (x, 5.25), (x, 7.5), 2.03, .92, .16, .30, 'bloc', 14)
        for y, k in ((7.42, 1), (5.32, -1)): C.tour(x, y, 0, [(.20, 0), (.20, .12), (.15, .2), (.135, .26), (.13, 1.74), (.17, 1.78), (.17, 1.82), (.24, 2.0), (.24, 2.06)], 'bloc', 8, c='menu', dur=False)
    for a, b in zip(X, X[1:]):
        if a in (-6., 3.6): nervure(C, (a, 7.5), (b, 5.25) if a < 0 else (b, 5.25), 2.03, .92, .09, .14, 'bloc', 12, -1, .05); nervure(C, (b, 7.5), (a, 5.25), 2.03, .92, .09, .14, 'bloc', 12, -1, .05); continue
        nervure(C, (a, 5.25), (b, 7.5), 2.03, .92, .09, .14, 'bloc', 12); nervure(C, (a, 7.5), (b, 5.25), 2.03, .92, .09, .14, 'bloc', 12)
    terrasse = rect(-8.8, 4.95, 8.8, 11.6).difference(trou_v).difference(trou_e)
    C.sol(terrasse, 3.3, 'dalle', .28, dos='mur', tranche='bloc', casse=.05)
    # north wall of the walk and the chapter room
    N1 = mur_nu(C, (-8.8, 7.8), (8.8, 7.8), 3.04, .6, 'mur', ouv=[arc(8.8 + x, 1.7, 2.45) for x in (-3, 0, 3)]); [voussoirs(C, N1, 8.8 + x, 1.6, .85, .26, .035, 'bloc', 11) for x in (-3, 0, 3)]; revet(C, N1, 'd', 'chaux', manque=.5); revet(C, N1, 'g', 'chaux', manque=.35, zone=rect(4.4, 0, 13.2, 3)); pierres(C, N1, 'd', 10, 'bloc')
    N2 = mur_nu(C, (-4.6, 10.45), (4.6, 10.45), 3.04, .5, 'mur', ouv=[]); revet(C, N2, 'd', 'chaux', manque=.3)
    for a, b in ((-4.35, -1.5), (-1.5, 1.5), (1.5, 4.35)): C.voute(a, 8.1, b, 10.2, 2.0, .95, 'chaux', arete=True, n=12); C.col.pop(); nervure(C, (a, 8.1), (b, 10.2), 2.0, .95, .09, .15, 'bloc', 12); nervure(C, (a, 10.2), (b, 8.1), 2.0, .95, .09, .15, 'bloc', 12)
    for x in (-1.5, 1.5):
        nervure(C, (x, 8.1), (x, 10.2), 2.0, .95, .15, .26, 'bloc', 14)
        for y in (8.16, 10.14): C.tour(x, y, 0, [(.18, 0), (.18, .1), (.13, .18), (.12, 1.72), (.16, 1.76), (.16, 1.8), (.22, 1.98), (.22, 2.04)], 'bloc', 8, c='menu', dur=False)
    for x, y, lx, ly in ((0, 10.02, 8.6, .36), (-4.17, 8.95, .36, 1.7), (4.17, 8.95, .36, 1.7)): pave(C, x, y, 0, lx - .06, ly - .05, .38, 'mur'); pave(C, x, y, .38, lx, ly, .09, 'bloc', irr=.008)
    C.dallage(rect(-4.3, 8.1, 4.3, 10.2), 0, 'dalle', (.62, .62), .06, c='menu')
    # 4. the fountain-house
    G = []
    for k in range(8):
        a0, a1 = rad(22.5 + 45 * k), rad(67.5 + 45 * k); p0, p1 = (2.9 * math.cos(a0), 2.9 * math.sin(a0)), (2.9 * math.cos(a1), 2.9 * math.sin(a1)); L = math.dist(p0, p1); W = C.mur(p0, p1, 3.2, .42, 'taille', ouv=[arc(L / 2, 1.62, 2.45)]); G.append(W); voussoirs(C, W, L / 2, 1.64, .81, .27, .035, 'bloc', 11)
        for u in (L / 2 - .92, L / 2 + .92): C.plaque(W['o'] + W['X'] * u + V(0, 0, 1.58), W['X'], W['N'] * -1, rect(-.16, -.27, .16, .27), .11, 'bloc', dur=False)
        C.tour(p0[0], p0[1], -.03, [(.40, 0), (.40, .14), (.35, .20), (.33, .30), (.27, .36), (.26, 1.5), (.31, 1.55), (.33, 1.66), (.27, 1.70), (.26, 3.0), (.31, 3.06), (.31, 3.2)], 'bloc', 8, tourne=22.5 + 45 * k)
    C.tour(0, 0, 3.12, [(2.66, 0), (3.22, 0), (3.30, .06), (3.30, .15), (2.60, .15), (2.60, 0)], 'bloc', 8, tourne=22.5, dur=False)
    nc = 13
    for i in range(nc):                                      # the cone: courses of flat stones, one third fallen to the south-east
        r1 = 3.46 * (1 - i / nc) + .10; r0 = max(.0, r1 - .74); z = 3.27 + i * .205; ns = max(7, int(2 * pi * r1 / .62)); o = R.uniform(0, 6.28)
        for j in range(ns):
            a, b = o + 2 * pi * j / ns + .012, o + 2 * pi * (j + 1) / ns - .012; m = math.degrees((a + b) / 2) % 360; dd = abs((m - 315 + 180) % 360 - 180)
            if dd < 47 + i * 4.5 + R.uniform(-9, 9): continue
            e = r1 * R.uniform(.975, 1.02); h = .215 * R.uniform(.92, 1.0); q = [np.array([math.cos(t) * s, math.sin(t) * s, z + zz]) for zz in (0, h) for s, t in ((r0, a), (e, a), (e, b), (r0, b))]
            C.tri([[q[f[0]], q[f[1]], q[f[2]]] for f in ((4, 5, 6), (4, 6, 7), (0, 2, 1), (0, 3, 2), (1, 2, 6), (1, 6, 5), (0, 4, 7), (0, 7, 3), (0, 1, 5), (0, 5, 4), (3, 6, 2), (3, 7, 6))], 'bloc', None, 'gros')
    C.sol(Polygon([(2.86 * math.cos(rad(22.5 + 45 * k)), 2.86 * math.sin(rad(22.5 + 45 * k))) for k in range(8)]), .015, 'dalle', .12, dos='')
    for s in (1, -1): C.dallage(rect(3.1, -.85, 5.75, .85) if s > 0 else rect(-5.75, -.85, -3.1, .85), .0, 'dalle', (.8, .55), .10, c='menu')
    C.dur([[(s * 2.8, -.95, 0), (s * 6.2, -.95, 0), (s * 6.2, .95, 0)][::s] for s in (1, -1)] + [[(s * 2.8, -.95, 0), (s * 6.2, .95, 0), (s * 2.8, .95, 0)][::s] for s in (1, -1)])
    C.tour(0, 0, .01, [(1.30, 0), (1.30, .13), (1.24, .15), (1.0, .18), (.93, .24), (.90, .56), (1.0, .70), (1.12, .76), (1.14, .80), (1.14, .94), (1.10, .96), (.98, .96), (.95, .90), (.93, .62), (0, .60)], 'bloc', 24)
    C.tour(0, 0, .55, [(.16, 0), (.13, .2), (.12, .62), (.18, .66), (.18, .70), (.12, .74), (.36, .86), (.42, .95), (.40, .99), (.32, .95), (0, .93)], 'bloc', 14, dur=False); C.tour(0, 0, 1.45, [(.10, 0), (.06, .10), (.09, .2), (.03, .30), (0, .32)], 'bloc', 10, dur=False); boite(C, 0, 0, .9, .5, .5, .85)
    C.sol(Point(0, 0).buffer(.965, 24), .86, 'eau', .01, dos='', dur=False, c='verre'); C.sol(Point(0, 0).buffer(.36, 16), 1.505, 'eau', .01, dos='', dur=False, c='verre')
    for k in range(5):
        a = rad(20 + 72 * k); pp = [(math.cos(a) * d, math.sin(a) * d, z) for d, z in ((.41, 1.53), (.47, 1.50), (.52, 1.36), (.555, 1.12), (.575, .87))]; C.tuyau(pp, .011, 'filet', 6, c='verre')
    # 7. the wall of the church
    og = [ogive(12 + x, 2.0, 3.7, 0) for x in (-6.4, 0, 6.4)]; og = [affinity.translate(q, 0, 4.25) for q in og]
    E = C.mur((-12, 11.65), (12, 11.65), 8.6, .9, 'taille', ouv=og + [trou(15.0, 7.4, .5, 6)], haut=[(0, 5.4), (1.5, 6.2), (3, 8.2), (5, 9.0), (7.4, 8.8), (9, 8.3), (11, 8.9), (13, 9.0), (14.8, 8.0), (16, 7.8), (18.6, 9.1), (20.5, 8.5), (22.4, 6.4), (24, 5.6)], casse=.45, claveaux=(.30, .04, 'bloc'), couronne=1.4)
    C.corniche(E, 4.02, 'd', .10, .16, 'bloc'); pierres(C, E, 'd', 26, t=(.3, .6), sail=.05)
    for x in (-9.2, -3.2, 3.2, 9.2): C.plaque((x, 11.25, 3.2), (0, -1, 0), (0, 0, 1), Polygon([(0, 0), (.55, 0), (.55, 2.2), (.32, 2.6), (.32, 3.7), (0, 4.3)]), .55, 'taille', casse=.02, dur=True)
    for q, x, reste in ((og[0], 5.6, 1.), (og[1], 12., .0), (og[2], 18.4, .55)):              # tracery: whole, gone, half gone
        qi = q.buffer(-.0); lan = [affinity.translate(ogive(x + s * .50, .78, 2.35, 0), 0, 4.25).intersection(rect(x - 2, 4.37, x + 2, 9)) for s in (-1, 1)]; ro = Point(x, 7.0).buffer(.36, 12); T = qi.difference(unary_union(lan + [ro]))
        T = T.intersection(rect(x - 1.05, 4.2, x + 1.05, 9) if reste == 1. else unary_union([tache(x - .85, 4.7, .75, R), tache(x + .95, 7.0, .55, R), tache(x - .5, 7.75, .5, R)]) if reste == 0. else unary_union([rect(x - 1.05, 4.2, x - .02, 9), tache(x + .4, 7.6, .6, R)])); C.plaque(E['o'] + E['N'] * .0, E['X'], E['Y'], unary_union([p for p in polys(T) if p.area > .02]), .16, 'bloc', casse=.01, dur=False)
        if reste == 1.:
            for s in (-1, 1): voussoirs(C, E, x + s * .5, 5.95, .39, .09, .0, 'bloc', 9, ep=.24, ry=.66)
    # tomb slab standing on the terrace, and its foot
    C.plaque((0, 6.05, 4.3), (1, 0, .03), (-.03, 0, 1), unary_union([rect(-.55, -1.05, .55, .75), Point(0, .75).buffer(.55, 14).intersection(rect(-.56, .74, .56, 1.31))]), .17, 'bloc', casse=.012); C.plaque((0, 5.95, 4.55), (1, 0, .03), (-.03, 0, 1), unary_union([rect(-.07, -.75, .07, .75), rect(-.33, .15, .33, .29)]), .07, 'bloc', dur=False); pave(C, 0, 6.05, 3.28, 1.45, .5, .2, 'bloc', irr=.01)
    # 8. pool, beech across it
    for z, mat, ep in ((-.90, 'sol', .1),): C.sol(rect(-5.6, -11.5, 5.6, -8.5), z, mat, ep, dos='')
    for a, b in (((-5.62, -11.5), (5.62, -11.5)), ((5.62, -8.5), (-5.62, -8.5))): C.mur(a, b, .92, .26, 'mur', bas=-.92, dur=True)
    for s in (-1, 1): C.mur((s * 5.62, -8.4) if s < 0 else (s * 5.62, -11.6), (s * 5.62, -11.6) if s < 0 else (s * 5.62, -8.4), .92, .26, 'mur', bas=-.92)
    C.dallage(rect(-6.05, -12.0, 6.05, -8.0).difference(rect(-5.5, -11.4, 5.5, -8.6)), .06, 'bloc', (.85, .62), .04, ep=.16, c='menu')
    C.sol(rect(-5.5, -11.4, 5.5, -8.6), -.745, 'eau', .01, dos='', dur=False, c='verre')
    T0, T1 = V(-2.9, -13.0, -.05), V(3.95, -7.35, 2.62); pt = [T0.lerp(T1, t) + V(math.sin(t * 5) * .16, math.cos(t * 4) * .12, math.sin(t * pi) * .10) for t in np.linspace(0, 1, 11)]; rr = [.56, .47, .43, .42, .41, .40, .38, .36, .33, .29, .24]; tronc(C, pt, rr, 'ecorce', 14, 1.3)
    AX = (T1 - T0).normalized()
    for t, s_, u, l, q in ((.50, 1, .5, 2.4, .13), (.62, -1, .35, 2.8, .14), (.74, 1, .8, 2.5, .13), (.84, -1, .7, 2.9, .13), (.92, 1, .3, 2.6, .12), (.985, -1, .1, 2.4, .13), (.985, 1, .5, 2.7, .12)):
        p = T0.lerp(T1, t); d = (AX * R.uniform(.7, 1.1) + V(-AX.y, AX.x, 0) * s_ * R.uniform(.6, 1.) + V(0, 0, u)).normalized(); k = [p]; e = d.copy()
        for _ in range(4): e = (e + V(R.uniform(-.28, .28), R.uniform(-.28, .28), R.uniform(-.10, .26))).normalized(); k.append(k[-1] + e * l / 4)
        tronc(C, k, [q, q * .8, q * .6, q * .38, q * .12], 'ecorce', 7, 1.3, False, c='menu')
        for i in range(1, 5):
            for _ in range(2): g = ((k[i] - k[i - 1]).normalized() + V(R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.4, .8))).normalized(); a = q * (.42 - .07 * i); m_ = k[i] + g * R.uniform(.35, .6); tronc(C, [k[i], m_, m_ + (g + V(R.uniform(-.4, .4), R.uniform(-.4, .4), .25)).normalized() * R.uniform(.35, .7)], [a, a * .6, .006], 'ecorce', 5, 1.3, False, c='menu', bout=False)
    # ---------- Things that tell a story, one side is not the other ----------
    herbe = ('herbe', 'herbe', 'fougere', 'plante', 'ortie'); f = lambda x, y: float(sol_f(x, y))
    C.gravats(-3.0, -13.25, 1.25, .62, 26, ('bloc', 'sol'), (.06, .24), fond='sol', dur=False)
    for k in range(19):                                      # the roots in the air
        a = rad(360 * k / 19 + R.uniform(-14, 14)); o = T0 + V(-.05, -.04, .1); l = R.uniform(.45, 1.15); D = (V(.76, .62, 0).cross(V(0, 0, 1)) * math.cos(a) + V(0, 0, 1) * math.sin(a) - V(.45, .37, 0) * R.uniform(.2, .8)).normalized(); w = V(R.uniform(-.25, .25), R.uniform(-.25, .25), R.uniform(-.3, .2)); tronc(C, [o + D * .15, o + D * l * .45, o + D * l * .8 + w * .5, o + D * l * 1.1 + w], [.15, .085, .045, .012], 'ecorce', 6, 1.3, False, c='menu')
    # west yard: wood stack, carved stones on beams; east yard: broken cart, bench
    buches(C, -17.4, 3.4, f(-17.4, 3.4) - .03, 2.9, 1.05, 91, ecorce='poutres', coupe='coupe'); buches(C, -17.4, 6.7, f(-17.4, 6.7) - .03, 2.6, .85, 88, ecorce='poutres', coupe='coupe')
    boite(C, 17.2, 4.9, 0, 1.7, 5.6, 1.0)
    for y in (-6.3, -4.4): C.poutre((-17.9, y, .09), (-15.2, y + .1, .10), .16, .18, 'poutres', use=.012)
    for x, y, lx, ly, h, m in ((-17.3, -5.3, .7, 2.1, .62, 'bloc'), (-16.4, -5.35, .6, 1.8, .45, 'taille'), (-15.6, -5.4, .55, 1.5, .7, 'bloc')): pave(C, x, y, .18, lx, ly, h, m, tour=R.uniform(-4, 4), irr=.02); pave(C, -x, y, .0, lx, ly, h + .18, m, tour=R.uniform(-4, 4), irr=.02)
    C.tour(-17.2, -5.9, .80, [(.18, 0), (.2, .05), (.3, .3), (.34, .34), (.34, .42), (0, .43)], 'bloc', 12, dur=False); C.tour(16.3, -5.6, .64, [(.2, 0), (.2, .16), (.15, .2), (.15, .34), (0, .35)], 'bloc', 12, dur=False)
    cx, cy = 17.0, 4.9                                          # the cart, one wheel gone
    for y in np.arange(-1.3, 1.31, .24): C.poutre((cx - .72, cy + y, .78 + y * .06), (cx + .72, cy + y, .52 + y * .06), .22, .035, 'poutres', 'menu', use=.006)
    for s, z in ((-1, .84), (1, .57)): C.poutre((cx + s * .74, cy - 1.45, z - .10), (cx + s * .74, cy + 2.7, z + .10), .09, .13, 'poutres', 'menu', use=.006); C.poutre((cx + s * .74, cy - 1.3, z + .32), (cx + s * .74, cy + 1.3, z + .46), .04, .20, 'poutres', 'menu', use=.006)
    C.poutre((cx - 1.0, cy, .62), (cx + 1.0, cy, .30), .10, .10, 'rouille', 'menu'); roue(C, cx - .98, cy, .60, .60, .08, 90, 4, bois='poutres'); roue(C, cx + .75, cy - 2.0, .10, .60, .08, 30, 84, bois='poutres')
    C.objet('d_lanterne', -2.4, 9.98, .47, 20); C.objet('d_lanterne', 2.1, 10.02, .47, -30); C.lampe(-2.4, 9.72, .72, (1, .64, .32), 105); C.lampe(2.1, 9.76, .72, (1, .64, .32), 105)
    C.objet('d_lanterne', -7.6, -2.2, .94, 60); C.lampe(-7.55, -2.1, 1.2, (1, .64, .32), 18)
    for x in (-3.6, 3.6): C.poutre((x, 7.5, 1.96), (x, 7.02, 2.02), .025, .025, 'rouille', 'menu'); C.objet('d_lanterne', x, 7.04, 1.70, 30, dur=False); C.lampe(x, 6.92, 1.80, (1, .64, .32), 42)
    for x, y, d, p in ((.8, 9.2, 40, 4),): C.objet('d_banc_eglise', x, y, 0, d, .9, penche=(p, 0), dur=False)
    grille(C, 6.32, -12.75, 0, 1.24, 2.15, 6); grille(C, 8.88, -12.75, 0, 1.24, 2.15, 206)
    for a, b, h in (((-9.4, -12.75), (-4.6, -12.8), 1.8), ((-1.3, -12.85), (6.0, -12.75), 1.9), ((9.2, -12.75), (9.4, -12.75), 2.6)):
        l = math.hypot(b[0] - a[0], b[1] - a[1]); C.mur(a, b, h, .5, 'mur', haut=[(l * t, h + R.uniform(-.5, .45)) for t in np.linspace(0, 1, max(3, int(l / 1.8)))], casse=.28, couronne=2, dur=False)
    for x in (6.0, 9.2): C.mur((x - .3, -12.75), (x + .3, -12.75), 2.9, .62, 'taille'); C.plaque((x, -12.75, 2.95), (1, 0, 0), (0, 1, 0), rect(-.40, -.40, .40, .40), .14, 'bloc', casse=.01)
    # fallen vaults in the garth, under the hole of the terrace (one jumps down on them)
    for s, q in ((-1, 0), (1, 1)):
        C.gravats(s * 4.75, 4.05, 1.25, 1.05, 80, MO, (.07, .42), fond='sol', ovale=.72, tour=4 * s, bois=1 + q); C.gravats(s * 4.7, 6.1, .8, .22, 34, MO, (.05, .22), fond='sol')
    C.gravats(1.55, -1.65, .75, .16, 46, ('bloc', 'bloc', 'taille'), (.08, .42), fond='sol', z=.01); C.gravats(2.9, -3.3, 1.1, .34, 70, ('bloc', 'taille', 'bloc'), (.08, .46), fond='pre'); C.gravats(-2.7, -3.6, .7, .12, 22, ('bloc', 'taille'), (.08, .3), fond='pre')
    for x, y, q, h, n in ((-12.0, 9.9, 1.2, .75, 60), (12.1, 9.7, 1.3, .8, 70), (-12.0, -10.9, .8, .25, 30), (11.5, -5.0, .9, .3, 34), (-15.2, 10.2, 1.4, .5, 45), (15.8, -10.4, 1.4, .45, 45), (-7.6, -6.9, .6, .15, 20), (7.9, 3.3, .7, .16, 24), (-9.9, -11.6, .8, .2, 20), (-6.9, 11.0, .5, .2, 16)):
        C.gravats(x, y, q, h, n, MO, (.06, .34), z=(3.3 if y == 11.0 else f(x, y) if abs(x) > 8.8 or y < -7.8 else 0), fond='sousbois' if abs(x) > 9 else 'sol', bois=2 if n > 50 else 0)
    for p, n in ((rect(-8.4, -7.5, -6.3, 7.4), 44), (rect(6.3, -7.5, 8.4, 7.4), 50), (rect(-6, 5.3, 6, 7.4), 50), (rect(-6, -7.6, 6, -5.2), 40), (rect(-4.2, 8.2, 4.2, 9.8), 24)): C.eclats(p, n, MO, .015, (.02, .10))
    C.eclats(rect(-8.4, 5.4, 8.4, 11.0), 45, MO, 3.31, (.02, .10)); C.eclats(rect(-12.4, -11, -9.3, 9), 36, MO, 0, (.03, .13), sol_f); C.eclats(rect(9.3, -11, 12.4, 9), 36, MO, 0, (.03, .13), sol_f)
    # slabs of the walks
    for p, n in ((rect(-8.48, -7.6, -6.25, 7.48), .12), (rect(6.25, -7.6, 8.48, 7.48), .14), (rect(-6.25, 5.25, 6.25, 7.48), .10), (rect(-6.25, -7.7, 6.25, -5.0), .30)): C.dallage(p, .0, 'dalle', (.78, .52), n, tour=90 if p.bounds[2] - p.bounds[0] < 3 else 0, c='menu')
    # the terrace: the upper chapel lost its roof; its altar, the stumps of its columns, a shaft on the ground
    pave(C, 0, 10.35, 3.29, 2.3, 1.05, .15, 'bloc', irr=.012); pave(C, 0, 10.5, 3.44, 1.5, .62, .78, 'taille', irr=.01); pave(C, 0, 10.5, 4.22, 1.95, .82, .13, 'bloc', irr=.012); C.objet('d_lanterne', .62, 10.42, 4.35, 25, dur=False); C.lampe(.62, 10.1, 4.62, (1, .64, .32), 30)
    for x, y, h in ((-5.7, 8.3, 1.25), (-2.9, 8.45, .62), (3.0, 8.35, 1.02), (5.8, 8.4, .5)): pave(C, x, y, 3.28, .78, .78, .22, 'bloc', irr=.012); C.tour(x, y, 3.48, [(.34, 0), (.34, .06), (.29, .12), (.27, .18), (.265, h), (.16, h + .07), (0, h - .02)], 'bloc', 12, dur=False); boite(C, x, y, 3.3, .58, .58, h + .2)
    tronc(C, [(-4.9, 9.25, 3.56), (-3.95, 9.5, 3.56), (-3.1, 9.72, 3.55)], [.265, .262, .258], 'bloc', 12, 1.9, True, .012, 'menu'); tronc(C, [(4.2, 9.5, 3.55), (4.95, 9.3, 3.55)], [.262, .26], 'bloc', 12, 1.9, True, .012, 'menu')
    C.gravats(6.9, 10.6, 1.25, .75, 60, MO, (.07, .36), z=3.3, fond='sol', ovale=.8, bois=2); C.gravats(-7.3, 6.1, .8, .28, 34, MO, (.06, .28), z=3.3, fond='sol'); C.gravats(1.7, 8.9, .5, .12, 18, ('bloc', 'taille'), (.05, .22), z=3.3, fond='sol')
    C.herbes(rect(-8.4, 5.5, 8.4, 11.1), 46, ('herbe', 'fougere', 'seche', 'plante'), (.16, .42), z=3.3)
    # a nailed door, never opened again, at each end of the north walk; a lantern hangs beside one, ivy has taken the other
    for s in (-1, 1):
        X_, x0 = (0, -s, 0), s * 8.50; po = unary_union([rect(-.62, 0, .62, 1.55), Point(0, 1.55).buffer(.62, 10).intersection(rect(-.63, 1.54, .63, 2.3))])
        for i in range(5): z_ = po.intersection(rect(-.62 + i * .248 + .006, 0, -.62 + (i + 1) * .248 - .006, 3)); C.plaque((x0 - s * R.uniform(.0, .012), 6.38, .03), X_, (0, 0, 1), z_, .07, 'bois', '', 'bois', 'menu', False)
        for v in (.38, 1.38): C.plaque((x0 - s * .048, 6.38, v), X_, (0, 0, 1), Polygon([(-.60, -.04), (.42, -.03), (.52, 0), (.42, .03), (-.60, .04)]), .018, 'rouille', '', 'rouille', 'menu', False)
        C.tour(x0 - s * .06, 6.38 + s * .40, 1.02, [(.05, 0), (.065, .0), (.065, .02), (.05, .02)], 'rouille', 10, c='menu', dur=False, penche=(0, 90)); fr = po.buffer(.20).intersection(rect(-1, 0, 1, 3)).difference(po); C.plaque((x0 + s * .02, 6.38, 0), X_, (0, 0, 1), fr, .16, 'bloc', '', 'bloc', 'menu', False, .01); boite(C, x0, 6.38, 0, .12, 1.5, 2.2)
    # plants
    C.herbes(rect(-5.7, -4.9, 5.7, 4.7).difference(Point(0, 0).buffer(3.3)).difference(rect(-6, -.8, 6, .8)), 640, ('herbe', 'herbe', 'herbe', 'herbe', 'fougere', 'plante'), (.18, .52), sol_f)
    for s in (-1, 1): C.herbes(rect(-8.45, -7.5, -8.1, 7) if s < 0 else rect(8.1, -7.5, 8.45, 7), 26, ('fougere', 'herbe', 'fougere', 'plante'), (.22, .5)); C.herbes(rect(-6.75, -4.8, -6.3, 4.8) if s < 0 else rect(6.3, -4.8, 6.75, 4.8), 16, ('fougere', 'herbe', 'plante'), (.18, .38))
    C.herbes(rect(-8.3, 7.0, 8.3, 7.45), 14, ('fougere', 'plante'), (.2, .4)); C.herbes(rect(-18.3, -12.3, -9.3, 11), 150, herbe, (.22, .6), sol_f); C.herbes(rect(9.3, -12.3, 18.3, 11), 150, herbe, (.22, .6), sol_f); C.herbes(rect(-9, -12.5, 9, -7.9).difference(rect(-6.1, -12.1, 6.1, -8)), 70, herbe, (.25, .65), sol_f); C.herbes(rect(-6.05, -12.3, 6.05, -11.6), 26, ('herbe', 'seche', 'fougere'), (.3, .7)); C.herbes(rect(-6, -8.4, 6, -7.8), 22, ('herbe', 'fougere', 'plante'), (.2, .45))
    for s in (-1, 1): C.herbes(rect(-9.1, -10.7, -7.0, -9.8) if s < 0 else rect(7.0, -10.7, 9.1, -9.8), 26, ('fougere', 'fougere', 'ortie'), (.45, .72), z=.48)
    C.herbes(rect(-8.5, 9.9, 8.5, 11.1), 40, ('herbe', 'fougere', 'herbe', 'seche'), (.18, .42), z=3.3); C.herbes(rect(-8.4, 5.3, 8.4, 5.8), 14, ('herbe', 'seche'), (.15, .3), z=3.3)
    for _ in range(150):
        x, y = R.uniform(-18, 18), R.uniform(-12, 7.3); q = Point(x, y)
        if vivier.buffer(.4).contains(q) or q.distance(Point(0, 0)) < 1.4: continue
        C.litiere(x, y, (.02 if abs(x) < 8.5 and y > -7.7 and not garth.contains(q) or q.distance(Point(0, 0)) < 2.6 else f(x, y) + .02), R.uniform(.5, 1.1))
    for _ in range(26): C.litiere(R.uniform(-8.3, 8.3), R.uniform(5.5, 11), 3.31, R.uniform(.5, 1.0))
    # ivy: curtains from the tops, thicker to the north
    WE = C.mur; miroir = lambda M: dict(M, o=V(-M['o'].x, M['o'].y, M['o'].z), X=V(-M['X'].x, M['X'].y, 0), N=V(M['N'].x * -1, M['N'].y, 0)); WR2, W22, A12 = miroir(WR), miroir(W2), miroir(A1)
    C.lierre(WR, 'd', zone=rect(7, 1.6, 15, 5), dens=8, pend=1.3); C.lierre(WR, 'g', zone=rect(12, .4, 24, 5), dens=7, pend=.9); C.lierre(WR2, 'd', zone=rect(12.5, .3, 23, 5), dens=8, pend=1.0); C.lierre(WR2, 'g', zone=rect(1, .5, 12, 4), dens=7, pend=.8)
    C.lierre(W2, 'd', zone=rect(5, 1.2, 9, 4), dens=8, pend=.9); C.lierre(W2, 'g', zone=rect(3, 1.4, 11, 4), dens=8, pend=1.1); C.lierre(W22, 'd', zone=rect(0, .5, 7.8, 4), dens=8, pend=1.0); C.lierre(W22, 'g', zone=rect(11, .3, 16, 5), dens=7, pend=.6)
    C.lierre(A2, 'd', zone=unary_union([rect(0, 2.3, 3.4, 4.3), rect(9.6, 2.6, 12.5, 4.4), rect(5.2, 3.1, 7.4, 4.4)]), dens=11, pend=1.1); C.lierre(A1, 'd', zone=rect(6, 2.2, 9.7, 4), dens=10, pend=.8); C.lierre(A12, 'd', zone=rect(3, 2.0, 6.6, 4), dens=10, pend=.8); C.lierre(A1, 'g', zone=rect(2, 2.4, 5, 4), dens=9); C.lierre(E, 'd', zone=unary_union([rect(0, 3.4, 4.4, 9), rect(7.2, 5.6, 10.2, 9.2), rect(19.6, 3.4, 24, 9)]), dens=8, pend=1.8); C.lierre(PI, 'd', dens=10); C.lierre(PI, 'g', dens=10)
    for k in (1, 2, 3, 5): C.lierre(G[k], 'd', zone=rect(0, 2.2, 2.3, 3.3), dens=9, pend=.55)
    # curtains of ivy in the arches
    for a, b, z, n, l in (((-.7, 2.72), (.7, 2.72), 2.42, 7, .75), ((1.55, 2.35), (2.3, 1.6), 2.35, 6, .9), ((-2.72, -.6), (-2.72, .5), 2.42, 6, .6), ((-6.02, 2.0), (-6.02, 3.3), 2.55, 7, .9), ((6.02, -.7), (6.02, .8), 2.52, 7, .6), ((-3.3, 5.0), (-1.7, 5.0), 2.55, 6, .55), ((3.7, 5.0), (5.6, 5.0), 2.35, 8, .8), ((-8.8, -6.6), (-8.8, -5.2), 2.45, 6, .5), ((-13, 3.8), (-13, 5.4), 2.85, 7, .8), ((13, -7.4), (13, -5.8), 2.85, 8, .9), ((-6.9, 11.3), (-5.6, 11.3), 7.6, 6, 1.4), ((3.9, 5.0), (5.5, 5.0), 3.28, 9, .7), ((-5.5, 5.0), (-3.9, 5.0), 3.28, 9, .8)): rideau(C, a, b, z, n, l)
    # yews and shrubs, rocks, stumps
    for x, y, t in ((-10.6, -11.2, 1.5), (-9.9, -11.7, 1.2), (10.5, -11.3, 1.45), (11.2, -10.9, 1.25), (-15.5, -11.2, 1.3), (15.6, 9.6, 1.4)): (C.objet('buisson_1', x, y, f(x, y) - .05, R.uniform(0, 360), t, dur=False) if t > 1.42 else [leger(C, 'buisson_nu', x + R.uniform(-.2, .2), y, f(x, y), R.uniform(0, 360), .62 * t, 'far') for _ in range(4)]); boite(C, x, y, 0, .9 * t, .9 * t, 1.6)
    for x, y, d, t in ((-17.4, 9.2, 30, .8), (17.6, -8.6, 200, .8), (-14.2, -11.2, 90, .55), (12.6, -11.8, 10, .5), (4.6, -4.2, 0, .4), (-5.0, -4.3, 60, .35)): leger(C, 'rocher_1', x, y, f(x, y) - .1, d, t, 'far'); boite(C, x, y, 0, 1.9 * t, 1.9 * t, .9 * t) if t > .5 else None
    leger(C, 'souche_1', -14.6, 7.3, f(-14.6, 7.3) - .03, 40, .9); leger(C, 'souche_1', 14.4, -8.3, f(14.4, -8.3) - .03, 140, .9); leger(C, 'bois_mort', 16.4, 8.6, f(16.4, 8.6), 25); leger(C, 'bois_mort', -15.6, 8.8, f(-15.6, 8.8), -60)
    # ---------- The wood beyond ----------
    for n, x, y, t in (('arbre_hetre', -3.6, 17.0, 1.1), ('arbre_hetre', -15.5, -22.5, 1.15)): C.objet(n, x, y, f(x, y) - .1, R.uniform(0, 360), t, dur=False)
    for n, x, y, t in (('arbre_hetre', -24.5, -20.0, 1.05), ('arbre_chene', 33.0, -20.5, 1.0), ('arbre_chene', 6.6, 18.6, 1.05), ('arbre_bouleau', -28.8, -9.0, 1.05), ('arbre_bouleau', 1.2, 15.6, .9), ('sapin_n1', -13.5, 16.5, .8), ('arbre_erable', 14.5, 17.5, 1.), ('arbre_hetre', 29.5, -4.5, 1.1), ('arbre_hetre', -30.6, 4.8, 1.1), ('arbre_chene', 31.4, 7.2, 1.05)): au_loin(C, n, x, y, f(x, y) - .1, t, 3)
    k = 0
    while k < 210:
        a = R.uniform(0, 2 * pi); d = R.uniform(0, 1) ** .7 * 26 + 6; x, y = math.cos(a) * (17 + d), math.sin(a) * (11 + d)
        if abs(x) < 28 and -17.5 < y < 16.5: continue
        if y < -12 and abs(x + y * .33) < 21 and R.random() < .93: continue        # the sun comes from there: a clearing
        k += 1; au_loin(C, R.choice(('arbre_hetre', 'arbre_hetre', 'arbre_chene', 'arbre_erable', 'sapin_n1', 'sapin_n2', 'arbre_bouleau', 'arbre_mort')), x, y, f(x, y) - .1, R.uniform(.8, 1.25), 2)
    for _ in range(90):
        a = R.uniform(0, 2 * pi); x, y = math.cos(a) * R.uniform(21, 28), math.sin(a) * R.uniform(15, 21); leger(C, R.choice(('buisson_roux', 'buisson_or', 'buisson_nu')), x, y, f(x, y), R.uniform(0, 360), R.uniform(.7, 1.2), 'far')
    for n_ in list(MAT):
        if 'Loin n_' in n_: t_ = [.72, .63, .56] if 'bouleau' in n_ else [.86, .74, .62] if 'hetre' in n_ or 'erable' in n_ else [.80, .84, .80] if 'sapin' in n_ else [.86, .84, .76]; MAT[n_]['teinte'] = t_
    # ---------- Light, places ----------
    C.reglage = dict(lift=(2.6, .50, .15), haut=(.72, .36), plancher=.5, rebond=2.8, teinte=(1., .97, .90), feuil=.85, soleil=1.3, appoint=[(s * 7.2, 6.4, 1.5, 2.6, .42, (1, .88, .72), (-8.8, 5.2, -.1, 8.8, 7.8, 3.2)) for s in (-1, 1)] + [(s * 2.4, 6.4, 1.6, 3.2, .24, (1, .88, .72), (-8.8, 5.2, -.1, 8.8, 7.8, 3.2)) for s in (-1, 1)] + [(s * 2.4, 9.1, 1.5, 2.8, .24, (1, .84, .64), (-4.7, 7.7, -.1, 4.7, 10.5, 3.2)) for s in (-1, 1)])
    C.soleil((.28, -.80, .36), (1, .83, .62), 6.0); C.ciel((.50, .62, .80), (.78, .84, .86), 3.0)
    C.air(image='aube', lum=1.9, brume=[.40, .47, .48], chaud=[.85, .66, .42], dens=.016, base=0, fonte=.11, rase=.75, haut=[-.02, .30, .9], sous=[.09, .085, .065], teinte=[.92, 1, .98], mouille=.9, flaques=.1, rais=1.3, plancher=[.07, .075, .075], film=dict(expo=1.34, sat=1.10, ct=.20, froid=[-.005, .001, .010], chaud=[1.04, 1, .94]))
    def moussu(P, N, clair):
        z = P[..., 2]; n1 = fbm(P[..., 0] * .8, P[..., 1] * .8, z * .8); n2 = fbm(P[..., 0] * 3.1, P[..., 1] * 3.1, z * 3.1, 2); haut = lisse(.35, .85, N[..., 2]); nord = np.clip(N[..., 1], 0, 1); bas = lisse(.8, .0, z) * (np.abs(N[..., 2]) < .5); m = n1 * .60 + n2 * .40 + .10 * nord + .14 * bas
        return np.clip(lisse(.46, .78, m) * (.80 - .22 * haut) + .10 * haut * (z > .3), 0, .72)
    C.masque(moussu)
    C.limites(list(lim.exterior.coords)[:-1]); C.departs([-16.2, -1, 0, 0], [16.2, -1, 0, 180], [0, -1.95, 0]); C.priorite.append(rect(-11.2, 8.4, 11.2, 11.6)); C.niveaux = [(rect(-11.3, 8.35, 11.3, 11.6), 3.3)]
    C.camera('puits', (-8.0, -7.2, 1.65), (-3.5, 6, 2.1)); C.camera('terrasse', (-8.0, 10.8, 4.9), (3, 6, 3.9)); C.camera('vivier', (-6.6, -11.7, 1.25), (3, -7.2, 1.5))
