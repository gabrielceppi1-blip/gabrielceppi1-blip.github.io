"""Light of a shop: neon tubes and the sky through the openings; on the walls a picture, on every point of the furniture a colour. blender-python cuire_mag.py <name> [samples]"""
import bpy, json, sys, os, numpy as np, logging
logging.disable(logging.INFO); O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"; nom, SPP = sys.argv[1], int(sys.argv[2]); J = json.load(open(f"{O}/cuisson/{nom}.json")); D = np.load(f"{O}/cuisson/{nom}.npz"); S = J["S"]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def soupe(n, P):
    k = len(P) // 3; m = bpy.data.meshes.new(n); m.vertices.add(len(P)); m.vertices.foreach_set("co", P.astype(np.float32).ravel()); m.loops.add(len(P)); m.loops.foreach_set("vertex_index", np.arange(len(P), dtype=np.int32)); m.polygons.add(k); m.polygons.foreach_set("loop_start", np.arange(0, len(P), 3, dtype=np.int32)); m.update(calc_edges=True); o = bpy.data.objects.new(n, m); sc.collection.objects.link(o); return o
def blanc(n, c):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = 1; b.inputs["Specular IOR Level"].default_value = 0; return m
Q, L = D["Q"], D["L"]; ix = [0, 1, 2, 0, 2, 3]; o = soupe("in", Q[:, ix].reshape(-1, 3)); o.data.uv_layers.new(name="L").data.foreach_set("uv", L[:, ix].astype(np.float32).ravel()); m = blanc("w", (.62, .59, .52)); im = bpy.data.images.new("lum", S, S, float_buffer=True, alpha=False); t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t; o.data.materials.append(m)
if len(D["O"]): soupe("out", D["O"]).data.materials.append(blanc("k", (.42, .38, .33)))
g = soupe("g", np.array([(-90, -90, -.3), (90, -90, -.3), (90, 90, -.3), (-90, -90, -.3), (90, 90, -.3), (-90, 90, -.3)])); g.data.materials.append(blanc("g", (.20, .19, .16)))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.70, .82, 1, 1); b.inputs[1].default_value = J["ciel"]
for x, y, z, a, b_, e, *c in J["lampes"]:
    l = bpy.data.lights.new("l", "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = a, b_; l.energy = e; l.color = c[0] if c else (1, .95, .84); q = bpy.data.objects.new("l", l); q.location = (x, y, z); sc.collection.objects.link(q)
for x, y, z, a, h, e in J["frigos"]:                          # upright tubes, looking into the shelves (north)
    l = bpy.data.lights.new("f", "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = a, h; l.energy = e; l.color = (.90, .97, 1); q = bpy.data.objects.new("f", l); q.location = (x, y, z); q.rotation_euler = (1.5708, 0, 0); sc.collection.objects.link(q)
from mathutils import Vector
for x, y, z, a, h, e, c, n in J.get("vitres", []):            # a window: light of its own colours, thrown inwards
    l = bpy.data.lights.new("v", "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y = a, h; l.energy = e; l.color = c; q = bpy.data.objects.new("v", l); q.location = (x, y, z); q.rotation_euler = Vector(n).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(q)
for x, y, z, e, c in J.get("points", []): l = bpy.data.lights.new("p", "POINT"); l.energy = e; l.color = c; l.shadow_soft_size = .05; q = bpy.data.objects.new("p", l); q.location = (x, y, z); sc.collection.objects.link(q)
sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 5; sc.cycles.sample_clamp_indirect = 4; sc.render.bake.margin = 3; sc.render.threads_mode = "FIXED"; sc.render.threads = int(os.environ.get("FILS", 3))
def bake(o, target):
    for q in bpy.context.selected_objects: q.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, target=target)
bake(o, "IMAGE_TEXTURES"); a = np.empty(S * S * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(S, S, 4)[..., :3].copy(); f = 9.
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
try: from lisse import lisse; a = lisse(np.ascontiguousarray(a, np.float32).copy(), [tuple(r) for r in J["rects"]], S)
except Exception as e: print("LUM sans lissage error", e)
P, N = D["P"], D["N"]; N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); u = np.cross(N, np.where(np.abs(N[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]])); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); v = np.cross(N, u); e = .0012
fo = soupe("pts", np.stack([P + u * e, P + (-u * .5 + v * .866) * e, P + (-u * .5 - v * .866) * e], 1).reshape(-1, 3)); fo.data.materials.append(blanc("f", (.45, .41, .35))); c = fo.data.color_attributes.new("lum", "FLOAT_COLOR", "CORNER"); fo.data.color_attributes.active_color = c; fo.visible_diffuse = fo.visible_shadow = fo.visible_glossy = fo.visible_transmission = False
sc.cycles.samples = max(16, SPP); bake(fo, "VERTEX_COLORS"); k = np.empty(len(P) * 12, np.float32); c.data.foreach_get("color", k); k = k.reshape(-1, 3, 4)[..., :3].mean(1)
q = np.round(np.concatenate([P * 80, N * 2], 1)).astype(np.int64); _, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.ravel(); k = (np.stack([np.bincount(inv, k[:, i]) for i in range(3)], 1) / np.bincount(inv)[:, None])[inv]
so = J["rects"][0]; med = float(np.median(a[so[1]:so[1] + so[3], so[0]:so[0] + so[2]].mean(-1))); np.save(f"{O}/cuisson/{nom}_brut.npy", np.array([med])); G = float(os.environ.get("GAIN", 0)) or 1.
np.savez(f"{O}/cuisson/{nom}_hdr.npz", a=a.astype(np.float16), k=k.astype(np.float16)); print("LUM", nom, "median", round(med, 3), "murs", a.mean().round(3), "points", len(P), k.mean().round(3), np.percentile(k, [5, 50, 95]).round(3), flush=True)
from PIL import Image
Image.fromarray((np.clip(a * G / f, 0, 1) ** .5 * 255).astype(np.uint8)).save(f"{O}/sortie/lum_{nom}.webp", quality=95); np.save(f"{O}/cuisson/{nom}_e.npy", (np.clip(k * G / f, 0, 1) ** .5 * 255).round().astype(np.uint8))
