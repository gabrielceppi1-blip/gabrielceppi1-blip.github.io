"""What all the bodies share: axes, skeleton, closed volume, weights, back to the common rest pose, levels of detail, packing."""
import bpy,bmesh,math,json,struct,io,os,sys
import numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from PIL import Image,ImageFilter
import scipy.ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]; I={n:i for i,n in enumerate(B)}; NB=22
_d=np.load('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/sortie/bouge.npz'); _n=[str(x) for x in _d['walk_neutral/n']]; RP=np.array([_d['rest/p'][_n.index(b)] for b in B]); FT={s:{k:_d['rest/p'][_n.index(f'{s} Finger{k}')] for k in '0124'} for s in 'LR'}
CHILD={'Pelvis':'Spine','Spine':'Spine1','Spine1':'Spine2','Spine2':'Neck','Neck':'Head'}
for s in 'LR': CHILD.update({f'{s} Clavicle':f'{s} UpperArm',f'{s} UpperArm':f'{s} Forearm',f'{s} Forearm':f'{s} Hand',f'{s} Thigh':f'{s} Calf',f'{s} Calf':f'{s} Foot',f'{s} Foot':f'{s} Toe0'})
UPPER=np.array([n in('Spine1','Spine2','Neck','Head') or any(k in n for k in('Clav','Arm','arm','Hand')) for n in B])
G2=lambda a:np.stack([-a[...,0],a[...,2],a[...,1]],-1)  # Blender -> game: x right, y up, forward -z
unit=lambda v:v/np.maximum(1e-12,np.linalg.norm(v,axis=-1,keepdims=True))
def rot(a,b):
    a,b=unit(np.asarray(a,float)),unit(np.asarray(b,float)); v=np.cross(a,b); c=a@b
    if c<-.9999: q=unit(np.cross(a,[1,0,.01])); return 2*np.outer(q,q)-np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def axe(ax,t):
    ax=unit(np.asarray(ax,float)); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def basis(d,w): d=unit(np.asarray(d,float)); z=unit(np.cross(d,w)); return np.stack([d,np.cross(z,d),z],1)
# ---------- Reading ----------
def glb(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); off=20+n+8
    def im(t):
        if t is None: return None
        v=j['bufferViews'][j['images'][j['textures'][t['index']]['source']]['bufferView']]; o=off+v.get('byteOffset',0); return Image.open(io.BytesIO(b[o:o+v['byteLength']]))
    R={}
    for m in j['materials']:
        p=m.get('pbrMetallicRoughness',{}); sg=m.get('extensions',{}).get('KHR_materials_pbrSpecularGlossiness',{}); R[m['name']]=dict(c=im(sg.get('diffuseTexture') or p.get('baseColorTexture')),fc=(sg.get('diffuseFactor') or p.get('baseColorFactor') or [1,1,1,1]),n=im(m.get('normalTexture')),r=im(p.get('metallicRoughnessTexture')),g=im(sg.get('specularGlossinessTexture')),fr=p.get('roughnessFactor',1),alpha=m.get('alphaMode','OPAQUE'))
    return R
def lis(f,drop=(),keep=None):
    """All the meshes at rest, in game axes: P, N(corner), UV(corner), F, material of each face; and the bones."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); arm=[a for a in bpy.data.objects if a.type=='ARMATURE']; J={}
    for a in arm:
        a.data.pose_position='REST'
        for b in a.data.bones:
            q=G2(np.array(a.matrix_world@b.head_local))
            if b.name not in J or np.linalg.norm(q)>np.linalg.norm(J[b.name]): J[b.name]=q
    bpy.context.view_layer.update(); P=[];N=[];U=[];F=[];M=[];names=[];at=0
    for o in [o for o in bpy.data.objects if o.type=='MESH' and 'Icosphere' not in o.name]:
        mt=o.data.materials[0].name if o.data.materials else ''
        if any(d in mt or d==o.name for d in drop) or (keep and not any(k in mt for k in keep)): continue
        me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); W=np.array(o.matrix_world); nv=len(me.vertices)
        co=np.empty(nv*3); me.vertices.foreach_get('co',co); co=G2(co.reshape(-1,3)@W[:3,:3].T+W[:3,3]); t=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',t); l=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',l)
        nn=np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector',nn); nn=unit(G2(nn.reshape(-1,3)@np.linalg.inv(W[:3,:3]))); uv=np.zeros(len(me.loops)*2)
        if me.uv_layers.active: me.uv_layers.active.data.foreach_get('uv',uv)
        t=t.reshape(-1,3); l=l.reshape(-1,3); fn=np.cross(co[t[:,1]]-co[t[:,0]],co[t[:,2]]-co[t[:,0]])
        if (fn*nn[l[:,0]]).sum()<0: t=t[:,::-1]; l=l[:,::-1]
        if mt not in names: names.append(mt)
        P.append(co);N.append(nn[l]);U.append(uv.reshape(-1,2)[l]);F.append(t+at);M.append(np.full(len(t),names.index(mt))); at+=nv
    P=np.vstack(P);N=np.vstack(N);U=np.vstack(U);F=np.vstack(F);M=np.concatenate(M); print('lu',f.split('/')[-2],len(F),'triangles',names,P.min(0).round(2),P.max(0).round(2)); return P,N,U,F,M,names,J
# ---------- A closed volume round everything ----------
def volume(P,F,h,ferme=2,flou=.8):
    """Closed surface (quads -> triangles) of whatever is there: open cloth, hair, holes. h: size of a cell."""
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; e=np.maximum(np.linalg.norm(b-a,axis=1),np.maximum(np.linalg.norm(c-a,axis=1),np.linalg.norm(c-b,axis=1))); n=np.maximum(1,np.ceil(e/(h*.7)).astype(int)); lo=P.min(0)-h*(ferme+4); dim=np.ceil((P.max(0)-lo)/h).astype(int)+ferme+5; g=np.zeros(dim,bool)
    for k in np.unique(n):
        q=n==k; w=np.array([(i/k,j/k) for i in range(k+1) for j in range(k+1-i)]); 
        for s in range(0,q.sum(),20000):
            A,Bb,Cc=a[q][s:s+20000],b[q][s:s+20000],c[q][s:s+20000]; p=A[:,None]+(Bb-A)[:,None]*w[None,:,:1]+(Cc-A)[:,None]*w[None,:,1:]; i=np.floor((p.reshape(-1,3)-lo)/h).astype(int); g[i[:,0],i[:,1],i[:,2]]=True
    s=nd.generate_binary_structure(3,1); g=nd.binary_dilation(g,s,ferme); g=nd.binary_fill_holes(g)
    for ax in range(3):  # what is open on one side only
        for i in range(g.shape[ax]): sl=[slice(None)]*3; sl[ax]=i; g[tuple(sl)]=nd.binary_fill_holes(g[tuple(sl)]) if ferme>2 else g[tuple(sl)]
    g=nd.binary_erosion(g,s,ferme); L,k=nd.label(g)
    if k>1: z=np.bincount(L.ravel()); z[0]=0; g=(z>.02*z.max())[L]
    f=nd.gaussian_filter(g.astype(np.float32),flou)-.5
    # Surface nets.
    s0=f>0; X,Y,Z=[x-1 for x in f.shape]; cn=[(i,j,k) for i in(0,1) for j in(0,1) for k in(0,1)]; S=np.stack([s0[i:X+i,j:Y+j,k:Z+k] for i,j,k in cn]); act=S.any(0)&~S.all(0); idx=-np.ones(act.shape,int); idx[act]=np.arange(act.sum()); cc=np.argwhere(act); V=np.zeros((len(cc),3)); W=np.zeros(len(cc)); val=lambda o:f[cc[:,0]+o[0],cc[:,1]+o[1],cc[:,2]+o[2]]
    for u in cn:
        for ax in range(3):
            if u[ax]: continue
            v=list(u); v[ax]=1; fa,fb=val(u),val(v); m=(fa>0)!=(fb>0); t=np.where(m,fa/np.where(m,fa-fb,1),0); p=np.array(u,float)+0*V; p[:,ax]+=t; V+=p*m[:,None]; W+=m
    V=(cc+V/W[:,None]+.5)*h+lo; T=[]
    for ax in range(3):
        o1,o2=[(ax+1)%3,(ax+2)%3]; sl=[slice(1,-1)]*3; sl[ax]=slice(0,-1); sh=[slice(1,-1)]*3; sh[ax]=slice(1,None); a0,a1=s0[tuple(sl)],s0[tuple(sh)]; q=np.argwhere(a0!=a1); fl=a0[tuple(q.T)]; q=q+1; q[:,ax]-=1
        def cell(i,j): c=q.copy(); c[:,o1]-=i; c[:,o2]-=j; return idx[c[:,0],c[:,1],c[:,2]]
        w=np.stack([cell(1,1),cell(0,1),cell(0,0),cell(1,0)],1); ok=(w>=0).all(1); w=w[ok]; fl=fl[ok]; w=np.where(fl[:,None],w,w[:,::-1]); T+=[w[:,[0,1,2]],w[:,[0,2,3]]]
    return V,np.vstack(T)
def maille(V,F,name='m',uv=None):
    me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],F.tolist()); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if uv is not None: l=me.uv_layers.new(); l.data.foreach_set('uv',uv.reshape(-1).astype(np.float32))
    return o
# ---------- Weights: heat of the bones through the closed volume ----------
def poids(P,F,X,h=.017,bouts=None,ferme=2):
    """Four weights for each point, from joints X (22x3)."""
    bpy.ops.wm.read_factory_settings(use_empty=True); S_=60/np.ptp(P[:,1]); P=P*S_; X=X*S_; h=h*S_; bouts={k:np.asarray(v)*S_ for k,v in (bouts or {}).items()}; V,T=volume(P,F,h,ferme); print('  volume',len(V)); o=maille(V,T); d=bpy.data.armatures.new('a'); a=bpy.data.objects.new('a',d); bpy.context.scene.collection.objects.link(a); bpy.context.view_layer.objects.active=a; a.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    E=dict(bouts or {}); hd=P[P[:,1]>X[I['Head'],1]]; E.setdefault('Head',[X[I['Head'],0],P[:,1].max()-1,X[I['Head'],2]])
    for s in 'LR': E.setdefault(s+' Hand',X[I[s+' Hand']]+unit(X[I[s+' Hand']]-X[I[s+' Forearm']])*4.4); E.setdefault(s+' Toe0',X[I[s+' Toe0']]+np.array([0,0,-2.4]))
    for n in B: b=d.edit_bones.new(n); b.head=Vector(X[I[n]]); b.tail=Vector(E[n] if n in E else X[I[CHILD[n]]])
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); a.select_set(True); bpy.context.view_layer.objects.active=a; bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    W=np.zeros((len(V),NB)); g={x.index:I[x.name] for x in o.vertex_groups if x.name in I}
    for v in o.data.vertices:
        for q in v.groups:
            if q.group in g: W[v.index,g[q.group]]=q.weight
    bad=W.sum(1)<1e-4; print('  sans poids',int(bad.sum()),'/',len(V))
    if bad.any():
        for i in np.where(bad)[0]:
            p=V[i]; b=min(range(NB),key=lambda k:_seg(p,X,k,E)); W[i,b]=1
    W/=W.sum(1,keepdims=True); tr=BVHTree.FromPolygons(V.tolist(),T.tolist()); O=np.zeros((len(P),NB)); seen={}
    for i,p in enumerate(P):
        k=tuple(np.round(p,2))
        if k not in seen:
            q,_,t,_=tr.find_nearest(Vector(p)); t=T[t]; A,Bb,Cc=V[t]; v0,v1,v2=Bb-A,Cc-A,np.array(q)-A; d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1; dn=d00*d11-d01*d01 or 1e-12; v=(d11*d20-d01*d21)/dn; w=(d00*d21-d01*d20)/dn; w3=np.clip([1-v-w,v,w],0,1); seen[k]=(W[t]*w3[:,None]).sum(0)/w3.sum()
        O[i]=seen[k]
    # Each trouser leg follows its own leg only.
    H=np.ptp(P[:,1]); y1=min(X[I['L Thigh'],1],X[I['R Thigh'],1])-.020*H; k=np.clip((y1-P[:,1])/(.055*H),0,1)
    for s,o,g in(('L','R',-1),('R','L',1)):
        m=np.where((P[:,0]*g>0)&(k>0))[0]
        for n in('Thigh','Calf','Foot','Toe0'): q=O[m,I[f'{o} {n}']]*k[m]; O[m,I[f'{o} {n}']]-=q; O[m,I[f'{s} {n}']]+=q
    return O/np.maximum(1e-9,O.sum(1,keepdims=True))
def _seg(p,X,k,E):
    n=B[k]; a=X[k]; b=np.asarray(E[n] if n in E else X[I[CHILD[n]]]); d=b-a; t=min(1,max(0,(p-a)@d/(d@d+1e-9))); return np.linalg.norm(p-a-d*t)
# ---------- Back to the common rest pose ----------
def repos(P,N3,F,W,X,main=None,bloc=False,st=(.7,1.35),pied=False):
    """main: {'L': (fingers, index side), 'R': …} directions of the hands as they are. Returns the points and the corner normals at the common rest."""
    ln=lambda Q:np.linalg.norm(Q[I['Neck']]-Q[I['Pelvis']])+np.linalg.norm(Q[I['L Thigh']]-Q[I['L Calf']])+np.linalg.norm(Q[I['L Calf']]-Q[I['L Foot']]); k=ln(RP)/ln(X); A=np.zeros((NB,3,3)); O=np.zeros((NB,3)); R=np.zeros((NB,3,3))
    for n in B:
        i=I[n]; Rm=np.eye(3); Z=np.eye(3)
        if n in CHILD and n!='Pelvis': j=I[CHILD[n]]; a=(X[j]-X[i])*k; b=RP[j]-RP[i]; Rm=rot(a,b); d=unit(a); Z=np.eye(3)+(min(st[1],max(st[0],np.linalg.norm(b)/np.linalg.norm(a)))-1)*np.outer(d,d)
        if 'Hand' in n and main: s=n[0]; Rm=basis(FT[s]['2']-RP[i],FT[s]['1']-FT[s]['4'])@basis(*main[s]).T
        elif 'Hand' in n: Rm=R[I[n[0]+' Forearm']]
        if 'Toe' in n: Rm=R[I[n[0]+' Foot']]
        if 'Foot' in n: q=[1,1,1] if pied else [1,0,1]; a=(X[I[CHILD[n]]]-X[i])*q; b=(RP[I[CHILD[n]]]-RP[i])*q; Rm=rot(a,b); Z=np.eye(3)
        if bloc and n in('Spine','Spine1','Spine2','Neck','Head'): A[i]=A[0]; O[i]=O[0]; R[i]=R[0]; continue
        R[i]=Rm; A[i]=Rm@Z*k; O[i]=RP[i]-A[i]@X[i]
        if bloc and any(q in n for q in('Clavicle','Arm','arm','Hand')): u=I[n[0]+' UpperArm']; O[i]+=(A[0]@X[u]+O[0]-RP[u])*.8
    Q=np.einsum('nb,bij,nj->ni',W,A,P)+W@O; inv=np.linalg.inv(A).transpose(0,2,1); w=W[F.reshape(-1)]; M=unit(np.einsum('nb,bij,nj->ni',w,inv,N3.reshape(-1,3))).reshape(N3.shape); low=np.percentile(Q[:,1],.05); print('  echelle %.3f, bas %.3f'%(k,low),Q.min(0).round(3),Q.max(0).round(3)); Q[:,1]-=low; return Q,M
def griffes(P,W,degres=(24,34,30),ecart=.0):
    """Fingers half closed, like claws."""
    for s in 'LR':
        h=RP[I[s+' Hand']]; d=unit(FT[s]['2']-h); t=FT[s]['1']-FT[s]['4']; t=unit(t-d*(t@d)); p=np.cross(d,t)*(1 if s=='L' else -1); m=W[:,I[s+' Hand']]>.4; q=P[m]-h; S=q@d; K=np.linalg.norm(FT[s]['2']-h)
        for a,dg in zip((K,K+.036,K+.060),degres):
            n=(abs(S-a)<.012)&(S>K-.02); c=np.median((q@p)[n]) if n.sum()>4 else 0; j=d*a+p*c; ax=np.cross(d,p); f=S>a; Rm=axe(ax,math.radians(dg)); u=np.clip((S-a+.006)/.012,0,1)[:,None]; q=np.where(f[:,None]|(u>0),q*(1-u)+((q-j)@Rm.T+j)*u,q)
        P[m]=q+h
    return P
# ---------- Shade of the hollows ----------
def plis(P,N,F,n=34,far=.30):
    tree=BVHTree.FromPolygons(P.tolist(),F.tolist()); q=np.random.default_rng(3).normal(size=(n,3)); q=unit(q); seen={}; o=np.ones(len(P))
    for i in range(len(P)):
        k=(*np.round(P[i],3),*np.round(N[i]*2,0))
        if k not in seen:
            d=unit(q+N[i]*1.02); s=Vector(P[i]+N[i]*.006); h=0
            for e in d:
                x=tree.ray_cast(s,Vector(e),far)[3]
                if x is not None: h+=1-x/far*.75
            seen[k]=1-h/n
        o[i]=seen[k]
    return np.clip(o*1.14,.12,1)
# ---------- Packing: 20 bytes a point ----------
class Paquet:
    def __init__(s): s.b=bytearray()
    def met(s,P,N,T,Wt,F,ao,mat,couleur=None):
        """T: place in the picture, or colour (n,4 in 0..255) when couleur. mat: 0 cloth, 1 skin."""
        n=len(P); a=np.zeros(n,dtype=[('p','<i2',3),('u','u1'),('o','u1'),('n','i1',4),('t','u1',4),('b','u1',2),('w','u1',2)]); o=np.argsort(-Wt,axis=1)[:,:2]; w=np.take_along_axis(Wt,o,1); t=np.maximum(1e-9,w.sum(1)); a['p']=np.round(np.clip(P/2.5,-1,1)*32767); a['n'][:,:3]=np.round(N*127); a['n'][:,3]=np.round(np.clip(mat,0,1)*127)
        a['b']=o; w0=np.round(w[:,0]/t*255); a['w'][:,0]=w0; a['w'][:,1]=255-w0; a['u']=np.round(np.clip(Wt[:,UPPER].sum(1),0,1)*255); a['o']=np.round(ao*255); a['t']=np.round(np.clip(T,0,255)) if couleur else np.round(np.clip(T,0,1)*65535).astype('<u2').view('u1').reshape(-1,4)
        while len(s.b)%4: s.b+=b'\0'
        r={'v':len(s.b),'nv':n,'i':0,'ni':int(F.size)}; s.b+=a.tobytes()
        while len(s.b)%4: s.b+=b'\0'
        r['i']=len(s.b); big=n>65535
        if big: r['big']=1
        s.b+=F.astype('<u4' if big else '<u2').tobytes()
        if couleur: r['teint']=1
        return r
def reduit(P,F,UV,W,n,angle=.95,soude=1e-4,garde=None):
    """Joined, lighter: points, corner normals, places in the picture, weights. The seams of the picture stay closed."""
    bpy.ops.wm.read_factory_settings(use_empty=True); o=maille(P,F,uv=UV); gs=[o.vertex_groups.new(name=str(i)) for i in range(NB)]
    top=np.argsort(-W,axis=1)[:,:4]
    for i in range(NB):
        for v in np.where((top==i).any(1)&(W[:,i]>.01))[0]: gs[i].add([int(v)],float(W[v,i]),'REPLACE')
    me=o.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=soude); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6); bm.to_mesh(me); bm.free()
    if len(me.polygons)>n: m=o.modifiers.new('d','DECIMATE'); m.ratio=n/len(me.polygons); m.use_collapse_triangulate=True
    d=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d.shade_smooth(); d.set_sharp_from_angle(angle=angle); d.calc_loop_triangles(); cn=np.empty(len(d.loops)*3); d.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3); uv=np.empty(len(d.loops)*2); d.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2); co=np.empty(len(d.vertices)*3); d.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    t=np.empty(len(d.loop_triangles)*3,int); d.loop_triangles.foreach_get('vertices',t); l=np.empty(len(t),int); d.loop_triangles.foreach_get('loops',l); ww=np.zeros((len(co),NB))
    for v in d.vertices:
        for g in v.groups: ww[v.index,g.group]=g.weight
    ww/=np.maximum(1e-9,ww.sum(1,keepdims=True)); key=np.hstack([t[:,None],np.round(uv[l]*4096),np.round(cn[l]*11)]).astype(int); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); return co[t[first]],cn[l[first]],uv[l[first]],ww[t[first]],np.asarray(inv).reshape(-1,3)
def loin(P,F,UV,W,mat,img,n,h=.011,ferme=2,flou=.7,vol=None):
    """Far away: a closed skin with the colour of what is under it. No hole is possible."""
    V,T=volume(*(vol or (P,F)),h,ferme,flou); bpy.ops.wm.read_factory_settings(use_empty=True); o=maille(V,T); me=o.data; m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,n/len(T)); m.use_collapse_triangulate=True; d=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d.shade_smooth(); d.calc_loop_triangles(); Q=np.array([v.co[:] for v in d.vertices]); f=np.array([x.vertices[:] for x in d.loop_triangles]); N=np.array([v.normal[:] for v in d.vertices])
    tr=BVHTree.FromPolygons(P.tolist(),F.tolist()); im=np.asarray(img.convert('RGB').resize((160,160),Image.BOX)).astype(float); C=np.zeros((len(Q),4)); ww=np.zeros((len(Q),NB)); mm=np.zeros(len(Q))
    ed=np.linalg.norm(Q[f[:,1]]-Q[f[:,0]],axis=1).mean()*.3; jit=np.random.default_rng(2).normal(size=(9,3))*ed; jit[0]=0
    for i,p in enumerate(Q):
        c=0;w=0;x=0;k=0
        for j in jit:
            q,_,t,_=tr.find_nearest(Vector(p+j-N[i]*0)); A,Bb,Cc=P[F[t]]; v0,v1,v2=Bb-A,Cc-A,np.array(q)-A; d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1; dn=d00*d11-d01*d01
            if abs(dn)<1e-16: b=np.array([1,0,0.])
            else: b1=(d11*d20-d01*d21)/dn; b2=(d00*d21-d01*d20)/dn; b=np.clip([1-b1-b2,b1,b2],0,1); b/=b.sum()
            u=(UV[t]*b[:,None]).sum(0); c=c+im[min(159,max(0,int(u[1]*160))),min(159,max(0,int(u[0]*160)))]; w=w+(W[F[t]]*b[:,None]).sum(0); x+=mat[F[t][0]]; k+=1
        C[i,:3]=c/k; ww[i]=w/k; mm[i]=x/k
    C[:,3]=200; return Q,N,C,ww,f,mm
