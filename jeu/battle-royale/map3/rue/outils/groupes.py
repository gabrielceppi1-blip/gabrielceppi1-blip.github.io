import bpy,sys,re,numpy as np
SK='/tmp/claude-0/s/676820219990/scratchpad/equipes/libres/sk/'
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=SK+'facade2/scene.gltf');bpy.context.view_layer.update();G={}
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    W=np.array(o.matrix_world);V=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    k=re.sub(r'_(Brown|Mat|Fire|Metal|Glass|Side|Str|Asph).*','',o.name);g=G.setdefault(k,[[],0,{}]);g[0]+=[V.min(0),V.max(0)];n=sum(len(p.vertices)-2 for p in o.data.polygons);g[1]+=n;m=o.material_slots[0].material.name if o.material_slots else '-';g[2][m]=g[2].get(m,0)+n
for k,g in G.items(): A=np.array(g[0]);print('G',k,A.min(0).round(1).tolist(),np.ptp(A,axis=0).round(1).tolist(),g[1],g[2])
