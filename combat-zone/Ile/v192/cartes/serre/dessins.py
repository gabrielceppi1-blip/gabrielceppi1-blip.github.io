"""Our own drawings for the great greenhouse: tropical leaves (palm, banana, split leaf, water lily, duckweed, dead palm, creeper) and dirty, cracked, broken panes. Nothing from anywhere."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
IM = '/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images'
R = random.Random(5); N = 2048; Q = N // 4
A = Image.new('RGBA', (N, N), (0, 0, 0, 0)); H = Image.new('L', (N, N), 0); d = ImageDraw.Draw(A); h = ImageDraw.Draw(H)
def coul(c, k): return tuple(max(0, min(255, int(v * k))) for v in c) + (255,)
def foliole(x, y, a, L, l, c, z, n=9, courbe=.0):
    """One narrow leaflet from x y, along the angle a."""
    g, dr, m = [], [], []
    for i in range(n + 1):
        t = i / n; b = a + courbe * t; w = l * (math.sin(math.pi * min(1, t * .92 + .08)) ** .7) * (1 - t * .35) if i < n else 0; px, py = x + math.cos(b) * L * t, y + math.sin(b) * L * t; m.append((px, py)); g.append((px - math.sin(b) * w, py + math.cos(b) * w)); dr.append((px + math.sin(b) * w, py - math.cos(b) * w))
    d.polygon(g + dr[::-1], fill=coul(c, .82)); d.polygon(g + m[::-1], fill=coul(c, 1.12)); d.line(m, fill=coul(c, 1.5), width=2); h.polygon(g + dr[::-1], fill=z); h.polygon(g + m[::-1], fill=min(255, z + 28))
def palme(y0, c, morte=False):
    y = y0 + Q / 2; rb = [(i / 60 * N * .97 + 12, y + math.sin(i / 60 * 2.2) * Q * .03) for i in range(61)]
    for s in (-1, 1):
        for i in range(2, 60):
            t = i / 60; x, yy = rb[i]; L = Q * .60 * (math.sin(math.pi * min(1, t * .86 + .12)) ** .6) * R.uniform(.86, 1.04); a = s * (1.02 - .55 * t + R.uniform(-.06, .06))
            if morte and R.random() < .32: continue
            foliole(x, yy, a, L, Q * .021 * (1.25 if not morte else .7), (lambda k: tuple(v * k * R.uniform(.95, 1.05) for v in c))(R.uniform(.72, 1.18)), int(90 + 90 * R.random()), courbe=s * -.25 if not morte else s * R.uniform(-.1, .7))
    d.line(rb, fill=coul((108, 110, 62) if not morte else (120, 92, 54), 1), width=9); d.line([(x, yy - 3) for x, yy in rb], fill=coul((138, 138, 84) if not morte else (160, 128, 84), 1), width=3); h.line(rb, fill=235, width=13)
palme(0, (52, 76, 38)); 
# banana leaf, torn between its ribs
y = Q * 1.5; pts = []; n = 120
def larg(t): return Q * .44 * (max(0, math.sin(math.pi * min(1, t ** .8 * .97 + .03))) ** .55)
for s in (-1, 1):
    k = 0; t = .05
    while t < .985:
        e = min(.985, t + R.uniform(.012, .06)); pas = [t + (e - t) * i / 5 for i in range(6)]; ouvre = R.uniform(.0, .012); f = R.uniform(.86, 1.02); c = (62, 84, 40); m = R.uniform(.84, 1.14)
        bord = [(N * (q + .055 * f) + (0 if i not in (0, 5) else (ouvre * N if i == 0 else -ouvre * N)), y + s * larg(min(1, q + .02)) * f) for i, q in enumerate(pas)]; pied = [(N * q, y) for q in pas]
        d.polygon(pied + bord[::-1], fill=coul(c, m * (1.10 if s < 0 else .84))); h.polygon(pied + bord[::-1], fill=int(120 + 60 * m * R.random()))
        for i in range(12): q = i / 11; a_, b_ = pied[0][0] + (pied[-1][0] - pied[0][0]) * q, bord[0][0] + (bord[-1][0] - bord[0][0]) * q; b2 = bord[0][1] + (bord[-1][1] - bord[0][1]) * q; d.line([(a_, y), (b_, b2)], fill=coul(c, m * (1.28 if i % 3 == 0 else .95) * (1.08 if s < 0 else .84)), width=2)
        if R.random() < .45: q0, q1 = bord[1], bord[4]; d.line([q0, q1], fill=coul((118, 98, 56), m), width=R.randrange(5, 15))
        t = e
d.line([(0, y), (N * .985, y)], fill=(112, 122, 70, 255), width=10); d.line([(0, y - 3), (N * .985, y - 3)], fill=(146, 152, 96, 255), width=3); h.line([(0, y), (N * .985, y)], fill=245, width=15)
def cell(i, j): return i * Q, j * Q
# split leaf
x0, y0 = cell(0, 2); cx = x0 + Q / 2; P = []
for s in (1, -1):
    b = []
    for i in range(41):
        t = i / 40; w = Q * .43 * (math.sin(math.pi * min(1, t * .93 + .07)) ** .55) * (1 - .25 * t); q = (t * 6) % 1
        if .10 < t < .93 and q > .66: w *= .42
        b.append((cx + s * w, y0 + Q * (.09 + .86 * t) - Q * .10 * (w / (Q * .43)) * (1 if t < .3 else .4)))
    P.append(b)
c = (46, 70, 36); d.polygon(P[0] + P[1][::-1], fill=coul(c, .88)); d.polygon(P[0] + [(cx, y0 + Q * .95), (cx, y0 + Q * .08)], fill=coul(c, 1.18)); h.polygon(P[0] + P[1][::-1], fill=150); h.polygon(P[0] + [(cx, y0 + Q * .95), (cx, y0 + Q * .08)], fill=178)
for s in (1, -1):
    for i in range(1, 7): t = i / 6.6; d.line([(cx, y0 + Q * (.05 + .80 * t)), (cx + s * Q * .36 * (1 - .3 * t), y0 + Q * (.10 + .84 * t))], fill=coul((92, 112, 64), 1), width=3)
d.line([(cx, y0 + Q * .02), (cx, y0 + Q * .94)], fill=(104, 122, 72, 255), width=6); h.line([(cx, y0), (cx, y0 + Q * .94)], fill=240, width=7)
# water lily pads
x0, y0 = cell(1, 2)
def nenuphar(cx, cy, r, a, c):
    p = [(cx, cy)] + [(cx + math.cos(a + .16 + (2 * math.pi - .32) * i / 40) * r * R.uniform(.97, 1.01), cy + math.sin(a + .16 + (2 * math.pi - .32) * i / 40) * r * R.uniform(.97, 1.01)) for i in range(41)]
    d.polygon(p, fill=coul(c, 1)); h.polygon(p, fill=150); d.line(p[1:], fill=coul((120, 92, 52), 1), width=4)
    for i in range(13): b = a + .3 + (2 * math.pi - .6) * i / 12; d.line([(cx, cy), (cx + math.cos(b) * r * .93, cy + math.sin(b) * r * .93)], fill=coul(c, 1.35), width=3); h.line([(cx, cy), (cx + math.cos(b) * r * .93, cy + math.sin(b) * r * .93)], fill=205, width=5)
for cx, cy, r in ((.30, .30, .25), (.74, .24, .19), (.68, .69, .27), (.22, .76, .17)): nenuphar(x0 + cx * Q, y0 + cy * Q, r * Q, R.uniform(0, 6), tuple(v * R.uniform(.85, 1.2) for v in R.choice([(66, 86, 44), (80, 92, 46), (92, 80, 46)])))
# duckweed
x0, y0 = cell(2, 2)
for _ in range(2600):
    a = R.uniform(0, 6.28); r = Q * .47 * R.random() ** .6 * (.8 + .2 * math.sin(a * 3 + 1)); x, y = x0 + Q / 2 + math.cos(a) * r, y0 + Q / 2 + math.sin(a) * r; t = R.uniform(3, 7.5); c = R.choice([(92, 110, 46), (104, 120, 54), (78, 98, 42), (116, 116, 60)]); d.ellipse([x - t, y - t * .8, x + t, y + t * .8], fill=coul(c, R.uniform(.75, 1.15))); h.ellipse([x - t, y - t, x + t, y + t], fill=170)
# creeper that hangs
x0, y0 = cell(3, 2)
for k in range(6):
    x = x0 + Q * (.13 + .15 * k); y = y0; L = Q * R.uniform(.72, .97); a = 0; v = [(x, y)]
    while y < y0 + L: a += R.uniform(-.22, .22); a *= .8; x += math.sin(a) * 14; y += 14; v.append((x, y))
    d.line(v, fill=(88, 80, 48, 255), width=4); h.line(v, fill=120, width=4)
    for (x, y) in v[1:]:
        if R.random() < .72:
            s = R.choice((-1, 1)); b = math.pi / 2 - s * R.uniform(.3, 1.2); t = R.uniform(22, 40) * (1.15 - .5 * (y - y0) / L); foliole(x, y, b, t, t * .30, tuple(q * R.uniform(.8, 1.25) for q in (58, 80, 40)), int(110 + 100 * R.random()), 6)
palme(Q * 3, (128, 96, 54), True)
im = A.resize((1024, 1024), Image.LANCZOS); a = np.asarray(im).astype(np.float32); c = a[..., :3].copy(); al = a[..., 3]
fl = im
for r in (2, 6, 18):
    g = np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32); pm = np.asarray(Image.fromarray(np.clip(a[..., :3] * al[..., None] / 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32); w = g[..., 3:] / 255; k = (al < 30) & (w[..., 0] > .02) & (c.sum(2) < 6 if r > 2 else True); c[k] = np.clip(pm[k] / np.maximum(w[k], .02), 0, 255)
c[(c.sum(2) < 6)] = (56, 78, 36)
rng = np.random.default_rng(3); gr = np.asarray(Image.fromarray((rng.random((256, 256)) * 255).astype(np.uint8)).resize((1024, 1024), Image.BICUBIC)).astype(np.float32) / 255; c = np.clip(c * (.78 + .44 * gr[..., None]), 0, 255)
Image.fromarray(np.concatenate([c, al[..., None]], 2).astype(np.uint8), 'RGBA').save(IM + '/esct_serre_feuilles_d.webp', 'WEBP', quality=84, alpha_quality=85, method=5, exact=True)
hh = np.asarray(H.resize((1024, 1024), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255; gx, gy = np.gradient(hh, axis=1) * 7, -np.gradient(hh, axis=0) * 7; nn = np.stack([-gx, -gy, np.ones_like(hh)], 2); nn /= np.linalg.norm(nn, axis=2, keepdims=True); Image.fromarray(((nn * .5 + .5) * 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS).save(IM + '/esct_serre_feuilles_n.webp', 'WEBP', quality=84, method=5)

# ---------- 4 x 4 panes: 8 dirty, 3 cracked, 5 broken ----------
K = 256; G = np.zeros((K * 4, K * 4, 4), np.float32)
def bruit(o, e, s):
    r = np.random.default_rng(s); t = np.zeros((K, K), np.float32); a = 1; z = 0
    for i in range(o): m = max(2, int(e * 2 ** i)); q = np.asarray(Image.fromarray((r.random((m + 1, m + 1)) * 255).astype(np.uint8)).resize((K, K), Image.BICUBIC)).astype(np.float32) / 255; t += a * q; z += a; a *= .55
    return t / z
yy, xx = np.mgrid[0:K, 0:K] / K
for n in range(16):
    i, j = n % 4, n // 4; b = bruit(5, 4, n); f = bruit(4, 10, n + 40); cl = np.asarray(Image.fromarray((np.random.default_rng(n + 90).random((3, 90)) * 255).astype(np.uint8)).resize((K, K), Image.BICUBIC)).astype(np.float32) / 255
    bord = np.minimum.reduce([xx, 1 - xx, (1 - yy) * .8, yy * 1.3]); al = .20 + .30 * b + .22 * np.clip(cl - .45, 0, 1) * (1 - yy * .4) + .30 * np.clip(.16 - bord, 0, 1) / .16; c = np.stack([196 + 26 * f, 206 + 22 * f, 194 + 20 * f], 2)
    m = np.clip((b * .8 + f * .5 + np.clip(.13 - bord, 0, 1) * 2.4 + (yy - .5) * .30 - (.98 if n not in (2, 5, 7) else .80)) * 6, 0, 1); c = c * (1 - m[..., None]) + np.stack([50 + 42 * f, 60 + 44 * f, 34 + 24 * f], 2) * m[..., None]; al = np.clip(al + m * .5, 0, .96)
    r = random.Random(n + 7); im = Image.new('L', (K * 2, K * 2), 0); dr = ImageDraw.Draw(im); tr = Image.new('L', (K * 2, K * 2), 0); dt = ImageDraw.Draw(tr)
    if n >= 8:
        cx, cy = r.uniform(.25, .75) * K * 2, r.uniform(.25, .75) * K * 2; ang = sorted(r.uniform(0, 6.28) for _ in range(9))
        for a_ in ang:
            x, y = cx, cy; pt = [(x, y)]
            while 0 <= x <= K * 2 and 0 <= y <= K * 2: a_ += r.uniform(-.25, .25); x += math.cos(a_) * 34; y += math.sin(a_) * 34; pt.append((x, y))
            dr.line(pt, fill=255, width=3)
        if n >= 11:
            q = [.62, .9, 1.25, .75, 1.6][n - 11]; dt.polygon([(cx + math.cos(k / 13 * 6.28) * K * q * r.uniform(.45, 1.15), cy + math.sin(k / 13 * 6.28) * K * q * r.uniform(.45, 1.15)) for k in range(13)], fill=255)
    e = np.asarray(im.resize((K, K), Image.LANCZOS)).astype(np.float32)[..., None] / 255; c = c * (1 - e * .8) + 245 * e * .8; al = np.clip(al + e[..., 0] * .5, 0, 1); t = np.asarray(tr.resize((K, K), Image.LANCZOS)).astype(np.float32) / 255; al = al * (1 - t); G[j * K:(j + 1) * K, i * K:(i + 1) * K] = np.concatenate([c, al[..., None] * 255], 2)
Image.fromarray(np.clip(G, 0, 255).astype(np.uint8), 'RGBA').save(IM + '/esct_serre_vitres_d.webp', 'WEBP', quality=80, alpha_quality=88, method=5, exact=True)
B = Image.new('RGB', (2048, 1024), (120, 120, 126)); q = Image.open(IM + '/esct_serre_feuilles_d.webp'); B.paste(q, (0, 0), q); q = Image.open(IM + '/esct_serre_vitres_d.webp'); B2 = Image.new('RGB', (1024, 1024), (60, 90, 120)); B2.paste(q, (0, 0), q); B.paste(B2, (1024, 0)); B.save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/serre/dessins.jpg', quality=85)
