# Cité Lumière : immeuble « pierre de taille + toit en zinc » modélisé et cuit dans Blender (bpy)
# usage : python haussmann.py OUTDIR [floors] [seed]
import bpy, bmesh, math, random, sys, os, json
from mathutils import Vector, Matrix

OUT = sys.argv[1]; NFL = int(sys.argv[2]) if len(sys.argv) > 2 else 4; SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
os.makedirs(OUT, exist_ok=True)
random.seed(SEED)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------------- dimensions (mètres) ----------------
W, D = 8.6, 7.2            # façade avant (x) et côté (y) ; avant = -y
GH, FHM = 3.9, 3.2         # rez-de-chaussée, étage courant
H = GH + NFL * FHM         # haut des murs
BF, BS = 3, 2              # travées avant / côté
REV = 0.26                 # profondeur des tableaux de fenêtres

BM = {}                    # matériau -> bmesh
def bmx(name):
    if name not in BM: BM[name] = bmesh.new()
    return BM[name]

def quad(mat, a, b, c, d):
    bm = bmx(mat); vs = [bm.verts.new(p) for p in (a, b, c, d)]; bm.faces.new(vs)

def poly(mat, pts):
    bm = bmx(mat); vs = [bm.verts.new(p) for p in pts]; bm.faces.new(vs)

def box(mat, x0, x1, y0, y1, z0, z1, bev=0.0, cull=()):
    bm = bmx(mat)
    M = Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1))
    r = bmesh.ops.create_cube(bm, size=1, matrix=M); vs = r['verts']
    fs = list({f for v in vs for f in v.link_faces})
    if bev > 0:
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
    return vs

def cyl(mat, x, y, z0, z1, r, seg=8):
    bm = bmx(mat)
    M = Matrix.Translation((x, y, (z0 + z1) / 2))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r * .9, depth=z1 - z0, matrix=M)

def prism(mat, x0, x1, y0, y1, z0, z1, axis='x'):
    # toit à deux pans : faîtage selon l'axe donné
    if axis == 'x':
        ym = (y0 + y1) / 2
        poly(mat, [(x0, y0, z0), (x1, y0, z0), (x1, ym, z1), (x0, ym, z1)])
        poly(mat, [(x1, y1, z0), (x0, y1, z0), (x0, ym, z1), (x1, ym, z1)])
        poly(mat, [(x0, y0, z0), (x0, ym, z1), (x0, y1, z0)]); poly(mat, [(x1, y1, z0), (x1, ym, z1), (x1, y0, z0)])
    else:
        xm = (x0 + x1) / 2
        poly(mat, [(x0, y1, z0), (x0, y0, z0), (xm, y0, z1), (xm, y1, z1)])
        poly(mat, [(x1, y0, z0), (x1, y1, z0), (xm, y1, z1), (xm, y0, z1)])
        poly(mat, [(x0, y0, z0), (x1, y0, z0), (xm, y0, z1)]); poly(mat, [(x1, y1, z0), (x0, y1, z0), (xm, y1, z1)])

# ---------------- repère d'une façade ----------------
class Fac:
    """o = coin bas-gauche (vu de dehors), u = vers la droite, n = vers l'extérieur ; z = haut"""
    def __init__(s, o, u, n, L): s.o, s.u, s.n, s.L = Vector(o), Vector(u), Vector(n), L
    def P(s, a, z, e=0.0): return s.o + s.u * a + s.n * e + Vector((0, 0, z))
    def box(s, mat, a0, a1, z0, z1, e0, e1, bev=0.0, back=None):
        p0, p1 = s.P(a0, z0, e0), s.P(a1, z1, e1)
        if back is None: back = abs(min(e0, e1)) < 1e-6   # collé au mur : la face arrière ne se voit jamais
        box(mat, min(p0.x, p1.x), max(p0.x, p1.x), min(p0.y, p1.y), max(p0.y, p1.y), min(p0.z, p1.z), max(p0.z, p1.z), bev, (tuple(-s.n),) if back else ())
    def quad(s, mat, a0, a1, z0, z1, e=0.0):
        quad(mat, s.P(a0, z0, e), s.P(a1, z0, e), s.P(a1, z1, e), s.P(a0, z1, e))

def wall(F, mat, z0, z1, ops, ARC=10):
    """mur plein de z0 à z1 percé d'ouvertures ops = [(a0, a1, b0, b1, arch)] ; tableaux en creux de REV"""
    us = sorted({0.0, F.L} | {o[0] for o in ops} | {o[1] for o in ops})
    zs = sorted({z0, z1} | {o[2] for o in ops} | {(o[3] if not o[4] else o[3] - (o[1] - o[0]) / 2) for o in ops} | {o[3] for o in ops})
    def inside(a, z):
        for (a0, a1, b0, b1, ar) in ops:
            top = b1 - (a1 - a0) / 2 if ar else b1
            if a0 < a < a1 and b0 < z < top: return True
        return False
    def in_arch_cell(a, z):
        for o in ops:
            a0, a1, b0, b1, ar = o
            if ar and a0 < a < a1 and b1 - (a1 - a0) / 2 < z < b1: return o
        return None
    for i in range(len(us) - 1):
        for j in range(len(zs) - 1):
            am, zm = (us[i] + us[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2
            if inside(am, zm): continue
            o = in_arch_cell(am, zm)
            if o:
                a0, a1, b0, b1, _ = o; r = (a1 - a0) / 2; ac, zs0 = a0 + r, b1 - r
                arc = [(ac - r * math.cos(math.pi * k / ARC), zs0 + r * math.sin(math.pi * k / ARC)) for k in range(ARC + 1)]
                half = ARC // 2
                # deux éventails depuis les coins hauts
                for k in range(half):
                    poly(mat, [F.P(a0, b1), F.P(*arc[k + 1]), F.P(*arc[k])][::-1])
                for k in range(half, ARC):
                    poly(mat, [F.P(a1, b1), F.P(*arc[k + 1]), F.P(*arc[k])][::-1])
                continue
            F.quad(mat, us[i], us[i + 1], zs[j], zs[j + 1])
    # tableaux (embrasures)
    for (a0, a1, b0, b1, ar) in ops:
        top = b1 - (a1 - a0) / 2 if ar else b1
        quad(mat, F.P(a0, b0, 0), F.P(a0, b0, -REV), F.P(a0, top, -REV), F.P(a0, top, 0))       # gauche
        quad(mat, F.P(a1, b0, -REV), F.P(a1, b0, 0), F.P(a1, top, 0), F.P(a1, top, -REV))       # droite
        quad(mat, F.P(a0, b0, -REV), F.P(a0, b0, 0), F.P(a1, b0, 0), F.P(a1, b0, -REV))         # appui
        if ar:
            r = (a1 - a0) / 2; ac = a0 + r
            arc = [(ac - r * math.cos(math.pi * k / ARC), top + r * math.sin(math.pi * k / ARC)) for k in range(ARC + 1)]
            for k in range(ARC):
                quad(mat, F.P(*arc[k], 0), F.P(*arc[k], -REV), F.P(*arc[k + 1], -REV), F.P(*arc[k + 1], 0))
        else:
            quad(mat, F.P(a0, top, 0), F.P(a0, top, -REV), F.P(a1, top, -REV), F.P(a1, top, 0))    # linteau

def half_disc(F, a0, a1, top, e, n=10):
    r = (a1 - a0) / 2; ac = a0 + r
    return [F.P(ac + r * math.cos(math.pi * k / n), top + r * math.sin(math.pi * k / n), e) for k in range(n + 1)]

def band(F, z0, z1, p, mat='stone', bev=.02):
    ext = p if abs(F.u.x) > .5 else 0.0
    F.box(mat, -ext, F.L + ext, z0, z1, 0, p, bev)

GL = []  # vitres : (coins, cellule de palette)
def glass(F, a0, a1, z0, z1, e):
    GL.append(([F.P(a0, z0, e), F.P(a1, z0, e), F.P(a1, z1, e), F.P(a0, z1, e)], random.randrange(16)))

RL = []  # garde-corps : (p0, p1, z0, h)
def railing(F, a0, a1, z, e, h=0.95, sides=0.0):
    RL.append((F.P(a0, z, e), F.P(a1, z, e), h))
    if sides > 0:
        RL.append((F.P(a0, z, e - sides), F.P(a0, z, e), h)); RL.append((F.P(a1, z, e), F.P(a1, z, e - sides), h))

def casement(F, a0, a1, b0, b1, mat='frame', arch=False, transom=True):
    """menuiserie : cadre, montant central, imposte, vitres"""
    e = -REV + 0.07; t = 0.07; d = 0.06
    top = b1 - (a1 - a0) / 2 if arch else b1
    F.box(mat, a0, a1, b0, b0 + t, e - d, e, back=True)            # traverse basse
    F.box(mat, a0, a0 + t, b0, top, e - d, e, back=True); F.box(mat, a1 - t, a1, b0, top, e - d, e, back=True)
    F.box(mat, a0, a1, top - t, top, e - d, e, back=True)
    am = (a0 + a1) / 2
    zt = b0 + (top - b0) * 0.74 if transom else top
    F.box(mat, am - t / 2, am + t / 2, b0, zt, e - d, e, back=True)  # montant central
    if transom: F.box(mat, a0, a1, zt - t / 2, zt + t / 2, e - d, e, back=True)
    for z0, z1 in ([(b0 + t, zt - t / 2), (zt + t / 2, top - t)] if transom else [(b0 + t, top - t)]):
        for x0, x1 in ([(a0 + t, am - t / 2), (am + t / 2, a1 - t)] if z1 - z0 > 0 and z0 < zt else [(a0 + t, a1 - t)]):
            glass(F, x0, x1, z0, z1, e - d * .6)
    if arch:  # vitre du cintre (demi-disque) + petits bois rayonnants
        GL.append((half_disc(F, a0, a1, top, e - d * .6), random.randrange(16)))
        r = (a1 - a0) / 2; am = (a0 + a1) / 2
        for k in (1, 2, 3):
            th = math.pi * k / 4; cx, cz = am - math.cos(th) * r * .5, top + math.sin(th) * r * .5
            F.box(mat, cx - .025, cx + .025, cz - .025, cz + .025, e - d, e, back=True)

def surround(F, a0, a1, b0, b1, w=0.16, p=0.045, mat='stone'):
    F.box(mat, a0 - w, a0, b0, b1 + w, 0, p); F.box(mat, a1, a1 + w, b0, b1 + w, 0, p); F.box(mat, a0 - w, a1 + w, b1, b1 + w, 0, p)

# ---------------- les quatre façades ----------------
facs = [
    ('front', Fac((-W / 2, -D / 2, 0), (1, 0, 0), (0, -1, 0), W), BF, True),
    ('right', Fac((W / 2, -D / 2, 0), (0, 1, 0), (1, 0, 0), D), BS, False),
    ('back', Fac((W / 2, D / 2, 0), (-1, 0, 0), (0, 1, 0), W), BF, True),
    ('left', Fac((-W / 2, D / 2, 0), (0, -1, 0), (-1, 0, 0), D), BS, False),
]
for name, F, nb, main in facs:
    bay = F.L / nb
    # rez-de-chaussée : arcades en pierre à refends, vitrines ou porte
    ops = []
    for i in range(nb):
        c = (i + .5) * bay; w2 = min(1.0, bay * .36)
        ops.append((c - w2, c + w2, 0.0, GH - 0.55, True))
    wall(F, 'rustic', 0, GH, ops)
    for i, (a0, a1, b0, b1, ar) in enumerate(ops):
        if name == 'front' and i == nb // 2:  # porte cochère en bois
            top = b1 - (a1 - a0) / 2; e = -REV + .05
            F.box('door', a0, a1, 0, top, e - .08, e); r = (a1 - a0) / 2
            poly('door', half_disc(F, a0, a1, top, e))
            F.box('frame', (a0 + a1) / 2 - .02, (a0 + a1) / 2 + .02, 0, top, e, e + .02)
        else:
            F.box('shop', a0, a1, 0, 0.5, -REV + .02, -REV + .12)  # allège de vitrine
            casement(F, a0, a1, 0.5, b1, 'shop', arch=True, transom=False)
        # clé d'arc
        F.box('stone', (a0 + a1) / 2 - .14, (a0 + a1) / 2 + .14, b1 - .1, b1 + .28, 0, .07, .02)
    # bandeau + corniche du rez-de-chaussée
    band(F, GH - .05, GH + .22, .14)
    # étages
    for f in range(NFL):
        z = GH + f * FHM; noble = f == 0; filant = f == 0 or f == NFL - 1
        ops = []
        for i in range(nb):
            c = (i + .5) * bay; w2 = .62
            ops.append((c - w2, c + w2, z + .22, z + .22 + (2.45 if noble else 2.3), False))
        wall(F, 'stone', z, z + FHM, ops)
        for (a0, a1, b0, b1, _) in ops:
            casement(F, a0, a1, b0, b1, 'frame')
            surround(F, a0, a1, b0, b1)
            if noble:  # fronton sur consoles
                F.box('stone', a0 - .3, a1 + .3, b1 + .16, b1 + .3, 0, .22, .03)
                for a in (a0 - .26, a1 + .16): F.box('stone', a, a + .1, b1 - .1, b1 + .16, 0, .16, .01)
            else:
                F.box('stone', a0 - .22, a1 + .22, b1 + .16, b1 + .26, 0, .12, .02)
            if not filant:  # balconnet
                F.box('stone', a0 - .08, a1 + .08, b0 - .12, b0, 0, .18, .02)
                railing(F, a0 - .05, a1 + .05, b0, .16, .85, .14)
        if filant and main:  # balcon filant sur consoles
            F.box('stone', -.25, F.L + .25, z + .05, z + .22, 0, .85, .03)
            for i in range(nb + 1):
                a = i * bay + (-.0 if 0 < i < nb else (.25 if i == 0 else -.35))
                F.box('stone', a - .06, a + .06, z - .35, z + .05, 0, .6, .015)
            railing(F, -.25, F.L + .25, z + .22, .83, .95, .0)
        elif filant:
            for (a0, a1, b0, b1, _) in ops:
                F.box('stone', a0 - .08, a1 + .08, b0 - .12, b0, 0, .18, .02); railing(F, a0 - .05, a1 + .05, b0, .16, .85, .14)
        # bandeau d'étage (cordon)
        band(F, z + .02, z + .22, .07)
    # chaînes d'angle (refends en harpe)
    par = 0 if abs(F.u.x) > .5 else 1
    for k in range(int((H - GH - .3) / .55)):
        z0 = GH + .24 + k * .55; lng = .62 if (k + par) % 2 else .4
        F.box('stone', 0, lng, z0, z0 + .5, 0, .035, .012); F.box('stone', F.L - lng, F.L, z0, z0 + .5, 0, .035, .012)

# grande corniche en quatre ressauts
for (ov, z0, z1) in [(.06, H, H + .14), (.16, H + .14, H + .24), (.34, H + .24, H + .36), (.42, H + .36, H + .52)]:
    box('stone', -W / 2 - ov, W / 2 + ov, -D / 2 - ov, D / 2 + ov, z0, z1, .02)
# modillons sous la corniche
for name, F, nb, main in facs:
    n = int(F.L / .55)
    for k in range(n):
        a = (k + .5) * F.L / n; F.box('stone', a - .06, a + .06, H + .02, H + .24, 0, .3)

# ---------------- toit mansardé en zinc + lucarnes ----------------
ZB = H + .52; I0 = .12; MH, MI, TH, TI = 2.9, .95, .9, 1.9
def ring(z, ins): return [(-W / 2 + ins, -D / 2 + ins, z), (W / 2 - ins, -D / 2 + ins, z), (W / 2 - ins, D / 2 - ins, z), (-W / 2 + ins, D / 2 - ins, z)]
r0, r1, r2 = ring(ZB, -.3 + I0 + .3), ring(ZB + MH, MI), ring(ZB + MH + TH, MI + TI)
for k in range(4):
    j = (k + 1) % 4
    poly('zinc', [r0[k], r0[j], r1[j], r1[k]]); poly('zinc', [r1[k], r1[j], r2[j], r2[k]])
poly('zinc', r2)
# brisis : rive en zinc (bourrelet)
for k in range(4):
    j = (k + 1) % 4; a, b = Vector(r1[k]), Vector(r1[j])
    box('zincD', min(a.x, b.x) - .05, max(a.x, b.x) + .05, min(a.y, b.y) - .05, max(a.y, b.y) + .05, ZB + MH - .06, ZB + MH + .06)
# lucarnes
for name, F, nb, main in facs:
    bay = F.L / nb
    for i in range(nb):
        c = (i + .5) * bay; w2 = .55; e = -(I0 + .03)        # devant de la lucarne
        z0, z1 = ZB + .25, ZB + 2.05
        ops = [(c - .36, c + .36, z0 + .25, z1 - .15, True)]
        # joues + face (pierre), percée d'une fenêtre cintrée
        Fl = Fac(F.P(c - w2, 0, e), F.u, F.n, 2 * w2)
        wall(Fl, 'stone', z0, z1, [(o[0] - (c - w2), o[1] - (c - w2), o[2], o[3], o[4]) for o in ops], 8)
        for (a0, a1, b0, b1, ar) in ops: casement(F if False else Fl, a0 - (c - w2), a1 - (c - w2), b0, b1, 'frame', arch=True, transom=False)
        p0, p1 = F.P(c - w2, z0, e), F.P(c + w2, z0, e - 1.6)
        # joues en zinc
        F.box('zinc', c - w2 - .04, c - w2, z0, z1, e - 1.7, e); F.box('zinc', c + w2, c + w2 + .04, z0, z1, e - 1.7, e)
        # fronton cintré : corniche + chapeau en zinc
        F.box('stone', c - w2 - .1, c + w2 + .1, z1, z1 + .14, e - 1.7, e + .1, .02)
        pa, pb = F.P(c - w2 - .12, z1 + .14, e + .12), F.P(c + w2 + .12, z1 + .14, e - 1.7)
        prism('zinc', min(pa.x, pb.x), max(pa.x, pb.x), min(pa.y, pb.y), max(pa.y, pb.y), z1 + .14, z1 + .62, 'y' if abs(F.u.x) > .5 else 'x')
        # appui
        F.box('stone', c - .45, c + .45, z0 + .15, z0 + .25, e, e + .12, .015)

# souches de cheminée sur les murs mitoyens, avec mitrons en terre cuite
for sx in (-1, 1):
    for yy in (-D / 4, D / 4):
        x0 = sx * (W / 2 - .75); zt = ZB + MH + TH + .45
        box('chim', x0 - .24, x0 + .24, yy - .62, yy + .62, ZB + 1.2, zt, .02)
        box('stone', x0 - .29, x0 + .29, yy - .67, yy + .67, zt, zt + .12, .02)
        for k in range(4):
            cyl('pot', x0, yy - .45 + k * .3, zt + .12, zt + .45 + random.random() * .12, .085)
# lanterneau sur le toit
box('zincD', -.6, .6, -.4, .4, ZB + MH + TH, ZB + MH + TH + .45, .03)

# sol (pour l'occlusion seulement)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); ground = bpy.context.object; ground.name = 'GROUND'

# ---------------- matériaux procéduraux ----------------
def nodes_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); bs = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(bs.outputs[0], out.inputs[0])
    return m, nt, bs

def facade_vec(nt):
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'ADD'; nt.links.new(sp.outputs[0], ad.inputs[0]); nt.links.new(sp.outputs[1], ad.inputs[1])
    cb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(ad.outputs[0], cb.inputs[0]); nt.links.new(sp.outputs[2], cb.inputs[1])
    return cb.outputs[0], tc

def stone_mat(name, base, rw, bw, mort, bump):
    m, nt, bs = nodes_mat(name); v, tc = facade_vec(nt)
    br = nt.nodes.new('ShaderNodeTexBrick'); br.offset = .5
    br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = mort; br.inputs['Brick Width'].default_value = bw; br.inputs['Row Height'].default_value = rw
    br.inputs['Mortar Smooth'].default_value = .2; br.inputs['Bias'].default_value = 0
    c = Vector(base)
    br.inputs['Color1'].default_value = (*c, 1); br.inputs['Color2'].default_value = (*(c * .94), 1); br.inputs['Mortar'].default_value = (*(c * .78), 1)
    nt.links.new(v, br.inputs['Vector'])
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .9; no.inputs['Detail'].default_value = 8; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    no2 = nt.nodes.new('ShaderNodeTexNoise'); no2.inputs['Scale'].default_value = 14; no2.inputs['Detail'].default_value = 4; nt.links.new(tc.outputs['Object'], no2.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .35
    nt.links.new(br.outputs['Color'], mx.inputs[6]); nt.links.new(no.outputs['Color'], mx.inputs[7])
    mx2 = nt.nodes.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; mx2.blend_type = 'OVERLAY'; mx2.inputs[0].default_value = .12
    nt.links.new(mx.outputs[2], mx2.inputs[6]); nt.links.new(no2.outputs['Color'], mx2.inputs[7])
    nt.links.new(mx2.outputs[2], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = .85
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
    nt.links.new(br.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

def zinc_mat(name, base, seams=True):
    m, nt, bs = nodes_mat(name); v, tc = facade_vec(nt)
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.5; no.inputs['Detail'].default_value = 6; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .3
    mx.inputs[6].default_value = (*base, 1); nt.links.new(no.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = .45; bs.inputs['Metallic'].default_value = .3
    if seams:
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'; wv.wave_profile = 'SAW'
        wv.inputs['Scale'].default_value = 1.0 / 0.55 / 1.0; nt.links.new(v, wv.inputs['Vector'])
        # la texture « Wave » a une période de 1/scale environ ; on veut un joint debout tous les 55 cm
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .9; mr.inputs['From Max'].default_value = 1.0
        nt.links.new(wv.outputs['Fac'], mr.inputs['Value'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .03
        nt.links.new(mr.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

def paint_mat(name, base, rough=.5):
    m, nt, bs = nodes_mat(name); bs.inputs['Base Color'].default_value = (*base, 1); bs.inputs['Roughness'].default_value = rough; return m

def lin(h):  # couleur sRGB -> linéaire
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)

MATS = {
    'stone': stone_mat('stone', lin('#dacdb3'), .52, 1.35, .006, .25),
    'rustic': stone_mat('rustic', lin('#d3c5aa'), .5, 60.0, .035, 1.0),
    'chim': stone_mat('chim', lin('#cdb89c'), .4, .9, .01, .3),
    'zinc': zinc_mat('zinc', lin('#7f8c96')),
    'zincD': zinc_mat('zincD', lin('#6c7781'), False),
    'frame': paint_mat('frame', lin('#ece8de'), .45),
    'shop': paint_mat('shop', lin(random.choice(['#1f3b30', '#1d1f22', '#5a1e22', '#22344f'])), .4),
    'door': paint_mat('door', lin('#4a2d1c'), .55),
    'pot': paint_mat('pot', lin('#b8643f'), .8),
}

# ---------------- objets ----------------
def mk_obj(name, bms_names):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    obj = bpy.data.objects.new(name, me); sc.collection.objects.link(obj)
    for mn in bms_names:
        if mn not in BM: continue
        tmp = bpy.data.meshes.new('t'); BM[mn].to_mesh(tmp)
        if mn not in [ms.name for ms in obj.data.materials]: obj.data.materials.append(MATS[mn])
        idx = [ms.name for ms in obj.data.materials].index(mn)
        for p in tmp.polygons: p.material_index = idx
        bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005)
    bm.to_mesh(me); bm.free()
    return obj

B = mk_obj('BLD', ['stone', 'rustic', 'chim', 'zinc', 'zincD', 'frame', 'shop', 'door', 'pot'])
# vitres
gme = bpy.data.meshes.new('GLASS'); gbm = bmesh.new(); guv = gbm.loops.layers.uv.new('UVMap')
for pts, k in GL:
    f = gbm.faces.new([gbm.verts.new(p) for p in pts])
    for l in f.loops: l[guv].uv = ((k + .5) / 16, .5)
gbm.to_mesh(gme); gbm.free(); G = bpy.data.objects.new('GLASS', gme); sc.collection.objects.link(G)
gm = paint_mat('glass', lin('#2b3540'), .08); G.data.materials.append(gm)
# garde-corps
rme = bpy.data.meshes.new('RAIL'); rbm = bmesh.new(); ruv = rbm.loops.layers.uv.new('UVMap')
for p0, p1, h in RL:
    L = (p1 - p0).length
    f = rbm.faces.new([rbm.verts.new(p) for p in (p0, p1, p1 + Vector((0, 0, h)), p0 + Vector((0, 0, h)))])
    for l, uv in zip(f.loops, [(0, 0), (L / .9, 0), (L / .9, 1), (0, 1)]): l[ruv].uv = uv
rbm.to_mesh(rme); rbm.free(); R = bpy.data.objects.new('RAIL', rme); sc.collection.objects.link(R)
rm = paint_mat('rail', lin('#1c1e21'), .5); R.data.materials.append(rm)

# lissage par angle (les chanfreins restent nets)
for o in (B,):
    for p in o.data.polygons: p.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(35))

# ---------------- dépliage et cuisson ----------------
bpy.ops.object.select_all(action='DESELECT'); B.select_set(True); bpy.context.view_layer.objects.active = B
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.003, area_weight=0, scale_to_bounds=False)
bpy.ops.uv.pack_islands(rotate=True, margin=.003)
bpy.ops.object.mode_set(mode='OBJECT')

# coordonnées « tuile » (en mètres, alignées sur le monde) pour les textures qui se répètent
tl = B.data.uv_layers.new(name='TILE'); B.data.uv_layers.active = B.data.uv_layers['UVMap']
for poly in B.data.polygons:
    n = poly.normal
    for li in poly.loop_indices:
        co = B.data.vertices[B.data.loops[li].vertex_index].co
        if abs(n.z) > .7: u, v = co.x, co.y
        elif abs(n.x) > abs(n.y): u, v = (co.y if n.x > 0 else -co.y), co.z
        else: u, v = (-co.x if n.y > 0 else co.x), co.z
        tl.data[li].uv = (u, v)

TS = 1024
img_ao = bpy.data.images.new('ao', TS, TS, alpha=False, float_buffer=True); img_ao.colorspace_settings.name = 'Non-Color'
for ms in B.data.materials:
    nt = ms.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = img_ao
    for x in nt.nodes: x.select = False
    n.select = True; nt.nodes.active = n
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 128
w = bpy.data.worlds.new('W'); sc.world = w; w.light_settings.distance = 2.2
bk = sc.render.bake; bk.margin = 8; bk.use_clear = True
bpy.ops.object.bake(type='AO', margin=8, uv_layer='UVMap')
import numpy as np
ao = np.array(img_ao.pixels[:], dtype=np.float32).reshape(TS, TS, 4)[..., 0]
ao = ao.reshape(TS // 2, 2, TS // 2, 2).mean((1, 3))            # 1024 -> 512 (moins de crénelage)
H2 = TS // 2; o = bpy.data.images.new('ao2', H2, H2, alpha=False)
g = np.clip(ao, 0, 1)[..., None]; o.pixels[:] = np.concatenate([g, g, g, np.ones_like(g)], 2).ravel()
o.filepath_raw = os.path.join(OUT, 'ao.jpg'); o.file_format = 'JPEG'; sc.render.image_settings.quality = 90; o.save()

# ---------------- export binaire (Blender z-haut -> jeu y-haut, 1 m = 0,1) ----------------
import struct, zlib
def export(o, two=False):
    dg = bpy.context.evaluated_depsgraph_get(); me = o.evaluated_get(dg).to_mesh()
    me.calc_loop_triangles(); cn = me.corner_normals
    uva = me.uv_layers['UVMap'].data; uvt = me.uv_layers['TILE'].data if two else None
    groups = {}
    for t in me.loop_triangles:
        g = groups.setdefault(t.material_index, ([], [], {}))
        verts, idx, key = g
        for li in t.loops:
            v = me.vertices[me.loops[li].vertex_index].co; n = cn[li].vector; a = uva[li].uv
            b = uvt[li].uv if two else a
            k = (round(v.x * .1, 4), round(v.z * .1, 4), round(-v.y * .1, 4), round(n.x * 127), round(n.z * 127), round(-n.y * 127), round(b.x * (100 if two else 1000)), round(b.y * (100 if two else 1000)), round(a.x * 65535), round(a.y * 65535))
            if k not in key: key[k] = len(verts); verts.append(k)
            idx.append(key[k])
    out = []
    for mi, (verts, idx, key) in sorted(groups.items()):
        V = np.array(verts, dtype=np.float64); P = V[:, :3]; mn, mx = P.min(0), P.max(0); sp = np.maximum(mx - mn, 1e-6)
        q = np.round((P - mn) / sp * 65535).astype('<u2'); nn = np.clip(V[:, 3:6], -127, 127).astype('i1')
        uv = np.clip(V[:, 6:8], -32768, 32767).astype('<i2')
        uv2 = np.clip(V[:, 8:10], 0, 65535).astype('<u2')
        ix = np.array(idx, dtype='<u2' if len(verts) < 65536 else '<u4')
        pad = lambda b: b + b'\0' * ((-len(b)) % 4)
        blob = pad(q.tobytes()) + pad(nn.tobytes()) + uv.tobytes() + (uv2.tobytes() if two else b'') + ix.tobytes()
        out.append(({'mat': o.data.materials[mi].name, 'nv': len(verts), 'ni': len(idx), 'min': [float(x) for x in mn], 'max': [float(x) for x in mx], 'tile': two, 'us': 100 if two else 1000}, blob))
    return out
meta, blobs = [], b''
for o, two in ((B, True), (G, False), (R, False)):
    for m, b in export(o, two):
        m['off'] = len(blobs); meta.append(m); blobs += b
        print('PART', m['mat'], m['nv'], m['ni'] // 3)
z = zlib.compressobj(9, zlib.DEFLATED, -15); comp = z.compress(blobs) + z.flush()
open(os.path.join(OUT, 'model.bin'), 'wb').write(comp); json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'))
print('BYTES', len(blobs), 'deflate', len(comp))
