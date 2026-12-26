"""Small modelling helpers for Blender (bpy). Metres, Z up, +Y is forward."""
import math
import bpy
from mathutils import Matrix, Vector


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


_materials = {}


def material(name, color, rough=.6, metal=0., glow=0., wear=None, dirt=.25, scale=14., folds=0.):
    """Plain colour broken up by dirt, with lighter worn edges."""
    if name in _materials:
        return _materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    out = n["Principled BSDF"]
    rgb = [(c / 255) ** 2.2 for c in bytes.fromhex(color)] + [1]
    out.inputs["Base Color"].default_value = rgb
    out.inputs["Roughness"].default_value = rough
    out.inputs["Metallic"].default_value = metal
    if glow:
        out.inputs["Emission Color"].default_value = rgb
        out.inputs["Emission Strength"].default_value = glow
        _materials[name] = m
        return m

    def mix(a, b, factor):
        k = n.new("ShaderNodeMix")
        k.data_type = "RGBA"
        for value, socket in ((a, k.inputs[6]), (b, k.inputs[7])):
            if isinstance(value, list):
                socket.default_value = value
            else:
                l.new(value, socket)
        l.new(factor, k.inputs[0])
        return k.outputs[2]

    def ramp(source, low, high, top=1.):
        r = n.new("ShaderNodeMapRange")
        l.new(source, r.inputs[0])
        r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[4].default_value = low, high, top
        return r.outputs[0]

    place = n.new("ShaderNodeTexCoord")
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 8
    l.new(place.outputs["Object"], noise.inputs["Vector"])
    dusty = [.16, .145, .12, 1]
    color_now = mix(rgb, dusty, ramp(noise.outputs[0], .45, .8, dirt))
    if wear:
        bevel = n.new("ShaderNodeBevel")
        bevel.inputs["Radius"].default_value = wear
        geometry = n.new("ShaderNodeNewGeometry")
        dot = n.new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        l.new(bevel.outputs[0], dot.inputs[0])
        l.new(geometry.outputs["Normal"], dot.inputs[1])
        edge = n.new("ShaderNodeMath")
        edge.operation = "MULTIPLY"
        l.new(ramp(dot.outputs["Value"], .995, .9), edge.inputs[0])
        l.new(ramp(noise.outputs[0], .42, .62), edge.inputs[1])
        light = [min(1, c * 2.2 + .12) for c in rgb[:3]] + [1]
        color_now = mix(color_now, light, edge.outputs[0])
    l.new(color_now, out.inputs["Base Color"])
    l.new(ramp(noise.outputs[0], .2, .8, 1), out.inputs["Roughness"])
    r = n.new("ShaderNodeMapRange")
    l.new(noise.outputs[0], r.inputs[0])
    r.inputs[3].default_value, r.inputs[4].default_value = max(.05, rough - .15), min(1, rough + .2)
    l.new(r.outputs[0], out.inputs["Roughness"])
    if folds:
        # Creases of the cloth: large soft folds plus a fine weave.
        big = n.new("ShaderNodeTexNoise")
        big.inputs["Scale"].default_value, big.inputs["Detail"].default_value, big.inputs["Distortion"].default_value = 11, 3, 1.4
        stretch = n.new("ShaderNodeMapping")
        stretch.inputs["Scale"].default_value = (.8, .8, 2.4)
        l.new(place.outputs["Object"], stretch.inputs["Vector"])
        l.new(stretch.outputs[0], big.inputs["Vector"])
        fine = n.new("ShaderNodeTexNoise")
        fine.inputs["Scale"].default_value = 420
        l.new(place.outputs["Object"], fine.inputs["Vector"])
        before = None
        for source, strength, distance in ((big, folds, .030), (fine, folds * .35, .002)):
            b = n.new("ShaderNodeBump")
            b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = strength, distance
            l.new(source.outputs[0], b.inputs["Height"])
            if before:
                l.new(before.outputs[0], b.inputs["Normal"])
            before = b
        l.new(before.outputs[0], out.inputs["Normal"])
    _materials[name] = m
    return m


def make(name, vertices, faces, mat, parent=None, bevel=0., smooth=False, subdivide=0, segments=2):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([tuple(v) for v in vertices], [], faces)
    o = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(o)
    mesh.materials.append(mat)
    o.parent = parent
    # All normals outwards, whatever the order of the points.
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    o.select_set(False)
    if bevel:
        b = o.modifiers.new("Bevel", "BEVEL")
        b.width, b.segments, b.limit_method, b.angle_limit = bevel, segments, "ANGLE", .6
        b.harden_normals = True
        smooth = True
    if subdivide:
        s = o.modifiers.new("Subdivide", "SUBSURF")
        s.levels = s.render_levels = subdivide
        smooth = True
    for p in mesh.polygons:
        p.use_smooth = smooth
    return o


def box(name, center, size, mat, parent=None, bevel=.003, turn=(0, 0, 0), taper=1.):
    """taper: size of the top compared to the bottom."""
    v = []
    for z in (-.5, .5):
        k = taper if z > 0 else 1
        v += [Vector((x * size[0] * k, y * size[1] * k, z * size[2])) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    r = Matrix.Rotation(turn[2], 3, "Z") @ Matrix.Rotation(turn[1], 3, "Y") @ Matrix.Rotation(turn[0], 3, "X")
    v = [r @ p + Vector(center) for p in v]
    return make(name, v, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, parent, bevel)


def side(name, outline, width, mat, parent=None, x=0., bevel=.003, taper=None):
    """A side view (y, z points) given a thickness. taper: inset of the outer faces."""
    n = len(outline)
    v = [Vector((x - width / 2, y, z)) for y, z in outline] + [Vector((x + width / 2, y, z)) for y, z in outline]
    f = [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return make(name, v, f, mat, parent, bevel)


def frame(direction, up=Vector((0, 0, 1))):
    d = direction.normalized()
    if abs(d.dot(up)) > .95:
        up = Vector((0, 1, 0))
    a = up.cross(d).normalized()
    return a, d.cross(a).normalized()


def tube(name, rings, mat, parent=None, count=16, bevel=0., subdivide=0, smooth=True, square=2.):
    """Skin over a list of (centre, radius a, radius b[, direction]). square > 2 gives boxier sections."""
    v, f = [], []
    points = [Vector(r[0]) for r in rings]
    for i, r in enumerate(rings):
        d = Vector(r[3]) if len(r) > 3 else points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]
        a, b = frame(d)
        for k in range(count):
            t = 2 * math.pi * k / count
            c, s = math.cos(t), math.sin(t)
            c, s = math.copysign(abs(c) ** (2 / square), c), math.copysign(abs(s) ** (2 / square), s)
            v.append(points[i] + a * c * r[1] + b * s * r[2])
    for i in range(len(rings) - 1):
        f += [(i * count + k, i * count + (k + 1) % count, (i + 1) * count + (k + 1) % count, (i + 1) * count + k) for k in range(count)]
    f += [tuple(range(count)), tuple(range(len(v) - count, len(v)))]
    return make(name, v, f, mat, parent, bevel, smooth, subdivide)


def rod(name, a, b, radius, mat, parent=None, count=20, bevel=.0015, end=None):
    a, b = Vector(a), Vector(b)
    d = b - a
    return tube(name, [(a, radius, radius, d), (b, end or radius, end or radius, d)], mat, parent, count, bevel)


def reach(start, end, first, second, pole):
    """Middle joint (elbow or knee) of two bones that go from start to end."""
    start, end = Vector(start), Vector(end)
    d = end - start
    length = min(d.length, first + second - .001)
    along = (first ** 2 - second ** 2 + length ** 2) / (2 * length)
    away = math.sqrt(max(0, first ** 2 - along ** 2))
    d.normalize()
    pole = Vector(pole) - start
    pole = (pole - d * pole.dot(d)).normalized()
    return start + d * along + pole * away


def studio(camera, target, lens, path, size=(1280, 720), samples=48, sun=3.2):
    scene = bpy.context.scene
    world = bpy.data.worlds.new("Ciel")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (.30, .20, .16, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = .9

    def light(kind, position, color, power, width=1.):
        data = bpy.data.lights.new("Lumiere", kind)
        data.color, data.energy = color, power
        if kind == "AREA":
            data.size = width
        else:
            data.angle = .05
        o = bpy.data.objects.new("Lumiere", data)
        o.location = position
        o.rotation_euler = (Vector(target) - Vector(position)).to_track_quat("-Z", "Y").to_euler()
        bpy.context.collection.objects.link(o)

    reachable = (Vector(camera) - Vector(target)).length
    t = Vector(target)
    light("SUN", t + Vector((3, 4, 5)), (1, .80, .58), sun)
    light("AREA", t + Vector((-1.2, -.8, .8)) * reachable, (.35, .85, .85), 20 * reachable ** 2, reachable)
    light("AREA", t + Vector((.4, 1.2, .3)) * reachable, (1, .9, .8), 9 * reachable ** 2, reachable)
    data = bpy.data.cameras.new("Camera")
    data.lens = lens
    o = bpy.data.objects.new("Camera", data)
    o.location = camera
    o.rotation_euler = (t - Vector(camera)).to_track_quat("-Z", "Y").to_euler()
    data.clip_start = .01
    bpy.context.collection.objects.link(o)
    scene.camera = o
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.view_settings.view_transform = "AgX"
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def triangles(root=None):
    graph = bpy.context.evaluated_depsgraph_get()
    total = 0
    for o in bpy.data.objects:
        if o.type == "MESH":
            m = o.evaluated_get(graph).to_mesh()
            m.calc_loop_triangles()
            total += len(m.loop_triangles)
    return total
