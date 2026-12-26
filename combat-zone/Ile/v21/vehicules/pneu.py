import bpy,sys,numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[sys.argv.index('--')+1]); bpy.context.view_layer.update()
for o in bpy.data.objects:
    if not o.name.startswith('Tire_high') or o.type!='MESH': continue
    me=o.data; c=np.array([o.matrix_world@p.center for p in me.polygons]); n=np.array([p.normal[:] for p in me.polygons]); k=(c[:,0]>0)&(c[:,1]>0); c=c[k]; mid=np.array([1.315,.326]); r=np.hypot(c[:,1]-mid[0],c[:,2]-mid[1]); u=np.array([me.uv_layers[0].data[p.loop_start].uv[:] for p in me.polygons])[k]
    print('PNEU',o.name,k.sum(),'x',c[:,0].min(),c[:,0].max(),'r',r.min(),r.max(),np.histogram(r,10,(0,.5))[0],'u',u.min(0),u.max(0),np.histogram(c[:,0],6)[0])
