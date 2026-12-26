import bpy,sys,glob,os
sys.path.insert(0,os.path.dirname(__file__))
for d in sorted(glob.glob('/tmp/claude-0/s/676820219990/scratchpad/v26/armes/dl/*')):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=d+'/m.glb');bpy.context.view_layer.update()
    O=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere')]
    mats={m.name for o in O for m in o.data.materials if m}
    print('@@',d[-8:],len(O),'mats',sorted(mats)[:12],'imgs',[(i.name[:14],i.size[0]) for i in bpy.data.images if i.size[0]][:14])
    for o in sorted(O,key=lambda o:-len(o.data.polygons))[:28]:
        import mathutils
        P=[o.matrix_world@mathutils.Vector(c) for c in o.bound_box];a=[min(p[k] for p in P) for k in range(3)];b=[max(p[k] for p in P) for k in range(3)]
        print(' ',o.name[:26],(o.data.materials[0].name[:10] if o.data.materials else '-'),len(o.data.polygons),[round(x,2) for x in a],[round(y-x,2) for x,y in zip(a,b)])
