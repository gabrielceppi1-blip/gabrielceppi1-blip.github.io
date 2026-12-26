"""The ten weapons as packed (data/), side by side, rendered: planche10.py <out.jpg> [names] ; right side then left side of each."""
import bpy,json,sys,math,os,faulthandler,numpy as np;faulthandler.enable()
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v26/armes/data/';out=sys.argv[1];J=json.load(open(D+'plus_armes_v26.json'));B=open(D+'plus_armes_v26.bin','rb').read()
G=sys.argv[2].split(',') if len(sys.argv)>2 else ['ks7','spas','saiga','m14','vss','mg42','tommy','aks','fn57','usp45']
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def png(f):
    q='/tmp/claude-0/s/676820219990/scratchpad/v26/armes/sortie/t/'+f[:-5]+'.png'
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(D+f):Image.open(D+f).convert('RGB').save(q)
    return q
def mat(n):
    if n in bpy.data.materials:return bpy.data.materials[n]
    d=J['mats'][n];m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF']
    def im(f,c):
        x=t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(png(f),check_existing=True);x.image.colorspace_settings.name='sRGB' if c else 'Non-Color';return x
    if d.get('couleur'):t.links.new(im(d['couleur'],1).outputs[0],b.inputs['Base Color'])
    if d.get('rugosite_metal'):
        s=t.nodes.new('ShaderNodeSeparateColor');t.links.new(im(d['rugosite_metal'],0).outputs[0],s.inputs[0]);t.links.new(s.outputs[1],b.inputs['Roughness']);t.links.new(s.outputs[2],b.inputs['Metallic'])
    elif d.get('teinte'):b.inputs['Base Color'].default_value=(*d['teinte'],1);b.inputs['Roughness'].default_value=d['rugosite']
    else:b.inputs['Roughness'].default_value=d['rugosite'];b.inputs['Metallic'].default_value=d['metal']
    if d.get('relief'):
        x=t.nodes.new('ShaderNodeNormalMap');t.links.new(im(d['relief'],0).outputs[0],x.inputs[1]);t.links.new(x.outputs[0],b.inputs['Normal'])
    return m
def piece(a,off,flip,sc_):
    for p in J['assets'][a]['parts']['near']:
        q=np.frombuffer(B,np.uint16,p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);u=np.frombuffer(B,np.float32,p['n']*2,p['u']).reshape(-1,2).copy();u[:,1]=1-u[:,1];x=np.frombuffer(B,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).reshape(-1,3);no=np.frombuffer(B,np.int8,p['n']*4,p['r']).reshape(-1,4)[:,:3]/127
        me=bpy.data.meshes.new(a);me.from_pydata(q.tolist(),[],x.tolist());l=me.uv_layers.new();li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);l.data.foreach_set('uv',np.ascontiguousarray(u[li],np.float32).ravel());me.validate();me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.normals_split_custom_set_from_vertices(no.tolist());me.materials.append(mat(p['m']))
        o=bpy.data.objects.new(a,me);sc.collection.objects.link(o);o.scale=(sc_,)*3;o.rotation_euler=(0,0,math.pi if flip else 0);o.location=off
for i,g in enumerate(G):
    A=[k for k in J['assets'] if k==g or k.startswith(g+'_')];lo=np.min([np.min([p['mn'] for p in J['assets'][k]['parts']['near']],0) for k in A],0);hi=np.max([np.max([np.add(p['mn'],p['sz']) for p in J['assets'][k]['parts']['near']],0) for k in A],0)
    s=min(1.02/(hi[1]-lo[1]),.36/(hi[2]-lo[2]));c=(lo+hi)/2*s
    for f in(0,1):
        for k in A:piece(k,(0,f*1.1+(c[1] if f else -c[1]),-i*.40-c[2]),f,s)
n=len(G);cam=bpy.data.cameras.new('c');cam.type='ORTHO';co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=(5,.55,-(n-1)*.2);co.rotation_euler=(math.pi/2,0,math.pi/2);W=1200;H=int(W*n*.40/2.24);sc.render.resolution_x=W;sc.render.resolution_y=H;cam.ortho_scale=max(2.24,n*.40)
for r,e,w in(((.6,0,.9),3.2,.3),((1.2,.3,-.6),1.2,1)):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=w;o=bpy.data.objects.new('s',l);o.rotation_euler=r;o.rotation_euler=(math.radians(50),0,math.radians(60 if e>2 else 130));sc.collection.objects.link(o)
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.60,.66,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9;sc.world=w
sc.render.engine='CYCLES';sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=2;sc.view_settings.view_transform='AgX';sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=90;sc.render.filepath=out;bpy.ops.render.render(write_still=True);print('fait',W,H)
