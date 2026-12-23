"""Stumps, a fallen trunk, bushes in autumn: what lies in the woods. Poly Haven models (CC0) made light, bushes grown with the branches of arbres.py.
python souches.py <leaf pictures> <barks> <out> <models>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); MOD = sys.argv[4]; sys.argv = sys.argv[:4]
from arbres import *
import arbres
from mathutils import Matrix
def light_mesh(n, want, h, only=None, turn=0.):
    """One object of a file, its triangles brought down, on the ground, h metres tall."""
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{MOD}/{n}/{n}.gltf"); L = [o for o in bpy.data.objects if o not in before]; Q = sorted([o for o in L if o.type == "MESH"], key=lambda o: o.name); o = Q[only or 0]; tot = sum(len(p.vertices) - 2 for p in o.data.polygons); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, want / tot); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.calc_loop_triangles(); W_ = np.array(o.matrix_world)
    co = np.array([v.co[:] for v in me.vertices]) @ W_[:3, :3].T + W_[:3, 3]; ix = np.array([t.vertices[:] for t in me.loop_triangles]).ravel(); li = np.array([t.loops[:] for t in me.loop_triangles]).ravel(); uv = np.zeros(len(me.loops) * 2); me.uv_layers[0].data.foreach_get("uv", uv); no = np.array([c.vector[:] for c in me.corner_normals])[li] @ np.linalg.inv(W_[:3, :3])
    P = co[ix]; P -= [*(P.min(0) + P.max(0))[:2] / 2, P[:, 2].min()]; k = h / P[:, 2].max(); no /= np.maximum(1e-6, np.linalg.norm(no, axis=1, keepdims=True)); U = uv.reshape(-1, 2)[li]; U[:, 1] = 1 - U[:, 1]; clean([o_ for o_ in L if o_.type == "MESH"]); print("MODELE", n, tot, "->", len(P) // 3, (np.ptp(P, 0) * k).round(2), flush=True); return P * k, no, U
def bag(P, N, U): b = Bag(); b.P, b.N, b.U, b.F, b.A = list(P), list(N), list(U), [0.] * len(P), [1.] * len(P); return b
def hull(w, d, h, s=8):
    c = []; q = [V(math.cos(k * 6.2832 / s) * w / 2, math.sin(k * 6.2832 / s) * d / 2, 0) for k in range(s)]
    for k in range(s): a, b = q[k], q[(k + 1) % s]; z0, z1 = V(0, 0, -.2), V(0, 0, h); c += [[a + z0, b + z0, b + z1], [a + z0, b + z1, a + z1], [a + z1, b + z1, z1]]
    return np.array(c)
def save_tex(n, name):
    im = Image.open(f"{MOD}/{n}/textures/{n}_diff_1k.jpg").convert("RGB").resize((512, 512), Image.LANCZOS); im.save(f"{OUT}/{name}_col.webp", quality=80); Image.open(f"{MOD}/{n}/textures/{n}_nor_gl_1k.jpg").convert("RGB").resize((512, 512), Image.LANCZOS).save(f"{OUT}/{name}_nor.webp", quality=82); return dict(couleur=f"{name}_col.webp", relief=f"{name}_nor.webp", rugosite=.92, metal=0, verre=False)
for n, name, h in (("tree_stump_01", "souche_1", .62), ("tree_stump_02", "souche_2", .55)):
    a, b = light_mesh(n, 1500, h), light_mesh(n, 160, h); s = np.ptp(a[0], 0); arbres.MATS["Mousse " + name] = save_tex(n, "n_" + name)
    arbres.ASSETS[name] = dict(parts=dict(near=[part("Mousse " + name, bag(*a))], far=[part("Mousse " + name, bag(*b))]), col=dict(n=0, p=0), lamps=[]); c = hull(s[0] * .55, s[1] * .55, h * .92); arbres.ASSETS[name]["col"] = dict(n=len(c), p=store(c.astype(np.float32)))
# Bushes: many thin stems from the foot, each one carries two or three branches full of leaves.
BUSH = dict(
 buisson_or=dict(feuilles=["noisetier", "jaune", "noisetier"], taille=.10, densite=1.05, graine=91, H=2.0, R=1.05, tiges=9, brin=(.13, .09, .06)),
 buisson_roux=dict(feuilles=["hetre", "roux", "erable"], taille=.085, densite=1.15, graine=92, H=1.6, R=1.0, tiges=9, brin=(.12, .07, .05)),
 buisson_nu=dict(card="nu", feuilles=[], graine=93, H=1.7, R=1.0, tiges=8, brin=(.16, .13, .11)))
for name, sp in BUSH.items():
    sp.setdefault("card", "feuille"); sp["ecorce"] = f"{BARK}/n_ecorce_hetre.webp"; tex = cards(name, sp); g = np.random.default_rng(sp["graine"]); H, R = sp["H"], sp["R"]; near, leafn, leaff = Bag(), Bag(), Bag(); ball = lambda p: unit(np.r_[p[:2] / R, p[2] / H * 1.3 + .1]); ao = lambda p: .42 + .58 * smooth(.05, .95, np.hypot(p[0], p[1]) / R * .6 + p[2] / H * .6); C = []
    for i in range(sp["tiges"]):
        a = i * 2.4 + g.uniform(-.3, .3); d = unit(V(math.cos(a) * g.uniform(.25, .75), math.sin(a) * g.uniform(.25, .75), 1)); l = H * g.uniform(.55, .85); pts = [V(math.cos(a) * .08, math.sin(a) * .08, -.1)]
        for j in range(3): d = unit(d + V(math.cos(a), math.sin(a), 0) * .12 + g.normal(0, .08, 3)); pts.append(pts[-1] + d * l / 3)
        tube(near, pts, [.016, .012, .008, .004], 3, .8, [0, .1, .25, .4], [.6] * 4)
        for q in (.35, .62, .9): b = pts[0] + (pts[3] - pts[0]) * q; y = a + g.uniform(-1.1, 1.1); e = unit(V(math.cos(y), math.sin(y), g.uniform(.25, .95))); n_ = unit(V(0, 0, 1) * .7 + ball(b) * .5 + g.normal(0, .4, 3)); n_ = unit(n_ - e * np.dot(e, n_)); C.append((b, e, n_, .95 * g.uniform(.8, 1.15) * R, .52 * R))
    for j, (b, e, n_, l, wd) in enumerate(C): card(leafn, b, e, n_, l, wd, j % 2, .3, ao, ball, 2, .14, .16); j % 3 or card(leaff, b, e, n_, l * 1.5, wd * 1.7, j % 2, .3, ao, ball, 1, 0, .1)
    k = "n_" + name; arbres.ASSETS[name] = dict(parts=dict(near=[part("Bois " + k, near), part("Feuilles " + k, leafn)], far=[part("Feuilles " + k, leaff)]), col=dict(n=0, p=0), lamps=[]); arbres.MATS["Bois " + k] = dict(couleur="n_ecorce_hetre.webp", rugosite=.95, metal=0, verre=False); arbres.MATS["Feuilles " + k] = dict(couleur=f"{name}_feuilles.webp", rugosite=.8, metal=0, verre=False); print("BUISSON", name, len(leafn.P) // 3, len(near.P) // 3, len(leaff.P) // 3, flush=True)
n = "plus_nature_c"; json.dump(dict(assets=arbres.ASSETS, mats=arbres.MATS), open(f"{OUT}/{n}.json", "w"), separators=(",", ":")); open(f"{OUT}/{n}.bin", "wb").write(arbres.blob); print("octets", len(arbres.blob))
