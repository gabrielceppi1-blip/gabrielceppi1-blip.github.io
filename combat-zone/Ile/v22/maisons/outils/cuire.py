"""Light of an interior: sky through the windows and lamps, on the walls (a picture) and on every point of the furniture. blender python cuire.py <kind> [samples]"""
import bpy, json, sys, numpy as np, logging, os
logging.disable(logging.INFO); D = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/cuisson"; NAME = sys.argv[1]; SPP = min(int(sys.argv[2]) if len(sys.argv) > 2 else 128, int(os.environ.get("SPP_MAX", 12)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; j = json.load(open(f"{D}/lum_{NAME}.json")); S, Q = j["size"], j["quads"]
def mesh(n, v, f):
    m = bpy.data.meshes.new(n); m.from_pydata(v, [], f); o = bpy.data.objects.new(n, m); sc.collection.objects.link(o); return o
def white(n, c):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = 1; b.inputs["Specular IOR Level"].default_value = 0; return m
o = mesh("in", [p for q in Q for p in q], [tuple(range(4 * i, 4 * i + 4)) for i in range(len(Q))])
o.data.uv_layers.new(name="L").data.foreach_set("uv", [c / S for x, y, w, h in j["rect"] for c in (x, y, x + w, y, x + w, y + h, x, y + h)])
m = white("w", (.50, .46, .40)); im = bpy.data.images.new("lum", S, S, float_buffer=True, alpha=False); t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t; o.data.materials.append(m)
F = np.load(f"{D}/meuble_{NAME}.npz"); P = np.load(f"{D}/ombre_{NAME}.npy"); n = len(P) // 3; k = bpy.data.meshes.new("out"); k.vertices.add(len(P)); k.vertices.foreach_set("co", P.ravel()); k.loops.add(len(P)); k.loops.foreach_set("vertex_index", np.arange(len(P), dtype=np.int32)); k.polygons.add(n); k.polygons.foreach_set("loop_start", np.arange(0, len(P), 3, dtype=np.int32)); k.update(calc_edges=True); k.materials.append(white("k", (.36, .32, .27))); ko = bpy.data.objects.new("out", k); sc.collection.objects.link(ko)
g = mesh("sol", [(-90, -90, -.2), (90, -90, -.2), (90, 90, -.2), (-90, 90, -.2)], [(0, 1, 2, 3)]); g.data.materials.append(white("g", (.16, .17, .09)))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.66, .80, 1, 1); b.inputs[1].default_value = 5.2
for x, y, z in j["lamps"]:
    l = bpy.data.lights.new("l", "POINT"); l.energy = 105; l.color = (1, .74, .46); l.shadow_soft_size = .16; q = bpy.data.objects.new("l", l); q.location = (x, y, z - .12); sc.collection.objects.link(q)
sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.max_bounces = 5; sc.cycles.sample_clamp_indirect = 4; sc.render.bake.margin = 3; sc.render.threads_mode = "FIXED"; sc.render.threads = int(os.environ.get("FILS", 3))
def bake(o, target):
    for q in bpy.context.selected_objects: q.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, target=target)
bake(o, "IMAGE_TEXTURES"); a = np.empty(S * S * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(S, S, 4)[..., :3]; f = 9.
from PIL import Image, ImageFilter
PROPRE = False
try: sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils"); from lisse import lisse; a = lisse(np.ascontiguousarray(a, np.float32).copy(), [tuple(int(v) for v in r) for r in j["rect"]], S); PROPRE = True
except Exception as e: print("SANS LISSAGE", e, flush=True)
for x, y, w_, h_ in ([] if PROPRE else j["rect"]):          # each face is smoothed alone: no grain, no light running from one face to the other
    x0, y0, x1, y1 = max(0, x - 1), max(0, y - 1), min(S, x + w_ + 1), min(S, y + h_ + 1); z = a[y0:y1, x0:x1]
    for _ in range(3):
        if min(z.shape[:2]) < 3: break
        q = np.pad(z, ((1, 1), (1, 1), (0, 0)), "edge"); z = (q[1:-1, 1:-1] * 4 + (q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]) * 2 + q[:-2, :-2] + q[:-2, 2:] + q[2:, :-2] + q[2:, 2:]) / 16
    a[y0:y1, x0:x1] = z
Image.fromarray((np.clip(a / f, 0, 1) ** .5 * 255).astype(np.uint8)).save(f"/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/sortie/lum_{NAME}.webp", quality=95); print("LUMIERE", NAME, S, a.mean().round(3), np.percentile(a, [50, 95, 99.7]).round(2), flush=True)
if len(F["P"]):
    # Furniture: enough triangles to touch every point once, a little pushed out along the normals so that a point is never inside what touches it.
    P, N, X = F["P"], F["N"], F["T"]; seen = np.zeros(len(P), bool); keep = []
    for i, (a_, b_, c_) in enumerate(X.tolist()):
        if not (seen[a_] and seen[b_] and seen[c_]): keep.append(i); seen[a_] = seen[b_] = seen[c_] = True
    X = X[keep]; c_ = X.ravel(); nf = len(X); fm = bpy.data.meshes.new("meuble"); fm.vertices.add(len(c_)); fm.vertices.foreach_set("co", (P[c_] + N[c_] * .004).astype(np.float32).ravel()); fm.loops.add(len(c_)); fm.loops.foreach_set("vertex_index", np.arange(len(c_), dtype=np.int32)); fm.polygons.add(nf); fm.polygons.foreach_set("loop_start", np.arange(0, len(c_), 3, dtype=np.int32)); fm.update(calc_edges=True); fm.polygons.foreach_set("use_smooth", np.ones(nf, bool)); fm.normals_split_custom_set_from_vertices([tuple(v) for v in N[c_]])
    fm.materials.append(white("f", (.45, .40, .34))); c = fm.color_attributes.new("lum", "FLOAT_COLOR", "CORNER"); fm.color_attributes.active_color = c; fo = bpy.data.objects.new("meuble", fm); sc.collection.objects.link(fo); fo.visible_diffuse = fo.visible_shadow = fo.visible_glossy = fo.visible_transmission = False
    sc.cycles.samples = max(16, SPP // 2); bake(fo, "VERTEX_COLORS"); v = np.empty(len(c_) * 4, np.float32); c.data.foreach_get("color", v); v = v.reshape(-1, 4)[:, :3]
    # One light for every place shared by several faces.
    q = np.round(np.concatenate([P[c_] * 200, N[c_] * 3], 1)).astype(np.int64); _, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.ravel(); s = np.stack([np.bincount(inv, v[:, i]) for i in range(3)], 1) / np.bincount(inv)[:, None]; v = s[inv]; n_ = np.maximum(np.bincount(c_, minlength=len(P)), 1)[:, None]; k = np.stack([np.bincount(c_, v[:, i], minlength=len(P)) for i in range(3)], 1) / n_
    np.savez(f"{D}/eclat_{NAME}.npz", k=(np.clip(k / f, 0, 1) ** .5 * 255).round().astype(np.uint8), clef=F["clef"]); print("MEUBLES", NAME, len(P), "points", nf, "faces", k.mean().round(3), np.percentile(k, [5, 50, 95]).round(3), flush=True)
