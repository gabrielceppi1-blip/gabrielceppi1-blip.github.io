"""Vehicles, weapons, props and plants. python objets.py <models> <textures> <out> <opengameart folder> <trees folder>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outils import *
OGA, TREES = os.path.abspath(sys.argv[4]), os.path.abspath(sys.argv[5])
GEN = OUT + "/Textures"
def fbx(p): b = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=p); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in b and o.type == "MESH"]
def blend(p):
    b = set(bpy.data.objects)
    with bpy.data.libraries.load(p) as (a, c): c.objects = a.objects; c.images = a.images
    n = [o for o in bpy.data.objects if o not in b]
    for o in n:
        if o.name not in scene.collection.objects: scene.collection.objects.link(o)
    bpy.context.view_layer.update(); return [o for o in n if o.type == "MESH"]
def loose(o):
    """Separate pieces of a mesh in world space, by box: (mesh, low, high)."""
    b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); seen, out = set(), []
    for f in b.faces:
        if f in seen: continue
        st, g = [f], []; seen.add(f)
        while st:
            x = st.pop(); g.append(x)
            for e in x.verts:
                for y in e.link_faces:
                    if y not in seen: seen.add(y); st.append(y)
        v = {v for x in g for v in x.verts}; out.append(([x.index for x in g], [min(q.co[i] for q in v) for i in range(3)], [max(q.co[i] for q in v) for i in range(3)]))
    return b, out
def finish(b, mats, name, smooth=.7):
    me = bpy.data.meshes.new(name); b.to_mesh(me); b.free(); [me.materials.append(m) for m in mats]
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=smooth); me.update(); return me
# --- Army pick-up, made from a CC0 off-road car: the back is cut and becomes a bed ---
paint_ = pbr("Kaki", (.115, .125, .070), rough=.55, metal=.15); black = pbr("Plastique noir", (.018, .018, .02), rough=.6); rubber = pbr("Caoutchouc", (.022, .021, .02), rough=.92); metal_ = pbr("Metal noir", (.03, .03, .032), rough=.5, metal=.6)
glass = pbr("Pare-brise glass", (.03, .04, .045), rough=.06); amber = pbr("Orange", (.8, .25, .02), rough=.3); red_ = pbr("Rouge feu", (.6, .02, .01), rough=.3); white_ = pbr("Phare", (.9, .85, .7), rough=.15); bare = pbr("Metal nu", (.5, .5, .5), rough=.3, metal=.9)
def swap(m):
    n = m.name
    for k, v in (("glass", glass), ("paint", paint_), ("rubber", rubber), ("plastic", black), ("black metal", metal_), ("orange", amber), ("red", red_), ("yellow", white_), ("mirror", bare), ("bare", bare)):
        if k in n: return v
    return paint_
O = fbx(OGA + "/x_soviet_military_off-road_vehicle_0/soviet military off-road vehicle.fbx")
body = next(o for o in O if "body" in o.name); wheel = next(o for o in O if o.name.endswith("wheel"))
b, parts = loose(body); b.faces.ensure_lookup_table(); drop = set()
for f, lo, hi in parts:
    if lo[1] > 2.7 and hi[2] > 2.2: drop |= set(f)                                 # spare wheel
    if lo[1] > .3 and lo[2] > 1.5 and hi[1] < 1.5: drop |= set(f)                    # rear side windows
bmesh.ops.delete(b, geom=[b.faces[i] for i in drop], context="FACES")
CUT, WAIST = .34, 1.56
up = [g for g in b.verts[:] + b.edges[:] + b.faces[:]]
bmesh.ops.bisect_plane(b, geom=up, plane_co=(0, CUT, 0), plane_no=(0, 1, 0)); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(0, 0, WAIST), plane_no=(0, 0, 1))
bmesh.ops.delete(b, geom=[f for f in b.faces if f.calc_center_median().y > CUT and f.calc_center_median().z > WAIST], context="FACES")
me = finish(b, [swap(m) for m in body.data.materials], "pickup"); S = .76
A = Asset("pickup"); A.M = turn(180) @ Matrix.Scale(S, 4); A.mesh(me, Matrix(), "near")
def bx(a, c, m, l="near far"): A.box(a, c, m, 2, "snwetb", l, col=False)
bx((-1.17, CUT - .05, .95), (1.17, CUT, 1.62), paint_)
for a, c in (((-1.17, CUT - .05, 1.62), (-.85, CUT, 2.66)), ((.85, CUT - .05, 1.62), (1.17, CUT, 2.66)), ((-.85, CUT - .05, 2.42), (.85, CUT, 2.72)), ((-.85, CUT - .05, 1.6), (.85, CUT, 1.86))): bx(a, c, paint_)
bx((-.85, CUT - .035, 1.86), (.85, CUT - .02, 2.42), glass)
bx((-1.1, CUT, 1.02), (1.1, 2.82, 1.08), metal_)
for s in (-1, 1): bx((s * 1.02, CUT, 1.05), (s * 1.17, 2.86, WAIST + .02), paint_); bx((s * .98, CUT, WAIST), (s * 1.21, 2.9, WAIST + .07), metal_); A.bar((s * 1.02, CUT + .16, 1.1), (s * 1.02, CUT + .16, 2.72), .045, metal_)
bx((-1.17, 2.80, .95), (1.17, 2.90, WAIST), paint_); A.bar((-1.06, CUT + .16, 2.72), (1.06, CUT + .16, 2.72), .045, metal_)
for y in (.9, 1.5, 2.1): A.box((-1.0, y, 1.08), (1.0, y + .06, 1.1), acier, 2, "snwet", "near", col=False)
for k in ("a", "b"):
    A.piece("old_military_crate", "old_military_crate_" + k, T((-.55 if k == "a" else .5, 1.0, 1.09)) @ turn(6) @ Matrix.Scale(1.25, 4), 500, 0) if "old_military_crate" in kits else None
# Seats, dashboard, wheel.
for s in (-1, 1): bx((s * .55 - .3, -.45, 1.2), (s * .55 + .3, .12, 1.36), black, "near"); bx((s * .55 - .3, .05, 1.36), (s * .55 + .3, .2, 2.05), black, "near")
bx((-1.05, -.98, 1.45), (1.05, -.78, 1.72), black, "near")
A.box((-1.2, -2.7, .75), (1.2, .3, 1.8), paint_, 2, "snwetb", "far", col=False); A.poly([(-1.1, -.95, 1.8), (1.1, -.95, 1.8), (1, -.55, 2.7), (-1, -.55, 2.7)], glass, 2, "far", False); A.box((-1.1, -.5, 1.8), (1.1, .3, 2.72), paint_, 2, "snwetb", "far", col=False)
A.hull((-1.3, -2.85, .5), (1.3, CUT, 1.85)); A.hull((-1.15, -.75, 1.85), (1.15, CUT, 2.75)); A.hull((-1.2, CUT, .5), (1.2, 2.9, 1.08))
for a, c in (((-1.2, CUT, 1.08), (-1.02, 2.9, 1.6)), ((1.02, CUT, 1.08), (1.2, 2.9, 1.6)), ((-1.2, 2.78, 1.08), (1.2, 2.9, 1.6))): A.hull(a, c)
b = bmesh.new(); b.from_mesh(wheel.data); b.transform(wheel.matrix_world); c = [sum(v.co[i] for v in b.verts) / len(b.verts) for i in range(3)]; b.transform(T((-c[0], -c[1], -c[2]))); print("ROUE", [round(x * S, 3) for x in c])
A = Asset("roue")
def disc(prof, m, n=22, layers="near far"):
    """A shape turned around x; prof = (x, radius)."""
    P, N, U = [], [], []
    for (x0, r0), (x1, r1) in zip(prof, prof[1:]):
        l = math.hypot(x1 - x0, r1 - r0) or 1; nx, nr = -(r1 - r0) / l, (x1 - x0) / l
        for i in range(n):
            f = lambda x, r, k: (x, r * math.cos(k * 2 * math.pi / n), r * math.sin(k * 2 * math.pi / n)); g = lambda k: (nx, nr * math.cos(k * 2 * math.pi / n), nr * math.sin(k * 2 * math.pi / n))
            for x, r, k in ((x0, r0, i), (x0, r0, i + 1), (x1, r1, i + 1), (x0, r0, i), (x1, r1, i + 1), (x1, r1, i)): P.append(f(x, r, k)); N.append(g(k)); U.append((0, 0))
    P, N = np.array(P, np.float32), np.array(N, np.float32); t_ = P.reshape(-1, 3, 3); w = (np.cross(t_[:, 1] - t_[:, 0], t_[:, 2] - t_[:, 0]) * N.reshape(-1, 3, 3).mean(1)).sum(1) < 0; t_[w] = t_[w][:, ::-1]; q_ = N.reshape(-1, 3, 3); q_[w] = q_[w][:, ::-1]
    A.add(layers, m, t_.reshape(-1, 3), q_.reshape(-1, 3), np.array(U, np.float32))
RW = .40
disc([(-.11, .24), (-.125, .30), (-.115, .365), (-.085, RW), (.085, RW), (.115, .365), (.125, .30), (.11, .24)], rubber)
disc([(.10, .24), (.095, .215), (.05, .20), (.045, .11), (.075, .095), (.08, .0)], paint_); disc([(-.08, 0), (-.08, .24)], metal_)
for i in range(44):
    k = i * 2 * math.pi / 44; s = -1 if i % 2 else 1; A.M = Matrix.Rotation(k, 4, "X"); A.box((s * .012, -.013, RW - .012), (s * .118, .013, RW + .010), rubber, 1, "snwet", "near", col=False)
for i in range(5): A.M = Matrix.Rotation(i * 1.2566, 4, "X"); A.box((.05, -.012, .14), (.066, .012, .165), bare, 1, "snwetb", "near", col=False)
A.M = Matrix()
# --- Helicopters and plane: ready-made models from Sketchfab (CC-BY, see CREDITS), nose towards -y in the files ---
SK = sys.argv[6]
def ready(f):
    s = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{SK}/{f}.glb"); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in s and o.type == "MESH" and not o.name.startswith("Icosphere")]
def looks(m, name, tint=None, rough=.6, metal=0., size=2048):
    """A material of the file, repainted in army colours; no words, no stars."""
    b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None); out = {}
    for k in ("Base Color", "Normal"):
        todo = [l.from_node for l in b.inputs[k].links]
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); out[k] = a.reshape(h, w, 4)[::-1, :, :3]; break
            todo += [l.from_node for i in n.inputs for l in i.links]
    if "Base Color" not in out: return pbr(name, tuple(b.inputs["Base Color"].default_value[:3]), rough=rough, metal=metal)
    a = out["Base Color"]
    if tint is not None:
        im = Image.fromarray((np.clip(a, 0, 1) * 255).astype("u1")); soft = np.asarray(im.convert("L").filter(ImageFilter.MedianFilter(31)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255; l = a.mean(2); l = np.where(abs(l - soft) > .10, soft + np.clip(l - soft, -.06, .05), l); l = l / max(.05, l.mean()); a = np.clip(l, .25, 1.6)[..., None] * np.array(tint, np.float32)
    else:
        red = np.clip((a[..., 0] - np.maximum(a[..., 1], a[..., 2]) - .10) * 14, 0, 1)[..., None]; a = a * (1 - red) + np.array([.20, .22, .16]) * red; a = a ** 1.15 * .9
    Image.fromarray((np.clip(a, 0, 1) * 255).astype("u1")).resize((size, size), Image.LANCZOS).save(f"{GEN}/{name}_col.jpg", quality=93); n = None
    if "Normal" in out: n = f"{GEN}/{name}_nor.jpg"; Image.fromarray((np.clip(out["Normal"], 0, 1) * 255).astype("u1")).resize((1024, 1024), Image.LANCZOS).save(n, quality=93)
    return pbr(name, f"{GEN}/{name}_col.jpg", n, rough, None, metal)
from PIL import ImageFilter
def put(A, L, M, mats, near, far):
    n = sum(len(o.data.polygons) for o in L)
    for layer, want in (("near", near), ("far", far)):
        for o in L:
            q = o.data.copy(); e = len(q.polygons); keep = max(24, int(e * want / n)); lo = max(o.dimensions) * .0075
            if layer == "far" and lo < .8: continue
            if keep < e: light(q, keep)
            A.M = M; A.mesh(q, o.matrix_world, layer, mats(o))
import inspect
def heli(f, name, s, isrotor, istail, mats, near, far, ground, forward=0.):
    O = ready(f); rot = [o for o in O if isrotor(o.name)]; tail = [o for o in O if istail(o.name)]; rest = [o for o in O if o not in rot and o not in tail]
    def middle(L):
        o = max(L, key=lambda o: len(o.data.vertices)); return np.array([(o.matrix_world @ v.co)[:] for v in o.data.vertices])
    def hub(L, ax):  # the centre of a turning thing: the middle of its farthest points
        P = np.vstack([middle([o]) for o in L]); a, b = [i for i in range(3) if i != ax]; c = P.mean(0)
        for _ in range(60): d = np.hypot(P[:, a] - c[a], P[:, b] - c[b]); m = d > d.max() * .985; c[[a, b]] += (P[m][:, [a, b]].mean(0) - c[[a, b]]) * .5 / (1 + _ * .1)
        c[ax] = np.median(P[:, ax]); return Vector(c)
    h, q = hub(rot, 2), hub(tail, 0); base = turn(180) @ Matrix.Scale(s, 4) @ T((-h.x, -h.y - forward / s, -ground))
    put(ASSET(name), rest, base, mats, near, far); g = lambda v: base @ v; print("HELICO", name, "rotor", g(h)[:], "queue", g(q)[:])
    put(ASSET("rotor" + ("_" + name if name != "helico" else "")), rot, turn(180) @ Matrix.Scale(s, 4) @ T(-h), mats, 3200, 500); put(ASSET("rotor_queue" + ("_" + name if name != "helico" else "")), tail, turn(180) @ Matrix.Scale(s, 4) @ T(-q), mats, 1500, 250)
ASSET = Asset
_m = {}
def mi8(o):
    k = o.data.materials[0].name.split(".")[0]
    if k not in _m: _m[k] = glass if k == "Glass" else looks(o.data.materials[0], "Heli " + k, (.215, .235, .165) if "texture" in k else None, .62, .1)
    return _m[k]
heli("ab981d28", "helico", .0075, lambda n: n.startswith("Rotor_Hub"), lambda n: n.startswith("rotor_q"), mi8, 11000, 1500, 0., .4)
A = ASSETS["helico"]; A.M = Matrix(); A.hull((-1.2, -1.9, .45), (1.2, 4.0, 2.6)); A.hull((-.5, -1.9, 2.5), (.5, 2.2, 3.1)); A.hull((-.3, -8.6, 1.7), (.3, -1.9, 2.7))
_h = {}
def hind(o):
    if not _h: _h[0] = looks(o.data.materials[0], "Heli attaque", None, .6, .1)
    return _h[0]
heli("bb65bdfd", "attaque", .0085, lambda n: "rotor" in n.lower() and "tail" not in n.lower() and "rear" not in n.lower(), lambda n: "rotor" in n.lower() and ("tail" in n.lower() or "rear" in n.lower()), hind, 15000, 1800, -37.)
O = ready("1706174d"); _p = {}
def cargo(o):
    k = o.data.materials[0].name
    if k not in _p: _p[k] = looks(o.data.materials[0], "Avion " + k.replace(".", ""), None, .55, .15)
    return _p[k]
props = [o for o in O if "Material.003" in o.data.materials[0].name]; put(Asset("avion"), [o for o in O if o not in props], turn(180) @ Matrix.Scale(.0085, 4), cargo, 11000, 2500)
A = Asset("helice"); o = props[0]; c = sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices); put(A, [o], turn(180) @ Matrix.Scale(.0085, 4) @ T(-c), cargo, 900, 900)
print("HELICES", [(turn(180) @ Matrix.Scale(.0085, 4) @ (sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)))[:] for o in props])
# --- Weapons: grip at the origin is measured in the game; the barrel goes to +y ---
def orm(name, rough, metal, ao=None):
    im = [Image.open(p).convert("L").resize((1024, 1024)) for p in (ao or rough, rough, metal)]
    if not ao: im[0] = Image.new("L", (1024, 1024), 255)
    Image.merge("RGB", im).save(f"{GEN}/{name}_arm_.jpg", quality=92); return f"{GEN}/{name}_arm_.jpg"
def small(name, p, q=93): Image.open(p).convert("RGB").resize((2048, 2048), Image.LANCZOS).save(f"{GEN}/{name}.jpg", quality=q); return f"{GEN}/{name}.jpg"
G = OGA + "/x_m4a1_0/M4A1/M4A1_"
m4 = pbr("Arme M4", small("m4_col", G + "Base_Color.png"), small("m4_nor", G + "Normal.png"), .5, None, 1, orm("m4", G + "Roughness.png", G + "Metallic.png"))
O = fbx(OGA + "/x_m4a1_0/M4A1/M4A1.fbx"); A, B = Asset("m4"), Asset("m4_chargeur")
for o in O: (B if o.name == "Magazine" else A).mesh(o.data, o.matrix_world, "near", m4)
for k_, v in A.g.items():
    # The folding rear sight goes: it would hide the red dot.
    for i, (P_, N_, U_) in enumerate(v): c_ = P_.reshape(-1, 3, 3).mean(1); keep = np.repeat(~((c_[:, 2] > .0535) & (c_[:, 1] < -.04) & (c_[:, 1] > -.12)), 3); v[i] = (P_[keep], N_[keep], U_[keep])
O = blend(OGA + "/akm54.blend")
for i in bpy.data.images:
    if i.name.startswith("Material_"):
        q = f"{GEN}/akm_{i.name[9:]}"
        if not os.path.exists(q): open(q, "wb").write(i.packed_file.data)
ak = pbr("Arme AKM", small("akm_col", GEN + "/akm_BaseColor.png"), small("akm_nor", GEN + "/akm_Normal.png"), .5, None, 1, orm("akm", GEN + "/akm_Roughness.png", GEN + "/akm_Metallic.png", GEN + "/akm_AmbientOcclusion.png"))
A, B = Asset("akm"), Asset("akm_chargeur"); b, parts = loose(O[0]); b.faces.ensure_lookup_table()
for f, lo, hi in sorted(parts, key=lambda p: p[1][2])[:4]: print("AKM", len(f), [round(x, 3) for x in lo], [round(x, 3) for x in hi])
mag = set(sorted(parts, key=lambda p: p[1][2])[0][0])
for t_, keep in ((A, False), (B, True)):
    c = b.copy(); c.faces.ensure_lookup_table(); bmesh.ops.delete(c, geom=[f for f in c.faces if (f.index in mag) != keep], context="FACES"); t_.mesh(finish(c, [ak], "akm" + str(keep), .6), Matrix(), "near")
O = blend(OGA + "/ksr-29.blend"); k = next(o for o in O if o.name == "Cube" and len(o.data.polygons) > 3000 or o.name.startswith("Cube") and o.dimensions.x > 9)
for i in bpy.data.images:
    if i.name.startswith("Sniper_KSR_29_Col") and i.packed_file: open(GEN + "/ksr_col0.png", "wb").write(i.packed_file.data)
print("KSR", [x for x in os.listdir(GEN) if x.startswith("ksr")])
ks = pbr("Arme KSR", small("ksr_col", GEN + "/ksr_col0.png"), None, .42, None, .4); A = Asset("ksr")
for o in O:
    if o.type == "MESH" and o.dimensions.x < 20 and len(o.data.polygons) > 60:
        d = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = bpy.data.meshes.new_from_object(d); light(q, 7000 if o.dimensions.x > 9 else 2500); print("KSR", o.name, len(q.polygons)); A.M = Matrix.Scale(.118, 4) @ turn(90); A.mesh(q, o.matrix_world, "near", ks)
load("service_pistol"); A, B = Asset("pistolet"), Asset("pistolet_culasse"); A.M = B.M = turn(90)
for p, near in (("service_pistol_pistol_a", 3000), ("service_pistol_trigger_a", 100), ("service_pistol_hammer_a", 150)): A.piece("service_pistol", p, None, near, 0, "near", True)
B.piece("service_pistol", "service_pistol_slide_a", None, 1500, 0, "near", True)
for w in ("m4", "m4_chargeur", "akm", "akm_chargeur", "ksr", "pistolet", "pistolet_culasse"):
    P = np.concatenate([x[0] for v in ASSETS[w].g.values() for x in v]); print("ARME", w, P.min(0).round(3), P.max(0).round(3))
# --- Red dot sight, on the rail of the rifle: base, tube, two rings, knobs ---
A = Asset("viseur"); vm = pbr("Viseur noir", (.022, .022, .024), rough=.42, metal=.55); A.box((-.013, -.03, 0), (.013, .03, .008), vm, .1, "snwet", "near", col=False); A.box((-.008, -.022, .008), (.008, .022, .022), vm, .1, "snwe", "near", col=False)
def ring(prof, cx, cz, n=28):
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        for i in range(n):
            a, b_ = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; p = lambda y, r, t: (cx + r * math.cos(t), y, cz + r * math.sin(t)); A.poly([p(y0, r0, b_), p(y0, r0, a), p(y1, r1, a), p(y1, r1, b_)], vm, .1, "near", False)
ring([(-.034, .0165), (-.034, .0195), (-.026, .0205), (-.024, .0185), (.022, .0185), (.024, .0215), (.036, .0215), (.036, .0175), (-.034, .0165)], 0, .040)
A.box((.017, -.007, .034), (.028, .007, .046), vm, .1, "snwetb", "near", col=False); A.box((-.006, -.006, .057), (.006, .006, .066), vm, .1, "snwet", "near", col=False)
# --- Cartridge cases and bullets, true sizes: 5.56, 7.62, 9 mm ---
laiton = pbr("Laiton", (.62, .42, .14), rough=.24, metal=1.); cuivre = pbr("Cuivre", (.60, .27, .13), rough=.3, metal=1.)
def lathe(A, prof, m, n=10):
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        for i in range(n):
            a, b_ = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; p = lambda y, r, t: Vector((r * math.cos(t), y, r * math.sin(t)))
            q = [p(y0, r0, a), p(y0, r0, b_), p(y1, r1, b_), p(y1, r1, a)]; N = [Vector((math.cos(t), (r0 - r1) / max(1e-6, abs(y1 - y0)) if abs(r0 - r1) < abs(y1 - y0) * 3 else 0, math.sin(t))).normalized() for t in (a, b_, b_, a)]
            if abs(y1 - y0) < 1e-5: N = [Vector((0, -1 if r1 > r0 else 1, 0))] * 4
            for t in ((0, 2, 1), (0, 3, 2)): A.add("near", m, np.array([q[j] for j in t], np.float32), np.array([N[j] for j in t], np.float32), np.zeros((3, 2), np.float32))
for n, l, r, neck, bl in (("556", 45, 4.8, 3.2, 13), ("762", 39, 5.65, 4.3, 17), ("9", 19, 4.95, 4.95, 10)):
    k = .001; A = Asset("douille_" + n); s = [(0, 0), (0, r), (1.2, r), (1.7, r * .84), (2.6, r * .84), (3.2, r * .985)]
    s += [(l * .78, r * .94), (l * .87, neck), (l, neck), (l, neck * .88), (l * .8, neck * .8), (l * .8, 0)] if neck < r else [(l, r * .97), (l, r * .88), (l * .6, r * .88), (l * .6, 0)]
    lathe(A, [((y - l / 2) * k, x * k) for y, x in s], laiton); A = Asset("balle_" + n); lathe(A, [((y - bl / 2) * k, x * neck * k) for y, x in ((0, 0), (0, .85), (2, .97), (bl * .45, .97), (bl * .7, .72), (bl * .9, .32), (bl, 0))], cuivre)
# --- Containers and gabions ---
O = {o.name: o for o in blend(OGA + "/x_container/container.blend")}; X = OGA + "/x_container/textures/"
def sans_nom(f):
    """The big name painted on the sides goes away: the ribs run up and down, so the strip just under it takes its place."""
    i = np.asarray(Image.open(X + f).convert("RGB")).copy(); k = i.shape[0] / 600
    for y in (180, 304, 426): a, b, c, d = int(y * k), int((y + 17) * k), int(100 * k), int(270 * k); e = b - a; i[a:b, c:d] = i[a + e:b + e, c:d]
    q = f"{GEN}/sansnom_{f}"; Image.fromarray(i).save(q); return q
for n, o, t in (("conteneur_a", "container", "container.png"), ("conteneur_b", "container_painted_1", "container_painted.png"), ("conteneur_c", "container_painted_2", "container_painted_corners.png")):
    m = pbr("Conteneur " + n[-1], sans_nom(t) if n[-1] != "c" else X + t, X + "container_norm.png", .65, {"a": None, "b": None, "c": (.62, .75, .95)}[n[-1]], .3); A = Asset(n); o = O[o]; z = min(v.co.z for v in o.data.vertices)
    A.M = Matrix.Diagonal((1, 1.21, 1.14, 1)); w = o.matrix_world.copy(); w.translation = (0, 0, 0); A.mesh(o.data, w, "near far", m)
    P = np.concatenate([x[0] for v in A.g.values() for x in v]); lo, hi = P.min(0), P.max(0); A.g = {k: [(p - np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]], np.float32), q, u) for p, q, u in v] for k, v in A.g.items()}; A.M = Matrix(); A.hull((-3.05, -1.22, 0), (3.05, 1.22, 2.6))
A = Asset("conteneur_ouvert"); cs = mat("Conteneur tole", "container_side", (.85, .72, .55))
for s in (-1, 1): A.box((-3.05, s * 1.22 - .04, .12), (3.05, s * 1.22 + .04, 2.6), cs, 2.6, "snwetb")
A.box((-3.05, -1.22, 2.52), (3.05, 1.22, 2.6), cs, 2.6); A.box((-3.05, -1.22, 0), (3.05, 1.22, .14), bois2, 2); A.box((2.97, -1.2, .1), (3.05, 1.2, 2.6), cs, 2.6)
for s in (-1, 1): A.M = T((-3.05, s * 1.22, 0)) @ turn(-s * 110 + (180 if s > 0 else 180)); A.box((0, -.04, .12), (1.18, .03, 2.55), cs, 2.6)
A.M = Matrix(); bpy.ops.wm.obj_import(filepath=OGA + "/x_hesco/hesco_sand.obj"); o = bpy.context.selected_objects[0]
Image.open(OGA + "/x_hesco/diffuse.tga").convert("RGB").resize((1024, 1024)).save(GEN + "/hesco_col.jpg", quality=90); Image.open(OGA + "/x_hesco/normal.tga").convert("RGB").resize((1024, 1024)).save(GEN + "/hesco_nor.jpg", quality=90)
m = pbr("Gabion", GEN + "/hesco_col.jpg", GEN + "/hesco_nor.jpg", .95); c = [o.matrix_world @ v.co for v in o.data.vertices]; lo, hi = [min(v[i] for v in c) for i in range(3)], [max(v[i] for v in c) for i in range(3)]; k = 1.3 / (hi[2] - lo[2])
for n, xs in (("gabion", (0,)), ("gabions", (-1.3, 0, 1.3))):
    A = Asset(n)
    for x in xs: A.M = T((x, 0, 0)) @ Matrix.Scale(k, 4) @ T((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])); A.mesh(o.data, o.matrix_world, "near far", m)
    A.M = Matrix(); A.hull((min(xs) - .65, -.65, 0), (max(xs) + .65, .65, 1.25))
# --- Props of the kits ---
for n in ("barrel_03", "wooden_crate_02", "old_military_crate", "wooden_military_crate", "rock_07", "rock_moss_set_01", "shrub_02", "searsia_lucida", "grass_medium_02", "metal_jerrycan_green", "lateral_sea_marker", "portable_generator", "flood_lights", "dead_tree_trunk", "modular_wooden_pier", "metal_office_desk"): load(n)
def prop(name, kit, near, far, pieces=None, s=1., a=0., col=True, own=False):
    A = Asset(name); ps = pieces or list(kits[kit]); A.M = turn(a) @ Matrix.Scale(s, 4)
    for p in ps: A.piece(kit, p, None, max(30, near // len(ps)), max(12, far * 3 // len(ps)) if far else 0, "near", own or len(ps) > 1)
    if col:
        P = np.concatenate([x[0] for v in A.g.values() for x in v]); A.M = Matrix(); A.hull(P.min(0), P.max(0))
    return A
prop("voiture", "covered_car", 3000, 160, a=0, col=False); ASSETS["voiture"].M = Matrix(); ASSETS["voiture"].hull((-.8, -2.1, 0), (.8, 2.1, .95)) if 0 else None
P = np.concatenate([x[0] for v in ASSETS["voiture"].g.values() for x in v]); lo, hi = P.min(0), P.max(0); L_ = 1 if hi[1] - lo[1] > hi[0] - lo[0] else 0; ASSETS["voiture"].hull(lo, [hi[0], hi[1], lo[2] + (hi[2] - lo[2]) * .62]); a_, b_ = lo.copy(), hi.copy(); a_[L_] += .28 * (hi - lo)[L_]; b_[L_] -= .2 * (hi - lo)[L_]; ASSETS["voiture"].hull(a_, b_)
prop("barriere", "concrete_road_barrier", 500, 40); prop("barriere_b", "concrete_road_barrier_02", 700, 50); prop("caisse", "wooden_crate_01", 500, 24, s=1.5); prop("caisse_b", "wooden_crate_02", 700, 24, ["wooden_crate_02_crate"], 1.3); prop("caisse_armee", "wooden_military_crate", 900, 24, ["wooden_military_crate"], 1.2)
prop("fut", "barrel_03", 500, 40); prop("pneu", "old_tyre", 400, 40, ["old_tyre"]); prop("poubelle", "metal_trash_can", 900, 50, ["metal_trash_can_rust"], 1.1); prop("sac", "trashbag", 500, 30, col=False, s=1.2); prop("carton", "cardboard_box_01", 200, 16, s=1.5); prop("armoire", "utility_box_02", 700, 30, s=1.2)
prop("jerrican", "metal_jerrycan_green", 700, 20, col=False); prop("groupe", "portable_generator", 2500, 60, s=1.2); prop("balise", "lateral_sea_marker", 1200, 60, col=False); prop("bois_mort", "dead_tree_trunk", 1500, 80); prop("tuyau", "concrete_road_barrier", 300, 20) if 0 else None
A = Asset("lampadaire"); galva = pbr("Galva", (.36, .37, .38), rough=.45, metal=.7); light_ = pbr("Lampe", (.95, .93, .85), rough=.2)
def tube(A, p, r, m, n=8, layers="near far", metres=1.):
    """A round bar through points, with a thickness at each."""
    p = [Vector(x) for x in p]; rings = []; d = 0
    for i, x in enumerate(p):
        u = (p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]).normalized(); s = u.cross(Vector((0, 1, 0)) if abs(u.y) < .9 else Vector((1, 0, 0))).normalized(); t = u.cross(s); d += (x - p[i - 1]).length if i else 0
        rings.append([(x + (s * math.cos(a) + t * math.sin(a)) * r[i], s * math.cos(a) + t * math.sin(a), (k / n * max(1, round(r[0] * 6.28 / metres)), d / metres)) for k, a in ((k, 2 * math.pi * k / n) for k in range(n + 1))])
    P, N, U = [], [], []
    for a, b in zip(rings, rings[1:]):
        for k in range(n):
            for q in (a[k], a[k + 1], b[k + 1], a[k], b[k + 1], b[k]): P.append(q[0]); N.append(q[1]); U.append(q[2])
    A.add(layers, m, np.array(P, np.float32), np.array(N, np.float32), np.array(U, np.float32))
tube(A, [(0, 0, -.2), (0, 0, 1), (0, 0, 5.6), (.25, 0, 6.0), (1.1, 0, 6.15)], [.085, .08, .055, .045, .04], galva); A.box((-.16, -.16, -.2), (.16, .16, .06), beton, 2, "snwet", col=False)
A.box((1.0, -.13, 6.1), (1.62, .13, 6.2), galva, 1, "snwetb", col=False); A.box((1.08, -.10, 6.085), (1.56, .10, 6.1), light_, 1, "b", col=False); A.hull((-.1, -.1, 0), (.1, .1, 6))
A = Asset("poteau"); K = kits["modular_electricity_poles"]
for n in K:
    if n.startswith("preset_01_") and "fastener" not in n: A.piece("modular_electricity_poles", n, T((1.5 * 1, 0, 0)) if 0 else None, 260, 30, "near", True)
P = np.concatenate([x[0] for v in A.g.values() for x in v]); lo, hi = P.min(0), P.max(0); print("POTEAU", lo, hi)
A = Asset("grillage")
for i in range(2): A.piece("modular_chainlink_fence", "modular_chainlink_fence_double", T((2 + i * 2 - 2, 0, 0)), 260, 0, "near", False) if 0 else None
A.whole; A.piece("modular_chainlink_fence", "modular_chainlink_fence_double", T((1, 0, 0)), 300, 30); A.piece("modular_chainlink_fence", "modular_chainlink_fence_post", T((1, 0, 0)), 90, 12); A.hull((-1, -.04, 0), (1, .04, 2.45))
for i, (kit, p, s) in enumerate((("rock_07", None, 5.), ("rock_moss_set_01", 2, 1.1), ("rock_moss_set_01", 0, 1.8), ("rock_moss_set_01", 4, 2.2))):
    q = sorted(kits[kit])[p or 0]; A = Asset(f"rocher_{i}"); A.M = Matrix.Scale(s, 4); A.piece(kit, q, None, 2600, 320); P = np.concatenate([x[0] for v in A.g.values() for x in v]); lo, hi = P.min(0), P.max(0); d = np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2] + .12 * (hi[2] - lo[2])], np.float32)
    A.g = {k: [(x - d, y, u) for x, y, u in v] for k, v in A.g.items()}; A.M = Matrix(); lo, hi = lo - d, hi - d; A.col += [[Vector(v) for v in t] for (l, m_), g_ in A.g.items() if l == "far" for x, y, u in g_ for t in x.reshape(-1, 3, 3)]; print("ROCHER", i, (hi - lo).round(2))
def thin(me, target, seed=3):
    """A plant with fewer leaves: some are taken away whole, the others grow. Stems are simplified on their own."""
    tris = lambda m: sum(len(p.vertices) - 2 for p in m.polygons)
    def parts(m):
        b = bmesh.new(); b.from_mesh(m); bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=1e-6); b.verts.index_update(); seen, L = set(), []
        for v in b.verts:
            if v.index in seen: continue
            q, I = [v], []; seen.add(v.index)
            while q:
                u = q.pop(); I.append(u)
                for e in u.link_edges:
                    w = e.other_vert(u)
                    if w.index not in seen: seen.add(w.index); q.append(w)
            L.append((I, sum(len(f.verts) - 2 for f in {f for u in I for f in u.link_faces})))
        return b, L
    g = random.Random(seed); b, L = parts(me); med = sorted(x[1] for x in L)[len(L) // 2]; H = []
    for stem in (True, False):
        if not stem: b, L = parts(me)
        bmesh.ops.delete(b, geom=[u for I, n in L if (n > med * 6) != stem for u in I], context="VERTS"); m = me.copy(); b.to_mesh(m); b.free(); H.append(m)
    stem, leaf = H; budget = target * .35
    if len(stem.polygons) and tris(stem) > budget: plain(stem, budget)
    b, L = parts(leaf); n = len(L); each = max(4, min(tris(leaf) / max(1, n), 9)); b.free()
    if tris(leaf) > n * each: plain(leaf, n * each)
    b, L = parts(leaf); tot = sum(x[1] for x in L); f = min(1, target * .65 / max(1, tot)); k = min(2.6, f ** -.5); kill = []
    for I, _ in L:
        if g.random() > f: kill += I; continue
        c = sum((u.co for u in I), Vector()) / len(I)
        for u in I: u.co = c + (u.co - c) * k
    bmesh.ops.delete(b, geom=kill, context="VERTS"); b.from_mesh(stem); out = me.copy(); b.to_mesh(out); b.free(); print("FEUILLES", n, "garde", round(f, 2), "x", round(k, 2), tris(out)); return out
for i, (kit, p, s, n) in enumerate((("searsia_lucida", "searsia_lucida_c", 1.05, 3400), ("shrub_02", "shrub_02_a", 1., 3000), ("searsia_lucida", "searsia_lucida_g", 1.9, 1500), ("searsia_lucida", "searsia_lucida_f", 1.7, 2000))):
    p = next(x for x in sorted(kits[kit]) if x.startswith(p)); me, w = kits[kit][p]; me = thin(me, n); kits[kit]["_maigre"] = (me, Matrix()); A = Asset(f"buisson_{i}"); A.M = Matrix.Scale(s, 4); [A.piece(kit, "_maigre", T((.09 * math.cos(q * 2.1) * bool(q), .09 * math.sin(q * 2.1) * bool(q), 0)) @ turn(q * 118) @ Matrix.Scale(1 - q * .13, 4), n * 2, 0) for q in range(3 if i > 1 else 1)]; del kits[kit]["_maigre"]; P = np.concatenate([x[0] for v in A.g.values() for x in v]); print("BUISSON", i, np.ptp(P, 0).round(2), len(P) // 3)
for i, p in enumerate(sorted(kits["grass_medium_02"])[2:5]):
    A = Asset(f"herbe_{i}"); A.piece("grass_medium_02", p, None, 1300, 0); P = np.concatenate([x[0] for v in A.g.values() for x in v]); print("HERBE", i, np.ptp(P, 0).round(2))
A = Asset("ponton"); A.piece("modular_wooden_pier", "modular_wooden_pier_section_02", None, 1500, 90); P = np.concatenate([x[0] for v in A.g.values() for x in v]); print("PONTON", P.min(0).round(2), P.max(0).round(2))
# --- Trees ---
def far_pictures(A, f, leaf, wood):
    """Draws the near tree seen from three sides in <f>_loin.webp. Gives half its width, its bottom and its top."""
    from PIL import Image, ImageFilter
    sc = bpy.context.scene; hidden = [o for o in sc.objects if not o.hide_render]; [setattr(o, "hide_render", True) for o in hidden]; made = []; every = []
    for (l, mt), v in A.g.items():
        if l != "near": continue
        P = np.concatenate([x[0] for x in v]).astype(float); U = np.concatenate([x[2] for x in v]); every.append(P); me = bpy.data.meshes.new("loin"); me.from_pydata(P.tolist(), [], np.arange(len(P)).reshape(-1, 3).tolist()); me.uv_layers.new(name="u").data.foreach_set("uv", U.astype(np.float32).ravel())
        src = next(n.image for n in mt.node_tree.nodes if n.type == "TEX_IMAGE" and n.image.colorspace_settings.name == "sRGB"); n = bpy.data.materials.new("loin"); n.use_nodes = True; t = n.node_tree; t.nodes.clear(); im = t.nodes.new("ShaderNodeTexImage"); im.image = src; e = t.nodes.new("ShaderNodeBsdfDiffuse"); out = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(im.outputs[0], e.inputs[0])
        if mt is leaf: tr = t.nodes.new("ShaderNodeBsdfTransparent"); mx = t.nodes.new("ShaderNodeMixShader"); th = t.nodes.new("ShaderNodeMath"); th.operation = "GREATER_THAN"; th.inputs[1].default_value = .38; t.links.new(im.outputs[1], th.inputs[0]); t.links.new(th.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(e.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], out.inputs[0])
        else: t.links.new(e.outputs[0], out.inputs[0])
        me.materials.append(n); o = bpy.data.objects.new("loin", me); sc.collection.objects.link(o); made.append(o)
    E = np.concatenate(every); RX = float(np.hypot(E[:, 0], E[:, 1]).max()) * 1.03; Z0 = -.5; Z1 = float(E[:, 2].max()) + .15; H_ = Z1 - Z0; W_ = 2 * RX
    cam = bpy.data.objects.new("loin", bpy.data.cameras.new("loin")); sc.collection.objects.link(cam); old = sc.camera; sc.camera = cam; cam.data.type = "ORTHO"; cam.data.clip_end = 200; cam.data.ortho_scale = max(W_, H_)
    sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 64; sc.cycles.max_bounces = 3; sc.world = w = bpy.data.worlds.new("loin"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.35; sc.render.film_transparent = True; sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
    k = 1024 / max(W_, H_); sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = round(W_ * k), round(H_ * k), 100; F = Image.new("RGBA", (1024, 1024)); tmp = f"{TREES}/_loin.png"
    for i in range(3):
        a = i * math.pi / 3; look = Vector((-math.sin(a), math.cos(a), 0)); cam.location = Vector((0, 0, (Z0 + Z1) / 2)) - look * 60; cam.rotation_euler = look.to_track_quat("-Z", "Y").to_euler(); sc.render.filepath = tmp; bpy.ops.render.render(write_still=True)
        F.paste(Image.open(tmp).convert("RGBA").resize((512, 512), Image.LANCZOS), (512 * (i % 2), 512 * (1 - i // 2)))
    os.remove(tmp); a = np.asarray(F).astype(np.float32); m = a[..., 3:] / 255; c = a[..., :3] * (m > .5); k = (m > .5).astype(np.float32)
    for r in (2, 6, 20, 60):          # the colour goes on around the leaves: no dark edge
        b = np.asarray(Image.fromarray((c * k).clip(0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32); t = np.asarray(Image.fromarray((k[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)[..., None] / 255; new = (k < .5) & (t > .02); c = np.where(new, b / np.maximum(t, .02), c); k = np.where(new, 1, k)
    Image.fromarray(np.dstack([c.clip(0, 255), a[..., 3]]).astype(np.uint8)).save(f"{TREES}/{f}_loin.webp", quality=86, exact=True)
    for o in made + [cam]: bpy.data.objects.remove(o)
    sc.camera = old; [setattr(o, "hide_render", False) for o in hidden]; print("LOIN", f, round(RX, 2), round(Z1, 2)); return RX, Z0, Z1
for name, f in (("arbre_a", "tree_small_02"), ("arbre_b", "island_tree_02"), ("sapin", "fir_tree_01")):
    j = json.load(open(f"{TREES}/{f}.json")); A = Asset(name); P = np.array(j["p"], np.float32); N_ = np.array(j["n"], np.float32); U = np.array(j["u"], np.float32)
    m = pbr("Bois " + name, f"{TREES}/{f}_bois.webp", rough=.95)
    if f == "island_tree_02":
        # The scan gives no clean trunk: a new one, with branches that reach the tufts of leaves.
        m = pbr("Bois " + name, HERE + "/../Essai/ressources/textures/island_tree_02_ecorce.jpg", rough=.95); K_ = np.array(j["cards"])[:, :3]; C_ = K_[R.sample(range(len(K_)), 11)]
        for _ in range(12): g_ = ((K_[:, None] - C_[None]) ** 2).sum(2).argmin(1); C_ = np.array([K_[g_ == i].mean(0) if (g_ == i).any() else C_[i] for i in range(len(C_))])
        mid = K_.mean(0); fork = Vector((mid[0] * .35, mid[1] * .35, j["haut"] * .36)); tube(A, [(0, 0, -1.6), (0, 0, -.35), (0, 0, .05), (0, 0, .5), Vector((mid[0] * .08, mid[1] * .1, 1.3)), Vector((mid[0] * .2, mid[1] * .21, (1.3 + j["haut"] * .36) / 2)), fork], [.62, .47, .36, .285, .24, .215, .20], m, 14, "near", 1.2)
        for c in C_: c = Vector(c); tube(A, [fork - Vector((0, 0, .35)), fork.lerp(c, .16) + Vector((0, 0, .2)), fork.lerp(c, .42) + Vector((0, 0, .36)), fork.lerp(c, .72) + Vector((0, 0, .2)), c], [.17, .13, .09, .055, .02], m, 8, "near", 1.2)
    else: A.add("near", m, P, N_, U)
    wood_ = m
    m = pbr("Feuilles " + name, f"{TREES}/{f}_feuilles.webp", rough=.8); far = pbr("Loin " + name, f"{TREES}/{f}_loin.webp", rough=.9); C = np.array(j["centre"]); C[2] -= j["haut"] * .12
    pp, nn, uu = [], [], []
    for i, (x, y, z, a, t, s) in enumerate(j["cards"]):
        ctr = np.array([x, y, z]); r = np.array(Matrix.Rotation(a, 3, "Z") @ Matrix.Rotation(t, 3, "X")); q = [ctr + r @ np.array([u * s * .62, 0, v * s * .62]) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; u0, v0 = .5 * (i % 2), .5 * (i // 2 % 2); w = [(u0, v0), (u0 + .5, v0), (u0 + .5, v0 + .5), (u0, v0 + .5)]
        for k in (0, 1, 2, 0, 2, 3): d = q[k] - C; pp.append(q[k]); nn.append(d / np.linalg.norm(d)); uu.append(w[k])
    A.add("near", m, np.array(pp, np.float32), np.array(nn, np.float32), np.array(uu, np.float32))
    # Far away: three crossed pictures of this very tree, so that nothing changes when one comes closer.
    RX, Z0, Z1 = far_pictures(A, f, m, wood_); pp, nn, uu = [], [], []
    for k in range(3):
        a = k * math.pi / 3; q = [(-RX, Z0), (RX, Z0), (RX, Z1), (-RX, Z1)]; u0, v0 = .5 * (k % 2), .5 * (k // 2); w = [(u0, v0), (u0 + .5, v0), (u0 + .5, v0 + .5), (u0, v0 + .5)]
        for i in (0, 1, 2, 0, 2, 3): p = np.array([math.cos(a) * q[i][0], math.sin(a) * q[i][0], q[i][1]]); d = p - C + np.array([0, 0, 2.]); pp.append(p); nn.append(d / np.linalg.norm(d)); uu.append(w[i])
    A.add("far", far, np.array(pp, np.float32), np.array(nn, np.float32), np.array(uu, np.float32))
    # The trunk goes on under the ground, and what stops the bullets follows the drawn trunk.
    W_ = np.concatenate([x[0] for (l, w_), v in A.g.items() if l == "near" and w_.name.startswith("Bois") for x in v]); c_ = np.zeros(2); line = []
    for z in np.arange(.9 if name == "sapin" else .5, 4.1, .5):
        q = W_[(abs(W_[:, 2] - z) < .3) & (np.hypot(*(W_[:, :2] - c_).T) < .42)]
        if len(q) < 8: line.append((z, *c_, line[-1][3] if line else .2)); continue
        c_ = np.median(q[:, :2], 0) * .5 + (q[:, :2].min(0) + q[:, :2].max(0)) * .25; line.append((z, *c_, float(np.clip(np.percentile(np.hypot(*(q[:, :2] - c_).T), 70), .1, .3))))
    line.insert(0, (-1.2, *line[0][1:])); print("TRONC", name, [tuple(round(float(v), 2) for v in l) for l in line])
    for (z0, x0, y0, r0), (z1, x1, y1, r1) in zip(line, line[1:]):
        for k in range(6):
            a0, a1 = k * math.pi / 3, (k + 1) * math.pi / 3; p = [Vector((x + r * math.cos(a), y + r * math.sin(a), z)) for x, y, r, z, a in ((x0, y0, r0, z0, a0), (x0, y0, r0, z0, a1), (x1, y1, r1, z1, a1), (x1, y1, r1, z1, a0))]; A.col += [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]
    if name != "arbre_b":
        q = W_[abs(W_[:, 2] - .25) < .12]; q = q[np.hypot(*q[:, :2].T) < (.3 if name == "sapin" else .5)]; c0 = (q[:, :2].min(0) + q[:, :2].max(0)) / 2; r0 = float(np.percentile(np.hypot(*(q[:, :2] - c0).T), 60)); tube(A, [(*c0, -1.5), (*c0, -.3), (*c0, .05), (*c0, .3)], [r0 * 1.7, r0 * 1.45, r0 * 1.18, r0 * .97], wood_, 12, "near", 1.2)
write("objets")
