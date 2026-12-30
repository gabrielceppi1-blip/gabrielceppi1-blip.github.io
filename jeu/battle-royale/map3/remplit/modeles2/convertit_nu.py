"""convertit_mo.py : copie de transport/outils/convertit.py pour le mobilier (table_mo.py).
convertit.py [noms] : vrais modeles gratuits (libres/sk) -> mod/<nom>.npz (n0 pres, n1 milieu, n2 loin ; [n,3,8]) et pret/tv_<nom>_col|arm|nor.webp. Une seule matiere par objet, ce qui ne se voit pas du dehors est ote (vitres opaques), marques et plaques otees. Avant vers +x, roues a z=0."""
import bpy,sys,os,re,json,math,numpy as np
from mathutils.bvhtree import BVHTree
from PIL import Image,ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from table_nu import M
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'remplit/modeles2/';rng=np.random.default_rng(5)
def bruit(t,f):
    o=np.zeros((t,t));k=1.;s=0
    for i in range(4): n=f*2**i;o+=np.asarray(Image.fromarray(rng.random((n,n)).astype('f4')).resize((t,t),Image.BICUBIC))*k;s+=k;k*=.55
    return o/s
SAL=bruit(512,6);SAL=(SAL-SAL.min())/np.ptp(SAL)
def pix(im,s=None):
    w,h=im.size;P=np.empty(w*h*4,'f4');im.pixels.foreach_get(P);P=np.clip(P.reshape(h,w,4)[::-1],0,1);I=Image.fromarray((P*255).astype('u1'),'RGBA')
    return np.asarray(I if s is None else I.resize((s,s),Image.LANCZOS),'f4')/255
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
def remonte(e):
    """picture and constant that feed a socket, whatever stands between"""
    im=None;c=e.default_value;F=[e.links[0].from_node] if e.links else [];vu=0
    while F and vu<20:
        q=F.pop(0);vu+=1
        if q.type=='TEX_IMAGE' and q.image: im=q.image;break
        if q.type in('MIX','MIX_RGB'):
            for i in q.inputs:
                if i.type=='RGBA' and not i.links and i.name in('A','B','Color1','Color2'): c=i.default_value
        F+=[l.from_node for i in q.inputs for l in i.links]
    return im,c
def matiere(m):
    r=dict(col=None,cc=np.array([.6,.6,.6]),mr=None,ro=.7,me=0.,nor=None,al=1.,vitre=False)
    if not(m and m.node_tree): return r
    b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if b is None:
        i=next((x.image for x in m.node_tree.nodes if x.type=='TEX_IMAGE' and x.image),None);r['col']=i;return r
    i,c=remonte(b.inputs['Base Color']);r['col']=i;r['cc']=srgb(np.array(c[:3]));e,c=remonte(b.inputs['Emission Color'])
    if i is None and e is not None: r['col']=e
    r['mr'],_=remonte(b.inputs['Roughness']);r['ro']=float(b.inputs['Roughness'].default_value);r['me']=float(b.inputs['Metallic'].default_value);r['nor'],_=remonte(b.inputs['Normal']) if b.inputs['Normal'].links else (None,0);r['al']=float(b.inputs['Alpha'].default_value);r['vitre']=getattr(m,'surface_render_method','')=='BLENDED' and bool(b.inputs['Alpha'].links or r['al']<.95);r['mel']=getattr(m,'surface_render_method','')=='BLENDED'
    return r
def lit(o):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();n=len(m.loop_triangles);W=np.array(o.matrix_world);V=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    L=np.empty(n*3,int);m.loop_triangles.foreach_get('loops',L);Vi=np.empty(n*3,int);m.loop_triangles.foreach_get('vertices',Vi);N=np.empty(len(m.loops)*3);m.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)@np.linalg.inv(W[:3,:3]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    U=np.zeros((len(m.loops),2))
    if m.uv_layers.active: q=np.empty(len(m.loops)*2);m.uv_layers.active.data.foreach_get('uv',q);U=q.reshape(-1,2).copy();U[:,1]=1-U[:,1]
    I=np.empty(n,int);m.loop_triangles.foreach_get('material_index',I);A=np.concatenate([V[Vi],N[L],U[L]],1).reshape(-1,3,8);e.to_mesh_clear()
    return (A[:,::-1] if np.linalg.det(W[:3,:3])<0 else A),I
_i=np.arange(46)+.5;_p=np.arccos(1-2*_i/46);_t=math.pi*(1+5**.5)*_i;DIR=np.stack([np.cos(_t)*np.sin(_p),np.sin(_t)*np.sin(_p),np.cos(_p)],1);DIR=DIR[DIR[:,2]>-.35];DIR=DIR[np.argsort(-DIR[:,2]*(np.arange(len(DIR))%3==0))]
def visible(A,ech):
    """triangles seen from outside, from the sides and from above"""
    P=A[...,:3]*ech;h=BVHTree.FromPolygons(P.reshape(-1,3).tolist(),np.arange(len(P)*3).reshape(-1,3).tolist(),all_triangles=True);n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);l=np.linalg.norm(n,axis=1);n=n/(l[:,None]+1e-12);ok=np.zeros(len(P),bool);DD=[tuple(d) for d in DIR]
    B=np.array([[1/3,1/3,1/3],[.7,.15,.15],[.15,.7,.15],[.15,.15,.7]])
    for t in range(len(P)):
        if l[t]<1e-9: continue
        for b in B[:4 if l[t]>.02 else 1]:
            c=b@P[t]
            for d,D_ in zip(DD,DIR):
                s=.002 if D_@n[t]>0 else -.002
                if h.ray_cast(tuple(c+n[t]*s),d)[0] is None: ok[t]=True;break
            if ok[t]: break
    return ok
def objet(A,nom):
    """a clean mesh again from loose triangles (points welded, pictures kept) so that it can be thinned"""
    P=A[...,:3].reshape(-1,3)
    for g_ in(1e-5,1e-3,.01,.03,.06):      # points voisins soudes de plus en plus large, tant que la forme est en miettes (sinon elle ne s'allege pas)
        u,i=np.unique(np.round(P/g_)*g_,axis=0,return_inverse=True)
        if len(u)<.75*len(A): break
    i=i.reshape(-1,3);g=(i[:,0]!=i[:,1])&(i[:,1]!=i[:,2])&(i[:,0]!=i[:,2]);A,i=A[g],i[g]
    _,k=np.unique(np.sort(i,1),axis=0,return_index=True);k.sort();A,i=A[k],i[k]      # faces doublees dos a dos : Blender refuse d'alleger ces aretes
    me=bpy.data.meshes.new(nom);me.from_pydata(u.tolist(),[],i.tolist());l=me.uv_layers.new();n=len(me.loops);Vi=np.empty(n,int);me.loops.foreach_get('vertex_index',Vi)
    if n==len(A)*3: l.data.foreach_set('uv',np.stack([A[...,6],1-A[...,7]],-1).reshape(-1).astype('f4'));me.normals_split_custom_set(A[...,3:6].reshape(-1,3).tolist())
    o=bpy.data.objects.new(nom,me);bpy.context.scene.collection.objects.link(o);return o
def grappe(A,K,cible):
    """niveaux de loin encore trop lourds (scans en miettes, tubes) : points reunis par cases de plus en plus grandes, triangles ecrases otes"""
    P=A[...,:3].reshape(-1,3);t=np.ptp(P,0).max();g=t/150
    while 1:
        _,i,c=np.unique(np.floor((P-P.min(0))/g).astype(int),axis=0,return_inverse=True,return_counts=True);i=i.reshape(-1);Q=np.stack([np.bincount(i,P[:,k])/c for k in range(3)],-1);T=i.reshape(-1,3);w=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]);_,k=np.unique(np.sort(T,1),axis=0,return_index=True);z=np.zeros(len(T),bool);z[k]=True;w&=z
        if w.sum()<=1.25*cible or g>t/8: break
        g*=1.12
    B=A[w].copy();B[...,:3]=Q[T[w]];return B,K[w]
def cree(nom):
    c=M[nom];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=c['src']+'/scene.gltf');bpy.context.view_layer.update()
    for a in bpy.context.scene.objects:
        if a.type=='ARMATURE': a.data.pose_position='REST'
    cl={};mats=[];T=[];K=[]
    for o in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        if c.get('garde') and not re.search(c['garde'],o.name): continue
        if c.get('sauf') and re.search(c['sauf'],o.name): continue
        A,I=lit(o)
        if not len(A): continue
        idx=[]
        for s in(o.material_slots or [None]):
            m=s.material if s else None;k=m.name if m else '-'
            if k not in cl: cl[k]=len(mats);mats.append(m)
            idx.append(cl[k])
        T.append(A);K.append(np.array(idx)[np.minimum(I,len(idx)-1)])
    A,K=np.concatenate(T),np.concatenate(K);non=[i for i,m in enumerate(mats) if m and re.search(c.get('sans','adge|umberplate|Plate'),m.name)];g=~np.isin(K,non);A,K=A[g],K[g]
    if c.get('avant'): A,K=c['avant'](A,K,mats)
    if c.get('boite'): p=A[...,:3].mean(1);b=c['boite'];g=np.all((p>b[0])&(p<b[1]),axis=1);A,K=A[g],K[g]
    # sens, taille, sol
    P=A[...,:3].reshape(-1,3);g=math.radians(c['tour']);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1.]]);P=P@R;a,b=P.min(0),P.max(0);e=c['h']/(b[2]-a[2]) if 'h' in c else c['Y']/(b[1]-a[1]) if 'Y' in c else c['L']/(b[0]-a[0]);z0=np.percentile(P[:,2],.1) if not c.get('bas') else a[2]
    cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
    if c.get('axe'): p_=P[P[:,2]<a[2]+.12*(b[2]-a[2])];cx,cy=(p_.min(0)+p_.max(0))[:2]/2
    A=A.copy();A[...,:3]=((A[...,:3]@R)-np.array([cx,cy,z0]))*e;A[...,3:6]=A[...,3:6]@R;n0=len(A)
    if c.get('vu',1): v=visible(A,1.);A,K=A[v],K[v]
    if c.get('verre'):
        w=np.array([bool(mats[k] and c['verre'] in mats[k].name) for k in range(len(mats))])[K];np.savez_compressed(D+'mod/%s_v.npz'%nom,n0=A[w].astype('f4'));A,K=A[~w],K[~w];n0=len(A)
    X=[matiere(m) for m in mats];niv=[(A,K)];O=[(k,objet(A[K==k],'o%d'%k)) for k in np.unique(K)];tot=len(A);out=[]
    for cible in c['n']:
        T=[];KK=[]
        for k,o in O:
            nt=len(o.data.polygons);[o.modifiers.remove(q) for q in list(o.modifiers)];r=cible/tot
            if r<.98 and nt>24: d=o.modifiers.new('d','DECIMATE');d.ratio=max(min(1.,r*(1.3 if nt<300 else 1.)),8/nt);d.use_collapse_triangulate=True
            B,_=lit(o);T.append(B);KK.append(np.full(len(B),k))
        T,KK=np.concatenate(T),np.concatenate(KK)
        if out and len(T)>1.5*cible: T,KK=grappe(T,KK,cible)
        out.append((T,KK))
    # la planche d'images
    cote=c['cote'];ai=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);use=np.unique(K);sf={k:ai[K==k].sum() for k in use};im=lambda k:X[k]['col'] or X[k]['mr'] or X[k]['nor'];tex=sorted([k for k in use if im(k)],key=lambda k:-sf[k]);plein=sorted([k for k in use if not im(k)],key=lambda k:-sf[k]);tl={}
    if len(tex)==1 and not plein: tl[tex[0]]=cote
    else:
        for i,k in enumerate(tex): tl[k]=cote//2 if i<(3 if len(tex)<5 and len(plein)<5 else 2) else cote//4 if i<8 else cote//8
        for i,k in enumerate(plein): tl[k]=cote//8 if tex else (cote//4 if i<6 else cote//8)
        tl.update(c.get('tuiles',lambda M_,t:{})(mats,tl))
        while sum(v*v for v in tl.values())>cote*cote: g=max(tl,key=lambda k:(tl[k],-sf[k]));tl[g]//=2
    CO=np.zeros((cote,cote,3),'f4')+.35;AR=np.zeros((cote,cote,3),'f4')+np.array([1,.7,0],'f4');NO=np.zeros((cote,cote,3),'f4')+np.array([.5,.5,1],'f4');z=0;u0=cote//32;pos={};nor=False
    for k in sorted(tl,key=lambda k:-tl[k]):
        s=max(tl[k],u0);x=y=0
        for b_ in range(10): x|=((z>>(2*b_))&1)<<b_;y|=((z>>(2*b_+1))&1)<<b_
        x,y=x*u0,y*u0;pos[k]=(x,y,s);z+=(s//u0)**2;q=X[k];sa=np.asarray(Image.fromarray((np.rot90(SAL,k%4)*255).astype('u1')).resize((s,s)),'f4')/255
        if q['col']: p=pix(q['col'],s);co=p[...,:3];al=p[...,3:]*q['al']
        else: co=np.ones((s,s,3),'f4')*q['cc']*(1-c.get('sale',.10)*(1-sa))[...,None];al=np.full((s,s,1),q['al'],'f4')
        if q['mr']: ro=pix(q['mr'],s);me,ro=ro[...,2],ro[...,1]
        else: ro=np.full((s,s),q['ro'],'f4');me=np.full((s,s),q['me'],'f4')
        if q.get('mel') and c.get('fond') and re.search(c['fond'][0],mats[k].name): co=co*al+np.array(c['fond'][1],'f4')*(1-al)
        elif q.get('mel'): v=np.array([.055,.075,.085],'f4');co=co*al+v*(1-al);ro=ro*al[...,0]+.07*(1-al[...,0]);me=me*al[...,0]
        CO[y:y+s,x:x+s]=co;AR[y:y+s,x:x+s,1]=np.clip(ro,.05,1);AR[y:y+s,x:x+s,2]=me
        if q['nor'] and c.get('nor'): NO[y:y+s,x:x+s]=pix(q['nor'],s)[...,:3];nor=True
    F=[]
    for B,KK in out:
        B=B.copy();UV=B[...,6:8].copy()
        for k in np.unique(KK):
            w=KK==k;x,y,s=pos[k];q=UV[w]
            if not im(k): q=B[w][...,[0,2]]*.35+B[w][...,[1,1]]*.21
            q=q-np.floor(q.min(1,keepdims=True)+1e-4);e_=np.maximum(q.max(1,keepdims=True),1.);q=np.clip(q/e_,0,1);m=.75/s;UV[w]=(np.array([x,y])+(m+q*(1-2*m))*s)/cote
        B[...,6:8]=UV;F.append(B)
    np.savez_compressed(D+'mod/%s.npz'%nom,**{'n%d'%i:B.astype('f4') for i,B in enumerate(F)});np.savez_compressed(D+'mod/%s_img.npz'%nom,co=(CO*255).clip(0,255).astype('u1'),ar=(AR*255).clip(0,255).astype('u1'),no=(NO*255).clip(0,255).astype('u1') if nor else np.zeros(1,'u1'))
    J=json.load(open(D+'mod/pos.json')) if os.path.exists(D+'mod/pos.json') else {}
    B=F[0][...,:3].reshape(-1,3);print('==',nom,'src',n0,'vu',len(A),'->',[len(B_) for B_ in F],'taille',np.ptp(B,axis=0).round(2).tolist(),{(mats[k].name[:16] if mats[k] else '-'):pos[k] for k in tl},flush=True)
    open(D+'mod/%s.pos.json'%nom,'w').write(json.dumps({(mats[k].name if mats[k] else '-'):[int(v) for v in pos[k]] for k in tl}))
if __name__=='__main__':
    for n in(sys.argv[1:] or M):
        try: cree(n)
        except Exception as e: import traceback;traceback.print_exc(limit=3);print('RATE',n,e,flush=True)
