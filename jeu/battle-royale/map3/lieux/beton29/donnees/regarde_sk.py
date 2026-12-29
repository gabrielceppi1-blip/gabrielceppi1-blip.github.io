import bpy,sys,os,numpy as np
from mathutils import Matrix
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/sk/'
for p in sorted(os.listdir(D)):
    if not os.path.exists(D+p+'/scene.gltf'): continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.import_scene.gltf(filepath=D+p+'/scene.gltf')
    except Exception as e: print(p,'RATE',str(e)[:200]);continue
    bpy.context.view_layer.update();O=[o for o in bpy.context.scene.objects if o.type=='MESH'];mn=np.full(3,1e9);mx=-mn;n=0;inf=[]
    for o in O:
        V=np.array([o.matrix_world@v.co for v in o.data.vertices]);a,b=V.min(0),V.max(0);mn=np.minimum(mn,a);mx=np.maximum(mx,b);t=sum(len(q.vertices)-2 for q in o.data.polygons);n+=t;inf.append((o.name[:16],t,[round(float(x),2) for x in (*a,*b)]))
    M=[(m.name[:18],[ (x.image.name[:22],x.image.size[0]) for x in m.node_tree.nodes if x.type=='TEX_IMAGE' and x.outputs[0].links and x.outputs[0].links[0].to_socket.name in('Base Color','Color','A','B')] if m.node_tree else None,[round(c,2) for c in m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[:3]] if m.node_tree and 'Principled BSDF' in m.node_tree.nodes else None) for m in {s.material for o in O for s in o.material_slots if s.material}]
    print('==',p,n,'tri',len(O),'obj min',mn.round(2),'max',mx.round(2),'\n  ',M[:12],'\n  ',inf[:9] if len(inf)<40 or p=='grue' else len(inf),flush=True)
