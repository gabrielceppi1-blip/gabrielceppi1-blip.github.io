import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[-1])
for o in bpy.data.objects:
    if o.type in('MESH','ARMATURE'):
        a=o.asset_data
        print(o.name,o.type,len(o.data.polygons) if o.type=='MESH' else len(o.data.bones),[m.type for m in o.modifiers],tuple(round(x,2) for x in o.dimensions), (a.license,a.author) if a else '')
print(len(bpy.data.materials),[i.name for i in bpy.data.images])
for t in bpy.data.texts: print(t.name, t.as_string()[:1500])
