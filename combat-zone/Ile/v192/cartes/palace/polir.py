"""polir.py <folder> <id> [sigma=.35]: takes the last clouds out of the cooked light: every point of the light picture is averaged with those near it in space that look the same way and are about as bright (real shadows stay). Reads and writes <folder>."""
import sys, json, os, time, numpy as np
from PIL import Image
D, ID = sys.argv[1], sys.argv[2]; SG = float(next((x[6:] for x in sys.argv if x.startswith('sigma=')), .35)); t0 = time.time()
J = json.load(open(f'{D}/plus_esc_{ID}.json')); b = open(f'{D}/plus_esc_{ID}.bin', 'rb').read(); f = f'{D}/{J["carte"]["lum"]["f"]}'; im = np.asarray(Image.open(f).convert('RGBA')).copy(); H, W = im.shape[:2]; LM = J['carte']['lum']['max']
PO = np.zeros((H, W, 3), np.float32); NO = np.zeros((H, W, 3), np.float32); CO = np.zeros((H, W), bool)
for p in J['parts']:
    if p['c'] != 'gros': continue
    P = np.frombuffer(b, np.uint16, p['n'] * 4, p['p']).reshape(-1, 4)[:, :3] / 65535 * np.array(p['sz']) + np.array(p['mn']); L = np.frombuffer(b, np.uint16, p['n'] * 2, p['l']).reshape(-1, 2) / 65535 * [W, H]; T = np.frombuffer(b, np.uint32 if p['w'] else np.uint16, p['i'], p['x']).reshape(-1, 3)
    for t in T:
        l = L[t]; q = P[t]; x0, y0 = np.maximum(np.floor(l.min(0) - 1).astype(int), 0); x1, y1 = np.minimum(np.ceil(l.max(0) + 1).astype(int), [W, H])
        if x1 <= x0 or y1 <= y0: continue
        (ax, ay), (bx, by), (cx, cy) = l; de = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
        if abs(de) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / de; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / de; w = 1 - u - v; m = (u > -.02) & (v > -.02) & (w > -.02)
        if not m.any(): continue
        n = np.cross(q[1] - q[0], q[2] - q[0]); n = n / max(1e-9, np.linalg.norm(n)); PO[y0:y1, x0:x1][m] = np.stack([u, v, w], -1)[m] @ q; NO[y0:y1, x0:x1][m] = n; CO[y0:y1, x0:x1] |= m
print('places', round(float(CO.mean()), 2), round(time.time() - t0, 1), 's', flush=True); A = (im[..., :3].astype(np.float32) / 255) ** 2 * LM
for t in (1, 2, 4, 8, 12):
    s, k = A.copy(), np.ones((H, W, 1), np.float32); l = A.mean(2)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if not dx and not dy: continue
            r = lambda X: np.roll(X, (dy * t, dx * t), (0, 1)); B = r(A); w = np.exp(-((r(PO) - PO) ** 2).sum(2) / (.13 * t) ** 2) * (np.einsum('ijk,ijk->ij', r(NO), NO) > .93) * r(CO) * CO * np.exp(-((r(l) - l) / (SG * (l + .04))) ** 2) * (.7 if dx and dy else 1.); s += B * w[..., None]; k += w[..., None]
    A = s / k
c = im[:6, :6].copy(); R = np.clip(np.sqrt(np.clip(A / LM, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8); im[..., :3] = np.where(CO[..., None], R, im[..., :3]); im[:6, :6] = c; Image.fromarray(im, 'RGBA').save(f, 'WEBP', quality=86, method=5, alpha_quality=72, exact=True); print('poli', os.path.getsize(f) // 1000, 'Ko', round(time.time() - t0, 1), 's')
