"""The railway: rails, bridge, tunnels, crossing lights, and the train. python train.py <models> <textures> <out> <sketchfab folder> <ile folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importer import *
J = json.load(open(sys.argv[5] + "/terrain.json")); RAIL = np.array(J["rail"]); PL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan", "plan3.json")))
gravier = pbr("Ballast", tex("gravel_floor_02"), tex("gravel_floor_02", "n"), .97, (.70, .66, .62)); bois = mat("Traverses", "worn_planks", (.42, .34, .28)); fer = mat("Fer du rail", "rusty_metal_02", (.62, .50, .44), .5, .6); pont = mat("Fer du pont", "green_metal_rust", (.34, .40, .40)); beton = mat("Beton tunnel", "concrete_wall_008", (.80, .78, .74)); herbe = pbr("Herbe du tunnel", tex("leafy_grass"), None, .95, (.62, .78, .42)); plancher = mat("Plancher wagon", "worn_planks", (.66, .60, .52)); nuit = pbr("Noir du tunnel", (0, 0, 0), rough=1.)
d = np.r_[0, np.cumsum(np.hypot(*np.diff(RAIL[:, :2], axis=0).T))]
def at(s): return np.array([np.interp(s, d, RAIL[:, i]) for i in range(3)])
def side(s): a, b = at(s - .8), at(s + .8); t = (b - a)[:2]; t /= np.linalg.norm(t); return np.array((-t[1], t[0], 0))
CROSS = []                                        # where a road goes over
for r in J["roads"]:
    r = np.array(r)
    for i in range(len(r) - 1):
        k = np.hypot(*(RAIL[:, :2] - r[i, :2]).T)
        if k.min() < 1.6 and all(math.hypot(r[i, 0] - q[0], r[i, 1] - q[1]) > 9 for q in CROSS): t = r[i + 1] - r[i]; CROSS.append((float(r[i, 0]), float(r[i, 1]), float(d[k.argmin()]), math.degrees(math.atan2(t[1], t[0]))))
print("PASSAGES", CROSS)
EFFACE.update({"train_loco material": [("copie", .428, .905, .464, .925, 0, .045), ("copie", .682, .905, .716, .925, 0, .05)]})
# ---------- The track, in pieces ----------
VOIE = []; PART = 48.
for n in range(int(math.ceil(d[-1] / PART))):
    a, b = n * PART, min(d[-1], (n + 1) * PART); c = at((a + b) / 2); A = Asset(f"voie{n}"); VOIE.append([f"voie{n}", *[round(float(v), 2) for v in c]]); A.M = T(tuple(-c)); S_ = np.linspace(a, b, max(2, int((b - a) / 2) + 1))
    P_ = [(at(s), side(s)) for s in S_]; up = np.array((0, 0, 1))
    for (p, v), (q, w), s in zip(P_, P_[1:], S_):
        for x0, z0, x1, z1 in ((2.5, -.35, 1.6, .10), (1.6, .10, -1.6, .10), (-1.6, .10, -2.5, -.35)): A.poly([p + v * x0 + up * z0, p + v * x1 + up * z1, q + w * x1 + up * z1, q + w * x0 + up * z0], gravier, 2.2, "near far", True, uv=[(x0 / 2.2, s / 2.2), (x1 / 2.2, s / 2.2), (x1 / 2.2, (s + 2) / 2.2), (x0 / 2.2, (s + 2) / 2.2)])
        for e in (-.76, .76):
            f = lambda o, z: (p + v * (e + o) + up * z, q + w * (e + o) + up * z)
            for (o0, z0), (o1, z1) in (((.075, .17), (.075, .33)), ((.075, .33), (-.075, .33)), ((-.075, .33), (-.075, .17))): (m0, m1), (k0, k1) = f(o0, z0), f(o1, z1); A.poly([m0, k0, k1, m1], fer, 1.2, "near far", False)
    M0 = A.M
    for s in np.arange(a + .3, b, .62):
        c_, v = at(s), side(s); A.M = M0 @ T(tuple(c_)) @ turn(math.degrees(math.atan2(v[1], v[0]))); A.box((-1.28, -.12, .02), (1.28, .12, .18), bois, 1.6, "snwet", "near", False)
    for X, Y, s, g in CROSS:                      # planks between the rails, sloped at both ends
        if a <= s < b:
            c_, v = at(s), side(s); A.M = M0 @ T((X, Y, c_[2])) @ turn(g); W = 3.6
            A.box((-1.9, -W, .05), (1.9, W, .315), bois, 1.8, "snt")
            for e in (-1, 1): L = [(e * 3.1, -W * e, .0), (e * 3.1, W * e, .0), (e * 1.9, W * e, .315), (e * 1.9, -W * e, .315)]; A.poly(L, bois, 1.8)
    A.M = Matrix()
# ---------- The bridge over the river ----------
riv = [i for i, b in enumerate(J["railpont"]) if b and abs(RAIL[i, 0] + 105) < 32]; print("HORS SOL", [RAIL[i].round(1).tolist() for i, b in enumerate(J["railpont"]) if b and i not in riv]); mid = d[riv].mean(); c, v = at(mid), side(mid); PONT = [round(float(c[0]), 2), round(float(c[1]), 2), round(float(c[2]), 3), round(math.degrees(math.atan2(v[1], v[0])), 2)]; print("PONT", PONT, "eau", len(riv) * 2)
L = ready("cace9b79"); L = [o for o in L if len(o.data.polygons) > 20000]; A = modele("pont_rail", L, .62, 0, 16000, 2600, None, 512, None, mats=lambda m: pont, at_=T((0, 0, -.62)))
A.box((-2.3, -23.6, -.5), (2.3, 23.6, .06), pont, 2.); [A.box((e * 2.02 - .12, -23.6, .06), (e * 2.02 + .12, 23.6, 1.0), pont, 2., "snwet") for e in (-1, 1)]
for e in (-1, 1): A.box((-2.9, e * 21.4 - 1.6, -5.5), (2.9, e * 21.4 + 1.6, -.5), beton, 3.); A.box((-3.3, e * 21.4 - 2., -.62), (3.3, e * 21.4 + 2., -.42), beton, 3.)
for e in (-1, 1): [A.hull((e * 2.1 - .1, y - .15, 1.), (e * 2.1 + .1, y + .15, 6.)) for y in np.linspace(-22.8, 22.8, 10)]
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
modele("feu_passage", "88502dcb", 1., 0, 6000, 500, lambda o: "Cube.040" not in o.name or "001" in o.data.materials[0].name, 512, "box")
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
json.dump(dict(voie=VOIE, pont=PONT, passages=CROSS, rail=[[round(float(v), 3) for v in at(s)] for s in np.arange(0, d[-1], 1.)], tunnels=PL["tunnel"]), open(OUT + "/rail.json", "w"))
