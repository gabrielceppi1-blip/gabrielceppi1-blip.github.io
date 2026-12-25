"""python rendu13.py out.jpg <plan.json> <fiches.json> <houses V2.6> w h px,py,pz>tx,ty,tz[,fov] : a picture of the map near the eye, z above the ground; Cycles on the processor, not the light of the game"""
import bpy, sys, os, json, math, numpy as np
from mathutils import Vector
ILE = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..") + "/"; out, PL, FI, MZ, w, h, vue = sys.argv[1:8]; M = json.load(open(PL)); F = json.load(open(FI)); HH = np.array(M["haut"]).reshape(M["h"], M["w"]); IMG = [ILE + p for p in ("v25/pret/industrie/", "v22/pret/", "v25/pret/", "v25/pret/vehicules/data/", "v22/rue/sortie/")]; TK = json.load(open(ILE + "v22/maisons/outils/teintes.json")); TK = TK if isinstance(TK, list) else next((v for v in TK.values() if isinstance(v, list) and len(v) > 5), [])
PI = [[1, 1, 1], [.80, .47, .05], [.10, .19, .13], [.36, .075, .05], [.13, .23, .36], [.50, .52, .50], [.13, .14, .145], [.19, .205, .115], [.76, .69, .53], [.62, .22, .05], [.36, .47, .50], [.30, .42, .34], [.20, .12, .075], [.035, .036, .04], [.50, .39, .23], [.24, .05, .06]]
AUTO = dict(auto_blanche="auto2_berline_epave", auto_rouge="auto2_citadine_epave", break_bleu="auto2_rechange", camionnette="auto2_fourgon_epave", fourgon="auto2_minibus", auto_brulee="auto2_berline_brule", auto_calee="auto2_berline_cale", auto_retournee="auto2_citadine_retournee", camion="auto2_livraison", ambulance="auto2_ambulance", break_armee="auto2_tout_terrain")
p, t = vue.split(">"); p = [float(c) for c in p.split(",")]; t = [float(c) for c in t.split(",")]; g = lambda x, y: float(HH[min(max(int(round(y - M["y0"])), 0), M["h"] - 1), min(max(int(round(x - M["x0"])), 0), M["w"] - 1)]); P = Vector((p[0], p[1], g(*p[:2]) + p[2])); V = Vector((t[0], t[1], g(*t[:2]) + t[2]))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; MA, PK, ME = {}, {}, {}
def mat(n, d):
    if n in MA: return MA[n]
    m = MA[n] = bpy.data.materials.new(n); m.use_nodes = True; T = m.node_tree; b = T.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .8; i = next((q + str(d.get("couleur")) for q in IMG if d.get("couleur") and os.path.exists(q + d["couleur"])), None); E = b.inputs["Emission Color"]
    if "lampe" in n or "braise" in n: E.default_value = (1, .72, .38, 1); b.inputs["Emission Strength"].default_value = 5; return m
    if "vitre" in n: b.inputs["Base Color"].default_value = (.2, .2, .2, 1); E.default_value = (1, .66, .32, 1); b.inputs["Emission Strength"].default_value = 1.1; return m
    if "verre" in n or "glass" in n: b.inputs["Base Color"].default_value = (.4, .5, .5, 1); b.inputs["Alpha"].default_value = .3; return m
    c = T.nodes.new("ShaderNodeVertexColor"); c.layer_name = "teinte"; x = T.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; T.links.new(c.outputs[0], x.inputs[7])
    if i: q = T.nodes.new("ShaderNodeTexImage"); q.image = bpy.data.images.load(i); T.links.new(q.outputs[0], x.inputs[6]); ("wire" in n or "signes" in n or "feuil" in n or "panneaux" in n) and T.links.new(q.outputs[1], b.inputs["Alpha"])
    else: x.inputs[6].default_value = (*(d.get("teinte") or [.5, .5, .5])[:3], 1)
    T.links.new(x.outputs[2], b.inputs["Base Color"]); e = T.nodes.new("ShaderNodeVertexColor"); e.layer_name = "lampes"; y = T.nodes.new("ShaderNodeMix"); y.data_type = "RGBA"; y.blend_type = "MULTIPLY"; y.inputs[0].default_value = 1; T.links.new(x.outputs[2], y.inputs[6]); T.links.new(e.outputs[0], y.inputs[7]); T.links.new(y.outputs[2], E); b.inputs["Emission Strength"].default_value = 1; return m
def formes(k, niv):
    if (k, niv) in ME: return ME[(k, niv)]
    s = F[k]["src"]; f = MZ + "/" + os.path.basename(s) if s.startswith("v26/maisons") else ILE + s; L = ME[(k, niv)] = []
    if not s.startswith("v") or not os.path.exists(f + ".bin"): return L
    if f not in PK: PK[f] = (json.load(open(f + ".json")), np.fromfile(f + ".bin", np.uint8))
    j, B = PK[f]; A = j["assets"][k]
    for l in (("near", "meuble") if niv == 0 else ("moyen",) if "moyen" in A["parts"] else ("near",)):
        for q in A["parts"].get(l, []):
            Q = B[q["p"]:q["p"] + q["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(q["sz"]) + np.array(q["mn"]); I = B[q["x"]:q["x"] + q["i"] * (4 if q["w"] else 2)].view(np.uint32 if q["w"] else np.uint16).astype(int); U = B[q["u"]:q["u"] + q["n"] * 8].view(np.float32).reshape(-1, 2)[I].copy(); U[:, 1] = 1 - U[:, 1]; m = bpy.data.meshes.new(q["m"]); m.from_pydata(Q.tolist(), [], I.reshape(-1, 3).tolist())
            if len(m.loops) != len(I): continue
            m.uv_layers.new().data.foreach_set("uv", U.ravel()); C = B[q["c"]:q["c"] + q["n"] * 4].reshape(-1, 4)[I].astype(float) if "c" in q else np.zeros((len(I), 4)); pal = np.array(PI if q["m"].startswith("ind_") else [c[:3] for c in TK] or [[1, 1, 1]], float); co = np.ones((len(I), 4), np.float32); co[:, :3] = pal[np.clip(C[:, 3].astype(int), 0, len(pal) - 1)] * (1 - .5 * C[:, 2:3] / 255); m.color_attributes.new("teinte", "FLOAT_COLOR", "CORNER").data.foreach_set("color", co.ravel()); lu = np.full((len(I), 4), .05, np.float32)
            if "k" in q: lu[:, :3] += (B[q["k"]:q["k"] + q["n"] * 4].reshape(-1, 4)[I][:, :3] / 255.) ** 2 * 2.2
            m.color_attributes.new("lampes", "FLOAT_COLOR", "CORNER").data.foreach_set("color", lu.ravel()); m.materials.append(mat(q["m"], j["mats"].get(q["m"], {}))); L.append(m)
    return L
cone_ = bpy.data.meshes.new("sapin"); cone_.from_pydata([(math.cos(a) * r, math.sin(a) * r, z) for z, r in ((1.2, 1.7), (3.4, .9), (3.2, 1.35), (6.2, .5), (6., .95), (9.5, .02)) for a in np.arange(9) * .698], [], [(k * 9 + i, k * 9 + (i + 1) % 9, k * 9 + 9 + (i + 1) % 9, k * 9 + 9 + i) for k in (0, 2, 4) for i in range(9)]); v_ = bpy.data.materials.new("v"); v_.use_nodes = True; v_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.035, .07, .04, 1); cone_.materials.append(v_); vus = 0
for k, L in M["inst"].items():
    for q in L:
        d = math.hypot(q[0] - P.x, q[1] - P.y)
        if d > 95 or d > 45 and max(F.get(k, {}).get("parts", {}).get("near", [{"sz": [0]}])[0]["sz"][:3]) < 3: continue
        for m in [cone_] if k == "sapin" else formes(AUTO.get(k, k), 0 if d < 40 else 1) if AUTO.get(k, k) in F else []: o = bpy.data.objects.new(k, m); o.location = q[:3]; o.rotation_euler = (0, 0, math.radians(q[3])); o.scale = (q[4],) * 3; sc.collection.objects.link(o); vus += 1
X, Y = np.meshgrid(np.arange(M["w"]) + M["x0"], np.arange(M["h"]) + M["y0"]); W = M["w"]; te = bpy.data.meshes.new("t"); te.from_pydata(np.stack([X.ravel(), Y.ravel(), HH.ravel()], 1).tolist(), [], [(i * W + j, i * W + j + 1, i * W + W + j + 1, i * W + W + j) for i in range(M["h"] - 1) for j in range(W - 1)])
def plat(n, c): m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = 1; return m
te.materials.append(plat("herbe", (.13, .14, .07))); sc.collection.objects.link(bpy.data.objects.new("t", te))
for R in M["routes"]:
    v, f = [], []
    for i, a in enumerate(R): b, c = R[max(0, i - 1)], R[min(len(R) - 1, i + 1)]; d = math.dist(b[:2], c[:2]) or 1; n = (-(c[1] - b[1]) / d, (c[0] - b[0]) / d); v += [(a[0] + n[0] * s, a[1] + n[1] * s, max(a[2], g(a[0] + n[0] * s, a[1] + n[1] * s)) + .06) for s in (-3.3, 3.3)]; i and f.append((2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i))
    r = bpy.data.meshes.new("r"); r.from_pydata(v, [], f); r.materials.append(plat("bitume", (.10, .10, .105))); sc.collection.objects.link(bpy.data.objects.new("r", r))
su = bpy.data.lights.new("s", "SUN"); su.energy = 1.6; su.color = (1, .84, .66); su.angle = .1; o = bpy.data.objects.new("s", su); o.rotation_euler = (math.radians(58), 0, math.radians(-40)); sc.collection.objects.link(o); w_ = bpy.data.worlds.new("w"); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes["Background"].inputs[0].default_value = (.42, .44, .45, 1); w_.node_tree.nodes["Background"].inputs[1].default_value = 1.1
ca = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", ca); sc.collection.objects.link(co); sc.camera = co; ca.angle = math.radians(t[3] if len(t) > 3 else 68); co.location = P; co.rotation_euler = (V - P).to_track_quat("-Z", "Y").to_euler(); sc.render.engine = "CYCLES"; sc.cycles.samples = 14; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.cycles.transparent_max_bounces = 10; sc.render.resolution_x, sc.render.resolution_y = int(w), int(h); sc.view_settings.exposure = .3
# the mist of the map: same law as the game (exp of the square), worked out from the depth
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = out + ".png"; bpy.ops.render.render(write_still=True)
from PIL import Image
im = np.asarray(Image.open(out + ".png").convert("RGB")).astype(float) / 255; Hh, Ww = im.shape[:2]; dg = bpy.context.evaluated_depsgraph_get(); st = 8; D = np.full((Hh // st, Ww // st), 400.); fr = ca.view_frame(scene=sc); R_ = co.rotation_euler.to_matrix(); a, b_, c_, d_ = fr
for i in range(D.shape[0]):
    for j in range(D.shape[1]):
        u, v = (j + .5) / D.shape[1], (i + .5) / D.shape[0]; dr = (R_ @ (d_.lerp(a, u).lerp(c_.lerp(b_, u), v))).normalized(); q = sc.ray_cast(dg, P, dr, distance=400.); D[i, j] = (q[1] - P).length if q[0] else 400.
D = np.asarray(Image.fromarray(D.astype(np.float32)).resize((Ww, Hh), Image.BILINEAR)); br = M["K"]["air"]; k_ = 1 - np.exp(-(br["dens"] * D) ** 2); c = np.array(br["brume"]) ** (1 / 2.2); im = im * (1 - k_[..., None]) + c * k_[..., None]; Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).save(out, quality=88); os.remove(out + ".png"); print("objects", vus)
