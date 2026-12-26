"""The trees of the game, grown here: a branch full of true leaves is photographed for each kind, then set on a wooden frame.
python arbres.py <folder of the leaf pictures> <folder of the barks> <out> [kinds]     z up, metres, the foot at the origin.
Three distances: near (bent cards, branches), far (few flat cards), loin (one picture that turns, eight sides)."""
import bpy, json, math, os, sys
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageFilter
LEAF, BARK, OUT = sys.argv[1:4]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None
os.makedirs(OUT, exist_ok=True); V = lambda *a: np.array(a, float); unit = lambda v: v / max(1e-9, np.linalg.norm(v))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
sc.render.engine = "CYCLES"; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 2; sc.cycles.transparent_max_bounces = 48; sc.render.threads_mode = "FIXED"; sc.render.threads = 3
sc.render.film_transparent = True; sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"; cam.data.clip_end = 400
sun = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); sc.collection.objects.link(sun); sun.rotation_euler = (.75, .35, 0)
# ---------- Leaves: every leaf of a picture, and where its stalk is (0: left, 90: below, 180: right) ----------
SETS = dict(jaune=("LeafSet007", 0), sapin=("LeafSet019", 180), chene_v=("LeafSet016", 90), chene=("LeafSet012", 180), erable=("LeafSet027", 90), erable2=("LeafSet028", 0), roux=("LeafSet008", 0), hetre=("LeafSet011", 90), vert=("LeafSet014", 90), coeur=("LeafSet023", 0), coeur2=("LeafSet004", 90), noisetier=("LeafSet009", 90))
PIC, MAT = {}, {}
def leaves(k):
    if k in PIC: return PIC[k]
    s, a = SETS[k]; f = f"{LEAF}/{s}/{s}_1K-PNG_"; o = np.asarray(Image.open(f + "Opacity.png").convert("L")); c = np.asarray(Image.open(f + "Color.png").convert("RGB")); l, n = nd.label(o > 90); R = []
    for q in nd.find_objects(l):
        h, w_ = q[0].stop - q[0].start, q[1].stop - q[1].start
        if h * w_ > 9000: R.append((q[1].start / o.shape[1], 1 - q[0].stop / o.shape[0], q[1].stop / o.shape[1], 1 - q[0].start / o.shape[0], w_ / h if a != 90 else h / w_))
    p = f"{OUT}/_{k}.png"; Image.fromarray(np.dstack([c, o])).save(p); PIC[k] = (R, a, p); return PIC[k]
def flat(name, path=None, col=None, glow=False, tint=None, ao=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new("ShaderNodeOutputMaterial"); s = t.nodes.new("ShaderNodeEmission" if glow else "ShaderNodeBsdfDiffuse")
    if path:
        i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(path, check_existing=True); i.interpolation = "Cubic"; c = i.outputs[0]; mix = t.nodes.new("ShaderNodeMixShader"); tr = t.nodes.new("ShaderNodeBsdfTransparent"); st = t.nodes.new("ShaderNodeMath"); st.operation = "GREATER_THAN"; st.inputs[1].default_value = .45
        t.links.new(i.outputs[1], st.inputs[0]); t.links.new(st.outputs[0], mix.inputs[0]); t.links.new(tr.outputs[0], mix.inputs[1]); t.links.new(s.outputs[0], mix.inputs[2]); t.links.new(mix.outputs[0], o.inputs[0])
        if tint is not None or ao:
            u = t.nodes.new("ShaderNodeMix"); u.data_type = "RGBA"; u.blend_type = "MULTIPLY"; u.inputs[0].default_value = 1; t.links.new(c, u.inputs[6])
            if ao: a = t.nodes.new("ShaderNodeVertexColor"); a.layer_name = "ao"; t.links.new(a.outputs[0], u.inputs[7])
            else: u.inputs[7].default_value = (*tint, 1)
            c = u.outputs[2]
        t.links.new(c, s.inputs[0])
    else: s.inputs[0].default_value = (*col, 1); t.links.new(s.outputs[0], o.inputs[0])
    return m
def thing(name, P, U, m, ao=None):
    """A bag of triangles as an object."""
    me = bpy.data.meshes.new(name); n = len(P); me.from_pydata(np.asarray(P).tolist(), [], np.arange(n).reshape(-1, 3).tolist()); me.uv_layers.new(name="u").data.foreach_set("uv", np.asarray(U, np.float32).ravel()); me.materials.append(m)
    if ao is not None: a = me.color_attributes.new(name="ao", type="FLOAT_COLOR", domain="CORNER"); a.data.foreach_set("color", np.repeat(np.c_[ao, ao, ao, np.ones(n)], 1, 0).astype(np.float32).ravel())
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
def clean(L):
    for o in L: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
def shoot(path, rx, ry, scale, loc, rot, samples): cam.location, cam.rotation_euler, cam.data.ortho_scale = loc, rot, scale; sc.cycles.samples = samples; sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.filepath = path; bpy.ops.render.render(write_still=True); return Image.open(path).convert("RGBA")
def bleed(im):
    """The colour goes on under what is transparent: no dark edge around the leaves."""
    a = np.asarray(im).astype(np.float32); k = (a[..., 3] > 100).astype(np.float32); c = a[..., :3] * k[..., None]
    for r in (2, 5, 14, 40, 120):
        b = np.stack([nd.uniform_filter(c[..., i], r * 2 + 1) for i in range(3)], -1); t = nd.uniform_filter(k, r * 2 + 1); new = (k < .5) & (t > .004); c[new] = b[new] / t[new][:, None]; k[new] = 1
    return Image.fromarray(np.dstack([c.clip(0, 255), a[..., 3]]).astype(np.uint8))
# ---------- One branch, seen from above: base at the bottom, tip at the top, one metre long and half a metre wide here ----------
def quad(P, U, b, d, n, l, w_, uv, a):
    s = unit(np.cross(d, n)) * w_ / 2; q = [b - s, b + s, b + d * l + s, b + d * l - s]; x0, y0, x1, y1 = uv; t = {0: [(x0, y1), (x0, y0), (x1, y0), (x1, y1)], 180: [(x1, y0), (x1, y1), (x0, y1), (x0, y0)], 90: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]}[a]
    for i in (0, 1, 2, 0, 2, 3): P.append(q[i]); U.append(t[i])
def stick(P, a, b, r0, r1):
    d = unit(b - a); s = unit(np.cross(d, V(.1, .2, 1))); t = np.cross(d, s); R = [(math.cos(k * 2.094), math.sin(k * 2.094)) for k in range(3)]
    for k in range(3):
        c, e = R[k], R[(k + 1) % 3]; p = [a + (s * c[0] + t * c[1]) * r0, a + (s * e[0] + t * e[1]) * r0, b + (s * e[0] + t * e[1]) * r1, b + (s * c[0] + t * c[1]) * r1]
        P.extend([p[0], p[1], p[2], p[0], p[2], p[3]])
def branch(sp, seed):
    g = np.random.default_rng(seed); L = {}; W = []; X = []; k = sp["card"]; path = [V(0, -.49, 0)]; h = 0
    for i in range(12): h += g.normal(0, .035); path.append(path[-1] + V(math.sin(h) * .08, .078, 0))
    path = np.array(path); path[:, 0] -= np.linspace(0, path[-1, 0], 13) * .8; at = lambda t: V(*[np.interp(t * 12, range(13), path[:, i]) for i in range(3)])
    for i in range(12): stick(W, path[i], path[i + 1], .0075 * (1 - i / 14), .0075 * (1 - (i + 1) / 14))
    def leaf(b, d, l, z=0):
        s = sp["feuilles"][g.integers(len(sp["feuilles"]))]; R, a, _ = leaves(s); uv = R[g.integers(len(R))]; P, U = L.setdefault(s, ([], [])); n = unit(V(g.normal(0, .5), g.normal(0, .5), 1)); d = unit(d - n * np.dot(d, n) * .8); quad(P, U, b + V(0, 0, z + g.uniform(0, .03)), d, n, l, l / uv[4], uv[:4], a)
    if k == "sapin":
        for t in np.linspace(.03, .97, sp.get("rameaux", 26)):
            for s in (-1, 1):
                b = at(np.clip(t + g.uniform(-.02, .02), 0, 1)); l = (.30 * (1 - t) ** .75 + .075) * g.uniform(.82, 1.12); a = s * math.radians(g.uniform(48, 68) * (1 - .45 * t)); leaf(b, V(math.sin(a), math.cos(a), -.12), l, -.01 * t)
        for a in (-.25, .2, 0): leaf(at(.93), V(a, 1, 0), .13, .02)
    elif k == "pin":
        def tuft(b, d, l):
            for _ in range(74): e = unit(d * g.uniform(.35, 1.2) + g.normal(0, .55, 3)); s = unit(np.cross(e, V(0, 0, 1))) * .0011; q = b + d * g.uniform(-.045, .01); f = q + e * l * g.uniform(.75, 1.1); X.extend([q - s, q + s, f])
        for t in np.linspace(.18, 1, 13):
            for s in (-1, 1):
                a = s * math.radians(g.uniform(35, 60) * (1 - .4 * t)); d = V(math.sin(a), math.cos(a), g.uniform(-.1, .25)); l = (.17 * (1 - t) + .05) * g.uniform(.8, 1.15); b = at(t); stick(W, b, b + d * l, .004, .002); tuft(b + d * l, d, .062); l > .11 and tuft(b + d * l * .55, d, .055)
        tuft(at(1), V(0, 1, .1), .07)
    elif k == "nu":
        def twig(b, d, l, r, n):
            for i in range(4): e = b + d * l / 4; stick(W, b, e, r * (1 - i * .2), r * (.8 - i * .2)); b = e; d = unit(d + g.normal(0, .16, 3)); n and g.random() < .85 and twig(b, unit(d + V(*(g.normal(0, .75, 2)), g.normal(0, .3))), l * g.uniform(.4, .7), r * .55, n - 1)
        for t in np.linspace(.12, .95, 13): a = (-1) ** int(t * 40) * math.radians(g.uniform(35, 65)); twig(at(t), V(math.sin(a), math.cos(a), g.uniform(-.2, .2)), (.26 * (1 - t) + .1), .0066, 2)
    else:
        f = sp["taille"]; full = sp.get("densite", 1.)
        for t in np.linspace(.06, .97, int(17 * full)):
            s = 1 if int(t * 97) % 2 else -1
            for s in (s, -s) if g.random() < .55 else (s,):
                a = s * math.radians(g.uniform(36, 62) * (1 - .35 * t)); l = (.235 * (1 - t) ** .7 * (.55 + min(1, t * 3) * .45) + .06) * g.uniform(.75, 1.15); b = at(t); d = V(math.sin(a), math.cos(a), g.uniform(-.1, .1)); e = b + d * l; stick(W, b, e, .0035, .0012); n = max(2, int(l / (f * .42) * full))
                for j in range(n): q = b + d * l * (j + .8) / n; y = a + (1 if j % 2 else -1) * math.radians(g.uniform(28, 62)); leaf(q, V(math.sin(y), math.cos(y), g.uniform(-.25, .1)), f * g.uniform(.72, 1.2), g.uniform(-.02, .02))
                leaf(e, V(math.sin(a), math.cos(a), 0), f * g.uniform(.8, 1.15), .01)
        for a in (-.5, .45, 0): leaf(at(.98), V(a, 1, 0), f)
    O = [thing(s, *L[s], MAT.setdefault(s, flat(s, leaves(s)[2]))) for s in L]
    if W: O.append(thing("bois", W, np.zeros((len(W), 2)), MAT.setdefault("b" + str(sp["brin"]), flat("brin", col=sp["brin"]))))
    if X: O.append(thing("aiguilles", X, np.zeros((len(X), 2)), MAT.setdefault("aig" + str(sp["aiguille"]), flat("aiguille", col=sp["aiguille"]))))
    return O
def cards(name, sp):
    p = f"{OUT}/{name}_feuilles.webp"; A = Image.new("RGBA", (1024, 1024)); w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .72; sun.data.energy = 1.25; sun.hide_render = False
    for i in range(2): O = branch(sp, sp["graine"] * 10 + i); im = shoot(f"{OUT}/_t{os.getpid()}.png", 480, 1024, 1.0, (0, 0, 5), (0, 0, 0), 24); clean(O); A.paste(im, (482 * i, 0))
    A = bleed(A); b = Image.open(sp["ecorce"]).convert("RGB").resize((256, 512)); s = Image.new("RGBA", (60, 1024)); s.paste(b.crop((0, 0, 60, 512)), (0, 0)); s.paste(b.crop((60, 0, 120, 512)), (0, 512)); s.putalpha(255); A.paste(s, (964, 0)); A.save(p, quality=84, exact=True); return p
# ---------- The tree ----------
class Bag:
    def __init__(s): s.P, s.N, s.U, s.F, s.A = [], [], [], [], []
    def tri(s, p, n, u, f, a): s.P += p; s.N += n; s.U += u; s.F += f; s.A += a
def tube(bag, pts, rad, sides, vl, flex, ao, strip=None):
    R = []; v = 0; T = [unit(pts[min(i + 1, len(pts) - 1)] - pts[max(0, i - 1)]) for i in range(len(pts))]; s = unit(np.cross(T[0], V(.13, .97, .2)))
    for i, p in enumerate(pts):
        s = unit(s - T[i] * np.dot(s, T[i])); t = np.cross(T[i], s); v += np.linalg.norm(p - pts[i - 1]) if i else 0
        R.append([(p + (s * math.cos(a) + t * math.sin(a)) * rad[i], s * math.cos(a) + t * math.sin(a), (a / 6.2832 * (1 if vl else 0) * max(1, round(rad[0] * 6.28 / vl)) if not strip else strip + a / 6.2832 * .05, v / vl if not strip else 1 - i / (len(pts) - 1)), flex[i], ao[i]) for a in np.linspace(0, 6.2832, sides + 1)])
    for i in range(len(pts) - 1):
        for j in range(sides):
            for tr in (((i, j), (i, j + 1), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i + 1, j))): q = [R[a][b] for a, b in tr]; bag.tri(*[[x[k] for x in q] for k in range(5)])
def card(bag, b, d, n, l, wd, var, flex, ao, ball, rows, fold, droop):
    """A branch: a strip bent down along its length and folded in the middle."""
    s = unit(np.cross(d, n)); cols = [-1, 0, 1] if fold else [-1, 1]; G = []; u0 = .4707 * var
    for i in range(rows + 1):
        t = i / rows; r = []
        for c in cols: p = b + d * l * t + s * c * wd / 2 - n * abs(c) * fold * wd - V(0, 0, 1) * droop * l * t * t; r.append((p, ball(p), (u0 + (c * .5 + .5) * .4688, 1 - t), min(1, flex + .35 * t), ao(p)))
        G.append(r)
    for i in range(rows):
        for j in range(len(cols) - 1):
            for tr in (((i, j), (i, j + 1), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i + 1, j))): q = [G[a][b_] for a, b_ in tr]; bag.tri(*[[x[k] for x in q] for k in range(5)])
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
def tree(sp):
    g = np.random.default_rng(sp["graine"]); H, zb, R = sp["H"], sp["bas"], sp["R"]; form = sp["forme"]; near, far, leafn, leaff = Bag(), Bag(), Bag(), Bag(); r0 = sp["tronc"]; top = H * sp.get("cime", .97)
    ax = [V(0, 0, -.35)]; lean = sp.get("penche", .02); a0 = g.uniform(0, 6.28); n = 9
    for i in range(1, n + 1): z = -.35 + (top + .35) * i / n; ax.append(V(math.cos(a0) * lean * z + g.normal(0, sp.get("noueux", .02)) * z ** .6, math.sin(a0) * lean * z + g.normal(0, sp.get("noueux", .02)) * z ** .6, z))
    ax = np.array(ax); on = lambda z: V(*[np.interp(z, ax[:, 2], ax[:, i]) for i in (0, 1)], z); rt = lambda z: r0 * max(.06, 1 - z / H) ** sp.get("fuse", .85) * (1 + .75 * math.exp(-max(0, z + .1) / .32))
    zz = [-.35, .02, .28, .8, 1.8] + list(np.linspace(3, top, 6 if H > 9 else 5)); Hc = H - zb; cz = zb + Hc * sp.get("coeur", .42)
    ao = lambda p: (.40 + .60 * smooth(.10, .95, np.hypot(*(p[:2] - on(p[2])[:2])) / max(.3, R * form(np.clip((p[2] - zb) / Hc, 0, 1))))) * (.80 + .20 * smooth(0, .7, (p[2] - zb) / Hc))
    if sp["type"] == "conifere": ball = lambda p: unit(np.r_[(p[:2] - on(p[2])[:2]) / R * 1.1, .50])
    else: ball = lambda p: unit(np.r_[(p[:2]) / R, (p[2] - cz) / (Hc * .5) + .32])
    tube(near, [on(z) for z in zz], [rt(z) for z in zz], sp.get("cotes", 9), sp.get("motif", 1.2), [min(.35, max(0, z) / H * .35) for z in zz], [.62 + .38 * smooth(0, 1.2, z) if z < zb else .72 for z in zz])
    zf = [-.35, .6, H * .4, top]; tube(far, [on(z) for z in zf], [rt(z) * 1.1 for z in zf], 5, 1, [0, 0, .1, .3], [.7] * 4, strip=.9475); C = []
    def limb(b, d, l, r, bend, seg, sides):
        pts = [b];
        for i in range(seg): d = unit(d + V(0, 0, bend / seg) + g.normal(0, sp.get("tors", .05), 3)); pts.append(pts[-1] + d * l / seg)
        f = [min(1, .1 + np.hypot(*p[:2]) / max(1, R) * .5) for p in pts]; tube(near, pts, [r * (1 - .82 * i / seg) for i in range(seg + 1)], sides, .8, f, [.62] * (seg + 1)); return np.array(pts)
    if sp["type"] == "conifere":
        z, k = zb, 0
        for q in np.linspace(max(1.1, zb * .45), zb - .2, sp.get("morts", 7)): a = k * 2.4; k += 1; limb(on(q), unit(V(math.cos(a), math.sin(a), -.15)), g.uniform(.4, 1.1), .02, -.1, 2, 3)     # dead twigs under the crown
        while z < H * .965:
            t = (z - zb) / Hc; m = sp.get("verticille", 6) if t < .8 else 4
            for i in range(m):
                a = i * 6.2832 / m + k * .9 + g.uniform(-.25, .25); l = max(.28, R * form(t) * g.uniform(.82, 1.12)); e = math.radians(sp["angle"][0] + (sp["angle"][1] - sp["angle"][0]) * t + g.uniform(-6, 6)); d = unit(V(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); b = on(z + g.uniform(-.12, .12)); n_ = unit(np.cross(np.cross(d, V(0, 0, 1)), d)); r = math.radians(g.uniform(-22, 22)); s = np.cross(d, n_); n_ = n_ * math.cos(r) + s * math.sin(r)
                C.append((b + d * .05, d, n_, l * 1.06, l * sp.get("large", .60) + .12, .12));
                if l > .8 and t < .9: r = math.radians(g.choice([-1, 1]) * g.uniform(38, 62)); C.append((b + d * l * .12, unit(d + V(0, 0, -.10)), n_ * math.cos(r) + s * math.sin(r), l * .86, l * .46 + .1, .16))
                if l > .9: limb(b, d, l * .55, .022 + .01 * l, -.12, 2, 3)
            z += sp["pas"] * (1 - .45 * t); k += 1
        z = H * .955; C.append((on(z) - V(0, 0, .2), V(0, 0, 1), V(1, 0, 0), H * .075, .34, 0)); C.append((on(z) - V(0, 0, .2), V(0, 0, 1), V(0, 1, 0), H * .075, .34, 0))
    else:
        nb = sp["branches"]
        for i in range(nb):
            t = ((i + .5) / nb) ** sp.get("etage", 1.); z = sp.get("fourche", zb) + (top * .95 - sp.get("fourche", zb)) * t; a = i * 2.39996 + g.uniform(-.35, .35); e = math.radians(sp["angle"][0] + (sp["angle"][1] - sp["angle"][0]) * t + g.uniform(-9, 9)); tz = np.clip((z - zb) / Hc, 0, 1); l = max(.5, R * form(min(1, tz + .12)) * g.uniform(.80, 1.08) / max(.45, math.cos(e)) * .9); d = V(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))
            P = limb(on(z), unit(d), l, rt(z) * sp.get("gros", .42) + .012, sp.get("courbe", .2), 4, 5 if l > 2 else 4); at = lambda q: V(*[np.interp(q * 4, range(5), P[:, j]) for j in range(3)]); di = lambda q: unit(P[min(4, int(q * 4) + 1)] - P[min(3, int(q * 4))])
            K = max(2, round(l * sp["cartes"]))
            for j in range(K):
                q = .24 + .76 * (j + .6) / K; s = 1 if (i + j) % 2 else -1; b, f = at(min(1, q)), di(min(.99, q)); sd = unit(np.cross(f, V(0, 0, 1))); sub = .30 * l * (1 - q * .7) * g.uniform(.5, 1.1)
                e2 = unit(f * g.uniform(.35, .8) + sd * s * g.uniform(.4, .95) + V(0, 0, g.uniform(-.15, .55))); b2 = b + e2 * sub * .55
                if sub > .45: limb(b, e2, sub * .7, .016, 0, 1, 3)
                n_ = unit(V(0, 0, 1) * .75 + ball(b2) * .55 + g.normal(0, .42, 3)); n_ = unit(n_ - e2 * np.dot(e2, n_)); L_ = sp["longueur"] * g.uniform(.8, 1.2); C.append((b2 - e2 * .12, e2, n_, L_, L_ * .52, sp.get("tombe", .12)))
            f = di(.99); n_ = unit(np.cross(np.cross(f, V(.1, .2, 1)), f)); C.append((at(.9), f, n_, sp["longueur"], sp["longueur"] * .52, sp.get("tombe", .12)))
    for j, (b, d, n_, l, wd, dr) in enumerate(C): fl = min(.8, .12 + np.hypot(*b[:2]) / max(1, R) * .45); card(leafn, b, d, n_, l, wd, j % 2, fl, ao, ball, 2, .14, dr)
    keep = sp.get("loin_un", 3); S = sorted(range(len(C)), key=lambda j: (j * 7919) % 101)[:max(24, len(C) // keep)]; gr = sp.get("loin_taille", 1.55)
    for j in S: b, d, n_, l, wd, dr = C[j]; card(leaff, b - d * l * .12, d, n_, l * (1.15 if sp["type"] == "conifere" else gr), wd * gr, j % 2, .3, ao, ball, 1, 0, dr * .6)
    r = rt(.6) * 1.02; col = []; q = [V(math.cos(k * 1.0472) * r, math.sin(k * 1.0472) * r, 0) for k in range(6)]; c1 = on(2.8)[:2]
    for k in range(6): a, b = q[k], q[(k + 1) % 6]; lo, hi = V(0, 0, -.3), V(*c1, 2.8); A_, B_, C_, D_ = a + lo, b + lo, b * .85 + hi, a * .85 + hi; col += [[A_, B_, C_], [A_, C_, D_], [D_, C_, hi]]
    return dict(near=near, far=far, leafn=leafn, leaff=leaff, col=np.array(col), H=H, R=R, n=len(C))
# ---------- The pack ----------
blob = bytearray(); ASSETS, MATS = {}, {}
def store(a):
    while len(blob) % 4: blob.append(0)
    p = len(blob); blob.extend(np.ascontiguousarray(a).tobytes()); return p
def part(m, b):
    """One part: 16 bits per place, the shade in the fourth; 8 bits per normal, how much it bends in the fourth."""
    P, N, U = np.array(b.P, np.float32), np.array(b.N, np.float32), np.array(b.U, np.float32); F, A = np.array(b.F), np.array(b.A); mn, mx = P.min(0), P.max(0); sz = np.maximum(mx - mn, 1e-5)
    q = np.c_[np.round((P - mn) / sz * 65535), np.round(np.clip(A, 0, 1) * 65535)].astype(np.uint16); r = np.c_[np.round(N * 127), np.round(np.clip(F, 0, 1) * 127)].astype(np.int8); U = np.round(U, 4)
    _, first, ix = np.unique(np.c_[q.astype(np.int64), r.astype(np.int64), np.round(U * 1e4).astype(np.int64)], axis=0, return_index=True, return_inverse=True); wide = len(first) > 65535
    return dict(m=m, n=len(first), i=len(ix), w=int(wide), p=store(q[first]), r=store(r[first]), u=store(U[first]), x=store(ix.ravel().astype(np.uint32 if wide else np.uint16)), mn=mn.tolist(), sz=sz.tolist())
def far_picture(name, sp, T, tex):
    """Eight sides of the tree as it is near, without light: the light is made in the game."""
    sun.hide_render = True; w.node_tree.nodes["Background"].inputs[1].default_value = 0; L = []; k = f"g{name}"
    for b, p in ((T["near"], sp["ecorce"]), (T["leafn"], tex)): u = np.array(b.U); u[:, 1] = 1 - u[:, 1]; L.append(thing(k, b.P, u, flat(k, p, glow=True, ao=True), np.array(b.A)))
    P = np.r_[np.array(T["leafn"].P), np.array(T["near"].P)]; hw = np.hypot(P[:, 0], P[:, 1]).max() * 1.01; top = P[:, 2].max() + .1; tall = top + .1 > hw * 2 * 1.45; cw, ch = 256, 512 if tall else 256; W_ = max(hw * 2, (top + .3) * cw / ch); H_ = W_ * ch / cw; A = Image.new("RGBA", (1024, ch * 2)); cam.data.clip_start = .1
    for i in range(8): a = i * math.pi / 4; im = shoot(f"{OUT}/_l{os.getpid()}.png", cw * 2, ch * 2, max(W_, H_), (math.cos(a) * 60, math.sin(a) * 60, H_ / 2 - .3), (math.pi / 2, 0, a + math.pi / 2), 8).resize((cw, ch), Image.BOX); A.paste(im, (cw * (i % 4), ch * (i // 4)))
    clean(L); f = f"{name}_loin.webp"; bleed(A).save(f"{OUT}/{f}", quality=84, exact=True); return f, W_, H_
def done(name, sp, T, tex):
    f, W_, H_ = far_picture(name, sp, T, tex); q = Bag(); c = [(-W_ / 2, 0, -.3), (W_ / 2, 0, -.3), (W_ / 2, 0, H_ - .3), (-W_ / 2, 0, H_ - .3)]; u = [(0, 1), (1, 1), (1, 0), (0, 0)]; nn = [(-.8, .5, -.15), (.8, .5, -.15), (.8, .5, .75), (-.8, .5, .75)]
    for i in (0, 1, 2, 0, 2, 3): q.tri([V(*c[i])], [unit(V(*nn[i]))], [u[i]], [.3], [1])
    k = "n_" + name; ASSETS[name] = dict(parts=dict(near=[part("Bois " + k, T["near"]), part("Feuilles " + k, T["leafn"])], far=[part("Feuilles " + k, merge(T["far"], T["leaff"]))], loin=[part("Loin " + k, q)]), col=dict(n=len(T["col"]), p=store(T["col"].astype(np.float32))), lamps=[])
    MATS["Bois " + k] = dict(couleur=os.path.basename(sp["ecorce"]), rugosite=.95, metal=0, verre=False); MATS["Feuilles " + k] = dict(couleur=f"{name}_feuilles.webp", rugosite=.8, metal=0, verre=False); MATS["Loin " + k] = dict(couleur=f, rugosite=.9, metal=0, verre=False)
    print("ARBRE", name, "cartes", T["n"], "bois", len(T["near"].P) // 3, "feuilles", len(T["leafn"].P) // 3, "moyen", (len(T["far"].P) + len(T["leaff"].P)) // 3, "cadre", round(W_, 1), round(H_, 1), flush=True)
def merge(a, b): c = Bag(); [getattr(c, k).extend(getattr(x, k)) for x in (a, b) for k in "PNUFA"]; return c
cone = lambda t: (1 - t) ** .85 * (.72 + .28 * min(1, t * 6 + .1)); egg = lambda t: max(.08, math.sin(math.pi * min(1, (t * .86 + .10))) ** .75 * (1.08 - .35 * t)); ronde = lambda t: max(.1, math.sqrt(max(0, 1 - (2 * t * .97 - .94) ** 2)) * .98); colonne = lambda t: max(.12, math.sin(math.pi * min(1, t * .80 + .16)) ** .6)
B = lambda n: f"{BARK}/{n}.webp"
ESPECES = dict(
 sapin_n1=dict(type="conifere", graine=11, card="sapin", feuilles=["sapin"], H=14.5, bas=2.7, R=2.75, forme=cone, tronc=.21, angle=(-14, 28), pas=.62, brin=(.10, .07, .05), ecorce=B("n_ecorce_sapin")),
 sapin_n2=dict(type="conifere", graine=12, card="sapin", feuilles=["sapin"], H=17.5, bas=3.3, R=2.45, forme=cone, tronc=.22, angle=(-22, 20), pas=.66, large=.54, verticille=5, brin=(.10, .07, .05), ecorce=B("n_ecorce_sapin"), rameaux=22),
 sapin_n3=dict(type="conifere", graine=13, card="sapin", feuilles=["sapin"], H=10.2, bas=2.3, R=2.2, forme=cone, tronc=.15, angle=(-6, 36), pas=.55, brin=(.10, .07, .05), ecorce=B("n_ecorce_sapin")),
 sapin_pin=dict(type="feuillu", graine=21, card="pin", feuilles=[], aiguille=(.075, .13, .045), H=15.5, bas=6.2, R=3.3, forme=ronde, tronc=.23, angle=(4, 52), branches=30, cartes=2.7, longueur=1.75, fuse=.6, courbe=.28, noueux=.05, brin=(.16, .09, .055), ecorce=B("n_ecorce_pin"), loin_un=2, gros=.30),
 arbre_bouleau=dict(type="feuillu", graine=31, card="feuille", feuilles=["jaune"] * 7 + ["vert"], taille=.047, densite=1.7, H=12.2, bas=2.7, R=2.35, forme=egg, tronc=.125, angle=(38, 62), branches=34, cartes=2.05, longueur=1.55, tombe=.30, courbe=.05, penche=.035, brin=(.09, .055, .045), ecorce=B("n_ecorce_bouleau")),
 arbre_erable=dict(type="feuillu", graine=41, card="feuille", feuilles=["erable", "erable", "erable2"], taille=.070, densite=1.3, H=9.8, bas=2.7, R=4.0, forme=ronde, tronc=.19, angle=(22, 66), branches=26, cartes=2.0, longueur=1.80, noueux=.05, courbe=.25, fourche=2.2, brin=(.10, .07, .05), ecorce=B("n_ecorce_chene"), etage=1.1),
 arbre_hetre=dict(type="feuillu", graine=51, card="feuille", feuilles=["roux", "roux", "hetre", "jaune"], taille=.060, densite=1.5, H=13.2, bas=3.1, R=3.5, forme=egg, tronc=.24, angle=(30, 64), branches=32, cartes=1.9, longueur=1.85, courbe=.12, fourche=2.7, brin=(.12, .10, .085), ecorce=B("n_ecorce_hetre")),
 arbre_chene=dict(type="feuillu", graine=61, card="feuille", feuilles=["chene", "chene", "chene_v"], taille=.074, densite=1.35, H=10.8, bas=2.7, R=5.0, forme=ronde, tronc=.33, angle=(10, 62), branches=30, cartes=1.95, longueur=2.35, noueux=.09, tors=.17, courbe=.34, fourche=2.3, gros=.5, brin=(.10, .075, .055), ecorce=B("n_ecorce_chene"), etage=1.15),
 arbre_peuplier=dict(type="feuillu", graine=71, card="feuille", feuilles=["jaune", "coeur", "jaune"], taille=.048, densite=1.6, H=18.5, bas=2.6, R=1.55, forme=colonne, tronc=.21, angle=(56, 76), branches=46, cartes=1.35, longueur=1.7, courbe=.18, tombe=.02, brin=(.12, .10, .08), ecorce=B("n_ecorce_hetre")),
 arbre_mort=dict(type="feuillu", graine=81, card="nu", feuilles=[], H=8.6, bas=2.6, R=3.0, forme=ronde, tronc=.19, angle=(20, 62), branches=15, cartes=1.15, longueur=2.1, noueux=.10, tors=.22, courbe=.3, gros=.5, brin=(.17, .145, .12), ecorce=B("n_ecorce_mort"), loin_un=1, loin_taille=1.1))
if __name__ == "__main__":
    for name, sp in ESPECES.items():
        if ONLY and name not in ONLY: continue
        sp["ecorce"] = os.path.abspath(sp["ecorce"]); tex = cards(name, sp); done(name, sp, tree(sp), tex)
    n = "plus_nature" + (sys.argv[5] if len(sys.argv) > 5 else ""); json.dump(dict(assets=ASSETS, mats=MATS), open(f"{OUT}/{n}.json", "w"), separators=(",", ":")); open(f"{OUT}/{n}.bin", "wb").write(blob); print("octets", len(blob))
