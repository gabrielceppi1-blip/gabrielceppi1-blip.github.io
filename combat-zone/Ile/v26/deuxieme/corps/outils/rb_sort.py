import bpy,sys,pickle,numpy as np
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'
for s,n in(('h','Male_Adult_16'),('f','Female_Adult_08')):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=C+f'dl/rb/{n}/{n}.fbx')
    o=[x for x in bpy.data.objects if x.type=='MESH' and 'hipoly' in x.name][0];a=[x for x in bpy.data.objects if x.type=='ARMATURE'][0];m=o.data;M=np.array(o.matrix_world)
    P=np.zeros(len(m.vertices)*3);m.vertices.foreach_get('co',P);P=P.reshape(-1,3)@M[:3,:3].T+M[:3,3];F=[list(p.vertices) for p in m.polygons];uv=np.zeros(len(m.loops)*2);m.uv_layers.active.data.foreach_get('uv',uv);mi=[p.material_index for p in m.polygons]
    G=[g.name for g in o.vertex_groups];W=np.zeros((len(P),len(G)))
    for v in m.vertices:
        for g in v.groups: W[v.index,g.group]=g.weight
    A=a.matrix_world;J={b.name:(list(A@b.head_local),list(A@b.tail_local),b.parent.name if b.parent else None) for b in a.data.bones}
    pickle.dump(dict(P=P,F=F,UV=uv.reshape(-1,2),mi=mi,G=G,W=W,J=J,mats=[x.name for x in m.materials]),open(C+f'sortie/rb_{s}.pkl','wb'));print(s,P.min(0),P.max(0),G[:5],J['Bip01 L Hand'][0],J['Bip01 L Toe0'])
