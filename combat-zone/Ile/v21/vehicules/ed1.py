import re
p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b)
r('def partage(','''def fin(me, want):
    """Fewer triangles without tearing: the pieces are sewn first, the flat parts melted, then the edges collapse."""
    for a in ("custom_normal", "sharp_edge"):
        if a in me.attributes: me.attributes.remove(me.attributes[a])
    b = bmesh.new(); b.from_mesh(me); z = max(np.ptp(np.array([v.co[:] for v in b.verts]), 0)) if len(b.verts) else 1
    bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=z * 2e-5); bmesh.ops.dissolve_limit(b, angle_limit=.045, verts=b.verts[:], edges=b.edges[:], delimit={"MATERIAL", "UV"}); bmesh.ops.triangulate(b, faces=b.faces[:]); b.to_mesh(me); b.free()
    for _ in range(3):
        n = tri_(me)
        if n <= want * 1.08 + 4: break
        o = bpy.data.objects.new("t", me); scene.collection.objects.link(o); m = o.modifiers.new("d", "DECIMATE"); m.ratio = want / n; q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); b = bmesh.new(); b.from_mesh(q); bpy.data.meshes.remove(q); b.to_mesh(me); b.free()
def partage(''')
s=re.sub(r'        if tri_\(q\) > want: \(light.*?\n        if tri_\(q\) > want \* 1\.5.*?\n','        fin(q, max(8, int(want))) if tri_(q) > want else None\n',s,flags=re.S)
r('gris = l * np.array([1.02, 1.0, .92])','gris = np.minimum(l, 118 + (l - 118) * .3) * np.array([1.0, 1.02, .90])')
r('(.030, .029, .026), rough=.92','(.075, .072, .064), rough=.92')
r('peinture(a, clair=1.25, sale=.75), metal=.4)','np.clip(peinture(a, sale=.85) * 1.30 + np.array([16, 18, 11]), 0, 255), metal=.3)')
r('partage(W_, r, T(-c) @ M, m_, 2000)','partage(W_, r, T(-c) @ M, m_, 1750)')
r('m_, 6200)','m_, 5200)');r('m_, 2600)','m_, 2000)');r('m_, 1100)','m_, 700)');r('m_, 1500); partage(B, sup, T(-piv) @ M, m_, 900)','m_, 1100); partage(B, sup, T(-piv) @ M, m_, 600)');r('m_, 1500); into(C','m_, 1000); into(C')
r('m_, 0, 470, .3, True)','m_, 0, 430, .3, True)')
s=s.replace('grille','tole3')
r('gomme = pbr(','tole3 = pbr("Finale3 tole", grey("metal_plate", 0, 175) if "metal_plate" in GREY else tex("metal_plate"), tex("metal_plate", "n"), .7, (.34, .36, .30), .2); gomme = pbr(')
r('rng3 = np','GREY["metal_plate"] = (0, 170)\nrng3 = np')
r('BZ - .10)], .021, noir_, 7); ','BZ - .10)], .021, noir_, 7, "near"); ')
r('(0, -1.16, 2.46)], .027, noir_, 8)','(0, -1.16, 2.46)], .027, noir_, 8, "near")')
r('    for s in (-1, 1): signe(A, bv, (s * 3, -.15, 1.62), (-s, 0, 0), (0, 0, 1), .20)\n    signe(A, bv, (0, 1.75, 4), (0, 0, -1), (0, 1, 0), .27)','''    pl = BVHTree.FromPolygons([(s * .985, y, z) for s in (-1, 1) for y in (-3, 3) for z in (0, 3)], [(0, 1, 3, 2), (4, 5, 7, 6)])
    for s in (-1, 1): signe(A, pl, (s * 3, -1.65, 1.60), (-s, 0, 0), (0, 0, 1), .15, n=1, eps=.004)
    signe(A, BVHTree.FromPolygons([(-1, -2.244, 0), (1, -2.244, 0), (1, -2.244, 3), (-1, -2.244, 3)], [(0, 1, 2, 3)]), (0, -4, 1.53), (0, 1, 0), (0, 0, 1), .15, n=1, eps=.004); signe(A, bv, (0, 1.62, 4), (0, 0, -1), (0, 1, 0), .20, n=9)''')
r('A.box((s * .955, y - .035, 1.32), (s * .985, y + .035, 1.80), olive, 1.4, layers="near", col=False)','A.box((s * .955, y - .035, 1.32), (s * .98, y + .035, 1.80), olive, 1.4, layers="near", col=False)')
r('for y in (-1.40, -1.90): A.box','for y in (-1.16, -2.14): A.box')
open(p,'w').write(s)
