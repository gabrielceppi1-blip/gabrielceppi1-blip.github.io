"""What makes a front look real, all modelled here: windows, shutters, balconies, shop windows, doors, roof objects.
python facades.py <name> <folder>. The street is towards +Y; the wall's outer face is y = 0; z = 0 is the foot of the opening."""
import math
import sys
import bpy
import cuisson
from outils import box, make, material, reset, rod, side, triangles, tube


def stone():
    return material("Pierre", "b9b2a2", .8, 0, dirt=.45, scale=9)


def white():
    return material("Bois peint", "dcd9cf", .5, 0, dirt=.22, scale=16)


def iron():
    return material("Fer forge", "25282a", .5, 0, dirt=.25, scale=20)


def b(center, size, mat, turn=(0, 0, 0)):
    return box("p", center, size, mat, bevel=0, turn=turn)


def arch(width, foot, rise, thick, y0, y1, mat, parts=8):
    """A curved lintel made of wedge stones."""
    r = (width * width / 4 + rise * rise) / (2 * rise)
    half = math.asin(width / 2 / r)
    for i in range(parts):
        p, q = -half + 2 * half * i / parts, -half + 2 * half * (i + 1) / parts
        key = thick * (1.35 if i in (parts // 2, parts // 2 - 1) else 1)
        ring = [(math.sin(a) * k, foot + rise - r + math.cos(a) * k) for a, k in ((p, r), (q, r), (q, r + key), (p, r + key))]
        v = [(x, y0, z) for x, z in ring] + [(x, y1, z) for x, z in ring]
        make("Claveau", v, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat)


def frame_of(w, h, mat, y=-.13, t=.07):
    for s in (-1, 1):
        b((s * (w / 2 - t / 2), y, h / 2), (t, .09, h), mat)
    b((0, y, h - t / 2), (w, .09, t), mat)
    b((0, y, t / 2), (w, .09, t), mat)


def window():
    s, w = stone(), white()
    frame_of(1.5, 1.4, w)
    b((0, -.12, .7), (.09, .10, 1.36), w)
    for k in (-1, 1):
        b((k * .37, -.13, .96), (.68, .05, .035), w)
        b((k * .37, -.13, .48), (.68, .05, .035), w)
        # Stone uprights, standing out of the wall.
        b((k * .84, .02, .70), (.18, .09, 1.44), s)
        b((k * .66, .06, -.16), (.10, .16, .17), s)
    b((0, .06, -.045), (1.94, .24, .09), s)
    b((0, .035, 1.47), (1.86, .12, .16), s)
    arch(1.92, 1.55, .20, .13, .0, .13, s, 8)
    make("Tympan", [(-.94, .02, 1.55), (.94, .02, 1.55), (.5, .02, 1.71), (0, .02, 1.75), (-.5, .02, 1.71)], [(0, 1, 2, 3, 4)], s)


def shutters():
    p = material("Volet", "e6e4de", .6, 0, dirt=.35, scale=12)
    d = iron()
    for s in (-1, 1):
        x = s * 1.22
        for k in (-1, 1):
            b((x + k * .21, .10, .70), (.06, .045, 1.42), p)
        for z in (.04, .70, 1.37):
            b((x, .10, z), (.40, .045, .09), p)
        for i in range(17):
            z = .125 + i * .074 + (.05 if i > 7 else 0)
            b((x, .10, z), (.40, .012, .062), p, (.55, 0, 0))
        for z in (.2, 1.2):
            b((s * 1.0, .11, z), (.16, .03, .035), d)


def balcony():
    s, d = stone(), iron()
    b((0, .5, -.06), (2.4, 1.0, .10), s)
    b((0, .5, -.125), (2.3, .92, .05), s)
    for x in (-.85, .85):
        side("Console", [(0, -.14), (.72, -.14), (.66, -.22), (.38, -.27), (.20, -.42), (.10, -.62), (0, -.66)], .15, s, x=x, bevel=0)
    top, belly = .94, .10

    def bar(x, y, nx, ny):
        # Curved bars, swollen near the bottom.
        path = [(0, 0), (.055, .10), (belly, .22), (.075, .38), (.0, .60), (0, top)]
        tube("Barreau", [((x + nx * o, y + ny * o, z), .011, .011, (0, 0, 1)) for o, z in path], d, count=4, smooth=False)

    for i in range(15):
        bar(-1.12 + i * .16, .92, 0, 1)
    for i in range(6):
        for x in (-1.14, 1.14):
            bar(x, .06 + i * .16, math.copysign(1, x), 0)
    for z, t in ((top, .05), (.60, .022), (.03, .03)):
        b((0, .93, z), (2.36, t, .03), d)
        for x in (-1.15, 1.15):
            b((x, .47, z), (t, .94, .03), d)
    for i in range(7):
        x = -.96 + i * .32
        ring = [((x + math.cos(a) * .10, .93, .77 + math.sin(a) * .12), .009, .009, (-math.sin(a), 0, math.cos(a))) for a in [k * math.pi / 5 for k in range(11)]]
        tube("Volute", ring, d, count=4, smooth=False)


def shop_window():
    p, d = material("Devanture", "dedbd2", .5, 0, dirt=.3, scale=12), iron()
    frame_of(2.3, 1.9, d, t=.06)
    for x in (-.38, .38):
        b((x, -.13, .95), (.05, .08, 1.88), d)
    b((0, -.13, 1.5), (2.24, .06, .04), d)
    for s in (-1, 1):
        # Pilasters with a base and a capital.
        b((s * 1.31, .05, .72), (.24, .12, 2.2), p)
        b((s * 1.31, .12, .72), (.14, .04, 1.7), p)
        b((s * 1.31, .07, -.36), (.30, .17, .16), p)
        b((s * 1.31, .07, 1.80), (.30, .18, .12), p)
    b((0, .06, 1.98), (2.95, .18, .12), p)
    b((0, .05, -.02), (2.42, .16, .07), p)
    for x in (-.76, 0, .76):
        b((x, .02, -.24), (.68, .06, .34), p)
        b((x, .05, -.24), (.50, .03, .20), p)


def door():
    s, w, d = stone(), material("Bois sombre", "4a3526", .5, 0, dirt=.3, scale=10), iron()
    for k in (-1, 1):
        b((k * .92, .04, 1.17), (.26, .14, 2.34), s)
        b((k * .92, .06, .16), (.32, .20, .32), s)
        b((k * .92, .06, 2.30), (.32, .20, .12), s)
        b((k * .75, -.12, 1.17), (.08, .20, 2.34), w)
        # The two leaves, wide open inside.
        b((k * .73, -.62, 1.12), (.05, .80, 2.18), w)
        b((k * .70, -.62, .60), (.03, .55, .75), w)
        b((k * .70, -.62, 1.58), (.03, .55, .80), w)
    b((0, -.12, 2.32), (1.56, .20, .07), w)
    b((0, .05, 2.42), (2.12, .17, .14), s)
    arch(2.0, 2.52, .32, .16, 0, .17, s, 10)
    make("Tympan", [(-.98, .03, 2.5), (.98, .03, 2.5), (.72, .03, 2.68), (.38, .03, 2.80), (0, .03, 2.84), (-.38, .03, 2.80), (-.72, .03, 2.68)], [tuple(range(7))], w)
    for i in range(5):
        a = math.pi * (i + 1) / 6
        rod("Rayon", (0, .06, 2.52), (math.cos(a) * .62, .06, 2.52 + math.sin(a) * .27), .012, d, count=4, bevel=0)
    # Lantern on a bracket.
    rod("Potence", (1.18, 0, 2.2), (1.18, .28, 2.24), .015, d, count=5, bevel=0)
    tube("Lanterne", [((1.18, .28, 1.92), .05, .05), ((1.18, .28, 2.12), .09, .09), ((1.18, .28, 2.22), .02, .02)], material("Verre", "e8d9a8", .3, 0, dirt=.1), count=6, smooth=False)


def chimneys():
    c, p = material("Brique cheminee", "8d5540", .8, 0, dirt=.4, scale=14), material("Terre cuite", "a86a48", .7, 0, dirt=.35, scale=12)
    b((0, 0, .75), (2.0, .62, 1.5), c)
    b((0, 0, 1.54), (2.16, .76, .10), stone())
    b((0, 0, 1.22), (2.08, .70, .07), stone())
    for i in range(4):
        x = -.72 + i * .48
        h = (.42, .55, .42, .62)[i]
        tube("Mitron", [((x, 0, 1.58), .15, .15), ((x, 0, 1.58 + h * .8), .11, .11), ((x, 0, 1.58 + h * .82), .15, .15), ((x, 0, 1.58 + h), .14, .14)], p, count=9)


def tank():
    w, d = material("Bois citerne", "77593e", .8, 0, dirt=.5, scale=8), iron()
    for x in (-1, 1):
        for y in (-1, 1):
            rod("Pied", (x * 1.05, y * 1.05, 0), (x * .85, y * .85, 2.1), .07, d, count=5, bevel=0)
            rod("Croix", (x * 1.03, y * 1.03, .3), (-x * .88, y * .88, 1.9), .025, d, count=4, bevel=0)
            rod("Croix", (x * 1.03, y * 1.03, .3), (x * .88, -y * .88, 1.9), .025, d, count=4, bevel=0)
    b((0, 0, 2.14), (2.5, 2.5, .10), d)
    tube("Cuve", [((0, 0, 2.2), 1.25, 1.25), ((0, 0, 4.4), 1.18, 1.18)], w, count=20)
    for z in (2.45, 3.05, 3.65, 4.2):
        tube("Cercle", [((0, 0, z), 1.28, 1.28), ((0, 0, z + .06), 1.28, 1.28)], d, count=20)
    tube("Toit", [((0, 0, 4.38), 1.38, 1.38), ((0, 0, 5.25), .04, .04)], material("Zinc", "7d8488", .5, 0, dirt=.35, scale=9), count=20, smooth=False)


def aerials():
    d, g = iron(), material("Parabole", "c8c8c2", .5, 0, dirt=.35, scale=9)
    b((0, 0, .12), (1.3, 1.3, .24), stone())
    rod("Mat", (0, 0, .2), (0, 0, 5.2), .045, d, count=6, bevel=0, end=.03)
    for z, w in ((4.9, .7), (4.6, .9), (4.3, 1.1), (3.6, .8), (3.4, .8)):
        rod("Rateau", (-w, 0, z), (w, 0, z), .013, d, count=4, bevel=0)
        for i in range(5):
            x = -w + i * w / 2
            rod("Dent", (x, -.24, z), (x, .24, z), .009, d, count=4, bevel=0)
    for z, a, r in ((1.9, .4, .52), (1.1, 2.3, .40), (2.6, -1.4, .30)):
        dx, dy = math.sin(a), math.cos(a)
        tube("Parabole", [((dx * .12, dy * .12, z), .05, .05, (dx, dy, .35)), ((dx * .20, dy * .20, z + .03), r * .72, r * .72, (dx, dy, .35)), ((dx * .32, dy * .32, z + .07), r, r, (dx, dy, .35))], g, count=12)
        rod("Bras", (dx * .3, dy * .3, z + .05), (dx * .75, dy * .75, z + .2), .012, d, count=4, bevel=0)
    for x, y in ((.8, .8), (-.8, .8), (0, -1.1)):
        rod("Hauban", (x, y, 0), (0, 0, 3.2), .006, d, count=3, bevel=0)


def dormer():
    z, w = material("Zinc", "7d8488", .5, 0, dirt=.35, scale=9), white()
    plaster = material("Enduit lucarne", "cbbfa6", .8, 0, dirt=.35, scale=8)
    for s in (-1, 1):
        side("Joue", [(0, 0), (0, 1.35), (-1.62, 1.35)], .08, plaster, x=s * .72, bevel=0)
        b((s * .62, -.02, .70), (.20, .14, 1.30), w)
        b((s * .26, -.06, .72), (.46, .04, .035), w)
    b((0, -.02, 1.33), (1.52, .16, .14), w)
    b((0, -.02, .10), (1.5, .20, .12), w)
    b((0, -.05, .72), (.07, .07, 1.2), w)
    make("Vitre", [(-.55, -.09, .12), (.55, -.09, .12), (.55, -.09, 1.3), (-.55, -.09, 1.3)], [(0, 1, 2, 3)], material("Vitre", "2a3640", .2, 0, dirt=.1))
    for s in (-1, 1):
        make("Versant", [(s * .92, .20, 1.34), (0, .20, 1.86), (0, -2.35, 1.86), (s * .92, -1.7, 1.34), (s * .92, .20, 1.40), (0, .20, 1.92), (0, -2.35, 1.92), (s * .92, -1.7, 1.40)],
             [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], z)
    make("Fronton", [(-.76, .02, 1.36), (.76, .02, 1.36), (0, .02, 1.84)], [(0, 1, 2)], plaster)


PIECES = {"fenetre": window, "volets": shutters, "balcon": balcony, "vitrine": shop_window, "porte": door, "cheminees": chimneys, "citerne": tank, "antennes": aerials, "lucarne": dormer}

if __name__ == "__main__":
    name, folder = sys.argv[1:3]
    reset()
    PIECES[name]()
    o = cuisson.merge(name)
    cuisson.unwrap(o, .006)
    cuisson.single_material(o, cuisson.bake(o, 256, f"/tmp/{name}_cuisson.jpg", .75, 12))
    print(name, "triangles", triangles())
    cuisson.export(f"{folder}/{name}.glb", 82)
    if len(sys.argv) > 3:
        from outils import studio
        d = max(o.dimensions)
        studio((d * .9, d * 1.7, d * .9 + .4), (0, 0, o.dimensions.z * .5 - .1), 50, f"{sys.argv[3]}/{name}.png", (420, 420), 12)
