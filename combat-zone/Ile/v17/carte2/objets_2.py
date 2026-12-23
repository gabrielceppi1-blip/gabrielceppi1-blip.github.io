"""What only the second map has: the dam, the viaduct, the quay cranes, the steel hall, tanks, the radar, the cable car, pipes, jetties, and its railway track.
python objets_2.py <folder with terrain.json> <pack without extension>. A model looks towards -y; z up; metres."""
import json, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formes_2 import *
D, OUT = sys.argv[1:3]; J = json.load(open(D + "/terrain.json")); H = np.load(D + "/hauteur.npy")
def ground(x, y): c, r = min(max(x + 448, 0), 895.9), min(max(448 - y, 0), 895.9); i, j = int(r), int(c); a, b = r - i, c - j; return float((H[i, j] * (1 - b) + H[i, j + 1] * b) * (1 - a) + (H[i + 1, j] * (1 - b) + H[i + 1, j + 1] * b) * a)
R = random.Random(4); BE, DA, TG, JA, BL, AC, CA, RO, VT, NO = "Beton", "Dalle", "Tole grise", "Peinture jaune", "Peinture blanche", "Acier sombre", "Caillebotis", "Peinture rouge", "Vitre glass", "Noir"
# ---------- The dam: 92 m of concrete, a road on top, stairs down its face, a gallery through it ----------
A = Asset("digue"); X = 46.; Z0, Z1 = -.56, -33.; yf = lambda z: -4.7 - max(0, -2.6 - z) * .34; YB = 5.0; G0, G1, GZ, GT = -2.75, -.15, -18.0, -15.2      # the gallery: from x, to x, floor, ceiling
def face(x0, x1, z0, z1, m=BE):      # a piece of the front
    zs = [z for z in (z0, max(min(-2.6, z0), z1), z1)]
    for a, b in zip(zs, zs[1:]):
        if a - b > .01: A.poly([(x0, yf(b), b), (x1, yf(b), b), (x1, yf(a), a), (x0, yf(a), a)], m, 17.)
for x0, x1 in ((-X, -30), (-30, -16), (-16, G0), (G1, 6), (20, 32), (32, X)): face(x0, x1, Z0, Z1); A.poly([(x1, YB, Z1), (x0, YB, Z1), (x0, YB, Z0), (x1, YB, Z0)], BE, 17.)
A.poly([(20, YB, Z1), (6, YB, Z1), (6, YB, Z0), (20, YB, Z0)], BE, 17.)
face(G0, G1, Z0, GT); face(G0, G1, GZ, Z1); A.poly([(G1, YB, GT), (G0, YB, GT), (G0, YB, Z0), (G1, YB, Z0)], BE, 17.); A.poly([(G1, YB, Z1), (G0, YB, Z1), (G0, YB, GZ), (G1, YB, GZ)], BE, 17.)
f0, f1 = yf(GZ), yf(GT); A.poly([(G0, f0, GZ), (G1, f0, GZ), (G1, YB, GZ), (G0, YB, GZ)], DA, 3.); A.poly([(G0, YB, GT), (G1, YB, GT), (G1, f1, GT), (G0, f1, GT)], BE, 3.); A.poly([(G0, YB, GZ), (G0, YB, GT), (G0, f1, GT), (G0, f0, GZ)][::-1], BE, 3.); A.poly([(G1, f0, GZ), (G1, f1, GT), (G1, YB, GT), (G1, YB, GZ)][::-1], BE, 3.)
for y in (3.2, -1, -5.4): A.box((-1.6, y - .12, GT - .07), (-1.3, y + .12, GT - .01), "Neon", 1., "b", "near", False)
for x0, x1 in ((G0 - .5, G0), (G1, G1 + .5)): A.box((x0, YB, GZ - .4), (x1, YB + .5, GT + .5), DA, 2.)
A.box((G0 - .5, YB, GT), (G1 + .5, YB + .9, GT + .5), DA, 2.); A.box((G0 - 1.5, YB, GZ - .5), (G1 + 1.5, YB + 3.4, GZ), DA, 3.)      # the door on the empty lake
# The three gates of the spillway, between their piers, and the chute.
for x0, x1 in ((6, 7.2), (11.0, 12.2), (15.6, 16.8), (18.9, 20)):
    A.poly([(x0, yf(Z1) - 1.8, Z1), (x1, yf(Z1) - 1.8, Z1), (x1, -6.4, -3.2), (x0, -6.4, -3.2)], BE, 5.); A.box((x0, -6.4, -3.2), (x1, -4.7, Z0), BE, 4., "swe")
    for x, k in ((x0, -1), (x1, 1)): A.poly([(x, -6.4, -3.2), (x, yf(Z1) - 1.8, Z1), (x, yf(Z1), Z1), (x, yf(-3.2), -3.2)][::k], BE, 5.)
    A.poly([(x0, -6.4, -3.2), (x1, -6.4, -3.2), (x1, -4.7, -3.2), (x0, -4.7, -3.2)], BE, 4.)
for x0, x1 in ((7.2, 11.0), (12.2, 15.6), (16.8, 18.9)):
    A.poly([(x0, yf(-8.4) + .4, -8.4), (x1, yf(-8.4) + .4, -8.4), (x1, -4.0, -3.0), (x0, -4.0, -3.0)], BE, 4.); A.poly([(x0, yf(Z1) + .4, Z1), (x1, yf(Z1) + .4, Z1), (x1, yf(-8.4) + .4, -8.4), (x0, yf(-8.4) + .4, -8.4)], BE, 6.); A.box((x0, -4.35, -7.0), (x1, -4.05, -1.4), "Peinture verte", 2., "snt"); [A.box((x0, -4.55, z), (x1, -4.35, z + .2), "Peinture verte", 2., "stb", "near far", False) for z in (-6.4, -4.4, -2.4)]; A.poly([(x0, YB, -1.4), (x0, -4.0, -1.4), (x1, -4.0, -1.4), (x1, YB, -1.4)][::-1], BE, 4.)
for x in (-X, X): A.poly([(x, yf(Z1), Z1), (x, YB, Z1), (x, YB, Z0), (x, yf(Z0), Z0)][::1 if x > 0 else -1], BE, 6.)
for x in (-38, -30, -22, 26, 34): A.poly([(x - .6, yf(Z1) - 2.4, Z1), (x + .6, yf(Z1) - 2.4, Z1), (x + .6, -5.3, -4), (x - .6, -5.3, -4)], BE, 5.); [A.poly([(x + e * .6, -5.3, -4), (x + e * .6, yf(Z1) - 2.4, Z1), (x + e * .6, yf(Z1), Z1), (x + e * .6, yf(-4), -4)][::e], BE, 5.) for e in (-1, 1)]
# On top: pavements, walls with a gap at the head of the stairs, lamps' feet, the housing of the gates.
A.poly([(-X, -4.7, Z0), (X, -4.7, Z0), (X, YB, Z0), (-X, YB, Z0)], BE, 4.)
for y0, y1 in ((-4.7, -3.74), (3.74, 5.0)): A.box((-X, y0, Z0), (X, y1, .16), DA, 3., "snt")
for x0, x1, y in ((-X, -10.75, -4.75), (-9.15, X, -4.75), (-X, X, 4.75)): A.box((x0, y - .16, .1), (x1, y + .16, 1.06), BE, 3.); A.box((x0, y - .22, 1.06), (x1, y + .22, 1.18), DA, 2., "snwetb", "near far", False)
for x in (9.1, 13.9, 17.85): A.box((x - 1.1, 3.85, .16), (x + 1.1, 4.55, 1.9), TG, 2.); A.box((x - .9, 3.83, .5), (x + .9, 3.85, 1.6), AC, 1., "s", "near", False)
# Stairs along the face, eight flights, a landing at each end.
N_ = 8; h_ = 3.6; xa, xb = -9.1, -3.5
for k in range(N_):
    z0, z1 = -k * h_ + (.16 if not k else 0), -(k + 1) * h_; y1 = yf(z1) - .72; a, b = ((xa, xb) if k % 2 == 0 else (xb, xa)); A.stairs((b, y1, z1), (a, y1, z0), 1.1, rails="r" if k % 2 == 0 else "l"); s = 1 if b > a else -1
    e0, e1 = sorted((b, b + s * (3.4 if k == 4 else 1.6))); y2 = y1 - 1.35 - .55; q = (e0, y2, z1 - .08), (e1, yf(z1) + .06, z1)
    if k < N_ - 1:
        A.box(*q, CA, 1.2); A.rail((e0, y2, z1), (e1, y2, z1)); x = e1 if s > 0 else e0
        A.rail((x, y2, z1), (x, yf(z1) - .1, z1))
        for x in (e0 + .1, e1 - .1): A.bar((x, y2 + .1, z1 - .1), (x, yf(z1 - 1.6), z1 - 1.6), .05, AC, "near far")
A.box((-10.75, -6.45, .02), (-9.05, -4.7, .16), CA, 1.2); A.rail((-10.7, -6.4, .16), (-10.7, -4.8, .16)); A.rail((-10.7, -6.4, .16), (-9.15, -6.4, .16)); [A.bar((x, -6.3, .02), (x, yf(-1.8), -1.8), .05, AC, "near far") for x in (-10.6, -9.2)]
A.box((-17, yf(-29) - 7, -30.2), (-2.5, yf(-29) + 1.5, -28.8), DA, 3.); A.rail((-2.6, yf(-29) - 6.9, -28.8), (-2.6, yf(-29) - .2, -28.8)); A.rail((-12, yf(-29) - 6.9, -28.8), (-2.6, yf(-29) - 6.9, -28.8)); A.stairs((-13.6, yf(-29) - 9.7, -30.7), (-13.6, yf(-29) - 7, -28.8), 1.6, m="Dalle", side="Beton", rails="")
for x in (5.4, 20.6): A.box((x - .5, yf(Z1) - 9, Z1), (x + .5, yf(Z1) + 1, -28.4), BE, 4.)
# ---------- The viaduct: six arches of cut stone ----------
A = Asset("viaduc"); PI, PM = "Pierre eglise", "Pierre de taille"; W = 3.3; PX = [-56.5 + 20 * k for k in range(7)]; r = 8.75; ZS = -10.6
A.box((-66, -W, -29), (PX[0] - 1.25, W, -1.7), PI, 3.4, "snwe"); A.box((PX[-1] + 1.25, -W, -29), (66, W, -1.7), PI, 3.4, "snwe")
for x in PX:
    q = 1.25; A.box((x - q - .35, -W - .35, -29), (x + q + .35, W + .35, -19.4), PI, 3.4, "snwet"); A.box((x - q, -W, -19.4), (x + q, W, ZS), PI, 3.4, "snwe"); A.box((x - q - .22, -W - .22, ZS - .5), (x + q + .22, W + .22, ZS), PM, 2.)
K = 14
for x0, x1 in zip(PX, PX[1:]):
    c = (x0 + x1) / 2; P = [(c - r * math.cos(math.pi * i / K), ZS + r * .985 * math.sin(math.pi * i / K)) for i in range(K + 1)]
    for (u0, w0), (u1, w1) in zip(P, P[1:]):
        A.poly([(u0, W, w0), (u0, -W, w0), (u1, -W, w1), (u1, W, w1)], PI, 3.2, "near far", True)
        for y, e in ((-W, 1), (W, -1)):
            q = [(u0, y, w0), (u1, y, w1), (u1, y, -1.7), (u0, y, -1.7)]; A.poly(q[::e], PI, 3.4, uv=[(p[0] / 3.4 * e, p[2] / 3.4) for p in q[::e]]); a0, a1 = V(u0, 0, w0), V(u1, 0, w1); o = V(c, 0, ZS); f = lambda p, k: V(p[0], y - e * .07, p[2]) + (p - o) / np.linalg.norm(p - o) * k; A.poly([f(a0, 0), f(a1, 0), f(a1, .62), f(a0, .62)][::e], PM, 1.2, "near far", False)
    for x, e in ((x0 + 1.25, 1), (x1 - 1.25, -1)):
        for y, k in ((-W, 1), (W, -1)): u = c - r * e; q = [(min(x, u), y, ZS), (max(x, u), y, ZS), (max(x, u), y, -1.7), (min(x, u), y, -1.7)]; A.poly(q[::k], PI, 3.4)
for x in PX: [A.poly([(x - 1.25, y, ZS), (x + 1.25, y, ZS), (x + 1.25, y, -1.7), (x - 1.25, y, -1.7)][::e], PI, 3.4) for y, e in ((-W, 1), (W, -1))]
A.box((-66, -W - .28, -1.7), (66, W + .28, -1.25), PM, 2.); A.box((-66, -W, -1.25), (66, W, -.04), PI, 3.4)
for y in (-W + .02, W - .02): A.box((-66, y - .22, -.04), (66, y + .22, .92), PI, 3.); A.box((-66, y - .3, .92), (66, y + .3, 1.08), PM, 2.)
for x in PX: [A.box((x - .9, y - .36, -.04), (x + .9, y + .36, 1.3), PM, 2.) for y in (-W - .02, W + .02)]
# ---------- Crane of the quay: it stands over the containers, its arm over the ship ----------
A = Asset("grue_quai"); ZT = 21.
for y in (-6, 6):
    for x in (-6, 6): A.box((x - .55, y - .45, .9), (x + .55, y + .45, ZT), JA, 3.); A.box((x - 1.5, y - .5, .12), (x + 1.5, y + .5, .95), AC, 2.); [A.tube((x + k, y - .3, .36), (x + k, y + .3, .36), .34, NO, 12, layers="near", col=False) for k in (-.9, 0, .9)]
    A.box((-6, y - .4, 11.4), (6, y + .4, 12.5), JA, 3.); A.beam((-6, y, 12.5), (6, y, ZT - .6), .4, .4, JA); A.beam((-6, y, 1.4), (6, y, 1.4), .5, .7, AC, col=True)
for x in (-6, 6): A.box((x - .5, -6, ZT - 1.1), (x + .5, 6, ZT), JA, 3.)
for y in (-2.2, 2.2):
    A.box((-17, y - .35, ZT), (27, y + .35, ZT + 1.5), JA, 3.); [A.bar((x, y, ZT + 1.5), (x + 2.2, y, ZT + 3.1), .08, JA) for x in range(-16, 25, 4)]; [A.bar((x + 2.2, y, ZT + 3.1), (x + 4, y, ZT + 1.5), .08, JA) for x in range(-16, 25, 4)]; A.bar((-14, y, ZT + 3.1), (24, y, ZT + 3.1), .1, JA)
for x in (-17, -9, 8, 18, 26.4): A.box((x, -2.2, ZT + .3), (x + .6, 2.2, ZT + 1.2), JA, 3.)
for y in (-5.4, 5.4): A.beam((-6, y, ZT), (-1, y * .25, ZT + 11), .5, .5, JA); A.beam((6, y, ZT), (-1, y * .25, ZT + 11), .5, .5, JA)
for y in (-1.2, 1.2): A.bar((-1, y, ZT + 11), (25, y * 1.8, ZT + 1.6), .06, AC); A.bar((-1, y, ZT + 11), (-16, y * 1.8, ZT + 1.6), .06, AC); A.bar((-1, y, ZT + 11), (12, y * 1.8, ZT + 1.6), .06, AC)
A.box((-15.5, -2.9, ZT + 1.5), (-8.5, 2.9, ZT + 4.8), TG, 3.); A.box((-15.6, -3, ZT + 4.8), (-8.4, 3, ZT + 5), AC, 3.); A.box((13, -1.9, ZT - .9), (16, 1.9, ZT + .1), RO, 2.); A.box((16.2, -1.2, ZT - 3), (18.4, 1.2, ZT - .4), BL, 2.); A.box((18.4, -1.1, ZT - 2.7), (18.43, 1.1, ZT - .8), VT, 2., "e", "near far", False)
for x in (13.6, 15.4): [A.bar((x, y, ZT - .8), (x, y * 1.6, 12.4), .025, NO, "near far") for y in (-1, 1)]
A.box((11.6, -1.3, 11.9), (17.4, 1.3, 12.3), JA, 2.); A.stairs((-7.1, -4.9, .1), (-7.1, 4.7, 7.4), .9, rails="lr"); A.box((-7.7, 4.7, 7.32), (-6.5, 6.4, 7.4), CA, 1.2); A.rail((-7.7, 4.7, 7.4), (-7.7, 6.4, 7.4)); A.rail((-7.7, 6.4, 7.4), (-6.5, 6.4, 7.4))
# ---------- The steel hall: grey walls, yellow corners, furnaces, coils, a crane under the roof ----------
A = Asset("hall_acier"); X, Y, Z = 20., 12., 11.; zr = lambda y: Z + (Y - abs(y)) * .16
def mur(p, q, m, hole=(), z1=None, t=.25):      # a wall from p to q (x, y) with holes (from, to, top), seen from both sides
    p, q = V(*p), V(*q); L = np.linalg.norm(q - p); u = (q - p) / L; n = np.array((u[1], -u[0])); z1 = z1 or Z; H_ = sorted(hole); xs = [0.] + [v for a, b, *_ in H_ for v in (a, b)] + [L]
    def pan(a, b, z0, z1_, mm):
        if b - a < .01 or z1_ - z0 < .01: return
        for k, e in ((0, 1), (-t, -1)): c = [(*(p + u * s_ + n * k), z) for s_, z in ((a, z0), (b, z0), (b, z1_), (a, z1_))]; A.poly(c[::e], mm if e > 0 else TG, 3.2)
    for i in range(0, len(xs) - 1, 2): pan(xs[i], xs[i + 1], -1.2, 1.2, BE); pan(xs[i], xs[i + 1], 1.2, z1, m)
    for a, b, *h in H_:
        h1 = h[0]; h0 = h[1] if len(h) > 1 else -1.2; pan(a, b, h1, z1, m)
        if len(h) > 1: pan(a, b, -1.2, 1.2, BE); pan(a, b, 1.2, h0, m)
        for s_, e in ((a, 1), (b, -1)): c = [(*(p + u * s_), max(h0, -1.2)), (*(p + u * s_ - n * t), max(h0, -1.2)), (*(p + u * s_ - n * t), h1), (*(p + u * s_), h1)]; A.poly(c[::e], AC, 2.)
        c = [(*(p + u * a), h1), (*(p + u * b), h1), (*(p + u * b - n * t), h1), (*(p + u * a - n * t), h1)]; A.poly(c[::-1], AC, 2.)
win = [(3 + 6.2 * i, 7.4 + 6.2 * i, 9.6, 7.4) for i in range(6)]
mur((-X, -Y), (X, -Y), TG, [(18.9, 21.1, 2.5)] + [w for w in win if not 14 < w[0] < 20]); mur((X, Y), (-X, Y), TG, win); mur((X, -Y), (X, Y), TG, [(7.6, 16.4, 6.6)]); mur((-X, Y), (-X, -Y), TG, [(7.6, 16.4, 6.6)])
for a, b, h1, h0 in win:
    for y, e in ((-Y + .1, 1), (Y - .1, -1)):
        x0, x1 = (-X + a, -X + b) if e > 0 else (X - b, X - a)
        if e > 0 and 14 < a < 20: continue
        A.poly([(x0, y, h0), (x1, y, h0), (x1, y, h1), (x0, y, h1)], "Vitrage glass", 3., "near far", True, None, True); [A.box((x - .04, y - .05, h0), (x + .04, y + .05, h1), AC, 2., "snwe", "near", False) for x in np.linspace(x0, x1, 4)]
for x in (-X, X):
    e = 1 if x > 0 else -1
    for k in (0, .25): q = [(x - e * k, -Y, Z), (x - e * k, Y, Z), (x - e * k, 0, zr(0))]; A.poly(q[::e if not k else -e], TG, 3.2)
for e in (-1, 1): q = [(-X - .6, e * (Y + .6), zr(Y) - .1), (X + .6, e * (Y + .6), zr(Y) - .1), (X + .6, 0, zr(0)), (-X - .6, 0, zr(0))]; A.poly(q[::1 if e < 0 else -1], TG, 3.); A.poly([(a, b, c - .16) for a, b, c in q][::-1 if e < 0 else 1], TG, 3.); A.box((-X - .6, e * (Y + .6) - .06, zr(Y) - .42), (X + .6, e * (Y + .6) + .06, zr(Y)), AC, 2., "snb", "near far", False)
for x in range(-15, 16, 6): A.box((x - 1.6, -1.3, zr(0) - .2), (x + 1.6, 1.3, zr(0) + .5), AC, 2.); A.box((x - 1.5, -1.2, zr(0) + .5), (x + 1.5, 1.2, zr(0) + .52), "Vitrage glass", 3., "t", "near far", False)
for x in (-X, X):      # the yellow corners, and the frame of the great doors
    for y in (-Y, Y): a, b = (x - 1.3, x + .1) if x > 0 else (x - .1, x + 1.3); c, d = (y - 1.3, y + .1) if y > 0 else (y - .1, y + 1.3); A.box((a, c if y < 0 else d - .1, 1.2), (b, c + .1 if y < 0 else d, Z), JA, 3., "snwet", "near far", False); A.box((a if x < 0 else b - .1, c, 1.2), (a + .1 if x < 0 else b, d, Z), JA, 3., "snwet", "near far", False)
    e = 1 if x > 0 else -1
    for y in (-4.4, 4.4): A.box((x - .1, y - .22, -.1), (x + .2 * e, y + .22, 6.9), JA, 2.)
    A.box((x - .1, -4.6, 6.6), (x + .25 * e, 4.6, 7.1), JA, 2.)
A.poly([(-X, -Y, .02), (X, -Y, .02), (X, Y, .02), (-X, Y, .02)], DA, 4.); A.box((-1.5, -Y - 1.4, 2.7), (1.5, -Y, 2.85), JA, 2.)
for e in (-1, 1): A.box((-1.1 if e < 0 else 1.0, -Y - .1, 0), (-1.0 if e < 0 else 1.1, -Y + .05, 2.5), JA, 2., "snwet", "near far", False)
for x in range(-15, 16, 6):
    for y in (-Y + .55, Y - .55): A.box((x - .16, y - .26, 0), (x + .16, y + .26, zr(y) - .2), AC, 2.)
    for e in (-1, 1): A.beam((x, e * (Y - .4), zr(Y) - .5), (x, 0, zr(0) - .55), .22, .5, AC, "near far", False)
for y in (-Y + 1.05, Y - 1.05): A.box((-X + .3, y - .2, 8.0), (X - .3, y + .2, 8.5), JA, 3., "snwetb", "near far", True)
for x in (3.2, 5.0): A.box((x - .25, -Y + 1, 8.5), (x + .25, Y - 1, 9.2), JA, 3.)
A.box((3.4, 1.2, 9.2), (4.8, 3.2, 9.9), AC, 2.); [A.bar((4.1 + k, 2.2, 9.2), (4.1 + k, 2.2, 4.9), .02, NO, "near") for k in (-.12, .12)]; A.box((3.8, 1.9, 4.5), (4.4, 2.5, 4.9), JA, 1., layers="near")
# the walkway on the north side, its stairs, the glass cabin
A.box((-17, Y - 2.6, 4.12), (13, Y - .6, 4.2), CA, 1.4); A.rail((-14.7, Y - 2.6, 4.2), (6.4, Y - 2.6, 4.2)); A.stairs((-17.9 + 1.2, 3.9, .02), (-16.7, 9.4, 4.2), 1.2); A.rail((-17.3, 9.4, 4.2), (-17.3, 11.4, 4.2)); [A.bar((x, Y - 2.5, 0), (x, Y - 2.5, 4.1), .07, AC, "near") for x in (-14, -8, -2, 4, 10)]
A.box((6.4, 6.6, 4.1), (13, 9.4, 4.22), DA, 2.); A.box((6.4, 6.5, 4.2), (13, 6.6, 5.1), TG, 2.); A.box((6.4, 6.5, 6.5), (13, 9.4, 6.62), TG, 2.); A.box((12.9, 6.5, 4.2), (13, 9.4, 6.5), TG, 2.); A.poly([(6.4, 6.55, 5.1), (13, 6.55, 5.1), (13, 6.55, 6.5), (6.4, 6.55, 6.5)], "Vitrage glass", 3., "near far", True, None, True); [A.box((x - .05, 6.48, 4.2), (x + .05, 6.6, 6.5), AC, 1., "snwe", "near", False) for x in (6.45, 8.6, 10.8, 12.95)]; A.box((7.4, 7.0, 4.22), (11.4, 7.6, 5.0), AC, 2., layers="near"); [A.bar((x, 6.7, 0), (x, 6.7, 4.1), .08, AC, "near") for x in (6.6, 12.8)]
# the furnace, the rolls of steel, the benches
A.box((10.5, -8.5, 0), (16.5, -3.4, 4.4), "Metal rouille", 2.6); A.box((11.6, -7.6, 4.4), (15.4, -4.4, 6.2), AC, 2.); A.tube((13.5, -6, 6.2), (13.5, -6, zr(6) + 3.2), .55, "Metal rouille", 12, layers="near far"); A.box((10.44, -7, .8), (10.5, -4.9, 2.3), "Lumiere orange", 1., "w", "near", False); A.box((10.3, -7.3, .6), (10.5, -7, 2.6), AC, 1., layers="near"); A.box((10.3, -4.9, .6), (10.5, -4.6, 2.6), AC, 1., layers="near")
for i, (x, y) in enumerate([(-11.8 + 2.1 * k, -8.6) for k in range(4)] + [(-10.75 + 2.1 * k, -8.6) for k in range(3)] + [(-6.5 + 2.1 * k, 3.0) for k in range(4)]):
    z = 1. if i < 4 or i > 6 else 2.78; A.tube((x, y - .8, z), (x, y + .8, z), 1., AC, 18, layers="near", metres=1.6); A.tube((x, y - .8, z), (x, y + .8, z), 1., AC, 8, layers="far", col=False, metres=1.6); A.tube((x, y - .82, z), (x, y - .8, z), .42, NO, 12, layers="near", col=False); A.tube((x, y + .8, z), (x, y + .82, z), .42, NO, 12, layers="near", col=False)
for x, y in ((-2.5, -9.2), (3.5, -9.2)): A.box((x, y, .02), (x + 3.4, y + 1.3, .95), "Peinture verte", 1.6, layers="near"); A.box((x + .3, y + .2, .95), (x + 1.3, y + 1.0, 1.9), AC, 1.4, layers="near")
for x in (-9.4, -3.4, 2.6): A.box((x - .5, -.2, zr(0) - 1.6), (x + .5, .2, zr(0) - 1.5), "Neon", 1., "snweb", "near", False)
# ---------- A tank with its stairs ----------
A = Asset("citerne"); A.tube((0, 0, -1.4), (0, 0, .3), 6.7, BE, 28); A.tube((0, 0, .3), (0, 0, 8.6), 6., BL, 32, metres=4.); A.tube((0, 0, 8.6), (0, 0, 9.5), 6., BL, 32, .5, metres=4.); [A.tube((0, 0, z), (0, 0, z + .16), 6.07, AC, 32, caps="", col=False, layers="near far") for z in (3., 5.8, 8.5)]; A.tube((0, 0, 7.0), (0, 0, 7.9), 6.03, RO, 32, caps="", col=False)
n = 34; a0 = -100.; da = 205. / n
for i in range(n):
    a, b = math.radians(a0 + i * da), math.radians(a0 + (i + 1) * da); z = .3 + 8.3 * (i + 1) / n; z_ = .3 + 8.3 * i / n; q = [(r * math.cos(t), r * math.sin(t), z) for t, r in ((a, 6.05), (a, 7.05), (b, 7.05), (b, 6.05))]; A.poly(q, CA, 1., "near far", False); [A.poly([(q[1][0], q[1][1], z - .24), (q[2][0], q[2][1], z - .24), q[2], q[1]], AC, 1., "near", False)]
    s = [(r * math.cos(t), r * math.sin(t), h) for t, r, h in ((a, 6.05, z_), (a, 7.05, z_), (b, 7.05, z), (b, 6.05, z))]; A.col += [np.array((s[0], s[1], s[2])), np.array((s[0], s[2], s[3])), np.array((s[0], s[2], s[1])), np.array((s[0], s[3], s[2]))]; A.rail(s[1], s[2], layers="near", step=9)
t = math.radians(a0 + n * da); p = [(r * math.cos(t + k), r * math.sin(t + k), 8.6) for r, k in ((5.2, 0), (7.05, 0), (7.05, .22), (5.2, .22))]; A.poly(p, CA, 1.); A.rail(p[1], p[2])
K = [math.radians(a0 + n * da + 16 + i * 14.4) for i in range(23)]; [A.rail((5.85 * math.cos(u), 5.85 * math.sin(u), 8.62), (5.85 * math.cos(w), 5.85 * math.sin(w), 8.62), step=9) for u, w in zip(K, K[1:])]
A.tube((6.2, -1.6, .9), (9.4, -1.6, .9), .3, "Zinc", 10, layers="near far"); A.tube((8.6, -1.6, .9), (8.6, -1.6, -1), .3, "Zinc", 10, layers="near far"); A.box((6.9, -1.9, .5), (7.4, -1.3, 1.5), RO, 1., layers="near")
# ---------- The radar: a white dome on its concrete block ----------
A = Asset("poste_radar"); B_ = 5.4; ZB = 5.6
def ouvre(y, x0, x1, holes, z1, out):      # a wall along x with doors and windows
    xs = [x0] + [v for a, b, *_ in sorted(holes) for v in (a, b)] + [x1]
    for y_, e in ((y, out), (y - out * -.35 * -1 if False else y + out * .35, -out)):
        def q(a, b, c, d): p = [(a, y_, c), (b, y_, c), (b, y_, d), (a, y_, d)]; A.poly(p if e < 0 else p[::-1], BE, 3.)
        for i in range(0, len(xs) - 1, 2): q(xs[i], xs[i + 1], -1.5, z1)
        for a, b, c, d in holes: q(a, b, d, z1); q(a, b, -1.5, c)
ouvre(-B_, -B_, B_, [(-.7, .7, 0, 2.3), (-4, -2.4, 1.2, 2.3), (2.4, 4, 1.2, 2.3)], ZB, -1); ouvre(B_, -B_, B_, [(-1.6, 1.6, 1.2, 2.3)], ZB, 1)
for a, b, y in ((-.7, .7, -B_), (-4, -2.4, -B_), (2.4, 4, -B_), (-1.6, 1.6, B_)):
    s = 1 if y < 0 else -1; z0 = 0 if a == -.7 else 1.2; [A.poly([(x, y, z0), (x, y + s * -.35 * -1, z0), (x, y + s * .35, 2.3), (x, y, 2.3)][::k], BE, 2., two=True) for x, k in ((a, 1), (b, -1))]; A.poly([(a, y, 2.3), (b, y, 2.3), (b, y + s * .35, 2.3), (a, y + s * .35, 2.3)], BE, 2., two=True); z0 and A.poly([(a, y, z0), (b, y, z0), (b, y + s * .35, z0), (a, y + s * .35, z0)], BE, 2., two=True)
for x, e in ((-B_, -1), (B_, 1)): [A.poly([(x - e * k, -B_, -1.5), (x - e * k, B_, -1.5), (x - e * k, B_, ZB), (x - e * k, -B_, ZB)][::1 if (e > 0) == (k == 0) else -1], BE, 3.) for k in (0, .35)]
A.poly([(-B_, -B_, .02), (B_, -B_, .02), (B_, B_, .02), (-B_, B_, .02)], DA, 3.); A.poly([(-B_, B_, 3.2), (B_, B_, 3.2), (B_, -B_, 3.2), (-B_, -B_, 3.2)], BE, 3.); A.poly([(-B_, -B_, ZB), (B_, -B_, ZB), (B_, B_, ZB), (-B_, B_, ZB)], DA, 3.)
for x in (-2.4, 0, 2.4): A.box((x - .9, 3.4, .02), (x + .9, 4.3, 1.9), TG, 2., layers="near"); A.box((x - .7, 3.38, 1.0), (x + .7, 3.4, 1.6), "Lumiere orange", 1., "s", "near", False)
A.box((-4.6, -2.4, .02), (-3.4, 1.8, .85), AC, 2., layers="near"); [A.box((x - .1, y - .1, 3.1), (x + .1, y + .1, 3.18), "Neon", 1., "b", "near", False) for x, y in ((-2, 0), (2, 0))]
A.stairs((B_ + .75, -B_ - 1.6, 0), (B_ + .75, B_ - 1.1, ZB), 1.2); A.box((B_ + .1, B_ - 1.1, ZB - .1), (B_ + 1.35, B_ + .1, ZB), CA, 1.2); A.rail((B_ + 1.35, B_ - 1.1, ZB), (B_ + 1.35, B_ + .1, ZB)); A.rail((B_ + 1.35, B_ + .1, ZB), (B_, B_ + .1, ZB))
for p, q in (((-B_ + .1, -B_ + .1), (B_ - .1, -B_ + .1)), ((-B_ + .1, -B_ + .1), (-B_ + .1, B_ - .1)), ((-B_ + .1, B_ - .1), (B_ - .1, B_ - .1)), ((B_ - .1, -B_ + .1), (B_ - .1, B_ - 1.4))): A.box((min(p[0], q[0]) - .1, min(p[1], q[1]) - .1, ZB), (max(p[0], q[0]) + .1, max(p[1], q[1]) + .1, ZB + .95), BE, 3.)
A.tube((0, 0, ZB), (0, 0, ZB + 1.5), 3.3, TG, 24); A.ball((0, 0, ZB + 4.9), 4.7, BL, 2, "near", True, -3.5, 5.); A.ball((0, 0, ZB + 4.9), 4.7, BL, 1, "far", False, -3.5, 5.); A.tube((0, 0, ZB + 9.6), (0, 0, ZB + 11), .05, AC, 6, layers="near far"); A.ball((0, 0, ZB + 11), .14, "Lumiere orange", 1, "near far", False)
A.tube((-B_ - 1.2, 2, -1), (-B_ - 1.2, 2, 8.4), .16, AC, 10, layers="near far"); M = A.M; A.M = M @ T((-B_ - 1.2, 2, 8.6)) @ turn(-70) @ tilt(-35); A.tube((0, 0, 0), (0, 0, .5), .3, BL, 18, 1.5, caps="", layers="near far"); A.tube((0, 0, .5), (0, 0, 0), 1.48, BL, 18, .28, caps="", layers="near far", col=False); A.bar((0, 0, 0), (0, 0, 1.3), .04, AC); A.M = M
# ---------- The cable car: the same station below and above ----------
for nom in ("gare_basse", "gare_haute"):
    A = Asset(nom); X, Y = 5.6, 4.2; A.box((-X, -Y, -2.4), (X, Y, .18), DA, 3.); A.box((-X, Y - .3, .18), (X, Y, 6.4), BE, 3.); 
    for e in (-1, 1): x0, x1 = sorted((e * X, e * (X - .3))); A.box((x0, 1.2, .18), (x1, Y, 6.4), BE, 3.); A.box((x0, -Y, .18), (x1, 1.2, 1.1), BE, 3.); A.box((x0, -Y, 5.2), (x1, 1.2, 6.4), BE, 3.); A.poly([(e * (X - .15), -Y + .3, 1.1), (e * (X - .15), 1.2, 1.1), (e * (X - .15), 1.2, 5.2), (e * (X - .15), -Y + .3, 5.2)], "Vitrage glass", 3., two=True); A.box((x0, -Y, .18), (x1, -Y + .3, 6.4), JA, 3.); [A.box((x0, y - .04, 1.1), (x1, y + .04, 5.2), AC, 2., "snwe", "near", False) for y in (-2.2, -.6)]
    q = [(-X - .7, -Y - 2.2, 7.7), (X + .7, -Y - 2.2, 7.7), (X + .7, Y + .6, 6.3), (-X - .7, Y + .6, 6.3)]; A.poly(q, "Tole ondulee", 2.6); A.poly([(a, b, c - .22) for a, b, c in q][::-1], "Planches", 2.4); A.box((-X - .7, -Y - 2.26, 7.2), (X + .7, -Y - 2.2, 7.8), JA, 2., "snb", "near far", False); [A.beam((e * (X + .7), -Y - 2.2, 7.58), (e * (X + .7), Y + .6, 6.18), .08, .4, AC) for e in (-1, 1)]
    A.tube((0, -.6, 5.0), (0, -.6, 5.24), 1.9, JA, 28); A.tube((0, -.6, 5.02), (0, -.6, 5.22), 1.94, NO, 28, caps="", col=False); A.tube((0, -.6, 5.2), (0, -.6, 6.9), .22, AC, 10); A.box((-1.4, .9, 5.3), (1.4, 3.2, 6.1), "Peinture verte", 2.)
    for x in (-1.9, 1.9): A.tube((x, -.6, 5.12), (x, -Y - 2.4, 5.12), .03, NO, 6, layers="near far", col=False)
    A.box((2.9, 1.4, .18), (5.2, 3.8, 2.7), "Planches", 2.); A.box((3.3, 1.36, 1.2), (4.8, 1.4, 2.2), VT, 2., "s", "near far", False); A.box((-5.1, 3.2, .18), (-2.4, 3.7, .62), "Planches", 1.5, layers="near"); A.box((-3.4, -Y, .18), (-3.3, -1.2, 1.15), JA, 1.); A.box((3.3, -Y, .18), (3.4, -1.2, 1.15), JA, 1.); A.box((-1.6, 1.6, .18), (1.6, 3.8, .85), AC, 2., layers="near")
A = Asset("pylone")
for z0, z1, a, b in ((0, 5, 1.05, .85), (5, 10, .85, .62), (10, 14, .62, .45)):
    C = lambda z, r: [V(e * r, f * r, z) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; p, q = C(z0, a), C(z1, b)
    for i in range(4): j = (i + 1) % 4; A.bar(p[i], q[i], .075, AC, col=True); A.bar(p[i], q[j], .035, AC); A.bar(p[j], q[i], .035, AC); A.bar(q[i], q[j], .045, AC)
A.box((-1.3, -1.3, -5), (1.3, 1.3, .15), BE, 2.); A.box((-2.6, -.22, 13.9), (2.6, .22, 14.3), JA, 2.); [A.tube((x, -.5 + .5 * k, 13.75), (x + .12, -.5 + .5 * k, 13.75), .2, NO, 10, layers="near", col=False) for x in (-1.96, 1.84) for k in range(3)]; A.hull((-.9, -.9, 0), (.9, .9, 9))
A = Asset("cabine_cable"); A.box((-.95, -1.2, -4.2), (.95, 1.2, -3.2), RO, 2.); A.box((-.95, -1.2, -2.2), (.95, 1.2, -2.0), RO, 2.); [A.box((x - .05, y - .05, -3.2), (x + .05, y + .05, -2.2), RO, 1., "snwe", "near far", False) for x in (-.9, .9) for y in (-1.15, 1.15)]
for s in (-1, 1): A.poly([(-.95, s * 1.18, -3.2), (.95, s * 1.18, -3.2), (.95, s * 1.18, -2.2), (-.95, s * 1.18, -2.2)], "Vitrage glass", 2., two=True); A.poly([(s * .93, -1.2, -3.2), (s * .93, 1.2, -3.2), (s * .93, 1.2, -2.2), (s * .93, -1.2, -2.2)], "Vitrage glass", 2., two=True)
A.beam((0, 0, -2.0), (0, 0, -.1), .1, .1, AC, "near far"); A.box((-.12, -.5, -.14), (.12, .5, .1), AC, 1.)
# ---------- Pipes on their frames, high enough for a lorry; a jetty ----------
A = Asset("tuyaux_haut")
for x in (-4.5, 4.5): [A.box((x - .16, y - .16, -1), (x + .16, y + .16, 7.6), AC, 2.) for y in (-1.75, 1.75)]; A.box((x - .14, -1.9, 5.7), (x + .14, 1.9, 6.0), AC, 2.); A.box((x - .14, -1.9, 7.3), (x + .14, 1.9, 7.6), AC, 2.); A.box((x - .4, -2.1, -.6), (x + .4, -1.4, .3), BE, 2.); A.box((x - .4, 1.4, -.6), (x + .4, 2.1, .3), BE, 2.)
for y, m, r in ((-1.05, JA, .46), (0, "Zinc", .42), (1.02, "Metal rouille", .46)): A.tube((-6, y, 6.0 + r), (6, y, 6.0 + r), r, m, 14, caps="", layers="near", metres=2.4); A.tube((-6, y, 6.0 + r), (6, y, 6.0 + r), r, m, 7, caps="", layers="far", col=False, metres=2.4); [A.tube((x - .06, y, 6.0 + r), (x + .06, y, 6.0 + r), r + .09, m, 14, layers="near", col=False) for x in (-5.94, 0, 5.94)]
A.tube((-6, -.5, 7.78), (6, -.5, 7.78), .16, "Zinc", 8, caps="", layers="near far", col=False); A.tube((-6, .6, 7.8), (6, .6, 7.8), .2, "Peinture verte", 8, caps="", layers="near far", col=False)
A = Asset("jetee"); L = 9.; A.box((-1.5, -L, .02), (1.5, L, .14), "Planches grises", 1.6)
for y in np.arange(-L + .4, L, 3.2):
    for x in (-1.42, 1.42): A.tube((x, y, -7), (x, y, 1.0), .13, "Planches grises", 8, layers="near far", metres=1.)
    A.box((-1.5, y - .1, -.24), (1.5, y + .1, .02), "Planches grises", 1.4, "snweb", "near", False)
for x in (-1.42, 1.42): A.beam((x, -L + .4, .82), (x, L - 5.4, .82), .05, .05, "Planches grises")
A = Asset("mat_tyro")      # where a zip line starts: a frame of beams, its pulley, two stays
for e in (-1, 1): A.beam((e * 1.25, 0, -.8), (e * .32, 0, 3.3), .2, .2, "Planches grises", col=True); A.beam((e * .9, 1.9, -.8), (e * .28, .1, 3.0), .16, .16, "Planches grises", col=True); A.bar((e * .3, .1, 3.2), (e * 1.6, 3.4, -.1), .018, NO)
A.beam((-.75, 0, 3.12), (.75, 0, 3.12), .24, .26, "Planches grises"); A.beam((-1.0, 0, 1.0), (1.0, 0, 1.0), .14, .16, "Planches grises", col=True); A.box((-.09, -.42, 2.68), (.09, -.1, 3.02), AC, 1.); A.tube((-.05, -.4, 2.78), (.05, -.4, 2.78), .13, JA, 12, layers="near far", col=False); A.box((-.42, -.13, 1.55), (.42, -.1, 2.0), JA, 1., "snwetb", "near far", False); A.box((-1.5, -1.6, -.3), (1.5, .4, .05), "Planches grises", 1.4)
# ---------- The track, in pieces ----------
import voie_2 as voie
VT_ = voie.Track(J); RAIL, d, at, side, CROSS = VT_.R, VT_.d, VT_.at, VT_.side, VT_.cross; print("PASSAGES", [(round(c[0]), round(c[1])) for c in CROSS])
P2 = json.load(open(D + "/plan2.json")); va, vb = [np.array(p, float) for p in P2["viaduc"]]; vk = [float(d[np.hypot(*(RAIL[:, :2] - p).T).argmin()]) for p in ((va + vb) / 2,)][0]; B0, B1 = vk - 66, vk + 66
gravier, bois, fer, platelage, boulon = "Ballast", "Traverses", "Fer du rail", "Platelage", "Boulons"; up = V(0, 0, 1); VOIE = []; PART = 48.; GRAINS = [(.518, .598), (.842, .908), (.918, .992), (.012, .112), (.518, .598), (.842, .908)]
def gravel(s): k = VT_.ballast(s); xt, zt, xo = 1.6 + .5 * k, .10 + .15 * k, 2.5 + .5 * k; return (2.66, -.30, 2.62, .06) if B0 < s < B1 else (xo, -.35, xt, zt)
def lane(a, b, c, m, G, n=0):
    """One plank along the rails, cut along both edges of the road."""
    (a0, a1), (b0, b1) = VT_.edges(c, a), VT_.edges(c, b); N_ = max(2, int(math.ceil((max(a1, b1) - min(a0, b0)) / 1.2))); u0, u1 = G.choice(GRAINS); w = G.random(); z = voie.TOP - G.random() * .006
    P = [((a0 + (a1 - a0) * i / N_), (b0 + (b1 - b0) * i / N_)) for i in range(N_ + 1)]; Q = [(at(p) + side(p) * a + up * z, at(q) + side(q) * b + up * z) for p, q in P]
    for i in range(N_): (k, l), (m_, n_) = Q[i], Q[i + 1]; v0, v1 = [w + (P[j][0] - a0) / 2.4 for j in (i, i + 1)]; A.poly([l, k, m_, n_], m, 1., "near far", True, uv=[(u1, v0), (u0, v0), (u0, v1), (u1, v1)])
    for (k, l), e in ((Q[0], 1), (Q[-1], -1)): f = [k - up * .10, l - up * .10, l, k]; A.poly(f if e < 0 else f[::-1], m, .3, "near far", False, two=True)
for n in range(int(math.ceil(d[-1] / PART))):
    a, b = n * PART, min(d[-1], (n + 1) * PART); c = at((a + b) / 2)
    if b - a < 3: continue
    A = Asset(f"voie2_{n}"); VOIE.append([f"voie2_{n}", *[round(float(v), 2) for v in c]]); A.M = T(-c); S_ = np.linspace(a, b, max(2, int((b - a) / 2) + 1)); more = [q[2] + k for q in CROSS for k in np.arange(-10, 10.1, .5)] + [B0 - .8, B0, B0 + .01, B1 - .01, B1, B1 + .8]; S_ = np.array(sorted(set(S_.round(3)) | {round(float(k), 3) for k in more if a < k < b})); P_ = [(at(s), side(s)) for s in S_]
    for (p, v), (q, w), s, e_ in zip(P_, P_[1:], S_, S_[1:]):
        (o0, l0, t0, h0), (o1, l1, t1, h1) = gravel(s), gravel(e_)
        for (x0, z0, x1, z1), (x2, z2, x3, z3) in zip(((o0, l0, t0, h0), (t0, h0, -t0, h0), (-t0, h0, -o0, l0)), ((o1, l1, t1, h1), (t1, h1, -t1, h1), (-t1, h1, -o1, l1))): A.poly([p + v * x0 + up * z0, p + v * x1 + up * z1, q + w * x3 + up * z3, q + w * x2 + up * z2], gravier, 2.2, "near far", True, uv=[(x0 / 2.2, s / 2.2), (x1 / 2.2, s / 2.2), (x3 / 2.2, e_ / 2.2), (x2 / 2.2, e_ / 2.2)])
        for e in (-.76, .76):
            f = lambda o, z: (p + v * (e + o) + up * z, q + w * (e + o) + up * z)
            for (o0, z0), (o1, z1) in (((.075, .17), (.075, .33)), ((.075, .33), (-.075, .33)), ((-.075, .33), (-.075, .17))): (m0, m1), (k0, k1) = f(o0, z0), f(o1, z1); A.poly([m0, k0, k1, m1], fer, 1.2, "near far", False)
    M0 = A.M
    for s in np.arange(a + .3, b, .62):
        if VT_.ballast(s) > .75: continue
        c_, v = at(s), side(s); A.M = M0 @ T(c_) @ turn(math.degrees(math.atan2(v[1], v[0]))); A.box((-1.28, -.12, .02), (1.28, .12, .18), bois, 1.6, "snwet", "near", False)
    A.M = M0
    for q in CROSS:
        if not a <= q[2] < b: continue
        G = random.Random(int(q[2])); I_ = [-.675, -.405, -.135, .135, .405, .675]; O_ = [.845, 1.08, 1.315, 1.55, 1.785, voie.DECK]
        for k, (x0, x1) in enumerate(list(zip(I_, I_[1:])) + [(e * x, e * y) for e in (-1, 1) for x, y in zip(O_, O_[1:])]): lane(min(x0, x1) + .006, max(x0, x1) - .006, q, platelage, G, k)
        for e in (-1, 1):
            x0, x1 = e * voie.DECK, e * (voie.DECK + .16); (a0, a1), (b0, b1) = VT_.edges(q, x0), VT_.edges(q, x1); K = 6
            for i in range(K): j, l = i / K, (i + 1) / K; k = [a0 + (a1 - a0) * j, b0 + (b1 - b0) * j, b0 + (b1 - b0) * l, a0 + (a1 - a0) * l]; P = [at(k[0]) + side(k[0]) * x0 + up * voie.TOP, at(k[1]) + side(k[1]) * x1 + up * .255, at(k[2]) + side(k[2]) * x1 + up * .255, at(k[3]) + side(k[3]) * x0 + up * voie.TOP]; A.poly(P if e < 0 else P[::-1], platelage, 1., "near far", True, uv=[(.93, k[0] / 2.4), (.99, k[1] / 2.4), (.99, k[2] / 2.4), (.93, k[3] / 2.4)])
mid = at(vk); a = math.degrees(math.atan2(vb[1] - va[1], vb[0] - va[0]))
json.dump(dict(voie=VOIE, rail=RAIL.round(3).tolist(), tunnels=P2["tunnel"], viaduc=[round(float((va + vb)[0] / 2), 2), round(float((va + vb)[1] / 2), 2), round(float(mid[2]) - .32, 3), round(a, 2)], passages=[[round(c[0], 2), round(c[1], 2), 0, round(c[3], 1)] for c in CROSS]), open(D + "/rail.json", "w"))
write(OUT)
