"""Workshop of the small maps for two against two. A map is a script (cartes/<id>/plan.py, one function plan(C)) that calls the
tools below; faire.py then bakes the light, writes the pack and checks the ground. x to the east, y to the north, z up, metres, degrees turn to the left.
The middle of the map is 0 0; the main floor is z = 0. Read EXEMPLE.md first."""
import sys, os, json, math, random, time, hashlib
O = os.path.dirname(os.path.abspath(__file__)); sys.path.append(O + '/py'); S = '/tmp/claude-0/s/676820219990/scratchpad'
import bpy, numpy as np
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree
import shapely
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, box as rect
from shapely.ops import unary_union
from shapely import affinity
from PIL import Image
pi = math.pi; IM = O + '/images'; os.makedirs(IM, exist_ok=True)
TEX = [S + '/libre/tex', O + '/tex']                       # <name>_d.jpg colour, _n.jpg relief (OpenGL), _a.jpg shade+roughness+metal
JEU = [S + '/plus191', S + '/v191/ensemble/f', S + '/v15/donnees/beau', S + '/ile/sortie/web']   # what the game already has: costs nothing
GAUCHE, DROITE = 'g', 'd'
rad = math.radians
def V(*a): return Vector(a if len(a) > 1 else a[0])
def fbm(x, y, z=0., o=4):
    """Noise between about 0 and 1, metres in, whatever the size of the arrays (numpy)."""
    x, y, z = [np.asarray(v, np.float32) for v in np.broadcast_arrays(x, y, z)]; t = 0.; a = .5; s = 0.
    for i in range(o):
        X, Y, Z = x * 2 ** i + 17.3 * i, y * 2 ** i + 5.1 * i, z * 2 ** i + 9.7 * i; xi, yi, zi = [np.floor(v) for v in (X, Y, Z)]; f = [v - w for v, w in ((X, xi), (Y, yi), (Z, zi))]; f = [v * v * (3 - 2 * v) for v in f]
        def h(a_, b_, c_): n = (xi + a_) * 127.1 + (yi + b_) * 311.7 + (zi + c_) * 74.7; q = np.sin(n) * 43758.547; return q - np.floor(q)
        def l(p, q, k): return p + (q - p) * k
        v = l(l(l(h(0, 0, 0), h(1, 0, 0), f[0]), l(h(0, 1, 0), h(1, 1, 0), f[0]), f[1]), l(l(h(0, 0, 1), h(1, 0, 1), f[0]), l(h(0, 1, 1), h(1, 1, 1), f[0]), f[1]), f[2]); t = t + a * v; s += a; a *= .5
    return t / s
def lisse(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

# ---------- Shapes drawn flat: u along the wall, v up ----------
def porte(u, l, h): return rect(u - l / 2, -1, u + l / 2, h)
def arc(u, l, h, bas=-1.): r = l / 2; return unary_union([rect(u - r, bas, u + r, h - r), Point(u, h - r).buffer(r, 20)])
def ogive(u, l, h, bas=-1.): r = l * .5; k = h - l * .866; return unary_union([rect(u - r, bas, u + r, k + .01), Point(u - r, k).buffer(l, 28).intersection(Point(u + r, k).buffer(l, 28)).intersection(rect(u - r, k, u + r, h + 1))])
def surbaisse(u, l, h, f=.35, bas=-1.): R = (l * l / 4 + f * f) / (2 * f); return unary_union([rect(u - l / 2, bas, u + l / 2, h - f + .01), Point(u, h - R).buffer(R, 48).intersection(rect(u - l / 2, h - f, u + l / 2, h + 1))])
def fenetre(u, l, v, h): return rect(u - l / 2, v, u + l / 2, v + h)
def fen_arc(u, l, v, h): return arc(u, l, v + h, v)
def rond(u, v, r): return Point(u, v).buffer(r, 16)
def tache(x, y, r, R, dents=.35, n=26):
    """A torn blob."""
    f = [(R.uniform(0, 6.28), R.randint(2, 5), R.uniform(.2, 1)) for _ in range(3)]; p = []
    for i in range(n): a = i / n * 2 * pi; k = 1 + dents * sum(w * math.sin(a * q + o) for o, q, w in f) / 2 + R.uniform(-.12, .12); p.append((x + math.cos(a) * r * k, y + math.sin(a) * r * k))
    g = Polygon(p).buffer(0); return g if g.geom_type == 'Polygon' else max(g.geoms, key=lambda q: q.area)
def trou(u, v, r, seed=1): return tache(u, v, r, random.Random(seed), .5, 34)
def polys(g): return [] if g.is_empty else [g] if g.geom_type == 'Polygon' else [q for k in g.geoms for q in polys(k)] if hasattr(g, 'geoms') else []
def triangule(p):
    t = shapely.constrained_delaunay_triangles(p); a = np.array([np.array(q.exterior.coords)[:3, :2] for q in t.geoms if q.area > 1e-7], np.float64).reshape(-1, 3, 2)
    if len(a): d = a[:, 1] - a[:, 0]; e = a[:, 2] - a[:, 0]; w = d[:, 0] * e[:, 1] - d[:, 1] * e[:, 0] < 0; a[w] = a[w][:, ::-1]
    return a

# ---------- Materials ----------
MAT = {}
def cherche(n):
    for d in TEX:
        for e in ('.jpg', '.png', '.webp'):
            if os.path.exists(f'{d}/{n}_d{e}'): return f'{d}/{n}', e
    raise FileNotFoundError(f'texture {n}: fetch it with prends_ph.py {n}')
def matiere(nom, tex=None, m=2., teinte=(1, 1, 1), rug=1., metal=0, relief=1., gris=None, taille=1024, dessus=None, mouille=0., **k):
    """nom: how the plan calls it. tex: a picture of libre/tex or outils/tex; jeu='file.webp': a picture the game already has (relief_jeu=, arm_jeu=). m: metres for one picture. teinte: multiplies. gris: 0..1 how much colour is taken off first.
    rug: multiplies the roughness. metal=1: the metal of the picture counts. dessus='other material': what lies on top where the mask says so (moss, mud, snow). mouille: 0..1 puddles and wet stone. verre, feuille, eau, emission=(r,g,b): special ones."""
    MAT[nom] = dict(nom=nom, tex=tex, m=m, teinte=list(teinte), rug=rug, metal=metal, relief=relief, gris=gris, taille=taille, dessus=dessus, mouille=mouille, **k); return nom
def image(n, suffixe, taille, gris=None, q=82):
    """The picture of a texture as the game takes it, made once for all the maps: esct_<name><suffix>.webp"""
    o = f"esct_{n}{'_g%d' % (gris * 10) if gris else ''}{suffixe}{'' if taille == 1024 or suffixe == '_a' else '_%d' % taille}.webp"; f = f'{IM}/{o}'
    if os.path.exists(f): return o
    b, e = cherche(n); src = f'{b}{suffixe}{e}'
    if not os.path.exists(src): return None
    i = Image.open(src).convert('RGB').resize((512, 512) if suffixe == '_a' else (taille, taille), Image.LANCZOS)
    if gris: a = np.asarray(i).astype(np.float32); l = a.mean(2, keepdims=True); i = Image.fromarray(np.clip(a * (1 - gris) + l * gris, 0, 255).astype(np.uint8))
    t = f + f'.{os.getpid()}'; i.save(t, 'WEBP', quality=88 if suffixe == '_n' else 78 if suffixe == '_a' else q, method=5); os.replace(t, f); return o
def ou_jeu(n):
    for d in JEU + [IM]:
        if os.path.exists(f'{d}/{n}'): return f'{d}/{n}'
    raise FileNotFoundError('image du jeu absente : ' + n)
def fiche(nom):
    """What the game reads of a material."""
    k = MAT[nom]; o = {a: k[a] for a in ('m', 'teinte', 'rug', 'metal', 'relief', 'dessus', 'mouille', 'verre', 'feuille', 'eau', 'emission', 'double', 'opacite', 'coupe') if k.get(a)}
    if k.get('jeu'): o.update({a: v for a, v in (('d', k['jeu']), ('n', k.get('relief_jeu')), ('a', k.get('arm_jeu'))) if v})
    elif k['tex']: o.update({a: v for a, v in (('d', image(k['tex'], '_d', k['taille'], k['gris'])), ('n', image(k['tex'], '_n', k['taille'])), ('a', image(k['tex'], '_a', 512))) if v})
    return o
def couleur(nom, _c={}):
    """Its mean colour as light (linear), for the bounces."""
    if nom in _c: return _c[nom]
    f = fiche(nom); t = np.array(f.get('teinte', [1, 1, 1]), np.float32)
    if f.get('d'): a = np.asarray(Image.open(ou_jeu(f['d'])).convert('RGBA').resize((64, 64)), np.float32) / 255; w = a[..., 3:] + 1e-4; c = ((a[..., :3] ** 2.2 * w).sum((0, 1)) / w.sum())
    else: c = np.ones(3, np.float32)
    _c[nom] = tuple(float(v) for v in np.clip(c * t, .01, .9)); return _c[nom]
# The ones everybody may use; a plan adds its own or changes these.
for a in [('pierre', 'castle_wall_slates', 2.6), ('pierre_taille', 'old_stone_wall_02', 3.), ('pierre_ronde', 'medieval_blocks_02', 2.4, (.72, .74, .74)), ('brique', 'red_brick_03', 1.5), ('brique_fine', 'brick_wall_006', 2.6), ('brique_noire', 'castle_brick_07', 2.6), ('platre', 'plastered_wall_04', 3., (1., .95, .86)), ('platre_sale', 'grey_plaster_02', 2.6), ('beton', 'concrete_wall_008', 3.), ('dalle_beton', 'concrete_floor_02', 2.6), ('paves', 'cobblestone_floor_08', 2.2), ('paves_mousse', 'cobblestone_large_01', 3.4), ('dalles', 'cobblestone_pavement', 2.6), ('carreaux', 'floor_tiles_06', 2.), ('planches', 'worn_planks', 2.2), ('parquet', 'wood_floor_deck', 2.2), ('tuiles', 'clay_roof_tiles_02', 2.4), ('vieilles_tuiles', 'roof_09', 2.), ('ardoises', 'grey_roof_tiles_02', 2.4), ('terre', 'forest_ground_04', 2.8), ('boue', 'brown_mud_leaves_01', 3.), ('herbe', 'forrest_ground_01', 3.), ('mousse', 'aerial_grass_rock', 1.6), ('roche', 'mossy_rock', 3.), ('gravier', 'gravel_floor_02', 2.)]: matiere(a[0], a[1], a[2], a[3] if len(a) > 3 else (1, 1, 1))
for a in [('rouille', 'rusty_metal_02', 1.6), ('tole', 'corrugated_iron_03', 2.4), ('acier', 'metal_plate', 1.6), ('peinture_verte', 'green_metal_rust', 2.2)]: matiere(*a, metal=1)
matiere('noir', None, 1, (.02, .02, .022), .8); matiere('verre', None, 1, (.60, .68, .66), .06, verre=1, opacite=.22); matiere('eau', None, 3., (.055, .062, .050), .03, eau=1, opacite=.80)
matiere('herbes', None, 1, (1.1, 1.15, .95), .9, jeu='nat_herbes_feuilles.webp', feuille=1, coupe=.42)

class Carte:
    def __init__(s, id, seed=None):
        s.id = id; s.R = random.Random(seed if seed is not None else int(hashlib.md5(id.encode()).hexdigest()[:8], 16)); s.T = {}; s.col = []; s.lampes = []; s.soleil_ = None; s.ciel_ = ((.55, .68, 1.), (.75, .80, .85), .55); s.infos = dict(id=id); s.mask = None; s.priorite = []; s.cam = []; s.OBJ = {}; s.hors_lum = set()
    # ---------- Triangles ----------
    def tri(s, P, mat, U=None, c='gros', dur=False, m=None):
        """P: n x 3 x 3. c: 'gros' (light in the picture), 'menu' (light on the points: small things), 'feuil' (leaves), 'verre'. U: metres already divided, or None: laid from the six sides."""
        P = np.asarray(P, np.float32).reshape(-1, 3, 3)
        if not len(P): return
        if mat not in MAT: raise KeyError('matière inconnue : ' + str(mat))
        if U is None:
            k = m or MAT[mat]['m']; n = np.abs(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])); a = n.argmax(1); U = np.empty((len(P), 3, 2), np.float32)
            for i, (p, q) in enumerate(((1, 2), (0, 2), (0, 1))): w = a == i; U[w] = P[w][:, :, [p, q]] / k
        s.T.setdefault((c, mat), []).append((P, np.asarray(U, np.float32).reshape(-1, 3, 2)))
        if dur: s.col.append(P)
    def dur(s, P):
        """Stops bodies and is not seen."""
        s.col.append(np.asarray(P, np.float32).reshape(-1, 3, 3))
    def quad(s, a, b, c, d, mat, **k): s.tri([[a, b, c], [a, c, d]], mat, **k)
    def plaque(s, o, X, Y, poly, ep, mat, dos=None, tranche=None, c='gros', dur=True, casse=0., m=None, dedans=.0):
        """The heart of everything: a flat shape with thickness. o: 3D origin of the shape, X Y: its axes, N = X x Y looks at the front; the thickness is shared on both sides. casse: metres of tearing on the edges."""
        o, X, Y = V(o), V(X).normalized(), V(Y).normalized(); N = X.cross(Y); B = np.array([X, Y, N], np.float64); O_ = np.array(o, np.float64); R = s.R; dos = mat if dos is None else dos; tranche = tranche or mat
        def monde(uv, n): return O_ + uv[..., :1] * B[0] + uv[..., 1:2] * B[1] + (n if np.ndim(n) else np.float64(n)) * B[2]
        for p in polys(poly):
            t = triangule(p); mf = m or MAT[mat]['m']
            if not len(t): continue
            s.tri(monde(t, ep / 2), mat, t / mf, c, dur)
            if dos: s.tri(monde(t[:, ::-1], -ep / 2), dos, t[:, ::-1] / MAT[dos]['m'], c, dur)
            if ep <= 0: continue
            q = shapely.geometry.polygon.orient(p, 1.); mt = MAT[tranche]['m']
            for r in [q.exterior, *q.interiors]:
                l = LineString(r.coords)
                if casse: l = l.segmentize(.16)
                a = np.array(l.coords)[:, :2]; d = np.linalg.norm(np.diff(a, axis=0), axis=1); L = np.concatenate([[0], np.cumsum(d)]); n = len(a)
                if casse:
                    # the middle of the thickness is torn inwards or outwards: no straight cut
                    g = np.diff(a, axis=0) / np.maximum(d[:, None], 1e-9); g = np.concatenate([g, g[:1]]); nm = np.stack([g[:, 1], -g[:, 0]], 1); rows = [a]; h = [-ep / 2]; K = max(1, min(4, round(ep / .16)))
                    for i in range(1, K): w = np.array([R.uniform(-casse, casse * .55) for _ in range(n)]); w[-1] = w[0]; rows.append(a + nm * w[:, None]); h.append(-ep / 2 + ep * i / K + R.uniform(-.02, .02))
                    rows.append(a); h.append(ep / 2)
                else: rows, h = [a, a], [-ep / 2, ep / 2]
                for i in range(len(rows) - 1):
                    A0, A1 = monde(rows[i], h[i]), monde(rows[i + 1], h[i + 1]); U0, U1 = np.stack([L, np.full(n, h[i])], 1) / mt, np.stack([L, np.full(n, h[i + 1])], 1) / mt
                    s.tri(np.concatenate([np.stack([A0[:-1], A0[1:], A1[1:]], 1), np.stack([A0[:-1], A1[1:], A1[:-1]], 1)]), tranche, np.concatenate([np.stack([U0[:-1], U0[1:], U1[1:]], 1), np.stack([U0[:-1], U1[1:], U1[:-1]], 1)]), c, dur and not casse)
                if dur and casse: A0, A1 = monde(a, -ep / 2), monde(a, ep / 2); s.dur(np.concatenate([np.stack([A0[:-1], A0[1:], A1[1:]], 1), np.stack([A0[:-1], A1[1:], A1[:-1]], 1)]))
    # ---------- Walls ----------
    def profil(s, L, haut, casse, rang=.085, brique=.24, seed=None):
        """The top of a ruined wall: follows haut [(u, height)…], in steps of whole stones."""
        R = random.Random(seed) if seed is not None else s.R; xs, hs = zip(*haut); p = []; u = 0; w = 0.
        while u < L - 1e-6:
            e = min(L, u + brique * R.choice((.5, 1, 1, 1.5, 2))); w += R.uniform(-1, 1) * casse * .55; w = max(-casse, min(casse * .5, w * .86)); h = float(np.interp((u + e) / 2, xs, hs)); h = max(.05, round((h + w) / rang) * rang) if casse else h; p += [(u, h), (e, h)]; u = e
        if not casse: p = [(x, h) for x, h in haut]
        return p
    def mur(s, a, b, h, ep=.5, mat='pierre', bas=0., ouv=(), haut=None, casse=0., dechire=None, claveaux=None, dos=None, tranche=None, couronne=0, dur=True, c='gros', m=None, seed=None):
        """A wall from a to b (x, y). Its front ('d') is on the right hand when one walks from a to b. ouv: openings (porte, arc, ogive, surbaisse, fenetre, fen_arc, trou), u measured from a. haut: [(u, height)…] for a top that is not level; casse: metres of ruin on the top.
        claveaux=(height of the stones, how far they stand out, material): true arch stones around every curved opening. couronne: loose stones per metre on the broken top. Gives back the frame that enduit(), lierre(), corniche() take."""
        a, b = V(*a, 0), V(*b, 0); L = (b - a).length; X = (b - a) / L; haut = haut or [(0, h), (L, h)]; t = s.profil(L, haut, casse, seed=seed); P = Polygon([(0, 0)] + [(L, 0)] + t[::-1]).buffer(0); O_ = unary_union(list(ouv)) if ouv else Polygon()
        P2 = P.difference(O_); M = dict(o=V(a.x, a.y, bas), X=X, Y=V(0, 0, 1), N=X.cross(V(0, 0, 1)), L=L, ep=ep, poly=P2, plein=P, mat=mat, haut=haut, ouv=list(ouv)); s.plaque(M['o'], X, M['Y'], P2, ep, mat, dos, tranche, c, dur, (.05 if casse else 0.) if dechire is None else dechire, m)
        if claveaux:
            eh, sa, mc = claveaux
            for q in ouv:
                if q.area < .985 * q.convex_hull.area: continue          # a torn hole has no arch stones
                q = shapely.geometry.polygon.orient(q, 1.); co = np.array(q.exterior.coords)[:-1]; x0, y0, x1, y1 = q.bounds; k = [i for i in range(len(co)) if co[i][1] > y0 + .5 * (y1 - y0) and not (abs(co[i][0] - x0) < 1e-3 and False)]
                up = LineString([tuple(p) for p in co] + [tuple(co[0])]); g = up.intersection(rect(x0 - .01, max(y0 + .05, y1 - (x1 - x0) * .9), x1 + .01, y1 + .1))
                if g.geom_type == 'MultiLineString': g = shapely.line_merge(g)
                if g.geom_type != 'LineString' or len(g.coords) < 6: continue
                n = max(5, round(g.length / .24)) | 1; e = g.length / n; bd = q.buffer(eh, 24)
                for i in range(n):
                    p0, p1 = g.interpolate(i * e + .006), g.interpolate((i + 1) * e - .006); d = V(p1.x - p0.x, p1.y - p0.y).normalized(); r = V(d.y, -d.x)
                    if q.contains(Point((p0.x + p1.x) / 2 + r.x * .05, (p0.y + p1.y) / 2 + r.y * .05)): r = -r
                    p0, p1 = Point(p0.x - r.x * .018, p0.y - r.y * .018), Point(p1.x - r.x * .018, p1.y - r.y * .018)
                    k_ = eh * (1.16 if i == n // 2 else 1.) * s.R.uniform(.92, 1.05); w = d * (k_ * .10); z = Polygon([(p0.x, p0.y), (p1.x, p1.y), (p1.x + r.x * k_ + w.x, p1.y + r.y * k_ + w.y), (p0.x + r.x * k_ - w.x, p0.y + r.y * k_ - w.y)]); s.plaque(M['o'], X, M['Y'], z, ep + 2 * sa * s.R.uniform(.7, 1.15), mc, mc, mc, c, False)
        if couronne:
            for _ in range(int(couronne * L)):
                u = s.R.uniform(.1, L - .1); v = float(np.interp(u, *zip(*haut))); v = max((y for x, y in t if abs(x - u) < .3), default=v)
                if P2.contains(Point(u, v - .12)): p = M['o'] + X * u + M['N'] * s.R.uniform(-ep * .3, ep * .3); s.bloc((p.x, p.y, bas + v + .035), (s.R.uniform(.14, .30), s.R.uniform(.10, .18), s.R.uniform(.06, .11)), mat, tour=math.degrees(math.atan2(X.y, X.x)) + s.R.uniform(-30, 30), penche=s.R.uniform(-9, 9))
        return M
    def enduit(s, M, cote, mat='platre', ep=.022, manque=.35, r=(.18, .75), zone=None, bas=.35, seed=None, garde=.0):
        """Plaster on one side of a wall, fallen in places: manque 0..1. One sees its thickness and the stone behind it. zone: the shape it covers (whole wall if none)."""
        R = random.Random(seed) if seed is not None else s.R; P = M['poly'] if zone is None else M['poly'].intersection(zone); P = P.buffer(-.012); x0, y0, x1, y1 = P.bounds; A = P.area; B = []; vu = 0; g = P.boundary
        while vu < A * manque * 1.15 and len(B) < 400:
            q = R.uniform(*r); k = R.random()
            if k < bas: x, y = R.uniform(x0, x1), y0 + R.uniform(-.1, .35)
            elif k < .82: p = g.interpolate(R.uniform(0, g.length)); x, y = p.x, p.y
            else: x, y = R.uniform(x0, x1), R.uniform(y0, y1); q *= .6
            t = tache(x, y, q, R); B.append(t); vu += t.intersection(P).area * .8
        Q = P.difference(unary_union(B)) if B else P; Q = unary_union([p for p in polys(Q) if p.area > .03]); sg = 1 if cote == 'd' else -1; o = M['o'] + M['N'] * sg * (M['ep'] / 2 + ep / 2)
        if sg > 0: s.plaque(o, M['X'], M['Y'], Q, ep, mat, '', mat, 'gros', False)
        else: s.plaque(o + M['X'] * M['L'], -M['X'], M['Y'], affinity.translate(affinity.scale(Q, -1, 1, origin=(0, 0)), M['L'], 0), ep, mat, '', mat, 'gros', False)
        return Q
    def corniche(s, M, v, cote='d', l=.12, h=.16, mat=None, u0=0, u1=None):
        """A band of stone along a wall, at the height v, on one side or both ('gd')."""
        u1 = M['L'] if u1 is None else u1; g = polys(M['poly'].intersection(rect(u0, v, u1, v + h)))
        for q in g:
            a, _, b, _ = q.bounds
            if b - a > .1: z = rect(a, v, b, v + h); w = M['ep'] / 2 + l; e = (w * 2, 0) if len(cote) > 1 else (M['ep'] / 2 + l, (1 if cote == 'd' else -1) * (M['ep'] / 2 + l) / 2); s.plaque(M['o'] + M['N'] * e[1], M['X'], M['Y'], z, e[0], mat or M['mat'], dur=False)
    # ---------- Floors, stairs, vaults, roofs ----------
    def sol(s, poly, z=0., mat='dalles', ep=.2, dos=None, tranche=None, dur=True, casse=0., c='gros', m=None):
        """A flat floor: a shape (or [(x, y)…]) whose top is at z."""
        s.plaque((0, 0, z - ep / 2), (1, 0, 0), (0, 1, 0), poly if hasattr(poly, 'geom_type') else Polygon(poly), ep, mat, dos, tranche, c, dur, casse, m)
    def terre(s, poly, f, mat='terre', pas=.6, dur=True, c='gros'):
        """Uneven ground: f(x, y) gives its height (numpy arrays or a number + noise). Cut along the edges of the shape."""
        p = poly if hasattr(poly, 'geom_type') else Polygon(poly); x0, y0, x1, y1 = p.bounds; T = []
        for i in range(math.floor(x0 / pas), math.ceil(x1 / pas)):
            for j in range(math.floor(y0 / pas), math.ceil(y1 / pas)):
                q = rect(i * pas, j * pas, (i + 1) * pas, (j + 1) * pas)
                if p.contains(q): a, b, c_, d = [(i * pas, j * pas), ((i + 1) * pas, j * pas), ((i + 1) * pas, (j + 1) * pas), (i * pas, (j + 1) * pas)]; T += [[a, b, c_], [a, c_, d]] if (i + j) % 2 else [[a, b, d], [b, c_, d]]
                elif p.intersects(q):
                    for k in polys(p.intersection(q)): T += triangule(k).tolist()
        T = np.array(T, np.float64).reshape(-1, 3, 2); Z = np.asarray(f(T[..., 0], T[..., 1]), np.float64) * np.ones(T.shape[:2]); s.tri(np.concatenate([T, Z[..., None]], 2), mat, T / MAT[mat]['m'], c, dur)
    def dallage(s, poly, z=0., mat='pierre_taille', t=(.6, .42), manque=.08, jeu=.012, ep=.07, bouge=.010, tour=0., c='gros', dur=False):
        """Loose slabs, each at its own height, some gone. Lay a ground under it (terre or sol 4 cm lower)."""
        p = poly if hasattr(poly, 'geom_type') else Polygon(poly); q = affinity.rotate(p, -tour, origin=(0, 0)); x0, y0, x1, y1 = q.bounds; R = s.R; j = 0; y = y0
        while y < y1:
            x = x0 - R.uniform(0, t[0]); h = t[1] * R.uniform(.85, 1.15)
            while x < x1:
                l = t[0] * R.choice((.7, 1, 1, 1.35)); k = rect(x + jeu, y + jeu, x + l - jeu, y + h - jeu).intersection(q); x += l
                if k.is_empty or k.area < .02 or R.random() < manque: continue
                for g in polys(affinity.rotate(k, tour, origin=(0, 0))):
                    c0 = g.centroid; n = V(R.uniform(-.02, .02) * bouge * 60, R.uniform(-.02, .02) * bouge * 60, 1).normalized(); X = V(1, 0, 0); X = (X - n * X.dot(n)).normalized(); s.plaque((c0.x, c0.y, z - ep / 2 + R.uniform(-bouge, bouge)), X, n.cross(X), affinity.translate(g, -c0.x, -c0.y), ep, mat, '', mat, c, dur)
            y += h
    def escalier(s, x, y, z0, z1, sens, larg=1.8, giron=.30, mat='pierre_taille', plein=True, use=.012, ep=.05, limon=None, c='gros'):
        """Steps from the point x y (middle of the first edge, at the bottom) climbing towards sens (degrees). plein: stone down to the ground; if not: planks on two strings (limon: their material). One climbs on a gentle slope laid on the noses. Gives back the point where it arrives."""
        n = max(1, round(abs(z1 - z0) / .175)); h = (z1 - z0) / n; d = V(math.cos(rad(sens)), math.sin(rad(sens)), 0); w = V(-d.y, d.x, 0); o = V(x, y, 0); R = s.R
        for i in range(n):
            z = z0 + h * (i + 1); a = o + d * (giron * i - (.0 if plein else .02)); g = giron + (.0 if i == n - 1 and plein else .03)
            if plein: s.plaque(a + V(0, 0, z0) + d * .0, d, V(0, 0, 1), rect(0, (z - z0) - h - (.0 if i == 0 else .02) if i else 0, g, z - z0), larg, mat, mat, mat, c, False, use)
            else: s.poutre(a + d * (g / 2) + V(0, 0, z - ep / 2) - w * larg / 2, a + d * (g / 2) + V(0, 0, z - ep / 2) + w * larg / 2, g, ep, mat, c=c, dur=False)
        e = o + d * giron * n; A, B = o - d * giron * .0 + V(0, 0, z0), e + V(0, 0, z1); q = w * (larg / 2)
        if not plein and limon:
            for k in (-1, 1): s.poutre(A + q * k * 1.02 + V(0, 0, -.02), B + q * k * 1.02 + V(0, 0, -.06), .06, .26, limon, c=c, dur=False)
        lo = V(0, 0, -.02); s.dur([[A - q, B + q, A + q], [A - q, B - q, B + q]]) if False else s.dur([[A - q, B - q, B + q], [A - q, B + q, A + q]])
        if plein: E = V(e.x, e.y, z0); s.dur([[A - q, E - q, B - q], [A + q, B + q, E + q], [E - q, E + q, B + q], [E - q, B + q, B - q]])
        return e.x, e.y
    def voute(s, x0, y0, x1, y1, z, f=None, mat='pierre', sens='x', n=14, ep=.0, trous=None, arete=False, ogive_=False):
        """A vault over a rectangle, its foot at z. sens: along which axis it runs; arete: two vaults that cross. f: its rise (half circle if none). trous: a shape left open to the sky."""
        def fl(t, w): t = np.clip(np.abs(t) / w, 0, 1); return np.sqrt(np.maximum(0, 1 - t * t)) if not ogive_ else np.sqrt(np.maximum(0, 4 - (t + 1) ** 2)) / math.sqrt(3)
        cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; f = f or (b if sens == 'x' else a); H = lambda X, Y: z + f * (np.maximum(fl(X - cx, a), fl(Y - cy, b)) if arete else fl(Y - cy, b) if sens == 'x' else fl(X - cx, a)); k = np.sin(np.linspace(-pi / 2, pi / 2, n + 1)); xs = cx + a * (k if arete or sens != 'x' else np.linspace(-1, 1, max(2, int(a * 2 / 1.2)) + 1)); ys = cy + b * (k if arete or sens == 'x' else np.linspace(-1, 1, max(2, int(b * 2 / 1.2)) + 1)); T = []
        for i in range(len(xs) - 1):
            for j in range(len(ys) - 1):
                if trous is not None and trous.contains(Point((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)): continue
                p = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]; e = (i < n / 2) == (j < n / 2); T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]] if e else [[p[0], p[3], p[1]], [p[1], p[3], p[2]]]
        T = np.array(T); Z = H(T[..., 0], T[..., 1]); P = np.concatenate([T, Z[..., None]], 2); U = np.stack([T[..., 0], T[..., 1] + (Z - z) * .6], 2) / MAT[mat]['m']; s.tri(P, mat, U, 'gros', True)
        if ep: P2 = P[:, ::-1].copy(); P2[..., 2] += ep; s.tri(P2, mat, U[:, ::-1])
    def tour(s, x, y, z, profil, mat, n=20, c='gros', dur=True, tourne=0., penche=(0, 0), a0=0., a1=360.):
        """Something turned on a lathe: profil [(radius, height)…] from bottom to top (column, well, chimney, tank, barrel)."""
        k = MAT[mat]['m']; A = np.radians(np.linspace(a0, a1, n + 1)) + rad(tourne); r = np.array(profil, np.float64); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]); P = np.stack([np.cos(A)[None] * r[:, :1], np.sin(A)[None] * r[:, :1], np.repeat(r[:, 1:], n + 1, 1)], 2); rm = max(r[:, 0].max(), .02); U = np.stack([np.repeat((np.arange(n + 1) / n * max(1, round(2 * pi * rm / k)))[None], len(r), 0), np.repeat(L[:, None] / k, n + 1, 1)], 2)
        if any(penche): M = np.array(Matrix.Rotation(rad(penche[0]), 3, 'X') @ Matrix.Rotation(rad(penche[1]), 3, 'Y')); P = P @ M.T
        P = P + np.array([x, y, z]); f = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[:-1, 1:], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[1:, 1:], Q[1:, :-1]], 2).reshape(-1, 3, Q.shape[-1])]); s.tri(f(P), mat, f(U), c, dur)
    def colonne(s, x, y, z, h, r=.16, mat='pierre_taille', base=True, casse=None, n=16, c='gros'):
        """A column with its foot and its head; casse: height where it is broken."""
        if casse: s.tour(x, y, z, [(r * 1.7, 0), (r * 1.7, .10), (r * 1.25, .16), (r, .24), (r * .97, casse), (r * .5, casse + .05), (0, casse - .02)], mat, n, c); return
        s.tour(x, y, z, [(r * 1.7, 0), (r * 1.7, .10), (r * 1.45, .13), (r * 1.25, .19), (r, .24), (r * .94, h - .34), (r * 1.12, h - .32), (r * 1.12, h - .29), (r * .98, h - .27), (r * 1.55, h - .10), (r * 1.6, h - .09), (r * 1.6, h - .08)], mat, n, c); q = r * 1.75; s.plaque((x, y, z + h - .04), (1, 0, 0), (0, 1, 0), rect(-q, -q, q, q), .08, mat, c=c)
        if base: s.plaque((x, y, z + .03), (1, 0, 0), (0, 1, 0), rect(-q, -q, q, q), .06, mat, c=c)
    def poutre(s, a, b, l=.18, h=None, mat='planches', c='gros', dur=False, use=.0, roule=0.):
        """A beam, a rail, a plank between two points in space; its picture runs along it. use: worn edges (metres)."""
        a, b = V(a), V(b); h = h or l; d = (b - a); L = d.length; d = d / L; w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); up = w.cross(d)
        if roule: q = Matrix.Rotation(rad(roule), 3, d); w, up = q @ w, q @ up
        R = s.R; k = MAT[mat]['m']; n = max(1, int(L / .8)) if use else 1; C = []; f = [R.uniform(0, 9) for _ in range(2)]
        for i in range(n + 1): j = [(R.uniform(-use, use), R.uniform(-use, use)) for _ in range(4)] if use else [(0, 0)] * 4; o = a + d * (L * i / n); C.append([np.array(o + w * (x * l / 2 + j[q][0]) + up * (y * h / 2 + j[q][1])) for q, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))])
        T, U = [], []
        for i in range(n):
            y0, y1 = L * i / n / k + f[0], L * (i + 1) / n / k + f[0]
            for q in range(4): e = (q + 1) % 4; x0 = f[1] + q * .21; x1 = x0 + (l if q % 2 == 0 else h) / k; p = [C[i][q], C[i][e], C[i + 1][e], C[i + 1][q]]; u = [(y0, x0), (y0, x1), (y1, x1), (y1, x0)]; T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]; U += [[u[0], u[2], u[1]], [u[0], u[3], u[2]]]
        for E, g in ((C[0], 1), (C[-1], -1)): t = [[0, 1, 2], [0, 2, 3]]; z = [(0, 0), (l / k, 0), (l / k, h / k), (0, h / k)]; T += [[E[j] for j in v[::g]] for v in t]; U += [[z[j] for j in v[::g]] for v in t]
        s.tri(T, mat, U, c, dur)
    def toit(s, p, q, r, t, mat='tuiles', ep=.06, trous=None, chevrons=.6, bois='planches', dos=None, dur=True, liteaux=.35, casse=.06):
        """One slope of a roof: p q along the gutter, r t along the ridge (r above q), seen from outside going round to the left. trous: shapes left open, in metres from p (u along the gutter, v up the slope): the rafters stay. chevrons, liteaux: metres between them (0: none)."""
        p, q, r, t = [V(k) for k in (p, q, r, t)]; X = (q - p).normalized(); n = (q - p).cross(t - p).normalized(); Y = n.cross(X); f = lambda k: ((k - p).dot(X), (k - p).dot(Y)); G = Polygon([f(k) for k in (p, q, r, t)]); D = G.difference(trous) if trous is not None else G; s.plaque(p, X, Y, D, ep, mat, dos or bois, mat, dur=dur, casse=casse if trous is not None else 0.)
        L = (q - p).length; x0, y0, x1, y1 = G.bounds
        if chevrons:
            for i in range(int(L / chevrons) + 1):
                u = min(L - .05, .05 + i * chevrons); g = G.intersection(LineString([(u, y0 - 1), (u, y1 + 1)]))
                if g.length > .2: a, b = g.coords[0], g.coords[-1]; z = -n * (ep / 2 + .07); s.poutre(p + X * a[0] + Y * a[1] + z, p + X * b[0] + Y * b[1] + z, .08, .12, bois, 'menu', use=.004)
        if liteaux and trous is not None:
            v = .1
            while v < y1:
                g = G.intersection(LineString([(x0 - 1, v), (x1 + 1, v)])).intersection(trous.buffer(.25))
                for k in ([g] if g.geom_type == 'LineString' else getattr(g, 'geoms', [])):
                    if k.length > .3: a, b = k.coords[0], k.coords[-1]; z = -n * (ep / 2 + .012); s.poutre(p + X * a[0] + Y * a[1] + z, p + X * b[0] + Y * b[1] + z, .045, .025, bois, 'menu')
                v += liteaux
    # ---------- What lies about ----------
    def bloc(s, p, t, mat, tour=None, penche=0., irr=.16, c='menu', dur=False):
        """One stone or brick: size t (x, y, z), its corners knocked off."""
        R = s.R; q = Matrix.Rotation(rad(R.uniform(0, 360) if tour is None else tour), 3, 'Z') @ Matrix.Rotation(rad(penche), 3, 'X') @ Matrix.Rotation(rad(penche * R.uniform(-1, 1)), 3, 'Y'); co = np.array([(x, y, z) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], np.float64) * np.array(t) / 2; co *= 1 + np.array([[R.uniform(-irr, irr * .3) for _ in range(3)] for _ in range(8)]); co = co @ np.array(q).T + np.array(p)
        f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]; o = R.uniform(0, 5); P = np.array([co[list(k)] for a, b, c_, d in f for k in ((a, b, c_), (a, c_, d))]); s.tri(P, mat, None, c, dur)
        s.T[(c, mat)][-1][1][...] += o
    def gravats(s, x, y, r=1.4, h=.45, n=110, mats=('brique',), t=(.05, .26), z=0., fond='terre', bois=0, ovale=1., tour=0., dur=True):
        """A heap: a mound one walks on, then n pieces from big to small, and bois broken planks."""
        R = s.R; f = [R.uniform(0, 6.28) for _ in range(4)]; ca, sa = math.cos(rad(tour)), math.sin(rad(tour))
        def H(u, v): d = math.hypot(u, v / ovale) / r; a = math.atan2(v, u); return h * max(0., 1 - d ** 1.5) * (.8 + .16 * math.sin(a * 2 + f[0]) + .14 * math.sin(a * 3 + f[1]) + .10 * math.sin(d * 9 + f[2]))
        W = lambda u, v, e=0.: (x + u * ca - v * sa, y + u * sa + v * ca, z + H(u, v) + e)
        if h > .03:
            T = []; K, N = 6, 18; pt = lambda i, j: (lambda a, q: W(math.cos(a) * r * q, math.sin(a) * r * q * ovale, -.03 if i == K else 0))(j / N * 2 * pi, i / K)
            for i in range(K):
                for j in range(N): a, b, c_, d = pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1); T += ([[a, b, c_]] if i == 0 else [[a, b, c_], [a, c_, d]])
            s.tri(T, fond, None, 'gros', dur)
        for i in range(n):
            q = t[0] + (t[1] - t[0]) * (1 - i / n) ** 2.2 * R.uniform(.7, 1.2); d = math.sqrt(R.random()) * (1.0 if i < n * .6 else 1.35); a = R.uniform(0, 6.28); u, v = math.cos(a) * d * r, math.sin(a) * d * r * ovale; s.bloc(W(u, v, q * .16), (q * R.uniform(1, 1.7), q * R.uniform(.7, 1.1), q * R.uniform(.45, .8)), mats[int(R.random() ** 1.4 * len(mats))], penche=R.uniform(-32, 32), irr=.3)
        for i in range(bois): a = R.uniform(0, 6.28); d = R.uniform(0, r * .7); l = R.uniform(.7, 2.0); u, v = math.cos(a) * d, math.sin(a) * d; g = R.uniform(0, 6.28); e = R.uniform(-.08, .3); P0 = V(W(u, v, .10)); D = V(math.cos(g), math.sin(g), e).normalized() * l / 2; s.poutre(P0 - D, P0 + D, R.uniform(.09, .18), R.uniform(.025, .07), 'planches', 'menu', use=.006, roule=R.uniform(-25, 25))
    def eclats(s, poly, n, mats=('brique',), z=0., t=(.02, .09), f=None):
        """Small debris thrown on a floor (f(x, y): its height)."""
        p = poly if hasattr(poly, 'geom_type') else Polygon(poly); x0, y0, x1, y1 = p.bounds; k = 0
        while k < n:
            x, y = s.R.uniform(x0, x1), s.R.uniform(y0, y1); k += 1
            if p.contains(Point(x, y)): q = s.R.uniform(*t); s.bloc((x, y, (f(x, y) if f else z) + q * .22), (q * 1.4, q, q * .55), s.R.choice(mats), penche=s.R.uniform(-14, 14), irr=.3)
    def carte_feuille(s, p, X, Y, l, h, uv, mat, c='feuil', n=None):
        """One card of leaves: p the middle of its foot; uv: x0 y0 x1 y1 in the picture (0 0 is top left)."""
        p, X, Y = V(p), V(X), V(Y); a, b, c_, d = p - X * l / 2, p + X * l / 2, p + X * l / 2 + Y * h, p - X * l / 2 + Y * h; x0, y0, x1, y1 = uv; s.tri([[a, b, c_], [a, c_, d]], mat, [[(x0, 1 - y1), (x1, 1 - y1), (x1, 1 - y0)], [(x0, 1 - y1), (x1, 1 - y0), (x0, 1 - y0)]], c)
    HERBES = dict(herbe=[(0, 0), (1, 0), (2, 0), (3, 0)], seche=[(0, 1), (3, 2)], fougere=[(1, 1)], fougere_rousse=[(2, 1)], ortie=[(3, 1)], plante=[(0, 2)], feuilles=[(0, 3), (1, 3), (2, 3)], cailloux=[(3, 3)])
    def touffe(s, x, y, z=0., genre='herbe', h=.45, n=3, mat='herbes'):
        """A tuft of the game's own grasses (herbe, seche, fougere, fougere_rousse, ortie, plante): crossed cards."""
        a0 = s.R.uniform(0, 180)
        for i in range(n): u, v = s.R.choice(s.HERBES[genre]); a = rad(a0 + i * 180 / n + s.R.uniform(-15, 15)); k = h * s.R.uniform(.75, 1.2); X = V(math.cos(a), math.sin(a), 0); e = V(-X.y, X.x, 0) * s.R.uniform(-.22, .22); s.carte_feuille((x + s.R.uniform(-.06, .06), y + s.R.uniform(-.06, .06), z - .03), X, V(0, 0, 1) + e, k * 1.05, k, (u / 4 + .004, v / 4 + .004, u / 4 + .246, v / 4 + .246), mat)
    def litiere(s, x, y, z=0., t=.8, genre='feuilles'):
        """Dead leaves (or small stones) lying flat."""
        u, v = s.R.choice(s.HERBES[genre]); a = s.R.uniform(0, 6.28); X, Y = V(math.cos(a), math.sin(a), 0), V(-math.sin(a), math.cos(a), 0); s.carte_feuille(V(x, y, z + .012) - Y * t / 2, X, Y, t, t, (u / 4 + .004, v / 4 + .004, u / 4 + .246, v / 4 + .246), 'herbes')
    def herbes(s, poly, n, genres=('herbe',), h=(.25, .55), f=None, z=0.):
        p = poly if hasattr(poly, 'geom_type') else Polygon(poly); x0, y0, x1, y1 = p.bounds
        for _ in range(n):
            x, y = s.R.uniform(x0, x1), s.R.uniform(y0, y1)
            if p.contains(Point(x, y)): s.touffe(x, y, f(x, y) if f else z, s.R.choice(genres), s.R.uniform(*h))
    def lierre(s, M, cote, zone=None, dens=7., t=(.34, .62), pend=0., mat='lierre'):
        """Ivy on one side of a wall. zone: a shape in u v (whole wall if none); dens: bunches for a square metre, thicker at the top and thin at the edges; pend: metres hanging below the broken top."""
        if mat not in MAT: lierre_matiere()
        sg = 1 if cote == 'd' else -1; P = M['poly'].buffer(.12) if zone is None else zone.intersection(M['plein'].buffer(.12)); x0, y0, x1, y1 = P.bounds; N = M['N'] * sg; X = M['X'] * sg; R = s.R; o0 = R.uniform(0, 90)
        for _ in range(int(P.area * dens)):
            u, v = R.uniform(x0, x1), R.uniform(y0, y1)
            if not P.contains(Point(u, v)) or float(fbm(u * .55 + o0, v * .55, 0, 3)) < R.uniform(.30, .56): continue
            if not M['poly'].buffer(.08).contains(Point(u, v)): continue
            k = R.uniform(*t); a = R.uniform(-55, 55); i = R.randrange(4); Y0 = V(0, 0, -1) * math.cos(rad(a)) + X * math.sin(rad(a)); X0 = N.cross(Y0).normalized(); tilt = R.uniform(.10, .55); Yt = (Y0 + N * tilt).normalized(); p = M['o'] + M['X'] * u + V(0, 0, v) + N * (M['ep'] / 2 + R.uniform(.015, .07)); s.carte_feuille(p - Yt * k * .4, X0, Yt, k, k, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), mat)
        if pend:
            for _ in range(int(M['L'] * 5)):
                u = R.uniform(0, M['L']); v = max((y for x, y in np.array(M['plein'].exterior.coords)[:, :2] if abs(x - u) < .35), default=0)
                if float(fbm(u * .8 + o0, 3.1, 0, 3)) < .46: continue
                for j in range(int(R.uniform(.3, 1) * pend / .33) + 1): i = R.randrange(4); k = R.uniform(*t) * .95; p = M['o'] + M['X'] * (u + R.uniform(-.1, .1)) + V(0, 0, v + .08 - j * .33) + N * (M['ep'] / 2 + .05 + R.uniform(0, .10)); Y = (V(0, 0, -1) + N * R.uniform(-.05, .28) + X * R.uniform(-.25, .25)).normalized(); s.carte_feuille(p, N.cross(Y).normalized(), Y, k, k, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), mat)
    def cable(s, a, b, fleche=.3, r=.012, mat='noir', n=12, c='menu'):
        """A rope or a wire that sags."""
        a, b = V(a), V(b); pt = [a.lerp(b, i / n) - V(0, 0, 4 * fleche * i / n * (1 - i / n)) for i in range(n + 1)]
        for p, q in zip(pt, pt[1:]): s.poutre(p, q, r * 2, r * 2, mat, c)
    def tuyau(s, pts, r=.06, mat='rouille', n=10, c='gros', dur=False):
        """A round pipe through points."""
        pts = [V(p) for p in pts]; k = MAT[mat]['m']; L = 0
        for a, b in zip(pts, pts[1:]):
            d = (b - a); l = d.length; d /= l; w = d.cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); u = w.cross(d); T, U = [], []
            for i in range(n):
                q = [w * math.cos(2 * pi * j / n) * r + u * math.sin(2 * pi * j / n) * r for j in (i, i + 1)]; e = [2 * pi * r * j / n / k for j in (i, i + 1)]; P = [a + q[0], a + q[1], b + q[1], b + q[0]]; Z = [(e[0], L / k), (e[1], L / k), (e[1], (L + l) / k), (e[0], (L + l) / k)]; T += [[P[0], P[2], P[1]], [P[0], P[3], P[2]]]; U += [[Z[0], Z[2], Z[1]], [Z[0], Z[3], Z[2]]]
            s.tri(T, mat, U, c, dur); L += l
    def garde(s, a, b, h=1.0, mat='rouille', pas=1.4, r=.022, barreaux=0):
        """A railing between two points of a floor; it stops bodies, bullets pass."""
        a, b = V(a), V(b); L = (b - a).length; n = max(1, round(L / pas)); up = V(0, 0, 1)
        for k in (h, h * .52): s.poutre(a + up * k, b + up * k, r * 2, r * 2, mat, 'menu')
        for i in range(n + 1): p = a.lerp(b, i / n); s.poutre(p, p + up * h, r * 2.2, r * 2.2, mat, 'menu')
        for i in range(int(L / barreaux) if barreaux else 0): p = a.lerp(b, (i + .5) * barreaux / L); s.poutre(p + up * .06, p + up * h, r, r, mat, 'menu')
        s.dur([[a, b, b + up * h], [a, b + up * h, a + up * h]])
    # ---------- Objects ----------
    def objet(s, nom, x, y, z=0., d=0., t=1., c='menu', dur=True, penche=(0, 0)):
        """An object the game already has (fut, caisse, palettes, touret, d_banc…: liste_objets.txt), with its own pictures: weighs only its triangles."""
        if nom not in s.OBJ: s.OBJ[nom] = lit_objet(nom)
        parts, col = s.OBJ[nom]; M = np.array(Matrix.Rotation(rad(d), 3, 'Z') @ Matrix.Rotation(rad(penche[0]), 3, 'X') @ Matrix.Rotation(rad(penche[1]), 3, 'Y')) * t; o = np.array([x, y, z])
        for m, P, U in parts: s.tri(P @ M.T + o, m, U, 'feuil' if MAT[m].get('feuille') else c)
        if dur and len(col): s.dur(col @ M.T + o)
    def modele(s, chemin, x, y, z=0., d=0., taille=None, t=1., tris=4000, c='menu', dur='boite', penche=(0, 0), nom=None, m_tex=1024, garde=None, pose=True):
        """A free model (.glb, .gltf) fetched with prends_ph.py or Sketchfab: made lighter (tris), put on its feet. taille: its longest side in metres. dur: 'boite', 'exact' or None."""
        k = (chemin, tris)
        if k not in s.OBJ: s.OBJ[k] = lit_modele(chemin, tris, nom, m_tex, garde)
        parts, (lo, hi) = s.OBJ[k]; e = taille / max(hi - lo) if taille else t; M = np.array(Matrix.Rotation(rad(d), 3, 'Z') @ Matrix.Rotation(rad(penche[0]), 3, 'X') @ Matrix.Rotation(rad(penche[1]), 3, 'Y')) * e; b = np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2] if pose else 0]); o = np.array([x, y, z])
        for m, P, U in parts:
            Q = (P - b) @ M.T + o; s.tri(Q, m, U, 'feuil' if MAT[m].get('feuille') else c)
            if dur == 'exact': s.dur(Q)
        if dur == 'boite':
            h = (hi - lo) / 2; q = np.array([(i, j, k_) for k_ in (0, 1) for j in (-1, 1) for i in (-1, 1)], np.float64) * [h[0], h[1], hi[2] - lo[2]]; q = q @ M.T + o; s.dur([q[list(k_)] for a_, b_, c_, d_ in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)) for k_ in ((a_, b_, c_), (a_, c_, d_))])
    # ---------- Two halves alike ----------
    def repere(s): "Before one half is built: r = C.repere(); … ; C.miroir(r)."; return {k: len(v) for k, v in s.T.items()}, len(s.col), len(s.lampes)
    def miroir(s, r):
        """Everything put since repere() is put a second time on the other side (x -> -x): shapes, what stops bodies, lamps."""
        T0, n, l = r; f = np.array([-1, 1, 1], np.float32)
        for k in list(s.T):
            for P, U in s.T[k][T0.get(k, 0):len(s.T[k])]: s.T[k].append((P[:, ::-1] * f, U[:, ::-1].copy()))
        s.col += [P[:, ::-1] * f for P in s.col[n:len(s.col)]]; s.lampes += [(-q[0], *q[1:7], (-q[7][0], q[7][1], q[7][2])) for q in s.lampes[l:len(s.lampes)]]
    # ---------- Light, places ----------
    def soleil(s, cap, couleur=(1, .84, .62), force=6.6): "cap: where the light comes from [east, north, up]; force as in air.js"; s.soleil_ = (tuple(cap), tuple(couleur), force)
    def ciel(s, haut, bas, force=.55): "Colours of the sky overhead and at the horizon, and its strength (0.6 clear day with a sun of 6, 1.3 white sky without sun, 0.4 blue hour, 0.1 night)."; s.ciel_ = (tuple(haut), tuple(bas), force)
    def lampe(s, x, y, z, couleur=(1, .72, .42), watts=60., rayon=.07, cone=None, vers=(0, 0, -1)): s.lampes.append((x, y, z, tuple(couleur), watts, rayon, cone, tuple(vers)))
    def limites(s, poly, h=14., bas=-4.):
        """The edge nobody crosses: walls that only stop bodies."""
        p = shapely.geometry.polygon.orient(Polygon(poly), 1.); s.infos['lim'] = [[round(v, 2) for v in q] for q in p.exterior.coords[:-1]]; c = [V(*q, 0) for q in p.exterior.coords]; T = []
        for a, b in zip(c, c[1:]): u, w = V(0, 0, bas), V(0, 0, h); T += [[a + u, b + w, b + u], [a + u, a + w, b + w]]
        s.bord = np.array([[tuple(v) for v in t] for t in T], np.float32)
    def departs(s, A, B, drapeau, sites=()): "A, B: [x, y, z, where they look in degrees] of each team (its two players stand 1.2 m left and right); drapeau: x y z of the last seconds."; s.infos.update(A=list(A), B=list(B), drapeau=list(drapeau), sites=[list(q) for q in sites])
    def camera(s, nom, pos, vers, fov=62): "A place of the camera for the presentation (three are needed) or for the bench."; s.cam.append(dict(n=nom, p=list(pos), v=list(vers), f=fov))
    def air(s, **k): "The words of air.js: image, soleil, force, lum, teinte, brume, chaud, dens, base, fonte, rase, haut, sous, mouille, flaques, rais, plancher, film… (cap comes from soleil())."; s.infos['air'] = k
    def masque(s, f): "f(P, N, clair) -> 0..1 for every point of the light picture (numpy; P metres, N normal, clair: how much sky it sees): where the material « dessus » covers."; s.mask = f

def lierre_matiere():
    n = 'esct_lierre_d.webp'
    if not os.path.exists(f'{IM}/{n}'): import feuillage; feuillage.lierre(IM)
    matiere('lierre', None, 1, (2.7, 2.8, 2.0), .75, jeu=n, relief_jeu='esct_lierre_n.webp', feuille=1, coupe=.45)

# ---------- Objects of the game ----------
_P = {}; _MJ = {}
def packs():
    if not _P:
        for d in JEU:
            for f in sorted(os.listdir(d)):
                if f.endswith('.json') and os.path.exists(f'{d}/{f[:-5]}.bin'):
                    try: j = json.load(open(f'{d}/{f}'))
                    except Exception: continue
                    if not isinstance(j, dict): continue
                    for k in j.get('assets', {}): _P.setdefault(k, (f'{d}/{f[:-5]}.bin', j))
                    for k, v in (j.get('mats') or {}).items(): _MJ.setdefault(k, v)
    return _P
def lit_objet(nom, couche='near'):
    if nom not in packs(): raise KeyError('objet inconnu : ' + nom + ' (see liste_objets.txt)')
    f, j = _P[nom]; b = open(f, 'rb').read(); a = j['assets'][nom]; out = []
    for l in (couche, 'abri', 'in', 'meuble'):
        for p in a['parts'].get(l, []):
            q = np.frombuffer(b, np.uint16, p['n'] * 4, p['p']).reshape(-1, 4)[:, :3] / 65535 * np.array(p['sz']) + np.array(p['mn']); u = np.frombuffer(b, np.float32, p['n'] * 2, p['u']).reshape(-1, 2).copy(); u[:, 1] = 1 - u[:, 1]; x = np.frombuffer(b, np.uint32 if p['w'] else np.uint16, p['i'], p['x']); m = 'J ' + p['m']; k = j['mats'].get(p['m']) or _MJ[p['m']]
            if m not in MAT: matiere(m, None, 1, k.get('teinte') or (1, 1, 1), 1. if k.get('rugosite_metal') else k.get('rugosite', .85), 1 if k.get('rugosite_metal') and '_arm_' in k['rugosite_metal'] or k.get('metal', 0) > .5 else 0, jeu=k.get('couleur'), relief_jeu=k.get('relief'), arm_jeu=k.get('rugosite_metal'), verre=1 if k.get('verre') else 0, opacite=.3 if k.get('verre') else 0, feuille=1 if p['m'].startswith(('Feuilles', 'Loin', 'Ajour')) or 'shrub' in p['m'] else 0, coupe=.4)
            out.append((m, q[x].reshape(-1, 3, 3), u[x].reshape(-1, 3, 2)))
    c = a.get('col', {}); C = np.frombuffer(b, np.float32, c['n'] * 9, c['p']).reshape(-1, 3, 3) if c.get('n') else np.zeros((0, 3, 3)); return out, C
def lit_modele(chemin, tris, nom=None, taille=1024, garde=None):
    """Reads a .glb/.gltf with Blender: one list of triangles per material, its pictures become esct_<name>_*.webp."""
    av = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=chemin); ob = [o for o in bpy.data.objects if o not in av and o.type == 'MESH' and (garde is None or garde in o.name)]; nom = nom or os.path.splitext(os.path.basename(chemin))[0]; tot = sum(len(o.data.polygons) for o in ob) or 1; parts = []; dg = bpy.context.evaluated_depsgraph_get()
    for o in ob:
        if tot > tris: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = max(.003, tris / tot)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); mm = {}
    for o in ob:
        e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); n = len(me.loop_triangles)
        if not n: continue
        li = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('loops', li); mi = np.empty(n, np.int32); me.loop_triangles.foreach_get('material_index', mi); vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); W = np.array(o.matrix_world); P = co.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; uv = np.zeros(len(me.loops) * 2, np.float32)
        if me.uv_layers: (me.uv_layers.active or me.uv_layers[0]).data.foreach_get('uv', uv)
        uv = uv.reshape(-1, 2)
        for k in np.unique(mi):
            l = li.reshape(-1, 3)[mi == k]; ma = o.material_slots[k].material if k < len(o.material_slots) else None; key = f"M {nom} {ma.name if ma else 'x'}"
            if key not in MAT: _image_modele(key, ma, nom, taille)
            mm.setdefault(key, []).append((P[vi[l]], uv[l]))
        e.to_mesh_clear()
    for o in [o for o in bpy.data.objects if o not in av]: bpy.data.objects.remove(o)
    parts = [(k, np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v])) for k, v in mm.items()]; Q = np.concatenate([p.reshape(-1, 3) for _, p, _ in parts]); return parts, (Q.min(0), Q.max(0))
def _image_modele(key, ma, nom, taille):
    d = n = a = None; t = (1, 1, 1); fe = 0; rg = .8; mt = 0; base = 'esct_' + ''.join(c if c.isalnum() else '_' for c in key[2:].lower())
    if ma and ma.node_tree:
        b = next((x for x in ma.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None)
        def src(s):
            todo = [b.inputs[s]]
            while todo:
                for l in todo.pop().links:
                    if l.from_node.type == 'TEX_IMAGE' and l.from_node.image: return l.from_node.image
                    todo += [x for x in l.from_node.inputs if x.links]
        def ecrit(im, suf, tt, fait=lambda x: x):
            f = f'{IM}/{base}{suf}.webp'
            if not os.path.exists(f):
                w, h = im.size; q = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(q); q = q.reshape(h, w, 4)[::-1]; i = Image.fromarray((np.clip(fait(q), 0, 1) * 255).astype(np.uint8)); r = tt / max(w, h)
                if r < 1: i = i.resize((max(4, int(w * r)), max(4, int(h * r))), Image.LANCZOS)
                i.save(f, 'WEBP', quality=86 if suf == '_n' else 82, method=5)
            return f'{base}{suf}.webp'
        if b:
            i = src('Base Color'); al = src('Alpha'); fe = 1 if al else 0
            if i: d = ecrit(i, '_d', taille, (lambda q: q) if al else (lambda q: q[..., :3]))
            else: t = tuple(b.inputs['Base Color'].default_value[:3])
            i = src('Normal'); n = ecrit(i, '_n', taille, lambda q: q[..., :3]) if i else None; i = src('Roughness'); a = ecrit(i, '_a', 512, lambda q: np.stack([np.ones_like(q[..., 0]), q[..., 1], q[..., 2]], 2)) if i else None; rg = 1. if a else b.inputs['Roughness'].default_value; mt = 1 if a or b.inputs['Metallic'].default_value > .5 else 0
    matiere(key, None, 1, t, rg, mt, jeu=d, relief_jeu=n, arm_jeu=a, feuille=fe, coupe=.4)
