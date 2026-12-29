"""cuit_buisson.py : une touffe serree de vrais arbustes (shrub_02, Poly Haven, CC0) photographiee sur fond vide, 2 cases -> pret/ca_buisson_col.webp (1024 x 512, decoupe)"""
import bpy,math,random,numpy as np
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'sk/shrub_02/scene.gltf');sc=bpy.context.scene;L=[o for o in sc.objects if o.type=='MESH']
m=L[0].material_slots[0].material;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');im=bpy.data.images.load(D+'sk/shrub_02/textures/alpha.png');im.colorspace_settings.name='Non-Color';t=nt.nodes.new('ShaderNodeTexImage');t.image=im;[nt.links.remove(l) for l in list(b.inputs['Alpha'].links)];nt.links.new(t.outputs['Color'],b.inputs['Alpha']);[nt.links.remove(l) for l in list(b.inputs['Roughness'].links)];b.inputs['Roughness'].default_value=1.
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=1.25
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=24;sc.cycles.transparent_max_bounces=24;sc.render.film_transparent=True;sc.render.resolution_x=sc.render.resolution_y=512;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(c);sc.camera=c;c.data.type='ORTHO';c.data.ortho_scale=1.42;c.location=(0,-6,.66);c.rotation_euler=(math.pi/2,0,0)
for o in L: a=np.array([v.co for v in o.data.vertices]);k=(a.min(0)+a.max(0))/2;o.data.transform(__import__('mathutils').Matrix.Translation((-k[0],-k[1],-a[:,2].min())));o.hide_render=True
O=[]
for case,(n,gr) in enumerate(((60,5),(48,9))):
    [bpy.data.objects.remove(o) for o in O];O=[];q=random.Random(gr)
    for i in range(n):
        o=bpy.data.objects.new('t%d'%i,q.choice(L).data);sc.collection.objects.link(o);a=q.uniform(0,6.283);r=q.random()**.6*.40;k=q.uniform(.55,.86)*(1-.35*r);o.location=(r*math.cos(a),r*math.sin(a),q.uniform(-.12,.02));o.rotation_euler=(q.uniform(-.25,.25)-.5*r*math.sin(a),q.uniform(-.25,.25)+.55*r*math.cos(a),q.uniform(0,6.283));o.scale=(k,k,k);O.append(o)
    sc.render.filepath=D+'essai/touffe%d.png'%case;bpy.ops.render.render(write_still=True)
A=np.concatenate([np.asarray(Image.open(D+'essai/touffe%d.png'%i).convert('RGBA'),float)/255 for i in(0,1)],1);al=np.clip(A[...,3]*1.5,0,1);co=A[...,:3];pl=al>.3;print('rempli %.2f'%pl.mean(),'couleur',co[pl].mean(0).round(2))
g=co.mean(2,keepdims=True);co=(co*.9+g*.1)*np.array([.86,1.02,.60])/max(co[pl].mean(),.01)*.36;co[:,512:]*=np.array([1.16,1.06,.85])
f=np.where(pl[...,None],co,0);n=pl[...,None].astype(float)            # the empty part takes the colour of the leaves next to it
from scipy.ndimage import gaussian_filter as GF
bl=lambda x:np.stack([GF(x[...,k],9) for k in range(x.shape[2])],-1)
co=np.where(pl[...,None],co,bl(f)/np.maximum(bl(n),1e-3)*(bl(n)>1e-3)+co[pl].mean(0)*(bl(n)<=1e-3));Image.fromarray((np.dstack([co,al]).clip(0,1)*255).astype('u1'),'RGBA').save(D+'pret/ca_buisson_col.webp',quality=84,method=6,exact=True)
