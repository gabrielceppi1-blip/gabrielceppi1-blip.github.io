"""Walls with real openings, framed windows, shutters, arches, stone corners: shared by the houses and the places."""
from outils import *
from PIL import ImageDraw, ImageFont, ImageFilter


FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def label(name, size, back, draw, rough=.7, metal=0.):
    """A small painted picture, with a little dirt."""
    im = Image.new("RGB", size, back); draw(ImageDraw.Draw(im)); a = np.asarray(im).astype(np.float32); g = np.random.default_rng(5)
    n = np.asarray(Image.fromarray((g.random((size[1] // 6, size[0] // 6)) * 255).astype(np.uint8)).resize(size, Image.BICUBIC)).astype(np.float32) / 255; a = a * (.80 + .28 * n)[..., None]
    p = f"{OUT}/Textures/{name}.jpg"; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p, quality=93); return pbr("Etiquette " + name, p, rough=rough, metal=metal)
def text(d, xy, t, s, c): d.text(xy, t, font=ImageFont.truetype(FONT, s), fill=c, anchor="mm")


def tube(A, a, b, r, m, n=14, layers="near far", col=False, metres=2., caps=True, r2=None):
    """A round pipe, tank or chimney between two points."""
    a, b = Vector(a), Vector(b); u = (b - a).normalized(); s = u.cross(Vector((0, 0, 1)) if abs(u.z) < .9 else Vector((1, 0, 0))).normalized(); t = u.cross(s); r2 = r if r2 is None else r2; L = (b - a).length
    c = lambda i, p, k: p + (s * math.cos(2 * math.pi * i / n) + t * math.sin(2 * math.pi * i / n)) * k
    for i in range(n):
        q = [c(i, a, r), c(i + 1, a, r), c(i + 1, b, r2), c(i, b, r2)]; w = 2 * math.pi * r / metres
        A.poly(q, m, metres, layers, col, uv=[(w * i / n, 0), (w * (i + 1) / n, 0), (w * (i + 1) / n, L / metres), (w * i / n, L / metres)])
    if caps: A.poly([c(i, b, r2) for i in range(n)], m, metres, layers, col); A.poly([c(i, a, r) for i in range(n)][::-1], m, metres, layers, False)


def flight(A, x, y, z, dx, dy, n, rise, w, m, layers="near far"):
    """Metal stairs along x or y; collisions are a slope."""
    L = Vector((dx, dy, 0)); s = Vector((-dy, dx, 0)).normalized() * w / 2; p = Vector((x, y, z))
    for i in range(n):
        q = p + L * ((i + .5) / n) + Vector((0, 0, rise * (i + 1) / n)); u = L.normalized() * (L.length / n * .55)
        c = [q - u - s, q + u - s, q + u + s, q - u + s]; A.poly(c, m, 1.5, "near", False); A.poly([v - Vector((0, 0, .04)) for v in c[::-1]], m, 1.5, "near", False)
        A.poly([c[3], c[0], c[0] - Vector((0, 0, .05)), c[3] - Vector((0, 0, .05))], m, 1.5, "near", False)
    e = Vector((0, 0, rise))
    for k in (-1, 1): A.bar(p + s * k, p + L + e + s * k, .06, m, layers)
    c = [p - s - L.normalized() * .25, p + L + e - s, p + L + e + s, p + s - L.normalized() * .25]; A.poly(c, m, 2, "far" if "far" in layers else "", False)
    a, b, up = p - L * (1.1 / n), p + L * (1 - 1.1 / n) + e, Vector((0, 0, .01))                       # over the edge of every step, flat on the last one
    for q in ([a - s, b - s, b + s, a + s], [b - s, p + L * 1.02 + e - s, p + L * 1.02 + e + s, b + s]): q = [v + up for v in q]; A.poly(q, m, 2, "", True); A.poly(q[::-1], m, 2, "", True)
    return p, L, s, e


doublure = pbr("Tole blanche", (.62, .63, .62), rough=.5, metal=.2)
def hall(name, W, D, H, skin, metres, gate, windows, archroof, roofm, sidedoors, inside=None, leaves=None, bare=()):
    """A big open hall. gate: (side, middle, width, height). inside: the lining of the walls, leaves: the doors, bare: sides whose gate has its own shutter."""
    inside = inside or skin; leaves = leaves or tolegrise
    A = Asset(name); A.M = T((0, 0, .1)); w, d, t = W / 2, D / 2, .18
    A.box((-w - .1, -d - .1, -2.), (w + .1, d + .1, 0), beton, 4, "snwet")
    def side(M, L, holes):
        """Wall along x from -L/2 to L/2 with holes (a, b, low, high)."""
        k = A.M; A.M = A.M @ M; x = -L / 2
        for a, b, lo, hi in sorted(holes) + [(L / 2, L / 2, 0, 0)]:
            if a - x > .01: A.box((x, 0, 0), (a, t, H), skin, metres, "swe"); A.box((x, 0, 0), (a, t, H), inside, metres, "n")
            if b > a:
                if H - hi > .01: A.box((a, 0, hi), (b, t, H), skin, metres, "sb"); A.box((a, 0, hi), (b, t, H), inside, metres, "n")
                if lo > 0: A.box((a, 0, 0), (b, t, lo), skin, metres, "st"); A.box((a, 0, 0), (b, t, lo), inside, metres, "n")
                for p in (a, b): A.box((p - .1, -.05, lo), (p + .1, t + .05, hi), acier, 1.5, "snwe", col=False)
                A.box((a, -.05, hi - .1), (b, t + .05, hi + .1), acier, 1.5, "snb", col=False)
                if lo > 0:
                    for i in range(1, int((b - a) / 1.1)): A.bar((a + i * 1.1, .09, lo), (a + i * 1.1, .09, hi), .025, acier)
                    A.bar((a, .09, (lo + hi) / 2), (b, .09, (lo + hi) / 2), .03, acier); A.box((a, .08, lo), (b, .1, hi), vitre, 2, "sn", col=False) if 0 else None
            x = b
        A.M = k
    S = dict(s=(T((0, -d, 0)), W), n=(T((0, d, 0)) @ turn(180), W), e=(T((w, 0, 0)) @ turn(90), D), w=(T((-w, 0, 0)) @ turn(-90), D))
    for k, (M, L) in S.items():
        h = [(m - g / 2, m + g / 2, 0, hh) for s, m, g, hh in gate if s == k] + [(m - .75, m + .75, 0, 2.35) for s, m in sidedoors if s == k]
        for a in range(windows.get(k, 0)):
            m = -L / 2 + L * (a + .5) / windows[k]; q = (m - 1.6, m + 1.6, H - 1.9, H - .5)
            if not any(g[0] - .4 < q[1] and g[1] + .4 > q[0] for g in h): h.append(q)      # never over a door: the wall under the window would close it
        side(M, L, h); keep = A.M; A.M = A.M @ M
        for q, m, g, hh in gate:                            # two big leaves pushed aside on their rail
            if q != k or k in bare: continue
            a, b = m - g / 2, m + g / 2; u = min(g / 2, a + L / 2, L / 2 - b)
            if u < 1: continue
            A.box((a - u, -.3, hh + .02), (b + u, -.05, hh + .2), acier, 1.5, "snwetb", col=False)
            for x0, x1 in ((a - u, a), (b, b + u)):
                A.box((x0, -.24, .06), (x1, -.12, hh + .05), leaves, 2.4, "snwetb")
                for z in (.06, hh * .5, hh - .12): A.box((x0, -.27, z), (x1, -.24, z + .14), acier, 1.5, "stb", col=False)
                for x in (x0, x1 - .12): A.box((x, -.27, .06), (x + .12, -.24, hh + .02), acier, 1.5, "swe", col=False)
        for q, m in sidedoors:                              # a door standing open against the wall
            if q != k: continue
            A.M = keep @ M @ T((m - .8, -.07, 0)) @ turn(-112); A.box((.02, -.06, .04), (1.46, 0, 2.3), leaves, 1.2, "snwetb")
            for y in (-.09, .0): A.box((1.28, y, 1.0), (1.38, y + .03, 1.16), noir, 1, "snwetb", col=False)
            A.M = keep @ M
        A.M = keep
    n = 14 if archroof else 2; rise = archroof or d * .32
    prof = [(-(d + .4) * math.cos(math.pi * i / n), H - .15 + rise * math.sin(math.pi * i / n)) for i in range(n + 1)] if archroof else [(-d - .4, H - .12), (0, H + rise), (d + .4, H - .12)]
    dist = 0
    for (y0, z0), (y1, z1) in zip(prof, prof[1:]):
        g = math.hypot(y1 - y0, z1 - z0); q = [(-w - .3, y0, z0), (w + .3, y0, z0), (w + .3, y1, z1), (-w - .3, y1, z1)]
        uv = [((-w) / metres, dist / metres), (w / metres, dist / metres), (w / metres, (dist + g) / metres), (-w / metres, (dist + g) / metres)]
        A.poly(q, roofm, metres, uv=uv); A.poly([(x, y, z - .08) for x, y, z in q[::-1]], roofm, metres, uv=uv[::-1]); dist += g
    for x in (-w, w):
        A.poly([(x, y, z) for y, z in prof] if n > 2 else [(x, -d, H), (x, d, H), (x, 0, H + rise)], skin, metres, two=True)
    # Steel frames.
    for i in range(int(W / 5) + 1):
        x = -w + .25 + i * (W - .5) / int(W / 5)
        for s in (-1, 1):                                   # a post never stands in a doorway
            u = x
            for q, m, g in [(q, m, 1.5) for q, m in sidedoors] + [(q, m, g) for q, m, g, hh in gate]:
                if q == ("s" if s < 0 else "n"):
                    m = m * -s; r = g / 2 + .3
                    if abs(u - m) < r: u = m + (r if u >= m else -r)
            A.box((u - .12, s * (d - .32) - .12, 0), (u + .12, s * (d - .32) + .12, H), acier, 1.5, "snwe")
        for (y0, z0), (y1, z1) in zip(prof[::2] if n > 2 else prof, prof[2::2] if n > 2 else prof[1:]): A.bar((x, y0 * .97, z0 - .25), (x, y1 * .97, z1 - .25), .1, acier)
        A.bar((x, -d + .3, H - .1), (x, d - .3, H - .1), .07, acier)
    return A


# ---------- Materials of the fronts ----------
def crepi():
    """Rough plaster: the grain of the grey one, calmer and without colour."""
    q = f"{OUT}/Textures/crepi.jpg"
    if not os.path.exists(q):
        a = np.asarray(Image.open(tex("grey_plaster_02")).convert("L")).astype(np.float32); b = np.asarray(Image.open(tex("grey_plaster_02")).convert("L").filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
        g = 196 + (a - b) * .62 + (b - b.mean()) * .42; Image.fromarray(np.clip(np.dstack([g, g * .985, g * .955]), 0, 255).astype(np.uint8)).save(q, quality=92)
    return q
def volet():
    q = f"{OUT}/Textures/volets.jpg"
    if not os.path.exists(q):
        g = random.Random(4); i = Image.new("RGB", (256, 768), (205, 205, 205)); d = ImageDraw.Draw(i)
        for y in range(40, 728, 22):
            if 360 < y < 400: continue
            for k in range(20): v = 118 + int(k * 6.2); d.line([34, y + k, 221, y + k], fill=(v, v, v))
            d.line([34, y + 20, 221, y + 20], fill=(52, 52, 52), width=3)
        for b in ((0, 0, 33, 767), (222, 0, 255, 767), (0, 0, 255, 39), (0, 728, 255, 767), (0, 362, 255, 402)): d.rectangle(b, fill=(208, 208, 208), outline=(120, 120, 120), width=3)
        n = np.random.default_rng(3).normal(0, 7, (768, 256, 1)); a = np.asarray(i).astype(np.float32) + n - 26 * (np.random.default_rng(5).random((768, 256, 1)) > .992); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)).save(q, quality=92)
    return q
def crep(name, t): return pbr(name, crepi(), tex("grey_plaster_02", "n"), .93, t)
creme = crep("Crepi creme", (.86, .76, .58)); ocre = crep("Crepi ocre", (.80, .56, .34)); rose = crep("Crepi rose", (.80, .56, .47)); clair = crep("Crepi clair", (.88, .87, .82)); bleute = crep("Crepi bleu", (.55, .66, .74)); grisc = crep("Crepi gris", (.62, .62, .60))
brique = pbr("Brique rouge", tex("brick_wall_006"), tex("brick_wall_006", "n"), .92, (.80, .74, .70)); brune = pbr("Brique brune", tex("red_brick_03"), tex("red_brick_03", "n"), .9, (.95, .86, .80))
pierre = pbr("Pierre de mur", tex("castle_wall_slates"), None, .95, (.92, .90, .86)); taille = pbr("Pierre de taille", tex("granite_tile_03"), None, .85, (1.9, 1.75, 1.5))
ardoise = pbr("Ardoises", tex("grey_roof_tiles_02"), None, .75, (.72, .74, .78)); vieilles = pbr("Vieilles tuiles", tex("roof_09"), None, .95, (1.0, .88, .80))
boisblanc = pbr("Bois peint", (.70, .69, .65), rough=.55); volets = pbr("Volets", volet(), None, .7, (.24, .36, .46)); zinc = pbr("Zinc", (.34, .36, .37), rough=.45, metal=.5)
carreau = pbr("Vitrage glass", (.03, .04, .045), rough=.05); porte = pbr("Porte peinte", volet(), None, .6, (.34, .20, .12))
VARIANTS = [creme, ocre, rose, clair, bleute, grisc, brique, brune, pierre, ardoise, vieilles] + [pbr("Volets " + n, volet(), None, .7, t) for n, t in (("verts", (.20, .34, .24)), ("bruns", (.36, .23, .14)), ("blancs", (.82, .81, .76)), ("gris", (.40, .43, .45)), ("rouges", (.45, .13, .10)))] + [tuiles, toleverte, tolegrise, tole]


def fenetre(A, l, r, lo, hi, shut=True, opened=False, bars=2, trim=taille, t=.22, far=True):
    """A window in a hole of the wall x: stone around, a wooden frame, glass, louvred shutters. The outside is towards -y."""
    n = "near far" if far else "near"; w = r - l; c = dict(col=False)
    for a, b in (((l - .12, -.045, lo), (l, .03, hi)), ((r, -.045, lo), (r + .12, .03, hi)), ((l - .16, -.06, hi), (r + .16, .03, hi + .17))): A.box(a, b, trim, 1.2, "snwetb", n, **c)
    A.box((l - .17, -.13, lo - .09), (r + .17, .06, lo), trim, 1.2, "swetb", n, **c)
    y0, y1, f = t * .42, t * .42 + .06, .065; k = 4 if w > 1.8 else 2
    for a, b in (((l, y0, lo), (l + f, y1, hi)), ((r - f, y0, lo), (r, y1, hi)), ((l + f, y0, hi - f), (r - f, y1, hi)), ((l + f, y0, lo), (r - f, y1, lo + f))): A.box(a, b, boisblanc, 1, "snwetb", "near", **c)
    if k == 4: A.box(((l + r) / 2 - .06, y0 - .02, lo), ((l + r) / 2 + .06, y1 + .02, hi), boisblanc, 1, "snwe", "near", **c)
    halves = [(l + f, (l + r) / 2 - .06), ((l + r) / 2 + .06, r - f)] if k == 4 else [(l + f, r - f)]
    for a, b in halves:
        m = (a + b) / 2
        def leaf(p, q, flip):
            h = [(lo + f, lo + f + .05), (hi - f - .05, hi - f)] + [(lo + (hi - lo) * i / (bars + 1) - .014, lo + (hi - lo) * i / (bars + 1) + .014) for i in range(1, bars + 1)]
            if not opened:
                for u, v in ((p, p + .05), (q - .05, q)): A.box((u, y0 + .01, lo + f), (v, y1 - .01, hi - f), boisblanc, 1, "sn" + ("e" if u == p else "w"), "near", **c)
                for u, v in h: A.box((p + .05, y0 + .012, u), (q - .05, y1 - .012, v), boisblanc, 1, "sntb", "near", **c)
                A.poly([(p + .05, y0 + .03, lo + f), (q - .05, y0 + .03, lo + f), (q - .05, y0 + .03, hi - f), (p + .05, y0 + .03, hi - f)], carreau, 1, "near", False, two=True)
            else:                                   # the leaf is turned towards the room
                x = p if flip else q - .04; L = q - p
                for u, v in ((0, .05), (L - .05, L)): A.box((x, y1 + u, lo + f), (x + .04, y1 + v, hi - f), boisblanc, 1, "snwe", "near", **c)
                for u, v in h: A.box((x + .002, y1 + .05, u), (x + .038, y1 + L - .05, v), boisblanc, 1, "wetb", "near", **c)
                A.poly([(x + .02, y1 + .05, lo + f), (x + .02, y1 + L - .05, lo + f), (x + .02, y1 + L - .05, hi - f), (x + .02, y1 + .05, hi - f)], carreau, 1, "near", False, two=True)
        leaf(a, m, True); leaf(m, b, False)
    if far: A.poly([(l, y0, lo), (r, y0, lo), (r, y0, hi), (l, y0, hi)], vitre, 1, "far", False)
    if shut:
        s = min(.56, w / 2) if w < 1.8 else .30
        for a, b in ((l - .13 - s, l - .13), (r + .13, r + .13 + s)):
            A.box((a, -.075, lo - .02), (b, -.03, hi + .02), volets, 1, "wetbn", "near", **c); A.poly([(a, -.076, lo - .02), (b, -.076, lo - .02), (b, -.076, hi + .02), (a, -.076, hi + .02)], volets, 1, n, False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])


def angle(A, x, s, z0, z1, m=taille):
    """Blocks of stone at the end of a wall, one long, one short; s = side of the wall (+1: the wall goes to -x)."""
    z, i = z0, 0
    while z < z1 - .05:
        h = min(.32, z1 - z); L = .46 if i % 2 else .30; a, b = sorted((x + .03 * s, x - L * s)); A.box((a, -.035, z + .006), (b, .0, z + h - .006), m, 1.2, "swetb", "near", col=False); z += h; i += 1
    a, b = sorted((x + .03 * s, x - .38 * s)); A.box((a, -.03, z0), (b, 0, z1), m, 1.2, "s", "far", col=False)


def mur(A, M, L, H, out, inn, holes=(), t=.3, metres=3., rev=taille, z0=0., layers="near far"):
    """A wall along x from -L/2 to L/2, the outside towards -y. holes: (left, right, low, high, arch)."""
    k = A.M; A.M = k @ M; x = -L / 2
    def bit(a, b, lo, hi):
        if b - a < .01 or hi - lo < .01: return
        A.box((a, 0, lo), (b, t, hi), out, metres, "s", layers); A.box((a, 0, lo), (b, t, hi), inn, metres, "n", layers)
    for h in sorted(holes) + [(L / 2, L / 2, 0, 0, 0)]:
        a, b, lo, hi = h[:4]; arch = h[4] if len(h) > 4 else 0
        bit(x, a, z0, H); x = b
        if b <= a: continue
        bit(a, b, hi, H); bit(a, b, z0, lo); top = hi - (b - a) / 2 if arch else hi
        for p, q, f in (((a - .01, 0, lo), (a, t, top), "e"), ((b, 0, lo), (b + .01, t, top), "w"), ((a, 0, lo - .01), (b, t, lo), "t")):
            if f != "t" or lo > .02: A.box(p, q, rev, 1.2, f, layers)
        if not arch: A.box((a, 0, hi), (b, t, hi + .01), rev, 1.2, "b", layers); continue
        n, r, c = 10, (b - a) / 2, (a + b) / 2; P = [(c - r * math.cos(math.pi * i / n), top + r * math.sin(math.pi * i / n)) for i in range(n + 1)]
        for (x0, u0), (x1, u1) in zip(P, P[1:]):
            A.poly([(x0, 0, u0), (x1, 0, u1), (x1, 0, hi), (x0, 0, hi)], out, metres, layers, uv=[(x0 / metres, u0 / metres), (x1 / metres, u1 / metres), (x1 / metres, hi / metres), (x0 / metres, hi / metres)]); A.poly([(x1, t, u1), (x0, t, u0), (x0, t, hi), (x1, t, hi)], inn, metres, layers, uv=[(x1 / metres, u1 / metres), (x0 / metres, u0 / metres), (x0 / metres, hi / metres), (x1 / metres, hi / metres)])
            A.poly([(x0, t, u0), (x1, t, u1), (x1, 0, u1), (x0, 0, u0)], rev, 1.2, layers)
            g = lambda x_, u_: (c + (x_ - c) * (1 + .15 / r), top + (u_ - top) * (1 + .15 / r)); (e0, f0), (e1, f1) = g(x0, u0), g(x1, u1); A.poly([(x0, -.04, u0), (x1, -.04, u1), (e1, -.04, f1), (e0, -.04, f0)], rev, 1.2, layers, False); A.poly([(e0, -.04, f0), (e1, -.04, f1), (e1, 0, f1), (e0, 0, f0)], rev, 1.2, "near", False); A.poly([(x0, 0, u0), (x1, 0, u1), (x1, -.04, u1), (x0, -.04, u0)], rev, 1.2, "near", False)
        for p, q in (((a - .15, -.04, lo), (a, 0, top)), ((b, -.04, lo), (b + .15, 0, top))): A.box(p, q, rev, 1.2, "swe", layers, col=False)
    A.M = k
def cotes(x0, y0, x1, y1):
    """The four sides of a rectangle, for mur: name -> (matrix, length)."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; return dict(s=(T((cx, y0, 0)), x1 - x0), n=(T((cx, y1, 0)) @ turn(180), x1 - x0), e=(T((x1, cy, 0)) @ turn(90), y1 - y0), w=(T((x0, cy, 0)) @ turn(-90), y1 - y0))
