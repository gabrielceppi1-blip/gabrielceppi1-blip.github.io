"""Heights, roads and kinds of ground of the second map, from its drawing. python terrain_2.py <folder with plan2.json>
Metres; x east, y north, z up; the water is at 0. Writes champs.npz, hauteur.npy, sol_2.webp, sol_plus.npz (snow, leaves), terrain.json, relief.jpg."""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as blur, map_coordinates, zoom
from scipy.interpolate import RBFInterpolator
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tailles_2 import SIZE
OUT = sys.argv[1]; P = json.load(open(OUT + "/plan2.json")); HALF = P["half"]; N = 2 * HALF + 1; U = 2; rnd = np.random.default_rng(23)
S = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
Y, X = np.mgrid[HALF:-HALF - 1:-1, -HALF:HALF + 1].astype(float)
ij = lambda p: (HALF - p[:, 1], p[:, 0] + HALF)
def smooth(p, closed=False, step=1.):
    q, n = [], len(p)
    for i in range(n if closed else n - 1):
        a, b, c, d = [np.array(p[k % n] if closed else p[min(max(k, 0), n - 1)], float) for k in (i - 1, i, i + 1, i + 2)]
        for t in np.linspace(0, 1, 12, endpoint=False): q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    q.append(np.array(p[0 if closed else -1], float)); q = np.array(q); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, s[-1], max(2, int(s[-1] / step) + 1)); return np.c_[np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])]
def mask(draw):
    im = Image.new("L", (N * U, N * U)); draw(ImageDraw.Draw(im), lambda p: [((x + HALF + .5) * U, (HALF + .5 - y) * U) for x, y in p]); return np.asarray(im) > 127
def line(p, w):
    def f(d, T):
        r = w * U / 2
        for i, (x, y) in enumerate(T(p)): q = r * (1 + (.13 * math.sin(i * .031 + 1) + .10 * math.sin(i * .083)) * (w > 8)); d.ellipse([x - q, y - q, x + q, y + q], fill=255)      # a river is never of one width
    return f
def sdf(m): return ((edt(m) - edt(~m)) / U)[U // 2::U, U // 2::U][:N, :N]      # metres to the edge, positive inside
def poly(p): return sdf(mask(lambda d, T: d.polygon(T(p), fill=255)))
def cloud(cells, o=4, seed=None):
    g_ = rnd if seed is None else np.random.default_rng(seed); a = 0; w = 0
    for i in range(o): n = min(cells << i, N); a = a + np.asarray(Image.fromarray(g_.random((n, n), np.float32)).resize((N, N), Image.BICUBIC)) / (1 << i); w += 1 / (1 << i)
    return a / w
def erode(cells, oct=6, seed=5):
    """Mountains worn by the rain: each finer layer is weaker where the coarser ones are steep."""
    g_ = np.random.default_rng(seed); a, b, gx, gy = np.zeros((N, N)), .5, np.zeros((N, N)), np.zeros((N, N))
    for i in range(oct):
        n = cells << i
        if n > N: break
        z = np.asarray(Image.fromarray(g_.random((n, n), np.float32)).resize((N, N), Image.BICUBIC)).astype(float); y_, x_ = np.gradient(z * N / n / 2.2); gx += x_; gy += y_; a += b * z / (1 + 1.6 * (gx * gx + gy * gy)); b *= .52
    return a
# ---------- The great shapes ----------
Q = np.array(P["points"], float); k_ = 113; g = np.linspace(-HALF, HALF, k_); gy_, gx_ = np.meshgrid(g[::-1], g, indexing="ij"); pts = np.c_[gx_.ravel(), gy_.ravel()]
def field(v, sm): return zoom(RBFInterpolator(Q[:, :2] / 100, v, kernel="thin_plate_spline", smoothing=sm)(pts / 100).reshape(k_, k_), N / k_, order=3, grid_mode=False)[:N, :N]
H = field(Q[:, 2], .0004); rough = np.clip(blur(zoom(RBFInterpolator(Q[:, :2] / 100, Q[:, 3], kernel="linear", smoothing=.001)(pts / 100).reshape(k_, k_), N / k_, order=1), 5), 0, 1)
e = erode(7); e = (e - e.mean()) / e.std(); ridge = 1 - abs(2 * cloud(11, 4, 31) - 1); ridge = (ridge - ridge.mean()) / ridge.std(); fine = cloud(60, 3, 8) - .5
hills = (cloud(9, 3, 71) - .5) * 26 * S(H, 5, 13) * S(rough, .12, .3) + (cloud(24, 2, 72) - .5) * 7 * S(H, 4, 10) * S(rough, .08, .25)      # the green hills of the valley
H = H + hills + rough ** 1.3 * (e * (2.6 + .085 * np.maximum(H, 0)) + ridge * (1.0 + .07 * np.maximum(H, 0))) + rough * fine * 3
wob = (cloud(13, 3, 61) - .5) * 26 + (cloud(38, 2, 62) - .5) * 8; keepq = S(np.hypot(np.maximum(abs(X - 148) - 62, 0), Y + 303), 14, 44)
mer = poly(P["mer"]) + wob * .8 * keepq; land = -mer; lac = poly(smooth(P["lac"], True)) + wob * .62; rivers = [(smooth(r["p"], step=.5), r["l"]) for r in P["riviere"]]; rm = np.zeros((N * U, N * U), bool)
for p, l in rivers: rm |= mask(line(p, l))
riv = sdf(rm); ilot = np.min([np.hypot(X - x, Y - y) - r * (1 + .22 * np.sin(3 * np.arctan2(Y - y, X - x) + 1) + .1 * np.sin(5 * np.arctan2(Y - y, X - x))) for x, y, r in P["ilot"]], 0)
lac = np.minimum(lac, ilot); river = np.maximum(lac, riv); river = np.where(land < 6, np.minimum(river, land + 1), river)      # the river ends in the sea
H = np.where(ilot < 26, np.maximum(1.0, 6.2 * S(-ilot, 0, 11) + (e * .35) * S(-ilot, 0, 8)), H) if len(P["ilot"]) else H
H = np.where(H > 96, 96 + 36 * np.tanh((H - 96) / 40), H); H = np.maximum(H, 2.6 - .2 * S(land, 30, 6)); H = blur(H, 1.4)
# ---------- The dam: an empty basin behind it, a gorge before it ----------
A, B = [np.array(p, float) for p in P["barrage"]]; ax = (B - A) / np.linalg.norm(B - A); up = np.array((ax[1], -ax[0])); up = up if up @ (np.array((-300, 312.)) - A) > 0 else -up      # towards the basin
side = (X - A[0]) * up[0] + (Y - A[1]) * up[1]; along_ = (X - A[0]) * ax[0] + (Y - A[1]) * ax[1]; bassin = poly(P["bassin"]); floor_ = 13.2 + 5.2 * S(side, 10, 130) + (cloud(26, 3, 3) - .5) * 1.6
carve = H * (1 - S(bassin, -3, 15)) + np.minimum(H, floor_) * S(bassin, -3, 15); H = np.where((side > -1) & (bassin > -8), carve, H); basin = np.where(side > 0, S(bassin, -6, 6), 0)
# ---------- Buildings and flat places ----------
def box(k, a): W, L = SIZE[k]; c, s = abs(math.cos(math.radians(a))), abs(math.sin(math.radians(a))); return [(W * c + L * s) / 2, (W * s + L * c) / 2]
B_ = [b for b in ([] if "nu" in sys.argv else P.get("batiments", [])) if b[0] not in ("digue", "viaduc", "grue_quai")]
pads = [[b[1], b[2], *box(b[0], b[3])] for b in B_]; plats = P.get("plats", [])
turned = [(x + 1.3 * math.sin(math.radians(a)), y - 1.3 * math.cos(math.radians(a)), SIZE[k][0] / 2 + .9, SIZE[k][1] / 2 + 2.2, a, None) for k, x, y, a in [b[:4] for b in B_]]      # more room before the front door
def flat(H, L):
    """Yards, runways, squares: [x, y, half width, half depth, degrees, height or null, slope of the edge]"""
    for x, y, sx, sy, a, z, w in L:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); u, v = abs((X - x) * c + (Y - y) * s), abs(-(X - x) * s + (Y - y) * c); d = np.hypot(np.maximum(u - sx, 0), np.maximum(v - sy, 0)); z_ = float(np.median(H[d <= 0])) if z is None else z; k = S(d, w + 1.2 * abs(H - z_), .5); H = H * (1 - k) + z_ * k
    return H
cx_, cy_, cr, cz, ch, cd = P["carriere"]; qr = np.hypot(np.maximum(abs(X - cx_) - 15, 0), np.maximum(abs(Y - cy_) - 12, 0)) + 15 + (cloud(90, 2, 81) - .5) * 3; qt = np.maximum(0, (qr - cr) / cd); H = np.minimum(H, np.where(qt < 6, cz + ch * (np.floor(qt) + S(qt % 1, 0, .36)), cz + ch * 6 + np.maximum(0, qr - cr - cd * 6) * 1.45))      # the quarry: straight benches along the lines of the grid (no saw-teeth from far), and above them a slope, never a wall
H = flat(H, plats)
ROUTES = False
def terraces(H, last=False):
    """Flat ground under each building, turned like it, with round corners; the slope around is as long as the step is high."""
    top, num, den = np.zeros((N, N)), np.zeros((N, N)), np.full((N, N), 1e-9); vois = spread(np.concatenate(ROAD), np.concatenate(Z)) if ROUTES else None
    for cx, cy, sx, sy, a, _ in turned:
        R_ = int(math.hypot(sx, sy)) + 26; j0, j1, i0, i1 = [int(np.clip(v, 0, N)) for v in (cx + HALF - R_, cx + HALF + R_, HALF - cy - R_, HALF - cy + R_)]; W_ = np.s_[i0:i1, j0:j1]
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x, y = X[W_] - cx, Y[W_] - cy; u, v = abs(x * c + y * s), abs(-x * s + y * c); d = np.hypot(np.maximum(u - sx, 0), np.maximum(v - sy, 0)); h = H[W_]; z = max(float(np.median(h[d <= .5])), 2.4)
        if vois and not any(abs(cx - p[0]) < p[2] and abs(cy - p[1]) < p[3] for p in plats):      # near a road, the yard is nearly as high as the road: no wall between them
            dr_ = np.where(d <= .5, vois[0][W_], 1e9); q = dr_.argmin(); e = float(dr_.flat[q]); t = .45 + .17 * max(0., e - 5.5); vr = float(vois[1][W_].flat[q]); z = max(2.4, min(max(z, vr - t), vr + t)) if e < 24 else z
        step = float(abs(h[d < 3] - z).max())
        k = S(d, float(np.clip(1.2 + 1.6 * step, 1.5, 6)) if last else float(np.clip(4 + 3.0 * step, 6, 24)), .7); w_ = k / (d + .03) ** 3; top[W_] = np.maximum(top[W_], k); num[W_] += w_ * z; den[W_] += w_
    return H * (1 - top) + num / den * top
# ---------- Roads: never steeper than 14 %, cut into the slopes, all at the same height where they meet ----------
ROAD = [smooth(r, step=2.) for r in P["route"]]; NR = len(ROAD); RL = smooth(P["rail"], step=2.); PATH = [smooth(r, step=1.) for r in P["chemin"]]; GR = .112
def spread(p, z):
    m = np.ones((N, N), bool); v = np.zeros((N, N)); a, b = [np.clip(np.round(c).astype(int), 0, N - 1) for c in ij(p)]; m[a, b] = False; v[a, b] = z; d, i = edt(m, return_indices=True); return d, v[i[0], i[1]]
def network(L, raw, g, fixed, rounds=26):
    """Heights as near as possible to the ground, with a slope of at most g along every line and equal heights where two lines meet. fixed: {(line, point): height}"""
    st = [np.hypot(*np.diff(r, axis=0).T) for r in L]; link = []
    for i, r in enumerate(L):
        for j in range(i):
            d = np.hypot(r[:, None, 0] - L[j][None, :, 0], r[:, None, 1] - L[j][None, :, 1])
            for e_ in {0, len(r) - 1}:
                if d[e_].min() < 3: link.append((i, e_, j, int(d[e_].argmin())))
            for e_ in {0, len(L[j]) - 1}:
                if d[:, e_].min() < 3: link.append((i, int(d[:, e_].argmin()), j, e_))
            m = d.min(1); k = m.argmin()
            if 0 < k < len(r) - 1 and m[k] < 1.6: link.append((i, int(k), j, int(d[k].argmin())))
    if np.hypot(*(L[0][0] - L[0][-1])) < 3: link.append((0, 0, 0, len(L[0]) - 1))
    def env(Z, sg):
        Z = [sg * z.copy() for z in Z]
        for t in range(rounds):
            for i, z in enumerate(Z):
                for k in range(1, len(z)): z[k] = min(z[k], z[k - 1] + g[i] * st[i][k - 1])
                for k in range(len(z) - 2, -1, -1): z[k] = min(z[k], z[k + 1] + g[i] * st[i][k])
            for i, a, j, b in link: v = min(Z[i][a], Z[j][b]); Z[i][a] = Z[j][b] = v
        return [sg * z for z in Z]
    if fixed:
        lo = [np.full(len(z), -1e4) for z in raw]; hi = [np.full(len(z), 1e4) for z in raw]
        for (i, k), v in fixed.items(): lo[i][k] = hi[i][k] = v
        hi = env(hi, 1); lo = env(lo, -1); raw = [np.clip(z, a, b) for z, a, b in zip(raw, lo, hi)]
    a, b = env(raw, 1), env(raw, -1); return [(p + q) / 2 for p, q in zip(a, b)], link
def soft(z, n): return np.convolve(np.pad(z, n, "edge"), np.hanning(2 * n + 1) / np.hanning(2 * n + 1).sum(), "valid")
def ground(r, sigma=3.):
    """What the road would like to follow: the ground, and over the water a straight line from bank to bank."""
    z = map_coordinates(blur(H, sigma), ij(r), order=1); w = map_coordinates(np.maximum(river, -land), ij(r), order=1) > -4.5; w |= (map_coordinates(basin, ij(r), order=1) > .4) & (abs(map_coordinates(side, ij(r), order=1)) < 9); i = 0
    while i < len(z):
        if w[i]:
            j = i
            while j < len(z) and w[j]: j += 1
            a, b = z[max(0, i - 2)], z[min(len(z) - 1, j + 1)]; m = max(3.6, min(a, b)); z[i:j] = np.linspace(max(a, m), max(b, m), j - i) if i and j < len(z) else m; i = j
        else: i += 1
    return np.maximum(z, 3.0)
VA, VB = [np.array(p, float) for p in P["viaduc"]]; vd = (VB - VA) / np.linalg.norm(VB - VA); on_via = lambda p: ((p - VA) @ vd > -2) & ((p - VA) @ vd < np.linalg.norm(VB - VA) + 2)
zr = ground(RL, 5.); zr[RL[:, 0] < P['tunnel'][0][0] + 14] = zr[np.argmax(RL[:, 0] > P['tunnel'][0][0] + 14)]; zr[RL[:, 0] > P['tunnel'][1][0] - 14] = zr[np.argmax(RL[:, 0] > P['tunnel'][1][0] - 14) - 1]; zr[on_via(RL)] = np.interp((RL[on_via(RL)] - VA) @ vd, [0, np.linalg.norm(VB - VA)], [zr[np.hypot(*(RL - VA).T).argmin()], zr[np.hypot(*(RL - VB).T).argmin()]])
ZR = network([RL], [zr], [.024], {})[0][0]; ZR = soft(ZR, 24); CROSS = []; fixed = {}
for i, r in enumerate(ROAD):
    d = np.hypot(r[:, None, 0] - RL[None, :, 0], r[:, None, 1] - RL[None, :, 1]); m = d.min(1)
    for k in range(1, len(r) - 1):
        if m[k] < 2.2 and m[k] <= m[k - 1] and m[k] <= m[k + 1] and not on_via(r[k:k + 1])[0]: fixed[(i, k)] = float(ZR[d[k].argmin()]) + .02; CROSS.append((i, k))
BAR = [i for i, n in enumerate(P["nom_route"]) if n == "barrage"][0]; crest = 31.4
for k, p in enumerate(ROAD[BAR]):
    if abs((p - A) @ up) < 1.5 and -4 < (p - A) @ ax < np.linalg.norm(B - A) + 4: fixed[(BAR, k)] = crest
print("passages a niveau", [(P["nom_route"][i], ROAD[i][k].round().tolist(), round(fixed[(i, k)], 1)) for i, k in CROSS])
for turn in range(3):
    RAW = [ground(r) for r in ROAD]; Z, LINK = network(ROAD, RAW, [GR] * NR, fixed); Z = [soft(z, 5) for z in Z]
    for i, a, j, b in LINK:                                     # the last centimetres where they meet
        dz = Z[j][b] - Z[i][a]; Z[i] += dz * np.exp(-((np.arange(len(Z[i])) - a) / 5.) ** 2)
    for (i, k), v in fixed.items(): Z[i] += (v - Z[i][k]) * np.exp(-((np.arange(len(Z[i])) - k) / 4.) ** 2)
    ZP = []
    for r in PATH:
        z = map_coordinates(blur(H, 1.6), ij(r), order=1); z = np.maximum(network([r], [z], [.40], {}, 1)[0][0], 1.0); ZP.append(soft(z, 4))
    ROUTES = True
    if turn < 2:
        wide = lambda v, a: np.clip(a + 1.25 * abs(H - v), a + 4, a + 26)
        for r, z in zip(PATH, ZP): d, v = spread(r, z); k = S(d, wide(v, 1.6), 1.5) * (river < -1); H = H * (1 - k) + v * k
        ok = ~on_via(RL) | (abs(ZR - map_coordinates(H, ij(RL), order=1)) < 2.5); d, v = spread(RL[ok], ZR[ok]); k = S(d, wide(v, 4.2), 4.2); H = H * (1 - k) + (v - .02) * k
        for r, z in zip(ROAD, Z): d, v = spread(r, z); w = wide(v, 4.4); k = S(d, w, 4.4) * np.where((abs(side) < 9) & (along_ > -2) & (along_ < np.linalg.norm(B - A) + 2), 0, 1); H = H * (1 - k) + v * k
        H = terraces(H); H = flat(H, plats)
for r, z in zip(PATH, ZP): d, v = spread(r, z); k = S(d, 5, 1.2) * (river < -1); H = H * (1 - k) + v * k
on_dam = (abs(side) < 9) & (along_ > -2) & (along_ < np.linalg.norm(B - A) + 2)
for r, z in zip(ROAD, Z): d, v = spread(r, z); k = S(d, np.clip(5 + 1.1 * abs(H - v), 8, 15), 4.1) * ~on_dam; H = H * (1 - k) + v * k      # the houses do not hollow the roads
ok = ~on_via(RL) | (abs(ZR - map_coordinates(H, ij(RL), order=1)) < 2.5); d, v = spread(RL[ok], ZR[ok]); k = S(d, np.clip(5 + 1.1 * abs(H - v), 8, 15), 4.0); H = H * (1 - k) + (v - .02) * k
gorge = np.clip(1 - np.hypot(np.minimum(0, 0), np.min([np.hypot(X - x, Y - y) for x, y in ((-222, 220), (-205, 198), (-185, 176), (-168, 160))], 0)) / 46, 0, 1); gorge = S(gorge, .05, .5)
# ---------- Beach, sea bed, river bed ----------
cape = S(np.hypot(X - 330, Y + 360), 105, 62); quay = S(np.hypot(np.maximum(abs(X - 148) - 56, 0), np.maximum(abs(Y + 285) - 10, 0)), 16, 3); bw = 15 - 9 * cape
beach = np.where(land > 0, S(land, -2, bw) ** .8, 0); H = np.where(land > bw, H, -.35 + (H + .35) * beach * (1 - quay) + quay * (np.minimum(H, 3.) + .35)); H = np.where(land <= 0, np.minimum(H, -.35 + land * .19 - .0014 * land ** 2 - (1 - S(land, -9, 0)) * 6 * quay), H); H = np.maximum(H, -14)
low = S(H, 22, 7); d_ = -river; wb = 4.5 + 5 * low * (1 - gorge); bank = S(d_, 0, wb) ** .9; shore = -.35 + (H + .35) * bank; V_ = .3 + 1.15 * d_ * (1 - gorge) + gorge * (.9 * S(d_, 0, 1.5) + 1.9 * np.maximum(d_ - 3.4, 0) + 3 * S(d_, 5, 11) * (cloud(40, 2, 9) - .3))
bed_l = -.35 - 1.5 * S(lac, 0, 4) - 8.6 * S(lac, 3, 36); bed_r = -.35 - 1.6 * S(riv, 0, 2) - 3.0 * S(riv, 1.5, 6.2); bed = np.minimum(np.where(lac > 0, bed_l, 9), np.where(riv > 0, bed_r, 9))
H = np.where(river > 0, np.minimum(H, bed), np.where((d_ < 22) & (land > -4), np.minimum(np.where(d_ < wb, shore, H), V_), H)); H = H + (cloud(60, 3, 12) - .5) * .22 * S(land, 4, 14) * S(d_, 1, 4)
mid_ = np.linalg.norm(B - A) / 2; H = np.where((abs(along_ - mid_) < 15) & (side > -15.5) & (side < 2), np.minimum(H, np.where(side > -9.5, 12.4, 1.6 + np.maximum(abs(along_ - mid_ - 0) - 8, 0) * 1.5)), H); H = np.where((bassin > -8) & (side > -1), np.minimum(H, np.maximum(floor_, H * 0 + 13.2) + 40 * (1 - S(bassin, -3, 15))), H)
# Where a road crosses water or the basin: the bridge.
Z = [np.r_[z] for z in Z]; dr = np.full((N, N), 1e9); dv = np.zeros((N, N)); LL = list(zip(ROAD, Z)) + [(RL, ZR)]
for i, (r, z) in enumerate(LL):
    if i == NR: droad = dr.copy()
    d, v = spread(r, z); m = d < dr; dr[m] = d[m]; dv[m] = v[m]
over = (dv - H) > .9; near = S(dr, 6.5, 3.6); H = np.where((dr < 6.5) & ~over, H * (1 - near) + (dv - .06) * near, H); bridge = [[bool(v) for v in (z - map_coordinates(H, ij(r), order=1)) > .7] for r, z in LL]
both, dr = dr, droad
# ---------- Tunnels: the mouth stands in a trench, the mountain is above ----------
allpads = [(cx, cy, sx + 1, sy + 1) for cx, cy, sx, sy in pads]; lumps = cloud(48, 4, 77)
for tx, ty, ta in P["tunnel"]:
    c, s = math.cos(math.radians(ta)), math.sin(math.radians(ta)); u, v_ = (X - tx) * c + (Y - ty) * s, -(X - tx) * s + (Y - ty) * c; v = abs(v_); z0 = float(ZR[np.hypot(*(RL - (tx, ty)).T).argmin()])
    top = z0 + 7.1 + 1.6 * S(u, 6, 20) + .75 * np.maximum(u - 16, 0) + (lumps - .5) * 5 * S(u, 8, 20); m = S(v, 30, 8) * S(u, .4, 1.6) * S(u, 70, 44); h = np.where(m > 0, np.maximum(H, H * (1 - m) + top * m), H)
    h = np.where((v < 6.5) & (u > 1.2) & (u < 44), np.maximum(h, z0 + 7.0), h); sidew = S(v, 26, 8) * S(u, -9, 4) * S(u, 34, 20) * (v > 5.5) * (z0 + 5.8 - H).clip(0); h = np.where(u < 6, np.maximum(h, H + sidew), h)
    H = np.where((v < 5) & (u < .6) & (u > -60), np.minimum(H, z0 + .6 * np.maximum(v - 4, 0)), h); H = np.where((v < 3.2) & (u < 18.4) & (u > -2), z0 - .06, H); print("tunnel", tx, ty, "pied", round(z0, 1), "au-dessus", round(float(H[(v < 5) & (u > 10) & (u < 40)].min()), 1))
G = terraces(H, True); keep = S(np.minimum(dr, both), 3.4, 5) * (river < 0) * (land > 1); H = H * (1 - keep) + G * keep
F = flat(H, plats); H = H * (1 - keep) + F * keep if plats else H
dp = np.full((N, N), 1e9)
for p in PATH: dp = np.minimum(dp, edt(~mask(line(p, .6)))[U // 2::U, U // 2::U][:N, :N] / U)
gy, gx = np.gradient(H); slope = np.hypot(gx, gy)
# ---------- What the ground is made of ----------
pad = np.zeros((N, N)); n = cloud(50, 4, 41); n2 = cloud(26, 4, 42); n3 = cloud(9, 4, 43); n4 = cloud(120, 2, 44)
for cx, cy, sx, sy in allpads: pad = np.maximum(pad, S(np.hypot(np.maximum(abs(X - cx) - sx, 0), np.maximum(abs(Y - cy) - sy, 0)) + (n - .5) * 4, 3.5, 0))
yard = np.zeros((N, N))
for cx, cy, sx, sy, a, _ in turned: c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); u, v = abs((X - cx) * c + (Y - cy) * s), abs(-(X - cx) * s + (Y - cy) * c); yard = np.maximum(yard, S(np.hypot(np.maximum(u - sx, 0), np.maximum(v - sy, 0)) + (n2 - .5) * 9 + (n - .5) * 3, 3.6, -.4))
flatd = np.zeros((N, N))
for x, y, sx, sy, a, z, w in plats: c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); u, v = abs((X - x) * c + (Y - y) * s), abs(-(X - x) * s + (Y - y) * c); flatd = np.maximum(flatd, S(np.hypot(np.maximum(u - sx, 0), np.maximum(v - sy, 0)) + (n - .5) * 5, 2.5, -1.5))
or_ = np.zeros((N, N)); 
for x, y, r, k, *_ in P.get("bois", []):
    if k in "om": or_ = np.maximum(or_, S(np.hypot(X - x, Y - y) + (n2 - .5) * r * .7, r * 1.15, r * .55) * (1 if k == "o" else .6))
field_ = np.zeros((N, N))
for x, y, sx, sy, a in P.get("champs", []): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; d = np.maximum(abs(u) - sx, abs(v) - sy); field_ = np.maximum(field_, S(d + (n - .5) * 1.5, .6, -.6) * (.62 + .38 * np.sin(v * 2.2)))
line_ = 63 - 20 * S(Y, 140, 330) + 4 * S(X, 60, 330); snow = S((H - line_) / 9 + (n3 - .5) * 2.6 + (n - .5) * .8, -.2, .75) * S(slope, 1.55, .95); snow = np.maximum(snow, S(np.hypot((X + 18) / 1.25, Y - 345) + (n3 - .5) * 34, 74, 46) * S(H, 40, 47) * S(slope, 1.6, 1.)); snow *= S(H, 30, 40)
snow_g = snow * (1 - .72 * S(np.minimum(dr, dp + 1.8) + (n - .5) * 2, 4.4, 3.0))
quarry = S(qr, cr + cd * 5.6, cr + cd * 4); scree = S(slope + (n - .5) * .35, .55, .75) * S(H, 30, 48) * S(n3, .35, .55)
rock = np.maximum.reduce([S(slope + (n - .5) * .3 + (n4 - .5) * .12, .66, .92) * S(land, -1, 6), quarry * S(n2 + slope, .35, .6) * .95, basin * S(slope, .35, .6), S(n4 + (n - .5), .74, .9) * S(H, 58, 75)])
dirt = np.maximum.reduce([S(dp + (n - .5) * 1.6, 1.9, .7), yard * .8, flatd * .72, S(dr + (n - .5) * 2, 5.6, 3.6) * .85, S(cloud(14, 4, 45), .60, .72) * .5, or_ * S(n2 + (n - .5) * .8, .28, .62) * .62, field_, basin * S(n + (n2 - .5), .15, .5), quarry * .8, scree])
sand = np.maximum.reduce([S(land + (n - .5) * 5, 13, 7) * (1 - cape * .8) * (1 - quay), S(-d_ + (n - .5) * 2, -7 * low - .5, -2.5 * low) * (1 - gorge) * low, basin * .55 * S(n2, .55, .7) * S(slope, .4, .2)])
g_ = np.maximum(sand * (1 - snow), S(snow_g, .3, .65))
splat = (np.clip(np.dstack([dirt * (1 - snow_g), g_, rock * (1 - snow_g * .85)]), 0, 1) * 255).astype(np.uint8)
Image.fromarray(splat).resize((2 * N, 2 * N), Image.BICUBIC).save(OUT + "/sol_2.webp", quality=92)
np.save(OUT + ("/hauteur0.npy" if "nu" in sys.argv else "/hauteur.npy"), H.astype(np.float32)); np.savez(OUT + "/sol_plus.npz", neige=snow_g.astype(np.float32), feuilles=np.clip(or_ * S(n2 + n - .5, .2, .6), 0, 1).astype(np.float32))
np.savez(OUT + "/champs.npz", H=H, land=land, river=river, road=np.minimum(dr, both), roadz=dv, path=dp, pad=np.maximum(pad, flatd), slope=slope, neige=snow, or_=or_, basin=basin, side=side, along=along_, rough=rough, quarry=quarry, champ=field_)
np.savez(OUT + "/kinds.npz", dirt=dirt, sand=sand, rock=rock, snow=snow_g, or_=or_)
def r3(L, Z): return [[[round(float(a), 3), round(float(b), 3), round(float(c), 3)] for (a, b), c in zip(r, z)] for r, z in zip(L, Z)]
json.dump(dict(half=HALF, roads=r3(ROAD, Z), bridge=bridge[:NR], rail=r3([RL], [ZR])[0], railpont=bridge[NR], paths=r3(PATH, ZP), pads=pads), open(OUT + "/terrain.json", "w"))
pente = [float(np.abs(np.diff(z) / np.maximum(np.hypot(*np.diff(r, axis=0).T), .1)).max()) for r, z in zip(ROAD, Z)]
print("H", H.min().round(1), H.max().round(1), "ponts", {P["nom_route"][i]: sum(b) * 2 for i, b in enumerate(bridge[:NR]) if any(b)}, "\npente des routes", {k: round(v * 100, 1) for k, v in zip(P["nom_route"], pente)}, "\nvoie", ZR.min().round(1), ZR.max().round(1), "pente", round(float(np.abs(np.diff(ZR) / 2).max()) * 100, 1), "neige", round(float((snow > .5).mean()) * 100), "%")
for nom, x, y, r in P["lieux"]: m = np.hypot(X - x, Y - y) < 12; print(f"  {nom:24s} {H[m].min():6.1f} {H[m].max():6.1f}", end="")
print()
# ---------- The relief, seen from the sky ----------
from apercu_2 import relief
relief(OUT, H, dict(dirt=dirt, sand=sand, rock=rock, snow=snow_g, or_=or_), dr, dp, P, r3(ROAD, Z), r3([RL], [ZR])[0]).save(OUT + "/relief.jpg", quality=88)
