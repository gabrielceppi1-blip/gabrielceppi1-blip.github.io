"""The quad: body, handlebar, one wheel, and the far copy that holds them all. Written straight in the format of the packs.
python plus_quad.py <quad.glb> <metal_jerrycan_green folder> <folder f/>    Metres, wheels at zero, front towards north (-z in the game)."""
import bpy, bmesh, json, sys, os, math
import numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageFilter
SRC, JER, OUT = sys.argv[1:4]; K = .0108; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC); bpy.context.view_layer.update()
O = {o.name.split("_")[0]: o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("Icosphere")}
im = {i.name: i for i in bpy.data.images}
def pix(i): w, h = i.size; a = np.empty(w * h * 4, np.float32); i.pixels.foreach_get(a); return (a.reshape(h, w, 4)[::-1, :, :3] * 255).clip(0, 255)
C, LX = pix(im["Image_0"]), pix(im["Image_1"])
M0 = Matrix.Rotation(math.pi, 4, "Z") @ Matrix.Scale(K, 4) @ Matrix.Translation((0, 0, 66.95))
def data(o):
    """The mesh of a piece, in metres."""
    me = o.data.copy(); me.transform(M0 @ o.matrix_world); return me
def less(me, n, sew=.0008):
    q = bmesh.new(); q.from_mesh(me); bmesh.ops.remove_doubles(q, verts=q.verts[:], dist=sew); q.to_mesh(me); q.free(); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.75)
    ob = bpy.data.objects.new("m", me); bpy.context.scene.collection.objects.link(ob)
    if n < len(me.polygons): d = ob.modifiers.new("d", "DECIMATE"); d.ratio = n / len(me.polygons)
    return bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
def tris(me):
    me.calc_loop_triangles(); T = np.array([t.loops[:] for t in me.loop_triangles]); V = np.array([v.co[:] for v in me.vertices]); l = np.array([x.vertex_index for x in me.loops]); no = np.array([x.vector[:] for x in me.corner_normals]); u = np.array([x.uv[:] for x in me.uv_layers[0].data]); u[:, 1] = 1 - u[:, 1]
    return V[l].astype(np.float32), no.astype(np.float32), u.astype(np.float32), T
# ---------- Pictures ----------
H, W = C.shape[:2]; rng = np.random.default_rng(5)
def noise(n, seed): return np.asarray(Image.fromarray((np.random.default_rng(seed).random((n, n)) * 255).astype("u1")).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W]; lum = C.mean(2); sat = C.max(2) - C.min(2)
paint = np.clip((lum - 62) / 70, 0, 1) * np.clip(1 - (sat - 26) / 20, 0, 1); paint[(xx < 285 * W / 1024) & (yy < 350 * H / 1024)] = 0; paint[(xx < 60 * W / 1024)] = 0; paint[(xx > 878 * W / 1024)] = 0
# height of every point of the picture on the machine: mud climbs from below
hi = np.full((H, W), 1.0, np.float32); vu = np.zeros((H, W), bool)      # vu: the points of the picture that some piece really uses
for k in ("Handle", "Parts", "Wheel", "Wheel2", "Wheel3", "Wheel4", "Body"):
    P, N, U, T = tris(data(O[k])); uv = U[T]; uv = (uv - np.floor(uv.mean(1, keepdims=True))) * np.array([W, H]); z = P[T][:, :, 2]      # some pieces use the picture one turn further
    for a, b in zip(uv, z):
        x0, y0 = np.floor(a.min(0)).astype(int) - 1; x1, y1 = np.ceil(a.max(0)).astype(int) + 1; x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
        if x1 <= x0 or y1 <= y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); d = (a[1, 1] - a[2, 1]) * (a[0, 0] - a[2, 0]) + (a[2, 0] - a[1, 0]) * (a[0, 1] - a[2, 1])
        if abs(d) < 1e-6: continue
        w0 = ((a[1, 1] - a[2, 1]) * (gx - a[2, 0]) + (a[2, 0] - a[1, 0]) * (gy - a[2, 1])) / d; w1 = ((a[2, 1] - a[0, 1]) * (gx - a[2, 0]) + (a[0, 0] - a[2, 0]) * (gy - a[2, 1])) / d; w2 = 1 - w0 - w1; s = (w0 > -.15) & (w1 > -.15) & (w2 > -.15); vu[y0:y1, x0:x1] |= s
        if k == "Body": q = hi[y0:y1, x0:x1]; q[s] = (w0 * b[0] + w1 * b[1] + w2 * b[2])[s]
n1, n2, n3 = noise(9, 1), noise(23, 2), noise(160, 3)
# olive drab, brown and black patches with soft edges, worn at the ridges
camo = np.zeros((H, W, 3), np.float32) + np.array([86, 97, 54]); a = np.clip((n1 * .65 + n2 * .35 - .56) * 16, 0, 1)[..., None]; camo = camo * (1 - a) + np.array([70, 56, 38]) * a; b = np.clip((noise(8, 9) * .6 + noise(26, 8) * .4 - .60) * 16, 0, 1)[..., None]; camo = camo * (1 - b) + np.array([36, 38, 30]) * b
wear = np.clip(lum / 205, .25, 1.12)[..., None]; col = C * (1 - paint[..., None]) + camo * wear * (.92 + .16 * n3[..., None]) * paint[..., None]
scratch = np.clip((np.asarray(Image.fromarray(lum.astype("u1")).filter(ImageFilter.GaussianBlur(5))).astype(np.float32) - lum - 10) / 26, 0, 1) * paint; col = col * (1 - .55 * scratch[..., None]) + np.array([42, 38, 33]) * .55 * scratch[..., None]
dark = (1 - paint) * np.clip(1 - (lum - 14) / 60, 0, 1) * np.clip(1 - (sat - 20) / 20, 0, 1); col += dark[..., None] * np.array([17, 17, 17]) * (.8 + .5 * n3[..., None])
mud = np.clip((.80 - hi + (n2 - .5) * .42 + (n3 - .5) * .30) * 3.2, 0, 1) * (.55 + .45 * n3); mud = np.maximum(mud, np.clip((n2 - .70) * 5, 0, 1) * .35 * (hi < .99)); mud *= .82; mud[(xx > 470 * W / 1024) & (xx < 800 * W / 1024) & (yy > 240 * H / 1024) & (yy < 520 * H / 1024)] *= .45
col = col * (1 - mud[..., None] * .82) + np.array([96, 78, 55]) * (.75 + .5 * n3[..., None]) * mud[..., None] * .82
fond = np.asarray(Image.fromarray((~vu).astype('u1') * 255).filter(ImageFilter.MinFilter(3))) > 128; col[fond] = np.array([30, 31, 26])      # nothing light may leak in at the seams
lampe = (xx > .852 * W) & (xx < .9 * W) & (yy > .585 * H) & (yy < .745 * H); col[lampe] = np.where((yy < .665 * H)[..., None], np.array([44, 43, 37]), np.array([84, 83, 64]))[lampe] * (.86 + .28 * n3[..., None])[lampe]      # the drawing of a lamp ran over the edge of a mudguard
roue = (xx < 285 * W / 1024) & (yy < 350 * H / 1024); col[roue] = (col[roue] * .80 + np.array([34, 28, 20]) * (.4 + .9 * n2[roue][:, None])) 
# relief: from the drawing, deep on the tyres
g = np.asarray(Image.fromarray(lum.clip(0, 255).astype("u1")).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32); k = np.where(roue, .060, .012); dx = (np.roll(g, -1, 1) - np.roll(g, 1, 1)) * k; dy = (np.roll(g, -1, 0) - np.roll(g, 1, 0)) * k; e = noise(300, 7) - .5; dx += (np.roll(e, -1, 1) - np.roll(e, 1, 1)) * .10; dy += (np.roll(e, -1, 0) - np.roll(e, 1, 0)) * .10
dx[lampe] = dy[lampe] = 0; nz = 1 / np.sqrt(dx * dx + dy * dy + 1); nor = np.dstack([-dx * nz, dy * nz, nz]) * .5 + .5
rough = np.where(roue, 226, 0) + np.where(roue, 0, 1) * (paint * 128 + (1 - paint) * 158); rough = rough * (1 - mud) + 236 * mud + (n3 - .5) * 26; rough[lampe] = 238; metal = np.where(roue, 0, (1 - paint) * 26) * (1 - mud)
sv = lambda a, n, s, q=84: Image.fromarray(a.clip(0, 255).astype("u1")).resize((s, s), Image.LANCZOS).save(f"{OUT}/plus_quad_{n}.webp", quality=q)
sv(col, "Quad_col", 1024); sv(nor * 255, "Quad_nor", 1024, 86); sv(np.dstack([np.full_like(rough, 255), rough, metal]), "Quad_arm_", 512, 74)
L = LX * .78 + 6; sv(L, "Quad_feux_col", 256)
j = Image.open(f"{JER}/textures/metal_jerrycan_green_diff_1k.jpg") if os.path.exists(f"{JER}/textures/metal_jerrycan_green_diff_1k.jpg") else None
MATS = {"Quad": dict(couleur="plus_quad_Quad_col.webp", relief="plus_quad_Quad_nor.webp", rugosite_metal="plus_quad_Quad_arm_.webp", rugosite=.8, metal=0, verre=False), "Quad feux": dict(couleur="plus_quad_Quad_feux_col.webp", rugosite=.22, metal=0, verre=False)}
# ---------- Shapes ----------
blob = bytearray()
def store(a):
    while len(blob) % 4: blob.append(0)
    k = len(blob); blob.extend(a.tobytes()); return k
def part(m, P, N, U, X):
    X = np.asarray(X); q = np.concatenate([P.round(4), N.round(2), U.round(4)], 1)[X.ravel()]; _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); f = X.ravel()[f]; P, N, U = P[f], N[f], U[f]; mn, sz = P.min(0), np.maximum(np.ptp(P, 0), 1e-5)
    p = np.zeros((len(P), 4), "<u2"); p[:, :3] = ((P - mn) / sz * 65535).round(); r = np.zeros((len(P), 4), "i1"); r[:, :3] = (N * 127).round().clip(-127, 127)
    return dict(m=m, n=len(P), i=int(X.size), w=0, p=store(p), r=store(r), u=store(U.astype("<f4")), x=store(inv.ravel().astype("<u2")), mn=[float(v) for v in mn], sz=[float(v) for v in sz])
def move(a, d): return a[0] + np.array(d, np.float32), a[1], a[2], a[3]
def join(L): d = np.cumsum([0] + [len(x[0]) for x in L]); return [np.concatenate([x[k] for x in L]) for k in range(3)] + [np.concatenate([x[3] + d[i] for i, x in enumerate(L)])]
ASSETS = {}
def asset(n, near, far, hull=None):
    parts = dict(near=[part(m, *a) for m, a in near if len(a[3])], far=[part(m, *a) for m, a in far if len(a[3])]); col = np.array(hull if hull is not None else [[-.01, -.01, 0, .01, -.01, 0, .01, .01, .01]], "<f4").reshape(-1, 9); ASSETS[n] = dict(parts=parts, col=dict(n=len(col), p=store(col)), lamps=[]); print(n, {k: sum(p["i"] // 3 for p in v) for k, v in parts.items()}, "matières", len(near), "col", len(col))
def caisse(a, b):
    x0, y0, z0 = a; x1, y1, z1 = b; v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]; out = []
    for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): out += [[*v[q[0]], *v[q[1]], *v[q[2]]], [*v[q[0]], *v[q[2]], *v[q[3]]]]
    return out
def shape(f):
    """A mesh made by hand, with the box of its own as picture."""
    b = bmesh.new(); f(b); me = bpy.data.meshes.new("s"); b.to_mesh(me); b.free(); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.7); me.uv_layers.new(name="UVMap"); return tris(me)
def rouleau(b, r=.105, l=.62):
    """A canvas rolled up: folds along it, ends drawn in."""
    n, m = 22, 16; R = []
    for i in range(m + 1):
        t = i / m; x = (t - .5) * l; e = 1 - .30 * max(0, abs(t - .5) * 2 - .86) / .14; s = 1 - .13 * (math.exp(-((t - .24) / .035) ** 2) + math.exp(-((t - .76) / .035) ** 2)); R.append([b.verts.new((x, math.cos(a) * r * e * s * (1 + .035 * math.sin(a * 5 + t * 7)), math.sin(a) * r * .88 * e * s * (1 + .035 * math.sin(a * 3 + t * 11)))) for a in [j / n * 2 * math.pi for j in range(n)]])
    for i in range(m):
        for j in range(n): b.faces.new((R[i][j], R[i][(j + 1) % n], R[i + 1][(j + 1) % n], R[i + 1][j]))
    b.faces.new(R[0]); b.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
def sangle(b, x=0, r=.099, w=.034):
    n = 18; A = [[b.verts.new((x + s * w / 2, math.cos(a) * r * 1.02, math.sin(a) * r * .905)) for a in [j / n * 2 * math.pi for j in range(n)]] for s in (-1, 1)]
    for j in range(n): b.faces.new((A[0][j], A[0][(j + 1) % n], A[1][(j + 1) % n], A[1][j]))
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:])
def rond(at_, out, n=14, r=.304, w=.138):
    """A far wheel: the tread round it, the rim on its two sides."""
    P, N, U, X = [], [], [], []
    for j_ in range(n + 1):
        a = j_ / n * 2 * math.pi; c, s = math.cos(a), math.sin(a)
        for sx, u in ((-1, .012), (1, .078)): P.append((sx * w, c * r, s * r)); N.append((0, c, s)); U.append((u, .32 * abs(math.sin(a * 1.5))))
    for j_ in range(n): q = j_ * 2; X += [(q, q + 2, q + 1), (q + 1, q + 2, q + 3)]
    for sx in (-1, 1):
        o = len(P); P.append((sx * w * .8, 0, 0)); N.append((sx, 0, 0)); U.append((.196, .253))
        for j_ in range(n): a = j_ / n * 2 * math.pi; P.append((sx * w, math.cos(a) * r, math.sin(a) * r)); N.append((sx * .8, math.cos(a) * .6, math.sin(a) * .6)); U.append((.196 + math.cos(a) * .069, .253 + math.sin(a) * .069))
        for j_ in range(n): t = (o, o + 1 + j_, o + 1 + (j_ + 1) % n); X.append(t if sx > 0 else t[::-1])
    return np.array(P, np.float32) + np.array(at_, np.float32), np.array(N, np.float32), np.array(U, np.float32), np.array(X)
body = tris(less(data(O["Body"]), 5000)); parts = tris(less(data(O["Parts"]), 99)); lights = join([tris(less(data(O[k]), 999)) for k in ("Lights", "Lights2")])
box = lambda k: (lambda P: (P.min(0), P.max(0)))(np.array([v.co[:] for v in data(O[k]).vertices]))
AX = {}
for k in ("Wheel", "Wheel2", "Wheel3", "Wheel4"): lo, hi_ = box(k); AX[k] = ((lo + hi_) / 2).round(4).tolist(); print(k, AX[k], "rayon", round(float(hi_[2] - lo[2]) / 2, 4), "large", round(float(hi_[0] - lo[0]), 3))
lo, hi_ = box("Body"); print("CORPS", lo.round(3), hi_.round(3)); lo, hi_ = box("Handle"); print("GUIDON", lo.round(3), hi_.round(3))
hp = np.array([v.co[:] for v in data(O["Handle"]).vertices]); g = hp[np.abs(hp[:, 0]) > .33]; print("POIGNÉES", g.min(0).round(3), g.max(0).round(3)); st = hp[np.abs(hp[:, 0]) < .05]; print("COLONNE", st.min(0).round(3), st.max(0).round(3))
piv = np.array([0, float((st[:, 1].min() + st[:, 1].max()) / 2), float(st[:, 2].min())], np.float32); print("PIVOT", piv.round(4))
hand = move(tris(less(data(O["Handle"]), 1100)), -piv); rk = next(k for k in AX if AX[k][0] > 0 and AX[k][1] > 0); wheel = move(tris(less(data(O[rk]), 1240, .0012)), -np.array(AX[rk]))
rack = {}
bp = np.array([v.co[:] for v in data(O["Body"]).vertices]); f_ = bp[(bp[:, 1] > .72) & (np.abs(bp[:, 0]) < .3)]; r_ = bp[(bp[:, 1] < -.70) & (np.abs(bp[:, 0]) < .3)]; print("PORTE-BAGAGES avant z", f_[:, 2].max().round(3), "arrière z", r_[:, 2].max().round(3)); ZF = float(f_[:, 2].max())
def tache(a, u0, v0, du, dv):
    """A shape made by hand takes its colour from a corner of the same picture."""
    P = a[0]; return P, a[1], np.stack([u0 + du * (P[:, 0] / .62 + .5), v0 + dv * (P[:, 2] / .22 + .5)], 1).astype(np.float32), a[3]
roll = move(tache(shape(rouleau), .858, .680, .034, .052), (0, .80, ZF + .092)); belts = join([move(tache(shape(lambda b, x=x: sangle(b, x)), .858, .600, .034, .052), (0, .80, ZF + .092)) for x in (-.162, .162)])
asset("quad", [("Quad", join([body, parts, roll, belts])), ("Quad feux", lights)],
 [("Quad", join([tris(less(data(O["Body"]), 620, .004)), tris(less(data(O["Handle"]), 120, .03))] + [rond(AX[k], AX[k][0]) for k in AX])), ("Quad bache", move(shape(lambda b: rouleau(b)), (0, .80, ZF + .092)))][:1],
 caisse((-.40, -1.02, .22), (.40, 1.04, .86)) + caisse((-.30, -.62, .86), (.30, .30, .92)) + caisse((-.36, .22, .86), (.36, .52, 1.08)))
asset("quad_guidon", [("Quad", hand)], [("Quad", hand)]); asset("quad_roue", [("Quad", wheel)], [("Quad", wheel)])
json.dump(dict(assets=ASSETS, mats=MATS), open(f"{OUT}/plus_quad.json", "w"), separators=(",", ":")); open(f"{OUT}/plus_quad.bin", "wb").write(blob); print("octets", len(blob), sum(os.path.getsize(f"{OUT}/{x}") for x in os.listdir(OUT) if x.startswith("plus_quad")))
