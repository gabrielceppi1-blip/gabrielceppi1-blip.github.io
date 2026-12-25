"""planche.py <export without extension> <out.jpg> <columns> [cell w] [cell h] : each case of the export, seen by its own camera (az, el in degrees, m: point aimed at, w: width seen in metres)."""
import bpy,json,sys,math,os,glob,numpy as np;from mathutils import Vector
from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/';E,out,C=sys.argv[1],sys.argv[2],int(sys.argv[3]);W=int(sys.argv[4]) if len(sys.argv)>4 else 480;H=int(sys.argv[5]) if len(sys.argv)>5 else 300
J=json.load(open(E+'.json'));B=open(E+'.bin','rb').read();OU=[S+'v26/poignees/data',S+'v26/armes/data',S+'plus26',S+'ile/sortie/web',S+'ile/sortie'];M={}
for d in OU[::-1]:
    for f in glob.glob(d+'/*arme*.json')+glob.glob(d+'/objets.json'):
        try:M.update(json.load(open(f)).get('mats',{}))
        except Exception:pass
def ou(f):
    for d in OU:
        if os.path.exists(d+'/'+f):
            q=S+'v26/poignees/log/img/'+f.rsplit('.',1)[0]+'.png';os.makedirs(os.path.dirname(q),exist_ok=True)
            if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(d+'/'+f):
                i=Image.open(d+'/'+f).convert('RGB');i.thumbnail((1024,1024));i.save(q)
            return q
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n):
    if n in bpy.data.materials:return bpy.data.materials[n]
    d=M.get(n,{});m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF']
    def im(f,c):
        p=ou(f)
        if not p:return None
        x=t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(p,check_existing=True);x.image.colorspace_settings.name='sRGB' if c else 'Non-Color';return x
    b.inputs['Base Color'].default_value=(.30,.24,.16,1) if n=='GANTS' else (.05,.05,.05,1)
    i=im(d['couleur'],1) if d.get('couleur') else None
    if i:t.links.new(i.outputs[0],b.inputs['Base Color'])
    elif d.get('teinte'):b.inputs['Base Color'].default_value=(*d['teinte'][:3],1)
    b.inputs['Roughness'].default_value=d.get('rugosite',.6);b.inputs['Metallic'].default_value=min(.6,d.get('metal',0))
    return m
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.type='ORTHO';cam.clip_start=.001
for az,e in((40,3.6),(150,1.6),(-90,1.4)):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.3;o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(55),0,math.radians(az));sc.collection.objects.link(o)
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.66,.70,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.0;sc.world=w
sc.render.engine='CYCLES';sc.cycles.samples=10;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=2;sc.view_settings.view_transform='AgX';sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.image_settings.file_format='PNG'
R=math.ceil(len(J)/C);F=Image.new('RGB',(C*W,R*H));from PIL import ImageDraw,ImageFont
for i,c in enumerate(J):
    O=[]
    for k,p in enumerate(c['L']):
        n=p['n'];P=np.frombuffer(B,np.float32,n*3,p['p']).reshape(-1,3);U=np.frombuffer(B,np.float32,n*2,p['u'])
        me=bpy.data.meshes.new('x');me.vertices.add(n);me.vertices.foreach_set('co',np.stack([P[:,0],-P[:,2],P[:,1]],1).ravel());me.loops.add(n);me.loops.foreach_set('vertex_index',np.arange(n,dtype=np.int32));me.polygons.add(n//3);me.polygons.foreach_set('loop_start',np.arange(0,n,3,dtype=np.int32));l=me.uv_layers.new();l.data.foreach_set('uv',U.astype(np.float32));me.update();me.materials.append(mat(p['m']));o=bpy.data.objects.new('x',me);sc.collection.objects.link(o);O.append(o)
    m=c.get('m');wd=c.get('w')
    if m is None:
        A=np.concatenate([np.frombuffer(B,np.float32,p['n']*3,p['p']).reshape(-1,3) for p in c['L']]);lo,hi=A.min(0),A.max(0);m=((lo+hi)/2).tolist();wd=wd or float(max(hi[2]-lo[2],(hi[1]-lo[1])*W/H,.03))*1.08
    v=Vector((m[0],-m[2],m[1]));az,el=math.radians(c.get('az',90)),math.radians(c.get('el',0));d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el)*-1 if False else math.cos(az)*math.cos(el),math.sin(el)))
    co.location=v+d*2;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();cam.ortho_scale=wd;q=f'/tmp/claude-0/s/676820219990/scratchpad/v26/poignees/log/c{os.getpid()}.png';sc.render.filepath=q;bpy.ops.render.render(write_still=True);im=Image.open(q).convert('RGB');ImageDraw.Draw(im).text((5,3),c.get('t') or (c.get('n') or c.get('piece'))+' '+' '.join(v for v in (c.get('set') or {}).values() if v),fill=(140,0,0),font=ImageFont.load_default(15));F.paste(im,(i%C*W,i//C*H));os.remove(q)
    for o in O:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
F.save(out,quality=90);print('planche',F.size)
