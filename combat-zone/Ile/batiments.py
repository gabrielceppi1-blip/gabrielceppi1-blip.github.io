"""Buildings and big structures of the island. python batiments.py <models> <textures> <out>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from facades import *
WIN = {"l": "centered_large_02", "d": "centered_double_02", "s": "centered_small_02"}
HOLES = {k: hole(kits[APT]["wall_window_" + v][0])[0] for k, v in WIN.items()}
DOOR = [-2.08, -.92, 0, 2.2]


DOORS = dict(entrepot=[(-3, -7.5, "s"), (10.5, 0, "e"), (-5, 7.5, "n"), (-10.5, -3, "w")])
def cut(rect, h):
    """A rectangle without a hole: up to four rectangles."""
    x0, y0, x1, y1 = rect
    if not h: return [rect]
    a, b, c, d = h
    return [r for r in ((x0, y0, x1, b), (x0, d, x1, y1), (x0, b, a, d), (c, b, x1, d)) if r[2] - r[0] > .02 and r[3] - r[1] > .02]


def house(name, nx, ny, floors, skin, roofmat, sides, stairs_=None, walls=(), inner=(paper, wallcolor, paper2), flat_=False, low=0, floor0=None, scale=3., chic=True):
    """sides: for s, n, e, w a text per floor, one letter per 3 m: l d s windows, D door, . nothing."""
    A = Asset(name); W, D, H, t = 3 * nx, 3 * ny, 3., .22
    A.M = T((W / 2, -D / 2, .15))
    A.box((-W - .06, -.06, -1.6), (.06, D + .06, .0), pierre, 2.2, "snwe", "near far")
    base = A.M
    for k, (M, n) in dict(s=(Matrix(), nx), n=(T((-W, D, 0)) @ turn(180), nx), e=(T((0, D, 0)) @ turn(90), ny), w=(T((-W, 0, 0)) @ turn(-90), ny)).items():
        A.M = base @ M
        for f, row in enumerate(sides[k].split("/")):
            z = f * H; wall = inner[f % len(inner)]
            for b, c in enumerate(row):
                e = -3 * b
                if c == ".":
                    A.box((e - 3, 0, z), (e, t, z + H), skin, scale, "s"); A.box((e - 3, 0, z + .01), (e, t, z + 2.86), wall, 2.5, "n", "in"); continue
                l, r_, lo, hi = DOOR if c == "D" else HOLES[c]
                if c == "D": v = A.M @ Vector((e - 1.5, 0, 0)); DOORS.setdefault(name, []).append((round(v.x, 2), round(v.y, 2), k))
                l, r_ = e + l, e + r_
                for a, q in (((e - 3, 0, 0), (l, t, H)), ((r_, 0, 0), (e, t, H)), ((l, 0, hi), (r_, t, H)), ((l, 0, 0), (r_, t, lo))):
                    if q[2] - a[2] < .02: continue
                    A.box((a[0], a[1], z + a[2]), (q[0], q[1], z + q[2]), skin, scale, "s")
                    A.box((a[0], a[1], z + a[2] + .001), (q[0], q[1], min(z + q[2], z + 2.86)), wall, 2.5, "n", "in")
                for a, q, fc in (((l - .01, 0, lo), (l, t, hi), "e"), ((r_, 0, lo), (r_ + .01, t, hi), "w"), ((l, 0, hi), (r_, t, hi + .01), "b"), ((l, 0, lo - .01), (r_, t, lo), "t")):
                    if c == "D" and fc == "t": continue
                    A.box((a[0], a[1], z + a[2]), (q[0], q[1], z + q[2]), beton, 1.5, fc)
                if c == "D":
                    for a, q in (((l - .09, -.04, 0), (l + .05, t + .04, hi)), ((r_ - .05, -.04, 0), (r_ + .09, t + .04, hi)), ((l - .09, -.04, hi - .05), (r_ + .09, t + .04, hi + .1))): A.box((a[0], a[1], z + a[2]), (q[0], q[1], z + q[2]), wood, 1, "snwetb", "near far", col=False)
                    A.box((l - .05, t + .02, z + .02), (l - .0, t + 1.06, z + 2.1), paint, 1.5, "snwetb", "near", col=False)
                    A.poly([(l - .3, -.75, z - .16), (r_ + .3, -.75, z - .16), (r_ + .3, 0, z), (l - .3, 0, z)], beton, 1.5)
                else:
                    k_ = A.M; A.M = k_ @ T((0, 0, z)); fenetre(A, l, r_, lo, hi, chic, (b * 7 + f * 3 + len(k) + ord(k)) % 5 == 1); A.M = k_
        if chic is not None:                        # stone at the feet, at the corners and between the floors
            for s_ in (0, 1): angle(A, 0 if s_ == 0 else -3 * n, 1 if s_ == 0 else -1, 0, floors * H - .02)
            for b, c in enumerate(sides[k].split("/")[0]):
                e = -3 * b
                for a, q in ([(e - 3, e + DOOR[0] - .1), (e + DOOR[1] + .1, e)] if c == "D" else [(e - 3, e)]): A.box((a, -.06, 0), (q, 0, .24), pierre, 2.2, "st", "near far", col=False)
            for f in range(1, floors): A.box((-3 * n - .045, -.045, f * H - .09), (.045, 0, f * H + .07), taille, 1.2, "swetb", "near far", col=False)
            A.box((-3 * n - .06, -.06, floors * H - (.34 if flat_ else .2)), (.06, 0, floors * H - .02), taille, 1.2, "swetb", "near far", col=False)
            for x in (-.16, -3 * n + .16) if k in "sn" else (): A.bar((x, -.12, .05), (x, -.12, floors * H - .1), .045, zinc, "near")
    A.M = base
    h = stairs_ and (stairs_[0], stairs_[1], stairs_[0] + 4.9, stairs_[1] + 1.15)
    for f in range(floors):
        z = f * H
        fm = (floor0 or tiles) if f == 0 else planks
        for r in cut((-W + t, t, -t, D - t), h if f else None): A.box((r[0], r[1], z - .14), (r[2], r[3], z), fm, 2, "t", "in")
        top_open = h if f < floors - 1 or flat_ else None
        for r in cut((-W + t, t, -t, D - t), top_open): A.box((r[0], r[1], z + 2.86), (r[2], r[3], z + 3), ceiling, 3, "b", "in")
        if f and h: A.box((h[0], h[1], z - .14), (h[2], h[3], z), beton, 2, "snwe", "near") if 0 else [A.box(a, b, ceiling, 3, k, "in") for a, b, k in (((h[0], h[1] - .01, z - .14), (h[2], h[1], z), "n"), ((h[0], h[3], z - .14), (h[2], h[3] + .01, z), "s"), ((h[0] - .01, h[1], z - .14), (h[0], h[3], z), "e"), ((h[2], h[1], z - .14), (h[2] + .01, h[3], z), "w"))]
        if h and (f < floors - 1 or flat_):
            x, y = h[0], h[1]
            for i in range(18): A.box((x + i * .272, y + .03, z + max(0, i / 6 - .25)), (x + i * .272 + .28, y + 1.12, z + (i + 1) / 6), stairs, 1.5, "wtsnb", "near", col=False)
            n = len(A.col); A.poly([(x - .3, y, z - .02), (x - .3, y + 1.15, z - .02), (x + 4.9, y + 1.15, z + 3), (x + 4.9, y, z + 3)][::-1], stairs, 2, "", True); A.poly([(x - .3, y, z - .02), (x - .3, y + 1.15, z - .02), (x + 4.9, y + 1.15, z + 3), (x + 4.9, y, z + 3)], stairs, 2, "", True)
            A.rail((x + .2, y + 1.13, z + .1), (x + 4.7, y + 1.13, z + 2.85), .95, cable)
        if h and f:
            A.rail((h[0], h[3], z), (h[2], h[3], z), 1., cable); A.rail((h[0], h[1], z), (h[0], h[3], z), 1., cable)
        for ax, p, a, c, doors in (walls[f] if f < len(walls) else ()):
            wl = inner[f % len(inner)]; ed = [a] + [v for d in sorted(doors) for v in (d - .55, d + .55)] + [c]
            seg = [(ed[i], ed[i + 1], 0, 2.86) for i in range(0, len(ed), 2)] + [(d - .55, d + .55, 2.12, 2.86) for d in doors]
            for q0, q1, lo, hi in seg:
                if q1 - q0 < .02: continue
                A.box(*(((q0, p, z + lo), (q1, p + .13, z + hi)) if ax == "x" else ((p, q0, z + lo), (p + .13, q1, z + hi))), wl, 2.5, "snweb", "in")
            for d in doors:
                for s in (-.55, .55):
                    A.box(*(((d + s - .05, p - .02, z), (d + s + .05, p + .15, z + 2.14)) if ax == "x" else ((p - .02, d + s - .05, z), (p + .15, d + s + .05, z + 2.14))), wood, 1, "snwe", "near", col=False)
    top = floors * H
    for k, (M, n) in dict(s=(Matrix(), nx), n=(T((-W, D, 0)) @ turn(180), nx), e=(T((0, D, 0)) @ turn(90), ny), w=(T((-W, 0, 0)) @ turn(-90), ny)).items():
        A.M = base @ M; A.poly([(-3 * n, 0, -.3), (0, 0, -.3), (0, 0, top), (-3 * n, 0, top)], skin, scale, "loin", False)
        for f, row in enumerate(sides[k].split("/")):
            for b, c in enumerate(row):
                if c == ".": continue
                l, r_, lo, hi = DOOR if c == "D" else HOLES[c]; e = -3 * b; A.poly([(e + l, -.05, f * H + lo), (e + r_, -.05, f * H + lo), (e + r_, -.05, f * H + hi), (e + l, -.05, f * H + hi)], wood if c == "D" else vitre, 1.5, "loin", False)
    A.M = base
    if flat_: A.poly([(-W, 0, top + .5), (0, 0, top + .5), (0, D, top + .5), (-W, D, top + .5)], roof, 4, "loin", False); A.box((-W, 0, top), (0, D, top + .5), beton, 4, "snwe", "loin", False)
    if flat_:
        for r in cut((-W, 0, 0, D), h): A.box((r[0], r[1], top - .1), (r[2], r[3], top), roof, 4, "t")
        for a, q in (((-W - .08, -.08, top - .25), (.08, .16, top + .85)), ((-W - .08, D - .16, top - .25), (.08, D + .08, top + .85)), ((-W - .08, .16, top - .25), (-W + .16, D - .16, top + .85)), ((-.16, .16, top - .25), (.08, D - .16, top + .85))): A.box(a, q, beton, 3)
        A.rail((h[0], h[3], top), (h[2], h[3], top)); A.rail((h[0], h[1], top), (h[0], h[3], top)); A.rail((h[0], h[1], top), (h[2], h[1], top))
        A.whole("exterior_aircon_unit", T((-2.5, D - 2.2, top)), 900, 60)
        A.box((-W + 1, 1.2, top), (-W + 2.6, 2.6, top + 1.1), tolegrise, 1.5)
    else:
        o, along = .5, W >= D; s = (D if along else W) / 2; rise = s * (.36 if roofmat in (tole, toleverte, tolegrise) else .56)
        # Along the ridge x, or turned.
        def P(a, b, z): return (a, b, z) if along else (-W + b, a, z)
        a0, a1 = (-W - o, o) if along else (-o, D + o); d = rise * o / s
        for sg in (0, 1):
            y0, y1 = (-o, s) if sg == 0 else (2 * s + o, s)
            q = [P(a0, y0, top - d), P(a1, y0, top - d), P(a1, y1, top + rise), P(a0, y1, top + rise)]
            if (sg == 1) == along: q = q[::-1]; q = q[1:] + q[:1]; q = [q[2], q[3], q[0], q[1]]
            uv = [((v[0] if along else v[1]) / 2.4, (0 if abs(v[2] - (top - d)) < .01 else math.hypot(s + o, rise + d)) / 2.4) for v in q]
            up = [(v[0], v[1], v[2] + .1) for v in q]; A.poly(up, roofmat, 2.4, uv=uv, layers="near far loin"); A.poly(q[::-1], bois2, 2)
            e = [q[0], q[1]] if abs(q[0][2] - q[1][2]) < .01 and q[0][2] < top else [q[2], q[3]]
            A.bar((e[0][0], e[0][1], e[0][2] + .05), (e[1][0], e[1][1], e[1][2] + .05), .07, wood)
        for x in ((-W, 0) if along else (0, D)):
            g = [P(x, 0, top), P(x, 2 * s, top), P(x, s, top + rise)]; A.poly(g, skin, scale, two=True, layers="near far loin")
        for i in range(-1, 2, 2):
            for x in (a0, a1): A.bar(P(x, s, top + rise + .05), P(x, s + i * (s + o), top - d + .05), .06, wood)
        for y0, sg in ((-o, -1), (2 * s + o, 1)): A.bar(P(a0, y0 + sg * .07, top - d + .02), P(a1, y0 + sg * .07, top - d + .02), .075, zinc)      # gutters
        if chic:
            for x in ((-W, 0) if along else (0, D)):                                    # a small window under the roof
                m_ = 1 if (x == 0) == along else -1; a, b = sorted((x + m_ * .05, x - m_ * .02)); A.box(P(a, s - .42, top + .25), P(b, s + .42, top + .25 + min(.9, rise * .5)), taille, 1.2, "snwetb", "near far", False); a, b = sorted((x + m_ * .06, x)); A.box(P(a, s - .32, top + .34), P(b, s + .32, top + .16 + min(.9, rise * .5)), volets, 1, "snwetb", "near far", False)
            cx = a0 + (a1 - a0) * .28; A.box(P(cx - .42, s - .95, top + .2), P(cx + .42, s - .35, top + rise + .95), brique, 2, "snwet"); A.box(P(cx - .5, s - 1.03, top + rise + .95), P(cx + .5, s - .27, top + rise + 1.07), taille, 1, "snwetb", col=False)
            for u in (-.2, .2): A.box(P(cx + u - .11, s - .76, top + rise + 1.07), P(cx + u + .11, s - .54, top + rise + 1.4), tuiles, 1, "snwet", "near", False)
        A.bar(P(a0, s, top + rise + .1), P(a1, s, top + rise + .1), .09, wood if roofmat != tuiles else tuiles)
    A.top = top; A.W, A.D = W, D
    return A


def lamp(A, x, y, z=0):
    A.lamps.append(A.M @ Vector((x, y, z + 2.0))); A.whole("caged_hanging_light", T((x, y, z + 2.86)), 260, 0, "meuble")
def put_(A, kit, x, y, a=0, s=1., z=0., near=700, col=True): A.whole(kit, T((x, y, z)) @ turn(a) @ Matrix.Scale(s, 4), near, 0, "meuble", col)


# --- Small hut, tin ---
A = house("cabane", 2, 2, 1, bois2, tole, dict(s=".D", n="s.", e="s.", w=".s"), inner=(bois2,), floor0=planks, chic=None)
lamp(A, -3, 3); put_(A, "steel_frame_shelves_01", -1.2, 5.3, 0, .1); put_(A, "wooden_crate_01", -5, 1.2, 12, 1.3); put_(A, "WoodenTable_01", -4.6, 4.6, 90)
# --- House, one floor ---
A = house("maison", 3, 2, 1, creme, tuiles, dict(s="sDl", n="l.D", e="s.", w=".s"), walls=[[("y", -3.6, .22, 5.78, [2.9])]])
lamp(A, -2, 3); lamp(A, -6.2, 3); put_(A, "Sofa_01", -6.6, 5.2, 0); put_(A, "CoffeeTable_01", -6.6, 3.7); put_(A, "Television_01", -8.3, 1.4, 90, 1, .75); put_(A, "drawer_cabinet", -8.4, 1.4, 90)
put_(A, "electric_stove", -.7, 5.2, 0); put_(A, "WoodenTable_01", -1.6, 2, 90); put_(A, "painted_wooden_cabinet", -.6, 3.6, -90)
# --- House with a floor ---
A = house("etage", 4, 3, 2, creme, tuiles, dict(s="lDsl/lssl", n="s.lD/s.l.", e="l.s/s.l", w=".l./l.s"), stairs_=(-7.4, 7.6), walls=[[("x", 4.4, -11.78, -7.6, [-9.6]), ("y", -4.4, .22, 7.3, [5.2])], [("x", 4.4, -11.78, -.22, [-9.6, -3]), ("y", -6, .22, 4.4, [])]])
for x, y, z in ((-2, 3, 0), (-8, 2.4, 0), (-9.6, 6.6, 0), (-3, 2.4, 3), (-9, 2.4, 3), (-6, 6, 3)): lamp(A, x, y, z)
put_(A, "Sofa_01", -9.3, 3.9, 0); put_(A, "CoffeeTable_01", -9.3, 2.4); put_(A, "ArmChair_01", -11, 1.6, 70); put_(A, "electric_stove", -.7, 6.2, -90); put_(A, "WoodenTable_01", -1.8, 2.6, 90); put_(A, "painted_wooden_chair_01", -1.5, 1.4, 170); put_(A, "painted_wooden_cabinet", -11.3, 6.4, 90)
put_(A, "old_bed_frame", -10.2, 2.4, 90, 1, 3); put_(A, "vintage_cabinet_01", -7.6, 3.9, 0, 1, 3); put_(A, "old_bed_frame", -2, 2.6, 90, 1, 3); put_(A, "wooden_bookshelf_worn", -5.6, 2.2, 90, 1, 3); put_(A, "cardboard_box_01", -1.2, 7.4, 30, 1.6, 3)
# --- Long barrack ---
A = house("baraque", 7, 2, 1, toleverte, tole, dict(s="lDlslDl", n="l.lDl.l", e="s.", w=".s"), walls=[[("y", -7.6, .22, 5.78, [2.9]), ("y", -15.6, .22, 5.78, [2.9])]], inner=(bois2, wallcolor), floor0=planks, scale=2.5, chic=None)
for x in (-3.8, -11.4, -18.3): lamp(A, x, 3)
for i in range(3): put_(A, "old_bed_frame", -1.6 - i * 2.2, 4.6, 0); put_(A, "old_bed_frame", -9.4 - i * 2.2, 4.6, 0)
put_(A, "metal_office_desk", -18.6, 4.8, 0) if "metal_office_desk" in kits else 0; put_(A, "steel_frame_shelves_01", -20, 1, 0, .1); put_(A, "wooden_crate_01", -16.8, 1.2, 10, 1.4)
# --- Barracks, three floors and a roof one can hold ---
A = house("caserne", 4, 4, 3, SKINS[1], roof, dict(s="lDll/llll/llll", n="l.Dl/l.ll/l.ll", e="l.dl/l.dl/l.dl", w="ld.l/ld.l/ld.l"), stairs_=(-8.4, 10.6), flat_=True, chic=False,
          walls=[[("x", 7.2, -11.78, -.22, [-6, -1.8]), ("y", -6.4, .22, 7.2, [3.6])], [("x", 5.2, -11.78, -.22, [-9.4, -2.6]), ("y", -6, .22, 5.2, [])], [("x", 5.2, -11.78, -.22, [-9.4, -2.6]), ("y", -6, .22, 5.2, [2.6])]])
for f in range(3):
    for x, y in ((-3, 2.7), (-9.2, 2.7), (-6, 8.8)): lamp(A, x, y, 3 * f)
put_(A, "steel_frame_shelves_01", -10.4, 6.8, 0, .1); put_(A, "steel_frame_shelves_01", -7.6, 6.8, 0, .1); put_(A, "WoodenTable_01", -3, 2.6, 0); put_(A, "wooden_crate_01", -1, 11, 5, 1.4); put_(A, "drawer_cabinet", -.7, 5, -90)
for f in (1, 2):
    for i in range(2): put_(A, "old_bed_frame", -1.5 - i * 2.3, 3.8, 0, 1, 3 * f)
    put_(A, "WoodenTable_01", -9.4, 2.2, 90, 1, 3 * f); put_(A, "painted_wooden_cabinet", -11.3, 7.2, 90, 1, 3 * f); put_(A, "cardboard_box_01", -1.3, 9.6, 20, 1.7, 3 * f); put_(A, "Sofa_01", -7, 4.5, 0, 1, 3 * f)


# --- Block of flats: shops below, two floors of flats, a flat roof ---
A = house("immeuble", 5, 4, 3, creme, roof, dict(s="lDlDl/ldldl/ldldl", n="s.D.s/lslsl/lslsl", e=".ll./l.sl/l.sl", w=".ll./ls.l/ls.l"), stairs_=(-10.6, 10.4), flat_=True,
          walls=[[("y", -7.6, .22, 7.4, [4.2]), ("x", 7.4, -14.78, -.22, [-12, -7.6, -2.6])], [("x", 5.6, -14.78, -.22, [-12, -7.6, -2.6]), ("y", -5.2, .22, 5.6, []), ("y", -10, .22, 5.6, []), ("y", -5.2, 8.8, 11.78, [])], [("x", 5.6, -14.78, -.22, [-12, -7.6, -2.6]), ("y", -5.2, .22, 5.6, [2.6]), ("y", -10, .22, 5.6, [])]])
for f in range(3):
    for x, y in ((-3, 3), (-11.6, 3), (-7.5, 8.6)): lamp(A, x, y, 3 * f)
put_(A, "steel_frame_shelves_01", -1.6, 6.9, 0, .1); put_(A, "steel_frame_shelves_01", -4.4, 6.9, 0, .1); put_(A, "WoodenTable_01", -3.6, 2.4, 0); put_(A, "drawer_cabinet", -9, 6.8, 180); put_(A, "WoodenTable_01", -12, 5.6, 0); put_(A, "cardboard_box_01", -13.9, 6.6, 20, 1.7); put_(A, "wooden_crate_01", -1.2, 10.9, 8, 1.4)
for f in (1, 2):
    put_(A, "Sofa_01", -2.4, 5.1, 0, 1, 3 * f); put_(A, "CoffeeTable_01", -2.4, 3.4, 0, 1, 3 * f); put_(A, "old_bed_frame", -8.6, 3.9, 0, 1, 3 * f); put_(A, "painted_wooden_cabinet", -5.7, 2.4, -90, 1, 3 * f); put_(A, "old_bed_frame", -13.6, 3.9, 0, 1, 3 * f); put_(A, "WoodenTable_01", -11.6, 1.6, 0, 1, 3 * f); put_(A, "electric_stove", -.7, 9.6, -90, 1, 3 * f); put_(A, "cardboard_box_01", -14.2, 11, 30, 1.6, 3 * f)
    for a, b in ((-5.9, -3.1), (-11.9, -9.1)):  # balconies
        A.box((a, -1.15, 3 * f - .16), (b, 0, 3 * f), beton, 2, "swetb"); A.rail((a + .05, -1.1, 3 * f), (b - .05, -1.1, 3 * f), 1.0, acier); A.rail((a + .05, -1.1, 3 * f), (a + .05, 0, 3 * f), 1.0, acier); A.rail((b - .05, -1.1, 3 * f), (b - .05, 0, 3 * f), 1.0, acier)
for a, b in ((-5.8, -3.2), (-11.8, -9.2)): A.poly([(a, -1.3, 2.45), (b, -1.3, 2.45), (b, 0, 2.8), (a, 0, 2.8)], toleverte, 2, two=True, col=False)
# --- Tall narrow house, three floors, pitched roof ---
A = house("residence", 4, 3, 3, creme, tuiles, dict(s="lDsl/ldsl/lssl", n="s.lD/s.l./s.l.", e="l.s/s.l/l.s", w=".l./l.s/.l."), stairs_=(-7.4, 7.6), walls=[[("x", 4.4, -11.78, -7.6, [-9.6])], [("x", 4.4, -11.78, -.22, [-9.6, -3]), ("y", -6, .22, 4.4, [])], [("x", 4.4, -11.78, -.22, [-9.6, -3]), ("y", -6, .22, 4.4, [2.2])]])
for f in range(3):
    for x, y in ((-2.6, 2.4), (-9, 2.4), (-3, 6.4)): lamp(A, x, y, 3 * f)
put_(A, "Sofa_01", -9.3, 3.9, 0); put_(A, "WoodenTable_01", -2, 2.6, 90); put_(A, "electric_stove", -.7, 6.2, -90); put_(A, "painted_wooden_cabinet", -11.3, 6.4, 90)
for f in (1, 2): put_(A, "old_bed_frame", -10.2, 2.4, 90, 1, 3 * f); put_(A, "old_bed_frame", -2, 2.6, 90, 1, 3 * f); put_(A, "vintage_cabinet_01", -7.6, 3.9, 0, 1, 3 * f); put_(A, "cardboard_box_01", -1.2, 7.4, 30, 1.6, 3 * f)

# --- Warehouse ---
A = hall("entrepot", 21, 15, 5.6, SKINS[2], 1.8, [("s", -3, 4.2, 4), ("e", 0, 4.2, 4)], dict(s=5, n=5, w=3), 0, tole, [("n", 5), ("w", 3)])
A.box((-10.3, 1.2, 2.75), (0, 7.3, 2.9), grille, 2, "snwetb")
for x in (-10.1, -5.2, -.2): A.box((x - .1, 1.25, 0), (x + .1, 1.45, 2.75), acier, 1, "snwe")
A.rail((-10.3, 1.2, 2.9), (0, 1.2, 2.9), 1.05, jaune); A.rail((0, 1.2, 2.9), (0, 5.9, 2.9), 1.05, jaune)
p, L, s, e = flight(A, 4.8, 6.6, 0, -4.8, 0, 16, 2.9, 1.3, grille); A.rail(p + s, p + s + L + e, 1.05, jaune)
for x, y, a in ((-9, -6.4, 0), (-6.6, -6.4, 0), (-8.9, 6.6, 0), (-6, 6.6, 0)): put_(A, "steel_frame_shelves_01", x, y, a, .1, .0 if y < 0 else 2.9)
for x, y, z, k in ((7.5, 4.6, 0, 2.2), (8.4, 2.2, 0, 2.2), (7.6, 4.7, 1.25, 1.9), (3, -5.6, 0, 2.2), (-3, 5, 2.9, 1.6), (-8, 3, 0, 2.2)): put_(A, "wooden_crate_01", x, y, R.uniform(-20, 20), k, z, 300)
A.lamps += [Vector((x, y, 4.6)) for x in (-5, 5) for y in (-3, 3)]
# --- Hangar of the base, the road goes through it ---
A = hall("hangar", 31.5, 34.5, 8.5, tolegrise, 4., [("w", 0, 11, 6.6), ("e", 0, 11, 6.6)], dict(s=6, n=6), 5.2, tolegrise, [("s", -9), ("n", 9), ("s", 9)])
for s in (-1, 1):
    # Galleries along both sides, with stairs.
    y0, y1 = sorted((s * 12.6, s * 16.9)); A.box((-15.4, y0, 3.55), (9, y1, 3.7), grille, 2, "snwetb"); A.rail((-15.4, s * 12.6, 3.7), (9, s * 12.6, 3.7), 1.05, jaune)
    for i in range(6): A.box((-15 + i * 4.75, s * 12.8 - .1, 0), (-14.8 + i * 4.75, s * 12.8 + .1, 3.55), acier, 1, "snwe")
    p, L, q, e = flight(A, 15, s * 15.8, 0, -6, 0, 20, 3.7, 1.5, grille); A.rail(p - q * s, p - q * s + L + e, 1.05, jaune)
A.box((-15.2, 13, 3.7), (-9.2, 13.12, 6.3), tolegrise, 2.5); A.box((-9.32, 13, 3.7), (-9.2, 15.2, 6.3), tolegrise, 2.5); A.box((-15.2, 13, 6.3), (-9.2, 17, 6.4), tolegrise, 2.5)
put_(A, "metal_office_desk", -12.5, 16, 0, 1, 3.7) if "metal_office_desk" in kits else 0
for x, y, z, k in ((-12, -15, 0, 2.4), (-9.6, -15.2, 0, 2.4), (-11, -15, 1.36, 2), (3, 15.4, 0, 2.4), (5.4, 15.2, 0, 2.2), (0, -15, 3.7, 1.6), (4, 10, 0, 2.4), (-6, -10.4, 0, 2.4), (-4, -10, 0, 2.2)): put_(A, "wooden_crate_01", x, y, R.uniform(-15, 15), k, z, 300)
# --- Tower crane, stairs inside the mast ---
def crane(name, levels, m):
    A = Asset(name); r = 2.2; H = levels * 3
    A.box((-3.4, -3.4, -1.5), (3.4, 3.4, .35), beton, 3, "snwet"); A.poly([(-1.9, -6.2, -1.1), (1.2, -6.2, -1.1), (1.2, -3.4, .35), (-1.9, -3.4, .35)], beton, 3); A.poly([(1.2, -6.2, -1.1), (1.2, -3.4, -1.1), (1.2, -3.4, .35)], beton, 3); A.poly([(-1.9, -3.4, -1.1), (-1.9, -6.2, -1.1), (-1.9, -3.4, .35)], beton, 3)
    A.box((-2.35, -2.42, 2.5), (.1, -2.36, 3.15), jaune, 1, "snwetb", col=False)
    for x in (-r, r):
        for y in (-r, r): A.bar((x, y, .35), (x, y, H + 4.5), .13, m, col=False); A.hull((x - .13, y - .13, 0), (x + .13, y + .13, H + 4.5))
    for l in range(levels):
        z = .35 + l * 3 * (H - .35) / H; g = 3 * (H - .35) / H
        for k in range(4):
            a, b = [(-r, -r), (r, -r), (r, r), (-r, r)][k], [(r, -r), (r, r), (-r, r), (-r, -r)][k]
            A.bar((*a, z + g), (*b, z + g), .06, m)
            if l or k != 0: A.bar((*(a if l % 2 else b), z), (*(b if l % 2 else a), z + g), .05, m)
            if l: A.col += [[A.M @ Vector(v) for v in t] for t in (((*a, z), (*b, z), (*b, z + 1.2)), ((*a, z), (*b, z + 1.2), (*a, z + 1.2)))]
        # Two flights and two landings.
        flight(A, -1.15, -1.05, z, 0, 2.1, 8, g / 2, 1.5, grille, "near"); flight(A, .95, 1.05, z + g / 2, 0, -2.1, 8, g / 2, 1.5, grille, "near")
        for y0, y1, h in ((1.05, 2.1, z + g / 2), (-2.1, -1.05, z + g)): A.box((-2.1, y0, h - .06), (2.1, y1, h), grille, 1.5, "tb" if l % 1 == 0 else "t", "near far")
        A.rail((-.38, -1.05, z + .05), (-.38, 1.05, z + g / 2), 1., acier); A.rail((.18, 1.05, z + g / 2), (.18, -1.05, z + g), 1., acier)
    # Top platform around the mast, with an opening above the last flight.
    p = 4.2
    for x0, y0, x1, y1 in cut((-p, -p, p, p), (-2.1, -1.05, 2.1, 2.1)): A.box((x0, y0, H - .1), (x1, y1, H), grille, 2, "snwetb")
    A.rail((-2.1, -1.05, H), (-2.1, 2.1, H)); A.rail((2.1, -1.0, H), (2.1, 2.1, H)); A.rail((-2.1, 2.1, H), (2.1, 2.1, H)); A.rail((-2.1, -1.05, H), (.18, -1.05, H))
    # The way out toward the zip line stays open, on the side y = -p.
    A.rail((-p, -p, H), (-1.1, -p, H), 1.1, jaune); A.rail((1.1, -p, H), (p, -p, H), 1.1, jaune); A.rail((p, -p, H), (p, p, H), 1.1, jaune); A.rail((-p, -p, H), (-p, p, H), 1.1, jaune); A.rail((-p, p, H), (-1.2, p, H), 1.1, jaune); A.rail((1.2, p, H), (p, p, H), 1.1, jaune)
    for x in (-1.1, 1.1): A.bar((x, -p, H), (x, -p, H + 2.7), .07, m, col=True)
    A.bar((-1.1, -p, H + 2.7), (1.1, -p, H + 2.7), .08, m)
    # Cabin, head, long arm one can walk on, counterweight.
    A.box((2.25, -1.4, H), (4.1, 1.2, H + .1), acier, 1.5); A.box((2.25, -1.4, H + 2.3), (4.1, 1.2, H + 2.4), m, 1.5)
    for a, b in (((2.25, -1.4), (4.1, -1.32)), ((4.02, -1.4), (4.1, 1.2)), ((2.25, 1.12), (4.1, 1.2))): A.box((*a, H + .1), (*b, H + 1.0), m, 1.5); A.box((*a, H + 1.0), (*b, H + 2.3), vitre, 1.5, "snwe", col=False)
    h = H + 4.5
    for a in ((-r, -r), (r, -r), (r, r), (-r, r)): A.bar((*a, h), (0, 0, h + 5), .09, m)
    A.box((-2.3, -2.3, h - .15), (2.3, 2.3, h), grille, 2, "snwetb")
    J, C = 30, 11
    for s in (-1, 1): A.bar((s * .8, 2.2, h), (s * .8, J, h), .09, m); A.bar((s * .8, -2.2, h), (s * .8, -C, h), .1, m)
    A.bar((0, 2.2, h + 1.5), (0, J, h + 1.3), .09, m)
    for i in range(14):
        y0, y1 = 2.2 + i * (J - 2.2) / 14, 2.2 + (i + 1) * (J - 2.2) / 14; ym = (y0 + y1) / 2
        for s in (-1, 1): A.bar((s * .8, y0, h), (0, ym, h + 1.4), .04, m); A.bar((0, ym, h + 1.4), (s * .8, y1, h), .04, m)
        A.bar((-.8, y0, h), (.8, y0, h), .04, m)
    A.box((-.8, -C, h - .05), (.8, -2.2, h), grille, 2, "tb")
    A.box((-1.2, -C, h - 2.4), (1.2, -C + 2.4, h + .6), beton, 2)
    for y in (J * .62, -C + .6): A.bar((0, 0, h + 5), (0, y, h + (1.4 if y > 0 else 0)), .035, cable)
    A.bar((0, 21, h), (0, 21, h - 13), .02, cable); A.box((-.25, 20.7, h - 13.8), (.25, 21.3, h - 13), jaune, 1)
    print("GRUE", name, "plateforme", H)
crane("grue_haute", 10, jaune); crane("grue_basse", 7, rouge); crane("grue_geante", 15, rouge)
# --- Factory: a hall with a saw-tooth roof, machines, a gallery all around, a furnace ---
A = hall("usine", 44, 26, 8.6, SKINS[2], 3., [("s", -12, 5, 4.6), ("s", 12, 5, 4.6), ("e", 0, 5, 4.6)], dict(s=8, n=8, e=4, w=4), 0, tole, [("n", -10), ("n", 12), ("w", 5)])
for s, x0, x1 in ((-1, -21.6, 21.6), (1, -21.6, 21.6)):
    y0, y1 = sorted((s * 9.6, s * 12.6)); A.box((x0, y0, 3.95), (x1, y1, 4.1), grille, 2, "snwetb")
    [A.rail((a, s * 9.6, 4.1), (b, s * 9.6, 4.1), 1.05, jaune) for a, b in (((x0, -1.2), (1.2, 12.0), (13.55, x1)) if s < 0 else ((x0, -13.55), (-12.0, -1.2), (1.2, x1)))]
    for i in range(9): A.box((-21.4 + i * 5.3, s * 9.8 - .1, 0), (-21.2 + i * 5.3, s * 9.8 + .1, 3.95), acier, 1, "snwe")
A.box((-1.2, -9.6, 3.95), (1.2, 9.6, 4.1), grille, 2, "snwetb"); A.rail((-1.2, -9.6, 4.1), (-1.2, 9.6, 4.1), 1.05, jaune); A.rail((1.2, -9.6, 4.1), (1.2, 9.6, 4.1), 1.05, jaune)
p, L, s, e = flight(A, 19.9, -8.8, 0, -6.4, 0, 22, 4.1, 1.5, grille); A.rail(p + s, p + s + L + e, 1.05, jaune); A.rail(p - s, p - s + L + e, 1.05, jaune)
A.box((12.0, -9.6, 3.95), (13.55, -8.05, 4.1), grille, 2, "snwetb"); A.rail((12.0, -9.6, 4.1), (12.0, -8.05, 4.1), 1.05, jaune); A.rail((12.0, -8.05, 4.1), (13.55, -8.05, 4.1), 1.05, jaune)
p, L, s, e = flight(A, -19.9, 8.8, 0, 6.4, 0, 22, 4.1, 1.5, grille); A.rail(p - s, p - s + L + e, 1.05, jaune) if 0 else None
A.box((-13.55, 8.05, 3.95), (-12.0, 9.6, 4.1), grille, 2, "snwetb")
# Machines: tanks, a press, a conveyor with crates.
for x in (-17, -12.6, -8.2): tube(A, (x, 4.6, .5), (x, 4.6, 6.2), 1.45, blanc if x != -12.6 else rouille, 16, col=True); tube(A, (x, 4.6, 6.2), (x, 4.6, 6.9), 1.45, blanc, 16, r2=.35); tube(A, (x, 4.6, 6.8), (x, 12.6, 6.8), .16, acier, 8); [A.box((x + u - .1, 4.6 + v - .1, 0), (x + u + .1, 4.6 + v + .1, .6), acier, 1, "snwe") for u in (-1, 1) for v in (-1, 1)]
for x, m in ((6, jaune), (11.5, vert), (17, jaune)):
    A.box((x - 1.5, 3, 0), (x + 1.5, 6.2, 1.1), acier, 1.5); A.box((x - 1.5, 3, 1.1), (x - 1.0, 6.2, 3.3), m, 1.5); A.box((x + 1.0, 3, 1.1), (x + 1.5, 6.2, 3.3), m, 1.5); A.box((x - 1.6, 2.9, 3.3), (x + 1.6, 6.3, 4.4), m, 1.5); tube(A, (x, 4.6, 2.2), (x, 4.6, 3.3), .34, acier, 12); A.box((x - .7, 3.8, 1.9), (x + .7, 5.4, 2.2), acier, 1); tube(A, (x, 4.6, 4.4), (x, 4.6, 5.6), .5, rouille, 12); A.box((x + 1.55, 3.2, 1.2), (x + 1.8, 3.8, 1.9), noir, 1)
A.box((-19, -4.5, .78), (9, -3.1, .92), noir, 1.5, "snwetb"); A.box((-19, -4.62, .7), (9, -4.5, 1.02), jaune, 1.5); A.box((-19, -3.1, .7), (9, -2.98, 1.02), jaune, 1.5)
for i in range(11): A.box((-18.8 + i * 2.75, -4.5, 0), (-18.65 + i * 2.75, -4.35, .78), acier, 1, "snwe", "near"); A.box((-18.8 + i * 2.75, -3.25, 0), (-18.65 + i * 2.75, -3.1, .78), acier, 1, "snwe", "near")
for x, k in ((-16.4, 1.5), (-11.5, 1.7), (-6.2, 1.4), (1.6, 1.6), (6.4, 1.5)): put_(A, "wooden_crate_01", x, -3.8, R.uniform(-15, 15), k, .92, 300)
# Furnace at the west end, with its pipe through the roof.
A.box((-21.5, -2.6, 0), (-19.8, 1.6, 3.6), rouille, 2); A.box((-19.8, -1.5, .7), (-19.68, .5, 2.2), noir, 1); tube(A, (-20.7, -.5, 3.6), (-20.7, -.5, 14), .5, rouille, 12)
for x, y, a in ((3.5, 11.4, 180), (-4, 11.4, 180), (19, 8, -90)): put_(A, "steel_frame_shelves_01", x, y, a, .1)
for x, y, k in ((19.6, 2.8, 2.3), (19.4, 5.4, 2.2), (-3.4, 2.6, 2.2), (3.8, -8.4, 2.4), (-4.4, -8.6, 2.2)): put_(A, "wooden_crate_01", x, y, R.uniform(-20, 20), k, 0, 300)
for x in (-16, -5.5, 5.5, 16):
    # Saw teeth: glass to the north, tin to the south.
    z = 8.6 + 13 * .32 * .45; A.box((x - 2.6, -5.8, z), (x + 2.6, -5.7, z + 1.2), vitre, 2, "snwe", col=False); A.poly([(x - 2.8, -5.9, z + 1.3), (x + 2.8, -5.9, z + 1.3), (x + 2.8, -1.4, z + 1.35), (x - 2.8, -1.4, z + 1.35)], tole, 2.4, two=True)
# --- Chimney, silos, pipes on their legs, conveyor to the outside ---
A = Asset("cheminee"); A.box((-2.6, -2.6, -1.5), (2.6, 2.6, 1.2), beton, 3, "snwet"); tube(A, (0, 0, 1.2), (0, 0, 31), 1.9, SKINS[2], 18, col=True, metres=2., r2=1.2)
for z in (24.5, 28): tube(A, (0, 0, z), (0, 0, z + 1.7), 1.42 - (z - 24.5) * .03, rouge, 18, caps=False); 
for z in (10, 20): tube(A, (0, 0, z), (0, 0, z + .25), 1.75 - z * .022, acier, 18)
for i in range(58): A.bar((-.25, -2.0 + i * .0115, 1.4 + i * .5), (.25, -2.0 + i * .0115, 1.4 + i * .5), .018, acier, "near")
for x in (-.27, .27): A.bar((x, -2.02, 1.2), (x, -1.34, 30.4), .025, acier)
A = Asset("silo"); A.box((-2.7, -2.7, -1.5), (2.7, 2.7, .25), beton, 3, "snwet"); tube(A, (0, 0, .25), (0, 0, 10.2), 2.3, tolegrise, 20, col=True, metres=3.); tube(A, (0, 0, 10.2), (0, 0, 11.6), 2.36, tole, 20, r2=.3, col=True)
for z in (2.6, 5.2, 7.8): tube(A, (0, 0, z), (0, 0, z + .14), 2.36, acier, 20, caps=False)
for i in range(20): A.bar((-.22, -2.42, .6 + i * .5), (.22, -2.42, .6 + i * .5), .018, acier, "near")
for x in (-.24, .24): A.bar((x, -2.42, .3), (x, -2.42, 10.4), .024, acier)
A = Asset("tuyaux")
for k, (y, r, m) in enumerate(((-.7, .22, rouille), (0, .3, blanc), (.75, .18, jaune))): tube(A, (-6, y, 4.2 + r), (6, y, 4.2 + r), r, m, 10); [tube(A, (x, y, 4.2), (x, y, 4.2 + 2 * r + .03), r + .05, acier, 10) if 0 else None for x in ()]
for x in (-4.5, 0, 4.5): A.box((x - .1, -1.1, -1), (x + .1, -.9, 4.2), acier, 1, "snwe"); A.box((x - .1, .95, -1), (x + .1, 1.15, 4.2), acier, 1, "snwe"); A.box((x - .12, -1.2, 4.05), (x + .12, 1.25, 4.2), acier, 1); A.bar((x, -1, .4), (x, 1.05, 3.9), .035, acier)
# --- Fishing boat, bow toward -y ---
A = Asset("chalutier"); st2 = [(-7.6, .06), (-6.4, .5), (-4.4, .84), (-1.5, 1), (4, 1), (6.6, .88)]; B2, dk2 = 4.4, 1.15
def hp(i, j, s):
    y, w = st2[i]; z, k = ((-.9, .45), (.15, .82), (dk2, 1.), (dk2 + .75, 1.04))[j]; z += (1.1 if i == 0 else .75 if i == 1 else .32 if i == 2 else 0) * (j > 1); return (s * w * B2 / 2 * k, y + (.8 if i == 0 and j == 0 else .4 if i == 0 and j == 1 else 0), z)
for i in range(5):
    for j in range(3):
        for s in (-1, 1):
            q = [hp(i, j, s), hp(i + 1, j, s), hp(i + 1, j + 1, s), hp(i, j + 1, s)]; A.poly(q[::-1] if s < 0 else q, (rouge, vert, blanc)[j], 2, two=j == 2)
    A.poly([hp(i, 2, -1), hp(i, 2, 1), hp(i + 1, 2, 1), hp(i + 1, 2, -1)], bois, 2)
for a in ((0, 1), (1, 2)): A.poly([hp(5, a[0], 1), hp(5, a[0], -1), hp(5, a[1], -1), hp(5, a[1], 1)], vert if a[0] else rouge, 2)
A.box((-1.3, .6, dk2), (1.3, 3.4, dk2 + 1.1), blanc, 2, "snwe"); A.box((-1.3, .6, dk2 + 1.1), (1.3, 3.4, dk2 + 1.8), vitre, 2, "snwe"); A.box((-1.5, .3, dk2 + 1.8), (1.5, 3.7, dk2 + 1.95), rouge, 2)
A.bar((0, -1.8, dk2), (0, -1.8, dk2 + 5.6), .08, jaune); A.bar((0, -1.8, dk2 + 5.2), (0, 3.2, dk2 + 3.4), .05, jaune); A.bar((0, -1.8, dk2 + 5.5), (0, -7.2, dk2 + 1.6), .02, cable); A.bar((0, 2.6, dk2 + 1.95), (0, 2.6, dk2 + 3.6), .05, blanc); A.box((-1.2, 4.4, dk2), (1.2, 5.6, dk2 + .55), bois2, 1.5); put_(A, "Barrel_01", 1.2, -2.8, 0, .8, dk2) if "Barrel_01" in kits else 0
# --- Guard tower ---
A = Asset("mirador"); h = 5.4
for x in (-1.5, 1.5):
    for y in (-1.5, 1.5): A.bar((x, y, -1), (x, y, h + 2.4), .11, bois2, col=True)
for x in (-1.5, 1.5): A.bar((x, -1.5, .3), (x, 1.5, h - .2), .06, bois2); A.bar((x, 1.5, .3), (x, -1.5, h - .2), .06, bois2)
A.bar((-1.5, 1.5, .3), (1.5, 1.5, h - .2), .06, bois2)
A.box((-2, -2, h - .12), (2, 2, h), bois, 2)
for a, b in (((-2, 1.9), (2, 2)), ((-2, -2), (-1.9, 2)), ((1.9, -2), (2, 2)), ((-2, -2), (.6, -1.9))): A.box((*a, h), (*b, h + 1.05), bois2, 2)
q = [(-2.4, -2.4, h + 2.3), (2.4, -2.4, h + 2.3), (2.4, 2.4, h + 2.9), (-2.4, 2.4, h + 2.9)]; A.poly(q, tole, 2, two=True)
p, L, s, e = flight(A, 1.3, -9.2, 0, 0, 7.2, 22, h, 1.15, bois); A.rail(p + s, p + s + L + e, 1., bois2); A.rail(p - s, p - s + L + e, 1., bois2)
# --- Cargo ship, bow toward -y; the deck is 3.4 m above the water ---
A = Asset("cargo"); L, B, dk = 58, 11.5, 3.4
st = [(-29, .02), (-27, .36), (-23.5, .72), (-18, .95), (-12, 1), (22, 1), (27.5, .94), (29, .82)]
rows = [(-1.6, .55), (0, .86), (dk, 1.), (dk + 1.05, 1.02)]
def hullp(i, j, s):
    y, w = st[i]; z, k = rows[j]; w = w ** (1 if j > 1 else 1.35) * B / 2 * k; y2 = y - (1.4 * (z + 1.6) / 6 if i == 0 else 0); z += (1.2 if i == 0 else .7 if i == 1 else .25 if i == 2 else 0) * (j > 1)
    return (s * w, y2, z)
dist = 0
for i in range(len(st) - 1):
    g = st[i + 1][0] - st[i][0]
    for j in range(3):
        for s in (-1, 1):
            q = [hullp(i, j, s), hullp(i + 1, j, s), hullp(i + 1, j + 1, s), hullp(i, j + 1, s)]; uv = [(dist / 4, rows[j][0] / 4), ((dist + g) / 4, rows[j][0] / 4), ((dist + g) / 4, rows[j + 1][0] / 4), (dist / 4, rows[j + 1][0] / 4)]
            if s < 0: q, uv = q[::-1], uv[::-1]
            # A gap in the rail for the gangway, on the shore side.
            if j == 2 and s < 0 and i == 4:
                for a, b in ((-12, 3), (5.2, 22)):
                    A.box((-B / 2 * 1.02 - .05, a, dk), (-B / 2 * 1.02 + .05, b, dk + 1.05), rouge, 4)
                continue
            A.poly(q, acier if j == 2 else rouge if j == 0 else noir, 4, uv=uv, two=j == 2)
    q = [hullp(i, 2, -1), hullp(i, 2, 1), hullp(i + 1, 2, 1), hullp(i + 1, 2, -1)]; A.poly(q, rouille, 3)
    dist += g
q = [hullp(len(st) - 1, j, s) for j, s in ((1, 1), (1, -1), (3, -1), (3, 1))]; A.poly(q, noir, 4, two=True)
q = [hullp(len(st) - 1, j, s) for j, s in ((0, 1), (0, -1), (1, -1), (1, 1))]; A.poly(q, rouge, 4)
# Bridge: three floors, outside stairs.
for f in range(3):
    z = dk + f * 2.7; w, y0, y1 = 4.4 - f * .5, 17.5 + f * .7, 26.5
    for a, b, k in (((-w, y0), (-.7, y0 + .1), 0), ((.7, y0), (w, y0 + .1), 0), ((-w, y1 - .1), (w, y1), 1), ((-w, y0), (-w + .1, y1), 1), ((w - .1, y0), (w, y1), 1)):
        A.box((*a, z), (*b, z + 1.1), blanc, 2); A.box((*a, z + 1.9), (*b, z + 2.6), blanc, 2)
        l = (b[0] - a[0], b[1] - a[1]); n = max(1, round(max(l) / 1.5))
        for i in range(n + 1):
            c = [a[0] + (l[0] - .12) * i / n if l[0] > l[1] else a[0], a[1] + (l[1] - .12) * i / n if l[1] > l[0] else a[1]]; A.box((*c, z + 1.1), (c[0] + .12, c[1] + .12, z + 1.9), blanc, 2, "snwe")
    A.box((-.7, y0, z + 2.1), (.7, y0 + .1, z + 2.6), blanc, 2)
    A.box((-w - 1.1, y0 - 1.3, z + 2.6), (w + .15, y1 + .15, z + 2.7), acier, 3) if f == 2 else [A.box((r[0], r[1], z + 2.6), (r[2], r[3], z + 2.7), acier, 3) for r in cut((-w - 1.2, y0 - 1.2, w + 1.2, y1 + 1.3), (w + .1, 19.2, w + 1.1, 23.2) if f == 0 else (-w - 1.1, 19.2, -w - .1, 23.2))]
    if f < 2:
        k = 1 if f == 0 else -1; p, V, s, e = flight(A, k * (w + .6), 19.2, z, 0, 4, 14, 2.7, .95, grille); A.rail(p - s * k, p - s * k + V + e, 1., blanc); u = w + 1.2
        A.rail((-u, y0 - 1.2, z + 2.7), (u, y0 - 1.2, z + 2.7), 1., blanc); A.rail((-u, y0 - 1.2, z + 2.7), (-u, y1 + 1.3, z + 2.7), 1., blanc); A.rail((u, y0 - 1.2, z + 2.7), (u, y1 + 1.3, z + 2.7), 1., blanc); A.rail((-u, y1 + 1.3, z + 2.7), (u, y1 + 1.3, z + 2.7), 1., blanc); A.rail((k * (w + .1), 19.2, z + 2.7), (k * (w + .1), 23.2, z + 2.7), 1., blanc); A.rail((k * (w + .1), 19.2, z + 2.7), (k * (w + 1.1), 19.2, z + 2.7), 1., blanc)
A.box((-1.3, 22.5, dk + 8.1), (1.3, 25, dk + 11.5), rouge, 2); A.bar((0, 20.5, dk + 8.1), (0, 20.5, dk + 14), .08, blanc); A.bar((-1.6, 20.5, dk + 12.6), (1.6, 20.5, dk + 12.6), .05, blanc)
A.box((-1.6, 18.6, dk), (1.6, 19.4, dk + 1), acier, 1.5)
for y in (-19.5, 14.5):
    # Loading masts.
    A.box((-.35, y - .35, dk), (.35, y + .35, dk + 9), jaune, 2); A.bar((0, y, dk + 8.6), (0, y + (9 if y < 0 else -9), dk + 6.4), .14, jaune)
# Gangway to the quay (2.4 m high, 4 m away).
q = [(-B / 2 - 4.6, 3.1, 3.02), (-B / 2 + .1, 3.1, dk + .02), (-B / 2 + .1, 5.1, dk + .02), (-B / 2 - 4.6, 5.1, 3.02)]; q = [q[0], q[1], q[2], q[3]]; A.poly(q, grille, 1.5, two=True)
A.rail(q[0], q[1], 1., jaune); A.rail(q[3], q[2], 1., jaune)
# --- Helicopter pad ---
A = Asset("heliport"); r, n = 7.5, 24
c = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
A.poly([(x, y, .3) for x, y in c], dalle, 4)
for (x, y), (x2, y2) in zip(c, c[1:] + c[:1]):
    A.poly([(x, y, -1.5), (x2, y2, -1.5), (x2, y2, .3), (x, y, .3)], beton, 3); A.poly([(x * .92, y * .92, .312), (x2 * .92, y2 * .92, .312), (x2 * .84, y2 * .84, .312), (x * .84, y * .84, .312)], jaune, 2, col=False)
for a, b in (((-2.3, -3), (-1.5, 3)), ((1.5, -3), (2.3, 3)), ((-1.5, -.4), (1.5, .4))): A.box((*a, .3), (*b, .312), blanc, 2, "t", col=False)
for i in range(0, n, 3): A.box((c[i][0] * .97 - .08, c[i][1] * .97 - .08, .3), (c[i][0] * .97 + .08, c[i][1] * .97 + .08, .42), jaune, 1, "snwet", col=False)
# --- Quay, bridge walls and bridge pillars ---
A = Asset("quai"); X_, Y_ = 11.85, 27
A.box((-X_, -Y_, -9), (X_, Y_, 0), dalle, 5, "t"); A.box((-X_, -Y_, -9), (X_, Y_, 0), beton, 4, "snwe"); A.box((X_ - .5, -Y_, 0), (X_, Y_, .16), beton, 2, "wet"); A.box((X_ - .62, -Y_, .004), (X_ - .5, Y_, .01), jaune, 2, "t", col=False)
for y in range(-24, 27, 8): A.box((X_ - 1.35, y - .18, 0), (X_ - .99, y + .18, .5), noir, 1, "snwet"); A.box((X_ - 1.43, y - .3, .38), (X_ - .91, y + .3, .52), noir, 1, "snwetb", col=False); A.box((X_, y + 3.6, -1.8), (X_ + .28, y + 4.4, -.1), noir, 1, "snetb", col=False)
# --- Site cabins, alone or one on the other with its stairs ---
bleu = mat("Peinture bleue", "green_metal_rust", (.13, .24, .36)); creme = mat("Tole creme", "box_profile_metal_sheet", (.92, .90, .82))
def cabin(A, z, door=True):
    W, D, H, t = 3., 1.3, 2.6, .06
    A.box((-W, -D, z), (W, D, z + .14), acier, 2, "snwetb"); A.box((-W, -D, z + H - .12), (W, D, z + H), bleu, 2, "snwetb")
    for x in (-W, W - .12):
        for y in (-D, D - .12): A.box((x, y, z), (x + .12, y + .12, z + H), bleu, 2, "snwe", col=False)
    def wall(x0, x1, y, holes):
        e = x0
        for a, b, lo, hi in holes + [(x1, x1, 0, 0)]:
            A.box((e, y, z + .14), (a, y + t, z + H - .12), creme, 2.4, "sn")
            if b > a:
                if lo > .2: A.box((a, y, z + .14), (b, y + t, z + lo), creme, 2.4, "snt")
                A.box((a, y, z + hi), (b, y + t, z + H - .12), creme, 2.4, "snb")
                for u in (a, b - .05): A.box((u, y - .02, z + max(lo, .14)), (u + .05, y + t + .02, z + hi), blanc, 1, "snwe", col=False)
                if lo > .2: A.box((a, y - .02, z + lo), (b, y + t + .02, z + lo + .05), blanc, 1, "snwetb", col=False); A.box(((a + b) / 2 - .02, y, z + lo), ((a + b) / 2 + .02, y + t, z + hi), blanc, 1, "sn", col=False)
            e = b
    wall(-W + .1, W - .1, -D + .02, [(-2.3, -1.0, .95, 2.05), (.6, 1.6, .14, 2.2)]); wall(-W + .1, W - .1, D - .08, [(-.7, .7, .95, 2.05)])
    for x in (-W + .02, W - .08): A.box((x, -D + .1, z + .14), (x + t, D - .1, z + H - .12), creme, 2.4, "we")
    A.box((-2.75, .55, z + .14), (-1.5, 1.15, z + .88), bois2, 1.2); A.box((2.1, -.2, z + .14), (2.85, 1.15, z + 1.9), acier, 1.5)
    DOORS.setdefault(A.name, []).append((1.1, -D, "s")) if z < 1 else None
A = Asset("prefa"); A.box((-2.6, -1.1, -1.4), (2.6, 1.1, .12), beton, 2, "snwe"); cabin(A, .12); A.poly([(.5, -2.1, -.04), (1.7, -2.1, -.04), (1.7, -1.28, .26), (.5, -1.28, .26)], grille, 1.5, two=True)
A = Asset("prefa_double"); A.M = T((0, .8, 0)); A.box((-2.6, -1.1, -1.4), (2.6, 1.1, .12), beton, 2, "snwe"); cabin(A, .12); cabin(A, 2.76); DOORS["prefa_double"] = [(1.1, -.5, "s")]; A.poly([(.5, -2.1, -.04), (1.7, -2.1, -.04), (1.7, -1.28, .26), (.5, -1.28, .26)], grille, 1.5, two=True)
A.box((.2, -2.3, 2.72), (3., -1.3, 2.86), grille, 2, "snwetb"); A.rail((.2, -2.28, 2.86), (3., -2.28, 2.86), 1.05, jaune); A.rail((3., -2.28, 2.86), (3., -1.3, 2.86), 1.05, jaune)
for x in (.25, 2.95): A.bar((x, -2.25, -1), (x, -2.25, 2.75), .04, acier)
for i in range(13): A.box((-3.3 + i * .27, -2.3, i * .22 - .02), (-3.3 + i * .27 + .3, -1.42, i * .22 + .06), grille, 1.5, "snwetb", "near", col=False)
A.poly([(-3.6, -2.3, -.1), (.25, -2.3, 2.84), (.25, -1.4, 2.84), (-3.6, -1.4, -.1)], grille, 2, "", True, two=True); A.poly([(-3.3, -2.3, .1), (.2, -2.3, 2.76), (.2, -1.4, 2.76), (-3.3, -1.4, .1)], grille, 2, "far", False, two=True); A.rail((-3.4, -2.28, .05), (.2, -2.28, 2.86), 1., jaune)
# --- Building under construction: slabs, pillars, open stairs, scaffold ---
A = Asset("chantier"); X, Y, F = 12., 7.5, 3.3; A.box((-X - .3, -Y - .3, -1.6), (X + .3, Y + .3, .1), dalle, 4, "snwet")
hs = (-3., 2.6, 3., 4.4)
for f in range(1, 4):
    z = .1 + F * f
    for r in cut((-X, -Y, X, Y), (hs[0], hs[1], hs[2], hs[3])) if f < 4 else [(-X, -Y, X, Y)]:
        if f == 3 and r[2] <= hs[0] + .01 and r[0] < -X + .1: r = (-4, r[1], r[2], r[3])
        A.box((r[0], r[1], z - .24), (r[2], r[3], z), beton, 3.5, "snwetb")
    for i in range(21): A.box((hs[0] + i * .285, hs[1] + .05, z - F + max(0, (i - 1.5) * F / 21)), (hs[0] + i * .285 + .29, hs[3] - .05, z - F + (i + 1) * F / 21), beton, 2, "snwetb", "near far", col=False)
    A.poly([(hs[0] - .3, hs[1], z - F - .02), (hs[2], hs[1], z), (hs[2], hs[3], z), (hs[0] - .3, hs[3], z - F - .02)], beton, 2, "", True, two=True)
    A.rail((hs[0], hs[1] - .02, z), (hs[2], hs[1] - .02, z), 1., jaune); A.rail((hs[0], hs[1], z), (hs[0], hs[3], z), 1., jaune)
    for x0, y0, x1, y1 in ((-X, -Y, X, -Y), (X, -Y, X, Y), (X, Y, -X, Y)) + (((-X, Y, -X, -Y),) if f < 3 else ((-4, Y, -4, -Y),)):
        if f == 3: x0, x1 = max(x0, -4), max(x1, -4)
        A.rail((x0, y0, z), (x1, y1, z), 1.0, jaune)
for f in range(3):
    for i in range(5):
        for j in range(3):
            x, y = -X + .4 + i * (2 * X - .8) / 4, -Y + .4 + j * (2 * Y - .8) / 2
            if f == 2 and x < -5: 
                for u in (-.12, .12): A.bar((x + u, y + u, .1 + F * f), (x + u, y + u, 1.3 + F * f), .015, rouille); A.bar((x + u, y - u, .1 + F * f), (x + u, y - u, 1.2 + F * f), .015, rouille)
                continue
            A.box((x - .2, y - .2, .1 + F * f), (x + .2, y + .2, F * (f + 1) - .1), beton, 2, "snwe")
for z, a, b, y in ((.1, -11.6, -6.4, 7.1), (.1, 6.4, 11.6, 7.1), (.1, .4, 5.6, -7.3), (3.4, -11.6, -6.2, -7.3), (3.4, 6.4, 11.6, 7.1)): A.box((a, y, z), (b, y + .2, z + (1.5 if y < 0 else 2.96)), SKINS[1], 3)
for x, z in ((-6, .1), (6, .1), (6, 3.4)): A.box((x - .1, -7.1, z), (x + .1, -2.2, z + 2.96), SKINS[1], 3)
for i in range(6):  # scaffold on the south side
    for y in (-8.6, -9.6): A.bar((-11 + i * 2.2, y, -.6), (-11 + i * 2.2, y, 8.6), .03, acier)
for z in (3.4, 6.7): A.box((-11.1, -9.6, z - .06), (.1, -7.55, z), bois2, 2, "snwetb"); A.rail((-11, -9.6, z), (0, -9.6, z), 1., acier); A.rail((0, -9.6, z), (0, -7.6, z), 1., acier); A.rail((-11, -9.6, z), (-11, -7.6, z), 1., acier)
A.whole("wooden_crate_01", T((8, 0, .1)) @ Matrix.Scale(1.5, 4), 600, 0, "near", True); A.whole("cardboard_box_01", T((-8, 1, 3.4)) @ Matrix.Scale(1.8, 4), 300, 0, "near", True)
A.lamps += [A.M @ Vector((x, 0, z)) for x in (-6, 6) for z in (2.4, 5.6)]
DOORS["chantier"] = [(-3, -7.5, "s"), (12, 0, "e"), (-12, 0, "w")]
# --- Petrol station ---
A = Asset("station"); A.box((-8, -6.5, -1.4), (8, 6.5, .08), dalle, 4, "snwet")
for x in (-5, 5): A.box((x - .22, -3.4, .08), (x + .22, -2.96, 4.6), blanc, 2, "snwe")
A.box((-7.4, -6, 4.6), (7.4, -.6, 5.2), blanc, 3, "snwetb"); A.box((-7.45, -6.05, 4.72), (7.45, -.55, 5.02), rouge, 3, "snwe", col=False)
for x in (-2.2, 2.2):
    A.box((x - 1.3, -3.7, .08), (x + 1.3, -2.7, .24), beton, 2, "snwet")
    for u in (-.6, .6): A.box((x + u - .32, -3.45, .24), (x + u + .32, -2.95, 1.75), rouge, 1.5); A.box((x + u - .24, -3.47, 1.05), (x + u + .24, -2.93, 1.55), noir, 1, "sn", col=False); A.bar((x + u + .34, -3.2, 1.2), (x + u + .34, -3.2, .5), .025, noir)
def pane(a, b, y, lo, hi, m): A.box((a, y, lo), (b, y + .16, hi), m, 2.4)
for a, b, lo, hi in ((-7, -5.6, .08, 3.4), (-5.6, -2.6, .08, .9), (-5.6, -2.6, 2.5, 3.4), (-2.6, -.6, .08, 3.4), (-.6, .8, 2.4, 3.4), (.8, 2.4, .08, 3.4), (2.4, 5.6, .08, .9), (2.4, 5.6, 2.5, 3.4), (5.6, 7, .08, 3.4)): pane(a, b, 1.6, lo, hi, beton)
for a, b, lo, hi in ((-7, 3.6, .08, 3.4), (3.6, 4.8, 2.3, 3.4), (4.8, 7, .08, 3.4)): pane(a, b, 6.2, lo, hi, beton)
for x in (-7, 6.84): A.box((x, 1.6, .08), (x + .16, 6.36, 3.4), beton, 2.4)
A.box((-7.3, 1.2, 3.4), (7.3, 6.5, 3.62), roof, 3, "snwetb"); A.box((-7.35, 1.15, 3.3), (7.35, 1.25, 3.75), rouge, 3, "snwetb", col=False)
for x in (-5.4, -3.2): A.whole("steel_frame_shelves_01", T((x, 4.4, .08)) @ turn(90) @ Matrix.Scale(.1, 4), 500, 0, "near", True)
A.box((1.6, 3.4, .08), (4.2, 4.0, 1.12), bois2, 1.5); A.lamps += [Vector((x, 3.8, 2.6)) for x in (-4, 4)]
DOORS["station"] = [(.1, 1.6, "s"), (4.2, 6.36, "n")]
# --- Church with its tower: seen from everywhere ---
def vitrail():
    q = f"{OUT}/Textures/vitrail.jpg"; g = random.Random(9); i = Image.new("RGB", (256, 700), (18, 18, 20)); d = ImageDraw.Draw(i); C = [(150, 30, 28), (24, 60, 140), (196, 140, 34), (36, 110, 70), (110, 40, 110), (190, 190, 170), (30, 90, 150)]
    for y in range(0, 700, 50):
        for x in range(0, 256, 64):
            o = 32 if (y // 50) % 2 else 0; c = g.choice(C); d.polygon([(x + o, y + 3), (x + o + 29, y + 25), (x + o, y + 47), (x + o - 29, y + 25)], fill=c); c = g.choice(C); d.polygon([(x + o + 32, y + 28), (x + o + 61, y + 50), (x + o + 32, y + 72), (x + o + 3, y + 50)], fill=c)
    for c, r, f in (((128, 170), 74, (18, 18, 20)), ((128, 170), 68, (200, 150, 40)), ((128, 170), 52, (30, 60, 140)), ((128, 170), 24, (170, 34, 30))): d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=f)
    d.rectangle([124, 300, 132, 600], fill=(210, 170, 70)); d.rectangle([84, 390, 172, 398], fill=(210, 170, 70)); i.save(q, quality=92); return q
verre = pbr("Vitrail", vitrail(), None, .25)
def cadran(d): 
    d.ellipse([6, 6, 249, 249], fill=(226, 220, 200), outline=(40, 38, 34), width=9)
    for k in range(12): a = k * math.pi / 6; d.line([128 + 88 * math.sin(a), 128 - 88 * math.cos(a), 128 + 108 * math.sin(a), 128 - 108 * math.cos(a)], fill=(30, 28, 26), width=9 if k % 3 == 0 else 5)
    d.line([128, 128, 128 + 58, 128 - 34], fill=(20, 20, 20), width=10); d.line([128, 128, 128 - 26, 128 - 86], fill=(20, 20, 20), width=7)
horloge = label("horloge", (256, 256), (120, 112, 98), cadran, .6)
A = Asset("eglise"); W, y0, y1, H = 4.4, -6., 10.4, 5.6; A.M = T((0, 0, .12)); A.box((-W - .35, -10.8, -1.9), (W + .35, y1 + .35, 0), pierre, 2.2, "snwe"); A.box((-W - .35, -10.8, -.02), (W + .35, y1 + .35, 0), dalle, 2, "t")
S = cotes(-W, y0, W, y1); L = y1 - y0; WY = [-5.9, -2., 1.9, 5.8]
for k in "ew": mur(A, *S[k], H, pierre, clair, [(c - .55, c + .55, 1.5, 4.3, 1) for c in WY], .4, 2.4)
mur(A, *S["n"], H, pierre, clair, [(-.95, .95, 0, 3., 1)], .4, 2.4); mur(A, *S["s"], H, pierre, clair, [(-1.05, 1.05, 0, 2.9, 1)], .4, 2.4)
for k in "ew":
    b = A.M; A.M = b @ S[k][0]
    for c in WY:
        A.poly([(c - .56, .2, 1.48), (c + .56, .2, 1.48), (c + .56, .2, 4.32), (c - .56, .2, 4.32)], verre, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], two=True); A.box((c - .72, -.12, 1.4), (c + .72, .05, 1.5), taille, 1.2, "swetb", col=False)
    for c in (-7.7, -3.95, -.05, 3.85, 7.7):                                               # buttresses
        A.box((c - .28, -.62, -1.2), (c + .28, 0, 3.4), pierre, 2.4, "swe"); A.poly([(c - .32, -.68, 3.38), (c + .32, -.68, 3.38), (c + .32, .0, 4.3), (c - .32, .0, 4.3)], taille, 1.2)
        for x in (-.28, .28): A.poly([(c + x, -.62, 3.4), (c + x, 0, 3.4), (c + x, 0, 4.25)], pierre, 2.4, two=True)
    A.box((-L / 2, -.06, H - .28), (L / 2, 0, H), taille, 1.2, "stb", col=False); A.M = b
for k in "sn":
    b = A.M; A.M = b @ S[k][0]
    for s in (-1, 1): angle(A, s * W, s, 0, H)
    A.M = b
rz = H + 4.6
for y, f in ((y0, -1), (y1, 1)):
    for u, m in ((0, pierre), (-.4 * f, clair)): q = [(W * f, y + u, H), (-W * f, y + u, H), (0, y + u, rz)]; A.poly(q, m, 2.4, two=True)
b = A.M; A.M = b @ T((0, y1, 6.6)) @ turn(180); A.poly([(math.cos(a) * .95, -.05, .9 + math.sin(a) * .95) for a in [i * math.pi / 8 for i in range(16)]], taille, 1.2, col=False); A.poly([(math.cos(a) * .78, -.06, .9 + math.sin(a) * .78) for a in [i * math.pi / 8 for i in range(16)]], verre, uv=[(.5 + .5 * math.cos(a), .757 + .18 * math.sin(a)) for a in [i * math.pi / 8 for i in range(16)]], col=False); A.M = b
g = math.hypot(W + .5, rz - H + .5)
for s in (-1, 1):
    e = H - .5; q = [(s * (W + .5), y0 - .25, e), (s * (W + .5), y1 + .45, e), (0, y1 + .45, rz + .02), (0, y0 - .25, rz + .02)]; uv = [(0, 0), (17.1 / 2, 0), (17.1 / 2, g / 2), (0, g / 2)]
    A.poly([(x, y, z + .1) for x, y, z in (q if s > 0 else q[::-1])], ardoise, 2, uv=uv if s > 0 else uv[::-1]); A.poly(q[::-1] if s > 0 else q, bois2, 2)
    A.bar((s * (W + .52), y0 - .25, e + .05), (s * (W + .52), y1 + .45, e + .05), .08, zinc)
    for y in (y0 - .25, y1 + .45): A.bar((s * (W + .5), y, e + .04), (0, y, rz + .06), .09, bois2)
A.bar((0, y0 - .3, rz + .12), (0, y1 + .5, rz + .12), .1, zinc)
for y in (-4, -.05, 3.85, 8.): A.bar((-W, y, H - .1), (W, y, H - .1), .12, bois); A.bar((0, y, H), (0, y, rz - .3), .1, bois, "near"); [A.bar((s * W * .97, y, H - .1), (0, y, rz - .3), .1, bois) for s in (-1, 1)]; [A.bar((s * W * .5, y, H), (0, y, H + 2.1), .07, bois, "near") for s in (-1, 1)]
DOORS["eglise"] = [(0, -10.6, "s"), (0, y1, "n")]
r, c0 = 2.4, -8.2; tz = 15.6; K = cotes(-r, c0 - r, r, c0 + r)
for k in "snwe":
    h = [(-.9, .9, 0, 3.1, 1)] if k == "s" else [(-1.05, 1.05, 0, 2.9, 1)] if k == "n" else [(-.35, .35, 2.2, 4., 1)]
    mur(A, *K[k], 11., pierre, clair, h, .45, 2.4); b = A.M; A.M = b @ T((0, 0, 11.)); mur(A, *K[k], tz - 11., pierre, pierre, [(-1.25, -.2, .9, 3.4, 1), (.2, 1.25, .9, 3.4, 1)], .4, 2.4); A.M = b @ K[k][0]
    for s in (-1, 1): angle(A, s * r, s, 0, tz - .3)
    for z in (5.6, 10.9, tz - .3): A.box((-r - .1, -.1, z), (r + .1, 0, z + .28), taille, 1.2, "swetb", col=False)
    if k in "we": A.poly([(-.36, .2, 2.18), (.36, .2, 2.18), (.36, .2, 4.02), (-.36, .2, 4.02)], verre, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], two=True)
    A.poly([(-.95, -.05, 7.6), (.95, -.05, 7.6), (.95, -.05, 9.5), (-.95, -.05, 9.5)], horloge, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
    if k == "s":
        for s in (-1, 1): A.box((s * 1.42 - .2, -.35, 0), (s * 1.42 + .2, 0, 3.0), taille, 1.2, "swet"); A.box((s * .92 - .04, .3, .02), (s * .92 + .04, 1.2, 2.3), porte, 1.2, "snwet", col=False)
        A.box((-1.8, -.45, 3.3), (1.8, 0, 3.55), taille, 1.2, "swetb", col=False); A.poly([(-1.75, -.42, 3.55), (1.75, -.42, 3.55), (0, -.42, 4.5)], pierre, 2.4, two=True, col=False)
        for s in (-1, 1): A.poly([(s * 1.9, -.5, 3.5), (s * 1.9, .0, 3.5), (0, .0, 4.6), (0, -.5, 4.6)], ardoise, 2, two=True, col=False)
        for i in range(3): A.box((-1.6 - .3 * i, -.5 - .34 * i, -1.2), (1.6 + .3 * i, 0, -.13 * i - .02), taille, 1.2, "swet", col=i == 0)
    A.M = b
A.box((-r, c0 - r, 11.0), (-.6, c0 + r, 11.12), bois2, 2, "tb"); A.box((-.6, c0 - r, 11.0), (r, c0 + .7, 11.12), bois2, 2, "tb"); A.box((.6, c0 + .7, 11.0), (r, c0 + r, 11.12), bois2, 2, "tb"); A.box((-r - .2, c0 - r - .2, tz), (r + .2, c0 + r + .2, tz + .2), taille, 1.2, "snwetb")
for i in range(4):
    a, b = [((-1, -1), (1, -1), (1, 1), (-1, 1))[(i + k) % 4] for k in (0, 1)]; f = lambda p, d, z: (p[0] * d, c0 + p[1] * d, z); A.poly([f(a, r + .3, tz + .2), f(b, r + .3, tz + .2), f(b, 1.5, tz + 1.5), f(a, 1.5, tz + 1.5)], ardoise, 2); A.poly([f(a, 1.5, tz + 1.5), f(b, 1.5, tz + 1.5), (0, c0, tz + 8.2)], ardoise, 2)
A.bar((0, c0, tz + 8.), (0, c0, tz + 9.9), .06, acier); A.bar((-.5, c0, tz + 9.2), (.5, c0, tz + 9.2), .06, acier)
tube(A, (0, c0, 14.), (0, c0, 12.7), .28, rouille, 12, "near far", r2=.6, metres=1.); A.bar((-r, c0, 14.05), (r, c0, 14.05), .1, bois)
for y in (-2.4, -.8, .8, 2.4, 4.):
    for x in (-2.4, 2.4): A.box((x - 1.3, y, .42), (x + 1.3, y + .4, .5), bois, 1.5); A.box((x - 1.3, y + .36, .5), (x + 1.3, y + .42, 1.0), bois, 1.5); A.box((x - 1.36, y, 0), (x - 1.28, y + .44, 1.05), bois2, 1.5); A.box((x + 1.28, y, 0), (x + 1.36, y + .44, 1.05), bois2, 1.5)
A.box((-3.6, 6.2, 0), (3.6, 7.6, .16), dalle, 2, "snwet"); A.box((-1.2, 6.5, .16), (1.2, 7.2, 1.15), taille, 1.2); A.box((-1.35, 6.4, 1.15), (1.35, 7.3, 1.25), taille, 1.2); A.box((-.06, 6.75, 1.25), (.06, 6.9, 2.35), bois, 1); A.box((-.36, 6.75, 1.85), (.36, 6.9, 1.98), bois, 1)
for x in (-1., 1.): tube(A, (x, 6.85, 1.25), (x, 6.85, 1.6), .04, boisblanc, 8, "near")
A.lamps += [Vector((0, y, 4)) for y in (-3, 3, 8)]
A = Asset("parapet"); A.box((-1.04, -.13, -.55), (1.04, .13, .72), beton, 2.4, "snwetb"); A.bar((-1.04, 0, .98), (1.04, 0, .98), .04, acier); A.bar((0, 0, .7), (0, 0, .98), .04, acier); A.hull((-1.04, -.13, .6), (1.04, .13, 1.05))
A = Asset("perron")
for i in range(6): A.box((-1.15, -.3 * (i + 1), -2.2), (1.15, -.3 * i, -.02 - .25 * i), beton, 2, "snwet", col=False)
A.poly([(-1.15, -1.95, -1.6), (1.15, -1.95, -1.6), (1.15, .05, 0), (-1.15, .05, 0)], beton, 2, "", True); A.hull((-1.15, -1.7, -2.2), (-1.05, 0, -1.4)); A.hull((1.05, -1.7, -2.2), (1.15, 0, -1.4))
A = Asset("pile"); A.box((-.55, -2.9, -11), (.55, 2.9, -.9), beton, 3, "snwe"); A.box((-.8, -3.5, -1.3), (.8, 3.5, -.45), beton, 3, "snwetb")
# --- Wall of a garden, ruin of a wall ---
A = Asset("muret"); A.box((-1.5, -.12, -.8), (1.5, .12, 1.25), SKINS[1], 3, "snwe"); A.box((-1.52, -.17, 1.25), (1.52, .17, 1.35), beton, 2, "snwetb")
# --- Field shop and things to pick up ---
def camo(d):
    r = random.Random(8); d.rectangle([0, 0, 512, 512], fill=(74, 80, 54))
    for c in ((52, 58, 38), (98, 92, 64), (40, 40, 30)):
        for _ in range(26):
            x, y, w = r.uniform(0, 512), r.uniform(0, 512), r.uniform(18, 46)
            for _ in range(7): x += r.uniform(-30, 30); y += r.uniform(-14, 14); d.ellipse([x - w, y - w * .5, x + w, y + w * .5], fill=c)
bache = label("bache", (512, 512), (74, 80, 54), camo, .95)
A = Asset("shop"); sign = label("panneau", (512, 128), (38, 44, 30), lambda d: (d.rectangle([5, 5, 506, 122], outline=(214, 208, 186), width=5), text(d, (256, 66), "RAVITAILLEMENT", 50, (222, 216, 194))))
def roof(u, v): return (-2.7 + 5.4 * u, -2.2 + 4.4 * v, 2.72 - .34 * math.sin(math.pi * u) * math.sin(math.pi * v) + .38 * math.cos(math.pi * (v - .5)) - .10 * abs(math.sin(math.pi * 3 * u)))
for i in range(12):
    for j in range(8):
        q = [roof((i + a) / 12, (j + b) / 8) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; w = [(p[0] / 3, p[1] / 3) for p in q]
        for k in ((0, 1, 2), (0, 2, 3)): A.poly([q[c] for c in k], bache, 3, uv=[w[c] for c in k], two=True, col=False)
q = [(-2.7, 2.2, .1), (2.7, 2.2, .1), (2.7, 2.2, 2.7), (-2.7, 2.2, 2.7)]; A.poly(q, bache, 3, two=True)
for x in (-2.65, 0, 2.65):
    for y in (-2.15, 2.15):
        if x or y > 0: A.bar((x, y, 0), (x, y, 2.75), .035, acier); A.hull((x - .05, y - .05, 0), (x + .05, y + .05, 2.7))
        if x: A.bar((x, y, 2.7), (x * 1.42, y * 1.45, 0), .008, noir, "near")
A.box((-1.9, -1.35, .92), (1.9, -.65, .98), bois, 1.5); A.box((-1.85, -1.28, .05), (1.85, -1.22, .92), bois2, 1.2)
for x in (-1.82, 0, 1.82): A.box((x - .04, -1.2, 0), (x + .04, -.7, .92), bois2, 1.2)
A.hull((-1.9, -1.35, 0), (1.9, -.65, .98)); A.poly([(-1.2, -1.29, .32), (1.2, -1.29, .32), (1.2, -1.29, .84), (-1.2, -1.29, .84)], sign, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
A.poly([(-1.3, -2.24, 2.45), (1.3, -2.24, 2.45), (1.3, -2.24, 3.05), (-1.3, -2.24, 3.05)], sign, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], two=True); A.bar((-1.2, -2.2, 0 + 2.4), (1.2, -2.2, 2.4), .02, acier)
for z in (.5, 1.15, 1.8): A.box((-2.3, 1.45, z), (2.3, 2.05, z + .04), bois2, 1.3)
for x in (-2.3, -.02, 2.26): A.box((x, 1.5, 0), (x + .04, 2.0, 2.1), acier, 1)
A.hull((-2.3, 1.45, 0), (2.3, 2.05, 2.1)); rs = random.Random(3)
# Laptop on the counter.
A.box((-.2, -1.15, .98), (.2, -.87, 1.0), noir, 1); A.poly([(.2, -1.17, 1.0), (-.2, -1.17, 1.0), (-.2, -1.25, 1.27), (.2, -1.25, 1.27)], noir, 1, two=True)
def can(A, m, x, y, z, s=1., a=0.):
    k = A.M; A.M = k @ T((x, y, z)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Scale(s, 4)
    A.box((-.15, -.075, 0), (.15, .075, .16), vert, .8, "ewtb", col=False)
    for y0, n in ((-.075, 1), (.075, -1)): A.poly([(-.15 * n, y0, 0), (.15 * n, y0, 0), (.15 * n, y0, .16), (-.15 * n, y0, .16)], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
    A.box((-.156, -.081, .16), (.156, .081, .19), vert, .8, col=False); A.bar((-.07, 0, .215), (.07, 0, .215), .008, acier); A.bar((-.07, 0, .19), (-.07, 0, .215), .008, acier); A.bar((.07, 0, .19), (.07, 0, .215), .008, acier); A.box((.15, -.03, .05), (.165, .03, .17), acier, .5, col=False); A.M = k
CAN = {c: label("mun" + c, (256, 136), (62, 70, 44), lambda d, t=t, u=u: (text(d, (128, 50), t, 44, (226, 190, 70)), text(d, (128, 100), u, 22, (214, 208, 186)))) for c, t, u in (("556", "5.56", "CARTOUCHES"), ("762", "7.62", "CARTOUCHES"), ("9", "9 MM", "CARTOUCHES"))}
for z in (.54, 1.19, 1.84):
    x = -2.1
    while x < 2.1:
        if rs.random() < .78: can(A, CAN[rs.choice(list(CAN))], x, 1.7, z, 1.15, rs.uniform(-.12, .12))
        x += rs.uniform(.38, .55)
can(A, CAN["762"], 1.3, -1.0, .98, 1.15, .3); can(A, CAN["556"], -1.35, -.95, .98, 1.15, -.2)
for c in CAN: can(Asset("munitions_" + c), CAN[c], 0, 0, 0, 1.15)
pl = label("plaque", (256, 320), (44, 47, 44), lambda d: (d.rectangle([14, 14, 241, 305], outline=(70, 74, 68), width=6), text(d, (128, 130), "PLAQUE", 40, (206, 200, 178)), text(d, (128, 185), "NIVEAU III", 24, (226, 190, 70))), .55)
A = Asset("plaque")
for k, z in enumerate((0, .035)):
    A.M = T((.03 * k, .02 * k, z)) @ Matrix.Rotation(.16 * k, 4, "Z"); o = [(-.17, -.20), (.17, -.20), (.17, .12), (.10, .20), (-.10, .20), (-.17, .12)]
    A.poly([(x, y, .03) for x, y in o], pl, uv=[(x / .34 + .5, y / .40 + .5) for x, y in o], col=False)
    for i in range(6): a, b = o[i], o[(i + 1) % 6]; A.poly([(*a, 0), (*b, 0), (*b, .03), (*a, .03)], noir, 1, col=False)
A = Asset("soin"); cx = label("croix", (256, 192), (58, 72, 44), lambda d: (d.rectangle([108, 36, 148, 156], fill=(228, 226, 214)), d.rectangle([68, 76, 188, 116], fill=(228, 226, 214))), .95)
A.box((-.16, -.12, .0), (.16, .12, .11), bache, 1, "ewsn", col=False); A.poly([(-.16, -.12, .11), (.16, -.12, .11), (.16, .12, .11), (-.16, .12, .11)], cx, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False)
for y in (-.123, .121): A.box((-.12, y, .03), (.12, y + .002, .08), noir, 1, col=False)
A.bar((-.05, .13, .06), (-.05, .17, .06), .008, noir); A.bar((-.05, .17, .06), (.05, .17, .06), .008, noir); A.bar((.05, .17, .06), (.05, .13, .06), .008, noir)
bl = label("billet", (256, 112), (142, 156, 120), lambda d: (d.rectangle([8, 8, 247, 103], outline=(66, 84, 58), width=4), d.ellipse([96, 24, 160, 88], outline=(66, 84, 58), width=4), text(d, (128, 57), "100", 28, (52, 70, 46)), text(d, (40, 30), "100", 18, (52, 70, 46)), text(d, (214, 84), "100", 18, (52, 70, 46))), .95)
side = label("tranche", (64, 32), (170, 176, 150), lambda d: [d.line([0, y, 64, y], fill=(120, 128, 104)) for y in range(0, 32, 3)], .95)
A = Asset("argent")
for x, y, z, a in ((-.07, 0, 0, .1), (.08, .015, 0, -.2), (0, 0, .045, .35)):
    A.M = T((x, y, z)) @ Matrix.Rotation(a, 4, "Z"); A.box((-.115, -.05, 0), (.115, .05, .045), side, .1, "snwe", col=False); A.poly([(-.115, -.05, .045), (.115, -.05, .045), (.115, .05, .045), (-.115, .05, .045)], bl, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], col=False); A.box((-.02, -.0505, .0), (.02, .0505, .0455), cx, 4, "snt", col=False)
A.M = Matrix()
# Nothing to place: brings along the other skins of the houses.
A = Asset("echantillon")
for i, m in enumerate(VARIANTS): A.poly([(i, 0, 0), (i + .5, 0, 0), (i, .5, 0)], m, 1, "near", False)
write("batiments", 1024); json.dump(DOORS, open(OUT + "/portes.json", "w"))
