import bpy,sys,bmesh,numpy as np
A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=A[0]); bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type!='MESH' or o.name.startswith('Ico'): continue
    b=bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-4); u=b.loops.layers.uv.active; b.faces.ensure_lookup_table(); seen=set(); R=[]
    for f in b.faces:
        if f.index in seen: continue
        st=[f]; g=[]; seen.add(f.index)
        while st:
            x=st.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_faces:
                    if y.index not in seen: seen.add(y.index); st.append(y)
        P=np.array([v.co[:] for x in g for v in x.verts]); U=np.array([l[u].uv[:] for x in g for l in x.loops]); R.append((len(g),P.min(0).round(2).tolist(),P.max(0).round(2).tolist(),U.min(0).round(2).tolist(),U.max(0).round(2).tolist()))
    for r in sorted(R,key=lambda r:-r[0])[:int(A[1])]: print('ILOT',*r)
    print(len(R),'ilots')
