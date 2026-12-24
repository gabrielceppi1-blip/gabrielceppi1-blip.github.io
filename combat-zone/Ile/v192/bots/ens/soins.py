"""What the hands take out of the bag: first aid pouch that opens, roll of bandage, bandage around the arm, armour plate.
python soins.py <models> <textures> <out> <sketchfab folder>    Every asset in metres."""
import os, sys
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
exec(compile(open(HERE_ + "/armes2.py").read().split("\n# --- ")[0], "armes2", "exec"))
def middle(L):
    P = [o.matrix_world @ v.co for o in L for v in o.data.vertices]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; return (lo + hi) / 2, hi - lo
def half(o, y, s):
    """One side of a closed object cut across y, and the face of the cut."""
    b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=1e-4)
    g = b.verts[:] + b.edges[:] + b.faces[:]; r = bmesh.ops.bisect_plane(b, geom=g, plane_co=(0, y, 0), plane_no=(0, s, 0), clear_inner=True); out = []
    n0 = len(b.faces); f = bmesh.ops.holes_fill(b, edges=[e for e in r["geom_cut"] if isinstance(e, bmesh.types.BMEdge)], sides=0)["faces"]; ids = {x for x in f}
    for want in (False, True):
        c = b.copy(); c.faces.ensure_lookup_table(); b.faces.index_update(); k = {x.index for x in ids}; bmesh.ops.delete(c, geom=[x for i, x in enumerate(c.faces) if (i in k) != want], context="FACES")
        me = bpy.data.meshes.new("h"); c.to_mesh(me); c.free(); [me.materials.append(m) for m in o.data.materials]; q = bpy.data.objects.new("h", me); scene.collection.objects.link(q); out.append(q)
    return out
O = ready("011c33c1"); c, d = middle(O); k = .165 / d.z; mt = look(O[0].data.materials[0], "Soin Pochette", gain=1.1); fond = pbr("Soin Doublure", (.05, .055, .035), rough=.95)
for s, n in ((1, "pochette"), (-1, "pochette_rabat")):
    a, f = half(O[0], c.y, s); M = S(k) @ T((-c.x, -c.y, -(c.z - d.z / 2))); A = put(n, [a], M, mt, 2600, 0)
    A.mesh(f.data, M @ f.matrix_world, "near", fond)
O = ready("dd33fad8"); c, d = middle(O); put("bandage_rouleau", O, S(.036) @ T(-c), look(O[0].data.materials[0], "Soin Rouleau"), 752, 0)
O = ready("c25d4f2c"); c, d = middle(O); put("bandage_bras", O, turn(90) @ Matrix.Diagonal((.00092, .00152, .00176, 1)) @ T(-c), pbr("Soin Bande", (.62, .59, .52), rough=.95), 7458, 0)
O = ready("5205f54a"); c, d = middle(O); mt = O[0].data.materials[0]; look(mt, "Soin Plaque"); nor = f"{GEN}/SoinPlaque_nor.png"
put("plaque_balle", O, turn(90) @ S(.00078) @ T(-c), pbr("Soin Plaque", (.045, .05, .036), rough=.62), 884, 0)
write("soins")
