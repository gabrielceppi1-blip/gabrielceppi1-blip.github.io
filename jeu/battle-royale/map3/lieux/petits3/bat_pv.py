"""bat_pv.py [noms] : batiments, sol et petit kit du pont casse, du potager et des tuyaux (variable PV) -> pret/entrepot_pv_<nom>, pret/pv_kit. PV=pont bash py.sh bat_pv.py [pont peage sol] ; PV=potager [serre cabane sol kit] ; PV=tuyaux [pile baraque sol]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/petits3/donnees')
from formes_pv import *
import plan_pv as PL
from plan_pv import QUI
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits3/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pv_'+n;q=nor or c;MATL[m]=dict(couleur='pv_%s_col.webp'%c,relief='pv_%s_nor.webp'%q,rugosite_metal='pv_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_pv_bout','ind_im_enduit_pv_sciure';MATL[BOU]=dict(couleur='pv_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='pv_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_pv_plaf';MATL[PLAF]=dict(couleur='pv_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
X3,Y3=(1,0,0),(0,1,0);NOI='ind_noir'
import inspect;exec(inspect.getsource(huis).replace('PIE','BH'))      # panneaux de porte en bois miel
_bx=bx
def bx(B,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0,c=False,fil=None):
    """stone boxes: the courses stay level on the four sides"""
    if m!=PIB or r is not SOL: return _bx(B,r,x0,x1,y0,y1,z0,z1,m,f,t,c,fil)
    for k,o,x,a,b_ in(('y',(0,y0,0),X3,x0,x1),('Y',(0,y1,0),(-1,0,0),-x1,-x0),('x',(x0,0,0),(0,-1,0),-y1,-y0),('X',(x1,0,0),Y3,y0,y1)):
        if k in f: B.face(R(o,x,Z3),[(a,z0,0),(b_,z0,0),(b_,z1,0),(a,z1,0)],m)
    'Z' in f and B.face(SOL,[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],m);c and B.bloc(SOL,x0,x1,y0,y1,z0,z1,'xXyYZ')
# ---------------------------------------------------------------- formes de bois
def ba(B,a,b_,w,h,m=None,t=0,up=Z3,bouts=False): B.loin or B.barre(a,b_,up,w,h,m or POU,t,bouts)
def pot(B,x,y,z0,z1,w=.26,m=None,t=0,c=True): B.barre((x,y,z0),(x,y,z1),X3,w,w,m or POU,t,False);c and B.bloc(SOL,x-w/2,x+w/2,y-w/2,y+w/2,z0,z1,'xXyY')
def nap(B,Q,ds=None,ep=.15,m=None):
    """a flat piece of roof: shingles above, honey boards under"""
    Q=[u3(q) for q in Q];n=N3(np.cross(Q[1]-Q[0],Q[2]-Q[0]));n=n if n[2]>0 else -n;FA._tri(B,Q,m or TAV,0,n);B.bute(Q);B.loin or FA._tri(B,[q-n*ep for q in Q],ds or BH,0,-n)
def pn(B,x0,x1,ya,za,yb,zb): pan_ard(B,(x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb),(),BH,.15,TAV)
def riv(B,a,b_,h=.26,t=VE_): B.loin or B.barre(u3(a)-(0,0,.07),u3(b_)-(0,0,.07),Z3,.07,h,PE,t,True)
def ens(B,r,k,x,y,w,z=0.,dos=False):
    """a painted board with cream letters"""
    c=CEL[k];h=w*c[3]/c[2]
    if B.loin: return
    FA._bo(B,r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,z,z+.07,POU,'xXyYzZ');lettre(B,r,k,x,y,w,z+.082);dos and lettre(B,R(r.p(2*x,0,0),-r.x,r.y,-r.z),k,x,y,w,.012-z)
def garde_b(B,P,h=1.0,plein=False,t=VE_):
    """a wooden rail; plein: painted boards with a gap, bullets stop"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);ba(B,a+up,b_+up,.12,.07)
        if B.loin: continue
        r=R(a,(b_-a)/L,Z3);k=max(1,round(L/1.7));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.09,.09,POU,0,False) for i in range(k+1)];ba(B,a+(0,0,.12),b_+(0,0,.12),.06,.08)
        if plein: n=max(2,round(L/(.17 if B.pres else .34)));[FA._bo(B,r,L*(i+.12)/n,L*(i+.88)/n,.16,h-.05,-.015,.015,PE,'zZ',t) for i in range(n)]
        else: ba(B,a+up*.55,b_+up*.55,.05,.09)
def escal(B,p0,d,L,H,w=1.3,g=(1,1),t=VE_):
    """an open wooden stair. p0: middle of the foot, d: the way one climbs"""
    d=u3((d[0],d[1],0));q=u3((-d[1],d[0],0));p0=u3(p0);r=R(p0,d,q);S_=d*L+u3((0,0,H));n=round(H/(.19 if B.pres else .38))
    if B.loin: B.face(r,[(0,-w/2,0),(L,-w/2,H),(L,w/2,H),(0,w/2,0)],PLA)
    else: [B.barre(p0+q*e*(w/2-.04)-(0,0,.10),p0+q*e*(w/2-.04)-(0,0,.10)+S_,Z3,.07,.30,POU,0,True) for e in(-1,1)];[B.boite(r,L*i/n,L*(i+1)/n+.04,-w/2+.07,w/2-.07,H*(i+1)/n-.05,H*(i+1)/n,PLA,'xXzZ') for i in range(n)]
    B.bute([r.p(-.02,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(-.02,w/2,0)]);B.bute([r.p(-.02,w/2,-.25),r.p(L,w/2,H-.25),r.p(L,-w/2,H-.25),r.p(-.02,-w/2,-.25)])
    for e,on in zip((1,-1),g): on and garde_b(B,[p0+q*e*(w/2-.03),p0+q*e*(w/2-.03)+S_],.95)
def ferme_b(B,x,W,he,yr,zr,s=.2,avant=True):
    """a wooden truss across y: tie beam, rafters up to (yr, zr), two posts, two braces"""
    if B.loin: return
    ba(B,(x,-W,he),(x,W,he),s,s*1.4);f=lambda y:he+(zr-he)*(W-abs(y))/(W-yr)
    for e in((-1,1) if avant else (1,)):
        ba(B,(x,e*W,he),(x,e*yr,zr),s,s*1.2,None,0,X3);ba(B,(x,e*W*.45,he),(x,e*W*.45,f(W*.45)),s*.8,s*.8,None,0,X3)
        if B.pres: ba(B,(x,e*W*.45,he+.1),(x,e*W*.75,f(W*.75)-.05),s*.6,s*.6,None,0,X3);ba(B,(x,e*W*.45,he+.1),(x,e*yr*1.2,f(yr*1.2)-.1),s*.6,s*.6,None,0,X3)
    ba(B,(x,-yr,zr-.05),(x,yr,zr-.05),s*.8,s*.8)
def rondin(B,a,b_,ra,k=0):
    a,b_=u3(a),u3(b_);d=N3(b_-a);B.tube([a,b_],ra,ECO,12 if B.pres else 10,a0=k,a1=k+2*math.pi)
    if B.loin: return
    e=N3(np.cross(d,Z3));f=np.cross(d,e);n=12 if B.pres else 6;A=[k+2*math.pi*i/n for i in range(n)]
    for p,s in((a,-1),(b_,1)): P=np.array([p+(e*math.cos(t)+f*math.sin(t))*ra for t in(A if s>0 else A[::-1])]);B.tri(BOU,P,d*s,np.array([(.5+.485*math.cos(t),.5+.485*math.sin(t)) for t in(A if s>0 else A[::-1])]))
def fv(B,r,q,num=0,pierre=False,vol=False,t=VE_): verr(B,r,q,num,t,PIE if pierre else POU);vol and volets(B,r,q,VE_)
def lampion(B,r,x,y): FA.lanterne_mur(B,r,x,y,1.1,6.)
def murb(B,p,q,z0,z1,m,T=(),mi=None,ep=.22): return mur_p(B,p,q,z0,z1,m,T,ep,mi or BH)

LAU,ARL=_m('lau','lau',2.4),_m('ard','ard',2.2,None,'lau');TOI='ind_im_enduit_pv_toi';MATL[TOI]=dict(couleur='pv_toi_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[TOI]=2.
CRM='ind_im_enduit_pv_crm';MATL[CRM]=dict(couleur='pv_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[CRM]=1.6;BLE,VCL,ROB,CRE,GRI=18,11,3,8,5;ca=lambda a:np.cos(np.radians(a));sa=lambda a:np.sin(np.radians(a))
# ---------------------------------------------------------------- formes rondes
def grille(B,m,P,N,U,t=0,col=False):
    """a curved sheet: P, N [i,j,3], U [i,j,2]; the winding follows the normals"""
    P,N,U=np.asarray(P,float),np.asarray(N,float),np.asarray(U,float);a,b_=P.shape[:2];I=np.arange(a*b_).reshape(a,b_);q=[I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]];X=np.concatenate([np.stack([q[0],q[1],q[2]],-1).reshape(-1,3),np.stack([q[0],q[2],q[3]],-1).reshape(-1,3)]);V=P.reshape(-1,3);n=np.cross(V[X[:,1]]-V[X[:,0]],V[X[:,2]]-V[X[:,0]]);s=(n*N.reshape(-1,3)[X].mean(1)).sum()
    if s<0: X=X[:,::-1]
    ar=np.linalg.norm(n,axis=1)>1e-7;X=X[ar];m and B.tri(m,V,N.reshape(-1,3),U.reshape(-1,2),t,X)
    if col: [B.bute(V[x]) for x in X]
def pas_(B,l,k=1.): return max(1,int(math.ceil(l/((.75 if B.pres else 1.5 if B.moyen else 3.5)*k))))
def anneau(B,c,a0,a1,r0,r1,z0,z1,m,f='oih',mt=None,mb=None,t=0,n=None,plan=False,col=True,tt=None):
    """a piece of ring, angles in degrees; r0, r1: a radius or (bottom, top). f: o outside, i inside, h top, b bottom, e the two ends"""
    c=np.array((c[0],c[1]),float);R0=r0 if isinstance(r0,tuple) else (r0,r0);R1=r1 if isinstance(r1,tuple) else (r1,r1);n=n or max(1,pas_(B,math.radians(a1-a0)*max(R1)));A=np.linspace(a0,a1,n+1);C,S=ca(A),sa(A);k=COTE.get(m,1.);mt=mt or m;kt=COTE.get(mt,1.);mb=mb or mt;kb=COTE.get(mb,1.);tt=t if tt is None else tt
    pt=lambda r,z:np.stack([c[0]+C*r,c[1]+S*r,np.full(n+1,float(z))],1)
    for w,Rr,s in(('o',R1,1),('i',R0,-1)):
        if w in f and max(Rr)>.02:
            nz=(Rr[0]-Rr[1])/max(z1-z0,1e-6);N=np.stack([C*s,S*s,np.full(n+1,nz*s)],1)/math.hypot(1,nz);L_=np.radians(A)*max(Rr)/k;grille(B,m,[pt(Rr[0],z0),pt(Rr[1],z1)],[N,N],[np.stack([L_*s,np.full(n+1,-z0/k)],1),np.stack([L_*s,np.full(n+1,-z1/k)],1)],t,col)
    for w,z,i,s,M,K,T_ in(('h',z1,1,1,mt,kt,tt),('b',z0,0,-1,mb,kb,tt)):
        if w in f:
            a,b_=pt(max(R0[i],0),z),pt(R1[i],z);rm=(R0[i]+R1[i])/2;U=[a[:,:2]/K,b_[:,:2]/K] if plan else [np.stack([np.radians(A)*rm/K,np.full(n+1,-r/K)],1) for r in(R0[i],R1[i])];N=np.tile((0,0,float(s)),(n+1,1));grille(B,M,[a,b_],[N,N],U,T_,col)
    if 'e' in f:
        for a,s in((a0,-1),(a1,1)):
            r=R((c[0],c[1],0),(ca(a)*-s,sa(a)*-s,0),Z3);q=[(-s*R0[0],z0,0),(-s*R1[0],z0,0),(-s*R1[1],z1,0),(-s*R0[1],z1,0)];q=q if s<0 else q[::-1];B.face(r,q,m,t);col and B.bute([r.p(*p) for p in q])
def revol(B,c,prof,m,n=24,t=0,a0=0.,plat=False,inv=False,col=True,mm=1.):
    """a roof turned round an axis: prof = (radius, height) from the bottom up; plat: flat faces (octagon); inv: seen from below"""
    if B.loin and not plat: n=max(8,n//2)
    k=COTE.get(m,1.)*mm;A=np.linspace(a0,a0+360,n+1);rm=max(p[0] for p in prof);v=0.
    for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
        l=math.hypot(r1-r0,z1-z0);f=lambda a,r,z:np.array([c[0]+ca(a)*r,c[1]+sa(a)*r,z]);nn=lambda a:np.array([ca(a)*(z1-z0),sa(a)*(z1-z0),r0-r1])/l*(-1 if inv else 1)
        if plat:
            for a,b_ in zip(A,A[1:]): w=2*math.sin(math.radians((b_-a)/2));N=nn((a+b_)/2);N/=np.linalg.norm(N);grille(B,m,[[f(a,r0,z0),f(b_,r0,z0)],[f(a,r1,z1),f(b_,r1,z1)]],np.tile(N,(2,2,1)),[[(-w*r0/2/k,-v/k),(w*r0/2/k,-v/k)],[(-w*r1/2/k,-(v+l)/k),(w*r1/2/k,-(v+l)/k)]],t,col)
        else: N=np.array([nn(a) for a in A]);U=np.radians(A)*(round(rm*2*math.pi/k)*k/(2*math.pi) or .2)/k;grille(B,m,[[f(a,r0,z0) for a in A],[f(a,r1,z1) for a in A]],[N,N],[np.stack([U,np.full(n+1,-v/k)],1),np.stack([U,np.full(n+1,-(v+l)/k)],1)],t,col)
        v+=l
def paroi(B,c,Ro,z0,z1,N,T,m,mi,ep=.45,dec=0.):
    """a round, tapering stone wall with openings. T: (angle of the middle, z low, z high, width); the facets sit on multiples of 360/N + dec"""
    mb_,zm,mi=mi if isinstance(mi,tuple) else (mi,z0-1,mi);c=np.array(c,float);A=[dec+360/N*(k-.5) for k in range(N+1)];q=lambda a,z,e:np.array([c[0]+ca(a)*(Ro(z)-e),c[1]+sa(a)*(Ro(z)-e),z]);km,ki=COTE[m],COTE[mi];tour_=round(2*math.pi*Ro(z0)/km)*km/(2*math.pi)
    for k in range(N):
        a0,a1=A[k],A[k+1];am=(a0+a1)/2;H=[]
        for (ta,b0,b1,w) in T:
            if abs((ta-am+180)%360-180)<1: l=2*Ro((b0+b1)/2)*math.sin(math.pi/N);H.append((.5-w/2/l,.5+w/2/l,b0,b1))
        Fs=sorted({0.,1.,*[v for h in H for v in h[:2]]});dz=1.1 if B.pres else 2.4 if B.moyen else 99;Zs={z0,z1,*([zm] if zm>z0 else []),*[v for h in H for v in h[2:]]};Zs|={z for z in np.arange(z0+dz,z1-.3,dz) if all(abs(z-y)>.35 for y in Zs)};Zs=sorted(Zs)
        for e,M,kk,s in((0.,m,km,1),(ep,mi,ki,-1)):
            if B.loin and e: continue
            for f0,f1 in zip(Fs,Fs[1:]):
                for y0,y1 in zip(Zs,Zs[1:]):
                    fm,ym=(f0+f1)/2,(y0+y1)/2
                    if e: M=mb_ if ym<zm else mi;kk=COTE[M]
                    if any(h[0]<fm<h[1] and h[2]<ym<h[3] for h in H) and not B.loin: continue
                    p=lambda f,z:q(a0,z,e)*(1-f)+q(a1,z,e)*f;n_=lambda f:np.array([ca(a0+(a1-a0)*f)*s,sa(a0+(a1-a0)*f)*s,0.06*s]);u=lambda f,z:(s*math.radians(a0+(a1-a0)*f)*tour_/kk,-z/kk);grille(B,M,[[p(f0,y0),p(f1,y0)],[p(f0,y1),p(f1,y1)]],[[n_(f0),n_(f1)]]*2,[[u(f0,y0),u(f1,y0)],[u(f0,y1),u(f1,y1)]],0,True)
def rep_t(c,Ro,a,z): x=(-sa(a),ca(a),0);o=(c[0]+ca(a)*Ro(z)*math.cos(math.pi/18),c[1]+sa(a)*Ro(z)*math.cos(math.pi/18),0);return R(o,x,Z3)
def baie_t(B,r,w,z0,z1,kind,num=0,t=BLE,ep=.45,lamp=True):
    """the upright stone frame of an opening in a leaning wall, then its window or its door"""
    j=.2;e0=-ep-.2
    for a,b_ in((-w/2-j,-w/2),(w/2,w/2+j)): FA._bo(B,r,a,b_,z0-.02,z1,e0,.09,PIE,'xXyYzZ');B.bloc(r,a,b_,z0-.02,z1,e0,.09)
    FA._bo(B,r,-w/2-j-.08,w/2+j+.08,z1,z1+.27,e0,.14,PIE,'xXyYzZ');B.bloc(r,-w/2-j,w/2+j,z1,z1+.27,e0,.1);FA._bo(B,r,-w/2-j-(0 if kind=='p' else .08),w/2+j+(0 if kind=='p' else .08),z0-.16,z0,e0,.12 if kind=='p' else .2,PIE,'xXyYzZ');B.bloc(r,-w/2-j,w/2+j,z0-.16,z0,e0,.12)
    if kind=='p': huis(B,r,-w/2+.09,w/2-.09,z0,z1-.1,t,ep,False);B.loin and FA._bo(B,r,-w/2,w/2,z0,z1,0,.03,PE,'Z',t);lamp and lampion(B,r,w/2+.55,z0+1.55)
    else: verr(B,r,(-w/2,w/2,z0,z1),num,t,None)
def vis(B,c,a0,a1,r0,r1,z0,z1,t=BLE,rail=True):
    """a stair that turns along the wall"""
    n=round((z1-z0)/(.2 if B.pres else .4));A=np.linspace(a0,a1,n+1)
    if not B.loin:
        for i in range(n): z=z0+(z1-z0)*(i+1)/n;anneau(B,c,A[i]-1.,A[i+1],r0,r1,z-.07,z,PLA,'oihbe',None,None,0,2 if B.pres else 1,True,False);B.pres and anneau(B,c,A[i],A[i]+.6,r0+.05,r1-.03,z-(z1-z0)/n,z-.07,BH,'e',None,None,0,1,True,False)
        K=np.linspace(a0,a1,13 if B.pres else 7);Z=np.linspace(z0,z1,len(K));[B.barre((c[0]+ca(a)*(r0+.05),c[1]+sa(a)*(r0+.05),z-.16),(c[0]+ca(b_)*(r0+.05),c[1]+sa(b_)*(r0+.05),y-.16),Z3,.09,.32,POU,0,True) for a,b_,z,y in zip(K,K[1:],Z,Z[1:])]
    K=np.linspace(a0,a1,11);Z=np.linspace(z0,z1,11);q=lambda a,r,z:(c[0]+ca(a)*r,c[1]+sa(a)*r,z)
    for a,b_,z,y in zip(K,K[1:],Z,Z[1:]): B.bute([q(a,r0,z),q(a,r1,z),q(b_,r1,y),q(b_,r0,y)]);B.bute([q(a,r0,z-.25),q(b_,r0,y-.25),q(b_,r1,y-.25),q(a,r1,z-.25)])
    if rail: K=np.linspace(a0+4,a1,8);garde_b(B,[q(a,r0+.05,z0+(z1-z0)*(a-a0)/(a1-a0)) for a in K],.95)
def arches(B,p,q_,z0,z1,A,m,mi,ep=.5,x0=None,x1=None):
    """a wall with arched openings. A: (middle, width, springing height, rise)"""
    r,L=FA.repere(p,q_);x0=0. if x0 is None else x0;x1=L if x1 is None else x1;X=[x0];n=12 if B.pres else 6 if B.moyen else 2
    for xc,w,ys,f in A: X+=[xc-w/2,xc+w/2]
    X+=[x1]
    for a,b_ in zip(X[::2],X[1::2]):
        if b_-a<.02: continue
        B.nappe(r,a,b_,z0,z1,m,0,'plat',rangs=(z0,z0+.9));B.loin or B.nappe(r,a,b_,z0,z1,mi,0,'plat',rangs=(z0,),dz=-ep,envers=True);B.bloc(r,a,b_,z0,z1,-ep,0)
    for xc,w,ys,f in A:
        P=[(xc-w/2*math.cos(math.pi*i/n),ys+f*math.sin(math.pi*i/n)) for i in range(n+1)]
        for s in(-1,1): B.loin or FA._bo(B,r,*sorted((xc+s*w/2,xc+s*(w/2-.004))),z0,ys,-ep,0,m,'xX')
        for (xa,za),(xb,zb) in zip(P,P[1:]):
            B.face(r,[(xa,za,0),(xb,zb,0),(xb,z1,0),(xa,z1,0)],m);B.bute([r.p(xa,za,0),r.p(xb,zb,0),r.p(xb,z1,0),r.p(xa,z1,0)]);B.bute([r.p(xb,zb,-ep),r.p(xa,za,-ep),r.p(xa,z1,-ep),r.p(xb,z1,-ep)]);B.bute([r.p(xa,za,-ep),r.p(xb,zb,-ep),r.p(xb,zb,0),r.p(xa,za,0)])
            if B.loin: continue
            B.face(r,[(xb,zb,-ep),(xa,za,-ep),(xa,z1,-ep),(xb,z1,-ep)],mi);FA._tri(B,[r.p(xa,za,-ep),r.p(xb,zb,-ep),r.p(xb,zb,.07),r.p(xa,za,.07)],PIE,0,r.p((xc-(xa+xb)/2),ys-.6-(za+zb)/2,0)-r.o)
            k=1+.3/(w/2);kf=(f+.3)/f;o=lambda x,z:(xc+(x-xc)*k,ys+(z-ys)*kf);A_,B2=o(xa,za),o(xb,zb);B.face(r,[(xa,za,.07),(xb,zb,.07),(*B2,.07),(*A_,.07)],PIE);B.pres and FA._tri(B,[r.p(*A_,0),r.p(*B2,0),r.p(*B2,.07),r.p(*A_,.07)],PIE,0,r.p((xa+xb)/2-xc,(za+zb)/2-ys+.3,0)-r.o)
        for s in(-1,1): B.loin or [FA._bo(B,r,*sorted((xc+s*w/2,xc+s*(w/2+(.3 if (i%2) else .42)))),max(z0,-.1)+(ys-max(z0,-.1))*i/6,max(z0,-.1)+(ys-max(z0,-.1))*(i+1)/6-.012,-.02,.07,PIE,'xXyYZ') for i in range(6)]
    return r,L
def muret(B,P,h=.95,e=.5,g=3):
    """a dry-stone wall: rough courses, flat stones standing on top"""
    q=random.Random(g)
    for p,s in zip(P,P[1:]):
        r,L=FA.repere(p,s);r=r.a(0,0,e/2);n=max(1,round(L/(1.3 if B.pres else 2.6 if B.moyen else L)));ha=[h*q.uniform(.94,1.05) for _ in range(n+1)]
        for i in range(n):
            a,b_=L*i/n,L*(i+1)/n
            for zz,sg in((0.,1),(-e,-1)): Q=[(a,-.3,zz),(b_,-.3,zz),(b_,ha[i+1],zz-.05*sg),(a,ha[i],zz-.05*sg)];B.face(r,Q if sg>0 else Q[::-1],PIB)
            B.face(r,[(a,ha[i],-.05),(b_,ha[i+1],-.05),(b_,ha[i+1],.05-e),(a,ha[i],.05-e)],PIB)
        for x,sg in((0,-1),(L,1)): Q=[(x,-.3,0),(x,-.3,-e),(x,h,.05-e),(x,h,-.05)];B.face(r,Q if sg>0 else Q[::-1],PIB)
        B.bloc(r,0,L,-.3,h+.1,-e,0)
        if B.pres:
            x=.02
            while x<L-.08: w=min(q.uniform(.22,.42),L-x);FA._bo(B,r,x,x+w-.025,h-.06,h+q.uniform(.10,.17),-e-.03,.03,PIE if q.random()<.5 else PIB,'xXyYzZ');x+=w
        else: B.loin or FA._bo(B,r,0,L,h-.02,h+.13,-e-.02,.02,PIE,'xXyYzZ')
FLE='ind_im_enduit_pv_fleurs';MATL[FLE]=dict(couleur='pv_fleurs_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[FLE]=.8

# ---------------------------------------------------------------- matieres neuves
def _n(n,c,k,nom=None,rug=.95): m=nom or 'ind_im_enduit_pv_'+n;MATL[m]=dict(couleur='pv_%s_col.webp'%c,relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=rug,metal=0.,verre=False);COTE[m]=k;return m
BTN,CHO,TRC=_n('bet','bet',2.6),_n('chou','chou',1.),_n('trc','terre',2.2)
FRG,TOM,SAL,SOL_=['ind_grille_pv_'+k for k in('frange','tom','sal','soleil')]
for _k,_c in((FRG,'frange'),(TOM,'tom'),(SAL,'sal'),(SOL_,'soleil')): MATL[_k]=dict(couleur='pv_%s_col.webp'%_c,rugosite=.95,metal=0.,verre=False);COTE[_k]=1.
HAI=_m('hai','hai',.9,None,'eco');UP=u3((0,0,1.))
def deux(B,m,P,U,e=.012):
    """a leaf picture seen from both sides: two sheets back to back"""
    P=np.array(P,float);U=np.array(U,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);up=np.array([0.,0,1]);B.tri(m,P+n*e,up,U,0);B.tri(m,(P-n*e)[::-1],up,U[::-1],0)
def cartes(B,m,a,b_,h,l,d=0.): a,b_=u3(a),u3(b_);L_=np.linalg.norm(b_-a)/l;deux(B,m,[a,b_,b_+UP*h,a+UP*h],[(d,.998),(d+L_,.998),(d+L_,.002),(d,.002)])
def tole(B,p,q,z0,z1,t,T=(),ep=.12,mi=None):
    """a wall of painted corrugated iron with its openings"""
    r,L=FA.repere(p,q);B.nappe(r,0,L,z0,z1,PE,t,'plat' if not B.pres else 'onde',list(T),rangs=(z0,));blocs(B,r,L,z0,z1,T,ep)
    if not B.loin: B.nappe(r,ep*.4,L-ep*.4,z0,z1,mi or PLAF,0,'plat',list(T),rangs=(z0,),dz=-ep,envers=True);[B.tableau(r,*h,ep,PE,CREM) for h in T]
    return r,L
# ---------------------------------------------------------------- 1. LE PONT CASSE : trois arches en dos d'ane, celle du milieu est tombee
def pont(B):
    n=1. if B.pres else .5 if B.moyen else .28;h=lambda u:float(PL.tablier(abs(u)));Y=2.4;ZB=-3.9
    def arc(u,c,a,s,f): return s+f*math.sqrt(max(0.,1-((u-c)/a)**2))
    lo=lambda u:(arc(abs(u),6.9,2.1,-1.5,2.1) if 4.8<abs(u)<9. else ZB) if abs(u)>=3.2 else arc(abs(u),0.,3.2,-1.5,2.65)
    fin=dict(S=(1.95,2.75),N=(2.55,1.75))        # ou s'arrete la pierre, cote aval et amont, a l'ouest puis a l'est
    for s,k in((-1,0),(1,1)):
        # les flancs, d'un seul tenant du pied au parapet, coupes aux arches
        for cote,y in(('S',-Y),('N',Y)):
            e=fin[cote][k];r=R((0,y,0),X3 if y<0 else (-1,0,0),Z3);g=1 if y<0 else -1;U=sorted({e,3.2,4.8,9.,15.,*np.linspace(e,3.2,max(2,round(4*n))),*(6.9-2.1*np.cos(np.linspace(0,math.pi,max(4,round(16*n))+1))),*np.linspace(9.,15.,max(2,round(6*n)))})
            for a,b_ in zip(U,U[1:]):
                m=(a+b_)/2;f=lambda u,m=m:(arc(u,6.9,2.1,-1.5,2.1) if 4.8<m<9. else ZB) if m>3.2 else arc(u,0.,3.2,-1.5,2.65);top=lambda u:h(u)+(.92 if u>=e+.0 else 0);P=[(a,f(a)),(b_,f(b_)),(b_,top(b_)),(a,top(a))]
                Q=[(s*g*u,z,0) for u,z in P];Q=Q if s*g>0 else Q[::-1];B.face(r,Q,PIB);B.bute([r.p(*q) for q in Q])
                P2=[(a,h(a)-.02),(b_,h(b_)-.02),(b_,top(b_)),(a,top(a))];Q=[(s*g*u,z,-.36) for u,z in P2];Q=Q if s*g<0 else Q[::-1];B.face(r,Q,PIB);B.bute([r.p(*q) for q in Q])      # le parapet vu du tablier
                c0,c1=r.p(s*g*a,top(a),-.18),r.p(s*g*b_,top(b_),-.18);B.barre(c0+u3((0,0,.06)),c1+u3((0,0,.06)),Z3,.50,.13,PIE,0,B.pres)
            B.face(r,[(s*g*e,z,d) for z,d in((lo(e),0),(top(e),0),(top(e),-.36),(lo(e),-.36))][::(1 if s*g<0 else -1)],PIB)
            if not B.loin:      # claveaux : un sur deux depasse
                for c,a_,sp,f0,t0,t1 in((6.9,2.1,-1.5,2.1,0.,math.pi),(0.,3.2,-1.5,2.65,0.,math.acos(max(e,.1)/3.2)-.02)):
                    N=max(3,round((13 if c else 6)*(1 if B.pres else .6)));A=np.linspace(t0,t1,N+1)
                    for i,(x0,x1) in enumerate(zip(A,A[1:])):
                        q=lambda t,k_:(s*g*(c+a_*k_*math.cos(t)),sp+f0*k_*math.sin(t));kk=1.20 if i%2 else 1.27;d=.05 if i%2 else .09;x1=x1-.012;P=[q(x0,1.),q(x0,kk),q(x1,kk),q(x1,1.)];P=P if s*g>0 else P[::-1];B.face(r,[(*p,d) for p in P],PIE)
                        B.pres and [FA._tri(B,[r.p(*P[j],0),r.p(*P[(j+1)%4],0),r.p(*P[(j+1)%4],d),r.p(*P[j],d)],PIE,0,r.p((P[j][0]+P[(j+1)%4][0])/2,(P[j][1]+P[(j+1)%4][1])/2,0)-r.p(sum(p[0] for p in P)/4,sum(p[1] for p in P)/4,0)) for j in range(4)]
        # l'arche de cote et ce qui reste de celle du milieu, vues d'en dessous
        A=6.9-2.1*np.cos(np.linspace(0,math.pi,max(4,round(14*n))+1))
        for a,b_ in zip(A,A[1:]): FA._tri(B,[(s*u,y,arc(u,6.9,2.1,-1.5,2.1)) for u,y in((a,-Y),(b_,-Y),(b_,Y),(a,Y))],PIB,0,(s*(6.9-(a+b_)/2),0,-1.2));B.bute([u3((s*u,y,arc(u,6.9,2.1,-1.5,2.1))) for u,y in((a,-Y),(b_,-Y),(b_,Y),(a,Y))])
        for u,d in((4.8,1),(3.2,-1),(9.,-1)): q=[(s*u,-Y,ZB),(s*u,Y,ZB),(s*u,Y,-1.5),(s*u,-Y,-1.5)];FA._tri(B,q,PIB,0,(s*d,0,0));B.bute([u3(p) for p in q])
        # six bandes de tablier, chacune cassee a sa longueur
        E=np.linspace(-Y,Y,7);cas=[fin['S'][k],2.35,1.9,2.6,2.05,fin['N'][k]] if k==0 else [fin['S'][k],2.1,2.55,1.85,2.3,fin['N'][k]]
        for j,(y0,y1) in enumerate(zip(E,E[1:])):
            e=cas[j];U=sorted({e,3.2,*np.linspace(3.2,15.,max(3,round(12*n)))});ya,yb=max(y0,-Y+.36),min(y1,Y-.36)
            for a,b_ in zip(U,U[1:]):
                q=[(s*u,y,h(u)) for u,y in((a,ya),(b_,ya),(b_,yb),(a,yb))];FA._tri(B,q,DL,0,Z3);B.bute([u3(p) for p in q])
            V=np.linspace(e,3.2,4 if B.pres else 2)
            for a,b_ in zip(V,V[1:]): q=[(s*u,y,lo(u-1e-4)) for u,y in((a,y0),(b_,y0),(b_,y1),(a,y1))];FA._tri(B,q,PIB,0,(-s*.4,0,-1))
            q=[(s*e,y0,lo(e)),(s*e,y1,lo(e)),(s*e,y1,h(e)),(s*e,y0,h(e))];FA._tri(B,q,PIB,0,(-s,0,0));B.bute([u3(p) for p in q])
            for y in(y0,y1):
                o=cas[j-1] if y==y0 and j else cas[j+1] if y==y1 and j<5 else e
                if o>e+.02: q=[(s*e,y,lo(e)),(s*o,y,lo(o)),(s*o,y,h(o)),(s*e,y,h(e))];FA._tri(B,q,PIB,0,(0,-1 if y==y0 else 1,0))
            if B.pres:      # pierres qui depassent de la cassure
                q_=random.Random(j*7+k)
                for zz in(.2,.75,1.25): zc=lo(e)+(h(e)-lo(e))*zz/1.5;l=q_.uniform(.12,.34);bx(B,SOL,*sorted((s*(e-l),s*(e+.1))),y0+q_.uniform(.03,.12),y1-q_.uniform(.03,.12),zc-.14,zc+.14,PIE if q_.random()<.5 else PIB,'xXyYzZ')
        # piles : avant-becs pointus coiffes de pierre
        for g in(-1,1):
            yb,yp=g*Y,g*(Y+1.15);a,b_=s*3.2,s*4.8;c=s*4.
            for p,q in(((a,yb),(c,yp)),((c,yp),(b_,yb))): o=[(*p,ZB),(*q,ZB),(*q,-.75),(*p,-.75)];FA._tri(B,o,PIB,0,((p[0]+q[0])/2-c,g*.6,0));B.bute([u3(z) for z in o]);FA._tri(B,[(*p,-.75),(*q,-.75),(c,yb,.35)],PIE,0,((p[0]+q[0])/2-c,g*.6,.8))
        # bornes au bout du parapet
        for y in(-Y+.18,Y-.18): bx(B,SOL,s*15.05-.3,s*15.05+.3,y-.3,y+.3,-.5,1.2,PIB,'xXyY',0,True);bx(B,SOL,s*15.05-.37,s*15.05+.37,y-.37,y+.37,1.2,1.36,PIE,'xXyYzZ')
    # la passerelle de planches, d'un bord a l'autre du trou
    z=1.70;bx(B,SOL,-3.55,3.55,-.78,.78,z-.02,z,PLA,'Z') if B.loin else [bx(B,SOL,-3.55+i*.3,-3.55+i*.3+.275,-.8-(.05 if i%3==1 else 0),.8+(.06 if i%4==2 else 0),z-.055,z,PLA,'xXyYzZ',0,False,'y') for i in range(24)];B.bloc(SOL,-3.55,3.55,-.8,.8,z-.2,z);[ba(B,(-3.3,y,z-.14),(3.3,y,z-.14),.14,.17,None,0,Z3,True) for y in(-.55,.55)]
    [garde_b(B,[(-3.4,y,z),(3.4,y,z)],1.0) for y in(-.76,.76)]
    # l'arche tombee : deux rangs de blocs contre les piles, 2,3 m de passage au milieu ; deux gros morceaux dehors
    q=random.Random(4);G=[]
    for s in(-1,1):
        for i,y in enumerate((-2.9,-1.75,-.65,.5,1.6,2.8)): w,d,t=q.uniform(.75,1.0),q.uniform(.85,1.02),q.uniform(.55,.85);G.append((s*2.45,y,-3.3,q.uniform(-8,8),w,d,t+.1))
        G+=[(s*2.55,-1.2,-2.62 if s<0 else -2.7,s*12,.7,.9,.5),(s*2.55,1.1,-2.66,-s*9,.72,.95,.5)]
    G+=[(-1.75,-6.4,-3.3,24,1.5,.95,.85),(2.1,-7.6,-3.3,-18,1.2,.9,.7),(2.0,5.6,-3.35,15,1.55,1.0,.85),(-1.9,6.6,-3.35,-28,1.1,.9,.65)]
    for i,(x,y,z0,a,w,d,t) in enumerate(G): B.loin and i>11 or bx(B,sols(x,y,z0,a),-w/2,w/2,-d/2,d/2,0,t,PIE if i%3 else PIB,'xXyYZ',0,True)
    # la barriere de peage, levee, au bout est
    if not B.loin:
        x=15.9;pot(B,x,2.75,-.4,1.25,.2);a,b_=u3((x+.16,2.95,.9)),u3((x+.16,.85,5.2));n_=10;[B.barre(a+(b_-a)*i/n_,a+(b_-a)*(i+1)/n_,X3,.09,.13,PE,ROB if i%2 else CREM,True) for i in range(n_)];bx(B,SOL,x+.02,x+.3,2.95,3.4,.45,.95,PE,'xXyYzZ',VE_)
        for u,y in((-15.05,-2.22),(15.05,-2.22)): B.lampes.append((u,y,1.95,(1.6,1.15,.65),9.,False));B.pres and FA.lanterne_mur(B,R((u,y-.31,0),X3,Z3),0,.72,.9)
def peage(B):
    """stone toll house: porch on posts, slate roof, bell turret on the ridge"""
    X,Y,F0,F1,he,p=3.4,2.7,.04,3.0,4.85,1.05;hf=he+Y*p;zt=lambda y:he+p*(Y-abs(y));c=cotes((-X,X,-Y,Y));B.dedans.append((-X,-Y,X,Y,F0,6.4));t=VE_
    dalle_poly(B,rect(-X,X,-Y,Y),F0,.6,(),m=PLA,mb=PIB);dalle_poly(B,rect(-X+.2,X-.2,-Y+.2,Y-.2),F1,.2,[(-2.05,1.95,1.05,Y-.2)],m=PLA,mb=BH)
    RT=dict(S=[(4.25,5.55,F0,2.5),(1.,2.7,1.1,2.35),(1.35,2.35,F1+.45,F1+1.5),(4.4,5.4,F1+.45,F1+1.5)],N=[(5.4,6.3,1.3,2.4),(.5,1.4,1.3,2.4)])
    for i,(s,T) in enumerate(RT.items()):
        r,L=murb(B,*c[s],-.35,he-.05,PIB,T,PLAF,.3);[(verr(B,r,q,520+i*9+k,t,PIE),B.pres and volets(B,r,q,t)) for k,q in enumerate(T) if q[2]>1.2]
        if s=='S':
            huis(B,r,*T[0],t,.3);g=T[1];B.loin and FA._bo(B,r,*g,0,.02,PE,'Z',SOMBRE)
            if not B.loin: [FA._bo(B,r,*q,-.32,.06,POU,'xXyYzZ') for q in((g[0]-.12,g[0],g[2],g[3]),(g[1],g[1]+.12,g[2],g[3]),(g[0]-.2,g[1]+.2,g[3],g[3]+.18))];FA._bo(B,r,g[0]-.2,g[1]+.2,1.0,1.1,-.4,.42,PLA,'xXyYzZ');B.bloc(r,g[0]-.2,g[1]+.2,1.0,1.1,-.4,.42);[ba(B,r.p(x,.55,0),r.p(x,1.0,.34),.07,.08,None,0,X3) for x in(g[0],g[1])]
            B.loin or [FA._bo(B,r,*q,-.02,.08,PIE,'xXyYZ') for q in((3.96,4.16,-.2,2.6),(5.64,5.84,-.2,2.6),(3.9,5.9,2.6,2.84))]
    fn=lambda a:he-.12+p*(Y-abs(a-Y));WT=[(3.15,4.45,F0,2.5),(.7,1.6,1.3,2.4),(Y-.95,Y+.35,F1+.75,F1+2.1)];ET=[(.8,1.7,1.3,2.4),(Y-.5,Y+.5,F1+.75,F1+2.0)]
    for i,(s,T) in enumerate((('W',WT),('E',ET))):
        r,L=FA.repere(*c[s]);tympan(B,r,0,2*Y,-.35,fn,PIB,0,T,(PLAF,0),'plat',.3);[(verr(B,r,q,540+i*9+k,t,PIE)) for k,q in enumerate(T) if q[2]>1 and not(s=='W' and k==2)]
        if s=='W': huis(B,r,*T[0],t,.3);g=T[2];B.loin or [FA._bo(B,r,*q,-.32,.09,PIE,'xXyYzZ') for q in((g[0]-.2,g[0],g[2],g[3]),(g[1],g[1]+.2,g[2],g[3]),(g[0]-.28,g[1]+.28,g[3],g[3]+.24),(g[0]-.28,g[1]+.28,g[2]-.14,g[2]))];B.loin or [FA._bo(B,r,*q,-.02,.08,PIE,'xXyYZ') for q in((2.87,3.07,-.2,2.6),(4.53,4.73,-.2,2.6),(2.8,4.8,2.6,2.84))]
    if not B.loin:      # chaines d'angle, une pierre longue une courte
        for s in'SENW':
            r,L=FA.repere(*c[s])
            for i in range(12 if B.pres else 0): w=.42 if i%2 else .27;[FA._bo(B,r,*q,.0+i*.41-.02,.0+i*.41+.37,-.02,.05,PIE,'xXyYZ') for q in((-.05,w),(L-w,L+.05))]
    x0,x1,ye=-X-.45,X+.45,Y+.5;_pn=lambda *q:pan_ard(B,(q[0],q[2],q[3]),(q[1],q[2],q[3]),(q[1],q[4],q[5]),(q[0],q[4],q[5]),(),BH,.15,ARL)
    for s in(-1,1): _pn(x0,x1,s*ye,zt(ye),0,hf);riv(B,(x0,s*ye,zt(ye)),(x1,s*ye,zt(ye)),.18,CRE);[riv(B,(x,s*ye,zt(ye)),(x,0,hf),.22,CRE) for x in(x0,x1)]
    bx(B,SOL,x0,x1,-.13,.13,hf-.05,hf+.07,PE,'xXyYZ',ACI);ba(B,(x0+.1,0,hf-.26),(x1-.1,0,hf-.26),.18,.26)
    # le clocheton
    k=-1.5;bx(B,SOL,k-.55,k+.55,-.55,.55,hf-.75,hf+.35,BV,'xXyY');bx(B,SOL,k-.62,k+.62,-.62,.62,hf+.35,hf+.45,PE,'xXyYzZ',CRE)
    if not B.loin: [bx(B,SOL,k+a*.48-.06,k+a*.48+.06,b_*.48-.06,b_*.48+.06,hf+.45,hf+1.35,PE,'xXyY',CRE) for a in(-1,1) for b_ in(-1,1)];B.tour((k,0,hf+.62),[(.27,0),(.25,.05),(.17,.22),(.13,.42),(.05,.5),(0,.5)],PE,10,JAUNE)
    q=[(k+a*.85,b_*.85) for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))];[FA._tri(B,[(*q[i],hf+1.35),(*q[(i+1)%4],hf+1.35),(k,0,hf+2.75)],ARL,0,((q[i][0]+q[(i+1)%4][0])/2-k,(q[i][1]+q[(i+1)%4][1])/2,.6)) for i in range(4)];FA._tri(B,[(*a,hf+1.35) for a in q],BH,0,(0,0,-1));B.loin or [B.barre((*q[i],hf+1.36),(*q[(i+1)%4],hf+1.36),Z3,.06,.13,PE,CRE,True) for i in range(4)];B.loin or B.tour((k,0,hf+2.65),[(.08,0),(.11,.12),(.03,.22),(.02,.8),(0,.9)],PE,8,JAUNE)
    # la galerie devant : toit bas sur quatre poteaux
    ya=-Y-1.75;q=[(-X-.2,ya,2.62),(X+.2,ya,2.62),(X+.2,-Y+.02,3.3),(-X-.2,-Y+.02,3.3)];nap(B,q,None,.12,ARL);riv(B,q[0],q[1],.2,CRE);[riv(B,q[a],q[b_],.18,CRE) for a,b_ in((0,3),(1,2))];ba(B,(-X,ya+.2,2.53),(X,ya+.2,2.53),.15,.17)
    for x in(-X+.05,-.75,X-.05): pot(B,x,ya+.2,-.3,2.5,.17);B.pres and [ba(B,(x,ya+.2,2.),(x+s*.5,ya+.2,2.46),.09,.1,None,0,Y3) for s in(-1,1)]
    r=R((0,ya-.03,0),X3,Z3);ens(B,r,'pea',-1.9,2.98,2.0,.0,True);B.loin or [ba(B,(x,ya-.02,2.6),(x,ya-.02,3.2),.07,.07,None,0,X3) for x in(-2.7,-1.1)]
    # cheminee, escalier, etage
    bx(B,SOL,X-.72,X-.28,-.6,.6,F0,hf+.75,PIB,'xXyY',0,True);bx(B,SOL,X-.8,X-.2,-.68,.68,hf+.75,hf+.92,PIE,'xXyYzZ');B.pres and [B.tour((X-.5,y,hf+.92),[(.13,0),(.11,.36),(.14,.4),(.10,.41)],PE,8,FA.T_BRUN) for y in(-.28,.28)];B.loin or (bx(B,SOL,X-.95,X-.7,-.85,.85,F0+1.15,F0+1.33,POU,'xXyYzZ'),bx(B,SOL,X-.75,X-.715,-.42,.42,F0,F0+.95,NOI,'x'));B.pres and B.lampes.append((X-1.,0.,F0+.5,(1.6,.9,.4),4.5,False))
    escal(B,(2.05,1.72,F0),(-1,0),4.1,F1-F0,1.25,(1,0));garde_b(B,[(1.9,2.4,F1),(1.9,1.02,F1),(-1.95,1.02,F1)]);[ba(B,(x,-Y+.3,F1-.28),(x,1.02 if -2.05<x<1.95 else Y-.3,F1-.28),.16,.18) for x in(-2.6,-1.2,.2,1.5,2.5)]
    if B.pres: lampe(B,-1.2,-.7,F1-.26,1.9,8.);lampe_halle(B,.4,0.,5.9)
    bas_mur(B,(-X+.3,X-.3,-Y+.3,Y-.3),F0,[(.7,2.3,-4,-2),(-4,-2.5,-1.9,-.3),(2.6,3.4,-.75,.75)],0,.8,CREM,BV)
# ---------------------------------------------------------------- 2. LE POTAGER
def _arch(Y,f): Rr=(Y*Y+f*f)/(2*f);return lambda y:math.sqrt(max(0.,Rr*Rr-y*y))-Rr+f
def serre(B):
    """an old white glasshouse: two curved wings, a tall pavilion with its lantern, finials along the ridge"""
    F=.04;V=FA.CLAIR;tb=BLA;fer=lambda a,b_,w=.05,h=.07,up=Z3:B.loin or B.barre(a,b_,up,w,h,PE,tb,False);dalle_poly(B,rect(-8,8,-2.7,2.7),F,.4,(),m=DL,mb=PIB);[dalle_poly(B,rect(-2.6,2.6,*q),F,.4,(),m=DL,mb=PIB) for q in((-3.5,-2.7),(2.7,3.5))];NY=2.7;B.dedans.append((-8,-2.7,8,2.7,F,3.))
    def verre(P,n=None): FA._tri(B,P,PE,20,n) if B.loin else FA._tri(B,P,V,0,n)
    def socle(x0,x1,y0,y1): bx(B,SOL,x0,x1,y0,y1,-.35,.62,BRI,'xXyY',0,True);bx(B,SOL,x0-.04,x1+.04,y0-.04,y1+.04,.62,.72,PIE,'xXyYzZ')
    def corps(x0,x1,Y,zs,f,pas,porte):
        h=_arch(Y,f);n=6 if B.loin else 12;E=np.linspace(-Y,Y,n+1);xs=np.linspace(x0,x1,round((x1-x0)/pas)+1)
        for s in(-1,1):
            T=porte and s<0;segs=[(x0,-1.),(1.,x1)] if T else [(x0,x1)]
            for a,b_ in segs: socle(a,b_,s*Y-.13,s*Y+.13);verre([(a,s*Y,.72),(b_,s*Y,.72),(b_,s*Y,zs),(a,s*Y,zs)],(0,s,0));[B.bute_barre((a,s*Y,z),(b_,s*Y,z),.05) for z in(1.2,1.7)];fer((a,s*Y,1.55),(b_,s*Y,1.55),.05,.05)
            if T: verre([(-1.,s*Y,2.55),(1.,s*Y,2.55),(1.,s*Y,zs),(-1.,s*Y,zs)],(0,s,0));[bx(B,SOL,x-.08,x+.08,s*Y-.1,s*Y+.1,-.1,zs,PE,'xXyY',tb,True) for x in(-1.06,1.06)];fer((-1.,s*Y,2.5),(1.,s*Y,2.5),.1,.12)
            fer((x0,s*Y,zs),(x1,s*Y,zs),.12,.16);B.bute_barre((x0,s*Y,zs),(x1,s*Y,zs),.06)
            for x in xs:
                if not(T and abs(x)<.9): fer((x,s*Y,.72),(x,s*Y,zs),.07,.07,X3)
        for a,b_ in zip(E,E[1:]):
            za,zb=zs+h(a),zs+h(b_);P=[(x0,a,za),(x1,a,za),(x1,b_,zb),(x0,b_,zb)];verre(P,(0,(a+b_)/2,2.));B.bute([np.array(q) for q in P])
            if not B.loin: [B.barre((x,a,za),(x,b_,zb),X3,.07 if i%2==0 or not B.pres else .035,.08,PE,tb,False) for i,x in enumerate(np.linspace(x0,x1,2*(len(xs)-1)+1)) if B.pres or i%2==0]
        for a in E[1:-1][::2]: fer((x0,a,zs+h(a)),(x1,a,zs+h(a)),.045,.05)
        fer((x0,0,zs+f+.03),(x1,0,zs+f+.03),.14,.16)
        if B.pres: [B.tour((x,0,zs+f+.08),[(.045,0),(.06,.08),(.02,.16),(0,.34)],PE,6,tb) for x in xs]
        return h
    def bout(x,s,Y,zs,f,bas=None,porte=False):
        h=_arch(Y,f);E=sorted({*[round(float(v),3) for v in np.linspace(-Y,Y,9)],*((-.85,.85) if porte else ()),*((-NY,NY) if bas else ())})
        for a,b_ in zip(E,E[1:]):
            m=(a+b_)/2;d=porte and abs(m)<.85;z0=(lambda y:bas(y)) if bas and abs(m)<NY else (lambda y:2.42 if d else .72);P=[(x,a,z0(a)),(x,b_,z0(b_)),(x,b_,zs+h(b_)),(x,a,zs+h(a))]
            if P[2][2]-P[1][2]<.02 and P[3][2]-P[0][2]<.02: continue
            verre(P,(s,0,0));fer((x,b_,z0(b_)),(x,b_,zs+h(b_)),.05,.06,X3);fer((x,a,zs+h(a)),(x,b_,zs+h(b_)),.12,.16,X3)
            if not(bas and abs(m)<NY) and not d: socle(x-.13,x+.13,a,b_);[B.bute_barre((x,a,z),(x,b_,z),.05) for z in(1.2,1.7)]
        if porte:
            [bx(B,SOL,x-.1,x+.1,y-.08,y+.08,-.1,2.5,PE,'xXyYZ',tb,True) for y in(-.93,.93)];fer((x,-.95,2.42),(x,.95,2.42),.1,.14)
            for g in(-1,1): f_=R((x,g*.85,F+.02),(s*.98,g*.17,0),Z3);B.loin or ([FA._bo(B,f_,*q,-.025,.025,PE,'xXyYzZ',tb) for q in((0,.07,0,2.3),(.73,.8,0,2.3),(.07,.73,2.2,2.3),(.07,.73,.95,1.03),(.07,.73,0,.12))],FA._bo(B,f_,.07,.73,.12,.95,-.012,.012,PE,'zZ',VE_),B.bloc(f_,0,.8,0,2.3,-.03,.03))
        if not bas: fer((x,-Y,zs),(x,Y,zs),.1,.12)
        if B.pres: B.tour((x,0,zs+f+.05),[(.08,0),(.11,.12),(.04,.22),(.03,.7),(0,.8)],PE,8,tb)
    pas=1.35;hb=corps(-8.,-2.6,NY,2.35,1.6,pas,False);corps(2.6,8.,NY,2.35,1.6,pas,False);corps(-2.6,2.6,3.5,3.4,2.5,.87,True);[bout(s*8.,s,NY,2.35,1.6,None,True) for s in(-1,1)];[bout(s*2.6,s,3.5,3.4,2.5,lambda y:2.35+hb(y)) for s in(-1,1)]
    zc=5.75;bx(B,SOL,-1.3,1.3,-.6,.6,zc,zc+.75,PE if B.loin else V,'xXyY',tb if B.loin else 0);B.loin or [B.barre((x,y,zc-.1),(x,y,zc+.75),X3,.07,.07,PE,tb,False) for x in(-1.3,-.43,.43,1.3) for y in(-.6,.6)];hip(B,(-1.3,1.3,-.6,.6),zc+.75,.55,.22,VE_)
    # tables a semis des deux ailes, deux orangers en caisse, un bassin rond
    for s in(-1,1):
        for e in(-1,1):
            xa,xb=sorted((s*3.1,s*7.35));y=e*1.98;bx(B,SOL,xa,xb,y-.42,y+.42,.72,.80,BV,'xXyYzZ',0,True,'x');B.loin or [bx(B,SOL,x-.04,x+.04,y+q-.04,y+q+.04,F,.72,POU,'xXyY') for x in(xa+.15,(xa+xb)/2,xb-.15) for q in(-.34,.34)]
            if B.loin: continue
            for i,x in enumerate(np.arange(xa+.3,xb-.1,.80 if B.pres else 1.06)):
                for q in((-.2,.2) if B.pres else (0,)): B.tour((x,y+q,.80),[(.085,0),(.12,.17),(.13,.17),(.13,.2),(0,.19)],PE,7,FA.T_BRUN);(touffe(B,x,y+q,.96,.13,.13,.3,i,0,HAI if (i+e)%3 else FLE) if B.pres else bx(B,SOL,x-.13,x+.13,y+q-.13,y+q+.13,.97,1.2,HAI))
        x,y=s*1.75,1.95;bx(B,SOL,x-.38,x+.38,y-.38,y+.38,F,.72,PE,'xXyYZ',tb,True);B.loin or [B.tour((x+a*.36,y+b_*.36,F),[(.05,0),(.05,.8),(.07,.84),(0,.92)],PE,6,VE_) for a in(-1,1) for b_ in(-1,1)];B.barre((x,y,.7),(x,y,1.7),X3,.08,.08,POU,0,False);touffe(B,x,y,1.5,.62,.62,1.25,3,0,HAI)
    if not B.loin: anneau(B,(0,1.55),0,360,.55,.75,F-.1,.55,PIE,'oih',n=16 if B.pres else 8);anneau(B,(0,1.55),0,360,0.,.56,.3,.42,PE,'h',t=BLE,n=16 if B.pres else 8,col=False);B.tour((0,1.55,.1),[(.1,0),(.08,.8),(.3,.9),(.32,.95),(0,.95)],PIE,10)
    if B.pres: [lampe_halle(B,x,0,z) for x,z in((-5.3,3.7),(5.3,3.7),(0,5.6))]
def cabane(B):
    """gardener's hut: brick below, white boards above, a balcony, a steep shingle roof"""
    X,Y,F0,F1,he,p,G=2.3,2.1,.04,2.7,5.45,1.0,1.45;hf=he+X*p;zt=lambda x:he+p*(X-abs(x));c=cotes((-X,X,-Y,Y));B.dedans.append((-X,-Y,X,Y,F0,6.4));t=VE_
    dalle_poly(B,rect(-X,X,-Y,Y),F0,.6,(),m=DL,mb=PIB);dalle_poly(B,rect(-X,X,-Y,Y),F1,.2,(),m=PLA,mb=BH);RT=dict(S=[(1.15,2.45,F0,2.42),(3.1,4.0,1.2,2.2)],E=[(1.2,2.4,1.2,2.2)],N=[(1.7,2.9,1.2,2.2)],W=[])
    for i,(s,T) in enumerate(RT.items()):
        r,L=murb(B,*c[s],-.35,F1-.2,BRI,T,PLAF,.24);[verr(B,r,q,560+i*9+k,t,PIE) for k,q in enumerate(T) if q[2]>1];s=='S' and huis(B,r,*T[0],t,.24)
        B.loin or FA._bo(B,r,-.06,L+.06,F1-.22,F1+.04,-.05,.10,PE,'xXyYzZ',CRE)
    ST_=dict(S=[(2.3,3.5,F1,F1+2.3)],N=[(1.6,3.0,F1+.8,F1+1.9)],E=[(1.4,2.8,F1+.8,F1+1.85)],W=[(1.4,2.8,F1+.8,F1+1.85)])
    for i,(s,T) in enumerate(ST_.items()):
        if s in'EW': r,L=murb(B,*c[s],F1,he-.05,CRM,T,BV,.16)
        else: r,L=FA.repere(*c[s]);tympan(B,r,0,2*X,F1,lambda a:he-.12+p*(X-abs(a-X)),CRM,0,T,(BV,0),'plat',.16)
        [verr(B,r,q,580+i*9+k,t,POU) for k,q in enumerate(T) if q[2]>F1+.1];s=='S' and huis(B,r,*T[0],t,.16)
        if B.loin: continue
        for a in np.arange(0,L+.01,L/(16 if B.pres else 6)):      # couvre-joints des planches
            if not any(q[0]-.06<a<q[1]+.06 for q in T): FA._bo(B,r,a-.025,a+.025,F1+.04,(he-.1+(p*(X-abs(a-X)) if s in'SN' else 0)),-.01,.03,CRM,'xXZ')
        [FA._bo(B,r,*q,-.02,.08,PE,'xXyYZ',t) for q in((-.08,.08,F1,he),(L-.08,L+.08,F1,he))]
        s in'EWN' and B.pres and volets(B,r,T[0],t)
    y0,y1=-Y-G-.35,Y+.45;o=.35;ze=zt(X+o)
    for s in(-1,1): a,b_=((s*(X+o),y1,ze),(s*(X+o),y0,ze))[::-s];pan_ard(B,a,b_,(0,b_[1],hf),(0,a[1],hf),(),BH,.15,TAV);riv(B,(s*(X+o),y0,ze),(s*(X+o),y1,ze),.18,t);[riv(B,(s*(X+o),y,ze),(0,y,hf),.22,t) for y in(y0,y1)]
    bx(B,SOL,-.12,.12,y0,y1,hf-.05,hf+.07,PE,'xXyYZ',t);ba(B,(0,y0+.1,hf-.26),(0,y1-.1,hf-.26),.16,.24);B.loin or [ba(B,(s*X,y0+.15,he-.12),(s*X,-Y,he-.12),.14,.18) for s in(-1,1)]
    # le balcon, ses poteaux, l'escalier dehors a l'ouest
    ya=-Y-G;dalle_poly(B,rect(-X-1.45,X,ya,-Y),F1,.14,(),m=PLA,mb=BH);[pot(B,x,ya+.1,-.3,F1-.14 if x<-X-.5 else he-.2,.16) for x in(-X-1.35,-X+.08,X-.08)];ba(B,(-X-1.45,ya+.1,F1-.24),(X,ya+.1,F1-.24),.14,.2);garde_b(B,[(-X-1.4,ya+.06,F1),(X-.04,ya+.06,F1),(X-.04,-Y,F1)]);garde_b(B,[(-X-1.4,-Y,F1),(-X-1.4,ya+.06,F1)])
    escal(B,(-X-.76,2.15,0.),(0,-1),4.27,F1,1.2,(0,1));B.loin or [pot(B,-X-1.3,y,-.3,z,.12) for y,z in((-.9,1.75),)]
    r,_=FA.repere(*c['S']);[lampion(B,r,x,z) for x,z in((.62,1.5),)]
    B.loin or (B.tube([(0,.6,hf),(0,.6,hf+1.15)],.022,PE,6,SOMBRE),B.barre((-.55,.6,hf+.75),(.5,.6,hf+.75),Z3,.03,.05,PE,SOMBRE,True),FA._tri(B,[(.3,.61,hf+.55),(.85,.61,hf+.75),(.3,.61,hf+.95)],PE,ROB,(0,1,0)),FA._tri(B,[(.3,.59,hf+.55),(.85,.59,hf+.75),(.3,.59,hf+.95)],PE,ROB,(0,-1,0)))
    if not B.loin: bx(B,SOL,-X+.24,-X+.62,-1.6,1.7,.9,.96,PLA,'xXyYzZ',0,True,'y');bx(B,SOL,-X+.24,-X+.55,-1.6,1.7,1.55,1.6,PLA,'xXyYzZ',0,False,'y');B.pres and [B.tour((-X+.4,y,z),[(.085,0),(.12,.17),(.13,.2),(0,.19)],PE,7,FA.T_BRUN) for y in np.arange(-1.4,1.6,.42) for z in(.96,1.6)]
    if B.pres: lampe(B,.3,0,F1-.26,1.9,7.);lampe_halle(B,.3,0,5.7)
def chou(B,x,y,z,k,a):
    B.tour((x,y,z),[(.07*k,0),(.17*k,.07*k),(.18*k,.17*k),(.10*k,.27*k),(0,.29*k)],CHO,7)
    for i in range(5):
        g=a+i*2*math.pi/5;d,s=u3((math.cos(g),math.sin(g),0)),u3((-math.sin(g),math.cos(g),0));o=u3((x,y,z));q=[(.07,.03,.09,.0),(.27,.13,.17,.55),(.36,.10,.10,1.)]
        for (r0,h0,w0,v0),(r1,h1,w1,v1) in zip(q,q[1:]): P=np.array([o+(d*r0-s*w0+UP*h0)*k,o+(d*r1-s*w1+UP*h1)*k,o+(d*r1+s*w1+UP*h1)*k,o+(d*r0+s*w0+UP*h0)*k]);B.tri(CHO,P,N3(UP*1.-d*.25),np.array([(.5-w0*2.6,1-v0),(.5-w1*2.6,1-v1),(.5+w1*2.6,1-v1),(.5+w0*2.6,1-v0)]),0)
def soleil(B,x,y,z,h,q):
    g=math.radians(-112+q.uniform(-14,14));d=u3((math.cos(g)*.93,math.sin(g)*.93,.36));s=N3(np.cross(UP,d));v=np.cross(d,s);c=u3((x,y,z+h));r_=.23;B.tube([(x,y,z),tuple(c-d*.05)],.018,PE,4,VCL);P=[c+s*a*r_+v*b_*r_ for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))];deux(B,SOL_,P,[(.002,.498),(.998,.498),(.998,.002),(.002,.002)],.01)
    a0=q.uniform(0,6.28)
    for i in range(5 if B.pres else 2): a=a0+i*2.4;e=u3((math.cos(a),math.sin(a),0));f=np.cross(UP,e);o=u3((x,y,z+h*(.26+.13*i)));l=.40-.03*i;w=.19-.012*i;P=[o-f*w,o+e*l-f*w-UP*.17,o+e*l+f*w-UP*.17,o+f*w];deux(B,SOL_,P,[(.10,.995),(.10,.51),(.90,.51),(.90,.995)],.006)
def boule(B,x,y,z,r,m): B.tour((x,y,z-r),[(0,0),(.72*r,.28*r),(r,r),(.74*r,1.7*r),(0,2*r)],m,8 if B.pres else 6)
def carre(B,x,y,genre,g):
    """one vegetable bed, 6 x 3,4 m, boards round it, straight rows"""
    X,Y,z=3.,1.7,.2;q=random.Random(g);bx(B,SOL,x-X+.05,x+X-.05,y-Y+.05,y+Y-.05,0,z-.02,TRC,'Z')
    for a in((x-X,x+X,y-Y,y-Y+.07),(x-X,x+X,y+Y-.07,y+Y),(x-X,x-X+.07,y-Y,y+Y),(x+X-.07,x+X,y-Y,y+Y)): bx(B,SOL,*a,-.1,z+.05,BH,'xXyYZ',0,False)
    B.bloc(SOL,x-X,x+X,y-Y,y+Y,0,z)
    if B.loin: bx(B,SOL,x-X+.3,x+X-.3,y-Y+.3,y+Y-.3,0,dict(chou=.4,potiron=.35,salade=.45,tomate=1.6,soleil=2.0)[genre],HAI);return
    R_=np.linspace(-1.2,1.2,4)
    if B.pres:
        for r in R_: B.profil((x-X+.15,y+r,z-.06),(x+X-.15,y+r,z-.06),Z3,[(-.24,0),(.24,0),(.1,.1),(-.1,.1)],TRC,0)       # buttes
    if genre=='chou':
        for i,r in enumerate(R_):
            for u in np.arange(-2.5,2.6,.72 if B.pres else 1.44): chou(B,x+u+(.36 if i%2 else 0)-.18,y+r,z+.02,q.uniform(1.0,1.25),q.uniform(0,6))
    elif genre=='potiron':
        for i,r in enumerate((-.95,.05,1.05)):
            for u in np.arange(-2.3,2.4,1.15 if B.pres else 2.3): k=q.uniform(.85,1.25);v=x+u+(.4 if i%2 else 0)-.2;B.tour((v,y+r,z),[(.10*k,.0),(.25*k,.06*k),(.29*k,.17*k),(.22*k,.28*k),(.06*k,.30*k),(0,.26*k)],PE,10,ORANGE);B.pres and (B.barre((v,y+r,z+.26*k),(v+.03,y+r,z+.38*k),X3,.04,.04,PE,VCL,False),touffe(B,v+.55,y+r+.05,z,.26,.24,.26,int(k*99),0,HAI))
    elif genre=='salade':
        for r in R_:
            cartes(B,SAL,(x-2.75,y+r-.03,z),(x+2.75,y+r+.03,z),.40,1.26);B.pres and [cartes(B,SAL,(u,y+r-.21,z),(u,y+r+.21,z),.40,1.26,.005) for u in np.arange(x-2.54,x+2.7,.42)]
    elif genre=='tomate':
        for r in(-.85,.85):
            cartes(B,TOM,(x-2.75,y+r,z),(x+2.75,y+r,z),1.5,1.6)
            for u in np.arange(x-2.5,x+2.6,.84): B.pres and cartes(B,TOM,(u,y+r-.42,z),(u,y+r+.42,z),1.45,1.6,u);B.pres and [B.barre((u+.05,y+r+s*.3,z),(u+.05,y+r-s*.04,z+1.85),X3,.035,.035,BV,0,False) for s in(-1,1)]
            B.pres and B.barre((x-2.6,y+r,z+1.74),(x+2.7,y+r,z+1.74),Z3,.035,.035,BV,0,True)
    else:
        for i,r in enumerate(R_):
            for u in np.arange(-2.55,2.6,.62 if B.pres else .93): soleil(B,x+u+(.3 if i%2 else 0)-.15,y+r+q.uniform(-.05,.05),z,q.uniform(1.85,2.3),q)
def clos(B):
    """brick wall with three gateways, eight beds, the well, three cold frames"""
    XA,YA,h=18.,13.,1.85;ou=dict(S=(0.,1.5),E=(.6,1.4),W=(.6,1.4))
    def pan_(a,b_,fixe,axe):
        L=b_-a;f=(lambda u0,u1,e0,e1:(u0,u1,fixe+e0,fixe+e1)) if axe=='x' else (lambda u0,u1,e0,e1:(fixe+e0,fixe+e1,u0,u1));bx(B,SOL,*f(a,b_,-.15,.15),-.4,h,BRI,'xXyY',0,True);bx(B,SOL,*f(a,b_,-.22,.22),h,h+.12,PIE,'xXyYzZ')
        n=max(1,round(L/4.4))
        for i in range(1,n): u=a+L*i/n;bx(B,SOL,*f(u-.24,u+.24,-.24,.24),-.4,h+.1,BRI,'xXyY');bx(B,SOL,*f(u-.3,u+.3,-.3,.3),h+.1,h+.24,PIE,'xXyYzZ')
    def pil(x,y,H=2.35,w=.36): bx(B,SOL,x-w,x+w,y-w,y+w,-.4,H,BRI,'xXyY',0,True);bx(B,SOL,x-w-.07,x+w+.07,y-w-.07,y+w+.07,H,H+.16,PIE,'xXyYzZ');B.loin or B.tour((x,y,H+.16),[(.12,0),(.1,.07),(.2,.2),(.22,.32),(.14,.47),(0,.52)],PIE,10 if B.pres else 6)
    c,w=ou['S'];pan_(-XA,c-w,-YA,'x');pan_(c+w,XA,-YA,'x');pan_(-XA,XA,YA,'x')
    for k,x in(('W',-XA),('E',XA)): c,w=ou[k];pan_(-YA,c-w,x,'y');pan_(c+w,YA,x,'y');[pil(x,c+s*(w+.3)) for s in(-1,1)]
    [pil(s*1.8,-YA,2.6) for s in(-1,1)];[pil(x,y,2.1,.3) for x in(-XA,XA) for y in(-YA,YA)]
    # au sud : le nom sur une poutre ; a l'est et a l'ouest : arceau de fer et rosier
    if not B.loin: [pot(B,s*1.8,-YA,2.7,3.75,.15) for s in(-1,1)];ba(B,(-2.3,-YA,3.8),(2.3,-YA,3.8),.2,.2,None,0,Z3,True);[ens(B,q,'pot',0,3.28,2.7,.03) for q in(R((0,-YA-.04,0),X3,Z3),R((0,-YA+.04,0),(-1,0,0),Z3))]
    for x in(-XA,XA):
        A=np.linspace(0,math.pi,11 if B.pres else 6)
        for e in(-.28,.28): B.loin or B.tube([(x+e,.6+1.45*math.cos(a),2.35+.95*math.sin(a)) for a in A],.03,PE,5,VE_)
        if not B.loin: q_=random.Random(int(x));[boule(B,x+q_.uniform(-.14,.14),.6+(1.47+q_.uniform(-.05,.08))*math.cos(a),2.35+(1.0+q_.uniform(-.05,.08))*math.sin(a),q_.uniform(.2,.31),HAI) for a in np.linspace(-.12,math.pi+.12,17 if B.pres else 7)];B.pres and [B.tour((x+math.cos(b_)*.27,.6+(1.47+.3*math.sin(b_))*math.cos(a),2.33+(1.0+.3*math.sin(b_))*math.sin(a)),[(0,-.06),(.075,0),(0,.065)],PE,5,ROB) for a,b_ in((q_.uniform(.1,3.04),q_.uniform(-.6,3.7)) for _ in range(26))]
    for (x,y),k in zip([(x,y) for y in(-9.2,-3.9) for x in(-12.7,-5.6,5.6,12.7)],('chou','salade','potiron','chou','soleil','tomate','tomate','soleil')): carre(B,x,y,k,int(x*3+y*7))
    # le puits, au croisement
    y=.9;n=18 if B.pres else 10;anneau(B,(0,y),0,360,.62,.95,-.2,.78,PIB,'oi',n=n);anneau(B,(0,y),0,360,.56,1.02,.78,.9,PIE,'oihb',n=n);anneau(B,(0,y),0,360,0.,.62,.3,.36,PE,'h',t=BLE,n=n,col=False)
    [pot(B,s*.86,y,.85,2.55,.14) for s in(-1,1)];ba(B,(-1.05,y,2.52),(1.05,y,2.52),.12,.14,None,0,Z3,True)
    for s in(-1,1): nap(B,[(-1.25,y+s*.95,2.3),(1.25,y+s*.95,2.3),(1.25,y,3.2),(-1.25,y,3.2)],None,.07);[ba(B,(e*1.05,y+s*.8,2.38),(e*1.05,y,3.1),.08,.09,None,0,X3) for e in(-1,1)]
    B.loin or (B.tube([(-.8,y,1.75),(.8,y,1.75)],.09,POU,8),B.tube([(.95,y,1.75),(1.12,y,1.75),(1.12,y,1.45),(1.3,y,1.45)],.02,PE,5,SOMBRE),B.tube([(.1,y,1.7),(.1,y,1.18)],.014,PE,5,CRE),B.tour((.1,y,.86),[(.11,0),(.15,.3),(.13,.3),(.10,.05),(0,.05)],BV,9))
    # trois chassis de semis alignes contre le mur du nord-ouest
    for i in range(3):
        x=-15.6+i*1.9 if 0 else -16.4;yy=6.4+i*1.75;bx(B,SOL,x-.7,x+.7,yy-.65,yy+.65,-.1,.3,BH,'xXyY',0,True);bx(B,SOL,x-.64,x+.64,yy-.59,yy+.59,.1,.24,TRC,'Z');B.pres and cartes(B,SAL,(x-.55,yy,.2),(x+.55,yy,.2),.2,.7);P=[(x+.72,yy-.66,.3),(x+.72,yy+.66,.3),(x-.72,yy+.66,.55),(x-.72,yy-.66,.55)]
        for s in(-1,1): FA._tri(B,[(x-.7,yy+s*.65,.28),(x+.7,yy+s*.65,.28),(x-.7,yy+s*.65,.54)],BH,0,(0,s,0))
        FA._tri(B,[(x-.7,yy-.65,.28),(x-.7,yy+.65,.28),(x-.7,yy+.65,.54),(x-.7,yy-.65,.54)],BH,0,(-1,0,0));FA._tri(B,P,FA.CLAIR if not B.loin else PE,0 if not B.loin else 20,(.2,0,1));B.loin or [B.barre(P[a],P[b_],Z3,.06,.05,PE,BLA,True) for a,b_ in((0,1),(1,2),(2,3),(3,0))]
# ---------------------------------------------------------------- 3. LES TUYAUX
def buse(B,xa,xb,y,z,cl=1):
    """a concrete pipe one walks through: 2,4 m inside, 22 cm thick, its bell at the end cl (1: xb, -1: xa)"""
    ri,re,rb=1.2,1.42,1.60;n=24 if B.pres else 14 if B.moyen else 8;A=np.linspace(0,2*math.pi,n+1);C,S_=np.cos(A),np.sin(A);k=COTE[BTN]
    def cyl(x0,x1,r,s,col=True): X=[x0,(x0+x1)/2,x1] if x1-x0>2 and B.pres else [x0,x1];N=np.stack([0*A,C*s,S_*s],1);grille(B,BTN,[np.stack([0*A+x,y+C*r,z+S_*r],1) for x in X],[N]*len(X),[np.stack([A*re/k,0*A+x/k],1) for x in X],0,col)
    def bague(x,r0,r1,s): N=np.stack([0*A+s,0*A,0*A],1);grille(B,BTN,[np.stack([0*A+x,y+C*r,z+S_*r],1) for r in(r0,r1)],[N,N],[np.stack([(y+C*r)/k,-(z+S_*r)/k],1) for r in(r0,r1)],0,True)
    b0,b1=(xb-.5,xb) if cl>0 else (xa,xa+.5);cyl(xa,xb,ri,-1);cyl(*((xa,b0) if cl>0 else (b1,xb)),re,1);cyl(b0,b1,rb,1);bague(xa,ri,re if cl>0 else rb,-1);bague(xb,ri,rb if cl>0 else re,1);bague(b0 if cl>0 else b1,re,rb,-cl)
    if B.pres: [B.tube([(x,y+math.cos(a)*(re+.012),z+math.sin(a)*(re+.012)) for a in np.linspace(.15,math.pi-.15,13)],.02,PE,4,JAUNE) for x in(xa+(.7 if cl>0 else 3.3),)]
ZT=1.22
def pile(B):
    y0=1.42;zh=ZT+math.sqrt(2.84**2-1.42**2);[buse(B,-2.,2.,s*y0,ZT,s) for s in(-1,1)];buse(B,-2.,2.,0.,zh,-1)
    if not B.loin: [bx(B,SOL,x-.12,x+.12,*sorted((s*(y0+.72),s*(y0+1.32))),-.1,.34,POU,'xXyYZ') for s in(-1,1) for x in(-1.4,1.2)]
    # un palier de bois a hauteur du tuyau du haut, son escalier
    z=zh-1.2-.02;dalle_poly(B,rect(2.08,3.75,-.95,.95),z,.12,(),m=PLA,mb=BH);[pot(B,x,y,-.3,z-.12,.15) for x in(2.2,3.62) for y in(-.85,.85)];B.loin or [ba(B,(2.2,y,.35),(3.62,y,z-.35),.09,.1,None,0,Y3) for y in(-.85,.85)]
    escal(B,(3.72+3.75,0.,0.),(-1,0),3.75,z,1.3,(1,1));[garde_b(B,[(2.12,s*.9,z),(3.72,s*.9,z)]) for s in(-1,1)];[garde_b(B,[(3.72,s*.68,z),(3.72,s*.9,z)]) for s in(-1,1)]
def tranchee(B):
    ua,ub,va,vb=PL.TR;P=1.6
    for v,s in((va,-1),(vb,1)):       # planches de blindage, poteaux, garde-corps
        bx(B,SOL,ua+.05,ub-.05,*sorted((v+s*.02,v+s*.10)),-1.9,.07,BH,'xXyYZ',0,True,'x')
        if B.loin: continue
        for x in np.arange(ua+.6,ub-.3,1.68): zf=float(PL.fond(x,0));B.barre((x,v-s*.07,zf-.2),(x,v-s*.07,1.02 if 4.<x<16. else .12),X3,.14,.14,POU,0,True)
        [ba(B,(ua+.2,v-s*.03,z),(ub-.2,v-s*.03,z),.07,.16) for z in(-.35,)];garde_b(B,[(4.4,v+s*.06,.06),(15.7,v+s*.06,.06)],1.)
    for x in(6.6,13.6): [pot(B,x,v,-1.8,1.05,.18) for v in(va+.1,vb-.1)];ba(B,(x,va,1.14),(x,vb,1.14),.2,.2,None,0,Z3,True)
    buse(B,8.,12.,-8.55,-P-.2+1.42,1)
    B.pres and [bx(B,SOL,x-.1,x+.1,-8.55+s*.95-.3,-8.55+s*.95+.3,-1.7,-1.3,POU,'xXyYZ') for x in(8.7,11.) for s in(-1,1)]
def lignes(B):
    for v in(-8.6,-3.6,1.4):
        for x in(-14.2,-8.4): buse(B,x-2.,x+2.,v,ZT,1)
        if not B.loin: [bx(B,SOL,x+e-.12,x+e+.12,*sorted((v+s*.72,v+s*1.3)),-.1,.34,POU,'xXyYZ') for x in(-14.2,-8.4) for e in(-1.2,.8) for s in(-1,1)]
def baraque(B):
    """site office: two storeys under one wide roof, a gallery, a straight stair"""
    X,Y,F0,F1=3.6,1.5,.04,2.9;hf=6.35;p=.27;zt=lambda y:hf-p*abs(y);G=1.45;c=cotes((-X,X,-Y,Y));B.dedans.append((-X,-Y,X,Y,F0,5.9));t=VE_
    dalle_poly(B,rect(-X,X,-Y,Y),F0,.4,(),m=PLA,mb=BTN);dalle_poly(B,rect(-X,X,-Y,Y),F1,.2,(),m=PLA,mb=PLAF);RT=dict(S=[(4.4,5.7,F0,2.42),(1.,2.9,1.05,2.15)],E=[(.9,2.1,1.1,2.1)],N=[(1.2,2.4,1.2,2.1),(4.8,6.,1.2,2.1)],W=[])
    ST_=dict(S=[(1.75,3.05,F1,F1+2.35),(4.2,6.1,F1+.9,F1+2.0)],E=[(.9,2.1,F1+.9,F1+2.)],N=[(1.2,2.4,F1+.95,F1+2.),(4.8,6.,F1+.95,F1+2.)],W=[(.9,2.1,F1+.9,F1+2.)])
    for i,s in enumerate('SENW'):
        for k_,(D_,a,b_,co) in enumerate(((RT,-.3,F1-.1,CREM),(ST_,F1-.1,zt(Y)-.05,JAUNE))):
            T=D_[s];r,L=tole(B,*c[s],a,b_,co,T) if k_ else murb(B,*c[s],a,b_,BV,T,PLAF,.12);[verr(B,r,q,600+i*20+k_*8+k,t,None) for k,q in enumerate(T) if q[2]-(F1 if k_ else 0)>.5]
            for q in T:
                if q[2] in(F0,F1): huis(B,r,*q,t,.12)
                elif not B.loin: [FA._bo(B,r,*o,-.02,.07,PE,'xXyYzZ',BLA) for o in((q[0]-.1,q[0],q[2]-.1,q[3]+.1),(q[1],q[1]+.1,q[2]-.1,q[3]+.1),(q[0],q[1],q[3],q[3]+.1),(q[0]-.14,q[1]+.14,q[2]-.12,q[2]))]
        if not B.loin: [FA._bo(B,r,*o,-.02,.08,PE,'xXyYzZ',SOMBRE) for o in((0,L,F1-.2,F1+.02),(-.04,.1,-.3,zt(Y)-.1),(L-.1,L+.04,-.3,zt(Y)-.1))]
        if s in'EW': fn=lambda a:zt(a-Y)-.1;tympan(B,r,0,2*Y,zt(Y)-.06,fn,PE,JAUNE,(),(PLAF,0),'plat',.12)
    ys,yn=-Y-G-.45,Y+.5;x0,x1=-X-.5,X+.5;pan(B,(x0,ys,zt(ys)),(x1,ys,zt(ys)),(x0,0,hf),ACI,BH);pan(B,(x1,yn,zt(yn)),(x0,yn,zt(yn)),(x1,0,hf),ACI,BH);bx(B,SOL,x0,x1,-.15,.15,hf-.05,hf+.06,PE,'xXyYZ',ACI)
    # la galerie et l'escalier
    ya=-Y-G;dalle_poly(B,rect(-X-.05,X,ya,-Y),F1,.14,(),m=PLA,mb=BH);[pot(B,x,ya+.1,-.3,zt(ya+.1)-.12,.15) for x in(-X+.05,-1.15,1.25,X-.08)];ba(B,(-X,ya+.1,F1-.24),(X,ya+.1,F1-.24),.13,.2);garde_b(B,[(-X,ya+.06,F1),(X-.04,ya+.06,F1),(X-.04,-Y,F1)])
    escal(B,(-X-4.05,ya+.68,0.),(1,0),4.05,F1,1.25,(1,1))
    q=R((0,ya+.0,0),X3,Z3);ens(B,q,'cha',0,F1+.52,2.5,-.02);r,_=FA.repere(*c['S']);[lampion(B,r,*o) for o in((3.75,1.5),(1.15,F1+1.5))];FA.coffret(B,r,3.3,1.15) if B.pres else None
    if B.pres: [lampe(B,x,0,F1-.24,1.8,6.) for x in(-1.7,1.7)];[lampe_halle(B,x,0,5.55) for x in(-1.7,1.7)];[bx(B,SOL,x-.02,x+.02,Y-.14,Y-.12,1.2,2.0,PE,'y',CRE) for x in()]
# ---------------------------------------------------------------- les sols
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);ru,bk,bat=Z_['ru'],Z_['bk'],Z_['bat'];p=4. if B.pres else 8. if B.moyen else 40.;zb=lambda u,v:float(PL.hauteur(u,v))
    def pose_(G,m,z,pas):
        f=z if callable(z) else (lambda u,v:z)
        for g0 in sh.get_parts(G):
            if g0.is_empty: continue
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in(sh.get_parts(sh.constrained_delaunay_triangles(g)) if callable(z) or not(len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull)) else [g]): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],f(*c[:2])) for c in list(q.exterior.coords)[:-1]],Z3,m,0,bute=True)
    # UN SEUL SOL : rien l'un sur l'autre, jusqu'au pied des murs
    pose_(ru.difference(bat.buffer(-.06)),COU,0.,p);QUI!='potager' and pose_(bk,COU,zb,1. if B.pres else 2. if B.moyen else 5.)
    if not B.loin:      # la frange : la terre s'effiloche dans l'herbe sur 1,25 m
        LF=10.4
        for G,z in((sh.union_all([ru,bk]) if QUI=='tuyaux' else ru,lambda u,v:0.),)+(((bk,zb),) if QUI=='pont' else ()):
            for g in sh.get_parts(G):
                e=sh.geometry.polygon.orient(g).exterior;n=max(8,round(e.length/(1. if B.pres else 2.)));P=np.array([e.interpolate(i/n,normalized=True).coords[0] for i in range(n)]);T_=np.roll(P,-1,0)-np.roll(P,1,0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9;Nn=np.stack([T_[:,1],-T_[:,0]],1);Q=P+Nn*1.25;s=np.linspace(0,round(e.length/LF) or 1,n+1)
                for i in range(n):
                    j=(i+1)%n;m_=sh.Point((Q[i]+Q[j])/2)
                    if bat.distance(m_)<.9 or (ru.buffer(-.02) if z is zb else ru).distance(m_)<.02 or QUI=='pont' and z is not zb and abs(m_.x)<15.1 and abs(m_.y+2)<2.7: continue
                    q=np.array([(*P[i],z(*P[i])+.004),(*Q[i],z(*Q[i])+.012),(*Q[j],z(*Q[j])+.012),(*P[j],z(*P[j])+.004)]);B.tri(FRG,q,Z3,np.array([(s[i],.004),(s[i],.99),(s[i+1],.99),(s[i+1],.004)]),0)
    if QUI=='potager': clos(B)
    elif QUI=='tuyaux': lignes(B);tranchee(B)
def herbe(B):
    """only for the viewer: the grass, with the ravine or the trench in it"""
    f=lambda u,v:min(-.035,float(PL.ravin(u,v))-.06) if QUI=='pont' else -.035;E=[-220,*range(-34,35,1),220]
    if QUI=='potager': return quad(B,[(-220,-200,-.035),(220,-200,-.035),(220,200,-.035),(-220,200,-.035)],Z3,'ind_herbe2')
    for a,b_ in zip(E,E[1:]):
        for c,d in zip(E,E[1:]):
            if QUI=='tuyaux' and a>=0 and b_<=20 and c>=-13 and d<=-6: continue
            for q in(((a,c),(b_,c),(b_,d)),((a,c),(b_,d),(a,d))): quad(B,[(*k,f(*k)) for k in q],Z3,'ind_herbe2')
def banc(B):
    """park bench: green iron sides, honey slats; one sits looking towards -y"""
    if B.loin: bx(B,SOL,-.9,.9,-.25,.25,.38,.46,BV,'xXyYZ');return
    for x in(-.72,.72): bx(B,SOL,x-.03,x+.03,-.26,-.2,0,.42,PE,'xXyY',VE_);bx(B,SOL,x-.03,x+.03,.2,.26,0,.42,PE,'xXyY',VE_);bx(B,SOL,x-.03,x+.03,-.28,.28,.38,.43,PE,'xXyYzZ',VE_);B.barre((x,.22,.42),(x,.36,.92),X3,.06,.05,PE,VE_,True);B.pres and B.tube([(x,-.24,.42),(x,-.27,.62),(x,-.1,.66),(x,.26,.64)],.022,PE,6,VE_)
    [bx(B,SOL,-.95,.95,-.27+i*.125,-.17+i*.125,.43,.47,BV,'xXyYzZ',0,False,'x') for i in range(4)];[B.barre((-.95,.22+.14*k/.5+.0,.56+k),(.95,.22+.14*k/.5,.56+k),(0,-.27,.96),.03,.10,BV,0,True) for k in(.0,.14,.28)];B.bloc(SOL,-.95,.95,-.27,.27,0,.47);B.bloc(SOL,-.95,.95,.22,.36,.47,.95)
def tonneau(B): B.tour((0,0,0),[(.27,0),(.33,.22),(.36,.45),(.33,.7),(.28,.9),(.25,.9),(.25,.84),(0,.84)],BV,14);B.loin or [B.tour((0,0,z),[(r,0),(r+.012,.02),(r+.012,.06),(r,.08)],PE,14,VE_) for z,r in((.1,.305),(.3,.348),(.56,.352),(.76,.322))];B.bloc(SOL,-.3,.3,-.3,.3,0,.9)
KIT=dict(pv_banc=banc,pv_tonneau=tonneau)
BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            import json
            for n_,a in json.load(open(D+'../manoir/pret/ml_kit_meubles.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_chaisebureau':.48,'ml_mb_club':.55,'ml_mb_canape':.5,'ml_mb_lit_b':.62}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g

TOUS=dict(pont=dict(pont=pont,peage=peage,sol=sol),potager=dict(serre=serre,cabane=cabane,sol=sol),tuyaux=dict(pile=pile,baraque=baraque,sol=sol))[QUI]
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'herbe']:
        t0=time.time();nn=n+'_'+QUI if n in('sol','herbe') else n
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pv_kit' if n=='kit' else 'entrepot_pv_'+nn)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pv_'+nn,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for a in list(P_.assets.values())[:1] for c in a['parts']},'col',[a['col']['n'] for a in P_.assets.values()][:6],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1100:],flush=True)
