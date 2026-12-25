"""The three big ones: grands6.py -- <behemoth|colosse|gonfle>. Joints read on the sheets, relief of the sculpture kept in the picture, plates of steel bolted in the flesh of the first."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from base6 import *
from scipy.spatial import cKDTree
import time; t0=time.time(); NOM=sys.argv[sys.argv.index('--')+1]; F0={'colosse':'d6abe131','behemoth':'e3f98103','gonfle':'8135e102'}[NOM]; VU={'colosse':'behemoth','behemoth':'colosse','gonfle':'gonfle'}[NOM]; SIEN=NOM!='gonfle'; RNG=np.random.default_rng(11)
def nuage(n,m,k):
    r=lambda q:np.asarray(Image.fromarray((RNG.random((q,max(2,q*m//n)))*255).astype('u1')).resize((m,n),Image.BICUBIC)).astype(float); return (r(k)*.62+r(k*4)*.38)/255
z=np.load(D+f'tmp/{VU}_moyen.npz'); P,N,U,F=z['P'].astype(float),z['N'].astype(float),z['U'].astype(float),z['F'].astype(int); U=np.stack([U[...,0],1-U[...,1]],-1); hz=np.load(D+f'tmp/{VU}_haut.npz'); HP,HN=hz['P'].astype(float),hz['N'].astype(float); U=np.clip(U-np.floor(U.mean(1,keepdims=True)+1e-6),0,1)
def z_en(x,y,r=.022,cote=None):
    q=P[np.hypot(P[:,0]-x,P[:,1]-y)<r]; return (np.percentile(q[:,2],4)+np.percentile(q[:,2],96))/2 if len(q) else 0
# (x,y[,z]) of each joint, right side of the body = +x
JO={'behemoth':dict(Pelvis=(0,.515,.10),Spine=(0,.575,.075),Spine1=(0,.655,.055),Spine2=(0,.745,.055),Neck=(-.015,.845,.0),Head=(-.025,.862,-.055),**{'R Clavicle':(.055,.800,.045),'L Clavicle':(-.055,.800,.045),'R UpperArm':(.160,.795),'R Forearm':(.312,.752),'R Hand':(.222,.888),'L UpperArm':(-.185,.780),'L Forearm':(-.285,.600),'L Hand':(-.322,.430),'R Thigh':(.078,.475,.095),'L Thigh':(-.078,.475,.095),'R Calf':(.150,.285),'L Calf':(-.155,.285),'R Foot':(.110,.120),'L Foot':(-.110,.120),'R Toe0':(.165,.030),'L Toe0':(-.165,.030)}),
 'colosse':dict(Pelvis=(0,.495,.13),Spine=(0,.56,.11),Spine1=(0,.65,.09),Spine2=(0,.75,.07),Neck=(-.01,.86,-.02),Head=(-.025,.865,-.12),**{'R Clavicle':(.06,.86,.04),'L Clavicle':(-.06,.86,.04),'R UpperArm':(.200,.830),'R Forearm':(.340,.655),'R Hand':(.395,.415),'L UpperArm':(-.210,.830),'L Forearm':(-.335,.635),'L Hand':(-.400,.360),'R Thigh':(.095,.455,.12),'L Thigh':(-.095,.455,.12),'R Calf':(.175,.285),'L Calf':(-.170,.285),'R Foot':(.115,.085),'L Foot':(-.105,.140),'R Toe0':(.180,.025),'L Toe0':(-.165,.025)}),
 'gonfle':dict(Pelvis=(0,.36,.06),Spine=(0,.44,.05),Spine1=(0,.54,.05),Spine2=(0,.66,.05),Neck=(0,.76,.0),Head=(0,.79,-.04),**{'R Clavicle':(.06,.76,.05),'L Clavicle':(-.06,.76,.05),'R UpperArm':(.235,.745),'R Forearm':(.345,.555),'R Hand':(.385,.385),'L UpperArm':(-.235,.745),'L Forearm':(-.345,.555),'L Hand':(-.385,.385),'R Thigh':(.115,.315,.06),'L Thigh':(-.115,.315,.06),'R Calf':(.155,.215),'L Calf':(-.155,.215),'R Foot':(.165,.090),'L Foot':(-.165,.090),'R Toe0':(.205,.030),'L Toe0':(-.205,.030)})}[VU]
X=np.array([(v[0],v[1],v[2] if len(v)>2 else z_en(v[0],v[1])) for v in(JO[b] for b in B)])
for s in 'LR':
    f=I[s+' Foot']; t=I[s+' Toe0']; k=1 if s=='R' else -1; q=P[(P[:,1]<.03)&(P[:,0]*k>.02)]; X[t,2]=q[:,2].min()*.62+q[:,2].max()*.38 if NOM!='colosse' else np.percentile(q[:,2],45)
print(NOM,'articulations',{b:X[I[b]].round(3).tolist() for b in B})
if NOM=='colosse':  # what hangs between the legs goes away, plates come instead
    c=P[F].mean(1); k=(abs(c[:,0]-.0)<.046)&(c[:,1]>.27)&(c[:,1]<.468)&(c[:,2]<.128)&(c[:,2]>.015); print('  retire',int(k.sum()),'faces'); F=F[~k]; U=U[~k]
bouts={'Head':X[I['Head']]+np.array([0,.02,-.10]) if NOM!='gonfle' else X[I['Head']]+np.array([0,.12,-.05])}
for s in 'LR':
    f=X[I[s+' Hand']]-X[I[s+' Forearm']]; bouts[s+' Hand']=X[I[s+' Hand']]+unit(f)*.11; bouts[s+' Toe0']=X[I[s+' Toe0']]+np.array([0,-.01,-.05])
if NOM=='colosse': bouts['R Hand']=np.array([.150,.935,-.19])
W=poids(P,F,X,h=.0095,bouts=bouts,ferme=1); print('  poids %.0f s'%(time.time()-t0)); N3=N[F]
if not SIEN:
    main={s:(bouts[s+' Hand']-X[I[s+' Hand']],np.array([(-1 if s=='R' else 1)*.55,0,-.85])) for s in 'LR'}; P0=P; P,N3=repos(P,N3,F,W,X,main,bloc=True,st=(.75,1.5),pied=True); HQ=None
else: k=(1.673 if NOM=='behemoth' else 1.72)/np.ptp(P[:,1]); P=P*k; X=X*k; HP=HP*k; m=P[:,1].min(); P[:,1]-=m; X[:,1]-=m; HP[:,1]-=m; P0=P
# ---------- Pictures ----------
TX,TY=(2048,2048) if NOM=='behemoth' else (1024,1024); VK=.875; G=list(glb(D+f'dl/{F0}/m.glb').values())[0]; h_=int(TY*VK); src=G['c']
if NOM=='behemoth':
    import glob; g=[f for f in glob.glob(D+'dl/e3hd/*') if 'basecolor' in f.lower().replace('_','')]; src=Image.open(g[0]) if g else src; print('  image',src.size)
col=np.asarray(src.convert('RGB').resize((TX,h_),Image.LANCZOS)).astype(float); ru=np.asarray(G['r'].convert('RGB').resize((TX,h_),Image.LANCZOS)).astype(float)[...,1]*G['fr']
nor=np.zeros((TY,TX,3)); nor[:]=(128,128,200)
def relief(P,N,F,U):
    """Direction of the sculpture seen from the light copy, point of the picture by point of the picture."""
    kd=cKDTree(HP); pos=np.full((h_,TX,3),np.nan); nn=np.zeros((h_,TX,3)); tu=np.zeros((h_,TX,3)); tv=np.zeros((h_,TX,3)); A=P0[F]; Bn=N[F]; uv=U*[TX,h_]
    e1=A[:,1]-A[:,0];e2=A[:,2]-A[:,0];d1=uv[:,1]-uv[:,0];d2=uv[:,2]-uv[:,0]; de=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1]; de=np.where(abs(de)<1e-12,1e-12,de)[:,None]; Tu=unit((e1*d2[:,1:]-e2*d1[:,1:])/de); Tv=unit((e2*d1[:,:1]-e1*d2[:,:1])/de)
    for i in range(len(F)):
        x=uv[i,:,0];y=uv[i,:,1]; x0,x1=int(max(0,x.min()-1)),int(min(TX-1,x.max()+1)); y0,y1=int(max(0,y.min()-1)),int(min(h_-1,y.max()+1)); d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(d)<1e-9 or x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); b1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/d; b2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/d; b0=1-b1-b2; m=(b0>=-.35)&(b1>=-.35)&(b2>=-.35)
        inn=(b0>=0)&(b1>=0)&(b2>=0); m&=inn|np.isnan(pos[y0:y1+1,x0:x1+1,0])
        if not m.any(): continue
        w=np.stack([b0[m],b1[m],b2[m]],1); pos[y0:y1+1,x0:x1+1][m]=w@A[i]; nn[y0:y1+1,x0:x1+1][m]=w@Bn[i]; tu[y0:y1+1,x0:x1+1][m]=Tu[i]; tv[y0:y1+1,x0:x1+1][m]=Tv[i]
    ok=~np.isnan(pos[...,0]); q=pos[ok]; n_=unit(nn[ok]); d,j=kd.query(q,k=4,workers=3); w=1/(d+2e-4); hn=HN[j]; w=w*((hn*n_[:,None]).sum(-1)>.1); s=(hn*w[...,None]).sum(1); s=np.where(np.linalg.norm(s,axis=1,keepdims=True)>1e-6,unit(s),n_); a=tu[ok]; a=unit(a-n_*(a*n_).sum(1,keepdims=True)); b=tv[ok]; b=b-n_*(b*n_).sum(1,keepdims=True); b=unit(b-a*(a*b).sum(1,keepdims=True)); r=np.stack([(s*a).sum(1),-(s*b).sum(1),(s*n_).sum(1)],1); r[:,2]=np.maximum(.25,r[:,2]); r=unit(r); o=np.zeros((h_,TX,2)); o[:]=128; o[ok]=(r[:,:2]*.5+.5)*255; return o
from regarde import peint
mid={}
def leger(n):
    p,nn,u,w,f=reduit(P,F,U,W,n,angle=3.2,soude=1e-6); return p,nn,u,w,f
# Skin: grey, wet; what is brown and dull is iron.
g=(col@np.array([.3,.59,.11]))[...,None]; c1,c2,c3,c4=(nuage(h_,TX,k)[...,None] for k in(6,17,40,120)); sat=col.max(-1,keepdims=True)-col.min(-1,keepdims=True)
if NOM=='colosse': col=(col*.50+g*.50)*np.array([.86,.78,.72])*(.66+.42*c1); v=np.clip(1-abs(c2-.5)*24,0,1)*np.clip((c3-.4)*4,0,1); col=col*(1-.4*v)+np.array([60,30,44])*.4*v
elif NOM=='behemoth': col=(col*.60+g*.40)*np.array([.84,.86,.76])*(.70+.42*c1)
else: col=(col*.45+g*.55)*np.array([.80,.90,.60])*(.74+.44*c1); v=np.clip(1-abs(c2-.5)*18,0,1)*np.clip((c3-.36)*4,0,1); col=col*(1-.5*v)+np.array([70,92,34])*.5*v
s=np.clip(np.clip((nuage(h_,TX,9)[...,None]-.60)*9,0,1)*np.clip((c4-.30)*5,0,1)*.8+np.clip((c4*.55+c3*.45-.68)*16,0,1)*.7,0,1)*(.8 if NOM!='gonfle' else .35); sec=np.clip((c3-.5)*6,0,1); col=col*(1-s*.85)+(np.array([70,7,6])*(1-sec)+np.array([40,12,9])*sec)*s*.85*(.7+.6*c2); wet=(s*(1-sec*.6))[...,0]
ru=np.clip(ru*.50+48*c3[...,0]+58,84,235); ru=ru*(1-wet)+(58+60*c4[...,0])*wet; full=np.zeros((TY,TX,3)); full[:h_]=col; RU=ru
PL=[]; Pc,Fc=P,F
if 1:  # at the foot of the picture: steel on the left, heavy cloth on the right
    n=TY-h_; a=np.repeat((34+30*nuage(n,TX,5)+18*(nuage(n,TX,64)-.5))[...,None],3,2)*np.array([1,1.0,.98]); ra=np.clip((nuage(n,TX,5)-.54)*7,0,1)*np.clip((nuage(n,TX,40)-.3)*4,0,1); a=a*(1-ra[...,None]*.75)+np.array([92,48,26])*ra[...,None]*.75*(.7+.6*nuage(n,TX,50)[...,None]); hh=nuage(n,TX,30)*2.0
    for _ in range(420): x,y,l,t=RNG.integers(0,TX),RNG.integers(0,n),RNG.integers(12,90),RNG.random()*6.28; q=np.arange(l); xx,yy=(x+q*math.cos(t)).astype(int),(y+q*math.sin(t)).astype(int); k_=(xx>=0)&(xx<TX)&(yy>=0)&(yy<n); a[yy[k_],xx[k_]]=a[yy[k_],xx[k_]]*.55+np.array([150,152,150])*.45; hh[yy[k_],xx[k_]]-=.5
    sg=np.clip((nuage(n,TX,16)-.66)*10,0,1)[...,None]*.75; a=a*(1-sg)+np.array([46,8,6])*sg; rr=np.clip(78+70*ra+40*nuage(n,TX,24),40,220)
    yy,xx=np.mgrid[0:n,0:TX]; tr_=np.sin(xx*math.pi/1.5)*np.sin(yy*math.pi/1.5); tis=(52+26*nuage(n,TX,4)+16*nuage(n,TX,30)+5*tr_)[...,None]*np.array([1.0,.95,.74]); sa=np.clip((nuage(n,TX,6)-.46)*5,0,1)[...,None]; tis=tis*(1-sa*.5)+np.array([40,30,20])*sa*.5; so=np.clip((nuage(n,TX,22)-.64)*8,0,1)[...,None]; tis=tis*(1-so*.6)+np.array([44,10,7])*so*.6; c0=xx>=TX//2; a=np.where(c0[...,None],tis,a); hh=np.where(c0,nuage(n,TX,14)*5+tr_*.35,hh); rr=np.where(c0,214-70*so[...,0],rr)
    full[h_:]=a; gx,gy=np.gradient(hh,axis=1)*1.5,np.gradient(hh,axis=0)*1.5; q=unit(np.dstack([-gx,gy,np.ones_like(hh)])); nor[h_:,:,:2]=(q[...,:2]*.5+.5)*255; nor[h_:,:,2]=rr
def ajoute(V,T_,ww,mt=0.):
    at=sum(len(v[0]) for v in PL); PL.append((np.asarray(V,float),np.asarray(T_)+at,ww,np.full(len(V),mt)))
def pantalon(bas,haut,ep,frange=.05,n=2600):
    """Heavy torn trousers all round, from the waist to the knees: a skin of cloth over a smoothed body. What is under it goes away."""
    global F,U
    from scipy.spatial import cKDTree as K_
    H=np.ptp(P[:,1]); V,T_=volume(P,F,.0098*H,3,2.4); kd=K_(P); w=W[kd.query(V)[1]]; j=w[:,[I['Pelvis'],I['L Thigh'],I['R Thigh'],I['L Calf'],I['R Calf'],I['Spine']]].sum(1); me=bpy.data.meshes.new('t'); me.from_pydata(V.tolist(),[],T_.tolist()); me.shade_smooth(); nn=np.array([v.normal[:] for v in me.vertices]); y=V[:,1]/H; an=np.arctan2(V[:,2]-X[0,2],V[:,0])
    fr=frange*(np.sin(an*7+V[:,0]*30)*.35+np.sin(an*17+1)*.35+np.sin(an*31+V[:,0]*50)*.3); ok=(y>bas+fr)&(y<haut)&(j>.55); t=T_[ok[T_].all(1)]; u,inv=np.unique(t,return_inverse=True); t=inv.reshape(-1,3); V=V[u]; nn=nn[u]; y=y[u]; an=an[u]; pli=(np.sin(an*9+V[:,1]*14)*.5+np.sin(an*21-V[:,1]*26)*.3)*np.clip((haut-y)/.06,0,1); V=V+nn*(ep+.0045*H*pli)[:,None]
    bpy.ops.wm.read_factory_settings(use_empty=True); o=maille(V,t); m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,n/len(t)); m.use_collapse_triangulate=True; d=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d.shade_smooth(); d.calc_loop_triangles(); V=np.array([v.co[:] for v in d.vertices]); nn=np.array([v.normal[:] for v in d.vertices]); t=np.array([q.vertices[:] for q in d.loop_triangles]); w=W[kd.query(V)[1]].copy()
    for q in('L Hand','R Hand','L Forearm','R Forearm','Spine1','Spine2','L UpperArm','R UpperArm'): w[:,I[q]]=0
    w/=np.maximum(1e-9,w.sum(1,keepdims=True)); z_=w.sum(1)<.5; w[z_,0]=1
    q=V/H; uu=.515+.47*np.abs(((q[:,0]*1.0+q[:,2]*1.0)*1.1+.5)%2-1); vv=VK+.006+(1-VK-.012)*np.abs(((q[:,1]-bas)*2.6)%2-1); ajoute(np.hstack([V,nn,uu[:,None],vv[:,None]]),t,w); c=P[F].mean(1)[:,1]/H; ww=W[F].mean(1); j=ww[:,[I['Pelvis'],I['L Thigh'],I['R Thigh'],I['L Calf'],I['R Calf'],I['Spine']]].sum(1); k=(c>bas+frange+.012)&(c<haut-.022)&(j>.6); print('  pantalon',len(t),'triangles, retire',int(k.sum()),'faces dessous'); F=F[~k]; U=U[~k]
def chaine(pts,ns,ww_,r=.036,g=.0115):
    """Links along a line laid on the body."""
    for i,(c,n_) in enumerate(zip(pts,ns)):
        d=unit(pts[(i+1)%len(pts)]-pts[i-1]); n_=unit(n_-d*(n_@d)); b_=np.cross(d,n_); n_,b_=(n_,b_) if i%2 else (b_,n_); c=c+(unit(ns[i])*g*1.6); V=[];T_=[]; A_,B_=10,5
        for a in range(A_):
            q=a/A_*2*math.pi; m=d*math.cos(q)*r*1.25+b_*math.sin(q)*r*.72; rd=unit(d*math.cos(q)*.8+b_*math.sin(q))
            for b in range(B_): p=b/B_*2*math.pi; nn=rd*math.cos(p)+n_*math.sin(p); V.append((*(c+m+nn*g),*nn,.05+.3*a/A_,VK+.02+.07*b/B_))
        for a in range(A_):
            for b in range(B_): e,f_,g_,h__=a*B_+b,((a+1)%A_)*B_+b,((a+1)%A_)*B_+(b+1)%B_,a*B_+(b+1)%B_; T_+=[[e,f_,g_],[e,g_,h__]]
        V=np.array(V); T_=np.array(T_); 
        if (np.cross(V[T_[:,1],:3]-V[T_[:,0],:3],V[T_[:,2],:3]-V[T_[:,0],:3])*V[T_[:,0],3:6]).sum()<0: T_=T_[:,::-1]
        w=np.tile(ww_[i],(len(V),1)); ajoute(V,T_,w)
if NOM=='colosse': pantalon(.315,.545,.013)
elif NOM=='gonfle': pantalon(.10,.40,.014,frange=.035)
if SIEN:
    tr=BVHTree.FromPolygons(P.tolist(),np.vstack([F,Fc]).tolist()); k0=1.72/.985
    def plaque(o,n,haut,w,h,bone,ep=.020,nx=8,ny=6,coupe=.0,boulons=True,bas=1.0,de_=.14,creux=.10):
        """A plate laid on the body: o above it, n towards the outside, half sizes w and h."""
        n=unit(np.array(n,float)); a=unit(np.cross(haut,n)); b=np.cross(n,a); o=np.array(o,float); G_=[];
        for j in range(ny+1):
            for i in range(nx+1):
                u,v=i/nx*2-1,j/ny*2-1; e=1-(1-bas)*(1-v)/2; cu=1-coupe*abs(v)**4; p=o+a*u*w*e*cu+b*v*h*(1-coupe*.6*abs(u)**4); x=tr.ray_cast(Vector(p+n*de_),Vector(-n),.75); G_.append((p,x[3] if x[3] is not None else np.nan))
        k=1; t=np.array([g_[1] for g_ in G_]).reshape(ny+1,nx+1); print('   plaque',np.round(np.array(o)/k,2),'touche',int((~np.isnan(t)).sum()),'/',t.size,'prof %.2f %.2f'%(np.nanmin(t),np.nanmax(t)) if (~np.isnan(t)).any() else 'RIEN');
        if np.isnan(t).mean()>.8: return
        t=np.where(np.isnan(t),np.nanmax(t),t); t=np.minimum(t,np.percentile(t,12)+creux); s_=nd.gaussian_filter(t,1.4,mode='nearest'); m_=np.minimum(s_,nd.minimum_filter(t,3,mode='nearest')+.012); p=np.array([g_[0] for g_ in G_]).reshape(ny+1,nx+1,3)+n*(de_-m_+.006)[...,None]; V=[];T_=[];Q=[]; u0,v0=.01+RNG.random()*.22,VK+.006
        du=np.gradient(p,axis=1);dv=np.gradient(p,axis=0); nn=unit(np.cross(du,dv)); nn=np.where((nn@n)[...,None]<0,-nn,nn); top=p+nn*ep; uvw=lambda i,j:(u0+(i/nx)*min(.24,w*1.1),v0+(j/ny)*min(.112,h*.42))
        def quad(q,uvq,nq):
            k=len(V); V.extend((*q[i],*nq[i],*uvq[i]) for i in range(4)); T_.extend([[k,k+1,k+2],[k,k+2,k+3]] if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),nq[0])>0 else [[k,k+2,k+1],[k,k+3,k+2]])
        for j in range(ny):
            for i in range(nx): c=[(j,i),(j,i+1),(j+1,i+1),(j+1,i)]; quad([top[x] for x in c],[uvw(x[1],x[0]) for x in c],[nn[x] for x in c])
        R_=[(0,i) for i in range(nx)]+[(j,nx) for j in range(ny)]+[(ny,nx-i) for i in range(nx)]+[(ny-j,0) for j in range(ny)]; ce=top.mean((0,1))
        for x,y in zip(R_,R_[1:]+R_[:1]): q=[top[x],top[y],p[y]-nn[y]*.022,p[x]-nn[x]*.022]; e=unit(np.cross(q[1]-q[0],nn[x])); e=e if e@(top[x]-ce)>0 else -e; quad(q,[uvw(x[1],x[0]),uvw(y[1],y[0]),(uvw(y[1],y[0])[0]+.01,v0),(uvw(x[1],x[0])[0]+.01,v0)],[e]*4)
        if boulons:
            for j,i in((.12,.10),(.12,.90),(.88,.10),(.88,.90),(.5,.07),(.5,.93)):
                jj,ii=j*ny,i*nx; j0,i0=int(jj),int(ii); f1,f2=jj-j0,ii-i0; bl=lambda A:(A[j0,i0]*(1-f1)*(1-f2)+A[j0,min(nx,i0+1)]*(1-f1)*f2+A[min(ny,j0+1),i0]*f1*(1-f2)+A[min(ny,j0+1),min(nx,i0+1)]*f1*f2); c=bl(top); m=unit(bl(nn)); e1=unit(np.cross(m,[.3,.9,.1])); e2=np.cross(m,e1); r=.0165; t=.013; ring=[c+(e1*math.cos(q)+e2*math.sin(q))*r for q in np.arange(6)*math.pi/3]; up=[x+m*t for x in ring]
                for q in range(6): w_=(q+1)%6; e=unit((ring[q]+ring[w_])/2-c); quad([ring[q],ring[w_],up[w_],up[q]],[(u0+.02,v0+.02)]*4,[e]*4)
                k=len(V); V.extend((*x,*m,u0+.03+.01*math.cos(i_),v0+.03+.01*math.sin(i_)) for i_,x in enumerate(up)); T_.extend([k,k+i_,k+i_+1] if np.dot(np.cross(up[1]-up[0],up[2]-up[0]),m)>0 else [k,k+i_+1,k+i_] for i_ in range(1,5))
        V=np.array(V); ww=np.zeros((len(V),NB))
        for q,k in bone.items(): ww[:,I[q]]=k
        ajoute(V,T_,ww)
    k=P.shape and (1.673 if NOM=='behemoth' else 1.72)/.985; Y=lambda x,y,z:(x*k,y*k-m,z*k)
    if NOM=='colosse':
        U_='UpperArm'
        # Shoulders: three blades one over the other.
        for q,(dy,w_) in enumerate(((.062,.115),(.0,.135),(-.062,.120))): plaque(Y(-.225-.012*q,.805+dy,.035),(-.93,.42-.30*q,-.10),(0,1,.1),w_,.066,{'L UpperArm':.35+.25*q,'L Clavicle':.65-.25*q},ep=.016+.004*(2-q),nx=9,ny=3,coupe=.22,creux=.085)
        for q,(dx,w_) in enumerate(((.105,.105),(.165,.120),(.225,.105))): plaque(Y(dx,.835-.004*q,.015),(.30+.25*q,.92,-.15),(1,-.2,0),w_,.060,{'R UpperArm':.25+.33*q,'R Clavicle':.75-.33*q},ep=.016+.004*(2-q),nx=9,ny=3,coupe=.22,creux=.075,de_=.10)
        # The back: four blades down the spine; the chest: one, crooked.
        for q in range(4): plaque(Y(-.004*(q%2),.812-.062*q,.16),(0,.32-.16*q,1),(0,1,0),.200-.018*q,.064,{'Spine2':1 if q<2 else .5,**({} if q<2 else {'Spine1':.5})},ep=.024-.003*q,nx=9,ny=3,coupe=.20,creux=.10)
        plaque(Y(.052,.695,-.08),(.30,.12,-.95),(.12,1,0),.105,.105,{'Spine2':1},ep=.018,coupe=.20,creux=.07)
        # Fore-arm and shins, wrapped round.
        for q in range(3): plaque(Y(-.312-.006*q,.565-.048*q,.085-.024*q),(-.88,.10,.30),(.1,1,.35),.078-.006*q,.052,{'L Forearm':1},ep=.015,nx=8,ny=3,coupe=.18,creux=.085)
        plaque(Y(-.155,.235,.035),(-.30,.40,-.86),(0,1,-.6),.078,.115,{'L Calf':1},ep=.016,coupe=.24,creux=.08); plaque(Y(.150,.300,-.03),(.30,.10,-.95),(0,1,0),.080,.080,{'R Calf':.5,'R Thigh':.5},ep=.018,coupe=.30,creux=.07)
        # Under the belt of chains: hanging plates in front, behind and on the sides.
        for q in range(3): plaque(Y(0,.462-.052*q,-.015+.010*q),(0,-.05,-1),(0,1,0),.110-.016*q,.056,{'Pelvis':.8,'Spine':.2} if q<1 else {'Pelvis':1},ep=.020-.003*q,nx=7,ny=3,coupe=.18,creux=.05)
        for q in range(3): plaque(Y(0,.478-.058*q,.19),(0,.18-.12*q,1),(0,1,0),.215-.020*q,.062,{'Pelvis':1},ep=.022-.003*q,nx=9,ny=3,coupe=.18,creux=.10)
        for k_ in(-1,1): plaque(Y(k_*.125,.455,.075),(k_,.10,-.15),(0,1,0),.085,.100,{'Pelvis':.5,('R' if k_>0 else 'L')+' Thigh':.5},ep=.016,nx=7,ny=5,coupe=.22,creux=.07)
    else:
        # The patched giant: blades on one shoulder, on the back of the neck and down the spine, a fore-arm in steel, one knee; a heavy chain across the body.
        for q,(dx,w_) in enumerate(((.115,.120),(.190,.135),(.262,.115))): plaque(Y(dx,.925-.030*q,.03),(.25+.32*q,.95-.22*q,-.12),(1,-.4,0),w_,.070,{'R UpperArm':.15+.38*q,'R Clavicle':.85-.38*q},ep=.018+.004*(2-q),nx=9,ny=3,coupe=.22,creux=.085,de_=.16)
        for q in range(4): plaque(Y(0,.80-.070*q,.24),(0,.35-.22*q,1),(0,1,0),.150-.012*q,.070,{'Spine2':1} if q<2 else {'Spine1':1} if q<3 else {'Spine':1},ep=.026-.003*q,nx=9,ny=3,coupe=.22,creux=.09)
        for q in range(3): plaque(Y(-.355-.018*q,.565-.055*q,.125-.03*q),(-.85,.10,.30),(-.2,1,.35),.088-.006*q,.058,{'L Forearm':1},ep=.016,nx=8,ny=3,coupe=.18,creux=.085)
        plaque(Y(.175,.300,-.05),(.25,.12,-.95),(0,1,0),.092,.092,{'R Calf':.5,'R Thigh':.5},ep=.020,coupe=.30,creux=.07); plaque(Y(-.085,.665,-.10),(-.35,.05,-.93),(-.15,1,0),.120,.105,{'Spine2':.5,'Spine1':.5},ep=.018,coupe=.20,creux=.06)
        pts=[];ns=[];ww=[]; kd=cKDTree(P); N_=34; b_=W[:,[i for i,n_ in enumerate(B) if any(q in n_ for q in('UpperArm','Forearm','Hand'))]].sum(1); tr=BVHTree.FromPolygons(P.tolist(),F[(b_[F]<.45).all(1)].tolist())
        for i in range(N_):
            q=i/N_*2*math.pi; o_=np.array(Y(0,.655+.105*math.cos(q-.95),.055)); d_=np.array([math.sin(q),0,-math.cos(q)]); st_=o_+d_*.75; x=tr.ray_cast(Vector(st_),Vector(-d_),.9)
            if x[0] is None: continue
            j_=kd.query(np.array(x[0]),k=12)[1]; w=W[j_].mean(0); 
            for a_ in('L','R'):
                for b_ in('UpperArm','Forearm','Hand','Clavicle'): w[I['Spine2']]+=w[I[f'{a_} {b_}']]; w[I[f'{a_} {b_}']]=0
            pts.append(np.array(x[0]));ns.append(d_);ww.append(w/w.sum())
        # Same distance between two links.
        A_=np.array(pts+[pts[0]]); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A_,axis=0),axis=1))]; n_=int(L_[-1]/.062)//2*2; t_=np.linspace(0,L_[-1],n_,endpoint=False); it=lambda a:np.stack([np.interp(t_,L_,np.r_[a[:,c],a[:1,c]]) for c in range(a.shape[1])],1); chaine(it(np.array(pts)),it(np.array(ns)),it(np.array(ww)))
    print('  plaques, chaines, tissu',sum(len(v[1]) for v in PL),'triangles')
L0=leger(36000 if NOM=='behemoth' else 13000 if NOM=='colosse' else 12500); print('  leger %.0f s'%(time.time()-t0))
# The relief is read on the sculpture as it was made: the light copy goes back to that pose by its nearest point.
if not SIEN: kk=cKDTree(P); j=kk.query(L0[0])[1]; P0=P0[j]; Nn=N[j]; k_=1
else: P0=L0[0]; Nn=L0[1]
nor[:h_,:,:2]=relief(P0,Nn,L0[4],L0[2][L0[4]]); print('  relief %.0f s'%(time.time()-t0))
nor[:h_,:,2]=RU
full=np.clip(full,0,255); im=Image.fromarray(full.astype('u1')); im.save(D+f'f/p_{NOM}.webp',quality=86,method=5); Image.fromarray(np.clip(nor,0,255).astype('u1')).save(D+f'f/p_{NOM}_n.webp',quality=84,method=5); print('  images %.0f s'%(time.time()-t0))
PK=Paquet(); L=[]; fer=lambda u:np.clip(1.25-np.asarray(Image.fromarray((np.clip((abs(col[...,0]-col[...,2])<16)&(col.mean(-1)<70),0,1)*255).astype('u1')).resize((256,256),Image.BOX)).astype(float)[np.clip((u[:,1]*256).astype(int),0,255),np.clip((u[:,0]*256).astype(int),0,255)]/255*2.2,.1,1)
def plus(p,nn,u,w,f,mat):
    u=u*[1,VK]
    if not PL: return p,nn,u,w,f,mat
    V=np.vstack([v[0] for v in PL]); T_=np.vstack([v[1] for v in PL])+len(p); return np.vstack([p,V[:,:3]]),np.vstack([nn,V[:,3:6]]),np.vstack([u,V[:,6:8]]),np.vstack([w,*[v[2] for v in PL]]),np.vstack([f,T_]),np.concatenate([mat,*[v[3] for v in PL]])
S_=[L0,leger(11000 if NOM=='behemoth' else 4600)]
for l in S_: q=plus(*l,fer(l[2])); L.append(PK.met(q[0],q[1],q[2],q[3],q[4],plis(q[0],q[1],q[4],n=26),q[5])); print('  ',len(q[4]),'triangles',len(q[0]),'points %.0f s'%(time.time()-t0))
a=plus(*S_[1],fer(S_[1][2]))
for n,h in((3600 if NOM=='behemoth' else 1800,.0125),(1000 if NOM=='behemoth' else 680,.019)): p,nn,c,w,f,mm=loin(a[0],a[4],a[2][a[4]],a[3],a[5],im,n,h,ferme=2 if NOM=='behemoth' else 1,flou=1.1,vol=(np.vstack([Pc,*[v[0][:,:3] for v in PL]]),np.vstack([Fc,*[v[1]+len(Pc) for v in PL]]))); L.append(PK.met(p,nn,c,w,f,plis(p,nn,f),mm,couleur=True)); print('  ',len(f),'triangles',len(p),'points, ferme %.0f s'%(time.time()-t0))
open(D+f'sortie/{NOM}.bin','wb').write(PK.b); json.dump({'lod':L,'trou':0,'octets':len(PK.b)},open(D+f'sortie/{NOM}.json','w')); np.save(D+f'sortie/{NOM}_os.npy',X); print('FINI',NOM,'%.0f ko'%(len(PK.b)/1000),'%.0f s'%(time.time()-t0))
