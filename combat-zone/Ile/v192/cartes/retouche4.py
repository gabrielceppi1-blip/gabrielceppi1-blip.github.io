"""retouche4.py <id> [prendre] [lift=g,s,f] [lampe=x,y,z,r,v,b,watts,portee]… [q=84]: last touches of the light without cooking: lamps added by hand (with their shadows, from what stops bodies), dark places lifted.
Reads tmp/brut (a copy of what faire4 wrote: word « prendre »), writes sortie."""
import sys, os, json, math, shutil, time, numpy as np
from PIL import Image
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ID = sys.argv[1]; A = sys.argv[2:]; D = f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{ID}'; SO = f'{D}/sortie'; BR = f'{D}/tmp/brut'
if 'prendre' in A or not os.path.isdir(BR): shutil.rmtree(BR, ignore_errors=True); shutil.copytree(f'{D}/tmp/sortie', BR)
J = json.load(open(f'{BR}/plus_esc_{ID}.json')); b = bytearray(open(f'{BR}/plus_esc_{ID}.bin', 'rb').read()); K = J['carte']; f = K['lum']['f']; im = np.asarray(Image.open(f'{BR}/{f}').convert('RGBA')).copy(); H, W = im.shape[:2]; LM = K['lum']['max']; LU = (im[..., :3].astype(np.float32) / 255) ** 2 * LM
import ast
lit = ast.literal_eval
val = lambda k, d=None: next((a[len(k) + 1:] for a in A if a.startswith(k + '=')), d)
def pos(p): return np.frombuffer(bytes(b[p['p']:p['p'] + p['n'] * 8]), np.uint16).reshape(-1, 4)[:, :3] / 65535 * np.array(p['sz']) + np.array(p['mn'])
def nor(p): return np.frombuffer(bytes(b[p['r']:p['r'] + p['n'] * 4]), np.int8).reshape(-1, 4)[:, :3] / 127
def idx(p): return np.frombuffer(bytes(b[p['x']:p['x'] + p['i'] * (4 if p['w'] else 2)]), np.uint32 if p['w'] else np.uint16).reshape(-1, 3)
VK = {i: (np.frombuffer(bytes(b[p['k']:p['k'] + p['n'] * 4]), np.uint8).reshape(-1, 4)[:, :3].astype(np.float32) / 255) ** 2 * LM for i, p in enumerate(J['parts']) if 'k' in p}
LA = [[float(v) for v in a[6:].split(',')] for a in A if a.startswith('lampe=')]
if LA:
    c = J['col']; KB = np.frombuffer(bytes(b[c['p']:c['p'] + c['n'] * 18]), np.uint16).reshape(-1, 3, 3) / 65535 * np.array(c['sz']) + np.array(c['mn']); KB = KB[:c['n'] - c['bord']]; bv = BVHTree.FromPolygons([tuple(map(float, p)) for p in KB.reshape(-1, 3)], [(i, i + 1, i + 2) for i in range(0, len(KB) * 3, 3)])
def eclaire(P, N, l):
    x, y, z, r, v, bl, w, R = l; o = np.array([x, y, z]); d = o - P; q = np.linalg.norm(d, axis=1); c = (d * N).sum(1) / np.maximum(q, 1e-3); E = np.clip(c + .12, 0, None) / 1.12 * w / (39.5 * np.maximum(q, .35) ** 2) * np.clip(1 - q / R, 0, 1) ** .7; k = np.flatnonzero(E > .003); O_ = Vector((x, y, z)); som = np.ones(len(k), np.float32)
    for j, i in enumerate(k):
        a = Vector(P[i] + N[i] * .04); s_ = 0
        for e in ((0, 0, 0), (.14, .09, .05), (-.12, .10, -.05), (.02, -.15, .04)):
            t = O_ + Vector(e) - a; h = bv.ray_cast(a, t.normalized(), t.length - .12); s_ += h[0] is None
        som[j] = s_ / 4
    out = np.zeros(len(P), np.float32); out[k] = E[k] * som; return out[:, None] * np.array([r, v, bl], np.float32)
for l in LA:
    o = np.array(l[:3]); R = l[7]; n = 0; fait = np.zeros((H, W), bool); add = np.zeros((H, W, 3), np.float32)
    for i, p in enumerate(J['parts']):
        if p['c'] not in ('gros', 'menu', 'feuil'): continue
        P, N = pos(p), nor(p)
        if p['c'] != 'gros':
            w = np.linalg.norm(P - o, axis=1) < R
            if w.any(): v = VK[i]; v[w] += eclaire(P[w], N[w], l)
            continue
        T = idx(p); mn, mx = P[T].min(1), P[T].max(1); T = T[(np.linalg.norm(np.maximum(np.maximum(mn - o, o - mx), 0), axis=1) < R)]; L = np.frombuffer(bytes(b[p['l']:p['l'] + p['n'] * 4]), np.uint16).reshape(-1, 2) / 65535 * [W, H]
        PP, NN, XY = [], [], []
        for t in T:
            q = L[t]; x0, y0 = np.maximum(np.floor(q.min(0) - 1).astype(int), 0); x1, y1 = np.ceil(q.max(0) + 1).astype(int); x1, y1 = min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); (ax, ay), (bx, by), (cx, cy) = q; de = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(de) < 1e-9: continue
            u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / de; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / de; w_ = 1 - u - v; e = 1.2 / max(1e-3, math.sqrt(abs(de))); m = (u > -e) & (v > -e) & (w_ > -e) & ~fait[y0:y1, x0:x1]
            if not m.any(): continue
            k = np.stack([u, v, w_], -1)[m]; PP.append(k @ P[t]); NN.append(k @ N[t]); yy, xx = np.nonzero(m); XY.append(np.stack([yy + y0, xx + x0], 1)); fait[y0:y1, x0:x1] |= m
        if PP: PP, NN, XY = np.concatenate(PP), np.concatenate(NN), np.concatenate(XY); add[XY[:, 0], XY[:, 1]] = eclaire(PP, NN, l); n += len(PP)
    LU += add; print('lampe', l[:3], n, 'points', flush=True)
# lisse=mat,mat:0.11 : on small things the light still has grain: a mean in space, by squares of 11 cm that look the same way, across the pieces of the picture
def lisse(mats, cell, tours=4):
    PP, NN, XY = [], [], []; fait = np.zeros((H, W), bool)
    for p in J['parts']:
        if p['c'] != 'gros' or p['m'] not in mats: continue
        P, N, T = pos(p), nor(p), idx(p); L = np.frombuffer(bytes(b[p['l']:p['l'] + p['n'] * 4]), np.uint16).reshape(-1, 2) / 65535 * [W, H]
        for t in T:
            q = L[t]; x0, y0 = np.maximum(np.floor(q.min(0) - 1).astype(int), 0); x1, y1 = np.ceil(q.max(0) + 1).astype(int); x1, y1 = min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); (ax, ay), (bx, by), (cx, cy) = q; de = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(de) < 1e-9: continue
            u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / de; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / de; w_ = 1 - u - v; e = 1.2 / max(1e-3, math.sqrt(abs(de))); m = (u > -e) & (v > -e) & (w_ > -e) & ~fait[y0:y1, x0:x1]
            if m.any(): k = np.stack([u, v, w_], -1)[m]; PP.append(k @ P[t]); NN.append(k @ N[t]); yy, xx = np.nonzero(m); XY.append(np.stack([yy + y0, xx + x0], 1)); fait[y0:y1, x0:x1] |= m
    P, N, XY = np.concatenate(PP), np.concatenate(NN), np.concatenate(XY); v0 = LU[XY[:, 0], XY[:, 1]]; N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6); nk = (np.round(N * 1.6).astype(np.int64) + 3); nk = nk[:, 0] * 64 + nk[:, 1] * 8 + nk[:, 2]; G = P / cell + 2000; B0 = np.floor(G).astype(np.int64); cle = lambda g, n: ((n * 4096 + g[..., 0]) * 4096 + g[..., 1]) * 4096 + g[..., 2]
    c0 = cle(np.round(G).astype(np.int64), nk); un, inv = np.unique(c0, return_inverse=True); cnt = np.bincount(inv).astype(np.float64); val_ = np.stack([np.bincount(inv, v0[:, i]) / cnt for i in range(3)], 1); D_ = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]; pas = [int((d[0] * 4096 + d[1]) * 4096 + d[2]) for d in D_]
    vo = []
    for d in pas: j = np.searchsorted(un, un + d); j = np.minimum(j, len(un) - 1); vo.append((j, un[j] == un + d))
    wc = np.minimum(cnt, 9) ** .5
    for _ in range(tours):
        s_ = val_ * wc[:, None]; w = wc.copy()
        for j, ok in vo: s_ += val_[j] * (wc[j] * ok * .7)[:, None]; w += wc[j] * ok * .7
        val_ = s_ / w[:, None]
    out = np.zeros_like(v0, np.float64); wt = np.zeros(len(P)); fr = G - B0
    for a_ in (0, 1):
        for b_ in (0, 1):
            for c_ in (0, 1):
                j = np.searchsorted(un, cle(B0 + [a_, b_, c_], nk)); j = np.minimum(j, len(un) - 1); ok = un[j] == cle(B0 + [a_, b_, c_], nk); w = (fr[:, 0] if a_ else 1 - fr[:, 0]) * (fr[:, 1] if b_ else 1 - fr[:, 1]) * (fr[:, 2] if c_ else 1 - fr[:, 2]) * ok + 0.; out += val_[j] * w[:, None]; wt += w
    bon = wt > .05; LU[XY[bon, 0], XY[bon, 1]] = (out[bon] / wt[bon][:, None]).astype(np.float32); print('lisse', mats, len(P), 'points', len(un), 'cases', flush=True)
for a in A:
    if a.startswith('lisse='): ms, c = a[6:].split(':'); lisse(ms.split(','), float(c))
# zone=x0,y0,z0,x1,y1,z1,factor: a place made brighter or darker (soft on 25 cm)
for q_ in [[float(v) for v in a[5:].split(',')] for a in A if a.startswith('zone=')]:
    lo, hi, fa = np.array(q_[:3]), np.array(q_[3:6]), q_[6]; n = 0; fait = np.zeros((H, W), bool); poids = lambda P: 1 + (fa - 1) * np.clip(1 - np.linalg.norm(np.maximum(np.maximum(lo - P, P - hi), 0), axis=1) / .25, 0, 1)[:, None]
    for i, p in enumerate(J['parts']):
        if p['c'] not in ('gros', 'menu', 'feuil'): continue
        P = pos(p)
        if p['c'] != 'gros': VK[i] *= poids(P).astype(np.float32); continue
        T = idx(p); T = T[((P[T].max(1) > lo - .25) & (P[T].min(1) < hi + .25)).all(1)]; L = np.frombuffer(bytes(b[p['l']:p['l'] + p['n'] * 4]), np.uint16).reshape(-1, 2) / 65535 * [W, H]
        for t in T:
            q = L[t]; x0, y0 = np.maximum(np.floor(q.min(0) - 1).astype(int), 0); x1, y1 = np.ceil(q.max(0) + 1).astype(int); x1, y1 = min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); (ax, ay), (bx, by), (cx, cy) = q; de = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(de) < 1e-9: continue
            u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / de; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / de; w_ = 1 - u - v; e = 1.2 / max(1e-3, math.sqrt(abs(de))); m = (u > -e) & (v > -e) & (w_ > -e) & ~fait[y0:y1, x0:x1]
            if m.any(): LU[y0:y1, x0:x1][m] *= poids(np.stack([u, v, w_], -1)[m] @ P[t]).astype(np.float32); fait[y0:y1, x0:x1] |= m; n += int(m.sum())
    print('zone', q_, n, 'points', flush=True)
# droit=mat,mat: on the ends of the walls the courses lie flat, as on their faces (the pictures only: nothing moves)
if val('droit'):
    for p in J['parts']:
        if p['m'] not in val('droit').split(',') or p['c'] not in ('gros', 'menu'): continue
        P, N, T = pos(p), nor(p), idx(p); U = np.frombuffer(bytes(b[p['u']:p['u'] + p['n'] * 4]), np.uint16).reshape(-1, 2) / 65535 * np.array(p['us']) + np.array(p['uo']); m_ = J['mats'][p['m']].get('m', 1); a, c, d = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; n_ = np.cross(c - a, d - a); n_ /= np.maximum(np.linalg.norm(n_, axis=1, keepdims=True), 1e-9); ver = np.abs(n_[:, 2]) < .35; h = np.stack([-n_[:, 1], n_[:, 0]], 1); h /= np.maximum(np.linalg.norm(h, axis=1, keepdims=True), 1e-9)
        e1, e2 = c - a, d - a; x1, z1, x2, z2 = (e1[:, :2] * h).sum(1), e1[:, 2], (e2[:, :2] * h).sum(1), e2[:, 2]; v1, v2 = U[T[:, 1], 1] - U[T[:, 0], 1], U[T[:, 2], 1] - U[T[:, 0], 1]; de = x1 * z2 - x2 * z1; de = np.where(np.abs(de) < 1e-9, 1e-9, de); vx, vz = (v1 * z2 - v2 * z1) / de, (x1 * v2 - x2 * v1) / de; gros_ = np.abs(de) > 1e-4; mal = ver & gros_ & (np.abs(vx) > 1.5 * np.abs(vz)); k = np.setdiff1d(np.unique(T[mal]), np.unique(T[ver & gros_ & ~mal]))
        if not len(k): continue
        nn = N[k]; hh = np.stack([-nn[:, 1], nn[:, 0]], 1); hh /= np.maximum(np.linalg.norm(hh, axis=1, keepdims=True), 1e-9); U = U.copy(); U[k, 0] = (P[k, :2] * hh).sum(1) / m_; U[k, 1] = P[k, 2] / m_; base = np.floor(U.min(0)); U -= base; u0 = U.min(0); us = np.maximum(U.max(0) - u0, 1e-5); p['uo'] = [round(float(q), 5) for q in u0]; p['us'] = [round(float(q), 5) for q in us]; b[p['u']:p['u'] + p['n'] * 4] = np.round((U - u0) / us * 65535).astype(np.uint16).tobytes(); print('droit', p['m'], int(mal.sum()), 'faces')
if val('lift'):
    g, s, k = [float(v) for v in val('lift').split(',')]; so = np.array([1.0, .97, .92] if ID == 'theatre' else [.94, .97, 1.04], np.float32); fo = lambda L: L * (1 + g * np.exp(-L.mean(-1, keepdims=True) / s)) + k * so * np.exp(-L.mean(-1, keepdims=True) / (3 * k)); LU = fo(LU); VK = {i: fo(v) for i, v in VK.items()}
m8 = lambda L: np.clip(np.sqrt(np.clip(L / LM, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8); im[..., :3] = m8(LU)
for i, v in VK.items(): p = J['parts'][i]; o = np.frombuffer(bytes(b[p['k']:p['k'] + p['n'] * 4]), np.uint8).reshape(-1, 4).copy(); o[:, :3] = m8(v); b[p['k']:p['k'] + p['n'] * 4] = o.tobytes()
for a in A:                                                 # words of the air: air.lum=1.6, film.expo=2.5
    if a.startswith('air.'): k, v = a[4:].split('=', 1); K['air'][k] = lit(v)
    if a.startswith('film.'): k, v = a[5:].split('=', 1); K['air']['film'][k] = lit(v)
    if a.startswith('mat.'): k, v = a[4:].split('=', 1); k, q_ = k.split('.'); J['mats'][k][q_] = lit(v)
    if a.startswith('cam.'): k, v = a[4:].split('=', 1); v = lit(v); K['cam'] = [c for c in K['cam'] if c['n'] != k] + [dict(n=k, p=v[:3], v=v[3:6], f=v[6])]
if val('img'):                                              # lighter pictures in the place of the first ones
    ech = dict(json.load(open(val('img'))))
    for m in J['mats'].values():
        for k in 'dna':
            if m.get(k) in ech: m[k] = ech[m[k]]
im = Image.fromarray(im, 'RGBA'); im.save(f'{SO}/{f}.neuf', 'WEBP', quality=int(val('q', 84)), method=5, alpha_quality=70, exact=True); open(f'{SO}/plus_esc_{ID}.bin.neuf', 'wb').write(b); json.dump(J, open(f'{SO}/plus_esc_{ID}.json.neuf', 'w'), separators=(',', ':'), ensure_ascii=False)
for n in (f'plus_esc_{ID}.bin', f, f'plus_esc_{ID}.json'): os.replace(f'{SO}/{n}.neuf', f'{SO}/{n}')
IM = '/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images'; li = sorted({m[k] for m in J['mats'].values() for k in 'dna' if m.get(k) and os.path.exists(f'{IM}/{m[k]}')}); po = sum(os.path.getsize(f'{IM}/{n}') for n in li); lu = os.path.getsize(f'{SO}/{f}'); r = open(f'{BR}/controle.txt').read().split('\n'); r[-1] = f'poids : formes {len(b) / 1e6:.2f} Mo, lumière {lu / 1e6:.2f} Mo, images neuves {po / 1e6:.2f} Mo ; total {(len(b) + lu + po) / 1e6:.2f} Mo (limite 6)'; open(f'{SO}/controle.txt', 'w').write('\n'.join(r)); open(f'{SO}/images.txt', 'w').write('\n'.join(li)); print(r[-1])
