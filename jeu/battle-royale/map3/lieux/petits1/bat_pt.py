"""bat_pt.py [noms] : batiments, sol et petit kit des trois petits lieux (variable PT) -> pret/entrepot_pt_<nom>, pret/pt_kit. PT=moulin bash py.sh bat_pt.py [tour meunier sol] ; PT=bergerie [bergerie sol] ; PT=kiosque [kiosque buvette sol kit]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/petits1/donnees')
from formes_pt import *
import plan_pt as PL
from plan_pt import QUI
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits1/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pt_'+n;q=nor or c;MATL[m]=dict(couleur='pt_%s_col.webp'%c,relief='pt_%s_nor.webp'%q,rugosite_metal='pt_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_pt_bout','ind_im_enduit_pt_sciure';MATL[BOU]=dict(couleur='pt_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='pt_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_pt_plaf';MATL[PLAF]=dict(couleur='pt_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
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

LAU,ARL=_m('lau','lau',2.4),_m('ard','ard',2.2,None,'lau');TOI='ind_im_enduit_pt_toi';MATL[TOI]=dict(couleur='pt_toi_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[TOI]=2.
CRM='ind_im_enduit_pt_crm';MATL[CRM]=dict(couleur='pt_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[CRM]=1.6;BLE,VCL,ROB,CRE,GRI=18,11,3,8,5;ca=lambda a:np.cos(np.radians(a));sa=lambda a:np.sin(np.radians(a))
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
# ---------------------------------------------------------------- 1. LE VIEUX MOULIN : la tour, son toit qui tourne, ses ailes
def tour(B):
    F0,F1,F2,ZT=.04,3.5,6.8,9.6;Ro=lambda z:4.85-.098*z;Ri=lambda z:Ro(z)-.45;c=(0.,0.);N=18;B.dedans.append((-3.3,-3.3,3.3,3.3,F0,9.4));W_=[(270,F0,2.75,1.35),(90,F0,2.65,1.3),(270,F1,5.75,1.2),(90,F1+.95,F1+2.15,.95),(170,F1+1.0,F1+2.2,.95),(270,F2+.95,F2+2.1,.9),(90,F2+.95,F2+2.1,.9),(170,F2+.95,F2+2.1,.9),(10,F0+1.05,F0+2.2,.9)]
    paroi(B,c,Ro,-.4,ZT,N,W_,PIB,(PIB,F1-.1,PLAF),.45,10.);ouv=lambda b0,b1:[t for t in W_ if t[1]<b1 and t[2]>b0]
    for k,t in enumerate(W_): baie_t(B,rep_t(c,Ro,t[0],t[1]),t[3],t[1],t[2],'p' if t[3]>1.1 else 'f',300+k,lamp=t[1]<1)
    # bandeaux de pierre taillee, socle
    for z0,z1,d in((-.4,.55,.05),(F1-.28,F1-.02,.10),(F2-.2,F2+.02,.09),(ZT-.35,ZT,.13)):
        G=sorted(((t[0]-math.degrees((t[3]/2+.2)/4.8))%360,(t[0]+math.degrees((t[3]/2+.2)/4.8))%360) for t in W_ if t[1]<z1-.1 and t[2]>z0);E=[a for g in G for a in g] or None
        for a,b_ in (zip(E[1::2],E[2::2]+[E[0]+360]) if E else ((0,360),)): anneau(B,c,a,b_,(Ro(z0)-.2,Ro(z1)-.2),(Ro(z0)+d,Ro(z1)+d),z0,z1,PIE,'ohbe' if E else 'ohb',n=None if E else 36 if B.pres else 18,col=z1<1)
    # planchers, poutres, escaliers tournants
    anneau(B,c,0,360,0.,Ri(0)+.1,F0-.3,F0,PIE,'h',DL,n=18,plan=True)
    for z,h0,h1,r_i in((F1,130,225,2.5),(F2,326,425,2.15)):
        B.loin or anneau(B,c,h1,h0+360,0.,Ri(z)+.1,z-.2,z,PLA,'hbe',PLA,BH,n=24,plan=True);B.loin or anneau(B,c,h0,h1,0.,r_i,z-.2,z,PLA,'ohb',PLA,BH,n=6,plan=True);K=[*np.linspace(h0,h1-2,6)];pp=lambda a,r:(ca(a)*r,sa(a)*r,z);garde_b(B,[pp(h0,Ri(z)-.05),*[pp(a,r_i-.05) for a in K]],.95)
        if not B.loin: [ba(B,(-math.sqrt((2.45 if z<4 else Ri(z))**2-y*y),y,z-.34),(math.sqrt((Ri(z) if z<4 else 2.1)**2-y*y),y,z-.34),.2,.26) for y in(-1.15,1.15)]
    vis(B,c,110,225,2.55,3.95,F0,F1);vis(B,c,300,425,2.2,3.62,F1,F2);pot(B,0,0,1.5,9.9,.3)
    # la meule : bati, meule dormante, meule tournante, tremie, rouet de fosse
    if not B.loin:
        n=24 if B.pres else 10;[pot(B,x,y,F0,1.0,.2,None,0,False) for x in(-.72,.72) for y in(-.72,.72)];[ba(B,(-.95,y,1.06),(.95,y,1.06),.2,.18) for y in(-.72,.72)];[ba(B,(x,-.95,1.06),(x,.95,1.06),.18,.16) for x in(-.72,.72)]
        for z0,z1,ra,m in((1.14,1.40,1.05,PIE),(1.43,1.72,.98,PIB)): anneau(B,c,0,360,.0,ra,z0,z1,m,'oh',PIE,n=n,col=False)
        anneau(B,c,0,360,1.06,1.12,1.1,1.32,PE,'oihb',n=n,t=BLE,col=False)
        [B.barre((x*.75,y*.75,1.4),(x*.42,y*.42,2.2),Z3,.08,.08,POU,0,False) for x in(-1,1) for y in(-1,1)];anneau(B,c,45,405,(.18,.62),(.22,.66),1.95,2.5,BV,'oih',n=4,col=False)
        for z,ra in((2.85,.95),): anneau(B,c,0,360,ra-.2,ra,z,z+.16,BV,'oihb',n=n,col=False);[ba(B,(-ra*ca(a),-ra*sa(a),z+.08),(ra*ca(a),ra*sa(a),z+.08),.13,.12) for a in(20,110)];B.pres and [ba(B,(ca(a)*ra*.97,sa(a)*ra*.97,z-.13),(ca(a)*ra*.97,sa(a)*ra*.97,z+.02),.06,.06,None,0,X3) for a in range(0,360,15)]
    B.bloc(SOL,-.85,.85,-.85,.85,F0,1.75)
    # la calotte de bardeaux
    pr=[(4.42,ZT-.10),(3.55,ZT+1.05),(2.3,ZT+2.45),(.95,ZT+3.75),(.0,ZT+4.45)];revol(B,c,pr,TAV,24 if B.pres else 16);B.loin or revol(B,c,[(r-.12 if r>.1 else 0,z-.13) for r,z in pr],BH,18,inv=True,col=False);anneau(B,c,0,360,3.98,4.30,ZT-.30,ZT-.17,PE,'oihb',t=BLE,n=24 if B.pres else 12,col=False);B.loin or anneau(B,c,0,360,3.4,3.95,ZT-.02,ZT+.02,PIE,'h',n=18,col=False)
    B.tour((0,0,ZT+4.3),[(.16,0),(.2,.18),(.06,.34),(.03,1.2),(0,1.3)],PE,8,JAUNE)
    # la lucarne de l'arbre, sur le devant
    yh,zh=-4.75,ZT+1.05;w=.85
    for s in(-1,1): bx(B,SOL,*sorted((s*w,s*(w-.1))),yh,-1.6,ZT+.05,ZT+2.0,BH,'xXyY');nap(B,[(s*(w+.35),yh-.4,ZT+1.72),(0,yh-.4,ZT+2.85),(0,-.9,ZT+2.85),(s*(w+.35),-1.6,ZT+1.72)]);riv(B,(s*(w+.35),yh-.4,ZT+1.72),(0,yh-.4,ZT+2.85),.2,BLE);riv(B,(s*(w+.35),yh-.4,ZT+1.72),(s*(w+.35),-1.9,ZT+1.72),.16,BLE)
    r=R((0,yh,0),X3,Z3);[B.face(r,[(-w,ZT+.05,z),(w,ZT+.05,z),(w,ZT+2.02,z),(0,ZT+2.72,z),(-w,ZT+2.02,z)][::k],BH) for z,k in((0,1),(-.08,-1))];bx(B,SOL,-w-.1,w+.1,yh-.12,yh+.2,ZT-.12,ZT+.08,POU,'xXyYzZ')
    # l'arbre, le rouet, les quatre ailes
    a_,b_=u3((0,1.7,ZT+.75)),u3((0,-6.0,ZT+1.2));d=N3(b_-a_);B.loin or B.tube([a_,b_],.2,POU,10,bouts=True);H=a_+d*7.35;ex=u3(X3);ey=N3(np.cross(ex,d))*-1;ey=ey if ey[2]>0 else -ey
    if not B.loin:
        o=a_+d*2.6;K=np.linspace(0,360,(24 if B.pres else 10)+1);ro=lambda g,ra:o+(ex*ca(g)+ey*sa(g))*ra;[B.barre(ro(g,1.12),ro(k,1.12),d,.16,.2,BV,0,False) for g,k in zip(K,K[1:])];[ba(B,ro(g,1.1),ro(g+180,1.1),.14,.16,None,0,d) for g in(0,90)];B.pres and [B.barre(ro(g,1.12)-d*.08,ro(g,1.12)-d*.28,ex,.06,.06,POU,0,False) for g in K[:-1]]
        ba(B,(-3.7,1.2,ZT+.35),(3.7,1.2,ZT+.35),.28,.4);ba(B,(-2.9,-2.6,ZT+.62),(2.9,-2.6,ZT+.62),.26,.34)
        B.tube([H-d*.45,H+d*.2],.34,PE,10,BLE,True);B.pres and B.tour(H+d*.2-(0,0,.0),[(.0,-.1),(.12,0),(0,.1)],PE,8,JAUNE)
    for g in(45,135,225,315):
        u=ex*ca(g)+ey*sa(g);v=ex*-sa(g)+ey*ca(g);tw=math.radians(13);v2=v*math.cos(tw)-d*math.sin(tw);n=N3(np.cross(u,v2));n=n if n@d>0 else -n;P=lambda s,w,e=0.:H+u*s+v2*w+n*e
        if B.loin: B.face(R(H,u,v2),[(0,-.12,0),(8.3,-.09,0),(8.3,.09,0),(0,.12,0)],POU);
        else: B.barre(P(0,0),P(4.4,0),n,.24,.26,POU,0,True);B.barre(P(4.2,0),P(8.4,0),n,.16,.18,POU,0,True)
        S0,S1,w0,w1=1.75,8.2,.10,1.85
        if not B.loin:
            for w in(-.45,.95,w1): B.barre(P(S0,w,-.02),P(S1,w,-.02),n,.05,.06,POU,0,False)
            for k in range(15 if B.pres else 8): s=S0+(S1-S0)*k/(14 if B.pres else 7);B.barre(P(s,-.47,-.03),P(s,w1+.02,-.03),n,.05,.05,POU,0,False)
        m_=6 if B.pres else 2;S=np.linspace(S0+.1,S1-1.0 if g in(45,225) else S1-.1,8 if B.pres else 3);Wd=np.linspace(w0,w1-.03,m_+1);bo=lambda w,s:.05+.13*math.sin(math.pi*(w-w0)/(w1-w0))*(.6+.4*math.sin(s*2.1))
        for e,sg in((0.,1),(-.012,-1)): grille(B,TOI,[[P(s,w,bo(w,s)+e) for w in Wd] for s in S],[[N3(n-v2*.35*math.cos(math.pi*(w-w0)/(w1-w0)))*sg for w in Wd] for s in S],[[(w/2,-s/2) for w in Wd] for s in S])
    # la queue : la grande poutre qui sert a tourner le toit vers le vent
    e0,e1=(0,3.6,ZT+.45),(0,10.9,.75);B.barre(e0,e1,X3,.24,.28,POU,0,True);B.bute_barre(u3(e0),u3(e1),.12)
    if not B.loin:
        [B.barre((s*2.9,3.0,ZT+.12),(0,9.3,2.55),X3,.15,.17,POU,0,True) for s in(-1,1)];[B.barre((s*.95,10.5,.02),(0,10.5,1.25),X3,.12,.12,POU,0,False) for s in(-1,1)];ba(B,(-.75,10.5,.4),(.75,10.5,.4),.1,.12)
    # le balcon du premier : on y tire a l'abri des planches
    a0,a1,r1=221,319,6.05;anneau(B,c,a0,a1,Ro(F1)-.1,r1,F1-.18,F1,PLA,'ohbe',PLA,BH,plan=True);q=lambda a,r,z:(ca(a)*r,sa(a)*r,z);K=np.linspace(a0+1,a1-1,8);garde_b(B,[q(a0+1,Ro(F1)+.05,F1),*[q(a,r1-.1,F1) for a in K],q(a1-1,Ro(F1)+.05,F1)],1.,True,BLE)
    B.loin or [(ba(B,q(a,Ro(2.2)-.05,2.25),q(a,r1-.25,F1-.2),.16,.18),ba(B,q(a,Ro(3.2),F1-.27),q(a,r1-.05,F1-.27),.15,.17)) for a in(226,248,292,314)]
    if B.pres: [lampe_halle(B,x,y,z) for x,y,z in((-1.6,-1.9,F1-.35),(1.7,1.8,F2-.35))];B.lampes.append((0.,-1.,F2+2.2,(1.4,1.2,.9),10.,False))
    r=rep_t(c,Ro,270,F2);ens(B,r,'mou',0,F1+3.02 if 0 else F2-.62,2.7,.05)
# ---------------------------------------------------------------- la maison du meunier
def meunier(B):
    X,Y,F0,F1,he,p=4.2,3.,.04,3.1,5.05,1.02;hf=he+Y*p;zt=lambda y:he+p*(Y-abs(y));c=cotes((-X,X,-Y,Y));B.dedans.append((-X,-Y,X,Y,F0,6.5));xg,g,pg=-1.1,1.6,1.25;t=BLE
    dalle_poly(B,rect(-X,X,-Y,Y),F0,.7,(),m=PLA,mb=PIB);dalle_poly(B,rect(-X+.2,X-.2,-Y+.2,Y-.2),F1,.2,[(-2.1,1.95,1.32,Y-.2)],m=PLA,mb=BH)
    fe=lambda *Q:[(x-.55,x+.55,1.3,2.6) for x in Q];RT=dict(S=[(4.75,6.05,F0,2.5)]+fe(1.55,3.35,7.35),E=[],N=[(6.6,7.8,F0,2.45)]+fe(1.3),W=fe(2.0,4.3))
    for i,(s,T) in enumerate(RT.items()):
        r,L=murb(B,*c[s],-.3,F1,PIB,T,PLAF);[verr(B,r,q,320+i*9+k,t,PIE) for k,q in enumerate(T) if q[2]>1];s in'SW' and B.pres and [volets(B,r,q,t) for q in T if q[2]>1];FA.soubassement(B,r,L,-.2,.42,.03,PIE,[q[:2] for q in T if q[2]<1])
        if s in'SN': huis(B,r,*T[0],t);B.loin or [FA._bo(B,r,*q,-.02,.08,PIE,'xXyYZ') for q in((T[0][0]-.3,T[0][0]-.09,-.1,T[0][3]+.1),(T[0][1]+.09,T[0][1]+.3,-.1,T[0][3]+.1),(T[0][0]-.36,T[0][1]+.36,T[0][3]+.1,T[0][3]+.32))]
        B.loin or FA._bo(B,r,-.08,L+.08,F1-.16,F1+.1,-.02,.09,POU,'xXyYZ')
    # etage de planches, pignon de facade
    for a,b_,T in((-X,xg-g,[]),(xg+g,X,[(1.4,2.4,F1+.38,F1+1.22)])): r,L=murb(B,(a,-Y),(b_,-Y),F1,he-.05,BH,T,BV);[verr(B,r,q,350,t,POU) for q in T]
    r,L=FA.repere((xg-g,-Y),(xg+g,-Y));T=[(1.,2.2,F1+.75,F1+2.05)];tympan(B,r,0,2*g,F1,lambda a:he-.12+pg*(g-abs(a-g)),BH,0,T,(BV,0),'plat',.22);verr(B,r,T[0],351,t,POU);B.pres and (volets(B,r,T[0],t),bx(B,SOL,xg-.7,xg+.7,-Y-.36,-Y-.04,F1+.42,F1+.66,POU,'xXyYzZ'),touffe(B,xg,-Y-.2,F1+.60,.6,.14,.28,5,0,FLE));B.loin or [FA._bo(B,r,a-.1,a+.1,F1+.1,he-.1,-.01,.07,POU,'xXZ') for a in(.02,2*g-.02)]
    T=[(3.6,4.6,F1+.38,F1+1.22)];r,L=murb(B,*c['N'],F1,he-.05,BH,T,BV);verr(B,r,T[0],352,t,POU)
    for s in'EW': r,L=FA.repere(*c[s]);T=[(1.0,1.9,F1+.8,F1+2.0),(4.1,5.,F1+.8,F1+2.)] if s=='E' else [(2.45,3.55,F1+.8,F1+2.1)];tympan(B,r,0,2*Y,F1,lambda a:he-.12+p*(Y-abs(a-Y)),BH,0,T,(BV,0),'plat',.22);[verr(B,r,q,355+k,t,POU) for k,q in enumerate(T)];B.loin or [FA._bo(B,r,a-.1,a+.1,F1+.1,he,-.01,.07,POU,'xXZ') for a in(.1,2*Y-.1)]
    x0,x1,ye=-X-.65,X+.65,Y+.5;[pn(B,a,b_,-ye,zt(ye),0,hf) for a,b_ in((x0,xg-g),(xg+g,x1))];pn(B,x0,x1,ye,zt(ye),0,hf);zc=he+g*pg;yv=-(Y-(zc-he)/p);ze=he-.5*pg;yb=-Y-.5*pg/p;ya=-Y-.8
    for s in(-1,1): nap(B,[(xg+s*g,-Y,he),(xg,yv,zc),(xg,0,hf),(xg+s*g,0,hf)]);nap(B,[(xg+s*(g+.5),ya,ze),(xg,ya,zc),(xg,yv,zc),(xg+s*(g+.5),yb,ze)]);riv(B,(xg+s*(g+.5),ya,ze),(xg,ya,zc),.22,t);riv(B,(xg+s*(g+.5),ya,ze),(xg+s*(g+.5),yb,ze),.18,t)
    for a,b_ in((x0,xg-g),(xg+g,x1)): riv(B,(a,-ye,zt(ye)),(b_,-ye,zt(ye)),.18,t)
    [riv(B,(x,e*ye,zt(ye)),(x,0,hf),.22,t) for x in(x0,x1) for e in(-1,1)];riv(B,(x0,ye,zt(ye)),(x1,ye,zt(ye)),.18,t);bx(B,SOL,x0,x1,-.13,.13,hf-.05,hf+.06,PE,'xXyYZ',t);bx(B,SOL,xg-.12,xg+.12,ya,yv,zc-.05,zc+.06,PE,'xXyYZ',t);ba(B,(x0+.1,0,hf-.25),(x1-.1,0,hf-.25),.18,.26)
    # auvent de la porte, cheminee, four a pain rond contre le pignon
    xd=-X+5.4;nap(B,[(xd-1.15,-Y-1.35,2.72),(xd+1.15,-Y-1.35,2.72),(xd+1.15,-Y+.02,3.3),(xd-1.15,-Y+.02,3.3)]);riv(B,(xd-1.15,-Y-1.35,2.72),(xd+1.15,-Y-1.35,2.72),.18,t);[ba(B,(xd+s*1.,-Y,1.95),(xd+s*1.,-Y-1.2,2.62),.11,.12,None,0,X3) for s in(-1,1)]
    bx(B,SOL,X-.75,X-.2,-.7,.7,F0,9.1,PIB,'xXyYZ',0,True);bx(B,SOL,X-.83,X-.12,-.78,.78,9.1,9.28,PIE,'xXyYzZ');B.pres and [B.tour((X-.47,y,9.28),[(.14,0),(.12,.38),(.15,.42),(.10,.43)],PE,8,FA.T_BRUN) for y in(-.32,.32)];B.loin or (bx(B,SOL,X-.95,X-.7,-.95,.95,F0+1.15,F0+1.33,POU,'xXyYzZ',0,False,'y'),bx(B,SOL,X-.77,X-.74,-.5,.5,F0,F0+1.0,NOI,'x'));B.pres and B.lampes.append((X-1.,0.,F0+.5,(1.6,.9,.4),4.5,False))
    anneau(B,(X,0.),-90,90,0.,1.45,-.3,1.55,PIB,'o',n=10 if B.pres else 5);anneau(B,(X,0.),-90,90,0.,(1.72,.12),1.5,2.75,TAV,'o',n=10 if B.pres else 5);B.loin or anneau(B,(X,0.),-90,90,1.42,1.72,1.44,1.5,PIE,'ob',n=10 if B.pres else 5,col=False)
    escal(B,(2.2,2.08,F0),(-1,0),4.3,F1-F0,1.4,(1,0));garde_b(B,[(1.95,2.75,F1),(1.95,1.28,F1),(-2.05,1.28,F1)]);[ba(B,(x,-2.8,F1-.29),(x,1.3 if -2.1<x<2. else 2.8,F1-.29),.16,.18) for x in(-3.,-1.4,.3,2.1)];[ba(B,(x,-2.75,he-.05),(x,2.75,he-.05),.15,.2) for x in(2.9,)]
    if B.pres: lampe(B,-1.9,-.8,F1-.26,1.9,8.);lampe_halle(B,-1.2,0.,6.4)
    bas_mur(B,(-X+.22,X-.22,-Y+.22,Y-.22),F0,[(.4,2.,-4,-2),(-3.7,-2.2,2,4),(3,4,-.9,.9)],0,.8,CREM,BV)
# ---------------------------------------------------------------- 2. LA BERGERIE
def bergerie(B):
    X,Y,F,F1,he,p=13.,4.,.04,3.05,3.75,.86;hf=he+Y*p;zt=lambda y:he+p*(Y-abs(y));c=cotes((-X,X,-Y,Y));g,pg=2.75,1.12;t=ROB;B.dedans.append((-X,-Y,X,Y,F,6.5));LA=LAU;_pn=lambda *q:pan_ard(B,(q[0],q[2],q[3]),(q[1],q[2],q[3]),(q[1],q[4],q[5]),(q[0],q[4],q[5]),(),BH,.15,LA)
    dalle_poly(B,rect(-X,X,-Y,Y),F,.6,(),m=SCI,mb=PIE)
    # facade : cinq grandes arches, contreforts
    A=[(xc+X,w,ys,f) for xc,w,ys,f in((-10.4,2.6,1.75,.85),(-5.6,2.6,1.75,.85),(5.6,2.6,1.75,.85),(10.4,2.6,1.75,.85))];r,L=arches(B,*c['S'],-.3,he-.05,A[:2],PIB,PIB,.5,0.,X-g);arches(B,*c['S'],-.3,he-.05,A[2:],PIB,PIB,.5,X+g,2*X);arches(B,*c['S'],-.3,2.98,[(X,3.3,1.7,1.0)],PIB,PIB,.5,X-g,X+g)
    for x in(-12.75,-8.,-3.15,3.15,8.,12.75):
        q=R((x,-Y,0),X3,Z3);
        if B.loin: continue
        Q=[(-.32,-.3),(.32,-.3)];FA._bo(B,q,-.34,.34,-.3,1.9,0,.62,PIB,'xXyZ');B.bloc(q,-.34,.34,-.3,1.9,0,.62);FA._tri(B,[q.p(-.34,1.9,.62),q.p(.34,1.9,.62),q.p(.34,2.75,0),q.p(-.34,2.75,0)],PIE,0,(0,-1,.6));[FA._tri(B,[q.p(s*.34,1.9,.62),q.p(s*.34,2.75,0),q.p(s*.34,1.9,0)],PIB,0,(s,0,0)) for s in(-1,1)]
    # pignon du milieu : la porte a foin et sa potence
    r2,_=FA.repere((-g,-Y),(g,-Y));T=[(1.95,3.55,F1+.02,5.15)];tympan(B,r2,0,2*g,2.98,lambda a:he-.12+pg*(g-abs(a-g)),PIB,0,T,(BV,0),'plat',.3)
    if not B.loin:
        [FA._bo(B,r2,*q,-.32,.07,POU,'xXyYzZ') for q in((1.79,1.95,F1,5.3),(3.55,3.71,F1,5.3),(1.7,3.8,5.15,5.38),(1.7,3.8,F1-.18,F1+.02))]
        for x,s in((1.95,-1),(3.55,1)): f=r2.a(x,F1+.05,.05).ry(math.radians(-100 if s<0 else -80));FA._bo(B,f,0,.78,0,2.0,-.03,.03,BV,'xXyYzZ');[FA._bo(B,f,0,.78,y,y+.14,z0,z0+.02,PE,'xXyYzZ',t) for y in(.15,1.7) for z0 in(.03,-.05)]
        ba(B,(0,-Y-1.55,6.0),(0,-Y+.4,6.0),.18,.22,None,0,Z3,True);B.pres and (B.tube([(0,-Y-1.4,5.9),(0,-Y-1.4,4.3)],.016,PE,5,SOMBRE),B.tour((0,-Y-1.4,4.05),[(0,0),(.09,.04),(.1,.2),(.04,.28),(0,.28)],PE,8,ACI));[lampion(B,r,X+s*2.15,2.0) for s in(-1,1)]
        ens(B,r2,'ber',g,3.32 if 0 else 2.72,.1,.06) if 0 else None
    # mur du fond, pignons
    NT=[(4.4,5.7,F,2.5),(20.3,21.6,F,2.5)]+[(x-.45,x+.45,1.45,2.3) for x in(1.8,8.2,11.6,14.6,17.8,24.2)];r,L=murb(B,*c['N'],-.3,he-.05,PIB,NT,PIB,.4);[verr(B,r,q,400+k,t,PIE) for k,q in enumerate(NT[2:])];FA.descente(B,r,.4,.0,he-.3)
    for q in NT[:2]: huis(B,r,*q,t,.4);B.loin or [FA._bo(B,r,*k,-.02,.08,PIE,'xXyYZ') for k in((q[0]-.3,q[0]-.09,-.1,q[3]+.1),(q[1]+.09,q[1]+.3,-.1,q[3]+.1),(q[0]-.36,q[1]+.36,q[3]+.1,q[3]+.34))]
    fn=lambda a:he-.12+p*(Y-abs(a-Y));ET=[(1.85,3.55,F1,5.45)];WT=[(.9,3.1,F,2.6),(3.3,4.7,F1+.75,F1+1.95)]
    for s,T in(('E',ET),('W',WT)):
        r,L=FA.repere(*c[s]);tympan(B,r,0,2*Y,-.3,fn,PIB,0,T,(PIB,0),'plat',.4);[verr(B,r,q,420+k,t,PIE) for k,q in enumerate(T) if q[2]>1 and q[2]!=F1];B.loin or [FA._bo(B,r,*k,-.42,.08,PIE,'xXyYzZ') for q in T if q[2] in(F,F1) for k in((q[0]-.22,q[0],q[2],q[3]),(q[1],q[1]+.22,q[2],q[3]),(q[0]-.3,q[1]+.3,q[3],q[3]+.26))]
        if s=='E': huis(B,r,ET[0][0]+.09,ET[0][1]-.09,F1,5.35,t,.4,False);lampion(B,r,4.2,F1+1.75)
    # escalier de pierre dehors, contre le pignon est : il monte au fenil
    x0,x1=X+.02,X+1.55;n=16;y0,y1=4.7,-.35;B.loin or [bx(B,SOL,x0,x1,y1,y0-(y0-y1)*k/n,F1*k/n-(.3 if k==0 else 0),F1*(k+1)/n,PIB if k%99 else PIE,'XY') for k in range(n)];B.loin or [bx(B,SOL,x0,x1+.05,y0-(y0-y1)*(k+1)/n,y0-(y0-y1)*k/n+.03,F1*(k+1)/n-.06,F1*(k+1)/n,PIE,'xXyYZ') for k in range(n)];bx(B,SOL,x0,x1,-2.35,y1,-.3,F1-.06,PIB,'xXyY',0,True);bx(B,SOL,x0,x1+.05,-2.4,y1+.02,F1-.06,F1,PIE,'xXyYzZ');B.loin and FA._tri(B,[(x1,y0,0),(x1,y1,F1),(x1,y1,0)],PIB,0,(1,0,0))
    B.bute([(x0,y0+.02,0),(x1,y0+.02,0),(x1,y1,F1),(x0,y1,F1)][::-1]);B.bute([(x1,y0,0),(x1,y1,0),(x1,y1,F1)][::-1]);B.bloc(SOL,x0,x1,-2.35,y1,0,F1);xr=x1-.08;garde_b(B,[(xr,y0-.2,.1),(xr,y1,F1),(xr,-2.3,F1),(x0+.05,-2.3,F1)],.95)
    # poteaux, poutres, plancher du fenil, montee du milieu
    dalle_poly(B,rect(-X+.38,X-.38,-Y+.3,Y-.38),F1,.18,[(4.5,8.5,-.92,.92)],m=PLA,mb=BH);XP=[-10.4+2.6*k for k in range(9)]
    for x in XP: [ba(B,(x,a,F1-.31),(x,b_,F1-.31),.2,.26) for a,b_ in(((-Y+.45,-.95),(.95,Y-.38)) if 4.4<x<8.6 else ((-Y+.45,Y-.38),))]
    bx(B,SOL,X-.42,X+.04,-2.2,-.4,F1-.2,F1,PIE,'Z',0,True)
    for x in XP[::2]:
        for y in(-1.75,1.75): pot(B,x,y,F,F1-.42,.22);B.pres and [ba(B,(x,y,2.05),(x,y+s*.6,F1-.45),.1,.11,None,0,X3) for s in(-1,1)]
    escal(B,(4.05,0.,F),(1,0),4.45,F1-F,1.75,(1,1));garde_b(B,[(4.5,-.96,F1),(8.5,-.96,F1)]);garde_b(B,[(4.5,.96,F1),(8.5,.96,F1)]);garde_b(B,[(4.5,-.96,F1),(4.5,.96,F1)])
    # rateliers et mangeoires contre le mur du fond
    if not B.loin:
        for a,b_ in((-6.6,-2.4),(-1.2,5.6)):
            bx(B,SOL,a,b_,3.0,3.55,F+.3,F+.62,BV,'xXyYzZ',0,True,'x');[bx(B,SOL,x-.05,x+.05,3.02,3.53,F,F+.3,POU,'xXyY') for x in(a+.2,(a+b_)/2,b_-.2)];ba(B,(a,3.12,2.05),(b_,3.12,2.05),.08,.1);ba(B,(a,3.52,1.1),(b_,3.52,1.1),.08,.1);n=round((b_-a)/(.22 if B.pres else .5));[B.barre((a+(b_-a)*i/n,3.12,2.05),(a+(b_-a)*i/n,3.52,1.1),X3,.035,.035,POU,0,False) for i in range(n+1)]
    # charpente, toits de lauzes
    B.loin or [ferme_b(B,x,Y-.35,he+.12,.12,hf-.45,.15,avant=abs(x)>g+.3) for x in(-10.4,-5.2,5.2,10.4)]
    x0,x1,ye=-X-.55,X+.55,Y+.55;[_pn(a,b_,-ye,zt(ye),0,hf) for a,b_ in((x0,-g),(g,x1))];_pn(x0,x1,ye,zt(ye),0,hf);zc=he+g*pg;yv=-(Y-(zc-he)/p);o=.45;ze=he-o*pg;yb=-Y-o*pg/p;ya=-Y-.75
    for s in(-1,1): nap(B,[(s*g,-Y,he),(0,yv,zc),(0,0,hf),(s*g,0,hf)],None,.15,LA);nap(B,[(s*(g+o),ya,ze),(0,ya,zc),(0,yv,zc),(s*(g+o),yb,ze)],None,.15,LA);riv(B,(s*(g+o),ya,ze),(0,ya,zc),.24,t);riv(B,(s*(g+o),ya,ze),(s*(g+o),yb,ze),.2,t);riv(B,(s*g,-ye,zt(ye)),(s*x1,-ye,zt(ye)),.18,t);[riv(B,(s*x1,e*ye,zt(ye)),(s*x1,0,hf),.22,t) for e in(-1,1)]
    riv(B,(x0,ye,zt(ye)),(x1,ye,zt(ye)),.18,t);bx(B,SOL,x0,x1,-.17,.17,hf-.06,hf+.09,PIE,'xXyYZ');bx(B,SOL,-.15,.15,ya,yv,zc-.06,zc+.08,PIE,'xXyYZ');ba(B,(x0+.1,0,hf-.26),(x1-.1,0,hf-.26),.2,.28);[ba(B,(s*g,-Y,he-.2),(0,yv+.1,zc-.24),.2,.24) for s in(-1,1)]
    if B.pres: [ba(B,(x,s*(Y-.02),he-.2),(x,s*(Y+.5),zt(Y+.5)-.2),.09,.13,None,0,X3) for x in np.arange(-13.2,13.3,1.1) for s in(-1,1) if s>0 or abs(x)>g+.6]
    # le colombier rond, a l'ouest
    C=(-14.55,-2.55);Ro=lambda z:2.45-.03*z;Tc=[(270,F,2.45,1.05)] if 0 else [(270,F,2.45,.78+.0)];Tc=[(270,F,2.4,.84)];ZC=6.7;N=12
    paroi(B,C,Ro,-.3,ZC,N,[(270,F,2.4,1.0),(150,2.9,3.7,.7),(210,4.6,5.3,.6),(330,4.6,5.3,.6),(270,4.6,5.3,.6)],PIB,PLAF,.38,0.);anneau(B,C,0,360,0.,2.2,F-.3,F,PIE,'h',DL,n=12,plan=True)
    for a,z0,z1,w,k in((270,F,2.4,1.0,'p'),(150,2.9,3.7,.7,'f'),(210,4.6,5.3,.6,'f'),(330,4.6,5.3,.6,'f'),(270,4.6,5.3,.6,'f')):
        rr=R((C[0]+ca(a)*Ro(z0)*math.cos(math.pi/N),C[1]+sa(a)*Ro(z0)*math.cos(math.pi/N),0),(-sa(a),ca(a),0),Z3);baie_t(B,rr,w,z0,z1,k,440,t,.38,False)
    for z0,z1,d in((4.05,4.25,.12),(ZC-.25,ZC,.12)): anneau(B,C,0,360,2.0,Ro(z0)+d,z0,z1,PIE,'ohb',n=24 if B.pres else 12,col=False)
    if B.pres:
        for a in(230,250,290,310):
            for z in(4.6,5.05,5.5): rr=R((C[0]+ca(a)*Ro(z),C[1]+sa(a)*Ro(z),0),(-sa(a),ca(a),0),Z3);FA._bo(B,rr,-.1,.1,z,z+.2,-.05,.015,NOI,'Z');FA._bo(B,rr,-.16,.16,z-.06,z,-.05,.12,PIE,'xXyYZ')
    pr=[(2.85,ZC-.12),(1.9,ZC+.85),(.75,ZC+2.2),(0.,ZC+3.0)];revol(B,C,pr,LA,18);B.loin or revol(B,C,[(max(0,r-.1),z-.12) for r,z in pr],BH,12,inv=True,col=False);anneau(B,C,0,360,2.5,2.87,ZC-.22,ZC-.1,PE,'oihb',t=t,n=18 if B.pres else 9,col=False);B.tour((*C,ZC+2.88),[(.13,0),(.17,.16),(.05,.3),(.03,1.),(0,1.1)],PE,8,JAUNE)
    # l'enclos de pierre seche, ses deux portes de bois
    P_=lambda *q:muret(B,q,.98,.5,int(abs(q[0][0]*7+q[0][1]*3)));P_((-17.3,-3.6),(-17.3,-18.2));P_((-16.8,-18.7),(-3.,-18.7));P_((.6,-18.7),(13.6,-18.7));P_((14.1,-18.2),(14.1,-9.2));P_((14.1,-5.6),(14.1,-2.9))
    for x,y in((-17.3,-18.7),(-3.,-18.7),(.6,-18.7),(14.1,-18.7),(14.1,-9.2),(14.1,-5.6),(-17.3,-3.5)): bx(B,SOL,x-.36,x+.36,y-.36,y+.36,-.3,1.25,PIB,'xXyY',0,True);bx(B,SOL,x-.44,x+.44,y-.44,y+.44,1.25,1.4,PIE,'xXyYzZ')
    if not B.loin:
        for (x,y),a in(((-2.6,-18.6),105),((14.05,-8.8),205)):
            q=R((x,y,0),(ca(a),sa(a),0),Z3);[FA._bo(B,q,0,2.6,z,z+.13,-.03,.03,BV,'xXyYzZ') for z in(.25,.6,.95)];[FA._bo(B,q,u,u+.1,.12,1.18,-.05,.05,POU,'xXyYzZ') for u in(0.,1.25,2.5)];B.bloc(q,0,2.6,.2,1.1,-.04,.04)
    # auvent de l'enseigne a l'entree sud
    if not B.loin: [pot(B,x,-18.7,1.3,3.05,.16) for x in(-3.,.6)];ba(B,(-3.4,-18.7,3.1),(1.,-18.7,3.1),.2,.22,None,0,Z3,True);[ens(B,q,'ber',0,2.6,2.7,.03) for q in(R((-1.2,-18.74,0),X3,Z3),)];ens(B,R((-1.2,-18.66,0),(-1,0,0),Z3),'ber',0,2.6,2.7,.03)
    if B.pres: [lampe_halle(B,x,0.,F1-.42) for x in(-7.8,0.,10.2)];[lampe_halle(B,x,0,6.0) for x in(-7.,)]
# ---------------------------------------------------------------- 3. LE KIOSQUE
def kiosque(B):
    F=.95;Rb=4.7;c=(0.,0.);V=[22.5+45*k for k in range(8)];ap=math.cos(math.radians(22.5));t=VE_;q=lambda a,r,z:(ca(a)*r,sa(a)*r,z);zc=4.25
    anneau(B,c,22.5,382.5,0.,Rb-.08,-.3,F-.14,PIB,'o',n=8);anneau(B,c,22.5,382.5,0.,Rb+.1,F-.16,F,PIE,'ob',PLA,n=8,plan=True);anneau(B,c,22.5,382.5,0.,Rb-.42,F-.1,F+.004,PLA,'h',PLA,n=8,plan=True);anneau(B,c,22.5,382.5,Rb-.42,Rb+.1,F-.1,F+.002,PIE,'h',n=8,col=False)
    B.loin or anneau(B,c,22.5,382.5,Rb-.2,Rb+.06,-.3,.12,PIE,'oh',n=8,col=False)
    for a in(0,90,180,270):          # quatre volees de marches, leurs joues de pierre
        r=R(q(a,Rb*ap,0),(-sa(a),ca(a),0),Z3);emmarch(B,r,-1.2,1.2,F,4,.08);B.loin or [(FA._bo(B,r,*sorted((s*1.2,s*1.55)),-.3,.55,0,1.55,PIB,'xXyYZ'),FA._bo(B,r,*sorted((s*1.14,s*1.61)),.55,.67,0,1.62,PIE,'xXyYzZ'),B.bloc(r,*sorted((s*1.2,s*1.55)),-.3,.67,0,1.6)) for s in(-1,1)];B.pres and [B.tour(r.p(s*1.375,.67,1.32),[(.16,0),(.1,.06),(.08,.14),(.24,.34),(.27,.42),(.2,.42),(0,.36)],PIE,10) for s in(-1,1)];B.pres and [touffe(B,*r.p(s*1.375,1.0,1.32),.26,.24,.34,int(a+s*3),0,FLE) for s in(-1,1)]
    # huit colonnes de fonte, arcs, frise, dentelle
    rc_=Rb-.28
    for a in V:
        x,y,_=q(a,rc_,0)
        if B.loin: B.barre((x,y,F),(x,y,zc),X3,.14,.14,PE,t,False);continue
        B.tour((x,y,F),[(.17,0),(.17,.12),(.12,.18),(.12,.62),(.15,.68),(.085,.78),(.07,2.6),(.11,2.66),(.08,2.74),(.15,2.95),(.17,3.05),(0,3.05)],PE,10,t);B.bloc(SOL,x-.1,x+.1,y-.1,y+.1,F,zc,'xXyY')
    for a in V:
        p0,p1=u3(q(a,rc_,0)),u3(q(a+45,rc_,0));L=np.linalg.norm(p1-p0);r=R(p0,(p1-p0)/L,Z3);FA._bo(B,r,-.05,L+.05,zc-.42,zc+.06,-.09,.09,CRM,'yYzZ',0)
        if B.loin: continue
        FA._bo(B,r,-.05,L+.05,zc-.47,zc-.41,-.13,.13,PE,'yYzZ',t);FA._bo(B,r,-.05,L+.05,zc+.04,zc+.12,-.13,.13,PE,'yYzZ',t);n=9 if B.pres else 4
        for s,x in((1,0.),(-1,L)):           # les arcs entre colonnes et frise, une volute dedans
            P=[r.p(x+s*(.08+1.15*(1-math.cos(math.pi/2*i/n))),2.75+.0+.98*math.sin(math.pi/2*i/n),0) for i in range(n+1)];B.tube(P,.032,PE,6,t)
            if B.pres: o=r.p(x+s*.36,3.5,0);B.tube([o+(r.x*math.cos(g_)*s+r.y*math.sin(g_))*(.21-.022*g_) for g_ in np.linspace(0,7.6,17)],.017,PE,5,t);B.tube([r.p(x+s*.08,3.75,0),r.p(x+s*1.05,3.75,0)],.016,PE,5,t)
        # garde-corps : quatre cotes, panneaux de bois pleins en bas, fer au-dessus
        if (a+22.5)%90>1:
            FA._bo(B,r,.12,L-.12,F+.08,F+.6,-.02,.02,BV,'yYzZ');B.bloc(r,.1,L-.1,F,F+.62,-.03,.03);[FA._bo(B,r,.1,L-.1,F+y,F+y+.06,-.035,.035,PE,'yYzZ',t) for y in(.05,.6)];FA._bo(B,r,.05,L-.05,F+.98,F+1.05,-.05,.05,CRM,'yYzZ',0);B.bute_barre(r.p(.1,F+1.02),r.p(L-.1,F+1.02),.05);m=round(L/(.16 if B.pres else .4));[B.barre(r.p(L*(i+.5)/m,F+.66),r.p(L*(i+.5)/m,F+.98),r.x,.022,.022,PE,t,False) for i in range(m)]
    # le toit : deux pentes, un lanternon, un petit dome
    d=45;a0=22.5;pr=[(5.75,zc-.08),(4.3,zc+.62),(2.9,zc+1.45),(1.6,zc+2.45)];revol(B,c,pr,ARL,8,0,a0,True);B.loin or revol(B,c,[(r-.03,z-.15) for r,z in pr],BH,8,0,a0,True,True,False)
    zl=zc+2.38
    for a in V:
        for (r0,z0),(r1,z1) in zip(pr,pr[1:]): B.loin or B.barre(u3(q(a,r0,z0+.02)),u3(q(a,r1,z1+.02)),Z3,.13,.07,PE,t,False);B.loin or ba(B,q(a,r0-.1,z0-.24),q(a,r1-.02,z1-.24),.1,.16)
        p0,p1=u3(q(a,5.75,zc-.08)),u3(q(a+45,5.75,zc-.08));L=np.linalg.norm(p1-p0);r=R(p0,(p1-p0)/L,Z3)
        if not B.loin: FA._bo(B,r,0,L,-.17,.05,-.05,.02,CRM,'yYzZ',0)
        if B.pres:
            m=round(L/.24)
            for i in range(m): x=L*i/m;w=L/m;Q=[(x+.015,-.17,.0),(x+w-.015,-.17,.0),(x+w-.015,-.30,.0),(x+w/2,-.42,.0),(x+.015,-.30,.0)];B.face(r,Q[::-1],CRM,0);B.face(r.a(0,0,-.015),Q,CRM,0)
        # le lanternon
        p0,p1=u3(q(a,1.45,0)),u3(q(a+45,1.45,0));L=np.linalg.norm(p1-p0);r=R(p0,(p1-p0)/L,Z3);FA._bo(B,r,0,L,zl-.05,zl+.22,-.05,.03,PE,'yYzZ',t);FA._bo(B,r,0,L,zl+.95,zl+1.15,-.05,.05,CRM,'yYzZ',0);FA.vitre(B,r,.05,L-.05,zl+.2,zl+.96,-.02,(7,0),*(() if B.loin else (FA.CLAIR,)))
        if not B.loin: B.barre(p0+(0,0,zl),p0+(0,0,zl+1.1),r.x,.1,.1,PE,t,False);FA._bo(B,r,L/2-.02,L/2+.02,zl+.2,zl+.95,-.04,.02,PE,'xXzZ',t)
    z=zl+1.1;revol(B,c,[(1.95,z),(1.45,z+.35),(1.15,z+.75),(.62,z+1.15),(.16,z+1.5),(.05,z+1.95)],'ind_pt_vert',8,VE_,a0,True);anneau(B,c,a0,a0+360,0.,1.95,z-.08,z,CRM,'ob',n=8,col=False);B.tour((0,0,z+1.8),[(.07,0),(.15,.14),(.05,.28),(.03,1.),(0,1.1)],PE,8,JAUNE)
    if B.pres: lampe_halle(B,0,0,zc+.35);B.lampes.append((0,0,zl+.6,(1.3,1.0,.6),7.,False));[B.lampes.append((*q(a,rc_-.5,zc-.6)[:3],(1.0,.78,.46),5.,False)) for a in V[::2]]
def buvette(B):
    X,Y,F,he,p=2.2,1.5,.04,3.02,.72;c=cotes((-X,X,-Y,Y));t=VE_;hf=he+Y*p;zt=lambda y:he+p*(Y-abs(y));B.dedans.append((-X,-Y,X,Y,F,2.4));dalle_poly(B,rect(-X,X,-Y,Y),F,.4,(),m=PLA,mb=PIB)
    RT=dict(S=[(.75,3.65,1.15,2.3)],E=[(.95,2.3,F,2.5)],N=[(1.6,2.8,1.35,2.15)],W=[])
    for i,(s,T) in enumerate(RT.items()):
        r,L=murb(B,*c[s],-.3,he-.03,BH,T,BV,.12)
        if not B.loin: [FA._bo(B,r,a-.08,a+.08,-.1,he,-.01,.06,PE,'xXyYZ',t) for a in(.06,L-.06)];[FA._bo(B,r,a,b_,-.1,.24,-.01,.05,PE,'xXyYZ',t) for a,b_ in(((0,.86),(2.39,L)) if s=='E' else ((0,L),))];FA._bo(B,r,0,L,he-.2,he,-.01,.05,PE,'xXyYZ',t)
        if s=='N': verr(B,r,T[0],470,t,POU)
        if s=='E': huis(B,r,*T[0],t,.12,False)
        if s=='S':
            B.loin and FA._bo(B,r,*T[0],.0,.02,PE,'Z',SOMBRE);FA._bo(B,r,.6,3.8,1.05,1.15,-.35,.42,PLA,'xXyYzZ');B.bloc(r,.6,3.8,1.05,1.15,-.35,.42);[ba(B,r.p(x,.65,0),r.p(x,1.05,.34),.07,.08,None,0,X3) for x in(.8,2.2,3.6)]
            q=[r.p(.7,2.33,.02),r.p(3.7,2.33,.02),r.p(3.7,2.24,1.15),r.p(.7,2.24,1.15)];B.loin or (FA._tri(B,q,PE,t,(0,0,1)),FA._tri(B,[u3(k)-(0,0,.05) for k in q],BV,0,(0,0,-1)));B.pres and [B.barre(u3(q[i])-(0,0,.025),u3(q[j])-(0,0,.025),Z3,.05,.09,CRM,0,True) for i,j in((0,3),(1,2),(2,3))];B.pres and [B.tube([r.p(x,1.6,.03),r.p(x,2.2,1.1)],.018,PE,6,SOMBRE) for x in(.75,3.65)]
            B.pres and [B.tour(r.p(x,1.15,z),[(.05,0),(.055,.1),(.0,.1)] if k%2 else [(.045,0),(.045,.17),(.018,.22),(.018,.29),(0,.29)],PE,8,(CRE,ROB,VCL,JAUNE)[k%4]) for k,(x,z) in enumerate(((1.,.2),(1.25,.1),(1.5,.22),(3.1,.15),(3.35,.25)))]
    fn=lambda a:he-.08+p*(Y-abs(a-Y))
    for s in'EW': r,L=FA.repere(*c[s]);B.face(r,[(0,he-.05,0),(2*Y,he-.05,0),(Y,hf-.1,0)],BH);B.loin or B.face(r,[(2*Y,he-.05,-.12),(0,he-.05,-.12),(Y,hf-.1,-.12)],BV);B.loin or FA._bo(B,r,Y-.05,Y+.05,he,hf-.1,-.01,.05,PE,'xXZ',t)
    x0,x1,ye,yf=-X-.5,X+.5,Y+.4,Y+.75;pn(B,x0,x1,-yf,zt(yf),0,hf);pn(B,x0,x1,ye,zt(ye),0,hf);[riv(B,(x0,s*y,zt(y)),(x1,s*y,zt(y)),.16,t) for s,y in((-1,yf),(1,ye))];[riv(B,(x,s*y,zt(y)),(x,0,hf),.2,t) for x in(x0,x1) for s,y in((-1,yf),(1,ye))];bx(B,SOL,x0,x1,-.11,.11,hf-.04,hf+.06,PE,'xXyYZ',t)
    q=R((0,-Y-.70,0),X3,Z3);ens(B,q,'buv',0,3.62,3.1,0.,True);[ba(B,(x,-Y-.74,2.5),(x,-Y-.74,3.9),.09,.09,None,0,X3) for x in(-1.3,1.3)];r,_=FA.repere(*c['S']);[lampion(B,r,x,1.45) for x in(.32,4.08)]
    if not B.loin:
        for z in(1.2,1.65): bx(B,SOL,-X+.13,-X+.45,-1.2,1.2,z,z+.04,PLA,'xXyYzZ',0,False,'y');B.pres and [B.tour((-X+.29,y,z+.04),[(.045,0),(.045,.17),(.018,.22),(.018,.29),(0,.29)],PE,6,(ROB,VCL,CRE,JAUNE,BLE)[int(abs(y*7+z*3))%5]) for y in np.arange(-1.05,1.1,.3)]
    B.pres and lampe(B,0,0,3.05,1.9,6.)
# ---------------------------------------------------------------- les sols
import sol_brun as SB
FRG='ind_grille_pt_frange';MATL[FRG]=dict(couleur='pt_frange_col.webp',rugosite=.95,metal=0.,verre=False);COTE[FRG]=1.      # terre brune et bord effiloche (sol_brun.py)
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);ru,da,bat=Z_['ru'],Z_['da'],Z_['bat'];p=4. if B.pres else 8. if B.moyen else 40.
    def pose_(G,m,z,t=0,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            if g0.is_empty: continue
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)
    def bord(G,z,m):
        if B.loin: return
        for g in sh.get_parts(G):
            if g.is_empty: continue
            c=list(sh.geometry.polygon.orient(g).exterior.coords)
            for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],z-.35),(*b_[:2],z-.35),(*b_[:2],z),(*a[:2],z)],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),m)
    # UN SEUL SOL (joueur, 29 dec.) : tout a z = 0, rien l'un sur l'autre, jusqu'au pied des murs
    pose_(ru.difference(da).difference(bat.buffer(-.06)),COU,0.);bord(ru,0.,COU);SB.frange(B,sh,ru,lambda u,v:0.,FRG,QUI,bat,da)
    if QUI=='moulin': muret(B,[(-13.,-19.6),(-9.,-21.4),(-3.6,-22.2)]);muret(B,[(1.6,-22.2),(7.,-21.4),(11.,-19.4)])       # deux murets ferment la cour au sud
    if QUI!='kiosque': return
    c=(7.,4.);n=72 if B.pres else 36 if B.moyen else 24;E=[4.2,5.4,6.6,7.0,8.3,9.6,10.2,10.55,11.9,13.2,13.8];pl=sh.Polygon([(c[0]+13.8*ca(360*k/n),c[1]+13.8*sa(360*k/n)) for k in range(n)]);pose_(da.difference(pl).difference(bat.buffer(-.06)),DL,0.);bord(da,0.,PIE)
    for r0,r1 in zip(E,E[1:]):
        if r1<13.5: anneau(B,c,0,360,r0,r1,-.1,0.,PIE if r1-r0<.61 else DL,'h',n=n)
        else: anneau(B,c,-15,15,r0,r1,-.1,0.,DL,'h',n=n//12);anneau(B,c,15,345,r0,r1,-.1,0.,PIE,'h',n=n*11//12)      # pas de bordure entre la place et la buvette
    # quatre murets ronds et leur haie, ouverts aux quatre coins de la place
    for k,a in enumerate((45,135,225,315)):
        a0,a1=a-28,a+28;anneau(B,c,a0,a1,11.65,12.55,-.2,.72,PIB,'oie');anneau(B,c,a0-.3,a1+.3,11.57,12.63,.72,.84,PIE,'oihbe')
        for s,e in((a0,-1),(a1,1)): x,y=c[0]+12.1*ca(s),c[1]+12.1*sa(s);f_=sols(x,y,0,s);bx(B,f_,-.62,.62,-.36,.36,-.2,.95,PIB,'xXyY',0,True);bx(B,f_,-.7,.7,-.44,.44,.95,1.08,PIE,'xXyYzZ',0,True)
        if B.loin: continue
        R0_,R1_=11.72,12.48;k_=dict(t=0,col=False)          # buis taille : flancs, chanfrein, dessus
        anneau(B,c,a0+3.4,a1-3.4,R0_,R1_,.82,1.26,HAI,'oie',**k_);anneau(B,c,a0+3.4,a1-3.4,(R0_,R0_+.13),(R1_,R1_-.13),1.26,1.4,HAI,'oihe',**k_)
HAI=_m('hai','hai',.9,None,'eco')
def herbe(B): quad(B,[(-220,-200,-.03),(220,-200,-.03),(220,200,-.03),(-220,200,-.03)],Z3,'ind_herbe2')
# ---------------------------------------------------------------- le petit kit
def sac(B,x,y,z,g,couche=False):
    q=random.Random(g);n=9 if B.pres else 5;pr=[(.0,0),(.25,.02),(.31,.2),(.29,.5),(.17,.66),(.08,.72),(.13,.82),(0,.82)]
    if not couche: B.tour((x,y,z),[(r*q.uniform(.95,1.05),h) for r,h in pr],TOI,n)
    else: a=q.uniform(-.2,.2);d=u3((math.cos(a),math.sin(a),0));o=u3((x,y,z+.17));K=[(-.42,.02),(-.38,.15),(-.15,.2),(.15,.2),(.36,.15),(.44,.03)];B.tube([o+d*s for s,_ in K],[r for _,r in K],TOI,n)
def sacs(B):
    if B.loin: bx(B,SOL,-.7,.7,-.4,.4,0,.8,TOI);return
    [sac(B,x,y,0,i) for i,(x,y) in enumerate(((-.62,.05),(0,.12),(.62,0)))];[sac(B,x,y,z,9+i,True) for i,(x,y,z) in enumerate(((-.3,-.55,0),(.45,-.6,0),(.05,-.57,.27)))];B.bloc(SOL,-.92,.92,-.75,.4,0,.8)
def sacs_b(B):
    if B.loin: bx(B,SOL,-.5,.5,-.25,.3,0,.7,TOI);return
    [sac(B,x,y,0,i+20) for i,(x,y) in enumerate(((-.32,0),(.32,.08)))];B.bloc(SOL,-.6,.6,-.3,.35,0,.8)
def banc(B):
    """park bench: green iron sides, honey slats; one sits looking towards -y"""
    if B.loin: bx(B,SOL,-.9,.9,-.25,.25,.38,.46,BV,'xXyYZ');return
    for x in(-.72,.72): bx(B,SOL,x-.03,x+.03,-.26,-.2,0,.42,PE,'xXyY',VE_);bx(B,SOL,x-.03,x+.03,.2,.26,0,.42,PE,'xXyY',VE_);bx(B,SOL,x-.03,x+.03,-.28,.28,.38,.43,PE,'xXyYzZ',VE_);B.barre((x,.22,.42),(x,.36,.92),X3,.06,.05,PE,VE_,True);B.pres and B.tube([(x,-.24,.42),(x,-.27,.62),(x,-.1,.66),(x,.26,.64)],.022,PE,6,VE_)
    [bx(B,SOL,-.95,.95,-.27+i*.125,-.17+i*.125,.43,.47,BV,'xXyYzZ',0,False,'x') for i in range(4)];[B.barre((-.95,.22+.14*k/.5+.0,.56+k),(.95,.22+.14*k/.5,.56+k),(0,-.27,.96),.03,.10,BV,0,True) for k in(.0,.14,.28)];B.bloc(SOL,-.95,.95,-.27,.27,0,.47);B.bloc(SOL,-.95,.95,.22,.36,.47,.95)
def lanterne(B):
    """a cast-iron street lantern standing on the pillar of a low wall (its foot is at z = 1.08)"""
    z0=1.02
    if B.loin: B.barre((0,0,z0),(0,0,3.6),X3,.1,.1,PE,VE_,False);bx(B,SOL,-.17,.17,-.17,.17,3.6,4.1,PE,'xXyYZ',CRE);return
    B.tour((0,0,z0),[(.17,0),(.17,.1),(.1,.18),(.09,.5),(.12,.56),(.055,.66),(.045,2.0),(.09,2.06),(.05,2.14),(.06,2.3),(.16,2.42),(.17,2.46),(0,2.46)],PE,10,VE_);z=z0+2.46;K=[(math.cos(g)*1.,math.sin(g)*1.) for g in np.radians((45,135,225,315))]
    for i in range(4):
        a,b_=K[i],K[(i+1)%4];B.barre((a[0]*.19,a[1]*.19,z),(a[0]*.27,a[1]*.27,z+.52),X3,.03,.03,PE,VE_,False);Q=[(a[0]*.18,a[1]*.18,z+.02),(b_[0]*.18,b_[1]*.18,z+.02),(b_[0]*.26,b_[1]*.26,z+.51),(a[0]*.26,a[1]*.26,z+.51)];n=((a[0]+b_[0])/2,(a[1]+b_[1])/2,-.1);FA._tri(B,Q,'ind_lampe',0,n);B.barre((a[0]*.27,a[1]*.27,z+.52),(b_[0]*.27,b_[1]*.27,z+.52),Z3,.04,.05,PE,VE_,True);FA._tri(B,[(a[0]*.34,a[1]*.34,z+.53),(b_[0]*.34,b_[1]*.34,z+.53),(0,0,z+.80)],PE,VE_,(n[0],n[1],.8));FA._tri(B,[(a[0]*.34,a[1]*.34,z+.53),(b_[0]*.34,b_[1]*.34,z+.53),(0,0,z+.53)],PE,VE_,(0,0,-1))
    B.tour((0,0,z+.76),[(.07,0),(.09,.07),(.03,.15),(0,.26)],PE,8,JAUNE);B.lampes.append((0,0,z+.25,(1.7,1.2,.65),11.,False));B.bloc(SOL,-.08,.08,-.08,.08,1.0,3.5,'xXyY')
def auge(B):
    """a long stone trough, full of clear water"""
    bx(B,SOL,-1.5,1.5,-.45,.45,-.1,.62,PIB,'xXyY');[bx(B,SOL,*q,.50,.66,PIE,'xXyYzZ') for q in((-1.55,1.55,-.5,-.32),(-1.55,1.55,.32,.5),(-1.55,-1.37,-.32,.32),(1.37,1.55,-.32,.32))];bx(B,SOL,-1.4,1.4,-.35,.35,.5,.56,PE,'Z',BLE);B.bloc(SOL,-1.55,1.55,-.5,.5,0,.66)
def tonneau(B): B.tour((0,0,0),[(.27,0),(.33,.22),(.36,.45),(.33,.7),(.28,.9),(.25,.9),(.25,.84),(0,.84)],BV,14);B.loin or [B.tour((0,0,z),[(r,0),(r+.012,.02),(r+.012,.06),(r,.08)],PE,14,VE_) for z,r in((.1,.305),(.3,.348),(.56,.352),(.76,.322))];B.bloc(SOL,-.3,.3,-.3,.3,0,.9)
KIT=dict(pt_sacs=sacs,pt_sacs_b=sacs_b,pt_banc=banc,pt_lanterne=lanterne,pt_auge=auge,pt_tonneau=tonneau)
FLE='ind_im_enduit_pt_fleurs';MATL[FLE]=dict(couleur='pt_fleurs_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[FLE]=.8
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

TOUS=dict(moulin=dict(tour=tour,meunier=meunier,sol=sol),bergerie=dict(bergerie=bergerie,sol=sol),kiosque=dict(kiosque=kiosque,buvette=buvette,sol=sol))[QUI]
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'herbe']:
        t0=time.time();nn='sol_'+QUI if n=='sol' else n
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pt_kit' if n=='kit' else 'entrepot_pt_'+nn)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pt_'+nn,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for a in list(P_.assets.values())[:1] for c in a['parts']},'col',[a['col']['n'] for a in P_.assets.values()][:6],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1100:],flush=True)
