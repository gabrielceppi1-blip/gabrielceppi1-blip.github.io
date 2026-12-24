# Le Chai · domaine de Combe-Rousse · 17 h 40, fin des vendanges. The harvest was left in the middle of the day.
LIEU = 'Domaine de Combe-Rousse · 17 h 40, fin des vendanges'
exec(compile(open(S + '/v192/cartes/moi.py').read(), 'moi.py', 'exec'), globals())
def plan(C):
    R = C.R; dechire_large(C, .30); enduit_simple(C, .035)
    mat_l('gazon', 'aerial_grass_rock', 1.0, (.98, .98, .42), relief=1.3, td=768, tn=512, arm=False)
    mat_l('mur', 'rustic_stone_wall_02', 2.2, (1.52, 1.58, 1.62), relief=1.2, td=1024, qd=70, tn=640, qn=68)
    mat_l('mur_vigne', 'rustic_stone_wall_02', 1.7, (1.35, 1.40, 1.40), relief=1.3, dessus='gazon', td=1024, qd=70, tn=640, qn=68)
    mat_j('crepi', 'plus_dedans_plaster_stone_wall_01', 3.1, (1.32, 1.15, .90), relief=.75)
    mat_l('taille', 'sandstone_blocks_05', 2.1, (1.02, .93, .77), relief=1.2, tn=640)
    mat_j('bloc', 'concrete_floor_02', 1.9, (1.95, 1.70, 1.28), relief=.9)
    mat_j('ocre', 'plus_dedans_plaster_stone_wall_01', 2.3, (1.38, 1.10, .78), relief=.8)
    mat_l('tuile', 'roof_09', 2.0, (1.40, 1.16, 1.0), td=1024, qd=70, tn=512, arm=False)
    mat_j('bois', 'plus_dedans_old_wood_floor', 1.7, (3.3, 2.95, 2.45), relief=1.2); mat_j('planches', 'plus_dedans_raw_wooden_floor_01', 1.6, (.62, .55, .45), relief=1.1); mat_j('volet', 'plus_dedans_brown_planks_03', 1.3, (1.7, 1.45, 1.12), relief=1.2); mat_j('plancher', 'plus_dedans_raw_wooden_floor_01', 2.4, (1.05, .94, .78), relief=1.2)
    mat_j('paves', 'cobblestone_floor_08', 2.0, (1.02, .94, .80), relief=1.3, dessus='gazon', mouille=.15)
    mat_l('dalle', 'monastery_stone_floor', 2.4, (3.2, 2.85, 2.35), gris=.7, relief=1.2, mouille=.45)
    mat_l('sol', 'brown_mud_02', 2.2, (3.1, 2.55, 1.85), td=768, tn=512); matiere('terre', None, 2.2, (3.0, 2.45, 1.75), jeu=MAT['sol']['jeu'], relief_jeu=MAT['sol']['relief_jeu'], dessus='gazon')
    mat_j('douves', 'plus_dedans_brown_planks_03', .95, (1.95, 1.45, 1.0), relief=1.2); mat_j('rouille', 'rusty_metal_02', 1.6, (.62, .50, .42), arm=True, metal=1); mat_j('fonte', 'rusty_metal_02', 1.2, (.26, .25, .255), arm=True, metal=1)
    mat_j('marc', 'plus_ville_rubble', .5, (.34, .035, .075), relief=1.6); matiere('vin', None, 3., (.12, .008, .022), .04, eau=1, opacite=.92); matiere('eau', None, 3., (.055, .062, .050), .03, eau=1, opacite=.80)
    mat_j('toile', 'plus_dedans_rough_linen', .5, (1.55, .86, .36), relief=1.); mat_j('bache', 'plus_dedans_rough_linen', .8, (.92, .62, .28), relief=1.)
    gd, gn = grains(); matiere('raisin', None, .5, (1.12, .98, .74), .5, jeu=gd, relief_jeu=gn, relief=1.3); matiere('coupe', None, 1, (.46, .33, .19), .9); matiere('ampoule', None, 1, (1, 1, 1), .5, emission=(9., 5.6, 2.6))
    matiere('prairie', None, 2.6, (1.05, 1.30, .50), jeu=MAT['gazon']['jeu'], relief_jeu=MAT['gazon']['relief_jeu'])
    lierre_matiere(); MAT['lierre']['teinte'] = [3.9, 4.0, 2.7]; matiere('vigne', None, 1, (5.4, 4.0, 1.2), .8, jeu='esct_lierre_d.webp', relief_jeu='esct_lierre_n.webp', feuille=1, coupe=.42); matiere('vigne_r', None, 1, (7.2, 2.7, 1.0), .8, jeu='esct_lierre_d.webp', relief_jeu='esct_lierre_n.webp', feuille=1, coupe=.42)
    MO = ('mur', 'taille', 'mur', 'bloc'); ZL = 3.1; YC = 1.9          # loft, middle of the stairs of the cellar
    lim = Polygon([(-18.5, -12), (18.5, -12), (18.5, 12), (-18.5, 12)]); fosse = rect(-12.62, YC - .92, -7.3, YC + .92); fosses = unary_union([fosse, affinity.scale(fosse, -1, 1, origin=(0, 0))]); chai = rect(-7.3, -5.8, 7.3, 5.8)
    # ---------- The ground ----------
    def sol_f(x, y):
        x, y = np.asarray(x, np.float64), np.asarray(y, np.float64); n = fbm(x * .4 + 5, y * .4 + 2) - .5; n2 = fbm(x * 1.7, y * 1.7) - .5; t = lisse(7.34, 7.42, y); z = -.02 + n * .10 + n2 * .03; z = z * (1 - t) + t * (.70 + n * .14 + n2 * .06)
        d = np.maximum(np.abs(x) - 19.2, 0); dn = np.maximum(y - 12.6, 0); ds = np.maximum(-12.9 - y, 0)
        return z + lisse(0, 30, dn) * 6.5 + lisse(0, 30, ds) * 5.2 - lisse(0, 7, ds) * .9 + lisse(0, 26, d) * (2.2 + 2.0 * fbm(x * .05, y * .05))
    haie = rect(-19, 7.38, 19, 12.4); cour = rect(-19, -12.4, 19, 7.38)
    C.terre(cour.difference(fosses).difference(chai).difference(rect(-8.4, -12.4, 8.4, -6.6)), sol_f, 'paves', .9); C.terre(rect(-8.4, -12.4, 8.4, -6.6), sol_f, 'sol', .9); C.terre(haie, sol_f, 'terre', .8); C.terre(rect(-60, -52, 60, 56).difference(rect(-19, -12.4, 19, 12.4)), sol_f, 'prairie', 3.6, dur=False, c='menu')
    # ---------- West half ----------
    r = C.repere()
    # gable, with the cart door, the loading door of the loft, an oculus; under it the door of the cellar
    G = mur_nu(C, (-7, -5.9), (-7, 5.9), 6.2, .75, 'mur', ouv=[surbaisse(4.3, 2.8, 2.85, .4), fenetre(10.12, 1.6, ZL + .02, 2.0), rond(5.9, 7.2, .34), fen_arc(7.4, .7, 4.0, 1.0)], haut=[(0, 6.1), (5.9, 8.62), (11.8, 6.1)], casse=.0, tranche='taille'); revet(C, G, 'g', 'crepi', manque=.42, r=(.35, 1.1), bas=.42)
    voussoirs(C, G, 4.3, 2.45, 1.40, .32, .035, 'taille', 13, ry=.40); voussoirs(C, G, 5.9, 7.2, .34, .18, .03, 'taille', 12, 0, 360)
    for z in np.arange(.02, 2.4, .40):                         # stones round the cart door, long and short
        for s in (-1, 1): l = .46 if int(z / .4) % 2 else .30; C.plaque(G['o'] + V(0, 0, z + .2), G['X'], G['Y'], rect(4.3 + s * 1.38 - (l if s < 0 else 0), -.19, 4.3 + s * 1.38 + (l if s > 0 else 0), .19), .82, 'taille', c='menu', dur=False)
    for y0, y1 in ((-5.9, -5.4), (5.4, 5.9)):
        for i, z in enumerate(np.arange(.0, 6.0, .42)): l = .62 if i % 2 else .42; s = -1 if y0 < 0 else 1; C.plaque((-7, s * 5.9 - s * l / 2 + s * .015, z + .21), (0, 1, 0), (0, 0, 1), rect(-l / 2, -.20, l / 2, .20), .80, 'taille', c='menu', dur=False)
    revet(C, G, 'd', [(('crepi',), dict(manque=.30, zone=rect(0, 3.0, 11.8, 9), r=(.35, 1.1))), (('ocre',), dict(manque=.45, zone=rect(0, 0, 11.8, 3.0), r=(.3, .9)))]); C.plaque(G['o'] + V(0, 0, ZL - .03) + G['X'] * 10.12, G['X'], G['N'] * -1, rect(-.95, -.52, .95, .52), .10, 'taille', c='menu')
    # leaves of the cart door: the north one shut, the south one folded back on the wall
    def battant(o, X, l, h, mat='volet'):
        C.plaque(o, X, (0, 0, 1), rect(0, .05, l, h), .06, mat, c='menu'); N = V(X).cross(V(0, 0, 1))
        for v in (.35, h * .52, h - .4): C.plaque(V(o) + N * .05, X, (0, 0, 1), rect(.04, v, l - .04, v + .16), .05, 'bois', c='menu', dur=False); C.plaque(V(o) + N * .082, X, (0, 0, 1), rect(.0, v + .05, l * .8, v + .11), .012, 'fonte', c='menu', dur=False)
    battant((-6.92, -.22, 0), (0, -1, 0), 1.20, 2.62); battant((-7.42, -3.06, 0), (-.10, -1, 0), 1.36, 2.62)
    # stairs of the cellar, cut in the yard
    C.escalier(-7.5, YC, -2.9, 0, 180, 1.8, mat='bloc', use=.014)
    for s in (-1, 1):
        y = YC + s * 1.07; a, b = ((-12.75, y), (-7.35, y)) if s < 0 else ((-7.35, y), (-12.75, y)); W = C.mur(a, b, 3.72, .30, 'mur', bas=-2.95, haut=[(0, 3.72), (1.6, 3.8), (3.4, 3.65), (5.4, 3.75)] if s < 0 else [(0, 3.75), (2, 3.62), (4, 3.8), (5.4, 3.7)], casse=.10, couronne=1.2); C.plaque(V(0, 0, 0) + V((a[0] + b[0]) / 2, y, .84), (1, 0, 0), (0, 1, 0), rect(-2.6, -.2, 2.6, .2), .07, 'bloc', c='menu', casse=.012, dur=False) if s < 0 else None
    P0 = C.mur((-6.75, .3), (-6.75, 4.95), 2.72, 1.1, 'mur', bas=-2.95, ouv=[arc(YC - .3, 1.8, 2.15)]); voussoirs(C, P0, YC - .3, 1.25, .90, .26, .035, 'taille', 11); C.mur((-6.75, -4.95), (-6.75, .3), 2.72, 1.1, 'mur', bas=-2.95); C.sol(rect(-7.6, YC - .95, -6.1, YC + .95), -2.9, 'dalle', .1, dos='')
    # inside stair to the loft, along the gable, behind the shut leaf
    C.escalier(-5.82, -1.0, 0, ZL, 90, 1.56, giron=.27, mat='bois', plein=False, limon='bois', c='menu'); C.garde((-4.98, -.75, .28), (-4.98, 3.75, ZL - .05), .95, 'bois', 1.3, .03); C.garde((-4.98, .55, ZL), (-4.98, 3.7, ZL), 1.0, 'bois', 1.3, .032)
    # two upright tuns, two more that cut the long view
    def foudre(x, y, r0, h, z=0.):
        C.tour(x, y, z, [(r0 * .90, 0), (r0 * .97, h * .22), (r0, h * .5), (r0 * .97, h * .78), (r0 * .90, h), (r0 * .84, h), (r0 * .84, h - .05), (0, h - .05)], 'douves', 20, c='menu', dur=False)
        for q in (.06, .20, .36, .64, .80, .94): e = r0 * (1 - .10 * (abs(q - .5) * 2) ** 2) + .008; C.tour(x, y, z + h * q - .025, [(e, 0), (e + .008, .0), (e + .008, .05), (e, .05)], 'fonte', 20, c='menu', dur=False)
        boite(C, x, y, z, r0 * 1.72, r0 * 1.72, h, 22); boite(C, x, y, z, r0 * 1.72, r0 * 1.72, h, 67)
    foudre(-5.75, -4.25, .78, 1.95); foudre(-3.25, -2.25, .62, 2.0)
    # stone vat, full of must
    for a, b in (((-5.0, 1.95), (-3.2, 1.95)), ((-3.2, 1.95), (-3.2, 3.55)), ((-3.2, 3.55), (-5.0, 3.55)), ((-5.0, 3.55), (-5.0, 1.95))): C.mur(a, b, 1.05, .2, 'taille', dur=True)
    C.sol(rect(-5.1, 1.85, -3.1, 3.65).difference(rect(-4.86, 2.09, -3.34, 3.41)), 1.12, 'bloc', .08, casse=.01); C.sol(rect(-4.92, 2.0, -3.28, 3.5), 1.0, 'marc', .06, dos=''); C.sol(rect(-4.92, 2.0, -3.28, 3.5), 1.045, 'vin', .01, dos='', dur=False, c='verre')
    # posts and the main girder of the loft
    for x in (-4.45, -1.62): C.poutre((x, .48, 0), (x, .48, ZL - .62), .26, .26, 'bois', use=.012, dur=True); C.poutre((x - .55, .48, ZL - .66), (x, .48, 1.75), .13, .15, 'bois', use=.006); C.poutre((x + .55, .48, ZL - .66), (x, .48, 1.75), .13, .15, 'bois', use=.006); pave(C, x, .48, -.02, .46, .46, .2, 'bloc', irr=.01)
    C.poutre((-6.7, .48, ZL - .50), (-1.50, .48, ZL - .50), .30, .34, 'bois', use=.012)
    # cellar: beams under the barrels are laid later. The wall of the start
    M1 = mur_nu(C, (-14, -.9), (-14, 4.3), 2.3, .45, 'mur', haut=[(0, 1.9), (1.2, 2.35), (3.6, 2.4), (5.2, 2.0)], casse=.12, couronne=2); revet(C, M1, 'g', 'ocre', manque=.55, r=(.3, 1.))
    # vines terrace: dry wall, steps at x = -9
    for a, b in ((-18.9, -9.95), (-8.05, -.95)): C.mur((b, 7.3), (a, 7.3), 1.0, .42, 'mur_vigne', haut=[((b - a) * t, 1.0 + R.uniform(-.10, .08)) for t in np.linspace(0, 1, 8)], casse=.06, couronne=2.4)
    C.escalier(-9, 6.62, 0, .72, 90, 1.8, giron=.30, mat='bloc', use=.014)
    # the narrow way behind the chai is closed at the corner: no long view along it; barrels wait there
    C.mur((-7.0, 7.12), (-7.0, 5.80), 2.5, .4, 'mur', haut=[(0, 2.1), (.7, 2.45), (1.32, 2.6)], casse=.12, couronne=2.5)
    C.dur([[(-6.8, 5.8, .9), (-3.35, 5.8, .9), (-3.35, 7.1, .9)], [(-6.8, 5.8, .9), (-3.35, 7.1, .9), (-6.8, 7.1, .9)], [(-3.35, 5.8, 0), (-3.35, 7.1, 0), (-3.35, 7.1, .9)], [(-3.35, 5.8, 0), (-3.35, 7.1, .9), (-3.35, 5.8, .9)]])
    # well house of the yard (its brother is a trough), pigeon tower
    tx, ty = -17.0, 10.2; C.tour(tx, ty, -.05, [(1.85, 0), (1.85, .5), (1.72, .55), (1.68, 5.4), (1.80, 5.45), (1.80, 5.62), (1.66, 5.66)], 'crepi', 22); C.tour(tx, ty, 5.55, [(2.15, 0), (1.45, .85), (.75, 1.65), (.06, 2.35)], 'tuile', 22, dur=False)
    # shed: posts, roof
    for x in (-7.8, -3.9): C.poutre((x, -7.1, 0), (x, -7.1, 2.55), .24, .24, 'bois', use=.012, dur=True); pave(C, x, -7.1, -.03, .42, .42, .22, 'bloc', irr=.01); C.poutre((x - .62, -7.1, 2.58), (x, -7.1, 1.85), .12, .14, 'bois', use=.006); C.poutre((x + .62, -7.1, 2.58), (x, -7.1, 1.85), .12, .14, 'bois', use=.006); C.poutre((x, -7.0, 2.72), (x, -11.4, 3.52), .16, .20, 'bois', use=.008)
    # the gate between the yard and the shed: two pieces of wall, no long view from one yard to the other
    Mg = mur_nu(C, (-9.7, -8.85), (-9.7, -7.02), 2.3, .45, 'mur', haut=[(0, 2.35), (1.2, 2.3), (1.83, 1.7)], casse=.12, couronne=2.4); revet(C, Mg, 'g', 'ocre', manque=.6, r=(.25, .7)); Mh = C.mur((-9.7, -12.3), (-9.7, -10.7), 2.4, .45, 'mur', haut=[(0, 2.5), (1.0, 2.35), (1.6, 2.35)], casse=.10, couronne=2.)
    for y in (-8.98, -10.57): pave(C, -9.7, y, -.04, .58, .42, 2.36, 'taille', irr=.012); pave(C, -9.7, y, 2.32, .72, .56, .14, 'bloc', irr=.012)
    foudre(-4.7, 7.80, .44, 1.75, .70)
    # crates of the shed
    # walls of the domain
    for a, b, h in (((-18.75, 12.3), (-18.75, -12.3), 2.5), ((-18.7, -12.25), (-8.3, -12.25), 2.5)):
        l = math.dist(a, b); W = mur_nu(C, a, b, h, .5, 'mur', dur=False, haut=[(l * t, h + R.uniform(-.30, .25)) for t in np.linspace(0, 1, int(l / 2.4))], casse=.10, couronne=1.); revet(C, W, 'g', 'ocre', manque=.7, r=(.4, 1.2))
    for x, y in ((-6.7, -5.86),):
        C.plaque((x, y, 0), (0, -1, 0), (0, 0, 1), Polygon([(0, -.1), (1.0, -.1), (1.0, 1.9), (.62, 2.3), (.62, 3.3), (0, 4.0)]), .72, 'taille', casse=.015); C.plaque((x, y, 0), (0, -1, 0), (0, 0, 1), Polygon([(0, -.1), (1.12, -.1), (1.12, .28), (1.0, .38), (0, .38)]), .86, 'bloc', c='menu', dur=False)
    C.miroir(r)
    # ---------- The middle ----------
    N1 = mur_nu(C, (-7.35, 5.5), (7.35, 5.5), 6.15, .75, 'mur', ouv=[surbaisse(7.35, 1.6, 2.35, .22), fen_arc(3.0, .7, 3.9, 1.0), fen_arc(11.7, .7, 3.9, 1.0)], claveaux=None); revet(C, N1, 'g', 'crepi', manque=.45, r=(.35, 1.1), bas=.42); revet(C, N1, 'd', [(('crepi',), dict(manque=.28, zone=rect(0, 3.0, 14.7, 7), r=(.35, 1.1))), (('ocre',), dict(manque=.5, zone=rect(0, 0, 14.7, 3.0), r=(.3, .9)))]); voussoirs(C, N1, 7.35, 2.15, .80, .26, .035, 'taille', 9, ry=.21)
    S1 = mur_nu(C, (7.35, -5.5), (-7.35, -5.5), 6.15, .75, 'mur', ouv=[arc(7.35, 2.0, 2.75), surbaisse(3.75, 1.3, 2.25, .18, 1.05), surbaisse(10.95, 1.3, 2.25, .18, 1.05), fen_arc(3.75, .7, 3.7, .9), fen_arc(10.95, .7, 3.7, .9)]); revet(C, S1, 'g', 'crepi', manque=.45, r=(.35, 1.1), bas=.42); revet(C, S1, 'd', [(('crepi',), dict(manque=.32, zone=rect(0, 3.4, 14.7, 7), r=(.35, 1.1))), (('ocre',), dict(manque=.5, zone=rect(0, 0, 14.7, 3.4), r=(.3, .9)))]); voussoirs(C, S1, 7.35, 1.75, 1.0, .30, .035, 'taille', 13)
    for u in (3.75, 10.95): voussoirs(C, S1, u, 2.09, .65, .22, .03, 'taille', 7, ry=.17); C.plaque(S1['o'] + S1['X'] * u + V(0, 0, 1.02), S1['X'], S1['N'] * -1, rect(-.80, -.45, .80, .45), .09, 'taille', c='menu')
    # floor of the chai, broken above the south nave; the cellar under it
    tr = tache(0, -3.2, .92, random.Random(5), .30); C.sol(rect(-7.34, -5.84, 7.34, 5.84).difference(tr), 0, 'dalle', .16, dos='mur', tranche='bloc', casse=.05)
    C.sol(rect(-6.4, -4.75, 6.4, 4.75), -2.9, 'dalle', .2, dos='')
    berceau(C, -6.25, -4.6, 6.25, -.33, -1.5, 1.20, 'mur', 20, tr.buffer(.08), .32, revers=tr.buffer(1.3), lunettes=[(x, -1.62, 1.33) for x in (-4.9, -1.7, 1.7, 4.9)]); colerette(C, tr, -.10, lambda y: -1.5 + 1.2 * math.sqrt(max(0., 1 - ((y + 2.465) / 2.135) ** 2)) - .16, 'mur'); berceau(C, -6.25, .33, 6.25, 4.6, -1.5, 1.20, 'mur', 16, None, .36, lunettes=[(x, -1.62, 1.33) for x in (-4.9, -1.7, 1.7, 4.9)])
    for y in (-4.85, 4.85): C.mur((-6.3, y) if y > 0 else (6.3, y), (6.3, y) if y > 0 else (-6.3, y), 2.7, .5, 'mur', bas=-2.95)
    AR = C.mur((-6.25, 0), (6.25, 0), 2.72, .66, 'taille', bas=-2.95, ouv=[arc(6.25 + x, 2.6, 2.62) for x in (-4.9, -1.7, 1.7, 4.9)]); 
    for x in (-4.9, -1.7, 1.7, 4.9): voussoirs(C, AR, 6.25 + x, 1.32, 1.30, .27, .035, 'taille', 13)
    for x in (-3.3, 0, 3.3): pave(C, x, 0, -2.92, .80, .84, .22, 'bloc', irr=.01); C.plaque((x, 0, -1.63), (1, 0, 0), (0, 1, 0), rect(-.38, -.42, .38, .42), .11, 'bloc', c='menu', dur=False)
    for x in (-3.3, 0, 3.3):
        for a, b in ((-4.6, -.33), (.33, 4.6)): nervure(C, (x, a), (x, b), -1.5, 1.20, .15, .36, 'taille', 14)
    # loft: joists, planks, rail
    trap = rect(-1.5, .2, 1.5, 1.95); C.sol(unary_union([rect(-4.98, .36, 4.98, 5.14), rect(-6.63, 3.84, 6.63, 5.14)]).difference(trap).difference(tache(2.55, 1.2, .42, random.Random(3), .4)), ZL, 'plancher', .05, dos='plancher', tranche='bois', casse=.012)
    for x in np.arange(-4.9, 5.0, 1.09): C.poutre((x, 5.4, ZL - .16), (x, 2.0 if abs(x) < 1.6 else .34, ZL - .16), .15, .22, 'bois', use=.008)
    C.poutre((-1.62, 1.98, ZL - .19), (1.62, 1.98, ZL - .19), .16, .26, 'bois', use=.008); [C.poutre((s * 1.60, .4, ZL - .17), (s * 1.60, 2.05, ZL - .17), .14, .24, 'bois', use=.008) for s in (-1, 1)]
    for a, b in ((-4.9, -3.2), (-2.4, -1.55), (1.55, 2.4), (3.2, 4.9)): C.garde((a, .42, ZL), (b, .42, ZL), 1.0, 'bois', 1.0, .032)
    C.garde((-1.55, .42, ZL), (-1.55, 1.95, ZL), 1.0, 'bois', 1.0, .032); C.garde((1.55, .42, ZL), (1.55, 1.95, ZL), 1.0, 'bois', 1.0, .032); C.garde((-1.55, 2.0, ZL), (1.55, 2.0, ZL), 1.0, 'bois', 1.0, .032)
    # roof, its trusses
    ho = unary_union([trou(3.4, 3.6, .85, 3), trou(9.6, 4.7, .70, 8), trou(11.9, 2.2, .55, 12), trou(6.6, 2.0, .4, 5)]); hn = unary_union([trou(4.4, 3.4, .55, 7), trou(10.4, 4.6, .6, 2)])
    C.toit((-7.75, -6.15, 5.98), (7.75, -6.15, 5.98), (7.75, 0, 8.78), (-7.75, 0, 8.78), 'tuile', .09, ho, .62, 'bois', dos='bois', dur=False); C.toit((7.75, 6.15, 5.98), (-7.75, 6.15, 5.98), (-7.75, 0, 8.78), (7.75, 0, 8.78), 'tuile', .09, hn, .62, 'bois', dos='bois', dur=False); C.tuyau([(-7.8, 0, 8.84), (7.8, 0, 8.84)], .12, 'tuile', 8)
    for x in (-3.6, 0, 3.6):
        C.poutre((x, -5.3, 5.55), (x, 5.3, 5.55), .22, .28, 'bois', use=.012); C.poutre((x, 0, 5.6), (x, 0, 8.45), .18, .18, 'bois', use=.008)
        for s in (-1, 1): C.poutre((x, s * 5.2, 5.75), (x, 0, 8.32), .18, .22, 'bois', use=.010); C.poutre((x, 0, 6.3), (x, s * 2.3, 7.15), .12, .14, 'bois', use=.006)
    for y, z in ((-2.9, 7.28), (2.9, 7.28), (0, 8.55)): C.poutre((-6.9, y, z), (6.9, y, z), .16, .18, 'bois', use=.008)
    # the press
    py = .62; C.tour(0, py, -.02, [(1.42, 0), (1.42, .10), (1.34, .14), (1.34, .50), (1.38, .54), (1.38, .60), (1.24, .60), (1.20, .50), (0, .48)], 'bloc', 28); C.plaque((0, py - 1.45, .44), (1, 0, 0), (0, 1, 0), rect(-.16, -.32, .16, .25), .14, 'bloc', dur=False)
    for i in range(30): a = 2 * pi * i / 30; x, y = math.cos(a) * .97, py + math.sin(a) * .97; C.poutre((x, y, .52), (x, y, 1.74), .155, .035, 'bois', 'menu', use=.004, roule=0) if False else C.plaque((x, y, 1.13), (-math.sin(a), math.cos(a), 0), (0, 0, 1), rect(-.082, -.61, .082, .61), .036, 'douves', c='menu', dur=False)
    for z in (.66, 1.12, 1.58): C.tour(0, py, z, [(.992, 0), (1.008, 0), (1.008, .06), (.992, .06)], 'fonte', 30, c='menu', dur=False)
    C.tour(0, py, .50, [(.93, 0), (.93, .92), (.70, 1.0), (.2, 1.04), (0, 1.04)], 'marc', 18, c='menu', dur=False)
    for i, z in enumerate((1.52, 1.68, 1.84)): [C.poutre(((-.62, py + o, z) if i % 2 else (o, py - .62, z)), ((.62, py + o, z) if i % 2 else (o, py + .62, z)), .20, .15, 'bois', 'menu', use=.006) for o in (-.34, 0, .34)]
    pr = []; [pr.extend([(.066, i * .05), (.080, i * .05 + .025)]) for i in range(34)]; C.tour(0, py, 1.55, pr, 'fonte', 10, c='menu', dur=False); C.tour(0, py, 2.02, [(.10, 0), (.24, .03), (.26, .10), (.18, .18), (.14, .34), (.10, .36)], 'fonte', 14, c='menu', dur=False); C.poutre((-1.55, py - .32, 2.26), (1.55, py + .32, 2.26), .10, .12, 'bois', 'menu', use=.006)
    for a in (0, 45): boite(C, 0, py, .5, 1.82, 1.82, 1.62, a)
    # flat stone on the floor that brings the juice, buckets
    C.herbes(rect(-18, -12, -8.3, 7), 70, ('herbe', 'seche', 'plante'), (.12, .32), sol_f); C.herbes(rect(8.3, -12, 18, 7), 70, ('herbe', 'seche', 'plante'), (.12, .32), sol_f)
    C.herbes(rect(-14.5, 7.6, 14.5, 12), 120, ('herbe', 'seche', 'plante', 'herbe'), (.14, .38), sol_f)
    # hut of dry stones between the rows
    H1 = C.mur((-1.5, 8.6), (1.5, 8.6), 2.15, .42, 'mur_vigne', bas=.62); H2 = C.mur((1.5, 11.2), (-1.5, 11.2), 2.15, .42, 'mur_vigne', bas=.62)
    for s in (-1, 1): C.mur((s * 1.5, 8.42 if s > 0 else 11.38), (s * 1.5, 11.38 if s > 0 else 8.42), 2.15, .42, 'mur_vigne', bas=.62, ouv=[porte(1.48, 1.7, 2.06)]); C.poutre((s * 1.5, 8.85, 2.62), (s * 1.5, 10.95, 2.62), .46, .15, 'bloc', use=.01)
    C.sol(rect(-1.74, 8.36, 1.74, 11.44), 2.86, 'mur_vigne', .13, dos='bois', casse=.02); lanterne(C, .9, 9.0, .95); C.lampe(.6, 9.5, 1.9, (1, .74, .44), 60, .3)
    for i in range(7): q = 1.86 * (1 - (i / 7.5) ** 1.6); C.tour(R.uniform(-.03, .03), 9.9, 2.84 + i * .17, [(max(.0, q - .55), 0), (q, 0), (q * .985, .175), (max(.0, q - .55), .175)], 'mur_vigne', 14, tourne=i * 11, dur=False)
    C.escalier(0, 6.62, 0, .72, 90, 1.8, giron=.30, mat='bloc', use=.014)
    # vines on wires
    def rang(x0, x1, y, z=None, hau=1.55, dens=14., trous=(), mats=('vigne', 'vigne', 'vigne', 'vigne_r'), pieds=True, t=(.42, .66)):
        L = x1 - x0; n = max(1, round(L / 2.4)); f = (lambda x: float(sol_f(x, y))) if z is None else (lambda x: z)
        for i in range(n + 1):
            x = x0 + L * i / n
            if not any(a < x < b for a, b in trous): C.poutre((x, y, f(x) - .05), (x, y, f(x) + hau + .12), .075, .075, 'volet', 'menu', use=.004)
        seg = [x0] + [v for t_ in sorted(trous) for v in t_] + [x1]
        for a, b in zip(seg[::2], seg[1::2]):
            for h in (.55, .95, hau): C.poutre((a, y, f(a) + h), (b, y, f(b) + h), .008, .008, 'fonte', 'menu')
            if pieds:
                for x in np.arange(a + .5, b, 1.15): x += R.uniform(-.15, .15); z0 = f(x); w = R.uniform(-.1, .1); tronc(C, [(x, y, z0 - .05), (x + w, y + .04, z0 + .32), (x + w * .4, y - .03, z0 + .62), (x + w * 2.2, y, z0 + .95)], [.06, .045, .04, .022], 'bois', 5, .8, False, .10, 'menu', False)
            for _ in range(int((b - a) * dens)):
                x = R.uniform(a, b); k = R.uniform(*t); g = R.uniform(-55, 55); e = R.choice((-1, 1)); i = R.randrange(4); Y0 = (V(math.sin(rad(g)), 0, -math.cos(rad(g))) + V(0, e * R.uniform(.05, .5), 0)).normalized(); X0 = V(0, e, 0).cross(Y0).normalized(); C.carte_feuille((x, y + e * R.uniform(.02, .10), f(x) + R.uniform(.66, hau + .22)), X0, Y0, k, k, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), R.choice(mats))
    rang(-14.8, 14.8, 8.25, trous=((-9.9, -8.1), (-1.9, 1.9))); rang(-14.8, 14.8, 9.75, trous=((-5.4, -3.9), (-1.95, 1.95), (3.9, 5.4))); rang(-14.8, 14.8, 11.25, trous=((-1.95, 1.95),))
    # shed: wall behind, roof, beams
    SW = mur_nu(C, (8.4, -11.55), (-8.4, -11.55), 3.1, .5, 'mur', haut=[(0, 3.3), (16.8, 3.3)], ouv=[fen_arc(4.2, .8, 1.5, .8), fen_arc(12.6, .8, 1.5, .8)]); revet(C, SW, 'd', 'ocre', manque=.55, r=(.4, 1.1))
    C.toit((8.6, -6.55, 2.86), (-8.6, -6.55, 2.86), (-8.6, -11.9, 3.86), (8.6, -11.9, 3.86), 'tuile', .09, unary_union([rect(7.0, -1, 10.6, 9), tache(7.0, 1.2, .7, R), tache(6.9, 3.6, .8, R), tache(10.7, 2.2, .7, R), tache(10.6, 4.6, .6, R), trou(3.4, 2.6, .55, 21), trou(13.6, 1.9, .5, 22)]), .7, 'bois', dos='bois', dur=False)
    [C.poutre((s * 8.5, -7.1, 2.66), (s * R.uniform(1.6, 2.1), -7.1, 2.66), .20, .22, 'bois', use=.010) for s in (-1, 1)]; C.poutre((-8.5, -9.3, 3.10), (-1.5, -9.3, 3.10), .16, .18, 'bois', use=.008); C.poutre((8.5, -9.3, 3.10), (2.4, -9.3, 3.10), .16, .18, 'bois', use=.008); C.poutre((-.2, -7.4, .10), (2.7, -8.3, 2.95), .18, .20, 'bois', use=.012); C.gravats(-1.9, -7.9, .8, .18, 34, ('tuile', 'tuile', 'mur'), (.08, .30), fond='sol', bois=3); C.gravats(2.3, -10.5, .9, .22, 30, ('tuile', 'tuile', 'mur'), (.08, .30), fond='sol', bois=2)
    # north edge: a low wall behind the last row, the hills of vines beyond
    W = C.mur((18.6, 12.35), (-18.6, 12.35), 1.7, .45, 'mur_vigne', bas=.4, haut=[(37.2 * t, 1.7 + R.uniform(-.2, .15)) for t in np.linspace(0, 1, 16)], casse=.10, couronne=1.4, dur=False)
    OBJETS(C, sol_f, rang, foudre, MO, ZL, YC)
    for k_, t_ in (('wine_barrel_01', [2.5, 2.3, 2.05]), ('wooden_bucket_01', [2.2, 2.1, 1.9])):
        for n_ in MAT:
            if k_ in n_: MAT[n_]['teinte'] = list(t_)
    for n_ in MAT:
        if 'peuplier' in n_: MAT[n_]['teinte'] = [.70, .66, .55]
    # ---------- Light, places ----------
    for x, y, z, c, w_, ra in ((0, -4.5, 1.5, (1, .80, .54), 150, .6), (-5.9, -2.3, 1.7, (.92, .90, .90), 85, .5), (5.9, -2.3, 1.7, (1, .88, .70), 85, .5), (0, 4.7, 1.3, (.86, .90, 1.), 55, .4), (-5.5, 3.0, 1.9, (1, .86, .66), 70, .5), (5.5, 3.0, 1.9, (1, .86, .66), 70, .5), (-1.9, 3.9, 2.0, (1, .86, .66), 40, .4), (1.9, 3.9, 2.0, (1, .86, .66), 40, .4), (-5.9, 4.3, 4.2, (.95, .92, .88), 70, .4), (5.9, 4.3, 4.2, (1, .88, .70), 70, .4), (-3.6, -4.6, 1.8, (1, .86, .64), 45, .4), (3.6, -4.6, 1.8, (1, .86, .64), 45, .4), (-3.9, -2.4, 6.2, (1, .82, .56), 90, .5), (2.6, -2.2, 6.1, (1, .82, .56), 90, .5), (-2.2, 2.3, 5.6, (1, .84, .60), 80, .5), (2.6, 2.6, 5.6, (1, .84, .60), 80, .5), (0, -3.2, -1.1, (1, .84, .62), 45, .4), (-6.9, 1.9, -1.5, (.90, .92, 1.), 30, .3), (6.9, 1.9, -1.5, (.95, .90, .85), 30, .3), (-5.2, -9.4, 2.2, (1, .84, .60), 95, .6), (5.2, -9.4, 2.2, (1, .84, .60), 95, .6), (0, -7.6, 2.0, (1, .84, .60), 45, .6)): C.lampe(x, y, z, c, w_, ra)
    C.reglage = dict(lift=(2.4, .48, .13), haut=(.76, .40), plancher=.46, rebond=2.8, teinte=(1, .95, .86), soleil=1.4, appoint=[(s * 4.6, 3.2, 1.4, 2.6, .20, (1, .88, .72), (-6.7, .3, -.1, 6.7, 5.2, 3.2)) for s in (-1, 1)] + [(x, y, -1.7, 2.4, .20, (1, .84, .60), (-6.3, -4.7, -3, 6.3, 4.7, -.2)) for x in (-3.4, 0, 3.4) for y in (-2.4, 2.4)] + [(x, -9.4, 1.4, 2.8, .16, (1, .9, .74), (-8.4, -11.6, -.2, 8.4, -6.8, 3.9)) for x in (-5, 0, 5)])
    C.soleil((-.22, -.86, .40), (1, .74, .44), 6.4); C.ciel((.42, .56, .86), (.92, .80, .62), 1.7)
    C.air(image='doux', lum=2.0, brume=[.44, .42, .40], chaud=[.90, .62, .30], dens=.0055, haut=[-.02, .18, .92], sous=[.17, .15, .09], mouille=.15, rais=1.1, plancher=[.07, .068, .062], film=dict(expo=1.28, sat=1.10, ct=.20, froid=[-.004, .001, .010], chaud=[1.06, 1, .90]))
    C.masque(lambda P, N, clair: np.clip(lisse(.50, .72, fbm(P[..., 0] * .5, P[..., 1] * .5, P[..., 2] * .5) * .6 + fbm(P[..., 0] * 2.3, P[..., 1] * 2.3, P[..., 2] * 2.3, 2) * .4 + .10 * lisse(5.6, 6.6, P[..., 1]) - .3 * lisse(-6., -5.2, -np.abs(P[..., 1] + 9.2) + 2.6)) * (1 - .45 * lisse(.5, .9, N[..., 2]) * (P[..., 2] > .85)), 0, .66))
    C.limites(list(lim.exterior.coords)[:-1]); C.departs([-16.2, 1.5, 0, 0], [16.2, 1.5, 0, 180], [0, -1.65, 0]); C.priorite.append(rect(-7.7, -5.3, 7.7, .33)); C.niveaux = [(rect(-7.7, .36, 7.7, 4.7), -2.9)]
    C.camera('pressoir', (1.35, -4.95, 1.7), (-.9, 1.6, 1.35)); C.camera('cave', (-5.6, 2.6, -1.4), (3, -1, -1.9)); C.camera('cour', (-14.6, -7.6, 1.75), (-7.5, 1.5, 2.7))
def OBJETS(C, sol_f, rang, foudre, MO, ZL, YC):
    """What the harvesters left: each side in its own way."""
    R = C.R; f = lambda x, y: float(sol_f(x, y)); leger(C, 'botte', 0, 3.75, ZL, 4, .95); MAT['J botte Material_004']['teinte'] = [1.7, 1.35, .72]; boite(C, 0, 3.75, ZL, 1.3, .62, .45)
    fut = lambda x, y, z=0., d=0., couche=False, dur=True, t=.90: tonneau(C, x, y, z, d, couche, t, dur)
    # cellar: rows of barrels on beams, along both walls and round the pillars
    for y0, n0 in ((4.05, ((-5.2, -3.4), (-1.9, .2), (2.2, 5.0))), (-4.05, ((-5.6, -2.2), (2.0, 5.6)))):
        for a, b in n0:
            for o in (-.28, .28): C.poutre((a - .3, y0 + o, -2.82), (b + .3, y0 + o, -2.82), .12, .14, 'bois', 'menu', use=.008)
            xs = np.arange(a + .1, b + .05, .78); boite(C, (a + b) / 2, y0, -2.9, b - a + .8, .86, 1.55)
            for x in xs: fut(float(x), y0, -2.75, R.uniform(-3, 3), True)
            for x in xs[:-1]:
                if R.random() < .55: fut(float(x) + .39, y0, -2.75 + .64, R.uniform(-3, 3), True)
    for x, y in ((-3.3, -.95), (3.3, .98), (.0, 1.0)): fut(x, y, -2.9, R.uniform(0, 360))
    for x, y, d, z_ in ((-.60, -3.16, 86, .0), (-.03, -3.20, 93, .0), (.53, -3.14, 98, .0), (-.32, -3.20, 97, .215), (.24, -3.16, 84, .22)): sac(C, x, y, -2.9 + z_, d)
    boite(C, 0, -3.15, -2.9, 1.7, 1.5, .55); C.gravats(.75, -2.7, .8, .16, 34, ('taille', 'mur', 'bloc'), (.05, .30), fond='sol', z=-2.9); C.gravats(-.9, -3.7, .6, .10, 18, ('taille', 'mur'), (.05, .24), fond='sol', z=-2.9)
    pt = [(-6.1, -.42, -.62), (-3.3, -.42, -.72), (0, -.42, -.70), (3.3, -.42, -.72), (6.1, -.42, -.62)]; [C.cable(a, b, .14, .009, 'noir', 7) for a, b in zip(pt, pt[1:])]
    for x, y in ((-4.7, -.9), (4.7, -.9), (-4.7, 2.4), (4.7, 2.4), (-.0, 2.4), (0.6, -1.9)): ampoule(C, x, y, -.62 if abs(y) < 1.2 else -.42, 120 if y > 0 else 105)
    for x, y, z in ((-2.5, 3.55, -2.9), (3.05, -3.6, -2.9), (1.2, 3.75, -2.9), (-5.75, -2.9, -2.9), (5.75, 3.0, -2.9)): lanterne(C, x, y, z); C.lampe(x + (.0 if abs(x) < 5 else -.2 * (1 if x > 0 else -1)), y * .88, z + .75, (1, .72, .42), 46, .22)
    # ground floor
    for x, y, d, k in ((-2.35, -4.6, 6, 1), (-2.95, -4.55, -4, 0), (2.3, -4.62, 3, 1), (2.9, -4.5, 12, 1)):
        for i in range(k + 1): cagette(C, x + R.uniform(-.03, .03), y, .31 * i, d + R.uniform(-5, 5), raisin=i == k)
    for x, y, z in ((1.75, -.55, 0), (-1.75, -.35, 0), (2.05, .15, 0), (-5.6, .1, 0), (5.7, 4.6, 0), (-2.3, 4.55, 0)): panier(C, x, y, z, R.uniform(.9, 1.1), plein=R.random() < .8)
    fut(5.9, -1.35 - 3.2, 0); fut(1.75, 4.72, 0, 30); fut(-1.75, 4.7, 0, 10)
    echelle_(C, -3.6, -4.95, 0, 2.6, 180, 9); echelle_(C, 3.2, -11.0, 0, 2.4, 180, 10)
    C.eclats(rect(-6.3, -5, 6.3, 5), 60, ('bloc', 'planches', 'marc'), .01, (.02, .08)); C.gravats(.95, -2.35, .5, .05, 14, ('taille', 'mur'), (.05, .2), fond='sol')
    for x, y, z in ((-4.45, .28, 2.05), (4.45, .28, 2.05)): lanterne(C, x, y, z)
    C.lampe(-4.45, .0, 2.0, (1, .68, .36), 26); C.lampe(4.45, .0, 2.0, (1, .68, .36), 26)
    # loft: crates high, hay low
    for s in (-1, 1):
        for i, (x, y) in enumerate(((2.75, 3.3), (2.75, 3.85), (3.45, 3.55))):
            for k in range(6 if i < 2 else 4 + (s > 0)): cagette(C, s * x + R.uniform(-.03, .03), y, ZL + .31 * k, 90 * (i == 2) + R.uniform(-5, 5), raisin=False)
        boite(C, s * 2.95, 3.6, ZL, 1.5, 1.2, 1.9)
    for x, y, d in ((.05, 4.6, 85), (-4.2, 1.2, 80), (4.35, 1.25, 96)): leger(C, 'botte', x, y, ZL, d, .95); boite(C, x, y, ZL, 1.25, .6, .44, d)
    leger(C, 'botte', .1, 3.72, ZL + .43, 20, .95); [boite(C, s * 8.7, 4.65, 0, 1.4, 1.5, .85) for s in (-1, 1)]
    # yards
    puits(C, -10.7, -.75, f(-10.7, -.75)); abreuvoir(C, 10.7, -.75, f(10.7, -.75))
    charrette(C, -12.7, -6.9, f(-12.7, -6.9), 18); charrette(C, 12.7, -6.9, f(12.7, -6.9), 158)
    for x, y in ((-8.35, 4.5), (-9.0, 4.95), (8.4, 4.45), (9.1, 5.0)): leger(C, 'botte', x, y, f(x, y), R.uniform(60, 120), 1.05)
    for s in (-1, 1): leger(C, 'botte', s * 8.55, 4.6, .46, 90 + R.uniform(-10, 10), 1.0)
    for i, (x, y) in enumerate(((15.6, -8.9), (16.4, -8.4), (16.0, -9.7), (16.9, -9.3))): fut(x, y, f(x, y), 0); (fut(16.1, -9.05, .92, 0) if i == 0 else None)
    for x, y in ((-15.8, -9.2), (-16.6, -8.6)): fut(x, y, f(x, y), 0)
    buches(C, -17.6, -5.2, f(-17.6, -5.2) - .02, 2.9, 1.0, 88, coupe='coupe'); buches(C, 17.6, -5.2, f(17.6, -5.2) - .02, 2.9, 1.0, 92, coupe='coupe')
    for s in (-1, 1):                                          # stacks of crates in the yard, against the south wall of the chai
        for x, y, k in ((9.3, -4.6, 3), (9.95, -4.7, 4), (9.6, -5.25, 3)):
            for i in range(k): cagette(C, s * x, y, f(s * x, y) + .31 * i, R.uniform(-6, 6), raisin=i == k - 1 and R.random() < .7)
        boite(C, s * 9.65, -4.9, 0, 1.4, 1.1, 1.05)
    # shed: trailer under its canvas, stacks of crates, tools
    remorque(C, 0, -9.35, 0)
    for s in (-1, 1):
        for x, y, k in ((4.0, -9.1, 3), (4.65, -9.2, 3), (4.3, -8.6, 3), (5.2, -9.0, 2)):
            for i in range(k): cagette(C, s * x, y, f(s * x, y) + .31 * i, R.uniform(-8, 8), raisin=i == k - 1)
        boite(C, s * 4.45, -9.0, 0, 1.9, 1.2, 1.0)
    for s in (-1, 1):
        for i, x in enumerate((3.75, 4.5)): fut(s * x, 6.24, 0, 0, dur=False); (fut(s * (x + .1), 6.82, 0, 40, dur=False, t=.82) if i != (s > 0) else None)
    for x, y in ((-7.0, -10.7), (-6.2, -10.75), (6.4, -10.7), (7.1, -10.5)): fut(x, y, f(x, y), 0)
    C.objet('echelle', 2.6, -11.1, 0, 5, 1., dur=False) if False else None
    for x, a in ((-2.6, 8), (-2.35, -6), (3.0, 5)): C.poutre((x, -11.0, .02), (x + math.sin(rad(a)) * .5, -11.25, 1.75), .035, .035, 'planches', 'menu'); C.plaque((x + .0, -10.98, .16), (1, 0, 0), (0, .25, 1), rect(-.12, -.16, .12, .16), .02, 'fonte', c='menu', dur=False)
    # climbing vine on the wall of the start and on the south front
    def grimpe(o, X, N, zone, n, mats=('vigne', 'vigne', 'lierre', 'vigne_r')):
        x0, z0, x1, z1 = zone
        for _ in range(n):
            u, v = R.uniform(x0, x1), R.uniform(z0, z1)
            if float(fbm(u * .7 + 3, v * .8, .5, 3)) < R.uniform(.32, .56): continue
            k = R.uniform(.34, .6); g = R.uniform(-60, 60); i = R.randrange(4); Y0 = (V(0, 0, -1) * math.cos(rad(g)) + V(X) * math.sin(rad(g)) + V(N) * R.uniform(.1, .45)).normalized(); C.carte_feuille(V(o) + V(X) * u + V(0, 0, v) + V(N) * R.uniform(.09, .17) - Y0 * k * .4, V(N).cross(Y0).normalized(), Y0, k, k, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), R.choice(mats))
    for s in (-1, 1): grimpe((s * 14 - s * .23, -.9, 0), (0, 1, 0), (-s, 0, 0), (0, .6, 5.2, 2.5), 90); grimpe((s * 14 + s * .23, -.9, 0), (0, 1, 0), (s, 0, 0), (2.4, 1.2, 5.2, 2.5), 34); grimpe((s * 7.38, -5.9, 0), (0, 1, 0), (s, 0, 0), (4.8 if s > 0 else 5.9, 2.8, 9.3, 5.4), 70)
    grimpe((-7.3, -5.89, 0), (1, 0, 0), (0, -1, 0), (.2, 2.4, 3.4, 5.9), 130); grimpe((-7.3, -5.89, 0), (1, 0, 0), (0, -1, 0), (9.6, 2.6, 14.4, 5.9), 150); grimpe((-7.3, 5.89, 0), (1, 0, 0), (0, 1, 0), (.4, 2.5, 6.0, 5.8), 110)
    # shelves with bottles and jugs, under the loft
    matiere('bouteille', None, 1, (.055, .105, .04), .14); matiere('gres', None, 1, (.46, .30, .17), .45)
    for x0, y0, lg, tour_ in ((-3.9, 5.08, 1.7, 0), (3.9, 5.08, 1.7, 0)):
        for z in (1.32, 1.74): C.plaque((x0, y0 - .10, z), (1, 0, 0), (0, 1, 0), rect(-lg / 2, -.13, lg / 2, .13), .035, 'planches', c='menu', dur=False); [C.poutre((x0 + e * lg * .42, y0 + .02, z - .22), (x0 + e * lg * .42, y0 - .20, z - .02), .035, .035, 'bois', 'menu') for e in (-1, 1)]
        for z in (1.34, 1.76):
            u = -lg / 2 + .10
            while u < lg / 2 - .08:
                k = R.random()
                if k < .62: C.tour(x0 + u, y0 - .10 + R.uniform(-.04, .04), z, [(.037, 0), (.038, .02), (.037, .185), (.016, .235), (.014, .29), (.0, .29)], 'bouteille', 7, c='menu', dur=False); u += R.uniform(.09, .15)
                elif k < .78: C.tour(x0 + u + .06, y0 - .10, z, [(.05, 0), (.085, .06), (.09, .14), (.05, .21), (.045, .25), (.06, .27), (.0, .25)], 'gres', 9, c='menu', dur=False); u += .24
                else: u += .16
    # the walls of the yards: vines on a trellis, iron rings, a leaning ladder
    for s in (-1, 1):
        for y0, y1, n in ((-10.2, -7.2, 80), (-1.6, 2.8, 110), (6.0, 7.2, 34)): grimpe((s * 18.5, 0, 0), (0, 1, 0), (-s, 0, 0), (y0, .5, y1, 2.45), n)
        for y in np.arange(-1.4, 2.7, .55): C.poutre((s * 18.44, y, .1), (s * 18.44, y, 2.3), .03, .03, 'volet', 'menu')
        for z in (.7, 1.3, 1.9): C.poutre((s * 18.42, -1.6, z), (s * 18.42, 2.8, z), .03, .03, 'volet', 'menu')
        grimpe((0, -12.0, 0), (1, 0, 0), (0, 1, 0), (s * 13.2 - 1.7, .6, s * 13.2 + 1.7, 2.5), 80)
        for x in (10.6, 11.7): C.tour(s * x, -11.97, 1.25, [(.085, -.012), (.097, 0), (.085, .012), (.073, 0), (.085, -.012)], 'fonte', 12, c='menu', dur=False, penche=(82, 0))
    echelle_(C, -18.1, 4.4, 0, 2.7, 90, 11); echelle_(C, 15.4, -11.75, 0, 2.6, 180, 10)
    # hills of vines beyond, cypress, trees
    for i in range(9):
        y = 17 + i * 3.2
        for x in np.arange(-44 + (i % 2), 45, 2.0): bande(C, x, y, f(x, y), 2.1, 1.35, i)
    for i in range(8):
        y = -17.5 - i * 3.3
        for x in np.arange(-42 + (i % 2), 43, 2.0): bande(C, x, y, f(x, y), 2.1, 1.35, i)
    for n, x, y, t in (('arbre_chene', -31.5, 4.0, 1.0), ('arbre_erable', 32.0, -7.5, 1.05), ('arbre_chene', 30.8, 2.5, .95), ('arbre_erable', -33.8, -4.4, 1.0)): au_loin(C, n, x, y, f(x, y) - .1, t, 4)
    for x, y, t in ((-29, -12.5, .66), (-31.4, -9.4, .72), (29.6, 11.5, .70), (32, 9.4, .64), (-26, 14, .7), (27, 15, .75), (-9, -22, .6), (12, -26, .7), (13.4, -27, .62)): au_loin(C, 'arbre_peuplier', x, y, f(x, y) - .1, t, 3)
    k = 0
    while k < 70:
        a = R.uniform(0, 2 * pi); d = R.uniform(0, 14); x, y = math.cos(a) * (38 + d), math.sin(a) * (34 + d); k += 1
        if y < -16 and abs(x - y * .26) < 24 and R.random() < .88: continue          # the evening sun comes from there
        au_loin(C, R.choice(('arbre_chene', 'arbre_erable', 'arbre_chene', 'arbre_hetre', 'sapin_pin')), x, y, f(x, y) - .2, R.uniform(.7, 1.1), 2)
def colerette(C, forme, z0, bas, mat, tol=.05):
    """The torn thickness of a floor seen in its hole: a ring of stone from z0 down to bas(y)."""
    p = shapely.geometry.polygon.orient(forme.simplify(tol), 1.); a = np.array(LineString(p.exterior.coords).segmentize(.35).coords)[:, :2]; R = C.R; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))]); m = MAT[mat]['m']; g = np.roll(a[:-1], -1, 0) - np.roll(a[:-1], 1, 0); g = np.concatenate([g, g[:1]]); nn = np.stack([g[:, 1], -g[:, 0]], 1) / np.maximum(np.linalg.norm(g, axis=1), 1e-6)[:, None]; T, U = [], []
    e = np.array([R.uniform(-.02, .09) for _ in a]); e[-1] = e[0]; A = np.concatenate([a, np.full((len(a), 1), z0)], 1); B = np.concatenate([a + nn * e[:, None], np.array([[bas(y)] for _, y in a])], 1)
    for i in range(len(a) - 1): q = [A[i], A[i + 1], B[i + 1], B[i]]; u = [(L[i] / m, z0 / m), (L[i + 1] / m, z0 / m), (L[i + 1] / m, B[i + 1][2] / m), (L[i] / m, B[i][2] / m)]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; U += [[u[0], u[1], u[2]], [u[0], u[2], u[3]]]
    C.tri(T, mat, U, 'gros', True)
def bande(C, x, y, z, l, h, i):
    R = C.R; j = R.randrange(4); a = R.uniform(-.06, .06); C.carte_feuille((x, y, z - .1), V(1, a, 0), V(0, 0, 1), l, h, ((j % 2) * .5 + .05, (j // 2) * .5 + .02, (j % 2) * .5 + .45, (j // 2) * .5 + .40), R.choice(('vigne', 'vigne', 'vigne_r')))
def sac(C, x, y, z, d):
    """A full sack of corks lying on its side: flat sewn ends with two ears, belly that sags, folds near the seams."""
    q = C.R.uniform(.9, 1.1); g = np.random.RandomState(int(d * 7 + x * 100) % 9999); nu, nv = 18, 13; k = MAT['toile']['m']; f1, f2, f3 = g.uniform(0, 6.28, 3); V_ = np.linspace(-1, 1, nv); V_ = np.sign(V_) * np.abs(V_) ** .72; P, U = np.zeros((nv, nu + 1, 3)), np.zeros((nv, nu + 1, 2))
    for i, v in enumerate(V_):
        s = abs(v); w = .245 * (1 - .20 * s ** 2.2 + .13 * s ** 14); h = .150 * q * (1 - s ** 3.0) ** .62 + .004
        for j in range(nu + 1):
            a = 2 * math.pi * j / nu; c, e = math.cos(a), math.sin(a); r = 1 + (.035 * math.sin(3 * a + f1 + 2 * v) + .03 * math.sin(7 * a + f2) * s ** 2 + .02 * math.sin(5 * v + 2 * a + f3)) * (1 - s ** 8); Y = math.copysign(abs(c) ** .82, c) * w * r; Z = math.copysign(abs(e) ** .80, e) * h * r; Z = Z if Z > 0 else Z * .86
            P[i, j] = (v * .41 * (1 + .03 * abs(c) ** 3 * s), Y, .86 * .150 * q * (1 - .45 * s ** 4) + Z); U[i, j] = (v * .45 / k, a * .19 / k)
    m = np.array(Matrix.Rotation(rad(d), 3, 'Z')); P = P @ m.T + np.array([x, y, z]); F = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[1:, 1:], Q[1:, :-1]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[:-1, 1:], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1])]); C.tri(F(P), 'toile', F(U), 'menu', False)
def ampoule(C, x, y, z, w):
    C.cable((x, y, z + .22), (x, y, z + .06), .0, .006, 'noir', 1); C.tour(x, y, z, [(.022, .0), (.026, .05), (.02, .07), (0, .07)], 'fonte', 8, c='menu', dur=False); C.tour(x, y, z - .075, [(0, 0), (.026, .012), (.032, .035), (.022, .07), (.018, .078)], 'ampoule', 8, c='menu', dur=False); C.lampe(x, y, z - .16, (1, .68, .36), w, .05)
def lanterne(C, x, y, z): C.objet('d_lanterne', x, y, z, C.R.uniform(0, 360), 1.1, dur=False)
def grappe(C, x, y, z, r, n):
    """Black grapes: small balls heaped up."""
    R = C.R; t = (1 + 5 ** .5) / 2; v = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]) / math.hypot(1, t); F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(n): a = R.uniform(0, 6.28); d = r * math.sqrt(R.random()); q = R.uniform(.030, .048); o = np.array([x + math.cos(a) * d, y + math.sin(a) * d, z + (1 - (d / r) ** 2) * r * .30]); C.tri(np.array([v[list(k)] for k in F]) * q + o, 'raisin', None, 'menu')
def cagette(C, x, y, z, d, raisin=False):
    """An open crate of thin boards 0.60 x 0.42 x 0.30."""
    R = C.R; a = rad(d); X, Y = V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0); o = V(x, y, z); m = 'planches'
    for s in (-1, 1):
        for h, e in ((.075, .062), (.225, .062)): C.plaque(o + Y * s * .20 + V(0, 0, h), X, (0, 0, 1), rect(-.30, -e, .30, e), .013, m, c='menu', dur=False)
        C.plaque(o + X * s * .294 + V(0, 0, .15), Y, (0, 0, 1), rect(-.193, -.135, .193, .135), .013, m, c='menu', dur=False)
    if raisin: tas(C, o + V(0, 0, .20), X, Y, .285, .188, .085)
    else: q = [o + X * a * .28 + Y * b * .18 + V(0, 0, .03) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; C.tri([[q[0], q[1], q[2]], [q[0], q[2], q[3]]], m, None, 'menu')
def tas(C, o, X, Y, a, b, h, n=6):
    """Black grapes heaped up: a bumpy cushion with our own picture of grapes."""
    R = C.R; f0 = R.uniform(0, 9); G = np.zeros((n + 1, n + 1, 3)); U = np.zeros((n + 1, n + 1, 2)); m = .5
    for i in range(n + 1):
        for j in range(n + 1): u, v = -1 + 2 * i / n, -1 + 2 * j / n; e = h * (1 - u ** 4) * (1 - v ** 4) * (.75 + .5 * math.sin(f0 + i * 1.9 + j * 2.7) * .5) if 0 < i < n and 0 < j < n else 0; G[i, j] = o + X * u * a + Y * v * b + V(0, 0, e); U[i, j] = ((u * a + f0) / m, (v * b + f0) / m)
    g = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[1:, :-1], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[1:, 1:], Q[:-1, 1:]], 2).reshape(-1, 3, Q.shape[-1])]); C.tri(g(G), 'raisin', g(U), 'menu')
def panier(C, x, y, z, t, plein=True):
    C.modele(vite(C, M_('wicker_basket_02'), 340, nom='panier_l', m_tex=512), x, y, z, C.R.uniform(0, 360), taille=.46 * t, tris=340, dur=None)
    if plein:
        K = 9; pr = [(.150 * t, .30), (.135 * t, .345), (.085 * t, .385), (.0, .40)]; C.tour(x, y, z, [(q, h * t) for q, h in pr], 'raisin', K, c='menu', dur=False, tourne=C.R.uniform(0, 90))
def puits(C, x, y, z):
    C.tour(x, y, z - .05, [(1.02, 0), (1.02, .16), (.92, .18), (.92, .84), (1.0, .86), (1.0, 1.0), (.66, 1.0), (.66, .2), (0, .18)], 'taille', 22); C.sol(Point(x, y).buffer(.66, 18), z + .3, 'eau', .01, dos='', dur=False, c='verre')
    q = [(x - .82, y, z + .9), (x - .82, y, z + 1.75), (x - .58, y, z + 2.2), (x, y, z + 2.42), (x + .58, y, z + 2.2), (x + .82, y, z + 1.75), (x + .82, y, z + .9)]; C.tuyau(q, .026, 'fonte', 7, c='menu'); C.tour(x, y - .05, z + 2.05, [(.13, 0), (.13, .02), (.10, .04), (.10, .06), (.13, .08), (.13, .1), (0, .1)], 'fonte', 10, c='menu', dur=False, penche=(90, 0)); C.cable((x + .11, y, z + 2.1), (x + .11, y, z + 1.32), 0, .010, 'toile', 1); C.modele(vite(C, M_('wooden_bucket_01'), 260, nom='seau_l', m_tex=384), x + .11, y, z + 1.0, 30, taille=.36, tris=260, dur=None); C.modele(vite(C, M_('wooden_bucket_01'), 260, nom='seau_l', m_tex=384), x + 1.35, y - .4, z, 200, taille=.36, tris=260, dur=None)
def abreuvoir(C, x, y, z):
    for a, b in (((x - 1.0, y - .8), (x + 1.0, y - .8)), ((x + 1.0, y - .8), (x + 1.0, y + .8)), ((x + 1.0, y + .8), (x - 1.0, y + .8)), ((x - 1.0, y + .8), (x - 1.0, y - .8))): C.mur(a, b, .98, .2, 'taille')
    C.sol(rect(x - 1.1, y - .9, x + 1.1, y + .9).difference(rect(x - .87, y - .67, x + .87, y + .67)), z + 1.05, 'bloc', .08, casse=.012); C.sol(rect(x - .92, y - .72, x + .92, y + .72), z + .80, 'eau', .01, dos='', dur=False, c='verre'); C.sol(rect(x - .92, y - .72, x + .92, y + .72), z + .35, 'bloc', .02, dos=''); pave(C, x + 1.0, y, z, .42, .42, 1.55, 'taille', irr=.01); C.tuyau([(x + .8, y, z + 1.32), (x + .55, y, z + 1.32), (x + .52, y, z + 1.24)], .022, 'fonte', 7, c='menu')
def charrette(C, x, y, z, d):
    """A hand cart with two wheels, baskets on it."""
    R = C.R; a = rad(d); X, Y = V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0); o = V(x, y, z); p = lambda u, v, w: o + X * u + Y * v + V(0, 0, w + u * .05)
    for v in np.arange(-.48, .49, .19): C.poutre(p(-.95, v, .66), p(.95, v, .66), .175, .03, 'bois', 'menu', use=.005)
    for v in (-.56, .56):
        C.poutre(p(-1.0, v, .60), p(2.0, v * .8, .74), .07, .10, 'bois', 'menu', use=.005)
        for w in (.80, .98): C.poutre(p(-.95, v, w), p(.95, v, w), .03, .13, 'bois', 'menu', use=.004)
        for u in (-.9, 0, .9): C.poutre(p(u, v * 1.03, .60), p(u, v * 1.03, 1.08), .05, .05, 'bois', 'menu')
        w = p(0, v * 1.30, .50); roue(C, w.x, w.y, w.z, .52, .06, d, 0, 'bois', 'fonte')
    C.poutre(p(0, -.75, .52), p(0, .75, .52), .07, .07, 'fonte', 'menu'); q = p(1.75, 0, 0); C.poutre(q, p(1.72, 0, .72), .05, .05, 'bois', 'menu')
    for u, v in ((-.6, -.22), (-.1, .24), (.42, -.2), (.55, .28)): q = p(u, v, .69); panier(C, q.x, q.y, q.z, 1.15, plein=R.random() < .75)
    boite(C, x, y, z, 2.1, 1.35, 1.05, d)
def remorque(C, x, y, z):
    """The harvest trailer under its canvas: the high cover of the shed."""
    R = C.R
    for v in np.arange(-.75, .76, .25): C.poutre((x - 1.75, y + v, z + .72), (x + 1.75, y + v, z + .72), .235, .04, 'bois', 'menu', use=.005)
    for s in (-1, 1):
        for h in (.86, 1.06, 1.26): C.poutre((x - 1.78, y + s * .90, z + h), (x + 1.78, y + s * .90, z + h), .035, .18, 'volet', 'menu', use=.005); C.poutre((x + s * 1.78, y - .9, z + h), (x + s * 1.78, y + .9, z + h), .035, .18, 'volet', 'menu', use=.005)
        for u in (-1.7, -.6, .6, 1.7): C.poutre((x + u, y + s * .94, z + .6), (x + u, y + s * .94, z + 1.42), .06, .06, 'fonte', 'menu')
        for u in (-.62, .62): C.tour(x + u, y + s * .82 + (.0 if s > 0 else 0), z + .40, [(0, -.10), (.20, -.10), (.36, -.10), (.40, -.06), (.40, .06), (.36, .10), (.20, .10), (0, .10)], 'noir', 18, c='menu', dur=False, penche=(90, 0)); C.tour(x + u, y + s * .93, z + .40, [(0, -.01), (.20, -.01), (.20, .01), (0, .03)], 'rouille', 12, c='menu', dur=False, penche=(90 * -s, 0))
    C.poutre((x - .9, y, z + .52), (x + 3.0, y, z + .46), .10, .12, 'fonte', 'menu'); C.poutre((x + 2.7, y, z), (x + 2.7, y, z + .5), .07, .07, 'fonte', 'menu')
    # canvas over hoops
    nu, nv = 14, 12; G = []
    for i in range(nu + 1):
        u = -1.86 + 3.72 * i / nu; sag = .05 * math.sin(i / nu * pi * 3) ** 2; row = []
        for j in range(nv + 1): t = j / nv * 2 - 1; e = .98 + .025 * math.sin(i * 1.3 + j * 2.1); row.append((x + u, y + t * e, z + 1.32 + (.86 - sag) * max(0., 1 - abs(t) ** 3.0) - (.10 + .05 * math.sin(i * 1.9) if abs(t) > .99 else 0)))
        G.append(row)
    G = np.array(G); f = np.concatenate([np.stack([G[:-1, :-1], G[1:, :-1], G[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([G[:-1, :-1], G[1:, 1:], G[:-1, 1:]], 2).reshape(-1, 3, 3)]); C.tri(f, 'bache', None, 'menu'); C.tri(f[:, ::-1] - [0, 0, .012], 'bache', None, 'menu')
    boite(C, x, y, z + .55, 3.6, 1.86, 1.6); boite(C, x, y, z, 2.2, 1.8, .6)
