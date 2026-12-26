"""The movements of everybody, from Microsoft Rocketbox (MIT) and by hand. bouge6.py -> sortie/anim.npy, sortie/clips.json"""
import bpy, sys, os, json, math
import numpy as np
from mathutils import Matrix, Vector, Quaternion
from PIL import Image, ImageFilter
A='/home/user/microsoft/microsoft-rocketbox/Assets'; D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'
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

# ---------- Movements ----------
def clip(f, step=1):
    p = f'{D}mvt/m_{f}.max.fbx'
    arm = load(p); sc = bpy.context.scene; a, b = [int(x) for x in arm.animation_data.action.frame_range]; out = []
    for t in range(a, b, step): sc.frame_set(t); out.append(world(arm))
    x0 = sum((m[0].translation for m in out), Vector()) / len(out)  # stays in place
    drift = out[-1][0].translation - out[0][0].translation
    for i, m in enumerate(out):
        k = Matrix.Translation(Vector((-x0.x, 0, -x0.z)) - Vector((0, 0, drift.z)) * (i / (len(out) - 1) - .5) if abs(drift.z) > .3 else Vector((-x0.x, 0, -x0.z)))
        out[i] = [k @ q for q in m]
    return out
_a = load(f'{A}/Avatars/Professions/Military_Male_01/Export/Military_Male_01.fbx'); REST = world(_a, True)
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
        hd, hp = HAND[s]; R = basis(d, palm) @ basis(hd, hp).inverted(); fo = m[I[f'{s} Forearm']].copy(); ax = (T - fo.translation).normalized(); dq = R.to_quaternion() @ m[I[f'{s} Hand']].to_quaternion().inverted(); k = Vector((dq.x, dq.y, dq.z)).dot(ax); tw = 2 * math.atan2(k, dq.w); tw = math.atan2(math.sin(tw), math.cos(tw))
        moved(m, f'{s} Forearm', Matrix.Translation(fo.translation) @ Matrix.Rotation(tw * .5, 4, ax) @ Matrix.Translation(-fo.translation) @ fo); moved(m, f'{s} Hand', Matrix.Translation(T) @ R.to_4x4())
def about(m, n, ax, a):
    b = m[I[n]]; t = b.translation; moved(m, n, Matrix.Translation(t) @ Matrix.Rotation(a, 4, ax) @ Matrix.Translation(-t) @ b.copy())
def level(m, keep=.35, lean=.0, yaw=0.):
    """Chest almost straight, facing the front, whatever the legs do."""
    for n, k in (('Spine', .4), ('Spine1', .7), ('Spine2', 1)):
        q = m[I[n]].to_3x3() @ REST[I[n]].to_3x3().inverted(); w = q.to_quaternion(); ideal = (Matrix.Rotation(-lean, 3, 'X')).to_quaternion() if n != 'x' else w
        if w.dot(ideal) < 0: w.negate()
        w = ideal.slerp(w, 1 - k * (1 - keep)); moved(m, n, Matrix.Translation(m[I[n]].translation) @ w.to_matrix().to_4x4() @ REST[I[n]].to_3x3().to_4x4())
    for n in ('Neck', 'Head'): moved(m, n, Matrix.Translation(m[I[n]].translation) @ Matrix.Rotation(-.10 if n == 'Head' else -.18, 4, 'X') @ REST[I[n]].to_3x3().to_4x4())
def face(f, u): z = -Vector(f).normalized(); x = Vector(u).cross(z).normalized(); return Matrix((x, z.cross(x), z)).transposed()
# Place of the grip from the chest, where the muzzle looks, where the top looks.
PORT = {'vise': ((.128, .118, -.262), (0, 0, -1), (0, 1, 0)), 'bas': ((.135, -.215, -.245), (-.58, -.60, -.55), (-.30, .72, -.62)), 'marche': ((.125, -.185, -.255), (-.66, -.50, -.56), (-.25, .76, -.60)), 'court': ((.140, -.030, -.250), (-.30, -.30, -.90), (-.05, .92, -.30))}
PORT = {k: (Vector(a), face(b, c).to_quaternion()) for k, (a, b, c) in PORT.items()}
LONG = .040; FD = Vector((0, -.3098, -.9508)); FG = Vector((.80, .10, -.60)).normalized()
WR = Vector((.030, -.0142, .1654)) - FD * LONG; WL = Vector((-.0737, -.019, -.171)) - FG * LONG
def armed(m, mode='vise', lean=.10, keep=.12, k=0., vers='bas', bob=0.):
    """Weapon at the shoulder, or low; k: on the way to another way of holding it. Gun axes: the ones of the game's models."""
    level(m, keep, lean); a, b = PORT[mode], PORT[vers]; p = a[0].lerp(b[0], k); q = a[1].slerp(b[1], k); ep = max(0, 1 - k) if mode == 'vise' else .25
    about(m, 'Spine1', 'Y', -.30 * ep); about(m, 'Neck', 'Y', .30 * ep); about(m, 'R Clavicle', 'Z', .10); about(m, 'L Clavicle', 'Y', -.16 - .12 * ep); about(m, 'R Clavicle', 'Y', -.10 * ep)
    c = m[I['Spine2']].translation; R3 = q.to_matrix(); g = Matrix.Translation(c + p + Vector((0, bob, 0)) - R3 @ Vector((0, -.055, .083))) @ R3.to_4x4()
    if ep > .3: about(m, 'Head', 'Z', -.20 * ep); about(m, 'Head', 'X', -.10 * ep); about(m, 'Head', 'Y', -.04)
    reach(m, 'R', g @ WR, R3 @ FD, R3 @ Vector((-1, 0, 0)), (.70, -.80, .35)); reach(m, 'L', g @ WL, R3 @ FG, R3 @ Vector((-.024, .99, .133)), (-.55, -.95, .10)); m.append(g); return m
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
exec(open(D+'outils/clips6.py').read())
# ---------- Falls: a little physics on the joints, once, here ----------
J = ['Pelvis', 'Spine2', 'Head'] + [f'{s} {n}' for s in 'LR' for n in ('UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot')]; JI = {n: i for i, n in enumerate(J)}
LINK = [('Pelvis', 'Spine2'), ('Spine2', 'Head')] + [(f'{s} {a}', f'{s} {b}') for s in 'LR' for a, b in (('UpperArm', 'Forearm'), ('Forearm', 'Hand'), ('Thigh', 'Calf'), ('Calf', 'Foot'))]
STIFF = [('L UpperArm', 'R UpperArm'), ('L Thigh', 'R Thigh')] + [(a, f'{s} {b}') for s in 'LR' for a, b in (('Spine2', 'UpperArm'), ('Pelvis', 'Thigh'), ('Pelvis', 'UpperArm'), ('Spine2', 'Thigh'), ('Head', 'UpperArm'))]
RAD = {'Pelvis': .13, 'Spine2': .14, 'Head': .10, 'Hand': .045, 'Foot': .07, 'Calf': .065, 'Forearm': .055, 'Thigh': .10, 'UpperArm': .09}
def fall(start, push, twist, drop, frames=48):
    p = np.array([start[I[n]].translation[:] for n in J]); r = np.array([RAD[n.split(' ')[-1]] for n in J]); v0 = np.array([[0., 0, 0]] * len(J)); h = p[:, 1] / 1.6
    v0 += np.outer(h ** 1.5, push); v0[:, 0] += twist * (p[:, 2] - p[0, 2]) * 3; dt = 1 / 240; old = p - v0 * dt; L = [(JI[a], JI[b], np.linalg.norm(p[JI[a]] - p[JI[b]]), 1) for a, b in LINK + STIFF]
    lim = [(JI[f'{s} {a}'], JI[f'{s} {b}'], q) for s in 'LR' for a, b, q in (('Thigh', 'Foot', .45), ('UpperArm', 'Hand', .28))] + [(JI['L Calf'], JI['R Calf'], .16), (JI['L Foot'], JI['R Foot'], .16), (JI['Head'], JI['Pelvis'], .56), (JI['L Hand'], JI['Pelvis'], .22), (JI['R Hand'], JI['Pelvis'], .22)]
    out = []; cote = 1 if RNG.random() < .5 else -1; JB = {(JI[f'{s} Thigh'], JI[f'{s} Foot']) for s in 'LR'}
    for f in range(frames):
        mou = min(1, max(0, (f - 13) / 20)); lim = [(a, b, .45 + .29 * mou if (a, b) in JB else q) for a, b, q in lim]
        pose = [x.copy() for x in start]; move(pose, start, p); out.append(pose)
        for _ in range(8):
            v = (p - old) * (.9985 if f < 16 else .985); q = np.linalg.norm(v, axis=1, keepdims=True); v *= np.minimum(1, .022 / np.maximum(q, 1e-9)); old = p.copy(); p = p + v; p[:, 1] -= 9.8 * dt * dt * (1 if f > 2 else .4)
            if f > 12 and p[JI['Pelvis'], 1] > .19: p[JI['Pelvis'], 0] += cote * .00042; p[JI['Pelvis'], 1] -= .0004; p[JI['L Calf'], 0] -= cote * .00016; p[JI['R Calf'], 0] -= cote * .00016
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
        a, b, c = f'{s} Thigh', f'{s} Calf', f'{s} Foot'; R1 = swing(H, a, b); put(a, R1, P[a]); R2 = swing(R1, b, c); put(b, R2, P[b]); d = R2 @ (start[I[f'{s} Toe0']].translation - start[I[f'{s} Foot']].translation); Rf = R2
        if P[c].y + d.y < .02 and P[c].y < .16:  # lying on the front: the foot is stretched, never through the ground
            h = Vector((d.x, 0, d.z)); k = P[c] - P[b]; k.y = 0; h = h + (k.normalized() if k.length > .05 else Vector((0, 0, 0))) * max(0, .10 - h.length); y = .02 - P[c].y; e = math.sqrt(max(1e-6, d.length_squared - y * y)); n = (h.normalized() if h.length > 1e-4 else Vector((0, 0, -1))) * e; n.y = y; Rf = d.rotation_difference(n).to_matrix() @ R2; d = Rf @ (start[I[f'{s} Toe0']].translation - start[I[f'{s} Foot']].translation)
        put(c, Rf, P[c]); put(f'{s} Toe0', Rf, P[c] + d)
exec(open(D+'outils/chutes6.py').read())

inv = [m.inverted() for m in REST] + [Matrix.Identity(4)]; T = np.zeros((len(ALL), NB * 3, 4), np.float32)
for f, m in enumerate(ALL):
    for b in range(NB): q = m[b] @ inv[b]; T[f, b * 3:b * 3 + 3] = np.array(q)[:3]
np.save(D + 'sortie/anim.npy', T); json.dump(CL, open(D + 'sortie/clips.json', 'w')); print(len(ALL), 'images', {k: v[:3] for k, v in CL.items()})
