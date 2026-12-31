import bpy,sys,os,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/'
for n in sys.argv[1:] or sorted(os.listdir(D+'sk')):
    f=D+'sk/'+n+'/scene.gltf'
    if not os.path.exists(f): continue
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f);bpy.context.view_layer.update();O=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH': continue
        V=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',V);W=np.array(o.matrix_world);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3];O.append((o.name[:26],len(o.data.polygons),V.min(0),V.max(0),[s.material.name[:18] for s in o.material_slots if s.material]))
    a=np.min([q[2] for q in O],0);b=np.max([q[3] for q in O],0);e=b-a;print('##',n,'taille',e.round(2).tolist(),'tri',sum(q[1] for q in O),'objets',len(O))
    for q in sorted(O,key=lambda q:-q[1])[:9]: print('   ',q[0],q[1],((q[2]-a)/e).round(2).tolist(),((q[3]-a)/e).round(2).tolist(),q[4][:3])
