"""The big square island: nine places joined by streets, and houses all along the roads. python plan3.py -> plan3.json
Metres, x east, y north. The first road is the ring."""
import json, math, os, random
import numpy as np
R = random.Random(5)
P = dict(metres=True, half=448)
P["cote"] = [(-236, 330), (-196, 372), (-140, 356), (-104, 326), (-60, 352), (-6, 372), (92, 372), (124, 352), (150, 316), (190, 322), (232, 352), (286, 344), (330, 300), (352, 244), (340, 194), (300, 160), (296, 122), (330, 92), (372, 66), (388, 8), (380, -50), (344, -86), (340, -118), (374, -133), (350, -139), (350, -202), (326, -234), (318, -284), (274, -330), (214, -352), (166, -334), (128, -300), (92, -312), (62, -356), (6, -384), (-52, -368), (-104, -346), (-150, -372), (-214, -390), (-276, -366), (-318, -316), (-322, -252), (-298, -196), (-312, -140), (-352, -108), (-362, -50), (-330, -8), (-338, 34), (-376, 78), (-388, 140), (-354, 192), (-308, 214), (-300, 262), (-274, 306)]
P["lac"] = [(-116, 152), (-84, 138), (-72, 106), (-82, 74), (-108, 56), (-140, 66), (-154, 98), (-144, 134)]
P["riviere"] = [dict(l=10, p=[(-72, 400), (-76, 340), (-104, 296), (-84, 250), (-90, 214), (-120, 184), (-114, 146)]),
                dict(l=11, p=[(-112, 60), (-84, 34), (-86, 0), (-108, -36), (-84, -80), (-62, -120), (-90, -166), (-72, -214), (-74, -250), (-96, -296), (-84, -345), (-90, -400)])]
ring = [(-176, 214), (-128, 240), (-88, 236), (-44, 222), (0, 236), (44, 262), (96, 250), (134, 214), (186, 206), (230, 188), (248, 148), (232, 104), (240, 56), (270, 20), (262, -32), (228, -64), (222, -112), (256, -152), (244, -206), (196, -232), (150, -220), (108, -240), (60, -262), (10, -256), (-34, -234), (-74, -236), (-112, -246), (-158, -276), (-210, -268), (-238, -226), (-218, -172), (-228, -120), (-270, -78), (-262, -24), (-248, 24), (-276, 74), (-282, 122), (-246, 158), (-210, 184), (-176, 214)]
MAIN = [ring,
 [(44, 262), (62, 214), (40, 172), (14, 134), (26, 92), (30, 60)], [(24, -22), (12, -58), (32, -98), (52, -136), (30, -180), (6, -214), (10, -256)],
 [(-248, 24), (-206, 4), (-160, 22), (-122, 12), (-84, 16), (-46, 26), (-12, 22)], [(72, 18), (104, 30), (140, 10), (180, 26), (216, 46), (240, 56)],
 [(14, 134), (62, 128), (100, 146), (146, 126), (190, 142), (248, 148)], [(32, -98), (78, -84), (116, -112), (164, -92), (222, -112)],
 [(-228, -120), (-184, -132), (-160, -100), (-134, -138), (-152, -186), (-128, -216), (-112, -246)], [(-246, 158), (-206, 136), (-204, 96), (-176, 64), (-160, 22)]]
STREET = [  # centre: a round place with streets like a star
 [(30 + 42 * math.cos(a), 20 + 42 * math.sin(a)) for a in [i * math.pi / 8 + .1 for i in range(17)]], [(-6, 44), (-34, 66), (-30, 104), (14, 134)], [(60, -9), (86, -38), (74, -68), (32, -98)], [(62, 47), (92, 72), (90, 108), (62, 128)], [(-4, -5), (-36, -30), (-28, -66), (12, -58)],
 # south
 [(-34, -234), (-46, -280), (-14, -320), (34, -326), (70, -300), (60, -262)], [(-14, -320), (6, -290), (10, -256)], [(-34, -234), (-30, -196), (30, -180), (74, -192), (108, -240)],
 # north
 [(-44, 222), (-40, 276), (0, 304), (56, 310), (96, 290), (96, 250)], [(0, 304), (8, 270), (0, 236)], [(0, 236), (-8, 196), (40, 172)], [(62, 214), (92, 196), (134, 214)],
 # west, by the sea
 [(-276, 74), (-316, 60), (-300, 22), (-248, 24)], [(-262, -24), (-306, -52), (-322, -86), (-270, -78)], [(-282, 122), (-326, 110), (-340, 146), (-300, 172), (-246, 158)],
 # south west
 [(-238, -226), (-280, -240), (-290, -290), (-256, -336), (-206, -340), (-168, -314), (-158, -276)], [(-256, -336), (-236, -300), (-210, -268)],
 # building site, base, port
 [(186, 206), (190, 252), (222, 290), (268, 294), (298, 256), (280, 214), (230, 188)], [(270, 4), (296, -6), (338, -6)], [(256, -152), (284, -164), (312, -156)], [(244, -206), (276, -222), (270, -272), (226, -296), (190, -274), (196, -232)]]
P["route"] = MAIN + STREET
TOWN = {*range(len(MAIN), len(P["route"]))}
P["chemin"] = [[(100, 146), (108, 100), (104, 30)], [(146, 126), (160, 80), (140, 10)], [(116, -112), (108, -50), (104, 30)], [(164, -92), (170, -30), (180, 26)], [(116, -112), (120, -170), (150, -220)], [(164, -92), (186, -160), (196, -232)], [(-160, -100), (-170, -40), (-206, 4)], [(-122, 12), (-126, -50), (-160, -100)], [(-176, 214), (-206, 236)], [(-46, 26), (-54, 80), (-30, 104)], [(134, 214), (150, 170), (146, 126)], [(-204, 96), (-240, 100), (-276, 74)], [(-152, -186), (-190, -200), (-238, -226)]]
P["villes"] = [(30, 20, 60, 60), (12, -282, 44, 34), (30, 270, 56, 34), (-234, -296, 42, 34), (242, 248, 44, 38), (240, -244, 36, 34)]
P["collines"] = [(140, 172, 10, 28), (126, 72, 12, 30), (140, -44, 12, 32), (90, -150, 9, 26), (190, -170, 9, 26), (-184, -170, 10, 28), (-190, -52, 12, 32), (-150, 100, 6, 22), (-170, 168, 9, 28), (-52, 128, 9, 26), (-40, -130, 10, 30), (196, 90, 9, 26), (290, -100, 7, 20), (-330, 150, 6, 20), (-320, -20, 6, 18), (-160, 312, 7, 24), (190, 290, 6, 18), (-180, -340, 5, 18), (60, -40, 5, 16), (-30, 176, 7, 22), (300, 60, 6, 20)]
P["collines"] = [(x, y, round(z * 1.6, 1), round(r * 1.08)) for x, y, z, r in P["collines"]]      # hills one really climbs
P["plats"] = [(338, -170, 17), (338, -188, 15), (22, 350, 14), (46, 348, 14), (68, 344, 10), (-238, 250, 10), (-220, 244, 8), (286, 60, 11), (120, -262, 11), (-140, 296, 11), (-262, -176, 11), (74, -158, 7), (180, 60, 7), (244, 218, 7), (118, 174, 7), (-201, 268, 19), (-170, 268, 19), (-139, 268, 17), (54, 285, 24), (128, 70, 7), (-196, -48, 7), (120, -196, 11), (-214, 122, 5), (-20, 262, 5), (-172, 170, 5), (292, -98, 5)]
FIXED = [["usine", -246, 234, 0], ["hangar", 318, -6, 0], ["chantier", 246, 254, 12], ["eglise", 30, 39.3, 0], ["mairie", 4.7, 21.8, 63], ["commerce", 56.2, 20.9, -66], ["maison_bourg", 8.1, 2.9, 106], ["epicerie", 48.2, 1.2, -113], ["etage", 9.0, 41.7, 33], ["residence", 52.8, 39.2, -37], ["station", 262, 116, 84], ["station", -170, -4, 180], ["entrepot", 300, -192, 90], ["entrepot", 238, -254, 30],
 ["centre", 54, 285, 0], ["depot", -201, 268, 0], ["depot", -170, 268, 0], ["depot", -139, 268, 0], ["controle", 128, 70, 100], ["controle", -196, -48, -80], ["vieille_station", 120, -198, 200], ["chateau_eau", -214, 122, 0], ["chateau_eau", -20, 262, 0], ["antenne", -172, 170, 0], ["antenne", 292, -98, 20],
 ["manufacture", -206, 226, 0], ["manufacture", 222, -272, 100], ["halle", 300, 200, 60], ["minoterie", -150, 196, 25], ["guet", 172, -160, 30], ["guet", -166, -160, 80], ["guet", -40, 128, 10], ["guet", 192, 96, 50], ["guet", -330, 210, 20], ["maison_bois", 150, -40, 200], ["epicerie", -118, 214, 160], ["epicerie", 176, 30, 180], ["garage", -4, -20, 45]]
P["place"] = (30, 20, 37.2)      # the paved square inside the round road
P["rail"] = [(-336, -4), (-318, -4), (-296, -4), (-272, -4), (-252, -12), (-238, -34), (-226, -64), (-202, -86), (-174, -84), (-154, -62), (-142, -40), (-124, -31), (-105, -31), (-84, -31), (-66, -42), (-56, -70), (-40, -102), (-10, -122), (24, -122), (58, -124), (86, -118), (102, -96), (108, -66), (120, -36), (146, -20), (174, -26), (192, -50), (210, -72), (240, -86), (268, -80), (292, -66), (318, -62), (340, -62), (358, -62)]      # the railway winds from one tunnel to the other
P["tunnel"] = [(-296, -4, 180), (318, -62, 0)]      # mouth, and where it goes in
P["mur"] = [[(130, 50), (150, 56)], [(100, 88), (116, 98)], [(120, -40), (130, -60)], [(-190, -80), (-176, -90)], [(-190, 60), (-198, 74)], [(150, -130), (160, -146)], [(-60, 100), (-54, 84)], [(180, 104), (196, 110)], [(-150, 180), (-136, 176)], [(-176, -146), (-182, -160)]]
P["arbres"] = [[(-6, 100), (0, 122)], [(100, 50), (120, 40)], [(40, -60), (50, -80)], [(-60, 40), (-46, 44)], [(150, 200), (180, 192)], [(-222, 40), (-228, 64)], [(-250, -110), (-240, -94)], [(130, -210), (150, -200)]]
P["bois"] = [(142, 174, 36), (128, 74, 34), (140, -44, 42), (90, -152, 32), (190, -168, 36), (-186, -166, 36), (-192, -52, 40), (-150, 100, 24), (-170, 170, 36), (-52, 128, 34), (-40, -134, 38), (196, 92, 32), (292, -100, 26), (-332, 140, 30), (-328, -20, 24), (-150, 316, 36), (186, 292, 28), (-186, -346, 30), (62, -44, 20), (-24, 180, 24), (304, 60, 24), (200, -320, 28), (-110, -300, 32), (-90, -180, 24), (300, 320, 22), (-270, -180, 26), (-90, 300, 24), (90, -270, 18), (-330, 190, 22)]

def smooth(p, step=1.):
    q, n = [], len(p)
    for i in range(n - 1):
        a, b, c, d = [np.array(p[min(max(k, 0), n - 1)], float) for k in (i - 1, i, i + 1, i + 2)]
        for t in np.linspace(0, 1, 12, endpoint=False): q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    q.append(np.array(p[-1], float)); q = np.array(q); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.arange(0, s[-1], step); return np.c_[np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])]
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan")); from tailles import SIZE, PRETES
roads = [smooth(r) for r in P["route"]]; ALL = np.vstack(roads); RAIL = smooth(P["rail"]); water = np.vstack([smooth(r["p"]) for r in P["riviere"]] + [smooth(P["lac"] + P["lac"][:1])])
from math import cos, sin, radians
def corners(x, y, k, a, g=0): W, L = SIZE[k]; c, s = cos(radians(a)), sin(radians(a)); return [np.array((x + u * c - v * s, y + u * s + v * c)) for u, v in ((-W / 2 - g, -L / 2 - g), (W / 2 + g, -L / 2 - g), (W / 2 + g, L / 2 + g), (-W / 2 - g, L / 2 + g))]
def edge(x, y, k, a): c = corners(x, y, k, a); return np.array([c[i] * (1 - t) + c[(i + 1) % 4] * t for i in range(4) for t in (0, .25, .5, .75)])
def hit(p, q):
    for r in (p, q):
        for i in range(2):
            n = r[i + 1] - r[i]; n = np.array((-n[1], n[0])); a, b = [v @ n for v in p], [v @ n for v in q]
            if max(a) < min(b) or max(b) < min(a): return False
    return True
_c = np.mean(P["lac"], 0); _d = np.array(P["lac"], float) - _c; _t = np.arctan2(_d[:, 1], _d[:, 0]); _r = float(np.hypot(*_d.T).mean())      # a lake with bays, not a circle
P["lac"] = [(round(float(_c[0] - 3 + _r * .92 * k * math.cos(t)), 1), round(float(_c[1] + _r * 1.06 * k * math.sin(t)), 1)) for t in np.linspace(0, 2 * math.pi, 36, endpoint=False) for k in [1 + .15 * math.sin(2 * t + 2.2) + .13 * math.sin(3 * t + .6) + .06 * math.sin(5 * t)]]
coast = np.array(P["cote"], float)
lake = np.array(P["lac"], float)
def inside(p, shape=None):
    x, y = p; c = False; shape = coast if shape is None else shape
    for i in range(len(shape)):
        (a, b), (d, e) = shape[i], shape[i - 1]
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
cd = np.vstack([np.linspace(coast[i - 1], coast[i], 30) for i in range(len(coast))])
B = [list(b) for b in FIXED]; box = [corners(b[1], b[2], b[0], b[3], .8) for b in B]
KEEP = [(x, y, r + 2) for x, y, r in P["plats"]] + [(318, -30, 26), (292, 10, 22), (324, 26, 22), (-238, 212, 16), (-216, 234, 12), (30, 20, 37), (-308, -4, 20), (332, -62, 20)]
def fits(x, y, k, a, gap):
    e = edge(x, y, k, a)
    if inside((x, y), lake) or k not in ("guet", "antenne") and any(math.hypot(x - u, y - v) < r * .85 for u, v, _, r in P["collines"]): return False
    if any(not inside(p) for p in e) or min(np.hypot(*(cd - p).T).min() for p in e) < 14: return False
    if min(np.hypot(*(water - p).T).min() for p in e) < 13 or min(np.hypot(*(ALL - p).T).min() for p in e) < 5.6: return False
    if min(np.hypot(*(RAIL - p).T).min() for p in e) < 6: return False
    if any(math.hypot(x - u, y - v) < r + max(SIZE[k]) * .5 for u, v, r in KEEP): return False
    q = corners(x, y, k, a, gap); return not any(hit(q, b) for b in box)
def add(k, x, y, a): B.append([k, round(float(x), 2), round(float(y), 2), round(float(a), 1)]); box.append(corners(x, y, k, a, .8))
def along(i, kinds, gap, chance, start=8):
    r = roads[i]
    for side in (-1, 1):
        s = start; n = 0
        while s < len(r) - 6:
            k = kinds[(n + i + (side > 0) * 3) % len(kinds)]; W, L = SIZE[k]; j = int(min(len(r) - 2, s + W / 2)); t = r[j + 1] - r[j]; t /= np.linalg.norm(t); m = np.array((-t[1], t[0])) * side; back = R.uniform(6.6, 7.6) if i in TOWN or gap < 5 else R.uniform(8, 14); x, y = r[j] + m * (back + L / 2); a = math.degrees(math.atan2(-m[0], m[1]))
            if R.random() > chance: s += 12; continue
            if fits(x, y, k, a, gap * .5): add(k, x, y, a); s += W + gap + R.uniform(0, 2.5); n += 1
            else: s += 3
def pool(t): return [k for q in t.split() for k in [q.split("*")[0]] * int((q.split("*") + [1])[1])]
CITY = pool("immeuble*2 commerce*2 residence maison_bourg*2 etage garage immeuble_angle*2 maison ferme_blanche immeuble_pierre maison etage immeuble_ocre residence maison_bourg")
VILL = pool("etage commerce maison*2 maison_russe residence garage chalet maison_bois ferme_blanche epicerie isba maison_bardage maison_bourg villa longere baraque_bois maison_verte cabane")
SITE = pool("prefa_double*2 baraque prefa garage entrepot cabane_tole tente auvent bricole"); PORT = pool("entrepot*2 prefa_double garage baraque commerce cabane_tole bricole auvent")
WILD = pool("maison_bois cabanon etage maison_russe isba epicerie maison baraque chalet residence longere prefa_double tente garage maison_verte vieille_ferme maison_bardage maison_ruine maison_brulee maison_rondins ferme_blanche villa bricole grange_verte grange_atelier baraque_bois cabane_tole manoir")
N = len(MAIN); LAST = {}
def near(k, x, y, r, gap=2):
    """One building wanted around a place, turned to the road."""
    best = None
    for t in range(900):
        u, v = x + R.uniform(-r, r), y + R.uniform(-r, r); d = np.hypot(*(ALL - (u, v)).T); j = d.argmin(); a = math.degrees(math.atan2(ALL[j][0] - u, -(ALL[j][1] - v)))
        s = math.hypot(u - x, v - y) + .4 * d[j]
        if (best is None or s < best[0]) and fits(u, v, k, a, gap): best = (s, u, v, a)
    if best: add(k, *best[1:])
    else: print("PAS DE PLACE", k, x, y)
near("eglise_ruine", 180, -308, 40, 5); near("chapelle", -306, 194, 40, 4); near("chapelle_lierre", 160, 96, 40, 4); near("phare", 304, 306, 45, 3); near("phare", -330, -104, 50, 3)
for x, y in ((286, -70), (170, 312), (-60, -330)): near("bunker", x, y, 45, 3)
for x, y in ((-304, 46), (-120, -330)): near("villa", x, y, 45, 3)
near("manoir", 150, -120, 40, 3)
for x, y in ((176, -60), (118, 190), (-150, -60)):          # farms: a barn, a house, a greenhouse, a wind pump
    near("grange_verte", x, y, 40, 4); near(R.choice(("ferme_blanche", "longere", "vieille_ferme", "maison_verte")), x + 16, y, 34, 3); near("eolienne", x, y + 14, 34, 1); near("serre", x - 12, y - 8, 34, 1)
for x, y in ((-10, -280), (240, 280)): near("kiosque", x, y, 24, .6)
def along(i, kinds, gap, chance, start=8):
    r = roads[i]
    for side in (-1, 1):
        s = start; bag = []
        while s < len(r) - 6:
            if not bag: bag = kinds[:]; R.shuffle(bag)
            k = next((q for q in bag if min([math.hypot(r[int(s)][0] - b[1], r[int(s)][1] - b[2]) for b in B if b[0] == q] + [999]) > (60 if q in PRETES else 30)), bag[0]); bag.remove(k)   # never twice the same side by side
            W, L = SIZE[k]; j = int(min(len(r) - 2, s + W / 2)); t = r[j + 1] - r[j]; t /= np.linalg.norm(t); m = np.array((-t[1], t[0])) * side; back = R.uniform(6.6, 7.6) if i in TOWN or gap < 5 else R.uniform(8, 14); x, y = r[j] + m * (back + L / 2); a = math.degrees(math.atan2(-m[0], m[1]))
            if R.random() > chance: s += 12; continue
            if fits(x, y, k, a, gap * .5): add(k, x, y, a); s += W + gap + R.uniform(0, 2.5)
            else: s += 3
for u, v in ((-326, 150), (322, -226), (-130, -352), (316, 236), (170, -330)):      # hamlets of two or three chalets at the edge of the island
    for k in R.sample(["chalet", "chalet", "isba", "baraque_bois", "cabanon", "maison_russe"], R.choice((2, 3))): near(k, u, v, 26, 3)
# Few houses, close together where people live; open country everywhere else.
along(N, CITY, 16, .42, 10)
for i in range(N + 1, N + 5): along(i, CITY, 14, .24)
for i in range(N + 5, N + 8): along(i, CITY, 14, .24)
for i in range(N + 8, N + 12): along(i, VILL, 18, .15)
for i in range(N + 12, N + 15): along(i, VILL, 18, .14)
for i in (N + 15, N + 16): along(i, VILL, 16, .18)
along(N + 17, SITE, 14, .22); along(N + 18, ["caserne"], 6, 1); along(N + 19, PORT, 10, .5); along(N + 20, PORT, 14, .25)
for i in (1, 2, 3, 4): along(i, VILL, 40, .05)
along(0, WILD + ["caserne", "entrepot"], 70, .025)
for i in (5, 6, 7, 8): along(i, WILD, 60, .035)
# Second row: small sheds and cabins behind the houses, farms away from the roads.
for k, n, lim in (("cabane", 1, (11, 30)), ("prefa", 1, (10, 26)), ("cabane_tole", 1, (11, 40)), ("auvent", 1, (11, 40)), ("maison_ruine", 1, (24, 62)), ("maison_brulee", 1, (24, 62)), ("maison_rondins", 1, (24, 62)), ("tente", 2, (14, 40))):
    c = 0
    for _ in range(1500):
        if c >= n: break
        x, y = R.uniform(-370, 370), R.uniform(-370, 370); d = np.hypot(*(ALL - (x, y)).T); j = d.argmin(); a = math.degrees(math.atan2(ALL[j][0] - x, -(ALL[j][1] - y)))
        if lim[0] < d[j] < lim[1] and min(math.hypot(x - b[1], y - b[2]) for b in B) > (9 if lim[0] < 15 else 24) and fits(x, y, k, a, 1): add(k, x, y, a); c += 1
print('surface', .5 * abs(sum(coast[i-1][0]*coast[i][1]-coast[i][0]*coast[i-1][1] for i in range(len(coast)))));P["batiments"] = B; from collections import Counter; print(len(B), Counter(b[0] for b in B))
# Two capes behind the tunnels: room for real hills.
CAP = {(-352, -108): (-378, -106), (-362, -50): (-408, -52), (-330, -8): (-416, -8), (-338, 34): (-410, 36), (-376, 78): (-396, 84), (388, 8): (404, 10), (380, -50): (416, -46), (344, -86): (416, -84), (340, -118): (400, -116)}
P["cote"] = [CAP.get(tuple(p), tuple(p)) for p in P["cote"]]
json.dump(P, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan3.json"), "w"))
from PIL import Image, ImageDraw
im = Image.new("RGB", (897, 897), (60, 100, 125)); d = ImageDraw.Draw(im); T = lambda p: [(x + 448, 448 - y) for x, y in p]
d.polygon(T(coast), fill=(96, 110, 66))
for r in P["riviere"]: d.line(T(smooth(r["p"])), fill=(60, 100, 140), width=11)
d.polygon(T(P["lac"]), fill=(60, 100, 140))
for r in roads: d.line(T(r), fill=(50, 50, 52), width=7)
d.line(T(RAIL), fill=(230, 60, 200), width=4)
FX = {b[0] for b in FIXED}
for v in range(-400, 401, 50): d.line(T([(v, -448), (v, 448)]), fill=(90, 120, 90)); d.line(T([(-448, v), (448, v)]), fill=(90, 120, 90)); d.text(T([(v, 440)])[0], str(v)); d.text(T([(-446, v)])[0], str(v))
for u, v, z, r in P["collines"]: d.ellipse([*T([(u - r, v + r)])[0], *T([(u + r, v - r)])[0]], outline=(200, 170, 60))
C = dict(immeuble=(220, 120, 90), residence=(220, 170, 90), entrepot=(130, 150, 170), prefa=(90, 160, 220), prefa_double=(90, 160, 220), eglise=(255, 255, 255), station=(240, 60, 60), chantier=(240, 200, 60))
for b in B: d.polygon([tuple(v) for v in T(corners(b[1], b[2], b[0], b[3]))], fill=C.get(b[0], (205, 195, 175)), outline=(20, 20, 20))
im.save("/tmp/claude-0/s/676820219990/scratchpad/m.jpg")
