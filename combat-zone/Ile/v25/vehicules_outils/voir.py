"""Views of files: python voir.py out.jpg file… ; prints box and pieces"""
import bpy,sys,math,os
from mathutils import Vector
import numpy as np
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; k=0; T=os.path.dirname(out)+'/_v'
for f in A[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); sc=bpy.context.scene; bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    lo,hi=[9e9]*3,[-9e9]*3
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); m=np.array(o.matrix_world); v=v.reshape(-1,3)@m[:3,:3].T+m[:3,3]; a,b=v.min(0),v.max(0); lo=np.minimum(lo,a); hi=np.maximum(hi,b); print('PIECE',o.name[:44],len(o.data.polygons),a.round(3).tolist(),b.round(3).tolist())
    print('BOX',f,lo.round(3).tolist(),hi.round(3).tolist())
    for m in bpy.data.materials:
        b=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if b and 'Bodymat' in m.name or b and 'body' in m.name.lower():
            for l in list(b.inputs['Base Color'].links): m.node_tree.links.remove(l)
            for l in list(b.inputs['Metallic'].links)+list(b.inputs['Roughness'].links): m.node_tree.links.remove(l)
            b.inputs['Base Color'].default_value=(.35,.42,.5,1);b.inputs['Metallic'].default_value=0;b.inputs['Roughness'].default_value=.4
    lo,hi=Vector(lo),Vector(hi); c=(lo+hi)/2; r=(hi-lo).length; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.9,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.3
    s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); s.data.energy=2.5; s.rotation_euler=(.7,.3,.5); sc.collection.objects.link(s)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.clip_end=r*9; cam.data.clip_start=r/500
    sc.render.engine='CYCLES'; sc.cycles.samples=5; sc.cycles.max_bounces=3; sc.cycles.device='CPU'; sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.cycles.use_denoising=False; sc.render.resolution_x=480; sc.render.resolution_y=300; sc.render.image_settings.file_format='JPEG'
    for v,q in (((1,-1.1,.45),1.12),((-1,1.1,.55),1.12),((1,0,.02),0),((0,0,1),0)):
        cam.data.type='PERSP' if q else 'ORTHO'
        if not q: cam.data.ortho_scale=max(hi.x-lo.x,hi.y-lo.y)*1.03
        cam.location=c+Vector(v).normalized()*r*(q or 1.2); cam.rotation_euler=(c-cam.location).to_track_quat('-Z','Y').to_euler(); p=f'{T}{k}.jpg'; k+=1; sc.render.filepath=p; bpy.ops.render.render(write_still=True)
from PIL import Image
n=k//4; W=Image.new('RGB',(480*4,300*n))
for i in range(k): W.paste(Image.open(f'{T}{i}.jpg'),(i%4*480,i//4*300)); os.remove(f'{T}{i}.jpg')
W.save(out,quality=88)
