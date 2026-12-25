"""The steep faces in the way in front of a door: python3 devant.py <kind> <side> [t0 t1 half zlo zhi]"""
import json, sys, numpy as np
V = '/tmp/claude-0/s/676820219990/scratchpad/v18/pack/'; k, s = sys.argv[1:3]; t0, t1, w, zl, zh = [float(v) for v in sys.argv[3:8]] if len(sys.argv) > 7 else (.1, 1.4, .45, -.7, .3)
j = json.load(open(V + k + '.json')); a = j['assets'][k]; b = np.fromfile(V + k + '.bin', np.uint8); c = a['col']; C = b[c['p']:c['p'] + c['n'] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); n = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
for q in a['battants']:
    if q['v'] != s: continue
    nx, ny = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[s]; x, y = q['d']; z = q['z']; T = ((C[..., 0] - x) * nx + (C[..., 1] - y) * ny); U = (C[..., 0] - x) * -ny + (C[..., 1] - y) * nx; Z = C[..., 2] - z; m = (T.max(1) > t0) & (T.min(1) < t1) & (U.max(1) > -w) & (U.min(1) < w) & (Z.max(1) > zl) & (Z.min(1) < zh) & (np.abs(n[:, 2]) < .62)
    print(k, s, 'd', q['d'], 'z', z, 'marches', q['marches'], 'av', q['av'], 'raides', int(m.sum()))
    for i in np.nonzero(m)[0][:16]: print('  n', np.round(n[i], 2).tolist(), 't', np.round(T[i], 2).tolist(), 'u', np.round(U[i], 2).tolist(), 'z', np.round(Z[i], 2).tolist())
