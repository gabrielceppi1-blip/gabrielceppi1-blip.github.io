"""One realistic street assembled from Poly Haven pieces (CC0).
python rue_test.py <folder of downloaded models> <folder of textures> <out> [sky.hdr picture_prefix]"""
import json
import math
import os
import random
import shutil
import sys
import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFilter

MOD, TEX, OUT = sys.argv[1:4]
R = random.Random(12)
os.makedirs(OUT + "/Textures", exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
kits, manifest = {}, {}


def light(mesh, target):
    """Fewer triangles, for a phone."""
    n = sum(len(p.vertices) - 2 for p in mesh.polygons)
    if n <= target:
        return
    o = bpy.data.objects.new("t", mesh)
    scene.collection.objects.link(o)
    m = o.modifiers.new("d", "DECIMATE")
    m.ratio = target / n
    new = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    b = bmesh.new()
    b.from_mesh(new)
    b.to_mesh(mesh)
    b.free()


def flat(mesh):
    b = bmesh.new()
    b.from_mesh(mesh)
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0005)
    bmesh.ops.dissolve_limit(b, angle_limit=.03, verts=b.verts, edges=b.edges, delimit={"MATERIAL", "UV", "SEAM"})
    bmesh.ops.triangulate(b, faces=b.faces)
    b.to_mesh(mesh)
    b.free()


def load(name, target=None, prefix=False):
    if name in kits:
        return kits[name]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f"{MOD}/{name}/{name}.gltf")
    bpy.context.view_layer.update()
    kit = {}
    for o in [o for o in bpy.data.objects if o not in before]:
        if o.type == "MESH":
            kit[o.name.split(".")[0]] = (o.data, o.matrix_world.copy())
    for o in [o for o in bpy.data.objects if o not in before]:
        bpy.data.objects.remove(o)
    if target:
        total = sum(len(p.vertices) - 2 for m, _ in kit.values() for p in m.polygons)
        for m, _ in kit.values():
            light(m, max(60, int(sum(len(p.vertices) - 2 for p in m.polygons) * target / total)))
    kits[name] = kit
    return kit


done, missing = set(), set()


def put(kit, piece, place, own=False, material=None):
    """own: keep the position the piece has in its file."""
    if piece not in kits[kit]:
        missing.add(piece)
        return None
    mesh, world = kits[kit][piece]
    if piece.startswith("wall_") and piece not in done:
        done.add(piece)
        flat(mesh)
    if material:
        key = mesh.name + "|" + material.name
        if key not in bpy.data.meshes:
            m = mesh.copy()
            m.name = key
            for i, x in enumerate(m.materials):
                if "plaster" in x.name or "brick" in x.name:
                    m.materials[i] = material
            if material.name.startswith("Brique"):
                # The bricks at their real size.
                for u in m.uv_layers.active.data:
                    u.uv = u.uv * 1.7
        mesh = bpy.data.meshes[key]
    world = world.copy()
    if not own:
        world.translation = (0, 0, 0)
    o = bpy.data.objects.new(piece, mesh)
    o.matrix_world = place @ world
    scene.collection.objects.link(o)
    return o


def at(x, y, z=0., turn=0., size=1.):
    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(turn), 4, "Z") @ Matrix.Scale(size, 4)


def pbr(name, color, normal=None, rough=.85, tint=None, metal=0., mask=None, scale=1.):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    out = n["Principled BSDF"]
    out.inputs["Roughness"].default_value, out.inputs["Metallic"].default_value = rough, metal

    def picture(path, data=False):
        t = n.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(path, check_existing=True)
        if data:
            t.image.colorspace_settings.name = "Non-Color"
        return t
    if isinstance(color, str):
        t = picture(color)
        if tint:
            x = n.new("ShaderNodeMix")
            x.data_type, x.blend_type = "RGBA", "MULTIPLY"
            x.inputs[0].default_value = 1
            x.inputs[7].default_value = (*tint, 1)
            l.new(t.outputs[0], x.inputs[6])
            l.new(x.outputs[2], out.inputs["Base Color"])
        else:
            l.new(t.outputs[0], out.inputs["Base Color"])
    else:
        out.inputs["Base Color"].default_value = (*color, 1)
    if normal:
        k = n.new("ShaderNodeNormalMap")
        l.new(picture(normal, True).outputs[0], k.inputs[1])
        l.new(k.outputs[0], out.inputs["Normal"])
    if mask:
        l.new(picture(mask, True).outputs[0], out.inputs["Roughness"])
    return m


def tex(n, k="d"):
    return f"{TEX}/{n}_{k}.jpg"


def quad(name, corners, uv, mat):
    me = bpy.data.meshes.new(name)
    me.from_pydata(corners, [], [(0, 1, 2, 3)])
    me.uv_layers.new(name="UV").data.foreach_set("uv", [c for p in uv for c in p])
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    scene.collection.objects.link(o)
    return o


def block(name, a, b, mat, metres=3., only=None):
    """A plain box; textures keep their real size."""
    (x0, y0, z0), (x1, y1, z1) = a, b
    faces = {"s": [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], "n": [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)],
             "w": [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], "e": [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
             "t": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]}
    v, f, uv = [], [], []
    for k, c in faces.items():
        if only and k not in only:
            continue
        f.append(tuple(range(len(v), len(v) + 4)))
        v += c
        uv += [((p[0], p[1]) if k == "t" else (p[0], p[2]) if k in "sn" else (p[1], p[2])) for p in c]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.uv_layers.new(name="UV").data.foreach_set("uv", [c / metres for p in uv for c in p])
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    scene.collection.objects.link(o)
    return o


def ground():
    """Worn road, 9 x 18 m: patches, cracks, oil, markings, wet places."""
    w, h, rnd = 2048, 4096, np.random.default_rng(4)

    def tiled(path, metres):
        s = int(2048 / 9 * metres)
        im = Image.open(path).convert("RGB").resize((s, s), Image.LANCZOS)
        out = Image.new("RGB", (w, h))
        for x in range(0, w, s):
            for y in range(0, h, s):
                out.paste(im, (x, y))
        return out

    def cloud(n):
        a = np.zeros((h, w), np.float32)
        t = 0
        for o in range(5):
            g = rnd.random((2 * n << o, n << o), np.float32)
            g = np.concatenate([g, g[:1]], 0)
            a += np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)) / (1 << o)
            t += 1 / (1 << o)
        return a / t
    a = np.asarray(tiled(tex("asphalt_02"), 3), np.float32) / 255
    a = a.mean(2, keepdims=True) * .6 + a * .4
    a = a / a.mean() * .30
    big, fine = cloud(2), cloud(9)
    a *= (.72 + .56 * big)[..., None]
    lines = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(lines)
    m = w / 9
    for y in range(0, 18, 6):
        d.rectangle([w / 2 - .06 * m, y * m, w / 2 + .06 * m, (y + 3) * m], fill=255)
    for x in (.35, 8.65):
        d.rectangle([(x - .06) * m, 0, (x + .06) * m, h], fill=230)
    lines = np.asarray(lines, np.float32) / 255 * np.clip((fine - .36) * 7, 0, 1) * .8
    a = a * (1 - lines[..., None]) + np.array([.55, .54, .49]) * (.8 + .3 * fine[..., None]) * lines[..., None]
    patch = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(patch)
    for x, y, s, t in ((1.1, 2, 1.8, 2.6), (5.6, 8, 1.3, 5), (2.2, 13, 2.8, 1.5)):
        d.rectangle([x * m, y * m, (x + s) * m, (y + t) * m], fill=255)
    patch = np.asarray(patch.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    a *= (1 - .34 * patch)[..., None]
    cracks = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(cracks)
    for _ in range(26):
        x, y, g = R.random() * w, R.random() * h, R.random() * 6.3
        for _ in range(R.randrange(20, 90)):
            g += R.gauss(0, .5)
            x2, y2 = x + math.cos(g) * 26, y + math.sin(g) * 26
            d.line([x, y, x2, y2], fill=255, width=R.choice((2, 3, 5)))
            x, y = x2, y2
    a *= (1 - .7 * np.asarray(cracks.filter(ImageFilter.GaussianBlur(1)), np.float32) / 255)[..., None]
    edge = np.abs(np.linspace(-1, 1, w))[None, :]
    dirt = np.clip((edge - .80) * 5, 0, 1) * (.4 + .8 * fine)
    a = a * (1 - .5 * dirt[..., None]) + np.array([.27, .24, .20]) * .5 * dirt[..., None]
    wet = np.clip((cloud(3) + edge * .16 - .70) * 14, 0, 1)
    a *= (1 - .42 * wet)[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(OUT + "/Textures/Route.jpg", quality=90)
    Image.fromarray((np.clip(.88 - .80 * wet - .1 * lines, .05, 1) * 255).astype(np.uint8)).save(OUT + "/Textures/Route_rugosite.jpg", quality=90)
    n = np.asarray(tiled(tex("asphalt_02", "n"), 3), np.float32)
    n = n * (1 - wet[..., None]) + np.array([128, 128, 255]) * wet[..., None]
    Image.fromarray(n.astype(np.uint8)).save(OUT + "/Textures/Route_relief.jpg", quality=90)


ground()
road = pbr("Route", OUT + "/Textures/Route.jpg", OUT + "/Textures/Route_relief.jpg", mask=OUT + "/Textures/Route_rugosite.jpg")
walk = pbr("Trottoir", tex("concrete_pavement"), tex("concrete_pavement", "n"), .85, (.62, .60, .57))
kerb = pbr("Bordure", tex("concrete_floor_02"), tex("concrete_floor_02", "n"), .85, (.60, .58, .55))
roof = pbr("Toit", tex("roof_09"), None, .95, (.5, .5, .5))
brick = pbr("Brique sombre", tex("red_brick_03"), tex("red_brick_03", "n"), .9, (.62, .52, .48))
dark = pbr("Interieur", (.012, .012, .014), rough=1)
cable = pbr("Cable", (.01, .01, .01), rough=.6)
KIT = f"{MOD}/modular_urban_apartments_facade/textures/modular_urban_apartments_facade_plaster_%s_1k.jpg"
SKINS = [pbr("Enduit ocre", KIT % "diff", KIT % "nor_gl", .92, (.62, .60, .58)), pbr("Enduit gris", tex("grey_plaster_02"), tex("grey_plaster_02", "n"), .92, (.72, .70, .66)), pbr("Brique", tex("red_brick_03"), tex("red_brick_03", "n"), .9, (.80, .72, .68)),
         pbr("Enduit creme", tex("plastered_wall_04"), tex("plastered_wall_04", "n"), .92, (.72, .66, .56))]
APT, FAC = "modular_urban_apartments_facade", "modular_factory_facade"
load(APT)
load(FAC)
for name, target in (("modular_fire_escape", None), ("covered_car", 9000), ("street_lamp_01", 5000), ("street_lamp_02", 4000), ("modular_electricity_poles", None), ("trashbag", 1200), ("rollershutter_door", None),
                     ("utility_box_01", 1500), ("utility_box_02", 1800), ("concrete_road_barrier", 1200), ("concrete_road_barrier_02", 1500), ("metal_trash_can", 3500), ("exterior_aircon_unit", 3000), ("fire_hydrant", 6000),
                     ("water_manhole_cover", 900), ("cardboard_box_01", 800), ("old_tyre", 900), ("planter_box_01", 1200), ("wooden_crate_01", 1500), ("namaqualand_stones_01", 1500), ("shrub_02", 9000), ("modular_chainlink_fence", None)):
    load(name, target)
colliders = []


def building(x, y, turn, bays, floors, kit, skin, deep=11., shutters=(), escape=None, units=.25):
    """x, y: right end of the front, seen from the street."""
    base, s = at(x, y, 0, turn), None if skin is None else SKINS[skin]
    doors = ["centered_large_01", "centered_small_01", "offset_small_01"] if kit == APT else ["centered_large_01", "recessed_large_01", "recessed_small_01"]
    door = R.randrange(bays)
    while door in shutters:
        door = R.randrange(bays)
    if kit == APT:
        column = [R.choice(["centered_large", "centered_double", "centered_small"]) for _ in range((bays + 1) // 2)]
        column = [column[min(i, bays - 1 - i)] for i in range(bays)]
    else:
        column = [R.choice(["centered_large", "centered_medium"])] * bays
    for f in range(floors):
        for b in range(bays):
            M = base @ Matrix.Translation((-3 * b, 0, 3 * f))
            if f == 0 and b == door:
                d = R.choice(doors)
                put(kit, "wall_door_" + d, M, material=s)
                put(kit, "door_" + d, M)
                if "dado_door_" + d in kits[kit]:
                    put(kit, "dado_door_" + d, M)
            elif f == 0 and b in shutters:
                put(kit, "wall_standard_standard_01", M, material=s)
                for e, g in ((-2.1, ""), (-.95, "_graffiti")):
                    o = put("rollershutter_door", "rollershutter_door" + (g if R.random() < .75 else ""), M @ Matrix.Translation((e, -.03, 0)))
            else:
                n = ("01" if f < 2 else "02") if kit == APT else ("%02d" % (1 + min(f, 3)))
                kind = column[b]
                put(kit, f"wall_window_{kind}_{n}", M, material=s)
                put(kit, f"window_{kind}_{n}", M)
                if f == 0:
                    put(kit, "dado_standard_standard_01", M)
                elif R.random() < units and escape != b and kit == APT and kind == "centered_small":
                    u = R.choice(["exterior_aircon_unit", "exterior_aircon_unit_rusted"])
                    put("exterior_aircon_unit", u, M @ Matrix.Translation((-.62, -.24, .35)))
            if f in (0, floors - 1):
                if f == 0:
                    put(kit, "cornice_standard_standard_01" if kit == APT else "cornice01_standard_standard_01", M @ Matrix.Translation((0, 0, 2.9)))
                if f == floors - 1:
                    put(kit, "crown_standard_standard_01", M @ Matrix.Translation((0, 0, 3 - (.12 if kit == APT else 0))))
    for i in (0, bays):
        for f in range(floors):
            put(kit, "wall_pier_standard_01", base @ Matrix.Translation((-3 * i + (-.13 if i == 0 else .13), 0, 3 * f)), material=s)
    top, w = floors * 3, 3 * bays
    sides = block("Murs", (-w, .02, 0), (0, deep, top + .55), s or brick, 3 if skin != 2 else 1.8, "wen")
    sides.matrix_world = base
    for o in (block("Toit", (-w, .1, top - .1), (0, deep, top), roof, 4, "t"), block("Interieur", (-w + .1, .7, 0), (-.1, deep - .1, top - .2), dark, 3, "s")):
        o.matrix_world = base
    c = block("COL_immeuble", (-w, 0, 0), (0, deep, top), dark, 3)
    c.matrix_world = base
    colliders.append(c)
    if escape is not None:
        for f in range(1, floors):
            M = base @ Matrix.Translation((-3 * escape - 1.5, -.80, 3 * f))
            K = kits["modular_fire_escape"]

            def piece(n, dz):
                me, wo = K["modular_fire_escape_" + n]
                o = bpy.data.objects.new(n, me)
                w2 = wo.copy()
                w2.translation.z += dz
                o.matrix_world = M @ w2
                scene.collection.objects.link(o)
            piece("platform_bottom" if f == 1 else "platform_middle", 2.9 if f == 1 else -4.1)
            piece("railing_bottom" if f == floors - 1 else "railing_middle", 1.9 if f == floors - 1 else -5.1)
            if f < floors - 1:
                piece("stairs", .9)


W, L = 8., 66.
for y in range(-2, 6):
    quad("Route", [(y * 18, -4.5, 0), (y * 18 + 18, -4.5, 0), (y * 18 + 18, 4.5, 0), (y * 18, 4.5, 0)], [(0, 0), (0, 1), (1, 1), (1, 0)], road)
for s in (-1, 1):
    a, b = (4.62, 20) if s > 0 else (-20, -4.62)
    block("Trottoir", (-36, a, 0), (108, b, .15), walk, 2, "t")
    a, b = (4.5, 4.62) if s > 0 else (-4.62, -4.5)
    block("Bordure", (-36, a, 0), (108, b, .155), kerb, 1.5)
G = .15
# Left side of the street, then the right side.
x = 0
for bays, floors, kit, skin, shut, esc in ((6, 5, APT, 0, (4, 5), 2), (5, 4, FAC, None, (), None), (6, 6, APT, 1, (0, 1), 3), (5, 4, APT, 2, (3,), None)):
    x += bays * 3
    building(x, W, 0, bays, floors, kit, skin, shutters=shut, escape=esc)
    x += .02
x = 0
for bays, floors, kit, skin, shut, esc in ((5, 4, APT, 3, (1, 2), None), (7, 5, FAC, None, (), None), (5, 5, APT, 2, (0,), 2), (5, 6, APT, 0, (4,), None)):
    building(x, -W, 180, bays, floors, kit, skin, shutters=shut, escape=esc)
    x += bays * 3 + .02
# The street is closed at both ends.
building(76, -15, 270, 10, 5, APT, 1, shutters=(2, 7))
building(-20, 15, 90, 10, 4, FAC, None)


def group(kit, M, names=None):
    for n in names or kits[kit]:
        put(kit, n, M, own=True)


for x, y, t in ((9, 3.3, 92), (27, -3.4, 88), (41, 3.25, 268), (55, -3.3, 95), (13.5, -3.35, 271), (50.5, 3.3, 86)):
    group("covered_car", at(x, y, 0, t))
for i, (x, y, t) in enumerate(((20, -2.6, 84), (20.3, -.8, 96), (19.8, 1.1, 88), (46, 2.4, 70), (47.2, .7, 96), (47, -1.1, 88), (2.5, -3.1, 8), (4.3, -3.2, 176), (33, 3.7, 3), (21.6, -1.8, 35), (30.5, 1.5, 12), (32.2, 1.0, 20), (58, 0, 95), (58.2, 1.8, 86))):
    k = "concrete_road_barrier" if i % 3 else "concrete_road_barrier_02"
    group(k, at(x, y, 0, t))
for i in range(5):
    group("street_lamp_01", at(6 + i * 14, 5.1 if i % 2 else -5.1, G, 90 if i % 2 else 270, 1.25))
poles = [(-2, 5.4), (17, 5.4), (36, 5.4), (55, 5.4), (74, 5.4)]
K = kits["modular_electricity_poles"]
for n, (m, _) in K.items():
    if n.startswith("preset"):
        light(m, max(80, len(m.polygons) // 4))
for i, (x, y) in enumerate(poles):
    k = 1 + i % 3
    for n in K:
        if n.startswith(f"preset_0{k}_") and "fastener" not in n:
            put("modular_electricity_poles", n, at(x, y, G, 90, 1.25) @ Matrix.Translation(((-.5 + k * 2), 0, 0)), own=True)


def wire(a, b, sag, r=.012):
    a, b, v, f = Vector(a), Vector(b), [], []
    side = (b - a).cross(Vector((0, 0, 1))).normalized()
    for i in range(13):
        t = i / 12
        p = a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t)))
        v += [p + side * r, p - side * r * .5 + Vector((0, 0, r)), p - side * r * .5 - Vector((0, 0, r))]
        if i:
            q = 3 * i
            f += [(q - 3 + j, q - 3 + (j + 1) % 3, q + (j + 1) % 3, q + j) for j in range(3)]
    me = bpy.data.meshes.new("Cable")
    me.from_pydata(v, [], f)
    me.materials.append(cable)
    scene.collection.objects.link(bpy.data.objects.new("Cable", me))


for (x, y), (x2, _) in zip(poles, poles[1:]):
    for d in (-.55, 0, .55):
        wire((x, y + d, 7.2), (x2, y + d, 7.2), .55 + .1 * abs(d))
    wire((x, y, 5.4), (x + 7, 8, 6.4), .3)
    wire((x, y + .3, 7), (x + 9, -8, 9.4), .8)


def heap(x, y, n):
    for _ in range(n):
        group("trashbag", at(x + R.gauss(0, .5), y + R.uniform(-.35, .35), G, R.uniform(0, 360), R.uniform(.9, 1.35)))
    for _ in range(n // 2):
        group("cardboard_box_01", at(x + R.gauss(0, .9), y - .3 + R.uniform(-.5, .3), G, R.uniform(0, 360), R.uniform(1, 1.7)))


for x, y, n in ((13.4, 7.3, 6), (31, -7.3, 7), (52, 7.3, 5), (3, -7.3, 4), (62, -7.2, 6), (7.5, 7.3, 4), (24.5, -7.3, 5), (40, 7.3, 6), (21, .2, 3)):
    heap(x, y, n)
for x, y in ((11.6, 7.35), (33.4, -7.3), (50, 7.3)):
    put("metal_trash_can", "metal_trash_can_rust", at(x, y, G, R.uniform(0, 360), 1.15))
for i, (x, y, t) in enumerate(((23, 7.7, 0), (24.1, 7.7, 0), (12, -7.7, 180), (45, -7.7, 180), (46.1, -7.7, 180), (59, 7.7, 0))):
    group("utility_box_02" if i % 2 else "utility_box_01", at(x, y, G, t, 1.25))
for x, y in ((16, .8), (37, -1.6), (60, 1.2)):
    group("water_manhole_cover", at(x, y, .004, 20))
for x, y, t in ((21.5, 2.2, 10), (21.9, 2.6, 70), (45.5, -2.9, 40), (31.4, 2.2, 5), (31.9, 2.5, 60)):
    put("old_tyre", "old_tyre", at(x, y, .10, t) @ Matrix.Rotation(math.pi / 2, 4, "X"))
put("fire_hydrant", "fire_hydrant_aged", at(14.5, -5.2, G, 180, 1.1))
put("fire_hydrant", "fire_hydrant_aged", at(43, 5.2, G, 0, 1.1))
for x, y in ((28.4, 6.9), (29.6, 6.95), (39, -7)):
    group("wooden_crate_01", at(x, y, G, R.uniform(-15, 15), 1.3))
for i in range(300):
    # Rubble, mostly against the kerbs and the walls.
    s = R.choice((-1, 1))
    y, z = (s * R.uniform(3.7, 4.45), 0) if R.random() < .6 else (s * R.uniform(7.0, 7.8), G)
    put("namaqualand_stones_01", "namaqualand_stones_01_" + R.choice("bcde"), at(R.uniform(-15, 74), y, z, R.uniform(0, 360), R.uniform(.7, 2.4)))
for i in range(34):
    s = R.choice((-1, 1))
    n = R.choice("abd")
    put("shrub_02", "shrub_02_" + n, at(R.uniform(-15, 74), s * 7.75, G, R.uniform(0, 360), R.uniform(.25, .5)))

# ---- Files for Unity ----
tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in scene.objects if o.type == "MESH")
unique = {o.data.name for o in scene.objects if o.type == "MESH"}
print("ABSENTS", sorted(missing))
print("OBJETS", len(scene.objects), "MODELES", len(unique), "TRIANGLES", tris)
for m in {m for o in scene.objects if o.type == "MESH" for m in o.data.materials if m}:
    e, bsdf = {}, m.node_tree.nodes.get("Principled BSDF") or next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")

    def source(name):
        s, todo, seen = bsdf.inputs[name], [bsdf.inputs[name]], None
        while todo:
            i = todo.pop()
            for k in i.links:
                if k.from_node.type == "TEX_IMAGE":
                    return k.from_node.image
                todo += [x for x in k.from_node.inputs if x.links]
        return None
    for key, name in (("couleur", "Base Color"), ("relief", "Normal"), ("rugosite_metal", "Roughness"), ("transparence", "Alpha")):
        im = source(name)
        if im:
            path = bpy.path.abspath(im.filepath)
            f = os.path.basename(path)
            if not os.path.exists(f"{OUT}/Textures/{f}"):
                shutil.copy(path, f"{OUT}/Textures/{f}")
            e[key] = f
    for n in m.node_tree.nodes:
        if n.type == "MIX" and not n.inputs[7].links:
            e["teinte"] = [round(c, 3) for c in n.inputs[7].default_value[:3]]
    if "couleur" not in e:
        e["teinte"] = [round(c, 3) for c in bsdf.inputs["Base Color"].default_value[:3]]
    e["rugosite"], e["verre"] = round(bsdf.inputs["Roughness"].default_value, 2), "glass" in m.name
    manifest[m.name] = e
json.dump(manifest, open(OUT + "/materiaux.json", "w"), indent=1, ensure_ascii=False)
bpy.ops.export_scene.fbx(filepath=OUT + "/Rue_Test.fbx", object_types={"MESH"}, use_mesh_modifiers=False, bake_space_transform=False, apply_scale_options="FBX_SCALE_ALL", path_mode="STRIP", mesh_smooth_type="OFF", bake_anim=False)
for c in colliders:
    bpy.data.objects.remove(c)
if len(sys.argv) > 4:
    w = bpy.data.worlds.new("Ciel")
    scene.world = w
    w.use_nodes = True
    t = w.node_tree.nodes.new("ShaderNodeTexEnvironment")
    t.image = bpy.data.images.load(sys.argv[4])
    w.node_tree.links.new(t.outputs[0], w.node_tree.nodes["Background"].inputs[0])
    k = bpy.data.lights.new("Soleil", "SUN")
    k.energy, k.angle, k.color = 4.5, .012, (1, .86, .68)
    o = bpy.data.objects.new("Soleil", k)
    o.rotation_euler = (math.radians(52), 0, math.radians(-62))
    scene.collection.objects.link(o)
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[5] + ".blend")
