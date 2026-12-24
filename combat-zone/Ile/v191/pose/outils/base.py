"""Rocketbox body -> the soldier of the menus (same rest pose), with free pieces built here. Used by perso_*.py."""
import sys,os,json,math,time
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
import base6 as B6
from base6 import *
from PIL import ImageDraw,ImageFont
import scipy.ndimage as nd
V19='/tmp/claude-0/s/676820219990/scratchpad/v19/persos/'; RB='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'; FO=V19+'f/'; os.makedirs(V19+'sortie',exist_ok=True)
_s=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/f/heros_soldat.json')); NM=_s['os']; PAR=_s['par']; H0=np.array(_s['tete']); K={n:i for i,n in enumerate(NM)}; NJ=len(NM)
MB={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head'}
for s,S in(('L','Left'),('R','Right')):
    MB.update({f'{s} Clavicle':S+'Shoulder',f'{s} UpperArm':S+'Arm',f'{s} Forearm':S+'ForeArm',f'{s} Hand':S+'Hand',f'{s} Thigh':S+'UpLeg',f'{s} Calf':S+'Leg',f'{s} Foot':S+'Foot',f'{s} Toe0':S+'ToeBase'})
    for i,f in enumerate(('Thumb','Index','Middle','Ring','Pinky')):
        for j,t in enumerate(('','1','2')): MB[f'{s} Finger{i}{t}']=f'{S}Hand{f}{j+1}'
NEXT={'Hips':'Spine','Spine':'Spine1','Spine1':'Spine2','Spine2':'Neck','Neck':'Head'}
for s in('Left','Right'):
    NEXT.update({s+'Shoulder':s+'Arm',s+'Arm':s+'ForeArm',s+'ForeArm':s+'Hand',s+'Hand':s+'HandMiddle1',s+'UpLeg':s+'Leg',s+'Leg':s+'Foot',s+'Foot':s+'ToeBase'})
    for f in('Thumb','Index','Middle','Ring','Pinky'): NEXT.update({f'{s}Hand{f}1':f'{s}Hand{f}2',f'{s}Hand{f}2':f'{s}Hand{f}3'})
LI=np.array([.3,.59,.11])
def hexa(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def bruit(n,m,k,g=1):
    r=np.random.default_rng(g); f=lambda q:np.asarray(Image.fromarray((r.random((q,max(1,q*m//n)))*255).astype('u1')).resize((m,n),Image.BICUBIC)).astype(float); return (f(k)*.6+f(k*3)*.4)/255
class Corps:
    def __init__(s,nom,dossier):
        s.nom=nom; s.t0=time.time(); d=RB+dossier+'/'; n=dossier.split('/')[-1]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=d+f'Export/{n}.fbx'); arm=next(o for o in bpy.data.objects if o.type=='ARMATURE'); arm.data.pose_position='REST'; bpy.context.view_layer.update()
        J={b.name.replace('Bip01 ',''):G2(np.array(arm.matrix_world@b.head_local)) for b in arm.data.bones}; o=max((o for o in bpy.data.objects if o.type=='MESH'),key=lambda o:len(o.data.polygons)); me=o.data; me.calc_loop_triangles(); W=np.array(o.matrix_world); P=G2(np.array([v.co[:] for v in me.vertices])@W[:3,:3].T+W[:3,3]); t=np.array([x.vertices[:] for x in me.loop_triangles]); l=np.array([x.loops[:] for x in me.loop_triangles]); m=np.array([x.material_index for x in me.loop_triangles]); uv=np.array([x.uv[:] for x in me.uv_layers.active.data])
        nn=np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector',nn); nn=unit(G2(nn.reshape(-1,3)@np.linalg.inv(W[:3,:3]))); w=np.zeros((len(P),NJ)); up={b.name:(b.parent.name if b.parent else None) for b in arm.data.bones}
        for v in me.vertices:
            for g in v.groups:
                q=o.vertex_groups[g.group].name
                while q and q.replace('Bip01 ','') not in MB: q=up.get(q)
                w[v.index,K[MB[q.replace('Bip01 ','')]] if q else K['Hips']]+=g.weight
        w/=np.maximum(1e-9,w.sum(1,keepdims=True)); hd=np.array([J[next(a for a,b in MB.items() if b==x)] for x in NM]); names=[x.name for x in me.materials]; s.names=names
        fn=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]])
        if (fn*nn[l[:,0]]).sum()<0: t=t[:,::-1]; l=l[:,::-1]
        # One point for each place in the picture and each normal.
        key=np.hstack([t.reshape(-1,1),np.round(uv[l].reshape(-1,2)*8192),np.round(nn[l].reshape(-1,3)*40),np.repeat(m,3)[:,None]]).astype(int); _,a,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); F=np.asarray(inv).reshape(-1,3); vi=t.reshape(-1)[a]; li=l.reshape(-1)[a]
        s.uv=uv[li]*[1,-1]+[0,1]; s.mat=np.repeat(m,3)[a]; s.F=F; s.fm=m; s.W=w[vi]; s.P,s.N,s.X=s.pose(P[vi],nn[li],s.W,hd); s.G=[]
        T=d+'Textures/'; L=os.listdir(T); g=lambda a,b,md='RGB':next((np.asarray(Image.open(T+f).convert(md)).astype(np.float32) for f in L if a in f and b in f and f.endswith('.tga')),None); s.col=g('body','color'); s.nor=g('body','normal'); s.spe=g('body','specular')[...,0]; s.tcol=g('head','color'); s.tnor=g('head','normal'); s.tspe=g('head','specular')[...,0]; s.hcol=g('opacity','color','RGBA'); s.sens()
        print(nom,'triangles',len(F),names,'haut %.3f'%s.P[:,1].max(),'%.0f s'%(time.time()-s.t0))
    def sens(s):
        """Which way the green of the relief goes (a real relief has no curl)."""
        a=s.nor[::4,::4]/127.5-1; x,y=-a[...,0],-a[...,1]; c1=np.abs(np.gradient(x,axis=0)-np.gradient(-y,axis=1)).mean(); c2=np.abs(np.gradient(x,axis=0)-np.gradient(y,axis=1)).mean(); s.gl=c1<c2; print('  relief',('vert en haut' if s.gl else 'vert en bas'),'%.5f %.5f'%(c1,c2))
        if not s.gl: s.nor[...,1]=255-s.nor[...,1]; s.tnor[...,1]=255-s.tnor[...,1]
    def pose(s,P,N,W,hd):
        R=np.tile(np.eye(3),(NJ,1,1)); X=hd.copy()
        for i,x in enumerate(NM):
            p=PAR[i]
            if p>=0: X[i]=X[p]+R[p]@(hd[i]-hd[p])
            if x in NEXT and x not in('Hips','Spine','Spine1','Spine2','Neck'):
                j=K[NEXT[x]]; a=hd[j]-hd[i]; b=H0[j]-H0[i]
                if x.endswith('Hand'): k=lambda h:basis(h[j]-h[i],h[K[x+'Index1']]-h[K[x+'Pinky1']]); R[i]=k(H0)@k(hd).T
                elif x.endswith('Foot'): R[i]=rot(a*[1,0,1],b*[1,0,1])
                else: R[i]=rot(R[p]@a,b)@R[p]
            elif p>=0: R[i]=R[p]
        Q=np.zeros_like(P);M=np.zeros_like(N)
        for k in range(NJ): w=W[:,k:k+1]; m=w[:,0]>0; Q[m]+=w[m]*((P[m]-hd[k])@R[k].T+X[k]); M[m]+=w[m]*(N[m]@R[k].T)
        low=np.percentile(Q[:,1],.05); Q[:,1]-=low; X[:,1]-=low; mid=X[0,[0,2]].copy(); Q[:,[0,2]]-=mid; X[:,[0,2]]-=mid; return Q,unit(M),X
    # ---------- Painting with the place in space of each dot of the picture ----------
    def carte(s,mat,n=1024):
        """For each dot of the picture of a material: place in space, bone."""
        i=[k for k,x in enumerate(s.names) if mat in x][0]; F=s.F[s.fm==i]; pos=np.full((n,n,3),np.nan,np.float32); os_=np.zeros((n,n),int)-1; nr=np.zeros((n,n,3),np.float32); D=s.W.argmax(1)
        for t in F:
            x=(s.uv[t,0]%1.0001)*n; y=(s.uv[t,1]%1.0001)*n; x0,x1=int(max(0,x.min()-1)),int(min(n-1,x.max()+1)); y0,y1=int(max(0,y.min()-1)),int(min(n-1,y.max()+1)); d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-9: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); b1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/d; b2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/d; b0=1-b1-b2; m=(b0>=-.02)&(b1>=-.02)&(b2>=-.02); pos[y0:y1+1,x0:x1+1][m]=(b0[...,None]*s.P[t[0]]+b1[...,None]*s.P[t[1]]+b2[...,None]*s.P[t[2]])[m]; nr[y0:y1+1,x0:x1+1][m]=s.N[t].mean(0); os_[y0:y1+1,x0:x1+1][m]=D[t[0]]
        v=np.isnan(pos[...,0]); ix=nd.distance_transform_edt(v,return_distances=False,return_indices=True); up=lambda a:a[ix[0],ix[1]].repeat(2048//n,0).repeat(2048//n,1); s.vrai=~v.repeat(2048//n,0).repeat(2048//n,1); return up(pos),up(os_),up(nr)
    def peau(s,c):
        """Where the picture shows skin."""
        r,g,b=c[...,0],c[...,1],c[...,2]; return nd.gaussian_filter(((r>g*1.12)&(g>b*1.02)&(r>70)).astype(float),1.2)
    # ---------- Pieces ----------
    def met(s,P,N,uv,F,case,bone=None,W=None):
        """A piece: uv in 0..1 of its square of the picture."""
        if W is None: W=np.zeros((len(P),NJ)); W[:,K[bone]]=1
        s.G.append((np.asarray(P,float),np.asarray(N,float),np.asarray(uv,float),np.asarray(F,int),case,W))
    def arbre(s,sel=None):
        f=s.F if sel is None else s.F[sel[s.F].all(1)]; return BVHTree.FromPolygons(s.P.tolist(),f.tolist()),f
    def tronc(s): return s.W[:,[K[n] for n in('Hips','Spine','Spine1','Spine2','LeftUpLeg','RightUpLeg','LeftShoulder','RightShoulder','Neck')]].sum(1)>.6
    def poids(s,Q):
        from scipy.spatial import cKDTree
        d,i=cKDTree(s.P).query(Q,k=4); w=1/(d+1e-3); return (s.W[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
    def sangle(s,c,n,larg,ep,case,sel=None,seg=56,rep=6,ecart=.004,rmax=.6,u0=None,arc=(0,1)):
        """A strap round the body, in the plane through c of normal n: lies on what is there."""
        tr,_=s.arbre(s.tronc() if sel is None else sel); n=unit(np.array(n,float)); a=unit(np.cross(n,[0,0,1.]) if abs(n[2])<.9 else np.cross(n,[1.,0,0])); b=np.cross(n,a); c=np.array(c,float); R=[]; T=np.linspace(arc[0],arc[1],seg+1)*2*np.pi
        ferme=arc==(0,1)
        for t in T[:-1] if ferme else T:
            d=a*np.cos(t)+b*np.sin(t); r=[]
            for h in(-.4,0,.4):
                q=tr.ray_cast(Vector(c+d*rmax+n*h*larg),Vector(-d),rmax); r.append(rmax-q[3] if q[3] is not None else np.nan)
            R.append(r)
        R=np.array(R); 
        for j in range(3):
            v=np.isnan(R[:,j]); 
            if v.all(): R[:,j]=.12
            elif v.any(): R[v,j]=np.interp(np.where(v)[0],np.where(~v)[0],R[~v,j])
        R=nd.gaussian_filter1d(np.maximum(nd.maximum_filter1d(R,3,axis=0,mode='wrap' if ferme else 'nearest'),R.mean(1,keepdims=True)-.01),1.0,axis=0,mode='wrap' if ferme else 'nearest'); 
        if ferme: R=np.vstack([R,R[:1]])
        prof=[(-.5,0),(-.5,.8),(-.42,1),(.42,1),(.5,.8),(.5,0)]; P=[];U=[];D=[]
        for k,t in enumerate(T):
            d=a*np.cos(t)+b*np.sin(t); 
            for x,e in prof: r=np.interp(x,(-.4,0,.4),R[k])+ecart*.2+ep*e; P.append(c+d*r+n*x*larg); U.append((T[k]/(2*np.pi)*rep%1.0001 if rep==1 else abs((T[k]/(2*np.pi)*rep)%2-1),x+.5)); D.append(d)
        m=len(prof); F=[]
        for k in range(len(T)-1):
            for j in range(m-1): q=k*m+j; F+=[[q,q+1,q+m+1],[q,q+m+1,q+m]]
        P=np.array(P); s.piece(P,F,U,case,dirs=np.array(D)); return P
    def piece(s,P,F,U,case,dirs=None,bone=None,W=None):
        """Normals made here, faces turned outside (dirs), weights of the nearest body when no bone."""
        P=np.array(P,float); F=np.array(F,int); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if dirs is not None and (fn*dirs[F[:,0]]).sum()<0: F=F[:,::-1]; fn=-fn
        elif dirs is None and (fn*(P[F].mean(1)-P.mean(0))).sum()<0: F=F[:,::-1]; fn=-fn
        N=np.zeros_like(P); 
        for j in range(3): np.add.at(N,F[:,j],fn)
        # same place, same normal
        k=np.unique(np.round(P,5),axis=0,return_inverse=True)[1].reshape(-1); M=np.zeros((k.max()+1,3)); np.add.at(M,k,N); N=unit(M[k]); s.met(P,N,U,F,case,bone,W if W is not None or bone else s.poids(P))
    def bloc(s,c,taille,case,bone=None,rx=0,ry=0,rz=0,e=.35,nu=12,nv=8,W=None):
        """A box with round edges (superquadric)."""
        f=lambda x:np.sign(x)*abs(x)**e; P=[];U=[]
        for i in range(nv+1):
            v=-np.pi/2+np.pi*i/nv
            for j in range(nu*2+1): u=np.pi*2*j/(nu*2)+np.pi/4; P.append([f(np.cos(v))*f(np.cos(u)),f(np.sin(v)),f(np.cos(v))*f(np.sin(u))]); U.append([abs(j/nu%2-1),i/nv])
        P=np.array(P); P/=np.maximum(1e-9,abs(P).max(0)); P=P*np.array(taille)/2; m=nu*2+1; F=[]
        for i in range(nv):
            for j in range(nu*2): q=i*m+j; F+=[[q,q+1,q+m+1],[q,q+m+1,q+m]]
        R=axe([0,1,0],ry)@axe([1,0,0],rx)@axe([0,0,1],rz); s.piece(P@R.T+np.array(c),F,U,case,bone=bone,W=W)
    def tour(s,prof,c,ax,case,bone=None,nu=24,W=None,ech=(1,1),pli=None,ouvert=None):
        """Turned shape: prof = [(radius, height)…] round the axis ax."""
        ax=unit(np.array(ax,float)); a=unit(np.cross(ax,[0,0,1.]) if abs(ax[2])<.9 else np.cross(ax,[1.,0,0])); b=np.cross(ax,a); P=[];U=[]
        L=np.r_[0,np.cumsum([math.dist(prof[i],prof[i+1]) for i in range(len(prof)-1)])]; L/=L[-1]
        for i,(r,h) in enumerate(prof):
            for j in range(nu+1): t=2*np.pi*j/nu; P.append(np.array(c)+ax*h+a*np.cos(t)*r*ech[0]+b*np.sin(t)*r*ech[1]); U.append([j/nu,L[i]])
        m=nu+1; F=[]
        for i in range(len(prof)-1):
            for j in range(nu): q=i*m+j; F+=[[q,q+1,q+m+1],[q,q+m+1,q+m]]
        s.piece(P,F,U,case,bone=bone,W=W)
    def tuyau(s,pts,r,case,bone=None,nu=8,rep=1,W=None):
        """A cord along points."""
        p=np.array(pts,float); t=unit(np.gradient(p,axis=0)); n=unit(np.cross(t[0],[.3,.2,1.])); P=[];U=[];D=[]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; L/=L[-1]
        for i in range(len(p)):
            n=unit(n-t[i]*(n@t[i])); b=np.cross(t[i],n)
            for j in range(nu+1): u=2*np.pi*j/nu; d=n*np.cos(u)+b*np.sin(u); P.append(p[i]+d*r); D.append(d); U.append([abs((L[i]*rep)%2-1),j/nu])
        m=nu+1; F=[]
        for i in range(len(p)-1):
            for j in range(nu): q=i*m+j; F+=[[q,q+1,q+m+1],[q,q+m+1,q+m]]
        s.piece(P,F,U,case,dirs=np.array(D),bone=bone,W=W)
    # ---------- Writing ----------
    def finit(s,cases,tr=None,tpeau=None):
        """cases: name -> (picture, roughness 0..1, metal 0..1). Page a: the body. Page b: head, hair, pieces."""
        n=2048; sq={'tete':(0,0,1280),'cheveux':(1280,0,768)}; free=[(0,1280,384),(384,1280,384),(0,1664,384),(384,1664,384),(768,1280,384),(1152,1280,384),(768,1664,384),(1152,1664,384),(1280,768,256),(1536,768,256),(1792,768,256),(1280,1024,256),(1536,1024,256),(1792,1024,256),(1536,1280,256),(1792,1280,256),(1536,1536,256),(1792,1536,256),(1536,1792,256),(1792,1792,256)]
        colb=np.zeros((n,n,4),np.float32); colb[...,3]=255; colb[...,:3]=90; norb=np.zeros((n,n,3),np.float32); norb[:]=(128,128,255); rgb=np.zeros((n,n,3),np.float32); rgb[...,0]=255; rgb[...,1]=200; rs=lambda a,q:np.stack([np.asarray(Image.fromarray(a[...,i].astype(np.float32)).resize((q,q),Image.LANCZOS)) for i in range(a.shape[2])],-1) if a.ndim==3 else np.asarray(Image.fromarray(a.astype(np.float32)).resize((q,q),Image.LANCZOS))
        gross=lambda x,k=.9:np.clip(255*(k-(x/255.)*1.15),70,255); x,y,q=sq['tete']; colb[y:y+q,x:x+q,:3]=rs(s.tcol,q); norb[y:y+q,x:x+q]=rs(s.tnor,q); rgb[y:y+q,x:x+q,1]=rs(gross(s.tspe,.72) if tr is None else tr,q)
        if s.hcol is not None:
            x,y,q=sq['cheveux']; h=s.hcol; a=h[...,3]; m=a>90; ix=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); c=h[...,:3][ix[0],ix[1]]; colb[y:y+q,x:x+q,:3]=rs(c,q); colb[y:y+q,x:x+q,3]=np.clip(rs(a,q)*1.25,0,255); rgb[y:y+q,x:x+q,1]=150
        big=lambda c:np.asarray(cases[c][0]).shape[0]>256; pl={}
        for c in sorted(cases,key=lambda c:-np.asarray(cases[c][0]).shape[0]):
            k=next(i for i,f in enumerate(free) if (f[2]==384)==big(c)) if any((f[2]==384)==big(c) for f in free) else 0; x,y,q=free.pop(k); pl[c]=(x,y,q); im,ru,me=cases[c]; colb[y:y+q,x:x+q,:3]=rs(np.asarray(im).astype(np.float32),q); rgb[y:y+q,x:x+q,1]=ru*255; rgb[y:y+q,x:x+q,2]=me*255
            g=rs(np.asarray(im).astype(np.float32),q)@LI; g=nd.gaussian_filter(g,.8); dy,dx=np.gradient(g/255.); v=np.stack([-dx*2.2,dy*2.2,np.ones_like(g)],-1); norb[y:y+q,x:x+q]=(unit(v)*.5+.5)*255
        rga=np.zeros((n,n,3),np.float32); rga[...,0]=255; rga[...,1]=gross(s.spe) if not hasattr(s,'rug') else s.rug; rga[...,2]=getattr(s,'metal',0)
        sauve=lambda a,f,ql:Image.fromarray(np.clip(a,0,255).astype('u1')).save(FO+f,quality=ql,method=4,**({'exact':True} if a.shape[2]==4 else {}))
        N_=s.nom; sauve(s.col,f'heros_{N_}_a_c.webp',88);sauve(s.nor,f'heros_{N_}_a_n.webp',82);sauve(rga,f'heros_{N_}_a_r.webp',78);sauve(colb,f'heros_{N_}_b_c.webp',89);sauve(norb,f'heros_{N_}_b_n.webp',82);sauve(rgb,f'heros_{N_}_b_r.webp',78)
        # Points: page a, page b.
        im=[i for i,x in enumerate(s.names) if 'body' in x][0]; UV=np.zeros_like(s.uv); T=np.ones(len(s.P)); pa=s.mat==im; u=s.uv; wr=np.where((u>1.0005)|(u<-.0005),u%1,u); UV[pa]=np.clip(wr[pa],.0005,.9995)
        for i,x in enumerate(s.names):
            if i==im: continue
            a,b,q=sq['tete' if 'head' in x else 'cheveux']; m=s.mat==i; UV[m]=(np.array([a,b])+np.clip(wr[m],.001,.999)*q)/n
        pk=s.peau(s.col); px=lambda im_,uv:im_[np.clip((uv[:,1]*n).astype(int),0,n-1),np.clip((uv[:,0]*n).astype(int),0,n-1)]; T[pa]=1-np.clip(px(pk if not hasattr(s,'mpeau') else s.mpeau,UV[pa])*1.6-.3,0,1); hb=[i for i,x in enumerate(s.names) if 'head' in x]; m=np.isin(s.mat,hb); T[m]=0 if tpeau is None else 1-tpeau(s.P[m]); 
        P=[s.P];N=[s.N];U=[UV];W=[s.W];Tt=[T];Fa=s.F[s.fm==im];Fb=[s.F[s.fm!=im]]; at=len(s.P)
        for p,nn,uv,f,c,w in s.G: a,b,q=pl[c]; P.append(p);N.append(nn);U.append((np.array([a,b])+1.5+np.clip(uv,0,1)*(q-3))/n);W.append(w);Tt.append(np.ones(len(p)));Fb.append(f+at);at+=len(p)
        P=np.vstack(P);N=np.vstack(N);U=np.vstack(U);W=np.vstack(W);T=np.concatenate(Tt);Fb=np.vstack(Fb); o=plis(P,N,np.vstack([Fa,Fb]),n=28); top=np.argsort(-W,axis=1)[:,:4]; w4=np.take_along_axis(W,top,1); w4/=w4.sum(1,keepdims=True); blob=bytearray(); G=[]
        for f in(Fa,Fb):
            k,inv=np.unique(f,return_inverse=True); a=np.zeros(len(k),dtype=[('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('_','u1')]); a['p']=np.round(P[k]/2.5*32767);a['n']=np.round(N[k]*127);a['t']=np.round(np.clip(U[k],0,1)*65535);a['o']=np.round(o[k]*255);a['b']=top[k]; w=np.round(w4[k]*255).astype(int); w[:,0]+=255-w.sum(1); a['w']=np.clip(w,0,255); a['c']=np.round(T[k]*255)
            while len(blob)%4: blob+=b'\0'
            g={'v':len(blob),'nv':len(k)}; blob+=a.tobytes()
            while len(blob)%4: blob+=b'\0'
            big_=len(k)>65535; g.update(i=len(blob),ni=int(f.size),big=int(big_)); blob+=np.asarray(inv).reshape(-1).astype('<u4' if big_ else '<u2').tobytes(); G.append(g)
        open(FO+f'perso_heros_{N_}.bin','wb').write(blob); json.dump({'pas':a.dtype.itemsize,'g':G,'os':NM,'par':PAR,'tete':[[round(float(c),5) for c in p] for p in s.X],'trou':1},open(FO+f'heros_{N_}.json','w'))
        print('  FINI',N_,'triangles',sum(g['ni']//3 for g in G),'%.2f Mo'%(sum(os.path.getsize(FO+x) for x in os.listdir(FO) if f'heros_{N_}_' in x or f'heros_{N_}.' in x)/1e6),'%.0f s'%(time.time()-s.t0))
def teinte(col,m,c,k=1.0,sat=0,plage=(.35,1.9)):
    """The cloth of the mask takes the colour c, its folds stay. k: strength of the folds."""
    g=(col@LI); r=np.clip((g/max(1,np.median(g[m>.5])))**k,*plage)[...,None]; n=r*c; 
    if sat: n=n*(1-sat)+col*sat
    q=m[...,None]; return col*(1-q)+n*q
def uni(c,n=256,v=.12,g=1,grain=.06):
    b=bruit(n,n,6,g)[...,None]; r=np.random.default_rng(g).random((n,n,1)); return np.clip(hexa(c)*(1-v+2*v*b)*(1-grain+2*grain*r),0,255)
def tresse(c1,c2,n=256,k=9,g=1):
    """Rope: two colours that turn."""
    y,x=np.mgrid[0:n,0:n]; t=((x*k+y*3)/n)%1; m=(t<.28)[...,None]; s=(.62+.38*np.abs(np.sin(((x*k*3+y*3)/n)*np.pi)))[...,None]; return np.clip(np.where(m,hexa(c2),hexa(c1))*s*(.92+.16*bruit(n,n,40,g)[...,None]),0,255)
def toile(c,n=256,bord=None):
    """Webbing strap."""
    y,x=np.mgrid[0:n,0:n]; s=.86+.14*np.sin(x*np.pi*64/n)*np.sin(y*np.pi*32/n); a=hexa(c)*s[...,None]*(.88+.24*bruit(n,n,9,3)[...,None])
    if bord: e=((y<n*.13)|(y>n*.87))[...,None]; a=np.where(e,hexa(bord)*s[...,None],a)
    return np.clip(a,0,255)
