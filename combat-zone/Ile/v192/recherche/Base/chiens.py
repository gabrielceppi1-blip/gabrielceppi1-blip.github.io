"""The dogs of the dead: a ready-made doberman (InaweofGod, CC Attribution), given a skeleton and movements, on the same picture of movements as the people.
python chiens.py <model.glb> <folder of the people>"""
import bpy, sys, json, math, numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from PIL import Image, ImageFilter
SRC, OUT = sys.argv[1:3]; RNG = np.random.default_rng(4); NB = json.load(open(OUT + '/perso.json'))['os']; K = .098; XC = .35
# ---------- Mesh: x to the right, y up, the nose towards -z ----------
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
L = [o for o in bpy.data.objects if o.type == 'MESH' and 'eyeClear' not in o.data.materials[0].name]; o = L[0]
def image(m, what):
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); todo = [l.from_node for l in b.inputs[what].links]
    while todo:
        n = todo.pop(0)
        if n.type == 'TEX_IMAGE': w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); return a.reshape(h, w, 4)[::-1, :, :3] * 255
        todo += [l.from_node for i in n.inputs for l in i.links]
def cloud(n, k):
    a = np.asarray(Image.fromarray((RNG.random((k, k)) * 255).astype('u1')).resize((n, n), Image.BICUBIC)).astype(float) / 255; b = np.asarray(Image.fromarray((RNG.random((k * 4, k * 4)) * 255).astype('u1')).resize((n, n), Image.BICUBIC)).astype(float) / 255; return a * .65 + b * .35
c = image(o.data.materials[0], 'Base Color'); n = c.shape[0]; print('image', c.shape)
# Coat of the dead: grey, mangy, raw flesh and dried blood.
g = c.mean(-1, keepdims=True); c = c * .55 + g * .45; bare = np.clip((cloud(n, 13)[..., None] - .56) * 9, 0, 1); raw = np.clip((cloud(n, 19)[..., None] - .62) * 12, 0, 1); fur = cloud(n, 180)[..., None]
c = c * (.95 + .5 * fur) + 14; c = c * (1 - bare * .8) + np.array([112, 92, 80]) * bare * .8 * (.7 + .5 * fur); c = c * (1 - raw) + np.array([104, 18, 14]) * raw * (.55 + .8 * fur)
Image.fromarray(np.clip(c, 0, 255).astype('u1')).resize((1024, 1024), Image.LANCZOS).save(OUT + '/p_chien.webp', quality=86, method=5)
h = g[..., 0] / 255 * .3 + fur[..., 0] * .5 - raw[..., 0] * .5; gx = np.gradient(h, axis=1) * 9; gy = np.gradient(h, axis=0) * 9; q = np.dstack([-gx, gy, np.ones_like(h)]); q /= np.linalg.norm(q, axis=2)[..., None]
Image.fromarray(((q * .5 + .5) * 255).astype('u1')).resize((1024, 1024)).save(OUT + '/p_chien_n.webp', quality=80, method=5)
# ---------- Skeleton ----------
J = dict(bassin=(0, 2.3, 5.5), dos=(0, .7, 5.6), thorax=(0, -1.0, 5.7), cou=(0, -2.7, 6.5), tete=(0, -3.9, 8.0), machoire=(0, -4.35, 7.95), queue=(0, 2.95, 6.1))
PAR = dict(dos='bassin', thorax='dos', cou='thorax', tete='cou', machoire='tete', queue='bassin')
for s, x, ya, k in (('A', .85, (-2.75, -2.25, -2.35, -2.55), (2.1, 1.95, 3.45, 3.25)), ('B', -.95, (-2.95, -2.5, -2.7, -2.95), (2.2, 2.35, 4.3, 4.25))):
    for n_, y, z in zip(('bras', 'avant', 'patte'), ya, (4.9, 3.85, 1.15)): J[n_ + s] = (x, y, z)
    for n_, y, z in zip(('cuisse', 'jambe', 'canon'), k, (5.0, 3.55, 2.15)): J[n_ + s] = (x, y, z)
    PAR.update({'bras' + s: 'thorax', 'avant' + s: 'bras' + s, 'patte' + s: 'avant' + s, 'cuisse' + s: 'bassin', 'jambe' + s: 'cuisse' + s, 'canon' + s: 'jambe' + s})
B = list(J); I = {n: i for i, n in enumerate(B)}; assert len(B) < NB
G = lambda x, y, z: np.array([-x * K, z * K, y * K]); PT = {n: Vector(G(*p)) for n, p in J.items()}
st = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (v - a) / (b - a))))
def weights(p):
    x, y, z = p[0] - XC, p[1], p[2]; w = {}
    def mix(n, k):
        for q in w: w[q] *= 1 - k
        w[n] = w.get(n, 0) + k
    w['bassin'] = 1; mix('dos', 1 - st(.6, 2.2, y)); mix('thorax', 1 - st(-1.3, .6, y))
    if y > 2.6 and z > 5.6: mix('queue', st(2.95, 3.2, y))
    a = (-(y + 2.7) * .62 + (z - 6.5) * .78); mix('cou', st(-.45, .75, a) if y < -1.6 and z > 5.4 else 0); a = (-(y + 3.9) * .75 + (z - 8.0) * .55); mix('tete', st(-.55, .25, a) if z > 6.6 and y < -2.9 else 0)
    if y < -4.3 and z < 7.86: mix('machoire', st(-4.35, -4.8, y) if 0 else min(1, max(0, (-4.3 - y) / .5)))
    s = 'A' if x > 0 else 'B'; X = abs(x)
    if y < -1.2 and z < 5.4:
        k = (1 - st(3.7, 5.3, z)) * (st(.1, .55, X) if z > 3.55 else 1); mix('bras' + s, k); k2 = 1 - st(3.4, 4.2, z); mix('avant' + s, k2); mix('patte' + s, 1 - st(.85, 1.4, z))
    elif y > .7 and z < 5.8:
        k = (1 - st(3.9, 5.6, z)) * (st(.05, .5, X) if z > 3.3 else 1) * (st(.7, 1.5, y) if z > 3.9 else 1); mix('cuisse' + s, k); h_, hk = J['jambe' + s], J['canon' + s]; d = Vector((hk[1] - h_[1], hk[2] - h_[2])); t = Vector((y - h_[1], z - h_[2])).dot(d) / d.length_squared; mix('jambe' + s, st(-.22, .30, t)); mix('canon' + s, st(.86, 1.12, t) if z < 2.9 else 0)
    r = sorted(((v, I[n]) for n, v in w.items()), reverse=True)[:2] + [(0, 0)]; t = r[0][0] + r[1][0]; return r[0][1], r[1][1], r[0][0] / t
blob = b''; gens = {}
def pack(V, F):
    global blob
    n = len(V); a = np.zeros(n, dtype=[('p', '<i2', 3), ('u', 'u1'), ('o', 'u1'), ('n', 'i1', 4), ('t', '<u2', 2), ('b', 'u1', 2), ('w', 'u1', 2)]); a['p'] = np.round(V[:, :3] / 2.5 * 32767); a['n'][:, :3] = np.round(V[:, 3:6] * 127); a['t'] = np.round(np.clip(V[:, 6:8], 0, 1) * 65535)
    a['b'] = V[:, 8:10]; a['w'][:, 0] = np.round(V[:, 10] * 255); a['w'][:, 1] = 255 - a['w'][:, 0]; a['o'] = np.round(V[:, 11] * 255)
    while len(blob) % 4: blob += b'\0'
    r = {'v': len(blob), 'nv': n, 'i': 0, 'ni': int(F.size)}; blob += a.tobytes(); r['i'] = len(blob); blob += F.astype('<u2').tobytes(); return r
R3 = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0)))
for lod, want in (('pres', 9000), ('loin', 1300)):
    for m in list(o.modifiers): o.modifiers.remove(m)
    m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, want / len(o.data.polygons)); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); W = o.matrix_world; N3 = R3 @ W.to_3x3().inverted().transposed(); uv = me.uv_layers.active.data; cn = me.corner_normals; key = {}; V = []; F = []
    P = [W @ v.co for v in me.vertices]; WG = [weights(p) for p in P]; tree = BVHTree.FromPolygons([p[:] for p in P], [t.vertices[:] for t in me.loop_triangles]); rays = [Vector(d).normalized() for d in RNG.normal(size=(30, 3))]; ao = []
    for v, p in zip(me.vertices, P):
        nn = (W.to_3x3().inverted().transposed() @ v.normal).normalized(); h = 0
        for d in rays:
            d = d if d.dot(nn) > 0 else -d; x = tree.ray_cast(p + nn * .05, d, 3)[3]; h += 0 if x is None else 1 - x / 3 * .7
        ao.append(min(1, max(.15, (1 - h / len(rays)) * 1.1)))
    for t in me.loop_triangles:
        f = []
        for q in t.loops:
            vi = me.loops[q].vertex_index; u = uv[q].uv; n_ = (N3 @ cn[q].vector).normalized(); kk = (vi, round(u[0] * 4096), round(u[1] * 4096), round(n_.x * 10), round(n_.y * 10), round(n_.z * 10))
            if kk not in key: key[kk] = len(V); p = P[vi]; V.append((*G(p[0] - XC, p[1], p[2]), *n_, u[0] % 1, 1 - u[1] % 1, *WG[vi], ao[vi]))
            f.append(key[kk])
        F.append(f)   # two swapped axes and one turned over: the sides stay the right way round
    V = np.array(V); F = np.array(F); a, b, c_ = V[F[:, 0], :3], V[F[:, 1], :3], V[F[:, 2], :3]
    if (np.cross(b - a, c_ - a) * V[F[:, 0], 3:6]).sum() < 0: F = F[:, ::-1]
    gens[lod] = pack(V, F); print(lod, len(F), 'triangles', len(V), 'points', V[:, :3].min(0).round(2), V[:, :3].max(0).round(2))
# ---------- Movements: angles around the axis across (positive: the end goes forward and up) ----------
ALL = []; CL = {}; FEET = {n + s: Vector(G(J[n + s][0], y, .0)) for s in 'AB' for n, y in (('patte', -2.75 if s == 'A' else -3.2), ('canon', 3.0 if s == 'A' else 4.3))}
def frame(A, y=None, roll=0, z=0, turn=0, float_=0):
    """A: angle of each bone, or (pitch, yaw, roll). y: height of the hips, or None: the lowest foot on the ground."""
    M = [None] * NB
    for n in B:
        a = A.get(n, 0); a = a if isinstance(a, tuple) else (a, 0, 0); p = PT[n]; R = Matrix.Translation(p) @ (Matrix.Rotation(a[1], 4, 'Y') @ Matrix.Rotation(a[0], 4, 'X') @ Matrix.Rotation(a[2], 4, 'Z')) @ Matrix.Translation(-p); M[I[n]] = M[I[PAR[n]]] @ R if n in PAR else R
    for i in range(NB): M[i] = M[i] or Matrix.Identity(4)
    if roll: p = Vector((0, .12, 0)); q = Matrix.Translation(p) @ Matrix.Rotation(roll, 4, 'Z') @ Matrix.Translation(-p - Vector((0, .40 * abs(math.sin(roll)), 0))); M = [q @ m for m in M]
    low = min((M[I[n]] @ p).y for n, p in FEET.items()) if not roll else 0
    dy = (y if y is not None else -low + float_); T = Matrix.Translation((0, dy, z)); return [T @ m for m in M]
def add(name, L, speed, loop): CL[name] = [len(ALL), len(L), speed, loop]; ALL.extend(L)
S, C, P2 = math.sin, math.cos, math.tau
def leg(k, u, amp, fold, front, base=0):
    """One leg at u of its stride: 0 to .45 on the ground going back, then folded and thrown forward."""
    u %= 1; d = .42
    if u < d: a = amp * (1 - 2 * u / d); f = .10 * S(u / d * math.pi)
    else: t = (u - d) / (1 - d); e = t * t * (3 - 2 * t); a = amp * (-1 + 2 * e); f = fold * S(t * math.pi) ** 1.2
    if front: return {'bras' + k: a * .62 + base + f * .22, 'avant' + k: a * .38 - f * .95 + .05, 'patte' + k: -f * 1.15 - max(0, -a) * .5}
    return {'cuisse' + k: a * .72 + base + f * .30, 'jambe' + k: a * .10 - f * .95, 'canon' + k: f * 1.0 + a * .22}
def gallop(t):
    w = S(P2 * (t + .02)); A = {}; [A.update(x) for x in (leg('A', t, .82, 1.0, 0), leg('B', t + .11, .82, 1.0, 0), leg('A', t + .52, .85, 1.15, 1), leg('B', t + .40, .85, 1.15, 1))]
    A.update(bassin=.16 * w, dos=-.17 * w, thorax=-.17 * w, cou=-.42 + .12 * w, tete=.34 + .06 * S(P2 * t + 1), machoire=.26 + .06 * S(2 * P2 * t), queue=-.3 + .2 * w); return A
def walk(t):
    A = {}; [A.update(x) for x in (leg('A', t, .36, .55, 0), leg('B', t + .5, .36, .55, 0), leg('A', t + .25, .36, .6, 1), leg('B', t + .75, .36, .6, 1))]
    A.update(cou=-.50 + .05 * S(2 * P2 * t), tete=(.30, .05 * S(P2 * t), 0), machoire=.08, dos=(0, .05 * S(P2 * t), 0), thorax=(0, -.05 * S(P2 * t), 0), queue=-.2); return A
n = 15; add('c_galop', [frame(gallop(i / n), float_=.10 * max(0, S(P2 * (i / n + .30)))) for i in range(n)], 7, 1)
n = 30; add('c_marche', [frame(walk(i / n)) for i in range(n)], 1.35, 1)
def idle(t): b = S(P2 * t); return dict(cou=-.36 + .03 * b, tete=(.22, .10 * S(P2 * t + .6), .03 * b), machoire=.10 + .07 * S(3 * P2 * t), thorax=.012 * b, queue=-.3)
n = 44; add('c_repos', [frame(idle(i / n)) for i in range(n)], 0, 1)
def lerp(a, b, k): f = lambda v: v if isinstance(v, tuple) else (v, 0, 0); return {q: tuple(x + (y - x) * k for x, y in zip(f(a.get(q, 0)), f(b.get(q, 0)))) for q in {*a, *b}}
def keys(KS, n):
    out = []
    for i in range(n):
        t = i / (n - 1); j = max(0, min(len(KS) - 2, sum(k[0] <= t for k in KS) - 1)); a, b = KS[j], KS[j + 1]; k = min(1, max(0, (t - a[0]) / (b[0] - a[0]))); out.append(lerp(a[1], b[1], k * k * (3 - 2 * k)))
    return out
CROUCH = dict(bassin=-.10, cou=-.55, tete=.42, machoire=.15, cuisseA=.55, cuisseB=.55, jambeA=-.95, jambeB=-.95, canonA=.75, canonB=.75, brasA=-.45, brasB=-.45, avantA=.75, avantB=.75, pattesA=0)
LEAP = dict(bassin=.42, dos=-.05, thorax=-.06, cou=-.30, tete=.02, machoire=.62, cuisseA=-1.0, cuisseB=-.9, jambeA=.30, jambeB=.24, canonA=-.35, canonB=-.35, brasA=1.0, brasB=.88, avantA=.25, avantB=.05, patteA=-.35, patteB=-.45, queue=.2)
q = keys([(0, idle(0)), (.28, CROUCH), (.52, LEAP), (1, {**LEAP, 'brasA': 1.15, 'brasB': 1.05})], 20); add('c_saut', [frame(a, float_=.0 if i < 7 else .02) for i, a in enumerate(q)], 0, 0)
# On the player who lies down: the front legs on the chest, the teeth at the throat.
def bite(t): b = S(P2 * t); s = S(2 * P2 * t); return dict(bassin=.10, thorax=-.18, cou=(-.62 + .16 * b, .10 * S(P2 * t), 0), tete=(.05 - .12 * b, .16 * s, .22 * s), machoire=.36 + .34 * S(3 * P2 * t), brasA=.55 + .05 * s, brasB=.48 - .05 * s, avantA=-.25, avantB=-.18, cuisseA=.25, cuisseB=.2, jambeA=-.45, jambeB=-.4, canonA=.35, canonB=.35, queue=.1)
n = 24; add('c_mord', [frame(bite(i / n)) for i in range(n)], 0, 1)
D0 = dict(cou=-.3, tete=.2, machoire=.2); D1 = dict(cou=(-.5, .2, 0), tete=(.6, .3, 0), machoire=.6, brasA=.7, brasB=-.5, avantA=-.9, avantB=-.7, cuisseA=.7, cuisseB=-.2, jambeA=-.8, jambeB=-.5, canonA=.5); D2 = dict(cou=(-.05, .1, 0), tete=(.15, .1, 0), machoire=.45, dos=.05, brasA=.30, brasB=.62, avantA=-.45, avantB=-.55, patteA=-.4, patteB=-.3, cuisseA=.15, cuisseB=.42, jambeA=-.35, jambeB=-.55, canonA=.35, canonB=.4, queue=-.4)
out = []
for i, a in enumerate(keys([(0, D0), (.30, D1), (.62, D2), (.74, {**D2, 'cou': (-.14, .1, 0)}), (1, D2)], 40)): t = min(1, i / 17); r = -(t * t * (3 - 2 * t)) * 1.50; out.append(frame(a, y=.0 if r else None, roll=r or -.001, z=-.35 * t))
add('c_mort', out, 0, 0)
T = np.zeros((len(ALL), NB * 3, 4), '<f2')
for f, m in enumerate(ALL):
    for b in range(NB): T[f, b * 3:b * 3 + 3] = np.array(m[b])[:3]
open(OUT + '/anim_chien.bin', 'wb').write(T.tobytes()); open(OUT + '/perso_chien.bin', 'wb').write(blob); json.dump({'images': len(ALL), 'clips': CL, 'gens': {'chien': gens}}, open(OUT + '/chien.json', 'w')); print(len(ALL), 'images', CL)
