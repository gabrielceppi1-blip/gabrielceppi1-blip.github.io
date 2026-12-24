"""First-person weapons, their attachments, chests. python armes.py <models> <textures> <out> <sketchfab folder>
Every asset in metres: the barrel goes to +y, up is +z, the origin is above the trigger, on the line of the barrel."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outils import *
from PIL import ImageFilter
SK, GEN = os.path.abspath(sys.argv[4]), OUT + "/Textures"
def ready(f):
    s = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{SK}/{f}.glb"); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in s and o.type == "MESH" and not o.name.startswith("Icosphere")]
def plain(a, k):
    """White words and logos go: a light spot on a dark part takes the colour around it."""
    im = Image.fromarray(a); soft = np.asarray(im.filter(ImageFilter.MedianFilter(k))).astype(np.float32); f = a.astype(np.float32); l, s = f.max(2), soft.max(2)
    m = Image.fromarray((((l - s > 26) & (s < 120)) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1)); m = np.asarray(m).astype(np.float32)[..., None] / 255
    return (f * (1 - m) + soft * m).astype(np.uint8)
def look(m, name, words=0, gain=1., tint=None, matte=0):
    """The material of the file, kept as it is: colour, relief, and one picture for shade, roughness and metal."""
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); out = {}
    for k in ("Base Color", "Normal", "Roughness"):
        todo = [l.from_node for l in b.inputs[k].links]
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); out[k] = (np.clip(a.reshape(h, w, 4)[::-1, :, :3], 0, 1) * 255).round().astype(np.uint8); break
            todo += [l.from_node for i in n.inputs for l in i.links]
    if "Base Color" not in out: return pbr(name, tuple(b.inputs["Base Color"].default_value[:3]), rough=b.inputs["Roughness"].default_value, metal=b.inputs["Metallic"].default_value)
    a = out["Base Color"]
    if words: a = plain(a, words)
    if gain != 1 or tint: a = np.clip(a.astype(np.float32) * gain * np.array(tint or (1, 1, 1)), 0, 255).astype(np.uint8)
    p = f"{GEN}/{name.replace(' ', '')}"; Image.fromarray(a).save(p + "_col.png"); n = r = None
    if "Normal" in out: n = p + "_nor.png"; Image.fromarray(out["Normal"]).save(n)
    if matte and "Roughness" in out: q = out["Roughness"].astype(np.float32); q[..., 1] = matte + q[..., 1] * (255 - matte) / 255; q[..., 2] *= .55; out["Roughness"] = q.astype(np.uint8)
    if "Roughness" in out: r = p + "_arm_.png"; Image.fromarray(out["Roughness"]).save(r)
    return pbr(name, p + "_col.png", n, .5, None, 1, r)
def islands(o):
    """Separate pieces of a mesh: (faces, low, high) in the file's world."""
    b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=max(o.dimensions) * 1e-5); b.faces.ensure_lookup_table(); seen, out = set(), []
    for f in b.faces:
        if f.index in seen: continue
        st, g = [f], []; seen.add(f.index)
        while st:
            x = st.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_faces:
                    if y.index not in seen: seen.add(y.index); st.append(y)
        v = [q.co for x in g for q in x.verts]; out.append(([x.index for x in g], [min(q[i] for q in v) for i in range(3)], [max(q[i] for q in v) for i in range(3)]))
    return b, out
def part(o, keep):
    """The pieces of o that keep(low, high) accepts, as a new object in place."""
    b, L = islands(o); no = {i for f, lo, hi in L if not keep(lo, hi) for i in f}; bmesh.ops.delete(b, geom=[f for f in b.faces if f.index in no], context="FACES")
    me = bpy.data.meshes.new(o.name + "_"); b.to_mesh(me); b.free(); [me.materials.append(m) for m in o.data.materials]; me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.8); q = bpy.data.objects.new(o.name + "_", me); scene.collection.objects.link(q); return q
def put(name, L, M, mats, near, far=0):
    """Pieces L in one asset: near as good as wanted, far for the people who carry it."""
    A = Asset(name); n = sum(len(o.data.polygons) for o in L)
    for layer, want in (("near", near), ("far", far)):
        if not want: continue
        for o in L:
            q = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = bpy.data.meshes.new_from_object(q); light(q, max(12, int(want * len(q.polygons) / n))); A.mesh(q, M @ o.matrix_world, layer, mats(o) if callable(mats) else mats)
    P = np.concatenate([x[0] for (l, _), v in A.g.items() if l == "near" for x in v]); print("PIECE", name, P.min(0).round(4).tolist(), P.max(0).round(4).tolist()); return A
S = lambda k: Matrix.Scale(k, 4)
_m = {}
def memo(names, **kw):
    def f(o):
        k = o.data.materials[0].name
        if k not in _m: _m[k] = look(o.data.materials[0], names[k] if k in names else "Arme " + k, **kw)
        return _m[k]
    return f
# --- CR-4: rifle, its magazine, the x4 scope ---
O = ready("50d33435"); mt = memo({"ar15_1": "Arme CR4 a", "ar_15_2": "Arme CR4 b", "optic.001": "Arme optique x4", "bullets": "Arme CR4 balles", "material": "Arme CR4 c"}); M = S(.1238)
mag = [o for o in O if o.name.startswith(("magazine", "bullets"))]; opt = [o for o in O if o.name.startswith("acog")]
main = next(o for o in O if o.name.startswith("ar15_ar15")); body = part(main, lambda lo, hi: not (lo[1] > 2.85 and hi[2] > .45))       # the tall front sight would stand in the red dot
two = next(o for o in O if o.name.startswith("ar15_ar 15 2")); butt = lambda lo, hi: hi[1] < -1.0 and lo[2] > -.9; gps = [o for o in O if o.name.startswith("gps")]
put("m4", [body, part(two, lambda lo, hi: not butt(lo, hi))] + [o for o in O if o not in mag + opt + gps + [main, two] and not o.name.startswith("belt")], M, mt, 24000, 1400); put("m4_crosse", [part(two, butt)] + gps, M, mt, 3600, 300); put("m4_chargeur", mag, M, mt, 5000, 160); put("opt_x4", opt, M @ T((0, 0, -.177)), mt, 9000, 300)
# --- VK-7: stood on its magazine in the file ---
O = [o for o in ready("8eea0d04") if ".001" not in o.name.replace("boltCarrier.001", "").replace("bolt_low.001", "bolt_low.001x").replace("gasTube.001_low_", "") and "Planks" not in o.name]
O = [o for o in O if "low.001" not in o.name]; q = next(o for o in O if o.name.startswith("handle")).matrix_world; up = q.to_3x3().normalized().to_4x4().inverted(); mt = memo({"ak74m": "Arme VK7"}, words=0); M = turn(180) @ up @ T(-q.translation)
mag = [o for o in O if o.name.startswith(("mag_low", "mag_elev"))]; bolt = [o for o in O if o.name.startswith(("boltCarrier_low_", "bolt_low_"))]
butt = [o for o in O if o.name.startswith("stock")]; put("akm", [o for o in O if o not in mag + bolt + butt], M, mt, 19000, 1400); put("akm_crosse", butt, M, mt, 3400, 300); put("akm_chargeur", mag, M, mt, 1800, 160); put("akm_culasse", bolt, M, mt, 1200)
# --- VP-45: sub-machine gun ---
O = ready("609166fa"); mt = memo({"KSVR": "Arme VP45"}); M = S(.0215) @ turn(180) @ T((.735, -6.8, -6.0)); num = lambda o: int(o.name.split(".")[1]) if "." in o.name else 0
put("pm", [o for o in O if num(o) not in (20, 16, 6, 7, 8, 19, 9, 10, 28, 29)], M, mt, 16500, 1400); put("pm_crosse", [o for o in O if num(o) in (9, 10, 28, 29)], M, mt, 2900, 300); put("pm_chargeur", [o for o in O if num(o) == 20], M, mt, 900, 120); put("pm_poignee", [o for o in O if num(o) == 16], M, mt, 700); put("pm_mire", [o for o in O if num(o) in (6, 7, 8, 19)], M, mt, 1400)
# --- SG-12: pump shotgun ---
O = ready("7c8a8f89"); mt = memo({"lambert4": "Arme SG12"}); M = T((.0088, 0, 0)) @ Matrix.Rotation(math.radians(32.816), 4, "Y") @ S(.173) @ turn(90) @ T((-.95, -.127, -.36)); pump = [o for o in O if o.name.startswith("onderbarrel")]
put("pompe", [o for o in O if o not in pump], M, mt, 18000, 1600); put("pompe_garde", pump, M, mt, 850, 120)
# --- LR-50: precision rifle, bolt, magazine, long scope ---
O = ready("e520b234"); mt = memo({"lambert1": "Arme LR50"}, gain=1.35); M = S(.036) @ T((0, 5.2, -2.4)); w = lambda k: [o for o in O if o.name.startswith(k)]
opt, bolt, mag = w("LPAim"), w("LPGate"), w("LPmagazine_"); put("ksr", [o for o in O if o not in opt + bolt + mag], M, mt, 13000, 1500); put("ksr_culasse", bolt, M, mt, 300, 60); put("ksr_chargeur", mag, M, mt, 60, 36); put("ksr_lunette", opt, M, mt, 1400, 200)
# --- MG-5: machine gun, bipod folded away ---
O = ready("bf010537"); mt = memo({"M249_Gun": "Arme MG5"}, matte=120, gain=1.25); M = S(.00106) @ turn(180) @ T((0, -100, -75))
legs = lambda lo, hi: lo[2] < -150 or hi[2] < 0 and lo[1] < -300; scope = lambda lo, hi: lo[1] > 40 and hi[2] > 195; box = lambda lo, hi: lo[1] > -3 and hi[1] < 72 and hi[0] - lo[0] > 90
put("mg", [part(O[0], lambda lo, hi: not (legs(lo, hi) or scope(lo, hi) or box(lo, hi)))], M, mt, 13000, 1700); put("mg_chargeur", [part(O[0], box)], M, mt, 400, 120)
# --- P-9: pistol, slide, lamp ---
O = ready("94b88255"); mt = memo({"material": "Arme P9", "material_1": "Arme lampe", "Glass": "Arme lampe verre"}, words=15); gun = next(o for o in O if "M9_M9" in o.name)
slide = lambda lo, hi: lo[2] > 1.2 or lo[2] >= 1.035 and hi[2] > 1.44; mag = lambda lo, hi: lo[0] >= .265 and hi[0] < .895 and hi[2] < 1.27 and (lo[2] < .07 and lo[1] > -.14 and hi[1] < .14 or .27 < lo[0] < .34 and .57 < hi[0] < .65)
M = S(.0966) @ turn(-90) @ T((-.1, 0, -1.2)); put("pistolet", [part(gun, lambda lo, hi: not (slide(lo, hi) or mag(lo, hi)))], M, mt, 11000, 600); put("pistolet_culasse", [part(gun, slide)], M, mt, 4200, 300); put("pistolet_chargeur", [part(gun, mag)], M, mt, 1500, 60)
put("lampe", [o for o in O if o is not gun], S(.0966) @ turn(-90) @ T((.55, 0, -1.057)), mt, 5000, 120)
# --- TK-50: heavy pistol, slide, magazine ---
O = ready("6df0ae09"); mt = memo({"Body": "Arme TK50 a", "Slider_Parts": "Arme TK50 b"}, words=9); M = S(.1035) @ turn(180) @ T((-.575, -1.05, -2.82)); slide = [o for o in O if o.name.startswith("DE_TOP_SLIDER")]; mag = [o for o in O if o.name.startswith("DE_BODY_CLIP_Low.001")]; no = [o for o in O if o.name.startswith("DE_BODY_CLIP") and o not in mag]
put("lourd", [o for o in O if o not in slide + mag + no], M, mt, 12000, 700); put("lourd_culasse", slide, M, mt, 2572, 200); put("lourd_chargeur", mag, M, mt, 552, 60); _m.clear()
# --- RX-6: revolver, its drum turns and swings out ---
O = ready("038416d7"); mt = memo({"gun_diffuse": "Arme RX6", "Cartridge": "Arme RX6 balles"}, words=9); M = S(.00098) @ turn(180) @ T((0, -69, -33)); drum = [o for o in O if o.name.startswith(("Cyl", "Cartridge"))]
put("revolver", [o for o in O if o not in drum], M, mt, 5000, 700); one = next(o for o in drum if o.name.startswith("Cartridge001")); six = []      # the model has five chambers: a new drum, with six
for i in range(6): q = one.copy(); q.data = one.data.copy(); scene.collection.objects.link(q); q.matrix_world = T((0, 0, 46.1)) @ Matrix.Rotation(i * math.pi / 3, 4, "Y") @ T((0, 0, -13.7)) @ S(.86) @ T((0, -45, -33.23)) @ T((0, 0, 0)) @ one.matrix_world; q.matrix_world = T((0, 44.4, 0)) @ q.matrix_world; six.append(q)
A = put("revolver_barillet", six, S(.00098) @ turn(180) @ T((0, -69, -46.1)), mt, 1700, 120); steel, K = pbr("Arme barillet", (.045, .046, .05), rough=.34, metal=.9), 48
ring = lambda y, r, cut: [((r - cut * max(0, math.cos(6 * t + math.pi)) ** 1.5) * math.cos(t + math.pi / 2), y, (r - cut * max(0, math.cos(6 * t + math.pi)) ** 1.5) * math.sin(t + math.pi / 2)) for t in (k * 2 * math.pi / K for k in range(K))]
Y = [(-.0045, .0205, 0), (-.0035, .0217, 0), (.017, .0217, 0), (.022, .0217, .0034), (.051, .0217, .0042), (.0525, .0208, .0036)]; L6 = [ring(*v) for v in Y]
for layer in ("near", "far"):
    for p, q in zip(L6, L6[1:]):
        for k in range(K): A.poly([q[k], q[(k + 1) % K], p[(k + 1) % K], p[k]], steel, .1, layer, False)
    for k in range(K): A.poly([(0, Y[-1][0], 0), L6[-1][(k + 1) % K], L6[-1][k]], steel, .1, layer, False); A.poly([(0, Y[0][0], 0), L6[0][k], L6[0][(k + 1) % K]], steel, .1, layer, False)
    for i in range(6):      # the mouths of the chambers, dark
        t0 = i * math.pi / 3 + math.pi / 2 * 3; cx, cz = .0137 * math.cos(t0), .0137 * math.sin(t0); A.poly([(cx + .0052 * math.cos(t), .0527, cz + .0052 * math.sin(t)) for t in (-k * math.pi / 6 for k in range(12))], noir, .1, layer, False); _m.clear()
# --- Attachments: each one stands on its rail at the origin, or starts at the muzzle ---
F = ready("e96a0197"); put("compensateur", [o for o in F if o.name.startswith("SB100_low")], Matrix.Diagonal((4.6e-5, 3.0e-5, 4.6e-5, 1)) @ T((0, 1005, 0)), memo({"SB100_Mat": "Arme compensateur"}), 400); O = [o for o in F if o.name.startswith("ATS5")]; put("silencieux", O, Matrix.Diagonal((6.1e-5, 6.1e-5, 6.1e-5, 1)) @ T((0, 1509, 852.5)), memo({"ATS5_Mat": "Arme silencieux a", "ATS5_Mat_2": "Arme silencieux b"}, words=25), 1200, 120)
O = [o for o in ready("cc0295f7") if "07" not in o.name]; put("opt_holo", O, S(.00098) @ turn(180) @ T((1.6, 10, 18.9)), memo({"01_-_Default": "Arme holo"}, words=41), 2600, 160); _m.clear()
O = [o for o in ready("0cf999d9") if "08" not in o.name]; put("opt_point", O, S(.00062) @ T((4, 10, 26.6)), memo({"01_-_Default": "Arme point rouge"}, words=41), 2100, 160); _m.clear()
O = [o for o in ready("1b1900a8") if "krishka" not in o.name]; put("opt_x6", O, S(.062) @ turn(-90) @ T((0, 0, 1.317)), memo({"material": "Arme lunette x6"}), 6000, 240); _m.clear()
O = ready("cccb4296"); put("poignee", O, S(.052) @ T((.03, 0, -1)), memo({"Material": "Arme poignee"}), 1500, 80); _m.clear()
# --- Grenade, medical kit, chests ---
O = [o for o in ready("26eda181") if ".001" not in o.name]; put("grenade", O, S(.0108) @ T((-5.03, .06, 1.1)), memo({"Scene_-_Root": "Arme grenade"}), 3500, 200); _m.clear()
O = ready("d0168db4"); put("trousse", O, S(.17) @ T((0, 0, .566)), memo({"aMedKitm": "Trousse"}), 1700, 150); _m.clear()
O = ready("1f8f587e"); mt = memo({"SciFi_Crate": "Coffre"}); M = S(.95) @ T((0, 5.404, .464)); put("coffre", [o for o in O if o.name.startswith("polySurface1_")], M, mt, 3000, 300); put("coffre_couvercle", [o for o in O if o.name.startswith("polySurface19")], M, mt, 3000, 300)
O = ready("8a1c32f3"); put("coffre_arme", O, S(.0098) @ T((0, .8, 24.8)), memo({"Material.004": "Coffre arme"}), 9000, 500)
_m.clear(); O = ready("688425e1"); put("drone", O, S(.24) @ T((0, 0, -1.4)), memo({"material_0": "Drone"}), 7000, 900); _m.clear()
# --- 12 gauge shell ---
brass, red = pbr("Laiton 12", (.62, .42, .14), rough=.24, metal=1.), pbr("Plastique rouge", (.42, .022, .015), rough=.45); A = Asset("douille_12")
for prof, m in (([(0, 0), (0, 11.2), (1.4, 11.2), (1.6, 10.2), (14, 10.2)], brass), ([(14, 10.1), (56, 10.1), (58, 8.6), (57, 0)], red)):
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        for i in range(12):
            a, b = i * math.pi / 6, (i + 1) * math.pi / 6; q = lambda y, r, t: ((r * math.cos(t)) * .001, (y - 29) * .001, r * math.sin(t) * .001); A.poly([q(y0, r0, b), q(y0, r0, a), q(y1, r1, a), q(y1, r1, b)][::-1], m, .1, "near", False)
write("armes")
# --- Gloves: the left one with its bones, turned as if it held an upright handle: fingers to -z, thumb to +y, palm to +x (axes of the game) ---
O = ready("3b321da3"); o = max(O, key=lambda o: sum((o.matrix_world @ v.co).x for v in o.data.vertices) / len(o.data.vertices)); rig = next(x for x in bpy.data.objects if x.type == "ARMATURE" and any("joint21" in b.name for b in x.data.bones)); K = .0088
look(o.data.materials[0], "Gants"); can = lambda c: np.stack([-(c[..., 0] - 25.42), -c[..., 1], c[..., 2] + 25.62], -1) * K
at = {int(b.name.split("_")[0][5:] or 1): np.array(rig.matrix_world @ b.head_local) for b in rig.data.bones if b.name.startswith("joint") and b.head_local is not None}
BONES = [(3, -1), (2, 0), (1, 1), (5, 0), (18, 3), (19, 4), (6, 0), (7, 6), (8, 7), (10, 0), (11, 9), (12, 10), (14, 0), (15, 12), (16, 13), (21, 0), (22, 15), (23, 16)]; J = {j: i for i, (j, _) in enumerate(BONES)}; J.update({4: 0, 20: 5, 9: 8, 13: 11, 17: 14})
me = o.data; me.calc_loop_triangles(); W = np.zeros((len(me.vertices), 18), np.float32)
for v in me.vertices:
    for g in v.groups:
        n = o.vertex_groups[g.group].name
        if n.startswith("joint"): W[v.index, J.get(int(n.split("_")[0][5:] or 1), 0)] += g.weight
P = can(np.array([o.matrix_world @ v.co for v in me.vertices])).astype(np.float32); N3 = np.array(o.matrix_world.to_3x3().normalized()); li = np.array([l for t in me.loop_triangles for l in t.loops]); vi = np.array([me.loops[l].vertex_index for l in li])
N = np.array([me.corner_normals[l].vector[:] for l in li]) @ N3.T * np.array([-1, -1, 1]); U = np.array([me.uv_layers[0].data[l].uv[:] for l in li]); U[:, 1] = 1 - U[:, 1]
top = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, top, 1); w4 /= np.maximum(w4.sum(1, keepdims=True), 1e-6)
row = np.concatenate([P[vi], N, U, top[vi], w4[vi]], 1).astype(np.float32); _, first, inv = np.unique(np.round(row, 4), axis=0, return_index=True, return_inverse=True); row = row[first]
np.concatenate([row.ravel(), inv.ravel().astype(np.float32)]).astype("<f4").tofile(f"{OUT}/gants.bin"); json.dump(dict(n=len(row), i=len(inv.ravel()), os=[[[round(float(c), 5) for c in can(at[j])], p] for j, p in BONES]), open(f"{OUT}/gants.json", "w")); print("GANTS", len(row), len(inv.ravel()) // 3, open(f"{OUT}/gants.json").read())
