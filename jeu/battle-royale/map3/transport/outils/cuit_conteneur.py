"""cuit_conteneur.py : les faces du vrai conteneur (cote, toit, portes, fond) photographiees a plat -> pret/tv_boite_<couleur>_col.webp et tv_boite_nor.webp ; une boite de 10 triangles le remplace de loin et sur le pont du navire"""
import bpy,math,numpy as np
from mathutils import Vector,Matrix
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/transport/';A=np.load(D+'mod/conteneur.npz')['n0']
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;P=A[...,:3].reshape(-1,3);me=bpy.data.meshes.new('c');me.from_pydata(P.tolist(),[],np.arange(len(P)).reshape(-1,3).tolist());u=me.uv_layers.new();U=A[...,6:8].reshape(-1,2).copy();U[:,1]=1-U[:,1];u.data.foreach_set('uv',U.ravel().astype('f4'));me.normals_split_custom_set(A[...,3:6].reshape(-1,3).tolist());o=bpy.data.objects.new('c',me);sc.collection.objects.link(o)
m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree;t.nodes.clear();out=t.nodes.new('ShaderNodeOutputMaterial');em=t.nodes.new('ShaderNodeEmission');t.links.new(em.outputs[0],out.inputs[0]);im=t.nodes.new('ShaderNodeTexImage');me.materials.append(m)
ni=t.nodes.new('ShaderNodeTexImage');Image.open(D+'pret/tv_conteneur_bleu_nor.webp').save(D+'sorties/cn.png');ni.image=bpy.data.images.load(D+'sorties/cn.png');ni.image.colorspace_settings.name='Non-Color';nm=t.nodes.new('ShaderNodeNormalMap');t.links.new(ni.outputs[0],nm.inputs['Color']);vm=t.nodes.new('ShaderNodeVectorMath');vm.operation='MULTIPLY_ADD';vm.inputs[1].default_value=(.5,.5,.5);vm.inputs[2].default_value=(.5,.5,.5);t.links.new(nm.outputs[0],vm.inputs[0])
cd=bpy.data.cameras.new('c');cd.type='ORTHO';co=bpy.data.objects.new('cam',cd);sc.collection.objects.link(co);sc.camera=co;r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=8;sc.cycles.use_denoising=False;sc.view_settings.view_transform='Raw';r.film_transparent=True;r.threads_mode='FIXED';r.threads=4;r.image_settings.file_format='PNG'
a,b=P.min(0),P.max(0);L,l,h=b-a;c=(a+b)/2
# face : (direction du regard, droite de l'image, haut, largeur m, hauteur m, place dans l'image)
V=dict(cote=((0,1,0),(1,0,0),(0,0,1),L,h,(0,0,592,256)),toit=((0,0,-1),(1,0,0),(0,1,0),L,l,(0,256,592,256)),porte=((-1,0,0),(0,1,0),(0,0,1),l,h,(592,0,240,256)),fond=((1,0,0),(0,-1,0),(0,0,1),l,h,(592,256,240,256)))
def tout(f):
    R=np.zeros((512,1024,3),'f4')
    for n,(d,x,z,w_,h_,(px,py,pw,ph)) in V.items():
        X,Z,Y=Vector(x),Vector(z),-Vector(d);co.matrix_world=Matrix.Translation(Vector(c)-Vector(d)*12)@Matrix((X,Z,Y)).transposed().to_4x4();r.resolution_x,r.resolution_y=pw,ph;cd.sensor_fit='HORIZONTAL';cd.ortho_scale=w_;r.pixel_aspect_x=1;r.pixel_aspect_y=(h_/ph)/(w_/pw) if (h_/ph)>=(w_/pw) else 1;r.pixel_aspect_x=1 if (h_/ph)>=(w_/pw) else (w_/pw)/(h_/ph)
        if r.pixel_aspect_x>1: pass
        r.filepath=D+'sorties/face.png';bpy.ops.render.render(write_still=True);q=np.asarray(Image.open(r.filepath).convert('RGBA'),'f4')/255;R[py:py+ph,px:px+pw]=f(q,x,z,tuple(-v for v in d))
    return R
def lisse(q):      # hors du conteneur : la couleur moyenne
    a_=q[...,3:];return q[...,:3]*a_+(q[...,:3]*a_).sum((0,1))/a_.sum()*(1-a_)
t.links.new(vm.outputs[0],em.inputs[0])
def nor(q,x,z,n): v=q[...,:3]*2-1;a_=q[...,3:]>.5;w=np.stack([v@np.array(x,'f4'),v@np.array(z,'f4'),v@np.array(n,'f4')],-1);w=np.where(a_,w,np.array([0,0,1.]));w[...,2]=np.maximum(w[...,2],.25);w/=np.linalg.norm(w,axis=-1,keepdims=True);return w*.5+.5
N=tout(nor);N[:,832:]=(.5,.5,1);Image.fromarray((N*255).clip(0,255).astype('u1')).save(D+'pret/tv_boite_nor.webp',quality=86,method=5)
t.links.new(im.outputs[0],em.inputs[0])
for k in('bleu','creme','orange','vert'):
    g=D+'sorties/cc_%s.png'%k;Image.open(D+'pret/tv_conteneur_%s_col.webp'%k).save(g);im.image=bpy.data.images.load(g);im.image.colorspace_settings.name='Non-Color';R=tout(lambda q,x,z,n:lisse(q));Image.fromarray((R*255).clip(0,255).astype('u1')).save(D+'pret/tv_boite_%s_col.webp'%k,quality=85,method=5)
AR=np.zeros((64,128,3),'u1');AR[...]=(255,150,40);Image.fromarray(AR).save(D+'pret/tv_arm_boite.webp',quality=90);print('OK',L,l,h)
