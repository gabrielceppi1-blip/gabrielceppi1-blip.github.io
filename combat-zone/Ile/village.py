"""The heart of the village: the big church, its paved square, fountain, monument, bandstand, market, terraces; and the shops.
python village.py <models> <textures> <out> <sketchfab folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from facades import *
from math import cos, sin, pi, hypot
bloc = pbr("Pierre eglise", tex("medieval_blocks_02"), tex("medieval_blocks_02", "n"), .9, (1.12, 1.06, .96)); enduit = pbr("Enduit nef", tex("beige_wall_001"), tex("beige_wall_001", "n"), .9, (1.05, 1.02, .95))
paves = pbr("Paves", tex("cobblestone_floor_08"), tex("cobblestone_floor_08", "n"), .82, (.92, .90, .87)); dalles = pbr("Dalles place", tex("herringbone_pavement"), tex("herringbone_pavement", "n"), .85, (1.0, .97, .92)); damier = pbr("Carreaux nef", tex("floor_pattern_02"), tex("floor_pattern_02", "n"), .45)
eau = pbr("Eau de fontaine", (.05, .12, .14), rough=.04); flamme = pbr("Lumiere flamme", (3.4, 1.9, .7), rough=.5); lampe = pbr("Lumiere blanche", (3.0, 2.9, 2.6), rough=.5); lueur = pbr("Lumiere orange", (3.2, 1.15, .18), rough=.5); bronze = pbr("Bronze", (.23, .20, .13), rough=.38, metal=.8); dore = pbr("Dore", (.78, .52, .16), rough=.28, metal=.9); velours = pbr("Velours rouge", (.30, .03, .03), rough=.95); sombre = pbr("Alu sombre", (.05, .055, .06), rough=.4, metal=.5); armee = pbr("Panneau vert armee", (.105, .125, .08), rough=.55, metal=.15); clairs = pbr("Panneau clair", (.62, .62, .58), rough=.5)
def vitraux():
    """Two leaded windows with a figure, and the rose."""
    out = []
    for k, (robe, fond) in enumerate((((150, 26, 24), (26, 60, 140)), ((30, 96, 66), (120, 38, 96)))):
        g = random.Random(4 + k); W, H = 512, 1280; i = Image.new("RGB", (W, H), (14, 14, 16)); d = ImageDraw.Draw(i)
        for y in range(0, H, 64):
            for x in range(-64, W + 64, 64):
                o = 32 if (y // 64) % 2 else 0; c = [max(0, min(255, int(v * g.uniform(.7, 1.35)))) for v in fond]; d.polygon([(x + o, y + 34), (x + o + 30, y + 4), (x + o + 60, y + 34), (x + o + 30, y + 62)], fill=tuple(c))
        for y in range(0, H, 80):                                                                    # the border
            for x in (6, W - 50): c = g.choice([(196, 140, 34), (170, 34, 30), (210, 200, 170)]); d.rectangle([x, y + 4, x + 44, y + 74], fill=c); d.ellipse([x + 10, y + 26, x + 34, y + 50], fill=(24, 50, 110))
        P = lambda pts, c: (d.polygon(pts, fill=c), d.line(pts + [pts[0]], fill=(14, 14, 16), width=9))
        P([(256, 430), (166, 560), (140, 1010), (372, 1010), (346, 560)], robe); P([(256, 470), (214, 600), (206, 1010), (306, 1010), (298, 600)], (206, 190, 150)); P([(166, 560), (120, 760), (176, 780), (220, 640)], robe); P([(346, 560), (392, 760), (336, 780), (292, 640)], robe)
        d.ellipse([256 - 96, 330 - 96, 256 + 96, 330 + 96], fill=(214, 164, 48), outline=(14, 14, 16), width=9); d.ellipse([256 - 52, 340 - 62, 256 + 52, 340 + 62], fill=(214, 178, 140), outline=(14, 14, 16), width=7); d.rectangle([100, 1030, 412, 1090], fill=(206, 190, 150)); [P([(110 + 74 * q, 1120), (147 + 74 * q, 1190), (184 + 74 * q, 1120)], (196, 140, 34)) for q in range(4)]
        for y in range(160, H, 160): d.line([0, y, W, y], fill=(14, 14, 16), width=7)
        q = f"{OUT}/Textures/vitrail{k + 2}.jpg"; i.save(q, quality=93); out.append(pbr(f"Vitrail {k + 2}", q, None, .22))
    S = 1024; i = Image.new("RGB", (S, S), (14, 14, 16)); d = ImageDraw.Draw(i); C = [(26, 60, 150), (160, 28, 26), (30, 104, 70), (206, 150, 40)]; c = S / 2
    for r0, r1, n, o in ((0, 90, 1, 0), (104, 230, 8, 0), (246, 370, 16, 1), (386, 500, 16, 2)):
        for k in range(n):
            if n == 1: d.ellipse([c - r1, c - r1, c + r1, c + r1], fill=(214, 164, 48)); d.ellipse([c - 50, c - 50, c + 50, c + 50], fill=(170, 30, 28)); continue
            a = 2 * pi * k / n; m = (r0 + r1) / 2; e = (r1 - r0) / 2 * .92; x, y = c + m * cos(a), c + m * sin(a); w = min(e, pi * m / n * .92); u = [(x + w * cos(t) * -sin(a) + e * sin(t) * cos(a), y + w * cos(t) * cos(a) + e * sin(t) * sin(a)) for t in [2 * pi * j / 20 for j in range(20)]]; d.polygon(u, fill=C[(k + o) % 4]); v = [((px - x) * .5 + x, (py - y) * .5 + y) for px, py in u]; d.polygon(v, fill=C[(k + o + 1) % 4])
    q = f"{OUT}/Textures/rosace.jpg"; i.save(q, quality=93); return out + [pbr("Vitrail rosace", q, None, .22)]
V1, V2, ROSE = vitraux()
def cadran(d):
    d.ellipse([10, 10, 501, 501], fill=(232, 226, 208), outline=(34, 32, 30), width=16)
    for k in range(60): a = k * pi / 30; r = 190 if k % 5 == 0 else 208; d.line([256 + r * sin(a), 256 - r * cos(a), 256 + 224 * sin(a), 256 - 224 * cos(a)], fill=(30, 28, 26), width=13 if k % 15 == 0 else 8 if k % 5 == 0 else 3)
    d.line([256, 256, 256 + 104, 256 - 60], fill=(20, 20, 20), width=18); d.line([256, 256, 256 - 58, 256 - 176], fill=(20, 20, 20), width=12); d.ellipse([240, 240, 272, 272], fill=(20, 20, 20))
heure = label("horloge2", (512, 512), (120, 112, 98), cadran, .6)
def ogive(A, x, y, w, z0, z1, m, two=True, layers="near far"):
    """A glass with a round top, in the plane of a wall."""
    r = w / 2; t = z1 - r; P = [(x - r, z0), (x + r, z0)] + [(x + r * cos(pi * i / 10), t + r * sin(pi * i / 10)) for i in range(11)]; A.poly([(u, y, v) for u, v in P], m, 1, layers, True, uv=[((u - x) / w + .5, (v - z0) / (z1 - z0)) for u, v in P], two=two)
    for k in range(1, int((z1 - z0) / .9) + 1): A.bar((x - r, y - .03, z0 + k * .9), (x + r, y - .03, z0 + k * .9), .018, sombre, "near")
    A.bar((x, y - .03, z0), (x, y - .03, z1), .022, sombre, "near")
def rond(A, x, y, r, z, m, n=28): A.poly([(x + r * cos(2 * pi * i / n), y, z + r * sin(2 * pi * i / n)) for i in range(n)], m, 1, uv=[(.5 + .5 * cos(2 * pi * i / n), .5 + .5 * sin(2 * pi * i / n)) for i in range(n)], two=True, col=False)
def contrefort(A, x, h, deep=.8, w=.62):
    """A buttress against the wall one stands before (outside towards -y)."""
    A.box((x - w / 2, -deep, -1.4), (x + w / 2, 0, h * .55), bloc, 2.4, "swe"); A.box((x - w / 2 + .03, -deep * .62, h * .55), (x + w / 2 - .03, 0, h - .5), bloc, 2.4, "swe")
    for a, b, z in ((deep, deep * .62, h * .55), (deep * .62, 0, h - .5)):
        A.poly([(x - w / 2 - .04, -a - .05, z - .02), (x + w / 2 + .04, -a - .05, z - .02), (x + w / 2 + .04, -b, z + .5), (x - w / 2 - .04, -b, z + .5)], taille, 1.2)
        for s in (-1, 1): A.poly([(x + s * w / 2, -a, z), (x + s * w / 2, -b, z), (x + s * w / 2, -b, z + .48)], bloc, 2.4, two=True, col=False)
# =============== The church: tower, nave and two aisles, transept, apse ===============
A = Asset("eglise"); W, N, Y0, Y1, Y2 = 6.2, 3.4, -9., 4., 10.; A.M = T((0, 0, .42)); HB, HN, RZ = 5., 9., 13.6
def sol_(x0, y0, x1, y1, m=damier, k=2.2): A.box((x0, y0, -2.2), (x1, y1, 0), taille, 2, "snwe"); A.box((x0, y0, -.02), (x1, y1, 0), m, k, "t")
sol_(-W - .3, Y0 - .1, W + .3, Y1 + .1); sol_(-9.5, Y1 - .1, 9.5, Y2 + .3); sol_(-3.3, -15.3, 3.3, Y0)
A.box((-1., -14.6, 0), (1., 6., .015), velours, 1, "t", col=False)
FEN = [-7.1, -3.9, -.7, 2.3]                          # y of the windows of the aisles
for s, k in ((1, "e"), (-1, "w")):
    M = cotes(-W, Y0, W, Y1)[k][0]; L = Y1 - Y0; sg = 1 if k == "e" else -1; X_ = [sg * (y - (Y0 + Y1) / 2) for y in FEN]
    mur(A, M, L, HB, bloc, enduit, [(x - .6, x + .6, 1.6, 4.3, 1) for x in X_], .5, 2.4); b = A.M; A.M = b @ M
    for i, x in enumerate(X_): ogive(A, x, .26, 1.2, 1.6, 4.3, (V1, V2)[i % 2])
    for x in [-6.4] + [(p + q) / 2 for p, q in zip(sorted(X_), sorted(X_)[1:])] + [6.1]: contrefort(A, x, HB)
    A.box((-L / 2, -.09, HB - .3), (L / 2, 0, HB), taille, 1.2, "stb", col=False); A.box((-L / 2, -.1, .55), (L / 2, 0, .8), taille, 1.2, "stb", col=False); A.M = b
    # arcade and high windows of the nave
    M = cotes(-N, Y0, N, Y1)[k][0]; mur(A, M, L, 5.6, enduit, enduit, [(x - 1.15, x + 1.15, 0, 4.4, 1) for x in X_], .5, 2.4); mur(A, M, L, HN, bloc, enduit, [(x - .45, x + .45, 6.7, 8.5, 1) for x in X_], .5, 2.4, z0=5.6); b = A.M; A.M = b @ M
    for x in X_: ogive(A, x, .26, .9, 6.7, 8.5, V1)
    A.box((-L / 2, -.09, HN - .28), (L / 2, 0, HN), taille, 1.2, "stb", col=False); A.box((-L / 2, .5, 5.5), (L / 2, .62, 5.7), taille, 1.2, "ntb", col=False)
    for x in [(p + q) / 2 for p, q in zip(sorted(X_), sorted(X_)[1:])]:                                            # slim columns on the pillars, up to the vault
        tube(A, (x, .62, 0), (x, .62, 8.2), .13, taille, 10, "near"); A.box((x - .24, .4, 8.1), (x + .24, .86, 8.35), taille, 1, col=False); A.box((x - .26, .4, 0), (x + .26, .9, .3), taille, 1, col=False)
    A.M = b
    # leaning roof of the aisle
    q = [(s * (W + .45), Y0 - .1, HB - .1), (s * (W + .45), Y1 + .1, HB - .1), (s * N, Y1 + .1, 6.62), (s * N, Y0 - .1, 6.62)]; g = hypot(W + .45 - N, 1.7); uv = [(0, 0), (6.6, 0), (6.6, g / 2), (0, g / 2)]; A.poly(q if s > 0 else q[::-1], ardoise, 2, uv=uv if s > 0 else uv[::-1]); A.poly([(x, y, z - .14) for x, y, z in (q[::-1] if s > 0 else q)], bois2, 2)
    tube(A, (s * (W + .5), Y0 - .1, HB - .12), (s * (W + .5), Y1 + .1, HB - .12), .09, zinc, 8, "near")
    # front of the aisle, beside the tower
    M = T((s * (W + 3) / 2, Y0, 0)); mur(A, M, W - 3, HB, bloc, enduit, [(-.45, .45, 1.8, 4., 1)], .5, 2.4); b = A.M; A.M = b @ M; ogive(A, 0, .26, .9, 1.8, 4., V2); A.M = b; a_, b_ = sorted((s * N, s * W)); c = s * W, HB; A.poly([(s * 3, Y0, HB), (s * W, Y0, HB), (s * 3, Y0, 6.62)], bloc, 2.4, two=True)
    A.box(tuple(sorted((s * 3., s * (N + .1)))[:1]) + (Y0, 5.), (max(s * 3., s * (N + .1)), Y0 + .4, HN), bloc, 2.4, "snwe")
    # arm of the transept
    a_, b_ = sorted((s * N, s * 9.2))
    mur(A, T(((a_ + b_) / 2, Y1, 0)), 5.8, HN, bloc, enduit, [(s * 1.25 - .5, s * 1.25 + .5, 2., 5.4, 1)] if 0 else [], .5, 2.4) if 0 else None
    mur(A, T((s * 7.7, Y1, 0)), 3., HN, bloc, enduit, [(-.5, .5, 2., 6., 1)], .5, 2.4); mur(A, T((s * 4.8, Y1, 0)), 2.8, HN, bloc, enduit, [(-.95, .95, 0, 4.4, 1)], .5, 2.4)
    mur(A, T((s * 6.3, Y2, 0)) @ turn(180), 5.8, HN, bloc, enduit, [(-.5, .5, 2., 6., 1)], .5, 2.4); M = T((s * 9.2, 7, 0)) @ turn(90 * s); mur(A, M, 6., HN, bloc, enduit, [(-.8, .8, 0, 2.7, 1)], .5, 2.4)
    b = A.M; A.M = b @ T((s * 7.7, Y1, 0)); ogive(A, 0, .26, 1., 2., 6., V1); A.M = b @ T((s * 6.3, Y2, 0)) @ turn(180); ogive(A, 0, .26, 1., 2., 6., V2); A.M = b @ M
    rond(A, 0, -.03, 1.35, 5.8, ROSE); A.M = b @ M @ T((0, .53, 0)); rond(A, 0, 0, 1.35, 5.8, ROSE); A.M = b @ M
    for i in range(24): t0, t1 = 2 * pi * i / 24, 2 * pi * (i + 1) / 24; A.poly([(1.35 * cos(t0), -.1, 5.8 + 1.35 * sin(t0)), (1.35 * cos(t1), -.1, 5.8 + 1.35 * sin(t1)), (1.62 * cos(t1), -.1, 5.8 + 1.62 * sin(t1)), (1.62 * cos(t0), -.1, 5.8 + 1.62 * sin(t0))][::-1], taille, 1.2, col=False); A.poly([(1.35 * cos(t0), -.1, 5.8 + 1.35 * sin(t0)), (1.35 * cos(t1), -.1, 5.8 + 1.35 * sin(t1)), (1.35 * cos(t1), 0, 5.8 + 1.35 * sin(t1)), (1.35 * cos(t0), 0, 5.8 + 1.35 * sin(t0))], taille, 1.2, two=True, col=False)
    for x in (-3, 3): contrefort(A, x - .25 * (1 if x > 0 else -1), HN)
    for x in (-.86, .78): A.box((x, .3, .02), (x + .08, 1.1, 2.3), porte, 1.2, "snwet", col=False)
    for i in range(3): A.box((-1.3 - .25 * i, -.4 - .34 * i, -2.), (1.3 + .25 * i, 0, -.14 * i - .02), taille, 1.2, "swet", col=False)
    A.poly([(-1.3, -1.35, -.5), (1.3, -1.35, -.5), (1.3, 0, 0), (-1.3, 0, 0)], taille, 2, "", True)
    A.box((-3, -.09, HN - .28), (3, 0, HN), taille, 1.2, "stb", col=False); A.poly([(-3, 0, HN), (3, 0, HN), (0, 0, 13.1)], bloc, 2.4); A.poly([(-3, .4, HN), (3, .4, HN), (0, .4, 13.1)][::-1], enduit, 2.4); tube(A, (0, -.1, 13.4), (0, -.1, 14.5), .06, taille, 8); A.bar((-.3, -.1, 14.2), (.3, -.1, 14.2), .06, taille); A.M = b
    for f, (y, e) in enumerate(((Y1 - .5, 1), (Y2 + .5, -1))):                                                  # roof of the arm
        q = [(0, y, HN - .45), (s * 9.65, y, HN - .45), (s * 9.65, 7, 13.2), (0, 7, 13.2)]; g = hypot(3.5, 4.6); uv = [(0, 0), (4.8, 0), (4.8, g / 2), (0, g / 2)]; ok = (s > 0) == (e > 0); A.poly(q if ok else q[::-1], ardoise, 2, uv=uv if ok else uv[::-1]); A.poly([(x, yy, z - .14) for x, yy, z in (q[::-1] if ok else q)], bois2, 2)
        A.bar((s * 9.65, y, HN - .5), (s * 9.65, 7, 13.15), .1, taille)
    A.box((a_, Y1 + .5, 8.2), (b_, Y2 - .5, 8.3), bois2, 2, "tb"); [A.box((a_, y - .12, 7.95), (b_, y + .12, 8.2), bois, 1.5, "snb", col=False) for y in (5.2, 6.4, 7.6, 8.8)]
    # chapel in the arm: a small altar, a statue, candles
    A.box((s * 8.4 - .3, 8.4, 0), (s * 8.4 + .3, 9.4, 1.) if 0 else (s * 8.4 + .3, 9.4, 1.), taille, 1); tube(A, (s * 8.4, 8.9, 1.), (s * 8.4, 8.9, 2.1), .22, clairs, 10, "near", r2=.13); tube(A, (s * 8.4, 8.9, 2.1), (s * 8.4, 8.9, 2.42), .13, clairs, 10, "near", r2=.1)
    A.box((s * 5.2 - .8, 8.9, 0), (s * 5.2 + .8, 9.4, .75), sombre, 1); [(tube(A, (s * 5.2 - .7 + .2 * i, 9. + .14 * (j % 3), .75), (s * 5.2 - .7 + .2 * i, 9. + .14 * (j % 3), .93), .025, clairs, 6, "near"), tube(A, (s * 5.2 - .7 + .2 * i, 9. + .14 * (j % 3), .94), (s * 5.2 - .7 + .2 * i, 9. + .14 * (j % 3), 1.0), .014, flamme, 5, "near", r2=.003)) for i in range(8) for j in (i,)]
# main roof
for s in (-1, 1):
    q = [(s * (N + .5), Y0, HN - .5), (s * (N + .5), Y2 + .4, HN - .5), (0, Y2 + .4, RZ), (0, Y0, RZ)]; g = hypot(N + .5, RZ - HN + .5); uv = [(0, 0), (9.7, 0), (9.7, g / 2), (0, g / 2)]; A.poly(q if s > 0 else q[::-1], ardoise, 2, uv=uv if s > 0 else uv[::-1]); A.poly([(x, y, z - .14) for x, y, z in (q[::-1] if s > 0 else q)], bois2, 2)
tube(A, (0, Y0, RZ + .03), (0, Y2 + .5, RZ + .03), .11, zinc, 8); tube(A, (-9.7, 7, 13.24), (9.7, 7, 13.24), .1, zinc, 8)
A.poly([(N, Y2 + .4, HN - .1), (-N, Y2 + .4, HN - .1), (0, Y2 + .4, RZ - .1)], bloc, 2.4, two=True); A.poly([(-N, Y0, HN), (N, Y0, HN), (0, Y0, RZ - .1)], bloc, 2.4, two=True)
# vault of the nave: a half barrel with ribs
def voute(u): return (-(N - .1) * cos(pi * u), 8.25 + 2.75 * sin(pi * u))
for y0, y1 in zip([Y0 + .1, -5.5, -2.3, .8, Y1], [-5.5, -2.3, .8, Y1, Y2]):
    for i in range(12): (a, z), (c, e) = voute(i / 12), voute((i + 1) / 12); A.poly([(a, y0, z), (a, y1, z), (c, y1, e), (c, y0, e)], enduit, 2.4, "near far", False)
    for i in range(12): (a, z), (c, e) = voute(i / 12), voute((i + 1) / 12); A.poly([(a * .955, y1 - .18, z - .13), (a * .955, y1 + .18, z - .13), (c * .955, y1 + .18, e - .13), (c * .955, y1 - .18, e - .13)], taille, 1.2, "near", False); [A.poly([(a, y1 + d, z), (c, y1 + d, e), (c * .955, y1 + d, e - .13), (a * .955, y1 + d, z - .13)], taille, 1.2, "near", False, two=True) for d in (-.18, .18)]
A.poly([(-N, Y0 + .42, 8.25)] + [(voute(i / 12)[0], Y0 + .42, voute(i / 12)[1]) for i in range(13)] + [(N, Y0 + .42, 8.25)], enduit, 2.4, two=True, col=False)
# apse: five sides, a half dome, three tall windows
P5 = [(4.2 * cos(pi * i / 5), Y2 + 4.6 * sin(pi * i / 5)) for i in range(6)]; A.poly([(x * 1.06, y + .2, 0) for x, y in P5] + [], damier, 2.2, two=True); A.poly([(4.45, Y2, -.01), (4.45, Y2 + .3, -.01), (-4.45, Y2 + .3, -.01), (-4.45, Y2, -.01)], damier, 2)
for i, ((x0, y0), (x1, y1)) in enumerate(zip(P5, P5[1:])):
    L = hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0)); M = T(((x0 + x1) / 2, (y0 + y1) / 2, 0)) @ turn(a); w = 1 <= i <= 3; mur(A, M, L, 7.6, bloc, enduit, [(-.5, .5, 2.2, 6.2, 1)] if w else [], .45, 2.4); b = A.M; A.M = b @ M; A.box((-L / 2, -.05, -2.4), (L / 2, 0, 0), bloc, 2.4, "s")
    if w: ogive(A, 0, .24, 1., 2.2, 6.2, (V2, V1, V2)[i - 1])
    contrefort(A, L / 2, 7.2, .7, .5); A.box((-L / 2, -.09, 7.3), (L / 2, 0, 7.6), taille, 1.2, "stb", col=False); A.M = b
    k = 1.1; A.poly([(x0 * k, Y2 + (y0 - Y2) * k, 7.55), (x1 * k, Y2 + (y1 - Y2) * k, 7.55), (0, Y2 + .3, 11.8)], ardoise, 2); A.poly([(x1 * k, Y2 + (y1 - Y2) * k, 7.5), (x0 * k, Y2 + (y0 - Y2) * k, 7.5), (0, Y2 + .3, 11.7)], bois2, 2)
    for j in range(5):
        f = lambda t: (cos(t * pi / 10), 7.2 + 3. * sin(t * pi / 10)); (r0, z0), (r1, z1) = f(j), f(j + 1); q = [(x0 * r0 * .9, Y2 + (y0 - Y2) * r0 * .9, z0), (x1 * r0 * .9, Y2 + (y1 - Y2) * r0 * .9, z0), (x1 * r1 * .9, Y2 + (y1 - Y2) * r1 * .9, z1), (x0 * r1 * .9, Y2 + (y0 - Y2) * r1 * .9, z1)]; A.poly((q if j < 4 else q[:3]), enduit, 2.4, "near far", False, two=True)
# tower and spire
c0 = -12.; r = 3.; TZ = 20.; K = cotes(-r, c0 - r, r, c0 + r)
for k in "snwe":
    h = [(-1.1, 1.1, 0, 3.7, 1)] if k == "s" else [(-1.1, 1.1, 0, 4.2, 1)] if k == "n" else [(-.4, .4, 2.4, 5., 1)]
    mur(A, *K[k], 13.2, bloc, enduit, h, .6, 2.4); b = A.M; A.M = b @ T((0, 0, 13.2)); mur(A, *K[k], TZ - 13.2, bloc, bloc, [(-1.7, -.35, 1., 5., 1), (.35, 1.7, 1., 5., 1)], .55, 2.4); A.M = b @ K[k][0]
    for x in (-1.025, 1.025):                                                                                     # wooden blades of the bells
        for i in range(8): A.poly([(x - .68, .12, 14.35 + i * .46), (x + .68, .12, 14.35 + i * .46), (x + .68, .42, 14.65 + i * .46), (x - .68, .42, 14.65 + i * .46)], bois2, 1.5, "near", False, two=True)
        A.poly([(x - .68, .44, 14.2), (x + .68, .44, 14.2), (x + .68, .44, 18.2), (x - .68, .44, 18.2)], noir, 2, two=True, col=False)
    for s in (-1, 1): angle(A, s * r, s, 0, TZ - .3)
    if k != "n":
        for s in (-1, 1): contrefort(A, s * 2.62, 11.5, .75, .6)
    for z in (6.4, 12.9, TZ - .35): A.box((-r - .12, -.12, z), (r + .12, 0, z + .3), taille, 1.2, "swetb", col=False)
    rond(A, 0, -.09, 1.02, 11.1, heure)
    for i in range(24): t0, t1 = 2 * pi * i / 24, 2 * pi * (i + 1) / 24; A.poly([(1.02 * cos(t0), -.16, 11.1 + 1.02 * sin(t0)), (1.02 * cos(t1), -.16, 11.1 + 1.02 * sin(t1)), (1.2 * cos(t1), -.16, 11.1 + 1.2 * sin(t1)), (1.2 * cos(t0), -.16, 11.1 + 1.2 * sin(t0))][::-1], taille, 1.2, "near", False)
    if k in "we": ogive(A, 0, .3, .8, 2.4, 5., V2)
    if k == "s":                                                                                                  # the porch: three arches one in the other, a gable, a rose
        for q in range(3):
            w0 = 1.1 + .26 * q; dy = .12 + .28 * q; dz = 3.7 - 1.1
            for s in (-1, 1): tube(A, (s * (w0 + .13), -dy, 0), (s * (w0 + .13), -dy, dz), .13, taille, 10, "near far", True); A.box((s * (w0 + .13) - .17, -dy - .17, dz - .02), (s * (w0 + .13) + .17, -dy + .17, dz + .16), taille, 1, col=False)
            for i in range(12): t0, t1 = pi * i / 12, pi * (i + 1) / 12; tube(A, ((w0 + .13) * cos(t0), -dy, dz + .1 + (w0 + .13) * sin(t0)), ((w0 + .13) * cos(t1), -dy, dz + .1 + (w0 + .13) * sin(t1)), .13, taille, 8, "near far", False, 2., False)
        A.poly([(-2.1, -.85, 4.3), (2.1, -.85, 4.3), (0, -.85, 6.2)], bloc, 2.4, two=True, col=False)
        for s in (-1, 1): A.poly([(s * 2.35, -1., 4.1), (s * 2.35, 0, 4.1), (0, 0, 6.42), (0, -1., 6.42)], ardoise, 2, two=True, col=False); A.box((s * 2.1 - .2, -.85, 0), (s * 2.1 + .2, 0, 4.3), bloc, 2.4, "swet"); A.box((s * 1.02 - .05, .5, .02), (s * 1.02 + .05, 1.6, 3.), porte, 1.2, "snwet", col=False)
        rond(A, 0, -.05, .95, 8.1, ROSE)
        for i in range(24): t0, t1 = 2 * pi * i / 24, 2 * pi * (i + 1) / 24; A.poly([(.95 * cos(t0), -.12, 8.1 + .95 * sin(t0)), (.95 * cos(t1), -.12, 8.1 + .95 * sin(t1)), (1.2 * cos(t1), -.12, 8.1 + 1.2 * sin(t1)), (1.2 * cos(t0), -.12, 8.1 + 1.2 * sin(t0))][::-1], taille, 1.2, col=False)
        for i in range(4): A.box((-1.9 - .35 * i, -.9 - .36 * i, -2.), (1.9 + .35 * i, 0, -.12 * i - .02), taille, 1.2, "swet", col=False)
        A.poly([(-2.6, -2.3, -.5), (2.6, -2.3, -.5), (2.6, -.4, 0), (-2.6, -.4, 0)], taille, 2, "", True)
        for s in (-1, 1): tube(A, (s * 1.75, -1.1, 3.1), (s * 1.75, -1.1, 3.35), .1, lampe, 8, "near far")
    A.M = b
A.box((-r, c0 - r, 6.3), (r, c0 + r, 6.42), bois2, 2, "tb"); [A.box((x - .12, c0 - r, 6.05), (x + .12, c0 + r, 6.3), bois, 1.5, "ewb", col=False) for x in (-1.8, -.6, .6, 1.8)]
A.box((-r - .25, c0 - r - .25, TZ), (r + .25, c0 + r + .25, TZ + .3), taille, 1.2, "snwetb"); O = [(cos(pi / 8 + i * pi / 4), sin(pi / 8 + i * pi / 4)) for i in range(9)]
for (a, b), (c, d) in zip(O, O[1:]):
    A.poly([(a * 3.05, c0 + b * 3.05, TZ + .3), (c * 3.05, c0 + d * 3.05, TZ + .3), (c * 2.35, c0 + d * 2.35, TZ + 2.), (a * 2.35, c0 + b * 2.35, TZ + 2.)], ardoise, 2); A.poly([(a * 2.35, c0 + b * 2.35, TZ + 2.), (c * 2.35, c0 + d * 2.35, TZ + 2.), (0, c0, TZ + 13.)], ardoise, 2); A.bar((a * 2.36, c0 + b * 2.36, TZ + 2.), (0, c0, TZ + 13.), .06, zinc)
for x in (-1, 1):
    for y in (-1, 1): p = (x * 2.75, c0 + y * 2.75); A.box((p[0] - .3, p[1] - .3, TZ + .3), (p[0] + .3, p[1] + .3, TZ + 1.7), bloc, 2.4, "snwe"); [A.poly([(p[0] + a * .5, p[1] + b * .5, TZ + 1.7), (p[0] + c * .5, p[1] + d * .5, TZ + 1.7), (p[0], p[1], TZ + 3.6)], taille, 1.2, col=False) for (a, b), (c, d) in zip([(-1, -1), (1, -1), (1, 1), (-1, 1)], [(1, -1), (1, 1), (-1, 1), (-1, -1)])]
tube(A, (0, c0, TZ + 12.8), (0, c0, TZ + 15.2), .06, dore, 8); A.bar((-.6, c0, TZ + 14.4), (.6, c0, TZ + 14.4), .055, dore)
# inside: benches, choir, altar, pulpit, hanging lights
for y in [-7.6 + i * 1.02 for i in range(10)]:
    for x in (-2.0, 2.0): A.box((x - .95, y, .42), (x + .95, y + .4, .48), bois, 1.5); A.box((x - .95, y + .38, .48), (x + .95, y + .43, .98), bois, 1.5); [A.box((x + e - .04, y - .02, 0), (x + e + .04, y + .46, 1.04), bois2, 1.5, col=False) for e in (-.97, .97)]
for i in range(2): A.box((-3.9 + .25 * i, 7.6 + .35 * i, .16 * i - .1), (3.9 - .25 * i, 13.6, .16 * (i + 1)), dalles, 2, "snwet")
A.box((-1.3, 9.6, .32), (1.3, 10.5, 1.3), clairs, 1.2); A.box((-1.45, 9.5, 1.3), (1.45, 10.6, 1.42), taille, 1.2); A.box((-.35, 9.47, .45), (.35, 9.5, 1.2), dore, 1, "s", col=False); A.box((-1.2, 9.48, 1.43), (1.2, 10.62, 1.435), clairs, 1, "t", col=False)
A.box((-.1, 13.3, 2.4), (.1, 13.42, 6.2), bois, 1, col=False); A.box((-1., 13.3, 4.9), (1., 13.42, 5.1), bois, 1, col=False); tube(A, (0, 13.2, 3.4), (0, 13.2, 4.9), .13, clairs, 8, "near", r2=.17); [tube(A, (0, 13.2, 4.8), (s * .85, 13.22, 5.), .06, clairs, 6, "near") for s in (-1, 1)]; tube(A, (0, 13.18, 4.95), (0, 13.18, 5.25), .1, clairs, 8, "near")
for x in (-1.1, -.8, .8, 1.1): tube(A, (x, 10.2, 1.42), (x, 10.2, 1.5), .07, dore, 8, "near"); tube(A, (x, 10.2, 1.5), (x, 10.2, 1.9), .03, clairs, 6, "near"); tube(A, (x, 10.2, 1.91), (x, 10.2, 2.0), .018, flamme, 5, "near", r2=.003)
tube(A, (-2.9, 5.4, .0), (-2.9, 5.4, 1.5), .2, taille, 10, "near far", True); tube(A, (-2.9, 5.4, 1.5), (-2.9, 5.4, 2.6), .62, bois, 8, "near far", True, r2=.75); tube(A, (-2.9, 5.4, 4.), (-2.9, 5.4, 4.3), .9, bois, 8, "near far", r2=.5)
for y in (-5.5, -.7, 4.):                                                                                         # crowns of light
    A.bar((0, y, 5.2), (0, y, 10.9), .015, sombre, "near"); pts = [(.85 * cos(2 * pi * i / 12), y + .85 * sin(2 * pi * i / 12), 4.8) for i in range(13)]; [A.bar(p, q, .035, dore, "near") for p, q in zip(pts, pts[1:])]; [A.bar(p, (0, y, 5.3), .008, sombre, "near") for p in pts[::3]]; [tube(A, p, (p[0], p[1], 5.0), .03, clairs, 6, "near") for p in pts[:-1]]; [tube(A, (p[0], p[1], 5.0), (p[0], p[1], 5.1), .02, flamme, 5, "near", r2=.003) for p in pts[:-1]]
DOORS = {"eglise": [(0, -15., "s"), (9.2, 7, "e"), (-9.2, 7, "w")]}
# =============== The square ===============
A = Asset("place"); R0 = 37.2; n = 72; c = [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n + 1)]
def anneau(r0, r1, z, m, k=2.6):
    for (a, b), (d, e) in zip(c, c[1:]): A.poly([(a * r0, b * r0, z), (a * r1, b * r1, z), (d * r1, e * r1, z), (d * r0, e * r0, z)] if r0 else [(0, 0, z), (a * r1, b * r1, z), (d * r1, e * r1, z)], m, k, uv=[(p * r / k, q * r / k) for p, q, r in (((a, b, r0), (a, b, r1), (d, e, r1), (d, e, r0)) if r0 else ((0, 0, 0), (a, b, r1), (d, e, r1)))])
anneau(0, R0 - .3, 0, paves, 2.4); anneau(R0 - .3, R0, .0, taille, 1.2)
for (a, b), (d, e) in zip(c, c[1:]):                                                                              # the round of the fountain, in front of the church
    for r0, r1, m, k in ((0, 7.2, dalles, 2.2), (7.2, 7.7, taille, 1.2), (13.2, 13.7, taille, 1.2)): q = [(a * r0, b * r0), (a * r1, b * r1), (d * r1, e * r1), (d * r0, e * r0)][0 if r0 else 1:] if r0 else [(0, 0), (a * r1, b * r1), (d * r1, e * r1)]; A.poly([(x, y - 11, .012) for x, y in q], m, k, uv=[(x / k, y / k) for x, y in q], col=False)
for (a, b), (d, e) in zip(c, c[1:]): A.poly([(a * R0, b * R0, -2.2), (d * R0, e * R0, -2.2), (d * R0, e * R0, 0), (a * R0, b * R0, 0)], taille, 1.5); A.poly([(a * (R0 + .9), b * (R0 + .9), -.45), (d * (R0 + .9), e * (R0 + .9), -.45), (d * R0, e * R0, 0), (a * R0, b * R0, 0)], taille, 2, "", True)
for a in range(0, 360, 45):                                                                                       # rays of flat stones
    k = A.M; A.M = k @ T((0, -11, 0)) @ turn(a); A.poly([(7.7, -.35, .010), (13.2, -.35, .010), (13.2, .35, .010), (7.7, .35, .010)], taille, 1.2, col=False); A.M = k
# =============== Fountain ===============
A = Asset("fontaine"); n = 24; c = [(cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n + 1)]
def profil(L, m, k=1.4, layers="near far", col=False):
    for (r0, z0), (r1, z1) in zip(L, L[1:]):
        for (a, b), (d, e) in zip(c, c[1:]): A.poly([(a * r0, b * r0, z0), (d * r0, e * r0, z0), (d * r1, e * r1, z1), (a * r1, b * r1, z1)], m, k, layers, col)
profil([(4.3, -.3), (4.3, .16), (3.9, .16), (3.9, .32), (3.55, .32), (3.4, .5), (3.4, .78), (3.6, .84), (3.6, .96), (3.05, .96), (3.05, .35)], taille); profil([(3.6, 0), (3.6, .96), (2.9, .96)], taille, layers="", col=True); A.poly([(a * 3.06, b * 3.06, .74) for a, b in c[:-1]], eau, 2, col=False)
profil([(.95, .3), (.95, .9), (.7, 1.0), (.42, 1.25), (.36, 2.0), (.5, 2.2), (1.5, 2.45), (1.75, 2.7), (1.72, 2.78), (1.55, 2.76), (1.4, 2.6)], taille); A.poly([(a * 1.5, b * 1.5, 2.7) for a, b in c[:-1]], eau, 2, col=False); profil([(.3, 2.5), (.22, 3.3), (.32, 3.45), (.8, 3.62), (.9, 3.76), (.8, 3.74)], taille); A.poly([(a * .82, b * .82, 3.72) for a, b in c[:-1]], eau, 2, col=False); profil([(.2, 3.7), (.12, 4.2), (.24, 4.4), (.2, 4.62), (.02, 4.75)], bronze); A.hull((-.7, -.7, 0), (.7, .7, 4.4)); A.hull((-1.4, -1.4, 2.5), (1.4, 1.4, 2.8))
for i in range(4): a = i * pi / 2 + pi / 4; x, y = cos(a), sin(a); tube(A, (x * .8, y * .8, .7), (x * .8, y * .8, 1.2), .24, bronze, 10, "near", r2=.18); tube(A, (x * .8, y * .8, 1.2), (x * 1.15, y * 1.15, 1.32), .1, bronze, 8, "near", r2=.05)
# =============== Monument ===============
A = Asset("monument")
for i, (r, h) in enumerate(((3., .2), (2.3, .4), (1.6, .6))): A.box((-r, -r, -.5 if i == 0 else 0), (r, r, h), dalles, 2, "snwet")
A.box((-.95, -.95, .6), (.95, .95, 2.0), taille, 1.2); A.box((-1.08, -1.08, 2.), (1.08, 1.08, 2.2), taille, 1.2)
plaque = label("plaque", (512, 512), (38, 34, 26), lambda d: (d.rectangle([12, 12, 499, 499], outline=(196, 164, 84), width=6), text(d, (256, 90), "À NOS", 60, (214, 184, 104)), text(d, (256, 165), "DISPARUS", 60, (214, 184, 104)), [d.line([80, 240 + 36 * k, 432 - 40 * (k % 3), 240 + 36 * k], fill=(168, 142, 80), width=9) for k in range(6)]), .4)
for a in range(0, 360, 90):
    k = A.M; A.M = k @ turn(a); A.poly([(-.62, -.965, .8), (.62, -.965, .8), (.62, -.965, 1.85), (-.62, -.965, 1.85)], plaque, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False); A.poly([(-.72, -.72, 2.2), (.72, -.72, 2.2), (.42, -.42, 7.4), (-.42, -.42, 7.4)], taille, 1.2); A.poly([(-.42, -.42, 7.4), (.42, -.42, 7.4), (0, 0, 8.1)], taille, 1.2)
    A.box((-3.7, -3.7, -.4), (-3.45, -3.45, .85), bronze, 1); [A.bar((-3.6 + 7.2 * i / 8, -3.58, .75 - .3 * sin(pi * i / 8)), (-3.6 + 7.2 * (i + 1) / 8, -3.58, .75 - .3 * sin(pi * (i + 1) / 8)), .025, bronze, "near") for i in range(8)]; A.M = k
# =============== Bandstand ===============
A = Asset("kiosque_musique"); O = [(cos(pi / 8 + i * pi / 4), sin(pi / 8 + i * pi / 4)) for i in range(9)]; r = 3.9; blancf = pbr("Fer blanc", (.66, .68, .64), rough=.45, metal=.3)
A.poly([(a * r, b * r, .8) for a, b in O[:-1]], bois, 1.5); A.poly([(a * (r + .7), b * (r + .7), 4.3) for a, b in O[:-1]][::-1], bois2, 2, two=True)
for i, ((a, b), (d, e)) in enumerate(zip(O, O[1:])):
    A.poly([(a * r, b * r, -.6), (d * r, e * r, -.6), (d * r, e * r, .8), (a * r, b * r, .8)], bloc, 2); tube(A, (a * r * .95, b * r * .95, .8), (a * r * .95, b * r * .95, 4.2), .08, blancf, 8, "near far", True); k = 1.18
    A.poly([(a * r * k, b * r * k, 4.25), (d * r * k, e * r * k, 4.25), (d * 1.3, e * 1.3, 5.7), (a * 1.3, b * 1.3, 5.7)], zinc, 2, two=True); A.poly([(a * 1.3, b * 1.3, 5.7), (d * 1.3, e * 1.3, 5.7), (0, 0, 6.8)], zinc, 2, two=True)
    A.poly([(a * r * k, b * r * k, 4.0), (d * r * k, e * r * k, 4.0), (d * r * k, e * r * k, 4.28), (a * r * k, b * r * k, 4.28)], blancf, 2, two=True, col=False)
    if i == 5: continue                                                                                            # the way in, towards -y
    p, q = (a * r * .95, b * r * .95, .8), (d * r * .95, e * r * .95, .8); A.rail(p, q, .95, blancf, False); [A.bar((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, .85), (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, 1.72), .014, blancf, "near") for t in [j / 12 for j in range(1, 12)]]
for i in range(4): A.box((-1.2, -r * .924 - .32 * (4 - i), -.5), (1.2, -r * .924, .16 + .16 * i), taille, 1.2, "swet", col=False)
A.poly([(-1.2, -r * .924 - 1.5, 0), (1.2, -r * .924 - 1.5, 0), (1.2, -r * .924, .8), (-1.2, -r * .924, .8)], taille, 1, "", True); tube(A, (0, 0, 3.7), (0, 0, 4.2), .2, lampe, 10, "near far")
# =============== Market ===============
def raye(n, c): return label(n, (256, 256), (228, 222, 206), lambda d: [d.rectangle([k * 64, 0, k * 64 + 31, 255], fill=c) for k in range(4)], .9)
def cageot(name, back, cols, r, seed):
    g = random.Random(seed)
    def f(d):
        for _ in range(int(9000 / r)):
            x, y = g.uniform(0, 256), g.uniform(0, 256); k = g.choice(cols); s = g.uniform(.7, 1.1); u = tuple(int(v * s) for v in k); d.ellipse([x - r, y - r, x + r, y + r], fill=u, outline=tuple(int(v * .45) for v in u)); d.ellipse([x - r * .5, y - r * .6, x, y - r * .15], fill=tuple(min(255, int(v * 1.35 + 24)) for v in u))
    return label(name, (256, 256), back, f, .5)
FRUITS = [cageot("pommes", (90, 20, 14), [(190, 34, 26), (170, 60, 30), (150, 26, 20)], 13, 1), cageot("oranges", (130, 60, 10), [(226, 120, 24), (236, 140, 40)], 15, 2), cageot("salades", (30, 60, 18), [(80, 140, 44), (100, 160, 60), (60, 120, 40)], 18, 3), cageot("patates", (80, 62, 38), [(156, 122, 74), (136, 104, 62)], 12, 4), cageot("citrons", (130, 110, 20), [(226, 200, 60), (214, 186, 50)], 12, 5), cageot("aubergines", (24, 14, 34), [(60, 34, 74), (44, 26, 58)], 16, 6), cageot("tomates", (110, 20, 10), [(206, 44, 24), (220, 60, 34)], 11, 7)]
for q, (n, col) in enumerate((("etal_a", (156, 34, 28)), ("etal_b", (34, 96, 62)), ("etal_c", (34, 68, 118)))):
    A = Asset(n); toile = raye("toile " + n, col); g = random.Random(q + 2)
    for x in (-1.75, 1.75):
        for y, z in ((-1.1, 2.15), (1.1, 2.65)): A.bar((x, y, -.3), (x, y, z), .04, bois2, col=False); A.hull((x - .05, y - .05, 0), (x + .05, y + .05, z))
    A.poly([(-1.95, -1.55, 2.1), (1.95, -1.55, 2.1), (1.95, 1.25, 2.75), (-1.95, 1.25, 2.75)], toile, uv=[(0, 0), (2, 0), (2, 1), (0, 1)], two=True)
    for i in range(12): x0, x1 = -1.95 + 3.9 * i / 12, -1.95 + 3.9 * (i + 1) / 12; A.poly([(x0, -1.55, 2.1), (x0 + .05, -1.56, 1.86), ((x0 + x1) / 2, -1.57, 1.8), (x1 - .05, -1.56, 1.86), (x1, -1.55, 2.1)], toile, uv=[(i / 6, 1), (i / 6, .9), ((i + .5) / 6, .88), ((i + 1) / 6, .9), ((i + 1) / 6, 1)], two=True, col=False)
    A.hull((-1.75, -1.0, 0), (1.75, .2, .95)); A.box((-1.75, -1.0, .5), (1.75, .2, .56), bois, 1.5, col=False); A.poly([(-1.8, -1.05, .1), (1.8, -1.05, .1), (1.8, -1.05, .74), (-1.8, -1.05, .74)], bois2, 1.5, two=True, col=False)
    for i in range(5):
        for j in range(2):
            x, y, z = -1.4 + .7 * i, -.72 + .58 * j, .74 + .2 * j; f = FRUITS[(i * 2 + j * 3 + q * 2) % 7]; A.box((x - .31, y - .26, z - .18), (x + .31, y + .26, z), bois, .8, "snwe", col=False); A.poly([(x - .3, y - .25, z - .02), (x, y - .25, z + .03), (x, y, z + .1), (x - .3, y, z + .03)], f, uv=[(0, 0), (.5, 0), (.5, .5), (0, .5)], col=False); A.poly([(x, y - .25, z + .03), (x + .3, y - .25, z - .02), (x + .3, y, z + .03), (x, y, z + .1)], f, uv=[(.5, 0), (1, 0), (1, .5), (.5, .5)], col=False); A.poly([(x, y, z + .1), (x + .3, y, z + .03), (x + .3, y + .25, z - .02), (x, y + .25, z + .03)], f, uv=[(.5, .5), (1, .5), (1, 1), (.5, 1)], col=False); A.poly([(x - .3, y, z + .03), (x, y, z + .1), (x, y + .25, z + .03), (x - .3, y + .25, z - .02)], f, uv=[(0, .5), (.5, .5), (.5, 1), (0, 1)], col=False)
    for i in range(3): x = -1.2 + i * 1.1 + g.uniform(-.2, .2); A.box((x - .3, .5, 0), (x + .3, 1., .34), bois, .8)
# =============== Terrace of a café ===============
A = Asset("terrasse"); osier = pbr("Osier", tex("wood_floor_deck"), tex("wood_floor_deck", "n"), .8, (.85, .60, .36)); toile = raye("toile parasol", (150, 36, 30))
tube(A, (0, 0, .7), (0, 0, .74), .42, clairs, 18); tube(A, (0, 0, 0), (0, 0, .7), .035, sombre, 8); tube(A, (0, 0, 0), (0, 0, .05), .26, sombre, 14); A.hull((-.3, -.3, 0), (.3, .3, .74)); tube(A, (0, 0, .74), (0, 0, 2.65), .028, clairs, 8)
for i in range(8):
    a, b = [2 * pi * k / 8 for k in (i, i + 1)]; A.poly([(1.5 * cos(a), 1.5 * sin(a), 2.2), (1.5 * cos(b), 1.5 * sin(b), 2.2), (0, 0, 2.72)], toile, uv=[(i / 4, 0), ((i + 1) / 4, 0), ((i + .5) / 4, 1)], two=True, col=False); A.poly([(1.5 * cos(a), 1.5 * sin(a), 2.05), (1.5 * cos(b), 1.5 * sin(b), 2.05), (1.5 * cos(b), 1.5 * sin(b), 2.2), (1.5 * cos(a), 1.5 * sin(a), 2.2)], toile, uv=[(i / 4, 0), ((i + 1) / 4, 0), ((i + 1) / 4, .1), (i / 4, .1)], two=True, col=False)
for a in (20, 140, 262):
    k = A.M; A.M = k @ turn(a) @ T((0, -.82, 0)); A.box((-.22, -.22, .42), (.22, .22, .46), osier, .6, col=False); A.box((-.22, -.24, .46), (.22, -.2, .9), osier, .6, col=False); [A.bar((x, y, 0), (x, y, .9 if y < 0 else .44), .014, sombre, "near") for x in (-.2, .2) for y in (-.21, .2)]; A.hull((-.22, -.24, 0), (.22, .22, .5)); A.M = k
for x, y in ((.15, .1), (-.18, -.05)): tube(A, (x, y, .74), (x, y, .83), .035, clairs, 8, "near", r2=.045)
# =============== Flower box with a clipped bush ===============
A = Asset("bac_fleurs"); fleurs = cageot("fleurs", (26, 48, 16), [(196, 40, 60), (226, 180, 60), (220, 210, 200), (60, 110, 36), (50, 96, 30), (70, 120, 40)], 9, 9); A.box((-1.1, -.42, -.2), (1.1, .42, .55), taille, 1.2, "snwe"); A.box((-1.16, -.48, .5), (1.16, .48, .6), taille, 1.2, col=False); g = random.Random(3)
for i in range(9):
    x = -.96 + .24 * i; tube(A, (x, g.uniform(-.1, .1), .5), (x, 0, .78 + g.uniform(0, .16)), .3, fleurs, 8, "near far", metres=.5, r2=.12)
A.hull((-1.1, -.42, 0), (1.1, .42, .8))
# =============== The shop: an armoured kiosk, open in front, lit inside ===============
def fanion(t):
    """The flag of the shops: a crate under a parachute, cream on worn orange, with the folds of the cloth."""
    c, f = (228, 214, 182), (58, 34, 14)
    for x in range(512): k = .80 + .20 * math.sin(x * .031 + .6) + .06 * math.sin(x * .083); t.line([(x, 0), (x, 372)], fill=tuple(int(v * k) for v in (176, 84, 24)))
    t.rectangle([14, 14, 497, 357], outline=c, width=7); t.pieslice([146, 50, 366, 270], 180, 360, fill=c)
    for i in range(4): t.pieslice([146 + 55 * i, 143, 201 + 55 * i, 177], 180, 360, fill=(170, 84, 26))
    for i in range(5): t.line([(148 + 54 * i, 160), (238 + 9 * i, 250)], fill=c, width=5)
    t.rectangle([214, 248, 298, 318], fill=c); t.rectangle([222, 256, 290, 310], outline=f, width=5); t.line([(222, 283), (290, 283)], fill=f, width=5); t.line([(256, 256), (256, 310)], fill=f, width=5)
drapeau = label("drapeau boutique", (512, 372), (176, 84, 24), fanion, .92)
A = Asset("shop"); w, d, H = 3.1, 1.9, 3.05; A.M = T((0, 0, .14)); titre = label("titre boutique", (1024, 160), (16, 18, 14), lambda t: (text(t, (512, 84), "RAVITAILLEMENT", 96, (255, 168, 40)),), .4)
A.box((-w - .35, -d - .9, -1.), (w + .35, d + .3, 0), beton, 2.5, "snwet"); A.poly([(-w - .35, -d - 1.6, -.2), (w + .35, -d - 1.6, -.2), (w + .35, -d - .9, 0), (-w - .35, -d - .9, 0)], beton, 2.5)
for x in (-w, w): s = 1 if x > 0 else -1; A.box((min(x, x - s * .14), -d, 0), (max(x, x - s * .14), d, H), armee, 2, "snwe"); [A.box((x + s * .02 - .03, y - .05, 0), (x + s * .02 + .03, y + .05, H), sombre, 1, "snwe", col=False) for y in (-1.5, -.5, .5, 1.5)]
A.box((-w, d - .14, 0), (w, d, H), armee, 2, "snwe"); A.box((-w + .14, d - .16, .9), (w - .14, d - .14, H), clairs, 2, "s", col=False); A.box((-w + .14, -d, 0), (w - .14, d - .14, .012), sol_m := pbr("Sol galerie", tex("granite_tile_03"), tex("granite_tile_03", "n"), .45, (1.25, 1.2, 1.12)), 2, "t", col=False)
A.box((-w - .2, -d - .75, H), (w + .2, d + .1, H + .22), armee, 2, "snwetb"); A.box((-w + .14, -d, H - .02), (w - .14, d - .14, H), clairs, 2, "b", col=False); [A.box((x - .9, y - .06, H - .07), (x + .9, y + .06, H - .02), lampe, 1, "snweb", col=False) for x in (-1.6, 1.6) for y in (-.7, .7)]
A.box((-w - .2, -d - .8, H + .22), (w + .2, -d - .68, H + .98), sombre, 1); A.poly([(-w + .1, -d - .81, H + .3), (w - .1, -d - .81, H + .3), (w - .1, -d - .81, H + .9), (-w + .1, -d - .81, H + .9)], titre, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
for z in (H + .235, H + .965): A.box((-w - .2, -d - .83, z - .015), (w + .2, -d - .8, z + .015), lueur, 1, "swetb", col=False)
A.box((-w - .22, -d - .78, .02), (-w - .19, -d - .74, .02), sombre, 1, col=False)
A.box((-w + .5, -d - .1, 0), (w - .5, -d + .55, .92), sombre, 1.5); A.box((-w + .42, -d - .2, .92), (w - .42, -d + .62, 1.0), clairs, 1.5); A.box((-w + .5, -d - .115, .12), (w - .5, -d - .1, .15), lueur, 1, "swetb", col=False); A.box((-w + .5, -d - .115, .78), (w - .5, -d - .1, .81), lueur, 1, "swetb", col=False); A.poly([(-1.6, -d - .118, .2), (1.6, -d - .118, .2), (1.6, -d - .118, .72), (-1.6, -d - .118, .72)], label("tarifs", (1024, 166), (22, 26, 18), lambda t: (text(t, (512, 58), "ARMES · PLAQUES · MUNITIONS", 44, (222, 216, 194)), text(t, (512, 120), "OUVERT", 40, (110, 210, 90))), .5), uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
grid = pbr("Panneau perfore", (.17, .18, .17), rough=.5, metal=.4); A.box((-w + .3, d - .22, .95), (w - .3, d - .16, 2.85), grid, 1, "swetb", col=False); [A.box((-w + .3, d - .225, 1.05 + .1 * k), (w - .3, d - .22, 1.055 + .1 * k), noir, 1, "s", col=False) for k in range(18)]
for z in (.42, .86): A.box((-w + .2, d - .75, z), (w - .2, d - .16, z + .04), sombre, 1)
for x in (-w + .2, 0, w - .24): A.box((x, d - .75, 0), (x + .04, d - .16, .9), sombre, 1, col=False)
A.hull((-w + .2, d - .75, 0), (w - .2, d, H)); A.box((1.5, -d + .1, 1.), (1.95, -d + .14, 1.36), noir, 1); A.poly([(1.53, -d + .145, 1.03), (1.92, -d + .145, 1.03), (1.92, -d + .145, 1.33), (1.53, -d + .145, 1.33)][::-1], lueur, 1, col=False)
def can(m, x, y, z, s=1., a=0.):
    k = A.M; A.M = k @ T((x, y, z)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(s, 4); A.box((-.15, -.075, 0), (.15, .075, .16), vert, .8, "ewtb", col=False)
    for y0, n in ((-.075, 1), (.075, -1)): A.poly([(-.15 * n, y0, 0), (.15 * n, y0, 0), (.15 * n, y0, .16), (-.15 * n, y0, .16)], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
    A.box((-.156, -.081, .16), (.156, .081, .19), vert, .8, col=False); A.bar((-.07, 0, .215), (.07, 0, .215), .008, acier); A.M = k
CAN = [label("mun" + c, (256, 136), (62, 70, 44), lambda t, a=a, u=u: (text(t, (128, 50), a, 44, (226, 190, 70)), text(t, (128, 100), u, 22, (214, 208, 186)))) for c, a, u in (("556", "5.56", "CARTOUCHES"), ("762", "7.62", "CARTOUCHES"), ("9", "9 MM", "CARTOUCHES"))]; g = random.Random(3)
for z in (.46, .9):
    x = -w + .5
    while x < w - .4: can(CAN[g.randrange(3)], x, d - .5, z, 1.1, g.uniform(-.1, .1)); x += g.choice((.36, .37, .74))
for s in (-1, 1): A.box((s * (w + .6) - .3, -d - .2, -.1), (s * (w + .6) + .3, -d + .5, .55), vert, 1); A.box((s * (w + .6) - .32, -d - .22, .55), (s * (w + .6) + .32, -d + .52, .62), vert, 1); A.bar((s * (w + .1), -d - .7, H + .9), (s * (w + .1), -d - .7, H + 2.6), .03, clairs); A.poly([(s * (w + .1), -d - .7, H + 1.8), (s * (w + .1) + s * 1.1, -d - .62, H + 1.75), (s * (w + .1) + s * 1.1, -d - .62, H + 2.5), (s * (w + .1), -d - .7, H + 2.55)], drapeau, 1, two=True, col=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
write("village", 512); json.dump({**json.load(open(OUT + "/portes.json")), **DOORS}, open(OUT + "/portes.json", "w"))
