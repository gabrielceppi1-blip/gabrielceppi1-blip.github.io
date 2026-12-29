"""la grue a tour (Sketchfab, Chamod1999, CC Attribution) : ses pieces utiles, par matiere -> engins/grue.npz (axe du mat en 0,0 ; fleche vers +x, 44 m de haut)"""
import bpy,numpy as np,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';src=open(D+'donnees/engins.py').read();exec(src[src.index('def lit('):src.index('def matiere(')])
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'sk/grue/scene.gltf');bpy.context.view_layer.update();G={}
for o in bpy.context.scene.objects:
    if o.type!='MESH' or any(s in o.name for s in('frame','Cylinder.016','BUCKET','ROPE','_RO','Plane.025','Cube.073')): continue
    A,I=lit(o);A[...,:3]-=np.array([.4,1.4,0]);t=np.ptp(A[...,:3].reshape(-1,3),axis=0).max();k='verre' if 'GLASS' in o.name else 'beton' if 'CONCRETE' in o.name else 'corps' if t>2.6 else 'petit';G.setdefault(k,[]).append(A)
np.savez_compressed(D+'engins/grue.npz',**{k:np.concatenate(v).astype('f4') for k,v in G.items()});print({k:sum(map(len,v)) for k,v in G.items()})
