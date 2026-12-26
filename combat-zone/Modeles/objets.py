"""Street and house objects.
python objets.py libre <source.gltf> <name> <triangles> <w> <h> <d> <folder>: lightens a free model and fits it to its collision box.
python objets.py voiture|fourgon|boutique|avion|parachute|banc|poubelle|clim|borne <folder>: our own models."""
import math
import sys
import bpy
from mathutils import Vector
import cuisson
from outils import box, make, material, reset, rod, side, studio, triangles, tube


def free_model(source, name, count, w, h, d, folder):
    bpy.ops.import_scene.gltf(filepath=source)
    o = cuisson.merge(name)
    for v in list(o.data.uv_layers)[1:]:
        o.data.uv_layers.remove(v)
    k = o.modifiers.new("Alleger", "DECIMATE")
    k.ratio = min(1, count / triangles())
    bpy.ops.object.convert(target="MESH")
    lo = Vector([min(v.co[i] for v in o.data.vertices) for i in range(3)])
    hi = Vector([max(v.co[i] for v in o.data.vertices) for i in range(3)])
    size = hi - lo
    # Longest side along the longest side of the box.
    if (size.x > size.y) != (w > d) and abs(size.x - size.y) > .05 * size.x:
        for v in o.data.vertices:
            v.co.x, v.co.y = -v.co.y, v.co.x
        lo.x, lo.y, hi.x, hi.y = -hi.y, lo.x, -lo.y, hi.x
        size = hi - lo
    for v in o.data.vertices:
        v.co = Vector(((v.co.x - (lo.x + hi.x) / 2) * w / size.x, (v.co.y - (lo.y + hi.y) / 2) * d / size.y, (v.co.z - lo.z) * h / size.z))
    print(name, "taille d'origine", [round(x, 2) for x in size], "triangles", triangles(), "matieres", len(o.data.materials))
    images = []
    for m in list(o.data.materials):
        out = m.node_tree.nodes.get("Principled BSDF") or next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        links = out.inputs["Base Color"].links
        node = links[0].from_node if links else None
        while node and node.type != "TEX_IMAGE":
            before = [l.from_node for i in node.inputs for l in i.links]
            node = next((b for b in before if b.type == "TEX_IMAGE"), before[0] if before else None)
        images.append(node.image if node else None)
        for i in list(m.node_tree.links):
            m.node_tree.links.remove(i)
        surface = next(n for n in m.node_tree.nodes if n.type == "OUTPUT_MATERIAL")
        m.node_tree.links.new(out.outputs[0], surface.inputs[0])
        if node:
            m.node_tree.links.new(node.outputs[0], out.inputs["Base Color"])
    for i in set(filter(None, images)):
        i.scale(512, 512)
    cuisson.export(f"{folder}/{name}.glb", 72)


def wheels(points, radius, width, tyre, rim):
    for x, y in points:
        s = 1 if x > 0 else -1
        rod("Pneu", (x - s * width, y, radius), (x, y, radius), radius, tyre, count=20, bevel=.02)
        rod("Jante", (x - s * .02, y, radius), (x + s * .006, y, radius), radius * .64, rim, count=14, bevel=.012)
        for i in range(5):
            a = i * 2 * math.pi / 5
            box("Rayon", (x + s * .004, y + math.cos(a) * radius * .34, radius + math.sin(a) * radius * .34), (.014, .035, radius * .5), rim, bevel=.004, turn=(math.pi / 2 - a, 0, 0))


def car():
    paint = material("Peinture", "b9bcc0", .35, 0, dirt=.35, scale=3)
    glass = material("Vitre", "11161b", .1, 0, dirt=.15, scale=4)
    dark = material("Plastique", "17181a", .8, 0, dirt=.3, scale=10)
    chrome = material("Alu", "8b8e92", .35, 0, dirt=.3, scale=14)
    red = material("Feu", "7a1210", .3, 0, dirt=.1)
    white = material("Phare", "d8dcd6", .2, 0, dirt=.1)
    # Lower body, then the cabin made of glass with roof and pillars on top.
    outline = [(-2.08, .42), (-2.10, .74), (-2.02, .90), (-1.35, .95), (.62, .95), (1.55, .84), (1.98, .72), (2.09, .56), (2.07, .36), (1.78, .26), (-1.85, .26)]
    side("Caisse", outline, 1.76, paint, bevel=.07)
    side("Vitres", [(-1.62, .93), (-1.18, 1.36), (.02, 1.385), (.92, .92)], 1.50, glass, bevel=.05)
    side("Toit", [(-1.24, 1.34), (-1.14, 1.405), (-.02, 1.425), (.10, 1.36), (.0, 1.345), (-1.1, 1.33)], 1.44, paint, bevel=.03)
    for s in (-1, 1):
        for y0, z0, y1, z1 in ((.88, .93, .04, 1.385), (-1.60, .93, -1.18, 1.36), (-.32, .93, -.36, 1.39)):
            rod("Montant", (s * .755, y0, z0), (s * .715, y1, z1), .034, paint, count=6, bevel=0)
        box("Retro", (s * .94, .62, 1.00), (.17, .09, .12), paint, bevel=.03)
        for y in (.10, -.74):
            box("Poignee", (s * .885, y, .82), (.02, .15, .03), chrome, bevel=.006)
        for y in (.72, -.33, -1.12):
            box("Joint", (s * .882, y, .60), (.004, .012, .56), dark, bevel=0)
        box("Bas de caisse", (s * .86, -.05, .30), (.08, 2.1, .10), dark, bevel=.02)
        box("Phare", (s * .62, 1.985, .66), (.36, .10, .12), white, bevel=.025, turn=(-.5, 0, 0))
        box("Feu", (s * .66, -2.065, .74), (.36, .06, .14), red, bevel=.02)
        for y in (1.28, -1.28):
            tube("Aile", [((s * .80, y, .34), .40, .40, (1, 0, 0)), ((s * .885, y, .34), .40, .40, (1, 0, 0))], dark, count=20)
    box("Calandre", (0, 2.075, .56), (.80, .05, .13), dark, bevel=.02)
    box("Pare-choc", (0, 2.06, .36), (1.62, .10, .14), dark, bevel=.035)
    box("Pare-choc", (0, -2.07, .40), (1.62, .10, .18), dark, bevel=.035)
    for y in (2.118, -2.122):
        box("Plaque", (0, y, .44), (.50, .012, .11), white, bevel=.004)
    wheels([(s * .90, y) for s in (-1, 1) for y in (1.28, -1.28)], .335, .22, dark, chrome)


def van():
    paint = material("Peinture", "c4c6c4", .4, 0, dirt=.4, scale=3)
    glass = material("Vitre", "11161b", .1, 0, dirt=.15, scale=4)
    dark = material("Plastique", "17181a", .8, 0, dirt=.3, scale=10)
    chrome = material("Alu", "8b8e92", .35, 0, dirt=.3, scale=14)
    red = material("Feu", "7a1210", .3, 0, dirt=.1)
    white = material("Phare", "d8dcd6", .2, 0, dirt=.1)
    side("Caisse", [(-2.28, .34), (-2.28, 2.00), (-2.20, 2.08), (.86, 2.08), (1.10, 2.00), (1.62, 1.22), (2.18, 1.02), (2.28, .80), (2.28, .34)], 1.90, paint, bevel=.07)
    side("Pare-brise", [(1.12, 1.93), (1.17, 1.95), (1.66, 1.22), (1.60, 1.20)], 1.62, glass, bevel=.01)
    for s in (-1, 1):
        side("Vitre porte", [(.30, 1.26), (.30, 1.86), (.98, 1.86), (1.42, 1.26)], .03, glass, x=s * .945, bevel=.008)
        for y in (.20, -.95, 1.46):
            box("Joint", (s * .951, y, 1.15), (.004, .014, 1.35), dark, bevel=0)
        box("Rail", (s * .952, -1.2, 1.18), (.012, 1.9, .05), dark, bevel=.004)
        box("Retro", (s * 1.04, 1.32, 1.40), (.18, .10, .26), dark, bevel=.03)
        box("Phare", (s * .72, 2.235, .86), (.34, .10, .20), white, bevel=.03)
        box("Feu", (s * .86, -2.285, 1.0), (.14, .04, .44), red, bevel=.015)
        box("Vitre arriere", (s * .42, -2.285, 1.62), (.66, .02, .46), glass, bevel=.01)
        for y in (1.42, -1.42):
            tube("Aile", [((s * .86, y, .38), .44, .44, (1, 0, 0)), ((s * .956, y, .38), .44, .44, (1, 0, 0))], dark, count=20)
    box("Joint", (0, -2.283, 1.2), (.016, .01, 1.6), dark, bevel=0)
    box("Calandre", (0, 2.275, .84), (.96, .04, .20), dark, bevel=.02)
    for y in (2.27, -2.28):
        box("Pare-choc", (0, y, .44), (1.86, .14, .24), dark, bevel=.04)
    wheels([(s * .965, y) for s in (-1, 1) for y in (1.42, -1.42)], .37, .25, dark, chrome)


def shop():
    """Supply station: a steel cabinet with a screen and an awning."""
    steel = material("Tole kaki", "4b5140", .6, 0, wear=.004, dirt=.35, scale=6)
    dark = material("Noir", "1a1b1c", .7, 0, wear=.003, dirt=.2, scale=20)
    screen = material("Ecran", "d8a020", .3, 0, dirt=0)
    yellow = material("Jaune", "c98a12", .6, 0, wear=.004, dirt=.35, scale=8)
    box("Socle", (0, 0, .06), (2.5, 1.1, .12), dark, bevel=.01)
    box("Armoire", (0, -.10, 1.05), (2.4, .86, 1.86), steel, bevel=.02)
    box("Auvent", (0, .20, 2.16), (2.6, 1.20, .10), yellow, bevel=.015, turn=(-.10, 0, 0))
    box("Bandeau", (0, .345, 1.86), (2.2, .04, .24), dark, bevel=.008)
    box("Ecran", (-.62, .345, 1.32), (.80, .05, .56), dark, bevel=.015)
    box("Image", (-.62, .372, 1.32), (.70, .01, .46), screen, bevel=0)
    for i in range(3):
        box("Tiroir", (.52, .345, .52 + i * .42), (1.10, .05, .36), steel, bevel=.012)
        box("Poignee", (.52, .385, .52 + i * .42), (.40, .03, .04), dark, bevel=.008)
    box("Comptoir", (0, .44, .98), (2.4, .22, .05), dark, bevel=.01)
    for i in range(7):
        box("Bande", (-1.05 + i * .35, .336, .20), (.17, .02, .12), yellow, bevel=0, turn=(0, .5, 0))
    for x in (-1.24, 1.24):
        rod("Pied", (x, .62, .1), (x, .62, 2.06), .03, dark, count=10)


def bench():
    wood = material("Bois banc", "6e4c2e", .7, 0, wear=.003, dirt=.35, scale=12)
    iron = material("Fonte", "1f2422", .6, 0, dirt=.3, scale=20)
    for i in range(4):
        box("Latte", (0, -.20 + i * .125, .45), (1.8, .10, .035), wood, bevel=.006)
    for i in range(3):
        box("Dossier", (0, -.29 - i * .03, .56 + i * .11), (1.8, .03, .085), wood, bevel=.006, turn=(.26, 0, 0))
    for x in (-.74, .74):
        side("Pied", [(.24, 0), (.18, 0), (.15, .40), (-.22, .40), (-.27, 0), (-.33, 0), (-.29, .46), (-.39, .82), (-.35, .82), (-.24, .43), (.21, .43)], .05, iron, x=x, bevel=.004)


def bin_():
    steel = material("Poubelle", "3f4b45", .6, 0, wear=.004, dirt=.4, scale=8)
    dark = material("Noir", "17181a", .8, 0, dirt=.2)
    rod("Corps", (0, 0, .04), (0, 0, .80), .26, steel, count=18, bevel=.01, end=.29)
    for i in range(9):
        a = i * 2 * math.pi / 9
        box("Nervure", (math.cos(a) * .279, math.sin(a) * .279, .42), (.02, .03, .66), steel, bevel=.004, turn=(0, 0, a))
    tube("Couvercle", [((0, 0, .80), .30, .30), ((0, 0, .86), .29, .29), ((0, 0, .94), .16, .16)], steel, count=18)
    box("Fente", (0, .26, .865), (.30, .09, .07), dark, bevel=.01)


def cooler():
    paint = material("Tole claire", "b4b6b0", .6, 0, dirt=.4, scale=6)
    dark = material("Noir", "17181a", .8, 0, dirt=.2)
    box("Caisson", (0, 0, .42), (.90, .44, .72), paint, bevel=.015)
    rod("Grille", (-.14, .20, .44), (-.14, .232, .44), .29, dark, count=22)
    for i in range(6):
        a = i * math.pi / 6
        box("Barre", (-.14, .236, .44), (.55, .008, .012), paint, bevel=0, turn=(0, a, 0))
    for i in range(7):
        box("Ouie", (.31, .222, .20 + i * .075), (.18, .012, .035), dark, bevel=0)
    for x in (-.34, .34):
        box("Patte", (x, 0, .03), (.06, .46, .06), dark, bevel=.004)


def hydrant():
    red = material("Rouge borne", "a3271c", .5, 0, wear=.004, dirt=.35, scale=14)
    tube("Corps", [((0, 0, 0), .16, .16), ((0, 0, .05), .16, .16), ((0, 0, .06), .11, .11), ((0, 0, .55), .10, .10), ((0, 0, .57), .14, .14), ((0, 0, .62), .14, .14), ((0, 0, .72), .10, .10), ((0, 0, .77), .035, .035), ((0, 0, .81), .035, .035)], red, count=16, smooth=False, bevel=.006)
    for d in ((1, 0), (-1, 0), (0, 1)):
        rod("Prise", (d[0] * .08, d[1] * .08, .43), (d[0] * .165, d[1] * .165, .43), .055, red, count=12, bevel=.008)


def plane():
    skin = material("Avion", "6c7376", .5, 0, dirt=.3, scale=.6)
    dark = material("Avion sombre", "2a2d30", .6, 0, dirt=.2, scale=1)
    glass = material("Vitre", "11161b", .1, 0, dirt=.1)
    tube("Fuselage", [((0, 14.2, -.3), .25, .25), ((0, 13.4, -.2), 1.0, .95), ((0, 11.5, .1), 1.75, 1.75), ((0, 8, .2), 2.0, 2.05), ((0, -4, .2), 2.0, 2.05), ((0, -9, 1.0), 1.4, 1.3), ((0, -14, 2.0), .35, .45)], skin, count=24)
    side("Cockpit", [(12.8, .9), (11.6, 1.7), (11.0, 1.75), (11.4, .85)], 2.4, glass, bevel=.1)
    for s in (-1, 1):
        make("Aile", [(s * 1.6, 4.2, 2.0), (s * 20, 2.4, 2.4), (s * 20, .6, 2.4), (s * 1.6, -.6, 2.0), (s * 1.6, 4.2, 2.5), (s * 20, 2.4, 2.55), (s * 20, .6, 2.55), (s * 1.6, -.6, 2.5)],
             [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], skin, bevel=.08)
        make("Plan", [(s * .3, -11.4, 2.3), (s * 7, -12.6, 2.5), (s * 7, -13.8, 2.5), (s * .3, -14, 2.3), (s * .3, -11.4, 2.55), (s * 7, -12.6, 2.6), (s * 7, -13.8, 2.6), (s * .3, -14, 2.55)],
             [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], skin, bevel=.04)
        for x in (6, 12):
            tube("Moteur", [((s * x, 5.6, 1.75), .28, .28), ((s * x, 5.0, 1.75), .62, .66), ((s * x, 1.0, 1.9), .50, .55), ((s * x, -.4, 2.0), .15, .2)], dark, count=14)
            for i in range(4):
                a = i * math.pi / 2 + x
                box("Pale", (s * x + math.cos(a) * 1.0, 5.45, 1.75 + math.sin(a) * 1.0), (1.9, .05, .22), dark, bevel=0, turn=(0, -a, 0))
        tube("Train", [((s * 2.0, 3.5, -1.2), .3, .3), ((s * 2.0, 2.8, -1.3), .6, .6), ((s * 2.0, -2.2, -1.3), .6, .6), ((s * 2.0, -3.2, -1.1), .2, .2)], skin, count=12)
    side("Derive", [(-10.2, 2.0), (-13.0, 6.6), (-14.6, 6.6), (-14.2, 2.0)], .30, skin, bevel=.05)


def parachute():
    """Square canopy above the head, with its lines. The origin is the harness."""
    colors = [material("Toile " + c, c, .9, 0, dirt=.2, scale=2) for c in ("55583f", "7c7355")]
    line = material("Suspente", "202020", .9, 0, dirt=0)
    n = 9
    for i in range(n):
        v = []
        for k in (i, i + 1):
            a = (k / n - .5) * 1.5
            x, z = math.sin(a) * 3.9, 2.2 + math.cos(a) * 3.0
            v += [(x, 1.15, z), (x, -1.15, z - .12), (x, 1.05, z + .26), (x, .2, z + .36), (x, -1.15, z - .06)]
        make("Caisson", v, [(0, 1, 6, 5), (2, 3, 8, 7), (3, 4, 9, 8), (1, 4, 9, 6), (0, 2, 7, 5), (0, 1, 4, 3, 2), (5, 6, 9, 8, 7)], colors[i % 2], smooth=False)
    for i in range(0, n + 1, 3):
        a = (i / n - .5) * 1.5
        for y in (1.0, -1.0):
            s = -1 if a < 0 else 1
            rod("Suspente", (s * .20, 0, .1), (math.sin(a) * 3.9, y, 2.2 + math.cos(a) * 3.0), .012, line, count=4, bevel=0)


if __name__ == "__main__":
    reset()
    if sys.argv[1] == "libre":
        name, folder = sys.argv[3], sys.argv[8]
        free_model(sys.argv[2], name, int(sys.argv[4]), *map(float, sys.argv[5:8]), folder)
    else:
        name, folder = sys.argv[1:3]
        {"voiture": car, "fourgon": van, "boutique": shop, "avion": plane, "parachute": parachute, "banc": bench, "poubelle": bin_, "clim": cooler, "borne": hydrant}[name]()
        o = cuisson.merge(name)
        cuisson.unwrap(o)
        cuisson.single_material(o, cuisson.bake(o, 512, f"{folder}/{name}.jpg", .7, 12))
        print(name, "triangles", triangles())
        cuisson.export(f"{folder}/{name}.glb", 80)
    r = max(o.dimensions) if name in ("avion", "parachute") else max(bpy.context.view_layer.objects.active.dimensions)
    top = bpy.context.view_layer.objects.active.dimensions.z
    z = 4 if name == "parachute" else top / 2
    studio((r * 1.2, r * 1.5, z + r * .7), (0, 0, z), 45, f"{folder}/{name}.png", (400, 300), 12)
