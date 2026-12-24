"""Our own drawing: 2 x 2 panes seized by the frost (two frosted, one cracked, one broken)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
IM = '/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images'; K = 256; G = np.zeros((K * 2, K * 2, 4), np.float32)
def bruit(o, e, s):
    r = np.random.default_rng(s); t = np.zeros((K, K), np.float32); a = 1; z = 0
    for i in range(o): m = max(2, int(e * 2 ** i)); t += a * np.asarray(Image.fromarray((r.random((m + 1, m + 1)) * 255).astype(np.uint8)).resize((K, K), Image.BICUBIC)).astype(np.float32) / 255; z += a; a *= .6
    return t / z
yy, xx = np.mgrid[0:K, 0:K] / K
for n in range(4):
    i, j = n % 2, n // 2; r = random.Random(n + 3); b = bruit(5, 4, n); im = Image.new('L', (K * 2, K * 2), 0); d = ImageDraw.Draw(im)
    def fougere(x, y, a, L, g):
        if L < 5 or g > 3: return
        q = [(x, y)]
        for _ in range(int(L / 5)): a += r.uniform(-.10, .10); x += math.cos(a) * 5; y += math.sin(a) * 5; q.append((x, y))
        d.line(q, fill=int(235 - g * 38), width=max(1, 4 - g))
        for k in range(1, len(q), 2 if g < 2 else 3):
            for s in (-1, 1): fougere(*q[k], a + s * r.uniform(.8, 1.1), L * .42 * (1 - k / len(q) * .7), g + 1)
    for _ in range(9):
        c = r.randrange(4); t = r.uniform(0, K * 2); x, y, a = [(t, 0, 1.57), (t, K * 2, -1.57), (0, t, 0), (K * 2, t, 3.14)][c]; fougere(x, y, a + r.uniform(-.5, .5), r.uniform(90, 240), 0)
    f = np.asarray(im.resize((K, K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))).astype(np.float32) / 255; bord = np.minimum.reduce([xx, 1 - xx, yy, 1 - yy]); al = .10 + .10 * b + f * .55 + .62 * np.clip(.20 + .12 * (b - .5) - bord, 0, 1) / .20; c = np.stack([206 + 34 * b, 220 + 28 * b, 232 + 20 * b], 2)
    if n >= 2:
        im = Image.new('L', (K * 2, K * 2), 0); dr = ImageDraw.Draw(im); cx, cy = r.uniform(.35, .65) * K * 2, r.uniform(.35, .65) * K * 2
        for _ in range(9):
            a = r.uniform(0, 6.28); x, y = cx, cy; q = [(x, y)]
            while 0 <= x <= K * 2 and 0 <= y <= K * 2: a += r.uniform(-.25, .25); x += math.cos(a) * 34; y += math.sin(a) * 34; q.append((x, y))
            dr.line(q, fill=255, width=3)
        e = np.asarray(im.resize((K, K), Image.LANCZOS)).astype(np.float32) / 255; al = al + e * .5
        if n == 3:
            t = Image.new('L', (K, K), 0); ImageDraw.Draw(t).polygon([(cx / 2 + math.cos(k / 13 * 6.28) * K * r.uniform(.22, .52), cy / 2 + math.sin(k / 13 * 6.28) * K * r.uniform(.22, .52)) for k in range(13)], fill=255); al = al * (1 - np.asarray(t).astype(np.float32) / 255)
    G[j * K:(j + 1) * K, i * K:(i + 1) * K] = np.concatenate([c, np.clip(al, 0, .97)[..., None] * 255], 2)
Image.fromarray(np.clip(G, 0, 255).astype(np.uint8), 'RGBA').save(IM + '/esct_palace_givre_d.webp', 'WEBP', quality=80, alpha_quality=86, method=5, exact=True)
q = Image.open(IM + '/esct_palace_givre_d.webp'); B = Image.new('RGB', q.size, (70, 90, 110)); B.paste(q, (0, 0), q); B.save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/palace/givre.jpg')
