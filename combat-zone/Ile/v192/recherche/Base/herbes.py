"""The undergrowth: sixteen small pictures of true plants (grass, dry grass, ferns, nettles, dead leaves, twigs, stones) in one sheet.
python herbes.py <leaf pictures> <barks> <out> <models>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); MOD = sys.argv[4]; sys.argv = sys.argv[:4]
from arbres import *
S = 512; A = Image.new("RGBA", (S * 4, S * 4)); T = f"{OUT}/_h.png"; g = np.random.default_rng(4)
w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .75; sun.data.energy = 1.3; sun.rotation_euler = (.6, .3, 0)
SETS.update(brins=("Foliage001", 90), epis=("Foliage002", 90), epis_v=("Foliage003", 90), fines=("Foliage004", 90), feuille3=("Leaf003", 90))
def comps(k, big=5000):
    s, a = SETS[k]; f = f"{LEAF}/{s}/{s}_1K-PNG_"; o = np.asarray(Image.open(f + "Opacity.png").convert("L")); c = np.asarray(Image.open(f + "Color.png").convert("RGB")); l, n = nd.label(o > 60); R = []
    for q in nd.find_objects(l):
        h, w_ = q[0].stop - q[0].start, q[1].stop - q[1].start
        if h * w_ > big and h > 250: R.append((q[1].start / o.shape[1], 1 - q[0].stop / o.shape[0], q[1].stop / o.shape[1], 1 - q[0].start / o.shape[0], w_ / h))
    p = f"{OUT}/_{k}.png"; Image.fromarray(np.dstack([c, o])).save(p); return R, p
def cell(i, im, dark=.45):
    """Darker at the foot, colours under what is transparent."""
    im = bleed(im); a = np.asarray(im).astype(np.float32); k = np.clip(np.linspace(1.75, 0, a.shape[0]), 0, 1)[:, None, None] if dark < 1 else 1.; a[..., :3] *= dark + (1 - dark) * k; A.paste(Image.fromarray(a.astype(np.uint8)), (S * (i % 4), S * (i // 4)))
def front(i, size, O, dark=.45, n=24): im = shoot(T, S, S, size, (0, -20, size / 2 - .01), (math.pi / 2, 0, 0), n); clean(O); cell(i, im, dark)
def blades(size, sorts):
    """sorts: picture, how many, height, width, tint, spread."""
    O = []
    for k, n, h, wd, tint, lie in sorts:
        R, p = comps(k); P, U = [], []
        for _ in range(n):
            uv = R[g.integers(len(R))]; H_ = h * g.uniform(.55, 1.12); x = g.normal(0, size * .15); x = np.clip(x, -size * .40, size * .40); b = V(x, g.uniform(-.1, .1), 0); a = math.atan2(x, size * .5) * .9 + g.normal(0, lie); y = g.uniform(-.4, .4); W_ = wd * g.uniform(.7, 1.3) if wd else H_ * uv[4]; N_ = 6; Q = []; d = V(math.sin(a) * math.cos(y), y * .6, math.cos(a)); bend = g.normal(0, .5) + np.sign(x) * .35; s = unit(V(math.cos(a), g.uniform(-.7, .7), -math.sin(a)))
            for j in range(N_ + 1): t = j / N_; q = b + d * H_ * t + V(bend * H_ * t ** 2.2 * .45, 0, -abs(bend) * H_ * t ** 3 * .16); lim = size * .485; q[0] = np.clip(q[0], -lim, lim); Q.append((q - s * W_ / 2, q + s * W_ / 2, t))
            for j in range(N_):
                (a0, a1, t0), (b0, b1, t1) = Q[j], Q[j + 1]; f = lambda c, t: (uv[0] + (uv[2] - uv[0]) * c, uv[1] + (uv[3] - uv[1]) * t); P += [a0, a1, b1, a0, b1, b0]; U += [f(0, t0), f(1, t0), f(1, t1), f(0, t0), f(1, t1), f(0, t1)]
        O.append(thing(k + str(len(O)), P, U, flat(f"{k}{g.random()}", p, tint=tint)))
    return O
G, Y, D_ = (1.55, 1.45, 1.05), (3.1, 2.2, 1.15), (4.2, 2.7, 1.55)
front(0, .52, blades(.52, [("brins", 95, .30, .0085, G, .22), ("brins", 40, .24, .008, Y, .3), ("fines", 14, .40, 0, (1.3, 1.25, .8), .15)]))
front(1, .52, blades(.52, [("brins", 60, .30, .0085, G, .25), ("brins", 60, .28, .008, D_, .32), ("fines", 16, .42, 0, (1.6, 1.4, .8), .2)]))
front(2, .52, blades(.52, [("brins", 95, .30, .0075, D_, .36), ("brins", 20, .24, .008, G, .3), ("epis", 7, .46, 0, (1.2, 1.1, .9), .2)]))
front(3, 1.05, blades(1.05, [("brins", 80, .74, .0105, (1.7, 1.55, 1.0), .17), ("epis_v", 22, .95, 0, (1.6, 1.4, .9), .13), ("brins", 45, .48, .010, Y, .3), ("fines", 18, .95, 0, (1.7, 1.45, .8), .12)]))
front(4, 1.05, blades(1.05, [("brins", 85, .70, .0095, D_, .22), ("epis", 30, .98, 0, (1.45, 1.25, .95), .15), ("brins", 28, .44, .010, (1.9, 1.6, 1.0), .3)]))
def model(n, h, tint, turn=0., tilt=0., only=None, dx=0.):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{MOD}/{n}/{n}.gltf"); L = [o for o in bpy.data.objects if o not in before]; M_ = sorted([o for o in L if o.type == "MESH"], key=lambda o: o.name); keep = M_ if only is None else [M_[i % len(M_)] for i in only]; O = []
    for o in keep:
        me = o.data; me.calc_loop_triangles(); W_ = np.array(o.matrix_world); co = np.array([v.co[:] for v in me.vertices]) @ W_[:3, :3].T + W_[:3, 3]; ix = np.array([t.vertices[:] for t in me.loop_triangles]).ravel(); li = np.array([t.loops[:] for t in me.loop_triangles]).ravel(); uv = np.zeros(len(me.loops) * 2); me.uv_layers[0].data.foreach_get("uv", uv); O.append((co[ix], uv.reshape(-1, 2)[li]))
    P = np.concatenate([o[0] for o in O]); U = np.concatenate([o[1] for o in O]); clean([o for o in L if o.type == "MESH"]); c, s = math.cos(turn), math.sin(turn); P = P - [*(P.min(0) + P.max(0))[:2] / 2, P[:, 2].min()]; P = P @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]); c, s = math.cos(tilt), math.sin(tilt); P = P @ np.array([[1, 0, 0], [0, c, s], [0, -s, c]]); P[:, 2] -= P[:, 2].min(); k = h / max(np.ptp(P[:, 0]), np.ptp(P[:, 2])); im = f"{MOD}/{n}/textures/{n}_diff_1k.jpg"
    print("MODELE", n, len(M_), len(P) // 3, P.min(0).round(2), P.max(0).round(2), flush=True); m = flat(f"{n}{g.random()}", os.path.abspath(im), tint=tint); mm = m.node_tree; [x for x in mm.nodes if x.type == "MATH"][0].inputs[1].default_value = -1; return [thing(n, P * k + V(dx, 0, 0), U, m)]
fern = lambda tint: blades(1.0, [("feuille3", 15, .80, .30, tint, .42), ("feuille3", 9, .50, .22, tint, .62)])
front(5, 1.0, fern((1.15, 1.25, .62))); front(6, 1.0, fern((3.6, 1.55, .50)))
front(7, .9, [o for i, (h, x) in enumerate(((.80, -.02), (.66, -.24), (.70, .22), (.50, -.36), (.52, .36), (.40, .08))) for o in model("nettle_plant", h, (1.9, 1.9, 1.2), .5 + i * 1.3, .0, [i % 3], x)])
front(8, .6, [o for i, (h, x) in enumerate(((.42, 0.), (.30, -.17), (.32, .18))) for o in model("weed_plant_02", h, (2.2, 2.0, 1.2), .4 + i * 1.7, .5, [i], x)])
sp = dict(card="feuille", feuilles=["noisetier", "noisetier", "jaune"], taille=.080, densite=1.25, brin=(.12, .08, .055), graine=5); O = branch(sp, 51); im = shoot(T, 256, S, 1.0, (0, 0, 5), (0, 0, 0), 24); clean(O); im = im.resize((S // 2 + 120, S)); q = Image.new("RGBA", (S, S)); q.paste(im, ((S - im.width) // 2, 0)); cell(9, q)
sp = dict(card="feuille", feuilles=["erable", "erable2", "roux"], taille=.085, densite=1.2, brin=(.12, .08, .055), graine=5); O = branch(sp, 52); im = shoot(T, 256, S, 1.0, (0, 0, 5), (0, 0, 0), 24); clean(O); im = im.resize((S // 2 + 120, S)); q = Image.new("RGBA", (S, S)); q.paste(im, ((S - im.width) // 2, 0)); cell(10, q)
front(11, 1.05, blades(1.05, [("epis", 44, 1.0, 0, (1.1, 1.0, .85), .14), ("brins", 40, .6, .010, D_, .25)]))
# On the ground, from above.
def strewn(i, n, sets, size, extra=None):
    L = {}; O = []
    for _ in range(n):
        s = sets[g.integers(len(sets))]; R, a, _ = leaves(s); uv = R[g.integers(len(R))]; P, U = L.setdefault(s, ([], [])); r = .40 * math.sqrt(g.random()); t = g.uniform(0, 6.28); y = g.uniform(0, 6.28); d = V(math.cos(y), math.sin(y), g.uniform(-.3, .3)); n_ = unit(V(g.normal(0, .3), g.normal(0, .3), 1)); d = unit(d - n_ * np.dot(d, n_)); l = size * g.uniform(.7, 1.2); quad(P, U, V(r * math.cos(t), r * math.sin(t), g.uniform(0, .05)) - d * l / 2, d, n_, l, l / uv[4], uv[:4], a)
    O = [thing(s, *L[s], flat(f"{s}{g.random()}", leaves(s)[2])) for s in L]; O += extra() if extra else []; im = shoot(T, S, S, 1.0, (0, 0, 5), (0, 0, 0), 24); clean(O); cell(i, im, 1)
strewn(12, 34, ["jaune", "jaune", "erable2", "roux"], .13); strewn(13, 40, ["chene", "hetre", "roux", "chene"], .13)
def twigs():
    W = []
    for _ in range(9):
        a = g.uniform(0, 6.28); d = V(math.cos(a), math.sin(a), 0); b = V(*g.uniform(-.25, .25, 2), .02); l = g.uniform(.18, .42); p = b - d * l / 2; r = g.uniform(.004, .010)
        for j in range(4): q = p + d * l / 4; stick(W, p, q, r * (1 - j * .2), r * (.8 - j * .2)); p = q; d = unit(d + V(*g.normal(0, .18, 2), 0)); g.random() < .5 and stick(W, p, p + unit(d + V(*g.normal(0, .9, 2), 0)) * l * .3, r * .5, r * .2)
    return [thing("bois", W, np.zeros((len(W), 2)), flat("brindille", col=(.13, .095, .07)))]
strewn(14, 9, ["chene", "roux"], .11, twigs)
def stones():
    before = set(bpy.data.objects); O = []; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o0 = bpy.context.object; co = np.array([v.co[:] for v in o0.data.vertices]); ix = np.array([p.vertices[:] for p in o0.data.polygons]).ravel(); clean([o0])
    for _ in range(26):
        c = co.copy()
        for q in range(9): n_ = unit(g.normal(size=3)); h = g.uniform(.55, .9); e = c @ n_; c -= np.outer(np.maximum(0, e - h), n_)
        r = .018 + .05 * g.random() ** 3; c = c * r * [g.uniform(.8, 1.3), g.uniform(.8, 1.3), .7]; t = g.uniform(0, 6.28); R_ = .40 * math.sqrt(g.random()); k = g.uniform(.12, .30); O.append(thing("p", (c + V(R_ * math.cos(t), R_ * math.sin(t), r * .3))[ix], np.zeros((len(ix), 2)), flat(f"p{g.random()}", col=(k * 1.05, k, k * .90))))
    return O
strewn(15, 4, ["roux", "chene"], .10, stones)
A.save(f"{OUT}/nat_herbes_feuilles.webp", quality=82, exact=True); os.remove(T); print("fini", os.path.getsize(f"{OUT}/nat_herbes_feuilles.webp"))
