import bpy,sys
from mathutils import Matrix
f=sys.argv[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
for o in bpy.data.objects:
    print(o.type,o.name,len(o.data.polygons) if o.type=='MESH' else '',[m.name for m in o.data.materials] if o.type=='MESH' else '')
    if o.type=='ARMATURE': print([ (b.name) for b in o.data.bones])
