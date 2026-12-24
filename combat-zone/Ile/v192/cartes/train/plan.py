# Le Rapide de 22 h 10, Ligne des Hautes-Combes, 6 h 20, la nuit s'en va. x: towards the front of the train (east), y north.
LIEU = 'Ligne des Hautes-Combes · 6 h 20, la nuit s’en va'
from PIL import ImageDraw, ImageFont
cos, sin = math.cos, math.sin
GR, VI, DE, FI = 'plus_grenade_', 'plus_ville_', 'plus_dedans_', 'plus_finale_'
_s = open(ICI + '/../rotonde/plan.py').read()
for _a, _b in (('def police', 'def enseignes'), ('# ---------- Small shapes', '# ---------- The engine')): exec(compile(_s[_s.index(_a):_s.index(_b)], 'formes', 'exec'), globals())

# ---------- Our enamel plates, the map of the line, two small paintings ----------
def plaques():
    n = 'esct_train_plaques.webp'; f = f'{IM}/{n}'
    if os.path.exists(f): return n
    A = Image.new('RGB', (1024, 512), (60, 40, 28)); d = ImageDraw.Draw(A); g = lambda t, k='InterDisplay-Black': police(k, t)
    def tx(x, y, s, p, c, a='mm'): d.text((x, y), s, font=p, fill=c, anchor=a)
    def plate(x0, y0, x1, y1, fond, bord, s, t, c): d.rectangle((x0, y0, x1, y1), fond); d.rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), None, bord, 4); tx((x0 + x1) / 2, (y0 + y1) / 2, s, g(t), c)
    plate(0, 0, 512, 110, (20, 34, 84), (226, 220, 200), 'VOITURE 7', 72, (232, 226, 208)); plate(512, 0, 1024, 110, (20, 34, 84), (226, 220, 200), 'FOURGON', 72, (232, 226, 208))
    d.rectangle((0, 110, 512, 200), (228, 222, 204)); tx(256, 136, 'NE PAS SE PENCHER', g(40), (142, 20, 16)); tx(256, 174, 'AU DEHORS', g(36), (142, 20, 16)); plate(512, 110, 1024, 200, (92, 14, 18), (212, 172, 92), 'VOITURE-RESTAURANT', 40, (222, 184, 104))
    d.rectangle((0, 200, 256, 300), (150, 20, 16)); tx(128, 234, 'SIGNAL', g(38), (236, 228, 210)); tx(128, 272, 'D’ALARME', g(36), (236, 228, 210)); d.rectangle((256, 200, 352, 300), (228, 222, 204)); tx(304, 250, 'W.C.', g(34), (24, 34, 74))
    for i in range(6): d.ellipse((354 + i * 64, 202, 416 + i * 64, 262), (206, 164, 84)); d.ellipse((359 + i * 64, 207, 411 + i * 64, 257), (30, 26, 24)); tx(385 + i * 64, 232, str(i + 1), g(38), (222, 184, 104))
    d.rectangle((738, 200, 1024, 264), (226, 218, 196)); tx(881, 220, 'COURRIER', g(28), (30, 30, 34)); tx(881, 248, 'HAUTES-COMBES', g(24), (142, 20, 16)); d.rectangle((352, 264, 1024, 300), (60, 40, 28))
    d.rectangle((0, 300, 340, 512), (222, 208, 172)); tx(170, 322, 'LIGNE DES HAUTES-COMBES', g(20), (60, 34, 24)); P = [(26, 470), (74, 440), (108, 452), (150, 404), (196, 412), (232, 366), (278, 372), (314, 344)]; d.line(P, (142, 24, 18), 5, 'curve')
    for (x, y), s in zip(P, ('Valmont', '', 'Lormaye', '', 'Brévenne', '', 'Le Sauvage', 'Hautes-Combes')):
        d.ellipse((x - 6, y - 6, x + 6, y + 6), (222, 208, 172), (60, 34, 24), 3)
        if s: tx(x + (0 if x < 300 else -26), y + 17, s, g(13, 'InterDisplay-Bold'), (60, 34, 24))
    for i in range(16): x = 20 + (i * 67) % 290; y = 350 + (i * 41) % 60; d.polygon([(x, y), (x + 8, y - 12), (x + 16, y)], (172, 152, 118))
    for x0, c in ((340, ((232, 178, 128), (118, 138, 172), (222, 228, 238), (36, 52, 60))), (680, ((150, 178, 206), (92, 112, 142), (214, 222, 234), (44, 74, 78)))):
        d.rectangle((x0, 300, x0 + 342, 512), c[0]); d.polygon([(x0, 430), (x0 + 70, 344), (x0 + 120, 392), (x0 + 190, 322), (x0 + 270, 404), (x0 + 342, 352), (x0 + 342, 512), (x0, 512)], c[1]); d.polygon([(x0 + 190, 322), (x0 + 160, 356), (x0 + 184, 350), (x0 + 200, 362), (x0 + 224, 356)], c[2]); d.polygon([(x0 + 70, 344), (x0 + 46, 374), (x0 + 72, 366), (x0 + 92, 368)], c[2]); d.rectangle((x0, 448, x0 + 342, 512), c[3])
        for i in range(14): x = x0 + 8 + i * 25; h = 22 + (i * 13) % 26; d.polygon([(x - 9, 470), (x, 470 - h), (x + 9, 470)], (22, 36, 34))
    q = np.asarray(A).astype(np.float32); yy, xx = np.mgrid[0:512, 0:1024]; q *= (.74 + .42 * fbm(xx / 50., yy / 50., 0, 5))[..., None]; Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)).save(f, 'WEBP', quality=88, method=5); return n
PL = dict(voiture=(0, 0, 512, 110), fourgon=(512, 0, 1024, 110), pencher=(0, 110, 512, 200), resto=(512, 110, 1024, 200), alarme=(0, 200, 256, 300), wc=(256, 200, 352, 300), courrier=(738, 200, 1024, 264), carte=(0, 300, 340, 512), vue1=(340, 300, 680, 512), vue2=(682, 300, 1022, 512), **{f'n{i + 1}': (354 + i * 64, 202, 416 + i * 64, 262) for i in range(6)})
def plate(C, k, o, X, l, cadre=0., Y=(0, 0, 1)):
    x0, y0, x1, y1 = PL[k]; h = l * (y1 - y0) / (x1 - x0); o, X, Y = V(o), V(X).normalized(), V(Y).normalized(); N = X.cross(Y); u = (x0 / 1024 + .001, 1 - y1 / 512 + .002, x1 / 1024 - .001, 1 - y0 / 512 - .002); p = [o + X * l / 2 * a + Y * h / 2 * b + N * .012 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; uv = [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'plaque_', [[uv[0], uv[1], uv[2]], [uv[0], uv[2], uv[3]]], 'menu')
    if cadre:
        for a, b in ((p[0], p[1]), (p[1], p[2]), (p[2], p[3]), (p[3], p[0])): C.poutre(a, b, cadre, .03, 'bois_f' if cadre > .02 else 'laiton', 'menu')

def neige_d():
    "Our snow picture: the snow of the roofs without its dark strokes, kept dark so that the mask decides (the colour of the material brings it back)."
    n = 'esct_train_neige_d.webp'; f = f'{IM}/{n}'
    if not os.path.exists(f):
        from PIL import ImageFilter
        a = Image.open(ou_jeu('esct_toits_neige_d_512.webp')).convert('RGB'); q = np.tile(np.asarray(a).astype(np.float32), (3, 3, 1)); b = np.asarray(Image.fromarray(q.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32); m = b.mean((0, 1)); q = np.maximum(q, b - 3.); q = q - b * .7 + m * .7; Image.fromarray(np.clip(q[512:1024, 512:1024], 0, 255).astype(np.uint8)).save(f, 'WEBP', quality=88, method=5)
    return n
def panorama():
    "Far mountains painted once: snow, bare rock along the lines of fall, firs at the foot (0 = foot, 1 = crest; its two sides join)."
    n = 'esct_train_cimes_d.webp'; f = f'{IM}/{n}'
    if os.path.exists(f): return n
    W, H = 2048, 384; v, u = np.mgrid[0:H, 0:W].astype(np.float32); u /= W; v = 1 - v / H; A = 2 * pi * u; ca, sa = np.cos(A), np.sin(A)
    F = lambda e, k, o_, oc=5: fbm(ca * e + o_, sa * e + o_, v * k, oc); cr = lambda q: 1 - np.abs(2 * q - 1)
    w0 = F(5., 2., 40.) - .5; w1 = F(14., 6., 44.) - .5; F_ = lambda e, k, o_, oc=5: fbm(ca * e + o_ + w0 * 1.6 + w1 * .5, sa * e + o_ + w1 * .8, v * k + w0 * 1.2, oc)
    big = cr(F_(2.6, .9, 3.)); pli = cr(F_(7., 2.4, 7.)); fin = cr(F_(20., 7., 12.)); haut = big * .56 + pli * .30 + fin * .14; gu = np.roll(haut, -4, 1) - np.roll(haut, 4, 1); gv = np.roll(haut, -3, 0) - np.roll(haut, 3, 0); ombre = np.clip(.52 + gu * 5.5 - gv * 3., 0, 1)
    roc = lisse(.50, .60, F_(16., 8., 21., 5) * .62 + .20 * np.clip(1.2 - np.abs(v - .62) * 1.9, 0, 1) + np.abs(gu) * 1.3 + .10 * (ombre < .4)); neige = np.array([.80, .84, .93]); bleu = np.array([.36, .45, .66]); c = neige * ombre[..., None] + bleu * (1 - ombre[..., None]); ro = np.array([.215, .225, .28]) * (.55 + .85 * ombre[..., None]) * (.70 + .6 * F(70., 30., 5., 3)[..., None]); c = c * (1 - .84 * roc[..., None]) + ro * .84 * roc[..., None]
    lis = .30 + .30 * (F_(5., 1.5, 31., 4) - .5) * 2; dens = lisse(.12, -.08, v - lis + .24 * (F(60., 26., 9., 3) - .5)); grain = F(230., 80., 2., 3); sap = np.array([.060, .10, .115]) * (.35 + 1.5 * grain[..., None]); k = (lisse(.36, .56, grain * .7 + dens * .50 - .10) * dens)[..., None]; c = c * (1 - k) + sap * k
    Image.fromarray((np.clip(c, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).save(f, 'WEBP', quality=80, method=5); return n
# ---------- Pieces of a train ----------
def decale(C, r, dx):
    "What was built since r = C.repere() moves by dx."
    T0, n, l = r; d = np.array([dx, 0, 0], np.float32)
    for k, v in C.T.items():
        for i in range(T0.get(k, 0), len(v)): v[i] = (v[i][0] + d, v[i][1])
def qd(C, a, b, c_, d, mat, c='menu'): C.tri([[a, b, c_], [a, c_, d]], mat, None, c)
def est(C, f):
    """What f builds (in the west) goes to the east only."""
    T0, n, l = C.repere(); f(); n1 = {k: len(v) for k, v in C.T.items()}; c1, l1 = len(C.col), len(C.lampes); C.miroir((T0, n, l))
    for k, v in C.T.items(): del v[T0.get(k, 0):n1.get(k, 0)]
    for P, U in C.T.get(('menu', 'plaque_'), [])[T0.get(('menu', 'plaque_'), 0):]: U[..., 0] = U[..., 0].min() + U[..., 0].max() - U[..., 0]          # our plates read from left to right on both sides
    del C.col[n:c1]; del C.lampes[l:l1]
def rideau(C, x, y, z0, z1, l, mat, s=1, serre=.0, n=9):
    """A curtain that hangs in folds; s: the side it comes forward; serre: how much it is gathered at the tie."""
    T, U = [], []; k = MAT[mat]['m']; Z = [z1, z1 - (z1 - z0) * .35, z1 - (z1 - z0) * .62, z0]; G = [1, .86, 1 - serre, .92 if serre < .3 else .74]; f = lambda i, j: V(x + (i / n - .5) * l * G[j], y + s * (.030 * (i % 2) + .012 * sin(i * 2.1 + j)), Z[j])
    for j in range(3):
        for i in range(n): p = [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]; u = [(i * .05 / k * 2, -j * .3 / k), ((i + 1) * .05 / k * 2, -j * .3 / k), ((i + 1) * .05 / k * 2, -(j + 1) * .3 / k), (i * .05 / k * 2, -(j + 1) * .3 / k)]; T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]; U += [[u[0], u[2], u[1]], [u[0], u[3], u[2]]]
    C.tri(T, mat, U, 'menu')
def cadre(C, o, X, l, h, mat, e=.035, p=.02, N=None):
    """A raised frame on a panelled wall: o its lower left corner."""
    o, X = V(o), V(X).normalized(); Z = V(0, 0, 1); a, b, c, d = o, o + X * l, o + X * l + Z * h, o + Z * h
    for q, w in ((a, b), (b, c), (c, d), (d, a)): C.poutre(q, w, p if abs((w - q).z) < .01 else e, e if abs((w - q).z) < .01 else p, mat, 'menu') if abs(X.x) > .5 else C.poutre(q, w, p if abs((w - q).z) < .01 else p, e if abs((w - q).z) < .01 else e, mat, 'menu')
def chambranle(C, x, y, l, h, axe, mat, e=.085, ep=.12, z=0.):
    """The wooden frame of a door; axe: 'x' when one walks through it along x."""
    for k in (-1, 1): boite(C, *((x - ep / 2, y + k * (l / 2 + e / 2) - e / 2, z, x + ep / 2, y + k * (l / 2 + e / 2) + e / 2, z + h) if axe == 'x' else (x + k * (l / 2 + e / 2) - e / 2, y - ep / 2, z, x + k * (l / 2 + e / 2) + e / 2, y + ep / 2, z + h)), mat)
    boite(C, *((x - ep / 2 - .01, y - l / 2 - e - .02, z + h, x + ep / 2 + .01, y + l / 2 + e + .02, z + h + e) if axe == 'x' else (x - l / 2 - e - .02, y - ep / 2 - .01, z + h, x + l / 2 + e + .02, y + ep / 2 + .01, z + h + e)), mat)
def malle(C, x, y, z, l, p, h, mat='cuir', d=0., dur=False):
    """A trunk with its straps, corners and lock."""
    a = rad(d); X, Y = V(cos(a), sin(a), 0), V(-sin(a), cos(a), 0); o = V(x, y, z); C.poutre(o - X * l / 2 + V(0, 0, h / 2), o + X * l / 2 + V(0, 0, h / 2), p, h, mat, 'menu')
    for k in (-.28, .28): C.poutre(o + X * l * k - Y * (p / 2 + .006) + V(0, 0, h / 2), o + X * l * k + Y * (p / 2 + .006) + V(0, 0, h / 2), .045, h + .014, 'bois_f', 'menu')
    for k in (-1, 1): C.poutre(o + X * (l / 2 - .02) * k - Y * (p / 2 + .004) + V(0, 0, h * .5), o + X * (l / 2 - .02) * k + Y * (p / 2 + .004) + V(0, 0, h * .5), .05, h + .010, 'laiton_t', 'menu') if l > .7 else 0
    C.poutre(o - Y * (p / 2 + .012) - X * .06 + V(0, 0, h * .62), o - Y * (p / 2 + .012) + X * .06 + V(0, 0, h * .62), .02, .09, 'laiton', 'menu')
def sac(C, x, y, z=0., t=1., mat='jute', d=0.):
    """A mail sack tied at the neck, not two alike."""
    R = C.R; k = MAT[mat]['m']; n = 11; pr = [(.02, 0), (.25, .02), (.31, .14), (.30, .34), (.24, .52), (.10, .62), (.07, .66), (.13, .74), (.05, .77)]; f = [R.uniform(0, 6) for _ in range(3)]; P = [[V(x, y, z) + V(cos(rad(d) + 2 * pi * i / n) * r * (1 + .12 * sin(i * 2 + f[0] + h * 5) + .07 * sin(i * 3 + f[1])), sin(rad(d) + 2 * pi * i / n) * r * .86 * (1 + .10 * sin(i * 2 + f[2])), h) * t for i in range(n + 1)] for r, h in pr]; T = []
    for q in P: q[-1] = q[0]
    for a, b in zip(P, P[1:]):
        for i in range(n): T += [[a[i], a[i + 1], b[i + 1]], [a[i], b[i + 1], b[i]]]
    C.tri(T, mat, None, 'menu')
def globe(C, x, y, z, r=.11, w=26, c=(1, .62, .28), m='lampe_ambre', haut=True):
    """A ceiling lamp: brass ring, milk glass."""
    C.tour(x, y, z, [(0, -r * .82), (r * .52, -r * .70), (r * .88, -r * .36), (r, 0)], m, 12, 'menu', False); C.tour(x, y, z - .01, [(r * 1.0, 0), (r * 1.16, .008), (r * 1.16, .03), (r * .7, .05)], 'laiton', 14, 'menu', False)
    if w: C.lampe(x, y, z - .42, c, w, .14)
def bogie(C, x):
    for k in (-1, 1):
        for d in (-.95, .95): cyl(C, (x + d, k * .68, -.74), (x + d, k * 9, -.74), [(.46, 0), (.46, .11), (.40, .12), (.10, .12), (.10, .20), (0, .20)], 'acier_noir', 16, 'menu')
        C.plaque((x, k * .98, -.66), (1, 0, 0), (0, 0, 1), Polygon([(-1.35, -.10), (-1.2, .12), (-.5, .12), (-.25, -.12), (.25, -.12), (.5, .12), (1.2, .12), (1.35, -.10), (.6, -.05), (.4, -.28), (-.4, -.28), (-.6, -.05)]), .06, 'acier_noir', c='menu', dur=False)
    boite(C, x - .25, -.95, -.55, x + .25, .95, -.25, 'acier_noir')

def plan(C):
    R = C.R; E = plaques()
    # ---------- matters ----------
    NE = dict(jeu=neige_d(), relief_jeu='esct_toits_neige_n_512.webp', arm_jeu='esct_toits_neige_a.webp', relief=.6); matiere('neige', None, 2.6, (5.3, 5.7, 6.5), 1., **NE); matiere('neige_m', None, 2.2, (5.5, 5.9, 6.7), 1., **NE)
    matiere('flanc_o', 'blue_metal_plate', 2.4, (1.05, 1.0, 1.12), .8); matiere('flanc_e', None, 2.2, (.30, .046, .044), .62, jeu=GR + 'green_metal_rust_gris.webp', relief_jeu=GR + 'green_metal_rust_n.webp', arm_jeu='green_metal_rust_a.webp')
    matiere('toit', 'metal_plate_02', 2.1, (.95, 1.02, 1.12), .9, 0, relief=1.2, dessus='neige'); matiere('tole', 'metal_plate_02', 1.3, (1.0, 1.02, 1.06), .85, 0); matiere('plancher', 'weathered_planks', 1.9, (1.9, 1.75, 1.6), .95, relief=1.3, dessus='neige'); matiere('plancher_sec', 'weathered_planks', 1.7, (2.5, 1.95, 1.45), .85, relief=1.2); matiere('planches_v', None, 1.7, (1.35, 1.0, .68), .85, jeu=DE + 'brown_planks_03_d.webp', relief_jeu=DE + 'brown_planks_03_n.webp')
    matiere('bois', 'rosewood_veneer1', 2.4, (1.10, 2.35, 5.0), .46, relief=.5); matiere('bois_e', 'rosewood_veneer1', 1.7, (.95, 1.55, 3.6), .44, relief=.5); matiere('bois_f', 'rosewood_veneer1', .9, (.80, 1.50, 3.4), .46, relief=.5); matiere('lambris_n', 'dark_paneled_wood', 1.9, (5.4, 8.6, 7.0), .7)
    matiere('tapis_o', None, 1.1, (1.0, 1.7, 5.6), 1., jeu=FI + 'dirty_carpet_d.webp', relief_jeu=FI + 'dirty_carpet_n.webp', relief=1.4); matiere('tapis_e', None, 1.1, (3.7, .44, .46), 1., jeu=FI + 'dirty_carpet_d.webp', relief_jeu=FI + 'dirty_carpet_n.webp', relief=1.4); matiere('caoutchouc', None, .8, (2.0, 2.0, 2.4), .9, jeu=FI + 'dirty_carpet_d.webp', relief_jeu=FI + 'dirty_carpet_n.webp', relief=1.6)
    L_ = dict(jeu=DE + 'rough_linen_d.webp', relief_jeu=DE + 'rough_linen_n.webp', relief=1.3)
    matiere('velours_o', None, .6, (.21, .28, .64), .95, double=1, **L_); matiere('velours_e', None, .6, (.80, .055, .042), .95, double=1, **L_); matiere('drap', None, .7, (2.55, 1.58, .84), .95, double=1, **L_); matiere('bache', None, .9, (.50, .375, .145), .9, dessus='neige', **L_); matiere('jute', None, .5, (1.6, .74, .26), 1., **L_); matiere('couverture', None, .5, (1.9, .40, .085), 1., **L_)
    matiere('laiton', None, 1, (.86, .62, .28), .34, 1); matiere('laiton_t', None, 1, (.62, .45, .22), .5, 1); matiere('creme', None, 2., (.80, .70, .52), .5); matiere('cuir', None, .7, (2.3, 1.85, 1.4), .7, jeu='etabli_cuir_col.webp', relief_jeu='etabli_cuir_nor.webp'); matiere('cuir_n', None, .7, (1.2, 1.05, .95), .75, jeu='etabli_cuir_col.webp', relief_jeu='etabli_cuir_nor.webp', double=1)
    matiere('acier_noir', None, 1.1, (.42, .42, .46), .8, 0, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp', arm_jeu=GR + 'rusty_metal_02_a.webp'); matiere('rouille', None, 1.1, (.80, .66, .58), .95, 0, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp', arm_jeu=GR + 'rusty_metal_02_a.webp'); matiere('acier', None, 1.3, (.30, .33, .36), .7, 0, jeu=GR + 'green_metal_rust_gris.webp', relief_jeu=GR + 'green_metal_rust_n.webp'); matiere('fonte', None, 1, (.13, .13, .14), .6, 0); matiere('rail', None, 1, (.50, .52, .56), .28, 1); matiere('pneu', None, .6, (.075, .075, .08), .9); matiere('porcelaine', None, 1, (.82, .80, .74), .25); matiere('bouteille', None, 1, (.05, .11, .06), .12); matiere('email', None, 1, (.80, .78, .70), .35)
    matiere('verre', None, 1, (.50, .60, .70), .05, verre=1, opacite=.12); matiere('givre', None, .5, (.80, .90, 1.0), .75, verre=1, opacite=.42); matiere('plaque_', None, 1, (1.05, 1, .94), .5, jeu=E); matiere('lampe_ambre', None, 1, emission=(4.6, 2.9, 1.35)); matiere('abat_jour', None, 1, emission=(1.7, .86, .34)); matiere('vitre_lum', None, 1, emission=(1.25, .78, .36)); matiere('lueur', None, 1, emission=(.85, .50, .20), verre=1, opacite=.14, rug=1); matiere('rouge_feu', None, 1, emission=(3.4, .16, .06)); matiere('papier', None, 1, (.66, .58, .43), 1.); matiere('kraft', None, 1, (.40, .25, .13), 1.)
    FX, DX = (-13.5, -11.1, -8.7), (-13.65, -10.85, -8.75); RA = 5.55; AR = 18.92

    def courbe(x0, x1, mat, z=2.85, c='gros'): cyl(C, (x0, 0, z - RA), (x1, 0, z - RA), [(RA, x1 - x0), (RA, 0)], mat, 12, c, False, -AR, AR)
    def nervure(x, mat, l=.07, z=2.85, e=.05): cyl(C, (x - l / 2, 0, z - RA), (x + 9, 0, z - RA), [(RA, l), (RA - e, l), (RA - e, 0), (RA, 0)][::1], mat, 10, 'menu', False, -AR, AR)
    def vitre(x, y, s, l=1.4, z0=.95, h=1.0, casse=False, sd=1):
        """A window: glass that stops bodies, wooden frame inside, metal outside, frost in the corners. s: +1 north, -1 south."""
        g = rect(x - l / 2, z0, x + l / 2, z0 + h); X = (1, 0, 0) if s < 0 else (-1, 0, 0); f = (lambda q: q) if s < 0 else (lambda q: affinity.scale(q, -1, 1, origin=(0, 0)))
        if casse: t = tache(x + .18, z0 + h * .55, .40, random.Random(sd), .9, 15); C.plaque((0, y, 0), X, (0, 0, 1), f(g.difference(t)), 0, 'verre', c='verre', dur=False); C.dur([[(x - l / 2, y, z0), (x + l / 2, y, z0), (x + l / 2, y, z0 + h)], [(x - l / 2, y, z0), (x + l / 2, y, z0 + h), (x - l / 2, y, z0 + h)]])
        else: C.plaque((0, y, 0), X, (0, 0, 1), f(g), 0, 'verre', c='verre', dur=True)
        gi = g.difference(affinity.scale(tache(x, z0 + h * .56, h * .50, random.Random(sd + 5), .30, 26), l / h * 1.02, 1.04, origin=(x, z0 + h * .56))); C.plaque((0, y + s * .012, 0), X, (0, 0, 1), f(gi if not casse else gi.difference(t.buffer(.02))), 0, 'givre', c='verre', dur=False)
        i = y - s * .055; o = y + s * .058
        for q, w, m in ((i, .075, 'bois_f'), (o, .045, 'laiton_t')):
            for a, b in (((x - l / 2 - w / 2, q, z0 - w), (x - l / 2 - w / 2, q, z0 + h + w)), ((x + l / 2 + w / 2, q, z0 - w), (x + l / 2 + w / 2, q, z0 + h + w))): C.poutre(a, b, w, .045 if q == i else .02, m, 'menu') if False else boite(C, a[0] - w / 2, q - (.022 if q == i else .01), a[2], a[0] + w / 2, q + (.022 if q == i else .01), b[2], m)
            for z in (z0 - w / 2, z0 + h + w / 2): boite(C, x - l / 2, q - (.022 if q == i else .01), z - w / 2, x + l / 2, q + (.022 if q == i else .01), z + w / 2, m)
        boite(C, x - l / 2, i - .012, z0 + h * .70 - .014, x + l / 2, i + .012, z0 + h * .70 + .014, 'bois_f')
    def roue_b(*a): 0

    def demi(cote):
        O = cote == 'ouest'; FL, BO, TA, VE = ('flanc_o', 'bois', 'tapis_o', 'velours_o') if O else ('flanc_e', 'bois_e', 'tapis_e', 'velours_e'); xa, xb = -16.2, -5.8
        # ---------- the car: shell, end walls, floor, ceiling ----------
        fe = [fenetre(x - xa, 1.4, .95, 1.0) for x in FX] + [fenetre(x - xa, .5, 1.15, .80) for x in (-6.65, -15.4)]; fn = [fenetre(xb - x, 1.4, .95, 1.0) for x in FX] + [fenetre(xb - x, .5, 1.15, .80) for x in (-6.65, -15.4)]
        C.mur((xa, -1.85), (xb, -1.85), 2.95, .10, FL, ouv=fe, dos=BO, tranche='bois_f'); C.mur((xb, 1.85), (xa, 1.85), 2.95, .10, FL, ouv=fn, dos=BO, tranche='bois_f'); H = [(0, 2.93), (.55, 3.12), (3.25, 3.12), (3.8, 2.93)]
        C.mur((xb - .05, -1.9), (xb - .05, 1.9), 3.1, .10, FL, haut=H, ouv=[porte(1.9, 1.4, 2.05)], dos=BO, tranche='bois_f'); C.mur((xa + .05, 1.9), (xa + .05, -1.9), 3.1, .10, FL, haut=H, ouv=[porte(1.9, 1.4, 2.05)], dos=BO, tranche='bois_f')
        C.sol(rect(-14.7, -1.8, -7.5, 1.8), 0, TA, .12, dos='acier_noir'); [C.sol(rect(a, -1.8, b, 1.8), 0, 'caoutchouc', .12, dos='acier_noir') for a, b in ((xa, -14.7), (-7.5, xb))]
        HA = rect(-10.9, -1.5, -9.9, -.5)
        for a, b in ((xa + .1, -10.9), (-9.9, xb - .1)): courbe(a, b, 'creme')
        zy = lambda y: 2.85 - RA + math.sqrt(RA * RA - y * y)
        for y0, y1 in ((-1.8, -1.5), (-.5, 1.8)):                # the ceiling beside the hatch
            K = [y0 + (y1 - y0) * i / 6 for i in range(7)]; C.tri([t for a, b in zip(K, K[1:]) for t in (((-10.9, a, zy(a)), (-10.9, b, zy(b)), (-9.9, b, zy(b))), ((-10.9, a, zy(a)), (-9.9, b, zy(b)), (-9.9, a, zy(a))))], 'creme', None, 'gros')
        for k in ((-10.9, -1.5, -9.9, -1.5), (-9.9, -1.5, -9.9, -.5), (-9.9, -.5, -10.9, -.5), (-10.9, -.5, -10.9, -1.5)): a, b = V(k[0], k[1], 0), V(k[2], k[3], 0); C.tri([[a + V(0, 0, 2.55), b + V(0, 0, 3.22), b + V(0, 0, 2.55)], [a + V(0, 0, 2.55), a + V(0, 0, 3.22), b + V(0, 0, 3.22)]], 'bois_f', None, 'menu', True); C.tri([[a + V(0, 0, 2.55), b + V(0, 0, 2.55), b + V(0, 0, 3.22)], [a + V(0, 0, 2.55), b + V(0, 0, 3.22), a + V(0, 0, 3.22)]], 'bois_f', None, 'menu')
        for x in (-15.45, -13.5, -12.3 + .6, -9.0, -7.55, -6.65): nervure(x, 'bois_f', .06, 2.85, .035)
        for s in (-1, 1): longue(C, (xa + .1, s * 1.775, 2.50), (xb - .1, s * 1.775, 2.50), .05, .07, 'bois_f', 2.4); longue(C, (xa + .1, s * 1.79, .86), (xb - .1, s * 1.79, .86), .025, .05, 'bois_f', 2.4); longue(C, (xa + .1, s * 1.79, .07), (xb - .1, s * 1.79, .07), .02, .14, 'bois_f', 2.4)
        # ---------- partitions, doors, frames ----------
        C.mur((-14.7, .25), (-7.5, .25), 2.84, .08, BO, ouv=[porte(x + 14.7, 1.2, 2.05) for x in DX], tranche='bois_f')
        for x in (-12.3, -9.9, -7.5): C.mur((x, -1.8), (x, .21), 2.84, .08, BO, ouv=[porte(1.45, 1.1, 2.05)], tranche='bois_f'); chambranle(C, x, -.35, 1.1, 2.05, 'x', 'bois_f', .07)
        C.mur((-14.7, -1.8), (-14.7, .21), 2.84, .08, BO, tranche='bois_f')
        for x in (-14.7, -7.5): C.mur((x, .29), (x, 1.8), 2.84, .08, BO, ouv=[surbaisse(.755, 1.26, 2.25, .18)], tranche='bois_f')
        for x in (-14.7, -7.5): boite(C, x - .055, .19, 0, x + .055, .31, 2.84, 'bois_f')
        for x in (-12.3, -9.9): boite(C, x - .055, .17, 2.05, x + .055, .30, 2.84, 'bois_f')
        for i, x in enumerate(DX): chambranle(C, x, .25, 1.2, 2.05, 'y', 'bois_f', .07); plate(C, f'n{i + 1 if O else i + 4}', (x, .305, 2.30), (-1, 0, 0), .15); longue(C, (x - 1.0, .315, 2.13), (x + .75, .315, 2.13), .02, .035, 'laiton', 3); boite(C, x - .86, .275, .02, x - .64, .315, 2.05, BO); cadre(C, (x - .66, .325, .25), (-1, 0, 0), .16, 1.6, 'bois_f', .02, .012); boite(C, x - .68, .315, .98, x - .655, .35, 1.16, 'laiton')
        for x in (xb - .05, xa + .05): chambranle(C, x, 0, 1.4, 2.05, 'x', 'bois_f', .09, .16)
        # panels of the corridor and of the compartments
        for x0, x1 in ((-13.0, -11.75), (-10.2, -9.75), (-8.10, -7.62)): [cadre(C, (x1, .30, z), (-1, 0, 0), x1 - x0, h, 'bois_f', .028, .016) for z, h in ((.20, .55), (.98, 1.35))]
        for x, s in ((-14.66, 1), (-12.34, -1), (-12.26, 1), (-9.94, -1), (-9.86, 1), (-7.54, -1)): [cadre(C, (x + s * .008, -1.74 if s > 0 else -1.0, z), (0, 1 if s > 0 else -1, 0), .74, h, 'bois_f', .028, .016) for z, h in ((1.10, 1.15),)]
        # ---------- windows ----------
        for j, x in enumerate(FX):
            for s in (-1, 1):
                ca = (j == 1 and s < 0) if O else (j == 2 and s < 0); vitre(x, s * 1.85, s, casse=ca, sd=int(abs(x) * 10) + s); y = s * 1.735; C.tuyau([(x - .92, y, 2.10), (x + .92, y, 2.10)], .013, 'laiton', 9, 'menu'); [rideau(C, x + k * .80, y, .80 if s < 0 else .98, 2.10, .30, VE, -s, .34) for k in (-1, 1)]; [boite(C, x + k * .80 - .10, y - .035, 1.36, x + k * .80 + .10, y + .035, 1.40, 'laiton_t') for k in (-1, 1)]; rideau(C, x, y + s * .03, 1.90, 2.12, 1.8, VE, -s, 0, 22) if False else 0
                if s > 0: boite(C, x - .74, 1.66, .915, x + .74, 1.80, .945, 'bois_f'); C.tuyau([(x - .95, 1.64, 1.05), (x + .95, 1.64, 1.05)], .016, 'laiton', 9, 'menu'); [boite(C, x + k * .93 - .012, 1.64, 1.035, x + k * .93 + .012, 1.80, 1.065, 'laiton') for k in (-1, 1)]; plate(C, 'pencher', (x, 1.768, .905 - .06), (-1, 0, 0), .34) if j != 1 else 0; [C.tuyau([(x - .55, 1.74, z), (x + .55, 1.74, z)], .022, 'email', 9, 'menu') for z in (.22, .32, .42, .52)]
        for x in (-6.65, -15.4):
            for s in (-1, 1): vitre(x, s * 1.85, s, .5, 1.15, .80, sd=7); [boite(C, x + k * .42 - .02, s * 1.79 - .02, .02, x + k * .42 + .02, s * 1.79 + .02, 2.15, 'bois_f') for k in (-1, 1)]; boite(C, x - .44, s * 1.79 - .02, 2.13, x + .44, s * 1.79 + .02, 2.18, 'bois_f'); boite(C, x + .26, s * 1.74 - .02, 1.0, x + .36, s * 1.74 + .02, 1.03, 'laiton'); [C.tuyau([(x + k * .52, s * 1.93, .5), (x + k * .52, s * 1.97, .55), (x + k * .52, s * 1.97, 1.75), (x + k * .52, s * 1.93, 1.8)], .016, 'laiton_t', 9, 'menu') for k in (-1, 1)]; [boite(C, x - .40, s * 1.90, z, x + .40, s * 2.16, z + .03, 'acier_noir') for z in (-.38, -.72)]
        # ---------- compartments ----------
        for i, xc in enumerate((-13.5, -11.1, -8.7)):
            corps(C, xc - .8, -1.8, 0, xc + .8, -1.15, .98)
            if O:                                               # a berth, made or not, the other one folded against the wall
                boite(C, xc - .82, -1.80, 0, xc + .82, -1.14, .50, 'bois', 'gros'); [cadre(C, (xc + k, -1.132, .10), (1, 0, 0), .70, .30, 'bois_f', .028, .014) for k in (-.76, .06)]; boite(C, xc - .82, -1.78, .50, xc + .82, -1.15, .68, 'drap', 'menu'); T = []
                f = lambda u, v: V(xc - .80 + u * 1.62, -1.80 + v * .72, .70 + .035 * float(fbm(u * 7 + i * 9, v * 5)) - (.20 * max(0, v - .86) / .14)); nu, nv = 12, 6; u0 = 3
                for a in range(u0, nu):
                    for b in range(nv): p = [f(a / nu, b / nv), f((a + 1) / nu, b / nv), f((a + 1) / nu, (b + 1) / nv), f(a / nu, (b + 1) / nv)]; T += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
                C.tri(T, ('couverture', 'velours_o', 'couverture')[i], None, 'menu'); C.bloc((xc - .56, -1.48, .75), (.42, .50, .15), 'drap', 0, 4, .10); cyl(C, (xc + .10 + i * .12, -1.78, .86), (xc + .10 + i * .12, 9, .86), [(.05, .01), (.13, 0), (.14, .05), (.14, .55), (.13, .60), (.05, .59)], 'drap', 14, 'menu'); [cyl(C, (xc + .10 + i * .12, y, .86), (xc + .10 + i * .12, 9, .86), [(.145, 0), (.145, .03)], 'cuir', 14, 'menu') for y in (-1.66, -1.36)]; malle(C, xc + .52, -1.50, .72, .46, .36, .15, ('cuir', 'cuir_n', 'cuir')[i], 4 * i)
                C.plaque((xc, -1.70, 2.28), (1, 0, 0), (0, .22, 1), rect(-.86, -.20, .86, .20), .07, 'velours_o', c='menu', dur=False); [boite(C, xc + k * .80 - .02, -1.80, 2.02, xc + k * .80 + .02, -1.58, 2.05, 'laiton') for k in (-1, 1)]; [C.cable((xc + k * .74, -1.62, 2.44), (xc + k * .74, -1.78, 2.05), 0, .010, 'cuir', 1) for k in (-1, 1)]
            else:                                               # a table laid for the morning
                T = []; nu, nv = 26, 3; per = [(xc - .80, -1.80), (xc - .80, -1.15), (xc + .80, -1.15), (xc + .80, -1.80)]; Lp = LineString(per); q = lambda u, j: (lambda p, e: V(p.x + (e * (-1 if p.x < xc - .79 else 1 if p.x > xc + .79 else 0)), p.y + (e if p.y > -1.151 else 0), (.79, .52, .26, .03)[j]))(Lp.interpolate(u / nu * Lp.length), (0, .012, .03, .045)[j] * (1 + 1.1 * sin(u * 2.4 + i)))
                for a in range(nu):
                    for j in range(nv): p = [q(a, j), q(a + 1, j), q(a + 1, j + 1), q(a, j + 1)]; T += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
                C.tri(T, 'drap', None, 'menu'); boite(C, xc - .80, -1.80, .76, xc + .80, -1.15, .795, 'drap', 'menu')
                C.tour(xc + .02, -1.62, .795, [(.075, 0), (.07, .02), (.02, .04), (.015, .16), (.03, .18)], 'laiton', 12, 'menu', False); C.tour(xc + .02, -1.62, .945, [(.105, 0), (.055, .13), (.0, .13)], 'abat_jour', 14, 'menu', False); C.lampe(xc + .02, -1.50, 1.26, (1, .58, .24), 4.5, .10)
                for k in (-1, 1): C.tour(xc + k * .46, -1.42, .797, [(0, .004), (.10, .006), (.125, .018), (.125, .022), (.0, .012)], 'porcelaine', 16, 'menu', False); C.tour(xc + k * .30, -1.28, .797, [(.032, 0), (.006, .01), (.006, .07), (.034, .10), (.036, .16)], 'verre', 9, 'menu', False) if (i + k) % 2 else C.tour(xc + k * .28, -1.28, .797, [(.0, 0), (.035, .004), (.042, .06), (.036, .062), (0, .02)], 'porcelaine', 10, 'menu', False); boite(C, xc + k * .46 - .16, -1.50, .797, xc + k * .46 - .145, -1.34, .803, 'laiton'); C.objet('d_chaise_b', xc + k * 1.0, -1.02, 0, 90 * k + (8 if i == 1 else -5) * k, .92, dur=False) if i != 1 or k < 0 else C.objet('d_chaise_b', xc + .55, -.62, .20, 30, .92, dur=False, penche=(86, 0))
                for k in (-1, 1): C.poutre((xc + k * .46 - .24 * k, -1.33, .806), (xc + k * .46 - .24 * k, -1.23, .806), .10, .018, 'drap', 'menu')
                C.tour(xc + .16, -1.30, .797, [(.0, 0), (.075, .0), (.10, .055), (.094, .056), (.07, .012), (0, .010)], 'jute', 14, 'menu', False); [C.bloc((xc + .16 + dx, -1.30 + dy, .835), (.085, .05, .045), 'couverture', d_, 6, .25) for dx, dy, d_ in ((-.03, .02, 20), (.03, -.015, 70), (.0, -.04, 130))]
                C.tour(xc - .16, -1.40, .797, [(.036, 0), (.038, .02), (.038, .17), (.014, .23), (.014, .28), (0, .28)], 'bouteille', 11, 'menu', False)
            # a luggage net of brass on the west wall of each compartment, a lamp in the vault
            xw = (-14.66, -12.26, -9.86)[i]; [C.tuyau([(xw, y, 1.98), (xw + .30, y, 2.02)], .012, 'laiton', 9, 'menu') for y in ((-1.62, -.98) if i else (-1.62, -.8, .02))]; y1 = .06 if i == 0 else -.94; C.tuyau([(xw + .30, -1.66, 2.02), (xw + .30, y1, 2.02)], .014, 'laiton', 9, 'menu'); [C.poutre((xw + .02, -1.66 + k * .09, 1.985), (xw + .30, -1.66 + k * .09, 2.015), .006, .006, 'drap', 'menu') for k in range(int((y1 + 1.66) / .09))]; malle(C, xw + .16, -1.32, 2.03, .56, .24, .19, ('cuir_n', 'cuir', 'cuir_n')[i], 90)
            globe(C, xc + (.35 if i == 1 else 0), -.55 if i != 1 else .02, 2.80, .10, 34); plate(C, ('vue1', 'carte', 'vue2')[i], ((-14.66, -12.34, -7.54)[i] + (.010 if i == 0 else -.010), -.42 if i == 0 else -1.42, 1.62 if i == 0 else 1.66), (0, 1 if i == 0 else -1, 0), .62 if i == 0 else .40, .03)
        # corridor, vestibules
        for x in (-12.4, -9.9, -7.95 + .0): globe(C, x, 1.05, 2.72, .095, 28)
        for x in (-15.4, -6.65): globe(C, x, 0, 2.84, .10, 26)
        plate(C, 'carte', (-12.38, .302, 1.62), (-1, 0, 0), .56, .03); plate(C, 'alarme', (-9.98, .302, 1.95), (-1, 0, 0), .22); boite(C, -10.06, .30, 1.72, -9.90, .335, 1.80, 'rouge_mat' if 'rouge_mat' in MAT else 'laiton'); C.tuyau([(-10.02, .345, 1.76), (-9.94, .345, 1.76)], .012, 'laiton', 8, 'menu'); plate(C, 'wc', (-14.752, -.95, 1.72), (0, -1, 0), .20); cadre(C, (-14.748, -.45, .06), (0, -1, 0), 1.0, 1.98, 'bois_f', .05, .02); boite(C, -14.80, -.58, .98, -14.74, -.46, 1.01, 'laiton'); plate(C, 'voiture' if O else 'resto', (-5.79, 0, 2.36), (0, 1, 0), .92) if O else 0
        for x in (-11.9, -9.45): C.tour(x, .36, 1.74, [(.02, 0), (.045, .02), (.05, .10)], 'laiton', 9, 'menu', False); C.tour(x, .36, 1.82, [(.075, 0), (.045, .13), (0, .13)], 'abat_jour', 12, 'menu', False)
        for x in (-12.3, -9.9): boite(C, x - .19, 1.70, .46, x + .19, 1.79, .84, 'bois_f'); boite(C, x - .16, 1.66, .50, x + .16, 1.71, .80, 'cuir')          # folding seats
        cyl(C, (-6.02, -1.35, .75), (-6.02, -1.35, 9), [(.0, 0), (.075, .01), (.075, .42), (.03, .48), (.03, .54), (0, .54)], 'rouge_mat', 12, 'menu') if 'rouge_mat' in MAT else 0
        for x_ in (xa, xb, -23.6, -17.2): [boite(C, x_ - .05, s * 1.905 - .035, .0, x_ + .05, s * 1.905 + .035, 2.95, 'acier') for s in (-1, 1)]          # iron at the corners
        # ---------- the steps on the end wall, the landing ----------
        C.escalier(-5.3, 2.55, 0, 3.2, 270, 1.0, giron=.137, plein=False, limon='acier', mat='tole', c='menu', ep=.035); C.sol(rect(-5.82, -1.0, -4.78, .10), 3.2, 'tole', .05, dos='acier_noir'); C.sol(rect(-5.85, 1.25, -4.78, 2.62), .0, 'tole', .05, dos='acier_noir'); [C.poutre((x, -.98, 3.12), (x, .08, 3.12), .06, .12, 'acier', 'menu') for x in (-5.76, -4.84)]; [C.poutre((-4.84, y, 3.10), (-5.8, y, 2.45), .05, .06, 'acier', 'menu') for y in (-.9,)]
        for x in (-4.80, -5.80): C.tuyau([(x, 2.62, .95), (x, .10, 4.12), (x, -.98, 4.15)] if x > -5 else [(x + .02, 2.62, .95), (x + .02, .30, 3.90)], .018, 'laiton_t', 9, 'menu'); [C.poutre((x, 2.55 - i * .685, .15 + i * .86), (x, 2.55 - i * .685, 1.02 + i * .86), .03, .03, 'acier', 'menu') for i in range(3 if x < -5 else 4)]
        C.tuyau([(-4.80, -.98, 3.2), (-4.80, -.98, 4.15)], .018, 'laiton_t', 9, 'menu'); C.tuyau([(-4.8, -.98, 3.68), (-4.8, .10, 3.66)], .014, 'laiton_t', 9, 'menu')
        # ---------- coupling, bellows ----------
        C.sol(rect(-5.86, -.72, -4.76, .72), 0, 'tole', .05, dos='acier_noir'); C.tuyau([(-5.75, .25, -.55), (-5.5, .28, -.72), (-5.1, .28, -.72), (-4.85, .25, -.55)], .035, 'cuir_n', 9, 'menu'); C.tuyau([(-5.75, -.30, -.52), (-5.5, -.33, -.75), (-5.1, -.33, -.75), (-4.85, -.30, -.52)], .035, 'cuir_n', 9, 'menu'); C.poutre((-5.8, 0, -.45), (-4.8, 0, -.45), .12, .14, 'rouille', 'menu')
        for k in (-1, 1): cyl(C, (-5.8, k * .87, -.42), (9, k * .87, -.42), [(.10, 0), (.10, .28), (.22, .29), (.22, .33), (0, .35)], 'acier_noir', 14, 'menu'); cyl(C, (-4.8, k * .87, -.42), (-9, k * .87, -.42), [(.10, 0), (.10, .28), (.22, .29), (.22, .33), (0, .35)], 'acier_noir', 14, 'menu'); C.garde((-5.80, k * .70, 0), (-4.80, k * .70, 0), .95, 'acier', .5) if k < 0 else 0
        T = []; N_ = 12; bo = [(-.70, .02), (-.70, 1.05), (-.70, 1.95), (-.55, 2.12), (0, 2.16), (.55, 2.12), (.70, 1.95), (.70, 1.05), (.70, .02)]
        for i in range(N_ * 2):
            e0, e1 = (.0 if i % 2 == 0 else .13), (.13 if i % 2 == 0 else .0); x0, x1 = -17.2 + i / (N_ * 2), -17.2 + (i + 1) / (N_ * 2); g = lambda p, e: V(0, p[0] + e * (-1 if p[0] < -.1 else 1 if p[0] > .1 else 0), p[1] + (e if p[1] > 1.96 else 0))
            for a, b in zip(bo, bo[1:]): p = [g(a, e0) + V(x0, 0, 0), g(b, e0) + V(x0, 0, 0), g(b, e1) + V(x1, 0, 0), g(a, e1) + V(x1, 0, 0)]; T += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
        C.tri(T, 'cuir_n', None, 'gros'); C.sol(rect(-17.28, -.70, -16.12, .70), 0, 'tole', .05, dos='acier_noir')
        for y in (-.72, .72): C.dur([[(-17.2, y, -.1), (-16.2, y, -.1), (-16.2, y, 2.6)], [(-17.2, y, -.1), (-16.2, y, 2.6), (-17.2, y, 2.6)]])
        corps(C, -17.25, -.92, 2.30, -16.15, .92, 2.58); C.sol(rect(-17.22, -.92, -16.18, .92), 2.58, 'toit', .05, dur=False); globe(C, -16.7, 0, 2.10, .06, 12)
        # ---------- the van ----------
        va, vb = -23.6, -17.2; PO = [rect(x - va - .98, .02, x - va + .98, 2.25) for x in (-21.4,)]; pt = [fenetre(x - va, .62, 1.72, .42) for x in (-18.3, -19.4)]; PV = 'planches_v' if O else 'lambris_n'
        C.mur((va, -1.85), (vb, -1.85), 2.95, .10, FL, ouv=PO + pt, dos=PV); C.mur((vb, 1.85), (va, 1.85), 2.95, .10, FL, ouv=[rect(vb + 21.4 - .98, .02, vb + 21.4 + .98, 2.25)], dos=PV)
        C.mur((vb - .05, -1.9), (vb - .05, 1.9), 3.1, .10, FL, haut=H, ouv=[porte(1.9, 1.4, 2.05)], dos=PV, tranche='bois_f'); C.mur((va + .05, 1.9), (va + .05, -1.9), 3.1, .10, FL, haut=H, dos=PV); chambranle(C, vb - .05, 0, 1.4, 2.05, 'x', 'bois_f', .09, .16)
        C.sol(rect(va, -1.8, vb, 1.8), 0, 'plancher_sec', .12, dos='acier_noir'); TR = rect(-19.72, .72, -17.86, 1.86)
        for a, b in ((va + .1, -19.72), (-17.86, vb - .1)): courbe(a, b, 'creme' if not O else 'planches_v')
        for y0, y1 in ((-1.8, .72),): K = [y0 + (y1 - y0) * i / 8 for i in range(9)]; C.tri([t for a, b in zip(K, K[1:]) for t in (((-19.72, a, zy(a)), (-19.72, b, zy(b)), (-17.86, b, zy(b))), ((-19.72, a, zy(a)), (-17.86, b, zy(b)), (-17.86, a, zy(a))))], 'creme' if not O else 'planches_v', None, 'gros')
        a, b = V(-19.72, .72, 2.72), V(-17.86, .72, 2.72); u = V(0, 0, .52); C.tri([[a, b, b + u], [a, b + u, a + u], [a, b + u, b], [a, a + u, b + u]], 'bois_f', None, 'menu')
        for x in (-23.0, -22.0, -20.4, -17.6) if True else (): nervure(x, 'bois_f', .07, 2.85, .05)
        for x in (-23.3, -20.25, -19.72 + .0, -17.5): [boite(C, x - .045, s * 1.80 - s * .05, .02, x + .045, s * 1.80, 2.58, 'bois_f') for s in (-1, 1)]
        for s in (-1, 1):                                       # sliding doors, a thread of light
            y = s * 1.93; C.plaque((-21.4 + (.03 if s < 0 else 0), y, 1.14), (1, 0, 0) if s < 0 else (-1, 0, 0), (0, 0, 1), rect(-.985 + (.05 if s < 0 else 0), -1.14, 1.04, 1.16), .05, FL, 'plancher_sec', 'acier', 'gros', False); C.dur([[(-22.45, y, 0), (-20.35, y, 0), (-20.35, y, 2.5)], [(-22.45, y, 0), (-20.35, y, 2.5), (-22.45, y, 2.5)]]); [C.poutre((-22.36, y - s * .045, z), (-20.42, y - s * .045, z), .03, .13, 'bois_f', 'menu') for z in (.35, 1.95)]; C.poutre((-22.30, y - s * .045, .42), (-20.50, y - s * .045, 1.88), .03, .12, 'bois_f', 'menu'); longue(C, (-23.4, y + s * .02, 2.36), (-20.3, y + s * .02, 2.36), .05, .08, 'acier_noir', 1.6); boite(C, -20.62, y - s * .09, 1.0, -20.54, y - s * .05, 1.22, 'laiton')
        for x in (-18.3, -19.4): C.plaque((x, -1.85, 1.93), (1, 0, 0), (0, 0, 1), rect(-.31, -.21, .31, .21), 0, 'verre', c='verre', dur=True); [C.poutre((x + k * .15, -1.80, 1.72), (x + k * .15, -1.80, 2.14), .016, .016, 'laiton_t', 'menu') for k in (-1, 0, 1)]
        C.escalier(-20.4, 1.3, 0, 3.2, 0, 1.0, giron=.137, plein=False, limon='acier', mat='tole', c='menu', ep=.035); C.tuyau([(-20.45, .78, .95), (-18.6, .78, 3.05)], .018, 'laiton_t', 9, 'menu'); [C.poutre((-20.3 + i * .69, .78, .12 + i * .87), (-20.3 + i * .69, .78, 1.0 + i * .84), .03, .03, 'acier', 'menu') for i in range(3)]
        # screen of the start: luggage racks in the west, pigeon-holes in the east
        x0, x1 = -19.35, -19.0; corps(C, x0, -.75, 0, x1, .75, 2.1)
        if O:
            for x in (x0 + .03, x1 - .03): [boite(C, x - .025, y - .025, 0, x + .025, y + .025, 2.12, 'bois_f') for y in (-.73, 0, .73)]
            for z in (.10, .62, 1.12, 1.62): boite(C, x0, -.75, z, x1, .75, z + .03, 'plancher_sec')
            for z, L__ in ((.13, ((-.40, .60, .34, 'cuir'), (.36, .62, .40, 'cuir_n'))), (.65, ((-.44, .56, .30, 'cuir_n'), (.14, .44, .38, 'cuir'), (.55, .30, .24, 'cuir_n'))), (1.15, ((-.34, .72, .34, 'cuir'), (.40, .58, .30, 'cuir_n'))), (1.65, ((-.42, .56, .28, 'cuir_n'), (.30, .74, .36, 'cuir')))): [malle(C, (x0 + x1) / 2 + .01, y, z, l, .32, h, m, 90 + R.uniform(-3, 3)) for y, l, h, m in L__]
            boite(C, (x0 + x1) / 2 - .006, -.74, .05, (x0 + x1) / 2 + .006, .74, 2.05, 'planches_v')
        else:
            boite(C, x0 + .16, -.75, .0, x0 + .19, .75, 2.1, 'plancher_sec'); [boite(C, x0, y - .010, .62, x1, y + .010, 2.1, 'plancher_sec') for y in np.linspace(-.74, .74, 7)]; [boite(C, x0, -.75, z - .010, x1, .75, z + .010, 'plancher_sec') for z in np.linspace(.62, 2.1, 7)]; boite(C, x0, -.75, 0, x1, .75, .60, 'lambris_n', 'gros')
            for i in range(6):
                for j in range(6):
                    for s in (-1, 1):
                        if R.random() < .62: h = R.uniform(.05, .17); y = -.74 + (i + .5) * .2467; z = .63 + j * .2467; xq = (x0 + .02) if s < 0 else (x1 - .02); l_ = R.uniform(.06, .105); C.poutre((xq, y - l_, z + h / 2), (xq, y + l_, z + h / 2), .11, h, ('kraft', 'papier', 'kraft', 'cuir', 'papier')[R.randrange(5)], 'menu'); C.poutre((xq, y - .006, z + h / 2), (xq, y + .006, z + h / 2), .114, h + .004, 'cuir_n', 'menu')
            plate(C, 'courrier', (x1 + .002, 0, 1.90), (0, 1, 0), .50) if False else 0
        # what lies in the van
        if O:
            malle(C, -23.1, -1.25, 0, .98, .60, .56, 'cuir', 88, True); malle(C, -23.12, -1.22, .57, .80, .50, .34, 'cuir_n', 95); malle(C, -23.15, 1.30, 0, .92, .62, .60, 'cuir_n', 92, True); malle(C, -23.1, .55, 0, .60, .46, .44, 'cuir', 84); sac(C, -22.55, 1.45, 0, 1.0); sac(C, -18.0, -1.42, 0, .92); malle(C, -17.62, 1.40, 0, .70, .42, .50, 'cuir', 90)
        else: [sac(C, x, y, z, t, d=d) for x, y, z, t, d in ((-23.15, -1.35, 0, 1.05, 0), (-22.6, -1.42, 0, .95, 40), (-23.1, -.72, 0, .95, 90), (-22.95, -1.15, .52, .9, 20), (-23.15, 1.40, 0, 1.05, 60), (-22.6, 1.45, 0, .9, 10), (-17.95, -1.42, 0, .95, 70), (-23.2, .80, 0, .85, 200))]; boite(C, -17.85, 1.02, .82, -17.3, 1.78, .87, 'plancher_sec'); [boite(C, x - .03, y - .03, 0, x + .03, y + .03, .82, 'bois_f') for x in (-17.8, -17.35) for y in (1.07, 1.73)]; [C.poutre((-17.6 + R.uniform(-.15, .15), 1.2 + i * .09, .885 + i * .006), (-17.6 + R.uniform(-.02, .15), 1.36 + i * .09, .885 + i * .006), .11, .012, 'papier', 'menu') for i in range(5)]
        corps(C, -23.5, -1.7, 0, -22.75, -.9, .95); corps(C, -23.5, 1.0, 0, -22.8, 1.75, .62)
        C.tour(-21.2, 0, 2.26, [(0, 0), (.055, .03), (.065, .12), (.03, .17)], 'lampe_ambre', 12, 'menu', False); C.tour(-21.2, 0, 2.40, [(.22, 0), (.07, .12), (.03, .16), (0, .17)], 'acier', 14, 'menu', False); C.poutre((-21.2, 0, 2.55), (-21.2, 0, 2.85), .015, .015, 'acier_noir', 'menu'); C.lampe(-21.2, 0, 2.15, (1, .62, .28), 60, .08); C.lampe(-18.3, -.6, 2.45, (1, .62, .28), 26, .07); globe(C, -18.3, -.6, 2.80, .08, 0)
        # ---------- roofs ----------
        def toiture(x0, x1, tr, pente_n=None):
            C.sol(rect(x0, -1.35, x1, 1.35).difference(tr), 3.2, 'toit', .05, dos='')
            n = max(2, round((x1 - x0) / 1.3))
            for s in (-1, 1):
                pr = [(1.35, 3.2), (1.66, 3.085), (1.98, 2.93)]
                for i in range(n):
                    a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
                    for (y0, z0), (y1, z1) in zip(pr, pr[1:]):
                        for a_, b_ in ([(a, b)] if s < 0 or pente_n is None else [(a, min(b, pente_n[0])), (max(a, pente_n[1]), b)]):
                            if b_ - a_ > .02: p = [V(a_, s * y0, z0), V(b_, s * y0, z0), V(b_, s * y1, z1), V(a_, s * y1, z1)]; t = [[p[0], p[2], p[1]], [p[0], p[3], p[2]]] if s > 0 else [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]; t = [[v[0], v[2], v[1]] for v in t] if np.cross(np.array(t[0][1]) - np.array(t[0][0]), np.array(t[0][2]) - np.array(t[0][0]))[2] < 0 else t; C.tri(t, 'toit', None, 'gros', True)
                longue(C, (x0, s * 1.985, 2.955), (x1, s * 1.985, 2.955), .05, .10, 'acier', 1.7)
            for i in range(1, n):
                x = x0 + (x1 - x0) * i / n
                if not tr.buffer(.1).contains(Point(x, 1.0)) and not tr.buffer(.1).contains(Point(x, -1.0)): C.poutre((x, -1.35, 3.212), (x, 1.35, 3.212), .05, .03, 'toit', 'menu')
                for s in (-1, 1):
                    if s < 0 or pente_n is None or not pente_n[0] - .1 < x < pente_n[1] + .1: C.poutre((x, s * 1.35, 3.212), (x, s * 1.96, 2.95), .05, .03, 'toit', 'menu')
        toiture(xa - .02, xb + .02, HA.buffer(.0)); toiture(va - .02, vb + .02, TR.intersection(rect(-30, -9, 0, 1.35)), (-19.72, -17.86)); C.sol(rect(-19.72, 1.86, -17.86, 1.99), 2.98, 'toit', .05)
        for a, b in ((xa + .1, -14.5), (-11.1, xb - .1), (va + .1, vb - .1)): [longue(C, (a, y, 3.255), (b, y, 3.255), .17, .03, 'plancher_sec', 2.) for y in (-.21, 0, .21)]
        # raised skylight, water tank with the chimney, double ventilator
        boite(C, -14.4, -.50, 3.18, -11.2, .50, 3.34, 'toit', 'gros'); corps(C, -14.4, -.5, 3.1, -11.2, .5, 3.95)
        for s in (-1, 1): qd(C, (-14.36, s * .47, 3.34), (-11.24, s * .47, 3.34), (-11.24, s * .47, 3.80), (-14.36, s * .47, 3.80), 'vitre_lum', c='menu') if s < 0 else qd(C, (-11.24, s * .47, 3.34), (-14.36, s * .47, 3.34), (-14.36, s * .47, 3.80), (-11.24, s * .47, 3.80), 'vitre_lum', c='menu'); [boite(C, -14.4 + i * .64 - .03, s * .50 - .03, 3.32, -14.4 + i * .64 + .03, s * .50 + .02, 3.84, 'acier') for i in range(6)]; longue(C, (-14.4, s * .49, 3.57), (-11.2, s * .49, 3.57), .025, .025, 'acier', 1.6)
        for x in (-14.4, -11.2): C.plaque((x, 0, 3.32), (0, 1, 0), (0, 0, 1), Polygon([(-.52, 0), (.52, 0), (.52, .50), (0, .66), (-.52, .50)]), .05, 'acier', c='menu', dur=False)
        for s in (-1, 1): C.plaque((-12.8, s * .30, 3.905), (1, 0, 0), (0, 1, -s * .27), rect(-1.70, -.325, 1.70, .325), .035, 'toit', dur=False)
        q = rect(-9.6, -.1, -8.4, 1.5).buffer(-.22).buffer(.22, 6); C.plaque((0, 0, 3.98), (1, 0, 0), (0, 1, 0), q, 1.56, 'toit', 'toit', 'acier', 'gros', False); [C.plaque((0, 0, z), (1, 0, 0), (0, 1, 0), q.buffer(.018), .06, 'acier_noir', c='menu', dur=False) for z in (3.35, 3.95, 4.62)]; C.tour(-9.0, .35, 4.74, [(.26, 0), (.26, .05), (.22, .08), (0, .10)], 'acier_noir', 16, 'menu', False); C.tour(-8.85, 1.05, 3.2, [(.13, 0), (.13, 1.86), (.20, 1.88), (.20, 1.94), (.05, 2.06), (0, 2.06)], 'fonte', 22, 'menu', False); corps(C, -9.6, -.1, 3.1, -8.4, 1.5, 5.1); C.gravats(-9.15, .75, .62, .13, 0, ('neige_m',), z=4.77, fond='neige_m', ovale=1.1, dur=False); C.tuyau([(-9.62, .3, 3.24), (-9.72, .3, 3.5), (-9.72, .3, 4.4), (-9.6, .3, 4.55)], .03, 'laiton_t', 9, 'menu')
        for y in (-1.10, -.30): C.tour(-15.6, y, 3.12, [(.30, 0), (.26, .10), (.26, 1.26), (.30, 1.30), (.40, 1.34), (.40, 1.42), (.34, 1.74), (.18, 1.95), (0, 1.98)], 'acier', 18, 'gros', False); [C.tour(-15.6, y, z, [(.26, 0), (.28, .01), (.28, .05), (.26, .06)], 'acier_noir', 18, 'menu', False) for z in (3.55, 4.05)]
        for y in (-1.10, -.30): C.tour(-15.6, y, 4.66, [(.41, -.14), (.42, -.10), (.37, .22), (.21, .45), (.0, .50)], 'neige', 18, 'menu', False); [C.poutre((-15.6 + cos(a) * .265, y + sin(a) * .265, 3.62), (-15.6 + cos(a) * .265, y + sin(a) * .265, 4.04), .05, .012, 'acier_noir', 'menu') for a in np.arange(0, 6.2, .52)]
        boite(C, -15.85, -1.02, 3.2, -15.35, -.38, 4.30, 'acier', 'gros'); corps(C, -16.0, -1.5, 3.1, -15.2, .1, 5.1)
        # the hatch and its lid
        for k in ((-10.95, -1.55, -10.88, -.45), (-9.92, -1.55, -9.85, -.45), (-10.95, -1.55, -9.85, -1.48), (-10.95, -.52, -9.85, -.45)): boite(C, k[0], k[1], 3.19, k[2], k[3], 3.30, 'acier')
        C.plaque((-10.4, -.36, 3.72), (1, 0, 0), (0, .28, 1), rect(-.54, -.50, .54, .50), .045, 'toit', 'bois_f', c='gros', dur=False); C.poutre((-10.8, -.48, 3.28), (-10.8, -.30, 3.9), .02, .02, 'laiton_t', 'menu')
        # the guard's look-out over the steps
        g0, g1 = -19.88, -17.86; za, zb = 3.0, 5.02; C.mur((g0, .66), (g1, .66), zb - za, .07, FL, bas=za, ouv=[fenetre(x - g0, .40, 1.02, .52) for x in (-19.45, -18.87, -18.29)], dos='planches_v'); C.mur((g1, 1.95), (g0, 1.95), zb - za, .07, FL, bas=za, ouv=[fenetre(g1 - x, .40, 1.02, .52) for x in (-19.45, -18.87, -18.29)], dos='planches_v'); C.mur((g0, 1.98), (g0, .62), zb - za, .07, FL, bas=za, ouv=[fenetre(x, .46, 1.02, .52) for x in (.36, 1.0)], dos='planches_v')
        for x in (-19.45, -18.87, -18.29):
            for y, s in ((.66, -1), (1.95, 1)): C.plaque((x, y, 4.28), (1, 0, 0), (0, 0, 1), rect(-.20, -.26, .20, .26), 0, 'verre', c='verre', dur=True); [boite(C, x + k * .215 - .018, y + s * .05 - .012, 4.0, x + k * .215 + .018, y + s * .05 + .012, 4.56, 'laiton_t') for k in (-1, 1)]
        for y in (1.62, .98): C.plaque((g0, y, 4.28), (0, 1, 0), (0, 0, 1), rect(-.23, -.26, .23, .26), 0, 'verre', c='verre', dur=True)
        cyl(C, (g0 - .10, 1.30, 5.02 - 1.35), (9, 1.30, 5.02 - 1.35), [(1.52, 0), (1.52, 2.24)], 'toit', 10, 'gros', False, -31, 31); cyl(C, (g0 - .10, 1.30, 5.02 - 1.35), (9, 1.30, 5.02 - 1.35), [(1.48, 2.24), (1.48, 0)], 'planches_v', 10, 'gros', False, -31, 31); C.plaque((g0, 1.30, 5.0), (0, -1, 0), (0, 0, 1), Polygon([(-.68, 0), (.68, 0), (.4, .12), (0, .17), (-.4, .12)]), .06, FL, c='menu', dur=False); C.poutre((g1, .60, 5.0), (g1, 2.0, 5.0), .06, .10, 'acier', 'menu'); corps(C, g0, .55, 5.02, g1, 2.05, 5.2)
        for y in (.66, 1.95): boite(C, g1 - .04, y - .05, 3.0, g1 + .04, y + .05, 5.0, 'acier')
        globe(C, -19.3, 1.3, 5.0, .06, 18)
        # what hangs under the floors
        for x in (-8.3, -13.8, -18.9, -22.1): bogie(C, x)
        for x0, x1 in ((xa, xb), (va, vb)): [C.poutre((x0, s * 1.5, -.22), (x1, s * 1.5, -.22), .10, .22, 'acier_noir', 'menu') for s in (-1, 1)]; [boite(C, (x0 + x1) / 2 - .7, s * 1.0, -.72, (x0 + x1) / 2 + .7, s * 1.55, -.24, 'acier_noir') for s in (-1, 1)]
        # gold lines and handrails outside, the glow of the windows on the snow
        for x0, x1 in ((xa, -15.70), (-15.10, -6.95), (-6.35, xb), (va, -22.45), (-20.35, vb)): [longue(C, (x0, s * 1.903, z), (x1, s * 1.903, z), .008, .022, 'laiton', 3.) for s in (-1, 1) for z in (.80, 2.12) if x1 - x0 > .3]
        for x in FX: [C.tri([[(x - .8, s * 2.6, -1.12), (x + .8, s * 2.6, -1.12), (x + .95, s * 5.0, -1.12)], [(x - .8, s * 2.6, -1.12), (x + .95, s * 5.0, -1.12), (x - .95, s * 5.0, -1.12)]] if s < 0 else [[(x - .8, s * 2.6, -1.12), (x + .95, s * 5.0, -1.12), (x + .8, s * 2.6, -1.12)], [(x - .8, s * 2.6, -1.12), (x - .95, s * 5.0, -1.12), (x + .95, s * 5.0, -1.12)]], 'lueur', None, 'verre') for s in (-1, 1)]

    matiere('rouge_mat', None, 1, (.46, .035, .025), .45); demi('ouest'); est(C, lambda: demi('est'))
    for s, k in ((-1, 'voiture'), (1, 'resto')): plate(C, k, (s * 10.4 - 1.35, -1.905, 2.42), (1, 0, 0), 1.7); plate(C, k, (s * 10.4 + 1.35, 1.905, 2.42), (-1, 0, 0), 1.7); plate(C, 'fourgon', (s * 18.9, -1.905, 2.42), (1, 0, 0), 1.2); plate(C, 'fourgon', (s * 18.9, 1.905, 2.42), (-1, 0, 0), 1.2)
    plate(C, 'courrier', (18.988, 0, 1.96), (0, -1, 0), .56); plate(C, 'fourgon', (17.13, 0, 2.34), (0, 1, 0), .70); plate(C, 'resto', (5.79, 0, 2.36), (0, -1, 0), .92); plate(C, 'pencher', (-15.4, -1.765, 2.30), (1, 0, 0), .5); plate(C, 'pencher', (15.4, -1.765, 2.30), (1, 0, 0), .5)

    # ---------- the flat wagon in the middle ----------
    C.sol(rect(-4.8, -1.55, 4.8, 1.55), 0, 'plancher', .10, dos='acier_noir'); [C.sol(rect(-4.75, *sorted((s * 1.58, s * 2.6)), 4.75), -.0, 'plancher', .07, dos='acier_noir') if False else C.sol(rect(-4.75, min(s * 1.58, s * 2.6), 4.75, max(s * 1.58, s * 2.6)), .0, 'plancher', .07, dos='acier_noir') for s in (-1, 1)]; [longue(C, (-4.8, s * 1.565, .008), (4.8, s * 1.565, .008), .05, .03, 'rouille', 2.) for s in (-1, 1)]; [longue(C, (-4.8, s * 2.60, -.02), (4.8, s * 2.60, -.02), .05, .11, 'acier_noir', 2.) for s in (-1, 1)]; [boite(C, x - .04, s * 1.58, .002, x + .04, s * 2.58, .022, 'rouille') for s in (-1, 1) for x in (-4.2, -2.1, 0, 2.1, 4.2)]
    for s in (-1, 1): C.poutre((-4.8, s * 1.3, -.24), (4.8, s * 1.3, -.24), .12, .26, 'rouille', 'menu'); boite(C, s * 4.72, -1.6, -.30, s * 4.80, 1.6, -.02, 'acier_noir'); bogie(C, s * 3.1)
    for s in (-1, 1):                                            # posts and their chains, fallen for one step on each side
        X_ = [-4.55, -3.85, -2.55, -1.3, 0, 1.3, 2.55, 3.85, 4.55]
        for x in X_: C.poutre((x, s * 2.55, 0), (x, s * 2.55, .92), .05, .05, 'acier', 'menu'); C.tour(x, s * 2.55, .92, [(.035, 0), (.035, .03), (0, .05)], 'acier', 8, 'menu', False)
        for a, b in zip(X_, X_[1:]):
            if a in (-3.85, 2.55): C.cable((a if a < 0 else b, s * 2.55, .86), (a + .35 if a < 0 else b - .35, s * 2.62, -.9), .05, .012, 'acier_noir', 6); continue
            [C.cable((a, s * 2.55, z), (b, s * 2.55, z), .07, .012, 'acier_noir', 5) for z in (.86, .45)]; C.dur([[(a, s * 2.55, 0), (b, s * 2.55, 0), (b, s * 2.55, .95)], [(a, s * 2.55, 0), (b, s * 2.55, .95), (a, s * 2.55, .95)]])
    C.dur([[(-4.86, -2.6, 0), (4.86, -2.6, 0), (4.86, 2.6, 0)], [(-4.86, -2.6, 0), (4.86, 2.6, 0), (-4.86, 2.6, 0)]])                 # one floor for the feet, no slit between the boards
    # west: a small covered car under a frozen tarpaulin; the cloth falls in folds, ropes hold it
    def bache(x0, x1, y1, hz, mat, n=78, k=11):
        q = rect(x0, -y1, x1, y1).buffer(-.16).buffer(.16, 5); q = shapely.geometry.polygon.orient(q, 1.); L = q.exterior.length; P = [q.exterior.interpolate(i / n * L) for i in range(n + 1)]; c = q.centroid; T, G = [], []
        for j in range(k + 1):
            row = []
            for i, p in enumerate(P):
                a = math.atan2(p.y - c.y, p.x - c.x); H = hz(p.x)
                pl = .5 * sin(i * 1.55) + .32 * sin(i * 2.7 + 1.3) + .18 * sin(i * 4.1); cr_ = float(fbm(i * .33, j * .55 + 3)) - .5; creux = -.045 * abs(sin((p.x + 3.75) * 2.1)) if abs(p.y) > y1 - .2 else 0
                if j <= 5: t = j / 5; e = .075 * pl * (1.15 - .55 * t) + .16 * (1 - t) ** 2.6 + .05 * cr_ + creux * sin(t * pi) - .10 * t ** 3; zb = .25 + .05 * sin(i * .8 + 1) + .05 * pl; row.append(V(p.x + cos(a) * e, p.y + sin(a) * e, zb + (H - .20 - zb) * t))
                else:
                    t = (j - 5) / (k - 5); m = (1 - t) * .93; x = c.x + (p.x - c.x) * m; y = c.y + (p.y - c.y) * m; w = .20 * sin(min(1, t * 2.4) * pi / 2); row.append(V(x, y, hz(x) - .20 + w + .05 * (float(fbm(x * 2.2, y * 2.2)) - .5) + .025 * pl * (1 - t) ** 2 - .03 * abs(sin((x + 3.75) * 2.1))))
            G.append(row)
        for a, b in zip(G, G[1:]):
            for i in range(n): T += [[a[i], a[i + 1], b[i + 1]], [a[i], b[i + 1], b[i]]]
        C.tri(T, mat, None, 'gros')
        for i in range(2, n, 5):                                # brass eyelets, ropes to the rings of the floor
            q0, q1 = G[0][i], G[1][i]; d = V(q0.x - c.x, (q0.y - c.y) * 2.2, 0).normalized(); o_ = q0.lerp(q1, .18) + d * .012; cyl(C, o_, o_ + d, [(.016, 0), (.032, 0), (.032, .008), (.016, .008)], 'laiton', 9, 'menu'); e_ = V(o_.x + d.x * .10, o_.y + d.y * .10, .01); C.cable(o_, e_, .0, .008, 'jute', 2); boite(C, e_.x - .03, e_.y - .03, 0, e_.x + .03, e_.y + .03, .025, 'rouille')
        boite(C, x0 + .22, -.60, .22, x1 - .20, .60, .62, 'acier_noir'); [cyl(C, (x_, -.62, .29), (x_, 9, .29), [(.04, 0), (.04, 1.24)], 'acier_noir', 8, 'menu') for x_ in (-3.52, -1.86)]
    r_ = C.repere(); hc = lambda x: 1.99 + .07 * cos((x + 3.15) * 1.9) - .26 * float(lisse(-3.72, -4.12, x)) - .72 * float(lisse(-2.72, -2.14, x)) - .16 * float(lisse(-1.6, -1.28, x)); bache(-4.1, -1.3, .93, hc, 'bache')
    for x in (-3.60, -3.0, -1.75):
        z = hc(x); pt = [(1.08, .03), (1.03, z - .45), (.955, z - .235), (.86, z - .155), (.72, z - .065), (.5, z + .02), (.22, z + .02)]; pt = [(-y, h) for y, h in pt] + [(y, h) for y, h in pt[::-1]]
        for (y0, h0), (y1, h1) in zip(pt, pt[1:]): C.poutre((x, y0, h0), (x, y1, h1), .040, .012, 'cuir_n', 'menu')
        [boite(C, x - .05, s * 1.08 - .04, 0, x + .05, s * 1.08 + .04, .08, 'rouille') for s in (-1, 1)]
    for k in (-1, 1): [(cyl(C, (x_, k * .72, .29), (x_, k * 9, .29), [(.20, 0), (.27, 0), (.30, .03), (.30, .14), (.27, .17), (.20, .17)], 'pneu', 20, 'menu'), cyl(C, (x_, k * .72, .29), (x_, k * 9, .29), [(.20, .15), (.17, .12), (.07, .12), (.06, .16), (0, .17)], 'creme', 16, 'menu')) for x_ in (-3.52, -1.86)]
    decale(C, r_, .25); r_ = C.repere()
    # east: crates under a net, the same volume
    CQ = [(2.86, -.48, 0, .86, .90, .74), (2.90, .46, 0, .90, .88, .74), (3.70, -.50, 0, .74, .86, .96), (3.70, .44, 0, .74, .92, .72), (1.86, -.44, 0, .98, .94, .66), (1.84, .50, 0, 1.00, .82, .80), (2.90, -.44, .75, .90, .92, .66), (2.86, .48, .75, .84, .86, .60), (3.72, -.46, .97, .70, .90, .50), (3.70, .46, .73, .72, .90, .66), (1.90, -.42, .67, .90, .84, .58), (1.80, .46, .81, .80, .78, .44), (3.10, -.40, 1.42, 1.10, .84, .56), (3.30, .46, 1.40, .92, .80, .60)]
    def caisse_(x, y, z, l, p, h, m):
        a = R.uniform(-2.5, 2.5); q = Matrix.Rotation(rad(a), 3, 'Z'); o = V(x, y, z); f = lambda u, v, w: o + q @ V(u, v, w); C.poutre(f(-l / 2 + .02, 0, h / 2), f(l / 2 - .02, 0, h / 2), p - .04, h - .02, m, 'menu')
        for s in (-1, 1):
            for w in (.05, h - .05): C.poutre(f(-l / 2, s * p / 2, w), f(l / 2, s * p / 2, w), .03, .09, 'bois_c', 'menu'); C.poutre(f(s * l / 2, -p / 2, w), f(s * l / 2, p / 2, w), .03, .09, 'bois_c', 'menu')
            for e in (-1, 1): C.poutre(f(s * (l / 2 - .03), e * p / 2, 0), f(s * (l / 2 - .03), e * p / 2, h), .09, .035, 'bois_c', 'menu')
    matiere('bois_c', 'weathered_planks', 1.3, (2.5, 1.9, 1.35), .95); matiere('bois_d', None, 1.2, (1.35, 1.05, .74), .95, jeu=DE + 'brown_planks_03_d.webp', relief_jeu=DE + 'brown_planks_03_n.webp')
    for i, c in enumerate(CQ): caisse_(*c, 'bois_d' if i % 3 else 'bois_c')
    for i in range(8): y = -.98 + i * .28; C.cable((2.40, y, 2.03), (4.12, y, 2.03), -.03, .008, 'jute', 2)
    for x in np.arange(1.32, 4.14, .28): z = 2.03 if x > 2.38 else 1.29; [C.cable((x, s * 1.0, z - .02), (x + R.uniform(-.05, .05), s * 1.02, .05), 0, .008, 'jute', 1) for s in (-1, 1)]; C.cable((x, -1.0, z), (x, 1.0, z), -.03, .008, 'jute', 2)
    for z in np.arange(.25, 2.0, .28): [C.cable((1.32 if z < 1.28 else 2.40, s * 1.01, z), (4.12, s * 1.01, z), .02, .008, 'jute', 2) for s in (-1, 1)]
    decale(C, r_, -.25); [corps(C, min(s * a, s * b), -.97, 0, max(s * a, s * b), .97, h) for s in (-1, 1) for a, b, h in ((3.87, 2.15, 2.05), (2.17, 1.05, 1.30))]
    # low covers on the axis: a cable drum on its side, crates
    for y in (1.82, 2.44): cyl(C, (0, y, .50), (0, 9, .50), [(.06, 0), (.50, 0), (.50, .05), (.06, .05), (.06, 0)], 'bois_c', 22, 'menu')
    cyl(C, (0, 1.86, .50), (0, 9, .50), [(.36, 0), (.38, .05), (.36, .10), (.38, .15), (.36, .20), (.38, .25), (.36, .30), (.38, .35), (.36, .40), (.38, .45), (.36, .50), (.38, .55), (.36, .60)], 'cuir_n', 18, 'menu'); [boite(C, x - .05, 1.78, 0, x + .05, 2.52, .09, 'bois_c') for x in (-.34, .34)]; corps(C, -.50, 1.80, 0, .50, 2.52, 1.0)
    caisse_(-.30, -2.14, 0, .62, .70, .56, 'bois_d'); caisse_(.36, -2.12, 0, .60, .74, .56, 'bois_c'); caisse_(.02, -2.13, .57, 1.00, .66, .42, 'bois_d'); corps(C, -.62, -2.50, 0, .68, -1.76, 1.0)
    # the storm lamp on the load, snow in the corners
    for x, z in ((-1.37, 1.36), (1.37, 1.33)): C.tour(x, 0, z, [(.075, 0), (.08, .03), (.05, .05), (.055, .07)], 'fonte', 12, 'menu', False); C.tour(x, 0, z + .07, [(.05, 0), (.065, .08), (.045, .17)], 'lampe_ambre', 12, 'menu', False); C.tour(x, 0, z + .24, [(.06, 0), (.06, .03), (.03, .07), (0, .08)], 'fonte', 12, 'menu', False); C.lampe(x, 0, z + .36, (1, .62, .28), 26, .07)
    for _ in range(26): C.litiere(R.uniform(-4, 4), R.uniform(-2.3, 2.3), .01, .4, 'feuilles') if False else 0

    # ---------- what runs past: one band of 72 m at y = +300, its two ends alike ----------
    matiere('def_neige', None, 7., (4.2, 4.8, 6.0), 1., **NE); matiere('def_roche', 'rock_pitted_mossy', 4., (.24, .29, .38), .95); matiere('def_ballast', None, 1.6, (.26, .28, .32), 1., jeu='gravel_floor_02_d.webp', relief_jeu='gravel_floor_02_n.webp'); matiere('def_bois', None, 1.4, (.20, .19, .20), .95, jeu=DE + 'dark_wooden_planks_d.webp', relief_jeu=DE + 'dark_wooden_planks_n.webp'); matiere('def_rail', None, 1, (.52, .56, .62), .28, 1); matiere('def_fil', None, 1, (.03, .03, .035), .8)
    L, YB = 72., 300.
    def sol_b(x, y):
        a = 2 * pi * x / L; n = lambda e, o_: fbm(e * L / (2 * pi) * np.cos(a) + o_, e * L / (2 * pi) * np.sin(a) + o_, y * e, 4) - .5; d = np.abs(y); north = y > 0
        h = -1.32 - .55 * lisse(2.4, 4.2, d) + np.where(north, 6.4 * lisse(5.0, 15., d) + 5. * lisse(15., 45., d) + n(.10, 3.) * 4.6 * lisse(5., 11., d), -8.5 * lisse(6., 40., d) + n(.08, 9.) * 3.2 * lisse(6., 14., d)); return h + n(.5, 5.) * .35 * lisse(2.6, 5., d)
    Y_ = [-45, -36, -28, -21, -15, -11, -8, -6, -4.6, -3.5, -2.6, -2.1, 2.1, 2.6, 3.5, 4.6, 5.8, 7.2, 8.8, 10.6, 12.8, 16, 20, 26, 34, 45]; X_ = np.linspace(-L / 2, L / 2, 33)
    for m in ('def_neige', 'def_roche'):
        T = []
        for i in range(32):
            for y0, y1 in zip(Y_, Y_[1:]):
                if y0 == -2.1: continue
                p = [(x, y, float(sol_b(np.float32(x), np.float32(y)))) for x, y in ((X_[i], y0), (X_[i + 1], y0), (X_[i + 1], y1), (X_[i], y1))]; st = abs((p[2][2] + p[3][2] - p[0][2] - p[1][2]) / 2 / (y1 - y0)); ro = False
                if ro == (m == 'def_roche'): p = [(a, b + YB, c) for a, b, c in p]; T += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
        C.tri(T, m, None, 'menu')
    for i in range(16): x0, x1 = -36 + i * 4.5, -31.5 + i * 4.5; qd(C, (x0, YB - 2.1, -1.30), (x1, YB - 2.1, -1.30), (x1, YB + 2.1, -1.30), (x0, YB + 2.1, -1.30), 'def_ballast', c='menu')
    for i in range(120): x = -36 + .3 + i * .6; boite(C, x - .12, YB - 1.3, -1.32, x + .12, YB + 1.3, -1.245, 'def_bois')
    for s in (-1, 1): longue(C, (-36, YB + s * .75, -1.19), (36, YB + s * .75, -1.19), .07, .12, 'def_rail', 8.)
    def pose(nom, x, y, z, d, t, pre='def_', nn=None):
        parts = loin(nom); M = np.array(Matrix.Rotation(rad(d), 3, 'Z')) * t
        for m, P, U in parts:
            if pre + m not in MAT: MAT[pre + m] = dict(MAT[m]); q = MAT[pre + m]; q['teinte'] = [v * k for v, k in zip(q['teinte'], (.55, .66, .82))]
            C.tri(P @ M.T + np.array([x, y, z]), pre + m, U, 'feuil' if MAT[m].get('feuille') else 'menu')
    for i in range(30):
        x = -34 + i * 68 / 29 + R.uniform(-1, 1); n_ = i % 3 != 0; y = R.uniform(9.5, 30) if n_ else -R.uniform(13, 34); pose(R.choice(('sapin_n1', 'sapin_n2', 'sapin_n3')), x, YB + y, float(sol_b(np.float32(x), np.float32(y))) - .5, R.uniform(0, 360), R.uniform(.55, .95))
    ROC = [(-31, 7.6, 1.0, 1), (-28.4, 9.4, .8, 3), (-24, 8.2, .55, 2), (-14.6, 7.7, 1.15, 1), (-12, 9.6, .62, 3), (-4.6, 8.4, .5, 2), (-1.5, 7.4, .8, 1), (6.4, 8.6, .72, 3), (9.3, 7.5, 1.1, 1), (13.5, 10.2, .6, 2), (22.6, 7.9, .9, 1), (25.5, 9.6, .66, 3), (31.6, 7.4, .8, 1), (-20, -7.6, .7, 1), (3, -8.4, .9, 1), (27, -7.8, .6, 1), (-33, -9.6, .55, 2)]
    for x, y, t, k in ROC: pose(f'rocher_{k}', x, YB + y, float(sol_b(np.float32(x), np.float32(y))) - (.35, .7, .7)[k - 1] * t, R.uniform(0, 360), t)
    for i in range(22): x = -35 + i * 3.25 + R.uniform(-1, 1); y = R.uniform(5.6, 9.2) if i % 5 < 3 else -R.uniform(5.8, 11); t = R.uniform(.13, .30); pose(R.choice(('sapin_n1', 'sapin_n3')), x, YB + y, float(sol_b(np.float32(x), np.float32(y))) - .1, R.uniform(0, 360), t)
    for x in (-18, 18):
        z = float(sol_b(np.float32(x), np.float32(5.0))); C.poutre((x, YB + 5.0, z - .4), (x, YB + 5.0, z + 6.9), .20, .20, 'def_bois', 'menu'); [C.poutre((x, YB + 5.0 - .7, z + h), (x, YB + 5.0 + .7, z + h), .08, .09, 'def_bois', 'menu') for h in (6.1, 6.6)]
    z = float(sol_b(np.float32(-18), np.float32(5.0))); z2 = float(sol_b(np.float32(18), np.float32(5.0)))
    for dy, h in ((-.6, 6.72), (.6, 6.72), (-.6, 6.22), (.6, 6.22), (0, 6.72)):
        C.cable((-18, YB + 5 + dy, z + h), (18, YB + 5 + dy, z2 + h), .8, .010, 'def_fil', 8); f = lambda t: z2 + (z - z2) * t + h - 3.2 * t * (1 - t)
        for a, b, x0 in ((0, .25, 18.), (.25, .5, 27.), (.5, .75, -36.), (.75, 1., -27.)): C.poutre((x0, YB + 5 + dy, f(a)), (x0 + 9, YB + 5 + dy, f(b)), .020, .020, 'def_fil', 'menu')
    for i in range(9): x = -22 + i * 1.6; z = float(sol_b(np.float32(x), np.float32(-4.4))); C.poutre((x, YB - 4.4, z - .2), (x, YB - 4.4, z + 1.1), .09, .05, 'def_bois', 'menu'); [C.poutre((x, YB - 4.4, z + h), (x + 1.6, YB - 4.4, z + h + R.uniform(-.05, .05)), .03, .10, 'def_bois', 'menu') for h in (.45, .85)] if i < 8 else 0
    # ---------- the tunnel, 84 m at y = +600 ----------
    matiere('tun_pierre', 'castle_brick_07', 3.2, (1.25, 1.15, 1.10), .95, relief=1.3); matiere('tun_taille', 'old_stone_wall_02', 3.0, (.80, .84, .92), .95, relief=1.3); matiere('tun_bord', 'old_stone_wall_02', 1.4, (1.15, 1.16, 1.2), .95, relief=1.0); matiere('tun_neige', None, 7., (4.2, 4.8, 6.0), 1., **NE); matiere('tun_roche', 'rock_pitted_mossy', 5.5, (.36, .42, .54), .95, relief=1.5); matiere('tun_lampe', None, 1, emission=(5., 3.0, 1.3)); matiere('tun_noir', None, 1, (.015, .016, .02), 1.)
    YT = 600.; co = [(-4.3, -1.6), (-4.3, 1.0)] + [(-4.3 * cos(t), 1.0 + 5.4 * sin(t)) for t in np.linspace(.12, pi - .12, 14)] + [(4.3, 1.0), (4.3, -1.6)]; T = []
    for i in range(24):
        x0, x1 = -42 + i * 3.5, -38.5 + i * 3.5
        for (y0, z0), (y1, z1) in zip(co, co[1:]): p = [V(x0, YT + y0, z0), V(x1, YT + y0, z0), V(x1, YT + y1, z1), V(x0, YT + y1, z1)]; T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]
    T = np.array(T); c_ = T.mean(1); nn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); w = ((np.array([0, YT, 1.5]) - c_) * nn)[:, 1:].sum(1) < 0; T[w] = T[w][:, ::-1]; C.tri(T, 'tun_pierre', None, 'menu')
    for i in range(6): x = -35 + i * 14; s = 1; boite(C, x - .10, YT + 3.55, 3.2, x + .10, YT + 3.80, 3.45, 'tun_lampe'); C.lampe(x, YT + 3.2, 3.1, (1, .72, .42), 170, .12)
    ce = Polygon(co)
    for s in (-1, 1):                                            # the mouth: cut stone, its ring, its corner posts, a ledge under the snow
        q = Polygon([(-8.1, -4.5), (8.1, -4.5), (8.1, 7.8), (7.2, 8.7), (-7.2, 8.7), (-8.1, 7.8)]).difference(ce); C.plaque((s * 42.2, YT, 0), (0, s, 0), (0, 0, 1), q, .9, 'tun_taille', c='menu', dur=False)
        ring = ce.buffer(.95).difference(ce.buffer(.02)).intersection(rect(-9, -1.5, 9, 9))
        for k in range(23): a = pi * (k + .5) / 23; w_ = Polygon([(0, .6), *[(12 * cos(a + e), .6 + 12 * sin(a + e)) for e in (-.064, .064)]]); C.plaque((s * 42.78, YT, 0), (0, s, 0), (0, 0, 1), ring.intersection(w_), .30 + .10 * (k % 2), 'tun_bord', c='menu', dur=False)
        for e in (-1, 1):
            C.plaque((s * 42.7, YT, 0), (0, s, 0), (0, 0, 1), rect(min(e * 6.6, e * 8.3), -4.5, max(e * 6.6, e * 8.3), 8.0), .75, 'tun_taille', c='menu', dur=False)
            for k in range(8): C.plaque((s * 42.82, YT, 0), (0, s, 0), (0, 0, 1), rect(min(e * (6.45 + .25 * (k % 2)), e * 8.38), -1.4 + k * 1.15, max(e * (6.45 + .25 * (k % 2)), e * 8.38), -.32 + k * 1.15), .75, 'tun_bord', c='menu', dur=False)
        boite(C, s * 41.6, YT - 8.5, 7.75, s * 43.45, YT + 8.5, 8.10, 'tun_bord'); boite(C, s * 41.6, YT - 8.4, 8.4, s * 43.0, YT + 8.4, 8.95, 'tun_neige'); boite(C, s * 41.8, YT - 8.45, 8.10, s * 43.35, YT + 8.45, 8.28, 'tun_neige')
    base = lambda y: -1.6 + np.where(y > 0, 6.4 * lisse(5., 15., y) + 5. * lisse(15., 45., y), -8.5 * lisse(6., 40., -y)); fm = lambda x, y: base(y) - 1.6 + (13.0 * lisse(36., 5., np.abs(y)) + (fbm(x * .11 + 40, y * .13, 0, 4) - .42) * 9. * lisse(36., 14., np.abs(y)) * lisse(3., 9., np.abs(y))) * (.80 + .20 * lisse(43., 30., np.abs(x)))
    hm_ = lambda x, y: float(max(fm(np.float32(x), np.float32(y)), 8.95 if abs(y) < 7.9 else -99)); gx, gy = np.linspace(-42, 42, 21), [-36, -31, -26, -21.5, -17.5, -14, -11, -7.8, -4, 0, 4, 7.8, 11, 14, 17.5, 21.5, 26, 31, 36]; TR_ = {'tun_neige': [], 'tun_roche': []}
    for a, b in zip(gx, gx[1:]):
        for y0, y1 in zip(gy, gy[1:]):
            p = [(a, YT + y0, hm_(a, y0)), (b, YT + y0, hm_(b, y0)), (b, YT + y1, hm_(b, y1)), (a, YT + y1, hm_(a, y1))]
            for t in ((p[0], p[1], p[2]), (p[0], p[2], p[3])): n_ = np.cross(np.array(t[1]) - np.array(t[0]), np.array(t[2]) - np.array(t[0])); n_ /= np.linalg.norm(n_); TR_['tun_neige' if n_[2] > .74 else 'tun_roche'].append(t)
    for s in (-1, 1):                                            # the rock face beside the portal, down to the ground
        for y0, y1 in zip(gy, gy[1:]):
            if abs(y0 + y1) / 2 < 7.6: continue
            g = lambda y, k: (s * (42 + k * (3.6 + .10 * abs(y)) + ((float(fbm(y * .35 + s * 4, k * 3.1, 0, 3)) - .5) * 5.5 if 0 < k < 1 else 0)), YT + y, hm_(42 * s, y) * (1 - k) + (float(base(np.float32(y))) - 2.2) * k)
            for k0, k1 in ((0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1)):
                p = [g(y0, k0), g(y1, k0), g(y1, k1), g(y0, k1)]
                for t in ((p[0], p[1], p[2]), (p[0], p[2], p[3])): t = t if s < 0 else (t[0], t[2], t[1]); n_ = np.cross(np.array(t[1]) - np.array(t[0]), np.array(t[2]) - np.array(t[0])); n_ /= np.linalg.norm(n_); TR_['tun_neige' if abs(n_[2]) > .66 else 'tun_roche'].append(t)
    for m, T in TR_.items(): C.tri(T, m, None, 'menu')
    # ---------- far away, still: a ring of peaks ----------
    matiere('cimes', None, 1., (1.05, 1.06, 1.12), 1., jeu=panorama()); K, NR = 180, 6; T, U = [], []
    def cr(i, j):
        a = 2 * pi * i / K; ca, sa = cos(a), sin(a); e = 15.5 - 10. * max(0, -sa) ** .55; n = .62 * float(fbm(ca * 3.4 + 8, sa * 3.4 + 8, 0, 4)) + .38 * (1 - abs(2 * float(fbm(ca * 11 + 2, sa * 11 + 2, 0, 3)) - 1)); r = 1 / math.sqrt((ca / 215.) ** 2 + (sa / 122.) ** 2); H = r * math.tan(rad(e * (.10 + 1.50 * n))); t = j / (NR - 1); q = r * (.70 + .30 * t); ri = 1 - abs(2 * float(fbm(ca * 9 + 3, sa * 9 + 3, t * 1.6, 3)) - 1); k = q + (ri - .6) * 13 * sin(t * pi); return (ca * k, sa * k, -34 + (H + 34) * (.62 * t + .38 * t ** 2.2))
    G_ = [[cr(i % K, j) for j in range(NR)] for i in range(K + 1)]
    for i in range(K):
        for j in range(NR - 1):
            p = [G_[i][j], G_[i][j + 1], G_[i + 1][j + 1], G_[i + 1][j]]; u = [(i / K, j / (NR - 1) * .985 + .004), (i / K, (j + 1) / (NR - 1) * .985 + .004), ((i + 1) / K, (j + 1) / (NR - 1) * .985 + .004), ((i + 1) / K, j / (NR - 1) * .985 + .004)]
            for q in (((0, 1, 2), (0, 2, 3)) if (i + j) % 2 else ((0, 1, 3), (1, 2, 3))): T.append([p[k] for k in q]); U.append([u[k] for k in q])
    T, U = np.array(T), np.array(U); n_ = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); w = (n_[:, :2] * T.mean(1)[:, :2]).sum(1) > 0; T[w], U[w] = T[w][:, ::-1], U[w][:, ::-1]; C.tri(T, 'cimes', U, 'menu')

    # ---------- light, air, places ----------
    C.soleil((.22, -.96, .17), (1, .57, .38), 5.0); C.ciel((.26, .36, .60), (.72, .62, .66), 1.5)
    def mq(P, N, clair):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; n = fbm(x * .9, y * .9, z * .3, 5); plat = (np.abs(x) < 4.95) & (z > -.3) & (z < .06); haut = z > 2.88; b = (np.abs(x) < 4.3) & (z > .8) & (np.abs(y) < 1.1)
        return np.clip(lisse(.55, .8, N[..., 2]) * (haut * lisse(.40, .56, n + .10 * lisse(.35, 1.2, np.abs(y))) + plat * lisse(.52, .66, n + .22 * lisse(1.9, 2.55, np.abs(y)) + .16 * lisse(3.9, 4.8, np.abs(x)) - .06) + b * lisse(.40, .55, n)), 0, 1)
    for s in (-1, 1): [C.lampe(s * x, y, z, (1, .78, .55), w, .32) for x, y, z, w in ((-13.5, 1.05, 1.55, 11), (-11.1, 1.05, 1.55, 11), (-8.7, 1.05, 1.55, 11), (-13.5, -.45, 1.5, 11), (-11.1, -.45, 1.5, 11), (-8.7, -.45, 1.5, 11), (-6.7, .5, 1.5, 9), (-15.4, .5, 1.5, 9), (-20.4, -.9, 1.5, 12), (-18.2, -1.1, 1.5, 8), (-22.6, .4, 1.5, 9))]
    C.masque(mq); C.lampes = [(q[0], q[1], q[2], (1., .74, .46), q[4] * 5.5, *q[5:]) for q in C.lampes]
    C.air(image='aube', lum=1.5, brume=[.27, .33, .47], chaud=[.78, .43, .33], dens=.0062, base=0, fonte=.02, rase=1, haut=[-.02, .34, .95], sous=[.20, .24, .32], teinte=[.76, .82, 1.10], mouille=0, flaques=0, rais=1.2, plancher=[.085, .092, .12], film=dict(expo=1.42, sat=1.08, ct=.22, froid=[-.008, .0, .020], chaud=[1.08, 1, .87]))
    C.infos['vide'] = -0.8; C.infos['meteo'] = 'neige'; C.infos['vent'] = [-22, 0]
    C.limites([(-24.5, -6), (24.5, -6), (24.5, 6), (-24.5, 6)], 14., -8.); C.departs([-22.0, -.2, 0, 0], [22.0, -.2, 0, 180], [0, 0, 0])
    C.camera('couloir', (-14.3, 1.35, 1.6), (-6, .75, 1.35)); C.camera('plateau', (-4.4, -2.2, 1.7), (3.4, .9, 1.35)); C.camera('toits', (-11.0, -1.55, 5.0), (3, 1.4, 2.6)); C.camera('cabine', (-9.4, -.2, 1.62), (-13.6, -1.5, 1.1)); C.camera('resto', (12.6, -.3, 1.62), (8.4, -1.5, 1.0)); C.camera('fourgon', (-22.9, .3, 1.65), (-17.4, -.7, 1.4)); C.camera('courrier', (22.9, -.2, 1.65), (17.4, .8, 1.5)); C.camera('restocouloir', (15.8, 1.3, 1.6), (6, .8, 1.35)); C.camera('monte', (-3.0, 2.2, 1.65), (-5.8, .2, 2.4)); C.camera('guerite', (-13.5, -1.5, 4.8), (-20, 1.3, 3.9))
