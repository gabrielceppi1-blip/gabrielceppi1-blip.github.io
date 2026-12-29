"""apercu.py SORTIE niveau noms… : planche des objets prets (l'avant doit etre a DROITE)"""
import bpy,sys,math,json,numpy as np
from mathutils import Vector
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/transport/outils');from peint import O,D
sor,niv=sys.argv[1:3];N=sys.argv[3:] or list(O);W,H=400,260;R=[]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
l=bpy.data.lights.new('s','SUN');l.energy=3.6;l.angle=.02;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(48),0,math.radians(-25));sc.collection.objects.link(o)
me=bpy.data.meshes.new('sol');me.from_pydata([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[],[(0,1,2,3)]);so=bpy.data.objects.new('sol',me);mt=bpy.data.materials.new('sol');mt.use_nodes=True;mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.25,.25,.24,1);me.materials.append(mt);sc.collection.objects.link(so)
cd=bpy.data.cameras.new('c');cd.lens=40;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;r.resolution_x,r.resolution_y=W,H;r.threads_mode='FIXED';r.threads=2;sc.view_settings.view_transform='AgX';r.image_settings.file_format='PNG'
import os
for n in N:
    A=np.load(D+'mod/%s.npz'%O[n][0])[niv];P=A[...,:3].reshape(-1,3);me=bpy.data.meshes.new(n);me.from_pydata(P.tolist(),[],np.arange(len(P)).reshape(-1,3).tolist());u=me.uv_layers.new();U=A[...,6:8].reshape(-1,2).copy();U[:,1]=1-U[:,1];u.data.foreach_set('uv',U.ravel().astype('f4'));me.normals_split_custom_set(A[...,3:6].reshape(-1,3).tolist())
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF']
    for s,cs in(('col','sRGB'),('arm','Non-Color')):
        g='%s/tv_%s_%s.png'%(D+'sorties',n,s);Image.open(D+'pret/tv_%s_%s.webp'%((n,s) if s!='arm' else ('arm',n))).save(g);i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(g);i.image.colorspace_settings.name=cs
        if s=='col': t.links.new(i.outputs[0],b.inputs['Base Color'])
        else: x=t.nodes.new('ShaderNodeSeparateColor');t.links.new(i.outputs[0],x.inputs[0]);t.links.new(x.outputs[1],b.inputs['Roughness']);t.links.new(x.outputs[2],b.inputs['Metallic'])
    me.materials.append(m);ob=bpy.data.objects.new(n,me);sc.collection.objects.link(ob);a,b_=P.min(0),P.max(0);c=(a+b_)/2;d=np.linalg.norm(b_-a);v=Vector((.62,-1,.36)).normalized();co.location=Vector(c)+v*d*1.0;co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();r.filepath=D+'sorties/a_%s.png'%n;bpy.ops.render.render(write_still=True);R.append((n,r.filepath,len(A)));bpy.data.objects.remove(ob)
c=5;im=Image.new('RGB',(W*c,(H+16)*math.ceil(len(R)/c)));dr=ImageDraw.Draw(im)
for i,(n,f,k) in enumerate(R): x,y=i%c*W,i//c*(H+16);im.paste(Image.open(f).convert('RGB'),(x,y+16));dr.text((x+4,y+2),'%s %d'%(n,k),fill=(255,220,90))
im.save(sor,quality=86);print('OK')
