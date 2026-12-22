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
    for n, x, y, z, a in (("caisse_armee", -1.35, 2.7, 0, 8), ("caisse_armee", -1.3, 2.75, .62, -4), ("caisse", .1, 3.3, 0, 4), ("caisse_b", .1, 3.3, .7, 20), ("fut", 5.3, .8, 0, 0), ("fut", 5.6, 1.5, 0, 60), ("caisse_armee", 2.35, -.1, 0, -12), ("munitions_556", 2.2, -.15, .47, 12), ("munitions_762", 2.6, -.1, .47, -20), ("jerrican", 1.5, 1.0, 0, 30), ("sac", -2.0, .5, 0, 20)): place(n, at(x, y, z, a))
    # The soldier: bones have no parents, each one is put where it must be.
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=HERE + "/../Essai/ressources/modeles/soldat.glb"); new = [o for o in bpy.data.objects if o not in old]; arm = next(o for o in new if o.type == "ARMATURE")
    for o in new:
        if o.name.startswith("Icosphere"): o.hide_render = True
    up = Vector((0, 0, 1)); grip = Vector((.135, .285, 1.17)); fwd = Vector((-.84, .20, -.46)).normalized(); side = fwd.cross(up).normalized(); top = side.cross(fwd).normalized(); side, top = side * math.cos(.35) + top * math.sin(.35), top * math.cos(.35) - side * math.sin(.35)
    W = Matrix((side, fwd, top)).transposed().to_4x4(); W.translation = grip - (W.to_3x3() @ Vector((0, -.083, -.055)))
    def frame(d, r): d = d.normalized(); y = d.cross(r).normalized(); z = y.cross(d); return Matrix((d, z, y)).transposed()
    def hand(k, p, d, palm):
        q = lambda v: (W.to_3x3() @ Vector((v[0], -v[2], v[1]))); r = frame(q(d), q(palm)) @ frame(Vector((k, 0, 0)), Vector((0, 0, -1))).transposed(); c = W @ Vector((0, p[0], p[1])); return r, c - r @ Vector((k * .0925, 0, -.024))
    P = {}
    def seg(n, a0, a1, b0, b1): r = (Vector(a1) - Vector(a0)).rotation_difference(b1 - b0).to_matrix().to_4x4(); P[n] = T(b0) @ r @ T(-Vector(a0))
    for k, n, h in ((1, "R", hand(1, (-.083, -.055), (-.22, .42, -1), (-1, -.05, .2))), (-1, "L", hand(-1, (.205, -.012), (.42, .55, -1), (1, -.1, .4)))):
        s, w = Vector((k * .19, 0, 1.42)), h[1]; v = w - s; L = min(v.length, .515); a, b = .27, .25; c = (a * a - b * b + L * L) / (2 * L); e = math.sqrt(max(0, a * a - c * c)); u = v.normalized(); pole = Vector((k * .8, -.25, -1)); pole = (pole - u * pole.dot(u)).normalized(); el = s + u * c + pole * e
        if v.length > .515: print("bras trop court", n, v.length)
        seg("uarm" + n, (k * .19, 0, 1.42), (k * .46, 0, 1.42), s, el); seg("farm" + n, (k * .46, 0, 1.42), (k * .71, 0, 1.42), el, w); P["hand" + n] = T(w) @ h[0].to_4x4() @ T((-k * .71, 0, -1.42))
    P["head"] = T((0, 0, 1.5)) @ Matrix.Rotation(math.radians(-9), 4, "Z") @ Matrix.Rotation(math.radians(-4), 4, "X") @ T((0, 0, -1.5))
    ROOT = at(0, 0, 0, 180 + 12); inv = arm.matrix_world.inverted()
    for pb in arm.pose.bones: pb.rotation_mode = "QUATERNION"; pb.matrix = inv @ P.get(pb.name, Matrix()) @ arm.matrix_world @ pb.bone.matrix_local
    bpy.context.view_layer.update()
    top_ = [o for o in new if o.parent is None]
    for o in top_: o.matrix_world = ROOT @ o.matrix_world
    gun("m4", ROOT @ W)
    lamp((-2.2, -3.0, 3.2), (0, 0, 1.3), 1.4, 150, (1, .90, .78)); lamp((2.6, 1.9, 3.0), (0, 0, 1.4), .8, 170, (.72, .85, 1)); lamp((-2.4, 2.0, 2.9), (0, 0, 1.4), .8, 120, (.75, .86, 1)); lamp((0, 1.6, 4.2), (0, 1.8, 0), 5, 190, (.80, .90, 1), .5); lamp((3.4, -2.6, 2.0), (1, 0, 1), 1.6, 40, (.85, .92, 1))
    camera((0, -3.45, 1.50), (0, 0, 1.30), 47, 3.2, (0, -.2, 1.3), (.0, 0)); ASPECT = 9 / 16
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
