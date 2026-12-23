"""The far summits of the sky picture that touch its upper edge had a flat top: they come down a little and get their point back. python sommets.py <folder of nat_monts_a/b.webp> <out folder>"""
import sys, numpy as np
from PIL import Image
IN, OUT = sys.argv[1:3]; A = np.asarray(Image.open(IN + "/nat_monts_a.webp").convert("RGBA")).astype(np.float32); B = np.asarray(Image.open(IN + "/nat_monts_b.webp").convert("RGB")).astype(np.float32); H, W = A.shape[:2]; g = np.random.default_rng(5)
t = np.where(A[0, :, 3] > 20)[0]; G = [(int(x[0]), int(x[-1])) for x in np.split(t, np.where(np.diff(t) > 1)[0] + 1)] if len(t) else []; bas = 190.
d = np.zeros(W); xs = np.arange(W); pic = np.full(W, 1e9)
for a, b in G: c, w = (a + b) / 2, (b - a) / 2 + 1; d = np.maximum(d, (6 + 1.12 * w) * np.exp(-np.maximum(0, abs(xs - c) - w) ** 2 / (2 * (90 + 2 * w) ** 2)))      # how much each column comes down
def colonne(M):
    y = np.arange(H)[:, None]; s = np.where(y < bas, (y - d) * bas / (bas - d), y).clip(0, H - 1); i = np.floor(s).astype(int); f = (s - i)[..., None]; j = np.minimum(H - 1, i + 1); return M[i, xs] * (1 - f) + M[j, xs] * f
A2, B2 = colonne(A), colonne(B); y = np.arange(H)[:, None]
for a, b in G:      # the missing point: its two sides go on with the slope of the crest, a little broken
    x = np.arange(a - 1, b + 2); w = (b - a) / 2 + 1; k = .5 + .22 * g.uniform(-1, 1); u = (x - (a - 1)) / (b - a + 2); f = np.where(u < k, u / k, (1 - u) / (1 - k)) ** 1.12; n = np.interp(x, np.linspace(x[0], x[-1], 9), np.r_[0, g.uniform(-1, 1, 7), 0]) * .10 * w; crest = d[x] - (1.10 * w * f + n * (f > .1)).clip(0, d[x] - 1.5); al = (y - crest + .5).clip(0, 1) * 255; m = y < d[x] + 1; A2[:, x, 3] = np.where(m, al, A2[:, x, 3])
Image.fromarray(A2.clip(0, 255).round().astype(np.uint8)).save(OUT + "/nat_monts_a.webp", quality=88, method=5, exact=True); Image.fromarray(B2.clip(0, 255).round().astype(np.uint8)).save(OUT + "/nat_monts_b.webp", quality=88, method=5); print("sommets refaits", G)
