"""Turns a detailed model into one light mesh with one baked picture, ready for a phone."""
import bpy


def merge(name, objects=None):
    """Applies every modifier and joins the meshes, keeping vertex groups."""
    objects = objects or [o for o in bpy.data.objects if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects:
        w = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = w
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    o.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return o


def unwrap(o, margin=.004):
    bpy.context.view_layer.objects.active = o
    while o.data.uv_layers:
        o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name="UV")
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=margin, area_weight=.3)
    bpy.ops.object.mode_set(mode="OBJECT")


def bake(o, size, path, shade=.75, samples=24):
    """Colour x soft shadows in the corners, saved as a JPEG picture."""
    import numpy
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.render.bake.margin = 6
    if not scene.world:
        scene.world = bpy.data.worlds.new("Monde")
    scene.world.light_settings.distance = .12
    layers = []
    for kind in ("DIFFUSE", "AO"):
        image = bpy.data.images.new("Cuisson " + kind, size, size, alpha=False)
        for m in o.data.materials:
            node = m.node_tree.nodes.new("ShaderNodeTexImage")
            node.image = image
            m.node_tree.nodes.active = node
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        if kind == "DIFFUSE":
            bpy.ops.object.bake(type=kind, pass_filter={"COLOR"})
        else:
            bpy.ops.object.bake(type=kind)
        data = numpy.empty(size * size * 4, numpy.float32)
        image.pixels.foreach_get(data)
        layers.append(data)
    color, corner = layers
    color[:] = color * (1 - shade + shade * corner)
    color[3::4] = 1
    out = bpy.data.images.new("Final", size, size, alpha=False)
    out.pixels.foreach_set(color)
    out.filepath_raw = path
    out.file_format = "JPEG"
    out.save(quality=88) if False else out.save()
    return out


def single_material(o, image):
    m = bpy.data.materials.new("Cuit")
    m.use_nodes = True
    n = m.node_tree.nodes.new("ShaderNodeTexImage")
    n.image = image
    m.node_tree.links.new(n.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .6
    o.data.materials.clear()
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.material_index = 0


def export(path, quality=82):
    bpy.ops.object.select_all(action="DESELECT")
    for o in bpy.data.objects:
        if o.type in ("MESH", "ARMATURE"):
            o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_apply=True, export_image_format="JPEG",
                              export_jpeg_quality=quality, export_animations=False, export_yup=True, export_materials="EXPORT")
