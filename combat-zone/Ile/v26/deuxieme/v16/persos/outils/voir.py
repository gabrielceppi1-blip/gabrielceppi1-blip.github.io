"""Front, three quarters, face, back of several models on one sheet: voir.py -- out.jpg file…"""
import bpy,sys,math,os
from mathutils import Vector
import numpy as np
from PIL import Image,ImageDraw
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; rows=[]
for f in A[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); sc=bpy.context.scene
    for o in list(bpy.data.objects):
        if 'Icosphere' in o.name: bpy.data.objects.remove(o)
    ar=[a for a in bpy.data.objects if a.type=='ARMATURE']
    for a in ar: a.data.pose_position='REST'
    if ar: print(f,'BONES',len(ar[0].data.bones),[b.name for b in ar[0].data.bones][:90])
    bpy.context.view_layer.update(); M=[o for o in bpy.data.objects if o.type=='MESH']; P=[o.matrix_world@Vector(c) for o in M for c in o.bound_box]; lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; h=hi.z-lo.z; print('BOX',[round(v,3) for v in lo],[round(v,3) for v in hi],[(o.name,len(o.data.polygons),[m.name for m in o.data.materials],[g.name for g in o.vertex_groups][:3]) for o in M][:24])
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.78,.8,1); L=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); L.data.energy=2.5; L.rotation_euler=(.7,.3,.5); sc.collection.objects.link(L)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.lens=60; cam.data.clip_end=h*30; cam.data.clip_start=h*.01
    sc.render.engine='CYCLES'; sc.cycles.samples=6; sc.cycles.device='CPU'; sc.cycles.max_bounces=2; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='JPEG'; im=[]
    for (dx,dy,dz,dist,tz,W,H) in ((0,-1,.05,2.2,.5,400,480),(.8,-.7,.15,2.2,.5,340,480),(.25,-1,.05,.62,.90,440,480),(0,1,.1,2.2,.5,340,480)):
        t=Vector((c.x,c.y,lo.z+h*tz)); cam.location=t+Vector((dx,dy,dz)).normalized()*h*dist*(480/H); cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler(); sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.filepath=out+'.t.jpg'; bpy.ops.render.render(write_still=True); im.append(Image.open(out+'.t.jpg').convert('RGB').copy())
    r=Image.new('RGB',(sum(i.width for i in im),480)); x=0
    for i in im: r.paste(i,(x,0)); x+=i.width
    ImageDraw.Draw(r).text((6,6),f.split('/')[-2]+' '+str(sum(len(o.data.polygons) for o in M)),fill='red'); rows.append(r)
S=Image.new('RGB',(rows[0].width,480*len(rows))); [S.paste(r,(0,480*i)) for i,r in enumerate(rows)]; S.save(out,quality=82); os.remove(out+'.t.jpg')
