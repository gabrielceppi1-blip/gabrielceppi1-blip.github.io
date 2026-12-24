import bpy,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[sys.argv.index('--')+1]); bpy.context.view_layer.update()
o=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Ico')][0]; m=o.matrix_world.inverted()
for x in (0,.2,.4,.5,.6,.7,.8,.9,1,1.1,1.2,1.3,1.4):
    z=1.93; L=[]
    while 1:
        r=o.ray_cast(m@Vector((x,1.3,z)),(m.to_3x3()@Vector((0,0,-1))).normalized())
        if not r[0]: break
        z=(o.matrix_world@r[1]).z; L.append(round(z,3)); z-=.002
        if len(L)>6: break
    print('SOL',x,L)
