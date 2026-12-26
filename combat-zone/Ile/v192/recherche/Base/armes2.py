"""Six more first-person weapons. python armes2.py <models> <textures> <out> <sketchfab folder>
Every asset in metres: the barrel goes to +y, up is +z, the origin is above the trigger, on the line of the barrel."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outils import *
from PIL import ImageFilter
SK, GEN = os.path.abspath(sys.argv[4]), OUT + "/Textures"
def ready(f):
    s = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{SK}/{f}.glb"); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in s and o.type == "MESH" and not o.name.startswith("Icosphere")]
def plain(a, k):
    """White words and logos go: a light spot on a dark part takes the colour around it."""
    im = Image.fromarray(a); soft = np.asarray(im.filter(ImageFilter.MedianFilter(k))).astype(np.float32); f = a.astype(np.float32); l, s = f.max(2), soft.max(2)
    m = Image.fromarray((((l - s > 26) & (s < 120)) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1)); m = np.asarray(m).astype(np.float32)[..., None] / 255
    return (f * (1 - m) + soft * m).astype(np.uint8)
def look(m, name, words=0, gain=1., tint=None, matte=0):
    """The material of the file, kept as it is: colour, relief, and one picture for shade, roughness and metal."""
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); out = {}
    for k in ("Base Color", "Normal", "Roughness"):
        todo = [l.from_node for l in b.inputs[k].links]
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); out[k] = (np.clip(a.reshape(h, w, 4)[::-1, :, :3], 0, 1) * 255).round().astype(np.uint8); break
            todo += [l.from_node for i in n.inputs for l in i.links]
    if "Base Color" not in out: return pbr(name, tuple(b.inputs["Base Color"].default_value[:3]), rough=b.inputs["Roughness"].default_value, metal=b.inputs["Metallic"].default_value)
    a = out["Base Color"]
    if words: a = plain(a, words)
    if gain != 1 or tint: a = np.clip(a.astype(np.float32) * gain * np.array(tint or (1, 1, 1)), 0, 255).astype(np.uint8)
    p = f"{GEN}/{name.replace(' ', '')}"; Image.fromarray(a).save(p + "_col.png"); n = r = None
    if "Normal" in out: n = p + "_nor.png"; Image.fromarray(out["Normal"]).save(n)
    if matte and "Roughness" in out: q = out["Roughness"].astype(np.float32); q[..., 1] = matte + q[..., 1] * (255 - matte) / 255; q[..., 2] *= .55; out["Roughness"] = q.astype(np.uint8)
    if "Roughness" in out: r = p + "_arm_.png"; Image.fromarray(out["Roughness"]).save(r)
    return pbr(name, p + "_col.png", n, .5, None, 1, r)
def islands(o):
    """Separate pieces of a mesh: (faces, low, high) in the file's world."""
    b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=max(o.dimensions) * 1e-5); b.faces.ensure_lookup_table(); seen, out = set(), []
    for f in b.faces:
        if f.index in seen: continue
        st, g = [f], []; seen.add(f.index)
        while st:
            x = st.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_faces:
                    if y.index not in seen: seen.add(y.index); st.append(y)
        v = [q.co for x in g for q in x.verts]; out.append(([x.index for x in g], [min(q[i] for q in v) for i in range(3)], [max(q[i] for q in v) for i in range(3)]))
    return b, out
def part(o, keep):
    """The pieces of o that keep(low, high) accepts, as a new object in place."""
    b, L = islands(o); no = {i for f, lo, hi in L if not keep(lo, hi) for i in f}; bmesh.ops.delete(b, geom=[f for f in b.faces if f.index in no], context="FACES")
    me = bpy.data.meshes.new(o.name + "_"); b.to_mesh(me); b.free(); [me.materials.append(m) for m in o.data.materials]; me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.8); q = bpy.data.objects.new(o.name + "_", me); scene.collection.objects.link(q); return q
def put(name, L, M, mats, near, far=0):
    """Pieces L in one asset: near as good as wanted, far for the people who carry it."""
    A = Asset(name); n = sum(len(o.data.polygons) for o in L)
    for layer, want in (("near", near), ("far", far)):
        if not want: continue
        for o in L:
            q = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = bpy.data.meshes.new_from_object(q); light(q, max(12, int(want * len(q.polygons) / n))); A.mesh(q, M @ o.matrix_world, layer, mats(o) if callable(mats) else mats)
    P = np.concatenate([x[0] for (l, _), v in A.g.items() if l == "near" for x in v]); print("PIECE", name, P.min(0).round(4).tolist(), P.max(0).round(4).tolist()); return A
S = lambda k: Matrix.Scale(k, 4)
_m = {}
def memo(names, **kw):
    def f(o):
        k = o.data.materials[0].name
        if k not in _m: _m[k] = look(o.data.materials[0], names[k] if k in names else "Arme " + k, **kw)
        return _m[k]
    return f
def has(*k): return lambda lo, hi: all(f(lo, hi) for f in k)
# --- KP-9: compact sub-machine gun, folding stock ---
O = ready("c503d961"); mt = memo({"Scene_-_Root": "Arme KP9"}, gain=1.2); M = S(.0061) @ turn(-90) @ T((6, 0, -14.8))
seen = lambda lo, hi: lo[2] > 22.3 and lo[0] > -16 or lo[2] > 19.2 and hi[0] < -40; mag = lambda lo, hi: lo[0] > -34 and hi[0] < -16.5 and hi[2] < 14.5 and lo[2] < 6 and not (lo[2] > 5 and hi[0] - lo[0] < 2); butt = lambda lo, hi: lo[0] > 14.5
put("kp", [part(o, lambda lo, hi: not (seen(lo, hi) or mag(lo, hi) or butt(lo, hi))) for o in O], M, mt, 12000, 1300); put("kp_chargeur", [part(o, mag) for o in O], M, mt, 1500, 120); put("kp_crosse", [part(o, butt) for o in O], M, mt, 2000, 200); _m.clear()
# --- UR-45: heavy sub-machine gun ---
O = [o for o in ready("3a23df83") if "UMP_1" in o.name]; mt = memo({"UMP_1": "Arme UR45"}, gain=1.25); M = S(.00053) @ T((439, 126, -754)); w = lambda *k: [o for o in O if o.name.startswith(k)]
mag, butt, no = w("MAG__032", "MAG__036", "MAG__037", "MAG__038"), w("ARM"), w("OPT", "SILEN", "HANDLE", "MAG__039")
put("ur", [o for o in O if o not in mag + butt + no], M, mt, 9000, 1300); put("ur_chargeur", mag, M, mt, 2400, 120); put("ur_crosse", butt, M, mt, 856, 160); _m.clear()
# --- BL-30: bolt rifle, its bolt, magazine and long scope ---
O = ready("cdefd833"); mt = memo({"sniper": "Arme BL30"}, gain=1.3); M = S(.00715) @ turn(180) @ T((0, 7, -11.3)); w = lambda *k: [o for o in O if o.name.startswith(k)]
put("bl", w("base", "release", "trigger", "boltback"), M, mt, 9000, 1500); put("bl_culasse", w("bolt_"), M, mt, 874, 100); put("bl_chargeur", w("mag", "bullet"), M, mt, 584, 60); put("bl_lunette", w("scope"), M, mt, 3820, 240); _m.clear()
# --- SL-7: assault rifle ---
O = ready("48141819"); mt = memo({"Material": "Arme SL7"}, words=9, gain=1.2); M = S(.00062) @ turn(-90) @ T((-228, 0, -86)); num = lambda o: o.name.split("_low")[0]
seen = {"Circle.001", "Cube.019", "Cube.021", "Cube.022", "Cylinder.012", "Cylinder.013", "Cylinder.014", "Cylinder.015", "Cylinder.016", "Cylinder.017", "Cylinder.018", "Cube.020"}; butt = {"Cube.012", "Cube.013", "Cube.014", "Cylinder.005", "Cylinder.006", "Plane", "Plane.001", "Plane.002", "Plane.003", "Plane.004", "Plane.005"}
put("sl", [o for o in O if num(o) not in seen | butt | {"Cube.009"}], M, mt, 15000, 1500); put("sl_chargeur", [o for o in O if num(o) == "Cube.009"], M, mt, 1008, 120); put("sl_crosse", [o for o in O if num(o) in butt], M, mt, 4200, 260); _m.clear()
# --- AX-3: the magazine behind the hand ---
O = ready("73e9323b"); mt = memo({"plastic": "Arme AX3"}, gain=1.25); M = S(.0021) @ T((1.2, -20, -23.5)); O = [o for o in O if o.name.startswith("P")]; mag = lambda lo, hi: hi[1] < -40 and lo[1] > -103 and lo[2] < -30
put("ax", [part(o, lambda lo, hi: not mag(lo, hi)) for o in O], M, mt, 17000, 1500); put("ax_chargeur", [part(o, mag) for o in O], M, mt, 2400, 120); _m.clear()
# --- SA-12: shotgun that loads itself ---
O = ready("f4dcc609"); mt = memo({"XM1014_FINAL_Mater": "Arme SA12", "XM1014_FINAL_Material": "Arme SA12"}, gain=1.2); M = S(.5) @ turn(-90) @ T((-.25, 0, -.128)); put("sa", O, M, mt, 11476, 1400)
# --- Under the barrel: a slanted grip, a bipod ---
noir, gris = pbr("Accessoire noir", (.007, .0072, .008), rough=.7), pbr("Accessoire acier", (.03, .031, .033), rough=.42, metal=.7)
A = Asset("poignee_angle"); A.box((-.013, -.05, -.006), (.013, .05, 0), gris, .1)
P = [(-.050, -.006), (.046, -.006), (.050, -.012), (-.004, -.043), (-.026, -.045), (-.050, -.018)]
for s in (-1, 1): Q = [(s * .0115, y, z) for y, z in P]; A.poly(Q if s < 0 else Q[::-1], noir, .1)
for (y0, z0), (y1, z1) in zip(P, P[1:] + P[:1]): A.poly([(-.0115, y0, z0), (-.0115, y1, z1), (.0115, y1, z1), (.0115, y0, z0)], noir, .1, two=True)
for i in range(5): A.box((-.0125, .014 - i * .011, -.038 - .001 * i), (.0125, .018 - i * .011, -.028 - .002 * i), gris, .1)
A = Asset("bipied"); A.box((-.014, -.022, -.018), (.014, .022, 0), gris, .1); A.bar((-.03, 0, -.014), (.03, 0, -.014), .006, gris)
for s in (-1, 1): A.bar((s * .024, 0, -.014), (s * .062, .012, -.115), .0062, noir); A.bar((s * .062, .012, -.115), (s * .080, .017, -.165), .0042, gris); A.box((s * .080 - .010, .008, -.172), (s * .080 + .010, .028, -.162), noir, .1); A.bar((s * .050, .008, -.082), (s * .053, .009, -.090), .0085, gris)
# --- GT-7: rotary machine gun carried by hand, its turning barrels ---
O = ready("8f008c3e"); mt = memo({o.data.materials[0].name: "Arme GT7" for o in O}, gain=1.15); M = S(.00095) @ turn(180) @ T((2.9, -150, -76.3)); rot = [o for o in O if o.name.startswith(("stvol_low", "kozhuh_low"))]
put("mini", [o for o in O if o not in rot], M, mt, 15000, 1500); put("mini_canons", rot, M, mt, 7000, 500); _m.clear()
write("armes2")
