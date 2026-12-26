"""Our own ivy: four bunches of leaves drawn by code (no picture from anywhere), colour with holes + relief. 2 x 2 bunches in 1024."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
FEU = [(0, -.02), (.10, .10), (.34, .06), (.52, .20), (.36, .34), (.40, .52), (.20, .58), (.10, .74), (0, 1.0)]
def feuille(d, h, x, y, t, a, c, z, vieux):
    pts = FEU + [(-p, q) for p, q in FEU[::-1][1:-1]]; ca, sa = math.cos(a), math.sin(a); f = lambda p, q: (x + (p * ca - (q - .1) * sa) * t, y + (p * sa + (q - .1) * ca) * t); P = [f(*p) for p in pts]
    d.polygon([(px + t * .05, py + t * .07) for px, py in P], fill=tuple(int(v * .32) for v in c) + (255,)); d.polygon(P, fill=c + (255,)); half = [f(p, q) for p, q in FEU]; d.polygon(half, fill=tuple(min(255, int(v * 1.16)) for v in c) + (255,)); n = tuple(min(255, int(v * 1.5 + 14)) for v in c) + (255,)
    for p, q in ((0, .92), (.42, .22), (-.42, .22), (.30, .48), (-.30, .48)): d.line([f(0, .06), f(p, q)], fill=n, width=max(1, int(t * .022)))
    if vieux: q = f(random.uniform(-.2, .2), random.uniform(.2, .6)); r = t * .07; d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=(92, 66, 30, 255))
    h.polygon(P, fill=z); h.polygon(half, fill=min(255, z + 22)); h.line([f(0, .05), f(0, .95)], fill=max(0, z - 40), width=max(1, int(t * .05)))
def lierre(sortie):
    random.seed(11); K = 1024; N = K * 2; A = Image.new('RGBA', (K, K), (0, 0, 0, 0)); Hh = Image.new('L', (K, K), 0)
    for q in range(4):
        im = Image.new('RGBA', (N // 2, N // 2), (0, 0, 0, 0)); he = Image.new('L', im.size, 0); d, h = ImageDraw.Draw(im), ImageDraw.Draw(he); n = N // 2; tiges = [[(n * .5, n * .03)] for _ in range(5)]
        for k, t in enumerate(tiges):
            g = pi_ = math.pi / 2 + (k - 2) * .30 + random.uniform(-.1, .1); x, y = t[0]
            for _ in range(26): g += random.uniform(-.22, .22); x += math.cos(g) * n * .034; y += math.sin(g) * n * .034; t.append((x, y))
            d.line(t, fill=(70, 50, 32, 255), width=5); h.line(t, fill=60, width=5)
        L = []
        for t in tiges:
            for i, (x, y) in enumerate(t[1:]):
                for s in (-1, 1):
                    if random.random() < .74: L.append((x + s * n * random.uniform(.01, .065), y + random.uniform(-.02, .03) * n, random.uniform(.060, .118) * n * (1.1 - i / 60), random.uniform(-.9, .9) + s * -.35, random.random()))
        random.shuffle(L); L.sort(key=lambda l: l[4] > .6)
        for i, (x, y, t, a, r) in enumerate(L):
            if not n * .06 < x < n * .94 or not n * .02 < y < n * .90: continue
            k = .55 + .5 * i / len(L); c = random.choice([(52, 74, 34), (44, 66, 32), (62, 84, 38), (38, 58, 30), (70, 88, 44), (84, 92, 48) if q != 1 else (96, 78, 40)]); feuille(d, h, x, y, t, a, tuple(int(v * k) for v in c), int(60 + 170 * i / len(L)), r > .88)
        A.paste(im.resize((K // 2, K // 2), Image.LANCZOS), (q % 2 * K // 2, q // 2 * K // 2)); Hh.paste(he.resize((K // 2, K // 2), Image.LANCZOS), (q % 2 * K // 2, q // 2 * K // 2))
    a = np.asarray(A).astype(np.float32); m = a[..., 3:] / 255; c = a[..., :3]; b = A.copy()
    for r in (3, 9, 25): g = np.asarray(b.filter(ImageFilter.GaussianBlur(r))).astype(np.float32); w = g[..., 3:] / 255; c = np.where(m > .5, c, np.where(w > .02, g[..., :3] / np.maximum(w, .02) * w + c * (1 - w), c)) if False else np.where(m > .02, c, np.clip(g[..., :3] / np.maximum(w, .05), 0, 255))
    n_ = np.random.default_rng(3).normal(0, 1, c.shape[:2]); n_ = np.asarray(Image.fromarray((np.clip(n_ * 40 + 128, 0, 255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 128; c = np.clip(c * (.80 + .20 * n_[..., None]), 0, 255); Image.fromarray(np.concatenate([c, a[..., 3:]], 2).astype(np.uint8), 'RGBA').save(sortie + '/esct_lierre_d.webp', 'WEBP', quality=84, alpha_quality=85, method=5, exact=True)
    H = np.asarray(Hh.filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255; gx = np.gradient(H, axis=1) * 9; gy = -np.gradient(H, axis=0) * 9; nn = np.stack([-gx, -gy, np.ones_like(H)], 2); nn /= np.linalg.norm(nn, axis=2, keepdims=True); Image.fromarray(((nn * .5 + .5) * 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS).save(sortie + '/esct_lierre_n.webp', 'WEBP', quality=84, method=5)
if __name__ == '__main__': import sys; lierre(sys.argv[1])
