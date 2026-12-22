"""Pictures of the menus. python rendus.py <models folder (sortie)> <out.webp> <depot|m4|akm|ksr|pistolet> [width] [samples]"""
import bpy, json, math, os, random, sys
import numpy as np
from mathutils import Matrix, Vector, Quaternion
S, OUT, WHAT = sys.argv[1:4]; WID = int(sys.argv[4]) if len(sys.argv) > 4 else 1600; SPP = int(sys.argv[5]) if len(sys.argv) > 5 else 64
HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
F = {n: (json.load(open(f"{S}/{n}.json")), open(f"{S}/{n}.bin", "rb").read()) for n in ("batiments", "objets")}; MATS, DONE = {}, {}
for j, _ in F.values(): MATS.update(j["mats"])
FIX = {"Peinture blanche": (.6, .6, .57), "Arme KSR": (.36, .40, .33), "Peinture verte": (.17, .20, .12)}
def material(n):
    if n in DONE: return DONE[n]
    d = MATS[n]; m = DONE[n] = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]
    def img(p, data=False):
        x = t.nodes.new("ShaderNodeTexImage"); x.image = bpy.data.images.load(p, check_existing=True)
        if data: x.image.colorspace_settings.name = "Non-Color"
        return x
    tint = FIX.get(n) or d.get("teinte")
    if d.get("couleur") and n != "Peinture blanche":
        x = img(d["couleur"]); o = x.outputs[0]
        if tint: k = t.nodes.new("ShaderNodeMix"); k.data_type, k.blend_type = "RGBA", "MULTIPLY"; k.inputs[0].default_value = 1; k.inputs[7].default_value = (*tint, 1); t.links.new(o, k.inputs[6]); o = k.outputs[2]
        t.links.new(o, b.inputs["Base Color"])
        if d.get("transparence"): t.links.new(img(d["transparence"]).outputs[1], b.inputs["Alpha"])
    elif tint: b.inputs["Base Color"].default_value = (*tint, 1)
    if d.get("relief"): k = t.nodes.new("ShaderNodeNormalMap"); t.links.new(img(d["relief"], True).outputs[0], k.inputs[1]); t.links.new(k.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = d.get("rugosite", .8), d.get("metal", 0)
    if d.get("rugosite_metal"): k = t.nodes.new("ShaderNodeSeparateColor"); t.links.new(img(d["rugosite_metal"], True).outputs[0], k.inputs[0]); t.links.new(k.outputs[1], b.inputs["Roughness"]); t.links.new(k.outputs[2], b.inputs["Metallic"])
    return m
def place(n, M=Matrix(), layers=("near", "meuble"), but=""):
    j, B = next(f for f in F.values() if n in f[0]["assets"]); out = []
    for l in layers:
        for p in j["assets"][n]["parts"].get(l, []):
            if p["m"] == but: continue
            q = np.frombuffer(B, np.uint16, p["n"] * 4, p["p"]).reshape(-1, 4)[:, :3] / 65535 * np.array(p["sz"]) + np.array(p["mn"]); r = np.frombuffer(B, np.int8, p["n"] * 4, p["r"]).reshape(-1, 4)[:, :3] / 127.
            u = np.frombuffer(B, np.float32, p["n"] * 2, p["u"]).reshape(-1, 2); x = np.frombuffer(B, np.uint32 if p["w"] else np.uint16, p["i"], p["x"]).reshape(-1, 3).astype(int); x = x[(x[:, 0] != x[:, 1]) & (x[:, 1] != x[:, 2]) & (x[:, 0] != x[:, 2])]; x = x[np.unique(np.sort(x, 1), axis=0, return_index=True)[1]]
            me = bpy.data.meshes.new(n); me.from_pydata(q.tolist(), [], x.tolist()); uv = me.uv_layers.new(); w = u[x.ravel()].copy(); w[:, 1] = 1 - w[:, 1]; uv.data.foreach_set("uv", w.astype(np.float32).ravel())
            me.shade_smooth(); r = r / np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-6); me.normals_split_custom_set_from_vertices([Vector(v) for v in r.tolist()]); me.materials.append(material(p["m"])); o = bpy.data.objects.new(n, me); o.matrix_world = M; col.objects.link(o); out.append(o)
    return out
T = Matrix.Translation
def at(x, y, z=0, a=0, s=1): return T((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, "Z") @ Matrix.Scale(s, 4)
def plane(m, M, w, h, k):
    me = bpy.data.meshes.new("plan"); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (w / k, 0), (w / k, h / k), (0, h / k))): uv.data[i].uv = c
    me.materials.append(material(m)); o = bpy.data.objects.new("plan", me); o.matrix_world = M; col.objects.link(o); return o
def lamp(pos, to, size, power, color=(1, 1, 1), sy=None):
    l = bpy.data.lights.new("l", "AREA"); l.energy, l.color, l.size = power, color, size
    if sy: l.shape = "RECTANGLE"; l.size_y = sy
    o = bpy.data.objects.new("l", l); o.location = pos; o.rotation_euler = (Vector(to) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); col.objects.link(o)
def camera(pos, to, lens, f=None, focus=None, shift=(0, 0)):
    c = bpy.data.cameras.new("c"); c.lens = lens; c.shift_x, c.shift_y = shift; o = bpy.data.objects.new("c", c); o.location = pos; o.rotation_euler = (Vector(to) - Vector(pos)).to_track_quat("-Z", "Y").to_euler(); col.objects.link(o); sc.camera = o
    if f: c.dof.use_dof = True; c.dof.focus_distance = (Vector(focus or to) - Vector(pos)).length; c.dof.aperture_fstop = f
GUN = dict(m4=["m4", "m4_chargeur"], akm=["akm", "akm_chargeur"], ksr=["ksr"], pistolet=["pistolet", "pistolet_culasse"])
def gun(k, M):
    for n in GUN[k]: place(n, M)
    if k == "m4": place("viseur", M @ T((0, -.02, .0525)) @ Matrix.Scale(.86, 4))
R = random.Random(4)
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; BG = sc.world.node_tree.nodes["Background"]
if WHAT == "depot":
    BG.inputs[0].default_value = (.10, .13, .17, 1); BG.inputs[1].default_value = .35
    plane("Dalle", Matrix(), 16, 14, 4); plane("Tole grise", T((0, 4.2, 3)) @ Matrix.Rotation(math.pi / 2, 4, "X"), 16, 6, 2.5); plane("Tole grise", T((-6.4, 0, 3)) @ Matrix.Rotation(math.pi / 2, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "X"), 14, 6, 2.5); plane("Tole grise", T((6.4, 0, 3)) @ Matrix.Rotation(-math.pi / 2, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "X"), 14, 6, 2.5)
    place("shop", at(3.0, 2.3, 0, -4), but="Noir"); place("pickup", at(-3.6, 1.9, 0, 205)); place("roue", at(-3.6, 1.9, 0, 205) @ T((-.865, 1.449, .421))); place("roue", at(-3.6, 1.9, 0, 205) @ T((.865, 1.449, .421))); place("roue", at(-3.6, 1.9, 0, 205) @ T((-.865, -1.288, .421))); place("roue", at(-3.6, 1.9, 0, 205) @ T((.865, -1.288, .421)))
    for n, x, y, z, a in (("caisse_armee", -1.35, 2.7, 0, 8), ("caisse_armee", -1.3, 2.75, .56, -4), ("caisse", .1, 3.3, 0, 4), ("caisse_b", .1, 3.3, .7, 20), ("fut", 5.3, .8, 0, 0), ("fut", 5.6, 1.5, 0, 60), ("caisse_armee", 2.35, -.1, 0, -12), ("munitions_556", 2.2, -.15, .47, 12), ("munitions_762", 2.6, -.1, .47, -20), ("jerrican", 1.5, 1.0, 0, 30), ("sac", -2.0, .5, 0, 20)): place(n, at(x, y, z, a))
    # The soldier, as its author posed it (CC-BY, see CREDITS), rifle in hands.
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=sys.argv[6]); new = [o for o in bpy.data.objects if o not in old]; sc.frame_set(1); bpy.context.view_layer.update(); D = bpy.context.evaluated_depsgraph_get(); lo, hi = Vector((9e9,) * 3), Vector((-9e9,) * 3)
    for o in new:
        if o.name.startswith("Icosphere"): o.hide_render = True
        elif o.type == "MESH":
            for v in o.evaluated_get(D).data.vertices: p = o.matrix_world @ v.co; lo = Vector(map(min, lo, p)); hi = Vector(map(max, hi, p))
    print("soldat", lo, hi); k = 1.86 / (hi.z - lo.z); M = Matrix.Rotation(math.radians(float(sys.argv[7])), 4, "Z") @ Matrix.Scale(k, 4) @ T((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z))
    for o in new:
        if o.parent is None: o.matrix_world = M @ o.matrix_world
    lamp((-2.2, -3.0, 3.0), (0, 0, 1.3), 1.4, 330, (1, .90, .78)); lamp((2.6, 1.9, 3.0), (0, 0, 1.4), .8, 360, (.72, .85, 1)); lamp((-2.4, 2.0, 2.9), (0, 0, 1.4), .8, 260, (.75, .86, 1)); lamp((0, 1.6, 4.2), (0, 1.8, 0), 5, 190, (.80, .90, 1), .5); lamp((3.4, -2.6, 2.0), (1, 0, 1), 1.6, 40, (.85, .92, 1))
    camera((0, -3.45, 1.50), (0, 0, 1.30), 47, 3.2, (0, -.2, 1.3), (.0, 0)); ASPECT = 9 / 16
elif WHAT == "lancement":
    # The picture of the start: the soldier and two others behind, a helicopter that comes in, the harbour and the cranes at dusk.
    n = sc.world.node_tree; e = n.nodes.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(sys.argv[8]); mp = n.nodes.new("ShaderNodeMapping"); tc = n.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(float(sys.argv[9]) if len(sys.argv) > 9 else 0)); n.links.new(tc.outputs["Generated"], mp.inputs[0]); n.links.new(mp.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], BG.inputs[0]); BG.inputs[1].default_value = .55
    plane("Dalle", Matrix(), 160, 160, 4)
    for q, x, y, z, a in (("hangar", -21, 34, 0, 65), ("grue_haute", 17, 62, 0, 30), ("grue_basse", -40, 80, 0, -50), ("silo", 30, 44, 0, 0), ("conteneur_a", 7.4, 13, 0, 18), ("conteneur_c", 7.5, 13, 2.6, 15), ("conteneur_b", 13.6, 17, 0, -30), ("mirador", -8.6, 17, 0, 170), ("barriere", -4.3, 6.2, 0, 10), ("barriere", 4.6, 7.0, 0, -14), ("fut", 3.9, 5.6, 0, 0), ("fut", 4.6, 5.9, 0, 0), ("caisse_armee", -3.5, 4.7, 0, 24), ("caisse_armee", -3.4, 4.8, .56, 8), ("pickup", -6.5, 10.5, 0, 222)): place(q, at(x, y, z, a))
    for x, y in ((-.865, 1.449), (.865, 1.449), (-.865, -1.288), (.865, -1.288)): place("roue", at(-6.5, 10.5, 0, 222) @ T((x, y, .421)))
    H = T((-3.6, 22, 9.4)) @ Matrix.Rotation(math.radians(152), 4, "Z") @ Matrix.Rotation(math.radians(-9), 4, "X"); place("attaque", H); place("rotor_attaque", H @ T(eval(sys.argv[10]) if len(sys.argv) > 10 else (0, 0, 3.4)) @ Matrix.Rotation(.5, 4, "Z"))
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=sys.argv[6]); new = [o for o in bpy.data.objects if o not in old]; sc.frame_set(1); bpy.context.view_layer.update(); D = bpy.context.evaluated_depsgraph_get(); lo, hi = Vector((9e9,) * 3), Vector((-9e9,) * 3); L = []
    for o in new:
        if o.type == "MESH" and not o.name.startswith("Icosphere"):
            m = bpy.data.meshes.new_from_object(o.evaluated_get(D), depsgraph=D); m.transform(o.matrix_world); L.append(m)
            for v in m.vertices: lo = Vector(map(min, lo, v.co)); hi = Vector(map(max, hi, v.co))
    for o in new: bpy.data.objects.remove(o)
    k = 1.86 / (hi.z - lo.z)
    for x, y, a in ((.55, 0, -6), (-1.0, 1.9, 24), (2.35, 1.9, -26)):
        for m in L: o = bpy.data.objects.new("homme", m); o.matrix_world = T((x, y, 0)) @ Matrix.Rotation(math.radians(float(sys.argv[7]) + a), 4, "Z") @ Matrix.Scale(k, 4) @ T((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)); col.objects.link(o)
    lamp((-3.4, -3.2, 2.6), (0, 0, 1.3), 1.6, 330, (1, .84, .66)); lamp((3.4, 3.2, 3.2), (0, .5, 1.3), .9, 620, (1, .60, .30)); lamp((-3.6, 3.8, 3.2), (0, .5, 1.3), .9, 420, (.62, .78, 1)); lamp((2.6, -3.0, 1.2), (0, 0, 1), 1.6, 40, (.7, .84, 1))
    camera((.05, -2.95, 1.02), (.05, 0, 1.42), 31, 4, (.55, -.2, 1.3), (0, 0)); ASPECT = 9 / 16
else:
    BG.inputs[0].default_value = (.14, .17, .20, 1); BG.inputs[1].default_value = .4; plane("Dalle", T((0, 0, -.42)), 8, 8, 3)
    # A cloth on a crate, with small folds.
    n = 90; me = bpy.data.meshes.new("toile"); V = []; g = np.random.default_rng(2); f = [(g.uniform(2, 9), g.uniform(2, 9), g.uniform(0, 6), g.uniform(.2, 1)) for _ in range(14)]
    for i in range(n + 1):
        for j in range(n + 1): x, y = (i / n - .5) * 2.6, (j / n - .5) * 1.7; V.append((x, y, .0075 * sum(a * math.sin(p * x + q * y + r) for p, q, r, a in f) / 2 - .012))
    me.from_pydata(V, [], [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)]); uv = me.uv_layers.new()
    for l in me.loops: v = V[l.vertex_index]; uv.data[l.index].uv = (v[0] / 2.7 + .5, v[1] / 2.7 + .5)
    me.shade_smooth(); m = bpy.data.materials.new("toile"); m.use_nodes = True; k = m.node_tree; q = k.nodes["Principled BSDF"]; q.inputs["Base Color"].default_value = (.075, .085, .055, 1); q.inputs["Roughness"].default_value = .95; w = k.nodes.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = 260; b = k.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .35; b.inputs["Distance"].default_value = .002; k.links.new(w.outputs[0], b.inputs["Height"]); k.links.new(b.outputs[0], q.inputs["Normal"]); me.materials.append(m); col.objects.link(bpy.data.objects.new("toile", me))
    s = dict(m4=1.08, akm=1.06, ksr=.80, pistolet=2.7)[WHAT]; cx = dict(m4=.10, akm=.03, ksr=.0, pistolet=.06)[WHAT]
    gun(WHAT, T((.02 if WHAT != "pistolet" else .14, .02, .030 * s + .012)) @ Matrix.Rotation(math.radians(100), 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "Y") @ Matrix.Scale(s, 4) @ T((0, -cx, 0)))
    c = dict(m4="556", akm="762", ksr="762", pistolet="9")[WHAT]; place("munitions_" + c, at(.62, .46, 0, -24)); place("plaque", at(.22, .50, .0, 12, .8)); place("caisse_armee", at(1.15, .75, -.42, 20))
    for i in range(15):
        x, y = R.uniform(-.75, .75), R.uniform(-.42, -.20); r = .0055 if c != "9" else .006; place(("balle_" if i % 3 == 0 else "douille_") + c, T((x, y, r)) @ Matrix.Rotation(R.uniform(0, 6.28), 4, "Z") @ Matrix.Rotation(math.pi / 2 * 0, 4, "X") @ Matrix.Scale(1.25, 4))
    lamp((-1.4, 1.5, 1.5), (0, 0, 0), .7, 85, (1, .93, .84)); lamp((1.6, .9, 1.1), (0, 0, 0), .5, 60, (.72, .85, 1)); lamp((.2, -1.4, 1.6), (0, 0, 0), 1.2, 24, (.9, .95, 1)); camera((.02, -1.02, .98), (-.06, .06, .06), 38, 5, (.1, -.05, .03)); ASPECT = 9 / 16
sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.resolution_x, sc.render.resolution_y = WID, round(WID * ASPECT); sc.render.image_settings.file_format = "PNG"; sc.render.filepath = OUT + ".png"; sc.render.threads_mode = "FIXED"; sc.render.threads = 3; bpy.ops.render.render(write_still=True)
from PIL import Image
Image.open(OUT + ".png").convert("RGB").save(OUT, quality=84); os.remove(OUT + ".png")
