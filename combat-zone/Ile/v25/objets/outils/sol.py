"""The floor of the shop: 6 x 6 tiles of 40 cm, speckled stone, worn joints; colour, and relief + roughness (red green = slope, blue = roughness). Also the sheet of fresh things."""
import numpy as np, sys, glob, os, json
from PIL import Image, ImageFilter
O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"; r = np.random.default_rng(3); N = 1024
def bruit(f, k=0):
    q = np.fft.rfft2(np.random.default_rng(k).standard_normal((N, N))); y, x = np.meshgrid(np.fft.fftfreq(N) * N, np.fft.rfftfreq(N) * N, indexing="ij"); a = np.hypot(x, y); q *= np.exp(-((a - f) / (f * .55)) ** 2); z = np.fft.irfft2(q, (N, N)); z -= z.min(); return z / z.max()
t = np.asarray(Image.open(O + "/dl/ph/terrazzo_tiles/col.jpg").convert("RGB").resize((N, N)), np.float32) / 255
n = 6; px = N / n; y, x = np.mgrid[0:N, 0:N].astype(np.float32); i, j = (y // px).astype(int), (x // px).astype(int); u, v = (x % px) / px, (y % px) / px; d = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * px
teinte = r.uniform(.94, 1.03, (n, n)); base = np.where(((i + j) % 2)[..., None] == 0, [.80, .775, .715], [.745, .725, .67]); grain = np.zeros((N, N), np.float32)
for s, a in ((1, .10), (2, .09), (3, .07)):
    g = (r.random((N // s + 1, N // s + 1)) - .5); g = np.kron(g, np.ones((s, s)))[:N, :N]; grain += np.where(np.abs(g) > .43, g * a * 4, 0)
c = base * teinte[i, j][..., None] * (1 + grain[..., None] * .55); c *= (.93 + .10 * bruit(5, 1) + .05 * bruit(30, 2))[..., None]
joint = np.clip(1.9 - d + (bruit(60, 4) - .5) * 1.6, 0, 1); bord = np.clip(1 - d / 5, 0, 1); c = c * (1 - joint[..., None]) + np.array([.30, .275, .235]) * joint[..., None]; c *= (1 - .16 * bord * (1 - joint))[..., None]
ecl = (bruit(90, 9) > .80) & (d < 7) & (r.random((n, n))[i, j] < .35); c = np.where(ecl[..., None], c * .55, c)
h = -joint * 1.0 - bord * .30 + (r.random((n, n)) - .5)[i, j] * .1 * u + bruit(12, 7) * .22; h = sum(np.roll(np.roll(h, a, 0), b, 1) * (2 - abs(a)) * (2 - abs(b)) for a in (-1, 0, 1) for b in (-1, 0, 1)) / 16; gx = np.roll(h, -1, 1) - np.roll(h, 1, 1); gy = np.roll(h, -1, 0) - np.roll(h, 1, 0); k = 2.2; m = np.sqrt((gx * k) ** 2 + (gy * k) ** 2 + 1)
rug = .22 + .20 * bruit(14, 5) + .10 * bruit(70, 6) + joint * .6
Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).save(O + "/images/sol.png"); Image.fromarray((np.clip(np.stack([-gx * k / m * .5 + .5, -gy * k / m * .5 + .5, rug], 2), 0, 1) * 255).astype(np.uint8)).save(O + "/images/sol_n.png")
