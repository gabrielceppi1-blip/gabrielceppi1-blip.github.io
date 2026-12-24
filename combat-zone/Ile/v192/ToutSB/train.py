"""The railway: rails, bridge, tunnels, crossing lights, and the train. python train.py <models> <textures> <out> <sketchfab folder> <ile folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importer import *
import voie
J = json.load(open(sys.argv[5] + "/terrain.json")); PL = json.load(open(os.path.join(HERE, "..", "Plan", "plan3.json"))); H_ = np.load(sys.argv[5] + "/champs.npz")["H"]
def ground(x, y): c, r = x + 448, 448 - y; i, j = int(r), int(c); a, b = r - i, c - j; return float((H_[i, j] * (1 - b) + H_[i, j + 1] * b) * (1 - a) + (H_[i + 1, j] * (1 - b) + H_[i + 1, j + 1] * b) * a)
V = voie.Track(J); RAIL, d, at, side, CROSS = V.R, V.d, V.at, V.side, V.cross; print("PASSAGES", CROSS); B0, B1 = V.bridge(ground, J); B0 -= .6; B1 += .6; print("PONT", B0, B1)
gravier = pbr("Ballast", tex("gravel_floor_02"), tex("gravel_floor_02", "n"), .97, (.70, .66, .62)); bois = mat("Traverses", "worn_planks", (.42, .34, .28)); fer = mat("Fer du rail", "rusty_metal_02", (.62, .50, .44), .5, .6); pont = mat("Fer du pont", "green_metal_rust", (.17, .215, .18)); platelage = mat("Platelage", "worn_planks", (.50, .45, .38)); boulon = pbr("Boulons", (.05, .045, .042), rough=.6, metal=.5); beton = mat("Beton tunnel", "concrete_wall_008", (.80, .78, .74)); herbe = pbr("Herbe du tunnel", tex("leafy_grass"), None, .95, (.62, .78, .42)); plancher = mat("Plancher wagon", "worn_planks", (.66, .60, .52)); nuit = pbr("Noir du tunnel", (0, 0, 0), rough=1.)
EFFACE.update({"train_loco material": [("copie", .428, .905, .464, .925, 0, .045), ("copie", .682, .905, .716, .925, 0, .05)]})
# ---------- The track, in pieces ----------
VOIE = []; PART = 48.; up = np.array((0, 0, 1)); GRAINS = [(.518, .598), (.842, .908), (.918, .992), (.012, .112), (.518, .598), (.842, .908)]
def gravel(s):
    """The bed: how wide and how high. Fuller at the crossings, held between the girders on the bridge."""
    k = V.ballast(s); xt, zt, xo = 1.6 + .5 * k, .10 + .15 * k, 2.5 + .5 * k
    return (2.66, -.30, 2.62, .06) if B0 < s < B1 else (xo, -.35, xt, zt)
def lane(a, b, c, m, G, n=0):
    """One plank along the rails, cut along both edges of the road."""
    (a0, a1), (b0, b1) = V.edges(c, a), V.edges(c, b); N_ = max(2, int(math.ceil((max(a1, b1) - min(a0, b0)) / 1.2))); u0, u1 = G.choice(GRAINS); w = G.random(); z = voie.TOP - G.random() * .006
    P = [((a0 + (a1 - a0) * i / N_), (b0 + (b1 - b0) * i / N_)) for i in range(N_ + 1)]; Q = [(at(p) + side(p) * a + up * z, at(q) + side(q) * b + up * z) for p, q in P]
    for i in range(N_):
        (k, l), (m_, n_) = Q[i], Q[i + 1]; v0, v1 = [w + (P[j][0] - a0) / 2.4 for j in (i, i + 1)]; A.poly([l, k, m_, n_], m, 1., "near far", True, uv=[(u1, v0), (u0, v0), (u0, v1), (u1, v1)])
    for (k, l), e in ((Q[0], 1), (Q[-1], -1)): f = [k - up * .10, l - up * .10, l, k]; A.poly(f if e < 0 else f[::-1], m, .3, "near far", False, two=True)
    for i, (p, q) in enumerate(P):                 # heads of the bolts
        if i in (0, N_) or n % 2 == i % 2:
            o = .14 if i == 0 else -.14 if i == N_ else 0; r = (p + q) / 2 + o; h = at(r) + side(r) * (a + b) / 2 + up * (z + .003); t = side(r) * .026; f = np.array((t[1], -t[0], 0)); A.poly([h - t - f, h - t + f, h + t + f, h + t - f][::-1], boulon, .4, "near", False)
for n in range(int(math.ceil(d[-1] / PART))):
    a, b = n * PART, min(d[-1], (n + 1) * PART); c = at((a + b) / 2); A = Asset(f"voie{n}"); VOIE.append([f"voie{n}", *[round(float(v), 2) for v in c]]); A.M = T(tuple(-c)); S_ = np.linspace(a, b, max(2, int((b - a) / 2) + 1))
    more = [q[2] + k for q in CROSS for k in np.arange(-10, 10.1, .5)] + [B0 - .8, B0, B0 + .01, B1 - .01, B1, B1 + .8]; S_ = np.array(sorted(set(S_.round(3)) | {round(float(k), 3) for k in more if a < k < b}))
    P_ = [(at(s), side(s)) for s in S_]
    for (p, v), (q, w), s, e_ in zip(P_, P_[1:], S_, S_[1:]):
        (o0, l0, t0, h0), (o1, l1, t1, h1) = gravel(s), gravel(e_)
        for (x0, z0, x1, z1), (x2, z2, x3, z3) in zip(((o0, l0, t0, h0), (t0, h0, -t0, h0), (-t0, h0, -o0, l0)), ((o1, l1, t1, h1), (t1, h1, -t1, h1), (-t1, h1, -o1, l1))): A.poly([p + v * x0 + up * z0, p + v * x1 + up * z1, q + w * x3 + up * z3, q + w * x2 + up * z2], gravier, 2.2, "near far", True, uv=[(x0 / 2.2, s / 2.2), (x1 / 2.2, s / 2.2), (x3 / 2.2, e_ / 2.2), (x2 / 2.2, e_ / 2.2)])
        for e in (-.76, .76):
            f = lambda o, z: (p + v * (e + o) + up * z, q + w * (e + o) + up * z)
            for (o0, z0), (o1, z1) in (((.075, .17), (.075, .33)), ((.075, .33), (-.075, .33)), ((-.075, .33), (-.075, .17))): (m0, m1), (k0, k1) = f(o0, z0), f(o1, z1); A.poly([m0, k0, k1, m1], fer, 1.2, "near far", False)
    M0 = A.M
    for s in np.arange(a + .3, b, .62):
        if V.ballast(s) > .75: continue
        c_, v = at(s), side(s); A.M = M0 @ T(tuple(c_)) @ turn(math.degrees(math.atan2(v[1], v[0]))); A.box((-1.28, -.12, .02), (1.28, .12, .18), bois, 1.6, "snwet", "near", False)
    A.M = M0
    for q in CROSS:                               # the deck: level with the rails and with the road, no wider than it
        if not a <= q[2] < b: continue
        G = random.Random(int(q[2])); I_ = [-.675, -.405, -.135, .135, .405, .675]; O_ = [.845, 1.08, 1.315, 1.55, 1.785, voie.DECK]
        for k, (x0, x1) in enumerate(list(zip(I_, I_[1:])) + [(e * x, e * y) for e in (-1, 1) for x, y in zip(O_, O_[1:])]): lane(min(x0, x1) + .006, max(x0, x1) - .006, q, platelage, G, k)
        for e in (-1, 1):                         # a small slope down to the tar
            x0, x1 = e * voie.DECK, e * (voie.DECK + .16); (a0, a1), (b0, b1) = V.edges(q, x0), V.edges(q, x1); K = 6
            for i in range(K): j, l = i / K, (i + 1) / K; k = [a0 + (a1 - a0) * j, b0 + (b1 - b0) * j, b0 + (b1 - b0) * l, a0 + (a1 - a0) * l]; P = [at(k[0]) + side(k[0]) * x0 + up * voie.TOP, at(k[1]) + side(k[1]) * x1 + up * .255, at(k[2]) + side(k[2]) * x1 + up * .255, at(k[3]) + side(k[3]) * x0 + up * voie.TOP]; A.poly(P if e < 0 else P[::-1], platelage, 1., "near far", True, uv=[(.93, k[0] / 2.4), (.99, k[1] / 2.4), (.99, k[2] / 2.4), (.93, k[3] / 2.4)])
    A.M = Matrix()
# ---------- The bridge over the river: three straight spans on stone piers, each turned along the track ----------
N_ = 3; K_ = np.linspace(B0, B1, N_ + 1); c = at((B0 + B1) / 2); PONT = [round(float(v), 3) for v in c] + [0]; A = Asset("pont_rail"); GX, G0, G1 = 2.74, -1.12, .62; C_ = T(tuple(-np.array(PONT[:3])))
def cadre(p, a): return C_ @ T((float(p[0]), float(p[1]), float(p[2]))) @ turn(a)
for i, (s0, s1) in enumerate(zip(K_, K_[1:])):
    p, q = at(s0), at(s1); m = (p + q) / 2; L = float(np.hypot(*(q - p)[:2])) / 2 - .03; ang = math.degrees(math.atan2((q - p)[1], (q - p)[0])); mid = at((s0 + s1) / 2); m[:2] = m[:2] * .5 + mid[:2] * .5; A.M = cadre(m, ang)      # x along the span, y to the left
    A.box((-L, -GX, -.42), (L, GX, -.31), pont, 1.8)
    for e in (-1, 1):
        y = e * GX; A.box((-L, y - .02, G0), (L, y + .02, G1), pont, 1.8, "sn"); A.hull((-L, y - .05, G0), (L, y + .05, G1))
        for z in (G0, G1): A.box((-L, y - .17, z - .025), (L, y + .17, z + .025), pont, 1.8, "snwetb", "near far", z == G1)
        for x in np.linspace(-L + .06, L - .06, 9): A.box((x - .02, y - .15, G0), (x + .02, y + .15, G1), pont, 1.4, "we", "near far", False); A.box((x - .02, y + e * .15 - .006, G0), (x + .02, y + e * .15 + .006, G1), pont, 1.4, "sn", "near", False)
        for x in np.linspace(-L + .3, L - .3, int(2 * L / .22)): [A.box((x - .018, y + e * .165 - .018, z - .012), (x + .018, y + e * .165 + .018, z + .036), pont, .4, "snwet", "near", False) for z in (G1,)]      # rivets
        for x in np.linspace(-L + .1, L - .1, 5): A.bar((x, y, G1), (x, y, 1.42), .024, pont, "near far")
        for z in (1.02, 1.42): A.bar((-L, y, z), (L, y, z), .022, pont, "near far")
        A.hull((-L, y - .03, G1), (L, y + .03, 1.42))
    for x in np.linspace(-L + .4, L - .4, 6): A.box((x - .07, -GX, -.86), (x + .07, GX, -.42), pont, 1.8, "wetb", "near far", False)
    for x in (-L + .5, L - .5): [A.box((x - .28, e * GX - .24, G0 - .20), (x + .28, e * GX + .24, G0 - .025), rouille, 1., "snwetb", "near far", False) for e in (-1, 1)]      # what it rests on
def tour(R0, R1, z0, z1, m, metres=1.9):
    """A pier with pointed ends against the water, narrower at the top."""
    F = lambda r, z: [(-r[0], -r[1], z), (0, -r[1] - r[0] * 1.15, z), (r[0], -r[1], z), (r[0], r[1], z), (0, r[1] + r[0] * 1.15, z), (-r[0], r[1], z)]; P, Q = F(R0, z0), F(R1, z1); u = 0
    for i in range(6): j = (i + 1) % 6; w = math.dist(P[i], P[j]); A.poly([P[i], P[j], Q[j], Q[i]], m, metres, uv=[(u / metres, z0 / metres), ((u + w) / metres, z0 / metres), ((u + w) / metres, z1 / metres), (u / metres, z1 / metres)]); u += w
    A.poly(Q, m, metres)
for k in K_[1:-1]:
    p, v = at(k), side(k); a = math.degrees(math.atan2(v[1], v[0])) - 90; g = min(ground(p[0] + v[0] * u, p[1] + v[1] * u) for u in (-3.6, 0, 3.6)) - p[2] - 1.; A.M = cadre(p, a)
    tour((1.06, 3.15), (1.06, 3.15), g - .3, -p[2] + .22, taille); tour((.98, 3.05), (.74, 2.95), -p[2] + .22, -1.72, pierre); tour((.92, 3.12), (.92, 3.12), -1.72, G0 - .20, taille)
for k, e in ((K_[0], -1), (K_[-1], 1)):          # the banks: a wall across, two wings that hold the earth
    p, v = at(k), side(k); a = math.degrees(math.atan2(v[1], v[0])) - 90; w = at(k + e * 2.6); g = min(ground(*(at(k - e * o)[:2] + v[:2] * u)) for o in (0, 1.2) for u in (-3.4, 0, 3.4)) - p[2] - 1.2; A.M = cadre(p, a)
    X = lambda x0, x1: (min(e * x0, e * x1), max(e * x0, e * x1)); (x0, x1), (y0, y1) = X(-.55, .5), X(0, 0)
    A.box((x0, -3.2, g), (x1, 3.2, G0 - .20), pierre, 1.9); (x0, x1) = X(.02, .5); A.box((x0, -3.2, G0 - .20), (x1, 3.2, -.33), pierre, 1.9)
    for f in (-1, 1):
        O = [k + e * o for o in (.02, 1.1, 2.2, 3.3)]
        for o0, o1 in zip(O, O[1:]):
            for w0, w1, z0, z1, m in ((2.68, 3.2, g, .50, pierre), (2.62, 3.27, .50, .66, taille)):
                Q = [at(o) + side(o) * f * w for o, w in ((o0, w0), (o1, w0), (o1, w1), (o0, w1))]; Q = Q if e * f > 0 else Q[::-1]; lo, hi = [[q + up * z for q in Q] for z in (z0, z1)]; A.M = C_
                A.poly(hi, m, 1.6)
                for i in range(4):
                    j = (i + 1) % 4; along = math.dist(lo[i][:2], lo[j][:2]) > .8
                    if along or (o1 == O[-1] if abs(math.dist(((lo[i] + lo[j]) / 2)[:2], at(o1)[:2])) < abs(math.dist(((lo[i] + lo[j]) / 2)[:2], at(o0)[:2])) else o0 == O[0]): A.poly([lo[i], lo[j], hi[j], hi[i]], m, 1.9)
A.M = Matrix()
# ---------- A tunnel: the opening at 0, going in towards +y ----------
lampe = pbr("Lampe tunnel", (4., 2.6, 1.2), rough=.5); A = Asset("tunnel"); R_, Hw = 2.75, 3.1; arc = [(-R_, 0)] + [(-R_ * math.cos(t), Hw + 2.5 * math.sin(t)) for t in np.linspace(0, math.pi, 15)] + [(R_, 0)]
for (x0, z0), (x1, z1) in zip(arc, arc[1:]): A.poly([(x0, 0, z0), (x0, 18.2, z0), (x1, 18.2, z1), (x1, 0, z1)], beton, 3.); A.poly([(x0, -.35, z0), (x0, 0, z0), (x1, 0, z1), (x1, -.35, z1)], taille, 1.4)
def face(y, X_, Z_, m, flip=1):                  # a wall with the arch cut out
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        if x1 - x0 > 1e-6: A.poly([(x0, y, z0), (x1, y, z1), (x1, y, Z_), (x0, y, Z_)], m, 1.8, uv=[(x0 / 1.8, z0 / 1.8), (x1 / 1.8, z1 / 1.8), (x1 / 1.8, Z_ / 1.8), (x0 / 1.8, Z_ / 1.8)])
    A.poly([(-X_, y, -1.5), (-R_, y, -1.5), (-R_, y, Z_), (-X_, y, Z_)], m, 1.8); A.poly([(R_, y, -1.5), (X_, y, -1.5), (X_, y, Z_), (R_, y, Z_)], m, 1.8)
face(-.35, 8.4, 7.1, pierre); A.box((-8.8, -.55, 7.1), (8.8, .9, 7.5), taille, 2.); [A.box((e * 8.4 - .4, -.55, -1.5), (e * 8.4 + .4, .9, 7.9), taille, 2.) for e in (-1, 1)]
for t in np.linspace(.12, math.pi - .12, 13): A.M = T((-2.98 * math.cos(t), -.42, Hw + 2.72 * math.sin(t))) @ Matrix.Rotation(t - math.pi / 2, 4, "Y"); A.box((-.3, -.12, -.3), (.3, .1, .3), taille, 1., col=False)
A.M = Matrix(); A.box((-4.6, .5, 6.45), (4.6, 18.6, 6.85), herbe, 3.7, "tb"); A.poly([(R_ + .2, 18, -.2), (-R_ - .2, 18, -.2), (-R_ - .2, 18, 6.4), (R_ + .2, 18, 6.4)], nuit, 3., two=True); A.poly([(-R_, 0, .02), (R_, 0, .02), (R_, 18.2, .02), (-R_, 18.2, .02)], gravier, 2.2)
for y in (4, 9, 14): A.box((-2.6, y - .3, 3.4), (-2.5, y + .3, 3.55), lampe, 1., col=False)
# ---------- Crossing lights ----------
galva = mat("Acier galvanise", "green_metal_rust", (.25, .27, .28), .7); coffret = mat("Coffret du passage", "green_metal_rust", (.20, .26, .20)); mat_noir = pbr("Noir des feux", (.012, .012, .013), rough=.55); verre_rouge = pbr("Verre rouge eteint", (.16, .012, .010), rough=.18); emaille = pbr("Email blanc", (.72, .72, .68), rough=.45); emaille_rouge = pbr("Email rouge", (.42, .035, .025), rough=.45)
def peinture(m):
    """Its paint: a galvanised mast, black lamps with red glass, a grey-green box."""
    k = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None); c = k and k.inputs["Base Color"].default_value[:3]; w = m.name.split(".")[0]; print("PEINTURE", m.name, [round(v, 2) for v in c or ()], k and round(k.inputs["Metallic"].default_value, 2))
    if w == "lens" or k and k.inputs["Base Color"].links: return verre_rouge
    if w in ("backplate", "inner_visor", "visor", "crossing_lamp_housing") or c and max(c) < .1: return mat_noir
    return coffret if w == "Material" and abs(k.inputs["Metallic"].default_value - .91) < .012 else mat_noir if w == "bolt" else galva
A = modele("feu_passage", "88502dcb", 1., 0, 6000, 500, lambda o: "Cube.040" not in o.name or "001" in o.data.materials[0].name, 512, "box", mats=peinture)
A.box((-.055, .17, 3.6), (.055, .28, 4.28), galva, 1., col=False)
for t, y in ((38, .150), (-38, .135)):              # the cross of the crossings
    A.M = T((0, y, 3.93)) @ Matrix.Rotation(math.radians(t), 4, "Y"); A.box((-.66, -.012, -.10), (.66, .012, .10), emaille_rouge, 1., "snwetb", col=False); A.box((-.62, -.016, -.062), (.62, -.012, .062), emaille, 1., "s", col=False)
A.M = Matrix()
# ---------- The train: the middle at the origin, the front towards +y, wheels on the rail ----------
Z0 = .33
def wagon(A): A.M = Matrix(); return A
L = ready("54b78d37"); s = 13.2 / 7791.5; A = modele("train_loco", L, s, 0, 30000, 3200, None, 2048, None, at_=T((0, 0, Z0))); A.M = T((0, 0, Z0)); A.hull((-1.42, -6.3, .55), (1.42, 6.3, 1.45)); A.hull((-1.05, -6.0, 1.45), (1.05, 6.0, 3.7)); wagon(A)
def bogies(name, f=None): A = modele(name, WL, 1., 0, 17000, 1500, lambda o: "Wagon_0" in o.name, 1024, None, at_=T((0, 0, Z0)), mats=lambda m: SEEN.get("train_citerne Wagon")); A.M = T((0, 0, Z0)); A.box((-1.42, -5.7, 1.14), (1.42, 5.7, 1.30), plancher, 2.); A.hull((-1.3, -5.8, .35), (1.3, 5.8, 1.14)); [A.box((e * 1.42 - .05, -5.7, 1.0), (e * 1.42 + .05, 5.7, 1.32), acier, 1., col=False) for e in (-1, 1)]; return A
def stakes(A, planks=True):
    for e in (-1, 1):
        for y in np.linspace(-5.3, 5.3, 6): A.box((e * 1.36 - .05, y - .05, 1.3), (e * 1.36 + .05, y + .05, 1.95), acier, 1., col=False)
        if not planks: continue
        A.box((e * 1.36 - .03, -5.3, 1.62), (e * 1.36 + .03, 5.3, 1.78), bois, 1.4); A.hull((e * 1.36 - .05, -5.3, 1.3), (e * 1.36 + .05, 5.3, 1.8))
WL = ready("dda4e35b"); A = modele("train_citerne", WL, 1., 0, 24000, 2400, None, 1024, None, at_=T((0, 0, Z0))); A.M = T((0, 0, Z0)); A.hull((-1.35, -5.9, .35), (1.35, 5.9, 1.3)); A.hull((-1.25, -5.2, 1.3), (1.25, 5.2, 3.72)); wagon(A)
A = modele("train_couvert", "ca2084ce", 1.12, 0, 27000, 1800, None, 1024, None, at_=T((0, 0, Z0))); A.M = T((0, 0, Z0)); w, h0, h1, g = 1.66, 1.42, 4.72, 1.05
A.hull((-w, -4.3, .4), (w, 4.6, h0)); A.hull((-w, -4.3, h1), (w, 4.6, h1 + .12)); [A.hull((-w, y - .06, h0), (w, y + .06, h1)) for y in (-4.25, 4.55)]
print("COUVERT", A.size); [(A.hull((e * w - .06, -4.3, h0), (e * w + .06, -g + .1, h1)), A.hull((e * w - .06, g + .1, h0), (e * w + .06, 4.6, h1))) for e in (-1, 1)]; wagon(A)
A = bogies("train_plat"); stakes(A, False); wagon(A)
caisse = pbr("Caisse du train", tex("worn_planks"), tex("worn_planks", "n"), .9, (.60, .62, .44))
A = bogies("train_caisses"); stakes(A)
for x, y, z, k in ((-.62, 3.9, 0, 1.15), (.66, 4.1, 0, 1.05), (-.5, 2.5, 0, 1.25), (-.55, 3.3, 1.18, 1.), (.75, -3.4, 0, 1.1), (-.7, -4.2, 0, 1.2), (.6, -4.7, 0, 1.0)): A.box((x - k / 2, y - k / 2, 1.3 + z), (x + k / 2, y + k / 2, 1.3 + z + k * .92), caisse, 1.2); [A.box((x - k / 2 - .02, y + e * k * .42 - .05, 1.3 + z), (x + k / 2 + .02, y + e * k * .42 + .05, 1.32 + z + k * .92), acier, 1., "swet", "near", False) for e in (-1, 1)]
wagon(A)
A = bogies("train_auto"); A.M = Matrix()
L = ready("d3a85af5"); lo, hi = box_of(L); k = 5.3 / max((hi - lo)[:2]); modele("train_auto", L, k, 90 if (hi - lo)[0] > (hi - lo)[1] else 0, 14000, 900, None, 1024, None, at_=T((0, 1.6, Z0 + 1.3)), A=A); A.M = T((0, 1.6, Z0 + 1.3)); A.hull((-1.0, -2.6, 0), (1.0, 2.6, 1.0)); A.hull((-.85, -2.4, 1.0), (.85, .9, 1.8)); wagon(A)
write("train", 1024)
json.dump(dict(voie=VOIE, pont=PONT, passages=[q[:4] for q in CROSS], rail=[[round(float(v), 3) for v in at(s)] for s in np.arange(0, d[-1], 1.)], tunnels=PL["tunnel"]), open(OUT + "/rail.json", "w"))
