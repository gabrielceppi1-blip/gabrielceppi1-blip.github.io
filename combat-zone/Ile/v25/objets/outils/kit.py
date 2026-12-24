"""The kit of everyday things: python3 kit.py -> sortie/objets_vie.json/.bin + mag_vie_col.webp. Each: near, far, shapes for collisions, foot at 0, front to the south."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mlib import *; import mlib, sortie as SO
from base import Paquet
from PIL import Image
SH = (2048, 2048); NOUS = json.load(open(O + "/images/vie_nous.json")); LISTE = [(q.split(":")[0], int(q.split(":")[2])) for q in open(O + "/outils/vie_liste.txt").read().split()]
MOD = [(n, p) for n, p in LISTE if os.path.exists(f"{O}/images/vie/{n}.npz")]; CASE = {}; MULTI = {}
def feuille():
    """One sheet: ours on top (half size kept whole), the pictures of the free models below, 128 or 256 each."""
    A = np.full((SH[1], SH[0], 3), 128, np.uint8); im = Image.open(O + "/images/vie_nous.png").convert("RGB"); A[0:640, 0:1024] = np.asarray(im)[:640]
    for n, (x, y, w, h) in NOUS.items(): CASE[n] = [x / SH[0], y / SH[1], w / SH[0], h / SH[1]]
    L = []
    for n, p in MOD: k = len(glob.glob(f"{O}/images/vie/{n}_*.npy")); L += [(n, i, 256 if p == 512 and k < 3 else 128 if k > 2 else 192) for i in range(k)]
    L.sort(key=lambda q: -q[2]); libre = [(1024, 0, 1024, 640), (0, 640, 2048, 1408)]; R = []
    for (X, Y, W, H) in libre:
        x = y = row = 0
        while L:
            s = L[0][2]
            if x + s > W: x, y, row = 0, y + row, 0
            if y + s > H: break
            n, i, s = L.pop(0); a = np.load(f"{O}/images/vie/{n}_{i}.npy").copy(); c = a[..., :3].astype(np.float32); m = c.sum(2) > 8; c[~m] = c[m].mean(0) if m.any() else 90; a[..., :3] = c; A[Y + y:Y + y + s, X + x:X + x + s] = np.asarray(Image.fromarray(a[..., :3]).resize((s, s), 3)); MULTI.setdefault(n, {})[i] = [(X + x + 1) / SH[0], (Y + y + 1) / SH[1], (s - 2) / SH[0], (s - 2) / SH[1]]; x += s; row = max(row, s)
    print("feuille", len(MOD), "modeles, reste", len(L)); Image.fromarray(A).save(O + "/images/vie.png"); Image.fromarray(A).save(O + "/sortie/mag_vie_col.webp", quality=90, method=4)
VIE = "mag_vie"
class K(Forme):
    def reg(s, n, mat="mag_fiche"): return CASE[n] if mat == VIE and isinstance(n, str) else Forme.reg(s, n, mat)
    def mod(s, n, e=1., c=(150, 0, 10), part=1.):
        d = np.load(f"{O}/images/vie/{n}.npz"); U = d["U"].copy(); g = d["G"]; U = np.where((U < -.02) | (U > 1.02), U % 1, np.clip(U, 0, 1))
        for i, r in MULTI.get(n, {}).items(): m = np.repeat(g == i, 3); U[m] = np.array(r[:2]) + U[m] * np.array(r[2:])
        s.tri(VIE, d["P"] * e, d["N"], U, np.arange(len(U)), c); P = d["P"] * e; return P.min(0), P.max(0)
P_ = {}; C_ = {}
def objet(nom, usage):
    def f(g):
        F = K(sum(map(ord, nom))); F.couche = "near"; g(F); P_[nom] = (F, usage); return g
    return f
def boites(F, lo, hi): F.bute([float(v) for v in lo], [float(v) for v in hi])
def modele(nom, src, usage, e=1., col=True, c=(150, 0, 10), rot=0):
    if src not in dict(MOD): return
    F = K(1); F.couche = "near"
    with F(0, 0, 0, rot): lo, hi = F.mod(src, e, c)
    if col and max(hi - lo) > .45 and hi[2] > .3: boites(F, lo * [.9, .9, 1], hi * [.9, .9, 1])
    P_[nom] = (F, usage)
def maison_vie():
    J, M, R = "jardin", "maison", "rue"
    for a in (("pot_terre", "planter_pot_clay", J), ("plante_haute", "potted_plant_01", M), ("plante_verte", "potted_plant_02", M), ("plante_feuilles", "potted_plant_04", M), ("bac_a", "planter_box_01", R), ("bac_b", "planter_box_02", R), ("bac_c", "planter_box_03", R), ("gants", "garden_gloves_01", J), ("tuyau_arrosage", "garden_hose_wall_mounted_01", J), ("arroseur", "garden_sprinkler_01", J), ("truelle", "trowel_01", J), ("beche", "rusted_spade_01", J), ("arrosoir", "watering_can_metal_01", J), ("sac_terreau", "compost_bag_02", J), ("balai", "wooden_broom", M), ("hachette", "hatchet", J), ("hache", "wooden_axe_02", J), ("gaz_petit", "small_lpg_tank", J), ("gaz_grand", "propane_tank", J), ("service_the", "tea_set_01", M), ("casserole", "pot_enamel_01", M), ("marmite_laiton", "brass_pot_01", M), ("planche_cuisine", "wooden_cutting_board", M), ("cuillere", "wooden_spoon", M), ("poste", "boombox", M), ("reveil", "alarm_clock_01", M), ("lampe_bras", "desk_lamp_arm_01", M), ("coussins", "throw_pillows_01", M), ("bottes", "rubber_boots", J), ("canard", "rubber_duck_toy", M), ("ballon", "football", J), ("ballon_use", "dirty_football", R), ("bouilloire", "vintage_electric_kettle", M), ("echelle", "wooden_ladder", J), ("banc_peint", "painted_wooden_bench", R), ("table_pique_nique", "wooden_picnic_table", J), ("salon_jardin", "outdoor_table_chair_set_01", J), ("boite_outils", "metal_toolbox", J), ("marteau", "cross_pein_hammer", J), ("pneu", "old_tyre", R), ("caisse_bois", "wooden_crate_01", R), ("pichet", "jug_01", M), ("poubelle_fer", "metal_trash_can", R), ("coffret_elec", "utility_box_02", R), ("lanterne_bois", "wooden_lantern_01", J), ("seau_bois", "wooden_bucket_01", J), ("saladier", "wooden_bowl_01", M), ("caisse_plastique", "plastic_crate_02", R), ("tabouret_pliant", "folding_wooden_stool", J), ("nain", "garden_gnome", J), ("lampe_huile", "vintage_oil_lamp", M), ("scie", "handsaw_wood", J), ("cle_tuyau", "pipe_wrench", J), ("tonneaux", "wooden_barrels_01", R)): modele(*a)
    fleurs = lambda F, x, y, z, n, l, p, cs, h=(.10, .24): touffe(F, x, y, z, n, l, p, cs, h)
    @objet("jardiniere", R)
    def _(F): bac(F, .84, .20, .18, "brun"); fleurs(F, 0, 0, .15, 30, .38, .07, ("rouge", "rouge", "blanc")); [F.tube([(q, .10, -.02), (q, .13, .10), (q, .13, .22)], .008, "noir", 4, (120, 160, 20)) for q in (-.3, .3)]
    @objet("jardiniere_longue", R)
    def _(F): bac(F, 1.25, .22, .20, "vert"); fleurs(F, 0, 0, .17, 46, .58, .08, ("rose", "blanc", "jaune")) if False else fleurs(F, 0, 0, .17, 46, .58, .08, ("jaune", "blanc", "orange"))
    @objet("pot_fleurs", J)
    def _(F): F.tour([(.11, 0), (.15, .20), None, (.17, .20), (.17, .245), None, (.145, .245), (.13, .21)], "terre", 14, (215, 0, 30)); disque(F, .14, .215); fleurs(F, 0, 0, .21, 24, .09, .09, ("rouge", "blanc")); F.bute((-.13, -.13, 0), (.13, .13, .4))
    @objet("pot_lavande", J)
    def _(F): F.tour([(.13, 0), (.17, .24), None, (.19, .24), (.19, .29), None, (.165, .29), (.15, .25)], "creme", 14, (200, 0, 30)); disque(F, .155, .255); lavande(F, .25, 46); F.bute((-.15, -.15, 0), (.15, .15, .5))
    for i in range(3):
        @objet(f"boite_lettres_{i}", R)
        def _(F, i=i):
            r = CASE[f"boite_{i}"]; F.boite((-.15, -.14, 1.02), (.15, .14, 1.40), {0: "rouge", 1: "bleu", 2: "vert"}[i], "xXYz", (110, 60, 25), 1); F.quad(VIE, [(-.15, -.142, 1.02), (.15, -.142, 1.02), (.15, -.142, 1.40), (-.15, -.142, 1.40)], r, (110, 60, 10)); a = [(-.17, 1.395), (-.12, 1.47), (0, 1.50), (.12, 1.47), (.17, 1.395)]
            for (x0, z0), (x1, z1) in zip(a, a[1:]): F.quad("mag_fiche", [(x0, -.17, z0), (x1, -.17, z1), (x1, .16, z1), (x0, .16, z0)], F.coupe(FICHE["anthracite"], .2, .2, 1), (110, 90, 30))
            F.tri("mag_fiche", [(x, -.168, z) for x, z in a], (0, -1, 0), [(FICHE["anthracite"][0] + .02, FICHE["anthracite"][1] + .02)] * 5, [(0, 2, 1), (0, 3, 2), (0, 4, 3)], (110, 90, 30)); F.boite((-.04, -.04, 0), (.04, .04, 1.02), "bois", "xXyY", (180, 0, 50), 1.2); F.bute((-.15, -.14, 0), (.15, .14, 1.45))
    for i, (n, t) in enumerate((("pan_0", "clervallon"), ("pan_1", "riveverte"), ("pan_2", "port_meral"), ("pan_3", "trois_granges"), ("pan_4", "vieux_malrive"))):
        @objet("panneau_" + t, R)
        def _(F, n=n): plaque(F, n, 1.25, .294, 1.95); poteau(F, -.42, 2.2); poteau(F, .42, 2.2)
    for n in ("ecole", "pont", "travaux", "jardin"):
        @objet("panneau_" + n, R)
        def _(F, n=n): plaque(F, "pan_" + n, .62, .60, 1.75); poteau(F, 0, 2.3)
    @objet("fleches", R)
    def _(F):
        poteau(F, 0, 2.75, .038)
        for k, (n, a) in enumerate((("pan_1", 8), ("pan_2", -14), ("pan_4", 170))):
            with F(0, 0, 2.02 + k * .25, a): r = CASE[n]; q = [(-.12, -.05, 0), (.86, -.05, 0), (.97, -.05, .11), (.86, -.05, .22), (-.12, -.05, .22)]; uv = [(r[0] + r[2] * (p[0] + .12) / 1.09, r[1] + r[3] * (1 - p[2] / .22)) for p in q]; F.tri(VIE, q, (0, -1, 0), uv, None, (150, 40, 20)); F.tri("mag_fiche", [(p[0], -.042, p[2]) for p in q[::-1]], (0, 1, 0), [(FICHE["gris"][0] + .02, FICHE["gris"][1] + .02)] * 5, None, (120, 140, 40))
        F.bute((-.05, -.05, 0), (.05, .05, 2.7))
    for t, (c, inc) in dict(velo_rouge=("rouge", 7), velo_vert=("vert", -6)).items():
        @objet(t, R)
        def _(F, c=c, inc=inc):
            with F(0, 0, 0, 0, inc): velo(F, c)
            F.bute((-.8, -.12, 0), (.8, .12, .95))
    @objet("linge", J)
    def _(F):
        for q in (-2.2, 2.2): F.tour([(.045, 0), (.04, 2.15)], "bois", 7, (190, 0, 40), o=(q, 0, 0)); F.boite((q - .03, -.42, 2.05), (q + .03, .42, 2.11), "bois", "xXyYZz", (190, 0, 30), 1.2); F.bute((q - .05, -.05, 0), (q + .05, .05, 2.1))
        for y in (-.36, .36): F.tube([(-2.2, y, 2.12), (-1.1, y, 2.05), (0, y, 2.03), (1.1, y, 2.05), (2.2, y, 2.12)], .005, "blanc", 3, (200, 0, 0))
        zf = lambda x: 2.03 + .09 * (x / 2.2) ** 2; x = -1.95
        for n, w, h, y in (("drap", 1.35, 1.25, -.36), ("raye", .62, .72, -.36), ("serviette", .55, .85, -.36), ("carreaux", .75, .62, -.36)): toile(F, n, x, y, zf, w, h); x += w + .13
        x = -1.7
        for n, w, h, y in (("vert_t", .6, .75, .36), ("serviette", .5, .8, .36), ("drap", 1.4, 1.15, .36), ("raye", .55, .65, .36)): toile(F, n, x, y, zf, w, h); x += w + .16
    @objet("tas_bois", J)
    def _(F):
        r = F.r
        for k in range(6):
            for i in range(12 - k % 2):
                x = -.88 + i * .16 + (k % 2) * .08 + r.uniform(-.012, .012); z = .07 + k * .137; a = r.uniform(.060, .076); y0 = r.uniform(-.24, -.19); n = 6; v, e = CASE["buche"], CASE["ecorce"]; A = [t * 6.2832 / n + r.random() for t in range(n)]; c0 = [(x + math.cos(t) * a, y0, z + math.sin(t) * a) for t in A]; F.tri(VIE, c0, (0, -1, 0), [(v[0] + v[2] * (.5 + .46 * math.cos(t)), v[1] + v[3] * (.5 - .46 * math.sin(t))) for t in A], None, (210, 0, 20))
                if k == 5 or i in (0, 11 - k % 2):
                    for t in range(n): b, d = A[t], A[(t + 1) % n]; F.quad(VIE, [(x + math.cos(d) * a, y0, z + math.sin(d) * a), (x + math.cos(b) * a, y0, z + math.sin(b) * a), (x + math.cos(b) * a, y0 + .46, z + math.sin(b) * a), (x + math.cos(d) * a, y0 + .46, z + math.sin(d) * a)], F.coupe(e, .12, .4, 1.), (225, 0, 40))
        for q in (-1.02, 1.02): F.boite((q - .035, -.2, 0), (q + .035, .2, 1.02), "bois", "xXyYZ", (200, 0, 40), 1.2)
        F.boite((-1.1, -.34, .98), (1.1, .32, 1.0), "anthracite", "xXyYZz", (120, 90, 60), 2); F.bute((-1.05, -.25, 0), (1.05, .25, 1.0))
    @objet("table_cafe", R)
    def _(F): F.tour([(.22, 0), (.21, .025), (.04, .05), (.028, .69)], "noir", 11, (110, 160, 20)); F.tour([(.34, .70), (.35, .715), (.345, .735)], "vert", 18, (80, 60, 15)); disque(F, .345, .735, "vert", (75, 60, 15)); F.bute((-.27, -.27, 0), (.27, .27, .735))
    @objet("chaise_cafe", R)
    def _(F):
        for s in (-1, 1): F.tube([(s * .19, -.18, 0), (s * .19, .17, .45), (s * .185, .24, .84)], .011, "vert", 5, (90, 120, 20)); F.tube([(s * .19, .20, 0), (s * .19, -.19, .45)], .011, "vert", 5, (90, 120, 20))
        for k in range(5): F.boite((-.20, -.19 + k * .078, .445), (.20, -.135 + k * .078, .460), "bois", "xXyYZz", (130, 0, 15), 1)
        for z in (.62, .72, .80): F.boite((-.20, .19 + (z - .62) * .18, z), (.20, .205 + (z - .62) * .18, z + .055), "bois", "xXyYZz", (130, 0, 15), 1)
        F.bute((-.2, -.2, 0), (.2, .22, .6))
    @objet("livres_debout", M)
    def _(F):
        x = -.2
        for k in range(9):
            e, h, p = F.r.uniform(.026, .045), F.r.uniform(.19, .25), F.r.uniform(.13, .16)
            with F(x + e / 2, 0, 0, 0, 0, 9 if k == 8 else 0): F.boite((-e / 2, -p / 2, 0), (e / 2, p / 2, h), ["rouge", "bleu", "vert", "orange"][k % 4], "xXY", (150, 0, 10), 1); F.boite((-e / 2 + .003, -p / 2 + .004, h - .004), (e / 2 - .003, p / 2, h - .003), "blanc", "Z", (230, 0, 20), 1); F.quad(VIE, [(-e / 2, -p / 2 - .001, 0), (e / 2, -p / 2 - .001, 0), (e / 2, -p / 2 - .001, h), (-e / 2, -p / 2 - .001, h)], CASE[f"livre_{k % 4}"], (140, 0, 5))
            x += e + .002
    @objet("livres_couches", M)
    def _(F):
        z = 0
        for k in range(4):
            e = F.r.uniform(.026, .045)
            with F(0, 0, z, F.r.uniform(-16, 16)): F.boite((-.11, -.08, 0), (.11, .08, e), ["bleu", "rouge", "orange", "vert"][k], "xXyYZ", (150, 0, 10), 1); F.quad(VIE, [(-.11, -.081, 0), (.11, -.081, 0), (.11, -.081, e), (-.11, -.081, e)], None, (140, 0, 5), uv=[(CASE[f"livre_{(k + 1) % 4}"][0] + CASE[f"livre_{(k + 1) % 4}"][2] * a, CASE[f"livre_{(k + 1) % 4}"][1] + CASE[f"livre_{(k + 1) % 4}"][3] * b) for a, b in ((0, 1), (0, 0), (1, 0), (1, 1))])
            z += e
    @objet("cubes_enfant", M)
    def _(F):
        for x, y, z, a in ((-.06, 0, 0, 10), (.05, .01, 0, -14), (-.005, .005, .08, 24), (.17, -.09, 0, 40), (-.19, .06, 0, 5)):
            with F(x, y, z, a): r = CASE["jouet"]; [F.quad(VIE, q, [r[0] + r[2] * .5 * (i % 2), r[1] + r[3] * .5 * (i // 2 % 2), r[2] * .5, r[3] * .5], (110, 0, 5)) for i, q in enumerate(([(-.04, -.04, 0), (.04, -.04, 0), (.04, -.04, .08), (-.04, -.04, .08)], [(.04, .04, 0), (-.04, .04, 0), (-.04, .04, .08), (.04, .04, .08)], [(-.04, .04, 0), (-.04, -.04, 0), (-.04, -.04, .08), (-.04, .04, .08)], [(.04, -.04, 0), (.04, .04, 0), (.04, .04, .08), (.04, -.04, .08)], [(-.04, -.04, .08), (.04, -.04, .08), (.04, .04, .08), (-.04, .04, .08)]))]
    @objet("train_bois", M)
    def _(F):
        for k, (c, d) in enumerate((("rouge", "noir"), ("vert", "bois"), ("bleu", "bois"))):
            with F(-.17 + k * .17, 0, 0):
                F.boite((-.07, -.035, .02), (.07, .035, .045), "bois", "xXyYZz", (120, 0, 5), 1); F.boite((-.065, -.032, .045), (.065 if k else .0, .032, .085 if k else .12), c, "xXyYZ", (80, 0, 5), 1)
                if not k: F.tube([(.0, 0, .075), (.07, 0, .075)], .028, "rouge", 9, (80, 0, 5), bouts=True); F.tour([(.010, .10), (.014, .135)], "noir", 7, (80, 0, 5), o=(.05, 0, 0), lid="noir")
                [F.tube([(a, b, .02), (a, b + (.012 if b > 0 else -.012), .02)], .02, "noir", 9, (110, 0, 5), bouts=True) for a in (-.045, .045) for b in (-.035, .035)]
    @objet("cable_enroule", R)
    def _(F):
        for k in range(5): t = np.linspace(0, 6.2832, 15); F.tube([(math.cos(a) * (.20 + .012 * math.sin(k * 2.4)), math.sin(a) * (.20 + .012 * math.cos(k * 1.7)), .016 + k * .021 + .006 * math.sin(a * 2 + k)) for a in t], .011, "noir", 5, (130, 0, 20))
        F.tube([(.2, 0, .02), (.32, .08, .012), (.42, .02, .012), (.55, .10, .012)], .011, "noir", 5, (130, 0, 20))
    @objet("cables_mur", R)
    def _(F):
        for k in range(3): F.tube([(-1.5 + 3 * t, -.03 - k * .03, 2.6 + k * .06 - .10 * math.sin(math.pi * ((t * 2) % 1)) * (1 + .3 * k)) for t in np.linspace(0, 1, 13)], .009, "noir", 4, (150, 0, 20))
        for x in (-1.5, 0, 1.5): F.boite((x - .03, -.11, 2.57), (x + .03, 0, 2.76), "gris", "xXyZz", (130, 140, 40), 1)
        F.boite((-.12, -.13, 2.2), (.12, 0, 2.5), "gris", "xXyZz", (130, 100, 40), 1)
    @objet("bac_roues", R)
    def _(F):
        c = (150, 0, 30); v = [(-.24, -.27, .10), (.24, -.27, .10), (.24, .22, .10), (-.24, .22, .10)]; w = [(-.29, -.34, .92), (.29, -.34, .92), (.29, .27, .96), (-.29, .27, .96)]
        for i in range(4): j = (i + 1) % 4; F.quad("mag_fiche", [v[i], v[j], w[j], w[i]], F.coupe(FICHE["vert"], .6, .8, 1), c)
        F.quad("mag_fiche", [(-.31, -.37, .93), (.31, -.37, .93), (.31, .10, 1.03), (-.31, .10, 1.03)], F.coupe(FICHE["vert"], .6, .5, 1), c); F.quad("mag_fiche", [(-.31, .10, 1.03), (.31, .10, 1.03), (.31, .31, .99), (-.31, .31, .99)], F.coupe(FICHE["vert"], .6, .3, 1), c); F.quad("mag_fiche", [(-.31, -.37, .89), (.31, -.37, .89), (.31, -.37, .93), (-.31, -.37, .93)], F.coupe(FICHE["vert"], .6, .05, 1), c); [F.quad("mag_fiche", q, F.coupe(FICHE["vert"], .5, .1, 1), c) for q in ([(.31, -.37, .89), (.31, .31, .95), (.31, .31, .99), (.31, -.37, .93)], [(-.31, .31, .95), (-.31, -.37, .89), (-.31, -.37, .93), (-.31, .31, .99)], [(.31, .31, .92), (-.31, .31, .92), (-.31, .31, .99), (.31, .31, .99)])]; F.tube([(-.22, .35, 1.0), (.22, .35, 1.0)], .015, "noir", 6, c); [F.tube([(q, .22, .10), (q + (.05 if q > 0 else -.05), .22, .10)], .10, "noir", 12, c, bouts=True) for q in (-.26, .26)]; F.bute((-.3, -.34, 0), (.3, .33, 1.0))
def disque(F, r, z, reg="brun", c=(240, 0, 40)): R = F.reg(reg); F.tri("mag_fiche", [(math.cos(t * .5236) * r, math.sin(t * .5236) * r, z) for t in range(12)], (0, 0, 1), [(R[0] + R[2] * (.5 + .4 * math.cos(t * .5236)), R[1] + R[3] * (.5 + .4 * math.sin(t * .5236))) for t in range(12)], None, c)
def bac(F, L, p, h, c): F.boite((-L / 2, -p / 2, 0), (L / 2, p / 2, h), c, "xXyY", (170, 0, 40), 1); F.boite((-L / 2 - .015, -p / 2 - .015, h - .03), (L / 2 + .015, -p / 2 + .012, h + .005), c, "xXyYZz", (170, 0, 30), 1); F.boite((-L / 2 - .015, p / 2 - .012, h - .03), (L / 2 + .015, p / 2 + .015, h + .005), c, "xXyYZz", (170, 0, 30), 1); F.quad("mag_fiche", [(-L / 2, -p / 2, h - .03), (L / 2, -p / 2, h - .03), (L / 2, p / 2, h - .03), (-L / 2, p / 2, h - .03)], F.coupe(FICHE["brun"], .5, .2, 1), (250, 0, 60))
def touffe(F, x, y, z, n, l, p, cs, h):
    U = F.r.uniform
    for i in range(n):
        with F(x + U(-l, l), y + U(-p, p), z, U(0, 360)):
            t, k = U(.02, .10), U(*h); g = lambda: F.coupe(FICHE["herbe_f"], .1, .1, 1)
            for s in (-1, 1): q = [(0, 0, 0), (s * (t * .5 + .035), .012, k * .5), (s * t, 0, k), (s * t * .3, -.012, k * .55)]; F.quad("mag_fiche", q, g(), (215, 0, 0)); F.quad("mag_fiche", q[::-1], g(), (215, 0, 0))
            c = F.r.choice(cs); e = U(.028, .044)
            for m in range(5): b = m * 1.2566; F.quad("mag_fiche", [(0, 0, k + .02), (math.cos(b - .55) * e * .6, math.sin(b - .55) * e * .6, k + .028), (math.cos(b) * e, math.sin(b) * e, k + .016), (math.cos(b + .55) * e * .6, math.sin(b + .55) * e * .6, k + .028)], F.coupe(FICHE[c], .05, .05, 1), (190, 0, 0))
def lavande(F, z, n):
    U = F.r.uniform; v = PROD["pal"]["lavande"]
    for i in range(n):
        a, r, h = U(0, 6.28), U(.01, .11), U(.20, .34); x, y = math.cos(a) * r, math.sin(a) * r; X, Y = x * 2.1, y * 2.1; F.tube([(x, y, z), ((x + X) / 2, (y + Y) / 2, z + h * .6), (X, Y, z + h)], .003, "herbe_f", 3, (220, 0, 0)); F.tour([(.0, 0), (.011, .015), (.009, .06), (.0, .08)], [v[0], v[1], 0, 0], 5, (190, 0, 0), "mag_produits", o=(X, Y, z + h - .02))
def poteau(F, x, h, r=.03): F.tube([(x, .025, 0), (x, .025, h)], r, "gris", 8, (110, 170, 40)); F.tour([(r, h), (r * .5, h + .02)], "gris", 8, (110, 170, 30), o=(x, .025, 0), lid="gris"); F.bute((x - r, .0, 0), (x + r, .05, h))
def plaque(F, n, w, h, z): F.quad(VIE, [(-w / 2, -.018, z), (w / 2, -.018, z), (w / 2, -.018, z + h), (-w / 2, -.018, z + h)], CASE[n], (130, 40, 15)); F.boite((-w / 2, -.017, z), (w / 2, -.004, z + h), "gris", "xXYZz", (110, 170, 40), 1)
def toile(F, n, x, y, zf, w, h):
    """A cloth pegged on its line, moved by the wind."""
    r = CASE[n]; nx, ny = 7, 5; f = F.r.uniform(0, 6); P = lambda i, j: (x + w * i / nx, y + .05 * (j / ny) * math.sin(i * 1.5 + f) + .10 * (j / ny) ** 2, zf(x + w * i / nx) - h * j / ny - .012 * math.sin(i * 2.4))
    for i in range(nx):
        for j in range(ny): q = [P(i, j + 1), P(i + 1, j + 1), P(i + 1, j), P(i, j)]; uv = [(r[0] + r[2] * a / nx, r[1] + r[3] * b / ny) for a, b in ((i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j))]; F.quad(VIE, q, None, (235, 0, 0), uv); F.quad(VIE, [(a, b + .003, c) for a, b, c in q[::-1]], None, (235, 0, 10), uv[::-1])
    [F.boite((x + a - .006, y - .012, zf(x + a) - .04), (x + a + .006, y + .012, zf(x + a) + .025), "bois", "xXyYZz", (180, 0, 10), 1) for a in (.06, w / 2, w - .06)]
def velo(F, c):
    m = (70, 60, 15); T = lambda *p, r=.014, g=c, n=6, q=m: F.tube(p, r, g, n, q); A, B_, Pd, S_, D = (-.52, 0, .33), (.52, 0, .33), (-.08, 0, .29), (-.20, 0, .78), (.36, 0, .80)
    for o in (A, B_):
        t = np.linspace(0, 6.2832, 21); F.tube([(o[0] + math.cos(a) * .315, 0, o[2] + math.sin(a) * .315) for a in t], .017, "noir", 6, (190, 0, 30)); F.tube([(o[0] + math.cos(a) * .292, 0, o[2] + math.sin(a) * .292) for a in t], .009, "gris", 4, (60, 220, 10)); F.tube([(o[0], -.035, o[2]), (o[0], .035, o[2])], .018, "gris", 7, (70, 220, 10), bouts=True)
        for k in range(12): a = k * .5236; F.tube([(o[0], .012 * (-1) ** k, o[2]), (o[0] + math.cos(a) * .29, 0, o[2] + math.sin(a) * .29)], .0018, "gris", 3, (70, 220, 0))
    T(Pd, S_); T(S_, D); T(Pd, (.38, 0, .70), r=.017); [T(Pd, (A[0], s * .045, A[2]), r=.010) for s in (-1, 1)]; [T(S_, (A[0], s * .045, A[2]), r=.009) for s in (-1, 1)]; T((.34, 0, .90), (.40, 0, .66)); [T((.40, 0, .66), (.42, s * .045, .58), (B_[0], s * .045, B_[2]), r=.011) for s in (-1, 1)]
    T((-.21, 0, .78), (-.235, 0, .90), g="gris", r=.011); F.boite((-.36, -.065, .90), (-.14, .065, .945), "brun", "xXyYZz", (110, 0, 10), 1, ch=.015); T((.33, 0, .90), (.32, 0, .98), g="gris", r=.011); T((.22, -.27, .97), (.33, -.20, 1.0), (.34, 0, .99), (.33, .20, 1.0), (.22, .27, .97), g="gris", r=.010); [T((.22, s * .27, .97), (.13, s * .285, .955), g="brun", r=.015) for s in (-1, 1)]
    F.tube([(Pd[0], .035, Pd[2]), (Pd[0], .045, Pd[2])], .085, "gris", 14, (70, 220, 20), bouts=True); [F.tube([(Pd[0], s * .05, Pd[2]), (Pd[0] + s * .12, s * .06, Pd[2] - s * .11)], .008, "gris", 5, (70, 220, 10)) for s in (-1, 1)]; [F.boite((Pd[0] + s * .12 - .035, s * .06 + (0 if s > 0 else -.08), Pd[2] - s * .11 - .01), (Pd[0] + s * .12 + .035, s * .06 + (.08 if s > 0 else 0), Pd[2] - s * .11 + .01), "noir", "xXyYZz", (150, 0, 10), 1) for s in (-1, 1)]
    for o, (a0, a1) in ((A, (.5, 2.9)), (B_, (.6, 2.6))): F.tube([(o[0] + math.cos(a) * .345, 0, o[2] + math.sin(a) * .345) for a in np.linspace(a0, a1, 9)], .020, c, 4, m)
    F.boite((-.72, -.07, .70), (-.36, .07, .712), "gris", "xXyYZz", (80, 210, 10), 1); F.boite((.44, -.13, .74), (.66, .13, .75), "bois", "xXyYZz", (170, 0, 10), 1); [F.quad("mag_fiche", q, F.coupe(FICHE["paille"], .2, .16, .4), (210, 0, 10)) for q in ([(.44, -.13, .75), (.66, -.13, .75), (.69, -.16, .95), (.42, -.16, .95)], [(.66, .13, .75), (.44, .13, .75), (.42, .16, .95), (.69, .16, .95)], [(.66, -.13, .75), (.66, .13, .75), (.69, .16, .95), (.69, -.16, .95)], [(.44, .13, .75), (.44, -.13, .75), (.42, -.16, .95), (.42, .16, .95)])]
def simplifie(T, but):
    """A cheap far version: corners gathered on a coarser and coarser net."""
    A = T.reshape(-1, 12); d = float(np.ptp(A[:, :3], axis=0).max())
    for k in (60, 40, 28, 20, 14, 10, 7, 5):
        q = np.round(A[:, :3] / (d / k)); _, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.ravel(); n = inv.max() + 1; C = np.stack([np.bincount(inv, A[:, i], n) for i in range(3)], 1) / np.bincount(inv, minlength=n)[:, None]; t = inv.reshape(-1, 3); g = (t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2]); s = np.sort(t, 1); u = np.zeros(len(t), bool); u[np.unique(s, axis=0, return_index=True)[1]] = True; g &= u
        if g.sum() <= but: break
    B = T[g].copy(); B[..., :3] = C[t[g]]; n_ = np.cross(B[:, 1, :3] - B[:, 0, :3], B[:, 2, :3] - B[:, 0, :3]); return B[np.linalg.norm(n_, axis=1) > 1e-9]
if __name__ == "__main__":
    feuille(); maison_vie(); Pq = Paquet(); tab = []
    for n, (F, u) in P_.items():
        for k_, v in F.T.items():                            # nothing above 6,000 triangles near
            T = np.concatenate(v)
            if len(T) > 6000: F.T[k_] = [simplifie(T, 2400)]
        a = dict(parts=dict(near=[], far=[]), lamps=[], plein=1); nt = nf = 0; lo, hi = np.full(3, 1e9), np.full(3, -1e9); tot = sum(sum(len(t) for t in v) for v in F.T.values()); but = max(24, min(160, tot // 9))
        for (l, m), v in F.T.items(): T = np.concatenate(v); lo, hi = np.minimum(lo, T[..., :3].reshape(-1, 3).min(0)), np.maximum(hi, T[..., :3].reshape(-1, 3).max(0)); a["parts"]["near"].append(Pq.part(m, T[..., :8], T[..., 8:12])); nt += len(T); B = simplifie(T, max(8, but * len(T) // tot)); len(B) and a["parts"]["far"].append(Pq.part(m, B[..., :8], B[..., 8:12])); nf += len(B)
        c = np.array(F.col, np.float32); a["col"] = dict(n=len(c), p=Pq.store(c) if len(c) else 0); Pq.assets["vie_" + n] = a; tab.append((n, u, [round(float(x), 2) for x in hi - lo], nt, nf))
    SO.MATS["mag_vie"] = SO.mg("", "mag_vie_col.webp"); Pq.ecrit(O + "/sortie/objets_vie", SO.MATS); json.dump(tab, open(O + "/cuisson/vie.json", "w")); print(len(tab), "objets", f"{len(Pq.blob) / 1e6:.1f} Mo", "pres", min(t[3] for t in tab), max(t[3] for t in tab), "loin", max(t[4] for t in tab)); print(" ".join(f"{t[0]}:{t[3]}/{t[4]}" for t in tab))
