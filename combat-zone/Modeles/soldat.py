"""Modern soldier in camouflage, of our own design. Faces +Y, arms spread, 1.85 m with the helmet.
python soldat.py <folder>: soldat.glb (near), soldat_loin.glb (far), bras.glb (first person)."""
import math
import sys
import bpy
from mathutils import Vector
import cuisson
from outils import box, make, material, reset, rod, side, studio, triangles, tube

BONES = {
    "hips": ((0, 0, .95), (0, 0, 1.10)), "chest": ((0, 0, 1.10), (0, 0, 1.45)), "head": ((0, 0, 1.50), (0, 0, 1.75)),
    "uarmR": ((.19, 0, 1.42), (.46, 0, 1.42)), "farmR": ((.46, 0, 1.42), (.71, 0, 1.42)), "handR": ((.71, 0, 1.42), (.81, 0, 1.42)),
    "uarmL": ((-.19, 0, 1.42), (-.46, 0, 1.42)), "farmL": ((-.46, 0, 1.42), (-.71, 0, 1.42)), "handL": ((-.71, 0, 1.42), (-.81, 0, 1.42)),
    "thighR": ((.10, 0, .93), (.10, 0, .50)), "shinR": ((.10, 0, .50), (.10, -.02, .09)), "footR": ((.10, -.02, .09), (.10, .14, .03)),
    "thighL": ((-.10, 0, .93), (-.10, 0, .50)), "shinL": ((-.10, 0, .50), (-.10, -.02, .09)), "footL": ((-.10, -.02, .09), (-.10, .14, .03)),
}


def camouflage(name, colors, scale=9.):
    """Four colours in blotches, one noise per colour."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    place = n.new("ShaderNodeTexCoord")
    now = [(c / 255) ** 2.2 for c in bytes.fromhex(colors[0])] + [1]
    for i, c in enumerate(colors[1:]):
        shift = n.new("ShaderNodeMapping")
        shift.inputs["Location"].default_value = (i * 7.3, i * 3.1, i * 5.7)
        shift.inputs["Scale"].default_value = (1, 1, 1.7)
        noise = n.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = scale * (1 + i * .35), 2.5
        noise.inputs["Distortion"].default_value = .6
        cut = n.new("ShaderNodeMapRange")
        cut.inputs[1].default_value, cut.inputs[2].default_value = .54 + i * .02, .565 + i * .02
        l.new(place.outputs["Object"], shift.inputs["Vector"])
        l.new(shift.outputs[0], noise.inputs["Vector"])
        l.new(noise.outputs[0], cut.inputs[0])
        k = n.new("ShaderNodeMix")
        k.data_type = "RGBA"
        if isinstance(now, list):
            k.inputs[6].default_value = now
        else:
            l.new(now, k.inputs[6])
        k.inputs[7].default_value = [(v / 255) ** 2.2 for v in bytes.fromhex(c)] + [1]
        l.new(cut.outputs[0], k.inputs[0])
        now = k.outputs[2]
    l.new(now, n["Principled BSDF"].inputs["Base Color"])
    n["Principled BSDF"].inputs["Roughness"].default_value = .9
    return m


def bind(o, *bones):
    """The whole object follows one bone."""
    for b in bones:
        o.vertex_groups.new(name=b).add(range(len(o.data.vertices)), 1 / len(bones), "REPLACE")
    return o


def bind_cloth(o, names):
    """Each point follows its two nearest bones, so that joints bend softly."""
    groups = {b: o.vertex_groups.new(name=b) for b in names}
    for v in o.data.vertices:
        p = o.matrix_world @ v.co
        close = []
        for b in names:
            a, c = (Vector(q) for q in BONES[b])
            d = c - a
            t = max(0, min(1, (p - a).dot(d) / d.length_squared))
            close.append(((p - (a + d * t)).length + .004, b))
        close.sort()
        a, b = close[0], close[1]
        wa, wb = a[0] ** -7, b[0] ** -7
        groups[a[1]].add([v.index], wa / (wa + wb), "REPLACE")
        groups[b[1]].add([v.index], wb / (wa + wb), "REPLACE")


def fuse(objects, name, voxel, smooth, target):
    o = cuisson.merge(name, objects)
    r = o.modifiers.new("Fondre", "REMESH")
    r.mode, r.voxel_size = "VOXEL", voxel
    s = o.modifiers.new("Lisser", "SMOOTH")
    s.iterations, s.factor = smooth, .5
    # Folds in the cloth.
    t = bpy.data.textures.new("Plis", "CLOUDS")
    t.noise_scale, t.noise_depth = .075, 2
    d = o.modifiers.new("Plis", "DISPLACE")
    d.texture, d.strength, d.mid_level = t, .017, .5
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    k = o.modifiers.new("Alleger", "DECIMATE")
    k.ratio = min(1, target / max(1, len(o.data.polygons) * 2))
    bpy.ops.object.convert(target="MESH")
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def paints():
    return dict(
        camo=camouflage("Camouflage", ["7d7257", "5b5a3c", "4a3a2a", "8f8468"]),
        gear=camouflage("Equipement", ["5f5a45", "4c4a36", "3b3226", "6c664f"], 14),
        strap=material("Sangle", "3d3a2e", .9, 0, dirt=.15, scale=50),
        black=material("Noir", "1c1c1d", .7, 0, wear=.0015, dirt=.15, scale=40),
        glove=material("Gant", "2a2824", .85, 0, dirt=.3, scale=40),
        boot=material("Botte", "57452f", .85, 0, dirt=.3, scale=30),
        cloth=material("Cagoule", "26262a", .95, 0, dirt=.15, scale=50),
        lens=material("Verre", "0c0d10", .1, 0, dirt=0),
    )


def hand(s, P, bone, parts, x=.71, z=1.42):
    """A closed hand, ready to hold a weapon. The palm looks down, thumb forward."""
    def w(a, y, h):
        return (s * (x + a), y, z + h)
    add = lambda o: parts.append(bind(o, bone))
    add(tube("Poignet", [(w(-.045, 0, 0), .036, .031), (w(-.005, 0, 0), .034, .029), (w(.02, 0, 0), .036, .024)], P["glove"], count=10))
    add(box("Paume", w(.045, 0, .002), (.085, .080, .032), P["glove"], bevel=.010))
    add(box("Coque", w(.050, 0, .020), (.055, .070, .010), P["black"], bevel=.004))
    for i in range(4):
        y = -.031 + i * .0205
        add(tube("Doigt", [(w(.080, y, .004), .0115, .0115), (w(.108, y, -.004), .0108, .0108), (w(.118, y, -.030), .0102, .0102), (w(.100, y, -.050), .0098, .0098), (w(.074, y, -.052), .0088, .0088)], P["glove"], count=7))
    add(tube("Pouce", [(w(.012, .036, -.004), .0135, .0135), (w(.040, .058, -.014), .0125, .0125), (w(.062, .054, -.034), .0115, .0115), (w(.074, .036, -.046), .0095, .0095)], P["glove"], count=7))


def sleeve(s, P):
    return tube("Manche", [((s * .46, 0, 1.42), .056, .056), ((s * .52, 0, 1.42), .057, .056), ((s * .62, 0, 1.42), .050, .048), ((s * .685, 0, 1.42), .042, .040)], P["camo"], count=14)


def soldier():
    P = paints()
    parts = []
    add = lambda o, *b: parts.append(bind(o, *b))
    # ---- Clothes, melted together ----
    cloth = [tube("Torse", [((0, 0, .86), .150, .105), ((0, 0, .95), .165, .118), ((0, 0, 1.06), .152, .108), ((0, .004, 1.20), .168, .118), ((0, .002, 1.32), .185, .122), ((0, -.004, 1.42), .165, .098), ((0, -.006, 1.48), .080, .070), ((0, 0, 1.53), .062, .062)], P["camo"], count=20)]
    for s in (-1, 1):
        cloth.append(tube("Bras", [((s * .12, -.004, 1.405), .078, .072), ((s * .20, -.002, 1.415), .078, .075), ((s * .30, 0, 1.42), .064, .063), ((s * .44, 0, 1.42), .055, .055), ((s * .50, 0, 1.42), .055, .054), ((s * .62, 0, 1.42), .049, .047), ((s * .69, 0, 1.42), .042, .040)], P["camo"], count=14))
        cloth.append(tube("Jambe", [((s * .085, 0, .93), .100, .108), ((s * .098, 0, .80), .093, .100), ((s * .100, .004, .66), .080, .086), ((s * .100, .006, .50), .068, .072), ((s * .100, -.012, .38), .069, .072), ((s * .100, -.018, .24), .062, .062), ((s * .100, -.016, .15), .055, .058)], P["camo"], count=14))
        cloth.append(box("Poche", (s * .185, .0, .70), (.040, .13, .16), P["camo"], bevel=.012))
    body = fuse(cloth, "Tenue", .016, 4, 4600)
    bind_cloth(body, [b for b in BONES if b not in ("head", "handR", "handL", "footR", "footL")])
    parts.append(body)

    for s, k in ((1, "R"), (-1, "L")):
        hand(s, P, "hand" + k, parts)
        # ---- Boots and knees ----
        add(tube("Tige", [((s * .10, -.020, .20), .058, .062), ((s * .10, -.020, .10), .050, .058), ((s * .10, -.014, .055), .050, .066)], P["boot"], count=12), "shin" + k)
        add(tube("Pied", [((s * .10, -.085, .050), .034, .036), ((s * .10, -.050, .054), .046, .050), ((s * .102, .030, .052), .047, .046), ((s * .106, .110, .040), .050, .034), ((s * .106, .165, .032), .036, .024)], P["boot"], count=12, square=2.6), "foot" + k)
        add(tube("Semelle", [((s * .10, -.092, .013), .040, .013), ((s * .102, .020, .013), .050, .013), ((s * .106, .110, .013), .055, .013), ((s * .106, .178, .015), .034, .011)], P["black"], count=10, square=4), "foot" + k)
        add(box("Genou", (s * .10, .078, .50), (.105, .030, .135), P["black"], bevel=.014, taper=.85), "shin" + k)
        for z in (.545, .455):
            add(tube("Sangle", [((s * .10, .002, z - .009), .076, .080), ((s * .10, .002, z + .009), .076, .080)], P["strap"], count=12), "shin" + k)
        add(tube("Coude", [((s * .44, -.045, 1.42), .035, .020, (s, 0, 0)), ((s * .52, -.045, 1.42), .035, .020, (s, 0, 0))], P["black"], count=10, bevel=.004), "farm" + k)
        # ---- Shoulder straps and flags ----
        add(side("Bretelle", [(-.112, 1.36), (-.090, 1.475), (.0, 1.505), (.075, 1.470), (.122, 1.37), (.112, 1.36), (.062, 1.455), (.0, 1.487), (-.080, 1.460), (-.100, 1.36)], .058, P["gear"], x=s * .098, bevel=.004), "chest")
        add(box("Ecusson", (s * .285, 0, 1.488), (.060, .046, .004), P["strap"], bevel=.001), "uarm" + k)

    # ---- Plate carrier ----
    add(box("Plaque avant", (0, .128, 1.265), (.275, .042, .300), P["gear"], bevel=.016, taper=.80), "chest")
    add(box("Plaque dos", (0, -.128, 1.265), (.280, .042, .310), P["gear"], bevel=.016, taper=.82), "chest")
    add(tube("Ceinture gilet", [((0, 0, 1.115), .182, .132), ((0, 0, 1.235), .190, .134)], P["gear"], count=24, bevel=.004, square=2.5), "chest")
    for i in range(4):
        add(box("Molle", (0, .1505, 1.16 + i * .032), (.245 - i * .008, .004, .012), P["strap"], bevel=0), "chest")
    for i in range(3):
        x = -.082 + i * .082
        add(box("Porte chargeur", (x, .172, 1.165), (.074, .044, .150), P["gear"], bevel=.008), "chest")
        add(box("Chargeur", (x, .172, 1.250), (.058, .026, .050), P["black"], bevel=.004), "chest")
        add(box("Rabat", (x, .1955, 1.190), (.030, .004, .080), P["strap"], bevel=.001), "chest")
    add(box("Pochette", (.038, .158, 1.350), (.125, .026, .070), P["gear"], bevel=.007), "chest")
    add(box("Radio", (-.165, .085, 1.300), (.052, .040, .120), P["black"], bevel=.006), "chest")
    add(rod("Antenne", (-.172, .080, 1.355), (-.182, .050, 1.600), .0042, P["black"], count=6, bevel=0), "chest")
    for i, x in enumerate((-.205, .205)):
        add(box("Poche cote", (x, -.030, 1.165), (.050, .110, .120), P["gear"], bevel=.010), "chest")
    # ---- Backpack ----
    add(box("Sac", (0, -.215, 1.270), (.250, .130, .360), P["gear"], bevel=.034, taper=.86), "chest")
    add(box("Poche sac", (0, -.292, 1.200), (.200, .050, .180), P["gear"], bevel=.018), "chest")
    for x in (-.075, .075):
        add(box("Sangle sac", (x, -.283, 1.330), (.022, .010, .230), P["strap"], bevel=.002, turn=(.14, 0, 0)), "chest")
    add(tube("Tapis", [((-.150, -.225, 1.075), .044, .044), ((.150, -.225, 1.075), .044, .044)], P["strap"], count=12, bevel=.006), "chest")
    # ---- Belt ----
    add(tube("Ceinturon", [((0, 0, .985), .180, .132), ((0, 0, 1.035), .178, .130)], P["strap"], count=24, bevel=.003), "hips")
    add(box("Boucle", (0, .134, 1.010), (.055, .012, .040), P["black"], bevel=.003), "hips")
    for x, y, w in ((-.155, .085, .060), (-.185, -.035, .080), (.125, -.115, .090), (-.090, -.130, .090), (.150, .090, .055)):
        add(box("Etui", (x, y, .985), (w, .055, .100), P["gear"], bevel=.010), "hips")
    add(box("Holster", (.205, .010, .800), (.036, .090, .170), P["black"], bevel=.010), "thighR")
    add(box("Crosse", (.212, -.030, .895), (.026, .060, .070), P["black"], bevel=.008, turn=(.3, 0, 0)), "thighR")
    for z in (.76, .83):
        add(tube("Sangle", [((.100, .002, z - .010), .101, .107), ((.100, .002, z + .010), .101, .107)], P["strap"], count=14), "thighR")

    # ---- Head ----
    add(tube("Cagoule", [((0, .000, 1.485), .068, .070), ((0, .006, 1.545), .063, .070), ((0, .020, 1.590), .066, .082), ((0, .020, 1.640), .076, .094), ((0, .008, 1.700), .080, .098), ((0, -.002, 1.760), .066, .080)], P["cloth"], count=18), "head")
    add(tube("Nez", [((0, .098, 1.628), .012, .010), ((0, .114, 1.622), .015, .011), ((0, .100, 1.660), .009, .008)], P["cloth"], count=8), "head")
    add(tube("Foulard", [((0, .004, 1.468), .098, .096), ((0, .008, 1.500), .092, .094), ((0, .010, 1.535), .076, .082)], P["strap"], count=18), "head")
    # Goggles
    v = []
    for z in (1.655, 1.708):
        for i in range(9):
            a = math.radians(-62 + i * 15.5)
            for r in (.088, .098):
                v.append((math.sin(a) * r * .92, .012 + math.cos(a) * r * 1.09, z))
    faces = []
    for i in range(8):
        a, b = i * 2, 18 + i * 2
        faces += [(a + 1, a + 3, b + 3, b + 1), (a, a + 2, b + 2, b), (a, a + 2, a + 3, a + 1), (b, b + 2, b + 3, b + 1)]
    faces += [(0, 1, 19, 18), (16, 17, 35, 34)]
    add(make("Lunettes", v, faces, P["lens"], bevel=.003), "head")
    add(tube("Bande lunettes", [((0, .004, 1.670), .083, .101), ((0, .004, 1.694), .083, .101)], P["black"], count=20), "head")
    # Helmet
    rings = []
    for z, a, b, y in ((1.690, .108, .128, -.006), (1.725, .112, .134, -.004), (1.770, .106, .126, -.004), (1.812, .085, .102, -.006), (1.838, .052, .063, -.008), (1.848, .018, .022, -.008)):
        rings.append(((0, y, z), a, b, (0, 0, 1)))
    add(tube("Casque", rings, P["gear"], count=22), "head")
    add(side("Visiere casque", [(.112, 1.728), (.142, 1.722), (.146, 1.732), (.120, 1.760)], .110, P["gear"], bevel=.004), "head")
    for s in (-1, 1):
        add(side("Rail casque", [(-.060, 1.712), (.050, 1.712), (.070, 1.735), (.040, 1.750), (-.050, 1.745)], .012, P["black"], x=s * .110, bevel=.003), "head")
        add(rod("Casque audio", (s * .078, -.004, 1.655), (s * .112, -.004, 1.655), .036, P["black"], count=14, bevel=.007), "head")
        add(side("Jugulaire", [(.030, 1.690), (.044, 1.690), (.074, 1.560), (.060, 1.552)], .006, P["strap"], x=s * .070, bevel=.001), "head")
    add(box("Fixation nuit", (0, .133, 1.772), (.040, .022, .044), P["black"], bevel=.005, turn=(-.25, 0, 0)), "head")
    add(rod("Lampe casque", (.118, .030, 1.730), (.118, .085, 1.730), .0105, P["black"], count=10), "head")
    add(box("Contrepoids", (0, -.138, 1.735), (.080, .030, .050), P["strap"], bevel=.007), "head")
    return parts


def skeleton(o):
    data = bpy.data.armatures.new("Os")
    a = bpy.data.objects.new("Os", data)
    bpy.context.collection.objects.link(a)
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.mode_set(mode="EDIT")
    for name, (h, t) in BONES.items():
        b = data.edit_bones.new(name)
        b.head, b.tail = h, t
    bpy.ops.object.mode_set(mode="OBJECT")
    o.parent = a
    o.modifiers.new("Os", "ARMATURE").object = a
    return a


def finish(name, folder, size):
    o = cuisson.merge(name)
    cuisson.unwrap(o)
    cuisson.single_material(o, cuisson.bake(o, size, f"{folder}/{name}.jpg", .8))
    return o


if __name__ == "__main__":
    what, folder = sys.argv[1:3]
    reset()
    if what == "bras":
        # First person: two forearms with their hands, left where they are in the spread pose.
        P = paints()
        parts = []
        for s, k in ((1, "R"), (-1, "L")):
            hand(s, P, "hand" + k, parts)
            parts.append(bind(fuse([sleeve(s, P)], "Manche" + k, .008, 2, 1500), "hand" + k))
            parts.append(bind(tube("Bracelet", [((s * .672, 0, 1.42), .044, .042), ((s * .690, 0, 1.42), .044, .042)], P["strap"], count=14), "hand" + k))
        parts.append(bind(box("Montre", (-.681, 0, 1.464), (.034, .038, .012), P["black"], bevel=.004), "handL"))
        o = finish("bras", folder, 1024)
        skeleton(o)
        print("bras triangles", triangles())
        cuisson.export(f"{folder}/bras.glb")
    else:
        soldier()
        o = finish("soldat", folder, 1024)
        a = skeleton(o)
        print("soldat triangles", triangles())
        cuisson.export(f"{folder}/soldat.glb")
        studio((1.5, 3.3, 1.75), (0, 0, 1.0), 45, f"{folder}/soldat.png", (700, 800), 24)
        bpy.context.scene.camera.location = (-1.6, -3.2, 1.7)
        bpy.context.scene.camera.rotation_euler = (Vector((0, 0, 1)) - Vector((-1.6, -3.2, 1.7))).to_track_quat("-Z", "Y").to_euler()
        bpy.context.scene.render.filepath = f"{folder}/soldat_dos.png"
        bpy.ops.render.render(write_still=True)
        k = o.modifiers.new("Loin", "DECIMATE")
        k.ratio = .14
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.modifier_move_to_index(modifier="Loin", index=0)
        o.data.materials[0].node_tree.nodes["Image Texture"].image.scale(256, 256)
        bpy.ops.object.modifier_apply(modifier="Loin")
        print("loin triangles", triangles())
        cuisson.export(f"{folder}/soldat_loin.glb")
