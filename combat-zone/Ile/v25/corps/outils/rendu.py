"""rendu.py in.pkl : [{out,w,h,sujets:[(parts,x,y,rotz)],cam:(from),vise,champ or ortho,samples}] -> png. Cycles on the processor."""
import bpy,sys,pickle,numpy as np,math,time,os
T0=time.time();J=pickle.load(open(sys.argv[-1],'rb'))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=4;S.cycles.transparent_max_bounces=24
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.3;S.render.image_settings.file_format='PNG'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.42,.50,.45,1);W.node_tree.nodes['Background'].inputs[1].default_value=.85
def lampe(n,e,taille,rx,rz,c):
    l=bpy.data.lights.new(n,'SUN');l.energy=e;l.angle=taille;l.color=c;o=bpy.data.objects.new(n,l);o.rotation_euler=(rx,0,rz);S.collection.objects.link(o)
lampe('jour',3.0,.35,math.radians(48),math.radians(38),(1,.95,.88));lampe('contre',1.3,.6,math.radians(60),math.radians(200),(.85,.93,1))
IM={}
def img(p,nc=False):
    k=(p,nc)
    if k not in IM:
        IM[k]=bpy.data.images.load(p,check_existing=False)
        if nc: IM[k].colorspace_settings.name='Non-Color'
    return IM[k]
MA={}
def mat(d):
    k=repr(sorted((a,b) for a,b in d.items()))
    if k in MA: return MA[k]
    m=bpy.data.materials.new(d['genre']);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;B=N['Principled BSDF'];g=d['genre']
    def tex(p,nc=False): x=N.new('ShaderNodeTexImage');x.image=img(p,nc);return x
    def bruit(e,dist,fo,suite=None):
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=e;n.inputs['Detail'].default_value=4;c=N.new('ShaderNodeTexCoord');L.new(c.outputs['UV'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Distance'].default_value=dist;b.inputs['Strength'].default_value=fo;L.new(n.outputs[0],b.inputs['Height'])
        if suite: L.new(suite,b.inputs['Normal'])
        L.new(b.outputs[0],B.inputs['Normal']);return n
    B.inputs['Specular IOR Level'].default_value=.35;nn=None
    if d.get('normale'):
        x=tex(d['normale'],True);q=N.new('ShaderNodeNormalMap');q.inputs[0].default_value=d.get('force',1);L.new(x.outputs[0],q.inputs[1]);nn=q.outputs[0];L.new(nn,B.inputs['Normal'])
    if g=='peau':
        x=tex(d['img']);h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=d.get('sat',1.12);h.inputs['Value'].default_value=d.get('val',.62);L.new(x.outputs[0],h.inputs['Color']);
        a=N.new('ShaderNodeAttribute');a.attribute_name='poil';co=N.new('ShaderNodeTexCoord');nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1100;nz.inputs['Detail'].default_value=3;L.new(co.outputs['UV'],nz.inputs['Vector']);ra=N.new('ShaderNodeMapRange');ra.inputs[1].default_value=.38;ra.inputs[2].default_value=.62;ra.inputs[3].default_value=.72;ra.inputs[4].default_value=1.0;L.new(nz.outputs[0],ra.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(a.outputs['Fac'],mu.inputs[0]);L.new(ra.outputs[0],mu.inputs[1]);mx=N.new('ShaderNodeMixRGB');mx.inputs[2].default_value=(*d.get('poil',(.035,.024,.017)),1);L.new(mu.outputs[0],mx.inputs[0]);L.new(h.outputs[0],mx.inputs[1]);L.new(mx.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=.52;B.inputs['Subsurface Weight'].default_value=.12;B.inputs['Subsurface Radius'].default_value=(1,.35,.2);B.inputs['Subsurface Scale'].default_value=.006;bruit(900,.0006,.22,nn)
    elif g=='tissu':
        n=bruit(700,.0008,.25,nn);r=N.new('ShaderNodeMixRGB');r.blend_type='MULTIPLY';r.inputs[0].default_value=.35;r.inputs[1].default_value=(*d['col'],1);L.new(n.outputs[0],r.inputs[2]);L.new(r.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=.93;B.inputs['Specular IOR Level'].default_value=.15;B.inputs['Sheen Weight'].default_value=.12
    elif g=='cuir': B.inputs['Base Color'].default_value=(*d['col'],1);B.inputs['Roughness'].default_value=.55;bruit(300,.0008,.3,nn)
    elif g=='oeil': x=tex(d['img']);L.new(x.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=.12;L.new(x.outputs[1],B.inputs['Alpha'])
    elif g=='image': x=tex(d['img']);L.new(x.outputs[0],B.inputs['Base Color']);B.inputs['Roughness'].default_value=d.get('rug',.7);d.get('alpha') and L.new(x.outputs[1],B.inputs['Alpha'])
    elif g=='poil':
        x=tex(d['img']);r=N.new('ShaderNodeMixRGB');r.inputs[0].default_value=1-d.get('melange',.0);r.inputs[1].default_value=(0,0,0,1);v=N.new('ShaderNodeMixRGB');v.blend_type='MULTIPLY';v.inputs[0].default_value=1;v.inputs[1].default_value=(*[min(1,c*5) for c in d['col']],1);L.new(x.outputs[0],v.inputs[2])
        if d.get('melange'): v.inputs[2].default_value=(1,1,1,1);v.inputs[1].default_value=(*d.get('gain',(.62,.50,.42)),1);L.new(x.outputs[0],v.inputs[2]);L.new(v.outputs[0],B.inputs['Base Color']);bb=N.new('ShaderNodeBump');bb.inputs['Distance'].default_value=.002;bb.inputs['Strength'].default_value=.8;L.new(x.outputs[0],bb.inputs['Height']);L.new(bb.outputs[0],B.inputs['Normal']);B.inputs['Specular IOR Level'].default_value=.25
        else: B.inputs['Base Color'].default_value=(*d['col'],1)
        L.new(x.outputs[1],B.inputs['Alpha']);B.inputs['Roughness'].default_value=.6
    elif g=='perso':
        x=tex(d['img']);L.new(x.outputs[0],B.inputs['Base Color']);y=tex(d['rug'],True);L.new(y.outputs[0],B.inputs['Roughness']);B.inputs['Specular IOR Level'].default_value=.4
    elif g=='uni': B.inputs['Base Color'].default_value=(*d['col'],1);B.inputs['Roughness'].default_value=.7
    MA[k]=m;return m
sol=bpy.data.meshes.new('sol');sol.from_pydata([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[],[(0,1,2,3)]);so=bpy.data.objects.new('sol',sol);S.collection.objects.link(so);sol.materials.append(mat(dict(genre='uni',col=(.115,.150,.122))))
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(cam);S.camera=cam
from mathutils import Vector
for j in J:
    ob=[]
    for parts,x,y,rz in j['sujets']:
        for p in parts:
            me=bpy.data.meshes.new(p['nom']);F=p['F'];n=np.array([len(f) for f in F]);li=np.concatenate(F).astype('i4')
            me.vertices.add(len(p['P']));me.vertices.foreach_set('co',np.asarray(p['P'],'f4').ravel());me.loops.add(len(li));me.loops.foreach_set('vertex_index',li);me.polygons.add(len(n));me.polygons.foreach_set('loop_start',np.concatenate([[0],np.cumsum(n)[:-1]]).astype('i4'))
            u=me.uv_layers.new(name='UV');u.data.foreach_set('uv',np.asarray(p['UV'],'f4').ravel());me.polygons.foreach_set('use_smooth',np.ones(len(n),bool))
            ms=p['mat'] if isinstance(p['mat'],list) else [p['mat']]
            for m in ms: me.materials.append(mat(m))
            if 'mi' in p: me.polygons.foreach_set('material_index',np.asarray(p['mi'],'i4'))
            p.get('att') is not None and me.attributes.new('poil','FLOAT','POINT').data.foreach_set('value',np.asarray(p['att'],'f4'));me.update(calc_edges=True);me.validate();o=bpy.data.objects.new(p['nom'],me);o.location=(x,y,0);o.rotation_euler=(0,0,rz);S.collection.objects.link(o);ob.append(o)
            if p.get('lisse',p['nom'] in('corps','tshirt','pantalon','bottes','yeux')): s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    S.render.resolution_x,S.render.resolution_y=j['w'],j['h'];S.cycles.samples=j.get('samples',28);v=Vector(j['vise']);f=Vector(j['de']);cam.location=f;cam.rotation_euler=(v-f).to_track_quat('-Z','Y').to_euler()
    if 'ortho' in j: cam.data.type='ORTHO';cam.data.ortho_scale=j['ortho']
    else: cam.data.type='PERSP';cam.data.sensor_fit='VERTICAL';cam.data.angle=math.radians(j.get('champ',20))
    S.render.filepath=j['out'];t=time.time();bpy.ops.render.render(write_still=True);print('IMG',os.path.basename(j['out']),round(time.time()-t,1),flush=True)
    for o in ob: m=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(m)
print('FIN',round(time.time()-T0,1),flush=True)
