"""vue_sapins.py loin | planche : 8 vues par arbre pour les lointains, ou la planche avant/apres. Cycles, matiere proche de celle du jeu."""
import faulthandler;faulthandler.enable()
import bpy,sys,os,math;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/outils')
from pack import *
from PIL import Image
from mathutils import Vector
O=S+'v27/dedans/';NEUF=(O+'modeles/sapins27',[O+'images/',S+'plus18n/']);VIEUX=(S+'v17/donnees/plus_nature_a',[S+'plus18n/'])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;MT={}
def matiere(n,f,neuf,sat,teinte,neige):
    k=(f,neige,n[:2])
    if k in MT: return MT[k]
    m=MT[k]=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');d=t.nodes.new('ShaderNodeBsdfDiffuse');i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f);i.extension='REPEAT'
    h=t.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;c=t.nodes.new('ShaderNodeVertexColor');c.layer_name='ao';x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;y=t.nodes.new('ShaderNodeMix');y.data_type='RGBA';y.blend_type='MULTIPLY';y.inputs[0].default_value=1;y.inputs[7].default_value=(*teinte,1)
    L=t.links.new;L(i.outputs[0],h.inputs['Color']);L(h.outputs[0],x.inputs[6]);L(c.outputs[0],x.inputs[7]);L(x.outputs[2],y.inputs[6]);col=y.outputs[2]
    if neige:
        g=t.nodes.new('ShaderNodeNewGeometry');s_=t.nodes.new('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],s_.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.18;r.inputs[2].default_value=.85;L(s_.outputs[2],r.inputs[0]);z=t.nodes.new('ShaderNodeMix');z.data_type='RGBA';z.inputs[7].default_value=(.80,.85,.93,1);L(r.outputs[0],z.inputs[0]);L(col,z.inputs[6]);col=z.outputs[2]
    L(col,d.inputs[0])
    if n.startswith('Feuilles'):
        tr=t.nodes.new('ShaderNodeBsdfTranslucent');L(col,tr.inputs[0]);mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.28;L(d.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);tp=t.nodes.new('ShaderNodeBsdfTransparent');mm=t.nodes.new('ShaderNodeMixShader');q=t.nodes.new('ShaderNodeMath');q.operation='GREATER_THAN';q.inputs[1].default_value=.42;L(i.outputs[1],q.inputs[0]);L(q.outputs[0],mm.inputs[0]);L(tp.outputs[0],mm.inputs[1]);L(mx.outputs[0],mm.inputs[2]);L(mm.outputs[0],o.inputs[0])
    else: L(d.outputs[0],o.inputs[0])
    return m
def pose(src,n,X,Y,lv='near',tour=0,neige=0,plat=None):
    d=json.load(open(src[0]+'.json'));B=np.fromfile(src[0]+'.bin',np.uint8);neuf=src is NEUF;R=[]
    for p in d['assets'][n]['parts'][lv]:
        V,N,U,I,s,a=lit(p,B);m=bpy.data.meshes.new(n);m.from_pydata(V.tolist(),[],I.tolist());uv=m.uv_layers.new();J=I.ravel();W=U[J].copy();W[:,1]=1-W[:,1];uv.data.foreach_set('uv',W.astype(np.float32).ravel());c=m.color_attributes.new('ao','FLOAT_COLOR','CORNER');k=np.ones((len(J),4),np.float32);k[:,:3]=a[J][:,None];c.data.foreach_set('color',k.ravel());m.normals_split_custom_set(N[J].tolist())
        f=d['mats'][p['m']]['couleur'];f=next(q+f for q in src[1] if os.path.exists(q+f));leaf=p['m'].startswith('F');m.materials.append(matiere(p['m'],f,neuf,(.92 if neuf else .55) if leaf else 1,((.98,1.0,.88) if neuf else (.96,.87,.65)) if leaf else (1,1,1),neige and leaf));o=bpy.data.objects.new(n,m);o.location=(X,Y,0);o.rotation_euler=(0,0,math.radians(tour));sc.collection.objects.link(o);R.append(o)
    return R
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=40;cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background']
def rend(f,w,h,spp): sc.render.resolution_x,sc.render.resolution_y=w,h;sc.cycles.samples=spp;sc.render.filepath=f;bpy.ops.render.render(write_still=True)
if sys.argv[1]=='loin':   # couleur a plat (lumiere du ciel seule), fond transparent : 8 vues, camera en a*45 degres
    bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=1.0;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';cam.type='ORTHO';D=json.load(open(NEUF[0]+'.json'))
    for n in D['assets']:
        L=pose(NEUF,n,0,0);q=D['assets'][n]['parts']['loin'][0];hh=q['sz'][2];cam.ortho_scale=hh;at=Image.new('RGBA',(1024,1024))
        for a in range(8):
            g=math.radians(a*45);c=Vector((math.cos(g)*40,math.sin(g)*40,q['mn'][2]+hh/2));co.location=c;co.rotation_euler=(Vector((0,0,c.z))-c).to_track_quat('-Z','Y').to_euler();f=O+'essai/_l.png';rend(f,512,1024,24);im=Image.open(f).convert('RGBA');im=im.resize((256,512),Image.LANCZOS);at.paste(im,(a%4*256,a//4*512))
        import importlib;sys.argv=[''];sp=importlib.import_module('sapins');z=np.asarray(at).astype(np.float32);A=z[...,3:]/255.;at=sp.fond_plein(at);at.save(O+'images/%s_loin.webp'%n.replace('sapin_','sapin27_'),quality=86,exact=True,method=6);[bpy.data.objects.remove(o) for o in L]
else:
    bg.inputs[0].default_value=(.45,.62,.88,1);bg.inputs[1].default_value=1.35;s=bpy.data.lights.new('s','SUN');s.energy=4.4;s.angle=.02;s.color=(1,.93,.80);so=bpy.data.objects.new('s',s);so.rotation_euler=(math.radians(50),0,math.radians(-40));sc.collection.objects.link(so);sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.75
    m=bpy.data.meshes.new('sol');m.from_pydata([(-200,-200,0),(200,-200,0),(200,200,0),(-200,200,0)],[],[(0,1,2,3)]);mt=bpy.data.materials.new('sol');mt.use_nodes=True;mt.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.12,.19,.05,1);m.materials.append(mt);sc.collection.objects.link(bpy.data.objects.new('sol',m))
    for src,X in((VIEUX,0),(NEUF,100)):
        for i,n in enumerate(('sapin_n1','sapin_n2','sapin_n3')): pose(src,n,X+i*7,0,tour=30*i)
    for i,n in enumerate(('sapin_n1','sapin_n2','sapin_n3')): pose(NEUF,n,100+i*7,60,'far',30*i);pose(NEUF,n,60+i*7,60,tour=40*i,neige=1)
    V=[((7,-24,5),(7,0,7.6),48),((.9,-3.6,1.65),(.1,0,3.0),70),((107,-24,5),(107,0,7.6),48),((100.9,-3.6,1.65),(100.1,0,3.0),70),((107,36,5),(107,60,7.6),48),((67,36,5),(67,60,7.6),48),((106.2,-4.2,1.65),(107,0,4.2),70),((113.6,-2.6,1.65),(114,0,2.0),70)]
    if len(sys.argv)>3: V=[V[int(c)] for c in sys.argv[3]]
    F=[]
    for i,(p,t,fo) in enumerate(V): cam.type='PERSP';cam.angle=math.radians(fo);co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();f=O+'essai/_v%d.png'%i;rend(f,480,520,20);F.append(f)
    c=4 if len(F)>3 else len(F);im=Image.new('RGB',(480*c,520*-(-len(F)//c)));[im.paste(Image.open(f).convert('RGB'),(480*(i%c),520*(i//c))) for i,f in enumerate(F)];im.save(sys.argv[2],quality=88)
