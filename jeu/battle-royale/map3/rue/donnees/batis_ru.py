"""batis_ru.py [noms] : la rue d'essai. Vraies facades gratuites (mod/*.npz, faits par outils/extrait.py) + dedans, breche, decals, trois niveaux -> pret/entrepot_vt_r1..r7 et pret/vt_kit_ru (accessoires). Facade vers -y, z=0 au trottoir."""
import bpy,sys,os,json,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/pylib')
import numpy as np,shapely as sh
import lib_vt as LV
from lib_vt import *
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/'
MT={}
for f in os.listdir(D+'mod'):
    if f.startswith('mats_'): MT.update(json.load(open(D+'mod/'+f)))
G_='ind_signes_ru';MR={G_:dict(couleur='vt_ru_guerre_col.webp',rugosite=.95,metal=0.,verre=False),'ind_ru_loin':dict(couleur='vt_ru_loin_col.webp',rugosite=.9,metal=0.,verre=False)}
def nm(c): return 'ind_grille_ru' if c=='masq' else 'ind_ru_'+c
for c,q in MT.items():
    MR[nm(c)]={**dict(couleur=q.get('col','vt_ru_toit_col.webp'),rugosite=.9,metal=0.,verre=False),**({'relief':q['nor']} if 'nor' in q else {}),**({'rugosite_metal':q['arm']} if 'arm' in q and c!='masq' else {})}
for c in('brique','briquec'): MR['ind_ru_'+c]=dict(couleur='vt_ru_%s_col.webp'%c,relief='tf_brique_nor.webp',rugosite_metal='tf_brique_arm.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_ru_'+c]=COTE['ind_tf_brique']
for c in('pvert','pcreme','pgris'): MR['ind_ru_'+c]=dict(couleur='vt_ru_%s_col.webp'%c,rugosite=.95,metal=0.,verre=False);COTE['ind_ru_'+c]=3.2
MR['ind_ru_gravats']=dict(couleur='vt_ru_gravats_col.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_ru_gravats']=2.6
PVE,PCR,PGR,GRV='ind_ru_pvert','ind_ru_pcreme','ind_ru_pgris','ind_ru_gravats'
for c in('lampe','sacs','sacs2','herisson','bloc','pickup1','voiture3','camionnette3'): MR['ind_ru_'+c]=dict(couleur='vt_ru_%s_col.webp'%c,rugosite=.9,metal=0.,verre=False)
base.SANS=tuple(base.SANS)+(G_,'ind_grille_ru');MATV.update(MR)
# ---------- triangles [n,3,8] ----------
def plan(T,n,d):
    """cuts triangles by the plane n.p = d: (below, above)"""
    n=np.array(n,float);h=T[...,:3]@n-d;a=(h<=1e-6).all(1);b=(h>=-1e-6).all(1)&~a;m=~a&~b;B_,H_=[T[a]],[T[b]];BB_,HH_=[],[]
    for t,k in zip(T[m],h[m]):
        for s,O in((-1,BB_),(1,HH_)):
            P=[]
            for i in range(3):
                j=(i+1)%3
                if k[i]*s>=0: P.append(t[i])
                if k[i]*k[j]<0: P.append(t[i]+(t[j]-t[i])*(k[i]/(k[i]-k[j])))
            O+=[(P[0],P[i],P[i+1]) for i in range(1,len(P)-1)]
    if BB_: B_.append(np.array(BB_))
    if HH_: H_.append(np.array(HH_))
    return np.concatenate(B_),np.concatenate(H_)
def nrm(T): n=np.cross(T[:,1,:3]-T[:,0,:3],T[:,2,:3]-T[:,0,:3]);l=np.linalg.norm(n,axis=1);return n/(l[:,None]+1e-12),l/2
def trou_toit(M,x0,x1,y0,y1,z0,z1):
    for k,T in M.items():
        r,ar=nrm(T);w=(abs(r[:,2])>.7)&(T[...,2].min(1)>z0)&(T[...,2].max(1)<z1);R_=T[w];G=[T[~w]]
        for n,d in(((1,0,0),x0),((-1,0,0),-x1),((0,1,0),y0),((0,-1,0),-y1)): a,R_=plan(R_,n,d);G.append(a)
        M[k]=np.concatenate(G)
def fond(T,ang=.03):
    """glues again the flat pieces that the cutting left: same plane, same picture"""
    import bmesh
    bm=bmesh.new();uv=bm.loops.layers.uv.new();P=np.round(T[...,:3].reshape(-1,3),4);u,i=np.unique(P,axis=0,return_inverse=True);V=[bm.verts.new(p) for p in u];i=i.reshape(-1,3)
    for t,k in zip(T,i):
        if len(set(k))<3: continue
        try: fa=bm.faces.new([V[j] for j in k])
        except ValueError: continue
        for l,q in zip(fa.loops,t): l[uv].uv=q[6:8]
    bm.normal_update();bmesh.ops.dissolve_limit(bm,angle_limit=ang,use_dissolve_boundaries=False,verts=bm.verts[:],edges=bm.edges[:],delimit={'UV','NORMAL'})
    # points left in the middle of a straight edge
    W=[v for v in bm.verts if len(v.link_edges)==2 and abs((v.link_edges[0].other_vert(v).co-v.co).normalized().dot((v.link_edges[1].other_vert(v).co-v.co).normalized())+1)<1e-4];bmesh.ops.dissolve_verts(bm,verts=W) if W else None
    bmesh.ops.triangulate(bm,faces=bm.faces[:]);bm.normal_update();O=np.array([[(*l.vert.co,*fa.normal,*l[uv].uv) for l in fa.loops] for fa in bm.faces]);bm.free();return O
def fines(T,marge,pas=.8,cel_=(.4,.3)):
    """keeps what is out of the breach (marge > 0 inside); the edge follows courses of blocks, like broken masonry"""
    G=[]
    for _ in range(18):
        if not len(T): return np.concatenate(G)
        c=T[...,:3].mean(1);r=np.linalg.norm(T[...,:3]-c[:,None],axis=2).max(1);g=marge(c);L=np.linalg.norm(T[...,:3]-np.roll(T[...,:3],-1,1),axis=2);petit=L.max(1)<=pas;G.append(T[g<-1.35*r-.05]);T,L,petit=[q[abs(g)<=1.35*r+.05] for q in(T,L,petit)]
        if petit.all(): break
        P_,T,L=T[petit],T[~petit],L[~petit];i=L.argmax(1);q=np.arange(len(T));a,b,c_=T[q,i],T[q,(i+1)%3],T[q,(i+2)%3];m=(a+b)/2;T=np.concatenate([P_,np.stack([a,m,c_],1),np.stack([m,b,c_],1)])
    if not len(T): return np.concatenate(G)
    n=abs(nrm(T)[0]).argmax(1)
    for ax in(0,1,2):
        S_=T[n==ax]
        if not len(S_): continue
        for k in range(3):
            if k==ax: continue
            p=cel_[1] if k==2 else cel_[0];lo,hi=S_[...,k].min(),S_[...,k].max();e=[0,0,0];e[k]=1
            O=[]
            for v in np.arange(math.floor(lo/p)*p+p,hi,p): a,S_=plan(S_,e,v);O.append(a)
            S_=np.concatenate(O+[S_])
        c=S_[...,:3].mean(1);q=c.copy()
        for k in range(3):
            if k!=ax: p=cel_[1] if k==2 else cel_[0];q[:,k]=(np.floor(c[:,k]/p)+.5)*p
        G.append(S_[(marge(q)<0)&(nrm(S_)[1]>1e-4)])
    return fond(np.concatenate(G))
def charge(n,lv): z=np.load(D+'mod/'+n+'.npz');return {k.split('|')[1]:z[k].astype(float) for k in z.files if k.startswith(lv)}
def pose_m(B,M,col=True):
    for k,T in M.items():
        if not len(T): continue
        B.tri(nm(k),T[...,:3].reshape(-1,3),T[...,3:6].reshape(-1,3),T[...,6:8].reshape(-1,2),0,np.arange(len(T)*3).reshape(-1,3))
        if col and k!='masq': B.col.extend(list(T[nrm(T)[1]>.004][...,:3]))
def etage_en_plus(M,z,p):
    """one more floor: the slice [z-p, z] of the real building, once more"""
    o={}
    for k,T in M.items():
        a,h=plan(T,(0,0,1),z);b,m=plan(a,(0,0,1),z-p);d=np.zeros(8);d[2]=p;o[k]=np.concatenate([a,m+d,h+d])
    return o
def ouvre_vitres(M,L,y0,y1):
    """takes away the glass and the doors set back in the wall, where one may pass or shoot"""
    for k,T in M.items():
        n,_=nrm(T);c=T[...,:3].mean(1);w=np.zeros(len(T),bool)
        for a0,a1,b0,b1 in L: w|=(c[:,0]>a0-.03)&(c[:,0]<a1+.03)&(c[:,2]>b0-.03)&(c[:,2]<b1+.03)&(c[:,1]>y0)&(c[:,1]<y1)&(abs(n[:,1])>.8)
        M[k]=T[~w]
def deca(B,k,x,z,w,h,y,sens=1):
    if B.loin: return
    u,v,cw,ch=dict(suie0=(0,0,256,512),suie1=(256,0,256,512),imp0=(512,0,256,256),imp1=(512,256,256,256),obus0=(768,0,256,256),obus1=(768,256,256,256),fis0=(0,512,512,512),fis1=(512,512,512,512))[k]
    q=np.array([(u+2,v+ch-2),(u+cw-2,v+ch-2),(u+cw-2,v+2),(u+2,v+2)])/1024;r=R((x,y,z),(sens,0,0),(0,0,1));B.face(r,[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],G_,0,uv=q)
def cadre(B,a0,a1,b0,b1,y,t=SOMBRE,croix=True,g=0):
    if not B.pres: return
    r=R((0,y,0),(1,0,0),(0,0,1));m=.07;[B.boite(r,*q,-.04,.04,PE,"xXyYZz",t) for q in((a0,a0+m,b0,b1),(a1-m,a1,b0,b1),(a0+m,a1-m,b0,b0+m),(a0+m,a1-m,b1-m,b1))]
    if croix: x=(a0+a1)/2;h=b0+(b1-b0)*.68;B.boite(r,a0+m,a1-m,h,h+.05,-.03,.03,PE,"yYZz",t);B.boite(r,x-.025,x+.025,h,b1-m,-.03,.03,PE,"xXZz",t);q=random.Random(g);[B.face(r,[(x_,b1-m),(x_+s*q.uniform(.12,.4),b1-m),(x_,b1-m-q.uniform(.25,.7))][::(1 if s<0 else -1)],VE) for x_,s in((a0+m,1),(a1-m,-1))]
def escalier(B,xa,ya,Z,zr,run,t,portes=(0,1)):
    """a closed staircase: shaft xa..xa+3.1, landing of arrival at the front, one cabin on the roof"""
    w=1.42;X1=xa+3.1;x0,x1=xa+.1+w/2,X1-.1-w/2;y0=ya+1.35;ym=y0+run;yn=ym+1.3;NZ=[*Z,zr+.02]
    for k,(a,b_) in enumerate(zip(NZ,NZ[1:])): volees(B,x0,x1,y0,ym,yn,a,b_-a,w,BB)
    H=NZ[-1]+2.6;c=CR['blanc']
    for k,(a,b_) in enumerate(zip(NZ,[*NZ[1:],H])):
        der=k==len(NZ)-1;B.couche='near' if der else 'in';T=[(.95,2.05,a,a+2.12)] if k in portes or der else [];mur_m(B,(xa,ya),(X1,ya),a,b_,'ind_ru_brique' if der else c,T,.14,k,lint=False)
        for p,q in(((X1,ya),(X1,yn)),((X1,yn),(xa,yn)),((xa,yn),(xa,ya))): mur_m(B,p,q,a,b_,'ind_ru_brique' if der else c,[],.14,k,mi=c,lint=False)
        if 0<k<len(NZ)-1 or der: dalle_poly(B,rect(xa,X1,ya,y0),a,.2)
        if not der and k not in portes and B.pres: bx(B,R((xa,ya+.17,a),(1,0,0),(0,0,1)),.95,2.05,0,2.1,0,.05,PE,"xXyYZ",ROUILLE_)
    B.couche='near';dalle_poly(B,rect(xa-.15,X1+.15,ya-.15,yn+.15),H+.18,.18);B.lampes+=[((xa+X1)/2,yn-.7,a+2.5,(1.,.86,.62),7.,False) for a in NZ[:-1]] if B.pres else [];return (xa,X1,y0,yn)
ROUILLE_=globals().get('BRUN',SOMBRE)
def decor(B,n):
    """what the war left on the front"""
    pass
def cotes_libres(T,E):
    """the true holes of the two side walls, found by rays from inside: {(floor, side): openings along the wall}"""
    from mathutils.bvhtree import BVHTree
    from scipy import ndimage as nd
    X0,X1,Y0,Y1=E['dans'];V=np.concatenate(list(T.values()))[...,:3].reshape(-1,3);h=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True);o={}
    for s,x in((-1,X0+.1),(1,X1-.1)):
        for k in(0,1):
            ys=np.arange(Y0+.15,Y1-.1,.1);zs=np.arange(E['Z'][k]+.1,E['Z'][k+1]-.2,.1);G=np.array([[h.ray_cast((x,y,z),(s,0,0),2.)[2] is None for y in ys] for z in zs]);l,n=nd.label(G);L=[]
            for a,b_ in nd.find_objects(l):
                y0,y1,z0,z1=ys[b_.start]-.05,ys[b_.stop-1]+.05,zs[a.start]-.05,zs[a.stop-1]+.05
                if y1-y0>.5 and z1-z0>.7: L.append((y0-Y0,y1-Y0,z0,z1) if s>0 else (Y1-y1,Y1-y0,z0,z1))
            o[k,s]=L;print('   trous de cote',k,s,[[round(float(v),1) for v in q] for q in L])
    return o
def maison_ouverte(n,M,E):
    """a real front with rooms behind: E = X0,X1,Y0,Y1 (inside), Z floors, zr roof, ouv {floor: openings of the front}, rec (panes: y0,y1), esc (x, y, run)"""
    X0,X1,Y0,Y1=E['dans'];Z,zr=E['Z'],E['zr']
    def f(B):
        niv='n0' if B.pres else 'n1';T=M(niv);xa,ya,run=E['esc'];esc=(xa,xa+3.1,ya,ya+1.35+run+1.3)
        if B.loin: return loin(B,n)
        trou_toit(T,esc[0]-.02,esc[1]+.02,esc[2]-.02,esc[3]+.02,zr-1.2,zr+.5)
        if B.pres: ouvre_vitres(T,[o for v in E['ouv'].values() for o in v],*E['rec'])
        CO=cotes_libres(T,E) if B.pres else {}
        n in('r1',) and not B.pres and [T.pop(k) for k in list(T)]
        enseignes(B,n,T,2)
        [patine(B,*q) for q in PATINE.get(n,())]
        pose_m(B,T);socle(B,*E['pied']);n=='r1' and not B.pres and loin(B,n)
        [deca(B,*q) for q in E['deca']]
        if not B.pres:
            # the shaft's cabin only
            bx(B,SOL,esc[0],esc[1],esc[2],esc[3],zr-.2,zr+2.8,'ind_ru_brique',"xXyYZ");return
        B.couche='in';g=escalier(B,xa,ya,Z,zr,run,GRIS,E['portes']);B.couche='near';NZ=[*Z,zr]
        for k in(0,1):
            a,b_=Z[k],Z[k+1];O=E['ouv'].get(k,[]);c=E['murs'][k]
            mur_m(B,(X0,Y0),(X1,Y0),a,b_,c,[(o[0]-X0,o[1]-X0,max(o[2],a),min(o[3],b_-.12)) for o in O],.2,k,mi=c,lint=False)
            for p,q in(((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1)),((X0,Y1),(X0,Y0))): mur_m(B,p,q,a,b_,c,CO.get((k,p[0]==q[0] and (1 if p[0]>0 else -1)),[]),.2,k,mi=c,lint=False)
            dalle_poly(B,rect(X0,X1,Y0,Y1),a+(.02 if k==0 else 0),.22,[(g[0],g[1],g[2]-1.35,g[3])] if k else [],m=E['sols'][k],mb=PGR)
        dalle_poly(B,rect(X0,X1,Y0,Y1),Z[2],.22,[(g[0],g[1],g[2]-1.35,g[3])],m=BB,mb=PGR);B.dedans.append((X0,Y0,X1,Y1,Z[0]-.1,Z[2]));bx(B,SOL,X0+.25,X1-.25,Y0+.35,Y1-.25,Z[2]+.03,zr-.25,PE,'xXyY',SOMBRE)
        for v in E['ouv'].values(): [cadre(B,*o,E['yc'],g=i) for i,o in enumerate(v) if o[2]>.4]
        B.couche='in';E['meubles'](B,Z);B.couche='near';B.lampes+=[(x,(Y0+Y1)/2-1.5,z,(1.,.84,.6),8.5,True) for z in(Z[1]-.45,Z[2]-.45) for x in(X0*.55,X1*.5)]
    return f
def socle(B,x0,x1,y0,y1): bx(B,SOL,x0,x1,y0,y1,-1.4,.04,BB,"xXyYZ",0,False);B.bloc(SOL,x0,x1,y0,y1,-1.4,.04,"xXyY")
# ---------- de loin : quatre cotes photographies ----------
CEL={};FAR=dict(r1=(-9.35,9.35,-5.55,5.5,17.9),r2=(-14.9,14.9,-9.15,9.6,19.9),r3=(-9.9,9.9,-9.15,9.6,21.4),r4=(-6.6,6.6,-6.1,6.5,25.6),r5=(-9.9,9.9,-9.3,9.6,20.9),r7=(-4.72,4.72,-4.72,4.72,9.4))
LC=[n for n in FAR if n!='r6'];TOITS=dict(r1=(92,88,84),r3=(104,102,100),r7=(120,114,104))
def cotes(n): x0,x1,y0,y1,z=FAR[n];return [((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))],z
def cel(n,i): return i,LC.index(n)
def tri_loin(n):
    C,z=cotes(n);o=[]
    for i,(p,q) in enumerate(C):
        a,b_=cel(n,i);u0,u1,v0,v1=(a+.002)/4,(a+.998)/4,(b_*292+1)/2048,(b_*292+291)/2048;e=np.array([q[0]-p[0],q[1]-p[1]]);e=e/np.hypot(*e);N=(e[1],-e[0],0)
        P=[(*p,-.6,*N,u0,v1),(*q,-.6,*N,u1,v1),(*q,z,*N,u1,v0),(*p,z,*N,u0,v0)];o+=[(P[0],P[1],P[2]),(P[0],P[2],P[3])]
    x0,x1,y0,y1,z=FAR[n];u,v=6/2048,(LC.index(n)*292+286)/2048;P=[(x,y,z-.5,0,0,1,u,v) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];o+=[(P[0],P[1],P[2]),(P[0],P[2],P[3])];return np.array(o,float)
def loin(B,n,T=None): T=tri_loin(n) if T is None else T;B.tri('ind_ru_loin',T[...,:3].reshape(-1,3),T[...,3:6].reshape(-1,3),T[...,6:8].reshape(-1,2),0,np.arange(len(T)*3).reshape(-1,3))
def photo_loin():
    """the four sides of each building seen flat, by rays: one picture of 2048 x 1024 for the whole street"""
    from mathutils.bvhtree import BVHTree
    A=np.zeros((2048,2048,3),'u1');A[:]=(120,112,104)
    for n in LC:
        M=SRC[n]('n0');K=list(M);T=np.concatenate([M[k] for k in K]);I=np.concatenate([np.full(len(M[k]),i) for i,k in enumerate(K)]);V=T[...,:3].reshape(-1,3);bvh=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True);IM=[np.asarray(Image.open(D+'pret/'+MR[nm(k)]['couleur']).convert('RGB').resize((1024,1024))) for k in K]
        C,z=cotes(n)
        for i,(p,q) in enumerate(C):
            a,b_=cel(n,i);p,q=np.array(p),np.array(q);e=q-p;l=np.hypot(*e);d=(-e[1]/l,e[0]/l,0.);out=np.array([[e[1]/l*4,-e[0]/l*4]]);im=np.zeros((292,512,3))+110;hit=[]
            for y in range(292):
                h=-.6+(z+.6)*(1-(y+.5)/292)
                for x in range(512):
                    o=p+e*(x+.5)/512+out[0];r=bvh.ray_cast((o[0],o[1],h),d,12.)
                    if r[2] is not None: hit.append((y,x,r[2],*r[0],r[3]))
            Hh=np.array(hit);f=Hh[:,2].astype(int);P=Hh[:,3:6];t=T[f];v0=t[:,1,:3]-t[:,0,:3];v1=t[:,2,:3]-t[:,0,:3];v2=P-t[:,0,:3];dt=lambda a,b:(a*b).sum(1);d00,d01,d11,d20,d21=dt(v0,v0),dt(v0,v1),dt(v1,v1),dt(v2,v0),dt(v2,v1);de=d00*d11-d01*d01+1e-12;s=(d11*d20-d01*d21)/de;w=(d00*d21-d01*d20)/de;U=t[:,0,6:8]*(1-s-w)[:,None]+t[:,1,6:8]*s[:,None]+t[:,2,6:8]*w[:,None];U=U%1.
            for j in range(len(K)): m=I[f]==j;im[Hh[m,0].astype(int),Hh[m,1].astype(int)]=IM[j][np.minimum((U[m,1]*1024).astype(int),1023),np.minimum((U[m,0]*1024).astype(int),1023)]
            im[Hh[:,0].astype(int)[Hh[:,6]>5.4],Hh[:,1].astype(int)[Hh[:,6]>5.4]]=(24,22,20)
            if i==0: im[280:,:12]=TOITS.get(n,(120,114,106))
            A[b_*292:b_*292+292,a*512:a*512+512]=im
        print('photo',n,flush=True)
    Image.fromarray(A).save(D+'pret/vt_ru_loin_col.webp',quality=82,method=5)
# ---------- les sources ----------
SRC={n:(lambda lv,n=n:charge(n,lv)) for n in FAR}
def src_r1(lv): return etage_en_plus(charge('r1',lv),8.9,4.158)
SRC['r1']=src_r1
def src_r5(lv): M=charge('r5',lv);return {dict(br3='br3b',rdc='rdcb').get(k,k):v for k,v in M.items()}
SRC['r5']=src_r5
def mur_net(f,x_,y_,mat):
    def g(lv):
        M=f(lv);N=[]
        for k,T in list(M.items()):
            if k=='masq' or not len(T): continue
            n,_=nrm(T);c=T[...,:3].mean(1);w=((abs(n[:,0])>.95)&(abs(c[:,0])>x_)&(c[:,1]>-8.9)|(n[:,1]>.95)&(c[:,1]>y_))
            if w.any(): Q=T[w].copy();u=np.where(abs(n[w])[:,None,0]>.5,Q[...,1],Q[...,0]);Q[...,6]=u/COTE['ind_ru_'+mat];Q[...,7]=-Q[...,2]/COTE['ind_ru_'+mat];N.append(Q);M[k]=T[~w]
        if N: M[mat]=np.concatenate(N)
        return M
    return g
SRC['r3']=mur_net(SRC['r3'],9.6,8.5,'brique');SRC['r5']=mur_net(SRC['r5'],9.6,8.5,'briquec');SRC['r2']=mur_net(SRC['r2'],14.5,8.5,'briquec')
def pignon(f,X,cotes_,mur,larg=17.6):
    """the blind side walls facing a street get the same true front: whole bays of it, turned round the corner (nothing stretched)"""
    N0=f('n0');T=np.concatenate([v for k,v in N0.items() if k not in(mur,'masq')]);n,ar=nrm(T);w=n[:,1]<-.9;y=T[...,1].mean(1);h,e=np.histogram(y[w],bins=np.arange(-12,-6,.05),weights=ar[w]);y0=float(e[h.argmax()]+.025);r=T[w&(y>y0+.09)&(ar>.04)];xa=float(T[w&(abs(y-y0)<.04)][...,0].min());occ=[(t[:,0].min()-.12,t[:,0].max()+.12) for t in r];xb=next(x for x in np.arange(xa+larg,xa+8,-.05) if not any(a<x<b_ for a,b_ in occ));print('   pignon plan %.2f, travees %.1f a %.1f'%(y0,xa,xb))
    def g(lv):
        M=f(lv);A={}
        for s_ in cotes_:
            m=(xa+xb)/2;d=.25;c0,c1=d-(xb-xa)/2,d+(xb-xa)/2;W_=M[mur];n,_=nrm(W_);w=(n[:,0]*s_>.95);R_=W_[w];G=[W_[~w]]
            for nn,dd in(((0,1,0),c0),((0,-1,0),-c1),((0,0,-1),-19.9)): a,R_=plan(R_,nn,dd);G.append(a)
            A.setdefault(mur,[]);M[mur]=np.concatenate(G)
            for k in [k for k in M if k not in(mur,'masq')]:
                Q=M[k];c=Q[...,:3].mean(1);Q=Q[(c[:,1]<-8.55)];_,Q=plan(Q,(1,0,0),xa);Q,_=plan(Q,(1,0,0),xb)
                if not len(Q): continue
                O=Q.copy();x,y,nx,ny=Q[...,0]-m,Q[...,1]-y0,Q[...,3],Q[...,4]
                if s_>0: O[...,0],O[...,1],O[...,3],O[...,4]=X-y,x+d,-ny,nx
                else: O[...,0],O[...,1],O[...,3],O[...,4]=y-X,-x+d,ny,-nx
                A.setdefault(k,[]).append(O)
        for k,v in A.items():
            if v: M[k]=np.concatenate([M[k],*v])
        return M
    return g
SRC['r3']=pignon(SRC['r3'],10.,(1,),'brique');SRC['r2']=pignon(SRC['r2'],15.,(-1,1),'briquec')
def enseignes(B,n,M,K):
    """the blank white boards of the shops get an invented name"""
    if 'rdc' in n: return
    q=[]
    for k in('rdc','rdcb'):
        if k not in M: continue
        T=M[k];im=np.asarray(Image.open(D+'pret/'+MR[nm(k)]['couleur']).convert('RGB'));h,w=im.shape[:2];nn,ar=nrm(T);u=T[...,6:8].mean(1)%1;c=im[(u[:,1]*(h-1)).astype(int),(u[:,0]*(w-1)).astype(int)].astype(int);m=(nn[:,1]<-.9)&(c.min(1)>150)&(ar>.25)
        for t in T[m]: q.append([t[:,0].min(),t[:,0].max(),t[:,2].min(),t[:,2].max(),t[:,1].min()])
    for k in('rdc','rdcb'):
        if k in M:
            T=M[k];im=np.asarray(Image.open(D+'pret/'+MR[nm(k)]['couleur']).convert('RGB'));h,w=im.shape[:2];u=T[...,6:8].mean(1)%1;c=im[(u[:,1]*(h-1)).astype(int),(u[:,0]*(w-1)).astype(int)].astype(int);m=(c.min(1)>150)&(nrm(T)[1]>.12);p=im[::16,::16].astype(int);a_=np.argwhere((p.sum(2)>90)&(p.sum(2)<150))[len(p)];T=T.copy();T[m,:,6]=(a_[1]*16+.5)/w;T[m,:,7]=(a_[0]*16+.5)/h;M[k]=T
    G=[]
    for b_ in q:
        for g_ in [g for g in G if b_[0]<g[1]+.05 and b_[1]>g[0]-.05 and b_[2]<g[3]+.05 and b_[3]>g[2]-.05]: G.remove(g_);b_=[min(b_[0],g_[0]),max(b_[1],g_[1]),min(b_[2],g_[2]),max(b_[3],g_[3]),min(b_[4],g_[4])]
        G.append(b_)
    for i,(x0,x1,z0,z1,y) in enumerate(sorted(G)):
        w,h=x1-x0,z1-z0;B.pres and print('   panneau',n,[round(float(v),1) for v in(x0,x1,z0,z1,y)]);r=R(((x0+x1)/2,y-.02,(z0+z1)/2),(1,0,0),(0,0,1));B.boite(r,-w/2,w/2,-h/2,h/2,-.02,.012,PE,'xXyYZ',(SOMBRE,VERT,SOMBRE,BLEU)[(i+K)%4]);w/h>2.2 and en(B,r,'e%d'%((i*3+K)%12),0,0,min(w*.96,h*.9*6.4),dz=.02)
def patine(B,s,x,L):
    """a blind wall that lived: what is left of the plaster, cracks, hits. s: +1 or -1 side; L: (kind, y, z, w, h)"""
    if B.loin: return
    r=R((x,0,0),(0,s,0),(0,0,1));q=random.Random(7)
    for i,(k,y,z,w,h) in enumerate(L):
        if k=='platre': n=26 if B.pres else 12;P=[(s*y+w/2*math.cos(t)*(1+q.uniform(-.24,.16)),max(.05,z+h/2*math.sin(t)*(1+q.uniform(-.24,.16)))) for t in np.linspace(0,2*math.pi,n,endpoint=False)];C=(s*y,z);[B.face(r,[(*C,.02),(*P[j],.02),(*P[(j+1)%n],.02)],PCR,0) for j in range(n)]
        else:
            u,v,cw,ch=dict(suie0=(0,0,256,512),imp0=(512,0,256,256),imp1=(512,256,256,256),obus0=(768,0,256,256),obus1=(768,256,256,256),fis0=(0,512,512,512),fis1=(512,512,512,512))[k];uv=np.array([(u+2,v+ch-2),(u+cw-2,v+ch-2),(u+cw-2,v+2),(u+2,v+2)])/1024;B.face(r,[(s*y-w/2,z-h/2,.03),(s*y+w/2,z-h/2,.03),(s*y+w/2,z+h/2,.03),(s*y-w/2,z+h/2,.03)],G_,0,uv=uv)
PATINE=dict(r5=[(1,10.03,[('imp1',6.4,9.6,2.6,2.6),('fis0',6.4,13.4,4.6,4.6),('imp0',7.4,4.4,2.6,2.6)])])
k_=.8485
FEN1=[(-10.4,-9.1),(-6.9,-5.6),(-4.1,-2.8),(2.5,3.8),(6.0,7.3),(8.8,10.2)];FEN1H=[(-10.1,-8.8),(-7.3,-6.1),(-3.8,-2.5),(-.8,1.),(2.5,3.8),(6.1,7.3),(8.8,10.1)]
FE3=[(-8.9,-7.9),(-6.7,-5.6),(-4.4,-3.3),(-2.1,-1.1),(1.1,2.1),(3.3,4.4),(5.6,6.7),(7.9,8.9)]
def meub1(B,Z):
    a,b_=Z[0],Z[1];comptoir(B,-5.6,1.6,a,0,GRIS,2.4);cartons(B,-8.,3.6,a,20,0);meuble(B,-6.2,4.75,a,0,0,2.4,2.0);cartons(B,3.4,-3.2,a,-30,0)
    mur_m(B,(1.8,-4.75),(1.8,5.1),b_,Z[2]-.22,PCR,[(2.2,3.3,b_,b_+2.12)],.14,3,lint=False);canape(B,-5.6,3.6,b_,0,GRIS);tab(B,-5.4,.4,b_,10,0,1.6,3);lit(B,6.9,.0,b_,-90,CIELP);meuble(B,3.4,-3.9,b_,180,0,1.4,2.)
def meub3(B,Z):
    a,b_=Z[0],Z[1];comptoir(B,5.,-3.5,a,90,GRIS,2.8);meuble(B,-8.2,-3.,a,90,0,3.0,2.);meuble(B,-4.6,1.5,a,0,0,2.8,1.8);meuble(B,-.2,1.5,a,0,0,2.4,1.8);cartons(B,-7.4,5.8,a,15,0);cartons(B,2.8,5.,a,-40,0)
    mur_m(B,(-.2,-8.6),(-.2,8.4),b_,Z[2]-.22,PVE,[(3.,4.1,b_,b_+2.12),(11.,12.1,b_,b_+2.12)],.14,3,lint=False);mur_m(B,(-9.4,0.),(-.2,0.),b_,Z[2]-.22,PCR,[(4.,5.1,b_,b_+2.12)],.14,4,lint=False)
    canape(B,-7.,-1.,b_,0,GRIS);tab(B,-6.4,-4.8,b_,8,0,1.6,3);bureau(B,-5.,5.6,b_,10,0);lit(B,3.2,-2.2,b_,0,CIELP);meuble(B,6.6,-.6,b_,0,0,2.4,2.)
OUV=dict(r1=dict(dans=(-9.05,9.05,-4.98,5.2),Z=[.10,4.86,9.02,13.18],zr=17.16,esc=(5.7,-1.2,3.55),rec=(-5.6,-4.6),yc=-5.2,portes=(0,1),pied=(-9.3,9.3,-5.5,5.5),murs=(PCR,PVE),sols=(DL,PQ_),meubles=meub1,
  ouv={0:[(-1.3*k_,1.6*k_,.05,4.0)]+[(a*k_,b*k_,1.6,4.0) for a,b in FEN1],1:[(a*k_,b*k_,5.68,8.0) for a,b in FEN1H]},
  deca=[('suie0',-9.45*k_,9.4,2.2,3.2,-5.6),('suie1',6.7*k_,13.6,2.2,3.4,-5.6),('imp0',-4.6,4.6,2.6,2.6,-5.6),('obus0',2.6,9.0,2.,2.,-5.6),('imp1',6.1,4.9,2.4,2.4,-5.6),('fis0',2.8,9.4,3.4,3.4,-5.595)]),
 r3=dict(dans=(-9.75,9.75,-8.88,9.0),Z=[.04,3.86,7.72,11.45],zr=20.,esc=(6.3,2.2,3.0),rec=(-9.1,-8.7),yc=-8.98,portes=(0,1),pied=(-9.95,9.95,-9.1,9.3),murs=(PGR,PCR),sols=(DL,PQ_),meubles=meub3,
  ouv={0:[(-8.0,-6.3,.1,3.6),(-3.7,-2.0,.1,3.6),(-1.7,-.6,.02,3.6),(5.4,7.3,.02,3.3)],1:[(a,b,4.2,6.6) for a,b in FE3]},
  deca=[('suie1',-3.85,7.9,2.0,3.0,-9.36),('suie0',6.15,15.6,2.,3.2,-9.36),('imp1',.0,5.2,2.2,2.2,-9.36),('imp0',-7.3,11.2,2.4,2.4,-9.36),('obus1',4.9,9.3,2.1,2.1,-9.36),('imp0',9.,5.,1.6,1.6,-9.36)]))
OUV['r3']['Z']=[.04,3.86,7.72,11.45,15.3]
# ---------- l'immeuble eventre ----------
ZN=[.04,4.05,7.85,11.65,15.45];ZT=20.
_g=np.random.default_rng(8);_n=_g.random((64,3))*6.28;_f=_g.normal(0,1.,(64,3))
def bru(P,s=1.): return sum(np.sin(P@(_f[i]*s)+_n[i,0]) for i in range(6))/6
XB=[(-1,8.7),(2.6,8.2),(4.,6.6),(7.8,4.6),(11.6,2.2),(15.4,-.4),(20.,-3.2),(26,-3.4)];YB=[(-1,-7.6),(2.6,-7.2),(4.,-5.),(7.8,-3.),(11.6,-1.),(15.4,1.4),(20.,3.4),(26,3.6)]
def breche(P,m=0.):
    """True inside the hole: the corner +x, -y, wider and wider upwards"""
    z=P[...,2];b=bru(P,1.5)*.75+bru(P,.6)*.5;x=np.interp(z,*zip(*XB))+b+m;y=np.interp(z,*zip(*YB))-b*.8-m;return np.minimum(P[...,0]-x,y-P[...,1])
def r5(B):
    if B.loin:
        T=tri_loin('r5')
        for _ in range(3): L=np.linalg.norm(T[...,:3]-np.roll(T[...,:3],-1,1),axis=2);i=L.argmax(1);q=np.arange(len(T));g=L.max(1)>7.;a,b_,c=T[q,i][g],T[q,(i+1)%3][g],T[q,(i+2)%3][g];m=(a+b_)/2;T=np.concatenate([T[~g],np.stack([a,m,c],1),np.stack([m,b_,c],1)])
        c=T[...,:3].mean(1);T=T[breche(c)<0];loin(B,'r5',T)
        for z in ZN[1:]: bx(B,SOL,-9.6,9.6,-8.9,9.2,z-.25,z,BB,"xXyYZz") if z<8 else bx(B,SOL,-9.6,np.interp(z,*zip(*XB))+1.,-8.9,9.2,z-.25,z,BB,"xXyYZz")
        bx(B,SOL,-9.6,9.6,8.4,8.9,0,ZT,PCR,"xXyYZ");bx(B,SOL,-9.6,-9.2,-8.9,8.9,0,ZT,PVE,"xXyYZ");return
    M=SRC['r5']('n0' if B.pres else 'n1');M.pop('masq',None);pas=.8 if B.pres else 1.8;ce=(.4,.3) if B.pres else (1.1,.8)
    for k in M: M[k]=fines(M[k],breche,pas,ce)
    enseignes(B,'r5',M,5);[patine(B,*q) for q in PATINE['r5']];pose_m(B,M);socle(B,-9.95,9.95,-9.2,9.3)
    ins=lambda x0,x1,y0,y1,z,m:sh.Polygon([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    def sol_(z,m):
        """the floor that is left: the rectangle less the breach, its edge torn"""
        P=ins(-9.7,9.7,-8.95,9.1,z,m);x=np.interp(z,*zip(*XB))+m;y=np.interp(z,*zip(*YB))-m;q=random.Random(int(z*10));C=[(x+q.uniform(-.3,.3),-14.)];n=9 if B.pres else 4
        C+=[(x+q.uniform(-.45,.45),-9.6+(y+9.6)*i/n) for i in range(n)]+[(x+(14-x)*i/n,y+q.uniform(-.45,.45)) for i in range(1,n)]+[(14.,y),(14.,-14.)];return P.difference(sh.Polygon(C).buffer(0))
    def dalle_(P,z,ep,m,mb):
        for p in(sh.get_parts(P)):
            p=sh.set_precision(p,.01)
            for t in sh.get_parts(sh.constrained_delaunay_triangles(p)): c=np.array(t.exterior.coords)[:3];s=(c[1]-c[0])[0]*(c[2]-c[0])[1]-(c[1]-c[0])[1]*(c[2]-c[0])[0];c=c if s>0 else c[::-1];quad(B,[(*v,z) for v in c],(0,0,1),m,bute=True);quad(B,[(*v,z-ep) for v in c[::-1]],(0,0,-1),mb,bute=True)
            E=np.array(p.exterior.coords);s=1 if p.exterior.is_ccw else -1
            for a,b_ in zip(E,E[1:]):
                if s<0: a,b_=b_,a
                d=b_-a;l=np.hypot(*d)
                if l>.03: quad(B,[(*a,z-ep),(*b_,z-ep),(*b_,z),(*a,z)],(d[1]/l,-d[0]/l,0),BB,bute=True)
    MU=[PGR,PVE,PCR,PGR,PCR];H=[*ZN,ZT]
    for k,z in enumerate(H):
        P=sol_(z,.9 if k else 0.) if k else ins(-9.7,9.7,-8.95,9.1,0,0);dalle_(P,z,.26,[DL,PQ_,DL,PQ_,DL,BB][k],PGR)
        if k and B.pres:     # iron bars out of the broken edge
            q=random.Random(k);x=np.interp(z,*zip(*XB))+.9;y=np.interp(z,*zip(*YB))-.9
            for i in range(6): v=-8.6+(y+8.4)*q.random();l=q.uniform(.4,1.1);B.tube([(x-.3,v,z-.13),(x+l*.7,v+q.uniform(-.1,.1),z-.13),(x+l,v,z-.13-q.uniform(.1,.6))],.016,PE,3,SOMBRE)
            for i in range(5): u=x+(9.2-x)*q.random();l=q.uniform(.4,1.);B.tube([(u,y+.3,z-.13),(u+q.uniform(-.1,.1),y-l*.7,z-.13),(u,y-l,z-.13-q.uniform(.1,.6))],.016,PE,3,SOMBRE)
    B2=type(B)(3,B.loin,B.moyen)           # inner walls, torn by the same breach
    for k,(a,b_) in enumerate(zip(H,H[1:])):
        c,c2=MU[k],MU[(k+2)%5];b_-=.26;MUR_=lambda p,q,T=():mur_m(B2,p,q,a,b_,'ind_ru_brique',list(T),.2,k,mi=c,lint=False)
        MUR_((-9.7,-8.95),(9.7,-8.95),[(1.8,3.0,.05,2.5),(10.2,12.2,.05,2.5)] if k==0 else []);MUR_((9.7,-8.95),(9.7,9.1));MUR_((9.7,9.1),(-9.7,9.1));MUR_((-9.7,9.1),(-9.7,-8.95));B.pres and mur_m(B2,(-2.4,-8.75),(-2.4,8.9),a,b_,c2,[(10.,11.1,a,a+2.12),(3.,4.1,a,a+2.12)],.16,k,mi=c,lint=False);mur_m(B2,(9.5,4.2),(-2.4,4.2),a,b_,c,[(3.,4.1,a,a+2.12),(8.4,9.5,a,a+2.12)],.16,k,mi=c2,lint=False)
    for key,v in B2.T.items():
        T=fines(np.concatenate(v)[...,:8],lambda P:breche(P,.0),1.6,(.6,.5) if B.pres else (1.2,1.));B.tri(key[1],T[...,:3].reshape(-1,3),T[...,3:6].reshape(-1,3),T[...,6:8].reshape(-1,2),0,np.arange(len(T)*3).reshape(-1,3));B.pres and B.col.extend(list(T[nrm(T)[1]>.02][...,:3]))
    # the heap: a slope one can climb up to the first floor, chunks of wall and slab
    q=random.Random(4);N_=13 if B.pres else 7;xs=np.linspace(1.2,12.2,N_);ys=np.linspace(-11.9,1.5,N_);Zg=np.zeros((N_,N_))
    for i,x in enumerate(xs):
        for j,y in enumerate(ys): r=math.hypot((x-7.6)/4.7,(y+4.9)/6.6);h=3.75*max(0,1-r)**.85;Zg[i,j]=h*(1+.16*math.sin(x*2.3+y*1.1)+.12*math.sin(y*3.1-x))-.12
    V=np.array([(x,y,Zg[i,j]) for i,x in enumerate(xs) for j,y in enumerate(ys)]);X=[];[X.extend([(i*N_+j,(i+1)*N_+j,(i+1)*N_+j+1),(i*N_+j,(i+1)*N_+j+1,i*N_+j+1)]) for i in range(N_-1) for j in range(N_-1) if max(Zg[i,j],Zg[i+1,j],Zg[i,j+1],Zg[i+1,j+1])>-.1]
    B.tri(GRV,V,lisse(V,X),V[:,:2]/2.6,0,X);B.pres and B.col.extend([V[list(t)] for t in X])
    for i in range(105 if B.pres else 18):
        x,y=q.gauss(7.6,2.6),q.gauss(-5.2,3.0);r=math.hypot((x-7.6)/4.9,(y+4.9)/6.9)
        if r>1.12 or y<-12.1: continue
        h=3.75*max(0,1-r)**.85;s=q.choice((.12,.14,.18,.22,.26,.34,.5) if B.pres else (.5,.7));m=(GRV,BB,'ind_ru_brique',GRV,'ind_ru_briquec')[i%5];fr=R((x,y,h-.05),(1,0,0),(0,1,0)).rz(q.uniform(0,6.28)).rx(q.uniform(-.6,.6)).ry(q.uniform(-.6,.6));B.boite(fr,-s,s,-s*q.uniform(.35,.8),s*q.uniform(.35,.8),-s*.35,s*q.uniform(.15,.45),m,"xXyYZ")
    if B.pres:
        for i in range(7): x,y=q.uniform(4,11),q.uniform(-10,-1);r=math.hypot((x-7.6)/4.9,(y+4.9)/6.9);h=3.75*max(0,1-r)**.85;a=q.uniform(0,6.28);l=q.uniform(1.,2.1);B.tube([(x-l*math.cos(a),y-l*math.sin(a),h+.05),(x+l*math.cos(a),y+l*math.sin(a),h+q.uniform(.1,.9))],.06,W_,4,0)
    [deca(B,*d) for d in(('suie0',.7,18.9,3.2,4.6,-9.62),('suie1',-3.9,14.6,2.4,3.6,-9.62),('suie0',-1.5,10.8,2.4,3.6,-9.62),('imp0',-5.8,7.9,2.8,2.8,-9.62),('obus0',-8.,11.6,2.2,2.2,-9.62),('imp1',1.8,7.7,2.6,2.6,-9.62),('fis1',-1.2,7.8,4.,4.,-9.615),('imp0',4.2,4.1,2.,2.,-9.62))];B.dedans.append((-9.7,-8.9,2.,9.1,0,11.5))
def ferme(n,decas=()):
    def f(B):
        if B.loin: return loin(B,n)
        (loin(B,n) if n=='r7' and B.moyen else pose_m(B,SRC[n]('n0' if B.pres else 'n1'),False));x0,x1,y0,y1,_=FAR[n];socle(B,x0+.05,x1-.05,y0+.08,y1-.05);[deca(B,*d) for d in decas];[patine(B,*q) for q in PATINE.get(n,())]
        if B.pres:
            for k,T in SRC[n]('n1').items(): B.col.extend(list(T[nrm(T)[1]>.004][...,:3]))
    return f
F=dict(r1=maison_ouverte('r1',SRC['r1'],OUV['r1']),r3=maison_ouverte('r3',SRC['r3'],OUV['r3']),r5=r5,
 r2=ferme('r2',[('suie0',-9.2,9.6,2.2,3.4,-9.36),('imp0',4.6,4.2,2.6,2.6,-9.36),('imp1',-6.6,6.4,2.4,2.4,-9.36),('obus1',9.5,8.8,2.2,2.2,-9.36),('suie1',7.2,13.6,2.2,3.2,-9.36)]),
 r4=ferme('r4',[('suie1',-2.4,12.4,3.,4.2,-6.12),('imp0',1.6,5.4,2.6,2.6,-6.12),('imp1',-3.8,8.6,2.2,2.2,-6.12)]),r7=ferme('r7'))
def prop(n):
    z=np.load(D+'engins/%s.npz'%n)
    def f(B):
        A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);B.tri('ind_ru_'+n,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
        if B.pres: P=A[...,:3].reshape(-1,3);a,b_=P.min(0),P.max(0);n in('voiture3','camionnette3','pickup1') and [B.bloc(SOL,*q) for q in((a[0]+.05,b_[0]-.05,a[1]+.12,b_[1]-.12,0,b_[2]*.55),(a[0]*.45,b_[0]*.45,a[1]+.2,b_[1]-.2,b_[2]*.55,b_[2]*.97))];n=='lampe' and B.bloc(SOL,-.09,.09,-.09,.09,0,5.);n in('sacs','sacs2','bloc','herisson') and B.col.extend(list(z['n1'][...,:3].astype(float)))
    return f
def fab(P,nom,f,rayons=20,graine=3):
    a=dict(parts={},lamps=[],plein=1);bil={}
    for couche,lo,mo in(("near",0,0),("moyen",0,1),("far",1,0)):
        B=kit31.Kit(graine,bool(lo),bool(mo));f(B);T={}
        for(l,m),v in B.T.items():
            A=np.concatenate(v);A=A[nrm(A)[1]>1e-6]
            if m in kit31.NEUVES: k=COTE.get(m,1)/COTE[kit31.NEUVES[m]];A=A.copy();A[...,6:8]*=k;m=kit31.NEUVES[m]
            if len(A): T.setdefault((l,m),[]).append(A)
        B.T=T;K,C=base.couleurs(B,7,rayons if couche=='near' else max(6,rayons//2))
        for l in sorted({k[0] for k in K}): a['parts']['in' if l=='in' else couche]=[P.part(m,v,C[(q,m)]) for(q,m),v in sorted(K.items(),key=lambda q:q[0][1]) if q==l]
        bil[couche]={l:sum(len(v) for k,v in K.items() if k[0]==l) for l in {k[0] for k in K}}
        if couche=='near': G=B;Q=np.concatenate([v[...,:3].reshape(-1,3) for v in K.values()]);nd={l:sum(k[0]==l for k in K) for l in {k[0] for k in K}}
    col=np.array(G.col,np.float32) if G.col else np.zeros((0,3,3),np.float32);a['col']=dict(n=len(col),p=P.store(col.reshape(-1)) if len(col) else 0);a['taille']=[round(float(v),2) for v in(*Q.min(0),*Q.max(0))];a['pied']=[a['taille'][i] for i in(0,1,3,4)]
    a['lamps']=[[round(float(v),2) for v in l[:3]] for l in G.lampes];a['dedans']=[[round(float(v),2) for v in b] for b in G.dedans];P.assets[nom]=a;print('FAIT',nom,bil,'dessins',nd,'col',len(col),'%.2f Mo'%(len(P.blob)/1e6),flush=True)
if __name__=='__main__':
    A_=[a for a in sys.argv[1:] if a!='vite'];vite='vite' in sys.argv
    if not os.path.exists(D+'pret/vt_ru_loin_col.webp') or 'photo' in A_: photo_loin();A_=[a for a in A_ if a!='photo']
    for n in(A_ or [*(k for k in F if k!='r6'),'kit']):
        P=Paquet()
        if n=='kit': [fab(P,'vt_ru_'+k,prop(k),12) for k in('lampe','sacs','sacs2','herisson','bloc','pickup1','voiture3','camionnette3')];nom='vt_ru_kit'
        else: nom='entrepot_vt_'+n;fab(P,nom,F[n],5 if vite else 14)
        [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/'+nom,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
