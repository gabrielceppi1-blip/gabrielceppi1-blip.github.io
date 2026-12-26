"""Soldiers, zombies and giants from Microsoft Rocketbox (MIT), with their movements.
blender python: personnages.py <Rocketbox/Assets> <out> <folder of the Sketchfab models>
Writes perso.bin (meshes), anim.bin (one matrix per bone and per frame), p_*.webp, perso.json.
Game axes: x right, y up, forward = -z."""
import bpy, sys, os, json, math
import numpy as np
from mathutils import Matrix, Vector, Quaternion
from PIL import Image, ImageFilter
A, OUT, SK = sys.argv[1], sys.argv[2], sys.argv[3]
RNG = np.random.default_rng(4)
C = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
B = ['Pelvis', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head'] + [f'{s} {n}' for s in 'LR' for n in ('Clavicle', 'UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot', 'Toe0')]
I = {n: i for i, n in enumerate(B)}; GUN = len(B); NB = GUN + 1
PARENT = {'Spine': 'Pelvis', 'Spine1': 'Spine', 'Spine2': 'Spine1', 'Neck': 'Spine2', 'Head': 'Neck'}
for s in 'LR': PARENT.update({f'{s} Clavicle': 'Spine2', f'{s} UpperArm': f'{s} Clavicle', f'{s} Forearm': f'{s} UpperArm', f'{s} Hand': f'{s} Forearm', f'{s} Thigh': 'Pelvis', f'{s} Calf': f'{s} Thigh', f'{s} Foot': f'{s} Calf', f'{s} Toe0': f'{s} Foot'})
UPPER = {I[n] for n in B if n in ('Spine1', 'Spine2', 'Neck', 'Head') or any(k in n for k in ('Clav', 'Arm', 'arm', 'Hand'))}

def load(f):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
    return next(o for o in bpy.data.objects if o.type == 'ARMATURE')

def clean(m):  # without the 0.01 scale of the file
    t, r, s = m.decompose(); return Matrix.Translation(t) @ r.to_matrix().to_4x4()
def world(arm, rest=False):
    out = []
    for n in B:
        b = arm.pose.bones['Bip01 ' + n]; out.append(clean(C @ arm.matrix_world @ (b.bone.matrix_local if rest else b.matrix)))
    return out

# ---------- People ----------
SLOT = [(0, 0, 640), (640, 0, 384), (0, 640, 384), (384, 640, 384), (768, 640, 256), (768, 384, 256)]
REST = None; meshes = {}; blob = bytearray()

def cloud(n, k):  # soft noise 0..1
    im = Image.fromarray((RNG.random((k, k)) * 255).astype('u1')).resize((n, n), Image.BICUBIC); a = np.asarray(im).astype(float)
    im = Image.fromarray((RNG.random((k * 4, k * 4)) * 255).astype('u1')).resize((n, n), Image.BICUBIC); return (a * .65 + np.asarray(im) * .35) / 255

def paint(a, what, kind):
    n = a.shape[0]; g = a @ np.array([.3, .59, .11]); G = g[..., None]
    if kind == 'vert' and what != 'head': a = a * .35 + G * .65; a *= np.array([.60, .66, .43]) * .92
    elif kind == 'brun' and what != 'head': a = a * .35 + G * .65; a *= np.array([.60, .52, .41]) * .86
    elif kind == 'noir': a = a * (1.25 if what != 'head' else 1)
    elif kind in ('mort', 'colosse'):
        d = cloud(n, 7)[..., None]; e = cloud(n, 22)[..., None]
        if what == 'head':
            a = (a * .25 + G * .75) * np.array([.80, .86, .70]) * (.55 + .55 * d); a = a * (1 - .45 * np.clip((e - .55) * 5, 0, 1)) + np.array([46, 20, 18]) * .45 * np.clip((e - .55) * 5, 0, 1)
        else:
            sat = (a.max(-1) - a.min(-1))[..., None]; skin = ((a[..., 0] > a[..., 1] + 18) & (a[..., 1] > a[..., 2] + 6))[..., None]
            a = np.where(skin, (a * .25 + G * .75) * np.array([.80, .86, .70]), a * .62 + G * .30) * (.42 + .62 * d)
        b = np.clip((cloud(n, 9)[..., None] - (.60 if what == 'head' else .63)) * 9, 0, 1) * np.clip((e - .32) * 6, 0, 1)
        a = a * (1 - b * .85) + np.array([74, 9, 7]) * b * .85 * (.6 + .6 * d)
        if kind == 'colosse': a = a * .8
    return np.clip(a, 0, 255)

def person(name, folder, near, far, kind):
    global REST
    d = f'{A}/Avatars/Professions/{folder}/'; arm = load(f'{d}Export/{folder}.fbx'); me = next(o for o in bpy.data.objects if o.type == 'MESH')
    rest = world(arm, True)
    if REST is None: REST = rest
    err = max((a.translation - b.translation).length for a, b in zip(rest, REST)); print(name, 'ecart de squelette %.3f' % err)
    # Fingers closed around something, or half open for the dead.
    for b in arm.pose.bones:
        if 'Finger' in b.name:
            k = b.name.split('Finger')[1]; b.rotation_mode = 'QUATERNION'; side = -1
            ang = (.25 if k[0] == '0' else .50) if kind in ('mort',) else (.35 if k[0] == '0' else 1.02 if k != '1' else .8)
            b.rotation_quaternion = Quaternion((0, 0, 1), side * ang) @ b.rotation_quaternion
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); ev = me.evaluated_get(dg).to_mesh()
    P = np.array([(C @ me.matrix_world @ v.co)[:] for v in ev.vertices])
    groups = {g.index: g.name for g in me.vertex_groups}
    def home(n):
        n = n.replace('Bip01 ', '')
        if n in I: return I[n]
        if 'Finger' in n: return I[n[0] + ' Hand']
        return I['Head']
    for v, p in zip(me.data.vertices, P): v.co = me.matrix_world.inverted() @ C.inverted() @ Vector(p)
    for m in list(me.modifiers): me.modifiers.remove(m)
    mats = me.data.materials; keep = [i for i, m in enumerate(mats) if m and not any(k in m.name for k in ('opacity', 'knife'))]
    atlas = Image.new('RGB', (1024, 1024), (60, 60, 55)); natlas = Image.new('RGB', (1024, 1024), (128, 128, 255)); slot = {}
    order = sorted(keep, key=lambda i: (0 if 'body' in mats[i].name else 1 if 'head' in mats[i].name else 2, i))
    for q, i in enumerate(order[:6]):
        x, y, s = SLOT[q]; slot[i] = SLOT[q]; stem = mats[i].name; what = 'head' if 'head' in stem else 'body'
        files = os.listdir(d + 'Textures'); c = next((f for f in files if f.startswith(stem + '_color')), None); nn = next((f for f in files if f.startswith(stem + '_normal')), None)
        if c: atlas.paste(Image.fromarray(paint(np.asarray(Image.open(d + 'Textures/' + c).convert('RGB').resize((s, s), Image.LANCZOS)).astype(float), what, kind).astype('u1')), (x, y))
        if nn: natlas.paste(Image.open(d + 'Textures/' + nn).convert('RGB').resize((s, s), Image.LANCZOS), (x, y))
    atlas.save(f'{OUT}/p_{name}.webp', quality=84, method=5); natlas.resize((768, 768), Image.LANCZOS).save(f'{OUT}/p_{name}_n.webp', quality=74, method=5)
    # Remove the parts not wanted, then two levels of detail.
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index not in slot], context='FACES'); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(me.data); bm.free()
    base = me.data.copy(); res = {}
    for lod, want in (('pres', near), ('loin', far)):
        me.data = base.copy(); m = me.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, want / len(me.data.polygons)); 
        dg = bpy.context.evaluated_depsgraph_get(); e = me.evaluated_get(dg); d2 = e.to_mesh(); M = C @ me.matrix_world; N3 = M.to_3x3().inverted().transposed()
        uv = d2.uv_layers.active.data; key = {}; V = []; F = []; skin = {}
        for v in d2.vertices:
            w = np.zeros(GUN)
            for g in v.groups: w[home(groups[g.group])] += g.weight
            a, b = np.argsort(-w)[:2]; t = w[a] + w[b] or 1; skin[v.index] = (int(a), int(b), w[a] / t, sum(w[i] for i in UPPER) / (w.sum() or 1))
        d2.calc_loop_triangles(); cn = d2.corner_normals
        for t in d2.loop_triangles:
            x, y, s = slot[t.material_index]; f = []
            for l in t.loops:
                vi = d2.loops[l].vertex_index; u = uv[l].uv; U = (x + min(max(u[0] % 1 if u[0] > 1.001 or u[0] < -.001 else u[0], .002), .998) * s) / 1024; W = (y + (1 - min(max(u[1] % 1 if u[1] > 1.001 or u[1] < -.001 else u[1], .002), .998)) * s) / 1024
                n = (N3 @ cn[l].vector).normalized(); k = (vi, round(U * 4096), round(W * 4096), round(n.x * 12), round(n.y * 12), round(n.z * 12))
                if k not in key: key[k] = len(V); p = M @ d2.vertices[vi].co; V.append((*p, *n, U, W, *skin[vi]))
                f.append(key[k])
            F.append(f)
        V = np.array(V); F = np.array(F)
        if kind == 'colosse': V, F = giant(V, F, rest)
        res[lod] = pack(V, F); print('  ', lod, len(F), 'triangles', len(V), 'points')
    meshes[name] = res

def giant(V, F, rest):
    """Much wider than a man, with steel plates."""
    p = V[:, :3]; n = V[:, 3:6]; up = np.isin(V[:, 8], [I['Head'], I['Neck']]); hand = np.isin(V[:, 8], [I['L Hand'], I['R Hand'], I['L Foot'], I['R Foot']])
    p += n * np.where(up, .015, np.where(hand, .02, .062))[:, None]
    V = [V]; F = [F]; at = len(V[0]); body = lambda b: rest[I[b]]
    def plate(bone, c, s, r=0, tone=(.9, .72), curve=.0):
        nonlocal at
        q = []; X = 5
        for side in (0, 1):
            for j in range(4):
                for i in range(X + 1):
                    a, b = i / X * 2 - 1, j / 3 * 2 - 1; cut = 1 - .22 * abs(b) ** 3
                    q.append([a * s[0] * cut, b * s[1], (s[2] if side else 0) - curve * a * a - .15 * s[2] * b * b])
        q = np.array(q); f = []
        for side in (0, 1):
            o = side * 4 * (X + 1)
            for j in range(3):
                for i in range(X):
                    k = o + j * (X + 1) + i; t = [[k, k + 1, k + X + 2], [k, k + X + 2, k + X + 1]]; f += t if side else [x[::-1] for x in t]
        ring = [i for i in range(X)] + [X + j * (X + 1) for j in range(3)] + [3 * (X + 1) + X - i for i in range(X)] + [(3 - j) * (X + 1) for j in range(3)]
        for i, k in enumerate(ring): l = ring[(i + 1) % len(ring)]; o = 4 * (X + 1); f += [[k, l, l + o], [k, l + o, k + o]]
        R = np.array([[math.cos(r), 0, math.sin(r)], [0, 1, 0], [-math.sin(r), 0, math.cos(r)]]); q = q @ R.T + np.array(c)
        nn = np.zeros_like(q); f = np.array(f); fn = np.cross(q[f[:, 1]] - q[f[:, 0]], q[f[:, 2]] - q[f[:, 0]])
        q2 = q[f].reshape(-1, 3); nn = np.repeat(fn / np.maximum(1e-9, np.linalg.norm(fn, axis=1))[:, None], 3, 0); k = len(q2)
        uv = np.stack([.848 + .148 * (q2[:, 0] - q2[:, 0].min()) / max(.01, np.ptp(q2[:, 0])), .848 + .148 * (q2[:, 1] - q2[:, 1].min()) / max(.01, np.ptp(q2[:, 1]))], 1)
        V.append(np.hstack([q2, nn, uv, np.tile([I[bone], I[bone], 1, float(I[bone] in UPPER)], (k, 1))])); F.append(np.arange(k).reshape(-1, 3) + at); at += k
    P = math.pi
    plate('Spine2', (0, 1.33, -.235), (.215, .20, .035), P, curve=.07); plate('Spine1', (0, 1.06, -.225), (.19, .085, .03), P, curve=.07); plate('Spine2', (0, 1.32, .245), (.23, .24, .035), 0, curve=.07)
    plate('Head', (0, 1.665, -.175), (.082, .085, .022), P, curve=.045)
    for s, k in (('L', -1), ('R', 1)):
        a, b = body(s + ' UpperArm').translation, body(s + ' Forearm').translation; c = a.lerp(b, .28); plate(s + ' UpperArm', (c.x + k * .085, c.y + .05, c.z), (.10, .13, .035), k * P / 2, curve=.04)
        a, b = body(s + ' Thigh').translation, body(s + ' Calf').translation; c = a.lerp(b, .5); plate(s + ' Thigh', (c.x + k * .02, c.y, c.z - .15), (.10, .16, .03), P, curve=.05)
        a, b = body(s + ' Calf').translation, body(s + ' Foot').translation; c = a.lerp(b, .35); plate(s + ' Calf', (c.x, c.y + .04, c.z - .115), (.075, .17, .03), P, curve=.05)
    return np.vstack(V), np.vstack(F)

def folds(V, F):
    from mathutils.bvhtree import BVHTree
    P = V[:, :3]; N = V[:, 3:6]; tree = BVHTree.FromPolygons(P.tolist(), F.tolist()); q = RNG.normal(size=(40, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; seen = {}; o = np.ones(len(V))
    for i in range(len(V)):
        k = (*np.round(P[i], 3), *np.round(N[i], 1))
        if k not in seen:
            d = q + N[i] * 1.02; d /= np.linalg.norm(d, axis=1)[:, None]; s = Vector(P[i] + N[i] * .006); h = 0
            for e in d:
                x = tree.ray_cast(s, Vector(e), .32)[3]
                if x is not None: h += 1 - x / .32 * .7
            seen[k] = 1 - h / len(d)
        o[i] = seen[k]
    return np.clip(o * 1.12, .12, 1)
def pack(V, F):
    global blob
    n = len(V); a = np.zeros(n, dtype=[('p', '<i2', 3), ('u', 'u1'), ('_', 'u1'), ('n', 'i1', 4), ('t', '<u2', 2), ('b', 'u1', 2), ('w', 'u1', 2)])
    a['p'] = np.round(V[:, :3] / 2.5 * 32767); a['n'][:, :3] = np.round(V[:, 3:6] * 127); a['t'] = np.round(np.clip(V[:, 6:8], 0, 1) * 65535); a['b'] = V[:, 8:10]; a['w'][:, 0] = np.round(V[:, 10] * 255); a['w'][:, 1] = 255 - a['w'][:, 0]; a['u'] = np.round(V[:, 11] * 255); a['_'] = np.round(folds(V, F) * 255)
    while len(blob) % 4: blob += b'\0'
    r = {'v': len(blob), 'nv': n, 'i': 0, 'ni': F.size}; blob += a.tobytes(); r['i'] = len(blob); blob += F.astype('<u2').tobytes(); return r

# ---------- Ready-made models from Sketchfab (CC-BY, see CREDITS), put on the same skeleton ----------
_a = load(f'{A}/Avatars/Professions/Military_Male_01/Export/Military_Male_01.fbx'); REST = world(_a, True)
FT = {s: {k: (C @ _a.matrix_world @ _a.pose.bones[f'Bip01 {s} Finger{k}'].bone.matrix_local).translation for k in ('1', '2', '4')} for s in 'LR'}
MIX = {'Pelvis': 'Hips', 'Spine': 'Spine', 'Spine1': 'Spine1', 'Spine2': 'Spine2', 'Neck': 'Neck', 'Head': 'Head'}
for s, S in (('L', 'Left'), ('R', 'Right')): MIX.update({f'{s} Clavicle': S + 'Shoulder', f'{s} UpperArm': S + 'Arm', f'{s} Forearm': S + 'ForeArm', f'{s} Hand': S + 'Hand', f'{s} Thigh': S + 'UpLeg', f'{s} Calf': S + 'Leg', f'{s} Foot': S + 'Foot', f'{s} Toe0': S + 'ToeBase'})
CHILD = {'Pelvis': 'Spine', 'Spine': 'Spine1', 'Spine1': 'Spine2', 'Spine2': 'Neck', 'Neck': 'Head'}
for s in 'LR': CHILD.update({f'{s} Clavicle': f'{s} UpperArm', f'{s} UpperArm': f'{s} Forearm', f'{s} Forearm': f'{s} Hand', f'{s} Thigh': f'{s} Calf', f'{s} Calf': f'{s} Foot', f'{s} Foot': f'{s} Toe0'})
import re
OTHER = dict(hips='Hips', spine='Spine', chest='Spine2', neck='Neck', head='Head', shoulder='Shoulder', arm='Arm', elbow='ForeArm', wrist='Hand', leg='UpLeg', knee='Leg', ankle='Foot', foot='ToeBase', toes='ToeEnd', point='HandIndex', middle='HandMiddle', ring='HandRing', pink='HandPinky', thumb='HandThumb')
def short(n):
    if n.startswith('Bip001'):  # another naming, three fingers
        q = re.sub(r'_\d+$', '', n)[7:]; m = re.match(r'([LR]) Finger(\d)(\d?)$', q)
        if m: return {'L': 'Left', 'R': 'Right'}[m[1]] + 'Hand' + ('Thumb', 'Index', 'Pinky')[int(m[2])] + str(int(m[3] or 0) + 1)
        return MIX.get(q, {'L': 'Left', 'R': 'Right'}.get(q[:1], '') + 'Toe9' if 'Toe' in q else q)
    n = re.sub(r'_\d+$', '', n.split(':')[-1]); m = re.match(r'^(?:([LR])_)?([a-z]+)(\d?)$', n)
    return ({'L': 'Left', 'R': 'Right', None: ''}[m[1]] + OTHER[m[2]] + m[3]) if m and m[2] in OTHER else n
def image(m, what):
    """The picture behind an input of a material, or its plain colour."""
    b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m and m.node_tree else None
    if not b: return None, (.5, .5, .5)
    s = b.inputs[what]; todo = [l.from_node for l in s.links]; seen = 0
    while todo and seen < 12:
        n = todo.pop(0); seen += 1
        if n.type == 'TEX_IMAGE' and n.image:
            w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1, :, :3]; return Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')), None
        todo += [l.from_node for i in n.inputs for l in i.links]
    c = s.default_value; return None, tuple(max(0, min(1, x)) ** (1 / 2.2) for x in c[:3])
def ready(name, f, tone=None, skip=(), budget={}, near=9000, far=1300, big=2048, sizes={}, swell=False, dead=0, light=.85, sunk=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{SK}/{f}.glb'); sc = bpy.context.scene; sc.frame_set(1)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); bones = {short(b.name): b for b in arm.data.bones}; W0 = arm.matrix_world.copy()
    X = {n: (W0 @ bones[MIX[n]].matrix_local).translation if MIX[n] in bones else (W0 @ bones['Spine'].matrix_local).translation.lerp((W0 @ bones['Spine2'].matrix_local).translation, .5) for n in B}; pose = {short(b.name): W0 @ b.matrix for b in arm.pose.bones}; bind = {k: W0 @ b.matrix_local for k, b in bones.items()}
    for s in ('Left', 'Right'):
        if s + 'HandMiddle1' not in bind: bind[s + 'HandMiddle1'] = bind[s + 'HandIndex1'].lerp(bind[s + 'HandPinky1'], .5)
    up = (X['Neck'] - X['Pelvis']).normalized(); r = X['R UpperArm'] - X['L UpperArm']; r = (r - up * r.dot(up)).normalized(); G = Matrix((r, up, r.cross(up))); RP = {n: REST[I[n]].translation for n in B}
    ln = lambda Q: (Q['Neck'] - Q['Pelvis']).length + (Q['L Thigh'] - Q['L Calf']).length + (Q['L Calf'] - Q['L Foot']).length; k = ln(RP) / ln(X); M = {}
    for n in B:
        if n in CHILD: a, b = (G @ (X[CHILD[n]] - X[n])) * k, RP[CHILD[n]] - RP[n]; R = a.rotation_difference(b).to_matrix(); st = min(1.35, max(.7, b.length / a.length)); d = a.normalized(); Z = Matrix.Identity(3) + (st - 1) * Matrix([[d[i] * d[j] for j in range(3)] for i in range(3)])
        else: R = Matrix.Identity(3); Z = Matrix.Identity(3)
        if n == 'Pelvis': R = Matrix.Identity(3); Z = Matrix.Identity(3)
        if 'Hand' in n:
            q = 'Left' if n[0] == 'L' else 'Right'; g = lambda x: G @ (bind[f'{q}Hand{x}1'].translation - X[n]); a, b = basis3(g('Middle'), g('Index') - g('Pinky')), basis3(FT[n[0]]['2'] - RP[n], FT[n[0]]['1'] - FT[n[0]]['4']); R = b @ a.transposed()
        if sunk and n in ('Spine', 'Spine1', 'Spine2', 'Neck', 'Head'): M[n] = M['Pelvis']; continue  # one block, the face is in the chest
        if 'Toe' in n: R = M[n[0] + ' Foot'][1]
        off = Vector((0, 0, 0))
        if sunk and any(q in n for q in ('Clavicle', 'Arm', 'arm', 'Hand')): off = (M['Pelvis'][0] @ X[n[0] + ' UpperArm'] - RP[n[0] + ' UpperArm']) * .8
        M[n] = (Matrix.Translation(RP[n] + off) @ (R @ Z @ G * k).to_4x4() @ Matrix.Translation(-X[n]), R)
    INV = {v: a for a, v in MIX.items()}; T = {}
    for q in bones:
        if q in INV: T[q] = (M[INV[q]][0], I[INV[q]]); continue
        h = 'LeftHand' if q.startswith('LeftHand') else 'RightHand' if q.startswith('RightHand') else 'Head' if q.startswith('Head') or re.search('eye|jaw|tongue|teeth', q, re.I) else 'LeftToeBase' if q.startswith('LeftToe') else 'RightToeBase' if q.startswith('RightToe') else 'Hips'; m = M[INV[h]][0]
        T[q] = (m @ bind[h] @ pose[h].inverted() @ pose[q] @ bind[q].inverted() if 'Hand' in h else m, I[INV[h]])
    P, WG, FC, UV, NM, MT = [], [], [], [], [], []; mats = []; at = 0; import bmesh
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        mt = o.data.materials[0] if o.data.materials else None; tag = (mt.name if mt else '') + '|' + (o.parent.name if o.parent else '') + '|' + o.name
        if not mt or any(s in tag for s in skip): continue
        for m in list(o.modifiers): o.modifiers.remove(m)
        want = next((v for s, v in budget.items() if s in tag), 1e9)
        if len(o.data.polygons) > want: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = want / len(o.data.polygons)
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); W = o.matrix_world; names = {g.index: short(g.name) for g in o.vertex_groups}; free = not o.vertex_groups; ws = np.zeros((len(me.vertices), GUN)); ps = np.zeros((len(me.vertices), 3))
        if free: c = sum((W @ v.co for v in me.vertices), Vector()) / len(me.vertices); near_b = min(('Spine1', 'Spine2', 'LeftArm', 'RightArm', 'Hips'), key=lambda n: (pose[n].translation.lerp(pose[{'Spine1': 'Spine2', 'Spine2': 'Neck', 'LeftArm': 'LeftForeArm', 'RightArm': 'RightForeArm', 'Hips': 'Spine'}[n]].translation, .5) - c).length)
        for v in me.vertices:
            p = W @ v.co
            if free: ps[v.index] = (T[near_b][0] @ bind[near_b] @ pose[near_b].inverted() @ p)[:]; ws[v.index, T[near_b][1]] = 1; continue
            q = Vector(); s = 0
            for g in v.groups:
                n = names[g.group]
                if n in T and g.weight > .001: q += (T[n][0] @ p) * g.weight; s += g.weight; ws[v.index, T[n][1]] += g.weight
            ps[v.index] = (q / s)[:] if s else (T['Hips'][0] @ p)[:]; ws[v.index] /= s or 1
        uv = me.uv_layers.active; me.calc_loop_triangles(); f = np.array([t.vertices[:] for t in me.loop_triangles]); lt = np.array([t.loops[:] for t in me.loop_triangles]); u = np.array([l.uv[:] for l in uv.data]) if uv else np.zeros((len(me.loops), 2))
        if mt.name not in mats: mats.append(mt.name)
        if (G.determinant() * W.determinant()) < 0: f = f[:, ::-1]; lt = lt[:, ::-1]
        P.append(ps); WG.append(ws); FC.append(f + at); UV.append(u[lt]); MT.append(np.full(len(f), mats.index(mt.name))); at += len(ps)
    P = np.vstack(P); WG = np.vstack(WG); FC = np.vstack(FC); UV = np.vstack(UV); MT = np.concatenate(MT); print(name, 'triangles', len(FC), mats, 'taille', P.min(0).round(2), P.max(0).round(2))
    # One picture for all: the biggest squares first.
    want = sorted(range(len(mats)), key=lambda i: -next((v for s, v in sizes.items() if s in mats[i]), 256)); atlas = Image.new('RGB', (big, big), (70, 70, 66)); natlas = Image.new('RGB', (big, big), (128, 128, 255)); place = {}; full = np.zeros((big // 64, big // 64), bool)
    for i in want:
        s = next((v for q, v in sizes.items() if q in mats[i]), 256); g = s // 64; y, x = next((y, x) for y in range(0, big // 64 - g + 1, g) for x in range(0, big // 64 - g + 1, g) if not full[y:y + g, x:x + g].any()); full[y:y + g, x:x + g] = True; x *= 64; y *= 64; place[i] = (x, y, s); m = bpy.data.materials[mats[i]]
        im, c = image(m, 'Base Color'); im = im.resize((s, s), Image.LANCZOS) if im else Image.new('RGB', (s, s), tuple(int(v * 255) for v in c)); a = np.asarray(im).astype(float)
        a = 255 * (a / 255) ** 1.25 * light
        if tone: a = tone(a, mats[i])
        if dead: a = rot(a, mats[i], dead)
        atlas.paste(Image.fromarray(np.clip(a, 0, 255).astype('u1')), (x, y)); nn, _ = image(m, 'Normal') if m.node_tree and any(n.type == 'NORMAL_MAP' for n in m.node_tree.nodes) else (None, 0)
        if nn: natlas.paste(nn.resize((s, s), Image.LANCZOS), (x, y))
    if swell: # dark steel for the plates
        s = 320; g = np.linspace(-1, 1, s); d = np.maximum(abs(g[None]), abs(g[:, None])); a = 62 + 30 * cloud(s, 9) + 26 * (cloud(s, 60) - .5); a = np.where(d > .93, a * 1.55, a); a = np.repeat(a[..., None], 3, 2) * np.array([1, .99, .95]); rr = np.clip((cloud(s, 6) - .56) * 7, 0, 1)[..., None]; a = a * (1 - rr * .6) + np.array([88, 44, 24]) * rr * .6; atlas.paste(Image.fromarray(np.clip(a, 0, 255).astype('u1')), (big - s, big - s)); natlas.paste((128, 128, 255), (big - s, big - s, big, big))
    atlas.save(f'{OUT}/p_{name}.webp', quality=82, method=5); natlas.resize((big // 2, big // 2), Image.LANCZOS).save(f'{OUT}/p_{name}_n.webp', quality=74, method=5)
    for i in range(len(mats)):
        k_ = MT == i; u = UV[k_]
        if len(u):
            base = np.floor(u.mean(1, keepdims=True) + 1e-6); u = np.clip(u - base, .002, .998); x, y, s = place[i]; UV[k_] = np.stack([(x + u[..., 0] * s) / big, (y + (1 - u[..., 1]) * s) / big], -1)
    # Back in Blender for smooth normals and the simple version.
    me = bpy.data.meshes.new('x'); me.from_pydata(P.tolist(), [], FC.tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', UV.reshape(-1).astype(np.float32)); ob = bpy.data.objects.new('x', me); sc.collection.objects.link(ob); gs = [ob.vertex_groups.new(name=str(i)) for i in range(GUN)]
    for i in range(GUN):
        for v in np.nonzero(WG[:, i] > .004)[0]: gs[i].add([int(v)], float(WG[v, i]), 'REPLACE')
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); res = {}
    for lod, n in (('pres', near), ('loin', far)):
        for m in list(ob.modifiers): ob.modifiers.remove(m)
        if lod == 'loin': m = ob.modifiers.new('w', 'WELD'); m.merge_threshold = .004
        if len(me.polygons) > n: m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = n / len(me.polygons)
        d2 = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d2.calc_loop_triangles(); uv = d2.uv_layers.active.data; cn = d2.corner_normals; key = {}; V = []; F = []; sk = []
        for v in d2.vertices:
            w = np.zeros(GUN)
            for g in v.groups: w[g.group] += g.weight
            a, b = np.argsort(-w)[:2]; q = w[a] + w[b] or 1; sk.append((int(a), int(b), w[a] / q, sum(w[i] for i in UPPER) / (w.sum() or 1)))
        for t in d2.loop_triangles:
            f = []
            for q in t.loops:
                vi = d2.loops[q].vertex_index; u = uv[q].uv; n_ = cn[q].vector; kk = (vi, round(u[0] * 4096), round(u[1] * 4096), round(n_.x * 10), round(n_.y * 10), round(n_.z * 10))
                if kk not in key: key[kk] = len(V); V.append((*d2.vertices[vi].co, *n_, *u, *sk[vi]))
                f.append(key[kk])
            F.append(f)
        V = np.array(V); F = np.array(F)
        if swell: V, F = giant(V, F, REST)
        res[lod] = pack(V, F); print('  ', lod, len(F), 'triangles', len(V), 'points')
    meshes[name] = res
def basis3(d, w):
    d = Vector(d).normalized(); z = d.cross(Vector(w)).normalized(); return Matrix((d, z.cross(d), z)).transposed()
def rot(a, m, k):
    n = a.shape[0]; d = cloud(n, 7)[..., None]; e = cloud(n, 22)[..., None]; b = np.clip((cloud(n, 9)[..., None] - .60) * 9, 0, 1) * np.clip((e - .32) * 6, 0, 1) * k
    a = a * (1 - .45 * k * d); return a * (1 - b * .85) + np.array([84, 10, 7]) * b * .85 * (.6 + .6 * d)
def olive(a, m):
    if not any(k in m for k in ('uniform', 'pouch', 'helmet', 'glove')): return a
    g = a.mean(-1, keepdims=True); return (a * .25 + g * .75) * np.array([1.02, 1.06, .74]) * .95
OPS = dict(budget={'helmet': 950, 'face': 420, 'eyes': 90, 'lambert1': 110, 'Magazine': 110, 'mask': 520, 'night_vis': 480, 'pouch': 170, 'boots': 520}, sizes={'uniform': 1024, 'helmet': 512, 'face': 256, 'mask': 512, 'boots': 512, 'pouch': 512, 'glove': 512, 'night_vis': 256, 'eyes': 128, 'patch': 128, 'material': 128, 'lambert1': 256, 'Magazine': 256}, near=9000, far=1400)
GUNS = ('part_2_low', 'Gun_99', 'Magazine_97', 'Stock_98', 'Icosphere')
ready('soldat', '9e82fabf', skip=GUNS, **OPS); ready('soldat2', '43a561e9', skip=GUNS, **OPS); ready('raid', '9e82fabf', tone=olive, skip=GUNS + ('night_vis',), **OPS)
Z = dict(budget={}, sizes={'': 1024}, big=1024, near=5200, far=900)
ready('zombie1', '165fd934', skip=('Icosphere',), dead=.8, light=.36, **Z); ready('zombie2', '25c230a1', skip=('Icosphere',), dead=.7, light=.66, **Z); ready('zombie3', '5255e8c1', skip=('Icosphere',), dead=.2, light=.5, **Z)
D = dict(OPS); D['near'] = 6000; D['far'] = 1000; D['big'] = 2048; ready('zombie4', '43a561e9', skip=GUNS + ('night_vis', 'eyes'), dead=1, **D); ready('colosse', '849ce817', skip=('Icosphere',), sizes={'': 2048}, near=9500, far=1500, light=.62, dead=.35, sunk=True)
if len(sys.argv) > 4: sys.exit()

# ---------- Movements ----------
def clip(f, step=1):
    p = next(f'{A}/Animations/{d}/m_{f}.max.fbx' for d in ('all_animations_max_motextr_static', 'all_animations_max_motextr_xy') if os.path.exists(f'{A}/Animations/{d}/m_{f}.max.fbx'))
    arm = load(p); sc = bpy.context.scene; a, b = [int(x) for x in arm.animation_data.action.frame_range]; out = []
    for t in range(a, b, step): sc.frame_set(t); out.append(world(arm))
    x0 = sum((m[0].translation for m in out), Vector()) / len(out)  # stays in place
    drift = out[-1][0].translation - out[0][0].translation
    for i, m in enumerate(out):
        k = Matrix.Translation(Vector((-x0.x, 0, -x0.z)) - Vector((0, 0, drift.z)) * (i / (len(out) - 1) - .5) if abs(drift.z) > .3 else Vector((-x0.x, 0, -x0.z)))
        out[i] = [k @ q for q in m]
    return out
RL = [REST[I[PARENT[n]]].inverted() @ REST[i] if n in PARENT else REST[i] for i, n in enumerate(B)]
def moved(m, n, new):  # give a bone a new matrix, its children follow
    i = I[n]; k = new @ m[i].inverted(); todo = [n]
    while todo:
        q = todo.pop(); m[I[q]] = k @ m[I[q]]; todo += [c for c, p in PARENT.items() if p == q]
def basis(d, r):
    d = Vector(d).normalized(); z = d.cross(Vector(r)).normalized(); y = z.cross(d); return Matrix((d, y, z)).transposed()
HAND = {}  # finger direction and palm, in the axes of each hand
def hands():
    arm = load(f'{A}/Avatars/Professions/Military_Male_01/Export/Military_Male_01.fbx')
    for s in 'LR':
        p = {k: (C @ arm.matrix_world @ arm.pose.bones[f'Bip01 {s} Finger{k}'].bone.matrix_local).translation for k in ('1', '2', '4', '22')}; h = REST[I[s + ' Hand']]
        d = (p['2'] - h.translation).normalized(); w = (p['1'] - p['4']).normalized(); palm = d.cross(w) * (1 if s == 'L' else -1); HAND[s] = (h.to_3x3().inverted() @ d, h.to_3x3().inverted() @ palm)
hands()
def reach(m, s, to, d=None, palm=None, pole=(0, -1, .3)):
    """Two-bone arm: hand at `to`, fingers along d."""
    a, b, h = (m[I[f'{s} {n}']].copy() for n in ('UpperArm', 'Forearm', 'Hand')); A0, B0, H0 = a.translation, b.translation, h.translation; l1, l2 = (B0 - A0).length, (H0 - B0).length
    v = Vector(to) - A0; L = min(v.length, (l1 + l2) * .995); v.normalize(); T = A0 + v * L; x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); q = Vector(pole); q = (q - v * q.dot(v)).normalized(); E = A0 + v * x + q * math.sqrt(max(0, l1 * l1 - x * x))
    r1 = (B0 - A0).rotation_difference(E - A0).to_matrix().to_4x4(); moved(m, f'{s} UpperArm', Matrix.Translation(A0) @ r1 @ Matrix.Translation(-A0) @ a)
    b = m[I[f'{s} Forearm']].copy(); r2 = (m[I[f'{s} Hand']].translation - E).rotation_difference(T - E).to_matrix().to_4x4(); moved(m, f'{s} Forearm', Matrix.Translation(E) @ r2 @ Matrix.Translation(-E) @ b)
    if d is not None:
        hd, hp = HAND[s]; R = basis(d, palm) @ basis(hd, hp).inverted(); moved(m, f'{s} Hand', Matrix.Translation(T) @ R.to_4x4())
def about(m, n, ax, a):
    b = m[I[n]]; t = b.translation; moved(m, n, Matrix.Translation(t) @ Matrix.Rotation(a, 4, ax) @ Matrix.Translation(-t) @ b.copy())
def level(m, keep=.35, lean=.0, yaw=0.):
    """Chest almost straight, facing the front, whatever the legs do."""
    for n, k in (('Spine', .4), ('Spine1', .7), ('Spine2', 1)):
        q = m[I[n]].to_3x3() @ REST[I[n]].to_3x3().inverted(); w = q.to_quaternion(); ideal = (Matrix.Rotation(-lean, 3, 'X')).to_quaternion() if n != 'x' else w
        if w.dot(ideal) < 0: w.negate()
        w = ideal.slerp(w, 1 - k * (1 - keep)); moved(m, n, Matrix.Translation(m[I[n]].translation) @ w.to_matrix().to_4x4() @ REST[I[n]].to_3x3().to_4x4())
    for n in ('Neck', 'Head'): moved(m, n, Matrix.Translation(m[I[n]].translation) @ Matrix.Rotation(-.10 if n == 'Head' else -.18, 4, 'X') @ REST[I[n]].to_3x3().to_4x4())
def armed(m, low=0., lean=.10, keep=.12):
    """Rifle at the shoulder (low=0) or across the chest (low=1). Gun axes: same as the game's models, right hand at the grip."""
    level(m, keep, lean); c = m[I['Spine2']].translation; about(m, 'R Clavicle', 'Z', .10); about(m, 'L Clavicle', 'Y', -.25)
    p = Vector((.125, 1.455 - 1.32 + .0, -.36)).lerp(Vector((.10, -.16, -.29)), low) + c; r = Matrix.Rotation(low * .95, 4, 'Y') @ Matrix.Rotation(-low * .55, 4, 'X') @ Matrix.Rotation(low * .3, 4, 'Z')
    g = Matrix.Translation(p) @ r
    if low < .3: about(m, 'Head', 'Z', -.13); about(m, 'Head', 'Y', -.05)
    R3 = r.to_3x3(); reach(m, 'R', g @ Vector((.012, -.035, .045)), R3 @ Vector((-.15, -.35, -1)), R3 @ Vector((-1, 0, .1)), (.75, -.8, .2)); reach(m, 'L', g @ Vector((-.03, -.045, -.235)), R3 @ Vector((.45, .5, -1)), R3 @ Vector((.6, .75, .1)), (-.45, -1, .1))
    m.append(g); return m
def turned(m, a, bob=0):
    """Legs walking sideways under a chest that looks ahead."""
    R = Matrix.Rotation(a, 4, 'Y'); return [R @ x for x in m]
CL = {}; ALL = []
def add(name, frames, speed=0, loop=1):
    CL[name] = [len(ALL), len(frames), speed, loop]
    for m in frames:
        m = list(m)
        if len(m) == GUN: m.append(Matrix.Translation((0, -50, 0)))
        ALL.append(m)
def dup(L): return [[x.copy() for x in m] for m in L]
idle, walk, run, slow, fast, crouch = clip('idle_breathe_01', 2), clip('walk_neutral'), clip('run_neutral'), clip('run_slow_01'), clip('run_fast_01'), clip('crouch_idle', 4)[:28]
add('vise', [armed(m, lean=.05) for m in dup(idle)]); add('marche', [armed(m) for m in dup(walk)], 1.45); add('recule', [armed(m, lean=.02) for m in dup(walk)[::-1]], -1.45)
for n, a in (('gauche', .95), ('droite', -.95)): add(n, [armed(turned(m, a)) for m in dup(walk)], 1.45)
add('court', [armed(m, .0, .16) for m in dup(slow)], 2.9); add('sprint', [armed(m, 1, .26, .3) for m in dup(run)], 3.6)
add('courtg', [armed(turned(m, .8), 0, .12) for m in dup(slow)], 2.9); add('courtd', [armed(turned(m, -.8), 0, .12) for m in dup(slow)], 2.9)
add('accroupi', [armed(m, lean=.12) for m in dup(crouch)])
add('repos', [armed(m, 1, .0) for m in dup(idle)])
# Reload: the left hand goes to the magazine and comes back.
L = []
for i in range(30):
    m = armed([x.copy() for x in idle[i % len(idle)]], .12 * math.sin(i / 29 * math.pi)); g = m.pop(); k = min(1, math.sin(i / 29 * math.pi) * 1.8); q = 1 if .35 < i / 29 < .55 else 0
    reach(m, 'L', (g @ Vector((-.03, -.045, -.235))).lerp(g @ Vector((-.03, -.20 - .16 * q, -.02)), k), Vector((.4, .6, -.7)), Vector((.8, .2, .1)), (-.5, -1, .1)); m.append(g); L.append(m)
add('recharge', L)
# In the air under the canopy; hands up on the straps.
L = []
for i in range(24):
    m = [x.copy() for x in REST]; w = math.sin(i / 24 * 2 * math.pi)
    for s, k in (('L', -1), ('R', 1)): about(m, s + ' Thigh', 'X', .30 + .10 * w * k); about(m, s + ' Calf', 'X', -.45 + .06 * w); reach(m, s, (k * .20, 1.92, -.10), (0, 1, 0), (-k, 0, 0), (k, -.3, -.2))
    L.append(m)
add('voile', L)
m = dup(idle)[0]; m = armed(m, .15, .1)
for s, k in (('L', .75), ('R', .35)): about(m, s + ' Thigh', 'X', k); about(m, s + ' Calf', 'X', -k * 1.3)
add('saut', [m])
# ---------- The dead ----------
def claws(m, i, n, up=.0, out=1.):
    a = i / n * 2 * math.pi; c = m[I['Spine2']].translation
    for s, k in (('L', -1), ('R', 1)): reach(m, s, c + Vector((k * (.17 + .03 * math.sin(a * 1 + k)), .02 + up + .07 * math.sin(a + k * 1.3), -.50 * out + .05 * math.cos(a * 2 + k))), (-.1 * k, -.35, -1), (0, -1, -.2), (k * .7, -.7, .1))
    about(m, 'Head', 'Z', .16 * math.sin(a + 1)); about(m, 'Head', 'X', -.12); return m
wd, wb, ri = clip('walk_drunk'), clip('walk_bruised'), clip('run_injured')
add('z_marche', [claws(m, i, len(wd)) for i, m in enumerate(dup(wd))], .95); add('z_boite', dup(wb), .9)
add('z_court', [claws(m, i, len(ri), .02, .9) for i, m in enumerate(dup(ri))], 2.6); add('z_sprint', [claws(m, i, len(fast), .1, .95) for i, m in enumerate(dup(fast))], 5.0)
L = []
for i in range(24):
    t = i / 23; m = [x.copy() for x in idle[i % len(idle)]]; k = math.sin(min(1, t * 1.6) * math.pi); h = t / .62
    for n in ('Spine', 'Spine1'): about(m, n, 'X', -.28 * math.sin(min(1, t * 1.25) * math.pi)); 
    about(m, 'Spine', 'Y', .5 * math.cos(min(1, h) * math.pi) * (1 - max(0, h - 1) * 1.6)); c = m[I['Spine2']].translation; q = min(1, h)
    reach(m, 'R', c + Vector((.42 - .55 * q, .42 - .55 * q, -.30 - .28 * math.sin(q * math.pi))), (-.5, -.4, -1), (-.6, -.8, 0), (.8, -.4, .2)); reach(m, 'L', c + Vector((-.24, -.05, -.42 - .1 * k)), (0, -.3, -1), (0, -1, 0), (-.7, -.7, .1)); L.append(m)
add('z_frappe', L)
add('z_repos', [claws(m, i, len(idle), -.35, .55) for i, m in enumerate(dup(idle))])
# ---------- Falls: a little physics on the joints, once, here ----------
J = ['Pelvis', 'Spine2', 'Head'] + [f'{s} {n}' for s in 'LR' for n in ('UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot')]; JI = {n: i for i, n in enumerate(J)}
LINK = [('Pelvis', 'Spine2'), ('Spine2', 'Head')] + [(f'{s} {a}', f'{s} {b}') for s in 'LR' for a, b in (('UpperArm', 'Forearm'), ('Forearm', 'Hand'), ('Thigh', 'Calf'), ('Calf', 'Foot'))]
STIFF = [('L UpperArm', 'R UpperArm'), ('L Thigh', 'R Thigh')] + [(a, f'{s} {b}') for s in 'LR' for a, b in (('Spine2', 'UpperArm'), ('Pelvis', 'Thigh'), ('Pelvis', 'UpperArm'), ('Spine2', 'Thigh'), ('Head', 'UpperArm'))]
RAD = {'Pelvis': .13, 'Spine2': .14, 'Head': .10, 'Hand': .045, 'Foot': .07, 'Calf': .065, 'Forearm': .055, 'Thigh': .10, 'UpperArm': .09}
def fall(start, push, twist, drop, frames=48):
    p = np.array([start[I[n]].translation[:] for n in J]); r = np.array([RAD[n.split(' ')[-1]] for n in J]); v0 = np.array([[0., 0, 0]] * len(J)); h = p[:, 1] / 1.6
    v0 += np.outer(h ** 1.5, push); v0[:, 0] += twist * (p[:, 2] - p[0, 2]) * 3; dt = 1 / 240; old = p - v0 * dt; L = [(JI[a], JI[b], np.linalg.norm(p[JI[a]] - p[JI[b]]), 1) for a, b in LINK + STIFF]
    lim = [(JI[f'{s} {a}'], JI[f'{s} {b}'], q) for s in 'LR' for a, b, q in (('Thigh', 'Foot', .45), ('UpperArm', 'Hand', .28))] + [(JI['L Calf'], JI['R Calf'], .16), (JI['L Foot'], JI['R Foot'], .16), (JI['Head'], JI['Pelvis'], .56), (JI['L Hand'], JI['Pelvis'], .22), (JI['R Hand'], JI['Pelvis'], .22)]
    out = []
    for f in range(frames):
        pose = [x.copy() for x in start]; move(pose, start, p); out.append(pose)
        for _ in range(8):
            v = (p - old) * (.9985 if f < 16 else .985); q = np.linalg.norm(v, axis=1, keepdims=True); v *= np.minimum(1, .022 / np.maximum(q, 1e-9)); old = p.copy(); p = p + v; p[:, 1] -= 9.8 * dt * dt * (1 if f > 2 else .4)
            if f < drop: # the legs still carry a little
                k = 1 - f / drop; p[JI['Pelvis'], 1] += 5.2 * dt * dt * k
            for _ in range(10):
                for a, b, l, k in L: d = p[b] - p[a]; q = np.linalg.norm(d) + 1e-9; d *= (q - l) / q * .5; p[a] += d; p[b] -= d
                for a, b, l in lim:
                    d = p[b] - p[a]; q = np.linalg.norm(d) + 1e-9
                    if q < l: d *= (q - l) / q * .5; p[a] += d; p[b] -= d
                for s in 'LR':  # knees bend forward only, elbows backward
                    for a, b, c, w in ((f'{s} Thigh', f'{s} Calf', f'{s} Foot', 1),):
                        mid = (p[JI[a]] + p[JI[c]]) / 2; hip = p[JI['R Thigh']] - p[JI['L Thigh']]; up = p[JI['Spine2']] - p[JI['Pelvis']]; fw = np.cross(up, hip); fw /= np.linalg.norm(fw) + 1e-9; d = (p[JI[b]] - mid) @ fw
                        if d < .01: p[JI[b]] += fw * (.01 - d) * .5
                low = p[:, 1] < r; p[low, 1] = r[low]; old[low, 1] = np.maximum(old[low, 1], r[low]); old[low, 0] += (p[low, 0] - old[low, 0]) * .09; old[low, 2] += (p[low, 2] - old[low, 2]) * .09
    print('chute: bassin', out[-1][0].translation[:], 'tete', out[-1][5].translation[:]); return out
def move(pose, start, p):
    """Turns the bones from the first pose so that the joints go through p."""
    P = {n: Vector(p[JI[n]]) for n in J}; S0 = {n: start[I[n]].translation for n in J}
    def frame(Q, a, b, l, r): u = (Q[b] - Q[a]).normalized(); x = Q[r] - Q[l]; x = (x - u * x.dot(u)).normalized(); return Matrix((x, u, x.cross(u))).transposed()
    H = frame(P, 'Pelvis', 'Spine2', 'L Thigh', 'R Thigh') @ frame(S0, 'Pelvis', 'Spine2', 'L Thigh', 'R Thigh').inverted(); K = frame(P, 'Pelvis', 'Spine2', 'L UpperArm', 'R UpperArm') @ frame(S0, 'Pelvis', 'Spine2', 'L UpperArm', 'R UpperArm').inverted()
    def put(n, R, t): i = I[n]; pose[i] = Matrix.Translation(t) @ (R @ start[i].to_3x3()).to_4x4()
    hq, kq = H.to_quaternion(), K.to_quaternion(); hq.dot(kq) < 0 and kq.negate(); put('Pelvis', H, P['Pelvis']); t = P['Pelvis']; prev = 'Pelvis'; pr = H
    for n, q in (('Spine', .3), ('Spine1', .65), ('Spine2', 1)): t = t + pr @ (start[I[n]].translation - start[I[prev]].translation); pr = hq.slerp(kq, q).to_matrix(); put(n, pr, t); prev = n
    def swing(R, a, b): d = R @ (S0[b] - S0[a]); return d.rotation_difference(P[b] - P[a]).to_matrix() @ R
    N = swing(K, 'Spine2', 'Head'); tn = t + K @ (start[I['Neck']].translation - start[I['Spine2']].translation); put('Neck', N, tn); put('Head', N, tn + N @ (start[I['Head']].translation - start[I['Neck']].translation))
    for s in 'LR':
        a, b, c = f'{s} UpperArm', f'{s} Forearm', f'{s} Hand'; put(f'{s} Clavicle', K, t + K @ (start[I[f'{s} Clavicle']].translation - start[I['Spine2']].translation)); R1 = swing(K, a, b); put(a, R1, P[a]); R2 = swing(R1, b, c); put(b, R2, P[b]); put(c, R2, P[c])
        a, b, c = f'{s} Thigh', f'{s} Calf', f'{s} Foot'; R1 = swing(H, a, b); put(a, R1, P[a]); R2 = swing(R1, b, c); put(b, R2, P[b]); put(c, R2, P[c]); put(f'{s} Toe0', R2, P[c] + R2 @ (start[I[f'{s} Toe0']].translation - start[I[f'{s} Foot']].translation))
s0 = armed([x.copy() for x in idle[3]])[:GUN]; s1 = armed([x.copy() for x in slow[6]])[:GUN]; z0 = claws([x.copy() for x in wd[10]], 10, len(wd)); z1 = claws([x.copy() for x in fast[6]], 6, len(fast))
def thin(L): return L[::1]
add('mort1', fall(s0, (.25, 0, 1.5), .4, 14), 0, 0); add('mort2', fall(s1, (-.3, 0, -1.9), -.5, 10), 0, 0); add('mort3', fall(s0, (.7, 0, .3), .9, 20), 0, 0)
add('z_mort1', fall(z0, (-.35, .2, 2.4), .5, 8), 0, 0); add('z_mort2', fall(z1, (.3, 0, -2.2), .3, 8), 0, 0)

# ---------- Out ----------
inv = [m.inverted() for m in REST] + [Matrix.Identity(4)]; T = np.zeros((len(ALL), NB * 3, 4), '<f2')
for f, m in enumerate(ALL):
    for b in range(NB): q = m[b] @ inv[b]; T[f, b * 3:b * 3 + 3] = np.array(q)[:3]
open(OUT + '/anim.bin', 'wb').write(T.tobytes()); open(OUT + '/perso.bin', 'wb').write(bytes(blob))
json.dump({'os': NB, 'images': len(ALL), 'clips': CL, 'gens': meshes, 'tete': [round(x, 3) for x in REST[I['Head']].translation]}, open(OUT + '/perso.json', 'w')); print(len(ALL), 'images', CL)
