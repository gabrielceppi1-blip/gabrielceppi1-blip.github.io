import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from base6 import *
R='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/src/rb/'
for n in ('Sports_Male_01','Sports_Female_01','Military_Female_01'):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=R+f'{n}/Export/{n}.fbx'); arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); J={b.name.replace('Bip01 ',''):G2(np.array(arm.matrix_world@b.head_local)) for b in arm.data.bones}
    print(n,len(J)); print([k for k in J if k not in B])
    for b in B: print('  %-11s %s  RP %s  d %.3f'%(b,J[b].round(3),RP[I[b]].round(3),np.linalg.norm(J[b]-RP[I[b]])))
    for o in bpy.data.objects:
        if o.type=='MESH': print('  mesh',o.name,len(o.data.vertices),len(o.data.polygons),[m.name for m in o.data.materials],[round(x,3) for x in o.dimensions],'influences max',max(len(v.groups) for v in o.data.vertices),'moy %.2f'%np.mean([len(v.groups) for v in o.data.vertices]))
