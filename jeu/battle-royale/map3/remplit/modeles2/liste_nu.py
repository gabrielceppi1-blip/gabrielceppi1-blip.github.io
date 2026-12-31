"""liste_nu.py [-o N] noms : taille totale, faces, matieres et objets (centre, taille) d'un telechargement brut, pour choisir les morceaux d'un paquet"""
import bpy,sys,os,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/sk/';a=sys.argv[1:];N=8
if a[0]=='-o': N=int(a[1]);a=a[2:]
for n in a:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.import_scene.gltf(filepath=D+n+'/scene.gltf',import_shading='FLAT')
    except Exception as e: print('RATE',n,e);continue
    bpy.context.view_layer.update();L=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not len(o.data.vertices): continue
        W=np.array(o.matrix_world);V=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3];L.append((o.name,V.min(0),V.max(0),len(o.data.polygons),[s.material.name[:14] if s.material else '-' for s in o.material_slots]))
    lo=np.min([l[1] for l in L],0);hi=np.max([l[2] for l in L],0);print('##',n,'taille',(hi-lo).round(2).tolist(),'faces',sum(l[3] for l in L),'objets',len(L),'mat',sorted({m for l in L for m in l[4]})[:9],flush=True)
    if len(L)>1:
        for l in sorted(L,key=lambda l:-np.prod(l[2]-l[1]+.01))[:N]: print('  ',l[0][:26],l[3],((l[1]+l[2])/2).round(1).tolist(),(l[2]-l[1]).round(1).tolist(),l[4][:2])
