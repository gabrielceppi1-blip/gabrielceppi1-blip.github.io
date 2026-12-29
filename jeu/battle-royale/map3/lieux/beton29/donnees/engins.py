"""engins.py : les engins du chantier (Sketchfab, CC Attribution) ramenes a une seule matiere et trois niveaux de detail : engins/<nom>.npz + pret/bf_<nom>_col.webp"""
import bpy,sys,os,numpy as np,math
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';rng=np.random.default_rng(4)
# nom : longueur (m, axe long), tour (deg) pour mettre l'avant vers +x, triangles pres/moyen/loin, cote de l'image, objets oublies, teinte
M=dict(pelle=(9.2,0,15000,4000,1000,512,()),pelle_roues=(9.4,0,15000,4200,1100,1024,('steering','pedal','switc','gas','seat')),bull=(5.4,0,13000,4000,900,1024,()),chargeuse=(8.4,0,15000,4500,900,1024,()),benne_jaune=(8.2,0,6400,2600,800,1024,('Shadow','Flare','needle')),
 benne_verte=(8.5,0,13000,4000,900,512,()),toupie=(8.8,0,14000,4500,1100,512,()),grue_mobile=(11.5,0,15000,5000,1200,512,()),betonniere=(1.7,0,3600,1100,300,1024,()),rouleau=(4.7,0,12000,3600,800,1024,()),grue=(0,0,33000,0,0,1024,()))
def bruit(t,f): 
    o=np.zeros((t,t));k=1.;s=0
    for i in range(4): n=f*2**i;a=np.asarray(Image.fromarray(rng.random((n,n)).astype('f4')).resize((t,t),Image.BICUBIC));o+=a*k;s+=k;k*=.55
    return o/s
SAL=bruit(256,4)
def lit(o,mod=None):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();n=len(m.loop_triangles);W=np.array(o.matrix_world);V=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    L=np.empty(n*3,int);m.loop_triangles.foreach_get('loops',L);Vi=np.empty(n*3,int);m.loop_triangles.foreach_get('vertices',Vi);N=np.empty(len(m.loops)*3);m.corner_normals.foreach_get('vector',N);Ni=np.linalg.inv(W[:3,:3]);N=N.reshape(-1,3)@Ni;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    if m.uv_layers.active: U=np.empty(len(m.loops)*2);m.uv_layers.active.data.foreach_get('uv',U);U=U.reshape(-1,2)
    else: U=np.zeros((len(m.loops),2))
    I=np.empty(n,int);m.loop_triangles.foreach_get('material_index',I);A=np.concatenate([V[Vi],N[L],U[L]],1).reshape(-1,3,8);e.to_mesh_clear()
    if np.linalg.det(W[:3,:3])<0: A=A[:,::-1]
    return A,I
def matiere(m):
    im=None;c=np.array([.6,.6,.6])
    if m and m.node_tree:
        for x in m.node_tree.nodes:
            if x.type=='BSDF_PRINCIPLED':
                c=np.array(x.inputs['Base Color'].default_value[:3])
                k=x.inputs['Base Color'].links;F=[k[0].from_node] if k else []
                while F:
                    q=F.pop()
                    if q.type=='TEX_IMAGE' and q.image: im=q.image;break
                    if q.type in('MIX','MIX_RGB'):
                        for i in q.inputs:
                            if i.type=='RGBA' and not i.links and i.name in('A','B','Color1','Color2') and i.default_value: c=np.array(i.default_value[:3])
                    F+=[l.from_node for i in q.inputs for l in i.links]
    if im:
        w,h=im.size;P=np.empty(w*h*4,'f4');im.pixels.foreach_get(P);P=P.reshape(h,w,4)[::-1,:,:3];return Image.fromarray((np.clip(P,0,1)*255).astype('u1')),c
    return None,np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
for nom in (sys.argv[1:] or M):
    LG,to,n0,n1,n2,cote,sauf=M[nom];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'sk/'+nom+'/scene.gltf');bpy.context.view_layer.update()
    O=[o for o in bpy.context.scene.objects if o.type=='MESH' and not any(s in o.name for s in sauf)]
    for a in bpy.context.scene.objects:
        if a.type=='ARMATURE': a.data.pose_position='REST'
    mats=[];cl={};tot=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in O);niv=[]
    for cible in(n0,n1,n2):
        if not cible: continue
        T=[];K=[]
        for o in O:
            nt=sum(len(p.vertices)-2 for p in o.data.polygons)
            for q in list(o.modifiers): 
                if q.type=='DECIMATE': o.modifiers.remove(q)
            r=cible/tot
            if r<.98 and nt>24:
                d=o.modifiers.new('d','DECIMATE');d.ratio=max(min(1.,r*(1.25 if nt<400 else 1.)),8/nt)
            A,I=lit(o)
            if not len(A): continue
            idx=[]
            for s in (o.material_slots or [None]):
                m=s.material if s else None;k=m.name if m else '-'
                if k not in cl: cl[k]=len(mats);mats.append(m)
                idx.append(cl[k])
            T.append(A);K.append(np.array(idx)[np.minimum(I,len(idx)-1)])
        niv.append((np.concatenate(T),np.concatenate(K)))
    # l'atlas
    A,K=niv[0];ai=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);sf=np.array([ai[K==k].sum() for k in range(len(mats))]);X=[matiere(m) for m in mats];ordre=np.argsort(-sf*np.array([1 if x[0] else .25 for x in X]));tex=[k for k in ordre if X[k][0]];plein=[k for k in ordre if not X[k][0]]
    tl={}
    if len(tex)==1 and not plein: tl[tex[0]]=cote
    else:
        for i,k in enumerate(tex): tl[k]=cote//2 if i<(2 if len(tex)<6 else 1) else cote//4 if i<8 else cote//8
        for i,k in enumerate(plein): tl[k]=(cote//4 if i<6 else cote//8) if not tex else cote//8
    while sum(v*v for v in tl.values())>cote*cote: g=max(tl,key=lambda k:tl[k]);tl[g]//=2
    AT=Image.new('RGB',(cote,cote),(90,90,90));z=0;u0=cote//32;pos={}
    for k in sorted(tl,key=lambda k:-tl[k]):
        s=max(tl[k],u0);x=y=0
        for b in range(10): x|=((z>>(2*b))&1)<<b;y|=((z>>(2*b+1))&1)<<b
        pos[k]=(x*u0,y*u0,s);z+=(s//u0)**2;im,c=X[k]
        if im: im=im.resize((s,s),Image.LANCZOS)
        else:
            sa=np.asarray(Image.fromarray((SAL*255).astype('u1')).rotate(90*(k%4)).resize((s,s)),float)/255;b=c[None,None]*255*(.72+.5*sa)[...,None];ro=np.clip((sa-.62)*7,0,1)[...,None]*.55;b=b*(1-ro)+np.array([118,84,54])*ro;im=Image.fromarray(np.clip(b,0,255).astype('u1'))
        AT.paste(im,pos[k][:2])
    out=[]
    for A,K in niv:
        A=A.copy();UV=np.stack([A[...,6],1-A[...,7]],-1)
        for k in range(len(mats)):
            w=K==k
            if not w.any(): continue
            x,y,s=pos[k];q=UV[w]
            if X[k][0] is None: n=np.abs(np.cross(A[w][:,1,:3]-A[w][:,0,:3],A[w][:,2,:3]-A[w][:,0,:3])).argmax(1);P=A[w][...,:3];ech=1.6*(LG and 1/ (LG/ max(np.ptp(niv[0][0][...,0]),np.ptp(niv[0][0][...,1]))) or 1);q=np.stack([np.where(n[:,None]==0,P[...,1],P[...,0]),np.where(n[:,None]==2,P[...,1],P[...,2])],-1)/ech
            q=q-np.floor(q.min(1,keepdims=True)+1e-4);e=np.maximum(q.max(1,keepdims=True),1.);q=np.clip(q/e,0,1);m=.75/s;UV[w]=(np.array([x,y])+(m+q*(1-2*m))*s)/cote
        A[...,6:8]=UV;out.append(A)
    P=out[0][...,:3].reshape(-1,3);mn,mx=P.min(0),P.max(0);lo=np.percentile(P[:,2],.2);ax=int((mx-mn)[1]>(mx-mn)[0]);e=(LG/(mx-mn)[ax]) if LG else 1.;g=math.radians(to+(-90 if ax else 0));R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]])
    for A in out: A[...,:3]=((A[...,:3]-np.array([(mn[0]+mx[0])/2,(mn[1]+mx[1])/2,lo]))*e)@R;A[...,3:6]=A[...,3:6]@R
    if nom!='grue': AT.save(D+'pret/bf_%s_col.webp'%nom,quality=80,method=5)
    np.savez_compressed(D+'engins/%s.npz'%nom,**{'n%d'%i:A.astype('f4') for i,A in enumerate(out)});B=out[0][...,:3].reshape(-1,3);print('==',nom,[len(A) for A in out],'taille',np.ptp(B,axis=0).round(2),'matieres',len(tex),len(plein),'Ko',os.path.getsize(D+'pret/bf_%s_col.webp'%nom)//1024 if nom!='grue' else '-',flush=True)
    if nom=='grue':
        for o in O: V=np.array([o.matrix_world@v.co for v in o.data.vertices]);print('  ',o.name[:22],len(o.data.polygons),V.min(0).round(1),V.max(0).round(1),[s.material.name for s in o.material_slots])
