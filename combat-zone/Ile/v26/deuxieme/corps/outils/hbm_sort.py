import bpy,sys,numpy as np
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'
bpy.ops.wm.open_mainfile(filepath=C+'dl/hbm/human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend')
print([ (o.name,len(o.data.polygons),o.parent.name if o.parent else None,[c.name for c in o.users_collection]) for o in bpy.data.objects if o.type=='MESH' and 'realistic' in o.name.lower() and 'primitive' not in o.name and 'planar' not in o.name])
for s in('male','female'):
    o=bpy.data.objects[f'GEO-body_{s}_realistic']
    for m in o.modifiers:
        if m.type=='MULTIRES': print(s,m.total_levels); m.levels=min(1,m.total_levels)
    dg=bpy.context.evaluated_depsgraph_get(); parts=[o]+[x for x in bpy.data.objects if x.type=='MESH' and x is not o and any(c in o.users_collection for c in x.users_collection)]
    for k,x in enumerate(parts):
        print(s,x.name,len(x.data.polygons),tuple(round(v,3) for v in x.matrix_world.translation))
    def me(x):
        e=x.evaluated_get(dg);m=e.to_mesh();P=np.zeros(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',P);P=P.reshape(-1,3)@np.array(o.matrix_world.inverted()@x.matrix_world)[:3,:3].T+np.array((o.matrix_world.inverted()@x.matrix_world).translation);F=[list(p.vertices) for p in m.polygons];L=[l.index for l in m.loops];uv=np.zeros(len(m.loops)*2,'f4');m.uv_layers and m.uv_layers.active.data.foreach_get('uv',uv);return P,F,uv.reshape(-1,2)
    out=[]
    for x in parts:
        if x is o or 'eye' in x.name.lower(): P,F,uv=me(x);out.append((x.name,P,F,uv));print(x.name,P.min(0),P.max(0),len(F))
    import pickle;pickle.dump(out,open(C+f'sortie/hbm_{s}.pkl','wb'))
