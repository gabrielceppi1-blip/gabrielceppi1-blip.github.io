"""The horizon: wooded hills, then snowy mountains, all around, seen from the middle. One long picture with the shape of the ground (the light is made in the game).
python monts.py <out>     nat_monts_a.webp: normal, sky; nat_monts_b.webp: what covers it (wood, rock, snow), how far, small shade."""
import sys, numpy as np
from scipy import ndimage as nd
from PIL import Image
OUT = sys.argv[1]; g = np.random.default_rng(21); W, H, S = 4096, 512, 2; LOW, TOP = -2.0, 12.5      # degrees
n = 1024; f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None] ** 2; R = np.fft.fft2(g.normal(size=(n, n))); q = np.fft.ifft2(R * np.exp(-((np.sqrt(f) - 1 / 128) / (1 / 340)) ** 2)).real; q /= q.std() * 2.2; gy, gx = np.gradient(q, axis=(0, 1)); CELL = 128.
def noise(x, y):
    c = np.stack([(y * CELL) % n, (x * CELL) % n]); return [nd.map_coordinates(m, c, order=1, mode="grid-wrap") for m in (q, gx * CELL, gy * CELL)]
az = np.linspace(0, 2 * np.pi, W, endpoint=False); r = np.geomspace(800, 10500, 1900); X, Y = np.outer(r, np.cos(az)).astype(np.float32), np.outer(r, np.sin(az)).astype(np.float32)
def ridged(x, y, base, oct_, gain=1.9):
    """Crests with smaller crests on them, never needles."""
    s = np.zeros_like(x); w_ = 1.; a = .5; p = base; c, t = .8, .6
    for o in range(oct_): v = noise(x / p + 7.3 * o, y / p - 3.1 * o)[0]; q_ = (1 - np.minimum(1, np.abs(v) * 1.25)) ** 2 * w_; w_ = np.clip(q_ * gain, 0, 1); s += q_ * a; a *= .5; p *= .47; x, y = c * x - t * y, t * x + c * y
    return s
def fbm(x, y, base, oct_):
    s = np.zeros_like(x); a = .5; p = base; c, t = .8, .6
    for o in range(oct_): s += noise(x / p + 3.3 * o, y / p + 5.1 * o)[0] * a; a *= .47; p *= .5; x, y = c * x - t * y, t * x + c * y
    return s
so = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); rr = r[:, None]
wx, wy = X + 420 * noise(X / 2300, Y / 2300)[0], Y + 420 * noise(X / 2300 + 5, Y / 2300 + 9)[0]
low = noise(X / 8000 + .37, Y / 8000 + .11)[0]; m = ridged(wx, wy, 5200., 9); hills = fbm(X + 500, Y, 1700., 7)
mount = so(2600, 5600, rr) * (240 + 980 * np.clip(m - .20, 0, 1.2) * (1 + .45 * np.clip(low, -1, 1))) * so(-1.35, -.2, low + .35)
h = so(900, 1900, rr) * (70 + 190 * np.clip(hills + .25, 0, 3)) + so(1700, 3300, rr) * (90 + 260 * np.clip(hills + .3, 0, 2)) * (1 - .6 * so(3200, 5200, rr)) + mount - 6
e = np.degrees(np.arctan2(h - 12, rr)); top = np.maximum.accumulate(e, 0); rows = np.linspace(TOP, LOW, H * S)
ix = np.empty((H * S, W), np.int32)
for i in range(W): ix[:, i] = np.searchsorted(top[:, i], rows)
sky = ix >= len(r); ix = np.minimum(ix, len(r) - 1); c = np.broadcast_to(np.arange(W), ix.shape)
dr = np.gradient(h, axis=0) / np.gradient(r)[:, None]; da = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / (2 * rr * 2 * np.pi / W); da = nd.uniform_filter1d(da, 3, axis=1, mode="wrap"); ca, sa = np.cos(az), np.sin(az); gx_ = dr * ca - da * sa; gy_ = dr * sa + da * ca; steep = np.hypot(gx_, gy_)
N = np.stack([-gx_, np.ones_like(gx_), gy_], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)                     # x east, up, z south
rough = noise(X / 420, Y / 420)[0]; snow = so(400, 640, h + rough * 130 - steep * 120) * so(2.6, 1.25, steep); wood = so(640, 430, h + rough * 120) * so(1.30, .80, steep); cover = np.where(wood > .5, .5 - wood * .5, .5) ; cover = np.clip(.5 - .5 * wood + .5 * snow, 0, 1)
curve = np.clip((nd.uniform_filter(h, (15, 9), mode=("nearest", "wrap")) - h) / 28, -1, 1); grain = noise(X / 60, Y / 60)[0] * .35 + noise(X / 28, Y / 28)[0] * .3; shade = np.clip(.62 - curve * .30 + grain * wood * .35 + rough * .06, 0, 1)
def out(v): return v[ix, c]
def small(a): return a.reshape(H, S, W, *a.shape[2:]).mean(1)
al = small(1. - sky); w = (1. - sky)
def filled(v): v = out(v) * w; return small(v) / np.maximum(al, 1e-3)
def down(a):
    """What is under the sky takes the colour of the crest below it."""
    for y in range(H - 2, -1, -1): k = al[y] < .02; a[y][k] = a[y + 1][k]
    return a
A = np.dstack([down(filled(N[..., i] * .5 + .5)) for i in range(3)] + [al]); B = np.dstack([down(filled(cover)), down(filled(np.broadcast_to(so(800, 9500, rr), h.shape))), down(filled(shade))])
Image.fromarray((A.clip(0, 1) * 255).astype(np.uint8)).save(f"{OUT}/nat_monts_a.webp", quality=88, method=5, exact=True); Image.fromarray((B.clip(0, 1) * 255).astype(np.uint8)).save(f"{OUT}/nat_monts_b.webp", quality=86, method=5)
L = np.array([-.70, .45, .37]); L /= np.linalg.norm(L); n_ = A[..., :3] * 2 - 1; l = np.clip(n_ @ L, 0, 1)[..., None] * 1.1 + .35; col = np.where(B[..., :1] < .5, np.array([.07, .10, .05]) + (np.array([.30, .29, .27]) - np.array([.07, .10, .05])) * (B[..., :1] * 2), np.array([.30, .29, .27]) + (np.array([.92, .94, .98]) - np.array([.30, .29, .27])) * (B[..., :1] * 2 - 1)) * l * (.5 + B[..., 2:] * .8); hz = (1 - np.exp(-B[..., 1:2] * 1.5)) * .62; v = col * (1 - hz) + np.array([.62, .70, .80]) * hz; v = v * al[..., None] + np.array([.55, .68, .85]) * (1 - al[..., None]); Image.fromarray((np.clip(v, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).save(f"{OUT}/_essai.jpg", quality=90)
import os; print(os.path.getsize(f"{OUT}/nat_monts_a.webp"), os.path.getsize(f"{OUT}/nat_monts_b.webp"), "haut", e.max().round(1), "neige", (cover[sky.shape[0] * 0:] > .75).mean().round(2))
