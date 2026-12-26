import bpy,sys
for f in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=f)
    for o in bpy.data.objects:
        if o.type=='MESH': print(f.split('/')[-1],o.name,len(o.data.vertices),sum(len(p.vertices)-2 for p in o.data.polygons),[m.name for m in o.data.materials],tuple(round(x,2) for x in o.dimensions),len(o.vertex_groups))
        if o.type=='ARMATURE': print(o.name,len(o.data.bones),[b.name for b in o.data.bones][:90])
