"""Four small pictures of a file, and its pieces. python voir.py out.jpg file… """
import bpy,sys,math,os
from mathutils import Vector
import numpy as np
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; k=0
for f in A[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); sc=bpy.context.scene; bpy.context.view_layer.update()
    L=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere')]
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    lo,hi=[9e9]*3,[-9e9]*3
    for o in L:
        P=[o.matrix_world@v.co for v in o.data.vertices]; a=[min(p[i] for p in P) for i in range(3)]; b=[max(p[i] for p in P) for i in range(3)]; lo=[min(x,y) for x,y in zip(lo,a)]; hi=[max(x,y) for x,y in zip(hi,b)]
        print('PIECE',o.name[:34],len(o.data.polygons),[m.name[:14] for m in o.data.materials],[round(x,2) for x in a],[round(x,2) for x in b])
    print('BOX',f,[round(x,3) for x in lo],[round(x,3) for x in hi]); lo,hi=Vector(lo),Vector(hi); c=(lo+hi)/2; r=(hi-lo).length
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.9,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.1
    s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); s.data.energy=2.5; s.rotation_euler=(.7,.3,.5); sc.collection.objects.link(s)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.clip_end=r*9; cam.data.clip_start=r/500
    sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.render.threads_mode='FIXED'; sc.render.threads=3; sc.cycles.use_denoising=False; sc.render.resolution_x=480; sc.render.resolution_y=330; sc.render.image_settings.file_format='JPEG'; I=[]
    for v in ((1,1.1,.45),(-1,-1.1,.6),(0,1,-.12),(.02,.0,1)):
        cam.location=c+Vector(v).normalized()*r*1.35; cam.rotation_euler=(c-cam.location).to_track_quat('-Z','Y').to_euler(); q=f'/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/vues/v_{k}.jpg'; k+=1; sc.render.filepath=q; bpy.ops.render.render(write_still=True); I.append(q)
from PIL import Image
n=k//4; W=Image.new('RGB',(480*4,330*n))
for i in range(k): W.paste(Image.open(f'/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/vues/v_{i}.jpg'),(i%4*480,i//4*330))
W.save(out,quality=88)
