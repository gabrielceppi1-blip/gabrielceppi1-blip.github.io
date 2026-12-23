"""The mountains beyond the edge of the second map, and the open sea in the south. python horizon.py <folder of terrain_2.py> <out folder> -> horizon_2.bin (read by horizon.js)"""
import json, math, os, random, struct, sys
import numpy as np
D, OUT = sys.argv[1:3]; H = np.load(D + "/hauteur_fin.npy").astype(float); HA = 448
SOLEIL = np.array((.66, -.56, .50)); SOLEIL = SOLEIL / np.linalg.norm(SOLEIL)      # east, north, up: the same as AIR2 in iles.js
S = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
PX = 4.; W = 3200.; M = int(W / PX) + 1; ax = np.linspace(-W / 2, W / 2, M); GX, GY = np.meshgrid(ax, ax[::-1])      # a picture of the heights, north up, 4 m a point
rnd = np.random.default_rng(29); T_ = rnd.random((256, 256))
def bruit(x, y, k):
    """Smooth noise and its slope."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); f, g = x - i, y - j; u, v = f * f * f * (f * (f * 6 - 15) + 10), g * g * g * (g * (g * 6 - 15) + 10); du, dv = 30 * f * f * (f * (f - 2) + 1), 30 * g * g * (g * (g - 2) + 1); q = lambda a, b: T_[(i + a + k * 37) & 255, (j + b + k * 91) & 255]
    a, b, c, d = q(0, 0), q(1, 0), q(0, 1), q(1, 1); k1, k2, k4 = b - a, c - a, a - b - c + d; return a + k1 * u + k2 * v + k4 * u * v, du * (k1 + k4 * v), dv * (k2 + k4 * u)
def perlin(x, y, k):
    """Noise without a grid one can see, from -.7 to .7."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); f, g = x - i, y - j; u, v = f * f * f * (f * (f * 6 - 15) + 10), g * g * g * (g * (g * 6 - 15) + 10)
    def p(a, b): t = T_[(i + a + k * 37) & 255, (j + b + k * 91) & 255] * 6.2832; return np.cos(t) * (f - a) + np.sin(t) * (g - b)
    return (p(0, 0) * (1 - u) + p(1, 0) * u) * (1 - v) + (p(0, 1) * (1 - u) + p(1, 1) * u) * v
def monts(x, y, n=7):
    """Ridges and ravines: each finer noise fades where the slope is already steep, as if water had worked."""
    h = np.zeros_like(x); dx = np.zeros_like(x); dy = np.zeros_like(x); b = 1.
    for k in range(n): v, p, q = bruit(x, y, k); dx += p; dy += q; h += b * v / (1 + dx * dx + dy * dy); b *= .5; x, y = 1.6 * x - 1.2 * y + 3.7, 1.2 * x + 1.6 * y + 9.1
    return h
def bord(x, y): c, r = np.clip(x + HA, 0, 895.99), np.clip(HA - y, 0, 895.99); i, j = r.astype(int), c.astype(int); a, b = r - i, c - j; return (H[i, j] * (1 - b) + H[i, j + 1] * b) * (1 - a) + (H[i + 1, j] * (1 - b) + H[i + 1, j + 1] * b) * a
q = np.maximum(abs(GX), abs(GY)); s = np.maximum(0, q - 448.); k = 447 / np.maximum(q, 447); B = bord(GX * k, GY * k)
wx, wy = GX + 90 * perlin(GX / 300, GY / 300, 80), GY + 90 * perlin(GX / 300, GY / 300, 81); ar = lambda f, k: np.clip(1 - 2.6 * abs(perlin(wx / f, wy / f, k)), 0, 1); R = .52 * monts(wx / 330 + 5.3, wy / 330 + 2.1) + .40 * ar(560, 70) ** 1.1 * (.62 + .38 * ar(150, 71)) + .17 * ar(230, 72) ** 1.1 + .05 * ar(70, 73); R = (R - np.percentile(R, 4)) / (np.percentile(R, 99.6) - np.percentile(R, 4)); L = bruit(GX / 260, GY / 260, 60)[0] - .5; F = bruit(GX / 34, GY / 34, 61)[0] - .5
fj = np.maximum(np.maximum(-150 - .32 * s - GX, GX - 330 - .30 * s), GY + 470.)      # the arm of the sea opens towards the south
pied = 46 + 46 * L; m = pied + (135 + 165 * S(s, 60, 640)) * np.clip(R, 0, 1.1) ** 1.12 * S(s, 0, 280); terre = S(fj, 0, 200 + .3 * s); m = m * terre - 9 * (1 - S(fj, -40, 40)); z = B * (1 - S(s, 2, 130)) + m * S(s, 2, 130) + F * 9 * S(s, 8, 60) * S(m, 6, 40); sea = S(fj, 40 + .1 * s, -30); z = np.where((z < 3.) & (sea > .12), -9., z); z = np.where(q < 447, B, z)
# ---------- The light: what the sun sees, and how much sky ----------
def at(G, x, y): c, r = np.clip((x + W / 2) / PX, 0, M - 1.01), np.clip((W / 2 - y) / PX, 0, M - 1.01); i, j = r.astype(int), c.astype(int); a, b = r - i, c - j; return (G[i, j] * (1 - b) + G[i, j + 1] * b) * (1 - a) + (G[i + 1, j] * (1 - b) + G[i + 1, j + 1] * b) * a
gy, gx = np.gradient(z, PX); gy = -gy
def soleil(x, y, h):
    o = np.full(x.shape, 9.); t = 7.
    while t < 1100: o = np.minimum(o, (h + 1 + SOLEIL[2] * t - at(z, x + SOLEIL[0] * t, y + SOLEIL[1] * t)) / t); t *= 1.16
    return S(o, -.035, .05)
def ciel(x, y, h):
    a = 0
    for g in range(8):
        c, e = math.cos(g * math.pi / 4), math.sin(g * math.pi / 4); m_ = np.zeros(x.shape)
        for t in (9, 22, 50, 110, 230): m_ = np.maximum(m_, (at(z, x + c * t, y + e * t) - h) / t)
        a = a + 1 / np.sqrt(1 + m_ * m_)
    return a / 8
# ---------- The mesh: rings from the edge of the map (a square) to a circle far away ----------
K = 200; RING = [445., 448.5]; pas = 4.4
while RING[-1] < 1480: RING.append(RING[-1] + pas); pas = min(pas * 1.075, 44)
u = np.linspace(-1, 1, K, endpoint=False); C = np.concatenate([np.c_[u, -np.ones(K)], np.c_[np.ones(K), u], np.c_[-u, np.ones(K)], np.c_[-np.ones(K), -u]]); L_ = np.hypot(*C.T); out = []      # anticlockwise from the south-west corner
for k_, r in enumerate(RING): t = S(r, 448, 1000) * .6; P = C * r; P = P * (1 - t) + P / L_[:, None] * 1.08 * t; x, y = P.T; h = at(z, x, y); h = bord(np.clip(x, -447, 447), np.clip(y, -447, 447)) - (2.2 if k_ == 0 else .35) if k_ < 2 else h; out.append((x, y, h))
X, Y, Z = [np.array([o[i] for o in out]) for i in range(3)]; V, O = soleil(X, Y, Z), ciel(X, Y, Z); lo, hi = float(Z.min()), float(Z.max())
A = np.zeros(Z.shape, dtype=[("x", "<i2"), ("y", "<i2"), ("z", "<u2"), ("v", "u1"), ("o", "u1")]); A["x"] = np.round(X * 16).clip(-32767, 32767); A["y"] = np.round(Y * 16).clip(-32767, 32767); A["z"] = np.round((Z - lo) / (hi - lo) * 65535); A["v"] = V * 255; A["o"] = O * 255
open(OUT + "/horizon_2.bin", "wb").write(struct.pack("<HHff", *Z.shape, lo, hi) + A.tobytes()); print("horizon", Z.shape, round(lo), round(hi), 12 + A.nbytes, "octets")
# ---------- The forest goes on outside: nobody sees where the map ends ----------
p_ = OUT + "/placements_2.json"
if os.path.exists(p_):
    PL = json.load(open(p_)); I = PL["inst"]; Q = random.Random(41); n0 = np.load(D + "/champs.npz")["neige"]; busy = {}; add = 0
    for k in ("sapin", "arbre_a", "arbre_b"): I[k] = [q for q in I[k] if max(abs(q[0]), abs(q[1])) < 446]
    for k in ("sapin", "arbre_a", "arbre_b"):
        for q in I[k]: busy.setdefault((int(q[0] // 5), int(q[1] // 5)), []).append(q[:2])
    W_ = [(RING[r + 1] - RING[r]) * RING[r] / 448 * float(np.interp(RING[r], [448, 480, 540, 680], [1, .8, .42, .16])) for r in range(1, len(RING) - 1) if RING[r] < 680]
    for _ in range(26000):
        if add >= 2300: break
        r = Q.choices(range(1, 1 + len(W_)), W_)[0]; i = Q.randrange(4 * K); j = (i + 1) % (4 * K); u, v = Q.random(), Q.random(); T3 = ((r, i), (r + 1, i), (r, j)) if u + v < 1 else ((r + 1, j), (r, j), (r + 1, i)); u, v = (u, v) if u + v < 1 else (1 - u, 1 - v)
        a, b, c = [np.array((X[t], Y[t], Z[t])) for t in T3]; p = a + (b - a) * u + (c - a) * v; m = np.cross(b - a, c - a); m = abs(m[2]) / (np.linalg.norm(m) + 1e-9)
        if m < .74 or p[2] < 5 or p[2] > 112 + 46 * Q.random() or max(abs(p[0]), abs(p[1])) < 447: continue
        g = (int(p[0] // 5), int(p[1] // 5))
        if any((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < 20 for d in range(-1, 2) for e in range(-1, 2) for q in busy.get((g[0] + d, g[1] + e), [])): continue
        far = float(S(max(abs(p[0]), abs(p[1])) - 448, 3, 110)); w = float(n0[int(np.clip(448 - p[1], 0, 896)), int(np.clip(p[0] + 448, 0, 896))]) * (1 - far) + far * float(S(p[2], 108, 160)); k = "sapin" if p[2] > 80 or w > .4 or Q.random() < .80 else Q.choice(("arbre_a", "arbre_b"))
        I[k].append([round(float(p[0]), 2), round(float(p[1]), 2), round(float(p[2]) - .25, 2), round(Q.random() * 360, 1), round(Q.uniform(.95, 1.5), 2), 8 if k == "sapin" and w > .4 else Q.randrange(4)]); busy.setdefault(g, []).append((p[0], p[1])); add += 1
    json.dump(PL, open(p_, "w"), separators=(",", ":")); print("arbres dehors", add)
if len(sys.argv) > 3:
    from PIL import Image
    n = np.dstack([-gx, -gy, np.ones_like(z)]); n /= np.linalg.norm(n, axis=2)[..., None]; g = np.clip((n * SOLEIL).sum(2), 0, 1) * soleil(GX, GY, z) * .8 + .2 * ciel(GX, GY, z); Image.fromarray((np.clip(g, 0, 1) ** .7 * 255).astype(np.uint8)).save(sys.argv[3]); Image.fromarray(np.clip(z / 330 * 255, 0, 255).astype(np.uint8)).save(sys.argv[3].replace(".", "_h."))
