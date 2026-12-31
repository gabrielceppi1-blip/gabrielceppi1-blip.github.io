"""verifie_ml.py <pret> : grille des collisions (25 cm) du parc et de ses batiments : ce qu'on atteint a pied, lignes de tir au vrai relief, points de bots -> bots_ml.json. Python de Blender (numba), 1 Go."""
import sys,os,json,math,numpy as np,resource
from numba import njit
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/';sys.path.insert(0,D+'donnees')
import lieu_ml as LB,plan_ml as PB
from scipy import ndimage as nd
PRET=sys.argv[1].rstrip('/')+'/';C=json.load(open(PRET+'m2_carte.json'));G=json.load(open(PRET+'m2_jeu.json'));H,S=LB.lis_sol(PRET+'m2_sol.bin.gz',C);AV=D+'donnees/avant_ml.npz'
if os.path.exists(AV):
    z=np.load(AV);b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
    if np.abs(H[b_]-z['H1']).max()<.02: H[b_]=z['H0'];S[(slice(None),)+b_]=z['S0']
ZL=LB.refait(H,S,G);PO,NBAT=LB.poses(H,ZL);json.dump(LB.ZB,open(D+'donnees/niveaux.json','w'))
E=.25;U0,V0,Z0=-70.,-62.,-8.;NU,NV,NZ=600,488,150
KITS={}
for f in ['ml_kit','ml_kit_meubles']+['entrepot_ml_'+n for n in(*PB.BAT,'etang','tunnel')]:
    j=json.load(open(D+'pret/'+f+'.json'));b=open(D+'pret/'+f+'.bin','rb').read()
    for n,a in j['assets'].items(): KITS[n]=(a,b)
src=open(D+'donnees/verifie_vt.py').read();_M={}
def nuage(n):
    if n not in _M:
        a,b=KITS[n];c=a['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype('f4');O=[np.zeros((0,3),'i4')]
        for t in T:
            l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.17)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(np.unique(np.round((t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))/.08).astype('i4'),axis=0))
        _M[n]=np.unique(np.concatenate(O),axis=0).astype('f4')*.08
    return _M[n]
V=np.zeros((NU,NV,NZ),bool)
for n,x,y,z,a in PO:
    u,v=PB.L(x,y);g=math.radians(a-PB.TOUR);c,s=math.cos(g),math.sin(g);Q=nuage(n);P=np.stack([Q[:,0]*c-Q[:,1]*s+u,Q[:,0]*s+Q[:,1]*c+v,Q[:,2]+z-ZL],1);I=np.floor((P-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True
uu,vv=np.meshgrid(U0+(np.arange(NU)+.5)*E,V0+(np.arange(NV)+.5)*E,indexing='ij');X_,Y_=PB.W(uu,vv);HZ=nd.map_coordinates(H,[LB.R_-Y_,X_+LB.R_],order=1)-ZL
solide=V.copy();gz=np.clip(np.round((HZ-Z0)/E).astype(int),1,NZ-12)
for i in range(NU):
    for j in range(NV): V[i,j,:gz[i,j]]=True
cor=np.zeros_like(solide)
for d in range(4,NZ): cor[:,:,d]=solide[:,:,d]
r=np.hypot(*np.mgrid[-1:2,-1:2])<=1.1;cor=nd.binary_dilation(cor,r[...,None])
exec('import numpy as np\nfrom numba import njit\n@njit(cache=False)\ndef inonde'+src.split('def inonde')[1].split('\n@njit')[0])
s0=PB.M(0,-13.);si,sj=int((s0[0]-U0)/E),int((s0[1]-V0)/E);vu=inonde(V,cor,si,sj,int(gz[si,sj]),5)
hors=np.zeros((NU,NV),bool);hors=~(PB.dpoly(uu,vv,PB.ENCEINTE)<1.);vu&=~hors[...,None];print('cellules atteintes',int(vu.sum()),'memoire',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo',flush=True)
def niv(n,lo,hi):
    m=PB.dpoly(uu,vv,PB.contour_b(n))<-.5;a,b=[int((LB.ZB[n]+k-Z0)/E) for k in(lo,hi)];return vu[...,a:b][m].any(1).sum()*E*E
print('m2 atteints : cave %d, rdc %d, etage %d, grenier %d, toit %d, chambres hautes'%tuple(niv('manoir',*q) for q in((-4,-2.6),(.7,1.6),(5.1,6.),(9.1,10.),(12.5,13.4))),'| ecuries dessous %d rdc %d foin %d | orangerie %d toit %d | remise %d haut %d | pigeonnier %d %d %d %d | gardien %d %d | jardinier %d %d'%tuple(niv(*q) for q in(('ecuries',-4,-2.6),('ecuries',-.1,.8),('ecuries',3.6,4.5),('orangerie',0,1),('orangerie',4.6,5.6),('remise',-.1,.8),('remise',3.3,4.2),('pigeonnier',0,.8),('pigeonnier',3.3,4.2),('pigeonnier',6.5,7.4),('pigeonnier',9.7,10.6),('gardien',0,.8),('gardien',2.9,3.8),('jardinier',0,.8),('jardinier',2.9,3.8))),flush=True)
# lignes de tir au sol, avec le relief
ok=np.zeros((NU,NV),bool);ii,jj=np.indices((NU,NV))
for d in(-1,0,1,2): ok|=vu[ii,jj,np.clip(gz+d,0,NZ-1)]
dehors=np.minimum.reduce([PB.dpoly(uu,vv,PB.contour_b(n)) for n in PB.BAT])>.6;ok&=dehors
@njit
def vues(V,gz,ok,P,nd_,E,lim):
    n=len(P);best=np.zeros(n,np.float32)
    for q in range(n):
        i0,j0=P[q];e0=gz[i0,j0]+6.4
        for d in range(nd_):
            ca,sa=np.cos(2*np.pi*d/nd_),np.sin(2*np.pi*d/nd_);t=int(lim/E)
            while t<620:
                x=int(i0+t*ca);y=int(j0+t*sa)
                if x<1 or y<1 or x>=ok.shape[0]-1 or y>=ok.shape[1]-1: break
                if ok[x,y]:
                    e1=gz[x,y]+5.4;libre=True
                    for s in range(3,t-2):
                        X=int(i0+s*ca);Y=int(j0+s*sa);z=int(e0+(e1-e0)*s/t)
                        if z<gz[X,Y] or z>=V.shape[2] or V[X,Y,max(0,z)]: libre=False;break
                    if libre and t*E>best[q]: best[q]=t*E
                t+=6
    return best
GA=PB.dpoly(uu,vv,PB.contour_b('gardien'));print('autour du gardien : atteint',int((vu.any(2)&(GA>0)&(GA<3)).sum()),'sur',int(((GA>0)&(GA<3)).sum()));P=np.argwhere(ok&(ii%6==0)&(jj%6==0));b=vues(solide,gz,ok,P,72,E,45.);print('PLACES AU SOL %d, vue > 45 m : %.1f %%, pire %.0f m'%(len(P),100*(b>0).mean(),b.max()),flush=True)
if 'eperon' in sys.argv:       # bouts de haie en plus, accroches aux haies et aux murs, la ou passent les longues vues du vrai relief
    Q=P[b>0];LG=[]
    @njit
    def tout(V,gz,ok,P,nd_,E,lim):
        o=[(0.,0.,0.,0.,0.,0.)]
        for q in range(len(P)):
            i0,j0=P[q];e0=gz[i0,j0]+6.4
            for d in range(nd_):
                ca,sa=np.cos(2*np.pi*d/nd_),np.sin(2*np.pi*d/nd_);t=int(lim/E);bt=0;be=0.
                while t<620:
                    x=int(i0+t*ca);y=int(j0+t*sa)
                    if x<1 or y<1 or x>=ok.shape[0]-1 or y>=ok.shape[1]-1: break
                    if ok[x,y]:
                        e1=gz[x,y]+5.4;libre=True
                        for s in range(3,t-2):
                            X=int(i0+s*ca);Y=int(j0+s*sa);z=int(e0+(e1-e0)*s/t)
                            if z<gz[X,Y] or z>=V.shape[2] or V[X,Y,max(0,z)]: libre=False;break
                        if libre: bt=t;be=e1
                    t+=6
                if bt: o.append((float(i0),float(j0),ca,sa,float(bt),be-e0))
        return np.array(o[1:])
    LG=tout(solide,gz,ok,Q,72,E,45.);AJ=json.load(open(D+'donnees/eperons.json'));e0=gz[LG[:,0].astype(int),LG[:,1].astype(int)]+6.4;x0,y0=LG[:,0]*E+U0,LG[:,1]*E+V0;T=LG[:,4]*E;viv=np.ones(len(LG),bool);DR_=[c for a,b_,t,w in PB.GAPS+[(PB.ENCEINTE[k],PB.ENCEINTE[(k+1)%23],t,w) for k,t,w,_ in PB.TROUS] for c in((a[0]+(b_[0]-a[0])*t,a[1]+(b_[1]-a[1])*t),)];OB=[(o[1],o[2],max(LB.TAILLE.get(o[0],(.6,.6)))) for o in LB.I if o[0].startswith(('ml_fon','ml_sta','ml_gr','ml_ton','ml_por'))]
    dl=lambda q,o:min(math.hypot(q[0]-c[0],q[1]-c[1]) for c in o)
    for tour in range(14):
        k=LG[:,0]*1e4+LG[:,1];kk=k[viv];u_,inv_,cnt=np.unique(kk,return_inverse=True,return_counts=True)
        if len(u_)<.085*len(P): break
        w=np.zeros(len(LG));w[viv]=1/cnt[inv_];best=(0,);SG=PB.segs()
        for a,b_ in SG:
            l=math.dist(a,b_)
            if l<2.4: continue
            e=((b_[0]-a[0])/l,(b_[1]-a[1])/l)
            for s in np.linspace(.4,l-.4,max(2,int(l/1.8))):
                p=(a[0]+e[0]*s,a[1]+e[1]*s)
                if dl(p,DR_)<2.: continue
                for sg in(1,-1):
                    for inc in(0,-.3,.3):
                        g=math.atan2(e[0]*sg,-e[1]*sg)+inc;d=(math.cos(g),math.sin(g))
                        for lo in(6.,4.8,3.6,2.8):
                            q=(p[0]+d[0]*lo,p[1]+d[1]*lo);R_=[(p[0]+d[0]*f_,p[1]+d[1]*f_) for f_ in(2.,lo*.6,lo)]
                            if any(float(PB.dpoly(*map(np.array,c),PB.ENCEINTE))>-.5 or min(float(PB.dseg(*map(np.array,c),A,B_)) for A,B_ in SG)<(1.5 if i<2 else 2.) or min(float(PB.dpoly(*map(np.array,c),PB.contour_b(n))) for n in PB.BAT)<2.6 or float(PB.dpoly(*map(np.array,c),PB.BASSIN))<2.4 or dl(c,DR_)<2.2 or any(math.hypot(c[0]-o[0],c[1]-o[1])<o[2]+1.1 for o in OB) for i,c in enumerate(R_)): continue
                            dx,dy=LG[:,2],LG[:,3];det=dx*d[1]-dy*d[0];ok_=abs(det)>.05;dd=np.where(ok_,det,1);t=((p[0]-x0)*d[1]-(p[1]-y0)*d[0])/dd;rr=((p[0]-x0)*dy-(p[1]-y0)*dx)/dd;i_=gz[int((q[0]+p[0]-2*U0)/2/E),int((q[1]+p[1]-2*V0)/2/E)];zz=e0+LG[:,5]*t/T;c=viv&ok_&(t>1.5)&(t<T-1.5)&(rr>0)&(rr<lo)&(zz<i_+10.2);v=(w*c).sum()/(lo+4)
                            if v>best[0]: best=(v,p,q,c)
                            break
        if len(best)<2: break
        viv&=~best[3];AJ.append(['h',[round(float(c),2) for c in best[1]],[round(float(c),2) for c in best[2]]]);PB.HAIES.append((tuple(best[1]),tuple(best[2])))
    json.dump(AJ,open(D+'donnees/eperons.json','w'));print('EPERONS',len(AJ),'places encore ouvertes (estime) %.1f %%'%(100*len(np.unique(k[viv]))/len(P)));sys.exit()
# points de bots : semis serre, relies par voisinage de marche
rg=np.random.default_rng(2);Q=np.argwhere(vu);mur=nd.distance_transform_edt(~cor.any(2)) if 0 else None;Q=Q[rg.permutation(len(Q))]
def semis(Q,cor,R,dedans_,r0,r1,E):
    Q=Q.tolist()
    grille={};out=[]
    for q in range(len(Q)):
        i,j,k=Q[q];li=False
        for a in(-1,0,1):
            for c in(-1,0,1):
                if cor[i+a,j+c,k+4] or cor[i+a,j+c,k+6]: li=True
        if li: continue
        r=r0 if dedans_[i,j] else r1;bon=True;ci,cj=i//16,j//16
        for a in(-1,0,1):
            for c in(-1,0,1):
                for m in grille.get((ci+a,cj+c),[-1]):
                    if m<0: continue
                    p=out[m]
                    if abs(p[2]-k)<6 and ((p[0]-i)**2+(p[1]-j)**2)*E*E<r*r: bon=False;break
        if bon:
            out.append((i,j,k))
            if (ci,cj) in grille: grille[(ci,cj)].append(len(out)-1)
            else: grille[(ci,cj)]=[len(out)-1]
    return np.array(out)
Q=Q[(Q[:,2]<NZ-12)];PT=semis(Q,cor,(NU,NV),~dehors,2.3,3.9,E)
@njit
def voisins(vu,PT):
    lab=np.full(vu.shape,-1,np.int64);F=np.empty((int(vu.sum())+len(PT)+9,3),np.int16);a=0;b=0;L=set()
    for q in range(len(PT)): i,j,k=PT[q];lab[i,j,k]=q;F[b]=(i,j,k);b+=1
    while a<b:
        i,j,k=F[a];a+=1;l=lab[i,j,k]
        for d in range(4):
            x=i+(1,-1,0,0)[d];y=j+(0,0,1,-1)[d]
            for z in range(max(0,k-2),min(vu.shape[2],k+3)):
                if vu[x,y,z]:
                    if lab[x,y,z]<0: lab[x,y,z]=l;F[b]=(x,y,z);b+=1
                    elif lab[x,y,z]!=l: L.add((int(min(l,lab[x,y,z])),int(max(l,lab[x,y,z]))))
    return L
LI=[(int(a),int(b)) for a,b in voisins(vu,PT.astype(np.int64))]
@njit
def droit(vu,p,q):
    n=int(np.hypot(q[0]-p[0],q[1]-p[1])*1.5)+1;k=p[2]
    for s in range(n+1):
        x=int(round(p[0]+(q[0]-p[0])*s/n));y=int(round(p[1]+(q[1]-p[1])*s/n));t=-9
        for d in(0,1,-1,2,-2):
            if vu[x,y,k+d]: t=k+d;break
        if t<0: return False
        k=t
    return abs(k-q[2])<3
PT=PT.astype(np.int64);DR=[droit(vu,PT[a],PT[b]) for a,b in LI];pa=list(range(len(PT)))
def tr(a):
    while pa[a]!=a: pa[a]=pa[pa[a]];a=pa[a]
    return a
O=[]
for (a,b),d in sorted(zip(LI,DR),key=lambda q:-q[1]):
    if d or tr(a)!=tr(b): O.append([a,b]);pa[tr(a)]=tr(b)
g=np.bincount([tr(i) for i in range(len(PT))]);inn=~dehors[PT[:,0],PT[:,1]];lz=PT[:,2]*E+Z0;ma=PB.dpoly(uu,vv,PB.contour_b('manoir'))[PT[:,0],PT[:,1]]<0
print('BOTS',len(PT),'points, dans les batiments',int(inn.sum()),'; manoir cave/rdc/etage/grenier/toit',[int((ma&(lz>a)&(lz<=b)).sum()) for a,b in((-9,-1),(-1,3),(3,8),(8,11.5),(11.5,20))],'liens',len(O),'droits %.0f %%'%(100*np.mean([DR[k] for k,q in enumerate(LI)])),'plus grand groupe',g.max(),'memoire',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
json.dump(dict(points=[[round(float(p[0]*E+U0+E/2),2),round(float(p[1]*E+V0+E/2),2),round(float(p[2]*E+Z0),2),2] for p in PT],liens=O,coffres=[],garde=[],cloture=[]),open(D+'donnees/bots_ml.json','w'))
