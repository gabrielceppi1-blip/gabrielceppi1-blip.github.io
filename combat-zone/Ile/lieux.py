"""Places that are not houses: shops, filling station, three warehouses, garage, control tower, and the ready-made models around them.
python lieux.py <models> <textures> <out> <sketchfab folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importer import *
for n in ("metal_office_desk", "portable_generator", "barrel_03", "drawer_cabinet", "metal_trash_can", "utility_box_01", "wooden_crate_01", "covered_car", "old_tyre"):
    if n not in kits: load(n)
blancs = pbr("Tole blanche", (.62, .63, .62), rough=.5, metal=.2); neon = pbr("Neon", (3.2, 3.1, 2.9), rough=.4); sol = pbr("Sol galerie", tex("granite_tile_03"), tex("granite_tile_03", "n"), .45, (1.25, 1.2, 1.12)); depot = mat("Tole depot", "box_profile_metal_sheet", (.42, .10, .08)); anthracite = pbr("Alu sombre", (.05, .055, .06), rough=.4, metal=.5)
bleunuit = mat("Coque bleue", "green_metal_rust", (.09, .16, .24)); pontvert = mat("Pont vert", "green_metal_rust", (.20, .33, .27)); orange = mat("Orange secours", "green_metal_rust", (.95, .30, .05))
def enseigne(name, t, back, ink=(240, 236, 224), s=62, size=(768, 128)): return label(name, size, back, lambda d: (d.rectangle([4, 4, size[0] - 5, size[1] - 5], outline=ink, width=4), text(d, (size[0] / 2, size[1] / 2 + 2), t, s, ink)), .5)
def panneau(A, m, x0, x1, y, z0, z1, back=1): A.poly([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False); A.box((x0 - .04, y + .01, z0 - .04), (x1 + .04, y + .12, z1 + .04), anthracite, 1, "wetbn", col=False) if back else None
def vitrine(A, a, b, lo, hi, y=.12, step=1.6, door=None):
    """A shop front: thin dark frames and big panes. door = (left, right) stays open."""
    n = max(1, round((b - a) / step)); X = [a + (b - a) * i / n for i in range(n + 1)]
    for x in X: A.box((x - .035, y - .05, lo), (x + .035, y + .05, hi), anthracite, 1, "snwe", col=False)
    for z in (lo + .04, hi - .04): 
        for x0, x1 in zip(X, X[1:]):
            if door and z < lo + 1 and x0 >= door[0] - .1 and x1 <= door[1] + .1: continue
            A.box((x0, y - .045, z - .04), (x1, y + .045, z + .04), anthracite, 1, "sntb", col=False)
    for x0, x1 in zip(X, X[1:]):
        if door and x0 >= door[0] - .1 and x1 <= door[1] + .1: continue
        A.poly([(x0, y, lo), (x1, y, lo), (x1, y, hi), (x0, y, hi)], carreau, 1, "near", False, two=True); A.poly([(x0, y, lo), (x1, y, lo), (x1, y, hi), (x0, y, hi)], vitre, 1, "far", False)
        A.hull((x0, y - .02, lo), (x1, y + .02, hi))
def store(A, a, b, y, z, m, deep=1.3): A.poly([(a, y - deep, z - .55), (b, y - deep, z - .55), (b, y, z), (a, y, z)], m, uv=[(0, 0), ((b - a) / 1.2, 0), ((b - a) / 1.2, 1), (0, 1)], two=True, col=False); A.poly([(a, y - deep, z - .75), (b, y - deep, z - .75), (b, y - deep, z - .55), (a, y - deep, z - .55)], m, uv=[(0, 0), ((b - a) / 1.2, 0), ((b - a) / 1.2, .2), (0, .2)], two=True, col=False)
def raye(n, c): return label(n, (128, 128), (226, 222, 210), lambda d: d.rectangle([0, 0, 63, 127], fill=c), .9)
rayer, rayev, rayeb = raye("store rouge", (150, 34, 28)), raye("store vert", (38, 92, 60)), raye("store bleu", (36, 70, 112))

# ---------- Goods on shelves, made once and put many times ----------
SHELF = ready("8406794e"); GOODS = ready("eb61f246"); CART = ready("b96f8964"); TILL = ready("1efcbed7")
shelf_ = [o for o in SHELF if (lambda b: b[0][1] > -.6)(box_of([o])) and "glas" not in o.data.materials[0].name]
rack_ = [o for o in ready("17cf3c10") if "Sphere" not in o.name]
def prefabs():
    """Triangles of a two-sided shelf with its goods, one metre long."""
    a = Asset("_g"); lo, hi = box_of(shelf_)
    for o in shelf_: q = o.data.copy(); light(q, 260 if "base" in o.name else 90); a.mesh(q, T((0, 0, 0)) @ o.matrix_world, "near", look(o.data.materials[0], "Rayon", size=512))
    G = []
    for o in GOODS:
        lo, hi = box_of([o]); q = o.data.copy(); light(q, 72); G.append((q, T((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])) @ o.matrix_world, (hi - lo), look(o.data.materials[0], "Produit " + o.data.materials[0].name[:16].replace("Mat_", ""), size=512)))
    g = random.Random(12)
    for side in (-1, 1):
        for z in (.19, .42, .66, .90, 1.14):
            y = -.42
            while y < .40:
                q, M, d, m = g.choice(G); k = min(.0105, .205 / d[2]); w = max(d[0], d[1]) * k
                if y + w > .47: break
                a.mesh(q, T((side * .23, y + w / 2, z)) @ turn(g.uniform(-9, 9) + (90 if side > 0 else -90)) @ Matrix.Scale(k, 4) @ M, "near", m); y += w + .012
    r = a.g; del ASSETS["_g"]; return {m: tuple(np.concatenate([x[i] for x in v]) for i in range(3)) for (l, m), v in r.items()}
GOND = prefabs()
def stamp(A, G, M, layer="meuble"):
    W = np.array(A.M @ M)
    for m, (P, N, U) in G.items(): A.add(layer, m, P @ W[:3, :3].T + W[:3, 3], N @ np.linalg.inv(W[:3, :3]), U)
def gondole(A, x, y, n, a=90):
    """n metres of shelves, along x when a = 90."""
    for i in range(n): u = (i - (n - 1) / 2) * .97; stamp(A, GOND, T((x + (u if a == 90 else 0), y + (0 if a == 90 else u), 0)) @ turn(a))
    d = (n * .485, .37) if a == 90 else (.37, n * .485); A.hull((x - d[0], y - d[1], 0), (x + d[0], y + d[1], 1.37))
def of(L, name, scale, near, rot=0, mats=None, size=512):
    a = Asset("_t"); modele(name, L, scale, rot, near, 0, None, size, None, None, a, "near", mats=mats); r = a.g; del ASSETS["_t"]; return {m: tuple(np.concatenate([x[i] for x in v]) for i in range(3)) for (l, m), v in r.items()}
CADDIE, CAISSE = of(CART, "Caddie", 1.1, 1500), of(TILL, "Caisse", .25, 1300)
RACK = of(rack_, "Rayonnage", .0062, 12000, 90)
froid = label("vitrine froide", (512, 512), (26, 34, 44), lambda d: [(d.rectangle([x * 64 + 6 + (y % 2) * 3, y * 100 + 26, x * 64 + 50, y * 100 + 88], fill=[(170, 40, 34), (40, 96, 160), (220, 170, 50), (60, 130, 70), (225, 225, 220), (200, 100, 40)][(x * 5 + y * 3) % 6]), d.rectangle([0, y * 100 + 90, 511, y * 100 + 98], fill=(150, 156, 160))) for y in range(5) for x in range(8)], .3)
def frigo(A, x0, x1, y, s=-1):
    A.box((x0, y - .4, 0), (x1, y + .4, 2.15), blancs, 1, "snwet"); n = round((x1 - x0) / 1.1); w = (x1 - x0) / n
    for i in range(n): a, b = x0 + i * w + .05, x0 + (i + 1) * w - .05; q = [(a, y + s * .41, .15), (b, y + s * .41, .15), (b, y + s * .41, 1.95), (a, y + s * .41, 1.95)]; A.poly(q if s < 0 else [q[1], q[0], q[3], q[2]], froid, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
def comptoir(A, x0, x1, y0, y1, till=True, a=0):
    A.box((x0, y0, 0), (x1, y1, .92), bois2, 1.4, "snwe"); A.box((x0 - .05, y0 - .05, .92), (x1 + .05, y1 + .05, .98), anthracite, 1, "snwetb")
    if till: stamp(A, CAISSE, T(((x0 + x1) / 2, (y0 + y1) / 2, .98)) @ turn(a))
def lampes(A, X, Y, z, s=(1.2, .3)):
    for x in X:
        for y in Y: A.box((x - s[0] / 2, y - s[1] / 2, z - .06), (x + s[0] / 2, y + s[1] / 2, z), neon, 1, "swenb", "near", col=False); A.lamps.append(A.M @ Vector((x, y, z - .4)))
def meuble(A, kit, x, y, a=0, s=1., z=0., near=600):
    if kit not in kits: print("KIT ABSENT", kit); return
    A.whole(kit, T((x, y, z)) @ turn(a) @ Matrix.Scale(s, 4), near, 0, "meuble", True)
def portail(A, a, b, h, y, up, m=tolegrise): A.box((a, y, up), (b, y + .08, h), m, 2, "snb"); A.box((a - .05, y - .1, h - .1), (b + .05, y + .4, h + .28), anthracite, 1, "snwetb", col=False)

# ---------- Small shopping centre: a covered street, a supermarket on the left, four shops on the right ----------
A = Asset("centre"); X, Y, H = 20., 13., 5.6; A.M = T((0, 0, .1)); A.box((-X - .4, -Y - .4, -2.), (X + .4, Y + .4, -.01), beton, 3, "snwe"); A.box((-X, -Y, -.05), (X, Y, 0), sol, 2.4, "t"); A.box((-X - .4, -Y - .4, -.06), (X + .4, Y + .4, -.012), dalle, 3, "t")
S = cotes(-X, -Y, X, Y); DOORS = {}
front = [(-18.6, -13.2, .5, 3.4), (-12, -6.4, .5, 3.4), (-3.6, 3.6, 0, 3.9), (6.4, 11.6, .5, 3.4), (12.8, 18.6, .5, 3.4)]
mur(A, *S["s"], H + 1.1, clair, clair, front, .3, 3., anthracite); mur(A, *S["n"], H + 1.1, brique, clair, [(-3, -.4, 0, 2.9), (10, 13.4, 0, 3.4), (-14, -12.6, 0, 2.3), (-4.1, -3.02, H, H + 1.1)], .3, 2.4, anthracite)
mur(A, *S["e"], H + 1.1, brique, clair, [(-8.6, -7.2, 0, 2.3), (0, 3, 1.2, 2.8), (5, 8, 1.2, 2.8)], .3, 2.4, anthracite); mur(A, *S["w"], H + 1.1, brique, clair, [(-6, -4.6, 0, 2.3), (0, 3, 2.4, 3.4), (5, 8, 2.4, 3.4)], .3, 2.4, anthracite)
b = A.M
A.M = b @ S["s"][0]
for a, c, lo, hi in front: vitrine(A, a, c, lo, hi, .12, 1.45, (-1.8, 1.8) if lo == 0 else None)
panneau(A, enseigne("galerie", "GALERIE  DES  PINS", (34, 62, 50), s=70), -5.2, 5.2, -.62, 4.45, 6.15); A.box((-5.6, -.6, 0), (-5.1, 0, 6.5), taille, 1.2); A.box((5.1, -.6, 0), (5.6, 0, 6.5), taille, 1.2); A.box((-5.6, -2.4, 4.0), (5.6, 0, 4.28), anthracite, 2)
panneau(A, enseigne("marche", "SUPER  MARCHÉ", (150, 34, 28)), -17.2, -8, -.14, 3.9, 5.2); panneau(A, enseigne("cafe", "CAFÉ  DU  PORT", (72, 44, 26)), 7, 12, -.14, 3.75, 4.6); panneau(A, enseigne("pharma", "PHARMACIE", (28, 110, 66)), 13.4, 18.4, -.14, 3.75, 4.6)
store(A, 6.2, 11.8, 0, 3.7, rayer); 
for x in (-X, X - .001): A.box((min(x, x * .985), -.08, 0), (max(x, x * .985), 0, H + 1.1), taille, 1.2, "swe", col=False)
A.box((-X - .1, -.12, H + .9), (X + .1, .42, H + 1.2), anthracite, 2, "snwetb", col=False)
for k in "new": A.M = b @ S[k][0]; L = S[k][1] / 2; [A.box((p_, -.12, H + .9), (q_, .42, H + 1.2), anthracite, 2, "snwetb", col=False) for p_, q_ in (((-L - .1, -4.1), (-3.02, L + .1)) if k == "n" else ((-L - .1, L + .1),))]; A.box((-L, -.05, 0), (L, 0, .5), beton, 2, "st", col=False) if k != "n" and False else None
A.M = b @ S["e"][0]; [vitrine(A, a, a + 3, 1.2, 2.8, .12, 1.) for a in (0, 5)]; A.M = b @ S["w"][0]; [vitrine(A, a, a + 3, 2.4, 3.4, .12, 1.) for a in (0, 5)]; A.M = b
for r_ in ((-X, -Y, -3, Y), (3, -Y, 14.2, Y), (14.2, -Y, X, 8.6), (17., 8.6, X, Y), (-3, -Y, 3, -8), (-3, 4, 3, Y)): A.box((r_[0], r_[1], H - .25), (r_[2], r_[3], H), roof, 4, "t"); A.box((r_[0], r_[1], H - .4), (r_[2], r_[3], H - .39), ceiling, 3, "b")
A.box((14.2, 8.6, H - .4), (17., Y, H), beton, 2, "", col=False)
for x in (-3, 3): A.box((x - .12, -8, H - .4), (x + .12, 4, H + .75), blancs, 2, "snwet")
for y in (-8, 4): A.box((-3.12, y - .12, H - .4), (3.12, y + .12, H + .75), blancs, 2, "snwet")
for i in range(7): y = -8 + i * 2; A.bar((-3, y, H + .75), (0, y, H + 1.7), .05, blancs); A.bar((3, y, H + .75), (0, y, H + 1.7), .05, blancs)
A.bar((0, -8, H + 1.7), (0, 4, H + 1.7), .07, blancs)
for s in (-1, 1):
    for i in (0, 1, 2, 4, 5): y = -8 + i * 2; A.poly([(s * 3, y + .06, H + .74), (s * 3, y + 1.94, H + .74), (0, y + 1.94, H + 1.68), (0, y + .06, H + 1.68)], carreau, 1, "near", False, two=True)
# inside walls
def cloison(M, L, holes, m=clair): mur(A, M, L, H - .4, m, m, holes, .16, 3., anthracite)
cloison(T((-4, 0, 0)) @ turn(90), 2 * Y - .6, [(-9.5, -2.5, 0, 3.2), (3, 9.5, 0, 3.2)], creme); cloison(T((4, 0, 0)) @ turn(-90), 2 * Y - .6, [(-11.6, -7.6, 0, 2.9), (-5.4, -1.2, 0, 2.9), (1.4, 5.4, 0, 2.9), (8, 11.6, 0, 2.9)], creme)
for y in (-6.4, .1, 6.6): cloison(T((12, y, 0)), 15.7, [(6., 7.2, 0, 2.2)] if y != .1 else [(-1, .2, 0, 2.2)], creme if y < 6 else bleute)
A.M = b @ T((-4, 0, 0)) @ turn(90); panneau(A, enseigne("frais", "PRODUITS  FRAIS", (34, 92, 54)), -8.6, -3.4, -.08, 3.4, 4.2); A.M = b @ T((4, 0, 0)) @ turn(-90)
for t_, c, x0, x1 in (("ÉLECTRO", (30, 52, 96), 8.2, 11.4), ("SPORT", (166, 84, 24), 1.6, 5.2), ("PHARMACIE", (28, 110, 66), -5.2, -1.4), ("CAFÉ", (72, 44, 26), -11.4, -7.8)): panneau(A, enseigne("int " + t_.lower(), t_, c, size=(512, 128)), x0, x1, -.08, 3.05, 3.85)
A.M = b
for i, y in enumerate((-9.2, -6.6, -4, -1.4, 3.4, 6, 8.6)): gondole(A, -12.6, y, 9 if i != 3 else 7)
frigo(A, -18, -7, 12.2, -1); [frigo(A, -18.6 + 0 * i, -18.6 + 1.1, -6 + 0 * i) for i in ()]
for y in (-11.4,): [comptoir(A, x, x + .9, y - .9, y + .9, True, 90) for x in (-15.6, -13, -10.4)]
for i, (x, y, a) in enumerate(((-6.1, -11.6, 10), (-6.1, -10.9, 6), (-6.0, -10.2, 12), (-1.9, -11, 70), (1.6, 6.8, 200), (-16, 1.1, 100))): stamp(A, CADDIE, T((x, y, 0)) @ turn(a)); A.hull((x - .3, y - .3, 0), (x + .3, y + .3, .9))
comptoir(A, 13.5, 18.8, -8.6, -7.9); [(meuble(A, "WoodenTable_01", x, y), meuble(A, "painted_wooden_chair_01", x - .1, y - .95, 180), meuble(A, "painted_wooden_chair_01", x + .1, y + .95, 0)) for x, y in ((7, -10.6), (10.2, -10.4), (13.2, -11))]
gondole(A, 9.8, -3.2, 5); gondole(A, 9.8, -1.4, 5); comptoir(A, 16.4, 17.3, -5, -2); frigo(A, 5.6, 8.8, -6.0 + .1, 1)
gondole(A, 10, 3.4, 6); comptoir(A, 15.6, 18.4, 1.2, 1.9); [meuble(A, "steel_frame_shelves_01", x, 6.1, 0, .1) for x in (7, 9.4, 11.8)]
[(meuble(A, "WoodenTable_01", x, 9.6), meuble(A, "Television_01", x, 9.6, 180, 1, .76)) for x in (7, 9.5, 12)]; [meuble(A, "steel_frame_shelves_01", x, 12.3, 0, .1) for x in (7, 9.4, 11.6)]
for y in (-6, -2, 2): meuble(A, "planter_box_01", 0, y, 90, 1.) if "planter_box_01" in kits else None; meuble(A, "modular_street_seating", 1.9, y, 90, 1.) if False else None
A.box((-.5, 7.4, 0), (.5, 8.6, 2.2), taille, 1.2); panneau(A, enseigne("plan", "PLAN", (30, 40, 44), size=(256, 256)), -.45, .45, 7.38, .7, 1.9, 0)
lampes(A, (-17, -12.6, -8), (-10, -5, 0, 5, 10), H - .4); lampes(A, (7, 11.5, 16), (-9.5, -3, 3.4, 10), H - .4); lampes(A, (-1.6, 1.6), (-11, 7, 11), H - .4)
# to the roof, from outside and from the back shop
p, L, s, e = flight(A, 17.4, 16.4, -.1, -13.4, 0, 34, H + .1, 1.5, grille); A.rail(p + s, p + s + L + e, 1.05, jaune); A.rail(p - s, p - s + L + e, 1.05, jaune); A.box((2.2, 15.6, H - .12), (4.1, 17.2, H), grille, 2, "snwetb"); A.box((2.2, 13., H - .12), (4., 15.6, H), grille, 2, "snwetb"); A.rail((2.2, 13.2, H), (2.2, 17.2, H), 1.05, jaune); A.rail((2.2, 17.2, H), (4., 17.2, H), 1.05, jaune)
for x, y in ((2.4, 17), (4, 17), (2.4, 14.4), (4, 14.4)): A.box((x - .07, y - .07, -1), (x + .07, y + .07, H), acier, 1, "snwe")
[A.whole("exterior_aircon_unit", T((x, y, H)) @ turn(a), 700, 60) for x, y, a in ((-14, 6, 0), (-11.6, 6, 0), (9, -8, 90), (12, 8, 0))]; A.box((-16, -6, H), (-12, -3.6, H + 1.6), tolegrise, 2); A.box((8, 2, H), (10.6, 5, H + 1.3), tolegrise, 2)
DOORS["centre"] = [(0, -Y, "s"), (1.7, Y, "n"), (13.3, Y, "n")]
# the north wall opens on the roof stairs: low there
# ---------- Filling station: two pump islands, a shop ----------
PUMP = ready("57a98627"); A = Asset("station"); A.box((-11, -9.5, -1.6), (11, 9.5, .06), dalle, 4, "snwet")
for x in (-4.6, 4.6): modele("Pompe", PUMP, .27, 0, 5200, 900, None, 1024, None, T((x, -4.4, .02)), A); A.hull((x - 1.25, -7.2, 0), (x + 1.25, -1.8, .22)); A.hull((x - .5, -4.2, 0), (x + .5, -3.2, 4.4)); A.hull((x - .5, -5.6, 0), (x + .5, -4.6, 2.)); A.hull((x - 2.4, -8.5, 4.2), (x + 2.4, 0, 4.45))
X0, X1, Y0, Y1, H = -8., 6., 2.6, 9., 3.6; S = cotes(X0, Y0, X1, Y1); A.M = T((0, 0, .06)); b = A.M
mur(A, *S["s"], H, clair, clair, [(-6.5, 3.4, 0, 2.7)], .22, 3., anthracite); mur(A, *S["n"], H, brique, clair, [(-3.6, -2.4, 0, 2.2)], .22, 2.4); mur(A, *S["e"], H, brique, clair, [(-1.5, 1.5, 1., 2.4)], .22, 2.4, anthracite); mur(A, *S["w"], H, brique, clair, [], .22, 2.4)
A.M = b @ S["s"][0]; vitrine(A, -6.5, 3.4, 0, 2.7, .1, 1.65, (-1.55, 0.1)); panneau(A, enseigne("station", "ÉNERGIE +", (24, 84, 62), s=84), -4.6, 2, -.12, 2.85, 3.95); A.M = b @ S["e"][0]; vitrine(A, -1.5, 1.5, 1., 2.4, .1, 1.); A.M = b
A.box((X0 - .4, Y0 - 1.1, H), (X1 + .4, Y1 + .3, H + .3), blancs, 3, "snwetb"); A.box((X0 - .42, Y0 - 1.13, H + .02), (X1 + .42, Y0 - 1.1, H + .28), vert, 2, "s", col=False); A.box((X0, Y0, 0), (X1, Y1, .01), tiles, 2, "t")
gondole(A, -4, 5.2, 4); gondole(A, -4, 6.9, 4); frigo(A, X0 + .4, X0 + 6, Y1 - .7); comptoir(A, 2.6, 3.4, 4.2, 6.6, True, -90); lampes(A, (-5, -1, 3), (4.4, 7.2), H - .02); A.whole("exterior_aircon_unit", T((2, 7, H + .3)), 700, 50)
prix = label("prix", (256, 512), (22, 26, 28), lambda d: (d.rectangle([0, 0, 255, 120], fill=(24, 84, 62)), text(d, (128, 62), "ÉNERGIE +", 38, (240, 236, 224)), [(text(d, (70, 180 + i * 92), n, 34, (226, 222, 210)), text(d, (186, 180 + i * 92), p, 44, (255, 176, 40))) for i, (n, p) in enumerate((("SP95", "1.82"), ("SP98", "1.91"), ("GAZ.", "1.74"), ("GPL", "0.98")))]), .4)
A.box((9.4, -8.6, 0), (9.6, -7.2, 5.4), anthracite, 1); [A.poly([(x, y0, 1.6), (x, y1, 1.6), (x, y1, 5.3), (x, y0, 5.3)], prix, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False) for x, y0, y1 in ((9.61, -8.6, -7.2), (9.39, -7.2, -8.6))]
for x, y, k in ((-7.4, 1.9, "metal_trash_can"), (5.4, 1.7, "utility_box_01")): A.whole(k, T((x, y, 0)), 500, 40, "near", True) if k in kits else None
DOORS["station"] = [(-1.7, Y0, "s"), (2.6 - 1. + .4, Y1, "n")]
# ---------- Warehouse of the three: coloured steel, racks, a gallery ----------
A = hall("depot", 26, 17, 7.6, depot, 3.6, [("s", 0, 7, 5.4), ("n", -7, 4.4, 4.4)], dict(s=4, n=4, e=3, w=3), 0, tole, [("n", 9), ("e", 5), ("w", -5)], blancs, anthracite, ("s",))
b = A.M; A.M = b
for x, y, a in ((-10.4, -1.5, 0), (-6.6, -1.5, 0), (10.4, -2.6, 0)): stamp(A, RACK, T((x, y, 0)) @ turn(a)); A.hull((x - 1.55, y - 2.6, 0), (x - .85, y + 2.6, 3.7)); A.hull((x + .85, y - 2.6, 0), (x + 1.55, y + 2.6, 3.7))
A.box((-12.8, 3.6, 3.5), (12.8, 8.2, 3.65), grille, 2, "snwetb"); A.rail((-12.8, 3.6, 3.65), (5.8, 3.6, 3.65), 1.05, jaune); A.rail((7.4, 3.6, 3.65), (12.8, 3.6, 3.65), 1.05, jaune)
for x in (-12.6, -6.4, 0, 5.6, 12.6): A.box((x - .1, 3.65, 0), (x + .1, 3.85, 3.5), acier, 1, "snwe")
p, L, s, e = flight(A, 6.6, -3.2, 0, 0, 6.8, 20, 3.65, 1.5, grille); A.rail(p + s, p + s + L + e, 1.05, jaune); A.rail(p - s, p - s + L + e, 1.05, jaune)
for x, y, z, k in ((-3.6, 5.6, 3.65, 1.9), (-9, 6.4, 3.65, 2.1), (3, 6.6, 3.65, 1.7), (-2.8, -6.6, 0, 2.2), (-3.9, -6.2, 0, 1.8), (3.2, 6, 0, 2.2), (12, 1, 0, 2.)): meuble(A, "wooden_crate_01", x, y, R.uniform(-20, 20), k, z, 300)
meuble(A, "metal_office_desk", 11, 6.6, 0, 1, 3.65); A.lamps += [Vector((x, y, 6.4)) for x in (-8, 0, 8) for y in (-4, 4)]; lampes(A, (-8, 0, 8), (-3.6, 1), 6.9, (2.2, .25))
A.M = T((0, -8.5, .1)); panneau(A, enseigne("depot", "DÉPÔT", (28, 30, 32), (236, 190, 60), 84, (512, 128)), -2.6, 2.6, -.12, 5.85, 7.1); portail(A, -3.5, 3.5, 5.4, .1, 4.5); A.box((-5, -3.4, -1.5), (5, 0, -.1), dalle, 3, "swet"); A.M = Matrix()
DOORS["depot"] = [(0, -8.5, "s"), (7, 8.5, "n"), (-9, 8.5, "n")]
# ---------- Garage ----------
A = Asset("garage"); X, Y, H = 7.5, 5., 4.6; A.box((-X - .3, -Y - .3, -1.6), (X + .3, Y + .3, .06), dalle, 3, "snwet"); S = cotes(-X, -Y, X, Y); A.M = T((0, 0, .06)); b = A.M
mur(A, *S["s"], H, brune, clair, [(-6.8, -3., 0, 3.2), (-2.2, 1.6, 0, 3.2), (2.6, 3.7, 0, 2.2), (4.4, 6.8, 1., 2.3)], .24, 2.2, anthracite); mur(A, *S["n"], H, brune, clair, [(-4.4, -3.2, 0, 2.2), (0, 3, 2., 3.2)], .24, 2.2); mur(A, *S["e"], H, brune, clair, [(-2, 1, 1.1, 2.6)], .24, 2.2); mur(A, *S["w"], H, brune, clair, [], .24, 2.2)
A.M = b @ S["s"][0]; portail(A, -6.8, -3., 3.2, .1, 2.7, rouge); portail(A, -2.2, 1.6, 3.2, .1, 1.2, rouge); A.M = b @ S["s"][0]; vitrine(A, 4.4, 6.8, 1., 2.3, .1, 1.2); panneau(A, enseigne("garage", "GARAGE  DU  LAC", (30, 52, 96)), -5.6, 1.6, -.12, 3.55, 4.45)
for k in "snwe": A.M = b @ S[k][0]; L = S[k][1] / 2; [angle(A, s * L, s, 0, H) for s in (-1, 1)]; [A.box((p_, -.1, H - .05), (q_, .34, H + .5), taille, 1.2, "snwetb") for p_, q_ in (((-3.6, L + .1),) if k == "e" else ((-L - .1, L + .1),))]; k == "e" and A.box((-L - .1, -.1, H - .05), (-3.6, .34, H), taille, 1.2, "snwetb")
A.M = b; A.box((-X, -Y, H - .2), (X, Y, H), roof, 4, "tb"); cloison2 = [mur(A, T((2.3, 0, 0)) @ turn(-90), 9.6, H - .2, clair, clair, [(-1.6, -.5, 0, 2.2)], .14, 3.)]
A.box((-5.9, -1.4, 0), (-5.6, 1.6, 2.4), jaune, 1); A.box((-4.2, -1.4, 0), (-3.9, 1.6, 2.4), jaune, 1); A.whole("covered_car", T((.0, .4, 0)), 900, 0, "meuble", True); [meuble(A, "steel_frame_shelves_01", x, 4.3, 0, .1) for x in (-6.2, -3.9, .6)]; [meuble(A, "old_tyre", -6.9, y, 0, 1, z) for y in (-3.6, -2.9) for z in (0, .2, .4)]; meuble(A, "metal_office_desk", 5.4, 1, 90); meuble(A, "drawer_cabinet", 6.9, 3.4, -90); meuble(A, "barrel_03", 1.7, 4.2); meuble(A, "portable_generator", -1.4, 4.2)
lampes(A, (-5, -.6, 5), (-2, 2), H - .22); p, L, s, e = flight(A, 8.5, 4.4, -.06, 0, -8., 24, H + .06, 1.2, grille); A.rail(p - s, p - s + L + e, 1.05, jaune); A.box((7.4, -5.1, H - .1), (9.1, -3.6, H), grille, 2, "snwetb"); A.rail((9.1, -5.1, H), (9.1, -3.6, H), 1.05, jaune); A.rail((7.5, -5.1, H), (9.1, -5.1, H), 1.05, jaune); [A.box((x - .06, -5. , -1), (x + .06, -4.9, H), acier, 1, "snwe") for x in (9,)]
DOORS["garage"] = [(-4.9, -Y, "s"), (3.8, Y, "n")]
# ---------- Two shops under one roof, for the small towns ----------
A = Asset("commerce"); X, Y, H = 8., 5., 4.; A.box((-X - .3, -Y - .3, -1.6), (X + .3, Y + .3, .06), pierre, 2.4, "snwe"); A.box((-X - .3, -Y - .3, .0), (X + .3, Y + .3, .06), dalle, 3, "t"); S = cotes(-X, -Y, X, Y); A.M = T((0, 0, .06)); b = A.M
F = [(-7.3, -1.2, 0, 2.8), (1.2, 7.3, 0, 2.8)]; mur(A, *S["s"], H, creme, clair, F, .24, 3., taille); mur(A, *S["n"], H, creme, clair, [(-5.6, -4.4, 0, 2.2), (4.4, 5.6, 0, 2.2)], .24, 3.); mur(A, *S["e"], H, creme, clair, [(-1.1, 1.1, .9, 2.4)], .24, 3.); mur(A, *S["w"], H, creme, clair, [(-1.1, 1.1, .9, 2.4)], .24, 3.)
for k in "snwe":
    A.M = b @ S[k][0]; L = S[k][1] / 2; [angle(A, s * L, s, 0, H) for s in (-1, 1)]; A.box((-L - .12, -.14, H - .1), (L + .12, .36, H + .14), taille, 1.2, "snwetb"); [(A.box((p_ if p_ > -L else -L, 0, H + .14), (q_, .24, H + .95), creme, 3, "snwe"), A.box((p_ - .05, -.05, H + .95), (q_ + .05, .3, H + 1.05), taille, 1.2, "snwetb")) for p_, q_ in (((-L, 4.25), (5.9, L)) if k == "n" else ((-L, L),))]
    if k in "ew": fenetre(A, -1.1, 1.1, .9, 2.4)
A.M = b @ S["s"][0]
for i, (n, c, st) in enumerate((("BOULANGERIE", (120, 66, 28), rayer), ("ÉPICERIE", (32, 84, 58), rayev))): a, c1 = F[i][0], F[i][1]; vitrine(A, a, c1, 0, 2.8, .1, 1.5, (a + (3.0 if i == 0 else 1.5), a + (4.7 if i == 0 else 3.1))); panneau(A, enseigne(n.lower(), n, c), a + .5, c1 - .5, -.12, 3.1, 3.8); store(A, a - .1, c1 + .1, -.02, 3.05, st)
A.M = b; mur(A, T((.08, 0, 0)) @ turn(90), 9.5, H - .2, clair, creme, [(2.4, 3.5, 0, 2.2)], .16, 3.); A.box((-X, -Y, H - .2), (X, Y, H + .14), roof, 4, "tb"); A.box((-X, -Y, 0), (X, Y, .012), tiles, 2, "t")
comptoir(A, -6.8, -2, .6, 1.3); [meuble(A, "steel_frame_shelves_01", x, 4.2, 0, .1) for x in (-6.8, -2.6)]; gondole(A, 4.2, 1.6, 4); gondole(A, 4.2, -.4, 4); frigo(A, 1.4, 4., 4.3); comptoir(A, 6.4, 7.1, -3.4, -1.4, True, 90); lampes(A, (-5, -2, 3, 6), (-1.5, 2.2), H - .22)
p, L, s, e = flight(A, 4.2, 5.9, -.06, -8.4, 0, 24, H + .2, 1.2, grille); A.rail(p - s, p - s + L + e, 1.05, acier); A.rail(p + s, p + s + L + e, 1.05, acier); A.box((-5.9, 5.2, H + .02), (-4.2, 6.5, H + .14), grille, 2, "snwetb"); A.box((-5.9, 6.38, -1), (-5.8, 6.48, H), acier, 1, "snwe")
DOORS["commerce"] = [(-3.5, -Y, "s"), (3.5, -Y, "s"), (-5, Y, "n"), (5, Y, "n")]
# ---------- Control tower: stairs inside, a glazed room on top ----------
A = Asset("controle"); r, F = 3.1, 13.5; A.box((-r - .8, -r - .8, -2), (r + .8, r + .8, .06), beton, 3, "snwet"); A.M = T((0, 0, .06)); b = A.M; S = cotes(-r, -r, r, r)
for k in "snwe": mur(A, *S[k], F, beton, beton, ([(-.8, .8, 0, 2.4)] if k == "s" else []) + ([(-.4, .4, z, z + 1.3) for z in (4.4, 7.4, 10.4)] if k != "s" else [(1.4, 2.2, z, z + 1.3) for z in (3.4, 6.4, 9.4)]), .3, 3., taille); A.M = b @ S[k][0]; [A.box((-r - .03, -.05, z), (r + .03, 0, z + .16), taille, 1.2, "swetb", col=False) for z in (3, 6, 9, 12)]; A.M = b
for i in range(9):
    z = i * 1.5; s_ = 1 if i % 2 == 0 else -1
    p, L, s, e = flight(A, -1.35 * s_, -1.55 * s_, z, 0, 3.1 * s_, 9, 1.5, 1.3, beton); A.rail(p + s * (-1 if s_ > 0 else -1), p + s * (-1) + L + e, .95, acier)
    A.box((-2.8, 1.5 if s_ > 0 else -2.8, z + 1.36), (2.8, 2.8 if s_ > 0 else -1.5, z + 1.5), beton, 2, "snwetb")
g = 4.4; O = ((-g, -g, -1.95, g), (-1.95, 1.5, g, g), (-1.95, -g, g, -2.8), (-.7, -2.8, g, 1.5))
for a_, b_, c_, d_ in O: A.box((a_, b_, F - .02), (c_, d_, F + .0), tiles, 2, "t"); A.box((a_, b_, F - .3), (c_, d_, F - .28), beton, 3, "b")
A.rail((-.7, -2.8, F), (-.7, 1.4, F), 1., jaune); A.box((-g, -g, F - .3), (g, g, F), beton, 3, "snwe")
S = cotes(-g + .9, -g + .9, g - .9, g - .9); L = g - .9
for k in "snwe":
    A.M = b @ T((0, 0, F)) @ S[k][0]; dr = (-.7, .7) if k == "n" else None; mur(A, Matrix(), 2 * L, .95, blancs, blancs, [(-.7, .7, 0, .95)] if dr else [], .12, 2.); vitrine(A, -L, L, .95, 2.75, .06, 1.4, None if not dr else (-9, -8)) if not dr else (vitrine(A, -L, -.7, .95, 2.75, .06, 1.4), vitrine(A, .7, L, .95, 2.75, .06, 1.4)); A.M = b @ T((0, 0, F)) @ cotes(-g, -g, g, g)[k][0]; A.rail((-g + .05, .08, 0), (g - .05, .08, 0), 1.05, acier)
A.M = b; A.box((-g, -g, F + 2.75), (g, g, F + 3.05), blancs, 3, "snwetb"); A.box((-g - .02, -g - .02, F + 2.8), (g + .02, g + .02, F + 2.95), rouge, 2, "snwe", col=False)
for x, y, h in ((-2, -2, 4.6), (1.6, 1, 3.2), (2.4, -1.6, 2.2)): A.bar((x, y, F + 3), (x, y, F + 3 + h), .04, blancs); A.box((x - .1, y - .1, F + 3 + h), (x + .1, y + .1, F + 3.2 + h), rouge, 1, col=False)
A.box((.4, -3.2, F), (3.2, -2.3, F + .85), anthracite, 1); A.box((2.4, -2.2, F), (3.2, 1.2, F + .85), anthracite, 1); meuble(A, "Television_01", 1.4, -2.75, 180, .8, F + .86); meuble(A, "Television_01", 2.8, -.4, 90, .8, F + .86); lampes(A, (0,), (0,), F + 2.74)
DOORS["controle"] = [(0, -r, "s")]
# ---------- The fighting ship: a wide steel deck far out at sea, solid sides all around ----------
A = Asset("navire"); B, dk = 27., 4.6; st = [(-38, .02), (-36, .30), (-32.5, .62), (-28.5, .86), (-25, 1), (36, 1), (41, .93), (43, .82)]; rows = [(-1.8, .55), (.4, .88), (dk, 1.), (dk + 1.3, 1.012)]; dist = 0
def pont(i, j, s):
    y, w = st[i]; z, k = rows[j]; w = w ** (1 if j > 1 else 1.35) * B / 2 * k; return (s * w, y - (1.8 * (z + 1.8) / 7 if i == 0 else 0), z + (1.7 if i == 0 else 1.1 if i == 1 else .45 if i == 2 else 0) * (j > 2))
for i in range(len(st) - 1):
    g = st[i + 1][0] - st[i][0]
    for j in range(3):
        for s_ in (-1, 1):
            q = [pont(i, j, s_), pont(i + 1, j, s_), pont(i + 1, j + 1, s_), pont(i, j + 1, s_)]; uv = [(dist / 4, rows[j][0] / 4), ((dist + g) / 4, rows[j][0] / 4), ((dist + g) / 4, rows[j + 1][0] / 4), (dist / 4, rows[j + 1][0] / 4)]
            if s_ < 0: q, uv = q[::-1], uv[::-1]
            A.poly(q, blanc if j == 2 else rouge if j == 0 else bleunuit, 4, uv=uv)
            if j == 2:                                      # the inside of the bulwark, its top and its posts
                n_ = [(p[0] - s_ * .22 if abs(p[0]) > .5 else p[0], p[1] + (.3 if i == 0 and k_ in (0, 3) else 0), p[2]) for k_, p in enumerate(q)]; A.poly(n_[::-1], toleverte if False else blanc, 3); A.poly([q[3], q[2], n_[2], n_[3]] if s_ > 0 else [q[1], q[0], n_[0], n_[1]], acier, 2, two=True)
                a_, b_ = (q[3], q[2]) if s_ > 0 else (q[1], q[0]); A.bar((a_[0] - s_ * .1, a_[1], a_[2] + .32), (b_[0] - s_ * .1, b_[1], b_[2] + .32), .035, jaune)
                for k_ in range(int(abs(g) / 1.8) + 1): f_ = k_ / (int(abs(g) / 1.8) + 1); c_ = [a_[t_] + (b_[t_] - a_[t_]) * f_ for t_ in range(3)]; A.bar((c_[0] - s_ * .1, c_[1], c_[2]), (c_[0] - s_ * .1, c_[1], c_[2] + .32), .025, jaune); A.poly([(c_[0] - s_ * .22, c_[1] - .04, dk), (c_[0] - s_ * .62, c_[1], dk), (c_[0] - s_ * .22, c_[1], dk + 1.2)], blanc, 2, two=True, col=False)
    A.poly([pont(i, 2, -1), pont(i, 2, 1), pont(i + 1, 2, 1), pont(i + 1, 2, -1)], pontvert, 3); dist += g
A.poly([pont(7, j, s_) for j, s_ in ((1, 1), (1, -1), (3, -1), (3, 1))], bleunuit, 4, two=True); A.poly([pont(7, j, s_) for j, s_ in ((0, 1), (0, -1), (1, -1), (1, 1))], rouge, 4)
# marks of paint on the deck
for x in (-10.9, 10.9): A.box((x - .09, -25, dk), (x + .09, 25, dk + .012), jaune, 2, "t", col=False)
for y in (-25, 25): A.box((-10.9, y - .09, dk), (10.9, y + .09, dk + .012), jaune, 2, "t", col=False)
for y in (-20, 20): [A.poly([(math.cos(a) * r1, y + math.sin(a) * r1, dk + .014), (math.cos(a) * r2, y + math.sin(a) * r2, dk + .014), (math.cos(b_) * r2, y + math.sin(b_) * r2, dk + .014), (math.cos(b_) * r1, y + math.sin(b_) * r1, dk + .014)], blanc, 1, col=False) for r1, r2 in ((1.7, 1.9),) for a, b_ in [(2 * math.pi * k / 28, 2 * math.pi * (k + 1) / 28) for k in range(28)]]
# hold in the middle: low, one can climb on it
A.box((-2.6, -2.4, dk), (2.6, 2.4, dk + 1.05), jaune, 2, "snwe"); A.box((-2.75, -2.55, dk + 1.05), (2.75, 2.55, dk + 1.2), acier, 2, "snwetb")
for y in (-1.8, -.9, 0, .9, 1.8): A.box((-2.7, y - .06, dk + 1.2), (2.7, y + .06, dk + 1.26), acier, 1, "snwet", col=False)
for s_ in (-1, 1):
    for x in (-11.9, 11.9): A.bar((x, s_ * 20, dk), (x, s_ * 20, dk + 7.), .09, blanc); A.box((x - .45, s_ * 20 - .2, dk + 6.9), (x + .45, s_ * 20 + .2, dk + 7.2), neon, 1, col=False)
# steel walls that close both ends, and a net above the rail: nobody falls into the sea
for y, w_ in ((-25.4, 13.2), (27.2, 13.4)): A.box((-w_, y - .12, dk), (w_, y + .12, dk + 2.7), bleunuit, 2.4, "snwet"); [A.box((x - .1, y - .2, dk), (x + .1, y + .2, dk + 2.8), jaune, 1, "snwet", col=False) for x in range(-12, 13, 4)]
for x in (-13.1, 13.1):
    A.hull((x - .06, -25.4, dk), (x + .06, 27.2, dk + 6.)); [A.bar((x, y, dk + 1.2), (x, y, dk + 2.7), .035, acier) for y in range(-25, 28, 3)]; [A.bar((x, -25.4, z), (x, 27.2, z), .012, acier, "near") for z in (dk + 1.7, dk + 1.95, dk + 2.2, dk + 2.45, dk + 2.7)]
# castle at the back: closed, windows, decks, bridge, funnel, boats
for f, (w, y0, y1) in enumerate(((10.6, 28.4, 40.4), (9.2, 29.4, 40.), (7.8, 30.4, 39.4), (8.6, 31., 37.4))):
    z = dk + 2.8 * f; A.box((-w, y0, z), (w, y1, z + 2.8), blanc, 3, "snwet"); A.box((-w - 1., y0 - .9, z + 2.68), (w + 1., y1 + .4, z + 2.84), acier, 3, "snwetb")
    if f < 3: A.rail((-w - .9, y0 - .8, z + 2.84), (w + .9, y0 - .8, z + 2.84), 1., blanc); [A.rail((k * (w + .9), y0 - .8, z + 2.84), (k * (w + .9), y1 + .3, z + 2.84), 1., blanc) for k in (-1, 1)]
    if f == 3: A.box((-w - .02, y0 - .03, z + 1.0), (w + .02, y0, z + 2.2), vitre, 1, "s", col=False); [A.box((x - .07, y0 - .09, z + .9), (x + .07, y0, z + 2.3), blanc, 1, "swe", col=False) for x in [-w + i * (2 * w / 9) for i in range(10)]]
    else:
        for i in range(7):
            x = -w + 1.4 + i * (2 * w - 2.8) / 6
            if f == 0 and i == 3: A.box((x - .55, y0 - .05, z), (x + .55, y0, z + 2.1), bleunuit, 1, "swet", col=False); continue
            tube(A, (x, y0 - .07, z + 1.65), (x, y0 + .02, z + 1.65), .3, acier, 14, "near"); tube(A, (x, y0 - .09, z + 1.65), (x, y0 - .02, z + 1.65), .22, vitre, 14)
z = dk + 11.2; tube(A, (0, 37, z - 2.8), (0, 37.8, z + 3.4), 1.5, rouge, 18, r2=1.25); tube(A, (0, 37.55, z + 2.3), (0, 37.8, z + 3.42), 1.34, noir, 18, r2=1.28); A.bar((0, 33, z), (0, 33, z + 6), .1, blanc); A.bar((-2, 33, z + 4), (2, 33, z + 4), .06, blanc); A.box((-1.3, 32.85, z + 2.3), (1.3, 33.15, z + 2.6), blanc, 1, col=False)
for s_ in (-1, 1): tube(A, (s_ * 11.4, 31.5, dk + 3.7), (s_ * 11.4, 37, dk + 3.7), .85, orange, 12); [A.bar((s_ * 10., y, dk + 2.8), (s_ * 11.4, y, dk + 5.4), .08, blanc) for y in (32, 36.5)]
# anchor winch at the front, and a wall that closes the bow
A.box((-3, -31.4, dk), (3, -29.6, dk + 1.2), acier, 2); [tube(A, (x - .7, -30.5, dk + 1.5), (x + .7, -30.5, dk + 1.5), .6, rouille, 14) for x in (-1.6, 1.6)]; A.bar((0, -33.5, dk), (0, -33.5, dk + 8.5), .12, blanc)
# ---------- Ready-made models ----------
A = modele("maison_bois", "7f496b30", .92, 0, 24000, 2600, None, 2048, "mesh"); A = modele("cabanon", "64f09376", .56, 0, 2700, 700, None, 2048, "mesh"); modele("epicerie", "0ed14367", .62, 0, 12700, 1800, lambda o: "Ground" not in o.data.materials[0].name, 2048, "mesh", ground=0.)
A = modele("guet", "042f327a", .0105, 0, 6100, 1400, None, 2048, "mesh")
def libre(t, F):
    """Is a triangle out of the way of somebody on these slopes (x0, y0, x1, y1, along, z0, z1)?"""
    n = min(60, max(6, int(max((t[0] - t[1]).length, (t[1] - t[2]).length, (t[2] - t[0]).length) / .08)))
    for i in range(n + 1):
        for j in range(n + 1 - i):
            v = t[0] + (t[1] - t[0]) * (i / n) + (t[2] - t[0]) * (j / n)
            for x0, y0, x1, y1, k, z0, z1 in F:
                if min(x0, x1) < v.x < max(x0, x1) and min(y0, y1) < v.y < max(y0, y1):
                    u = (v.x - x0) / (x1 - x0) if k == "x" else (v.y - y0) / (y1 - y0); z = z0 + (z1 - z0) * u
                    if z - .35 < v.z < z + 2.05: return False
    return True
F = [(1.5, -1.95, -1.0, -.92, "x", .0, 4.12), (-1.97, -.78, -1.0, 1.05, "y", 4.12, 7.18), (-.35, 1.03, 1.5, 1.95, "x", 7.18, 10.33)]; Q = F + [(-1.97, -1.97, -.95, -.7, "x", 4.12, 4.13), (-1.97, 1.0, -.3, 1.95, "x", 7.18, 7.19), (1.45, .4, 1.95, 1.95, "x", 10.33, 10.34), (1.5, -1.95, 2.9, -.92, "x", .0, .01)]
A.col = [t for t in A.col if libre(t, Q)]
for key, L in A.g.items():                                    # the brace right in front of the steps goes: one had to walk through it
    for i, (P, N, U) in enumerate(L):
        k = np.repeat([libre([Vector(v) for v in t], [(2.05, -1.7, 2.9, -.7, "x", .8, .81)]) for t in P.reshape(-1, 3, 3)], 3); print("ENLEVE", key, int((~k).sum() // 3)); L[i] = (P[k], N[k], U[k])
for x0, y0, x1, y1, k, z0, z1 in Q[:6]: q = [(x0, y0, z0), (x1, y0, z1 if k == "x" else z0), (x1, y1, z1), (x0, y1, z0 if k == "x" else z1)]; A.poly(q, bois, 2, "", True); A.poly(q[::-1], bois, 2, "", True)
def garde(p, q): A.col.extend([[Vector(p), Vector(q), Vector(q) + Vector((0, 0, 1))], [Vector(p), Vector(q) + Vector((0, 0, 1)), Vector(p) + Vector((0, 0, 1))]])
for p, q in (((.9, -.92, 1.), (-.6, -.92, 3.5)), ((-1., -.3, 5.), (-1., .6, 6.5)), ((.1, 1.03, 8.), (1.3, 1.03, 10.0)), ((1.5, -1.97, 0), (-1.97, -1.97, 4.1)), ((-1.98, -1.97, 4.1), (-1.98, 1.95, 7.2)), ((-1.98, 1.97, 7.2), (1.97, 1.97, 10.3)), ((-.4, 1.0, 10.33), (1.4, 1.0, 10.33)), ((1.98, 1.97, 10.33), (1.98, .3, 10.33)), ((-.5, 1.0, 10.33), (-.5, 1.95, 10.33))): garde(p, q)
modele("chateau_eau", [o for o in ready("2a3963db") if (lambda b: b[1][0] < -18)(box_of([o]))], .5, 0, 9000, 1600, None, 1024, "box"); modele("antenne", "e0bd9e8f", .02, 0, 12000, 2200, None, 1024, "box")
modele("manufacture", "0dafa7aa", .0088, 90, 40000, 9000, None, 2048, "box", tourne=True); modele("halle", "4bb58f75", 1.3, 0, 36000, 9000, lambda o: "Object007" not in o.name and "Plane014" not in o.name, 2048, "box"); modele("minoterie", "08a4f422", .62, 0, 1080, 1080, lambda o: o.name.startswith("Object_2"), 2048, "box")
modele("car_brule", "fdf39ca8", .8, 90, 14000, 1800, None, 1024, "box"); modele("camion", "f953c51a", 1.05, 0, 8400, 1300, None, 2048, "box"); modele("bulldozer", "2137d93b", .0105, 0, 12000, 1500, None, 1024, "box"); modele("echafaudage", "56c63eb1", .0072, 0, 9000, 1800, None, 1024, "mesh")
def tente():
    """The army tent, its two ends open: one walks through it. The model comes closed and hollow, so its cloth gets an inner side."""
    def put_(A, kit, x, y, a, s, z, near=700): A.whole(kit, T((x, y, z)) @ turn(a) @ Matrix.Scale(s, 4), near, 0, "meuble", True)
    K = .42 / .34; A = modele("tente", [o for o in ready("016f79c8") if o.name.startswith("Object_2")], .42, 0, 5000, 900, None, 1024, None); w, d, h = A.size; X, Z = .56 * K, 1.6 * K; prof = []
    for (l, m), L in list(A.g.items()):
        out = []
        for P, N, U in L:
            c = P.reshape(-1, 3, 3).mean(1); k = np.repeat(~((abs(c[:, 0]) < X) & (c[:, 2] < Z) & (abs(c[:, 1]) > 3.6 * K)), 3); P, N, U = P[k], N[k], U[k]; out.append((P, N, U))
            q = (P - N * .035).reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3); out.append((q.astype(np.float32), (-N).reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3), U.reshape(-1, 3, 2)[:, ::-1].reshape(-1, 2)))
            if l == "near": prof.append(P[abs(P[:, 1]) < 3.4 * K])
        A.g[(l, m)] = out
    p = np.concatenate(prof); E = 4.08 * K; side = []                 # what stops a body: the arch of the cloth, and the two ends around their door
    for a in np.linspace(0, math.pi, 13): u = np.array((math.cos(a), math.sin(a))); side.append(tuple(u * float(np.percentile((p[:, (0, 2)] @ u), 99))))
    for a, b in zip(side, side[1:]): A.col += [[Vector((a[0], -E, a[1])), Vector((b[0], -E, b[1])), Vector((b[0], E, b[1]))], [Vector((a[0], -E, a[1])), Vector((b[0], E, b[1])), Vector((a[0], E, a[1]))]]
    for y in (-E, E):
        for a, b in zip(side, side[1:]):
            q = [(a[0], a[1]), (b[0], b[1]), (max(-X, min(X, b[0])), min(Z, b[1])), (max(-X, min(X, a[0])), min(Z, a[1]))]
            A.col += [[Vector((q[i][0], y, q[i][1])) for i in t] for t in ((0, 1, 2), (0, 2, 3))]
    A.box((-w / 2 + .25, -E, -1.2), (w / 2 - .25, E, .10), dalle, 3, "snwet")
    A.box((-X - .05, -E - .9, -1.2), (X + .05, -E, .06), dalle, 3, "snwet"); A.box((-X - .05, E, -1.2), (X + .05, E + .9, .06), dalle, 3, "snwet")
    for x, y, r in ((-1.75, -3.3, 0), (-1.75, -.7, 0), (1.75, 2.7, 0)): put_(A, "old_bed_frame", x, y, r, .9, .1)
    for x, y, r, k in ((1.9, -3.4, 8, 1.5), (1.85, -2.2, -12, 1.4), (-1.9, 3.2, 4, 1.5)): put_(A, "wooden_crate_01", x, y, r, k, .1, 300)
    A.lamps += [Vector((0, y, 2.9)) for y in (-2.4, 2.4)]; DOORS["tente"] = [(0, -E, "s"), (0, E, "n")]
modele("benne", [o for o in ready("b9ec48be") if "Dumpster_01" in o.data.materials[0].name], 1.05, 0, 2600, 400, None, 1024, "box"); tente(); modele("chariot", "060f3f8b", .0125, 0, 6000, 900, None, 1024, "box")
KIT = ready("d7b800df")
for n, w, near in (("betonniere", "Cement_Mixer", 2400), ("cone", "Orange_Cone", 400), ("barrage", "Roadblocks_2", 700), ("echelle", "Ladder", 560)): modele(n, [o for o in KIT if o.data.materials[0].name.startswith(w)], 1.15 if n == "betonniere" else .8 if n == "cone" else 1., 0, near, 120, None, 512, "box" if n != "cone" else None)
modele("vieille_station", [o for o in ready("59fd8a6a") if "letters" not in o.name], .2, 90, 4600, 1400, None, 1024, "mesh")
for n, v in list(ASSETS.items()):
    if n == "caddies": pass
A = Asset("caddies"); [stamp(A, CADDIE, T((i * .32 - .8, 0, 0)) @ turn(90), "near") for i in range(6)]; A.hull((-1.3, -.35, 0), (1.3, .35, .95))
A = Asset("rayonnage"); stamp(A, RACK, Matrix(), "near"); A.hull((-1.55, -2.6, 0), (-.85, 2.6, 3.7)); A.hull((.85, -2.6, 0), (1.55, 2.6, 3.7))
for i, m in enumerate((tolegrise, toleverte, pbr("Tole depot bleue", GREY and grey("box_profile_metal_sheet", 0, 165), tex("box_profile_metal_sheet", "n"), .6, (.12, .24, .40), .2), pbr("Tole depot jaune", grey("box_profile_metal_sheet", 0, 165), tex("box_profile_metal_sheet", "n"), .6, (.80, .52, .12), .2))): A = ASSETS.get("echantillon2") or Asset("echantillon2"); A.poly([(i, 0, 0), (i + .5, 0, 0), (i, .5, 0)], m, 1, "near", False)
write("lieux", 1024); json.dump({**json.load(open(OUT + "/portes.json")), **DOORS}, open(OUT + "/portes.json", "w"))
