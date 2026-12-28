"""inspecte.py nom… : pieces d'un modele : boite (m, apres mise a plat), triangles, matieres, images"""
import bpy,sys,numpy as np
SK='/tmp/claude-0/s/676820219990/scratchpad/equipes/libres/sk/'
for n in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.import_scene.gltf(filepath=SK+n+'/scene.gltf')
    except Exception as e: print('==',n,'RATE',str(e)[:100]);continue
    bpy.context.view_layer.update();O=[o for o in bpy.context.scene.objects if o.type=='MESH'];L=[];A=[]
    for o in O:
        W=np.array(o.matrix_world);V=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
        if not len(V): continue
        a,b=V.min(0),V.max(0);A+=[a,b];L.append((sum(len(p.vertices)-2 for p in o.data.polygons),o.name[:26],a.round(1).tolist(),(b-a).round(1).tolist(),[s.material.name[:18] for s in o.material_slots if s.material][:4]))
    A=np.array(A);L.sort(key=lambda t:-t[0]);im=[(i.name[:22],i.size[0]) for i in bpy.data.images if i.size[0]]
    print('==',n,len(O),'pieces',sum(l[0] for l in L),'tri; boite',A.min(0).round(1).tolist(),np.ptp(A,axis=0).round(1).tolist(),'| images',len(im),im[:8])
    for l in L[:14]: print('   ',*l)
