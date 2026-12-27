"""V2.7: rendu.py of V2.6 with the furniture of the game (garni) and the new pictures.
python rendu27.py out.jpg cols w h piece[@x,y,z,deg][:level] … -- px,py,pz>tx,ty,tz[,fov] … : pictures with Cycles on the processor. Options: spp=, sol=<z or 'non'>, terrain=<piece placed in pose_lieux.json>, eau=<z>, bas (sun lower)"""
import faulthandler; faulthandler.enable()
import bpy, sys, os, json, math, numpy as np
from mathutils import Vector
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MOD = os.environ.get("SORTIE27", ICI + "/modeles"); IMG = [ICI + "/../lieux2/images/", ICI + "/../../v25/pret/industrie/", ICI + "/../../v22/pret/", ICI + "/../../plus21/", ICI + "/../../v26/maisons/pret/", ICI + "/images/"];  ACT = json.load(open(ICI + "/../../v25/industrie/actifs.json"))
PAL = [[1, 1, 1], [.80, .47, .05], [.10, .19, .13], [.36, .075, .05], [.13, .23, .36], [.50, .52, .50], [.13, .14, .145], [.19, .205, .115], [.76, .69, .53], [.62, .22, .05], [.36, .47, .50], [.30, .42, .34], [.20, .12, .075], [.035, .036, .04], [.50, .39, .23], [.24, .05, .06], [.74,.43,.37],[.86,.68,.33],[.42,.58,.70],[.50,.63,.44],[.90,.88,.82],[.84,.52,.32],[.58,.50,.66],[.72,.60,.44],[.58,.38,.20],[.26,.16,.09],[.92,.95,.99],[.22,.42,.12],[.62,.09,.05],[.05,.11,.26],[.72,.52,.20],[.16,.46,.48],[.17,.22,.25]]
a = sys.argv[1:]; k = a.index("--"); out, cols, w, h = a[0], int(a[1]), int(a[2]), int(a[3]); O = dict(q.split("=") for q in a[4:k] if "=" in q); L = [q for q in a[4:k] if "=" not in q and q not in ("bas", "fond")]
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
            Q = B[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); I = B[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); I = I.reshape(-1, 3); z_ = Q[I]; I = I[np.linalg.norm(np.cross(z_[:, 1] - z_[:, 0], z_[:, 2] - z_[:, 0]), axis=1) > 1e-7].ravel(); U = B[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); C = B[p["c"]:p["c"] + p["n"] * 4].reshape(-1, 4); W = np.stack([X + Q[:, 0] * c - Q[:, 1] * s, Y + Q[:, 0] * s + Q[:, 1] * c, Zz + Q[:, 2]], 1)
            m = bpy.data.meshes.new(p["m"]); m.from_pydata(W.tolist(), [], I.reshape(-1, 3).tolist()); uv = m.uv_layers.new(); V = U[I].copy(); V[:, 1] = 1 - V[:, 1]; uv.data.foreach_set("uv", V.astype(np.float32).ravel()); col = m.color_attributes.new("teinte", "FLOAT_COLOR", "CORNER"); t = np.array([[*q, 1] for q in PAL], np.float32)[np.clip(C[I][:, 3], 0, 32)]; t[:, :3] = (.2 + .8 * t[:, :3] ** .62 if p["m"].startswith("ind_d_") and "laque" not in p["m"] else t[:, :3]) * (1 - .55 * C[I][:, 2:3] / 255.); col.data.foreach_set("color", t.ravel()); lk = m.color_attributes.new("lampes", "FLOAT_COLOR", "CORNER"); K_ = np.zeros((len(I), 4), np.float32); K_[:, :3] = .10
            if "k" in p: K_[:, :3] += (B[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4)[I][:, :3] / 255.) ** 2 * 4 / 3.14
            lk.data.foreach_set("color", K_.ravel()); N = B[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; M_ = np.stack([N[:, 0] * c - N[:, 1] * s, N[:, 0] * s + N[:, 1] * c, N[:, 2]], 1); m.normals_split_custom_set(M_[I].tolist()) if len(m.loops) == len(I) else None
            m.materials.append(matiere(p["m"], j["mats"].get(p["m"], {"couleur": ""}))); sc.collection.objects.link(bpy.data.objects.new(p["m"], m))
def leger(n, k, I):
    """The light lists of neuf/meubles27.js, as the game draws them from near (LEGER=0 or 1 in the environment)."""
    if "LEGER" not in os.environ: return I
    global _F, _D
    if "_F" not in globals():
        import re, base64; t_ = open(ICI + "/neuf/meubles27.js").read(); _F = json.loads(re.search(r"export const F=(\{.*?\});", t_)[1]); _D = np.frombuffer(base64.b64decode(re.search(r'atob\("([^"]+)"\)', t_)[1]), np.uint16)
    e = _F.get(n); w = int(os.environ["LEGER"]); return I if not e or not e[k][w * 2 + 1] else _D[e[k][w * 2]:e[k][w * 2] + e[k][w * 2 + 1]].astype(int)
def meubles(j, A, B, X, Y, Zz, deg):
    if "garni" not in A: return
    k0 = A["garni"]["k"]; c0, s0 = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    for it in A["garni"]["l"]:
        v, f = ACT[it[0]]; d = json.load(open(ICI + "/../../plus21/" + f)); bb = np.fromfile(ICI + "/../../plus21/" + f[:-5] + ".bin", np.uint8); mm = d.get("mats", d.get("materials", {})); g = math.radians(it[4]); c, s = math.cos(g), math.sin(g)
        for p in v["parts"]["near"]:
            Q = (bb[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"])) * it[5:8]; Q = np.stack([it[1] + Q[:, 0] * c - Q[:, 1] * s, it[2] + Q[:, 0] * s + Q[:, 1] * c, it[3] + Q[:, 2]], 1); W = np.stack([X + Q[:, 0] * c0 - Q[:, 1] * s0, Y + Q[:, 0] * s0 + Q[:, 1] * c0, Zz + Q[:, 2]], 1)
            I = bb[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); I = leger(it[0], v["parts"]["near"].index(p), I); U = bb[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); m = bpy.data.meshes.new(it[0]); m.from_pydata(W.tolist(), [], I.reshape(-1, 3).tolist()); uv = m.uv_layers.new(); V = U[I].copy(); V[:, 1] = 1 - V[:, 1]; uv.data.foreach_set("uv", V.astype(np.float32).ravel())
            n = p["m"]
            if n not in MATS:
                q = MATS[n] = bpy.data.materials.new(n); q.use_nodes = True; h = q.node_tree; bs = h.nodes["Principled BSDF"]; bs.inputs["Roughness"].default_value = .7; F_ = (mm.get(n) or {}).get("couleur"); pth = next((w + F_ for w in IMG if F_ and os.path.exists(w + F_)), None)
                if pth: i = h.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(pth); h.links.new(i.outputs["Color"], bs.inputs["Base Color"]); "euilles" in n and h.links.new(i.outputs["Alpha"], bs.inputs["Alpha"])
                else: print("NO PICTURE", n, mm.get(n)); bs.inputs["Base Color"].default_value = (.4, .3, .2, 1)
            m.materials.append(MATS[n]); sc.collection.objects.link(bpy.data.objects.new(it[0], m))
def plan(z, c, g=400):
    m = bpy.data.meshes.new("sol"); m.from_pydata([(-g, -g, z), (g, -g, z), (g, g, z), (-g, g, z)], [], [(0, 1, 2, 3)]); q = bpy.data.materials.new("sol"); q.use_nodes = True; q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1); q.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .12 if c[2] > c[0] else .95; m.materials.append(q); sc.collection.objects.link(bpy.data.objects.new("sol", m))
for q in L:
    n, _, lv = q.partition(":"); n, _, p = n.partition("@"); p = [float(v) for v in p.split(",")] if p else [0, 0, 0, 0]; piece(n, *p[:3], p[3] if len(p) > 3 else 0, lv.split("+") if lv else ("near", "meuble")); lv or meubles(json.load(open(f"{MOD}/{n}.json")), json.load(open(f"{MOD}/{n}.json"))["assets"][n], np.fromfile(f"{MOD}/{n}.bin", np.uint8), *p[:3], p[3] if len(p) > 3 else 0)
if O.get("terrain"):
    import controle27 as ct; j, A, *_ = ct.lit(O["terrain"]); G, f = ct.sol_local(O["terrain"], dict(A, sec=1), 60); m = bpy.data.meshes.new("t"); m.from_pydata(G.reshape(-1, 3).tolist(), [], np.arange(len(G) * 3).reshape(-1, 3).tolist()); q = bpy.data.materials.new("t"); q.use_nodes = True; q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.20, .22, .12, 1); q.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1; m.materials.append(q); sc.collection.objects.link(bpy.data.objects.new("t", m))
elif O.get("sol") != "non": plan(float(O.get("sol", 0)) - .02, (.13, .20, .06))
if O.get("eau"): plan(float(O["eau"]), (.05, .16, .20))
sun = bpy.data.lights.new("s", "SUN"); sun.energy = 4.2; sun.angle = .02; sun.color = (1, .93, .82); o = bpy.data.objects.new("s", sun); o.rotation_euler = (math.radians(58 if "bas" in a else 44), 0, math.radians(-36)); sc.collection.objects.link(o); W = bpy.data.worlds.new("w"); sc.world = W; W.use_nodes = True; W.node_tree.nodes["Background"].inputs[0].default_value = (.50, .66, .86, 1); W.node_tree.nodes["Background"].inputs[1].default_value = .85
sc.render.film_transparent = "fond" in a; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(O.get("spp", 20)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 12; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.view_settings.view_transform = "AgX"; sc.view_settings.exposure = .35; cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; F = []
for i, v in enumerate(a[k + 1:]):
    p, t = v.split(">"); p = Vector([float(c) for c in p.split(",")]); t = [float(c) for c in t.split(",")]; cam.angle = math.radians(t[3] if len(t) > 3 else 60); cam.clip_start = .05; co.location = p; co.rotation_euler = (Vector(t[:3]) - p).to_track_quat("-Z", "Y").to_euler(); f = f"{out}.{i}.png"; sc.render.filepath = f; bpy.ops.render.render(write_still=True); F.append(f)
s = Image.new("RGB", (cols * w, -(-len(F) // cols) * h)); [s.paste((lambda q: Image.composite(q.convert("RGB"), Image.new("RGB", q.size, (255, 0, 255)), q.getchannel("A").point(lambda v: 255 if v > 250 else 0)) if "fond" in a else q.convert("RGB"))(Image.open(f).convert("RGBA")), (i % cols * w, i // cols * h)) for i, f in enumerate(F)]; s.save(out, **({} if out.endswith("png") else dict(quality=86))); [os.remove(f) for f in F]
