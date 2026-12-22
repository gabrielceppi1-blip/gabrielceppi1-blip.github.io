"""Every ready-made model of the streets, gardens, farms and harbours. python rues.py <models> <textures> <out> <sketchfab folder> <part 0-3>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importer import *
TAILLE = {}
def size_of(L): lo, hi = box_of(L); return hi - lo
def M(name, f, long, rot=0, near=6000, far=700, keep=None, col="coque", size=1024, high=False, **k):
    """long: the size wanted in metres, of the biggest side on the ground, or of the height."""
    L = [o for o in ready(f) if not keep or keep(o)]; d = size_of(L); s = long / (d[2] if high else max(d[0], d[1])); A = modele(name, L, s, rot, near, far, None, size, col, **k); TAILLE[name] = [round(float(v), 2) for v in A.size]
    for o in list(bpy.data.objects):
        if o.type == "MESH": bpy.data.objects.remove(o)
    return A
no = lambda *w: lambda o: not any(x in o.name or any(x in m.name for m in o.data.materials if m) for x in w)
only = lambda *w: lambda o: any(o.name.startswith(x) for x in w)
near_x = lambda a, b: lambda o: (lambda q: a <= (q[0][0] + q[1][0]) / 2 <= b)(box_of([o]))
flat = lambda o: not (lambda q: q[1][2] - q[0][2] < .35 and min((q[1] - q[0])[:2]) > 9)(box_of([o]))
TOUT = {
# houses one can walk in, or climb on
"maison_russe": ("19a1121b", 9.2, 0, 3800, 900, None, "mesh"), "maison_bardage": ("be5c2847", 9.2, 0, 8000, 1000, None, "mesh"), "maison_verte": ("fe85536d", 11.6, 90, 10500, 1200, None, "simple"), "chalet": ("2b90d4b8", 12.4, 0, 16000, 1800, None, "simple"),
"isba": ("e2bfb782", 9.4, 0, 11500, 1300, None, "simple"), "manoir": ("cf93dfd6", 17.4, 90, 5100, 1300, None, "mesh"), "villa": ("ec516ba3", 13.4, 90, 30000, 3200, no("LR_Water", "Solar", "Site_F"), "mesh"), "ferme_blanche": ("ee792a21", 12.6, 180, 2300, 700, None, "simple"),
"baraque_bois": ("046e0e8b", 9.0, 0, 3300, 700, no("Ground"), "simple"), "longere": ("e70c4aeb", 14.4, 0, 5300, 900, no("ground"), "simple"), "mairie": ("8310706a", 18.6, 270, 26000, 2600, None, "simple"),
"immeuble_angle": ("cde0ef76", 11.4, 0, 4500, 1300, None, "simple"), "immeuble_pierre": ("d390f8d7", 26.8, 0, 2400, 1000, None, "simple"), "maison_bourg": ("9a6bbcb6", 12.4, 0, 3400, 900, None, "simple"), "maison_ruine": ("2f220af6", 12.0, 0, 6400, 1200, no("trees", "ground_tile", "rock", "fences"), "mesh"),
"maison_brulee": ("32928796", 10.4, 180, 5700, 1000, no("Material__251"), "mesh"), "grange_verte": ("e5356036", 14.0, 270, 430, 430, None, "simple"), "auvent": ("60156c85", 6.8, 0, 820, 300, None, "mesh"), "cabane_tole": ("36380c60", 7.9, 0, 920, 400, None, "mesh"),
"immeuble_ocre": ("73344cf4", 23.4, 90, 1300, 900, no("underside"), "simple"), "maison_rondins": ("065cb734", 12.2, 90, 9500, 1500, no("Terrain"), "mesh"), "vieille_ferme": ("a4ba41df", 13.6, 0, 2400, 800, None, "simple"), "bricole": ("a0d39315", 15.5, 0, 7900, 1500, flat, "mesh"),
"eglise_ruine": ("c95d5741", 27.0, 90, 10200, 2600, no("Plane"), "mesh", 2048), "chapelle": ("bb4098bd", 16.5, 0, 26000, 3000, None, "simple", 2048), "chapelle_lierre": ("88daeaea", 13.0, 180, 34000, 4000, None, "simple", 2048), "grange_atelier": ("5e59322d", 13.6, 0, 10500, 1800, no("blinn1"), "mesh"),
"phare": ("dab98033", 25.0, 0, 12900, 2200, None, "mesh", 1024, True), "eolienne": ("3e0ca3c6", 11.5, 0, 9000, 1600, None, "coque", 1024, True), "serre": ("e00471c8", 11.0, 270, 9000, 1600, None, "mesh"), "bunker": ("e9f9830a", 12.6, 180, 8000, 1300, None, "mesh"),
# cars and boats
"auto_brulee": ("ad16f708", 4.7, 0, 9000, 900, only("Object004")), "auto_retournee": ("ad16f708", 4.7, 0, 9000, 900, only("Object005")), "camionnette": ("07bc4813", 4.4, 90, 4800, 700), "auto_blanche": ("da77a8c7", 4.6, 0, 11000, 900), "ambulance": ("fbeafdb3", 5.2, 90, 2450, 600), "auto_rouge": ("91270dab", 4.2, 0, 12000, 900),
"auto_bleue": ("67c84e4d", 4.8, 0, 16000, 1100), "break_armee": ("d3a85af5", 5.3, 90, 18000, 1200), "fourgon": ("4173eae4", 5.5, 90, 2800, 600), "camion_armee": ("5d19c751", 7.0, 0, 14000, 1400), "auto_calee": ("8683aa17", 4.7, 0, 2000, 500), "tracteur": ("1b258bcc", 4.1, 0, 1900, 600), "tracteur_rouge": ("278fc1e0", 3.7, 90, 13000, 1100), "fourgon_noir": ("5b907697", 6.7, 0, 15000, 1200), "break_bleu": ("ba563a31", 4.2, 0, 14000, 1000),
"barque": ("f4b38ccf", 3.7, 0, 5000, 500), "bateau_peche": ("385b039e", 7.0, 0, 9000, 1200), "chalutier_rouge": ("2f894eb7", 16.0, 90, 14000, 2000, None, "mesh"),
# bins, skips, rubbish
"bac_bleu": ("576e6bca", 1.12, 0, 1900, 160, None, "box", 512, True), "bac_compost": ("fba6b5a8", 1.10, 0, 1150, 150, near_x(-125, -55), "box", 512, True), "bac_plein": ("fba6b5a8", 1.35, 0, 3200, 260, near_x(-46, 63), "box", 512, True), "bac_recyclage": ("fba6b5a8", 1.10, 0, 1150, 150, near_x(55, 125), "box", 512, True),
"bac_vert": ("f61aeec1", 1.08, 90, 980, 140, only("TrashCan_Green"), "box", 512, True), "bac_marine": ("f61aeec1", 1.08, 90, 980, 140, only("TrashCan_Blue"), "box", 512, True), "bac_gris": ("f61aeec1", 1.08, 90, 980, 140, only("TrashCan_Grey"), "box", 512, True), "bac_ouvert": ("27ae2319", 1.65, 0, 3000, 200, only("Mesh_Rubbish_Bin_02"), "box", 512, True), "bac_brun": ("27ae2319", 1.12, 0, 3000, 200, only("Mesh_Rubbish_Bin_01"), "box", 512, True),
"poubelle_metal": ("a4ca1a17", .86, 0, 690, 100, None, "box", 512, True), "poubelle_zinc": ("48fc9288", .8, 0, 750, 100, only("Trashcan_Bottom", "Trashcan_Top"), "box", 512, True), "poubelle_ouverte": ("48fc9288", .66, 0, 700, 100, only("Trashcan_Open"), "box", 512, True),
"benne_verte": ("989ea7f0", 1.75, 0, 5600, 420, only("4Y"), "box"), "benne_noire": ("989ea7f0", 2.2, 0, 5600, 420, only("6Y"), "box"), "benne_pleine": ("337b3a44", 2.2, 90, 540, 200, None, "box"), "benne_usee": ("15e01b41", 1.9, 0, 2470, 300, None, "box"), "bac_roulant": ("3836ff67", 1.35, 0, 2100, 200, near_x(-.6, .6), "box"),
"sacs_noirs": ("9e769751", 1.45, 0, 600, 100, None, "coque", 512), "cartons": ("72a4804f", 2.9, 0, 3300, 300, only("Object_2"), "coque"), "tonneaux": ("1009f5c5", 4.6, 0, 12000, 900), "futs_peints": ("dd939d6e", 1.65, 0, 2800, 300),
# street
"banc_vert": ("2ee2bc87", 2.05, 0, 2900, 200, None, "box"), "table_pique": ("48e8f279", 1.95, 0, 630, 160, None, "coque"), "banc_bois": ("caa4515e", 1.5, 0, 1980, 120, None, "box"), "cabine_tel": ("94fca8c5", 2.35, 0, 1650, 260, None, "box", 1024, True), "telephone": ("3d0294a5", 1.75, 0, 720, 120, None, "box", 512, True), "tricycle": ("25aa85ee", 1.75, 0, 6000, 300), "velo": ("1795f6e9", 1.75, 0, 9000, 400),
"borne_feu": ("d021f42e", .82, 0, 5000, 160, near_x(-200, 0), "box", 512, True), "kiosque": ("882bfc1b", 3.8, 0, 280, 280, None, "box"), "distributeur": ("29cca5a8", 1.6, 0, 870, 120, None, "box", 512, True), "machine_cafe": ("eb605bea", 1.8, 0, 3500, 160, None, "box", 512, True), "chariot_cafe": ("1a97f872", 3.0, 90, 14000, 1000), "tas_sable": ("107f6a1f", 5.2, 0, 2600, 400), "tas_terre": ("c356e667", 5.0, 0, 3400, 400),
"abribus": ("e79f70d2", 3.6, 90, 770, 300, None, "mesh"), "abribus_bleu": ("367bdb5c", 5.6, 90, 8000, 900, None, "mesh"), "reverbere": ("6881aa1e", 4.7, 0, 5200, 300, None, "poteau", 512, True), "mat_route": ("2d44b333", 7.2, 90, 600, 200, None, "poteau", 512, True), "balisage": ("e03b1d2d", 3.4, 0, 12000, 700, None, "rien"),
"barriere_rouge": ("0953ef9c", 1.85, 90, 176, 90, only("Object_4")), "barriere_tole": ("0953ef9c", 1.85, 90, 220, 90, only("Object_10")), "barriere_grille": ("0953ef9c", 1.85, 90, 208, 90, only("Object_14")), "barriere_ville": ("0fe3cc82", 2.6, 0, 1500, 160, None, "box"), "herissons": ("3e039dcb", 6.6, 0, 3300, 500, no("hedgehog2"), "mesh"), "sacs_sable": ("8cda4370", 7.6, 0, 5800, 700, None, "mesh"),
# gardens
"portique": ("fee40d7b", 5.4, 0, 2300, 500, None, "mesh"), "toboggan": ("11de2b21", 3.5, 0, 1390, 300, None, "mesh"), "tourniquet": ("f472e10e", 2.3, 0, 1530, 240), "toboggan_tubes": ("ed352ad8", 6.0, 90, 990, 300, None, "mesh"), "cloture_bois": ("8fa9a063", 10.4, 0, 204, 204, None, "box"), "palissade": ("43f8b312", 3.4, 90, 1000, 90, None, "box"), "parasol": ("280a65bc", 3.3, 0, 5000, 500, None, "rien"),
"botte_ronde": ("6b775049", 1.7, 0, 2400, 240, only("Object_4"), "coque", 1024, True), "botte": ("6b775049", 1.3, 90, 780, 100, only("Object_6"), "box"), "pont_pierre": ("a5d380cd", 16., 0, 440, 440, None, "mesh"),
}
PART = int(sys.argv[5]); SEUL = sys.argv[6].split(",") if len(sys.argv) > 6 else None                 # the work is shared: 0 to 3, one pack for each
AJOUR = ("House_1_Alpha", "Details_Trans", "Chain", "coffee-props", "grinding", "hromada", "smallfences", "Material_24", "serre")
R_ = [("encre", .06, .18, .23, .34, 0, 0), ("encre", .565, .18, .735, .34, 0, 0), ("encre", .33, .315, .47, .36, 0, 0)]
EFFACE.update({"bac_compost compost": R_, "bac_plein garbage": R_, "bac_recyclage recycle": R_, "grange_atelier roof": [("uni", .30, .672, .546, .762, 0, 0)], "grange_atelier barn": [("copie", .01, .695, .13, .75, 0, .06)], "auto_brulee Material_98": [("sombre", .745, 0, .83, .2, 0, 0), ("sombre", .76, .42, .87, .56, 0, 0), ("sombre", .44, .5, .56, .7, 0, 0)]})
PIED = {"mat_route": T((0, 1.55, 0)), "reverbere": T((-.24, 0, 0)), "chapelle": T((0, 0, -.5)), "chapelle_lierre": T((0, 0, -.3)), "eglise_ruine": T((0, 0, -.7)), "phare": T((0, 0, -.5))}   # the pole at the origin, scanned ground sunk
FILES = list(dict.fromkeys(v[0] for v in TOUT.values()))
for n, v in TOUT.items():
    if FILES.index(v[0]) % 4 != PART or SEUL and n not in SEUL: continue
    f, long, rot, near, far, keep, col, size, high = list(v) + [None, None, 0, 6000, 700, None, "coque", 1024, False][len(v):]
    try: A = M(n, f, long, rot, near, far, keep, col, size, high, at_=PIED.get(n), ajour=lambda m: any(m.name.startswith(q) for q in AJOUR) or n == "serre")
    except Exception as e: print("ECHEC", n, repr(e)); raise
    if col == "poteau": A.hull((-.12, -.12, -.2), (.12, .12, A.size[2]))
def socle(A, m, cell=.25, deep=2.4):
    """Stone walls under a ready-made house: from the underside of its walls down into the slope."""
    from scipy.ndimage import binary_fill_holes as fill, binary_closing as close, binary_opening as open_, grey_opening
    P = np.concatenate([x[0] for (l, _), v in A.g.items() if l == "near" for x in v]).reshape(-1, 3, 3); P = P[P[:, :, 2].min(1) < .9]; pts = []
    size = np.linalg.norm(P - np.roll(P, 1, 1), axis=2).max(1); n = np.clip(np.ceil(size / .12), 1, 160).astype(int)
    for q in np.unique(n):
        T_ = P[n == q]; a, b = np.meshgrid(np.arange(q + 1) / q, np.arange(q + 1) / q); k = a + b <= 1.0001; a, b = a[k][None, :, None], b[k][None, :, None]
        for c in range(0, len(T_), 400): t = T_[c:c + 400]; r = (t[:, None, 0] * (1 - a - b) + t[:, None, 1] * a + t[:, None, 2] * b).reshape(-1, 3); pts.append(r[r[:, 2] < .9])
    p = np.concatenate(pts); lo = p[:, :2].min(0) - 3 * cell; W, L = (np.ceil((p[:, :2].max(0) - lo) / cell).astype(int) + 3); i = ((p[:, :2] - lo) / cell).astype(int); h = np.full((W, L), 9.); np.minimum.at(h, (i[:, 0], i[:, 1]), p[:, 2])
    g = h < 9; full = fill(close(np.pad(g, 6), iterations=4))[6:-6, 6:-6]; solid = open_(full, iterations=2) & full; base = float(np.median(h[g & solid])) if (g & solid).any() else 0; h = np.where(g, h, base); h = np.round(np.clip(h, 0, .85) / .1) * .1; free = solid.copy(); n = 0
    for x in range(W):
        for y in range(L):
            if not free[x, y]: continue
            z = h[x, y]; b = 1
            while y + b < L and free[x, y + b] and h[x, y + b] == z: b += 1
            a = 1
            while x + a < W and (free[x + a, y:y + b] & (h[x + a, y:y + b] == z)).all(): a += 1
            free[x:x + a, y:y + b] = False; n += 1; u = lo + np.array((x, y)) * cell; v = u + np.array((a, b)) * cell; A.box((u[0], u[1], -deep), (v[0], v[1], z + .06), m, 1.8, "snwe" + ("t" if z < .3 else ""), "near far", col=a * b > 5)
    print("SOCLE", A.name, n, round(base, 2))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan")); from tailles import PRETES
for n in PRETES:
    if n in ASSETS and n not in ("eolienne", "bunker", "grotte"): socle(ASSETS[n], taille if n in ("mairie", "villa", "manoir", "immeuble_angle", "immeuble_pierre", "maison_bourg", "immeuble_ocre", "kiosque", "serre") else pierre)
write(f"rues{PART}", 1024); json.dump(TAILLE, open(f"{OUT}/tailles{PART}.json", "w"))
