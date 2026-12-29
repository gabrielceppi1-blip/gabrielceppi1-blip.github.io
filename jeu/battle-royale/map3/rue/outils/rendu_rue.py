"""rendu_rue.py sortie.jpg : la rue vue a hauteur d'yeux, hors du jeu (Cycles), d'apres les fichiers pret/ et le plan"""
import bpy,sys,math,json,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/';sys.path.insert(0,S+'donnees');import plan_vt as P
from PIL import Image
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;IM={}
def cherche(f): return next((d+f for d in(S+'pret/',S+'../beton/pret/',S+'../temoin/pret/',S+'../final/avant_lieux/pret3/') if os.path.exists(d+f)),None)
def mat(m,q):
    if m in IM: return IM[m]
    M=bpy.data.materials.new(m);IM[m]=M;M.use_nodes=True;n=M.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.85;f=q.get('couleur') and cherche(q['couleur'])
    if f:
        t=n.nodes.new('ShaderNodeTexImage');png=S+'sorties/tx_'+q['couleur']+'.png';Image.open(f).save(png);t.image=bpy.data.images.load(png);n.links.new(t.outputs['Color'],b.inputs['Base Color'])
        if 'signes' in m or 'grille' in m: n.links.new(t.outputs['Alpha'],b.inputs['Alpha'])
    elif 'verre' in m: b.inputs['Base Color'].default_value=(.1,.13,.12,1);b.inputs['Alpha'].default_value=.42;b.inputs['Roughness'].default_value=.1
    else: b.inputs['Base Color'].default_value=(.25,.25,.25,1)
    return M
def pose(fic,nom,u,v,z,a):
    j=json.load(open(S+'pret/'+fic+'.json'));B=open(S+'pret/'+fic+'.bin','rb').read();g=math.radians(a);c,s=math.cos(g),math.sin(g)
    for p in j['assets'][nom]['parts']['near']:
        q=np.frombuffer(B,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);uv=np.frombuffer(B,'<f4',p['n']*2,p['u']).reshape(-1,2);x=np.frombuffer(B,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int);q=np.stack([u+q[:,0]*c-q[:,1]*s,v+q[:,0]*s+q[:,1]*c,z+q[:,2]],1);nr=np.frombuffer(B,'i1',p['n']*4,p['r']).reshape(-1,4)[:,:3]/127.;nr=np.stack([nr[:,0]*c-nr[:,1]*s,nr[:,0]*s+nr[:,1]*c,nr[:,2]],1)
        me=bpy.data.meshes.new(nom);me.from_pydata(q.tolist(),[],x.reshape(-1,3).tolist());l=me.uv_layers.new();U=uv[x].copy();U[:,1]=1-U[:,1];l.data.foreach_set('uv',U.ravel().astype('f4'));me.normals_split_custom_set_from_vertices(nr.tolist());me.materials.append(mat(p['m'],j['mats'].get(p['m'],{})));sc.collection.objects.link(bpy.data.objects.new(nom,me))
for n in P.RUE_B: b=P.BAT[n];pose('entrepot_vt_'+n,'entrepot_vt_'+n,b['u'],b['v'],0,b['a'])
for q in P.RUE_O: u,v=P.TS(q[1],q[2]);pose('vt_ru_kit',q[0],u,v,0. if len(q)<5 else q[4],P.RUE_A+q[3])
def sol(L,z,f,k):
    me=bpy.data.meshes.new('s');me.from_pydata([(*p,z) for p in L],[],[tuple(range(len(L)))]);l=me.uv_layers.new();l.data.foreach_set('uv',np.array(L).ravel().astype('f4')/k);me.materials.append(mat('sol'+f,dict(couleur=f)));sc.collection.objects.link(bpy.data.objects.new('s',me))
r=lambda a,b,c,d:[P.TS(a,c),P.TS(b,c),P.TS(b,d),P.TS(a,d)]
sol(r(-60,140,-60,60),-.12,'vt_pave_col.webp',1.6);sol(r(-5,90,-3.7,3.7),-.1,'sol_asphalte_col.webp',3.);sol(r(-3,30,3.7,14),.0,'vt_dalle_col.webp',3.);sol(r(41,80,3.7,14),.0,'vt_dalle_col.webp',3.);sol(r(-3,19,-14,-3.7),.0,'vt_dalle_col.webp',3.);sol(r(29,63,-14,-3.7),.0,'vt_dalle_col.webp',3.)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree;g=n.nodes['Background'];g.inputs[0].default_value=(.50,.66,.92,1);g.inputs[1].default_value=.85
l=bpy.data.lights.new('s','SUN');l.energy=4.2;l.angle=.01;l.color=(1,.93,.82);o=bpy.data.objects.new('s',l);o.rotation_euler=Vector((-.45,.62,-.72)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;cd.sensor_width=36;cd.lens=36/2/math.tan(math.radians(80)/2);cd.clip_end=900
R=sc.render;R.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=14;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;R.resolution_x,R.resolution_y=1000,562;R.threads_mode='FIXED';R.threads=4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
V=[((-13,1.2,1.7),(40,-1.5,5.)),((24,-1.5,1.7),(44,-9,6.5)),((66,1.5,1.7),(20,-1,4.5)),((-28,-34,34),(34,0,2))];O=[]
for i,(a,b) in enumerate(V):
    A=Vector((*P.TS(*a[:2]),a[2]));B=Vector((*P.TS(*b[:2]),b[2]));co.location=A;co.rotation_euler=(B-A).to_track_quat('-Z','Y').to_euler();R.filepath=S+'sorties/rr%d.png'%i;R.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);O.append(Image.open(R.filepath).convert('RGB'))
im=Image.new('RGB',(2000,1124));[im.paste(q,(i%2*1000,i//2*562)) for i,q in enumerate(O)];im.save(sys.argv[1],quality=86);print('RENDU')
