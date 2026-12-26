"""Light of the interiors: sky and lamps, no sun since buildings are turned. python lumiere.py <folder> <asset> <samples>"""
import bpy, json, math, sys, numpy as np
D, NAME, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
j = json.load(open(f"{D}/lum_{NAME}.json")); S, Q = j["size"], j["quads"]
def mesh(n, v, f):
    m = bpy.data.meshes.new(n); m.from_pydata(v, [], f); o = bpy.data.objects.new(n, m); sc.collection.objects.link(o); return o
def white(n, c):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = 1; return m
o = mesh("in", [p for q in Q for p in q], [tuple(range(4 * i, 4 * i + 4)) for i in range(len(Q))])
o.data.uv_layers.new(name="L").data.foreach_set("uv", [c / S for x, y, w, h in j["rect"] for c in (x, y, x + w, y, x + w, y + h, x, y + h)])
m = white("w", (.48, .44, .38)); im = bpy.data.images.new("lum", S, S, float_buffer=True, alpha=False); t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t; o.data.materials.append(m)
P = np.load(f"{D}/ombre_{NAME}.npy"); k = mesh("out", P.tolist(), [(i, i + 1, i + 2) for i in range(0, len(P), 3)]); k.data.materials.append(white("k", (.35, .32, .28)))
g = mesh("sol", [(-90, -90, -.2), (90, -90, -.2), (90, 90, -.2), (-90, 90, -.2)], [(0, 1, 2, 3)]); g.data.materials.append(white("g", (.16, .17, .09)))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (.62, .78, 1, 1); b.inputs[1].default_value = 4.2
for x, y, z in j["lamps"]:
    l = bpy.data.lights.new("l", "POINT"); l.energy = 95; l.color = (1, .74, .46); l.shadow_soft_size = .07; q = bpy.data.objects.new("l", l); q.location = (x, y, z - .12); sc.collection.objects.link(q)
sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.max_bounces = 4; sc.cycles.sample_clamp_indirect = 4; sc.render.bake.margin = 3
bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"})
a = np.empty(S * S * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(S, S, 4)[..., :3]; f = 9.; c = np.clip(a / f, 0, 1) ** .5
from PIL import Image, ImageFilter
Image.fromarray((c * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)).save(f"{D}/lum_{NAME}.webp", quality=90); print("LUMIERE", NAME, a.mean().round(3), np.percentile(a, [50, 95, 99.7]).round(2))
