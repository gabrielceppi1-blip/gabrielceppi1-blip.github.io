"""monte.py <skin> : puts a person together from the wardrobe. The recipe is skins/<skin>.json (see SKINS.md). Writes corps/jeu/sortie/homme_<skin>.npz, match_<skin>_a.png, _b.png, relief, f/heros_<skin>.json: what match4.py needs to make the four levels of the game."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,numpy as np,json,time,os,hashlib,xatlas,fast_simplification as fs
from numba import njit,prange
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt,gaussian_filter,map_coordinates
from PIL import Image
C=mh.C;G=C+'garde/';JE=C+'jeu/';[os.makedirs(JE+d,exist_ok=True) for d in('sortie','f')];T0=time.time();dis=lambda *a:print('%4.0f s'%(time.time()-T0),*a,flush=True)
n1=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
# ---------- small tools ----------
@njit(cache=True)
def raster(U,F,W,H,I,B):
    for k in range(len(F)):
        a,b,c=F[k];x0,y0,x1,y1,x2,y2=U[a,0],U[a,1],U[b,0],U[b,1],U[c,0],U[c,1];d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-12: continue
        for y in range(max(0,int(min(y0,y1,y2)-.5)),min(H-1,int(max(y0,y1,y2)+.5))+1):
            for x in range(max(0,int(min(x0,x1,x2)-.5)),min(W-1,int(max(x0,x1,x2)+.5))+1):
                px,py=x+.5,y+.5;u=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/d;v=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/d
                if u>=-1e-3 and v>=-1e-3 and u+v<=1.001: I[y,x]=k;B[y,x,0]=u;B[y,x,1]=v
@njit(cache=True)
def h3(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffff)/65535.
@njit(parallel=True,cache=True)
def bruit(P,f,s,oct=1):
    o=np.zeros(len(P))
    for q in prange(len(P)):
        a=1.;t=0.;m=0.;g=f
        for c in range(oct):
            x,y,z=P[q,0]*g+31.7*c,P[q,1]*g+17.1*c,P[q,2]*g+9.3*c;i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z));x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);r=0.
            for di in(0,1):
                for dj in(0,1):
                    for dk in(0,1): r+=h3(i+di,j+dj,k+dk,s+c)*(x if di else 1-x)*(y if dj else 1-y)*(z if dk else 1-z)
            t+=a*r;m+=a;a*=.5;g*=2.03
        o[q]=t/m
    return o
def normales(P,F): x=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,k],x) for k in range(3)];return n1(N)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
HJ=dict(pelvis=.8952,spine_01=1.0154,spine_02=1.1685,spine_03=1.3212,neck_01=1.5208)
def joints_jeu(J,k):
    """our joints at the places where the skeleton of the game has them in the body: hip 6 cm lower, knee 2, head 5.5 (measured: then trunk, thighs and skull have the same lengths)"""
    J={a:np.array(b,float) for a,b in J.items()}
    for x in 'lr': a,b=J[f'thigh_{x}'].copy(),J[f'calf_{x}'].copy();J[f'thigh_{x}']=a+(b-a)*(.060*k/np.linalg.norm(b-a));c=J[f'foot_{x}'];J[f'calf_{x}']=b+(c-b)*(.020*k/np.linalg.norm(c-b))
    J['head']=J['head']-[0,.055*k,.012*k];h0,h1=J['thigh_l'][1],J['head'][1];L=['pelvis','spine_01','spine_02','spine_03','neck_01','head'];ys=[J[b][1] for b in L];zs=[J[b][2] for b in L];o=np.argsort(ys);N={}
    for b in L[:-1]: y=h0+(HJ[b]-.8952)/(1.5871-.8952)*(h1-h0);N[b]=np.array([0,y,np.interp(y,np.array(ys)[o],np.array(zs)[o])])
    J.update(N);return J
def poids_tronc(W,P,J):
    """the trunk bends by height, all layers as one piece: nothing pierces"""
    W=W.copy();i=[mh.OS.index(b) for b in('pelvis','spine_01','spine_02','spine_03')];t=W[:,i].sum(1);y=P[:,1];s1,s2,s3=(sm(y,J[b][1]-.05,J[b][1]+.05) for b in('spine_01','spine_02','spine_03'));W[:,i]=np.stack([1-s1,s1-s2*s1,s1*s2-s1*s2*s3,s1*s2*s3],1)*t[:,None];return W/W.sum(1,keepdims=True)
def ecarte(P,W,jj):
    g=W[:,[mh.OS.index(b) for b in('thigh_l','calf_l','foot_l')]].sum(1)-W[:,[mh.OS.index(b) for b in('thigh_r','calf_r','foot_r')]].sum(1);b=np.clip((jj['thigh_l'][1]-.10-P[:,1])/.05,0,1);P=P.copy();c=np.where(g>=0,1.,-1.);x=P[:,0]*c;P[:,0]=np.where(b>0,c*np.maximum(x,.009*b+x*(1-b)*(x<0)),P[:,0]);return P
def repasse(P,F,W):
    import scipy.sparse as sp
    F=np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F;e=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0);M=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(P),)*2).tocsr();M=sp.diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M;ha=W[:,[mh.OS.index(b) for b in('spine_03','clavicle_l','clavicle_r')]].sum(1);fo=np.clip(.12+ha*1.6+W[:,[mh.OS.index(b) for b in('upperarm_l','upperarm_r')]].sum(1)*.55,0,1);X=P.copy()
    for i in range(16): g=(.62 if i%2==0 else -.64);X=X+(g if g>0 else g*(1-fo*.75)[:,None])*(M@X-X)*np.maximum(fo,.35)[:,None]
    return X
# ---------- one piece: lighter mesh, its own sheet (kept: made once) ----------
T_PLAN=os.path.getmtime(C+'garde/plis.txt')
CIB=dict(chemise=30000,pantalon=30000)
def piece(nom,s):
    src=G+f'{nom}_{s}.npz';c=G+f'plan_{nom}_{s}.npz'
    if os.path.exists(c) and os.path.getmtime(c)>max(os.path.getmtime(src),T_PLAN if nom in CIB else 0): return dict(np.load(c))
    d=np.load(src);P,F,W=d['P'].astype(float),d['F'],d['W'];F=np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F;Z=d['zone'] if 'zone' in d else np.zeros(len(P),int);D=d['dur'] if 'dur' in d else np.zeros(len(P),int);Q=P;E=F
    if nom in CIB and 'P0' in d:
        J_=np.load(C+f'sortie/base_{s}.npz');jj=dict(zip(J_['os'],J_['J']));wy=jj['spine_01'][1]-.03;y=P[:,1];br=W[:,[mh.OS.index(f'{b}_{x}') for b in('upperarm','lowerarm','hand') for x in 'lr']].sum(1);t=np.clip(1-abs(y-wy)/.07,0,1)**.7*(br<.3)
        t=t*.8
        P=repasse(P*(1-t[:,None])+d['P0']*t[:,None],F,W);Q=P;P=ecarte(P,W,jj) if nom=='pantalon' else P;Q=P;np.save(G+f'lisse_{nom}_{s}.npy',P)
    if nom in CIB:  # the weights run softly along the cloth: no spike at a bent elbow or knee
        import scipy.sparse as sp;e_=np.unique(np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0);M_=sp.coo_matrix((np.ones(2*len(e_)),(np.r_[e_[:,0],e_[:,1]],np.r_[e_[:,1],e_[:,0]])),shape=(len(P),)*2).tocsr();M_=sp.diags(1/np.maximum(np.asarray(M_.sum(1)).ravel(),1))@M_
        for _ in range(45): W=.45*W+.55*(M_@W)
        W=W/W.sum(1,keepdims=True)
    if nom in CIB and len(F)>CIB[nom]*1.2: q,e=fs.simplify(P.astype('f4'),F.astype('i4'),target_count=CIB[nom],agg=3);Q,E=q.astype(float),e
    if nom=='chemise': J_=np.load(C+f'sortie/base_{s}.npz');wy=J_['J'][list(J_['os']).index('spine_01')][1];E=E[(Q[E][:,:,1]>wy-.040).any(1)];u_,i_=np.unique(E,return_inverse=True);Q=Q[u_];E=i_.reshape(-1,3)
    ix=cKDTree(P).query(Q)[1] if Q is not P else np.arange(len(P));N=normales(Q,E)
    at=xatlas.Atlas();QC=Q
    if nom in CIB: # charts from a smoothed cloth, so that folds do not cut it to pieces
        QC=Q.copy();ed=np.vstack([E[:,[0,1]],E[:,[1,2]],E[:,[2,0]]]);n=np.bincount(ed.ravel(),minlength=len(Q))
        for _ in range(25): QC=.4*QC+.6*np.stack([np.bincount(ed[:,0],QC[ed[:,1],k],len(Q))+np.bincount(ed[:,1],QC[ed[:,0],k],len(Q)) for k in range(3)],1)/n[:,None]
    at.add_mesh(QC.astype('f4'),E.astype('u4'),normales(QC,E).astype('f4'));co=xatlas.ChartOptions();co.max_cost=8. if nom in CIB else 2.5;co.normal_seam_weight=1.;po=xatlas.PackOptions();po.resolution=2048;po.padding=5;po.bilinear=True;po.create_image=False;at.generate(co,po);m,e,uv=at[0];r=dict(P=Q[m],N=N[m],F=e.astype(int),UV=uv.astype(float),W=W[ix][m],zone=Z[ix][m],dur=D[ix][m]);np.savez_compressed(c,**r);dis('plan',nom,s,len(E),'triangles',at.chart_count,'morceaux');return r
def poser(U,F,R,W,H):
    I=np.full((H,W),-1,np.int64);B=np.zeros((H,W,2),np.float32);raster(U*R,F,W,H,I,B);return I,B
def interp(A,F,I,B,m): k=F[I[m]];u,v=B[m,0:1],B[m,1:2];A=np.asarray(A,float);A=A[:,None] if A.ndim==1 else A;return A[k[:,0]]*(1-u-v)+A[k[:,1]]*u+A[k[:,2]]*v
def etale(m,*L):
    i=distance_transform_edt(~m,return_distances=False,return_indices=True);return [A[tuple(i)] for A in L]
# ---------- our own camouflage: broken bands, two sizes, and small flecks ----------
def camo(P,cols,ech=1.,gr=0):
    q=P*[1.,1.9,1.]*ech;w=np.stack([bruit(q,9.,51+gr,2),bruit(q,9.,77+gr,2),bruit(q,9.,93+gr,2)],1)-.5;q=q+w*.09;a=bruit(q,7.5,11+gr,3);b=bruit(q+3.1,9.5,23+gr,3);c=bruit(q*[1,1.5,1]+7.7,24.,37+gr,2);f=bruit(P*ech,150.,5+gr,1);col=np.tile(np.array(cols[0],float),(len(P),1))
    for t,k in((sm(a,.525,.535),1),(sm(b,.575,.585),2),(sm(c,.70,.71)*sm(f,.25,.4),3)): col=col*(1-t[:,None])+np.array(cols[k])*t[:,None]
    return col
def braises(p,c,ro,f):
    """cracks like embers: thin branching lines, bright in the middle, dark along the edges. f: {couleur, largeur, maille, force}"""
    q=p+ (np.stack([bruit(p,26.,61+i,2) for i in range(3)],1)-.5)*.05;a=np.abs(bruit(q,f.get('maille',13.),65,2)-.5);b=np.abs(bruit(q+5.,f.get('maille',13.)*1.7,66,2)-.5);w=f.get('largeur',.012);z=sm(bruit(p,7.,67,2),.40,.60);d=np.minimum(a,b*1.35)/w/np.maximum(z,.05);l=np.clip(1-d,0,1);n=np.clip(1-d/3.2,0,1)*.65;c=c*(1-n[:,None])+c*.25*n[:,None];co=np.array(f.get('couleur',(1.,.42,.06)));k=(l**.6*f.get('force',1.))[:,None];return c*(1-k)+(co*(1-l[:,None])+np.array([1.,.80,.35])*l[:,None])*k,np.where(l>.2,.35,ro)
MATIERE={0:(.92,.00030),1:(.80,.00040),2:(.56,.00010),3:(.78,.00022),4:(.36,.00005),5:(.60,.00022),6:(.16,0.)}
# ---------- the head: skin of the base (MakeHuman CC0 colour) with pores, brows, beard, cropped hair, scars, painted in its own sheet ----------
def tete(s,V,teint):
    W=np.load(C+f'sortie/base_{s}.npz')['W'];ht=W[:mh.NB,[mh.OS.index(b) for b in('head','neck_01')]].sum(1);J=mh.joints(V);ny=J['neck_01'][1]
    fi=[i for i in mh.BODY if (V[mh.BF[i]][:,1]>ny-.055).all() and ht[mh.BF[i]].min()>.12];F4=np.array([mh.BF[i] for i in fi]);T4=np.array([mh.BFT[i] for i in fi]);F=np.vstack([F4[:,[0,1,2]],F4[:,[0,2,3]]]);T=np.vstack([T4[:,[0,1,2]],T4[:,[0,2,3]]]);k=np.stack([F.ravel(),T.ravel()],1);u,i=np.unique(k,axis=0,return_inverse=True);P=V[u[:,0]];E=i.reshape(-1,3);uv=mh.BT[u[:,1]]
    N=normales(V[:mh.NB],np.vstack([F4[:,[0,1,2]],F4[:,[0,2,3]]]))[u[:,0]];import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    ed=np.vstack([T4[:,[0,k]] for k in(1,2,3)]);_,il=cc(sp.coo_matrix((np.ones(len(ed)),(ed[:,0],ed[:,1])),shape=(len(mh.BT),)*2),directed=False);lf=il[T4[:,0]];gr=np.bincount(lf).argmax();ou=lf!=gr;print('peau',int((~ou).sum()),'dedans',int(ou.sum()))
    ouf=np.r_[ou,ou]
    ey=(V[mh.CUBE['joint-l-eye']].mean(0)+V[mh.CUBE['joint-r-eye']].mean(0))/2;c=np.array([0,ey[1]-.040,J['head'][2]-.002]);k2=np.stack([E.ravel(),np.repeat((P[E].mean(1)[:,0]>0)&(P[E].mean(1)[:,2]<c[2]),3).astype(int),np.repeat(ouf,3).astype(int)],1);uu,ii=np.unique(k2,axis=0,return_inverse=True);E=ii.reshape(-1,3);v_=uu[:,0];Q=P[v_]-c;az=np.arctan2(Q[:,0],Q[:,2]);der=(uu[:,1]==1)&(az<-2.4);az=np.where(der,az+2*np.pi,az);der=(uu[:,1]==0)&(az>2.4);az=np.where(der,az-2*np.pi,az);el=np.arctan2(Q[:,1],np.hypot(Q[:,0],Q[:,2]));U_=.5+.47*np.sign(az)*(abs(az)/np.pi)**.66;V_=np.interp(el,[-1.45,-1.0,-.85,.75,1.55],[.98,.86,.78,.20,.02]);U_=np.where(uu[:,2]==1,.004+.024*uv[v_][:,0],U_);V_=np.where(uu[:,2]==1,.004+.024*uv[v_][:,1],V_)
    return dict(P=P[v_],F=E,UVs=uv[v_],UVn=np.stack([U_,V_],1),N=N[v_],W=W[u[:,0]][v_],J=J,v=u[:,0][v_])
def monter(nom):
    R=json.load(open(C+f'skins/{nom}.json'));s=R['base'];b=np.load(C+f'sortie/base_{s}.npz');V=b['V'].copy()
    if R.get('visage'): V=V+np.load(C+f"garde/visage_{R['visage']}_{s}.npy")
    J=dict(zip(b['os'],b['J']));LW,LH=4096,2048;col=np.zeros((LH,LW,3),np.float32);rel=np.zeros((LH,LW,3),np.float32);rel[...,:2]=.5;rel[...,2]=.9;pris=np.zeros((LH,LW),bool);SO=dict(P=[],N=[],F=[],T=[],W=[],part=[],ao=[]);at=0
    PCS=[dict(q) for q in R['pieces']];geo={q['nom']:piece(q['nom'],s) for q in PCS};hd=tete(s,V,R['peau'])
    # shade between the things worn: rays from each point (all the pieces together)
    from mathutils.bvhtree import BVHTree
    AP=[g['P'] for g in geo.values()]+[V[:mh.NB]];AF=[];o=0
    for g in geo.values(): AF.append(g['F']+o);o+=len(g['P'])
    AF.append(np.vstack([np.array([mh.BF[i] for i in mh.BODY])[:,[0,1,2]],np.array([mh.BF[i] for i in mh.BODY])[:,[0,2,3]]])+o);bv=BVHTree.FromPolygons(np.concatenate(AP).tolist(),np.concatenate(AF).tolist());rg=np.random.default_rng(7);DR=n1(rg.normal(size=(14,3)))
    from mathutils import Vector
    def ombre(P,N):
        a=np.zeros(len(P));DD=[Vector(d) for d in DR]
        for i in range(len(P)):
            p=Vector(P[i]+N[i]*.0035);n=N[i];h=w=0.
            for d,dd in zip(DR,DD):
                c=float(d@n);q=dd if c>0 else -dd;c=abs(c);w+=c;r=bv.ray_cast(p,q,.16);h+=c*(1 if r[0] is None else min(1,r[3]/.16)**.7)
            a[i]=h/max(w,1e-9)
        return a
    def rend(nm,g,UV,F,P,N,x0,y0,sz,q,ph=None):
        """one sheet into its place of the big picture"""
        I,B=poser(UV*[1,1],F,sz,sz,sz);m=I>=0
        if not m.any(): return
        p=interp(P,F,I,B,m);n=n1(interp(N,F,I,B,m));t=I[m];e1=P[F[:,1]]-P[F[:,0]];e2=P[F[:,2]]-P[F[:,0]];u1=UV[F[:,1]]-UV[F[:,0]];u2=UV[F[:,2]]-UV[F[:,0]];d=u1[:,0]*u2[:,1]-u2[:,0]*u1[:,1];d=np.where(abs(d)<1e-12,1e-12,d);Tg=n1((e1*u2[:,1:]-e2*u1[:,1:])/d[:,None]);Bt=n1((e2*u1[:,:1]-e1*u2[:,:1])/d[:,None]);T_=n1(Tg[t]-n*(Tg[t]*n).sum(1,keepdims=True));B_=n1(Bt[t]-n*(Bt[t]*n).sum(1,keepdims=True))  # B_: towards the bottom of the picture
        return I,B,m,p,n,T_,B_,(np.linalg.norm(e1,axis=1)/np.maximum(np.linalg.norm(u1*sz,axis=1),1e-9))[t]
    def range_(c,r,ro,m,x0,y0,sz):
        c2,r2=np.zeros((sz,sz,3)),np.zeros((sz,sz,3));c2[m]=c;r2[m]=np.c_[r,ro];c2,r2=etale(m,c2,r2);col[y0:y0+sz,x0:x0+sz]=c2;rel[y0:y0+sz,x0:x0+sz]=r2
    for q in PCS:
        g=geo[q['nom']];x0,y0,sz=q['place'];x0,y0=int(x0*LW),int(y0*LH);P,N,F,Z,D=g['P'],g['N'],g['F'],g['zone'].astype(int),g['dur'].astype(int);ao=ombre(P,N);I,B,m,p,n,T_,B_,ms=rend(q['nom'],g,g['UV'],F,P,N,x0,y0,sz,q)
        k=F[I[m]];z=Z[k[:,0]];du=D[k[:,0]];a=interp(ao,F,I,B,m)[:,0]
        # edges that stick out (worn) and hollows (dirty), from the shape itself
        ed=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);nn=np.bincount(ed.ravel(),minlength=len(P));mo=np.stack([np.bincount(ed[:,0],P[ed[:,1],c],len(P))+np.bincount(ed[:,1],P[ed[:,0],c],len(P)) for c in range(3)],1)/np.maximum(nn,1)[:,None];cv=((P-mo)*N).sum(1)/np.maximum(np.linalg.norm(P-mo,axis=1),1e-4)*np.minimum(1,np.linalg.norm(P-mo,axis=1)/.0015);cv=interp(cv,F,I,B,m)[:,0]
        nm2=np.zeros((m.sum(),2))
        if q['nom'] in CIB:  # the folds of the simulated cloth, finer than the light mesh
            h=np.load(G+f"{q['nom']}_{s}.npz");HP,HF=np.load(G+f"lisse_{q['nom']}_{s}.npy"),h['F'];HF=np.vstack([HF[:,[0,1,2]],HF[:,[0,2,3]]]);HN=normales(HP,HF);dd,ii=cKDTree(HP).query(p,k=3);w=1/(dd+1e-4);nh=n1((HN[ii]*w[:,:,None]).sum(1));e=1.05;c=(nh*n).sum(1).clip(.35,1);nm2=np.stack([(nh*T_).sum(1),-(nh*B_).sum(1)],1)/c[:,None]*e
        # fine height, in metres: weave, webbing, grain; its slope goes into the relief
        H=np.zeros((sz,sz));yy,xx=np.nonzero(m);X=xx*ms.clip(.0002,.01);Y=yy*ms.clip(.0002,.01);am=np.array([MATIERE[i][1] for i in range(7)])[du];tr=bruit(p,420.,3,2)-.5;we=np.where(np.isin(du,(0,)),.5*np.sin(X*2*np.pi/.0026)*np.sin(Y*2*np.pi/.0026)+tr*1.2,np.where(du==1,.7*np.sin(X*2*np.pi/.0034)+tr*.5,tr*1.6));hh=we*am
        hh=hh+(bruit(p,55.,9,3)-.5)*np.where(du==0,.0012,np.where(du==5,.0010,.0002))
        H[m]=hh;H,=etale(m,H);gy,gx=np.gradient(H);nm2+=np.stack([-gx[m]/ms,gy[m]/ms],1).clip(-.6,.6)
        nm2=nm2/np.sqrt(1+(nm2**2).sum(1,keepdims=True))
        # colour of each tint zone: a plain colour, or our camouflage
        TE=q.get('teintes',R['teintes']);c=np.zeros((len(p),3))
        for zz in np.unique(z):
            t=TE.get(str(zz),TE.get('0'));i=z==zz;c[i]=camo(p[i],R['camo'][t],R.get('echelle',1.),R.get('graine',0)) if isinstance(t,str) and t in R['camo'] else np.array(R['couleurs'][t] if isinstance(t,str) else t)
        if q.get('image'): im=np.asarray(Image.open(C+q['image']).convert('RGB').resize((sz,sz)))/255.;c=im[m]
        ro=np.array([MATIERE[i][0] for i in range(7)])[du]
        v=.86+.28*bruit(p,14.,41,3);c=c*v[:,None];us=sm(cv,.18,.75)*(.35+.65*bruit(p,60.,8,2))*np.where(np.isin(du,(2,4)),1.,.55);c=c*(1-us[:,None]*.45)+(c*.35+.42)*us[:,None]*.45;ro=ro-us*.10*(du!=2)+us*.05*(du==2)
        bas=np.clip(1-(p[:,1]-.02)/.42,0,1)**1.6*(.35+.65*bruit(p,22.,6,3));po=np.array(R.get('poussiere',(.46,.40,.31)));c=c*(1-bas[:,None]*.42)+po*bas[:,None]*.42;ro=ro+bas*.08
        cr=sm(-cv,.10,.6);c=c*(1-.30*cr[:,None]);c=c*(.50+.50*sm(a,.10,.85))[:,None]
        if q['nom'] in CIB: c=c*(1+.10*sm(nm2[:,1],.05,.5)-.10*sm(-nm2[:,1],.05,.5))[:,None]
        if q.get('braises'): c,ro=braises(p,c,ro,q['braises'])
        range_(np.clip(c,0,1),nm2*.5+.5,np.clip(ro,.05,1),m,x0,y0,sz);uvG=np.stack([(x0+g['UV'][:,0]*sz)/LW,(y0+g['UV'][:,1]*sz)/LH],1)
        SO['P'].append(P);SO['N'].append(N);SO['F'].append(F+at);SO['T'].append(uvG);SO['W'].append(g['W']);SO['part'].append(np.full(len(P),q['part']));SO['ao'].append(ao);at+=len(P);dis(q['nom'],len(F),'triangles')
    tete_peinte(R,s,V,hd,J,rend,range_,ombre,SO,at,LW,LH)
    for x1,y1,s1,a_,b_ in YE: col[y1:y1+s1,x1:x1+s1]=a_;rel[y1:y1+s1,x1:x1+s1]=b_
    YE.clear()
    P,N,T,W,pt=(np.concatenate(SO[k]) for k in('P','N','T','W','part'));F=np.concatenate(SO['F']);dis('TOTAL',len(F),'triangles')
    # to the axes of the game (x right, forward -z), 52 bones in the order of the menus
    heros=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/plus192/heros_soldat2.json'));NM=heros['os'];mp={'Hips':'pelvis','Spine':'spine_01','Spine1':'spine_02','Spine2':'spine_03','Neck':'neck_01','Head':'head'}
    for S_,x in(('Left','l'),('Right','r')):
        mp.update({S_+a:f'{b_}_{x}' for a,b_ in(('Shoulder','clavicle'),('Arm','upperarm'),('ForeArm','lowerarm'),('Hand','hand'),('UpLeg','thigh'),('Leg','calf'),('Foot','foot'),('ToeBase','ball'))});mp.update({f'{S_}Hand{a}{i}':f'{b_}_0{i}_{x}' for a,b_ in(('Thumb','thumb'),('Index','index'),('Middle','middle'),('Ring','ring'),('Pinky','pinky')) for i in(1,2,3)})
    od=[mh.OS.index(mp[n]) for n in NM];sg=np.array([-1,1,-1.]);k_=1. if s=='h' else 1.72/1.82;JG=joints_jeu(J,k_);souple=np.isin(pt,(0,6,8));W=np.where(souple[:,None],poids_tronc(W,P,JG),W);JJ=np.array([JG[mp[n]] for n in NM]);bas=P[:,1].min();up=np.array([0,-bas,0]);np.savez_compressed(JE+f'sortie/homme_{nom}.npz',P=(P+up)*sg,N=N*sg,T=T,W=W[:,od],part=pt,F=F,tete=(JJ+up)*sg);np.savez_compressed(JE+f'sortie/plein_{nom}.npz',P=P+up,N=N,T=T,W=W,part=pt,F=F,J=np.array([JG[o_] for o_ in mh.OS])+up)
    ci=(np.clip(col,0,1)*255+.5).astype('u1');ri=(np.clip(rel,0,1)*255+.5).astype('u1');[Image.fromarray(ci[:,i*2048:(i+1)*2048]).save(JE+f'sortie/match_{nom}_{p}.png') for i,p in enumerate('ab')];Image.fromarray(ci).save(JE+f'sortie/page_{nom}.png');Image.fromarray(ri).save(JE+f'sortie/relief_{nom}.png');h2={k:heros[k] for k in('pas','os','par','g')};h2['tete']=((JJ+up)*sg).tolist();h2['base']='homme' if s=='h' else 'femme';json.dump(h2,open(JE+f'f/heros_{nom}.json','w'));dis('FINI',nom)
def tete_peinte(R,s,V,hd,J,rend,range_,ombre,SO,at,LW,LH):
    t=R['tete'];x0,y0,sz=t['place'];x0,y0=int(x0*LW),int(y0*LH);uv=hd['UVs']*[1,1];uv=np.stack([uv[:,0],1-uv[:,1]],1);UV=hd['UVn'];P,N,F=hd['P'],hd['N'],hd['F'];I,B,m,p,n,T_,B_,ms=rend('tete',None,UV,F,P,N,x0,y0,sz,t);im=np.asarray(Image.open(mh.A+'skins/'+R['peau']['image']).convert('RGB'))/255.;src=interp(uv,F,I,B,m);c=np.stack([map_coordinates(gaussian_filter(im[...,k],.6),[src[:,1]*im.shape[0]-.5,src[:,0]*im.shape[1]-.5],order=1) for k in range(3)],1);g_=c.mean(1,keepdims=True);c=(g_+(c-g_)*R['peau'].get('sature',.80))*np.array(R['peau'].get('teinte',(1,1,1)))
    ao=ombre(P,N);a=interp(ao,F,I,B,m)[:,0];eye=[V[mh.CUBE[f'joint-{x}-eye']].mean(0) for x in 'lr'];oy=(eye[0]+eye[1])/2;q=p-oy;fr=sm(p[:,2]-J['head'][2],.0,.05)
    red=.35*np.exp(-((abs(q[:,0])-.040)/.022)**2-((q[:,1]+.045)/.022)**2)*fr*.10+.35*np.exp(-(q[:,0]/.014)**2-((q[:,1]+.045)/.016)**2)*fr*.10;c=c*(1+red[:,None]*np.array([.25,-.55,-.55]));c=c*(.86+.28*bruit(p,38.,2,3))[:,None];ta=bruit(p,24.,31,3)-.5;tb=bruit(p,55.,32,2)-.5;ro_=np.exp(-((abs(q[:,0])-.045)/.026)**2-((q[:,1]+.030)/.026)**2)*fr+np.exp(-(q[:,0]/.016)**2-((q[:,1]+.040)/.020)**2)*fr;c=c*(1+ta[:,None]*np.array([.05,-.09,-.08])+tb[:,None]*np.array([.05,.03,-.10])+ro_[:,None]*np.array([.02,-.035,-.03]));cern=np.exp(-((abs(q[:,0])-.031)/.017)**2-((q[:,1]+.016)/.007)**2)*fr;c=c*(1-cern[:,None]*np.array([.14,.17,.12]));po_=bruit(p,1100.,33,1);c=c*(1-sm(po_,.70,.95)*.13*fr)[:,None];fl=sm(bruit(p,330.,4,1),.80,.88)*.10*R['peau'].get('taches',.5);c=c*(1-fl[:,None]*np.array([.6,1,1.2]))
    pore=-(sm(bruit(p,1050.,12,1),.62,.95))*.00014*(.4+.6*fr)+(bruit(p,300.,13,2)-.5)*.00020+(bruit(p*[1,2.4,1],120.,15,2)-.5)*.0007*sm(q[:,1],.018,.034)*fr;ro=.44+.26*bruit(p,60.,14,2)-.10*np.exp(-(q[:,0]/.02)**2)*fr*(q[:,1]>-.05)
    P2=t.get('poils',{});hc=np.array(P2.get('couleur',(.10,.075,.055)));grain=bruit(p,1500.,21,1)
    CP=json.load(open(C+f'garde/crane_{s}.json'));PO=np.array(CP['poil']);BA=np.array(CP['barbe']);cr=interp(PO[hd['v']],F,I,B,m)[:,0];ba=interp(BA[hd['v']],F,I,B,m)[:,0]
    if P2.get('crane',1): k=np.clip(cr*(.72+.5*grain),0,1)*P2.get('dense',.92);c=c*(1-k[:,None])+hc*(.75+.6*bruit(p*[1,.25,1],700.,22,2))[:,None]*k[:,None];pore+=cr*(bruit(p*[1,.3,1],1300.,23,1)-.5)*.0007;ro=ro+cr*.18
    if P2.get('barbe',0): k=np.clip(ba*(.20+1.9*sm(grain,.52,.80)),0,1)*P2['barbe'];c=c*(1-k[:,None])+hc*1.1*k[:,None];ro+=ba*.10
    # brows and lashes: the CC0 cards, printed on the skin
    for f_,co_,fo in((f"eyebrows/{t.get('sourcils','eyebrow009')}/{t.get('sourcils','eyebrow009')}",hc,.95),('eyelashes/eyelashes01/eyelashes01',np.array([.05,.035,.03]),.0)):
        if not fo: continue
        d=mh.mhclo(mh.A+f_+'.mhclo');Q,_=mh.pose_mhclo(d,V,mh.W0);al=np.asarray(Image.open(mh.A+f_+'.png').convert('RGBA'))[...,3]/255.;U=np.zeros((len(Q),2))
        for a_,b_ in zip(d['F'],d['FT']): U[a_]=d['T'][b_]
        F2=np.vstack([[f[0],f[i],f[i+1]] for f in d['F'] for i in range(1,len(f)-1)]);nu=24;w=np.array([(i/nu,j/nu) for i in range(nu+1) for j in range(nu+1-i)]);S_=Q[F2[:,0]][:,None]*(1-w.sum(1))[None,:,None]+Q[F2[:,1]][:,None]*w[None,:,:1]+Q[F2[:,2]][:,None]*w[None,:,1:];SU=U[F2[:,0]][:,None]*(1-w.sum(1))[None,:,None]+U[F2[:,1]][:,None]*w[None,:,:1]+U[F2[:,2]][:,None]*w[None,:,1:];S_,SU=S_.reshape(-1,3),SU.reshape(-1,2);z=np.linalg.norm(p-oy,axis=1)<.085;dd,ii=cKDTree(S_*[1,1,.35]).query(p[z]*[1,1,.35],k=3);ww=1/(dd+1e-5);uu=(SU[ii]*ww[:,:,None]).sum(1)/ww.sum(1)[:,None];A_=map_coordinates(al,[(1-uu[:,1])*al.shape[0]-.5,uu[:,0]*al.shape[1]-.5],order=1)*sm(-dd[:,0],-.0035,-.0018)*fo;c[z]=c[z]*(1-A_[:,None])+co_*A_[:,None]
    for x_,y_,l_,an_ in t.get('cicatrices',[]): # a scar: a thin pale furrow
        u=(q[:,0]-x_)*np.cos(an_)+(q[:,1]-y_)*np.sin(an_);v=-(q[:,0]-x_)*np.sin(an_)+(q[:,1]-y_)*np.cos(an_)+.0015*np.sin(u*300);k=np.exp(-(v/.0011)**2)*sm(l_-abs(u),0,.006)*fr;c=c*(1-k[:,None]*.45)+np.array([.80,.58,.50])*k[:,None]*.45;pore-=k*.0006
    if t.get('fard'): k=np.exp(-((abs(q[:,0])-.033)/.020)**2-((q[:,1]+.028)/.008)**2)*fr*.75*(bruit(p,120.,9,2)>.35);c=c*(1-k[:,None])+np.array(t['fard'])*k[:,None]  # paint under the eyes
    H=np.zeros((sz,sz));H[m]=pore;H,=etale(m,H);gy,gx=np.gradient(H);r=np.stack([-gx[m]/ms,gy[m]/ms],1).clip(-.5,.5);r=r/np.sqrt(1+(r**2).sum(1,keepdims=True));c=c*(.78+.22*sm(a,.05,.7))[:,None]*np.array(R['peau'].get('gain',.86));c,ro=braises(p,c,ro,R['peau']['braises']) if R['peau'].get('braises') else (c,ro);range_(np.clip(c,0,1),r*.5+.5,np.clip(ro,.2,1),m,x0,y0,sz)
    def met(P,N,F,U,W,part): SO['P'].append(P);SO['N'].append(N);SO['F'].append(F+met.at);SO['T'].append(U);SO['W'].append(W);SO['part'].append(np.full(len(P),part));SO['ao'].append(np.ones(len(P)));met.at+=len(P)
    met.at=at;met(P,N,F,np.stack([(x0+UV[:,0]*sz)/LW,(y0+UV[:,1]*sz)/LH],1),hd['W'],8)
    # eyes: the CC0 globe with its picture, in a small square
    d=mh.mhclo(mh.A+'eyes/high-poly/high-poly.mhclo');Q,W_=mh.pose_mhclo(d,V,mh.W0);x1,y1,s1=t['yeux'];x1,y1=int(x1*LW),int(y1*LH);ey=np.asarray(Image.open(mh.A+f"eyes/materials/{t.get('iris','brown')}_eye.png").convert('RGB').resize((s1,s1)))/255.
    k=[];Fq=[]
    for a_,b_ in zip(d['F'],d['FT']):
        for i in range(1,len(a_)-1): Fq.append([len(k),len(k)+1,len(k)+2]);k+=[(a_[0],b_[0]),(a_[i],b_[i]),(a_[i+1],b_[i+1])]
    ea=np.asarray(Image.open(mh.A+f"eyes/materials/{t.get('iris','brown')}_eye.png").convert('RGBA'))[...,3]/255.;kk=np.array(k);tu=d['T'][kk[:,1]].reshape(-1,3,2).mean(1);ok=map_coordinates(ea,[(1-tu[:,1])*ea.shape[0]-.5,tu[:,0]*ea.shape[1]-.5],order=1)>.5;Fq=[f for f,o_ in zip(Fq,ok) if o_]
    k=np.array(k);uq,iv=np.unique(k,axis=0,return_inverse=True);Fq=iv.reshape(-1)[np.array(Fq)];Pq=Q[uq[:,0]];Nq=normales(Q,np.array([[f[0],f[i],f[i+1]] for f in d['F'] for i in range(1,len(f)-1)]))[uq[:,0]];Uq=np.stack([d['T'][uq[:,1]][:,0],1-d['T'][uq[:,1]][:,1]],1);g_=ey.mean(-1,keepdims=True);col_,rel_=(g_+(ey-g_)*.62)*.74,np.dstack([np.full((s1,s1),.5),np.full((s1,s1),.5),np.full((s1,s1),.055)]);lu=ey.mean(-1);yy_,xx_=np.mgrid[0:s1,0:s1]/s1;ir=[(.70,.285),(.30,.715)];som=np.ones((s1,s1));[som.__imul__(1-.55*np.clip((cy_-.055-yy_)/.10,0,1)*(np.hypot(xx_-cx_,yy_-cy_)<.30)) for cx_,cy_ in ir];col_=col_*som[...,None];YE.append((x1,y1,s1,col_,rel_));Wh=np.zeros((len(Pq),len(mh.OS)));Wh[:,mh.OS.index('head')]=1;met(Pq,Nq,Fq,np.stack([(x1+Uq[:,0]*s1)/LW,(y1+Uq[:,1]*s1)/LH],1),Wh,9);dis('tete',len(F),'triangles')
YE=[]
if __name__=='__main__': import bpy;[monter(n) for n in sys.argv[1:]]
