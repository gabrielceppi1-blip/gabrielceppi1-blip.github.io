"""vue.py : 3 vues cote a cote (toit, balcon, pieces coupees a 2,3 m) ; nos objets en couleur, le reste en gris. python vue.py bat:mode:z[:cap] x3 -> vue.jpg"""
import sys;arg=sys.argv[1:];sys.argv=['x']
import bpy,math,json,numpy as np;from dos import *;from PIL import Image
PO=json.load(open('poses.json'));CC={}
def mail(nom,T,c):
    me=bpy.data.meshes.new(nom);me.from_pydata(T.reshape(-1,3).tolist(),[],np.arange(len(T)*3).reshape(-1,3).tolist());m=bpy.data.materials.new(nom);m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);me.materials.append(m);bpy.context.scene.collection.objects.link(bpy.data.objects.new(nom,me))
def tri(n):
    f,a=KIT[n];P=a['parts'];P=P.get('near') or P.get('pres') or next(iter(P.values()));O=[]
    with open(f,'rb') as h:
        for k in P:
            LG=(k['r']-k['p'])//k['n'];h.seek(k['p']);B=h.read(k['n']*LG);v=np.frombuffer(B,'<u2').reshape(-1,LG//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']) if LG!=12 else np.frombuffer(B,'<f4').reshape(-1,3);h.seek(k['x']);O.append(v[np.frombuffer(h.read(k['i']*(4 if k['w'] else 2)),'<u4' if k['w'] else '<u2')].reshape(-1,3,3))
    return np.concatenate(O)
IM=[]
for a in arg:
    a=a.split(':');n,mode,L=a[0],a[1],float(a[2]);cap=math.radians(float(a[3]) if len(a)>3 else 235);bpy.ops.wm.read_factory_settings(use_empty=True);q=C['inst'][n][0];t=KIT[n][1]['taille'];B=tri(n)
    if mode=='piece': B=B[(B[...,2].max(1)<L+2.3)&(B[...,2].max(1)>L-.4)]
    mail('bat',B,(.62,.6,.56));cu=[]
    for k in voisins(q[0],q[1],25):
        m,p,_=INST[k]
        if p is q or m not in KIT or m.startswith('entrepot') or RA[k]>5: continue
        u=loc(tourne(tri(m),p),q)
        if mode!='piece' or L-.3<u[...,2].min()<L+1.8: mail(m,u,(.25,.3,.4))
    for (nn,bx,by,_),lots in PO:
        if nn!=n: continue
        for g,o in lots:
            for m,x,y,z,tt in o:
                m,e=(m.split('@')+['1'])[:2]
                if m not in KIT or (mode=='piece' and not L-.3<z-q[2]<L+1.8): continue
                if (mode!='balcon' or g=='b') and (mode!='toit' or g=='t'): cu.append(loc(np.array([x,y,z]),q))
                h=(hash_:=sum(map(ord,m))*37%100)/100;import colorsys;mail(m,loc(tourne(tri(m),[x,y,z,tt,float(e)]),q),colorsys.hsv_to_rgb(h,.75,.8))
    c=np.median(cu,0) if cu else np.array([0,0,L]);c=np.array(cu)[np.argmin(np.linalg.norm(np.array(cu)-c,axis=1))] if mode=='balcon' else np.array([(t[0]+t[3])/2,(t[1]+t[4])/2,L])
    r=7 if mode=='balcon' else max(t[3]-t[0],t[4]-t[1])*(.95 if mode=='toit' else .85);el=math.radians({'toit':38,'balcon':18,'piece':62}[mode]);p=c+r*np.array([math.cos(cap)*math.cos(el),math.sin(cap)*math.cos(el),math.sin(el)])
    from mathutils import Vector;ca=bpy.data.cameras.new('c');ca.lens=32;co=bpy.data.objects.new('c',ca);co.location=p;co.rotation_euler=(Vector(c)-Vector(p)).to_track_quat('-Z','Y').to_euler();s=bpy.context.scene;s.collection.objects.link(co);s.camera=co
    l=bpy.data.lights.new('s','SUN');l.energy=3;l.angle=.1;lo=bpy.data.objects.new('s',l);lo.rotation_euler=(.6,.35,cap);s.collection.objects.link(lo);w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.7,.8,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
    s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.max_bounces=3;s.cycles.use_denoising=False;s.render.resolution_x,s.render.resolution_y=640,560;s.render.filepath='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/batiments/essai/v%d.png'%len(IM);bpy.ops.render.render(write_still=True);IM.append(Image.open(s.render.filepath).convert('RGB'))
W=Image.new('RGB',(640*len(IM),560));[W.paste(i,(640*k,0)) for k,i in enumerate(IM)];W.save('vue.jpg',quality=85)
