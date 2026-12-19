# Cité Lumière : boîte à outils Blender (bpy) pour modéliser les bâtiments du jeu
# Murs percés de vraies ouvertures, menuiseries, volets, balcons, toits avec épaisseur, ombres douces cuites,
# export compressé lu par src/assets.js. 1 unité Blender = 1 m ; dans le jeu 1 case = 10 m. Façade avant = -y.
import bpy, bmesh, math, random, os, json, zlib
import numpy as np
from mathutils import Vector, Matrix

REV = 0.24  # profondeur des tableaux de fenêtres

class S:  # état du modèle en cours
    BM = {}; GL = []; RL = []

def reset(seed=1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.BM = {}; S.GL = []; S.RL = []
    random.seed(seed)

def bmx(name):
    if name not in S.BM: S.BM[name] = bmesh.new()
    return S.BM[name]

def V3(p): return Vector(p) if not isinstance(p, Vector) else p

def quad(mat, a, b, c, d):
    bm = bmx(mat); bm.faces.new([bm.verts.new(V3(p)) for p in (a, b, c, d)])

def poly(mat, pts):
    bm = bmx(mat); bm.faces.new([bm.verts.new(V3(p)) for p in pts])

def box(mat, x0, x1, y0, y1, z0, z1, bev=0.0, cull=()):
    if x1 - x0 < 1e-4 or y1 - y0 < 1e-4 or z1 - z0 < 1e-4: return
    bm = bmx(mat)
    M = Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1))
    vs = bmesh.ops.create_cube(bm, size=1, matrix=M)['verts']
    fs = list({f for v in vs for f in v.link_faces})
    if bev > 0 and min(x1 - x0, y1 - y0, z1 - z0) > 2.5 * bev:
        es = list({e for v in vs for e in v.link_edges})
        res = bmesh.ops.bevel(bm, geom=vs + es, offset=bev, segments=1, affect='EDGES', profile=0.5)
        fs = list({f for f in fs if f.is_valid} | set(res['faces']))
    if z0 <= 0.001: cull = tuple(cull) + ((0, 0, -1),)
    if cull:
        dead = []
        for f in fs:
            if not f.is_valid: continue
            f.normal_update()
            if any(f.normal.dot(Vector(c)) > .98 for c in cull): dead.append(f)
        bmesh.ops.delete(bm, geom=dead, context='FACES_ONLY')

def cyl(mat, x, y, z0, z1, r, seg=8, r2=None, caps=True):
    bm = bmx(mat)
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=z1 - z0, matrix=Matrix.Translation((x, y, (z0 + z1) / 2)))

def tube(mat, p0, p1, r, seg=8, caps=True):
    """cylindre entre deux points (tuyaux, passerelles)"""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    M = Matrix.Translation((p0 + p1) / 2) @ q.to_matrix().to_4x4()
    bmesh.ops.create_cone(bmx(mat), cap_ends=caps, segments=seg, radius1=r, radius2=r, depth=d.length, matrix=M)

def slab(mat, top, t):
    """dalle épaisse : polygone du dessus (sens trigo vu du dessus/extérieur) + épaisseur t vers l'intérieur"""
    top = [V3(p) for p in top]
    n = (top[1] - top[0]).cross(top[2] - top[1]).normalized()
    bot = [p - n * t for p in top]
    poly(mat, top); poly(mat, bot[::-1])
    k = len(top)
    for i in range(k):
        j = (i + 1) % k; quad(mat, bot[i], bot[j], top[j], top[i])

class Fac:
    """repère d'une façade : o = coin bas-gauche vu de dehors, u = vers la droite, n = vers l'extérieur, z = haut"""
    def __init__(s, o, u, n, L): s.o, s.u, s.n, s.L = Vector(o), Vector(u), Vector(n), L
    def P(s, a, z, e=0.0): return s.o + s.u * a + s.n * e + Vector((0, 0, z))
    def box(s, mat, a0, a1, z0, z1, e0, e1, bev=0.0, back=None):
        p0, p1 = s.P(a0, z0, e0), s.P(a1, z1, e1)
        if back is None: back = abs(min(e0, e1)) < 1e-6
        box(mat, min(p0.x, p1.x), max(p0.x, p1.x), min(p0.y, p1.y), max(p0.y, p1.y), min(p0.z, p1.z), max(p0.z, p1.z), bev, (tuple(-s.n),) if back else ())
    def quad(s, mat, a0, a1, z0, z1, e=0.0):
        quad(mat, s.P(a0, z0, e), s.P(a1, z0, e), s.P(a1, z1, e), s.P(a0, z1, e))

def facades(x0, x1, y0, y1):
    """les 4 façades d'un rectangle : avant (-y), droite (+x), arrière (+y), gauche (-x)"""
    W, D = x1 - x0, y1 - y0
    return [('front', Fac((x0, y0, 0), (1, 0, 0), (0, -1, 0), W)), ('right', Fac((x1, y0, 0), (0, 1, 0), (1, 0, 0), D)),
            ('back', Fac((x1, y1, 0), (-1, 0, 0), (0, 1, 0), W)), ('left', Fac((x0, y1, 0), (0, -1, 0), (-1, 0, 0), D))]

def wall(F, mat, z0, z1, ops, ARC=10, rev=None, a0w=0.0, a1w=None):
    """mur de z0 à z1 percé d'ouvertures ops = [(a0, a1, b0, b1, cintré)] avec tableaux en creux"""
    R = REV if rev is None else rev; A1 = F.L if a1w is None else a1w
    us = sorted({a0w, A1} | {o[0] for o in ops} | {o[1] for o in ops})
    zs = sorted({z0, z1} | {o[2] for o in ops} | {(o[3] if not o[4] else o[3] - (o[1] - o[0]) / 2) for o in ops} | {o[3] for o in ops})
    zs = [z for z in zs if z0 - 1e-6 <= z <= z1 + 1e-6]
    def inside(a, z):
        for (a0, a1, b0, b1, ar) in ops:
            top = b1 - (a1 - a0) / 2 if ar else b1
            if a0 < a < a1 and b0 < z < top: return True
        return False
    def arch_cell(a, z):
        for o in ops:
            a0, a1, b0, b1, ar = o
            if ar and a0 < a < a1 and b1 - (a1 - a0) / 2 < z < b1: return o
        return None
    for i in range(len(us) - 1):
        for j in range(len(zs) - 1):
            am, zm = (us[i] + us[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
            if inside(am, zm): continue
            o = arch_cell(am, zm)
            if o:
                a0, a1, b0, b1, _ = o; r = (a1 - a0) / 2; ac, zs0 = a0 + r, b1 - r
                arc = [(ac - r * math.cos(math.pi * k / ARC), zs0 + r * math.sin(math.pi * k / ARC)) for k in range(ARC + 1)]
                half = ARC // 2
                for k in range(half): poly(mat, [F.P(*arc[k]), F.P(*arc[k + 1]), F.P(a0, b1)])
                for k in range(half, ARC): poly(mat, [F.P(*arc[k]), F.P(*arc[k + 1]), F.P(a1, b1)])
                continue
            F.quad(mat, us[i], us[i + 1], zs[j], zs[j + 1])
    for (a0, a1, b0, b1, ar) in ops:
        top = b1 - (a1 - a0) / 2 if ar else b1
        quad(mat, F.P(a0, b0, 0), F.P(a0, b0, -R), F.P(a0, top, -R), F.P(a0, top, 0))
        quad(mat, F.P(a1, b0, -R), F.P(a1, b0, 0), F.P(a1, top, 0), F.P(a1, top, -R))
        quad(mat, F.P(a0, b0, -R), F.P(a0, b0, 0), F.P(a1, b0, 0), F.P(a1, b0, -R))
        if ar:
            r = (a1 - a0) / 2; ac = a0 + r
            arc = [(ac - r * math.cos(math.pi * k / ARC), top + r * math.sin(math.pi * k / ARC)) for k in range(ARC + 1)]
            for k in range(ARC): quad(mat, F.P(*arc[k], 0), F.P(*arc[k], -R), F.P(*arc[k + 1], -R), F.P(*arc[k + 1], 0))
        else:
            quad(mat, F.P(a0, top, 0), F.P(a0, top, -R), F.P(a1, top, -R), F.P(a1, top, 0))

def half_disc(F, a0, a1, top, e, n=10):
    r = (a1 - a0) / 2; ac = a0 + r
    return [F.P(ac + r * math.cos(math.pi * k / n), top + r * math.sin(math.pi * k / n), e) for k in range(n + 1)]

def band(F, z0, z1, p, mat, bev=0.0):
    ext = p if abs(F.u.x) > .5 else 0.0
    F.box(mat, -ext, F.L + ext, z0, z1, 0, p, bev)

def glass(F, a0, a1, z0, z1, e, cell=None):
    S.GL.append(([F.P(a0, z0, e), F.P(a1, z0, e), F.P(a1, z1, e), F.P(a0, z1, e)], random.randrange(16) if cell is None else cell))

def glass_poly(pts, cell=None): S.GL.append((pts, random.randrange(16) if cell is None else cell))

def railing(F, a0, a1, z, e, h=0.95, sides=0.0, kind=0):
    S.RL.append((F.P(a0, z, e), F.P(a1, z, e), h, kind))
    if sides > 0:
        S.RL.append((F.P(a0, z, e - sides), F.P(a0, z, e), h, kind)); S.RL.append((F.P(a1, z, e), F.P(a1, z, e - sides), h, kind))

def casement(F, a0, a1, b0, b1, mat='frame', arch=False, transom=True, mullion=True, rev=None, t=0.07):
    """menuiserie dans l'embrasure : cadre, montant, imposte (bandes plates, légères), vitres un peu en retrait"""
    R = REV if rev is None else rev; e = -R + 0.07
    top = b1 - (a1 - a0) / 2 if arch else b1
    strips = [(a0, a1, b0, b0 + t), (a0, a0 + t, b0, top), (a1 - t, a1, b0, top), (a0, a1, top - t, top)]
    am = (a0 + a1) / 2; zt = b0 + (top - b0) * 0.74 if transom else top
    if mullion: strips.append((am - t / 2, am + t / 2, b0 + t, zt))
    if transom: strips.append((a0 + t, a1 - t, zt - t / 2, zt + t / 2))
    for (x0, x1, z0, z1) in strips: F.quad(mat, x0, x1, z0, z1, e)
    ge = e - .04; cell = random.randrange(16)
    rows = [(b0 + t, zt - t / 2), (zt + t / 2, top - t)] if transom else [(b0 + t, top - t)]
    for ri, (z0, z1) in enumerate(rows):
        cols = [(a0 + t, am - t / 2), (am + t / 2, a1 - t)] if mullion and ri == 0 else [(a0 + t, a1 - t)]
        for x0, x1 in cols: glass(F, x0, x1, z0, z1, ge, cell)
    if arch:
        glass_poly(half_disc(F, a0, a1, top, ge, 8), cell)
        arc = half_disc(F, a0, a1, top, e + .002, 8); inner = half_disc(F, a0 + t, a1 - t, top, e + .002, 8)
        for k in range(len(arc) - 1): quad(mat, inner[k], arc[k], arc[k + 1], inner[k + 1])

def surround(F, a0, a1, b0, b1, mat, w=0.15, p=0.045, sill=True):
    """encadrement : anneau plat en saillie + ses côtés extérieurs (pas de faces cachées)"""
    A0, A1, B1 = a0 - w, a1 + w, b1 + w
    for (x0, x1, z0, z1) in ((A0, a0, b0, B1), (a1, A1, b0, B1), (a0, a1, b1, B1)): F.quad(mat, x0, x1, z0, z1, p)
    quad(mat, F.P(A0, b0, 0), F.P(A0, b0, p), F.P(A0, B1, p), F.P(A0, B1, 0))
    quad(mat, F.P(A1, b0, p), F.P(A1, b0, 0), F.P(A1, B1, 0), F.P(A1, B1, p))
    quad(mat, F.P(A0, B1, 0), F.P(A0, B1, p), F.P(A1, B1, p), F.P(A1, B1, 0))
    if sill: F.box(mat, a0 - w - .05, a1 + w + .05, b0 - .1, b0, 0, p + .07)

def shutters(F, a0, a1, b0, b1, mat='shut', open_=True):
    """volets battants ouverts contre le mur : panneau + deux traverses"""
    w = (a1 - a0) / 2
    for s_ in (-1, 1):
        x0 = a0 - w - .02 if s_ < 0 else a1 + .02
        F.box(mat, x0, x0 + w, b0, b1, 0, .035)
        for k in range(1, 3): F.quad(mat, x0 + .03, x0 + w - .03, b0 + (b1 - b0) * k / 3 - .025, b0 + (b1 - b0) * k / 3 + .025, .045)

def window(F, a0, a1, b0, b1, mat='frame', **kw):
    casement(F, a0, a1, b0, b1, mat, **kw)

def gable_roof(x0, x1, y0, y1, zb, h, over, t, roof, fascia, gable_wall=None, axis='x', ends=True):
    """toit à deux pans avec épaisseur, débord et planches de rive ; faîtage selon x (ou y)"""
    if axis == 'y':  # on échange les rôles de x et y en construisant dans un repère tourné
        return _gable_y(x0, x1, y0, y1, zb, h, over, t, roof, fascia, gable_wall, ends)
    ym = (y0 + y1) / 2; hd = (y1 - y0) / 2 + over; k = h / ((y1 - y0) / 2)
    zl = zb - over * k  # bas du débord
    A, B = x0 - over, x1 + over
    slab(roof, [(A, ym - hd, zl), (B, ym - hd, zl), (B, ym, zb + h), (A, ym, zb + h)], t)
    slab(roof, [(B, ym + hd, zl), (A, ym + hd, zl), (A, ym, zb + h), (B, ym, zb + h)], t)
    if fascia:
        for yy, s in ((ym - hd, -1), (ym + hd, 1)): box(fascia, A, B, min(yy, yy - s * .04), max(yy, yy - s * .04), zl - t - .14, zl - t + .02)
        # rives sur les pignons
        for xx in (A - .02, B + .02):
            poly(fascia, [(xx, ym - hd, zl - t - .1), (xx, ym, zb + h - t - .1), (xx, ym, zb + h + .02), (xx, ym - hd, zl + .02)][:: (1 if xx > A else -1)])
            poly(fascia, [(xx, ym, zb + h - t - .1), (xx, ym + hd, zl - t - .1), (xx, ym + hd, zl + .02), (xx, ym, zb + h + .02)][:: (1 if xx > A else -1)])
    if gable_wall and ends:
        for xx, s in ((x0, -1), (x1, 1)):
            pts = [(xx, y0, zb), (xx, y1, zb), (xx, ym, zb + h)] if s > 0 else [(xx, y1, zb), (xx, y0, zb), (xx, ym, zb + h)]
            poly(gable_wall, pts)

def _gable_y(x0, x1, y0, y1, zb, h, over, t, roof, fascia, gable_wall, ends):
    xm = (x0 + x1) / 2; hd = (x1 - x0) / 2 + over; k = h / ((x1 - x0) / 2); zl = zb - over * k
    A, B = y0 - over, y1 + over
    slab(roof, [(xm - hd, B, zl), (xm - hd, A, zl), (xm, A, zb + h), (xm, B, zb + h)], t)
    slab(roof, [(xm + hd, A, zl), (xm + hd, B, zl), (xm, B, zb + h), (xm, A, zb + h)], t)
    if fascia:
        for xx, s in ((xm - hd, -1), (xm + hd, 1)): box(fascia, min(xx, xx - s * .04), max(xx, xx - s * .04), A, B, zl - t - .14, zl - t + .02)
        for yy in (A - .02, B + .02):
            poly(fascia, [(xm - hd, yy, zl - t - .1), (xm, yy, zb + h - t - .1), (xm, yy, zb + h + .02), (xm - hd, yy, zl + .02)][:: (1 if yy < B else -1)])
            poly(fascia, [(xm, yy, zb + h - t - .1), (xm + hd, yy, zl - t - .1), (xm + hd, yy, zl + .02), (xm, yy, zb + h + .02)][:: (1 if yy < B else -1)])
    if gable_wall and ends:
        poly(gable_wall, [(x0, y0, zb), (x1, y0, zb), (xm, y0, zb + h)]); poly(gable_wall, [(x1, y1, zb), (x0, y1, zb), (xm, y1, zb + h)])

def hip_roof(x0, x1, y0, y1, zb, h, over, t, roof, fascia):
    """toit à quatre pans avec épaisseur et débord"""
    W, D = x1 - x0, y1 - y0; k = h / (min(W, D) / 2); zl = zb - over * k
    A, B, C, E = x0 - over, x1 + over, y0 - over, y1 + over
    r = min(W, D) / 2 + over
    if W >= D: ra, rb = (A + r, (C + E) / 2), (B - r, (C + E) / 2)
    else: ra, rb = ((A + B) / 2, C + r), ((A + B) / 2, E - r)
    za = zb + h
    if W >= D:
        slab(roof, [(A, C, zl), (B, C, zl), (rb[0], rb[1], za), (ra[0], ra[1], za)], t)
        slab(roof, [(B, E, zl), (A, E, zl), (ra[0], ra[1], za), (rb[0], rb[1], za)], t)
        slab(roof, [(B, C, zl), (B, E, zl), (rb[0], rb[1], za)], t)
        slab(roof, [(A, E, zl), (A, C, zl), (ra[0], ra[1], za)], t)
    else:
        slab(roof, [(B, C, zl), (B, E, zl), (rb[0], rb[1], za), (ra[0], ra[1], za)], t)
        slab(roof, [(A, E, zl), (A, C, zl), (ra[0], ra[1], za), (rb[0], rb[1], za)], t)
        slab(roof, [(A, C, zl), (B, C, zl), (ra[0], ra[1], za)], t)
        slab(roof, [(B, E, zl), (A, E, zl), (rb[0], rb[1], za)], t)
    if fascia:
        box(fascia, A, B, C - .02, C + .02, zl - t - .14, zl - t + .02); box(fascia, A, B, E - .02, E + .02, zl - t - .14, zl - t + .02)
        box(fascia, A - .02, A + .02, C, E, zl - t - .14, zl - t + .02); box(fascia, B - .02, B + .02, C, E, zl - t - .14, zl - t + .02)

def flat_roof(x0, x1, y0, y1, z, mat, cap, ph=.45, pt=.2):
    """toit plat avec acrotère (muret) et couvertine"""
    poly(mat, [(x0 + pt, y0 + pt, z), (x1 - pt, y0 + pt, z), (x1 - pt, y1 - pt, z), (x0 + pt, y1 - pt, z)])
    for (a, b, c, d) in ((x0, x1, y0, y0 + pt), (x0, x1, y1 - pt, y1), (x0, x0 + pt, y0 + pt, y1 - pt), (x1 - pt, x1, y0 + pt, y1 - pt)):
        box(cap, a, b, c, d, z - .02, z + ph)
    e = .05  # couvertine : un anneau un peu plus large que le muret (pas une plaque sur tout le toit)
    for (a, b, c, d) in ((x0 - e, x1 + e, y0 - e, y0 + pt + e), (x0 - e, x1 + e, y1 - pt - e, y1 + e), (x0 - e, x0 + pt + e, y0 + pt + e, y1 - pt - e), (x1 - pt - e, x1 + e, y0 + pt + e, y1 - pt - e)):
        box(cap, a, b, c, d, z + ph, z + ph + .06)

def chimney(x, y, z0, z1, w, d, mat, cap, pots=2, potmat='pot'):
    box(mat, x - w / 2, x + w / 2, y - d / 2, y + d / 2, z0, z1)
    box(cap, x - w / 2 - .05, x + w / 2 + .05, y - d / 2 - .05, y + d / 2 + .05, z1, z1 + .1)
    for k in range(pots):
        yy = y - d / 2 + d * (k + .5) / pots if d > w else y; xx = x - w / 2 + w * (k + .5) / pots if w >= d else x
        cyl(potmat, xx, yy, z1 + .1, z1 + .38 + random.random() * .1, .075)

def ac_unit(x, y, z, mat='metal', dark='c_3a3f47'):
    box(mat, x - .45, x + .45, y - .35, y + .35, z, z + .55)
    for dx in (-.2, .2): cyl(dark, x + dx, y, z + .55, z + .58, .16, 10)

# ---------------- finition : objets, dépliage, ombres douces, export ----------------
def _obj(name, names):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    for mn in names:
        tmp = bpy.data.meshes.new('t'); S.BM[mn].to_mesh(tmp)
        mat = bpy.data.materials.get(mn) or bpy.data.materials.new(mn)
        if mn not in [m.name for m in me.materials]: me.materials.append(mat)
        idx = [m.name for m in me.materials].index(mn)
        for p in tmp.polygons: p.material_index = idx
        bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005)
    # fusionne les faces dans un même plan (murs découpés en cases) : beaucoup moins de triangles
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(.5), use_dissolve_boundaries=False, verts=bm.verts[:], edges=bm.edges[:], delimit={'MATERIAL'})
    bm.to_mesh(me); bm.free(); return ob

def finish(out, ts=1024, ao_dist=2.2, samples=96, smooth_angle=35, ground=True, extra=None):
    os.makedirs(out, exist_ok=True); sc = bpy.context.scene
    names = [n for n in S.BM if len(S.BM[n].faces)]
    B = _obj('BLD', names)
    # vitres
    gme = bpy.data.meshes.new('GLASS'); gbm = bmesh.new(); guv = gbm.loops.layers.uv.new('UVMap')
    for pts, k in S.GL:
        f = gbm.faces.new([gbm.verts.new(V3(p)) for p in pts])
        for l in f.loops: l[guv].uv = ((k + .5) / 16, .5)
    gbm.to_mesh(gme); gbm.free(); G = bpy.data.objects.new('GLASS', gme); sc.collection.objects.link(G); gme.materials.append(bpy.data.materials.new('glass'))
    # garde-corps (plans ajourés)
    rme = bpy.data.meshes.new('RAIL'); rbm = bmesh.new(); ruv = rbm.loops.layers.uv.new('UVMap')
    for p0, p1, h, kind in S.RL:
        L = (p1 - p0).length; v0 = kind * .5
        f = rbm.faces.new([rbm.verts.new(p) for p in (p0, p1, p1 + Vector((0, 0, h)), p0 + Vector((0, 0, h)))])
        for l, uv in zip(f.loops, [(0, v0), (L / .9, v0), (L / .9, v0 + .5), (0, v0 + .5)]): l[ruv].uv = uv
    rbm.to_mesh(rme); rbm.free(); R = bpy.data.objects.new('RAIL', rme); sc.collection.objects.link(R); rme.materials.append(bpy.data.materials.new('rail'))
    for p in B.data.polygons: p.use_smooth = True
    B.data.set_sharp_from_angle(angle=math.radians(smooth_angle))
    if ground:
        bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
    # dépliage pour la carte d'ombres
    bpy.ops.object.select_all(action='DESELECT'); B.select_set(True); bpy.context.view_layer.objects.active = B
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.003, area_weight=0, scale_to_bounds=False)
    bpy.ops.uv.pack_islands(rotate=True, margin=.003)
    bpy.ops.object.mode_set(mode='OBJECT')
    # coordonnées des matières qui se répètent : en mètres, u horizontal le long de la face, v vers le haut de la pente
    tl = B.data.uv_layers.new(name='TILE'); B.data.uv_layers.active = B.data.uv_layers['UVMap']
    Z = Vector((0, 0, 1))
    for pg in B.data.polygons:
        n = pg.normal
        if abs(n.z) > .97: ua, va = Vector((1, 0, 0)), Vector((0, 1, 0))
        else:
            ua = Z.cross(n).normalized(); va = n.cross(ua).normalized()
        for li in pg.loop_indices:
            co = B.data.vertices[B.data.loops[li].vertex_index].co
            tl.data[li].uv = (co.dot(ua), co.dot(va))
    # ombres douces (occlusion ambiante) ; les garde-corps ajourés ne font pas d'ombre pleine
    R.hide_render = True
    img = bpy.data.images.new('ao', ts, ts, alpha=False, float_buffer=True); img.colorspace_settings.name = 'Non-Color'
    for ms in B.data.materials:
        ms.use_nodes = True; nt = ms.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = img
        for x in nt.nodes: x.select = False
        n.select = True; nt.nodes.active = n
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples
    w = bpy.data.worlds.new('W'); sc.world = w; w.light_settings.distance = ao_dist
    sc.render.bake.margin = 8; sc.render.bake.use_clear = True
    bpy.ops.object.select_all(action='DESELECT'); B.select_set(True); bpy.context.view_layer.objects.active = B
    bpy.ops.object.bake(type='AO', margin=8, uv_layer='UVMap')
    ao = np.array(img.pixels[:], dtype=np.float32).reshape(ts, ts, 4)[..., 0]
    ao = ao.reshape(ts // 2, 2, ts // 2, 2).mean((1, 3)); h2 = ts // 2
    o = bpy.data.images.new('ao2', h2, h2, alpha=False); g = np.clip(ao, 0, 1)[..., None]
    o.pixels[:] = np.concatenate([g, g, g, np.ones_like(g)], 2).ravel()
    o.filepath_raw = os.path.join(out, 'ao.jpg'); o.file_format = 'JPEG'; sc.render.image_settings.quality = 82; o.save()
    # export binaire
    meta, blobs = [], b''
    for ob, two in ((B, True), (G, False), (R, False)):
        if not len(ob.data.polygons): continue
        for m, b in _export(ob, two):
            m['off'] = len(blobs); meta.append(m); blobs += b
    comp = zlib.compressobj(9, zlib.DEFLATED, -15); comp = comp.compress(blobs) + comp.flush()
    open(os.path.join(out, 'model.bin'), 'wb').write(comp)
    info = {'parts': meta}
    if extra: info.update(extra)
    json.dump(info, open(os.path.join(out, 'meta.json'), 'w'))
    tris = sum(m['ni'] for m in meta) // 3
    print('MODEL', out, 'tris', tris, 'bytes', len(comp), 'parts', ','.join(m['mat'] for m in meta))

def _export(o, two):
    me = o.data; me.calc_loop_triangles(); cn = me.corner_normals
    uva = me.uv_layers['UVMap'].data; uvt = me.uv_layers['TILE'].data if two else None
    groups = {}
    for t in me.loop_triangles:
        verts, idx, key = groups.setdefault(t.material_index, ([], [], {}))
        for li in t.loops:
            v = me.vertices[me.loops[li].vertex_index].co; n = cn[li].vector; a = uva[li].uv; b = uvt[li].uv if two else a
            sc_ = 100 if two else 1000
            k = (round(v.x * .1, 4), round(v.z * .1, 4), round(-v.y * .1, 4), round(n.x * 127), round(n.z * 127), round(-n.y * 127), round(b.x * sc_), round(b.y * sc_), round(a.x * 65535), round(a.y * 65535))
            if k not in key: key[k] = len(verts); verts.append(k)
            idx.append(key[k])
    out = []
    for mi, (verts, idx, key) in sorted(groups.items()):
        Va = np.array(verts, dtype=np.float64); P = Va[:, :3]; mn, mx = P.min(0), P.max(0); sp = np.maximum(mx - mn, 1e-6)
        q = np.round((P - mn) / sp * 65535).astype('<u2'); nn = np.clip(Va[:, 3:6], -127, 127).astype('i1')
        uv = np.clip(Va[:, 6:8], -32768, 32767).astype('<i2'); uv2 = np.clip(Va[:, 8:10], 0, 65535).astype('<u2')
        ix = np.array(idx, dtype='<u2' if len(verts) < 65536 else '<u4')
        pad = lambda b: b + b'\0' * ((-len(b)) % 4)
        blob = pad(q.tobytes()) + pad(nn.tobytes()) + uv.tobytes() + (uv2.tobytes() if two else b'') + ix.tobytes()
        out.append(({'mat': o.data.materials[mi].name, 'nv': len(verts), 'ni': len(idx), 'min': [float(x) for x in mn], 'max': [float(x) for x in mx], 'tile': two, 'us': 100 if two else 1000}, blob))
    return out
