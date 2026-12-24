# La Rotonde, Dépôt de Valmont, 20 h 50, un soir d'août. x east, y north. A black engine asleep on its turntable.
LIEU = 'Dépôt de Valmont · 20 h 50, un soir d’août'
from PIL import ImageDraw, ImageFont, ImageFilter
cos, sin = math.cos, math.sin
GR, VI, DE = 'plus_grenade_', 'plus_ville_', 'plus_dedans_'

# ---------- Own drawings: enamel plates, posters, painted letters, dials ----------
def police(n, t):
    for d, _, fs in os.walk('/usr/share/fonts'):
        for f in fs:
            if f.startswith(n): return ImageFont.truetype(d + '/' + f, t)
    return ImageFont.load_default()
def enseignes():
    n = 'esct_rotonde_enseignes.webp'; f = f'{IM}/{n}'
    if os.path.exists(f): return n
    A = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(A); g = lambda t, k='InterDisplay-Black': police(k, t)
    def texte(x, y, s, p, c, a='mm', **k): d.text((x, y), s, font=p, fill=c, anchor=a, **k)
    d.rounded_rectangle((4, 4, 508, 124), 10, (22, 38, 92, 255)); d.rounded_rectangle((12, 12, 500, 116), 7, None, (226, 222, 205, 255), 4); texte(256, 64, 'VALMONT', g(84), (232, 228, 212, 255))
    d.rectangle((516, 4, 764, 124), (224, 218, 200, 255)); d.rectangle((522, 10, 758, 118), None, (150, 22, 18, 255), 5); texte(640, 44, 'DÉFENSE', g(40), (150, 22, 18, 255)); texte(640, 86, 'DE FUMER', g(38), (150, 22, 18, 255))
    d.rectangle((772, 4, 1020, 124), (222, 214, 190, 255)); d.polygon([(812, 16), (790, 66), (810, 62), (796, 112), (836, 50), (814, 54), (830, 16)], (168, 26, 18, 255)); texte(926, 44, 'DANGER', g(38), (30, 28, 26, 255)); texte(926, 84, 'DE MORT', g(34), (168, 26, 18, 255))
    texte(512, 192, 'DÉPÔT DE VALMONT', g(102), (222, 212, 190, 255))
    # poster 1: the waters
    x, y = 0, 256; d.rectangle((x, y, x + 256, y + 384), (222, 205, 165, 255)); d.rectangle((x + 10, y + 10, x + 246, y + 374), (235, 168, 92, 255)); d.ellipse((x + 150, y + 50, x + 216, y + 116), (246, 222, 160, 255)); d.polygon([(x + 10, y + 210), (x + 70, y + 90), (x + 110, y + 150), (x + 160, y + 70), (x + 246, y + 200), (x + 246, y + 250), (x + 10, y + 250)], (74, 92, 116, 255)); d.polygon([(x + 70, y + 90), (x + 50, y + 130), (x + 72, y + 122), (x + 90, y + 130)], (240, 232, 214, 255)); d.polygon([(x + 160, y + 70), (x + 138, y + 108), (x + 162, y + 100), (x + 188, y + 112)], (240, 232, 214, 255)); d.rectangle((x + 10, y + 236, x + 246, y + 300), (38, 96, 104, 255))
    for i in range(7): d.line((x + 30 + i * 28, y + 250 + (i * 17) % 40, x + 62 + i * 28, y + 250 + (i * 17) % 40), (214, 196, 150, 255), 3)
    d.rectangle((x + 10, y + 300, x + 246, y + 374), (124, 30, 26, 255)); texte(x + 128, y + 324, 'VALMONT', g(38), (240, 226, 190, 255)); texte(x + 128, y + 356, 'SES EAUX · SON LAC', g(19, 'InterDisplay-Bold'), (240, 226, 190, 255))
    # poster 2: the railwaymen's ball
    x = 256; d.rectangle((x, y, x + 256, y + 384), (214, 200, 172, 255)); d.rectangle((x + 12, y + 12, x + 244, y + 120), (30, 44, 88, 255)); texte(x + 128, y + 44, 'GRAND BAL', g(38), (238, 226, 198, 255)); texte(x + 128, y + 90, 'DES CHEMINOTS', g(25), (238, 226, 198, 255))
    d.ellipse((x + 48, y + 150, x + 208, y + 310), (30, 30, 32, 255)); d.ellipse((x + 62, y + 164, x + 194, y + 296), (214, 200, 172, 255))
    for i in range(12): a = i * pi / 6; d.line((x + 128, y + 230, x + 128 + cos(a) * 70, y + 230 + sin(a) * 70), (30, 30, 32, 255), 7)
    d.ellipse((x + 106, y + 208, x + 150, y + 252), (160, 34, 26, 255)); texte(x + 128, y + 342, 'SAMEDI 31 AOÛT', g(25), (160, 34, 26, 255)); texte(x + 128, y + 366, 'Rotonde 1 · Entrée libre', g(16, 'InterDisplay-Bold'), (40, 40, 44, 255))
    # poster 3: the night line
    x = 512; d.rectangle((x, y, x + 256, y + 384), (18, 26, 50, 255))
    for i in range(60): a, b = (i * 73) % 250, (i * 37) % 200; d.point((x + a + 3, y + b + 3), (230, 226, 200, 255)); d.point((x + a + 4, y + b + 3), (230, 226, 200, 255))
    d.polygon([(x, y + 260), (x + 90, y + 130), (x + 150, y + 210), (x + 200, y + 150), (x + 256, y + 230), (x + 256, y + 384), (x, y + 384)], (44, 58, 92, 255)); d.polygon([(x + 40, y + 384), (x + 118, y + 236), (x + 134, y + 236), (x + 216, y + 384)], (24, 24, 28, 255)); d.ellipse((x + 114, y + 222, x + 138, y + 246), (250, 214, 130, 255)); d.polygon([(x + 126, y + 236), (x + 20, y + 384), (x + 236, y + 384)], (250, 214, 130, 60)); texte(x + 128, y + 40, 'LIGNE DU COL', g(32), (240, 222, 170, 255)); texte(x + 128, y + 360, 'Toutes les nuits', g(24, 'InterDisplay-Bold'), (240, 222, 170, 255))
    # number plates, dials, notice, clock, chalk
    d.rounded_rectangle((772, 260, 1020, 348), 8, (120, 26, 20, 255)); d.rounded_rectangle((780, 268, 1012, 340), 5, None, (206, 168, 88, 255), 5); texte(896, 304, 'V 214', g(62), (216, 180, 98, 255))
    for x, m, u in ((772, 16, 'bar'), (900, 10, 'vide')):
        c = (x + 60, 416); d.ellipse((x, 356, x + 120, 476), (226, 220, 202, 255)); d.ellipse((x, 356, x + 120, 476), None, (40, 36, 30, 255), 4)
        for i in range(m + 1): a = rad(225 - 270 * i / m); d.line((c[0] + cos(a) * 44, c[1] - sin(a) * 44, c[0] + cos(a) * 54, c[1] - sin(a) * 54), (30, 28, 26, 255), 3)
        a = rad(200); d.line((*c, c[0] + cos(a) * 42, c[1] - sin(a) * 42), (150, 24, 18, 255), 5); d.ellipse((c[0] - 6, 410, c[0] + 6, 422), (30, 28, 26, 255)); texte(c[0], 446, u, g(16, 'InterDisplay-Bold'), (30, 28, 26, 255))
    d.rectangle((772, 484, 1020, 604), (224, 218, 200, 255)); d.rectangle((772, 484, 1020, 520), (150, 22, 18, 255)); texte(896, 502, 'ATTENTION', g(28), (232, 226, 208, 255)); texte(896, 546, 'TRAVERSÉE DES', g(25), (34, 32, 30, 255)); texte(896, 578, 'VOIES INTERDITE', g(25), (34, 32, 30, 255))
    c = (836, 676); d.ellipse((772, 612, 900, 740), (228, 224, 208, 255)); d.ellipse((772, 612, 900, 740), None, (30, 30, 32, 255), 7)
    for i in range(12): a = i * pi / 6; d.line((c[0] + cos(a) * 44, c[1] + sin(a) * 44, c[0] + cos(a) * 54, c[1] + sin(a) * 54), (30, 30, 32, 255), 5)
    a = rad(-90 + 25 * 30 / 60 * 10 + 5); a1 = rad(-90 + 30 * (20.83 - 12)); d.line((*c, c[0] + cos(a1) * 30, c[1] + sin(a1) * 30), (30, 30, 32, 255), 7); a2 = rad(-90 + 6 * 50); d.line((*c, c[0] + cos(a2) * 46, c[1] + sin(a2) * 46), (30, 30, 32, 255), 5)
    texte(20, 690, 'RÉVISION LEVÉE 3', g(44, 'Caladea-BoldItalic'), (206, 202, 190, 235), 'lm'); texte(20, 748, 'NE PAS ALLUMER', g(44, 'Caladea-BoldItalic'), (206, 202, 190, 235), 'lm')
    for i, s in enumerate('1234'): d.ellipse((520 + i * 60, 660, 572 + i * 60, 712), (222, 214, 190, 255)); texte(546 + i * 60, 686, s, g(38), (30, 30, 32, 255))
    # age: rubbed colour, rust at the edges, letters eaten away
    q = np.asarray(A).astype(np.float32); yy, xx = np.mgrid[0:1024, 0:1024]; b = fbm(xx / 60., yy / 60., 0, 5); k = fbm(xx / 14., yy / 14., 3., 4); q[..., :3] *= (.62 + .50 * b)[..., None]; r = np.clip((k - .60) * 9, 0, 1)[..., None] * np.clip((b - .40) * 5, 0, 1)[..., None]; q[..., :3] = q[..., :3] * (1 - r) + np.array([78, 42, 22], np.float32) * r
    e = np.clip((k * .6 + b * .6 - .47) * 14, 0, 1); z = np.zeros((1024, 1024), bool); z[128:256] = True; z[640:790, :510] = True; q[..., 3] = np.where(z, q[..., 3] * e, q[..., 3]); Image.fromarray(np.clip(q, 0, 255).astype(np.uint8), 'RGBA').save(f, 'WEBP', quality=88, method=5); return n
ENS = dict(valmont=(0, 0, 512, 128), fumer=(512, 0, 768, 128), danger=(768, 0, 1024, 128), depot=(0, 134, 1024, 250), eaux=(0, 256, 256, 640), bal=(256, 256, 512, 640), col=(512, 256, 768, 640), v214=(768, 256, 1024, 352), bar=(768, 352, 896, 480), vide=(896, 352, 1024, 480), voies=(768, 480, 1024, 608), horloge=(768, 608, 904, 744), craie=(10, 660, 470, 775), n1=(518, 658, 574, 714), n2=(578, 658, 634, 714), n3=(638, 658, 694, 714), n4=(698, 658, 754, 714))
def panneau(C, k, o, X, l, Y=(0, 0, 1), alpha=False, ep=.012):
    """One of our plates: o its middle, X to the right for who looks at it, l its width."""
    x0, y0, x1, y1 = ENS[k]; h = l * (y1 - y0) / (x1 - x0); o, X, Y = V(o), V(X).normalized(), V(Y).normalized(); N = X.cross(Y); u = (x0 / 1024, 1 - y1 / 1024, x1 / 1024, 1 - y0 / 1024); p = [o - X * l / 2 - Y * h / 2, o + X * l / 2 - Y * h / 2, o + X * l / 2 + Y * h / 2, o - X * l / 2 + Y * h / 2]; p = [q + N * (ep + .002) for q in p]; uv = [(u[0], u[1]), (u[2], u[1]), (u[2], u[3]), (u[0], u[3])]
    C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'lettres' if alpha else 'enseigne', [[uv[0], uv[1], uv[2]], [uv[0], uv[2], uv[3]]], 'feuil' if alpha else 'menu')
    if not alpha and ep > .005: C.plaque(o + N * ep / 2, X, Y, rect(-l / 2, -h / 2, l / 2, h / 2), ep, 'fonte', c='menu', dur=False)

# ---------- Small shapes ----------
def wagon(C, x, y, mat, h=2.3, L=7.4):
    """A goods wagon for the distance."""
    boite(C, x - L / 2, y - 1.25, 1.0, x + L / 2, y + 1.25, 1.0 + h, mat, 'menu'); boite(C, x - L / 2 - .1, y - 1.2, .85, x + L / 2 + .1, y + 1.2, 1.02, 'acier_noir')
    for i in range(7): u = x - L / 2 + .05 + i * (L - .1) / 6; boite(C, u - .05, y - 1.32, 1.0, u + .05, y + 1.32, 1.0 + h, 'acier_noir')
    if h > 1: cyl(C, (x - L / 2 - .1, y, 1.0 + h - 1.62), (x + 99, y, 1.0 + h - 1.62), [(2.1, 0), (2.1, L + .2)], 'acier_noir', 8, 'menu', a0=-38, a1=38); boite(C, x - .9, y - 1.36, 1.05, x + .9, y + 1.36, .9 + h, mat)
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(C, (x + sx * (L / 2 - 1.5), y + sy * .72, .5), (x + sx * (L / 2 - 1.5), y + sy * 99, .5), [(.48, 0), (.48, .12), (0, .12)], 'acier_noir', 14, 'menu')
        cyl(C, (x + sx * L / 2, y - .87, 1.05), (x + sx * 99, y - .87, 1.05), [(.09, 0), (.09, .4), (.2, .4), (.2, .45), (0, .45)], 'acier_noir', 10, 'menu'); cyl(C, (x + sx * L / 2, y + .87, 1.05), (x + sx * 99, y + .87, 1.05), [(.09, 0), (.09, .4), (.2, .4), (.2, .45), (0, .45)], 'acier_noir', 10, 'menu')
def loin(n):
    """The light copy of an object of the game, without its rooms."""
    p = packs()[n][1]['assets'][n]['parts']; g = {k: p.pop(k) for k in ('abri', 'in', 'meuble') if k in p}; o = lit_objet(n, 'far')[0]; p.update(g); return o
def cintre(C, M, x, l, h, f, e, mat, sa=.03, cotes='d', n=12):
    """A ring of bricks standing over a segmental arch (centre x, width l, top h, rise f), e high."""
    Ra = (l * l / 4 + f * f) / (2 * f); a = math.asin(l / 2 / Ra); k = MAT[mat]['m']; T, U = [], []; A = [-a - .04 + (2 * a + .08) * i / n for i in range(n + 1)]
    for sg in ((1, -1) if len(cotes) > 1 else (1 if cotes == 'd' else -1,)):
        pt = lambda t, r_, d: M['o'] + M['X'] * (x + sin(t) * r_) + V(0, 0, h - Ra + cos(t) * r_) + M['N'] * sg * (M['ep'] / 2 + d)
        for t0, t1 in zip(A, A[1:]):
            for (r0_, d0), (r1_, d1), v0, v1 in (((Ra - .015, 0), (Ra - .015, sa), 0, sa), ((Ra - .015, sa), (Ra + e, sa), sa, sa + e), ((Ra + e, sa), (Ra + e, 0), sa + e, 2 * sa + e)):
                p = [pt(t0, r0_, d0), pt(t1, r0_, d0), pt(t1, r1_, d1), pt(t0, r1_, d1)]; u = [(v0 / k, t0 * Ra / k), (v0 / k, t1 * Ra / k), (v1 / k, t1 * Ra / k), (v1 / k, t0 * Ra / k)]; g = ((0, 1, 2), (0, 2, 3)) if sg > 0 else ((0, 2, 1), (0, 3, 2)); T += [[p[i] for i in q] for q in g]; U += [[u[i] for i in q] for q in g]
    C.tri(T, mat, U, 'menu')
def boite(C, x0, y0, z0, x1, y1, z1, mat, c='menu', dur=False, dessus=None): C.plaque((0, 0, (z0 + z1) / 2), (1, 0, 0), (0, 1, 0), rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)), abs(z1 - z0), dessus or mat, mat, mat, c, dur)
def corps(C, x0, y0, z0, x1, y1, z1):
    """A box that only stops bodies."""
    x0, x1 = min(x0, x1), max(x0, x1); P = [V(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]; C.dur([[P[i] for i in k] for a, b, c, d in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)) for k in ((a, b, c), (a, c, d))])
def cyl(C, a, b, pr, mat, n=20, c='gros', dur=False, a0=0., a1=360.):
    """A lathe along any axis: pr [(radius, distance from a)…]; the angle 0 is upwards when it lies along y, 90 towards the east."""
    a = V(a); d = (V(b) - a).normalized(); w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); X, Y, D = np.array(u), np.array(w), np.array(d); k = MAT[mat]['m']; A = np.radians(np.linspace(a0, a1, n + 1)); r = np.array(pr, np.float64); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]); rm = max(r[:, 0].max(), .02)
    P = np.array(a) + r[:, :1, None] * (np.cos(A)[None, :, None] * X + np.sin(A)[None, :, None] * Y) + r[:, 1:, None] * D; U = np.stack([np.repeat((np.arange(n + 1) / n * max(1, round(2 * pi * rm / k)))[None], len(r), 0), np.repeat(L[:, None] / k, n + 1, 1)], 2)
    f = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[:-1, 1:], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[1:, 1:], Q[1:, :-1]], 2).reshape(-1, 3, Q.shape[-1])]); C.tri(f(P), mat, f(U), c, dur)
def rivets(C, pts, n, r=.016, mat='acier_noir'):
    n = V(n).normalized(); w = n.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(n); T = []
    for p in pts: p = V(p); q = [p + (u * cos(a) + w * sin(a)) * r for a in (0, 1.257, 2.513, 3.770, 5.027)]; h = p + n * r * .8; T += [[q[i], q[(i + 1) % 5], h] for i in range(5)]
    C.tri(T, mat, None, 'menu')
def ligne(a, b, pas): a, b = V(a), V(b); n = max(1, round((b - a).length / pas)); return [a.lerp(b, (i + .5) / n) for i in range(n)]
def volant(C, o, n, r=.10, mat='laiton'):
    o, n = V(o), V(n).normalized(); cyl(C, o - n * .01, o + n, [(r - .014, 0), (r, 0), (r, .02), (r - .014, .02), (r - .014, 0)], mat, 12, 'menu'); w = n.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(n)
    for k in (w, u): C.poutre(o - k * r, o + k * r, .012, .012, mat, 'menu')
    cyl(C, o - n * .10, o + n, [(.012, 0), (.012, .10)], mat, 6, 'menu')
def etabli(C, x, y, l, h=.92, p=.62):
    """A work bench of thick planks against the north wall, with its shelf and what lies on it."""
    for i in range(3): C.poutre((x - l / 2, y - p / 2 + .11 + i * .20, h - .03), (x + l / 2, y - p / 2 + .11 + i * .20, h - .03), .19, .065, 'planches', 'menu', use=.006)
    for sx in (-1, 1):
        for sy in (-1, 1): C.poutre((x + sx * (l / 2 - .12), y + sy * (p / 2 - .07), 0), (x + sx * (l / 2 - .12), y + sy * (p / 2 - .07), h - .06), .09, .09, 'planches', 'menu', use=.004)
        C.poutre((x + sx * (l / 2 - .12), y - p / 2 + .05, .22), (x + sx * (l / 2 - .12), y + p / 2 - .05, .22), .05, .09, 'planches', 'menu')
    boite(C, x - l / 2 + .1, y - p / 2 + .08, .25, x + l / 2 - .1, y + p / 2 - .05, .28, 'planches'); boite(C, x - l / 2, y + p / 2 - .02, h, x + l / 2, y + p / 2 + .02, h + .75, 'planches')
    for i in range(11): u = x - l / 2 + .15 + i * (l - .3) / 10; k = .16 + .13 * ((i * 7) % 5) / 4; C.poutre((u, y + p / 2 - .035, h + .66), (u, y + p / 2 - .035, h + .66 - k), .028 + .02 * (i % 3 == 0), .014, 'acier_poli' if i % 2 else 'acier_noir', 'menu'); C.poutre((u, y + p / 2 - .035, h + .66 - k), (u + .03 * (i % 3 - 1), y + p / 2 - .035, h + .60 - k), .05, .016, 'acier_noir', 'menu')
    for i in range(6): q = C.R.uniform(.05, .13); C.bloc((x + C.R.uniform(-l * .4, l * .4), y + C.R.uniform(-.18, .1), h + q * .3), (q * 1.8, q, q * .6), ('acier_noir', 'rouille', 'laiton', 'rouge_loco')[i % 4], irr=.05)
    corps(C, x - l / 2, y - p / 2, 0, x + l / 2, y + p / 2, h)
def longue(C, a, b, l, h, mat, pas=1.7, c='menu'):
    """A long beam without ends, cut every pas metres so that it takes the light."""
    a, b = V(a), V(b); d = b - a; L = d.length; d /= L; w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); n = max(1, round(L / pas)); k = MAT[mat]['m']; K = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; T, U = [], []; C0 = [[a + d * (L * i / n) + w * (x * l / 2) + u * (y * h / 2) for x, y in K] for i in range(n + 1)]
    for i in range(n):
        for q in range(4): e = (q + 1) % 4; g = (l if q % 2 == 0 else h) / k; x0 = q * .23; y_, y2 = L * i / n / k, L * (i + 1) / n / k; p = [C0[i][q], C0[i][e], C0[i + 1][e], C0[i + 1][q]]; t = [(y_, x0), (y_, x0 + g), (y2, x0 + g), (y2, x0)]; T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]; U += [[t[0], t[2], t[1]], [t[0], t[3], t[2]]]
    C.tri(T, mat, U, c)
def voie(C, a, b, z=0., trav=True, pas=None, fin=False):
    a, b = V(*a, 0), V(*b, 0); d = (b - a).normalized(); w = V(-d.y, d.x, 0); L = (b - a).length
    m = max(1, round(L / (pas or 1.6))); Q = [a.lerp(b, i / m) for i in range(m + 1)]
    if fin: Q[-1] -= V(0, 0, .16); Q[-2] -= V(0, 0, .02)
    for k in (-1, 1):
        o = w * k * .75
        for p, q in zip(Q, Q[1:]): (C.poutre(p + o + V(0, 0, z - .05), q + o + V(0, 0, z - .05), .040, .13, 'rouille', 'menu') if pas is None else 0); C.poutre(p + o + V(0, 0, z + .028), q + o + V(0, 0, z + .028), .068, .034 if pas is None else .09, 'rail', 'menu')
    if trav:
        for i in range(int(L / .62)): p = a + d * (.3 + i * .62); C.poutre(p - w * 1.25 + V(0, 0, z - .055), p + w * 1.25 + V(0, 0, z - .055), .24, .13, 'traverse', 'menu', use=.012); [rivets(C, [p + w * s * .75 + V(0, 0, z + .012) for s in (-1.12, -.88, .88, 1.12)], (0, 0, 1), .024, 'rouille')]
def roue(C, x, y, z, r, cote=1, rayons=12, ep=.12, contre=None, mat='noir_loco', n=24):
    """A wheel whose axle runs along x; cote: which side is outside."""
    a, b = (x - ep / 2 * cote, y, z), (x + ep * cote, y, z); cyl(C, a, b, [(r - .10, 0), (r - .03, 0), (r - .03, ep), (r - .10, ep), (r - .10, 0)], mat, n, 'menu'); cyl(C, a, b, [(r - .03, 0), (r, 0), (r, ep), (r - .03, ep)], 'rail', n, 'menu'); cyl(C, (x - (ep / 2 + .03) * cote, y, z), b, [(r - .06, 0), (r + .03, 0), (r + .03, .03), (r, .03)], mat, n, 'menu'); cyl(C, a, b, [(0, 0), (.15, 0), (.15, ep + .03), (.09, ep + .06), (0, ep + .06)], mat, 12, 'menu')
    for i in range(rayons): t = 2 * pi * (i + .5) / rayons; u = V(0, cos(t), sin(t)); C.poutre(V(x, y, z) + u * .13, V(x, y, z) + u * (r - .08), .045, .065, mat, 'menu')
    if contre is not None: q = Point(0, 0).buffer(r - .08, 16).intersection(rect(-r, r * .52, r, r)); q = affinity.rotate(q, contre, origin=(0, 0)); C.plaque((x, y, z), (0, 1, 0), (0, 0, 1), q, ep * .8, mat, c='menu', dur=False)
def lampe_atelier(C, x, y, z, haut, w=90, c=(1, .55, .20)):
    """A sodium lamp hanging from a truss."""
    C.tour(x, y, z, [(.0, .34), (.05, .34), (.06, .24), (.10, .20), (.24, .06), (.25, .0)][::-1], 'vert_sombre', 16, 'menu', False); C.tour(x, y, z, [(.24, .005), (.09, .19), (0, .20)], 'email', 16, 'menu', False); C.tour(x, y, z - .02, [(0, 0), (.055, .03), (.06, .10), (.03, .17)], 'sodium', 10, 'menu', False); C.poutre((x, y, z + .33), (x, y, haut), .022, .022, 'acier_noir', 'menu'); C.lampe(x, y, z - .10, c, w, .10)

# ---------- The engine: ours, six driving wheels, tender cut short ----------
def loco(C):
    N, zc, r = 'noir_loco', 2.05, .78
    for k in (-1, 1):
        boite(C, k * .52, -2.75, .60, k * .58, 5.95, 1.24, N, 'menu')
        for y, m in ((-.45, 1), (1.45, 0), (3.35, 1)): roue(C, k * .74, y, .83, .78, k, 14, .12, 200 + (90 if k > 0 else 0), mat='rouge_roue')
        roue(C, k * .74, -2.05, .47, .42, k, 9, .11, mat='rouge_roue')
        # cylinder, its rod, the crosshead, the rods between the wheels
        cyl(C, (k * 1.08, -2.62, .88), (k * 1.08, 0, .88), [(0, 0), (.20, 0), (.24, .03), (.31, .05), (.31, .13), (.285, .15), (.285, 1.0), (.31, 1.02), (.31, 1.10), (.22, 1.12), (.10, 1.18), (0, 1.18)], N, 22, 'menu'); cyl(C, (k * 1.08, -2.50, 1.26), (k * 1.08, 0, 1.26), [(0, 0), (.13, 0), (.13, .88), (0, .88)], N, 14, 'menu'); boite(C, k * .60, -2.45, .62, k * 1.0, -1.65, 1.42, N, 'menu')
        rivets(C, [(k * 1.08 + cos(a) * .265, -2.60, .88 + sin(a) * .265) for a in np.arange(12) * pi / 6], (0, -1, 0), .02, 'rail'); th = rad(200 if k < 0 else 290); py, pz = .30 * cos(th), .30 * sin(th)
        for a, b in ((-.45, 1.45), (1.45, 3.35)): C.poutre((k * .90, a + py, .83 + pz), (k * .90, b + py, .83 + pz), .05, .11, 'acier_poli', 'menu')
        for y in (-.45, 1.45, 3.35): cyl(C, (k * .78, y + py, .83 + pz), (k * 2, y + py, .83 + pz), [(0, 0), (.085, 0), (.085, .17), (.05, .19), (.05, .26 if y == 1.45 else .20), (0, .26 if y == 1.45 else .20)], 'acier_poli', 12, 'menu')
        C.poutre((k * 1.02, -.85, .88), (k * 1.0, 1.45 + py, .83 + pz), .055, .12, 'acier_poli', 'menu'); cyl(C, (k * 1.08, -1.5, .88), (k * 1.08, 0, .88), [(.035, 0), (.035, .72)], 'acier_poli', 8, 'menu'); boite(C, k * .98, -.98, .74, k * 1.18, -.72, 1.02, 'acier_noir')
        for z in (.70, 1.06): C.poutre((k * 1.08, -1.5, z), (k * 1.08, -.30, z), .07, .05, 'acier_poli', 'menu')
        C.poutre((k * 1.12, -1.55, 1.26), (k * 1.12, .35, 1.18), .03, .06, 'acier_poli', 'menu'); C.poutre((k * 1.13, .35, 1.36), (k * 1.13, .30, .86), .04, .07, 'acier_poli', 'menu'); C.poutre((k * 1.12, .32, .90), (k * 1.0, 1.45 + py * .4, .83 + pz * .4), .03, .06, 'acier_poli', 'menu')
        # footplate in two levels, its edge, handrail, smoke plates
        boite(C, k * .80, -1.35, 1.655, k * 1.38, 3.96, 1.695, N, 'gros'); boite(C, k * 1.35, -1.35, 1.50, k * 1.38, 3.96, 1.66, N); boite(C, k * .56, -2.80, 1.24, k * 1.38, -1.52, 1.275, N, 'gros'); C.poutre((k * 1.09, -1.54, 1.262), (k * 1.09, -1.33, 1.672), .58, .03, N, 'menu')
        C.plaque((k * 1.30, -2.04, 1.28), (0, 1, 0), (0, 0, 1), Polygon([(-.72, 0), (.70, 0), (.70, 1.25), (.45, 1.62), (-.60, 1.62), (-.72, 1.45)]), .018, N, c='gros', dur=False); C.poutre((k * .78, -2.3, 2.35), (k * 1.30, -2.3, 2.45), .03, .03, N, 'menu'); C.poutre((k * .78, -1.8, 2.35), (k * 1.30, -1.8, 2.45), .03, .03, N, 'menu'); C.tuyau([(k * 1.33, -2.62, 1.62), (k * 1.36, -2.62, 1.75), (k * 1.36, -2.62, 2.45), (k * 1.33, -2.62, 2.55)], .013, 'laiton', 6, 'menu')
        C.tuyau([(k * .90, -1.35, 2.38), (k * .90, 3.94, 2.38)], .017, 'laiton', 9, 'menu'); [cyl(C, (k * .74, y, 2.36), (k * 2, y, 2.40), [(.014, 0), (.014, .15), (.028, .15), (.028, .18), (0, .18)], 'laiton', 9, 'menu') for y in (-1.2, .1, 1.4, 2.7, 3.8)]
        # buffers, steps
        cyl(C, (k * .87, -2.86, 1.05), (k * .87, -4, 1.05), [(.15, 0), (.15, .05), (.105, .07), (.10, .26), (.065, .26), (.065, .40), (.235, .41), (.235, .44), (.12, .465), (0, .47)], 'acier_noir', 20, 'menu')
        for z in (.55, .92): boite(C, k * 1.16, 3.45, z, k * 1.42, 3.85, z + .03, N)
        for y in (3.47, 3.83): C.poutre((k * 1.29, y, .55), (k * 1.29, y, 1.66), .03, .05, N, 'menu')
        C.plaque((k * 1.445, 0, 0), (0, 1, 0), (0, 0, 1), Polygon([(3.98, 1.50), (4.22, 1.50), (4.22, 2.45), (4.13, 2.62), (4.13, 3.62), (3.98, 3.62)]), .022, N, c='gros', dur=False); C.plaque((k * 1.445, 0, 0), (0, 1, 0), (0, 0, 1), Polygon([(5.98, 1.50), (6.10, 1.50), (6.10, 2.95), (6.02, 2.95)]), .022, N, c='gros', dur=False)
        C.tuyau([(k * 1.49, 4.24, 1.72), (k * 1.52, 4.27, 1.80), (k * 1.52, 4.27, 2.70), (k * 1.49, 4.24, 2.78)], .016, 'laiton', 9, 'menu'); C.tuyau([(k * 1.49, 5.98, 1.72), (k * 1.52, 5.95, 1.80), (k * 1.52, 5.95, 2.70), (k * 1.49, 5.98, 2.78)], .016, 'laiton', 9, 'menu'); C.poutre((k * 1.42, 6.06, 2.9), (k * 1.42, 6.06, 3.66), .05, .05, N, 'menu')
    boite(C, -.52, -2.6, .95, .52, 5.9, 1.22, 'noir_mat', 'menu'); boite(C, -1.36, -2.88, .82, 1.36, -2.76, 1.27, 'rouge_loco', 'gros'); rivets(C, [(x, -2.88, z) for x in np.linspace(-1.28, 1.28, 14) for z in (.87, 1.22)], (0, -1, 0), .018, 'rouge_loco')
    C.poutre((0, -2.88, 1.03), (0, -3.10, 1.03), .10, .10, 'acier_noir', 'menu'); cyl(C, (-.05, -3.14, 1.0), (.5, -3.14, 1.0), [(.045, 0), (.085, 0), (.085, .10), (.045, .10), (.045, 0)], 'acier_noir', 12, 'menu', a0=30, a1=330)
    for i in range(5): cyl(C, (-.30 + (i % 2) * .012, -3.0, .98 - i * .085), (-.30 + (.5 if i % 2 else 0), -3.0 + (0 if i % 2 else .5), .98 - i * .085), [(.028, 0), (.048, 0), (.048, .02), (.028, .02), (.028, 0)], 'acier_noir', 8, 'menu')
    # boiler with its bands, firebox, smokebox and its round door
    cyl(C, (0, -1.55, zc), (0, 4, zc), [(r, 0), (r, 1.9), (r, 3.7), (r, 5.55)], N, 32); [cyl(C, (0, y, zc), (0, 9, zc), [(r, 0), (r + .012, .004), (r + .012, .056), (r, .06)], 'acier_noir', 32, 'menu') for y in (-.55, .55, 1.65, 2.72, 3.86)]
    boite(C, -.74, 2.62, 1.20, .74, 3.96, 2.05, N, 'gros'); rivets(C, [(k * .74, y, z) for k in (1,) for y in np.arange(2.72, 3.9, .17) for z in (1.32, 1.52)], (1, 0, 0), .017); rivets(C, [(-.74, y, z) for y in np.arange(2.72, 3.9, .17) for z in (1.32, 1.52)], (-1, 0, 0), .017)
    cyl(C, (0, -2.72, zc), (0, 0, zc), [(.62, 0), (.80, 0), (.835, .03), (.835, 1.17), (r, 1.18)][0:], N, 32); cyl(C, (0, -2.72, zc), (0, -9, zc), [(.835, -.03), (.80, 0), (.71, 0)], N, 32, 'menu'); cyl(C, (0, -2.70, zc), (0, -9, zc), [(.72, 0), (.72, .05), (.69, .075), (.60, .115), (.42, .165), (.20, .19), (0, .195)], N, 32); rivets(C, [(sin(a) * .775, -2.725, zc + cos(a) * .775) for a in np.arange(26) * pi / 13], (0, -1, 0), .017)
    for z in (-.30, .30): C.poutre((-.74, -2.80, zc + z), (.18, -2.87, zc + z), .035, .06, N, 'menu')
    volant(C, (0, -2.95, zc), (0, -1, 0), .13, 'acier_poli'); C.poutre((0, -2.97, zc), (.17, -2.97, zc - .20), .025, .03, 'acier_poli', 'menu'); panneau(C, 'v214', (0, -2.875, zc + .47), (1, 0, 0), .52)
    C.tour(0, -2.10, 2.83, [(.36, -.06), (.27, .04), (.215, .16), (.20, .30), (.20, .66), (.235, .69), (.26, .76), (.25, .83), (.18, .83), (.165, .45), (0, .45)], N, 24, 'gros', False); C.tour(0, -.55, 2.80, [(.31, -.05), (.28, .05), (.28, .26), (.23, .37), (.12, .42), (0, .43)], N, 22, 'gros', False); C.tour(0, 1.05, 2.80, [(.37, -.06), (.31, .06), (.31, .32), (.25, .46), (.13, .53), (0, .54)], N, 22, 'gros', False)
    for x in (-.13, .13): C.tour(x, 3.05, 2.78, [(.07, 0), (.07, .13), (.045, .15), (.045, .26), (.06, .28), (0, .30)], 'laiton', 10, 'menu', False)
    cyl(C, (.32, 3.5, 2.74), (.32, 3.5, 4), [(.02, 0), (.02, .14), (.045, .15), (.045, .27), (0, .30)], 'laiton', 8, 'menu')
    # pump on the west, tank and pipes on the east
    cyl(C, (-1.02, .30, 1.70), (-1.02, .30, 4), [(.17, 0), (.17, .30), (.10, .33), (.10, .40), (.19, .42), (.19, .80), (.12, .84), (0, .84)], N, 16, 'menu'); [cyl(C, (-1.02, .30, z), (-1.02, .30, 4), [(.17, 0), (.215, .003), (.215, .015), (.17, .018)], N, 16, 'menu') for z in np.arange(2.14, 2.50, .055)]
    C.tuyau([(-.70, .30, 2.62), (-1.02, .30, 2.62), (-1.02, .30, 2.5)], .03, 'cuivre', 9, 'menu'); C.tuyau([(-1.02, .12, 1.80), (-1.02, -.9, 1.80), (-.96, -1.5, 2.05), (-.84, -1.9, 2.2)], .032, 'cuivre', 9, 'menu'); cyl(C, (1.06, .1, 1.90), (1.06, 9, 1.90), [(0, 0), (.15, .02), (.17, .06), (.17, 1.5), (.15, 1.54), (0, 1.56)], N, 16, 'menu')
    C.tuyau([(.62, 3.4, 2.62), (.86, 3.2, 2.42), (.94, 2.6, 2.22), (.94, .2, 2.22), (.84, -.2, 2.30)], .028, 'cuivre', 9, 'menu'); C.tuyau([(-.62, 3.6, 2.60), (-.88, 3.3, 2.40), (-.93, 2.4, 2.18), (-.93, 1.1, 2.18), (-.80, .85, 2.30)], .028, 'cuivre', 9, 'menu')
    # cab: one walks through it from west to east
    boite(C, -1.46, 3.96, 1.47, 1.46, 6.12, 1.55, 'tole_striee', 'gros'); C.dur([[(-1.78, 3.96, 1.55), (1.78, 3.96, 1.55), (1.78, 6.12, 1.55)], [(-1.78, 3.96, 1.55), (1.78, 6.12, 1.55), (-1.78, 6.12, 1.55)]]); [boite(C, k * 1.46, 4.22, 1.505, k * 1.78, 5.98, 1.55, 'tole_striee', 'gros') for k in (-1, 1)]
    q = rect(-1.46, 1.55, 1.46, 3.58).union(affinity.scale(Point(0, 3.58).buffer(1.46, 24), 1, .32, origin=(0, 3.58)).intersection(rect(-2, 3.5, 2, 5))).difference(Point(0, zc).buffer(r - .01, 24)); q = q.difference(unary_union([rect(-1.30, 2.62, -.86, 3.22), rect(.86, 2.62, 1.30, 3.22)])); C.plaque((0, 3.97, 0), (1, 0, 0), (0, 0, 1), q, .03, N, dur=False)
    for k in (-1, 1): [boite(C, k * 1.08 - .23, 3.945, z, k * 1.08 + .23, 3.995, z + .03, 'laiton') for z in (2.61, 3.20)]
    R0, z0 = 2.70, 1.38; cyl(C, (0, 3.66, z0), (0, 9, z0), [(R0 - .035, 0), (R0, 0), (R0, 2.7), (R0 - .035, 2.7)], N, 14, 'gros', a0=-34.5, a1=34.5); cyl(C, (0, 3.66, z0), (0, 9, z0), [(R0 - .035, 2.7), (R0 - .035, 0)], 'creme', 14, 'gros', a0=-34.5, a1=34.5); boite(C, -.42, 4.5, z0 + R0 + .0, .42, 5.35, z0 + R0 + .07, N)
    # the face of the boiler: the fire, the dials, copper everywhere
    cyl(C, (0, 3.98, zc), (0, 9, zc), [(.80, 0), (.80, .05), (.76, .08), (0, .08)], N, 28); boite(C, -.74, 3.97, 1.55, .74, 4.10, 2.02, N); cyl(C, (0, 4.10, 1.90), (0, 9, 1.90), [(.17, 0), (.25, 0), (.25, .05), (.18, .06), (.17, 0)], 'fonte', 18, 'menu'); cyl(C, (0, 4.115, 1.90), (0, 9, 1.90), [(.175, 0), (0, 0)], 'braise', 14, 'menu'); C.plaque((.30, 4.27, 1.90), (.45, .9, 0), (0, 0, 1), Point(0, 0).buffer(.20, 8), .03, 'fonte', c='menu', dur=False)
    for x, z, k, t in ((-.40, 2.52, 'bar', .22), (-.02, 2.70, 'bar', .25), (.38, 2.54, 'vide', .20)): cyl(C, (x, 4.05, z), (x, 9, z), [(t / 2, 0), (t / 2 + .012, .01), (t / 2 + .012, .07), (t / 2 - .004, .075)], 'laiton', 16, 'menu'); panneau(C, k, (x, 4.118, z), (-1, 0, 0), t, ep=.0)
    for x, z in ((-.55, 2.20), (.55, 2.25), (-.28, 2.30), (.62, 1.95), (-.64, 1.92)): volant(C, (x, 4.20, z), (0, 1, 0), .062, 'laiton' if x < .3 else 'rouge_loco')
    C.poutre((-.06, 4.16, 2.42), (.46, 4.20, 2.20), .03, .035, 'acier_poli', 'menu'); C.poutre((.62, 4.14, 1.56), (.60, 4.34, 2.42), .035, .05, 'acier_poli', 'menu')
    for p in ([(-.55, 4.08, 2.2), (-.55, 4.12, 1.9), (-.66, 4.12, 1.6)], [(-.40, 4.10, 2.42), (-.40, 4.12, 2.30), (-.52, 4.11, 2.22)], [(-.02, 4.10, 2.58), (-.10, 4.14, 2.40), (-.10, 4.13, 2.18)], [(.38, 4.10, 2.44), (.44, 4.13, 2.30), (.55, 4.11, 2.26)], [(.70, 4.06, 3.0), (.72, 4.08, 2.5), (.70, 4.12, 1.6)], [(-.72, 4.06, 3.1), (-.74, 4.08, 2.5), (-.72, 4.12, 1.6)], [(.62, 4.10, 1.95), (.50, 4.12, 1.75), (.50, 4.12, 1.56)]): C.tuyau(p, .016, 'cuivre', 9, 'menu')
    for x in (-.24, .24): cyl(C, (x, 4.12, 2.12), (x, 4.12, 9), [(.014, 0), (.014, .30)], 'verre', 7, 'menu'); [cyl(C, (x, 4.12, z), (x, 4.12, 9), [(.026, 0), (.026, .03)], 'laiton', 9, 'menu') for z in (2.10, 2.42)]
    C.lampe(0, 4.60, 2.0, (1, .42, .15), 190, .12); C.lampe(0, 5.3, 3.50, (1, .72, .44), 150, .10)
    # tender: riveted tank, coal that has run down
    boite(C, -1.44, 6.12, 1.02, 1.44, 7.48, 2.72, N, 'gros'); boite(C, -1.50, 6.10, 2.72, 1.50, 6.16, 2.90, N); boite(C, -1.50, 7.43, 2.72, 1.50, 7.50, 2.90, N); [boite(C, k * 1.44, 6.12, 2.72, k * 1.50, 7.48, 2.90, N) for k in (-1, 1)]; boite(C, -1.2, 6.2, .75, 1.2, 7.45, 1.04, 'noir_mat')
    for k in (-1, 1): roue(C, k * .74, 6.80, .53, .48, k, 9, .11, mat='rouge_roue'); C.plaque((k * 1.02, 6.80, .62), (0, 1, 0), (0, 0, 1), Polygon([(-.62, .42), (-.20, -.22), (.20, -.22), (.62, .42)]), .05, N, c='menu', dur=False); boite(C, k * 1.02, 6.68, .42, k * 1.12, 6.92, .66, N); rivets(C, [(k * 1.44, y, z) for y in np.arange(6.2, 7.45, .13) for z in (1.10, 2.64)] + [(k * 1.44, y, z) for z in np.arange(1.2, 2.6, .13) for y in (6.18, 7.42)], (k, 0, 0), .015); panneau(C, 'v214', (k * 1.442, 6.80, 1.95), (0, k, 0), .62)
    rivets(C, [(x, 7.48, z) for x in np.arange(-1.36, 1.4, .15) for z in (1.10, 2.64)], (0, 1, 0), .015); cyl(C, (-1.0, 7.5, 2.2), (-1.0, 9, 2.2), [(.09, 0), (.09, .16), (.07, .18), (0, .18)], 'rouge_loco', 12, 'menu')
    C.terre(rect(-1.40, 6.16, 1.40, 7.42), lambda x, y: 2.74 + .30 * np.clip(1 - np.abs(x) / 1.5, 0, 1) + (fbm(x * 3, y * 3) - .5) * .25, 'charbon', .2, False); R = C.R
    for _ in range(60): x, y = R.uniform(-1.3, 1.3), R.uniform(6.2, 7.4); q = R.uniform(.05, .15); C.bloc((x, y, 2.78 + .28 * (1 - abs(x) / 1.5) + R.uniform(-.03, .06)), (q * 1.3, q, q * .9), 'charbon', penche=R.uniform(-40, 40), irr=.3)
    C.plaque((0, 6.115, 0), (-1, 0, 0), (0, 0, 1), rect(-.42, 1.56, .42, 2.35), .03, 'noir_mat', c='menu', dur=False)
    for _ in range(34): a = R.uniform(0, 1); C.bloc((R.uniform(-.5, .5) * (1 + a), 6.08 - a * .45, 1.57 + (1 - a) * .28 * R.random()), (R.uniform(.04, .13),) * 3, 'charbon', penche=R.uniform(-40, 40), irr=.3)
    C.poutre((-1.05, 6.04, 1.57), (-1.12, 6.10, 2.55), .035, .035, 'planches', 'menu'); C.plaque((-1.03, 6.02, 1.72), (1, 0, 0), (0, .1, 1), rect(-.13, -.17, .13, .17), .012, 'acier_noir', c='menu', dur=False)
    corps(C, -1.42, -3.30, 0, 1.42, 3.98, 3.0); corps(C, -1.48, 6.10, 0, 1.48, 7.50, 3.0); C.dur([[(-1.46, 3.98, 3.0), (1.46, 3.98, 3.0), (1.46, 3.98, 4.0)], [(-1.46, 3.98, 3.0), (1.46, 3.98, 4.0), (-1.46, 3.98, 4.0)]])
    # lamps on the beam, one still warm
    for x, m in ((-.55, 'verre_mort'), (.55, 'verre_mort'), (0, 'lampe_tiede')): z = 2.98 if x == 0 else 1.28; y = -2.55 if x == 0 else -2.80; cyl(C, (x, y + .13, z + .14), (x, -9, z + .14), [(0, 0), (.09, 0), (.10, .02), (.10, .20), (.115, .22), (.10, .24)], 'acier_noir', 14, 'menu'); cyl(C, (x, y - .09, z + .14), (x, -9, z + .14), [(.10, 0), (0, .03)], m, 12, 'menu'); boite(C, x - .05, y - .05, z - .02, x + .05, y + .05, z + .05, 'acier_noir')

def plan(C):
    R = C.R; P2 = 'plus_grenade_'; E = enseignes()
    # ---------- matters ----------
    matiere('suie', None, 3.2, (.30, .25, .225), jeu=GR + 'grey_plaster_02_d.webp', relief_jeu=GR + 'grey_plaster_02_n.webp'); matiere('huile', None, 2.4, (.19, .165, .15), .5, jeu='concrete_floor_02_gris.webp', relief_jeu='concrete_floor_02_n.webp')
    matiere('brique_v', 'factory_brick', 1.9, (.62, .46, .40), relief=1.3, dessus='suie'); matiere('brique_p', 'painted_worn_brick', 2.2, (.78, .72, .62), relief=1.2, dessus='suie'); matiere('brique_s', 'castle_brick_07', 2.6, (.56, .56, .56), relief=1.3, dessus='suie'); matiere('brique_b', 'castle_brick_07', 2.3, (.30, .42, .66), relief=1.3, dessus='suie')
    matiere('clav_b', 'castle_brick_07', 1.1, (.28, .38, .58), relief=1.2); matiere('clav_v', 'factory_brick', 1.0, (.50, .36, .31), relief=1.2); matiere('brique_m', None, 1.9, (.72, .62, .56), 1., jeu=VI + 'broken_brick_wall_terne.webp', relief_jeu=VI + 'broken_brick_wall_n.webp', dessus='suie')
    matiere('sol_atelier', 'concrete_floor_worn_001', 3.0, (1.25, 1.15, 1.05), dessus='huile', mouille=.55); matiere('fosse', None, 2.0, (.40, .36, .34), .9, jeu='cobblestone_floor_08_d.webp', relief_jeu='cobblestone_floor_08_n.webp', relief=1.3, dessus='huile', mouille=.62)
    matiere('ballast', None, 1.5, (.31, .25, .215), 1., jeu='gravel_floor_02_d.webp', relief_jeu='gravel_floor_02_n.webp', relief=1.5, dessus='huile', mouille=.35); matiere('paves', None, 2.2, (.50, .45, .43), .9, jeu='cobblestone_floor_08_d.webp', relief_jeu='cobblestone_floor_08_n.webp', relief=1.2, dessus='huile', mouille=.5)
    matiere('marche', None, 1.9, (.66, .60, .55), .95, jeu='concrete_floor_02_gris.webp', relief_jeu='concrete_floor_02_n.webp', dessus='huile'); matiere('margelle', None, 2.2, (.62, .56, .52), .95, jeu='concrete_floor_02_gris.webp', relief_jeu='concrete_floor_02_n.webp', dessus='huile'); matiere('noir_loco', None, 1.6, (.085, .086, .095), .46, 1, jeu=GR + 'green_metal_rust_gris.webp', relief_jeu=GR + 'green_metal_rust_n.webp', arm_jeu='green_metal_rust_a.webp')
    matiere('noir_mat', None, 1, (.05, .048, .048), .95); matiere('charbon', None, .6, (.085, .082, .086), .5, jeu='concrete_floor_02_gris.webp', relief_jeu='gravel_floor_02_n.webp', relief=1.6); matiere('fonte', None, .8, (.17, .16, .15), .7, 1, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp')
    matiere('acier_noir', None, 1.1, (.20, .185, .175), .62, 1, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp', arm_jeu=GR + 'rusty_metal_02_a.webp'); matiere('rouille', None, 1.2, (.42, .34, .30), 1., 1, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp', arm_jeu=GR + 'rusty_metal_02_a.webp')
    matiere('rail', None, 1, (.34, .31, .29), .30, 1); matiere('acier_poli', None, 1, (.30, .285, .27), .34, 1); matiere('laiton', None, 1, (.78, .50, .18), .32, 1); matiere('cuivre', None, 1, (.74, .33, .16), .35, 1); matiere('rouge_roue', None, 1.4, (.40, .050, .036), .55, 0, jeu=GR + 'green_metal_rust_gris.webp', relief_jeu=GR + 'green_metal_rust_n.webp'); matiere('rouge_loco', None, 1.4, (.36, .035, .025), .5, 0, jeu=GR + 'green_metal_rust_gris.webp', relief_jeu=GR + 'green_metal_rust_n.webp')
    matiere('vert_sombre', None, 1.3, (.38, .46, .40), .65, 0, jeu=GR + 'green_metal_rust_d.webp', relief_jeu=GR + 'green_metal_rust_n.webp'); matiere('vert_bas', None, 2.2, (.30, .38, .34), .7, 0, jeu=GR + 'green_metal_rust_d.webp', relief_jeu=GR + 'green_metal_rust_n.webp', dessus='suie'); matiere('creme', None, 2, (.62, .55, .42), .7); matiere('email', None, 1, (.82, .78, .70), .4)
    matiere('tole_striee', None, 1.6, (1.9, 1.8, 1.75), .8, 1, jeu='piste_plancher.webp', relief_jeu='piste_plancher_n.webp'); matiere('tole_toit', None, 2.4, (.42, .38, .35), .8, 1, jeu='box_profile_metal_sheet_gris.webp', relief_jeu='box_profile_metal_sheet_n.webp', relief=1.3, dessus='rouille_toit'); matiere('rouille_toit', None, 1.8, (.34, .22, .16), .95, 0, jeu=GR + 'rusty_metal_02_d.webp', relief_jeu=GR + 'rusty_metal_02_n.webp')
    matiere('bois_porte', None, 2., (.62, .56, .50), .95, jeu=GR + 'worn_planks_d.webp', relief_jeu=GR + 'worn_planks_n.webp', relief=1.2); matiere('traverse', None, 1.8, (.44, .37, .32), .95, jeu=DE + 'dark_wooden_planks_d.webp', relief_jeu=DE + 'dark_wooden_planks_n.webp', relief=1.4); matiere('platelage', None, 1.7, (.72, .62, .55), .9, jeu=DE + 'dark_wooden_planks_d.webp', relief_jeu=DE + 'dark_wooden_planks_n.webp', relief=1.4, dessus='huile', mouille=.25); matiere('planches', None, 1.8, (.62, .52, .44), .9, jeu=DE + 'dark_wooden_planks_d.webp', relief_jeu=DE + 'dark_wooden_planks_n.webp', relief=1.2); matiere('lambris', None, 1.2, (1.6, 1.25, .95), .75, jeu=DE + 'wood_plank_wall_d.webp', relief_jeu=DE + 'wood_plank_wall_n.webp')
    matiere('rouge_wagon', None, 2.2, (.42, .16, .11), .85, jeu='box_profile_metal_sheet_gris.webp', relief_jeu='box_profile_metal_sheet_n.webp'); matiere('enseigne', None, 1, (.92, .88, .80), .6, jeu=E); matiere('lettres', None, 1, (.70, .64, .56), .9, jeu=E, feuille=1, coupe=.45); matiere('verre_sale', None, 1, (.30, .25, .19), .22, verre=1, opacite=.42); matiere('eau_noire', None, 3., (.016, .015, .016), .03, eau=1, opacite=.86); matiere('sodium', None, 1, emission=(9., 4.2, 1.1)); matiere('braise', None, 1, emission=(6., 1.1, .12)); matiere('lampe_tiede', None, 1, emission=(2.6, 1.5, .55)); matiere('verre_mort', None, 1, (.30, .30, .30), .12); matiere('lanterne_rouge', None, 1, emission=(3.2, .12, .05)); matiere('herbe_loin', None, 7., (.42, .38, .26), 1., jeu='nat_sol1.webp')
    for m_, k_ in dict(suie=1.7, huile=1.8, brique_v=1.35, brique_p=1.15, brique_s=1.55, brique_b=1.9, clav_b=1.7, clav_v=1.4, brique_m=1.2, fosse=1.6, ballast=1.25, paves=1.45, marche=1.05, margelle=.95, noir_loco=1.1, noir_mat=1.8, charbon=1.4, fonte=2.2, acier_noir=2.0, rouille=1.25, vert_sombre=1.8, vert_bas=1.7, traverse=1.7, platelage=1.35, planches=1.6, bois_porte=1.45, lambris=1.35, tole_toit=1.3, rouille_toit=1.5, tole_striee=1.15).items(): MAT[m_]['teinte'] = [v_ * k_ for v_ in MAT[m_]['teinte']]
    for m_ in ('noir_loco', 'fonte', 'acier_noir', 'rouille', 'tole_toit', 'tole_striee'): MAT[m_]['metal'] = 0          # dirty metal takes the light like paint: never a black hole
    DISQ = Point(0, 0).buffer(8.02, 48); FOS = Point(0, 0).buffer(7.60, 48)

    # ---------- grounds ----------
    COUR = rect(-19.3, -12.3, 19.3, 6.9).difference(DISQ); ANNEAU = Point(0, 0).buffer(9.7, 48).intersection(rect(-20, -12.3, 20, 6.9)).difference(DISQ); ANNEAU = ANNEAU.difference(rect(-3.05, -13, 3.05, -9.65))
    fy = lambda x, y: -.03 + (fbm(x * .7, y * .7) - .5) * .11 + (fbm(x * 2.6, y * 2.6) - .5) * .05; C.terre(COUR.difference(ANNEAU), fy, 'ballast', .8); C.terre(ANNEAU, lambda x, y: .0 + (fbm(x * .8 + 9, y * .8) - .5) * .05, 'paves', .8)
    C.sol(rect(-19.3, 6.9, 19.3, 12.9).difference(DISQ), 0, 'sol_atelier', .2, dos='')
    # the pit: blue brick wall, stone rim, black water, round rail, pivot
    C.tour(0, 0, 0, [(7.60, -.04), (7.60, -2.2)], 'brique_b', 72); C.terre(FOS, lambda x, y: -2.10 + (fbm(x * .45, y * .45) - .5) * .15 - .05 * lisse(5.5, 7.4, np.hypot(x, y)), 'fosse', .85)
    n = 46
    for i in range(n):
        a0, a1 = 2 * pi * i / n + .003, 2 * pi * (i + 1) / n - .003; pt = [(cos(a) * r, sin(a) * r) for r, s in ((7.57, 1), (8.06, -1)) for a in np.linspace(a0, a1, 4)[::s]]; c0 = V(cos((a0 + a1) / 2) * 7.8, sin((a0 + a1) / 2) * 7.8, 0); k = V(R.uniform(-.004, .004), R.uniform(-.004, .004), 1).normalized(); X = V(1, 0, 0); X = (X - k * X.dot(k)).normalized(); C.plaque((c0.x, c0.y, -.09 + R.uniform(-.004, .004)), X, k.cross(X), affinity.translate(Polygon(pt), -c0.x, -c0.y), .22, 'margelle', dur=False, casse=.0)
    for r0, m, z in ((3.60, 'rouille', -2.03), (3.60, 'rail', -1.955)): C.tour(0, 0, z, [(r0 + .035, 0), (r0 + .035, .07 if m == 'rouille' else .03), (r0 - .035, .07 if m == 'rouille' else .03), (r0 - .035, 0)], m, 56, 'menu', False)
    C.tour(0, 0, -2.2, [(1.0, 0), (.95, .55), (.62, .62), (.55, 1.55), (.80, 1.62), (.80, 1.95)], 'fonte', 26); corps(C, -.6, -.6, -2.2, .6, .6, -.2)
    for k in (-1, 1):
        for x in (-.8, .8): cyl(C, (x - .07, k * 3.6, -1.62), (9, k * 3.6, -1.62), [(0, 0), (.30, 0), (.30, .14), (0, .14)], 'acier_noir', 20, 'menu'); boite(C, x - .16, k * 3.6 - .12, -1.65, x - .11, k * 3.6 + .12, -.2, 'acier_noir'); boite(C, x + .11, k * 3.6 - .12, -1.65, x + .16, k * 3.6 + .12, -.2, 'acier_noir')
        corps(C, -1.0, k * 3.6 - .3, -2.2, 1.0, k * 3.6 + .3, -.2)

    # ---------- the bridge ----------
    C.sol(rect(-1.75, -7.56, 1.75, 7.56), 0, 'platelage', .09, dos='acier_noir'); G = ((-7.56, -5.72), (-3.48, 7.56))
    for k in (-1, 1):
        boite(C, k * 1.60, -7.56, -.27, k * 1.72, 7.56, -.08, 'acier_noir', 'gros')
        for y0, y1 in G:
            boite(C, k * 1.655, y0, 0, k * 1.675, y1, .52, 'acier_noir', 'gros'); boite(C, k * 1.55, y0, .52, k * 1.78, y1, .55, 'acier_noir', 'gros'); corps(C, k * 1.55, y0, 0, k * 1.78, y1, .55)
            for y in np.arange(y0 + .02, y1 + .01, (y1 - y0 - .04) / max(1, round((y1 - y0) / .92))): C.plaque((k * 1.76, y, 0), (k, 0, 0), (0, 0, 1), Polygon([(-.09, 0), (.14, 0), (.02, .52), (-.09, .52)]), .016, 'acier_noir', c='menu', dur=False); C.plaque((k * 1.57, y, 0), (-k, 0, 0), (0, 0, 1), Polygon([(-.09, 0), (.12, 0), (.02, .52), (-.09, .52)]), .016, 'acier_noir', c='menu', dur=False)
            rivets(C, ligne((k * 1.676, y0, .46), (k * 1.676, y1, .46), .26) + ligne((k * 1.676, y0, .06), (k * 1.676, y1, .06), .26), (k, 0, 0), .017); rivets(C, ligne((k * 1.60, y0, .55), (k * 1.60, y1, .55), .36) + ligne((k * 1.73, y0, .55), (k * 1.73, y1, .55), .36), (0, 0, 1), .017)
    for y in np.arange(-7.1, 7.2, 1.18): boite(C, -1.6, y - .05, -.26, 1.6, y + .05, -.09, 'acier_noir')
    voie(C, (0, -7.56), (0, 7.56), .04, False); loco(C); C.poutre((-1.45, -7.0, 0), (-1.45, -7.0, .95), .07, .07, 'acier_noir', 'menu'); C.poutre((-1.45, -7.0, .1), (-1.32, -6.6, 1.15), .04, .05, 'acier_poli', 'menu')

    # ========== the west half, that the mirror gives back in the east ==========
    r0 = C.repere(); D = lambda *p: Polygon(p)
    C.escalier(4.0 * cos(rad(200)), 4.0 * sin(rad(200)), -2.1, 0, 200, 1.7, mat='marche', use=0)
    # two ways over the pit: sleepers towards the flag, steel towards the cab
    q = rect(-6.6, -5.5, -1.74, -3.7).intersection(FOS); C.sol(q, .0, 'traverse', .12, m=1.4); [longue(C, (-6.4, y, -.19), (-1.7, y, -.19), .16, .16, 'acier_noir') for y in (-5.2, -4.0)]
    for i in range(22): x = -6.05 + i * .20; y0 = -5.52 - R.uniform(0, .10) if x > -5.2 else -math.sqrt(max(0, 7.55 ** 2 - x * x)) ; C.poutre((x, max(y0, -5.62), .012), (x, -3.68 + R.uniform(-.04, .06), .012), .185, .05, 'traverse', 'menu', use=.005)
    C.garde((-5.15, -5.50, 0), (-1.95, -5.50, 0), .95, 'vert_sombre', 1.1); C.garde((-6.25, -3.72, 0), (-1.95, -3.72, 0), .95, 'vert_sombre', 1.1)
    q = rect(-6.6, 4.25, -4.28, 5.95).intersection(FOS); C.sol(q, .0, 'tole_striee', .05, dos='acier_noir'); [longue(C, (-6.0, y, -.13), (-1.7, y, -.13), .10, .18, 'acier_noir') for y in (4.35, 5.85)]; C.poutre((-4.3, 4.3, -.1), (-4.3, 4.3, -2.1), .10, .10, 'acier_noir', 'menu'); C.poutre((-4.3, 5.9, -.1), (-4.3, 5.9, -2.1), .10, .10, 'acier_noir', 'menu')
    C.escalier(-4.32, 5.1, 0, 1.55, 0, 1.62, giron=.284, mat='tole_striee', plein=False, limon='vert_sombre', c='menu'); [C.garde((-4.32, y, 0), (-1.78, y, 1.55), .95, 'vert_sombre', .9) for y in (4.27, 5.93)]; C.garde((-6.2, 4.27, 0), (-4.32, 4.27, 0), .95, 'vert_sombre', .95); C.garde((-4.8, 5.93, 0), (-4.32, 5.93, 0), .95, 'vert_sombre', .5)
    # start screens: a flat wagon of timber, a wall of old brick that goes on into the stair
    voie(C, (-13.4, -12.2), (-13.4, 1.0), .02, fin=True)
    for y in (-6.9, -3.1):
        for k in (-1, 1): roue(C, -13.4 + k * .74, y, .50, .46, k, 7, .11, mat='rouille', n=13); boite(C, -13.4 + k * 1.0, y - .16, .36, -13.4 + k * 1.13, y + .16, .66, 'acier_noir'); [C.poutre((-13.4 + k * 1.08, y - .55 + i * .0, .82 - i * .035), (-13.4 + k * 1.08, y + .55, .82 - i * .035), .08, .028, 'acier_noir', 'menu') for i in range(4)]
    for k in (-1, 1):
        longue(C, (-13.4 + k * 1.10, -8.05, .98), (-13.4 + k * 1.10, -1.95, .98), .07, .24, 'rouille')
        for y in (-7.4, -5.9, -4.1, -2.6): boite(C, -13.4 + k * 1.24, y - .05, .95, -13.4 + k * 1.32, y + .05, 2.35, 'acier_noir')
        for y in (-8.05, -1.95): cyl(C, (-13.4 + k * .85, y, 1.0), (-13.4 + k * .85, y + (9 if y > -4 else -9), 1.0), [(.10, 0), (.09, .18), (.055, .18), (.055, .30), (.20, .31), (.20, .335), (0, .35)], 'acier_noir', 14, 'menu')
    C.sol(rect(-14.70, -8.1, -12.10, -1.9), 1.16, 'planches', .07, dur=False); [boite(C, -14.6, y - .06, .86, -12.2, y + .06, 1.10, 'rouille') for y in (-8.0, -5.0, -2.0)]; C.objet('grumes', -13.4, -4.95, 1.16, 90, .93, dur=False); C.cable((-14.68, -6.6, 1.5), (-12.12, -6.6, 1.5), -.85, .014, 'acier_noir', 14); C.cable((-14.68, -3.3, 1.5), (-12.12, -3.3, 1.5), -.85, .014, 'acier_noir', 14); corps(C, -14.7, -8.1, 0, -12.1, -1.9, 2.3)
    M = C.mur((-12.6, .55), (-12.6, 4.9), 2.5, .42, 'brique_s', haut=[(0, 1.7), (.8, 2.45), (2.6, 2.7), (4.35, 2.6)], casse=.18, couronne=2); C.enduit(M, 'd', 'creme_mur' if 'creme_mur' in MAT else 'brique_p', .02, .55, seed=3)
    # stair to the footbridge, brick with worn stone steps
    C.escalier(-13.4, 4.9, 0, 3.3, 90, 1.6, mat='marche', use=0)
    for x, X in ((-14.215, (0, -1, 0)), (-12.585, (0, 1, 0))): s = 1 if X[1] > 0 else -1; q = Polygon([(s * 4.9, 0), (s * 10.6, 0), (s * 10.6, 3.26), (s * 10.3, 3.26)] + [(s * (4.9 + .3 * i), .173 * i - .02) for i in range(17, 0, -1)]); C.plaque((x, 0, 0), X, (0, 0, 1), q.buffer(0), .05, 'brique_s', '', c='gros', dur=False); C.garde((x, 4.95, .12), (x, 10.6, 3.32), .95, 'vert_sombre', 1.15)
    # footbridge: steel, one plate floor, brackets to the wall
    PAS_ = rect(-14.25, 10.6, -12.58, 12.62).union(rect(-12.6, 10.9, -2.3, 12.62)); C.sol(PAS_, 3.3, 'tole_striee', .045, dos='acier_noir'); [longue(C, (-14.2, y, 3.17), (-2.3, y, 3.17), .10, .20, 'vert_sombre') for y in (10.98, 12.4)]; [boite(C, x - .04, 10.95, 3.10, x + .04, 12.6, 3.25, 'vert_sombre') for x in np.arange(-13.9, -2.3, 1.15)]
    for x in (-14.15, -9.9, -6.0): longue(C, (x, 10.98, 3.08), (x, 10.98, 0), .12, .12, 'vert_sombre'); boite(C, x - .16, 10.82, 0, x + .16, 11.14, .05, 'acier_noir'); C.poutre((x, 10.98, 2.35), (x, 11.75, 3.1), .06, .08, 'vert_sombre', 'menu'); corps(C, x - .08, 10.9, 0, x + .08, 11.06, 3.1)
    C.garde((-12.55, 10.95, 3.3), (-2.32, 10.95, 3.3), 1.0, 'vert_sombre', 1.28, barreaux=.0); C.garde((-14.22, 10.62, 3.3), (-14.22, 12.6, 3.3), 1.0, 'vert_sombre', 1.0); [C.plaque(((-12.55 - 2.32) / 2, 10.95, 3.36), (1, 0, 0), (0, 0, 1), rect(-5.1, -.06, 5.1, .06), .012, 'vert_sombre', c='menu', dur=False)]
    # partition in the shed, stands, boiler or tank
    M = C.mur((-6.0, 9.2), (-6.0, 10.75), 2.55, .34, 'brique_p', casse=0, dos='brique_p'); boite(C, -6.22, 9.15, 2.55, -5.78, 10.8, 2.63, 'margelle')
    for y in (7.75, 10.35):
        for k in (-1, 1): C.poutre((-9.9 + k * .78, y, 0), (-9.9 + k * .34, y, .66), .14, .14, 'traverse', 'menu', use=.008)
        C.poutre((-9.9 - .85, y, .62), (-9.9 + .85, y, .62), .20, .18, 'traverse', 'menu', use=.01)
    voie(C, (-9.9, 7.0), (-9.9, 12.2), -.035, False); voie(C, (-6.0 - 1.35, 7.0), (-6.0 - 1.35, 8.6), -.035, False) if False else None
    corps(C, -10.75, 7.3, 0, -9.05, 10.9, 2.25)
    # low and high covers of the yard
    for i in range(4): [longue(C, (-10.9 + .02 * i, -4.05 + j * .21 + (i % 2) * .05, .20 + i * .17), (-8.3 - .03 * i, -4.05 + j * .21 + (i % 2) * .05, .20 + i * .17), .07, .14, 'rouille' if (i + j) % 3 else 'acier_noir') for j in range(5)]; [C.poutre((x, -4.2, .30 + i * .17), (x, -3.05, .30 + i * .17), .10, .05, 'traverse', 'menu', use=.006) for x in (-10.4, -8.8)]
    [C.poutre((x, -4.25, .06), (x, -3.0, .06), .22, .14, 'traverse', 'menu', use=.01) for x in (-10.4, -8.8)]; corps(C, -10.95, -4.15, 0, -8.25, -3.1, .98); boite(C, -10.9, -4.1, .84, -8.3, -3.15, .97, 'rouille')
    d = V(cos(rad(236)), sin(rad(236)), 0); voie(C, (d.x * 8.1, d.y * 8.1), (d.x * 14.9, d.y * 14.9), .02); o = d * 10.9; w = V(-d.y, d.x, 0)
    for k in (-1, 1): C.poutre(o + w * k * .75 + V(0, 0, 0), o + w * k * .75 + V(0, 0, 1.05), .16, .16, 'rouille', 'menu'); C.poutre(o + w * k * .75 + d * 1.1, o + w * k * .75 + V(0, 0, .95), .10, .14, 'rouille', 'menu')
    C.poutre(o - w * 1.25 - d * .06 + V(0, 0, .92), o + w * 1.25 - d * .06 + V(0, 0, .92), .22, .30, 'traverse', 'menu', use=.012); C.poutre(o - w * 1.1 - d * .18 + V(0, 0, .92), o + w * 1.1 - d * .18 + V(0, 0, .92), .04, .16, 'rouge_loco', 'menu')
    a, b = o - w * 1.25, o + w * 1.25; n_ = d * .25; C.dur([[a - n_, b - n_, b - n_ + V(0, 0, 1.08)], [a - n_, b - n_ + V(0, 0, 1.08), a - n_ + V(0, 0, 1.08)], [a + n_, b + n_ + V(0, 0, 1.08), b + n_], [a + n_, a + n_ + V(0, 0, 1.08), b + n_ + V(0, 0, 1.08)], [a - n_ + V(0, 0, 1.08), b - n_ + V(0, 0, 1.08), b + n_ + V(0, 0, 1.08)], [a - n_ + V(0, 0, 1.08), b + n_ + V(0, 0, 1.08), a + n_ + V(0, 0, 1.08)]])
    for i in range(11):                                             # stack of sleepers that shuts the long view of the south
        for j in range(5): C.poutre((-4.95 + j * .27 if i % 2 == 0 else -4.98, -9.52 if i % 2 == 0 else -9.40 + j * .30, .08 + i * .172), (-4.95 + j * .27 if i % 2 == 0 else -3.75, -8.02 if i % 2 == 0 else -9.40 + j * .30, .08 + i * .172), .235, .155, 'traverse', 'menu', use=.012)
    corps(C, -5.05, -9.55, 0, -3.70, -8.0, 1.95)
    # wall of the west, blind arches
    MO = C.mur((-19.25, -12.5), (-19.25, 6.95), 4.0, .5, 'brique_s', dos='', ouv=[surbaisse(u, 2.7, 3.0, .45) for u in (3.4, 7.7, 12.0, 16.3)]); [cintre(C, MO, u, 2.7, 3.0, .45, .28, 'clav_v') for u in (3.4, 7.7, 12.0, 16.3)]; C.plaque(MO['o'] + MO['N'] * .02, MO['X'], MO['Y'], unary_union([surbaisse(u, 2.8, 3.05, .45, 0) for u in (3.4, 7.7, 12.0, 16.3)]), .1, 'brique_m', '', c='gros', dur=False); C.corniche(MO, 3.86, 'd', .08, .16, 'margelle'); C.corniche(MO, 3.60, 'd', .035, .10, 'brique_v')
    # the great doors that stand open
    def vantail(x, y, d, l=1.62, h=4.25):
        X = V(cos(rad(d)), sin(rad(d)), 0); q = rect(0, .06, l, h); fen = [rect(.14 + i * .47, h - 1.15, .14 + i * .47 + .40, h - .62) for i in range(3)] + [rect(.14 + i * .47, h - .56, .14 + i * .47 + .40, h - .12) for i in range(3)]; C.plaque((x, y, 0), X, (0, 0, 1), q.difference(unary_union(fen)), .055, 'bois_porte'); N_ = X.cross(V(0, 0, 1)); f = lambda u, v, e=0: V(x, y, 0) + X * u + V(0, 0, v) + N_ * e
        for e in (-.045, .045): [C.poutre(f(0, v, e), f(l, v, e), .035, .20, 'bois_porte', 'menu', use=.004) for v in (.45, 1.75, 2.95)]; C.poutre(f(.05, .55, e), f(l - .05, 1.65, e), .035, .16, 'bois_porte', 'menu', use=.004); C.poutre(f(.05, 1.85, e), f(l - .05, 2.85, e), .035, .16, 'bois_porte', 'menu', use=.004)
        for v in (.45, 2.95): C.poutre(f(-.10, v, .072), f(l * .8, v, .072), .012, .07, 'acier_noir', 'menu')
        for i, k in enumerate(fen):
            if (i * 7 + int(abs(x) * 10)) % 5 < 3: C.plaque((x, y, 0), X, (0, 0, 1), k, .006, 'verre_sale', c='verre', dur=False)
        C.poutre(f(l - .06, .02, .09), f(l - .06, 1.0, .09), .02, .02, 'acier_noir', 'menu')
    vantail(-11.52, 6.88, -97); vantail(-8.28, 6.88, -80); vantail(-7.32, 6.88, -103); C.plaque((-5.1, 7.62, 0), (1, .05, 0), (0, .10, 1), rect(-.8, .0, .8, 4.1), .06, 'bois_porte'); 
    # sand tower west (its twin in the east: the water crane is dressed later)
    C.tour(-10.6, -10.6, -.1, [(1.0, 0), (1.0, .35), (.94, .40), (.94, 1.95), (1.02, 2.0), (1.02, 2.18), (0, 2.18)], 'brique_s', 26); corps(C, -11.4, -11.4, 0, -9.8, -9.8, 5)
    [C.sol(rect(-14.2, 7.0 + i * 1.5, -12.6, 10.58), .8 + i * .82, 'margelle', .02) if False else C.dur([[(-14.15, 7.0 + i * 1.5, .8 + i * .82), (-12.65, 7.0 + i * 1.5, .8 + i * .82), (-12.65, 10.55, .8 + i * .82)], [(-14.15, 7.0 + i * 1.5, .8 + i * .82), (-12.65, 10.55, .8 + i * .82), (-14.15, 10.55, .8 + i * .82)]]) for i in range(3)]; C.lampe(-14.6, 9.3, 5.05, (1, .60, .28), 620, .1); C.lampe(-9.9, 9.3, 5.05, (1, .60, .28), 620, .1); C.lampe(-7.1, 2.6, -.62, (1, .72, .44), 210, .06); C.lampe(-18.2, 1.2, 2.55, (1, .66, .36), 240, .07); C.lampe(-5.4, 8.9, 4.7, (1, .64, .34), 420, .15); C.lampe(-17.0, 10.0, 3.1, (1, .74, .52), 260, .3); C.lampe(-7.4, 11.2, 2.4, (1, .74, .52), 240, .3); C.lampe(-10.6, 11.6, 5.6, (1, .72, .48), 260, .3); C.lampe(-4.0, 0.6, -.75, (1, .80, .62), 170, .3); C.lampe(-2.9, -5.9, -.6, (.80, .82, 1), 90, .3); C.lampe(-3.4, 6.9, -.8, (1, .78, .56), 110, .3)
    C.miroir(r0)

    # ---------- the long walls, in one piece ----------
    u = lambda x: x + 19.25; b45 = lambda s: [porte(u(s * 15.3), 5.7, 4.7), surbaisse(u(s * 9.9), 3.3, 4.8, .5), surbaisse(u(s * 6.0), 2.7, 4.8, .45)]
    F = C.mur((-19.25, 7.2), (19.25, 7.2), 6.32, .6, 'brique_v', dos='brique_p', tranche='brique_v', ouv=b45(-1) + b45(1) + [porte(u(0), 7.5, 5.1)]); [cintre(C, F, u(s * x), l, 4.8, f_, .36, 'clav_b', .035, 'dg') for s in (-1, 1) for x, l, f_ in ((9.9, 3.3, .5), (6.0, 2.7, .45))]; C.corniche(F, 5.98, 'd', .13, .13, 'brique_v'); C.corniche(F, 5.72, 'd', .07, .12, 'brique_b')
    [boite(C, x - .11, 6.77, 5.83, x + .11, 6.9, 5.98, 'brique_v') for x in np.arange(-18.8, 18.9, .47)]
    for x, l, z in ((-15.3, 6.1, 4.7), (15.3, 6.1, 4.7), (0, 8.1, 5.1)): [boite(C, x - l / 2, y - .10, z, x + l / 2, y + .10, z + .03, 'acier_noir', 'gros') for y in (6.99, 7.41)]; boite(C, x - l / 2, 6.86, z + .03, x + l / 2, 6.885, z + .42, 'acier_noir', 'gros'); boite(C, x - l / 2, 6.80, z + .42, x + l / 2, 6.90, z + .45, 'acier_noir'); rivets(C, ligne((x - l / 2, 6.86, z + .10), (x + l / 2, 6.86, z + .10), .20) + ligne((x - l / 2, 6.86, z + .36), (x + l / 2, 6.86, z + .36), .20), (0, -1, 0), .02)
    for x in (-3.75, 3.75, -4.65, 4.65, -7.35, 7.35, -8.25, 8.25, -11.55, 11.55, -12.45, 12.45): C.plaque((x + (.03 if (x < 0) == (abs(x) in (4.65, 8.25, 12.45)) else -.03) * 0, 6.93, .75), (1, 0, 0), (0, 0, 1), rect(-.10, -.75, .10, .75), .10, 'margelle', c='menu', dur=False)      # stone guards at the foot of the piers
    fh = [(s * x, z) for s in (-1, 1) for x, z in ()]; hautes = [fenetre(u(x), 3.0, 4.15, 1.75) for x in (-16.4, -11.8, -7.2, 7.2, 11.8, 16.4)]; basses = [fenetre(u(x), 2.2, 1.05, 1.6) for x in (-16.4, -9.9, -5.0, 5.0, 9.9, 16.4)]; mil = [fenetre(u(0), 3.4, 4.3, 1.3)]
    B = C.mur((-19.25, 12.87), (19.25, 12.87), 6.32, .5, 'brique_p', dos='', tranche='brique_p', ouv=hautes + basses + mil)
    for q in hautes + basses + mil:                                 # steel windows, some panes gone
        x0, y0, x1, y1 = q.bounds; nx, ny = round((x1 - x0) / .5), round((y1 - y0) / .44); P0 = lambda a, b, y=12.85: V(a - 19.25, y, b); [C.poutre(P0(x0 + (x1 - x0) * i / nx, y0), P0(x0 + (x1 - x0) * i / nx, y1), .045 if i in (0, nx) else .026, .05, 'vert_sombre', 'menu') for i in range(nx + 1)]; [C.poutre(P0(x0, y0 + (y1 - y0) * j / ny), P0(x1, y0 + (y1 - y0) * j / ny), .05, .045 if j in (0, ny) else .026, 'vert_sombre', 'menu') for j in range(ny + 1)]
        C.plaque((x0 / 2 + x1 / 2 - 19.25, 12.72, y0 - .03), (1, 0, 0), (0, 0, 1), rect(-(x1 - x0) / 2 - .08, -.04, (x1 - x0) / 2 + .08, .03), .30, 'margelle', c='menu', dur=False)
        for i in range(nx):
            for j in range(ny):
                k = rect(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, x0 + (x1 - x0) * (i + 1) / nx, y0 + (y1 - y0) * (j + 1) / ny); t = R.random()
                if t < .16: continue
                if t < .34: k = k.difference(tache(*[R.uniform(a, b) for a, b in ((k.bounds[0], k.bounds[2]), (k.bounds[1], k.bounds[3]))], .20, R, .9, 11))
                C.plaque((-19.25, 12.85, 0), (1, 0, 0), (0, 0, 1), k, .0, 'verre_sale', dos='', c='verre', dur=False)
    C.enduit(B, 'd', 'vert_bas', .012, .13, r=(.16, .50), zone=rect(0, 0, 38.5, 1.0), seed=5); C.enduit(F, 'g', 'vert_bas', .012, .13, r=(.16, .50), zone=rect(0, 0, 38.5, 1.0), seed=6)
    for s in (-1, 1): C.mur((-19.25, 6.9), (-19.25, 13.1), 6.3, .5, 'brique_p', haut=[(0, 6.3), (2.95, 7.85), (6.2, 6.3)], dos='') if s < 0 else C.mur((19.25, 13.1), (19.25, 6.9), 6.3, .5, 'brique_p', haut=[(0, 6.3), (3.25, 7.85), (6.2, 6.3)], dos='')
    gx = (13.4, 8.1); lg = (3.8, 3.3); v = lambda x: 19.25 - x
    S = C.mur((19.25, -12.25), (-19.25, -12.25), 3.25, .5, 'brique_s', dos='brique_s', ouv=[rect(v(s * x) - l / 2, -1, v(s * x) + l / 2, 9) for s in (-1, 1) for x, l in zip(gx, lg)] + [surbaisse(v(x), 2.4, 2.5, .4) for x in (-4.4, 0, 4.4)]); [cintre(C, S, v(x), 2.4, 2.5, .4, .26, 'clav_v') for x in (-4.4, 0, 4.4)]; C.plaque(S['o'] + S['N'] * .02, S['X'], S['Y'], unary_union([surbaisse(v(x), 2.5, 2.55, .4, 0) for x in (-4.4, 0, 4.4)]), .1, 'brique_m', c='gros', dur=False); C.corniche(S, 3.10, 'dg', .07, .15, 'margelle')
    for s in (-1, 1):
        for x, l in zip(gx, lg):
            for k in (-1, 1): boite(C, s * x + k * (l / 2 + .28) - .30, -12.56, 0, s * x + k * (l / 2 + .28) + .30, -11.94, 3.7, 'brique_v', 'gros', True); boite(C, s * x + k * (l / 2 + .28) - .37, -12.63, 3.7, s * x + k * (l / 2 + .28) + .37, -11.87, 3.86, 'margelle')
            for k in (-1, 1):                                       # iron gates: sheet below, bars above
                g = V(s * x + k * (l / 2 - .03), -12.30, 0); a = rad(0 if k > 0 else 180) + rad((14 if x < 10 else 62) * k * (1 if s * k < 0 else .1)); X = V(-cos(a) * 1 if k > 0 else cos(a) * -1, sin(a) * -1 if False else -abs(sin(a)), 0).normalized(); X = V(-k * abs(X.x), X.y, 0).normalized(); w_ = l / 2 - .08; f = lambda uu, vv: g + X * uu + V(0, 0, vv)
                C.plaque(g + V(0, 0, .1), X, (0, 0, 1), rect(0, 0, w_, 1.0), .012, 'rouille', c='menu', dur=False); [C.poutre(f(0, z), f(w_, z), .045, .045, 'acier_noir', 'menu') for z in (.10, 1.12, 2.35, 2.75)]; [C.poutre(f(t, 1.1), f(t, 2.98 + .10 * (i % 2)), .022, .022, 'acier_noir', 'menu') for i, t in enumerate(np.arange(.08, w_, .135))]; [C.poutre(f(t, .1), f(t, 2.8), .05, .05, 'acier_noir', 'menu') for t in (0, w_)]
    # ---------- roof: trusses, purlins, sheets with holes, long skylight ----------
    ze, zr, y0, ym, y1 = 6.28, 7.98, 6.5, 9.86, 13.2; TX = (-18.7, -14.4, -10.0, -5.6, -2.42, 2.42, 5.6, 10.0, 14.4, 18.7); LP = math.hypot(ym - y0, zr - ze)
    trS = unary_union([rect(TX[i] + 19.4 + .10, 1.95, TX[i + 1] + 19.4 - .10, 3.30) for i in range(9)] + [trou(q + 19.4, w_, t, e) for q, w_, t, e in ((-16.2, .9, .55, 1), (-7.6, 1.1, .8, 2), (3.8, .8, .5, 3), (12.4, 1.0, .75, 4), (16.6, .7, .4, 5))]); trN = unary_union([trou(q + 19.4, w_, t, e) for q, w_, t, e in ((-13.0, 1.6, .6, 7), (-3.0, 2.2, .5, 8), (7.7, 1.2, .8, 9), (17.0, 2.3, .5, 10))])
    C.toit((-19.4, y0, ze), (19.4, y0, ze), (19.4, ym, zr), (-19.4, ym, zr), 'tole_toit', .035, trS, 0, 'planches', 'tole_toit', False, 0, 0); C.toit((19.4, y1, ze), (-19.4, y1, ze), (-19.4, ym, zr), (19.4, ym, zr), 'tole_toit', .035, trN, 0, 'planches', 'tole_toit', False, 0, 0); longue(C, (-19.4, ym, zr + .03), (19.4, ym, zr + .03), .34, .06, 'tole_toit')
    pS = lambda x, w_, e=0.: V(x, y0 + (ym - y0) * w_ / LP, ze + (zr - ze) * w_ / LP + e); pN = lambda x, w_, e=0.: V(x, y1 + (ym - y1) * w_ / LP, ze + (zr - ze) * w_ / LP + e)
    for f in (pS, pN):
        for w_ in (.25, 1.2, 1.92, 3.34) if f is pS else (.25, 1.25, 2.25, 3.4): longue(C, f(-19.2, w_, -.10), f(19.2, w_, -.10), .09, .14, 'planches', 3.2)
    for x in TX:
        A_, B_, T_ = V(x, 7.0, 6.22), V(x, 12.9, 6.22), V(x, ym, zr - .22); longue(C, A_, B_, .09, .13, 'vert_sombre'); longue(C, V(x, y0 + .2, ze - .08), T_, .10, .14, 'vert_sombre'); longue(C, V(x, y1 - .2, ze - .08), T_, .10, .14, 'vert_sombre'); C.poutre(V(x, ym, 6.2), T_, .07, .07, 'vert_sombre', 'menu')
        for s in (-1, 1): m = V(x, ym + s * 1.55, 7.02); C.poutre(m, V(x, ym + s * 1.55, 6.22), .05, .05, 'vert_sombre', 'menu'); C.poutre(m, V(x, ym, 6.25), .05, .06, 'vert_sombre', 'menu'); C.plaque((x, ym + s * 1.55, 7.0), (0, 1, 0), (0, 0, 1), Point(0, 0).buffer(.15, 3), .11, 'vert_sombre', c='menu', dur=False)
        C.plaque((x, ym, 6.25), (0, 1, 0), (0, 0, 1), Point(0, 0).buffer(.18, 3), .11, 'vert_sombre', c='menu', dur=False)
    for i in range(9):                                              # skylight: bars, dirty panes, some gone
        a, b = TX[i] + .10, TX[i + 1] - .10; m = max(2, round((b - a) / .55))
        for j in range(m + 1): t = a + (b - a) * j / m; C.poutre(pS(t, 1.93), pS(t, 3.32), .03, .04, 'vert_sombre', 'menu')
        for j in range(m):
            if R.random() < .72: p = [pS(a + (b - a) * j / m, 1.95, .02), pS(a + (b - a) * (j + 1) / m, 1.95, .02), pS(a + (b - a) * (j + 1) / m, 3.3, .02), pS(a + (b - a) * j / m, 3.3, .02)]; C.tri([[p[0], p[1], p[2]], [p[0], p[2], p[3]]], 'verre_sale', None, 'verre')
    for x in (-14.6, -9.9, 9.9, 14.6): lampe_atelier(C, x, 9.3, 5.15, 6.2, 0)
    C.lampes = [q for q in C.lampes if q[4] > 0]

    # ---------- control cabin over the middle, on two brick piers ----------
    CA = 'lambris'; C.sol(rect(-2.32, 8.82, 2.32, 12.62), 3.3, 'planches', .10, dos='planches'); [longue(C, (x, 8.84, 3.14), (x, 12.6, 3.14), .12, .20, 'vert_sombre') for x in (-2.2, -.75, .75, 2.2)]; [longue(C, (-2.32, y, 3.02), (2.32, y, 3.02), .12, .14, 'vert_sombre') for y in (8.95, 11.0)]
    for k in (-1, 1): boite(C, k * 2.05 - .27, 8.86, 0, k * 2.05 + .27, 9.40, 2.95, 'brique_v', 'gros', True); boite(C, k * 2.05 - .34, 8.79, 2.80, k * 2.05 + .34, 9.47, 2.95, 'margelle'); longue(C, (k * 2.05, 11.0, 2.95), (k * 2.05, 11.0, 0), .14, .14, 'vert_sombre'); corps(C, k * 2.05 - .1, 10.9, 0, k * 2.05 + .1, 11.1, 2.95)
    def pan(a, b, trous=()):
        """A side of the cabin: boards below, windows above, posts."""
        a, b = V(*a, 3.3), V(*b, 3.3); L = (b - a).length; X = (b - a) / L; C.plaque(a, X, (0, 0, 1), rect(0, 0, L, .92).union(rect(0, 2.12, L, 2.46)), .07, CA); m = max(2, round(L / .78)); f = lambda uu, vv: a + X * uu + V(0, 0, vv); [C.poutre(f(L * i / m, .9), f(L * i / m, 2.14), .055, .06, 'vert_sombre', 'menu') for i in range(m + 1)]; C.poutre(f(0, .94), f(L, .94), .14, .05, 'vert_sombre', 'menu'); C.poutre(f(0, 1.62), f(L, 1.62), .03, .03, 'vert_sombre', 'menu')
        for i in range(m):
            for v0, v1 in ((.96, 1.61), (1.63, 2.12)):
                t = R.random()
                if t < .22: continue
                k = rect(L * i / m, v0, L * (i + 1) / m, v1); k = k.difference(tache(R.uniform(k.bounds[0], k.bounds[2]), R.uniform(v0, v1), .24, R, .9, 11)) if t < .45 else k; C.plaque(a, X, (0, 0, 1), k, 0, 'verre_sale', dos='', c='verre', dur=False)
    pan((-2.30, 8.85), (2.30, 8.85)); [pan((k * 2.30, 10.88), (k * 2.30, 8.85)) if k < 0 else pan((2.30, 8.85), (2.30, 10.88)) for k in (-1, 1)]
    for k in (-1, 1): boite(C, k * 2.30 - .035, 10.88, 5.42, k * 2.30 + .035, 12.62, 5.76, CA, 'gros'); boite(C, k * 2.30 - .05, 10.84, 3.3, k * 2.30 + .05, 10.94, 5.45, 'vert_sombre', 'menu'); X = V(k * .35, -1, 0).normalized(); C.plaque((k * 2.36, 10.86, 3.33), X, (0, 0, 1), rect(0, 0, .78, 2.05).difference(rect(.12, 1.05, .66, 1.9)), .04, CA, c='menu', dur=False)
    C.sol(rect(-2.55, 8.60, 2.55, 12.62), 5.84, 'tole_toit', .06, dos='planches', dur=False); [C.poutre((x, 8.62, 5.74), (x, 12.6, 5.74), .07, .10, 'planches', 'menu') for x in np.arange(-2.2, 2.3, .88)]
    # inside: the levers, the desk, the stove, the clock
    boite(C, -1.5, 9.02, 3.3, 1.5, 9.50, 3.72, 'acier_noir', 'menu', True)
    for i in range(9): x = -1.28 + i * .32; e = .16 if i in (2, 5, 6) else -.05; C.poutre((x, 9.28, 3.70), (x, 9.26 + e, 4.55), .022, .05, 'acier_poli', 'menu'); C.poutre((x, 9.26 + e, 4.55), (x, 9.255 + e * 1.12, 4.72), .032, .036, 'rouge_loco' if i % 3 == 0 else 'creme', 'menu')
    C.objet('d_poele', 1.75, 10.35, 3.3, -90); C.tuyau([(1.75, 10.35, 4.05), (1.75, 10.35, 5.9), (1.75, 10.35, 6.4)], .06, 'acier_noir', 9, 'menu'); C.tour(-.9, 10.0, 3.3, [(.20, 0), (.19, .02), (.03, .05), (.03, .56), (.10, .60), (.19, .62), (.20, .66), (.17, .68), (0, .68)], 'planches', 18, 'menu', False); C.objet('d_table_g', -1.85, 9.95, 3.3, 90); panneau(C, 'horloge', (0, 12.60, 5.05), (-1, 0, 0), .44) if False else panneau(C, 'horloge', (0, 8.895, 5.60), (-1, 0, 0), .30)
    lampe_atelier(C, 0, 10.7, 4.95, 5.75, 0); C.lampe(0, 10.7, 4.86, (1, .76, .50), 330, .08); 
    # the end of the middle track: stop, red lamp, switch cupboards
    voie(C, (0, 7.6), (0, 11.0), -.035, False); boite(C, -1.15, 11.55, 0, 1.15, 12.35, 1.0, 'brique_v', 'gros', True, 'margelle'); C.poutre((-1.25, 11.45, .95), (1.25, 11.45, .95), .24, .30, 'traverse', 'menu', use=.012); C.poutre((-1.15, 11.30, .95), (1.15, 11.30, .95), .05, .15, 'rouge_loco', 'menu'); C.tour(0, 11.95, 1.0, [(.09, 0), (.09, .06), (.07, .08), (.07, .22), (.09, .24), (.02, .32), (0, .33)], 'acier_noir', 10, 'menu', False); C.tour(0, 11.95, 1.085, [(.075, 0), (.075, .12)], 'lanterne_rouge', 10, 'menu', False); C.lampe(0, 11.75, 1.25, (1, .12, .06), 30, .06); C.lampe(0, 9.9, 2.5, (1, .74, .50), 200, .3)
    for x in (-.78, .78): boite(C, x - .72, 12.10, 1.0, x + .72, 12.60, 2.55, 'vert_bas', 'gros', True); [C.poutre((x + e, 12.09, 1.1), (x + e, 12.09, 2.45), .015, .015, 'acier_noir', 'menu') for e in (-.68, 0, .68)]; panneau(C, 'danger', (x + .34, 12.095, 2.1), (1, 0, 0), .34)

    # ---------- coal stage of the south ----------
    C.plaque((0, -10.85, .8), (1, 0, 0), (0, 1, 0), rect(-3, -1.16, 3, 1.16), 1.6, 'paves', '', 'brique_s'); boite(C, -3.05, -9.76, 1.50, 3.05, -9.62, 1.63, 'margelle', 'gros')
    for k in (-1, 1):
        X = (k, 0, 0); C.plaque((0, -10.85, 0), X, (0, 0, 1), Polygon([(3.0, -.05), (6.5, -.05), (6.5, .02), (3.0, 1.6)]), 2.32, 'brique_s', 'brique_s', 'paves')
        for x0_, x1_ in ((.75, 2.9),): [C.poutre((k * x0_, -9.86, 1.74 + i * .25), (k * x1_, -9.86, 1.74 + i * .25), .10, .24, 'traverse', 'menu', use=.012) for i in range(4)]; [boite(C, k * x - .05, -9.98, 1.6, k * x + .05, -9.74, 2.66, 'rouille') for x in (.80, 1.85, 2.85)]; corps(C, k * x0_, -9.94, 1.6, k * x1_, -9.78, 2.62)
        C.poutre((k * 2.9, -11.98, 1.75), (k * .2, -11.98, 1.75), .10, .28, 'traverse', 'menu', use=.012)
    C.gravats(1.35, -11.2, 1.15, .75, 60, ('charbon',), (.05, .20), 1.6, 'charbon'); C.gravats(-1.75, -11.45, .85, .5, 36, ('charbon',), (.05, .18), 1.6, 'charbon')
    C.tour(-.15, -11.35, 1.6, [(.16, 0), (.13, .1), (.10, 2.2), (.10, 3.0), (0, 3.05)], 'vert_sombre', 12, 'menu', False); longue(C, (-.15, -11.35, 4.35), (.9, -9.3, 4.95), .10, .14, 'vert_sombre'); C.poutre((-.15, -11.35, 3.5), (.55, -9.95, 4.62), .06, .08, 'vert_sombre', 'menu'); C.cable((.88, -9.35, 4.88), (.88, -9.35, 3.0), 0, .010, 'acier_noir', 2); C.tour(.88, -9.35, 2.62, [(.20, 0), (.27, .08), (.29, .36), (.27, .38), (.18, .08), (0, .06)], 'rouille', 14, 'menu', False); C.poutre((.62, -9.35, 2.95), (1.14, -9.35, 2.95), .03, .03, 'acier_noir', 'menu')

    # ---------- west and east dressed each in its own way ----------
    C.tour(-10.6, -10.6, 2.05, [(.92, 0), (.92, .06), (.86, .08), (.86, 2.6), (.92, 2.62), (.92, 2.68), (.62, 3.05), (.20, 3.25), (0, 3.26)], 'rouille', 26, 'gros', False); [C.tour(-10.6, -10.6, z, [(.86, 0), (.885, .01), (.885, .07), (.86, .08)], 'acier_noir', 26, 'menu', False) for z in (2.9, 3.7, 4.5)]; [C.poutre((-9.69, -10.6 + e, .1), (-9.69, -10.6 + e, 5.0), .03, .05, 'acier_noir', 'menu') for e in (-.2, .2)]; [C.poutre((-9.69, -10.8, z), (-9.69, -10.4, z), .024, .024, 'acier_noir', 'menu') for z in np.arange(.4, 4.9, .3)]
    C.tuyau([(-10.1, -9.85, 3.6), (-9.75, -9.3, 3.2), (-9.6, -9.05, 2.6)], .09, 'rouille', 10, 'menu')
    C.tour(10.6, -10.6, 2.05, [(.52, 0), (.46, .10), (.40, .30), (.40, 1.9), (.50, 1.95), (.50, 2.1), (.30, 2.3), (.30, 2.5), (0, 2.52)], 'vert_sombre', 24, 'gros', False); C.tuyau([(10.6, -10.6, 4.25), (9.4, -9.55, 4.40), (8.3, -8.6, 4.36), (8.05, -8.38, 4.18), (8.0, -8.34, 3.5)], .115, 'vert_sombre', 12, 'menu'); C.poutre((10.6, -10.6, 4.9), (8.4, -8.68, 4.45), .03, .03, 'acier_noir', 'menu'); C.tour(8.0, -8.34, 2.75, [(.10, 0), (.13, .02), (.12, .76)], 'noir_mat', 12, 'menu', False); volant(C, (10.2, -10.1, 3.2), (-.65, .76, 0), .24, 'rouge_loco')
    # west stall: a boiler with its tubes; east stall: a riveted tank
    x, y, z = -9.9, 9.1, 1.50; cyl(C, (x, 7.32, z), (x, 99, z), [(.76, 0), (.80, .02), (.80, 3.52), (.76, 3.55)], 'rouille', 28); cyl(C, (x, 7.32, z), (x, -99, z), [(.77, 0), (.70, -.06), (0, -.06)], 'acier_noir', 26, 'menu'); cyl(C, (x, 10.86, z), (x, 99, z), [(.77, 0), (.60, .10), (0, .17)], 'rouille', 26, 'menu'); [cyl(C, (x, q, z), (x, 99, z), [(.80, 0), (.82, .01), (.82, .09), (.80, .10)], 'acier_noir', 28, 'menu') for q in (7.35, 8.5, 9.65, 10.72)]
    for i in range(-4, 5):
        for j in range(-4, 5):
            q = (i + (j % 2) * .5) * .150, j * .130
            if math.hypot(*q) < .62: cyl(C, (x + q[0], 7.40, z + q[1]), (x + q[0], -99, z + q[1]), [(.052, 0), (.052, .06), (.032, .06)], 'rouille', 6, 'menu')
    rivets(C, [(x + sin(a) * .802, q, z + cos(a) * .802) for q in (7.40, 10.78) for a in np.arange(0, 6.28, .26)], (0, 0, 1), .02, 'rouille'); panneau(C, 'craie', (x + .83, 9.2, 1.55), (0, 1, 0), 1.5, alpha=True) if False else None
    x = 9.9; q = Polygon([(-.80, .15), (-.65, 0), (.65, 0), (.80, .15), (.80, 1.40), (.65, 1.55), (-.65, 1.55), (-.80, 1.40)]); C.plaque((x, 9.1, .73), (1, 0, 0), (0, 0, 1), q, 3.55, 'vert_bas', 'vert_bas', 'vert_bas', dur=False); [C.plaque((x, y, .73), (1, 0, 0), (0, 0, 1), q.buffer(.025, join_style=2).difference(q.buffer(-.02)), .08, 'acier_noir', c='menu', dur=False) for y in (7.36, 8.5, 9.7, 10.84)]; C.tour(x, 9.1, 2.26, [(.30, 0), (.30, .10), (.33, .11), (.33, .14), (0, .16)], 'acier_noir', 18, 'menu', False); panneau(C, 'craie', (x - .815, 9.05, 1.62), (0, -1, 0), 1.5, alpha=True); rivets(C, [(x - .80, y, z) for y in np.arange(7.5, 10.8, .16) for z in (.95, 2.06)], (-1, 0, 0), .018)
    ob = C.objet; O_ = lambda n, *a, **k: C.modele(f'{O}/modeles/{n}/{n}.gltf', *a, **k)
    etabli(C, -17.0, 12.18, 2.4); ob('d_perceuse', -18.4, 9.6, .0, 90, 1.5); ob('touret', -16.9, 7.9, 0, 0); ob('d_servante', -7.9, 11.9, 0, 175); ob('d_boite_outils', -10.9, 11.6, 0, 30); ob('d_seau', -11.4, 8.6, 0, 0, dur=False); ob('d_fut', -3.4, 12.0, 0, 0); ob('jantes', -7.0, 7.95, 0, 0) if False else None
    etabli(C, 17.0, 12.18, 2.4); ob('d_rayon_c', 18.55, 9.4, 0, -90); ob('d_rack', 15.0, 12.25, 0, 180); ob('d_chariot', 15.4, 9.2, 0, -30); ob('caisse_b', 4.5, 11.9, 0, 90); ob('d_caisse_b', 4.5, 11.95, .6, 82, dur=False); 
    ob('d_chariot', -15.4, 9.4, 0, 35); ob('d_fut', -15.9, 11.6, 0, 0); ob('d_fut', -15.3, 11.9, 0, 50); ob('d_rack', -4.4, 12.2, 0, 180)
    # wheel sets waiting on the track of the second stall
    for x, y in ((-5.0, 8.55), (5.2, 8.6)):
        k0 = 1
        for k in (-1, 1): roue(C, x + k * .74 * .82, y, .66, .62, k, 8, .11, mat='rouille', n=16)
        cyl(C, (x - .75, y, .66), (x + 9, y, .66), [(0, 0), (.075, 0), (.075, 1.5), (0, 1.5)], 'acier_noir', 12, 'menu'); corps(C, x - .72, y - .55, 0, x + .72, y + .55, 1.28); C.poutre((x - .9, y - .62, .05), (x + .9, y - .62, .05), .12, .10, 'traverse', 'menu', use=.01)
    # chain hoist over the boiler
    for x in (-9.9, 9.9): longue(C, (x, 7.6, 5.98), (x, 12.4, 5.98), .12, .22, 'vert_sombre'); cyl(C, (x, 8.95, 5.70), (x, 99, 5.70), [(0, 0), (.13, .01), (.15, .04), (.15, .46), (.13, .49), (0, .50)], 'fonte', 14, 'menu'); boite(C, x - .05, 9.02, 5.60, x + .05, 9.38, 5.96, 'acier_noir')
    for x, z in ((-9.9, 2.6), (9.9, 3.4)):
        for i in range(int((5.4 - z) / .115)): cyl(C, (x - .010, 9.2, 5.4 - i * .115), (x + (9 if i % 2 else 0), 9.2 + (0 if i % 2 else 9), 5.4 - i * .115), [(.040, 0), (.040, .020), (.020, .020)], 'acier_noir', 5, 'menu')
        cyl(C, (x - .03, 9.2, z - .06), (x + 9, 9.2, z - .06), [(.055, 0), (.085, 0), (.085, .05), (.055, .05), (.055, 0)], 'acier_noir', 12, 'menu', a0=-60, a1=210)
    # yard: drums, crates, barrow, bench, lamp posts, hand cart
    ob('fut', -11.2, -6.6, 0, 20); ob('fut', -10.55, -6.35, 0, 70); ob('fut', -10.95, -5.95, 0, 0); ob('d_fut', 11.2, -6.5, 0, 0); ob('fut', 10.55, -6.3, 0, 100); ob('fut', 11.0, -5.85, 0, 40); ob('caisse', -8.9, 3.45, 0, 12, 1.1); ob('caisse_b', -8.75, 4.2, 0, 96, 1.0); ob('d_caisse_b', -8.95, 3.5, .66, 40, .9, dur=False); corps(C, -9.6, 3.1, 0, -8.2, 4.0, 1.02); ob('caisse', 8.9, 3.5, 0, -10, 1.1); ob('caisse', 8.85, 4.15, 0, 6, 1.1); ob('d_caisse_b', 8.9, 3.6, .66, 28, .9, dur=False); corps(C, 8.2, 3.1, 0, 9.6, 4.0, 1.02)
    ob('palettes', -17.9, -7.6, 0, 82); ob('tas_planches', -18.3, 2.8, 0, 90, .9); ob('d_banc', -18.6, -3.0, 0, 90); ob('palettes', 17.7, -8.2, 0, 95); ob('d_banc', 18.6, -3.0, 0, -90); ob('d_fut', 17.9, 4.5, 0, 40); ob('d_fut', 18.4, 4.0, 0, 90); ob('touret', 14.8, 3.2, 0, 0); ob('pneu', 14.75, 3.3, .68, 0, dur=False) if False else None
    for s in (-1, 1): x = s * 18.95; C.poutre((x, 1.2, 2.9), (s * 18.3, 1.2, 3.05), .04, .04, 'acier_noir', 'menu'); C.tour(s * 18.25, 1.2, 2.72, [(.22, 0), (.20, .05), (.06, .20), (.05, .32), (0, .33)], 'vert_sombre', 14, 'menu', False); C.tour(s * 18.25, 1.2, 2.66, [(0, 0), (.05, .04), (.05, .12)], 'lampe_tiede', 10, 'menu', False)
    for a in (160, 20):
        p = V(cos(rad(a)) * 7.50, sin(rad(a)) * 7.50, -.62); C.tour(p.x, p.y, p.z - .12, [(0, 0), (.055, .03), (.06, .16), (.02, .20)], 'lampe_tiede', 10, 'menu', False); C.tour(p.x, p.y, p.z + .07, [(.09, 0), (.09, .05), (.04, .09), (0, .09)], 'acier_noir', 10, 'menu', False); [C.poutre((p.x + cos(b) * .085, p.y + sin(b) * .085, p.z - .16), (p.x + cos(b) * .085, p.y + sin(b) * .085, p.z + .08), .010, .010, 'acier_noir', 'menu') for b in np.arange(6) * pi / 3]
    # plates, posters, painted letters
    panneau(C, 'depot', (0, 6.86, 5.86 - .52), (1, 0, 0), 5.6, alpha=True) if False else None
    for s in (-1, 1): panneau(C, 'n' + ('1' if s < 0 else '4'), (s * 12.0, 6.885, 5.25), (1, 0, 0), .42); panneau(C, 'n' + ('2' if s < 0 else '3'), (s * 7.8, 6.885, 5.25), (1, 0, 0), .42); panneau(C, 'fumer', (s * 12.0, 6.885, 2.05), (1, 0, 0), .52); panneau(C, 'voies', (s * 4.2, 6.885, 2.1), (1, 0, 0), .60)
    panneau(C, 'valmont', (-18.985, -1.9, 2.35), (0, -1, 0), 1.9) if False else panneau(C, 'valmont', (-18.98, -1.9, 2.3), (0, 1, 0), 1.9); panneau(C, 'valmont', (18.98, -1.9, 2.3), (0, -1, 0), 1.9)
    for k, y, z, t in (('eaux', -5.9, 1.62, .86), ('bal', -4.85, 1.60, .82), ('col', 3.6, 1.62, .86)): panneau(C, k, (-18.93, y, z), (0, 1, 0), t, ep=.002)
    for k, y, z, t in (('col', -5.9, 1.62, .86), ('eaux', -4.85, 1.60, .82), ('bal', 3.6, 1.62, .86)): panneau(C, k, (18.93, y, z), (0, -1, 0), t, ep=.002)
    panneau(C, 'eaux', (-6.6, -11.985, 1.35), (-1, 0, 0), .01) if False else None; panneau(C, 'bal', (4.4, -11.87, 1.3), (-1, 0, 0), .80, ep=.002); panneau(C, 'eaux', (-4.0, -11.87, 1.3), (-1, 0, 0), .80, ep=.002); panneau(C, 'col', (-4.95, -11.87, 1.26), (-1, 0, 0), .80, ep=.002)
    # swallows' nests under the beams
    for x, y in ((-9.6, 7.56), (-9.35, 7.56), (5.6, 7.56), (12.9, 7.56), (-3.2, 7.56), (-2.95, 7.56), (3.4, 12.58)): C.tour(x, y, 5.62 if y < 9 else 6.0, [(.02, 0), (.07, .03), (.095, .09), (.085, .12), (.06, .10)], 'huile', 9, 'menu', False)
    # dirt, coal, weeds
    C.eclats(COUR.intersection(rect(-19, -12, 19, 6.8)), 210, ('ballast', 'charbon', 'ballast', 'brique_s', 'rouille'), .0, (.03, .10)); C.eclats(rect(-19, 7.6, 19, 12.4).difference(DISQ), 90, ('charbon', 'brique_v', 'rouille', 'margelle'), 0, (.02, .07)); C.eclats(Point(0, 0).buffer(7.2), 70, ('charbon', 'margelle', 'rouille'), -2.08, (.03, .10))
    for x, y, r, h, n in ((-11.6, .2, .8, .25, 36), (11.7, 5.2, .7, .22, 30), (-18.0, 6.0, .9, .30, 36), (17.9, -11.2, 1.0, .35, 44)): C.gravats(x, y, r, h, n, ('brique_s', 'brique_v'), fond='ballast', bois=2)
    H = ('herbe', 'seche', 'herbe', 'ortie', 'plante'); C.herbes(rect(-18.9, -11.9, -17.6, 5), 50, H, (.2, .5)); C.herbes(rect(17.6, -11.9, 18.9, 5), 50, H, (.2, .5)); C.herbes(rect(-18.9, -11.95, -6.7, -11.2), 46, H, (.25, .6)); C.herbes(rect(6.7, -11.95, 18.9, -11.2), 46, H, (.25, .6)); C.herbes(rect(-14.6, -8, -12.2, -1.8), 40, ('herbe', 'seche'), (.2, .45)); C.herbes(rect(12.2, -8, 14.6, -1.8), 40, ('herbe', 'seche'), (.2, .45)); C.herbes(COUR.difference(ANNEAU), 210, ('herbe', 'seche', 'seche'), (.10, .28)); C.herbes(FOS.difference(Point(0, 0).buffer(7.0)), 60, ('herbe', 'plante', 'fougere'), (.15, .35), None, -2.12)
    # ---------- beyond the walls: tracks, wagons, signals, poplars, the town ----------
    def fond(x0, y0, x1, y1, p, m, z=-.12):
        X, Y = np.arange(x0, x1 + .1, p), np.arange(y0, y1 + .1, p); T = []
        for i in range(len(X) - 1):
            for j in range(len(Y) - 1): a, b, c, d = (X[i], Y[j], z), (X[i + 1], Y[j], z), (X[i + 1], Y[j + 1], z), (X[i], Y[j + 1], z); T += [[a, b, c], [a, c, d]]
        C.tri(T, m, None, 'menu')
    fond(-44, -36, 44, -12.5, 5.5, 'ballast', -.06); fond(-64, -90, 64, -36, 9., 'herbe_loin', -.2); fond(-64, -36, -44, 36, 9., 'herbe_loin', -.2); fond(44, -36, 64, 36, 9., 'herbe_loin', -.2); fond(-44, -12.5, -19.5, 36, 6., 'herbe_loin', -.12); fond(19.5, -12.5, 44, 36, 6., 'herbe_loin', -.12); fond(-19.5, 13.1, 19.5, 36, 6., 'herbe_loin', -.12)
    for y in (-16.6, -21.4, -26.2): voie(C, (-42, y), (42, y), .0, False, 12.)
    for s in (-1, 1): voie(C, (s * 13.4, -16.0), (s * 13.4, -12.3), .02, True); voie(C, (s * 8.33, -12.35), (s * 11.4, -16.9), .02, True)
    for n in ('arbre_peuplier', 'arbre_hetre', 'arbre_a', 'arbre_erable', 'cheminee', 'entrepot'): C.OBJ['loin ' + n] = (loin(n), np.zeros((0, 3, 3)))
    lo = lambda n, *a: C.objet('loin ' + n, *a, dur=False)
    [wagon(C, x, -21.4, m, h) for x, m, h in ((-24, 'rouille', 2.3), (-15.6, 'rouge_wagon', 2.3), (19.5, 'vert_bas', 2.3), (28, 'rouille', .5))]
    lo('entrepot', -52, -40, 0, 8); lo('cheminee', 12, -52, 0, 0)
    matiere('tuile', None, 2.2, (.42, .34, .32), .95, jeu='clay_roof_tiles_02_d.webp', relief_jeu='clay_roof_tiles_02_n.webp'); matiere('crepi', None, 3., (.62, .52, .42), .95, jeu=GR + 'grey_plaster_02_d.webp', relief_jeu=GR + 'grey_plaster_02_n.webp'); matiere('fenetre_soir', None, 1, emission=(1.5, .82, .30))
    def maison(x, y, l, p, h, d, m='crepi', lu=(0, 3)):
        a = rad(d); X, Y = V(cos(a), sin(a), 0), V(-sin(a), cos(a), 0); q = lambda u, v, z: V(x, y, 0) + X * u + Y * v + V(0, 0, z); hf = h + p * .42; T = []
        for u0, u1, v0, v1 in ((-l / 2, l / 2, -p / 2, -p / 2), (l / 2, l / 2, -p / 2, p / 2), (l / 2, -l / 2, p / 2, p / 2), (-l / 2, -l / 2, p / 2, -p / 2)): T += [[q(u0, v0, -.2), q(u1, v1, -.2), q(u1, v1, h)], [q(u0, v0, -.2), q(u1, v1, h), q(u0, v0, h)]]
        T += [[q(l / 2, -p / 2, h), q(l / 2, p / 2, h), q(l / 2, 0, hf)], [q(-l / 2, p / 2, h), q(-l / 2, -p / 2, h), q(-l / 2, 0, hf)]]; C.tri(T, m, None, 'menu'); e = .35; T = []
        for s_ in (-1, 1): a_, b_, c_, d_ = q(-l / 2 - e, s_ * (p / 2 + e), h - e * .84), q(l / 2 + e, s_ * (p / 2 + e), h - e * .84), q(l / 2 + e, 0, hf + .06), q(-l / 2 - e, 0, hf + .06); T += [[a_, b_, c_], [a_, c_, d_]] if s_ < 0 else [[a_, c_, b_], [a_, d_, c_]]
        C.tri(T, 'tuile', None, 'menu'); o = q(l * .28, p * .12, 0); boite(C, o.x - .35, o.y - .3, h + .2, o.x + .35, o.y + .3, hf + .9, 'brique_s'); n = max(2, int(l / 2.4))
        for s_ in (-1, 1):
            for i in range(n):
                for k in range(2 if h > 5 else 1):
                    u0 = -l / 2 + l * (i + .5) / n; z = h - 1.9 - k * 2.7; a_, b_ = q(u0 - s_ * .0 - .45, s_ * (p / 2 + .02), z), q(u0 + .45, s_ * (p / 2 + .02), z); w_ = V(0, 0, 1.25); t = [[a_, b_, b_ + w_], [a_, b_ + w_, a_ + w_]]; C.tri(t if s_ < 0 else [[p_[0], p_[2], p_[1]] for p_ in t], 'fenetre_soir' if (i * 3 + k + (s_ > 0)) % 5 in lu else 'noir', None, 'menu')
    for a in ((30.5, -8, 9, 7, 6.2, 84, 'crepi'), (32, 3.5, 10, 7.5, 7.4, 92, 'brique_v'), (31, 15, 8, 7, 5.6, 88, 'crepi'), (45, -20, 11, 8, 7.8, 60, 'crepi'), (-31, -4, 10, 7.5, 6.6, 94, 'brique_v'), (-33, 9, 9, 7, 7.6, 86, 'crepi'), (-44, -22, 12, 8, 7.4, 118, 'crepi'), (24, 27, 10, 7.5, 6.4, 6, 'brique_v'), (-20, 29, 11, 7.5, 7.2, -8, 'crepi')): maison(*a)
    for i in range(17):
        x = -78 + i * 9.4
        if x < -37 or x > 17: lo('arbre_peuplier', x + R.uniform(-1, 1), -46 + R.uniform(-1.5, 1.5), -.1, R.uniform(0, 360), R.uniform(.7, 1.0))
    lo('arbre_peuplier', -12.5, -58, -.1, 40, .62); lo('arbre_a', 5.5, -47, -.1, 80, .62)
    for i in range(15): lo(R.choice(('arbre_hetre', 'arbre_a', 'arbre_erable')), -44 + i * 6.4 + R.uniform(-2, 2), 24 + R.uniform(-3, 7), -.1, R.uniform(0, 360), R.uniform(.7, 1.05))
    for s in (-1, 1): [lo(R.choice(('arbre_hetre', 'arbre_a', 'arbre_erable')), s * (26 + R.uniform(0, 9)), -10 + i * 6.5 + R.uniform(-2, 2), -.1, R.uniform(0, 360), R.uniform(.65, 1.)) for i in range(6)]
    for x, y, h in ((-6.4, -18.9, 6.2), (15.6, -18.9, 6.8)):        # signals of our own: a mast, an arm, its lamp
        C.poutre((x, y, 0), (x, y, h), .14, .14, 'acier_noir', 'menu'); C.poutre((x, y + .1, h - .4), (x + 1.5, y + .1, h - .1), .04, .26, 'rouge_loco', 'menu'); C.poutre((x - .3, y - .15, 0), (x - .3, y - .15, h - .6), .03, .03, 'acier_noir', 'menu'); C.tour(x - .22, y + .14, h - .55, [(0, 0), (.09, .01), (.09, .20), (0, .22)], 'lanterne_rouge', 9, 'menu', False)
    for x in (-30, -12, 6, 24): C.poutre((x, -30.5, 0), (x, -30.5, 8.0), .20, .20, 'traverse', 'menu'); [C.poutre((x, -31.3, z), (x, -29.7, z), .08, .08, 'traverse', 'menu') for z in (7.2, 7.7)]
    for a, b in zip((-30, -12, 6), (-12, 6, 24)): [C.cable((a, y, 7.8), (b, y, 7.8), .5, .010, 'noir', 10) for y in (-31.2, -29.8)]

    # ---------- light, air, places ----------
    C.soleil((-.18, -.93, .17), (1, .55, .27), 8.4); C.ciel((.50, .52, .64), (1., .76, .58), 4.2)
    C.masque(lambda P, N, clair: np.clip(lisse(.55, .80, fbm(P[..., 0] * .55, P[..., 1] * .55, P[..., 2] * .55, 5) + .10 * lisse(5.0, 6.4, P[..., 2]) + .20 * lisse(.55, -.02, np.abs(P[..., 2])) * (np.abs(N[..., 2]) < .5) + .10 * (P[..., 2] < -.3) + .05 * (N[..., 2] > .5) + .16 * (N[..., 2] > .5) * np.exp(-(P[..., 0] / 1.1) ** 2)), 0, 1))
    C.air(image='feu', lum=2.0, brume=[.17, .15, .19], chaud=[.70, .32, .12], dens=.010, base=0, fonte=.10, rase=.5, haut=[-.02, .28, .85], sous=[.075, .062, .055], teinte=[.70, .60, .58], mouille=.4, flaques=.1, rais=1.2, plancher=[.10, .09, .095], film=dict(expo=1.50, sat=1.06, ct=.24, froid=[-.004, .0, .010], chaud=[1.07, 1, .89]))
    for s in (-1, 1): [C.lampe(s * x, y, z, c, w, .35) for x, y, z, c, w in ((-15.9, 11.0, 1.7, (1, .78, .56), 150), (-12.6, 8.6, 1.7, (1, .78, .56), 130), (-5.6, 10.6, 1.8, (1, .78, .56), 130), (-15.8, -7.6, 1.9, (1, .80, .66), 120), (-15.9, 3.0, 1.9, (1, .80, .66), 120), (-6.2, -.6, -.9, (1, .80, .64), 120), (-1.8, 11.2, 4.9, (1, .76, .52), 70))]
    C.limites([(-19, -12), (19, -12), (19, 13), (-19, 13)]); C.departs([-17.4, -3, 0, 20], [17.4, -3, 0, 160], [0, -4.6, 0])
    C.priorite += [rect(-14.3, 4.9, -12.5, 12.7), rect(12.5, 4.9, 14.3, 12.7), rect(-14.3, 10.75, 14.3, 12.7), rect(-2.35, 9.35, 2.35, 12.7), rect(-6.3, -5.6, 6.3, -3.6), rect(-1.8, -7.6, 1.8, -3.3), rect(-6.3, 4.2, 6.3, 6.0), rect(-6.6, -12, 6.6, -9.6)]
    for m in ('brique_v', 'brique_p', 'brique_s', 'brique_m', 'vert_bas', 'bois_porte'):
        k = MAT[m]['m']
        for i, (P, U) in enumerate(C.T.get(('gros', m), [])):
            n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); L = np.linalg.norm(n, axis=1, keepdims=True); n = n / np.maximum(L, 1e-9); w = (np.abs(n[:, 2]) < .3) & (np.abs(P[:, :, 2].max(1) - P[:, :, 2].min(1)) > 1e-4)
            if m == 'bois_porte': w &= False
            t = np.stack([-n[:, 1], n[:, 0]], 1); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); t = np.where((t[:, :1] + t[:, 1:] * 1.01) < 0, -t, t); U[w] = np.stack([(P[w][:, :, 0] * t[w][:, None, 0] + P[w][:, :, 1] * t[w][:, None, 1]), P[w][:, :, 2]], 2) / k
    for m in MAT:
        if 'Feuilles' in m or m.startswith('J Loin'): MAT[m]['teinte'] = [v_ * k_ for v_, k_ in zip(MAT[m]['teinte'], (.50, .66, .55))]     # leaves of August in the evening
    # small stones and arch stones take their light on their points: the light picture keeps its size for the walls
    for m in ('margelle',): C.T.setdefault(('menu', m), []).extend(C.T.pop(('gros', m), []))
    C.camera('machine', (-8.4, -6.8, 1.5), (0, 1, 1.8)); C.camera('passerelle', (-11.5, 11.6, 4.9), (3, 0, 0)); C.camera('fosse', (-5.8, -2.4, -.5), (3, 2, 1.2)); C.camera('depart', (-16.8, -3, 1.65), (-8, 1.4, 1.6)); C.camera('atelier', (-17.4, 8.0, 1.65), (-6, 10.6, 2.2)); C.camera('cabine', (-1.9, 11.6, 4.95), (.6, 4, 2.6)); C.camera('foyer', (-1.65, 5.2, 3.15), (.3, 4.1, 2.2)); C.camera('sud', (-11.6, -8.6, 1.6), (3, -7.6, 1.6)); C.camera('soir', (-3.0, 8.5, 1.65), (-8.6, -12, 1.9)); C.camera('escalier', (-14.9, 3.4, 1.65), (-13.0, 9.5, 2.6))
