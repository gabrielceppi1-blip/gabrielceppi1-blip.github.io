"""Desert fighter of our own design: sealed helmet with a neon visor, plates, scarf, short cape."""
import math
import bpy
from mathutils import Matrix, Vector
from outils import box, make, material, reach, rod, side, tube
import braise71


def build(accent="1b6f6a", glow="27f0dc"):
    root = bpy.data.objects.new("Soldat", None)
    bpy.context.collection.objects.link(root)
    cloth = material("Tissu", "5d4d3c", .92, 0, dirt=.35, scale=9, folds=.75)
    under = material("Sous-couche", "26262a", .9, 0, dirt=.2, scale=12, folds=.4)
    plate = material("Plaque " + accent, accent, .5, .15, wear=.006, dirt=.35, scale=9)
    armor = material("Blindage", "33353a", .5, .5, wear=.005, dirt=.25, scale=10)
    leather = material("Cuir", "3a2a20", .75, 0, wear=.004, dirt=.3, scale=16)
    scarf = material("Echarpe", "9c4522", .95, 0, dirt=.3, scale=8, folds=.8)
    light = material("Neon " + glow, glow, glow=5)

    def limb(name, a, b, radii, mat, flat=1., **k):
        a, b = Vector(a), Vector(b)
        n = len(radii) - 1
        return tube(name, [(a.lerp(b, i / n), r, r * flat, b - a) for i, r in enumerate(radii)], mat, root, 14, subdivide=1, **k)

    def shell(name, a, b, start, end, width, depth, mat, forward, arc=1.9, thick=.014, lift=1.):
        """Curved plate around a limb, facing one direction."""
        a, b = Vector(a), Vector(b)
        d = (b - a).normalized()
        f = Vector(forward)
        f = (f - d * f.dot(d)).normalized()
        s = d.cross(f)
        rows, cols, v = 5, 7, []
        for layer in (0, 1):
            for i in range(rows):
                t = i / (rows - 1)
                p = a.lerp(b, start + (end - start) * t)
                pinch = 1 - .28 * abs(2 * t - 1) ** 3
                for j in range(cols):
                    angle = (j / (cols - 1) - .5) * arc * pinch
                    v.append(p + (f * math.cos(angle) * (depth + layer * thick) + s * math.sin(angle) * (width + layer * thick)) * lift)
        faces, n = [], rows * cols
        for layer in (0, 1):
            faces += [tuple(layer * n + q for q in (i * cols + j, i * cols + j + 1, (i + 1) * cols + j + 1, (i + 1) * cols + j)) for i in range(rows - 1) for j in range(cols - 1)]
        rim = [j for j in range(cols)] + [i * cols + cols - 1 for i in range(1, rows)] + [(rows - 1) * cols + j for j in range(cols - 2, -1, -1)] + [i * cols for i in range(rows - 2, 0, -1)]
        faces += [(rim[i], rim[(i + 1) % len(rim)], n + rim[(i + 1) % len(rim)], n + rim[i]) for i in range(len(rim))]
        return make(name, v, faces, mat, root, .004)

    # ---------- Legs ----------
    feet = {-1: Vector((-.150, .170, .095)), 1: Vector((.165, -.130, .095))}
    for s in (-1, 1):
        hip = Vector((s * .098, 0, .930))
        ankle = feet[s]
        knee = reach(hip, ankle, .435, .425, hip + Vector((s * .25, 1, -.3)))
        out = Vector((s, 0, 0))
        limb("Cuisse", hip + Vector((0, 0, .04)), knee, [.096, .102, .092, .078, .069, .062], cloth, 1.06)
        limb("Mollet", knee - (ankle - knee) * .06, ankle, [.060, .066, .069, .060, .052, .050], cloth, 1.05)
        # Folds where the trousers enter the boots
        for k, r in ((.70, .066), (.76, .070)):
            limb("Pli", knee.lerp(ankle, k), knee.lerp(ankle, k + .07), [.050, r, .050], cloth)
        shell("Genouillere", knee + (hip - knee) * .20, knee + (ankle - knee) * .22, 0, 1, .070, .082, plate, (s * .15, 1, 0), 2.0)
        limb("Sangle genou", knee + (hip - knee) * .10, knee + (hip - knee) * .15, [.073, .073], leather)
        shell("Tibia", knee, ankle, .30, .80, .062, .076, armor, (s * .1, 1, 0), 1.9)
        shell("Cuissard", hip, knee, .22, .72, .103, .104, armor, (s, .35, 0), 1.7)
        # Boot
        turn = Matrix.Rotation(-s * .22, 3, "Z")
        at = lambda y, z, x=0: ankle + turn @ Vector((x, y, z - .095))
        fwd = turn @ Vector((0, 1, 0))
        limb("Tige", at(-.005, .235), at(-.012, .085), [.060, .057, .055, .058], leather, 1.12)
        tube("Botte", [(at(-.085, .050), .034, .034, fwd), (at(-.055, .058), .047, .050, fwd), (at(.010, .064), .050, .056, fwd), (at(.075, .048), .052, .040, fwd), (at(.135, .040), .048, .031, fwd), (at(.172, .034), .030, .022, fwd)], leather, root, 14, subdivide=1, square=2.6)
        tube("Semelle", [(at(-.095, .013), .038, .013, fwd), (at(-.04, .013), .047, .013, fwd), (at(.08, .013), .056, .013, fwd), (at(.14, .013), .050, .013, fwd), (at(.182, .016), .028, .011, fwd)], under, root, 14, square=5)
        for z, y in ((.105, .040), (.140, .034), (.175, .036)):
            box("Laniere", at(y, z), (.075, .030, .012), under, root, .003, (0, 0, -s * .22))
    limb("Holster", (.205, .000, .800), (.222, .008, .640), [.036, .040, .030], leather, 1.4)
    box("Crosse pistolet", (.215, -.020, .835), (.026, .046, .070), under, root, .006, (.3, 0, 0))

    # ---------- Torso ----------
    up = (0, 0, 1)
    tube("Buste", [((0, 0, .860), .112, .098, up), ((0, 0, .930), .160, .112, up), ((0, 0, 1.010), .152, .106, up), ((0, .004, 1.100), .146, .102, up), ((0, .008, 1.220), .166, .114, up), ((0, .006, 1.340), .182, .118, up), ((0, -.002, 1.430), .172, .100, up), ((0, -.010, 1.485), .104, .074, up), ((0, -.004, 1.530), .066, .064, up)], cloth, root, 20, subdivide=1, square=2.3)
    limb("Cou", (0, -.006, 1.48), (0, .010, 1.60), [.068, .062, .060], under)
    # Front and back plates
    side_points = [(-.125, 1.115), (-.150, 1.20), (-.145, 1.33), (-.092, 1.420), (.092, 1.420), (.145, 1.33), (.150, 1.20), (.125, 1.115)]
    for sign, name in ((1, "Plastron"), (-1, "Dossier")):
        inner, outer = [], []
        for x, z in side_points:
            bend = .118 - .9 * x * x - (.030 if z > 1.4 else 0)
            inner.append(Vector((x, sign * bend + .004, z)))
            outer.append(Vector((x * .93, sign * (bend + .042) + .004, 1.265 + (z - 1.265) * .94)))
        n = len(inner)
        middle = [Vector((0, sign * .172 + .004, 1.17)), Vector((0, sign * .166 + .004, 1.36))]
        v = inner + outer + middle
        a, b = 2 * n, 2 * n + 1
        o = [n + i for i in range(n)]
        faces = [tuple(range(n)), (o[0], o[1], a), (o[1], o[2], b, a), (o[2], o[3], b), (o[3], o[4], b), (o[4], o[5], b), (o[5], o[6], a, b), (o[6], o[7], a), (o[7], o[0], a)]
        faces += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        make(name, v, faces, plate if sign > 0 else armor, root, .007, segments=3)
    for i, z in enumerate((1.045, .995)):
        shell("Abdomen", (0, .004, 1.10), (0, .004, .93), .12 + i * .30, .40 + i * .30, .158 + i * .004, .118 + i * .004, armor, (0, 1, 0), 2.3)
    box("Voyant", (-.070, .163, 1.335), (.050, .010, .010), light, root, .002, (-.12, 0, .16))
    box("Plaque nom", (.066, .166, 1.330), (.056, .008, .024), armor, root, .002, (-.12, 0, -.16))
    for s in (-1, 1):
        # Shoulder straps
        tube("Bretelle", [((s * .098, .112, 1.395), .027, .010, (0, -.3, 1)), ((s * .104, .062, 1.470), .027, .010, (0, -1, .6)), ((s * .106, -.010, 1.488), .027, .010, (0, -1, 0)), ((s * .104, -.080, 1.455), .027, .010, (0, -1, -.6)), ((s * .098, -.112, 1.390), .027, .010, (0, -.3, -1))], leather, root, 10, square=5)
    # Belt and pouches
    tube("Ceinture", [((0, 0, .925), .172, .124, up), ((0, 0, .972), .168, .121, up)], leather, root, 24, .004, square=2.3)
    box("Boucle", (0, .126, .949), (.056, .014, .040), armor, root, .004)
    for x, y, a in ((-.105, .104, .45), (-.160, .040, 1.15), (.105, .104, -.45), (-.145, -.070, 2.1), (.080, -.118, 3.0), (-.040, -.126, 3.2)):
        box("Poche", (x * 1.10, y * 1.16, .930), (.066, .040, .088), cloth, root, .009, (0, 0, a))
        box("Rabat", (x * 1.12, y * 1.19, .962), (.070, .044, .032), leather, root, .007, (0, 0, a))
    for i in range(3):
        x = -.052 + i * .052
        box("Chargeur plastron", (x, .172, 1.140), (.042, .030, .096), under, root, .006, (.05, 0, 0))
        box("Rabat chargeur", (x, .178, 1.172), (.045, .034, .030), leather, root, .005, (.05, 0, 0))
    # Back pack with an antenna
    box("Sac", (0, -.215, 1.270), (.230, .110, .270), cloth, root, .028)
    box("Rabat sac", (0, -.222, 1.385), (.236, .118, .060), leather, root, .020)
    box("Batterie", (0, -.278, 1.250), (.110, .032, .130), armor, root, .008)
    box("Voyant sac", (0, -.296, 1.285), (.070, .006, .008), light, root, .001)
    rod("Rouleau", (-.135, -.225, 1.115), (.135, -.225, 1.115), .044, scarf, root, 18, .008)
    rod("Antenne", (.092, -.245, 1.39), (.105, -.262, 1.78), .0045, under, root, 8, 0, .002)
    rod("Bout antenne", (.105, -.262, 1.775), (.1055, -.2626, 1.79), .005, light, root, 8, 0)

    # Scarf: two thick rolls and a hanging end
    for z, r, w, tilt in ((1.500, .034, .098, .10), (1.538, .030, .086, -.08)):
        ring = []
        for k in range(17):
            t = 2 * math.pi * k / 16
            p = Vector((math.cos(t) * w, math.sin(t) * w * .95 + .006, z + math.sin(t + tilt * 9) * tilt * .10 - .018 * max(0, math.sin(t))))
            wave = 1 + .10 * math.sin(5 * t + z * 40)
            ring.append((p, r * wave, r * 1.05 * wave, (-math.sin(t), math.cos(t) * .95, 0)))
        tube("Echarpe", ring, scarf, root, 10, subdivide=1)
    v, faces, cols = [], [], 7
    for i in range(9):
        t = i / 8
        for j in range(cols):
            x = -.075 + (j / (cols - 1) - .5) * (.075 + .055 * t)
            v.append(Vector((x - .035 * t, .118 + .055 * min(1, t * 3) + .010 * math.sin(j * 1.9 + t * 3) - .02 * t, 1.500 - .235 * t + .012 * math.sin(j * 1.3))))
    faces = [(i * cols + j, i * cols + j + 1, (i + 1) * cols + j + 1, (i + 1) * cols + j) for i in range(8) for j in range(cols - 1)]
    o = make("Pan echarpe", v, faces, scarf, root, smooth=True)
    o.modifiers.new("Epaisseur", "SOLIDIFY").thickness = .006
    o.modifiers.new("Lisse", "SUBSURF").render_levels = 1

    # ---------- Head ----------
    h = Vector((0, .026, 1.648))
    p = lambda x, y, z: h + Vector((x, y, z))
    tube("Casque", [(p(0, -.012, -.075), .070, .082, up), (p(0, -.012, -.045), .094, .112, up), (p(0, -.010, 0), .104, .124, up), (p(0, -.012, .050), .101, .121, up), (p(0, -.016, .090), .082, .100, up), (p(0, -.018, .116), .048, .060, up), (p(0, -.018, .124), .014, .018, up)], armor, root, 20, subdivide=1, square=2.35)
    # Coloured shell on top, open over the visor
    v, cols, rows = [], 13, 7
    for layer in (0, 1):
        for i in range(rows):
            a = -.15 + 1.62 * i / (rows - 1)
            for j in range(cols):
                b = math.pi * (j / (cols - 1)) * 1.24 - math.pi * .62
                k = 1.055 + layer * .075
                c = max(0, math.cos(a)) ** .75
                v.append(p(math.sin(b) * .104 * c * k, -.012 - math.cos(b) * .124 * c * k, math.sin(a) * .122 * k + .004))
    n = rows * cols
    faces = [tuple(l * n + q for q in (i * cols + j, i * cols + j + 1, (i + 1) * cols + j + 1, (i + 1) * cols + j)) for l in (0, 1) for i in range(rows - 1) for j in range(cols - 1)]
    rim = list(range(cols)) + [i * cols + cols - 1 for i in range(1, rows)] + [(rows - 1) * cols + j for j in range(cols - 2, -1, -1)] + [i * cols for i in range(rows - 2, 0, -1)]
    faces += [(rim[i], rim[(i + 1) % len(rim)], n + rim[(i + 1) % len(rim)], n + rim[i]) for i in range(len(rim))]
    make("Coque casque", v, faces, plate, root, .003)
    side("Crete", [(.075 + .022, 1.648 + .108), (.030, 1.648 + .140), (-.050, 1.648 + .138), (-.110, 1.648 + .095), (-.105, 1.648 + .080), (-.045, 1.648 + .118), (.030, 1.648 + .120)], .026, armor, root, bevel=.004)

    def band(name, low, high, half, r1, r2, mat, thick):
        v, c = [], 15
        for layer in (0, 1):
            for z in (low, high):
                for j in range(c):
                    b = (j / (c - 1) - .5) * 2 * half
                    drop = .016 * (abs(b) / half) ** 2 * (1 if z == low else .3)
                    v.append(p(math.sin(b) * (r1 + layer * thick), -.010 + math.cos(b) * (r2 + layer * thick), z + drop))
        f = [(j, j + 1, c + j + 1, c + j) for j in range(c - 1)] + [(2 * c + j, 2 * c + j + 1, 3 * c + j + 1, 3 * c + j) for j in range(c - 1)]
        f += [(j, j + 1, 2 * c + j + 1, 2 * c + j) for j in range(c - 1)] + [(c + j, c + j + 1, 3 * c + j + 1, 3 * c + j) for j in range(c - 1)]
        f += [(0, c, 3 * c, 2 * c), (c - 1, 2 * c - 1, 4 * c - 1, 3 * c - 1)]
        return make(name, v, f, mat, root, .002)

    band("Cadre visiere", -.030, .048, 1.22, .103, .123, under, .012)
    band("Visiere", -.012, .030, 1.08, .110, .130, material("Visiere", "0a1416", .12, .3, dirt=.02), .009)
    band("Trait visiere", .004, .011, .98, .1165, .1370, light, .004)
    # Filter mask
    side("Masque", [(.105, 1.613), (.140, 1.613), (.150, 1.583), (.134, 1.550), (.095, 1.543), (.070, 1.568)], .086, armor, root, bevel=.012)
    for s in (-1, 1):
        rod("Filtre", (s * .040, .118, 1.578), (s * .078, .136, 1.564), .025, under, root, 18, .004)
        rod("Grille", (s * .078, .136, 1.564), (s * .081, .1375, 1.563), .017, armor, root, 12, .001)
        rod("Ecouteur", (s * .100, .008, 1.646), (s * .124, .008, 1.646), .036, under, root, 20, .006)
        rod("Rond", (s * .1235, .008, 1.646), (s * .1255, .008, 1.646), .018, light if s < 0 else armor, root, 20, 0)
    for i in range(3):
        box("Fente", (0, .1465 - i * .002, 1.598 - i * .013), (.034, .010, .005), under, root, .001, (.15, 0, 0))

    # ---------- Rifle and arms ----------
    rifle = braise71.build(root)
    rifle.matrix_local = Matrix.Translation((.085, .300, 1.300)) @ Matrix.Rotation(.24, 4, "Z") @ Matrix.Rotation(-.16, 4, "X")
    bpy.context.view_layer.update()
    m = rifle.matrix_local
    grip, fore = m @ Vector((.002, -.082, -.072)), m @ Vector((0, .278, -.046))
    for s, hand, pole in ((1, grip, (.62, -.25, .95)), (-1, fore, (-.70, .10, .85))):
        shoulder = Vector((s * .196, -.004, 1.425))
        aim = m.to_3x3() @ Vector((0, 1, 0))
        wrist = hand - aim * .050 + Vector((s * .030, 0, -.020))
        elbow = reach(shoulder, wrist, .285, .262, pole)
        tube("Epaule", [(shoulder + Vector((-s * .075, 0, .006)), .066, .072, (s, 0, -.2)), (shoulder, .068, .072, (s, 0, -.5)), (shoulder.lerp(elbow, .22), .062, .064, elbow - shoulder)], cloth, root, 14, subdivide=1)
        limb("Bras", shoulder.lerp(elbow, .06), elbow, [.064, .064, .058, .051, .047], cloth)
        limb("Avant-bras", elbow - (wrist - elbow) * .06, wrist, [.045, .052, .050, .042, .034], cloth)
        outward = Vector((s, .05, .28))
        shell("Epauliere", shoulder + Vector((s * .012, 0, .035)), elbow, .0, .50, .075, .079, plate, outward, 2.5, .016)
        shell("Epauliere basse", shoulder + Vector((s * .012, 0, .02)), elbow, .44, .66, .067, .070, armor, outward, 2.2, .012)
        shell("Coudiere", elbow + (shoulder - elbow) * .18, elbow + (wrist - elbow) * .18, 0, 1, .056, .062, armor, (elbow - (shoulder + wrist) / 2), 2.0, .010)
        shell("Protege-bras", elbow, wrist, .24, .86, .054, .054, plate, outward, 2.3, .010)
        limb("Poignet", elbow.lerp(wrist, .86), elbow.lerp(wrist, 1.04), [.041, .043, .040], leather)
        # Glove: palm, four curled fingers, thumb
        side_axis = m.to_3x3() @ Vector((s, 0, 0))
        down = m.to_3x3() @ Vector((0, 0, -1))
        palm = hand + side_axis * .030
        tube("Paume", [(wrist, .031, .026), (wrist.lerp(palm, .5), .040, .027), (palm + aim * .004, .043, .022), (palm + aim * .022 - side_axis * .004, .036, .018)], under, root, 12, subdivide=1, square=2.6)
        for i in range(4):
            base = palm + down * (-.030 + i * .0205) + aim * .016
            pts = [base, base + aim * .022 - side_axis * .012, base + aim * .024 - side_axis * .036, base + aim * .006 - side_axis * .052]
            if s > 0 and i == 0:
                pts = [base, base + aim * .034 - side_axis * .006, base + aim * .066 - side_axis * .016, base + aim * .080 - side_axis * .026]
            tube("Doigt", [(q, .0115 - .001 * k, .0115 - .001 * k) for k, q in enumerate(pts)], under, root, 10, subdivide=1)
        thumb = palm - down * .030
        tube("Pouce", [(thumb - aim * .012, .013, .013), (thumb + aim * .012 - side_axis * .016 - down * .006, .0125, .0125), (thumb + aim * .036 - side_axis * .036 - down * .004, .010, .010)], under, root, 10, subdivide=1)
        shell("Plaque main", wrist, palm + aim * .02, .35, 1.0, .040, .032, armor, side_axis - down * .3, 1.5, .007)
    return root
