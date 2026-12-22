"""Braise 71: compact assault rifle of our own design. Its core heats up and glows through the vents."""
import math
from outils import box, material, rod, side, tube
import bpy


def build(parent=None):
    root = bpy.data.objects.new("Braise 71", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    steel = material("Acier", "2b2d31", .42, .85, wear=.0025, dirt=.12, scale=30)
    dark = material("Acier noir", "17181b", .5, .7, wear=.002, dirt=.1, scale=30)
    shell = material("Coque sable", "8f7150", .68, 0, wear=.003, dirt=.3, scale=22)
    rubber = material("Caoutchouc", "141416", .85, 0, dirt=.18, scale=40)
    teal = material("Turquoise", "12857d", .5, .1, wear=.002, dirt=.2, scale=30)
    ember = material("Braise", "ff4a08", glow=2.2)
    glass = material("Lentille", "27e0d0", glow=1.2)

    # Receiver
    side("Boitier haut", [(-.115, .008), (-.125, .040), (-.105, .058), (.150, .058), (.165, .046), (.165, .008)], .046, steel, root)
    side("Boitier bas", [(-.115, .010), (.165, .010), (.165, -.014), (.112, -.032), (.040, -.034), (.012, -.018), (-.070, -.018), (-.115, -.004)], .038, dark, root)
    side("Puits", [(.036, -.008), (.118, -.008), (.128, -.062), (.046, -.068)], .034, dark, root)
    side("Plaque droite", [(-.095, .016), (-.090, .046), (.010, .046), (.024, .030), (.018, .016)], .052, shell, root, bevel=.002)
    box("Fenetre", (.0232, .078, .034), (.004, .072, .020), dark, root, .001)
    box("Culasse", (.0245, .080, .034), (.003, .058, .012), steel, root, .001)
    for x in (-.0215, .0215):
        for y, z in ((-.098, .002), (.150, -.002), (.024, -.022)):
            rod("Vis", (x * .9, y, z), (x * 1.02, y, z), .0042, steel, root, 6, .0006)
    rod("Selecteur", (-.022, -.045, -.004), (-.0265, -.045, -.004), .007, dark, root, 14)
    box("Levier", (-.028, -.036, -.002), (.004, .024, .006), teal, root, .001, (.3, 0, 0))
    box("Armement", (-.030, .118, .046), (.022, .012, .010), dark, root, .002)

    # Trigger and grip
    side("Pontet", [(.030, -.028), (.036, -.028), (.030, -.062), (-.030, -.062), (-.044, -.020), (-.038, -.020), (-.027, -.056), (.026, -.056)], .012, dark, root, bevel=.0015)
    side("Detente", [(.004, -.018), (.012, -.018), (.008, -.036), (.012, -.048), (.006, -.049), (.000, -.036)], .007, teal, root, bevel=.001)
    side("Poignee", [(-.036, -.014), (-.084, -.014), (-.090, -.040), (-.116, -.112), (-.110, -.124), (-.072, -.128), (-.064, -.116), (-.046, -.050)], .032, rubber, root, bevel=.007)
    for i in range(5):
        y, z = -.062 - i * .0058, -.050 - i * .0140
        side("Relief", [(y - .032, z), (y - .030, z + .006), (y + .012, z + .004), (y + .010, z - .002)], .0345, dark, root, bevel=.001)

    # Curved magazine, with a window on the ember cells
    curve = [(.080 + .02 * t + .035 * t * t, -.055 - .135 * t) for t in (0, .2, .4, .6, .8, 1)]
    front = [(y + .031, z + .005) for y, z in curve]
    back = [(y - .031, z - .003) for y, z in curve]
    side("Chargeur", front + back[::-1], .025, shell, root, bevel=.004)
    for i in range(1, 5):
        (y, z) = curve[i]
        side("Nervure", [(y - .033, z - .002), (y + .033, z + .006), (y + .033, z), (y - .033, z - .008)], .0275, dark, root, bevel=.001)
        box("Cellule", (.0128, y - .004, z + .015), (.002, .020, .009), ember, root, .0008, (-.12, 0, 0))
        box("Cellule", (-.0128, y - .004, z + .015), (.002, .020, .009), ember, root, .0008, (-.12, 0, 0))
    y, z = curve[-1]
    side("Talon", [(y - .036, z + .004), (y + .036, z + .013), (y + .040, z - .002), (y - .034, z - .013)], .031, rubber, root, bevel=.003)

    # Handguard: two shells around the glowing core
    rod("Noyau", (0, .165, .030), (0, .385, .030), .0125, ember, root, 16, 0)
    side("Garde haut", [(.160, .040), (.160, .058), (.392, .056), (.402, .046), (.398, .038)], .044, shell, root, bevel=.004)
    side("Garde bas", [(.160, .020), (.160, -.012), (.180, -.020), (.380, -.012), (.400, .004), (.398, .021)], .044, shell, root, bevel=.004)
    for i in range(6):
        y = .172 + i * .043
        for x in (-.0165, .0165):
            side("Montant", [(y - .008, .018), (y + .004, .018), (y + .012, .042), (y, .042)], .009, dark, root, x, .001)
    box("Bague", (0, .404, .029), (.036, .012, .046), dark, root, .003)

    # Barrel and muzzle
    rod("Canon", (0, .40, .030), (0, .505, .030), .0088, steel, root)
    rod("Prise de gaz", (0, .425, .030), (0, .447, .030), .0135, dark, root, 8, .002)
    tube("Frein", [((0, .490, .030), .013, .013, (0, 1, 0)), ((0, .500, .030), .0155, .0155, (0, 1, 0)), ((0, .552, .030), .0155, .0155, (0, 1, 0)), ((0, .560, .030), .012, .012, (0, 1, 0))], dark, root, 8, .0015, square=2)
    rod("Bouche", (0, .555, .030), (0, .5605, .030), .0065, rubber, root, 16, 0)
    for i in range(3):
        for x in (-1, 1):
            box("Event", (x * .0145, .510 + i * .014, .030), (.004, .006, .017), ember if i == 0 else rubber, root, .0008)

    # Stock
    rod("Tube crosse", (0, -.115, .030), (0, -.235, .030), .0135, dark, root)
    side("Crosse haut", [(-.150, .014), (-.150, .048), (-.170, .054), (-.292, .050), (-.300, .040), (-.300, .016), (-.200, .006)], .034, shell, root, bevel=.005)
    side("Crosse bas", [(-.180, .010), (-.206, .008), (-.292, -.058), (-.290, -.082), (-.276, -.082)], .020, dark, root, bevel=.003)
    side("Plaque de couche", [(-.296, .052), (-.314, .050), (-.316, -.090), (-.296, -.092), (-.288, -.060), (-.292, .010)], .033, rubber, root, bevel=.005)
    box("Bande", (0, -.236, .0515), (.018, .070, .004), teal, root, .0015)

    # Rail and sight
    box("Rail", (0, .130, .0610), (.020, .480, .006), dark, root, .001)
    for i in range(23):
        box("Dent", (0, -.098 + i * .0207, .0660), (.0215, .0105, .0055), dark, root, .0008)
    side("Pied viseur", [(.012, .068), (.070, .068), (.064, .082), (.018, .082)], .026, steel, root, bevel=.002)
    for x in (-.0195, .0195):
        side("Joue viseur", [(.012, .078), (.070, .078), (.072, .112), (.058, .121), (.024, .119), (.014, .108)], .0045, steel, root, x, .0015)
    side("Toit viseur", [(.022, .1165), (.026, .122), (.058, .1235), (.070, .1155), (.058, .117)], .043, steel, root, bevel=.0015)
    box("Verre", (0, .060, .100), (.0345, .0015, .032), glass_plate(), root, 0)
    box("Point", (0, .0588, .100), (.0018, .001, .0018), ember, root, 0)
    box("Reglage", (.0245, .040, .092), (.006, .014, .010), teal, root, .0015)
    side("Guidon", [(.372, .068), (.392, .068), (.386, .092), (.379, .092)], .005, steel, root, bevel=.001)

    # Front grip and lamp
    side("Poignee avant", [(.262, -.014), (.306, -.012), (.296, -.030), (.284, -.088), (.258, -.090), (.262, -.040)], .025, rubber, root, bevel=.006)
    rod("Lampe", (.031, .300, .032), (.031, .372, .032), .0105, dark, root)
    rod("Tete lampe", (.031, .366, .032), (.031, .392, .032), .0125, steel, root, 20, .0015, .0145)
    rod("Verre lampe", (.031, .391, .032), (.031, .393, .032), .0115, glass, root, 20, 0)
    box("Fixation", (.024, .335, .036), (.012, .024, .016), dark, root, .002)
    return root


def glass_plate():
    m = material("Verre teinte", "9fe8e0", .03)
    n = m.node_tree.nodes["Principled BSDF"]
    for link in list(n.inputs["Base Color"].links) + list(n.inputs["Roughness"].links):
        m.node_tree.links.remove(link)
    n.inputs["Roughness"].default_value = .02
    n.inputs["Alpha"].default_value = .14
    return m
