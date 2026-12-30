"""planche_nu.py sortie.jpg colonnes [noms] : chaque objet converti vu de devant (3/4, le devant regarde la camera), nom et taille (Blender, sans navigateur)"""
import bpy,sys,os,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/';sys.path.insert(0,D+'donnees');from table_nu import M,VAR,ASS
S,NC=sys.argv[1],int(sys.argv[2]);noms=sys.argv[3:]
def parts(n):
    if n in ASS: return [tuple(q)+(None,)*(6-len(q)) for q in ASS[n][0]]
    if n in VAR: return [(VAR[n][0],0,0,0,0,n)]
    return [(n,0,0,0,0,None)]
noms=noms or [n for n in list(M)+list(VAR)+list(ASS) if all(os.path.exists(D+'mod/%s.npz'%q[0]) and os.path.exists(D+'pret/num_%s_col.webp'%(q[5] or q[0])) for q in parts(n))]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;IM={};W,H=1.,.82
def mat(n):
    if n in IM: return IM[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];I=Image.open(D+'pret/num_%s_col.webp'%n).convert('RGB');I.thumbnail((512,512));f=D+'essai/_%s.png'%n;I.save(f);x=t.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(f);x.image.pack();os.remove(f);t.links.new(x.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.6;IM[n]=m;return m
lab=[]
for i,n in enumerate(noms):
    T=[]
    for q in parts(n):
        A=np.load(D+'mod/%s.npz'%q[0])['n0'].astype(float);g=math.radians(q[4]);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);T.append((A[...,:3]@R+np.array(q[1:4]),A[...,6:8],q[5] or q[0]))
    P=np.concatenate([t[0].reshape(-1,3) for t in T]);a,b=P.min(0),P.max(0);lab.append((n,b-a));g=math.radians(-32);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);e=math.radians(20);X=np.array([[1,0,0],[0,math.cos(e),math.sin(e)],[0,-math.sin(e),math.cos(e)]]);Q=P@R@X;u,v=Q.min(0),Q.max(0);k=min(.92*W/(v[0]-u[0]),.92*H/(v[2]-u[2]));c=(u+v)/2
    for p,uv,t in T:
        p=((p@R@X)-c)*k+np.array([(i%NC)*W,0,-(i//NC)*(H+.14)]);me=bpy.data.meshes.new(n);me.from_pydata(p.reshape(-1,3).tolist(),[],np.arange(len(p)*3).reshape(-1,3).tolist());l=me.uv_layers.new();w=uv.reshape(-1,2).copy();w[:,1]=1-w[:,1];l.data.foreach_set('uv',w.reshape(-1).astype('f4'));me.materials.append(mat(t));o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
NL=(len(noms)+NC-1)//NC;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.72,.78,.86,1);w.node_tree.nodes['Background'].inputs[1].default_value=.95
s=bpy.data.lights.new('s','SUN');s.energy=2.6;so=bpy.data.objects.new('s',s);so.rotation_euler=(math.radians(50),0,math.radians(-35));sc.collection.objects.link(so)
px=int(os.environ.get('PX','1520'))//NC;X_,Y_=px*NC,int(px*(H+.14)*NL);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(NC*W,NL*(H+.14));co=bpy.data.objects.new('c',c);co.location=((NC-1)*W/2,-30,-(NL-1)*(H+.14)/2-.07);co.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(co);sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=10;sc.cycles.use_denoising=False;sc.cycles.max_bounces=2;sc.render.resolution_x=X_;sc.render.resolution_y=Y_;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='PNG';sc.render.filepath=D+'essai/_pl.png';bpy.ops.render.render(write_still=True)
I=Image.open(D+'essai/_pl.png').convert('RGB');os.remove(D+'essai/_pl.png');d=ImageDraw.Draw(I);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',max(9,px//15))
for i,(n,t) in enumerate(lab): d.text(((i%NC)*px+3,int(((i//NC)+1)*px*(H+.14))-px//7),'%s %.1fx%.1fx%.1f'%(n,*t),fill=(20,20,25),font=f)
I.save(D+S,quality=86);print('planche',I.size,len(noms))
