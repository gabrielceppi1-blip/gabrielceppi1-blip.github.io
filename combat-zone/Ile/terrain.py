"""Heights, roads and ground kinds of the island, from the drawing (Plan/plan.json).
python terrain.py <plan.json> <out folder>. Metres; x east, y north, z up; the water is at 0."""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as blur, map_coordinates
P, OUT = json.load(open(sys.argv[1])), sys.argv[2]
K, HALF = .27, 256
N = 2 * HALF + 1
rnd = np.random.default_rng(7)
w = lambda p: ((p[0] - 750) * K, (750 - p[1]) * K)

def smooth(p, closed=False, step=1.):
    q, n = [], len(p)
    for i in range(n if closed else n - 1):
        a, b, c, d = [np.array(p[k % n] if closed else p[min(max(k, 0), n - 1)], float) for k in (i - 1, i, i + 1, i + 2)]
        for t in np.linspace(0, 1, 12, endpoint=False):
            q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    q.append(np.array(p[0 if closed else -1], float))
    q = np.array(q)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    u = np.linspace(0, s[-1], max(2, int(s[-1] / step) + 1))
    return np.c_[np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])]

U = 2  # pictures at half a metre
def mask(draw):
    im = Image.new("L", (N * U, N * U))
    draw(ImageDraw.Draw(im), lambda p: [((x + HALF + .5) * U, (HALF + .5 - y) * U) for x, y in p])
    return np.asarray(im) > 127
def line(p, width):
    def f(d, T):
        r = width * U / 2
        for x, y in T(p):
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return f
def sdf(m):
    """Metres to the edge, positive inside. Index [row from north, column]."""
    return ((edt(m) - edt(~m)) / U)[U // 2::U, U // 2::U][:N, :N]
def cloud(cells):
    a = 0
    for o in range(4):
        g = rnd.random((cells << o, cells << o), np.float32)
        a = a + np.asarray(Image.fromarray(g).resize((N, N), Image.BICUBIC)) / (1 << o)
    return a / 1.875
S = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
coast = smooth([w(p) for p in P["cote"]], True)
land = sdf(mask(lambda d, T: d.polygon(T(coast), fill=255)))
rivers = [(smooth([w(p) for p in r["p"]], step=.5), r["l"] * K) for r in P["riviere"]]
lake = smooth([w(p) for p in P["lac"]], True)
wm = mask(lambda d, T: d.polygon(T(lake), fill=255))
for p, l in rivers:
    wm |= mask(line(p, l))
river = sdf(wm)
roads = [[w(p) for p in r] for r in P["route"]]
roads[3][-1] = (252, roads[3][-1][1] + 4)
roads = [smooth(r, step=2.) for r in roads]
paths = [smooth([w(p) for p in r], step=.5) for r in P["chemin"]]
Y, X = np.mgrid[HALF:-HALF - 1:-1, -HALF:HALF + 1].astype(float)
# Hills away from the coast, and a few chosen ones that give a view.
H = 3.0 + (cloud(6) - .5) * 9 * S(land, 8, 45)
for px, py, h, r in ((1180, 430, 11, 150), (330, 1010, 9, 130), (1200, 1010, 9, 140), (330, 270, 8, 110), (1000, 390, 5, 90), (560, 1290, 4, 90), (960, 1080, 5, 90)):
    cx, cy = w((px, py))
    H += h * np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * (r * K * .55) ** 2)) * S(land, 6, 30)
H = np.maximum(H, 2.2)
H = blur(H, 2)
ij = lambda p: (HALF - p[:, 1], p[:, 0] + HALF)
def level(field, m, inner, outer):
    """Brings the ground to a field near a place; m is the distance to it."""
    k = S(m, outer, inner)
    return H * (1 - k) + field * k
def spread(p, z):
    """Value of the nearest point of a line, over the whole ground."""
    m = np.ones((N, N), bool); v = np.zeros((N, N))
    a, b = [np.clip(np.round(c).astype(int), 0, N - 1) for c in ij(p)]
    m[a, b] = False; v[a, b] = z
    d, i = edt(m, return_indices=True)
    return d, v[i[0], i[1]]
# Buildings stand on flat ground.
pads = []
for x0, y0, x1, y1 in P["batiments"]:
    a, b = w((x0, y0)), w((x1, y1))
    cx, cy, sx, sy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, abs(b[0] - a[0]) / 2, abs(a[1] - b[1]) / 2
    pads.append([cx, cy, sx, sy])
extra = [(1170, 590, 9), (985, 1225, 9), (400, 250, 9), (765, 560, 7), (652, 728, 7), (1090, 1345, 16)]
allpads = [(cx, cy, max(sx, 4) + 2, max(sy, 4) + 2) for cx, cy, sx, sy in pads] + [(*w((x, y)), r, r) for x, y, r in extra]
def profiles():
    out = []
    for r in roads:
        z = map_coordinates(blur(H, 4), ij(r), order=1)
        z = np.convolve(np.pad(z, 12, "edge"), np.hanning(25) / np.hanning(25).sum(), "valid")
        out.append(np.maximum(z, 2.5))
    return out
for turn in range(3):
    Z = profiles()
    ends = {}
    # Roads agree where they meet.
    for i, r in enumerate(roads):
        d, v = np.full(len(r), 1e9), np.zeros(len(r))
        for j, q in enumerate(roads):
            if j < i:
                g = np.hypot(r[:, None, 0] - q[None, :, 0], r[:, None, 1] - q[None, :, 1])
                k = g.argmin(1); m = g.min(1); s = m < d; d[s] = m[s]; v[s] = Z[j][k][s]
        k = S(d, 26, 5); Z[i] = Z[i] * (1 - k) + v * k
    for r, z in zip(roads, Z):
        d, v = spread(r, z); H = level(v, d, 4.6, 14)
    for cx, cy, sx, sy in allpads:
        d = np.maximum(np.maximum(abs(X - cx) - sx, abs(Y - cy) - sy), 0)
        z = float(np.median(H[d <= 0])); z = max(z, 2.4); H = level(z, d, .8, 9)
for r, z in zip(roads, Z):
    d, v = spread(r, z); H = level(v, d, 4.0, 9)
deck = H.copy()
# Beach, sea bed, river bed.
beach = np.where(land > 0, S(land, -2, 15) ** .8, 0)
H = np.where(land > 15, H, -.35 + (H + .35) * beach)
H = np.where(land <= 0, np.minimum(H, -.35 + land * .16 - .0016 * land ** 2), H)
H = np.maximum(H, -9)
bank = S(-river, 0, 5.5)
H = np.where(river > 0, np.minimum(H, -.35 - 1.7 * S(river, 0, 3.2)), np.where((river > -5.5) & (land > -4), np.minimum(H, -.35 + (H + .35) * bank), H))
H = H + (cloud(60) - .5) * .22 * S(land, 4, 14)
# Where a road crosses water: the bridge.
dr = np.full((N, N), 1e9); dv = np.zeros((N, N))
for r, z in zip(roads, Z):
    d, v = spread(r, z); m = d < dr; dr[m] = d[m]; dv[m] = v[m]
near = S(dr, 6.5, 3.6)
over = (dv - H) > .9
soft = (dr < 6.5) & ~over
H = np.where(soft, H * (1 - near) + (dv - .06) * near, H)
bridge = [[bool(v) for v in (z - map_coordinates(H, ij(r), order=1)) > .7] for r, z in zip(roads, Z)]
dp = np.full((N, N), 1e9)
for p in paths:
    dp = np.minimum(dp, spread(p, 0)[0])
gy, gx = np.gradient(H); slope = np.hypot(gx, gy)
pad = np.zeros((N, N))
for cx, cy, sx, sy in allpads:
    pad = np.maximum(pad, S(np.hypot(np.maximum(abs(X - cx) - sx, 0), np.maximum(abs(Y - cy) - sy, 0)) + (cloud(40) - .5) * 4, 3.5, 0))
n = cloud(50)
dirt = np.maximum.reduce([S(dp + (n - .5) * 1.6, 1.9, .7), pad * .85, S(dr + (n - .5) * 2, 5.6, 3.6) * .8, S(cloud(14), .60, .72) * .55])
sand = np.maximum(S(land + (n - .5) * 5, 15, 9), S(river + (n - .5) * 1.5, -2.4, -.6) * .8)
rock = S(slope + (n - .5) * .3, .62, .9) * S(land, -1, 6)
splat = (np.clip(np.dstack([dirt, sand, rock]), 0, 1) * 255).astype(np.uint8)
os.makedirs(OUT, exist_ok=True)
Image.fromarray(splat).resize((1026, 1026), Image.BICUBIC).save(OUT + "/sol.webp", quality=92)
np.save(OUT + "/hauteur.npy", H.astype(np.float32))
np.savez(OUT + "/champs.npz", H=H, land=land, river=river, road=dr, roadz=dv, path=dp, pad=pad, slope=slope)
json.dump(dict(k=K, half=HALF, roads=[[[round(float(a), 3), round(float(b), 3), round(float(c), 3)] for (a, b), c in zip(r, z)] for r, z in zip(roads, Z)], bridge=bridge, pads=pads, coast=coast[::3].round(2).tolist()), open(OUT + "/terrain.json", "w"))
print("H", H.min().round(2), H.max().round(2), "ponts", [sum(b) * 2 for b in bridge], "pente route max", max(float(np.abs(np.diff(z)).max() / 2) for z in Z))
L = np.clip(.6 + (-gx * .7 + gy * .5) * .9, .2, 1.4)[..., None]
c = np.where(H[..., None] < 0, [60, 100, 125], np.array([95, 105, 62]) * (1 - dirt[..., None]) + np.array([140, 112, 78]) * dirt[..., None]); c = c * (1 - sand[..., None] * (H[..., None] > 0)) + np.array([196, 178, 138]) * sand[..., None] * (H[..., None] > 0); c = c * (1 - rock[..., None]) + 120 * rock[..., None]
c = np.where((dr < 3.3)[..., None], 70, c)
Image.fromarray(np.clip(c * L, 0, 255).astype(np.uint8)).resize((1026, 1026)).save(OUT + "/apercu.jpg")
