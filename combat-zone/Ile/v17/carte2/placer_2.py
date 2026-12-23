"""Where everything stands on the second map. python placer_2.py <folder of terrain_2.py> <folder of the packs> <out folder>: placements_2.json, carte_2.webp, ombre_2.webp, hauteur_2.bin
One line per object: x, y, z, turn in degrees, scale, tint."""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tailles_2 import SIZE, PRETES
D, PK, OUT = sys.argv[1:4]; P = json.load(open(D + "/plan2.json")); Z = np.load(D + "/champs.npz"); F = {k: Z[k] for k in Z.files}; H = F["H"]; land, river, road, path, pad, slope, neige, or_, basin = [F[k] for k in ("land", "river", "road", "path", "pad", "slope", "neige", "or_", "basin")]
J = json.load(open(D + "/terrain.json")); RAIL = json.load(open(D + "/rail.json")); R = random.Random(11); HA = 448; cos, sin, rad, deg = math.cos, math.sin, math.radians, math.degrees
NAMES = {}
for f in sorted(os.listdir(PK)):
    if f.endswith(".json"):
        j = json.load(open(f"{PK}/{f}"))
        if "assets" in j: NAMES.update({n: f for n in j["assets"]})
def at(G, x, y):
    c, r = min(max(x + HA, 0), 2 * HA - .01), min(max(HA - y, 0), 2 * HA - .01); i, j = int(r), int(c); a, b = r - i, c - j; return float((G[i, j] * (1 - b) + G[i, j + 1] * b) * (1 - a) + (G[i + 1, j] * (1 - b) + G[i + 1, j + 1] * b) * a)
h = lambda x, y: at(H, x, y)
class Hash:
    """Round places already taken, found by squares of 12 m."""
    def __init__(s): s.g = {}
    def add(s, x, y, r):
        for i in range(int((x - r) // 12), int((x + r) // 12) + 1):
            for j in range(int((y - r) // 12), int((y + r) // 12) + 1): s.g.setdefault((i, j), []).append((x, y, r))
    def free(s, x, y, r):
        for i in range(int((x - r) // 12), int((x + r) // 12) + 1):
            for j in range(int((y - r) // 12), int((y + r) // 12) + 1):
                for a, b, c in s.g.get((i, j), ()):
                    if (x - a) ** 2 + (y - b) ** 2 <= max(0, r + c) ** 2: return False
        return True
T_, THINGS_ = Hash(), Hash(); I = {}; free = lambda x, y, r: T_.free(x, y, r)
def take(x, y, r): T_.add(x, y, r); THINGS_.add(x, y, r)
def put(n, x, y, a=0, z=None, s=1, t=0, r=0):
    assert n in NAMES, n; I.setdefault(n, []).append([round(x, 2), round(y, 2), round(h(x, y) if z is None else z, 3), round(a, 1), round(s, 2), t]); take(x, y, r) if r else None
def local(b, x, y): a = rad(b[3]); return b[0] + x * cos(a) - y * sin(a), b[1] + x * sin(a) + y * cos(a)
def items(t, b=(0, 0, 0, 0), z=None):
    """A small drawing in words: "name x y degrees height;…" around a place."""
    for q in t.split(";"):
        q = q.split()
        if q: x, y = local(b, float(q[1]), float(q[2])); g = h(x, y) if z is None else z; put(q[0], x, y, b[3] + (float(q[3]) if len(q) > 3 else R.uniform(0, 360)), g + (float(q[4]) if len(q) > 4 else 0), 1, R.randrange(5), 1.1)
pts = [(q[0], q[1], q[2], b, i) for i, (r, f) in enumerate(zip(J["roads"], J["bridge"])) for q, b in zip(r, f)]; ROADS = P["nom_route"]
REAL = json.load(open(PK + "/portes_2.json")); DOORS = {k: [(x, y) for x, y, s in v] for k, v in REAL.items()}; DOORS["prefa_double"] = DOORS["prefa_double"] + [(-4.3, -1.05), (-3.2, -1.6)]
# ---------- Buildings ----------
B = []; via = RAIL["viaduc"]
for k, x, y, a in P["batiments"]:
    W, L = SIZE[k]; b0 = (x, y, 0, a)
    if k == "viaduc": put(k, via[0], via[1], via[3], via[2]); B.append([via[0], via[1], via[2], via[3], k]); continue
    if k == "digue": put(k, x, y, a, 31.4); B.append([x, y, 31.4, a, k]); [take(*local(b0, u, -4), 9) for u in range(-42, 43, 7)]; continue
    g = [local(b0, u * W / 2, v * L / 2) for u in (-1, -.5, 0, .5, 1) for v in (-1, 0, 1)]; hs = sorted(h(*p) for p in g); dp = [h(*local(b0, u, v + (-1.2 if v < 0 else 1.2))) for u, v in DOORS.get(k, [])[:3]]
    z = float(np.median(hs)) if not dp else .5 * float(np.median(hs)) + .5 * float(np.median(dp)); z = max(z, hs[-1] - .45)
    if k in ("hall_acier", "poste_radar"): z += .1
    if k == "halle_peage": q = min(pts, key=lambda q: math.hypot(q[0] - x, q[1] - y)); z = q[2] + .01
    B.append([x, y, z, a, k]); put(k, x, y, a, z, 1, R.randrange(5)); m = max(1, round(W / L)); m2 = max(1, round(L / W)); [T_.add(*local(b0, (u + .5) * W / m - W / 2, (v + .5) * L / m2 - L / 2), math.hypot(W / m, L / m2) / 2 + .4) for u in range(m) for v in range(m2)]
    if hs[-1] - hs[0] > 1.6: print("pente sous", k, round(x), round(y), round(hs[-1] - hs[0], 2))
HOUSE_ = [b for b in B if b[4] not in ("viaduc", "digue", "halle_peage")]; BG = {}
for b in HOUSE_:
    for i in range(int((b[0] - 22) // 24), int((b[0] + 22) // 24) + 1):
        for j in range(int((b[1] - 22) // 24), int((b[1] + 22) // 24) + 1): BG.setdefault((i, j), []).append(b)
def hors(x, y, r):
    """Beside the houses, measured on their real shape, and away from every other thing."""
    for b in BG.get((int(x // 24), int(y // 24)), ()):
        W, L = SIZE[b[4]]; dx, dy = x - b[0], y - b[1]; c, s_ = cos(rad(b[3])), sin(rad(b[3])); u, v = dx * c + dy * s_, dy * c - dx * s_
        if abs(u) < W / 2 + r and abs(v) < L / 2 + r: return False
    return THINGS_.free(x, y, r)
def dry(x, y, l=3., r=1.5): return at(land, x, y) > l and at(river, x, y) < -r and at(basin, x, y) < .4
def door(X, Y, m=2.2):
    for b in BG.get((int(X // 24), int(Y // 24)), ()):
        for c, d in DOORS.get(b[4], [(0, -SIZE[b[4]][1] / 2 - .4)]):
            q = local(b, c, d)
            if math.hypot(X - q[0], Y - q[1]) < m: return True
    return False
BOX = ["conteneur_a", "conteneur_b", "conteneur_c", "conteneur_b"]
def stack(x, y, z, n, a=0):
    for k in range(n): put(R.choice(BOX), x + R.uniform(-.05, .05), y + R.uniform(-.06, .06), a + R.choice((0, 180)), z + 2.6 * k, 1, R.randrange(5))
    take(x, y, 2.6)
def nb(k, x, y): return min((b for b in B if b[4] == k), key=lambda b: math.hypot(b[0] - x, b[1] - y))      # the building of this kind near there
# ---------- PORT-MÉRAL ----------
QZ = 3.0; Q1, Q2 = [120., -291., 0, -90], [175.2, -291., 0, -90]
for q in (Q1, Q2): put("quai", q[0], q[1], -90, QZ); [take(q[0] + u, q[1] + 1, 9) for u in range(-22, 23, 11)]
put("cargo", *local(Q1, 18.05, -1.65), -90, 0)
for v, ns in ((-14.2, (1, 2, 1)), (-7.6, (2, 3, 2)), (-1., (3, 2, 1)), (7.8, (1, 1, 2))):
    for n, x in zip(ns, (-2.5, .2, 2.9)): stack(*local(local(Q1, 18.05, -1.65) + (0, -90), x, v), 3.4, n, 0)
for x in (100, 141, 186): put("grue_quai", x, -291.5, -90, QZ + .02, 1, 0, 0)
for x, y, n, a in ((112.5, -283.4, 3, 0), (119, -283.4, 2, 0), (125.5, -283.4, 1, 0), (112.5, -286.2, 2, 0), (119, -286.2, 1, 0), (155, -283.4, 2, 0), (161.5, -283.4, 3, 0), (168, -283.4, 2, 0), (161.5, -286.2, 2, 0), (168, -286.2, 1, 0), (174, -299, 1, 0), (155, -298.8, 1, 0), (197.8, -284, 2, 90), (200.8, -284, 1, 90), (116, -258.6, 1, 0), (188.4, -256, 2, 90), (191.2, -256, 1, 90), (219, -262, 1, 78)): stack(x, y, QZ if y < -279 else h(x, y) - .02, n, a)
put("conteneur_ouvert", 148.4, -284.4, 90, QZ, 1, 0, 3); items("caisse 131 -296;caisse_b 132.4 -295.4;fut 152 -293;fut 152.8 -293.5;fut 152.2 -294.2;caisse_armee 179.5 -296 10;pneu 166 -296;groupe 184 -299.6 0;barriere 128 -299.8 0;barriere_b 138 -300 0;cartons 176 -285 0;tonneaux 192.5 -297 30;chariot 158 -293 70;chariot 146 -297 200", z=QZ)
for x in (96, 118, 140, 162, 184, 200): put("lampadaire", x, -280.6, -90, QZ)
items("chariot 122 -259 160;camion 150 -260.6 88;camion 212 -256 176;caisse_b 141.5 -258.6 0;caisse_b 143 -258.4 0;caisse 172 -254.6 0;caisse 173.4 -254.8 0;balisage 104 -270.5 0;barriere_ville 128 -271.6 0;barriere_ville 131 -271.6 0;barrage 186 -272 0;benne_usee 189.6 -249 90;fourgon 100 -260 20;tas_sable 226 -272 0")
for x, y, a, k, z in ((64, -317, 60, "chalutier", 0), (84, -326, 95, "chalutier_rouge", -1.5), (47, -326, 20, "bateau_peche", -.75), (28, -331, 140, "bateau_peche", -.75), (-22, -354, 200, "chalutier", 0), (-34, -372, 100, "bateau_peche", -.75), (232, -352, 175, "chalutier", 0), (212, -322, 100, "bateau_peche", -.75)): put(k, x, y, a, z)
for x, y in ((38, -345), (98, -352), (218, -372), (150, -352)): put("balise", x, y, R.uniform(0, 360), 0)
jet = lambda x, y, a, n=1: [put("jetee", x - sin(rad(a)) * 18 * i, y + cos(rad(a)) * 18 * i, a, .62) for i in range(n)]
jet(56, -314, 180); jet(-39, -344, 118)
# ---------- ACIÉRIE CORVANNE ----------
for x0, y0, a, n in ((262, -172, 0, 0), (327, -174, 0, 2), (276, -168, 0, 0)): [put("tuyaux_haut", x0 + 12 * i * cos(rad(a)), y0 + 12 * i * sin(rad(a)), a, h(x0 + 12 * i, y0) - .02) for i in range(n)]
for y in (-190.5, -178.5): put("tuyaux_haut", 349.4, y, 90, h(349.4, y) - .02)
items("""conteneur_a 252 -194 0;conteneur_b 252 -196.8 2;conteneur_c 270 -206 90;conteneur_b 273 -206 90;conteneur_ouvert 262 -152 90;chariot 270 -160 70;chariot 312 -166 200;camion 300 -168 92;camion 268 -196 170;caisse_b 276 -165 0;caisse_b 277.6 -165 0;caisse 283 -166.6 0;tas_sable 312 -128 0;tas_terre 304 -127 0;bulldozer 318 -132 200;benne_usee 262 -164 90;benne_noire 262 -167 90;futs_peints 306 -164.6 0;tonneaux 278 -169.6 0;groupe 296 -165 0;echafaudage 314.6 -186 90;balisage 262 -140 0;barrage 266 -136 0;barrage 268 -136 0;caisse_armee 310 -174 0;armoire 269.6 -146 90;fut 314 -150 0;fut 314.7 -150.6 0;fut 314 -151.4 0;pneu 260 -200;pneu 260.8 -200.6;conteneur_a 324 -196 90;conteneur_c 327 -196 90;conteneur_a 324 -196 90 2.6;auto_blanche 252 -152 0;auto_bleue 248 -158 90;camion_armee 332 -206 60""")
# ---------- BATTERIE DU CAP ----------
b = nb("bunker", 316, -352); items("gabions 309 -346 100;gabions 308 -350 90;sacs_sable 322 -338 200;sacs_sable 311 -360 100;herissons 330 -330 30;caisse_armee 320 -344 0;caisse_armee 321.4 -344 10;break_armee 340 -340 30;camion_armee 332 -318 140;gabions 340 -360 20;gabions 344 -358 30;groupe 348 -346 0;jerrican 349 -345;fut 330 -352")
# ---------- CAMP VALTOUR ----------
C0 = (-288., -274., 0, 21.5); put("avion", *local(C0, -22, 9), 21.5 + 150, 14.5 + 3.3); take(*local(C0, -22, 9), 9); [take(*local(C0, t, 0), 11) for t in range(-116, 117, 10)]
items("gabions -98 20 0;gabions -94 20 0;camion_armee -78 14 80;camion_armee -78 19 82;break_armee 30 16 100;conteneur_a 48 20 0;conteneur_c 48 23 0;conteneur_a 48 20 0 2.6;caisse_armee 36 26 0;caisse_armee 37.4 26 0;caisse_armee 36.6 27.2 0;chariot -34 14 60;fut -31 20 0;fut -30.2 20.4 0;groupe 24 24 0;bulldozer 74 22 190;sacs_sable 84 14 0;sacs_sable 20 -20 180;herissons 104 12 60;gabions 62 -16 0;gabions 58 -16 0;tonneaux 6 17 0;balisage -112 14 0;lampadaire -76 18 -90;lampadaire -33 18 -90;lampadaire 28 18 -90;lampadaire 70 18 -90;caisse_b 44 28 0;jerrican 35 24 0", C0)
for t in range(-112, 113, 28): [put("borne_feu", *local(C0, t, e * 10), 21.5) for e in (-1, 1)]
b = nb("hangar", -332, -253); items("caisse_armee -11 -12 0;caisse_armee -11 -10.6 0;chariot 9 10 100;camion_armee 2 4 184;fut 13 -13 0;caisse 12 12 0", (b[0], b[1], 0, b[3]), b[2] + .02); b = nb("hangar", -297, -239); items("helico_epave 0 0 40;caisse_armee 11 12 0;echafaudage -9 9 0;conteneur_ouvert 10 -8 90;pneu -12 -12;pneu -11.2 -12" if "helico_epave" in NAMES else "break_armee 0 0 40;caisse_armee 11 12 0;echafaudage -9 9 0;conteneur_ouvert 10 -8 90;pneu -12 -12;pneu -11.2 -12", (b[0], b[1], 0, b[3]), b[2] + .02)
# ---------- SCIERIE DE BOIS-DORÉ ----------
items("""tas_planches -262 -54 0;tas_planches -262 -56.4 0;tas_planches -257 -54 4;tas_planches -280 -55 90;grumes -290 -70 90;grumes -290 -74 90;grumes -292.4 -72 90;grumes -284 -88 10;grumes -277 -88 4;stere -256 -88 0;stere -252.6 -88 0;stere -262 -88 90;camion -275 -46.6 92;camion -254 -44 180;tracteur_rouge -268 -88 60;chariot -266 -60 20;caisse -282 -62 0;fut -258 -64 0;benne -288 -52 0;tas_terre -296 -78 0;bois_mort -300 -70;tonneaux -246 -62 0;auto_rouge -300 -44 60""")
# ---------- LES TROIS-GRANGES ----------
items("botte_ronde -196 -80;botte_ronde -190 -70;botte_ronde -201 -68;botte_ronde -112 -90;botte_ronde -106 -98;botte_ronde -118 -102;botte_ronde -128 -18;botte_ronde -118 -26;botte_ronde -186 -160;botte_ronde -178 -154;botte_ronde -100 -186;tracteur -184 -76 100;tracteur_rouge -146 -104 20;botte -158 -76 0;botte -157 -76.8 90;botte -158.4 -77.6 0;tonneaux -128 -84 0;cloture_bois -184 -60 12;cloture_bois -173 -58 12;cloture_bois -206 -64 80;cloture_bois -100 -78 -8;cloture_bois -96 -90 80;abreuvoir -122 -88 0" if "abreuvoir" in NAMES else "botte_ronde -196 -80;botte_ronde -190 -70;botte_ronde -201 -68;botte_ronde -112 -90;botte_ronde -106 -98;botte_ronde -118 -102;botte_ronde -128 -18;botte_ronde -118 -26;botte_ronde -186 -160;botte_ronde -178 -154;botte_ronde -100 -186;tracteur -184 -76 100;tracteur_rouge -146 -104 20;botte -158 -76 0;botte -157 -76.8 90;botte -158.4 -77.6 0;tonneaux -128 -84 0;cloture_bois -184 -60 12;cloture_bois -173 -58 12;cloture_bois -206 -64 80;cloture_bois -100 -78 -8;cloture_bois -96 -90 80")
# ---------- VIEUX-MALRIVE, the village the lake had drowned ----------
items("""muret_ruine_a -298 316 20;muret_ruine_b -292 314 110;muret_ruine_c -302 330 60;muret_ruine_b -310 326 0;muret_ruine_a -278 312 150;muret_ruine_c -276 322 20;muret_ruine_b -322 300 80;muret_ruine_a -334 306 120;muret_ruine_b -330 330 20;terre_gravats -288 308;terre_gravats -312 318;terre_gravats_b -280 330;terre_gravats_b -320 328;terre_briques -296 334;terre_paves -300 322;tombe_a -318 288 30;tombe_b -316.6 289 34;tombe_a -315 290 28;tombe_b -319.4 285.8 30;tombe_a -321 284.6 26;chalutier_rouge -262 312 70 -.4;barque -284 344 40;barque -340 296 100;barque -256 296 10;bateau_peche -334 346 200 -.2;bois_arbre -290 346;bois_arbre -344 322;bois_arbre -272 344;bois_arbre -258 286;bois_mort -300 344;bois_mort -330 282;bois_mort -270 300;bois_mort -348 330;auto_brulee -304 310 40;poteau_couche -286 336 30;pilier -294 288 0;pilier -290 286 0;caisse_armee -300 298 20;tente -282 352 40;groupe -286 355 0;break_armee -290 351 100""")
# ---------- BARRAGE ----------
items("break_armee -190 268 40;barrage -196 266 40;gabions -198 268.6 40;camion -282 204 140;groupe -178 276;caisse_b -180 274;tonneaux -270 214 0;herissons -276 196 40"); DG = (-234., 235., 0, nb("digue", 0, 0)[3])
for u in (-40, -20, 4, 26, 42): put("lampadaire", *local(DG, u, 4.3), DG[3] - 90, 31.4 + .15)
put("break_armee", *local(DG, 27, -2.7), DG[3] + 88, 31.42); put("sacs_sable", *local(DG, -22, 1.6), DG[3] + 90, 31.42); put("caisse_armee", *local(DG, -7.2, 3.6), DG[3], 31.42)
# ---------- BLANCHECOMBE: the station, the hotel, the square ----------
G0, G1 = nb("gare_basse", 0, 0), nb("gare_haute", 0, 0); hk = [(*local(g, 0, -4.7), g[2] + 3.0) for g in (G0, G1)]; dl = deg(math.atan2(hk[1][1] - hk[0][1], hk[1][0] - hk[0][0])); lerp = lambda t: [hk[0][i] + (hk[1][i] - hk[0][i]) * t for i in range(3)]; Ld = math.dist(hk[0][:2], hk[1][:2])
sag = lambda t: -1.6 * 2 * t * (1 - t)
for t in (.2, .42, .64, .84):
    x, y, z = lerp(t); z += sag(t) - 13.72; put("pylone", x, y, dl + 90, z, 1, 0, 2); print("pylone", round(t, 2), "sol", round(h(x, y), 1), "pied", round(z, 1), "cable au-dessus du sol", round(z + 13.72 - h(x, y), 1))
for t, e in ((.31, 1), (.74, 1)): x, y, z = lerp(t); a = rad(dl + 90); put("cabine_cable", x + cos(a) * 1.9 * e, y + sin(a) * 1.9 * e, dl + 90, z + sag(t))
CABLE = [[round(hk[0][0] + cos(rad(dl + 90)) * 1.9, 2), round(hk[0][1] + sin(rad(dl + 90)) * 1.9, 2), round(hk[0][2] - 5.75, 2), dl + 90 - 90], [round(hk[1][0] + cos(rad(dl + 90)) * 1.9, 2), round(hk[1][1] + sin(rad(dl + 90)) * 1.9, 2), round(hk[1][2] - 5.75, 2), dl], .8]
items("fontaine -20 340 0;banc_bois -13 340 -90;banc_bois -27 340 90;banc_bois -20 346.6 180;reverbere -12 346 0;reverbere -28 334 0;reverbere -28 346 0;reverbere -12 334 0;break_bleu -4 350 80;auto_blanche -42 326 60;stere -76 336 0;stere -40 330 90;stere 30 352 0;tas_planches 52 330 90;table_pique -24 351 0;parasol -24 351 0;luge 0 0 0".replace(";luge 0 0 0", ""))
b = nb("maison_sana", 0, 0); items("auto_bleue -12 -13 90;camionnette -7 -13 90;break_bleu 8 -13.4 88;banc_bois 0 -10.4 180;reverbere -16 -12 0;reverbere 14 -12 0;poubelle_zinc 3 -9.8 0", (b[0], b[1], 0, b[3]))
# ---------- RADAR ----------
items("antenne 0 0" if False else "caisse_armee 236 312 10;caisse_armee 237.4 312 0;gabions 226 306.6 0;gabions 230.2 306.6 0;gabions 252 334.4 0;groupe 240 334;sacs_sable 234 309 180;fut 243 313.6;jerrican 243.6 314.4;conteneur_a 236 334 0"); 
# ---------- MANOIR, CLERVALLON ----------
items("fontaine 120 194 0;bac_fleurs 114 199 60;bac_fleurs 124 188.6 60;bac_fleurs 113 190 -30;banc_vert 126 199 -40;auto_calee 108 188 60;kiosque_musique 150 222 200;arbre_a 118 184 0;arbre_a 128 186 0")
SQ = (158., 95., 0, 29.); items("fontaine 0 0 0;banc_vert -6 5 45;banc_vert 6 5 -45;banc_vert -6 -5 135;banc_vert 6 -5 -135;bac_fleurs 0 6.6 0;bac_fleurs 0 -6.6 0;etal_a -11 7.4 90;etal_b -11 .6 90;etal_c -11 -6.6 90;terrasse 10 -8;terrasse 12.6 -5;terrasse 11 9;reverbere -8 10 0;reverbere 8 10 0;reverbere 13 1 0;velo 4 10.6 0;poubelle_zinc 8.6 -10 0;chariot_cafe -4 10 0", SQ)
b = nb("centre", 250, 72); items("caddies -9 -18.6 0;caddies 9 -18.6 0;auto_blanche -14 -24 0;auto_rouge -11 -24 0;break_bleu -5 -24 180;auto_bleue 1 -24 0;camionnette 7 -24 0;auto_blanche 13 -24 180;auto_brulee -2 -31 100;cartons -4 15.8 0;benne_noire -12 17.4 180;benne_pleine -9 17.4 184;lampadaire -16 -22 90;lampadaire 16 -22 90;poubelle 4.6 -14.6 0;caisse_armee -17 16.4 0", (b[0], b[1], 0, b[3]))
b = nb("station", 62, -13); items("auto_rouge -4.6 -7.4 90;poubelle -9.6 1.4 0;camion -14 -4 178;fut 11.6 -2 0;cartons 8.4 5 0", (b[0], b[1], 0, b[3])); b = nb("maison_motel", 0, 0); items("enseigne_motel 18.6 -9 0;auto_blanche -12 -8.8 0;auto_brulee -4 -8.8 4;break_bleu 8 -8.8 180;distributeur 1 -4.9 0", (b[0], b[1], 0, b[3]))
b = nb("vieille_station", 0, 0); items("auto_calee -7 -7 60;pneu 11.4 2;fut 11.6 -2", (b[0], b[1], 0, b[3]))
# ---------- CARRIÈRE ----------
b = nb("concasseur", 0, 0); items("bulldozer 336 104 30;bulldozer 330 78 220;camion 326 92 100;camion 342 108 20;tas_terre 344 88 0;tas_terre 350 94 40;tas_sable 346 74 0;tas_sable 340 80 0;tas_terre 330 112 10;rocher_2 350 104;rocher_3 356 98;rocher_1 334 86;rocher_2 324 72;conteneur_ouvert 316.4 94.6 20;benne_usee 322 88 0;fut 316 86;fut 316.8 86.4;caisse_armee 328 106 0;groupe 312 116;balisage 304 114 0;barrage 310 110 0;panneau_carriere 298 116 30")
# ---------- GARE ----------
items("banc_vert 140 -82.6 0;banc_bois 156 -82.6 0;telephone 147 -80 0;distributeur 145 -80 0;reverbere 132 -84 0;reverbere 168 -84 0;caisse_b 124 -83 0;caisse_b 125.6 -83 0;tonneaux 128 -80 0;cartons 162 -81.6 0;auto_bleue 140 -64 90;velo 134 -76 0;machine_cafe 146 -80 0")
# ---------- Vehicles, helicopter pads ----------
HP = [tuple(p) for p in P["helis"]]
for x, y in HP: put("heliport", x, y, 0, h(x, y) - .05, 1, 0, 10); put("lampadaire", x + 6.4, y + 6.4, deg(math.atan2(-1, -1)))
MASTS = [("grue_haute", 356, 128, 30), ("grue_basse", 254, -42, 21)]; GRUES = []
for i, (k, x, y, top) in enumerate(MASTS):
    o = MASTS[i ^ 1]; a = deg(math.atan2(o[2] - y, o[1] - x)) + 90; put(k, x, y, a, None, 1, 0, 6); GRUES.append([x, y, round(h(x, y), 3), round(a, 2), top])
def quai_haut(g, to):
    """A station of the cable car, said like the head of a crane: where the cable starts (within reach of the hand), where one lands."""
    X, Y = local(g, 0, -4.7); S_ = local(g, 0, -2.9); return dict(croc=[round(X, 2), round(Y, 2), round(g[2] + 3.0, 2)], sol=[round(S_[0], 2), round(S_[1], 2), round(g[2] + .2, 2)], cap=round(g[3], 1))
GRUES += [quai_haut(G0, 3), quai_haut(G1, 2)]
# Zip lines: from a high place to a low one, always well above the ground and the roofs.
from controle import shapes as shapes_
SH0 = shapes_(PK); TOIT = H.copy()
for n_, L_ in I.items():
    if n_ not in SIZE or n_ not in SH0 or n_ in ("viaduc",): continue
    W0, L0 = SIZE[n_]
    for x, y, z, a, s_, t in L_:
        r0 = int(math.hypot(W0, L0) / 2) + 2; i0, j0 = int(448 - y), int(x + 448); B_ = np.s_[max(0, i0 - r0):i0 + r0, max(0, j0 - r0):j0 + r0]; Y_, X_ = np.mgrid[448 - B_[0].start:448 - min(897, B_[0].stop):-1, B_[1].start - 448:min(897, B_[1].stop) - 448]; c, s__ = cos(rad(a)), sin(rad(a)); u, v = (X_ - x) * c + (Y_ - y) * s__, (Y_ - y) * c - (X_ - x) * s__; TOIT[B_] = np.where((abs(u) < W0 / 2 + 1) & (abs(v) < L0 / 2 + 1), np.maximum(TOIT[B_], z + SH0[n_]["hi"]), TOIT[B_])
def tyro(p, q, reach=7):
    def ends(c):
        o = []
        for x in range(int(c[0]) - reach, int(c[0]) + reach + 1, 2):
            for y in range(int(c[1]) - reach, int(c[1]) + reach + 1, 2):
                if dry(x, y, 3, 3) and at(road, x, y) > 6 and at(path, x, y) > 2.6 and at(slope, x, y) < .55 and free(x, y, 2.4) and hors(x, y, 2.4): o.append((x, y, h(x, y)))
        return o
    best = None
    for a in ends(p):
        for b in ends(q):
            L = math.dist(a[:2], b[:2]); m = 9.
            for i in range(1, 24):
                t = i / 24; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; z = a[2] + (b[2] - a[2]) * t + 2.78 - 3.2 * t * (1 - t); c = z - 2.25 - at(TOIT, x, y); m = min(m, c if .1 < t < .9 else c * 1.0 + 1.6)
                if m < .9: break
            if m < .9: continue
            w = m * 2 - .06 * (math.dist(a[:2], p) + math.dist(b[:2], q))
            if best is None or w > best[0]: best = (w, a, b, m, L)
    if not best: print("PAS DE TYROLIENNE", p, q); return
    w, a, b, m, L = best; G = []
    for u, v in ((a, b), (b, a)):
        g = deg(math.atan2(v[0] - u[0], -(v[1] - u[1]))); put("mat_tyro", u[0], u[1], g, u[2] + .02, 1, 0, 2.6); q_ = (u[0], u[1], 0, g); X, Y = local(q_, 0, -.4); S_ = local(q_, 0, -1.0); G.append(dict(croc=[round(X, 2), round(Y, 2), round(u[2] + 2.8, 2)], sol=[round(S_[0], 2), round(S_[1], 2), round(u[2] + .1, 2)], cap=round(g, 1)))
    GRUES.extend(G); print("tyrolienne", a, b, "longueur", round(L), "garde", round(m, 1))
for p, q in (((232, 310), (299, 127)), ((299, -342), (153, -289)), ((-298, 198), (-325, 351)), ((116, 200), (66, 12)), ((4, 302), (-90, 236)), ((126, -161), (-57, -94)), ((-54, -197), (-64, -302)), ((-286, 91), (-226, 4))): tyro(p, q, 7)
FILS = [(GRUES[i]["croc"], GRUES[i + 1]["croc"]) for i in range(2, len(GRUES), 2)]
def sous_fil(x, y, top):
    """A tree here would stand in the way of a zip line or of the cable car."""
    for a, b in FILS:
        L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2; t = min(1, max(0, ((x - a[0]) * (b[0] - a[0]) + (y - a[1]) * (b[1] - a[1])) / L2))
        if math.hypot(x - a[0] - (b[0] - a[0]) * t, y - a[1] - (b[1] - a[1]) * t) < 4.6 and top > a[2] + (b[2] - a[2]) * t - 4.4: return True
    return False
# ---------- The railway ----------
for n, x, y, z in RAIL["voie"]: put(n, x, y, 0, z)
for x, y, a in RAIL["tunnels"]: put("tunnel", x, y, a - 90, min(RAIL["rail"], key=lambda q: math.hypot(q[0] - x, q[1] - y))[2] - .02); [take(x + cos(rad(a)) * k, y + sin(rad(a)) * k, 9) for k in (2, 12)]
for x, y, s_, a in RAIL["passages"]:
    for e in (0, 180): q = local([x, y, 0, a + e], 5., -4.5); put("feu_passage", *q, a + e + 90, None, 1, 0, .8)
for i in range(2, len(RAIL["rail"]) - 2, 2): take(*RAIL["rail"][i][:2], 2.7)
# ---------- Fences ----------
def wall(n, x0, y0, x1, y1, step, keep=1.):
    L = math.hypot(x1 - x0, y1 - y0); a = deg(math.atan2(y1 - y0, x1 - x0)); c = max(1, int(L / step))
    for i in range(c):
        t = (i + .5) / c; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if at(road, x, y) > 4.4 and at(path, x, y) > 1.8 and dry(x, y, 2) and hors(x, y, .3) and R.random() < keep: put(n, x, y, a, h(x, y) - .06, 1, 0, .8)
def chain(n, L, step, keep=1.): [wall(n, *p, *q, step, keep) for p, q in zip(L, L[1:])]
chain("grillage", [local(C0, *p) for p in ((-124, 68), (-124, -18), (124, -18), (124, 20), (96, 66))], 2, .96); chain("grillage", [local(C0, *p) for p in ((-124, 68), (-60, 82), (20, 84), (96, 66))], 2, .92)
chain("grillage", [(240, -122), (246, -114), (306, -110), (345, -138), (374, -148), (374, -212), (342, -212), (336, -204), (292, -226), (246, -224)], 2, .95); chain("grillage", [(222, 303), (218, 312)], 2); chain("grillage", [(228, 340), (258, 338), (260, 306), (246, 303)], 2, .9); chain("muret", [(104, 180), (98, 200), (112, 226), (140, 224), (150, 200), (138, 186)], 3, .9); chain("mur_pierre" if "mur_pierre" in NAMES else "muret", [(-14, 324), (-34, 320), (-56, 334)], 5, .5)
chain("grillage", [(92, -252), (92, -243), (112, -240)], 2); chain("muret", [(300, -390), (290, -378), (292, -360)], 3, .8); chain("cloture_bois", [(-214, -92), (-214, -62)], 10.6); chain("cloture_bois", [(80, 18), (106, 22)], 10.6); chain("gabions", [(-172, 255), (-166, 262)], 4.1); chain("muret", [(-250, -300), (-236, -312), (-220, -314)], 3.1, .8)
# ---------- Small things against the walls of the houses, never before a door ----------
THINGS = [("bac_gris", .55), ("bac_brun", .6), ("poubelle_zinc", .5), ("poubelle_metal", .6), ("bac_plein", .7), ("sacs_noirs", .9), ("futs_peints", 1.), ("fut", .45), ("caisse", .6), ("caisse_b", .6), ("poubelle", .4), ("sac", .4), ("armoire", .5), ("jerrican", .25), ("pneu", .45), ("carton", .4), ("caisse_armee", .7), ("groupe", .7), ("barriere", .6)]
WILD = ("usine", "chantier", "eglise", "centre", "controle", "guet", "antenne", "hall_acier", "citerne", "poste_radar", "gare_basse", "gare_haute", "cheminee", "silo", "eglise_creuse", "maison_eventree", "concasseur", "bunker", "maison_sana", "chapelle_lierre")
for b in HOUSE_:
    if b[4] in WILD: continue
    W, L = SIZE[b[4]]; n = 0
    for _ in range(60):
        k, m = R.choice(THINGS); s = R.choice("snew"); u = R.uniform(-.92, .92); x, y = (u * W / 2, (-1 if s == "s" else 1) * (L / 2 + m)) if s in "sn" else ((-1 if s == "w" else 1) * (W / 2 + m), u * L / 2)
        if any(math.hypot(x - c, y - d) < 2.9 for c, d in DOORS.get(b[4], [(0, -L / 2)])): continue
        X, Y = local(b, x, y)
        if at(road, X, Y) < 4.6 or not dry(X, Y) or not hors(X, Y, .25) or abs(h(X, Y) - b[2]) > 1.2: continue
        put(k, X, Y, b[3] + R.choice((0, 90, 180)) + R.uniform(-9, 9), None, 1, 0, .7); n += 1
        if n >= (4 if W > 11 else 2): break
    if b[4] in ("maison", "etage", "cabane", "residence", "maison_basse", "maison_bardage", "maison_verte") and R.random() < .5:      # a piece of fence on some gardens
        k, st = R.choice((("muret", 3.), ("grillage", 2.), ("palissade", 3.4))); g = L / 2 + R.uniform(3.6, 5); l = W / 2 + 3; chain(k, [local(b, -l, g), local(b, l, g), local(b, l, -L / 2)], st)
STEP = dict(cabane=.15, maison=.15, etage=.15, baraque=.15, caserne=.15, entrepot=.1, usine=.1, immeuble=.15, residence=.15, prefa=.12, prefa_double=.12, chantier=.1, station=.08, eglise=.12, centre=.1, depot=.1, garage=.06, commerce=.06, controle=.06, hall_acier=.02, poste_radar=.02)
for b in HOUSE_:
    for x, y, s in REAL.get(b[4], []):
        if b[4] in ("hall_acier", "gare_basse", "gare_haute"): continue
        X, Y = local(b, x, y); fx, fy = local(b, x + (1.5 if s == "e" else -1.5 if s == "w" else 0), y + (1.5 if s == "n" else -1.5 if s == "s" else 0)); z = b[2] + STEP.get(b[4], .1)
        if z - h(fx, fy) > (.32 if "prefa" not in b[4] else 9): put("perron", X, Y, b[3] + dict(s=0, n=180, e=90, w=-90)[s], z)
# ---------- Bridges: walls and pillars; roads: poles with wires, cars ----------
def along(r, f):
    for i in range(len(r) - 1): a, b = r[i], r[i + 1]; yield i, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, deg(math.atan2(b[1] - a[1], b[0] - a[0])), f[i] or f[i + 1]
wires = []; AUTOS = []; PA = np.array([(p[0], p[1], p[4]) for p in pts])
def others(x, y, n): m = PA[PA[:, 2] != n]; return float(np.hypot(m[:, 0] - x, m[:, 1] - y).min())
def anyroad(x, y): return float(np.hypot(PA[:, 0] - x, PA[:, 1] - y).min())
def auto(x, y):
    if not AUTOS: AUTOS.extend("voiture voiture voiture auto_blanche auto_rouge auto_bleue break_bleu camionnette fourgon auto_brulee auto_blanche auto_rouge break_bleu auto_bleue camionnette auto_retournee fourgon_noir auto_calee ambulance".split()); R.shuffle(AUTOS)
    return R.choice(("break_armee", "camion_armee", "break_armee")) if x < -160 and y < -150 or x > 290 and y < -280 or x < -160 and y > 170 else AUTOS.pop()
POLES = {ROADS.index(n) for n in ("ring", "lac", "granges", "est", "vallee")}
for n, (r, f) in enumerate(zip(J["roads"], J["bridge"])):
    prev = None; dam = ROADS[n] == "barrage"
    for i, x, y, z, a, br in along(r, f):
        c, s = cos(rad(a)), sin(rad(a)); far = others(x, y, n)
        if br and not (dam and math.hypot(x + 234, y - 235) < 50):
            for e in (-1, 1):
                X, Y = x - s * e * 3.62, y + c * e * 3.62
                if others(X, Y, n) > 4.2: put("parapet", X, Y, a, z, 1.0)
            if i % 6 == 3 and z - h(x, y) > 1.6: put("pile", x, y, a, z)
        X, Y = x + s * 6.4, y - c * 6.4
        if n in POLES and i % 15 == 2 and not dam:
            if dry(X, Y, 6, 3) and free(X, Y, .5):
                put("poteau", X, Y, a, None, 1, 0, .5); q = (round(X, 2), round(Y, 2), round(h(X, Y), 2), round(a, 1))
                if prev and math.dist(prev[:2], q[:2]) < 48: wires.append([prev, q])
                prev = q
            else: prev = None
        if not br and R.random() < .055 and far > 9 and 8 < i < len(r) - 8:
            e = R.choice((-1, 1)); X, Y = x - s * e * 3.4, y + c * e * 3.4
            if free(X, Y, 2.6) and dry(X, Y, 3, 3): k = auto(X, Y); put(k, X, Y, a + 90 + R.choice((0, 180)) + R.uniform(-9, 9), None, 1, R.randrange(5), 3.4 if "camion_" in k or "noir" in k else 2.6)
# ---------- Life along the roads ----------
BACS = ["bac_bleu", "bac_compost", "bac_plein", "bac_recyclage", "bac_vert", "bac_marine", "bac_gris", "bac_ouvert", "bac_brun"]; BENNES = ["benne_verte", "benne_noire", "benne_pleine", "benne_usee", "bac_roulant"]; BAG = []
def clear(X, Y, r=.6): return hors(X, Y, r) and dry(X, Y, 3, 2.5) and not door(X, Y) and anyroad(X, Y) > 4.35
def street(X, Y, a):
    if not BAG: BAG.extend("bacs bacs bacs banc_vert banc_bois borne_feu telephone cabine_tel distributeur velo tricycle poubelle_metal poubelle_zinc poubelle_ouverte sacs_noirs cartons machine_cafe borne_feu bacs sacs_noirs velo banc_vert chariot_cafe benne barriere_ville balisage tonneaux cartons".split()); R.shuffle(BAG)
    k = BAG.pop(); c, s = cos(rad(a)), sin(rad(a))
    if k == "bacs":
        for i, q in enumerate(R.sample(BACS, R.choice((2, 3, 3)))): u = (i - 1) * .95; x, y = X + c * u, Y + s * u; clear(x, y, .1) and put(q, x, y, a + R.uniform(-14, 14), None, 1, 0, .45)
        return
    if k == "benne": k = R.choice(BENNES)
    big = k in ("cartons", "chariot_cafe", "balisage", "tonneaux"); r = 1.5 if big else .8
    if big: X, Y = X + s, Y - c
    if clear(X, Y, r * .7): put(k, X, Y, a + (R.uniform(0, 360) if k in ("cartons", "sacs_noirs", "tonneaux") else R.uniform(-5, 5)), None, 1, 0, r)
arrets = 0; LIT = set(); HC = np.array([(b[0], b[1]) for b in HOUSE_])
for n, (r, f) in enumerate(zip(J["roads"], J["bridge"])):
    town = P["rue"][n] and ROADS[n] not in ("camp", "acierie", "carriere", "manoir", "scierie"); gap = 12 if town else 16
    for i, x, y, z, a, br in along(r, f):
        if br or i < 4 or i > len(r) - 5: continue
        c, s = cos(rad(a)), sin(rad(a)); near_ = float(np.hypot(HC[:, 0] - x, HC[:, 1] - y).min())
        for e in ((1, -1) if (i // gap) % 2 else (-1, 1)):
            X, Y = x - s * e * 5.0, y + c * e * 5.0
            if i % gap in (5, 6, 7, 8) and (i // gap, n) not in LIT and others(X, Y, n) > 4.4 and dry(X, Y, 4, 2) and hors(X, Y, .25) and not door(X, Y): LIT.add((i // gap, n)); put("reverbere" if town else "mat_route", X, Y, a + (90 if e > 0 else -90) if town else a + (180 if e > 0 else 0), h(X, Y) - .04, 1, 0, .4)
        if i % 70 == 30 and not town and arrets < 10:
            for e in (1, -1):
                X, Y = x - s * e * 6.4, y + c * e * 6.4
                if clear(X, Y, 3) and at(slope, X, Y) < .3: put("abribus_bleu", X, Y, a + (180 if e > 0 else 0), None, 1, 0, 3); arrets += 1; break
        if near_ < 17 and i % 4 == 2:
            e = R.choice((1, -1))
            if R.random() < (.7 if town else .4): street(x - s * e * 5.5, y + c * e * 5.5, a if e > 0 else a + 180)
# Vehicles one can use: on the side of the roads.
V = []
for tx, ty in ((112, -236), (238, -236), (306, -114), (330, -340), (-90, -290), (-214, -198), (-340, -226), (-226, -56), (-158, -92), (-190, 74), (-118, 210), (-280, 160), (4, 300), (-64, 344), (150, 90), (222, 62), (300, 150), (40, -160), (60, -30), (212, 2)):
    best = min((q for q in pts if not q[3]), key=lambda q: (q[0] - tx) ** 2 + (q[1] - ty) ** 2); r = J["roads"][best[4]]; i = min(range(len(r) - 1), key=lambda i: math.hypot(r[i][0] - best[0], r[i][1] - best[1])); a = math.atan2(r[i + 1][1] - r[i][1], r[i + 1][0] - r[i][0])
    for e in (2, -2, 1, -1):
        X, Y = best[0] - sin(a) * e, best[1] + cos(a) * e
        if free(X, Y, 2.2): break
    V.append(["pickup", round(X, 2), round(Y, 2), round(deg(a) - 90, 1)]); take(X, Y, 3.4)
V += [["helico", x, y, a] for (x, y), a in zip(HP, (180, 20, 250, 60, 120))]
QUADS = []                                      # where a quad waits: the heads of the paths
for p in P["chemin"]:
    for i, j in ((0, 1), (-1, -2)):
        x0, y0 = p[i]; a = math.atan2(p[j][1] - y0, p[j][0] - x0)
        for d in (7, 9, 12, 15):
            for e in (2.6, -2.6, 3.4, -3.4):
                X, Y = x0 + d * cos(a) - e * sin(a), y0 + d * sin(a) + e * cos(a)
                if dry(X, Y, 3, 2) and at(road, X, Y) > 4.6 and at(slope, X, Y) < .3 and free(X, Y, 1.3) and hors(X, Y, 1.3) and all(math.hypot(X - q[0], Y - q[1]) > 45 for q in QUADS): QUADS.append([round(X, 2), round(Y, 2), round(deg(a) - 90, 1)]); take(X, Y, 1.8); break
            else: continue
            break
print("quads", len(QUADS), QUADS)
# ---------- Gardens behind the houses, farms ----------
def side(b, L, chance=1.):
    for t, x, y, a in L:
        X, Y = local(b, x, y)
        if R.random() < chance and at(road, X, Y) > 5 and dry(X, Y, 4, 3) and at(slope, X, Y) < .4 and hors(X, Y, .5) and abs(h(X, Y) - b[2]) < 1.8: put(t, X, Y, b[3] + a, None, 1, R.randrange(5), 1.3)
HOMES = ("maison", "etage", "residence", "chalet", "isba", "ferme_blanche", "longere", "maison_russe", "maison_bardage", "maison_verte", "villa", "maison_bourg", "manoir", "maison_bois", "vieille_ferme", "maison_basse")
for i, b in enumerate(b for b in HOUSE_ if b[4] in HOMES):
    W, L = SIZE[b[4]]; back = L / 2 + 3.2; g = i % 7
    if at(neige, b[0], b[1]) > .5: side(b, [("stere", W / 2 + 1.2, 1, 90), ("stere", W / 2 + 1.2, -2.4, 90)] if g % 2 else [("banc_bois", -2, back - 2, 180), ("stere", 2, back - 1.8, 0)]); continue
    if g == 0: side(b, [("table_pique", -2, back, R.uniform(0, 90)), ("parasol", -2, back + .4, 0), ("banc_bois", 2.4, back, 180)])
    elif g == 1: side(b, [("toboggan", -2.4, back + .6, 90), ("tourniquet", 2.6, back + .8, 0)])
    elif g == 2: side(b, [("palissade", u * 3.4, back + 2.2, 180) for u in (-2, -1, 0, 1, 2)] + [("tonneaux", -2.6, back - .4, 0)])
    elif g == 3: side(b, [("cloture_bois", 0, back + 3.4, 0), ("tricycle", 2, back - 1, 40), ("table_pique", -2.2, back, 0)])
    elif g == 4: side(b, [("portique", 0, back + 2, 0), ("linge", W / 2 + 3.4, 0, 90)])
    elif g == 5: side(b, [("velo", W / 2 + .7, 0, 90), ("stere", -2, back - 1.6, 0), ("futs_peints", 2.6, back - 1, 0)])
    else: side(b, [("palissade", W / 2 + 2.4, u * 3.4, 90) for u in (-1, 0, 1)] + [("auto_blanche", -W / 2 - 2.6, 1, 180)])
for b in [b for b in HOUSE_ if b[4] in ("grange_verte", "vieille_ferme", "grange_atelier")]:
    W, L = SIZE[b[4]]; side(b, [("tracteur" if b[4] == "vieille_ferme" else "tracteur_rouge", -W / 2 - 3, -L / 2 + 1, 30), ("botte_ronde", W / 2 + 2.6, 2, 0), ("botte_ronde", W / 2 + 2.8, 4.8, 40), ("botte", W / 2 + 3, -1.4, 10), ("cloture_bois", 0, L / 2 + 5, 0), ("tonneaux", -W / 2 - 3.4, 4, 0)])
for b in [b for b in HOUSE_ if b[4] == "bunker"]: side(b, [("sacs_sable", 0, -10, 0), ("herissons", 9, -8, 30), ("caisse_armee", 7.4, -4, 0)])
for b in [b for b in HOUSE_ if b[4] == "tente"]: side(b, [("caisse_armee", 4.8, 2, 0), ("jerrican", 4.6, 0, 0), ("table_pique", -5.4, 0, 0)])
for b in [b for b in HOUSE_ if b[4] == "chantier"]: side(b, [("betonniere", -14.6, 5, 20), ("tas_sable", -16, 11, 0), ("balisage", 2, -12, 0), ("barriere_ville", 8, -11, 0), ("cone", -11, -9.8, 0), ("cone", -8, -9.6, 0), ("echafaudage", 4, -9.8, 0), ("benne", -15.5, -3, 90)])
def spot(X, Y, r, flat, reach=60, dist=9):
    best = None
    for x in range(int(X - reach), int(X + reach) + 1, 3):
        for y in range(int(Y - reach), int(Y + reach) + 1, 3):
            if not dry(x, y, 7, 5) or not dist < at(road, x, y) < 40 or not free(x, y, r) or at(path, x, y) < r + 1: continue
            z = [h(x + a * r, y + b * r) for a in (-1, 0, 1) for b in (-1, 0, 1)]; s = (max(z) - min(z)) + .02 * math.hypot(x - X, y - Y)
            if max(z) - min(z) < flat and (best is None or s < best[0]): best = (s, x, y)
    return best and best[1:]
for X, Y in ((120, 80), (-150, 80), (-90, -300), (210, 40), (-10, 145)):
    q = spot(X, Y, 8, 1.3)
    if not q: print("PAS DE JEUX", X, Y); continue
    b = [*q, 0, R.choice((0, 30, 60, 90))]
    for t, x, y, a, r in (("portique", -4, 3, 0, 2.6), ("toboggan_tubes", 4, 4, 0, 2.6), ("tourniquet", 3, -3, 0, 1.4), ("toboggan", -4, -4, 90, 1.8), ("banc_vert", 0, -7, 180, 1), ("banc_vert", 7.4, 0, -90, 1), ("poubelle_zinc", 1.8, -7, 0, .5), ("velo", -7.4, 0, 90, .6), ("palissade", -1.8, 8.6, 180, .4), ("palissade", 1.8, 8.6, 180, .4)): put(t, *local(b, x, y), b[3] + a, None, 1, 0, r)
n = 0
for i, q in enumerate(pts):                      # army checkpoints where the bridges start
    if n < 6 and q[3] and not pts[i - 1][3] and i and pts[i - 1][4] == q[4] and i > 14 and pts[i - 12][4] == q[4]:
        p = pts[i - 10]; a = deg(math.atan2(q[1] - p[1], q[0] - p[0])); b = [p[0], p[1], 0, a]
        for t, x, y, g, r in (("sacs_sable", 0, 6.6, 0, 3), ("herissons", 1, -6.4, 0, 2.4), ("barriere_rouge", 2.5, 2.9, 90, .5), ("barriere_grille", 2.5, -3, 90, .5), ("break_armee", -8, 6.2, 90, 2.4)):
            X, Y = local(b, x, y)
            if at(river, X, Y) < -1.5 and free(X, Y, .3): put(t, X, Y, a + g, None, 1, 0, r)
        n += 1
n = 0
for t in range(9000):                            # rowing boats pulled on the shores
    if n > 22: break
    x, y = R.uniform(-140, 280), R.uniform(-430, 140); l, rv = at(land, x, y), at(river, x, y)
    if not (1 < l < 4 and y < -300 or -4 < rv < -1 and y > -20 and at(slope, x, y) < .4) or not free(x, y, 9) or h(x, y) < .1: continue
    put("barque", x, y, R.uniform(0, 360), h(x, y) - .06, 1, 0, 4); n += 1
jet(-131, 60, 90); jet(-131, 60 + 0, 90) if False else None; jet(18, 136, 10) if at(river, 18, 132) < 2 else None; jet(94, 74, -80)
# ---------- The quarry at work: on its floor, on each bench, along its path ----------
def slope_dir(x, y): return deg(math.atan2(h(x, y + 2) - h(x, y - 2), h(x + 2, y) - h(x - 2, y)))
def lay(L, x, y, a):
    """A few things together, each one only where the ground allows it."""
    for t, u, v, g in L:
        X, Y = x + u * cos(rad(a)) - v * sin(rad(a)), y + u * sin(rad(a)) + v * cos(rad(a))
        if at(road, X, Y) > 4.6 and at(path, X, Y) > 1.5 and at(slope, X, Y) < .42 and THINGS_.free(X, Y, .4) and hors(X, Y, .4) and dry(X, Y, 3, 2) and not door(X, Y): put(t, X, Y, a + g, None, 1, R.randrange(5), .6)
SETS = ([("projecteur", 0, 0, 0), ("groupe", 2.6, .4, 90), ("jerrican", 2.3, -1, 0), ("bidons", -2.2, .6, 20)], [("palettes", 0, 0, 0), ("parpaings", 2.3, .3, 10), ("sacs_ciment", -1.9, .2, 0), ("touret", .2, 1.9, 0)], [("car_brule", 0, 0, 82), ("pneu", 3.1, 2.6, 0), ("pneu", 3.4, 1.4, 0)],
        [("tas_planches", 0, 0, 0), ("terre_planches", 4, .4, 40), ("cone", -2.8, 1, 0)], [("caisse", 0, 0, 4), ("caisse_b", 1.4, .1, 0), ("caisse", .4, 1.5, 30), ("caisse_armee", 3.2, .4, 20)], [("echafaudage", 0, 0, 0), ("tas_sable", 7.2, .2, 0), ("cone", -5.6, .6, 0)],
        [("benne_usee", 0, 0, 0), ("terre_gravats", 4.2, 0, 60), ("rocher_0", 6.2, .8, 0)], [("touret", 0, 0, 0), ("touret", 1.5, .5, 50), ("fut", -1.4, .3, 0), ("fut", -1.6, -.6, 0), ("parpaings", 0, 1.9, 0)], [("rocher_1", 0, 0, 0), ("rocher_0", 2.4, .8, 90), ("rocher_0", -2, .9, 200), ("terre_gravats_b", 4, -.4, 0)], [("auto_brulee", 0, 0, 90), ("bidons", 3.4, .6, 0), ("sac", -3, .4, 0)], [("rocher_2", 0, 0, 40), ("rocher_0", 3.4, .6, 10), ("tas_terre", -4.6, 0, 0)])
CARR = []
for t in range(16000):
    if len(CARR) > 52: break
    x, y = R.uniform(236, 434), R.uniform(-6, 198)
    if at(F["quarry"], x, y) < .4 or at(slope, x, y) > .26 or at(road, x, y) < 7 or at(path, x, y) < 2.8 or any(math.hypot(x - a, y - b) < 10.5 for a, b in CARR) or not free(x, y, 2.2) or not hors(x, y, 2.2): continue
    g = [h(x + a, y + b) for a in (-2.4, 0, 2.4) for b in (-2.4, 0, 2.4)]
    if max(g) - min(g) > .8: continue
    CARR.append((x, y)); q = 1.4 * cos(rad(slope_dir(x, y))), 1.4 * sin(rad(slope_dir(x, y))); far_ = [d for d in range(2, 12) if at(slope, x + d * q[0] / 1.4, y + d * q[1] / 1.4) > .9]; a_ = math.atan2(y - 96, x - 340); a_ = 90 * round(deg(a_) / 90) + 90; lay(SETS[len(CARR) % len(SETS)], x, y, a_)
print("carriere :", len(CARR), "ensembles")
# ---------- Woods ----------
def foot(x, y, r): return min(h(x + r * cos(a), y + r * sin(a)) for a in (0, .785, 1.571, 2.356, 3.142, 3.927, 4.712, 5.498))
def tree(k, x, y, big=1.):
    a, s = R.uniform(0, 360), R.uniform(.80, 1.24) * big
    if sous_fil(x, y, h(x, y) + (13.5 if k == "sapin" else 9.2) * s): return
    g = R.randrange(5) if k == "sapin" else (R.choice((0, 0, 1, 1, 2, 3, 3, 4)) if at(or_, x, y) > .3 or R.random() < .5 else 4); g = 8 if at(neige, x, y) > .5 else g; put(k, x, y, a, min(h(x, y), foot(x, y, 1.05 * s)) - .1, s, g, 1.9)      # 8: white with frost
def good(x, y, r=2.2): return abs(x) < 443 and abs(y) < 443 and at(land, x, y) > 7 and at(river, x, y) < -4 and at(road, x, y) > 6.6 and at(path, x, y) > 2.3 and at(slope, x, y) < 1.05 and at(pad, x, y) < .35 and at(F["champ"], x, y) < .1 and at(F["quarry"], x, y) < .35 and at(basin, x, y) < .3 and free(x, y, r)
# The snowfields: rocks, low firs, fences, piles of wood. Nothing is a white sheet.
NEI = []
for t in range(40000):
    if len(NEI) > 210: break
    x, y = (R.gauss(-18, 95), R.gauss(325, 60)) if R.random() < .55 else (R.uniform(-424, 428), R.uniform(110, 426))
    if abs(x) > 428 or abs(y) > 426 or at(neige, x, y) < .5 or at(slope, x, y) > .85 or at(road, x, y) < 5.8 or at(path, x, y) < 2.8 or at(pad, x, y) > .35 or any(math.hypot(x - a, y - b) < 8.5 for a, b in NEI) or not free(x, y, 1.7) or not hors(x, y, 1.8): continue
    NEI.append((x, y)); c = R.random(); a_ = slope_dir(x, y) + 90; ok_ = lambda X, Y, r: free(X, Y, r) and at(road, X, Y) > 5 and at(path, X, Y) > 2 and hors(X, Y, r) and at(pad, X, Y) < .5
    if c < .36:
        s_ = R.uniform(.55, 1.3); put(f"rocher_{R.choice((1, 2, 2, 3))}", x, y, R.uniform(0, 360), foot(x, y, 1.4 * s_) - .12, s_, 0, 2.3 * s_)
        for j in range(R.randrange(1, 4)): X, Y = x + R.choice((-1, 1)) * R.uniform(2.6, 4.4), y + R.uniform(-3, 3); ok_(X, Y, .8) and put("rocher_0", X, Y, R.uniform(0, 360), foot(X, Y, .5) - .08, R.uniform(.45, .95), 0, .8)
    elif c < .70:
        for j in range(R.randrange(2, 5)):
            X, Y = x + R.uniform(-3.4, 3.4), y + R.uniform(-3.4, 3.4)
            if ok_(X, Y, .9): tree("sapin", X, Y, R.uniform(.40, .72))
    elif c < .84:
        for j in range(R.randrange(1, 4)):
            X, Y = x + j * 10.3 * cos(rad(a_)), y + j * 10.3 * sin(rad(a_)); e_ = [h(X + d * cos(rad(a_)), Y + d * sin(rad(a_))) for d in (-5, 0, 5)]
            if ok_(X, Y, .8) and max(e_) - min(e_) < .8 and at(neige, X, Y) > .3: put("cloture_bois", X, Y, a_, min(e_) - .02, 1, 0, 1.2)
    else: put(R.choice(("stere", "bois_mort", "tas_planches", "bois_mort", "banc_bois")), x, y, a_, None, 1, 0, 1.8)
print("neige :", len(NEI), "ensembles")
NT = 0; W_ = [(x, y, r, k, d_, r * r * d_) for x, y, r, k, d_ in P["bois"]]; tot = sum(w[5] for w in W_); MOST = 3300
for x0, y0, r, k, d_, w in W_:
    want, n = int(MOST * w / tot), 0
    for _ in range(want * 9):
        if n >= want: break
        a, d = R.uniform(0, 6.283), r * 1.15 * math.sqrt(R.random()); x, y = x0 + d * cos(a), y0 + d * sin(a)
        if not good(x, y, R.uniform(1.0, 2.3)): continue
        z = h(x, y); fir = dict(o=.10, m=.45, s=.94)[k] + (.5 if z > 40 else 0)
        if z > 96 and R.random() < .75: continue
        tree("sapin" if R.random() < fir else R.choice(("arbre_a", "arbre_b", "arbre_b")), x, y, 1.12 if k == "s" else 1.); n += 1; NT += 1
for _ in range(16000):                           # trees alone, in the open country
    if NT > MOST + 420: break
    x, y = R.uniform(-400, 400), R.uniform(-400, 400)
    if good(x, y, R.uniform(3, 9)) and h(x, y) < 84: tree("sapin" if h(x, y) > 30 and R.random() < .8 or R.random() < .2 else R.choice(("arbre_a", "arbre_b")), x, y); NT += 1
trees = [q[:2] for k in ("sapin", "arbre_a", "arbre_b") for q in I[k]]; nb_ = lambda p, n: sum(len(I.get(f"{p}_{i}", [])) for i in range(n))
for _ in range(30000):
    if nb_("buisson", 4) > 1150: break
    if R.random() < .6: t = R.choice(trees); x, y = t[0] + R.gauss(0, 3.4), t[1] + R.gauss(0, 3.4)
    else: x, y = R.uniform(-400, 400), R.uniform(-400, 400)
    if at(land, x, y) > 6 and at(river, x, y) < -2.6 and at(road, x, y) > 5 and at(path, x, y) > 1.7 and at(pad, x, y) < .5 and at(neige, x, y) < .4 and at(slope, x, y) < .9 and at(basin, x, y) < .3 and hors(x, y, .3) and free(x, y, -.8): put(f"buisson_{R.randrange(4)}", x, y, R.uniform(0, 360), foot(x, y, .6) - .05, R.uniform(.8, 1.4), R.randrange(5))
for _ in range(60000):                           # rocks: shores, cliffs, screes
    if nb_("rocher", 4) > 860: break
    x, y = R.uniform(-436, 436), R.uniform(-436, 436); l, rv = at(land, x, y), at(river, x, y); sl = at(slope, x, y); edge = -5 < l < 6 or -4 < rv < .8 and l > 3
    if (edge and R.random() < .8 or sl > .5 and l > 6 and R.random() < .5 or R.random() < .02 and l > 6) and at(road, x, y) > 7 and at(path, x, y) > 2.4 and at(pad, x, y) < .4 and sl < 2.4:
        k = R.choice((0, 0, 1, 2, 3) if sl < .6 else (1, 2, 2, 3, 3)); s = R.uniform(.6, 1.15) if sl < .6 else R.uniform(1., 2.4)
        if free(x, y, (1.2 if k < 2 else 3.0) * max(1, s * .8)) and hors(x, y, 1.5 * s) and at(road, x, y) > 4.2 + (1.2 if k < 2 else 3.5) * s and at(path, x, y) > 1.6 + (1.0 if k < 2 else 3.2) * s: put(f"rocher_{k}", x, y, R.uniform(0, 360), foot(x, y, (.7 if k < 2 else 1.6) * s) - .1, s, 0, (1 if k < 2 else 2.6) * max(1, s * .8))
for _ in range(900):
    if len(I.get("bois_mort", [])) > 64: break
    x, y = R.uniform(-390, 390), R.uniform(-390, 390)
    if (2 < at(land, x, y) < 8 or -8 < at(river, x, y) < -2 or good(x, y)) and h(x, y) > .3 and free(x, y, 1.5) and at(road, x, y) > 8 and at(slope, x, y) < .5: put("bois_mort", x, y, R.uniform(0, 360), None, 1, 0, 1.4)
# ---------- Steel targets, field shops ----------
C = []
for b in R.sample([b for b in HOUSE_ if b[4] not in ("hangar", "hall_acier", "citerne")], 44):
    for _ in range(30):
        a = R.uniform(0, 6.283); d = max(SIZE.get(b[4], (6, 6))) / 2 + R.uniform(3, 9); x, y = b[0] + d * cos(a), b[1] + d * sin(a)
        if dry(x, y, 4, 3) and free(x, y, .6) and at(road, x, y) > 4.4: C.append([round(x, 2), round(y, 2), round(h(x, y), 2), round(R.uniform(0, 360))]); break
SHOPS = []
for X, Y in ((150, -240), (290, -210), (330, -330), (-90, -300), (-260, -210), (-262, -56), (-150, -80), (-180, 84), (-190, 262), (-24, 330), (110, 190), (160, 60), (300, 112), (30, -200)):
    best = None
    for x in range(X - 52, X + 53, 2):
        for y in range(Y - 52, Y + 53, 2):
            if not dry(x, y, 6, 4) or not 7.4 < at(road, x, y) < 19 or at(path, x, y) < 5 or not free(x, y, 4.2) or not hors(x, y, 3): continue
            z = [h(x + a, y + b) for a in (-3, 0, 3) for b in (-3, 0, 3)]; s = (max(z) - min(z)) * 9 + .05 * math.hypot(x - X, y - Y)
            if best is None or s < best[0]: best = (s, x, y, max(z) - .06)
    if not best: print("PAS DE SHOP", X, Y); continue
    s, x, y, z = best; p = min((p for r in J["roads"] for p in r), key=lambda p: math.hypot(p[0] - x, p[1] - y)); a = round(deg(math.atan2(p[1] - y, p[0] - x)) + 90); put("shop", x, y, a, z, 1, 0, 4); SHOPS.append([x, y, round(z, 2), a]); print("SHOP", x, y, "pente", round(s, 2))
    for u, v, k in ((4.6, .9, "caisse"), (4.7, -.5, "fut"), (-4.6, .8, "groupe")): put(k, *local([x, y, 0, a], u, v), a, None)
# ---------- The ship of the duel, moored in the mouth of the bay ----------
DX, DY, DA = 118, -404, 84; put("navire", DX, DY, DA, 0); DUEL = [DX, DY, 4.6, DA]
for x, y, a, n, k in ((0, -15.4, 0, 1, 0), (-8.6, -10.2, 90, 1, 1), (5.2, -8.4, 0, 2, 2), (-6.6, -1.6, 90, 2, 0)):
    for e in (0, 180):
        for i in range(n): X, Y = local([0, 0, 0, e], x, y); put(BOX[(k + i + e // 90) % 3], *local(DUEL, X, Y), DA + a + e, 4.6 + 2.6 * i, 1, (k + i) % 5)
for x, y, a, n in ((8.8, -17.2, 0, "caisse_b"), (9.8, -17.2, 20, "caisse"), (-5.4, -18.6, 0, "barriere"), (5.6, -13.2, 90, "caisse"), (10.6, -9.6, 90, "gabions"), (-2.4, -9.4, 0, "caisse_b"), (-2.4, -8.4, 12, "caisse"), (10.8, -3.2, 0, "barriere"), (2.4, -5.8, 0, "gabions"), (-11, -4.6, 90, "caisse_b"), (-11, -16.8, 0, "gabions")):
    for e in (0, 180): X, Y = local([0, 0, 0, e], x, y); put(n, *local(DUEL, X, Y), DA + a + e, 4.6, 1, 0)
n = 0
for q_ in sorted(pts, key=lambda q: sin(q[0] * 12.9 + q[1] * 78.2)):          # wrecks half on the verge
    if n >= 10 or q_[3]: continue
    a = R.uniform(0, 360); X, Y = q_[0] + 7.5 * cos(rad(a)), q_[1] + 7.5 * sin(rad(a))
    if at(road, X, Y) < 6 or not dry(X, Y, 8, 5) or not free(X, Y, 6) or at(slope, X, Y) > .35: continue
    put(("car_brule", "camion", "camion_couche")[n % 3], X, Y, R.uniform(0, 360), foot(X, Y, 1.4), 1, 0, 5); n += 1
for q in I["guet"]: q[2] = round(min(q[2], .02 + min(h(*local((q[0], q[1], 0, q[3]), u * 1.6, v * 1.6)) for u in (-1, 1) for v in (-1, 1))), 3)
I["portique"] = [q for q in I.get("portique", []) if max(g := [h(*local((q[0], q[1], 0, q[3]), u * 2.6, v * 1.1)) for u in (-1, 1) for v in (-1, 1)]) - min(g) < .55]
# ---------- Last look: nothing before a door, then the measures of the island (retouches.py) ----------
FACE = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); FRONT = [(*local(b, x + FACE[s][0] * 1.3, y + FACE[s][1] * 1.3), b[2]) for b in HOUSE_ for x, y, s in REAL.get(b[4], [])]
SMALL = {k for k, m in THINGS} | set("terrasse banc_bois bac_fleurs barriere_ville caddies distributeur machine_cafe cabine_tel telephone reverbere cartons voiture camion benne caisse_armee groupe barriere buisson_0 buisson_1 buisson_2 buisson_3 muret grillage palissade arbre_a arbre_b sapin".split())
for k in SMALL & set(I):
    r = dict(terrasse=1.7, voiture=1.9, camion=2.6, benne=1.8, muret=1.5, grillage=1.).get(k, .55); n = len(I[k]); I[k] = [q for q in I[k] if not any(abs(q[0] - x) < 4 and math.hypot(q[0] - x, q[1] - y) < 1.2 + r and abs(q[2] - z) < 1.8 for x, y, z in FRONT)]
import voie_2, controle
sys.modules["voie"] = voie_2; controle.PACKS = tuple(controle.PACKS) + ("plus_bus", "plus_ville", "plus_grenade", "plus_carte2", "plus_murs", "plus_finale"); os.environ["CZ_PACKS"] = PK
import retouches
RES = {}; J["rail"] = RAIL["rail"]; keepI = {k: I.pop(k) for k in ("viaduc", "digue", "jetee", "tuyaux_haut", "pylone", "cabine_cable", "mat_tyro", "avion") if k in I}
json.dump(dict(rail=RAIL["rail"], tunnels=RAIL["tunnels"], passages=RAIL["passages"]), open(OUT + "/rail.json", "w"))
ROUTES, wires, H2, *_ = (voie_2.Track(J).roads_up(), wires, H) if "vite" in sys.argv else retouches.fix(I, wires, V, SHOPS, J, H, REAL, SIZE, OUT, DUEL, [b for b in B if b[4] not in ("viaduc", "digue", "halle_peage")], (158., 95., 30.)); I.update(keepI); wires.append(CABLE)
# Before each door and under each mast of a zip line: a small flat place. What stands there follows the ground.
H9_ = H2.copy(); YY_, XX_ = np.mgrid[HA:-HA - 1:-1, -HA:HA + 1]; PORTES_ = json.load(open(PK + "/portes_2.json")); COTE_ = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))
def niveau_(x, y, z, r, w):
    i0, i1, j0, j1 = [int(np.clip(v, 0, 2 * HA + 1)) for v in (HA - y - r - w - 1, HA - y + r + w + 2, x + HA - r - w - 1, x + HA + r + w + 2)]; B_ = np.s_[i0:i1, j0:j1]; k = np.clip((r + w - np.hypot(XX_[B_] - x, YY_[B_] - y)) / w, 0, 1); k = k * k * (3 - 2 * k) * np.clip((road[B_] - 3.6) / 2, 0, 1) * np.clip((-river[B_] - .5) / 2, 0, 1); H2[B_] = H2[B_] * (1 - k) + z * k
for x_, y_, z_, *_a in I.get("mat_tyro", []): niveau_(x_, y_, z_ - .03, 2.3, 4.5)
np_ = 0
for n, L in I.items():
    if n not in SIZE or n in ("viaduc", "digue", "grue_quai", "silo", "cheminee", "citerne", "chateau_eau", "antenne", "eolienne", "concasseur", "mirador", "halle_peage", "halle_scierie", "serre", "auvent", "kiosque", "grange_verte", "navire", "cargo", "guet", "quai"): continue
    for x, y, z, a, s, t in L:
        c, s_ = cos(rad(a)), sin(rad(a))
        for u, v, f in PORTES_.get(n) or [[0, -SIZE[n][1] / 2, "s"]]:
            dx, dy = COTE_[f]; g = [at(H2, x + (u + dx * d) * c - (v + dy * d) * s_, y + (u + dx * d) * s_ + (v + dy * d) * c) - z for d in (.9, 1.8, 3.)]
            if max(g) > .32 or min(g[:2]) < -.55: np_ += 1; niveau_(x + (u + dx * 1.7) * c - (v + dy * 1.7) * s_, y + (u + dx * 1.7) * s_ + (v + dy * 1.7) * c, z - .06, 1.5, float(np.clip(2.4 * max(abs(max(g)), abs(min(g))), 3, 7)))
dH_ = H2 - H9_
for n, L in I.items():
    if n in SIZE and n != "tente" or n in ("viaduc", "digue", "mat_tyro"): continue
    for q in L:
        e = at(dH_, q[0], q[1])
        if abs(e) > .015: q[2] = round(q[2] + e, 3)
print("portes mises a niveau", np_)
def droit_(n, q):
    """A wall or a fence whose two ends leave the ground goes away."""
    d = {"muret": 2., "cloture_bois": 5., "mur_pierre": 2.}[n]; return all(abs(at(H2, q[0] + u * d * cos(rad(q[3])), q[1] + u * d * sin(rad(q[3]))) - q[2]) < .62 for u in (-.9, .9))
for n in ("muret", "cloture_bois", "mur_pierre"): m_ = len(I.get(n, [])); I[n] = [q for q in I.get(n, []) if droit_(n, q)]; print("murs en l'air enleves", n, m_ - len(I[n]))
I["benne_noire"] = [q for q in I.get("benne_noire", []) if not any(math.hypot(q[0] - v[0], q[1] - v[1]) < 4 for k in ("camionnette", "auto_bleue", "auto_blanche", "auto_rouge", "break_bleu", "fourgon") for v in I.get(k, []))]
# On the slopes: each thing rests on the ground by its whole foot, moves to a flatter spot, or goes away.
from controle import Ground, put as turned_, shapes
SH = shapes(PK); G_ = Ground(H2); FREE_ = Hash(); FIXE = ("rocher", "sapin", "arbre", "buisson", "bois_mort", "grue", "conteneur", "voie", "grillage", "muret", "mur_pierre", "gabions", "palissade", "cloture_bois", "poteau", "parapet", "pile", "tunnel", "place", "quai", "perron", "heliport", "chalutier", "bateau", "barque", "balise", "cargo", "navire", "digue", "viaduc", "jetee", "tuyaux", "pylone", "cabine_cable", "mat_tyro", "avion", "shop", "mirador", "lampadaire", "reverbere", "mat_route", "tombe", "terre_", "bois_arbre", "poteau_couche", "feu_passage")
for n, L in I.items():
    for q in L: FREE_.add(q[0], q[1], max([math.hypot(*p) for p in SH[n]["pied"]] + [.4]) * q[4] if n in SH and n not in SIZE else .1)
def assise(n, q): g = [G_(*p) for p in turned_(q, SH[n]["pied"])]; return min(g), max(g)
moved = gone = 0
for n in ("mat_route", "reverbere", "lampadaire"):
    for q in I.get(n, []):
        if abs(q[2] - G_(q[0], q[1])) < 3 and len(SH[n]["pied"]) > 2: q[2] = round(min(q[2], min(G_(*p) for p in turned_(q, SH[n]["pied"])) - .03), 3)
for n in list(I):
    if n in SIZE or n.startswith(FIXE) or n not in SH or len(SH[n]["pied"]) < 3: continue
    big = max(math.hypot(*p) for p in SH[n]["pied"]); lim = .62 if big > 1.7 else .34
    for q in list(I[n]):
        if math.hypot(q[0] - DX, q[1] - DY) < 60 or abs(q[2] - G_(q[0], q[1])) > 1.6 or 268 < -q[1] < 304 and 90 < q[0] < 206: continue
        a_, b_ = assise(n, q)
        if b_ - a_ > lim:
            best = None
            for r_ in np.arange(.8, 6.5, .8):
                for t_ in range(10):
                    x, y = q[0] + r_ * cos(t_ * .628), q[1] + r_ * sin(t_ * .628); c_ = [x, y, 0, q[3], q[4]]; u_, v_ = assise(n, c_)
                    if v_ - u_ > lim * .8 or at(road, x, y) < 3.6 + big or at(path, x, y) < 1 + big or not dry(x, y, 2, 1) or door(x, y, 2.2 + big) or not hors(x, y, big * .8): continue
                    best = (x, y); break
                if best: break
            if not best: I[n].remove(q); gone += 1; continue
            q[0], q[1] = round(best[0], 2), round(best[1], 2); a_, b_ = assise(n, q); THINGS_.add(*best, big * .8); moved += 1
        q[2] = round(a_ + .22 * (b_ - a_), 3)
print("sur les pentes : deplaces", moved, "enleves", gone)
def low(w):
    """Does a wire hang too low over a road?"""
    a, b, k = w[0], w[1], (w[2] if len(w) > 2 else 1.1)
    for i in range(1, 30):
        t = i / 30; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; z = a[2] + (b[2] - a[2]) * t + 5.75 - k * 4 * t * (1 - t); m = (PA[:, 0] - x) ** 2 + (PA[:, 1] - y) ** 2; j = int(m.argmin())
        if m[j] < 12 and z - pts[j][2] < 4.4 or z - G_(x, y) < 2.6: return True
    return False
n = len(wires); wires = [w for w in wires if not low(w)]; print("fils trop bas enleves", n - len(wires))
I = {k: v for k, v in I.items() if v}
LO, HI = -16., 144.
np.round((np.clip(H2, LO, HI) - LO) / (HI - LO) * 65535).astype("<u2").tofile(OUT + "/hauteur_2.bin"); np.save(D + "/hauteur_fin.npy", H2.astype(np.float32))
TEINTES = dict(arbre_a=[[3.2, 1.22, .42], [3.3, .84, .34], [2.9, .50, .32], [3.2, 1.50, .50], [1.9, 1.25, .60]], arbre_b=[[3.4, 1.26, .40], [3.5, .88, .32], [3.0, .52, .30], [3.3, 1.46, .48], [2.0, 1.22, .56]])      # golds, oranges, reds: the light of the leaves is green, these take it back
json.dump(dict(ile=2, nom=P["nom"], bas=LO, haut=HI, bord=434, ciel=196, rail=dict(voie=RAIL["rail"], tunnels=RAIL["tunnels"], passages=RAIL["passages"]), helis=HP, shops=SHOPS, duel=DUEL, inst=I, vehicules=V, cibles=C, fils=wires, routes=[[[round(c, 2) for c in p] for p in r] for r in ROUTES], ponts=J["bridge"], demi=HA, grues=GRUES, quads=QUADS, dalles=P["dalles"], teintes=TEINTES, noms=[[n, x, y] for n, x, y, r in P["lieux"]], mouettes=[[110, -340], [30, -330], [230, -360], [-20, 60]]), open(OUT + "/placements_2.json", "w"), separators=(",", ":"), ensure_ascii=False)
print({k: len(v) for k, v in sorted(I.items())}, "total", sum(map(len, I.values())), "arbres", NT, "vehicules", len(V), "fils", len(wires), "shops", len(SHOPS), "cibles", len(C))
# ---------- The map seen from above ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from apercu_2 import paint, shade, cast
S = 1024; K = np.load(D + "/kinds.npz"); K = {k: K[k] for k in K.files}; c, w = paint(H2, K); L = .56 + .66 * shade(H2, z=1.15) - .26 * cast(H2); L = np.where(w, 1, L)[..., None]; m = Image.fromarray((c * L * 1.08).clip(0, 255).astype(np.uint8)).resize((S * 2, S * 2), Image.LANCZOS); d = ImageDraw.Draw(m); q_ = 2 * S / 897; T = lambda x, y: ((x + HA + .5) * q_, (HA + .5 - y) * q_)
def shape(b, W, L, c, o=(30, 30, 30)): d.polygon([T(*local(b, u * W / 2, v * L / 2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=c, outline=o)
for k, x, y, w_, h_, a in P["dalles"]: shape([x, y, 0, a], w_, h_, dict(bitume=(92, 93, 95), beton=(150, 148, 142), pave=(150, 138, 122))[k], None)
for k in ("sapin", "arbre_a", "arbre_b"):
    for x, y, z, a, s, t in I[k]: X, Y = T(x, y); r = (4.6 if k == "sapin" else 5.2) * s; g = (44, 66, 38) if k == "sapin" else ((186, 128, 36), (184, 98, 32), (150, 62, 30), (190, 150, 48), (122, 116, 46), 0, 0, 0, (150, 160, 158))[t]; d.ellipse([X - r + 2.4, Y - r - 1.2 + 2.4, X + r + 2.4, Y + r + 2.4], fill=tuple(int(v * .42) for v in g)); d.ellipse([X - r, Y - r, X + r, Y + r], fill=g)
for p in J["paths"]: d.line([T(*q[:2]) for q in p], fill=(168, 134, 92), width=5, joint="curve")
for w_, c in ((17, (52, 52, 54)), (13, (84, 84, 86)), (2, (182, 180, 172))): [d.line([T(p[0], p[1]) for p in r], fill=c, width=w_, joint="curve") for r in J["roads"]]
line_ = [T(p[0], p[1]) for p in RAIL["rail"] if P["tunnel"][0][0] - 4 < p[0] < P["tunnel"][1][0] + 4]; d.line(line_, fill=(46, 38, 34), width=11, joint="curve"); [d.line([line_[i], line_[i + 2]], fill=(214, 206, 194), width=6) for i in range(0, len(line_) - 2, 5)]
for q in (Q1, Q2): shape(q, 23.7, 55, (158, 156, 150))
shape([*local(Q1, 18.05, -1.65), 0, -90], 11, 56, (122, 64, 52)); shape(DUEL, 26, 78, (66, 80, 96))
for k in BOX[:3]:
    for x, y, z, a, s, t in I[k]: shape([x, y, 0, a], 6, 2.4, dict(conteneur_a=(160, 84, 62), conteneur_b=(72, 104, 136), conteneur_c=(94, 126, 94))[k])
ROOF = dict(eglise=(120, 116, 118), hangar=(150, 156, 158), hall_acier=(168, 172, 174), usine=(160, 162, 160), citerne=(214, 212, 204), poste_radar=(226, 226, 222), digue=(176, 172, 162), viaduc=(176, 164, 140), centre=(150, 152, 156), depot=(136, 96, 84))
for b in B: W, L = SIZE[b[4]]; shape(b, W, L, (232, 236, 240) if at(neige, b[0], b[1]) > .5 and b[4] not in ("poste_radar", "viaduc", "digue") else ROOF.get(b[4], ((168, 104, 78), (148, 90, 70), (120, 112, 104), (176, 140, 104))[int(abs(b[0] * 7 + b[1] * 3)) % 4]))
d.line([T(*p) for p in RAIL["rail"][0:0]] or [(0, 0), (0, 0)]); [d.line([line_[i], line_[i + 1]], fill=(214, 206, 194), width=5) for i in range(len(line_) - 1) if abs(RAIL["rail"][i][0]) < 60 and i % 4 == 0 and False]
for x, y in HP: X, Y = T(x, y); d.ellipse([X - 20, Y - 20, X + 20, Y + 20], fill=(90, 92, 94), outline=(240, 190, 40), width=4)
for g in GRUES[:2]: X, Y = T(*g[:2]); d.rectangle([X - 9, Y - 9, X + 9, Y + 9], fill=(240, 180, 30), outline=(20, 20, 20))
d.line([T(*GRUES[0][:2]), T(*GRUES[1][:2])], fill=(250, 210, 60), width=4); [d.line([T(*GRUES[i]["croc"][:2]), T(*GRUES[i + 1]["croc"][:2])], fill=(250, 210, 60), width=4) for i in range(2, len(GRUES), 2)]
for x, y, a in RAIL["tunnels"]: X, Y = T(x, y); d.rectangle([X - 13, Y - 16, X + 13, Y + 16], fill=(40, 40, 42), outline=(214, 206, 194), width=4)
m = m.resize((S, S), Image.LANCZOS); m.save(OUT + "/carte_2.webp", quality=88); m.save(OUT + "/carte_2.jpg", quality=92)
# ---------- Red: soft darkness against walls and under trees; green: dead leaves; blue: snow ----------
m = Image.new("L", (4 * HA + 2, 4 * HA + 2), 255); d = ImageDraw.Draw(m); T = lambda x, y: ((x + HA + .5) * 2, (HA + .5 - y) * 2)
for b in [b for b in B if b[4] not in ("viaduc", "digue", "halle_peage", "eglise_creuse")] + [Q1 + ["quai"], Q2 + ["quai"]]: W, L = SIZE.get(b[4], (23, 53)); d.polygon([T(*local(b, u * (W / 2 + .3), v * (L / 2 + .3))) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=70)
for k in BOX[:3] + ["gabions", "voiture"]:
    for x, y, z, a, s, t in I.get(k, []): W, L = (6, 2.4) if k in BOX else (4, 1.3) if k == "gabions" else (1.8, 4.2); d.polygon([T(*local([x, y, 0, a], u * W / 2, v * L / 2)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=70)
m = m.filter(ImageFilter.GaussianBlur(1.7)); t = Image.new("L", m.size, 255); d = ImageDraw.Draw(t)
for k in ("sapin", "arbre_a", "arbre_b"):
    for x, y, z, a, s, _ in I[k]: X, Y = T(x, y); r = 4.6 * s; d.ellipse([X - r, Y - r, X + r, Y + r], fill=130)
o = ImageChops.multiply(m, t.filter(ImageFilter.GaussianBlur(3.5))); sp = np.load(D + "/sol_plus.npz"); big = lambda a: Image.fromarray((a * 255).clip(0, 255).astype(np.uint8)).resize(o.size, Image.BICUBIC)
Image.merge("RGB", (o, big(sp["feuilles"]), big(sp["neige"]))).save(OUT + "/ombre_2.webp", quality=88)
import shutil; shutil.copy(D + "/sol_2.webp", OUT + "/sol_2.webp"); print("fini")
