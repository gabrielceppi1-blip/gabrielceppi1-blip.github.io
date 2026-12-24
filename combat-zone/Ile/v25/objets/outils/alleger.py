"""blender-python alleger.py <src dir> <out dir> <photo dir|-> name:triangles[:tex px] … : a free model -> npz (places, normals, picture, triangles) + its picture + a photo with a clear background"""
import bpy, sys, os, numpy as np, math, logging
from mathutils import Vector
SRC, OUT, PH, L = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
for it in L:
    q = it.split(":"); n, tri, px = q[0], int(q[1]), int(q[2]) if len(q) > 2 else 256
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    f = f"{SRC}/{n}/m.gltf"
    if not os.path.exists(f): f = next((os.path.join(d, x) for d, _, F in os.walk(f"{SRC}/{n}") for x in F if x.endswith((".gltf", ".glb"))), None)
    if not f: print("absent", n); continue
    try: bpy.ops.import_scene.gltf(filepath=f)
    except Exception as e: print("rate", n, str(e)[:200]); continue
    obs = [o for o in sc.objects if o.type == "MESH"]
    if PH != "-":
        lo = Vector((1e9,) * 3); hi = -lo
        for o in obs:
            for c in o.bound_box: w = o.matrix_world @ Vector(c); lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
        c, r = (lo + hi) / 2, (hi - lo).length / 2; cam = bpy.data.cameras.new("c"); cam.type = "ORTHO"; cam.ortho_scale = r * 1.9; co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); d = Vector((.35, -1, .55)).normalized(); co.location = c + d * r * 6; co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); sc.camera = co
        for v, e in (((-1, -1, 1.4), 3.4), ((1.4, -.6, .5), 1.3)): l = bpy.data.lights.new("s", "SUN"); l.energy = e; l.angle = .5; lo_ = bpy.data.objects.new("s", l); lo_.rotation_euler = (-Vector(v)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(lo_)
        w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[1].default_value = .7; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
        sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.render.threads_mode = "FIXED"; sc.render.threads = 2; sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 420; sc.view_settings.view_transform = "Standard"; sc.render.filepath = f"{PH}/{n}.png"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"; bpy.ops.render.render(write_still=True)
    P, N, U, X, G, k = [], [], [], [], [], 0; imgs = []
    tot = sum(len(p.vertices) - 2 for o in obs for p in o.data.polygons)
    for o in obs:
        nt = sum(len(p.vertices) - 2 for p in o.data.polygons)
        if tri < tot:
            m = o.modifiers.new("d", "DECIMATE"); m.ratio = max(tri / tot, 8 / max(nt, 1)); m.use_collapse_triangulate = True
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); me.calc_loop_triangles(); nm = me.corner_normals; W = np.array(o.matrix_world); uv = me.uv_layers.active
        lt = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("loops", lt); mi = np.empty(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get("material_index", mi)
        vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", vi); co_ = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", co_); co_ = co_.reshape(-1, 3); nn = np.empty(len(me.loops) * 3, np.float32); nm.foreach_get("vector", nn); nn = nn.reshape(-1, 3)
        uu = np.zeros((len(me.loops), 2), np.float32)
        if uv: q_ = np.empty(len(me.loops) * 2, np.float32); uv.data.foreach_get("uv", q_); uu = q_.reshape(-1, 2)
        p = co_[vi[lt]] @ W[:3, :3].T + W[:3, 3]; nv = nn[lt] @ np.linalg.inv(W[:3, :3]); nv /= np.maximum(np.linalg.norm(nv, axis=1, keepdims=True), 1e-9)
        if np.linalg.det(W[:3, :3]) < 0: p = p.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3); nv = nv.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3); uq = uu[lt].reshape(-1, 3, 2)[:, ::-1].reshape(-1, 2)
        else: uq = uu[lt]
        g = np.zeros(len(mi), np.int32)
        for s in range(max(1, len(o.material_slots))):
            mt = o.material_slots[s].material if len(o.material_slots) else None; im = None; col = (.6, .6, .6)
            if mt and mt.use_nodes:
                b = next((x for x in mt.node_tree.nodes if x.type == "BSDF_PRINCIPLED"), None)
                if b:
                    col = tuple(b.inputs["Base Color"].default_value)[:3]; todo = [l.from_node for l in b.inputs["Base Color"].links]
                    while todo and im is None:
                        x = todo.pop()
                        if x.type == "TEX_IMAGE": im = x.image
                        else: todo += [l.from_node for i_ in x.inputs for l in i_.links]
            key = im.name if im else str(col)
            if key not in [a for a, _ in imgs]: imgs.append((key, (im, col)))
            g[mi == s] = [a for a, _ in imgs].index(key)
        P.append(p); N.append(nv); U.append(uq); G.append(g)
    P, N, U, G = np.concatenate(P), np.concatenate(N), np.concatenate(U), np.concatenate(G)
    U[:, 1] = 1 - U[:, 1]; lo, hi = P.min(0), P.max(0); P -= [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]
    np.savez_compressed(f"{OUT}/{n}.npz", P=P.astype(np.float32), N=N.astype(np.float32), U=U.astype(np.float32), G=G)
    for i, (k_, (im, col)) in enumerate(imgs):
        if im: im.scale(px, px); a = np.array(im.pixels[:], np.float32).reshape(px, px, 4)[::-1]
        else: a = np.ones((px, px, 4), np.float32); a[..., :3] = np.array(col) ** (1 / 2.2)
        np.save(f"{OUT}/{n}_{i}.npy", (np.clip(a, 0, 1) * 255).astype(np.uint8))
    print(n, "tri", len(P) // 3, "of", tot, "size", np.round(hi - lo, 3).tolist(), "pictures", len(imgs), "uv", U.min(0).round(2).tolist(), U.max(0).round(2).tolist(), flush=True)
