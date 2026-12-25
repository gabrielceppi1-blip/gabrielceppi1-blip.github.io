"""python rendu.py out.jpg cols w h piece[@x,y,z,deg][:level] … -- px,py,pz>tx,ty,tz[,fov] … : pictures with Cycles on the processor. Options: spp=, sol=<z or 'non'>, terrain=<piece placed in pose_lieux.json>, eau=<z>, bas (sun lower)"""
import bpy, sys, os, json, math, numpy as np
from mathutils import Vector
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MOD = os.environ.get("SORTIE26", ICI + "/modeles"); IMG = [ICI + "/../../v25/pret/industrie/", ICI + "/../../v22/pret/"]
PAL = [[1, 1, 1], [.80, .47, .05], [.10, .19, .13], [.36, .075, .05], [.13, .23, .36], [.50, .52, .50], [.13, .14, .145], [.19, .205, .115], [.76, .69, .53], [.62, .22, .05], [.36, .47, .50], [.30, .42, .34], [.20, .12, .075], [.035, .036, .04], [.50, .39, .23], [.24, .05, .06]]
a = sys.argv[1:]; k = a.index("--"); out, cols, w, h = a[0], int(a[1]), int(a[2]), int(a[3]); O = dict(q.split("=") for q in a[4:k] if "=" in q); L = [q for q in a[4:k] if "=" not in q and q != "bas"]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; MATS = {}
def matiere(n, d):
    if n in MATS: return MATS[n]
    m = MATS[n] = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .75
    if "verre" in n: b.inputs["Base Color"].default_value = (.25, .38, .42, 1); b.inputs["Alpha"].default_value = .35; return m
    if "lampe" in n: b.inputs["Emission Color"].default_value = (1, .75, .4, 1); b.inputs["Emission Strength"].default_value = 4; return m
    if "noir" in n: b.inputs["Base Color"].default_value = (.03, .03, .03, 1); return m
    i = t.nodes.new("ShaderNodeTexImage"); p = next((q + d["couleur"] for q in IMG if os.path.exists(q + d["couleur"])), None); i.image = bpy.data.images.load(p) if p else None; c = t.nodes.new("ShaderNodeVertexColor"); c.layer_name = "teinte"; x = t.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; t.links.new(i.outputs["Color"], x.inputs[6]); t.links.new(c.outputs["Color"], x.inputs[7]); t.links.new(x.outputs[2], b.inputs["Base Color"]); e = t.nodes.new("ShaderNodeVertexColor"); e.layer_name = "lampes"; y = t.nodes.new("ShaderNodeMix"); y.data_type = "RGBA"; y.blend_type = "MULTIPLY"; y.inputs[0].default_value = 1; t.links.new(x.outputs[2], y.inputs[6]); t.links.new(e.outputs["Color"], y.inputs[7]); t.links.new(y.outputs[2], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 1.
    if n.endswith("wire") or n == "ind_signes": t.links.new(i.outputs["Alpha"], b.inputs["Alpha"])
    return m
def piece(nom, X, Y, Zz, deg, lv):
    j = json.load(open(f"{MOD}/{nom}.json")); B = np.fromfile(f"{MOD}/{nom}.bin", np.uint8); A = j["assets"][nom]; c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); boom = []
    for l in lv:
        for p in A["parts"].get(l, []):
            Q = B[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); I = B[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); U = B[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); C = B[p["c"]:p["c"] + p["n"] * 4].reshape(-1, 4); W = np.stack([X + Q[:, 0] * c - Q[:, 1] * s, Y + Q[:, 0] * s + Q[:, 1] * c, Zz + Q[:, 2]], 1)
            m = bpy.data.meshes.new(p["m"]); m.from_pydata(W.tolist(), [], I.reshape(-1, 3).tolist()); uv = m.uv_layers.new(); V = U[I].copy(); V[:, 1] = 1 - V[:, 1]; uv.data.foreach_set("uv", V.astype(np.float32).ravel()); col = m.color_attributes.new("teinte", "FLOAT_COLOR", "CORNER"); t = np.array([[*q, 1] for q in PAL], np.float32)[np.clip(C[I][:, 3], 0, 15)]; t[:, :3] *= (1 - .55 * C[I][:, 2:3] / 255.); col.data.foreach_set("color", t.ravel()); lk = m.color_attributes.new("lampes", "FLOAT_COLOR", "CORNER"); K_ = np.zeros((len(I), 4), np.float32); K_[:, :3] = .10
            if "k" in p: K_[:, :3] += (B[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4)[I][:, :3] / 255.) ** 2 * 4 / 3.14
            lk.data.foreach_set("color", K_.ravel()); N = B[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; M_ = np.stack([N[:, 0] * c - N[:, 1] * s, N[:, 0] * s + N[:, 1] * c, N[:, 2]], 1); m.normals_split_custom_set(M_[I].tolist()) if len(m.loops) == len(I) else None
            m.materials.append(matiere(p["m"], j["mats"].get(p["m"], {"couleur": ""}))); sc.collection.objects.link(bpy.data.objects.new(p["m"], m))
def plan(z, c, g=400):
    m = bpy.data.meshes.new("sol"); m.from_pydata([(-g, -g, z), (g, -g, z), (g, g, z), (-g, g, z)], [], [(0, 1, 2, 3)]); q = bpy.data.materials.new("sol"); q.use_nodes = True; q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1); q.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .12 if c[2] > c[0] else .95; m.materials.append(q); sc.collection.objects.link(bpy.data.objects.new("sol", m))
for q in L:
    n, _, lv = q.partition(":"); n, _, p = n.partition("@"); p = [float(v) for v in p.split(",")] if p else [0, 0, 0, 0]; piece(n, *p[:3], p[3] if len(p) > 3 else 0, lv.split("+") if lv else ("near", "meuble"))
if O.get("terrain"):
    import controle26 as ct; j, A, *_ = ct.lit(O["terrain"]); G, f = ct.sol_local(O["terrain"], dict(A, sec=1), 60); m = bpy.data.meshes.new("t"); m.from_pydata(G.reshape(-1, 3).tolist(), [], np.arange(len(G) * 3).reshape(-1, 3).tolist()); q = bpy.data.materials.new("t"); q.use_nodes = True; q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.20, .22, .12, 1); q.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1; m.materials.append(q); sc.collection.objects.link(bpy.data.objects.new("t", m))
elif O.get("sol") != "non": plan(float(O.get("sol", 0)) - .02, (.36, .31, .22))
if O.get("eau"): plan(float(O["eau"]), (.05, .16, .20))
sun = bpy.data.lights.new("s", "SUN"); sun.energy = 4.2; sun.angle = .02; sun.color = (1, .93, .82); o = bpy.data.objects.new("s", sun); o.rotation_euler = (math.radians(58 if "bas" in a else 44), 0, math.radians(-36)); sc.collection.objects.link(o); W = bpy.data.worlds.new("w"); sc.world = W; W.use_nodes = True; W.node_tree.nodes["Background"].inputs[0].default_value = (.50, .66, .86, 1); W.node_tree.nodes["Background"].inputs[1].default_value = .85
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(O.get("spp", 20)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 12; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.view_settings.view_transform = "AgX"; sc.view_settings.exposure = .35; cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; F = []
for i, v in enumerate(a[k + 1:]):
    p, t = v.split(">"); p = Vector([float(c) for c in p.split(",")]); t = [float(c) for c in t.split(",")]; cam.angle = math.radians(t[3] if len(t) > 3 else 60); cam.clip_start = .05; co.location = p; co.rotation_euler = (Vector(t[:3]) - p).to_track_quat("-Z", "Y").to_euler(); f = f"{out}.{i}.png"; sc.render.filepath = f; bpy.ops.render.render(write_still=True); F.append(f)
s = Image.new("RGB", (cols * w, -(-len(F) // cols) * h)); [s.paste(Image.open(f).convert("RGB"), (i % cols * w, i // cols * h)) for i, f in enumerate(F)]; s.save(out, quality=86); [os.remove(f) for f in F]
