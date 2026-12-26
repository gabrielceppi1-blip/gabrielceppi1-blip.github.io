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


def sewn(mesh, target, walls):
    """walls: the largest faces stay exactly as they are (a building).
    Fewer triangles. The pieces are sewn together first, otherwise walls tear open; flat parts go before shapes."""
    n = sum(len(p.vertices) - 2 for p in mesh.polygons)
    if n <= target:
        return
    count = lambda b: sum(len(f.verts) - 2 for f in b.faces)
    b = bmesh.new()
    b.from_mesh(mesh)
    size = max((max(v.co[i] for v in b.verts) - min(v.co[i] for v in b.verts)) for i in range(3))
    bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=size * 1e-5)
    if count(b) > target:
        bmesh.ops.dissolve_limit(b, angle_limit=.02, verts=b.verts[:], edges=b.edges[:], delimit={"MATERIAL", "UV", "SHARP", "NORMAL"})
    bmesh.ops.triangulate(b, faces=b.faces[:])
    b.faces.index_update()
    n = len(b.faces)
    if mesh.attributes.get("custom_normal"):
        mesh.attributes.remove(mesh.attributes["custom_normal"])
    kept = None
    if walls and n > target:
        big = sorted(b.faces, key=lambda f: -f.calc_area())[:int(target * .5)]
        chosen = set(big)
        rest = [f for f in b.faces if f not in chosen]
        kept = b.copy()
        kept.faces.ensure_lookup_table()
        ids = {f.index for f in rest}
        bmesh.ops.delete(kept, geom=[f for f in kept.faces if f.index in ids], context="FACES")
        bmesh.ops.delete(b, geom=big, context="FACES")
        n, target = len(rest), target - len(big)
    b.to_mesh(mesh)
    b.free()
    b = bmesh.new()
    if n > target:
        o = bpy.data.objects.new("t", mesh)
        scene.collection.objects.link(o)
        m = o.modifiers.new("d", "DECIMATE")
        m.ratio = target / n
        new = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(o)
        b.from_mesh(new)
    else:
        b.from_mesh(mesh)
    if kept:
        extra = bpy.data.meshes.new("murs")
        kept.to_mesh(extra)
        kept.free()
        b.from_mesh(extra)
        bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=size * 1e-5)
    for f in b.faces:
        f.smooth = True
    for e in b.edges:
        e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(3.2) < .75
    b.to_mesh(mesh)
    b.free()


def plain(mesh, target, walls=False):
    """Fewer triangles, the pieces as they come."""
    n = sum(len(p.vertices) - 2 for p in mesh.polygons)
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


def surface(mesh):
    """Points spread on a mesh, and a tree to measure distances to it."""
    from mathutils.bvhtree import BVHTree
    mesh.calc_loop_triangles()
    V = np.empty(len(mesh.vertices) * 3, np.float32)
    mesh.vertices.foreach_get("co", V)
    V = V.reshape(-1, 3)
    F = np.empty(len(mesh.loop_triangles) * 3, np.int32)
    mesh.loop_triangles.foreach_get("vertices", F)
    F = F.reshape(-1, 3)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    area = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    g = np.random.default_rng(5)
    k = g.choice(len(F), 700, p=area / area.sum())
    u, v = g.random(700), g.random(700)
    q = u + v > 1
    u[q], v[q] = 1 - u[q], 1 - v[q]
    P = a[k] + (b - a)[k] * u[:, None] + (c - a)[k] * v[:, None]
    return P, BVHTree.FromPolygons(V.tolist(), F.tolist()), area.sum()


def light(mesh, target, walls=False):
    """Fewer triangles: tries several ways, keeps the one nearest to the original, and asks for more detail when it strays."""
    n = sum(len(p.vertices) - 2 for p in mesh.polygons)
    if n <= target:
        return
    try:
        P, tree, full = surface(mesh)
    except (ValueError, ZeroDivisionError):
        return plain(mesh, target)
    size = max(np.ptp(P, 0))
    best = None
    for more in (1, 1.7, 2.9):
        goal = target * more
        if goal >= n:
            return
        for way, w in ((plain, False), (sewn, False), (sewn, True)):
            m = mesh.copy()
            way(m, goal, w)
            if len(m.polygons) < 2:
                continue
            try:
                Q, t, area = surface(m)
            except (ValueError, ZeroDivisionError):
                continue
            d = np.array([(t.find_nearest(p)[3] or 0) for p in P])
            e = np.array([(tree.find_nearest(p)[3] or 0) for p in Q])
            err = (np.sort(d)[-35:].mean() + np.sort(e)[-35:].mean() + d.mean() + e.mean()) / size + .15 * abs(area / full - 1)
            if best is None or err < best[0] * (.97 if w else .9):
                best = (err, m)
        if best and best[0] < .085:
            break
    if best is None:
        return plain(mesh, target)
    b = bmesh.new()
    b.from_mesh(best[1])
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
             "t": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], "b": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)]}
    v, f, uv = [], [], []
    for k, c in faces.items():
        if k not in (only or "snwet"):
            continue
        f.append(tuple(range(len(v), len(v) + 4)))
        v += c
        uv += [((p[0], p[1]) if k in "tb" else (p[0], p[2]) if k in "sn" else (p[1], p[2])) for p in c]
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
    a *= (1 - .10 * patch)[..., None]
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
    a *= (1 - .13 * wet)[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(OUT + "/Textures/Route.jpg", quality=90)
    Image.fromarray((np.clip(.88 - .30 * wet - .1 * lines, .05, 1) * 255).astype(np.uint8)).save(OUT + "/Textures/Route_rugosite.jpg", quality=90)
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
planks = pbr("Plancher", tex("worn_planks"), tex("worn_planks", "n"), .8, (.85, .80, .74))
tiles = pbr("Carrelage", tex("floor_tiles_06"), tex("floor_tiles_06", "n"), .6, (.72, .70, .66))
ceiling = pbr("Plafond", tex("painted_plaster_wall"), tex("painted_plaster_wall", "n"), .95, (.80, .78, .73))
band = pbr("Soubassement", tex("painted_plaster_wall"), tex("painted_plaster_wall", "n"), .6, (.20, .30, .25))
paint = pbr("Porte interieure", tex("painted_plaster_wall"), tex("painted_plaster_wall", "n"), .6, (.45, .38, .28))
wallcolor = pbr("Mur couloir", tex("painted_plaster_wall"), tex("painted_plaster_wall", "n"), .85, (.78, .79, .70))
paper = pbr("Mur creme", tex("plastered_wall_04"), tex("plastered_wall_04", "n"), .9, (.95, .90, .80))
paper2 = pbr("Mur bleu", tex("painted_plaster_wall"), tex("painted_plaster_wall", "n"), .9, (.56, .68, .72))
wood = pbr("Boiserie", (.10, .065, .04), rough=.6)
stairs = pbr("Escalier", tex("concrete_floor_02"), tex("concrete_floor_02", "n"), .85, (.72, .70, .66))
cable = pbr("Cable", (.01, .01, .01), rough=.6)
KIT = f"{MOD}/modular_urban_apartments_facade/textures/modular_urban_apartments_facade_plaster_%s_1k.jpg"
SKINS = [pbr("Enduit ocre", KIT % "diff", KIT % "nor_gl", .92, (.62, .60, .58)), pbr("Enduit gris", tex("grey_plaster_02"), tex("grey_plaster_02", "n"), .92, (.72, .70, .66)), pbr("Brique", tex("red_brick_03"), tex("red_brick_03", "n"), .9, (.80, .72, .68)),
         pbr("Enduit creme", tex("plastered_wall_04"), tex("plastered_wall_04", "n"), .92, (.72, .66, .56))]
APT, FAC = "modular_urban_apartments_facade", "modular_factory_facade"
load(APT)
load(FAC)
for name, target in (("modular_fire_escape", None), ("covered_car", 9000), ("street_lamp_01", 5000), ("street_lamp_02", 4000), ("modular_electricity_poles", None), ("trashbag", 1200), ("rollershutter_door", None),
                     ("utility_box_01", 1500), ("utility_box_02", 1800), ("concrete_road_barrier", 1200), ("concrete_road_barrier_02", 1500), ("metal_trash_can", 3500), ("exterior_aircon_unit", 3000), ("fire_hydrant", 6000),
                     ("water_manhole_cover", 900), ("cardboard_box_01", 800), ("old_tyre", 900), ("planter_box_01", 1200), ("wooden_crate_01", 1500), ("namaqualand_stones_01", 1500), ("shrub_02", 9000), ("Sofa_01", 3000), ("ArmChair_01", 2500), ("WoodenTable_01", 1200), ("painted_wooden_chair_01", 1500), ("drawer_cabinet", 1800), ("wooden_bookshelf_worn", 1800), ("electric_stove", 2500), ("vintage_cabinet_01", 2500),
                     ("caged_hanging_light", 1500), ("CoffeeTable_01", 1200), ("painted_wooden_cabinet", 1800), ("Television_01", 1800), ("old_bed_frame", 3000), ("steel_frame_shelves_01", 2000), ("modular_chainlink_fence", None)):
    load(name, target)
colliders = []


def group(kit, M, names=None):
    for n in names or kits[kit]:
        put(kit, n, M, own=True)




def hole(mesh, door=False):
    """The openings of a wall piece: left, right, bottom, top, from its own origin."""
    b = bmesh.new()
    b.from_mesh(mesh)
    parts = []
    for e in b.edges:
        p, q = [v.co for v in e.verts]
        if len(e.link_faces) != 1 or max(p.z, q.z) < .01 or min(p.z, q.z) > 2.99 or max(p.x, q.x) < -2.99 or min(p.x, q.x) > -.01:
            continue
        parts.append([min(p.x, q.x), max(p.x, q.x), min(p.z, q.z), max(p.z, q.z)])
    b.free()
    parts.sort()
    out = []
    for e in parts:
        if out and e[0] <= out[-1][1] + .02:
            k = out[-1]
            k[1], k[2], k[3] = max(k[1], e[1]), min(k[2], e[2]), max(k[3], e[3])
        else:
            out.append(e)
    out = [e for e in out if e[1] - e[0] > .3]
    if door:
        for e in out:
            e[2] = 0
    return out or None


def inside(base, w, deep, floors, skin, openings, door):
    """Rooms, corridor and stairs of a building one can enter. The names start with INT_."""
    def bl(name, a, c, mat, metres=2.5, only="snwetb"):
        a, c = [min(p) for p in zip(a, c)], [max(p) for p in zip(a, c)]
        o = block("INT_" + name, a, c, mat, metres, only)
        o.matrix_world = base
        return o

    def wall(axis, level, at_, a, c, doors, mat, thick=.14):
        """A wall along x or y with doorways."""
        z, edges = level * 3, [a]
        for d in sorted(doors):
            edges += [d - .55, d + .55]
        edges.append(c)

        def part(p, q, lo, hi):
            if axis == "x":
                bl("Cloison", (p, at_, lo), (q, at_ + thick, hi), mat)
                if lo == z:
                    # Two colours in the corridor, as in old buildings.
                    y = at_ + thick if at_ == Y0 else at_
                    bl("Soubassement", (p, y - .012, z), (q, y + .012, z + 1.15), band)
                    y = at_ if at_ == Y0 else at_ + thick
                    bl("Plinthe", (p, y - .02, z), (q, y + .02, z + .12), wood, 1)
            else:
                bl("Cloison", (at_, p, lo), (at_ + thick, q, hi), mat)
        for p, q in zip(edges[::2], edges[1::2]):
            if q - p > .02:
                part(p, q, z, z + 2.86)
        for d in doors:
            part(d - .55, d + .55, z + 2.12, z + 2.86)
            if axis == "x" and R.random() < .7:
                # The door, left open against the wall of the room.
                g = -1 if at_ == Y0 else 1
                y = at_ if g < 0 else at_ + thick
                bl("Porte", (d + .50, y, z + .02), (d + .54, y + g * .98, z + 2.08), paint, 1.5)
            for s in (-1, 1):
                p, q = d + s * .55 - .05, d + s * .55 + .05
                if axis == "x":
                    bl("Chambranle", (p, at_ - .02, z), (q, at_ + thick + .02, z + 2.16), wood, 1)
                else:
                    bl("Chambranle", (at_ - .02, p, z), (at_ + thick + .02, q, z + 2.16), wood, 1)
    s0, s1 = -3. * door - 3, -3. * door
    Y0, Y1, back = 4.6, 6.4, deep - .15
    for f in range(floors):
        z = 3 * f
        hall = f == 0
        rooms = [paper, wallcolor, paper2][f % 3]
        # Floors: planks in the rooms, tiles in the corridor. The stairs keep their hole.
        for (xa, xb, ya, yb, mat) in ((-w, 0, .02, Y0, tiles if hall else planks), (-w, 0, Y0, Y1 + .14, tiles), (s0 - .001, s1, Y1 + .14, 6.76, tiles), (-w, s0, Y1 + .14, back, planks), (s1, 0, Y1 + .14, back, planks), (s0, s1, Y1 + .14, back, tiles)):
            if (xa, xb) == (s0, s1) and f or yb == 6.76 and not f:
                continue
            bl("Sol", (xa, ya, z - (.14 if f else 0)), (xb, yb, z + .01), mat, 2, "t")
            if f:
                bl("Plafond", (xa, ya, z - .14), (xb, yb, z), ceiling, 3, "bsnwe")
        if f == floors - 1:
            bl("Plafond", (-w, 0, z + 2.86), (0, deep, z + 3), ceiling, 3, "b")
        # Inner face of the front, around each window.
        for b, o in enumerate(openings[f]):
            e, t_ = -3 * b, .24
            mat = wallcolor if hall and b == door else rooms
            if o is None:
                bl("Facade", (e - 3, .05, z), (e, t_, z + 2.9), mat)
                continue
            last = e - 3
            for h in o:
                l, r_, lo, hi = e + h[0], e + h[1], z + h[2], z + h[3]
                bl("Facade", (last, .05, z), (l, t_, z + 2.9), mat, only="nwe")
                bl("Facade", (l, .05, hi), (r_, t_, z + 2.9), mat, only="nb")
                if h[2] > 0:
                    bl("Facade", (l, .05, z), (r_, t_, lo), mat, only="nt")
                if hall and b == door:
                    for a, c in (((l - .08, -.05, z), (l + .06, .28, hi)), ((r_ - .06, -.05, z), (r_ + .08, .28, hi)), ((l - .08, -.05, hi - .06), (r_ + .08, .28, hi + .10))):
                        bl("Chambranle", a, c, wood, 1)
                last = r_
            bl("Facade", (last, .05, z), (e, t_, z + 2.9), mat, only="nwe")
        for a, c in (((-w, 0, z), (-w + .14, back, z + 2.9)), ((-.14, 0, z), (0, back, z + 2.9)), ((-w, back, z), (0, deep, z + 2.9))):
            bl("Mur", a, c, rooms, only="ewsn")
        # Corridor walls, then walls between rooms.
        if hall:
            wall("x", f, Y0, -w, s0, [-w + 3, s0 - 1.6], wallcolor)
            wall("x", f, Y0, s1, 0, [s1 + 1.5], wallcolor)
            cuts = [-w + 6, s0, s1 - .14]
        else:
            wall("x", f, Y0, -w, 0, [-w + 4.8, -w + 7.2, -1.8], wallcolor)
            cuts = [-w + 6, -w + 12]
        for c in cuts:
            wall("y", f, c, .2, Y0, [] if c != cuts[0] or f % 2 else [2.6], rooms)
        wall("x", f, Y1, -w, s0, [-w + 4.6, s0 - 1.4], wallcolor)
        if s1 < 0:
            wall("x", f, Y1, s1, 0, [s1 + 1.5], wallcolor)
        for c in (-w + 6, s0, s1 - .14):
            wall("y", f, c, Y1, back, [], rooms if c == -w + 6 else wallcolor)
        # Two flights of stairs and a landing.
        if f < floors - 1:
            for i in range(9):
                for xa, up in ((s0 + .14, i), (s0 + 1.55, 17 - i)):
                    y = 6.75 + i * .29
                    bl("Marche", (xa, y, z + up * 3 / 18), (xa + 1.32, y + .30, z + (up + 1) * 3 / 18), stairs, 1.5)
            bl("Palier", (s0 + .14, 6.75 + 9 * .29, z + 1.36), (s1 - .14, back, z + 1.5), stairs, 1.5)
            for xa, a, c in ((s0 + 1.48, 0, 1), (s0 + 1.53, 2, 1)):
                rod((xa, 6.75, z + 1.0 + a * 1.5), (xa, 9.36, z + 1.0 + c * 1.5))
                for i in range(5):
                    k = i / 4
                    q = a * 1.5 + (c - a) * 1.5 * k
                    rod((xa, 6.8 + 2.5 * k, z + q), (xa, 6.8 + 2.5 * k, z + q + 1), .012)
        else:
            for h in (.35, .7, 1.02):
                rod((s0 + .1, 6.5, z + h), (s0 + 1.5, 6.5, z + h))
        furnish(base, w, z, f, s0, s1, Y0, Y1, back)


def rod(a, b, r=.022):
    """Handrail."""
    a, b = Vector(a), Vector(b)
    u, v = (b - a).normalized(), None
    v = u.cross(Vector((1, 0, .01))).normalized()
    n = u.cross(v)
    pts = [p + (v * math.cos(k * math.pi / 3) + n * math.sin(k * math.pi / 3)) * r for p in (a, b) for k in range(6)]
    me = bpy.data.meshes.new("INT_Rampe")
    me.from_pydata(pts, [], [(k, (k + 1) % 6, 6 + (k + 1) % 6, 6 + k) for k in range(6)])
    me.materials.append(cable)
    o = bpy.data.objects.new("INT_Rampe", me)
    o.matrix_world = OPEN_BASE[0]
    scene.collection.objects.link(o)


lamps = []


def furnish(base, w, z, f, s0, s1, Y0, Y1, back):
    def f_(n, x, y, turn=0, size=1., up=0.):
        group(n, base @ at(x, y, z + .01 + up, turn, size))
    # Living room, kitchen, bedroom, store room; the order changes with the floor.
    plans = [(-w + 3, 2.4), (-w + 9, 2.4), (-3, 2.4)]
    if f == 0:
        f_("steel_frame_shelves_01", -w + 1.5, 4.25, 0, .1)
        f_("steel_frame_shelves_01", -w + 4.6, 4.25, 0, .1)
        f_("drawer_cabinet", s0 - .7, .75, 180)
        for i in range(4):
            f_("cardboard_box_01", -w + 1 + i * .7, 1.2 + R.random() * 2, R.uniform(0, 360), 1.6)
        f_("old_bed_frame", -w + 2.2, 8.9, 0)
        f_("painted_wooden_cabinet", s0 - 1.2, back - .35, 0)
    else:
        for k, (cx, cy) in enumerate(plans):
            kind = (k + f) % 3
            if kind == 0:
                f_("Sofa_01", cx, 4.05, 0)
                f_("CoffeeTable_01", cx - .1, 2.7, 0)
                f_("ArmChair_01", cx - 1.9, 2.5, 70)
                f_("painted_wooden_cabinet", cx + 1.2, .62, 180)
                f_("Television_01", cx + 1.2, .62, 180, 1, 1.17)
            elif kind == 1:
                f_("WoodenTable_01", cx, 2.3, 90)
                for a, c, t_ in ((-.2, 1.35, 170), (.5, 3.2, 10), (1.6, 2.2, 250)):
                    f_("painted_wooden_chair_01", cx + a, c, t_)
                f_("electric_stove", cx - 2.4, 4.2, 0)
                f_("painted_wooden_cabinet", cx - 1.3, 4.3, 0)
            else:
                f_("old_bed_frame", cx + 1.2, 3.2, 90)
                f_("vintage_cabinet_01", cx - 2, 4.2, 0)
                f_("wooden_bookshelf_worn", cx - 2.55, 2.4, 90)
        f_("steel_frame_shelves_01", -w + 2, back - .35, 0, .1)
        f_("wooden_bookshelf_worn", s0 - 1.5, back - .3, 0)
        for i in range(3):
            f_("cardboard_box_01", -w + 3.6 + R.random() * 2, 7.4 + R.random() * 2.6, R.uniform(0, 360), 1.6)
        f_("trashbag", -w + 6.6, 7.3, R.uniform(0, 360), 1.2)
    for _ in range(26):
        # Bits of plaster and rubbish on the floor.
        x, y = R.uniform(-w + .4, -.4), R.choice((R.uniform(.5, 4.3), R.uniform(4.95, 6.2)))
        put("namaqualand_stones_01", "namaqualand_stones_01_" + R.choice("bcde"), base @ at(x, y, z + .01, R.uniform(0, 360), R.uniform(.4, 1.2)))
    for _ in range(4):
        f_(R.choice(["cardboard_box_01", "trashbag"]), R.uniform(-w + .8, s0 - .5), R.choice((R.uniform(.7, 1.6), 4.98)), R.uniform(0, 360), 1.2)
    for x, y in ((-w + 3.5, 5.55), (s0 + 1.5, 5.55), (-w + 3, 8.6), (s0 - 2.5, 8.6), (-w + 3, 2.6), (-w + 9, 2.6), (s0 + 1.5 if f == 0 else -3, 2.6)):
        lamps.append(base @ Vector((x, y, z + 1.95)))
        f_("caged_hanging_light", x, y, 0, 1, 2.86)


OPEN_BASE = [None]


def building(x, y, turn, bays, floors, kit, skin, deep=11., shutters=(), escape=None, units=.25, enter=None):
    """x, y: right end of the front, seen from the street."""
    base, s = at(x, y, .15, turn), None if skin is None else SKINS[skin]
    doors = ["centered_large_01", "centered_small_01", "offset_small_01"] if kit == APT else ["centered_large_01", "recessed_large_01", "recessed_small_01"]
    door = R.randrange(bays)
    while door in shutters:
        door = R.randrange(bays)
    openings = [[None] * bays for _ in range(floors)]
    if enter is not None:
        door, OPEN_BASE[0] = enter, base

    def noglass(piece, M):
        """Broken panes: one can shoot through."""
        o = put(kit, piece, M)
        if enter is not None:
            key = o.data.name + "|ouvert"
            if key not in bpy.data.meshes:
                m = o.data.copy()
                m.name = key
                g = [i for i, x in enumerate(m.materials) if "glass" in x.name]
                c = bmesh.new()
                c.from_mesh(m)
                bmesh.ops.delete(c, geom=[p for p in c.faces if p.material_index in g], context="FACES")
                c.to_mesh(m)
                c.free()
            o.data = bpy.data.meshes[key]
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
                o = put(kit, "wall_door_" + d, M, material=s)
                openings[f][b] = hole(o.data, True)
                if enter is None:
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
                o = put(kit, f"wall_window_{kind}_{n}", M, material=s)
                openings[f][b] = hole(o.data)
                if enter is None or escape != b:
                    noglass(f"window_{kind}_{n}", M)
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
    block("Toit", (-w, .1, top - .1), (0, deep, top), roof, 4, "t").matrix_world = base
    if enter is not None:
        inside(base, w, deep, floors, skin, openings, door)
    else:
        block("Interieur", (-w + .1, .7, 0), (-.1, deep - .1, top - .2), dark, 3, "s").matrix_world = base
    c = None if enter is not None else block("COL_immeuble", (-w, 0, 0), (0, deep, top), dark, 3)
    if c:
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
    building(x, W, 0, bays, floors, kit, skin, shutters=shut, escape=esc, enter=1 if x == 18 else None)
    x += .02
x = 0
for bays, floors, kit, skin, shut, esc in ((5, 4, APT, 3, (1, 2), None), (7, 5, FAC, None, (), None), (5, 5, APT, 2, (0,), 2), (5, 6, APT, 0, (4,), None)):
    building(x, -W, 180, bays, floors, kit, skin, shutters=shut, escape=esc)
    x += bays * 3 + .02
# The street is closed at both ends.
building(76, -15, 270, 10, 5, APT, 1, shutters=(2, 7))
building(-20, 15, 90, 10, 4, FAC, None)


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


for x, y, n in ((9.6, 7.35, 6), (31, -7.3, 7), (52, 7.3, 5), (3, -7.3, 4), (62, -7.2, 6), (7.5, 7.3, 4), (24.5, -7.3, 5), (40, 7.3, 6), (21, .2, 3)):
    heap(x, y, n)
for x, y in ((7.9, 7.4), (33.4, -7.3), (50, 7.3)):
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
json.dump([[round(c, 2) for c in p] for p in lamps], open(OUT + "/lampes.json", "w"))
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
    for p in lamps:
        k = bpy.data.lights.new("Lampe", "POINT")
        k.energy, k.color, k.shadow_soft_size = 80, (1, .88, .72), .10
        o = bpy.data.objects.new("Lampe", k)
        o.location = p
        scene.collection.objects.link(o)
    k = bpy.data.lights.new("Soleil", "SUN")
    k.energy, k.angle, k.color = 4.5, .012, (1, .86, .68)
    o = bpy.data.objects.new("Soleil", k)
    o.rotation_euler = (math.radians(52), 0, math.radians(-62))
    scene.collection.objects.link(o)
    bpy.ops.wm.save_as_mainfile(filepath=sys.argv[5] + ".blend")
