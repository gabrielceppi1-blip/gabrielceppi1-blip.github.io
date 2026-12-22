"""Light trees made from the photoscanned ones: real wood, simplified, and leaves as small pictures.
python arbres.py <models> <out> <model> <which object> <height wanted> <cards> [part of the cards' size]"""
import bpy, json, math, os, sys
import numpy as np
from mathutils import Matrix, Vector
MOD, OUT, NAME, WHICH, TALL, CARDS = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
BIG = float(sys.argv[7]) if len(sys.argv) > 7 else 1.
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=f"{MOD}/{NAME}/{NAME}.gltf")
O = sorted([o for o in sc.objects if o.type == "MESH"], key=lambda o: o.name)
o = O[min(WHICH, len(O) - 1)]
for x in O:
    if x != o: bpy.data.objects.remove(x)
me = o.data
n = len(me.vertices)
co = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
M = np.array(o.matrix_world); co = co @ M[:3, :3].T
co -= [*np.median(co[co[:, 2] < co[:, 2].min() + .3], 0)[:2], co[:, 2].min()]
s = TALL / co[:, 2].max(); co *= s
me.vertices.foreach_set("co", co.ravel()); o.matrix_world = Matrix(); me.update()
np_ = len(me.polygons); mi = np.empty(np_, np.int32); me.polygons.foreach_get("material_index", mi)
names = [m.name for m in me.materials]
leaf = [i for i, k in enumerate(names) if any(w in k for w in ("leaves", "twig"))]
ls = np.empty(np_, np.int32); me.polygons.foreach_get("loop_start", ls)
lv = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", lv)
pc = co[lv[ls]]; L = pc[np.isin(mi, leaf)]
rnd = np.random.default_rng(5)
sub = L[rnd.integers(0, len(L), 24000)]
C = sub[rnd.integers(0, len(sub), CARDS)].copy()
for _ in range(9):
    d = ((sub[:, None] - C[None]) ** 2).sum(2).argmin(1)
    for k in range(CARDS):
        if (d == k).any(): C[k] = sub[d == k].mean(0)
gap = np.median([np.sort(((C - c) ** 2).sum(1))[1] ** .5 for c in C])
size = gap * 2.1 * BIG
print(NAME, "triangles", np_, "hauteur", TALL, "largeur", np.ptp(co[:, 0]).round(1), "carte", size.round(2), names)
# Pictures: four tufts, then the whole tree from two sides.
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
sc.render.engine = "CYCLES"; sc.cycles.samples = 16; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 3; sc.cycles.transparent_max_bounces = 32
sc.render.film_transparent = True; sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; cam.data.clip_end = 200
dens = [(((L[::9] - c) ** 2).sum(1) < (size * .33) ** 2).sum() for c in C]
picks = np.argsort(dens)[::-1][[0, 2, 5, 9]]
uvs = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uvs); uvs = uvs.reshape(-1, 2)
lt = np.empty(np_, np.int32); me.polygons.foreach_get('loop_total', lt)
def plain(m):
    """Needles use data of the whole tree that the cut piece does not have: colour picture only."""
    if "twig" not in m.name: return m
    if m.name + "|simple" in bpy.data.materials: return bpy.data.materials[m.name + "|simple"]
    im = next(x.image for x in m.node_tree.nodes if x.type == "TEX_IMAGE" and "diff" in x.image.name)
    n = bpy.data.materials.new(m.name + "|simple"); n.use_nodes = True; k = n.node_tree.nodes.new("ShaderNodeTexImage"); k.image = im
    n.node_tree.links.new(k.outputs[0], n.node_tree.nodes["Principled BSDF"].inputs["Base Color"]); return n
def shot(name, look, at, scale, near, far, rx, ry):
    cam.location = Vector(at) - Vector(look) * 60; cam.rotation_euler = Vector(look).to_track_quat("-Z", "Y").to_euler()
    cam.data.ortho_scale = scale; cam.data.clip_start, cam.data.clip_end = 60 - near, 60 + far
    sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.filepath = f"{OUT}/{NAME}_{name}.png"; bpy.ops.render.render(write_still=True)
from PIL import Image, ImageFilter
def pic(name): return Image.open(f"{OUT}/{NAME}_{name}.png").convert("RGBA")
A = Image.new("RGBA", (2048, 2048))
yy, xx = np.mgrid[-1:1:512j, -1:1:512j]
for i, k in enumerate(picks):
    # Only whole leaves near the middle of the tuft: a natural edge.
    d_ = pc - C[k]; a_ = np.arctan2(d_[:, 1], d_[:, 0]); e_ = d_[:, 2] / size; edge = .36 + .06 * np.sin(a_ * 3 + i) + .05 * np.sin(a_ * 5 + e_ * 11 + i * 2) + .05 * np.cos(e_ * 9 + i)
    f = np.nonzero(np.isin(mi, leaf) & ((d_ ** 2).sum(1) < (size * edge) ** 2) & (lt == 3))[0]
    lo = (ls[f][:, None] + np.arange(3)).ravel()
    m2 = bpy.data.meshes.new("touffe"); m2.from_pydata(co[lv[lo]].tolist(), [], np.arange(len(lo)).reshape(-1, 3).tolist())
    m2.uv_layers.new(name="u").data.foreach_set("uv", uvs[lo].ravel()); [m2.materials.append(plain(me.materials[j])) for j in leaf]
    m2.polygons.foreach_set("material_index", [leaf.index(j) for j in mi[f]])
    tuft = bpy.data.objects.new("touffe", m2); sc.collection.objects.link(tuft); o.hide_render = True
    a = i * 1.3; shot("t", (math.sin(a), math.cos(a), -.15), C[k], size * 1.05, size, size, 1024, 1024); bpy.data.objects.remove(tuft); o.hide_render = False
    im = np.asarray(pic("t")).astype(np.float32)
    A.paste(Image.fromarray(im.astype(np.uint8)), (1024 * (i % 2), 1024 * (i // 2)))
def spread_color(im, out, q=82):
    a = np.asarray(im).astype(np.float32); m = a[..., 3:] / 255; c = a[..., :3] * (m > .5)
    k = (m > .5).astype(np.float32)
    for r in (2, 6, 20, 60):
        b = np.asarray(Image.fromarray((c * k).clip(0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)
        t = np.asarray(Image.fromarray((k[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)[..., None] / 255
        new = (k < .5) & (t > .02); c = np.where(new, b / np.maximum(t, .02), c); k = np.where(new, 1, k)
    Image.fromarray(np.dstack([c.clip(0, 255), a[..., 3]]).astype(np.uint8)).save(out, quality=q, exact=True)
spread_color(A, f"{OUT}/{NAME}_feuilles.webp")
R_ = max(TALL, np.ptp(co[:, 0]), np.ptp(co[:, 1])) * 1.02
F = Image.new("RGBA", (1024, 512))
for i, v in enumerate(((0, 1, 0), (-1, 0, 0))):
    shot("t", v, (0, 0, TALL / 2), R_, 30, 30, 512, 512); F.paste(pic("t"), (512 * i, 0))
spread_color(F, f"{OUT}/{NAME}_loin.webp"); os.remove(f"{OUT}/{NAME}_t.png")
# Wood: thick parts only, simplified.
wood = [i for i, k in enumerate(names) if i not in leaf and "dead" not in k]
if any("trunk" in names[i] for i in wood): wood = [i for i in wood if "trunk" in names[i]]
keep = np.isin(mi, wood); import bmesh
b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table()
bmesh.ops.delete(b, geom=[f for f in b.faces if not keep[f.index]], context="FACES")
bmesh.ops.remove_doubles(b, verts=b.verts, dist=.001)
b.to_mesh(me); b.free()
def tri(): return sum(len(p.vertices) - 2 for p in me.polygons)
for _ in range(2):
    if tri() > 900:
        m = o.modifiers.new("d", "DECIMATE"); m.ratio = 900 / tri()
        new = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = new; me = new
me.calc_loop_triangles(); t = me.loop_triangles
P = [[*map(float, me.vertices[me.loops[l].vertex_index].co)] for x in t for l in x.loops]; Nn = [[*map(float, me.corner_normals[l].vector)] for x in t for l in x.loops]; U = [[*map(float, me.uv_layers[0].data[l].uv)] for x in t for l in x.loops]
bark = None
for i in wood:
    for x in bpy.data.materials[names[i]].node_tree.nodes:
        if x.type == "TEX_IMAGE" and "diff" in x.image.name and (bark is None or "trunk" in x.image.name): bark = bpy.path.abspath(x.image.filepath)
Image.open(bark).convert("RGB").resize((512, 512)).save(f"{OUT}/{NAME}_bois.webp", quality=80)
ctr = np.array([0, 0, C[:, 2].mean()])
json.dump(dict(p=np.round(P, 3).tolist(), n=np.round(Nn, 2).tolist(), u=np.round(U, 3).tolist(), cards=np.c_[C, rnd.uniform(0, 6.28, CARDS), rnd.uniform(-.7, .7, CARDS), rnd.uniform(.8, 1.2, CARDS) * size].round(3).tolist(), centre=ctr.round(2).tolist(), cadre=float(R_), haut=TALL), open(f"{OUT}/{NAME}.json", "w"), separators=(",", ":"))
print(NAME, "bois", len(t), "cartes", CARDS, "ecorce", os.path.basename(bark))
