"""Brings ready-made models in: their pieces, their pictures, their size in metres, and what stops a man or a bullet."""
import re
from facades import *
SK, GEN = os.path.abspath(sys.argv[4]), OUT + "/Textures"
def ready(f):
    s = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{SK}/{f}.glb"); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in s and o.type == "MESH" and not o.name.startswith("Icosphere")]
SEEN, ALPHA, EFFACE = {}, {}, {}
def look(m, name, tint=None, size=1024, rough=None):
    """The material of a file as it is: colour, relief, and one picture for shade, roughness and metal."""
    if name in SEEN: return SEEN[name]
    b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None); out = {}
    nude = b is None                                       # colour without light: read it straight from the picture
    if nude and not any(n.type == "TEX_IMAGE" for n in m.node_tree.nodes): SEEN[name] = carreau; return carreau
    clear = not nude and bool(b.inputs["Alpha"].links) and not name.startswith("Ajour")
    if not nude and not b.inputs["Base Color"].links and not b.inputs["Alpha"].links and b.inputs["Alpha"].default_value < .6: SEEN[name] = carreau; return carreau
    for k in ("Base Color", "Normal", "Roughness"):
        todo = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"][:1] if nude else [l.from_node for l in b.inputs[k].links]
        if nude and k != "Base Color": continue
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); out[k] = (np.clip(a.reshape(h, w, 4)[::-1, :, :3], 0, 1) * 255).round().astype(np.uint8); full = a.reshape(h, w, 4)[::-1, :, 3]; k == "Base Color" and name.startswith("Ajour") and ALPHA.update({name: (np.clip(full, 0, 1) * 255).astype(np.uint8)}); vit = np.clip(full, 0, 1)[..., None]; out.update({k: (out[k] * vit + np.array([18, 24, 28]) * (1 - vit)).astype(np.uint8)}) if clear and k == "Base Color" else None; break
            todo += [l.from_node for i in n.inputs for l in i.links]
    if "Base Color" not in out: SEEN[name] = pbr(name, tuple(b.inputs["Base Color"].default_value[:3]), rough=b.inputs["Roughness"].default_value, metal=b.inputs["Metallic"].default_value); return SEEN[name]
    p = f"{GEN}/{name.replace(' ', '')}"; n = r = None
    for w, x0, y0, x1, y1, dx, dy in EFFACE.get(re.sub(r"_\d{3}$", "", name), []):  # real brands and tags are painted out
        o = out["Base Color"]; H_, W_ = o.shape[:2]; a, b_, c, d = int(y0 * H_), int(y1 * H_), int(x0 * W_), int(x1 * W_)
        if w == "copie": e, f_ = int(dy * H_), int(dx * W_); o[a:b_, c:d] = o[a + e:b_ + e, c + f_:d + f_].copy()
        if w == "encre":                                    # the letters only, filled with what is around them
            z = o[a:b_, c:d].astype(np.float32); l_ = z.mean(2); med = np.median(l_); k_ = l_ > med + 22
            for _ in range(5): k_ = k_ | np.roll(k_, 1, 0) | np.roll(k_, -1, 0) | np.roll(k_, 1, 1) | np.roll(k_, -1, 1)
            y_, x_ = np.nonzero(~k_); g = np.random.default_rng(1).integers(0, len(y_), k_.sum()); base = np.median(z[~k_], 0); z[k_] = base + (z[y_[g], x_[g]] - base) * .35; o[a:b_, c:d] = z.astype(np.uint8)
        if w == "sombre": o[a:b_, c:d] = np.minimum(o[a:b_, c:d], 38)
        if w == "uni": g = np.random.default_rng(3).normal(0, 7, (b_ - a, d - c, 1)); o[a:b_, c:d] = np.clip(np.array([112, 30, 24]) + g, 0, 255).astype(np.uint8)
    al = ALPHA.get(name)
    if name.startswith("Ajour serre"): al = np.where(out["Base Color"].max(2) > 46, 255, 0).astype(np.uint8)
    if name.startswith("Ajour serre"):                     # old dark green paint, not plastic green
        l_ = out["Base Color"].astype(np.float32).max(2, keepdims=True); out["Base Color"] = np.clip(l_ * np.array([.30, .40, .33]) + 6, 0, 255).astype(np.uint8)
    def save(k, q): i = Image.fromarray(np.dstack([out[k], al]) if k == "Base Color" and al is not None else out[k]); s = min(1, size / max(i.size)); i.resize((max(1, round(i.width * s)), max(1, round(i.height * s))), Image.LANCZOS).save(q); return q
    save("Base Color", p + "_col.png")
    if "Normal" in out: n = save("Normal", p + "_nor.png")
    if "Roughness" in out: r = save("Roughness", p + "_arm_.png")
    SEEN[name] = pbr(name, p + "_col.png", n, rough or .8, tint, 1 if r else 0, r); return SEEN[name]
def box_of(L):
    c = np.array([(o.matrix_world @ Vector(q))[:] for o in L for q in o.bound_box]); lo, hi = c.min(0), c.max(0)
    z = np.concatenate([bottom(o) for o in L]); lo[2], hi[2] = z.min(), z.max(); return lo, hi      # a turned box is taller than what it holds
def bottom(o):
    """Heights of the real points of a piece."""
    v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); m = np.array(o.matrix_world); h = v.reshape(-1, 3) @ m[2, :3] + m[2, 3]; return np.array([h.min(), h.max()]) if len(h) else np.array([(o.matrix_world @ Vector(q))[2] for q in o.bound_box])
def modele(name, f, scale, rot=0, near=6000, far=700, keep=None, size=1024, col="box", at_=None, A=None, layer="near", ground=None, mats=None, ajour=None, simple=2600, tourne=False):
    """A ready-made model, turned, on the ground, its middle at the origin. col: box, mesh or nothing."""
    L = [o for o in (ready(f) if isinstance(f, str) else f) if not keep or keep(o)]; lo, hi = box_of(L); c = (lo + hi) / 2; new = A is None; A = A or Asset(name); k = A.M
    M = (at_ or Matrix()) @ turn(rot) @ Matrix.Scale(scale, 4) @ T((-c[0], -c[1], -(lo[2] if ground is None else ground))); tot = sum(len(o.data.polygons) for o in L)
    def mt(o, i): m = o.data.materials[i]; return (mats and mats(m)) or (carreau if "glass" in m.name.lower() and "tiles" not in m.name.lower() else look(m, ("Ajour " if ajour and ajour(m) else "") + f"{name} {m.name[:18]}".replace(".", "_").replace("/", "").replace("#", "").replace("\\", ""), None, size))
    if far and (hi - lo)[2] * scale > 3.2 and far < 5000: far = int(far * 2.2)
    for l, want in ((layer, near), ("far", far)):
        if not want: continue
        for o in L:
            q = o.data.copy(); n = len(q.polygons)
            if tourne: b_ = bmesh.new(); b_.from_mesh(q); bmesh.ops.remove_doubles(b_, verts=b_.verts[:], dist=1e-4); bmesh.ops.recalc_face_normals(b_, faces=b_.faces[:]); q.attributes.remove(q.attributes['custom_normal']) if q.attributes.get('custom_normal') else None; b_.to_mesh(q); b_.free()
            if l == "far" and max(o.dimensions) * scale < .5: continue
            if want < tot: light(q, max(12, int(n * want / tot)), (hi - lo)[2] * scale > 3.2 and col in ("mesh", "simple", "box"))
            W = A.M @ M @ o.matrix_world
            for m, P, N, U in triangles(q):
                i = next((j for j, x in enumerate(q.materials) if x == m), 0); m3 = np.array(W.to_3x3()); n3 = N @ np.linalg.inv(m3); n3 /= np.maximum(np.linalg.norm(n3, axis=1, keepdims=True), 1e-9); P = P @ m3.T + np.array(W.translation); A.add(l, mt(o, i) if q.materials else noir, P, n3, U)
                if col == "mesh" and l == layer: A.col += [[Vector(v) for v in t] for t in P.reshape(-1, 3, 3)]
    if new:
        h = (hi - lo) * scale; r = abs(math.sin(math.radians(rot))) > .7; w, d = (h[1], h[0]) if r else (h[0], h[1]); A.size = (w, d, h[2]); print("MODELE", name, [round(float(v), 2) for v in A.size])
        if col == "coque":                                  # the shape without its hollows, light to test
            b = bmesh.new(); [b.verts.new(v) for o in L for v in [M @ o.matrix_world @ x.co for x in o.data.vertices][::max(1, len(o.data.vertices) // 900)]]; h_ = bmesh.ops.convex_hull(b, input=b.verts[:]); fs = [f for f in b.faces]; me = bpy.data.meshes.new("c"); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context="VERTS"); b.to_mesh(me); light(me, 90); me.calc_loop_triangles(); A.col += [[me.vertices[i].co.copy() for i in t.vertices] for t in me.loop_triangles]
        if col == "simple":                                 # a closed building: its own shape, lighter
            for o in L:
                q = o.data.copy(); W = M @ o.matrix_world
                light(q, max(12, int(simple * len(o.data.polygons) / tot))) if tot > simple else None; q.calc_loop_triangles(); A.col += [[W @ q.vertices[i].co for i in t.vertices] for t in q.loop_triangles]
        if col == "box": A.hull((-w / 2, -d / 2, -.3), (w / 2, d / 2, h[2]))
    return A
