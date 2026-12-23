"""Where everything stands on the island. python placer.py <plan2.json> <ile folder> <out>: placements.json, carte.webp
One line per object: x, y, z, turn in degrees, scale, tint."""
import json, math, random, sys
import numpy as np
from PIL import Image, ImageDraw
P, D, OUT = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
Z = np.load(D + "/champs.npz"); H, land, river, road, path, pad, slope = [Z[k] for k in ("H", "land", "river", "road", "path", "pad", "slope")]
J = json.load(open(D + "/terrain.json")); R = random.Random(11); HA = P["half"]
def at(F, x, y):
    c, r = min(max(x + HA, 0), 2 * HA - .01), min(max(HA - y, 0), 2 * HA - .01); i, j = int(r), int(c); a, b = r - i, c - j
    return float((F[i, j] * (1 - b) + F[i, j + 1] * b) * (1 - a) + (F[i + 1, j] * (1 - b) + F[i + 1, j + 1] * b) * a)
h = lambda x, y: at(H, x, y)
w = lambda p: p
I, taken = {}, []
def put(n, x, y, a=0, z=None, s=1, t=0, r=0): I.setdefault(n, []).append([round(x, 2), round(y, 2), round(h(x, y) if z is None else z, 3), round(a, 1), round(s, 2), t]); taken.append((x, y, r)) if r else None
def free(x, y, r): return all((x - a) ** 2 + (y - b) ** 2 > (r + c) ** 2 for a, b, c in taken)
def local(b, x, y): a = math.radians(b[3]); return b[0] + x * math.cos(a) - y * math.sin(a), b[1] + x * math.sin(a) + y * math.cos(a)
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan")); from tailles import SIZE, PRETES
KIND = [b[0] for b in P["batiments"]]
pts = [(q[0], q[1], q[2], b, i) for i, (r, f) in enumerate(zip(J["roads"], J["bridge"])) for q, b in zip(r, f)]
for b in P["batiments"]:
    if b[0] == "immeuble_ocre": b[0] = "immeuble"            # its photo of a front is too blurred
B = []
DOORS = {k: [(x, y) for x, y, s in v] for k, v in json.load(open(OUT + "/portes.json")).items()}
DOORS["prefa_double"] = DOORS["prefa_double"] + [(-4.3, -1.05), (-3.2, -1.6)]      # and the foot of its stairs
for i, (k, x, y, a) in enumerate(P["batiments"]):
    W, L = SIZE[k]; r0 = math.hypot(W, L) / 2; g = [local((x, y, 0, a), u * W / 2, v * L / 2) for u in (-1, -.5, 0, .5, 1) for v in (-1, 0, 1)]; hs = sorted(h(*p) for p in g); dp = [h(*local((x, y, 0, a), u, v + (-1.2 if v < 0 else 1.2))) for u, v in DOORS.get(k, [])[:3]]
    z = float(np.median(hs)) if not dp else .5 * float(np.median(hs)) + .5 * float(np.median(dp)); z = max(z, hs[-1] - .45); B.append([x, y, z, a, k]); put(k, x, y, a, z, 1, R.randrange(5)); m = max(1, round(W / L)); [taken.append((*local((x, y, 0, a), (u + .5) * W / m - W / 2, 0), math.hypot(W / m, L) / 2 + .4)) for u in range(m)]
    if hs[-1] - hs[0] > 1.2: print(i, k, "pente", round(hs[-1] - hs[0], 2))
HOUSED = len(taken)
def hors(x, y, r):
    """Beside the houses, measured on their real shape, and away from every other thing."""
    for b in B:
        W, L = SIZE[b[4]]; dx, dy = x - b[0], y - b[1]
        if dx * dx + dy * dy < 1600: c, s_ = math.cos(math.radians(b[3])), math.sin(math.radians(b[3])); u, v = dx * c + dy * s_, dy * c - dx * s_
        else: continue
        if abs(u) < W / 2 + r and abs(v) < L / 2 + r: return False
    return all((x - a) ** 2 + (y - b) ** 2 > (r + c) ** 2 for a, b, c in taken[HOUSED:])
for i, ((x, y, sx, sy), k) in enumerate(()):
    W, L = SIZE[k]; turned = abs(W - 2 * sy) + abs(L - 2 * sx) < abs(W - 2 * sx) + abs(L - 2 * sy)
    q = min(pts, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2); dx, dy = q[0] - x, q[1] - y
    # The front (-y of the model) looks at the road; the hangar follows it.
    a = (90 if dx > 0 else -90) if turned else (0 if dy < 0 else 180)
    if k in ("hangar", "usine"): a = 0
    if k not in ("hangar", "usine"):
        # Best place around the drawn one: flat, dry, off the road, the doors at the level of the ground.
        best = None; dr = DOORS[k]
        for ex in range(-9, 10, 3):
            for ey in range(-9, 10, 3):
                for f in (0, 180):
                    q = [x + ex, y + ey, 0, a + f, k]; g = [local(q, u * W / 2, v * L / 2) for u in (-1, 0, 1) for v in (-1, 0, 1)]; hs = [h(*p) for p in g]
                    if min(at(land, *p) for p in g) < 4 or max(at(river, *p) for p in g) > -2.5 or min(at(road, *p) for p in g) < 4.7: continue
                    if any(math.hypot(q[0] - o[0], q[1] - o[1]) < (max(W, L) + max(SIZE[o[4]])) / 2 + 1.5 for o in B): continue
                    z = float(np.mean(sorted(hs)[-5:])); dp = [abs(z - h(*local(q, u, v + (-1.6 if v < 0 else 1.6)))) for u, v in dr]
                    s = max(hs) - min(hs) + 1.6 * max(dp) + 1.2 * dp[0] + .09 * math.hypot(ex, ey) + (.5 if f else 0)
                    if best is None or s < best[0]: best = (s, q, z)
        if best: q = best[1]; B.append([q[0], q[1], best[2], q[3], k]); put(k, q[0], q[1], q[3], best[2], 1, R.randrange(5), math.hypot(W, L) / 2 + .6); print(i, k, "ecart", round(best[0], 2)) if best[0] > 2 else None; continue
        print("PAS DE PLACE", i, k)
    c = [h(x + u * sx * .8, y + v * sy * .8) for u in (-1, 0, 1) for v in (-1, 0, 1)]; z = float(np.median(c))
    B.append([x, y, z, a, k]); put(k, x, y, a, z, 1, R.randrange(5), math.hypot(W, L) / 2 + .6)
# The square of the village.
PX, PY, PR = P["place"]; PZ = h(PX, PY); put("place", PX, PY, 0, PZ + .04)
def sur(n, x, y, a=0, r=0): put(n, PX + x, PY + y, a, PZ + .04, 1, 0, r)
sur("fontaine", 0, -11, 0, 4.4); sur("monument", -15.5, -13.5, 20, 3.8); sur("kiosque_musique", 12.2, -30, 180, 4.6)
for x, y, a, n in ((-12.6, 1.5, 100, "a"), (-11.6, 6.6, 100, "b"), (12.6, 1.5, -100, "c"), (11.6, 6.6, -100, "a"), (-4, -26.5, 0, "b"), (-9, -27.5, 0, "c")): sur("etal_" + n, x, y, a, 2.4)
for x, y in ((18.6, -8), (21.4, -10.6), (17.4, -11.8), (-19.2, -4.4), (-16.6, -7.2), (20.4, -5.4)): sur("terrasse", x, y, R.uniform(0, 120), 1.7)
for i in range(8):
    a = math.radians(22.5 + 45 * i); sur("bac_fleurs", 10.4 * math.cos(a), -11 + 10.4 * math.sin(a), math.degrees(a) + 90, 1.3)
    if i not in (1, 2): sur("banc_vert", 8.6 * math.cos(a + .39), -11 + 8.6 * math.sin(a + .39), math.degrees(a + .39) - 90, 1.2)
for a in (-125, -103, -78, -52, -32, 206, 172, 8): x, y = 31.6 * math.cos(math.radians(a)), 31.6 * math.sin(math.radians(a)); (sur("arbre_a" if a % 2 else "arbre_b", x, y, a * 7, 2.) if free(PX + x, PY + y, 1.6) else None)
for a in (-140, -90, -64, -40): sur("reverbere", 26 * math.cos(math.radians(a)), 26 * math.sin(math.radians(a)), a + 90, .5)
for x, y, a in ((-6.2, 1.2, 0), (6.2, 1.2, 0), (-13.4, -21, 30), (13, -19, -40)): sur("reverbere", x, y, a, .5)
for x, y, a, n in ((-21.5, -9.8, 60, "velo"), (23.6, -2.2, 100, "velo"), (6.4, -28.6, 12, "chariot_cafe"), (-24, 11.8, 60, "borne_feu"), (-22.4, -18, 30, "cabine_tel"), (22.6, -16.5, 0, "poubelle_zinc"), (-8.6, -20.6, 0, "poubelle_zinc")): sur(n, x, y, a, .9)
# Port: quay, ship, stacks of containers.
QX, QY = 338., -170.; AX, AY = QX - 88.85, QY + 159; put("quai", QX, QY, 0, 3.0); put("cargo", QX + 18.05, QY - 1.65, 0, 0); taken += [(QX + 18, QY + y, 8) for y in range(-31, 30, 6)]
put_ = put
def put(n, x, y, a=0, z=None, s=1, t=0, r=0): put_(n, x + AX, y + AY, a, z, s, t, r)
BOX = ["conteneur_a", "conteneur_b", "conteneur_c", "conteneur_b"]
def stack(x, y, z, n, a=0):
    for k in range(n): put(R.choice(BOX), x + R.uniform(-.05, .05), y + R.uniform(-.06, .06), a + R.choice((0, 180)), z + 2.6 * k, 1, R.randrange(5))
for y, ns in ((-168, (2, 3, 1)), (-175, (3, 2, 2)), (-182, (1, 2, 0))):
    for n, x in zip(ns, (86, 89.2, 92.4)): stack(x, y, 3, n, 90)
stack(80, -180, 3, 1, 8); put("conteneur_ouvert", 80.4, -166, 90, 3.0); stack(96, -140, 3, 2, 90); stack(96, -147, 3, 1, 90)
for y, ns in ((-14.2, (1, 2, 1)), (-7.6, (2, 3, 2)), (-1., (3, 2, 1)), (7.8, (1, 1, 2))):
    for n, x in zip(ns, (-2.5, .2, 2.9)): stack(106.9 + x, -160.65 + y, 3.4, n, 90)
for x, y, k in ((94, -157, "caisse"), (95.2, -156.2, "caisse_b"), (79, -158, "fut"), (79.8, -158.4, "fut"), (79.3, -159.2, "fut"), (98, -134, "groupe"), (91, -135, "caisse_armee"), (84, -160, "barriere"), (87, -160.4, "barriere_b"), (98.4, -170, "caisse"), (98.2, -171.6, "caisse_b"), (79, -173, "armoire"), (91, -162, "pneu"), (94.6, -151, "carton")): put(k, x, y, R.uniform(0, 360) if k in ("fut", "pneu", "carton", "caisse") else R.choice((0, 90)), 3.0)
for y in (-136, -152, -168, -184): put("lampadaire", 98.6, y, 180, 3.0)
put = put_
# North quay, turned: the second ship.
NX, NY = 44., 356.; NQ = [NX, NY, 0, 90]; put("quai", NX, NY, 90, 3.0); put("cargo", *local(NQ, 18.05, -1.65), 90, 0); taken += [(NX + u, NY + v, 9) for u in range(-24, 25, 8) for v in (-6, 6, 20)]
for u, v, n in ((-8.8, -18, 2), (-5.6, -18, 1), (-8.8, 12, 3), (-5.6, 12, 2), (-2.4, 12, 1), (-8.8, 19, 1)): stack(*local(NQ, u, v), 3, n, 90 + 90)
for y, ns in ((-14.2, (2, 1, 0)), (-7.6, (1, 0, 2)), (-1., (0, 2, 1)), (7.8, (2, 1, 1))):
    for n, x in zip(ns, (-2.5, .2, 2.9)): stack(*local(local(NQ, 18.05, -1.65) + (0, 90), x, y), 3.4, n, 180)
for u, v, k in ((2, -8, "caisse"), (3.2, -7.4, "caisse_b"), (-9.4, -3, "fut"), (-9.0, -2.1, "fut"), (4, 20, "groupe"), (1, -22, "caisse_armee"), (6, 9, "barriere"), (-4, 2, "pneu"), (3, 14, "carton")): put(k, *local(NQ, u, v), 90 + R.choice((0, 90)), 3.0)
for v in (-21, -4, 13): put("lampadaire", *local(NQ, 9.8, v), 270, 3.0)
# Fishing boats.
for x, y, a in ((352, 118, 60), (330, 134, 95), (356, -236, 150), (-372, 30, 20), (-106, 92, 200), (-104, 362, 80), (134, -330, 10), (-348, -176, 40), (-342, 226, 130)): put("chalutier", x, y, a, 0)
# Around the factory: chimney, silos, pipes, crates, a fence.
put_f = put
def put(n, x, y, a=0, z=None, s=1, t=0, r=0): put_f(n, x - 60, y + 38, a, z, s, t, r)
FX, FY = -186, 196; put("cheminee", -157.5, 206, 0, None, 1, 0, 4)
for x in (-182, -175.5, -169): put("silo", x, 215.6, 0, None, 1, 0, 3.4)
z = h(-236, 249.6); put("tuyaux", -182, 211.4, 0, z); put("tuyaux", -170, 211.4, 0, z)
for x, y, n, a in ((-196, 176, 2, 0), (-196, 173, 1, 0), (-212, 176, 1, 90)): stack(x, y, h(x - 60, y + 38) - .05, n, a)
for x, y, k in ((-190, 180, "fut"), (-189.2, 180.6, "fut"), (-190.2, 181, "fut"), (-163, 188, "groupe"), (-162.6, 200, "caisse"), (-162, 198.6, "caisse_b"), (-182, 180.6, "armoire"), (-168, 180.4, "caisse_armee"), (-203, 181, "pneu"), (-202.4, 180.2, "pneu"), (-177, 180.8, "jerrican")): put(k, x, y, R.uniform(0, 360))
put = put_f
# Helicopter pads, cranes.
HP = [(286, 60), (120, -262), (-140, 296), (-262, -176)]
for x, y in HP: put("heliport", x, y, 0, h(x, y) - .05, 1, 0, 10); [put("lampadaire", x + 9 * c, y + 9 * s, math.degrees(math.atan2(-s, -c))) for c, s in ((.71, .71),)]
MASTS = [("grue_geante", 74, -158, 45), ("grue_basse", 180, 60, 21), ("grue_haute", 244, 218, 30), ("grue_basse", 118, 174, 21)]; GRUES = []
for i, (k, x, y, top) in enumerate(MASTS):
    o = MASTS[i ^ 1]; a = math.degrees(math.atan2(o[2] - y, o[1] - x)) + 90; put(k, x, y, a, None, 1, 0, 6); GRUES.append([x, y, round(h(x, y), 3), round(a, 2), top]); a += 90
    for q, d in (("caisse", 6), ("barriere", 7.5), ("groupe", 6.6), ("barriere_b", 8)): a += 62; put(q, x + d * math.cos(math.radians(a - 60)), y + d * math.sin(math.radians(a - 60)), a + 90)
# The railway: pieces of track, bridge, tunnels, crossing lights.
RAIL = json.load(open(OUT + "/rail.json"))
for n, x, y, z in RAIL["voie"]: put(n, x, y, 0, z)
put("pont_rail", RAIL["pont"][0], RAIL["pont"][1], RAIL["pont"][3], RAIL["pont"][2])
for x, y, a in RAIL["tunnels"]: put("tunnel", x, y, a - 90, min(RAIL["rail"], key=lambda q: math.hypot(q[0] - x, q[1] - y))[2] - .02, 1, 0, 0); taken += [(x + math.cos(math.radians(a)) * k, y + math.sin(math.radians(a)) * k, 9) for k in (2, 12)]
for x, y, s_, a in RAIL["passages"]:
    for e in (0, 180): q = local([x, y, 0, a + e], 5., -4.5); put("feu_passage", *q, a + e + 90, None, 1, 0, .8)
# Military base around the hangar.
put_ = put; HX, HY = 318., -6.; AX, AY = HX - 110.7, HY + .95
def wall(n, x0, y0, x1, y1, step, keep=1., ox=0, oy=0):
    x0 += ox; x1 += ox; y0 += oy; y1 += oy
    L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0)); c = int(L / step)
    for i in range(c):
        t = (i + .5) / c; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if at(road, x, y) > 4.6 and at(river, x, y) < -1 and at(land, x, y) > 3 and R.random() < keep: put_(n, x, y, a, h(x, y) - .06)
def put(n, x, y, a=0, z=None, s=1, t=0, r=0): put_(n, x + AX, y + AY, a, z, s, t, r)
wall("grillage", 84, -26, 84, 27, 2, 1., AX, AY); wall("grillage", 84, 27, 136, 27, 2, .95, AX, AY); wall("grillage", 84, -26, 132, -26, 2, .95, AX, AY)
for x, y, a in ((89, 21, 90), (89, -21, 90), (133, 21, -90)): put("mirador", x, y, a, None, 1, 0, 3.4)
for x, y, a in ((90, 13.5, 0), (90, 2.5, 0), (91.5, 14.8, 90), (131, 6, 60), (131.5, -8, 100), (96, -22, 0), (100, -22, 0), (120, 23, 0), (104, 23, 5)): put("gabions", x, y, a, None, 1, 0, 2)
for x, y, a in ((86.5, 12.5, 80), (87, 3.4, 100), (81, 13.6, 90), (80.5, 5, 90)): put("barriere", x, y, a)
put("conteneur_a", 129.2, 11.6, 90, None, 1, 0, 3); put("conteneur_c", 128, -18, 80, None, 1, 0, 3); put("conteneur_ouvert", 93, -14, 90, None, 1, 0, 3); put("groupe", 92.6, 18, 0); put("caisse_armee", 91, 16.6, 10)
for i in range(6): put("caisse_armee", 122 + i % 3 * 1.4, 22 + i // 3 * 1.2, R.uniform(-8, 8))
put = put_
# Walls drawn by hand.
for i, (p, q) in enumerate(P["mur"]): (x0, y0), (x1, y1) = w(p), w(q); wall(("gabions", "muret", "muret")[i % 3], x0, y0, x1, y1, 3.9 if i % 3 == 0 else 3.0)
# Small things against the walls of the houses, never before a door.
DOORS = {k: [(x, y) for x, y, s in v] for k, v in json.load(open(OUT + "/portes.json")).items()}
DOORS["prefa_double"] = DOORS["prefa_double"] + [(-4.3, -1.05), (-3.2, -1.6)]      # and the foot of its stairs
THINGS = [("bac_gris", .55), ("bac_brun", .6), ("poubelle_zinc", .5), ("poubelle_metal", .6), ("bac_plein", .7), ("sacs_noirs", .9), ("futs_peints", 1.), ("fut", .45), ("caisse", .6), ("caisse_b", .6), ("poubelle", .4), ("sac", .4), ("armoire", .5), ("jerrican", .25), ("pneu", .45), ("carton", .4), ("caisse_armee", .7), ("groupe", .7), ("barriere", .6)]
for b in B:
    if b[4] not in DOORS or math.hypot(b[0] - P["place"][0], b[1] - P["place"][1]) < P["place"][2] or b[4] in ("usine", "chantier", "eglise", "centre", "controle", "guet", "antenne"): continue
    W, L = SIZE[b[4]]; n = 0
    for _ in range(80):
        k, m = R.choice(THINGS); s = R.choice("snew"); u = R.uniform(-.92, .92); x, y = (u * W / 2, (-1 if s == "s" else 1) * (L / 2 + m)) if s in "sn" else ((-1 if s == "w" else 1) * (W / 2 + m), u * L / 2)
        if any(math.hypot(x - c, y - d) < 2.9 for c, d in DOORS[b[4]]): continue
        X, Y = local(b, x, y)
        if at(road, X, Y) < 4.6 or at(river, X, Y) > -2 or any(math.hypot(X - q[0], Y - q[1]) < 1.3 for v in I.values() for q in v): continue
        put(k, X, Y, b[3] + R.choice((0, 90, 180)) + R.uniform(-9, 9)); n += 1
        if n >= (5 if W > 11 else 3): break
    # A piece of fence or a low wall on some gardens.
    if b[4] in ("maison", "etage", "cabane") and R.random() < .55:
        k, st = R.choice((("muret", 3.), ("grillage", 2.))); g = L / 2 + R.uniform(3.6, 5); l = W / 2 + 3
        for (x0, y0), (x1, y1) in (((-l, g), (l, g)), ((l, g), (l, -L / 2))):
            p, q = local(b, x0, y0), local(b, x1, y1); c = max(1, int(math.dist(p, q) / st)); a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
            for i in range(c):
                t = (i + .5) / c; X, Y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
                if at(road, X, Y) > 5.2 and at(river, X, Y) < -3 and at(land, X, Y) > 5 and at(slope, X, Y) < .5 and all(math.hypot(X - o[0], Y - o[1]) > max(SIZE[o[4]]) / 2 + 1.2 for o in B if o is not b): put(k, X, Y, a, h(X, Y) - .04); taken.append((X, Y, .9))
# Steps before the doors that are above the ground.
STEP = {"cabane": .15, "maison": .15, "etage": .15, "baraque": .15, "caserne": .15, "entrepot": .1, "usine": .1, "immeuble": .15, "residence": .15, "prefa": .12, "prefa_double": .12, "chantier": .1, "station": .08, "eglise": .12, "centre": .1, "depot": .1, "garage": .06, "commerce": .06, "controle": .06}
REAL = json.load(open(OUT + "/portes.json"))
for b in B:
    for x, y, s in REAL.get(b[4], []):
        X, Y = local(b, x, y); fx, fy = local(b, x + (1.5 if s == "e" else -1.5 if s == "w" else 0), y + (1.5 if s == "n" else -1.5 if s == "s" else 0)); z = b[2] + STEP.get(b[4], .1)
        if z - h(fx, fy) > (.32 if "prefa" not in b[4] else 9): put("perron", X, Y, b[3] + dict(s=0, n=180, e=90, w=-90)[s], z)
# Bridges: walls and pillars; roads: lamps in the villages, poles with wires, cars.
def along(r, f):
    for i in range(len(r) - 1):
        a, b = r[i], r[i + 1]; yield i, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), f[i] or f[i + 1]
wires = []; AUTOS = []
def auto(x, y):
    """Another car each time: army trucks near the base, tractors in the fields."""
    if not AUTOS: AUTOS.extend(["voiture", "voiture", "voiture", "auto_blanche", "auto_rouge", "auto_bleue", "break_bleu", "camionnette", "fourgon", "auto_brulee", "auto_blanche", "auto_blanche", "auto_rouge", "break_bleu", "auto_bleue", "camionnette", "auto_retournee", "fourgon_noir"]); R.shuffle(AUTOS)
    return R.choice(("break_armee", "camion_armee", "ambulance", "break_armee")) if x > 262 and -80 < y < 60 else AUTOS.pop()
for n, (r, f) in enumerate(zip(J["roads"], J["bridge"])):
    prev = None
    for i, x, y, z, a, br in along(r, f):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); others = min([math.hypot(x - q[0], y - q[1]) for q in pts if q[4] != n])
        if br:
            for e in (-1, 1):
                X, Y = x - s * e * 3.62, y + c * e * 3.62
                if min([math.hypot(X - q[0], Y - q[1]) for q in pts if q[4] != n]) > 4.2: put("parapet", X, Y, a, z, 1.0)
            if i % 6 == 3: put("pile", x, y, a, z)
        X, Y = x + s * 6.4, y - c * 6.4
        if n in (0, 1, 3, 5) and i % 15 == 2:
            if at(river, X, Y) < -3 and at(land, X, Y) > 6 and free(X, Y, .5):
                put("poteau", X, Y, a, None, 1, 0, .5); q = (round(X, 2), round(Y, 2), round(h(X, Y), 2), round(a, 1))
                if prev and math.dist(prev[:2], q[:2]) < 48: wires.append([prev, q])
                prev = q
            else: prev = None
        if not br and R.random() < .06 and others > 9 and 8 < i < len(r) - 8:
            e = R.choice((-1, 1)); X, Y = x - s * e * 3.4, y + c * e * 3.4
            if free(X, Y, 2.6) and at(river, X, Y) < -3: k = auto(X, Y); put(k, X, Y, a + 90 + R.choice((0, 180)) + R.uniform(-9, 9), None, 1, R.randrange(5), 3.4 if "camion_" in k or "noir" in k else 2.6)
last = J["roads"][27][-1]
for e in (-1.9, 0, 1.9): put("barriere_b", last[0] - 2, last[1] + e, 90, last[2])
# Life along the roads: street lamps everywhere, and in the towns what people leave in front of their doors.
BACS = ["bac_bleu", "bac_compost", "bac_plein", "bac_recyclage", "bac_vert", "bac_marine", "bac_gris", "bac_ouvert", "bac_brun"]; BENNES = ["benne_verte", "benne_noire", "benne_pleine", "benne_usee", "bac_roulant"]
def door(X, Y):
    for b in B:
        if math.hypot(X - b[0], Y - b[1]) < 24:
            for c, d in DOORS.get(b[4], [(0, -SIZE[b[4]][1] / 2 - .4)]):
                q = local(b, c, d)
                if math.hypot(X - q[0], Y - q[1]) < 2.2: return True
    return False
def clear(X, Y, r=.6): return hors(X, Y, r) and at(land, X, Y) > 6 and at(river, X, Y) < -3 and not door(X, Y) and min(math.hypot(X - q[0], Y - q[1]) for q in pts) > 4.35
BAG = []
def street(X, Y, a):
    """a: turned towards the road."""
    if not BAG: BAG.extend("bacs bacs bacs bacs banc_vert banc_bois borne_feu telephone cabine_tel distributeur velo tricycle poubelle_metal poubelle_zinc poubelle_ouverte sacs_noirs cartons machine_cafe borne_feu bacs sacs_noirs velo banc_vert chariot_cafe benne barriere_ville balisage tonneaux bacs cartons".split()); R.shuffle(BAG)
    k = BAG.pop(); c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    if k == "bacs":
        for i, q in enumerate(R.sample(BACS, R.choice((2, 3, 3, 4)))):
            u = (i - 1) * .95; x, y = X + c * u, Y + s * u
            if clear(x, y, .1): put(q, x, y, a + R.uniform(-14, 14), None, 1, 0, .45)
        return
    if k == "benne": k = R.choice(BENNES)
    r = 1.5 if k in ("cartons", "chariot_cafe", "balisage", "tonneaux") else .8
    if k in ("cartons", "chariot_cafe", "balisage", "tonneaux"): X, Y = X - s * -1.0, Y + c * -1.0; X, Y = X + 2 * (-s) * 0, Y
    if clear(X, Y, r * .7): put(k, X, Y, a + (R.uniform(0, 360) if k in ("cartons", "sacs_noirs", "tonneaux") else R.uniform(-5, 5)), None, 1, 0, r)
TOWN = len(P["route"]) - 21; arrets = 0; LIT = set()
for n, (r, f) in enumerate(zip(J["roads"], J["bridge"])):
    town = n >= TOWN; gap = 12 if town else 15
    for i, x, y, z, a, br in along(r, f):
        if br or i < 4 or i > len(r) - 5: continue
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); near_ = min([math.hypot(x - b[0], y - b[1]) for b in B])
        for e in ((1, -1) if (i // gap) % 2 else (-1, 1)):
            X, Y = x - s * e * 5.0, y + c * e * 5.0
            if i % gap in (5, 6, 7, 8) and (i // gap, n) not in LIT and min([math.hypot(X - q[0], Y - q[1]) for q in pts if q[4] != n] + [99]) > 4.4 and at(land, X, Y) > 6 and at(river, X, Y) < -2 and hors(X, Y, .25) and not door(X, Y): LIT.add((i // gap, n)); put("reverbere" if town else "mat_route", X, Y, a + (90 if e > 0 else -90) if town else a + (180 if e > 0 else 0), h(X, Y) - .04, 1, 0, .4)
        if i % 80 == 30 and not town and arrets < 9:
            for e in (1, -1):
                X, Y = x - s * e * 6.4, y + c * e * 6.4
                if clear(X, Y, 3): put("abribus_bleu", X, Y, a + (180 if e > 0 else 0), None, 1, 0, 3); arrets += 1; break
        if near_ < 17 and i % 4 == 2:
            e = R.choice((1, -1))
            if R.random() < (.85 if town else .5): street(x - s * e * 5.5, y + c * e * 5.5, a if e > 0 else a + 180)
# A wooden pier on the lake.
lake = [w(p) for p in P["lac"]]; lx, ly = sum(p[0] for p in lake) / len(lake), sum(p[1] for p in lake) / len(lake)
# Vehicles one can use: on the side of the roads.
V = []
for tx, ty in ((262, 6), (74, 20), (-150, 230), (-204, 100), (12, -60), (50, -130), (-226, -150), (62, 130), (200, 140), (-180, 20), (134, 214), (196, -232), (0, 304), (-14, -320), (-280, -262), (290, 220), (110, 20), (-300, 60)):
    best = min((q for q in pts if not q[3]), key=lambda q: (q[0] - tx) ** 2 + (q[1] - ty) ** 2); r = J["roads"][best[4]]; i = min(range(len(r) - 1), key=lambda i: math.hypot(r[i][0] - best[0], r[i][1] - best[1])); a = math.atan2(r[i + 1][1] - r[i][1], r[i + 1][0] - r[i][0])
    for e in (2, -2, 1, -1):
        X, Y = best[0] - math.sin(a) * e, best[1] + math.cos(a) * e
        if free(X, Y, 2.2): break
    V.append(["pickup", round(X, 2), round(Y, 2), round(math.degrees(a) - 90, 1)]); taken.append((X, Y, 3.4))
V += [["helico", x, y, a] for (x, y), a in zip(HP, (180, 20, 250, 60))]
# Gardens behind the houses, farms, playgrounds, checkpoints, boats on the shore.
def side(b, L, chance=1.):
    if math.hypot(b[0] - PX, b[1] - PY) < PR: return
    for t, x, y, a in L:
        X, Y = local(b, x, y)
        if R.random() < chance and at(road, X, Y) > 5 and at(land, X, Y) > 4 and at(river, X, Y) < -3 and at(slope, X, Y) < .4 and all(math.hypot(X - o[0], Y - o[1]) > min(SIZE[o[4]]) / 2 + 1.2 for o in B if o is not b) and hors(X, Y, .3): put(t, X, Y, b[3] + a, None, 1, R.randrange(5), 1.3)
HOMES = ("maison", "etage", "residence", "chalet", "isba", "ferme_blanche", "longere", "maison_russe", "maison_bardage", "maison_verte", "villa", "maison_bourg", "manoir", "maison_bois", "vieille_ferme")
for i, b in enumerate(b for b in B if b[4] in HOMES):
    W, L = SIZE[b[4]]; back = L / 2 + 3.2; g = i % 7
    if g == 0: side(b, [("table_pique", -2, back, R.uniform(0, 90)), ("parasol", -2, back + .4, 0), ("banc_bois", 2.4, back, 180)])
    elif g == 1: side(b, [("toboggan", -2.4, back + .6, 90), ("tourniquet", 2.6, back + .8, 0)])
    elif g == 2: side(b, [("palissade", u * 3.4, back + 2.2, 180) for u in (-2, -1, 0, 1, 2)] + [("tonneaux", -2.6, back - .4, 0)])
    elif g == 3: side(b, [("cloture_bois", 0, back + 3.4, 0), ("tricycle", 2, back - 1, 40), ("table_pique", -2.2, back, 0)])
    elif g == 4: side(b, [("portique", 0, back + 2, 0)])
    elif g == 5: side(b, [("velo", W / 2 + .7, 0, 90), ("botte", -2, back - 1.6, 20), ("botte", -.4, back - 1.4, 0), ("futs_peints", 2.6, back - 1, 0)])
    else: side(b, [("palissade", W / 2 + 2.4, u * 3.4, 90) for u in (-1, 0, 1)] + [("auto_blanche", -W / 2 - 2.6, 1, 180)])
for b in [b for b in B if b[4] in ("grange_verte", "vieille_ferme", "grange_atelier")]:
    W, L = SIZE[b[4]]; side(b, [("tracteur" if b[4] == "vieille_ferme" else "tracteur_rouge", -W / 2 - 3, -L / 2 + 1, 30), ("botte_ronde", W / 2 + 2.6, 2, 0), ("botte_ronde", W / 2 + 2.8, 4.8, 40), ("botte_ronde", W / 2 + 5.4, 3.2, 80), ("botte", W / 2 + 3, -1.4, 10), ("cloture_bois", 0, L / 2 + 5, 0), ("cloture_bois", -10.4, L / 2 + 5, 0), ("tonneaux", -W / 2 - 3.4, 4, 0)])
def spot(X, Y, r, flat, reach=70, dist=9):
    best = None
    for x in range(X - reach, X + reach + 1, 3):
        for y in range(Y - reach, Y + reach + 1, 3):
            if at(land, x, y) < 9 or at(river, x, y) > -6 or not dist < at(road, x, y) < 40 or not free(x, y, r) or any(math.hypot(x - b[0], y - b[1]) < max(SIZE[b[4]]) / 2 + r for b in B): continue
            z = [h(x + a * r, y + b * r) for a in (-1, 0, 1) for b in (-1, 0, 1)]; s = (max(z) - min(z)) + .02 * math.hypot(x - X, y - Y)
            if max(z) - min(z) < flat and (best is None or s < best[0]): best = (s, x, y)
    return best and best[1:]
for X, Y in ((40, 60), (30, 300), (0, -290), (-240, -300), (250, 250), (-300, 100)):
    q = spot(X, Y, 8, 1.1)
    if not q: print("PAS DE JEUX", X, Y); continue
    b = [*q, 0, R.choice((0, 30, 60, 90))]
    for t, x, y, a, r in (("portique", -4, 3, 0, 2.6), ("toboggan_tubes", 4, 4, 0, 2.6), ("tourniquet", 3, -3, 0, 1.4), ("toboggan", -4, -4, 90, 1.8), ("banc_vert", 0, -7, 180, 1), ("banc_vert", 7.4, 0, -90, 1), ("poubelle_zinc", 1.8, -7, 0, .5), ("velo", -7.4, 0, 90, .6), ("palissade", -1.8, 8.6, 180, .4), ("palissade", 1.8, 8.6, 180, .4), ("palissade", 5.2, 8.6, 180, .4), ("palissade", -5.2, 8.6, 180, .4)): put(t, *local(b, x, y), b[3] + a, None, 1, 0, r)
n = 0
for i, q in enumerate(pts):                      # army checkpoints where the bridges start
    if n < 7 and q[3] and not pts[i - 1][3] and i and pts[i - 1][4] == q[4] and i > 14 and pts[i - 12][4] == q[4]:
        p = pts[i - 10]; a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); b = [p[0], p[1], 0, a]
        for t, x, y, g, r in (("sacs_sable", 0, 6.6, 0, 3), ("herissons", 1, -6.4, 0, 2.4), ("barriere_rouge", 2.5, 2.9, 90, .5), ("barriere_grille", 2.5, -3, 90, .5), ("break_armee", -8, 6.2, 90, 2.4)):
            X, Y = local(b, x, y)
            if at(river, X, Y) < -1.5 and free(X, Y, .3): put(t, X, Y, a + g, None, 1, 0, r)
        n += 1
for b in [b for b in B if b[4] == "bunker"]: side(b, [("sacs_sable", 0, -10, 0), ("herissons", 9, -8, 30), ("camion_armee", -11, 0, 10), ("caisse_armee", 7.4, -4, 0)])
n = 0
for t in range(9000):                            # rowing boats pulled on the beach, fishing boats a little further
    if n > 26: break
    x, y = R.uniform(-420, 420), R.uniform(-420, 420); l = at(land, x, y); big = n % 3 == 2; want = -16 < l < -11 if big else 1 < l < 4
    if not want or not free(x, y, 14 if big else 6) or math.hypot(x - 360, y + 170) < 60 or math.hypot(x - 44, y - 380) < 60: continue
    put(("chalutier_rouge" if n % 2 else "bateau_peche") if big else "barque", x, y, R.uniform(0, 360), (-1.5 if n % 2 else -.75) if big else h(x, y) - .08, 1, 0, 12 if big else 5); n += 1
# Trees: lines drawn by hand, then woods.
def foot(x, y, r): return min(h(x + r * math.cos(a), y + r * math.sin(a)) for a in (0, .785, 1.571, 2.356, 3.142, 3.927, 4.712, 5.498))
def tree(k, x, y):
    a, s = R.uniform(0, 360), R.uniform(.78, 1.22); put(k, x, y, a, min(h(x, y), foot(x, y, 1.05 * s)) - .1, s, R.randrange(5), 1.9)      # the lowest root still touches the slope
def good(x, y, r=2.2): return abs(x) < 440 and abs(y) < 440 and at(land, x, y) > 9 and at(river, x, y) < -4 and at(road, x, y) > 6.4 and at(path, x, y) > 2.2 and at(slope, x, y) < .75 and at(pad, x, y) < .35 and free(x, y, r)
for p, q in P["arbres"]:
    (x0, y0), (x1, y1) = w(p), w(q); n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4.2))
    for i in range(n + 1):
        t = i / n; x, y = x0 + (x1 - x0) * t + R.uniform(-1.2, 1.2), y0 + (y1 - y0) * t + R.uniform(-1.2, 1.2)
        if good(x, y): tree(R.choice(("arbre_a", "arbre_b")), x, y)
woods = P["bois"]
# The two hills of the tunnels: a dense wood of firs, boulders in the steep places.
for tx, ty, ta in P["tunnel"]:
    c, s_ = math.cos(math.radians(ta)), math.sin(math.radians(ta)); n = m = 0
    for _ in range(9000):
        u, v = R.uniform(-6, 88), R.uniform(-88, 88); x, y = tx + u * c - v * s_, ty + u * s_ + v * c; z = h(x, y)
        if abs(x) > 440 or z < 7 or at(land, x, y) < 9 or at(road, x, y) < 7 or at(pad, x, y) > .3 or abs(v) < 6 and u < 5: continue
        if at(slope, x, y) > .72 and m < 60:
            k = R.choice((1, 2, 3, 3)); s = R.uniform(1.2, 2.5)
            if free(x, y, 2.4): put(f"rocher_{k}", x, y, R.uniform(0, 360), foot(x, y, 1.5 * s) - .15, s, 0, 2.2); m += 1
        elif at(slope, x, y) < 1.15 and n < 190 and free(x, y, R.uniform(1.1, 2.2)): tree("sapin" if R.random() < .86 else "arbre_b", x, y); n += 1
for _ in range(40000):
    if sum(len(I.get(k, [])) for k in ("sapin", "arbre_a", "arbre_b")) > 1880: break
    cx, cy, r = R.choice(woods); d = r * 1.15 * math.sqrt(R.random()); a = R.uniform(0, 6.283); x, y = cx, cy; x += d * math.cos(a); y += d * math.sin(a)
    if R.random() < .34: x, y = R.uniform(-380, 380), R.uniform(-380, 380)
    if good(x, y, R.uniform(1.2, 2.6)): tree("sapin" if h(x, y) > 6.2 and R.random() < .85 or R.random() < .12 else R.choice(("arbre_a", "arbre_b")), x, y)
trees = [q[:2] for k in ("sapin", "arbre_a", "arbre_b") for q in I[k]]
for _ in range(26000):
    if sum(len(I.get(f"buisson_{i}", [])) for i in range(4)) > 1050: break
    if R.random() < .6: t = R.choice(trees); x, y = t[0] + R.gauss(0, 3.4), t[1] + R.gauss(0, 3.4)
    else: x, y = R.uniform(-380, 380), R.uniform(-380, 380)
    if at(land, x, y) > 7 and at(river, x, y) < -2.6 and at(road, x, y) > 5 and at(path, x, y) > 1.6 and at(pad, x, y) < .6 and free(x, y, -.8): put(f"buisson_{R.randrange(4)}", x, y, R.uniform(0, 360), foot(x, y, .6) - .05, R.uniform(.8, 1.4), R.randrange(5))
for _ in range(16000):
    if sum(len(I.get(f"rocher_{i}", [])) for i in range(4)) > 500: break
    x, y = R.uniform(-400, 400), R.uniform(-400, 400); l, rv = at(land, x, y), at(river, x, y); edge = -6 < l < 7 or -4 < rv < .5 and l > 3
    if (edge or at(slope, x, y) > .38 and l > 6 or R.random() < .02 and l > 6) and at(road, x, y) > 7 and at(path, x, y) > 2 and at(pad, x, y) < .5:
        k = R.choice((0, 0, 1, 2, 3)); s = R.uniform(.6, 1.15)
        if free(x, y, 1.2 if k < 2 else 3.0): put(f"rocher_{k}", x, y, R.uniform(0, 360), foot(x, y, (.7 if k < 2 else 1.6) * s) - .06, s, 0, 1 if k < 2 else 2.6)
for _ in range(400):
    if len(I.get("bois_mort", [])) > 40: break
    x, y = R.uniform(-370, 370), R.uniform(-370, 370)
    if (2 < at(land, x, y) < 8 or good(x, y)) and free(x, y, 1.5) and at(road, x, y) > 8: put("bois_mort", x, y, R.uniform(0, 360), None, 1, 0, 1.4)
for x, y in ((392, -150), (384, -226), (350, -260), (96, 398), (-400, 60), (150, -350)): put("balise", x, y, R.uniform(0, 360), 0)
# Steel targets to train on.
C = []
for b in R.sample([b for b in B if b[4] != "hangar"], 40):
    for _ in range(30):
        a = R.uniform(0, 6.283); d = max(SIZE.get(b[4], (6, 6))) / 2 + R.uniform(3, 9); x, y = b[0] + d * math.cos(a), b[1] + d * math.sin(a)
        if at(land, x, y) > 6 and at(river, x, y) < -3 and free(x, y, .6): C.append([round(x, 2), round(y, 2), round(h(x, y), 2), round(R.uniform(0, 360))]); break
C += [[HX - 5, HY + 9, 2.62, 200], [QX + 7, QY - 6, 3.0, 40]]
# Field shops: flat and free, one for each part of the island, the counter towards the road.
SHOPS = []
for X, Y in ((84, 6), (-230, 110), (-180, -140), (90, 210), (70, -200), (222, -90), (-20, -300), (230, 240), (-240, -250), (0, 280), (-150, 10)):
    best = None
    for x in range(X - 60, X + 61, 2):
        for y in range(Y - 60, Y + 61, 2):
            if at(land, x, y) < 9 or at(river, x, y) > -5 or not 6 < at(road, x, y) < 16 or not free(x, y, 4.2) or any(math.hypot(x - b[0], y - b[1]) < max(SIZE[b[4]]) / 2 + 3 for b in B): continue
            z = [h(x + a, y + b) for a in (-3, 0, 3) for b in (-3, 0, 3)]; s = (max(z) - min(z)) * 9 + .05 * math.hypot(x - X, y - Y)
            if best is None or s < best[0]: best = (s, x, y, max(z) - .06)
    if not best: print("PAS DE SHOP", X, Y); continue
    s, x, y, z = best; p = min((p for r in J["roads"] for p in r), key=lambda p: math.hypot(p[0] - x, p[1] - y)); a = round(math.degrees(math.atan2(p[1] - y, p[0] - x)) + 90)
    put("shop", x, y, a, z, 1, 0, 4); SHOPS.append([x, y, round(z, 2), a]); print("SHOP", x, y, "pente", round(s, 2))
    for u, v, k in ((4.6, .9, "caisse"), (4.7, -.5, "fut"), (-4.6, .8, "groupe")): q = local([x, y, 0, a], u, v); put(k, *q, a, None)
# A second ship, far out at sea: the duel is fought on its deck.
DX, DY, DA = -388, 326, 24; put("navire", DX, DY, DA, 0); DUEL = [DX, DY, 4.6, DA]
for x, y, a, n, k in ((0, -15.4, 0, 1, 0), (-8.6, -10.2, 90, 1, 1), (5.2, -8.4, 0, 2, 2), (-6.6, -1.6, 90, 2, 0)):
    for e in (0, 180):                                 # each half is the other one turned: nobody has the better side
        for i in range(n): X, Y = local([0, 0, 0, e], x, y); put(BOX[(k + i + e // 90) % 3], *local(DUEL, X, Y), DA + a + e, 4.6 + 2.6 * i, 1, (k + i) % 5)
for x, y, a, n in ((8.8, -17.2, 0, "caisse_b"), (9.8, -17.2, 20, "caisse"), (-5.4, -18.6, 0, "barriere"), (5.6, -13.2, 90, "caisse"), (10.6, -9.6, 90, "gabions"), (-2.4, -9.4, 0, "caisse_b"), (-2.4, -8.4, 12, "caisse"), (10.8, -3.2, 0, "barriere"), (2.4, -5.8, 0, "gabions"), (-11, -4.6, 90, "caisse_b"), (-11, -16.8, 0, "gabions")):
    for e in (0, 180): X, Y = local([0, 0, 0, e], x, y); put(n, *local(DUEL, X, Y), DA + a + e, 4.6, 1, 0)
# What lives around the new places.
def around(k, n, L):
    for b in [b for b in B if b[4] == k][:n]:
        for t, x, y, a in L:
            X, Y = local(b, x, y)
            if at(road, X, Y) > 4 and at(land, X, Y) > 3 and at(river, X, Y) < -2: put(t, X, Y, b[3] + a, None, 1, R.randrange(5), 1.2)
around("centre", 1, [("caddies", -9, -14.6, 0), ("caddies", 9, -14.6, 0), ("benne_noire", -12, 15.2, 180), ("benne_pleine", -9, 15.2, 184), ("bac_roulant", -6.6, 15.2, 180), ("cartons", -4, 15.8, 0), ("cabine_tel", 12, -14.6, 0), ("banc_bois", 15, -14.2, 0), ("lampadaire", -15, -16.4, 90), ("lampadaire", 15, -16.4, 90), ("voiture", -14, -18, 90), ("poubelle", 4.6, -14, 0), ("caisse_armee", -17, 14.6, 0)])
for i, b in enumerate([b for b in B if b[4] == "depot"]):
    for t, x, y, a in (("chariot", 5.6, -11.5, 30 + 50 * i), ("caisse", -6, -10.6, 8), ("caisse_b", -7.6, -10.2, 0), ("fut", 8.6, -9.6, 0), ("fut", 9.4, -9.4, 0), ("rayonnage", 11.2, -12.6, 90) if i == 1 else ("benne", 10.6, -10, 2), ("lampadaire", -12.6, -10.4, 90), ("caisse_armee", 4, 9.8, 0), ("camion", -5.6, -16, 180 + 6 * i) if i != 1 else ("barriere", 0, -13, 0)): X, Y = local(b, x, y); put(t, X, Y, b[3] + a, None, 1, i, 1.4)
around("chantier", 1, [("bulldozer", -17, -4, 30), ("betonniere", -13.6, 5, 20), ("tas_sable", -15, 11, 0), ("tas_terre", -9, 13, 40), ("balisage", 2, -12, 0), ("barriere_ville", 8, -11, 0), ("barriere_ville", 11, -11, 0), ("cone", -14, -9.4, 0), ("cone", -11, -9.8, 0), ("cone", -8, -9.6, 0), ("barrage", 13.6, -9.4, 90), ("barrage", 15.2, -9.2, 95), ("echafaudage", 4, -9.4, 0), ("echelle", 8.2, 8.4, 0), ("camion", 17, 3, 0), ("benne", -5, 10, 90)])
around("garage", 40, [("pneu", 6.6, -6.2, 0), ("fut", 7.4, -6, 0), ("voiture", -11, -2, 0)]); around("commerce", 40, [("benne_verte", 3, 8, 180), ("sacs_noirs", 1.2, 7.6, 0), ("machine_cafe", 6.6, -5.8, 0), ("distributeur", 5.8, -5.8, 0)]); around("manufacture", 3, [("benne", 12, -6.6, 0), ("fut", -13, -6.4, 0), ("chariot", 4, -8, 70)]); around("tente", 9, [("caisse_armee", 4.6, 2, 0), ("jerrican", 4.2, 0, 0)]); around("vieille_station", 1, [("voiture", -7, 7, 60), ("pneu", 11, 2, 0), ("fut", 11.6, -2, 0)]); around("station", 2, [("poubelle", -9.6, 1.4, 0), ("voiture", -4.6, -7.4, 90)])
n = 0
for q_ in sorted(pts, key=lambda q: math.sin(q[0] * 12.9 + q[1] * 78.2)):          # wrecks half on the verge
    if n >= 9 or q_[3]: continue
    a = R.uniform(0, 360); X, Y = q_[0] + 7.5 * math.cos(math.radians(a)), q_[1] + 7.5 * math.sin(math.radians(a))
    if at(road, X, Y) < 6 or at(land, X, Y) < 12 or at(river, X, Y) > -7 or not free(X, Y, 6): continue
    put(("car_brule", "camion", "car_brule")[n % 3], X, Y, R.uniform(0, 360), foot(X, Y, 1.4), 1, 0, 5); n += 1
for q in I["guet"]: q[2] = round(min(q[2], .02 + min(h(*local((q[0], q[1], 0, q[3]), u * 1.6, v * 1.6)) for u in (-1, 1) for v in (-1, 1))), 3)   # all four feet reach the ground
I["portique"] = [q for q in I["portique"] if max(g := [h(*local((q[0], q[1], 0, q[3]), u * 2.6, v * 1.1)) for u in (-1, 1) for v in (-1, 1)]) - min(g) < .55]   # a swing wants flat ground
# Last look: nothing stands before a door, no table is half inside a house.
FACE = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))
FRONT = [(*local(b, x + FACE[s][0] * 1.3, y + FACE[s][1] * 1.3), b[2]) for b in B for x, y, s in REAL.get(b[4], [])]
def within(b, q, r): W, L = SIZE[b[4]]; c, s = math.cos(math.radians(b[3])), math.sin(math.radians(b[3])); X, Y = q[0] - b[0], q[1] - b[1]; return abs(X * c + Y * s) < W / 2 + r and abs(Y * c - X * s) < L / 2 + r
SMALL = {k for k, m in THINGS} | set("terrasse banc banc_bois bac_fleurs barriere_ville caddies distributeur machine_cafe cabine_tel telephone reverbere cartons voiture camion benne caisse_armee groupe barriere buisson_0 buisson_1 buisson_2 buisson_3 muret grillage arbre_a arbre_b sapin".split())
for k in SMALL & set(I):
    r = dict(terrasse=1.7, voiture=1.9, camion=2.6, benne=1.8, muret=1.5, grillage=1.).get(k, .55); n = len(I[k])
    I[k] = [q for q in I[k] if not any(math.hypot(q[0] - x, q[1] - y) < 1.2 + r and abs(q[2] - z) < 1.8 for x, y, z in FRONT) and not (k == "terrasse" and any(within(b, q, 1.5) for b in B))]
    if n != len(I[k]): print("devant une porte", k, n - len(I[k]))
from retouches import fix
ROUTES, wires, H2, *_ = fix(I, wires, V, SHOPS, J, H, REAL, SIZE, OUT, DUEL, B, P["place"]); np.save(D + "/hauteur.npy", H2.astype(np.float32))
json.dump(dict(rail=dict(voie=RAIL["rail"], tunnels=RAIL["tunnels"], passages=RAIL["passages"]), helis=HP, shops=SHOPS, duel=DUEL, inst=I, vehicules=V, cibles=C, fils=wires, routes=[[[round(c, 2) for c in p] for p in r] for r in ROUTES], ponts=J["bridge"], demi=HA, grues=GRUES), open(OUT + "/placements.json", "w"), separators=(",", ":"))
# Map seen from above.
S = 1024; m = Image.open(D + "/apercu.jpg").convert("RGB").resize((S, S), Image.LANCZOS); m = Image.eval(m, lambda v: min(255, int(v * 1.25 + 14))); d = ImageDraw.Draw(m); q_ = S / (2 * HA + 1); T = lambda x, y: ((x + HA + .5) * q_, (HA + .5 - y) * q_)
def poly(b, W, L, c, o=(30, 30, 30)): d.polygon([T(*local(b, u * W / 2, v * L / 2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=c, outline=o)
for k in ("sapin", "arbre_a", "arbre_b"):
    for x, y, z, a, s, t in I[k]: X, Y = T(x, y); r = 2.6 * s; d.ellipse([X - r, Y - r, X + r, Y + r], fill=(52, 74, 40) if k == "sapin" else (68, 92, 46))
for r in J["roads"]: d.line([T(p[0], p[1]) for p in r], fill=(74, 74, 76), width=8, joint="curve")
for r in J["roads"]: d.line([T(p[0], p[1]) for p in r], fill=(150, 150, 146), width=1)
poly(DUEL, 27, 76, (60, 74, 90)); poly([QX, QY, 0, 0], 23.7, 54, (150, 148, 142)); poly([QX + 18.05, QY - 1.65, 0, 0], 11, 56, (110, 60, 50)); poly(NQ, 23.7, 54, (150, 148, 142)); poly([*local(NQ, 18.05, -1.65), 0, 90], 11, 56, (110, 60, 50))
for x, y, *_ in I["silo"]: X, Y = T(x, y); d.ellipse([X - 4, Y - 4, X + 4, Y + 4], fill=(180, 184, 186))
for k in BOX[:3]:
    for x, y, z, a, s, t in I[k]: poly([x, y, 0, a], 6, 2.4, dict(conteneur_a=(150, 80, 60), conteneur_b=(70, 100, 130), conteneur_c=(90, 120, 90))[k])
for b in B: poly(b, *SIZE[b[4]], (196, 186, 170) if b[4] != "hangar" else (170, 176, 178))
line_ = [T(p[0], p[1]) for p in RAIL["rail"] if RAIL["tunnels"][0][0] - 4 < p[0] < RAIL["tunnels"][1][0] + 4]; d.line(line_, fill=(58, 48, 42), width=6, joint="curve"); [d.line([line_[i], line_[i + 2]], fill=(214, 206, 194), width=3) for i in range(0, len(line_) - 2, 5)]
for x, y, a in RAIL["tunnels"]: X, Y = T(x, y); d.rectangle([X - 7, Y - 9, X + 7, Y + 9], fill=(40, 40, 42), outline=(214, 206, 194), width=2)
for x, y in HP: X, Y = T(x, y); d.ellipse([X - 15, Y - 15, X + 15, Y + 15], fill=(90, 92, 94), outline=(240, 190, 40), width=2)
for x, y, *_ in GRUES: X, Y = T(x, y); d.rectangle([X - 5, Y - 5, X + 5, Y + 5], fill=(240, 180, 30), outline=(20, 20, 20))
for i in (0, 2): d.line([T(*GRUES[i][:2]), T(*GRUES[i + 1][:2])], fill=(250, 210, 60), width=2)
m.save(OUT + "/carte.webp", quality=84); m.save(OUT + "/carte.jpg")
print({k: len(v) for k, v in sorted(I.items())}, "total", sum(map(len, I.values())), "vehicules", V, "fils", len(wires))
# Soft darkness of the ground against walls and under trees.
from PIL import ImageFilter
m = Image.new("L", (4 * HA + 2, 4 * HA + 2), 255); d = ImageDraw.Draw(m); T = lambda x, y: ((x + HA + .5) * 2, (HA + .5 - y) * 2)
for b in B + [[QX, QY, 0, 0, "quai"], NQ + ["quai"], [-217.5, 244, 0, 0, "cheminee"]]: W, L = SIZE.get(b[4], (23, 53) if b[4] == "quai" else (5, 5)); d.polygon([T(*local(b, u * (W / 2 + .3), v * (L / 2 + .3))) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=70)
for k in BOX[:3] + ["gabions", "voiture"]:
    for x, y, z, a, s, t in I[k]: W, L = (6, 2.4) if k in BOX else (4, 1.3) if k == "gabions" else (1.8, 4.2); d.polygon([T(*local([x, y, 0, a], u * W / 2, v * L / 2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=70)
m = m.filter(ImageFilter.GaussianBlur(1.7)); t = Image.new("L", m.size, 255); d = ImageDraw.Draw(t)
for k in ("sapin", "arbre_a", "arbre_b"):
    for x, y, z, a, s, _ in I[k]: X, Y = T(x, y); r = 4.6 * s; d.ellipse([X - r, Y - r, X + r, Y + r], fill=120)
from PIL import ImageChops
ImageChops.multiply(m, t.filter(ImageFilter.GaussianBlur(3.5))).save(OUT + "/ombre.webp", quality=85)
