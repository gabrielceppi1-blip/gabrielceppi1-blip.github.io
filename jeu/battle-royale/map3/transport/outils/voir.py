"""apercu.py SORTIE niveau noms… : planche des objets prets (l'avant doit etre a DROITE)"""
import bpy,sys,math,json,numpy as np
from mathutils import Vector
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/transport/outils');from peint import O,D
sor,niv=sys.argv[1:3];N=sys.argv[3:];W,H=660,430;R=[]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
l=bpy.data.lights.new('s','SUN');l.energy=3.6;l.angle=.02;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(48),0,math.radians(-25));sc.collection.objects.link(o)
me=bpy.data.meshes.new('sol');me.from_pydata([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[],[(0,1,2,3)]);so=bpy.data.objects.new('sol',me);mt=bpy.data.materials.new('sol');mt.use_nodes=True;mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.25,.25,.24,1);me.materials.append(mt);sc.collection.objects.link(so)
cd=bpy.data.cameras.new('c');cd.lens=40;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;r.resolution_x,r.resolution_y=W,H;r.threads_mode='FIXED';r.threads=2;sc.view_settings.view_transform='AgX';r.image_settings.file_format='PNG'
import os
K=json.load(open(D+'pret/tv_kit2.json'));KB=open(D+'pret/tv_kit2.bin','rb').read();MM={}
def mat(m):
    if m in MM: return MM[m]
    q=K['mats'][m];M=bpy.data.materials.new(m);M.use_nodes=True;MM[m]=M;t=M.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.7;f=D+'pret/'+str(q.get('couleur'));f=f if os.path.exists(f) else '/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/'+str(q.get('couleur'))
    if os.path.exists(f): g=D+'sorties/k_%s.png'%m;Image.open(f).convert('RGB').save(g);i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(g);t.links.new(i.outputs[0],b.inputs['Base Color'])
    return M
for n in N:
    obs=[];Pt=[];nt=0
    for p in K['assets'][n]['parts'][{'n0':'near','n1':'moyen','n2':'far'}[niv]]:
        P=np.frombuffer(KB,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);uv=np.frombuffer(KB,'<f4',p['n']*2,p['u']).reshape(-1,2);x=np.frombuffer(KB,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int);me=bpy.data.meshes.new(n);me.from_pydata(P.tolist(),[],x.reshape(-1,3).tolist());u=me.uv_layers.new();U=uv[x].copy();U[:,1]=1-U[:,1];u.data.foreach_set('uv',U.ravel().astype('f4'));me.materials.append(mat(p['m']));o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);obs.append(o);Pt.append(P);nt+=len(x)//3
    P=np.concatenate(Pt);a,b_=P.min(0),P.max(0);c=(a+b_)/2;d=np.linalg.norm(b_-a);so.location.z=-3.2 if 'cargo' in n else 0
    for k_,V in enumerate([(.62,-1,.36),(-.5,1,.5)] if 'cargo' in n else [(.62,-1,.36)]): v=Vector(V).normalized();co.location=Vector(c)+v*d*(.72 if 'cargo' in n else 1.);co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();r.filepath=D+'sorties/a_%s%d.png'%(n,k_);bpy.ops.render.render(write_still=True);R.append((n,r.filepath,nt))
    [bpy.data.objects.remove(o) for o in obs]
c=3;im=Image.new('RGB',(W*c,(H+16)*math.ceil(len(R)/c)));dr=ImageDraw.Draw(im)
for i,(n,f,k) in enumerate(R): x,y=i%c*W,i//c*(H+16);im.paste(Image.open(f).convert('RGB'),(x,y+16));dr.text((x+4,y+2),'%s %d'%(n,k),fill=(255,220,90))
im.save(sor,quality=86);print('OK')
