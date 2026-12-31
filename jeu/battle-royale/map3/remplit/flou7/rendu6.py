"""rendu6.py <pret> <sortie.jpg> <vue>… : rendu Blender (matieres du jeu : couleur, teinte, relief, rugosite, metal) ; vue = modele:cap:site:distance:x,y,z:focale (cap, site en degres ; x,y,z = point vise)"""
import sys,os;A=sys.argv[1].rstrip('/')+'/';OUT=sys.argv[2];V=sys.argv[3:];ICI=os.path.dirname(os.path.realpath(__file__))+'/';sys.path[:0]=[ICI+'../dessin4'];sys.argv=['x',A,'/x']
import bpy,math;from uv import *;ICI=os.path.dirname(os.path.realpath(__file__))+"/";from PIL import Image;from mathutils import Vector
W,H=int(os.environ.get('L','420')),int(os.environ.get('HT','420'));pq=json.load(open(A+'m2_paquets.json'));T=[]
def mat(n,d):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N,K=t.nodes,t.links;b=N['Principled BSDF'];q=lambda f,c:(lambda i:(setattr(i,'image',bpy.data.images.load(f)),setattr(i.image.colorspace_settings,'name',c),i)[-1])(N.new('ShaderNodeTexImage'))
    te=(*(d.get('teinte') or [1,1,1])[:3],1);b.inputs['Base Color'].default_value=te;b.inputs['Roughness'].default_value=d.get('rugosite',.7);b.inputs['Metallic'].default_value=d.get('metal',0)
    f=lambda c:A+d[c] if d.get(c) and os.path.exists(A+d[c]) else None
    if f('couleur'): i=q(f('couleur'),'sRGB');x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;K.new(i.outputs[0],x.inputs[6]);x.inputs[7].default_value=te;K.new(x.outputs[2],b.inputs['Base Color'])
    if f('rugosite_metal'): i=q(f('rugosite_metal'),'Non-Color');s=N.new('ShaderNodeSeparateColor');K.new(i.outputs[0],s.inputs[0]);K.new(s.outputs[1],b.inputs['Roughness']);K.new(s.outputs[2],b.inputs['Metallic'])
    if f('relief'): i=q(f('relief'),'Non-Color');s=N.new('ShaderNodeNormalMap');K.new(i.outputs[0],s.inputs[1]);K.new(s.outputs[0],b.inputs['Normal'])
    return m
for k,v in enumerate(V):
    n,cap,site,dist,c,foc=v.split(':');cap,site,dist,foc=map(float,(cap,site,dist,foc));c=np.array(eval(c),float);bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;f=A+pq[n][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r')
    for p in j['assets'][n]['parts'][os.environ.get('CO','near')]:
        me=bpy.data.meshes.new(p['m']);I=rangs(B,p);me.from_pydata(place(B,p).tolist(),[],I.tolist())
        if p.get('u') is not None: u=lire(B,p,'u')[I.reshape(-1)].copy();u[:,1]=1-u[:,1];me.uv_layers.new().data.foreach_set('uv',u.reshape(-1))
        no=lire(B,p,'r')[:,:3]/127.;me.materials.append(mat(p['m'],j['mats'].get(p['m']) or {}));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.normals_split_custom_set(no[I.reshape(-1)][:3*len(me.polygons)].tolist());s.collection.objects.link(bpy.data.objects.new('o',me))
    a,e=math.radians(cap),math.radians(site);p=c+dist*np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]);ca=bpy.data.cameras.new('c');ca.lens=foc;ca.clip_start=.02;co=bpy.data.objects.new('c',ca);co.location=p;co.rotation_euler=(Vector(c)-Vector(p)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(co);s.camera=co
    l=bpy.data.lights.new('s','SUN');l.energy=3.2;l.angle=.03;l.color=(1,.94,.84);lo=bpy.data.objects.new('s',l);d=Vector((-math.cos(a+.7)*.8,-math.sin(a+.7)*.8,-.62));lo.rotation_euler=d.to_track_quat('-Z','Y').to_euler();s.collection.objects.link(lo)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.76,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
    s.render.engine='CYCLES';s.cycles.samples=int(os.environ.get('E','24'));s.cycles.max_bounces=3;s.cycles.use_denoising=False;s.view_settings.view_transform='Standard';s.render.threads_mode='FIXED';s.render.threads=6;s.render.resolution_x,s.render.resolution_y=W,H;s.render.filepath=ICI+'img/_r%d.png'%os.getpid();bpy.ops.render.render(write_still=True);T.append(Image.open(s.render.filepath).convert('RGB'));os.remove(s.render.filepath)
c=int(os.environ.get('COL','4'));G=Image.new('RGB',(W*min(c,len(T)),H*-(-len(T)//c)))
for k,i in enumerate(T): G.paste(i,(k%c*W,k//c*H))
G.save(OUT,quality=88);print(OUT,G.size)
