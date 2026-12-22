"""Turns a detailed free tree (Poly Haven, CC0) into a light one: a real trunk, leaf cards, pictures.
usage: python arbres.py <folder of models> <output folder> <name>"""
import json, math, sys
import bpy
import numpy as np
from mathutils import Vector

SOURCE, OUT, NAME = sys.argv[-3:]
TREES = {"island_tree_02": (75, 650, 1.25), "jacaranda_tree": (95, 800, 1.2), "fir_sapling_medium": (95, 300, 1.3), "searsia_lucida": (0, 0, 1), "grass_medium_01": (0, 0, 1)}
count, wood, wide = TREES[NAME]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=f"{SOURCE}/{NAME}/{NAME}.gltf")
meshes = sorted((o for o in bpy.data.objects if o.type == "MESH"), key=lambda o: -o.dimensions.z)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 16
scene.cycles.use_denoising = False
scene.render.film_transparent = True
scene.cycles.max_bounces = 4
scene.cycles.transparent_max_bounces = 24
scene.view_settings.view_transform = "Standard"
world = scene.world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[1].default_value = 1
light = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN"))
light.data.energy, light.data.angle, light.rotation_euler = 1.6, .6, (.5, .35, 0)
scene.collection.objects.link(light)
camera = scene.camera = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
camera.data.type = "ORTHO"
scene.collection.objects.link(camera)


def shot(name, at, angle, size, near=30., far=30.):
    d = Vector((math.sin(angle), -math.cos(angle), 0))
    camera.location, camera.rotation_euler = at + d * 30, (math.pi / 2, 0, angle)
    camera.data.ortho_scale, camera.data.clip_start, camera.data.clip_end = size, 30 - near, 30 + far
    scene.render.resolution_x = scene.render.resolution_y = 256
    scene.render.filepath = f"{OUT}/{name}.png"
    bpy.ops.render.render(write_still=True)


def bounds(o):
    b = np.array([o.matrix_world @ Vector(c) for c in o.bound_box])
    return b.min(0), b.max(0)


def whole(o, name, angle):
    for other in meshes:
        other.hide_render = other is not o
    low, high = bounds(o)
    size = max(high - low) * 1.02
    # The foot of the plant sits on the lower edge of the picture.
    shot(name, Vector(((low[0] + high[0]) / 2, (low[1] + high[1]) / 2, low[2] + size / 2)), angle, size)
    return float(size), float((low[0] + high[0]) / 2), float((low[1] + high[1]) / 2)


main = meshes[0]
size, _, _ = whole(main, f"{NAME}_loin0", 0)
whole(main if count else meshes[1], f"{NAME}_loin1", math.pi / 2)
if not count:
    sys.exit()
low, high = bounds(main)
me = main.data
slots = [m.name for m in me.materials]
leafy = {i for i, n in enumerate(slots) if "leaves" in n or "twigs" in n}
n = len(me.polygons)
slot = np.empty(n, int)
me.polygons.foreach_get("material_index", slot)
center = np.empty(n * 3)
me.polygons.foreach_get("center", center)
center = center.reshape(-1, 3) + np.array(main.location)
is_leaf = np.isin(slot, list(leafy))
rng = np.random.default_rng(4)
points = center[is_leaf]
points = points[rng.choice(len(points), 16000)]
k = points[rng.choice(len(points), count, replace=False)]
for _ in range(9):
    owner = ((points[:, None] - k[None]) ** 2).sum(2).argmin(1)
    k = np.array([points[owner == i].mean(0) if (owner == i).any() else k[i] for i in range(count)])
spread = np.array([np.sqrt(((points[owner == i] - k[i]) ** 2).sum(1).mean()) if (owner == i).any() else .1 for i in range(count)])
amount = np.bincount(owner, minlength=count)

# Trunk and big branches, simplified; twigs too thin to be seen go away with the smallest pieces.
bpy.context.view_layer.objects.active = main
import bmesh
for o in meshes[1:]:
    o.hide_render = True
trunk_slots = [i for i, name in enumerate(slots) if i not in leafy and "dead" not in name and ("trunk" in name or name == NAME or NAME.startswith("fir"))]
copy = main.copy()
copy.data = me.copy()
scene.collection.objects.link(copy)
b = bmesh.new()
b.from_mesh(copy.data)
bmesh.ops.delete(b, geom=[f for f in b.faces if f.material_index not in trunk_slots], context="FACES")
bmesh.ops.remove_doubles(b, verts=b.verts, dist=.002)
if NAME.startswith("fir"):
    bmesh.ops.delete(b, geom=[v for v in b.verts if math.hypot(v.co.x - 0, v.co.y - 0) > .22], context="VERTS")
b.to_mesh(copy.data)
faces = len(b.faces)
b.free()
bpy.context.view_layer.objects.active = copy
mod = copy.modifiers.new("d", "DECIMATE")
mod.ratio = min(1, wood / max(1, faces))
bpy.ops.object.modifier_apply(modifier="d")
copy.data.calc_loop_triangles()
trunk = {"p": [], "n": [], "u": []}
uv = copy.data.uv_layers.active.data
for t in copy.data.loop_triangles:
    for v, l in zip(t.vertices, t.loops):
        c = copy.data.vertices[v]
        trunk["p"] += [round(x, 3) for x in (c.co.x, c.co.z, -c.co.y)]
        trunk["n"] += [round(x, 2) for x in (c.normal.x, c.normal.z, -c.normal.y)]
        trunk["u"] += [round(uv[l].uv.x, 3), round(1 - uv[l].uv.y, 3)]
copy.hide_render = True
bark = next(node.image for node in me.materials[trunk_slots[0]].node_tree.nodes if node.type == "TEX_IMAGE" and ("diff" in node.image.name or "col" in node.image.name))
bark.scale(256, 256)
bark.filepath_raw, bark.file_format = f"{OUT}/{NAME}_ecorce.png", "PNG"
bark.save()

# Two pictures of a dense clump, without the big wood.
b = bmesh.new()
b.from_mesh(me)
bmesh.ops.delete(b, geom=[f for f in b.faces if f.material_index in trunk_slots and not NAME.startswith("fir")], context="FACES")
b.to_mesh(me)
b.free()
main.hide_render = False
r = float(np.median(spread)) * 2
order = np.argsort(-amount)
middle = (low + high) / 2
for i in range(2):
    at = k[order[i * 3]]
    if NAME.startswith("fir"):
        # A branch seen from its side, growing to the right.
        angle = .4 + i * 1.7
        out = np.array([math.cos(angle), math.sin(angle), 0])
        at = np.array([middle[0], middle[1], low[2] + (high[2] - low[2]) * (.42 + i * .14)]) + out * r * 1.15
        shot(f"{NAME}_touffe{i}", Vector(at), angle, r * 2, r * .8, r * .8)
    else:
        shot(f"{NAME}_touffe{i}", Vector(at), i * 1.3, r * 2, r * 1.3, r)

cards = []
axis = np.array([middle[0], middle[1]])
for i in range(count):
    out = np.array([k[i][0] - axis[0], k[i][1] - axis[1]])
    away = np.hypot(*out)
    cards.append([round(float(v), 3) for v in (k[i][0], k[i][2], -k[i][1], max(spread[i], r * .35) * 2 * wide * .5, away / max(1e-3, (high - low)[:2].max() / 2))])
json.dump({"size": size, "height": float(high[2] - low[2]), "axis": [float(axis[0]), float(-axis[1])], "fir": NAME.startswith("fir"), "trunk": trunk, "cards": cards}, open(f"{OUT}/{NAME}.json", "w"))
print(NAME, "trunk", len(trunk["p"]) // 9, "cards", count, "spread", r, "height", high[2] - low[2])
