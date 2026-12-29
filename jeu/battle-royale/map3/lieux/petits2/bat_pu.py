"""bat_pu.py [noms] : les batiments des trois petits lieux, leurs sols et le petit kit -> pret/entrepot_pu_<nom>, pret/pu_kit. z = 0 au sol. UN SEUL SOL (regle 11) : le sol du lieu passe sous les murs, aucun batiment n'a de dalle ni de socle dehors. bash py.sh bat_pu.py [tour pompe radio pylone parabole poste sol_ci sol_an sol_tr kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/donnees')
from formes_pu import *
import plan_pu as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pu_'+n;q=nor or c;MATL[m]=dict(couleur='pu_%s_col.webp'%c,relief='pu_%s_nor.webp'%q,rugosite_metal='pu_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
def _e(n,k,c=None):
    m='ind_im_enduit_pu_'+n;MATL[m]=dict(couleur='pu_%s_col.webp'%(c or n),relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.85,metal=0.,verre=False);COTE[m]=k;return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);COU=_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
ZIN,CUI=_m('zinc','zinc',2.4),_m('cuivre','cuivre',2.4,None,'zinc');BLC,BLE=_e('blanc',3.),_e('bleu',3.);PLAF=_e('plaf',2.,'plafond');OV.PLAF=PLAF
_dl=b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);DLO=DL;DL='ind_im_enduit_pu_dal';MATL[DL]=dict(_dl);COTE[DL]=1.5;BPE=FA.BLANC_B      # carrelage qui reste clair dedans ; brique peinte en blanc
FIN='ind_grille_pu_fil';MATL[FIN]=dict(couleur='pu_fil_col.webp',rugosite=.9,metal=0.,verre=False);COTE[FIN]=1.
X3,Y3=(1,0,0),(0,1,0);NOI='ind_noir';GR=kit31.GR;UP=np.array([0,0,1.]);FA_=FA._bo;pi=math.pi;cos,sin=math.cos,math.sin;d_=math.radians
VD,BC,GC,CUV,BLP,RG=11,18,10,24,20,28;F=.02      # vert doux, bleu clair, gris bleu, cuivre, blanc, rouge vif ; F = sol dedans, au ras de la cour
import inspect;exec(inspect.getsource(huis).replace('PIE','BH'))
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
def tri_(B,Q,m,n,t=0,bute=False):
    """a flat piece looking towards n, double points removed"""
    Q=[u3(q) for q in Q];Q=[q for i,q in enumerate(Q) if np.linalg.norm(q-Q[i-1])>.004]
    if len(Q)<3 or np.linalg.norm(np.cross(Q[1]-Q[0],Q[2]-Q[0]))<1e-6: return
    n=u3(n);FA._tri(B,Q,m,t,n)
    if bute: B.bute(Q if np.cross(Q[1]-Q[0],Q[2]-Q[0])@n>0 else Q[::-1])
def lampion(B,r,x,y,f=1.1): FA.lanterne_mur(B,r,x,y,f,6.)
def socle(B,r,L,T=(),h=.9,m=None):
    """the stone foot of a wall: 3 cm proud, it goes down under the ground"""
    if B.loin: return
    s=0.
    for a,b_ in sorted(t[:2] for t in T if t[2]<h)+[(L,L)]:
        if a-s>.05: FA_(B,r,s,a,-.5,h,-.02,.03,m or PIB,'xXYZ')
        s=b_
def rampe(B,P,t=BLP,h=1.05,n=3):
    """a light steel rail"""
    P=[u3(p) for p in P]
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a);[B.bute_barre(a+UP*z,b_+UP*z,.05) for z in(h*.5,h)]
        if B.loin: continue
        [B.tube([a+UP*h*(i+1)/n,b_+UP*h*(i+1)/n],.03 if i==n-1 else .017,PE,6 if B.pres else 4,t) for i in range(n)];k=max(1,round(L/1.5));[B.tube([a+(b_-a)*i/k,a+(b_-a)*i/k+UP*h],.024,PE,5,t) for i in range(k+1)]
def esc(B,p0,d,L,H,w=1.2,g=(1,1),m=None,t=GC,tr=None):
    """a straight flight: treads, two strings, light rails, nothing under it. p0: middle of the foot"""
    m=m or PLA;d=u3((d[0],d[1],0));q=u3((-d[1],d[0],0));p0=u3(p0);r=R(p0,d,q);S_=d*L+UP*H;n=math.ceil(H/.19) if B.pres else math.ceil(H/.38)
    if B.loin: tri_(B,[r.p(0,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(0,w/2,0)],PE,UP,t)
    else: [B.barre(p0+q*e*(w/2-.03)-UP*.12,p0+q*e*(w/2-.03)-UP*.12+S_,Z3,.05,.28,PE,t,True) for e in(-1,1)];[B.boite(r,L*i/n,L*(i+1)/n+.03,-w/2+.05,w/2-.05,H*(i+1)/n-.045,H*(i+1)/n,m,'xXzZ') for i in range(n)]
    B.bute([r.p(-.02,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(-.02,w/2,0)]);B.bute([r.p(-.02,w/2,-.25),r.p(L,w/2,H-.25),r.p(L,-w/2,H-.25),r.p(-.02,-w/2,-.25)])
    for e,on in zip((1,-1),g): on and rampe(B,[p0+q*e*(w/2-.03),p0+q*e*(w/2-.03)+S_],t if tr is None else tr,1.,2)
# ---------------------------------------------------------------- formes rondes
def pat(B,c,Ra,a,b_,z0,z1,m,t=0,s=1,bute=False,za=None,zb=None):
    """a piece of a round wall between two angles; s=-1: seen from inside; za, zb: its foot at each end"""
    k=COTE.get(m,1);Q=[(a,z0 if za is None else za),(b_,z0 if zb is None else zb),(b_,z1),(a,z1)];Q=Q if s>0 else Q[::-1];P=np.array([(c[0]+Ra*cos(g),c[1]+Ra*sin(g),z) for g,z in Q]);kp=[i for i in range(4) if np.linalg.norm(P[i]-P[i-1])>.003]
    if len(kp)<3: return
    P=P[kp];B.tri(m,P,np.array([(s*cos(Q[i][0]),s*sin(Q[i][0]),0.) for i in kp]),np.array([(Q[i][0]*Ra/k,-Q[i][1]/k) for i in kp]),t);bute and B.bute(list(P))
def anneau(B,c,Ra,ep,z0,z1,m,T=(),mi=None,n=48,a0=-pi/12,t=0,ti=0):
    """a round wall with its holes (angle, angle, z, z)"""
    if B.loin: n,T=16,()
    H=[v for h in T for v in h[:2]];A=sorted([*H,*[g for g in(a0+2*pi*i/n for i in range(n+1)) if all(abs(g-h)>.02 for h in H)]]);Q=lambda q,g,z:(c[0]+q*cos(g),c[1]+q*sin(g),z);Ri=Ra-ep
    for a,b_ in zip(A,A[1:]):
        g=(a+b_)/2;y=z0
        for h0,h1 in sorted((h[2],h[3]) for h in T if h[0]<g<h[1])+[(z1,None)]:
            if h0-y>.01:
                pat(B,c,Ra,a,b_,y,h0,m,t,1,True);Zc=sorted({y,h0,*[z for z in np.arange(z0+1.2,z1,1.2) if B.pres and y+.3<z<h0-.3]})      # tranches de 1,20 m : la lumiere du mur reste egale
                if not B.loin: [pat(B,c,Ri,a,b_,za,zb,mi or m,ti,-1) for za,zb in zip(Zc,Zc[1:])];B.bute([Q(Ri,b_,y),Q(Ri,a,y),Q(Ri,a,h0),Q(Ri,b_,h0)])
            if h1 is not None: [tri_(B,[Q(Ra,a,z),Q(Ra,b_,z),Q(Ri,b_,z),Q(Ri,a,z)],m,(0,0,s),t,True) for z,s in((h0,1),(h1,-1))]
            y=h1
    for h in T:
        for g,s in((h[0],1),(h[1],-1)): tri_(B,[Q(Ra,g,h[2]),Q(Ri,g,h[2]),Q(Ri,g,h[3]),Q(Ra,g,h[3])],m,(-s*sin(g),s*cos(g),0),t,True)
def cad_r(B,c,Ra,h,t=VD,l=.09,ep=.5,vit=True):
    """steel frame (and glass) in a hole of a round wall"""
    g,q=(h[0]+h[1])/2,(h[1]-h[0])/2;w=sin(q)*Ra;r=R((c[0]+Ra*cos(q)*cos(g),c[1]+Ra*cos(q)*sin(g),0),(-sin(g),cos(g),0),Z3)
    if B.loin: return r
    for k in((-w,-w+l,h[2],h[3]),(w-l,w,h[2],h[3]),(-w+l,w-l,h[3]-l,h[3]),*(((-w+l,w-l,h[2],h[2]+l),(-.02,.02,h[2]+l,h[3]-l),(-w+l,w-l,(h[2]+h[3])/2-.02,(h[2]+h[3])/2+.02)) if vit else ())): FA_(B,r,*k,-ep*.6,-ep*.6+.10,PE,'xXyYzZ',t)
    if vit: FA.vitre(B,r,-w+l,w-l,h[2]+l,h[3]-l,-ep*.5,(3,0),FA.CLAIR);FA_(B,r,-w-.1,w+.1,h[2]-.13,h[2],-.06,.14,PIE,'xXyYZ')
    return r
def revol(B,r,P,m,n=24,t=0,bute=0,s_=1):
    """a turned shape round r.z; P: (radius, height), the outside on the right hand going up; s_=-1: seen from the other side"""
    k=COTE.get(m,1);s=0.;A=[2*pi*i/n for i in range(n+1)];E=lambda a:r.x*cos(a)+r.y*sin(a)
    for (r0,h0),(r1,h1) in zip(P,P[1:]):
        l=math.hypot(r1-r0,h1-h0)
        if l<1e-4: continue
        nr,nz=(h1-h0)/l*s_,-(r1-r0)/l*s_;q_=max(r0,r1)
        for a,b_ in zip(A,A[1:]):
            Q=[(r0,h0,a,0),(r0,h0,b_,0),(r1,h1,b_,l),(r1,h1,a,l)][::s_];p=np.array([r.p(q*cos(g),q*sin(g),h) for q,h,g,_ in Q]);kp=[i for i in range(4) if np.linalg.norm(p[i]-p[i-1])>.003]
            if len(kp)>2: B.tri(m,p[kp],np.array([E(Q[i][2])*nr+r.z*nz for i in kp]),np.array([(Q[i][2]*q_/k,-(s+Q[i][3])/k) for i in kp]),t)
        s+=l
        if bute:
            for j in range(bute):
                a,b_=2*pi*j/bute,2*pi*(j+1)/bute;p=[r.p(q*cos(g),q*sin(g),h) for q,h,g in((r0,h0,a),(r0,h0,b_),(r1,h1,b_),(r1,h1,a))][::s_];p=[q for i,q in enumerate(p) if np.linalg.norm(q-p[i-1])>.003];len(p)>2 and B.bute(p)
def secteur(B,c,r0,r1,a,b_,z,m,up=1,bute=True): tri_(B,[(c[0]+q*cos(g),c[1]+q*sin(g),z) for q,g in((r0,a),(r1,a),(r1,b_),(r0,b_))],m,(0,0,up),0,bute)
def autour(ax): ax=N3(u3(ax));u=N3(np.cross(ax,(0,0,1.) if abs(ax[2])<.9 else (1.,0,0)));return ax,u,np.cross(ax,u)
def volant(B,p,ax,ra=.28,t=RG):
    """a hand wheel"""
    if not B.pres: return
    ax,u,v=autour(ax);p=u3(p);B.tube([p+u*ra*cos(2*pi*i/12)+v*ra*sin(2*pi*i/12) for i in range(13)],.022,PE,5,t);[B.tube([p,p+u*ra*cos(g)+v*ra*sin(g)],.014,PE,4,t) for g in(0,2.09,4.19)];B.tube([p-ax*.24,p],.02,PE,5,GC)
def tuyau(B,P,ra=.30,t=BC,br=()):
    """a big painted pipe with its flanges; br: (point, axis)"""
    P=[u3(p) for p in P];B.tube(P,ra,PE,(14 if B.pres else 8) if not B.loin else 5,t)
    for a,b_ in zip(P,P[1:]):
        if np.linalg.norm(b_-a)>.25: _,u,v=autour(b_-a);q=ra*.92;H=[[p+u*q*cos(g)+v*q*sin(g) for g in(pi/8+pi/4*i for i in range(8))] for p in(a,b_)];[B.bute([H[0][i-1],H[0][i],H[1][i],H[1][i-1]]) for i in range(8)]
    B.loin or [B.tube([u3(p)-N3(u3(x))*.045,u3(p)+N3(u3(x))*.045],ra+.09,PE,14 if B.pres else 8,t,True) for p,x in br]
def coude(a,b_,c,l=.5,n=5): a,b_,c=u3(a),u3(b_),u3(c);p,q=b_+N3(a-b_)*l,b_+N3(c-b_)*l;return [p*(1-t)**2+b_*2*t*(1-t)+q*t*t for t in np.linspace(0,1,n+1)]
def arche(B,r,xc,w,ys,m,mi=None,ep=.24,verre=True,t=VD,pierre=True):
    """rounds the top of a rectangular hole (its head is ys + w/2): brick in the corners, a stone ring, glass and rays"""
    if B.loin: return
    q=w/2;yt=ys+q;n=12 if B.pres else 6;A=np.linspace(pi,0,n+1);P=[(xc+q*cos(a),ys+q*sin(a)) for a in A];O=[(xc+(q+.26)*cos(a),ys+(q+.26)*sin(a)) for a in A]
    for i,((xa,ya),(xb,yb)) in enumerate(zip(P,P[1:])):
        xl,xr=xa-(.025 if i==0 else 0),xb+(.025 if i==n-1 else 0);[tri_(B,[r.p(xa,ya,z),r.p(xb,yb,z),r.p(xr,yb,z),r.p(xr,yt+.025,z),r.p(xl,yt+.025,z),r.p(xl,ya,z)],q_,o,0,bu) for z,q_,o,bu in((.004,m,r.z,True),(-ep-.004,mi or m,-r.z,False))]
        g=(A[i]+A[i+1])/2;v=r.x*cos(g)+r.y*sin(g);tri_(B,[r.p(xa,ya),r.p(xb,yb),r.p(xb,yb,-ep),r.p(xa,ya,-ep)],m,-v)
        if pierre: e=.05;tri_(B,[r.p(xa,ya,e),r.p(xb,yb,e),r.p(*O[i+1],e),r.p(*O[i],e)],PIE,r.z);tri_(B,[r.p(*O[i],e),r.p(*O[i+1],e),r.p(*O[i+1],0),r.p(*O[i],0)],PIE,v);tri_(B,[r.p(xa,ya,e),r.p(xb,yb,e),r.p(xb,yb,0),r.p(xa,ya,0)],PIE,-v)
    if pierre: [FA_(B,r,x-.17,x+.17,ys-.24,ys,-.02,.09,PIE,'xXyYZ') for x in(xc-q-.14,xc+q+.14)];FA_(B,r,xc-.14,xc+.14,yt-.03,yt+.36,-.02,.12,PIE,'xXyYZ')
    if verre:
        z=-ep*.55;tri_(B,[r.p(a,b_,z) for a,b_ in P],FA.CLAIR,r.z);k=lambda a,b_,l=.05:B.barre(r.p(*a,z),r.p(*b_,z),r.z,l,.07,PE,t,False);e=lambda u,a:(xc+u*cos(a),ys+u*sin(a));k((xc-q,ys),(xc+q,ys),.09);[k(e(q*.42,a),e(q,a)) for a in(pi*.25,pi*.5,pi*.75)];[k(e(q*.42,a),e(q*.42,b_)) for a,b_ in zip(A[::2],A[2::2])];[k(a,b_,.07) for a,b_ in zip(P,P[1:])]
def baie(B,r,xc,w,y0,ys,m,mi=None,ep=.24,num=0,t=VD):
    """a tall round-headed window"""
    if B.loin: FA.vitre(B,r,xc-w/2,xc+w/2,y0,ys+w*.36,.03,(num,0));return
    verr(B,r,(xc-w/2,xc+w/2,y0,ys),num,t,None);FA_(B,r,xc-w/2-.16,xc+w/2+.16,y0-.18,y0,-.03,.15,PIE,'xXyYZ');arche(B,r,xc,w,ys,m,mi,ep,True,t)
def oculus(B,r,xc,yc,ra,t=VD):
    """a round blind window: stone ring, glass, cross"""
    if B.loin: FA.vitre(B,r,xc-ra*.7,xc+ra*.7,yc-ra*.7,yc+ra*.7,.03,(4,0));return
    n=16 if B.pres else 8;A=[2*pi*i/n for i in range(n+1)];P=lambda q,a,z:r.p(xc+q*cos(a),yc+q*sin(a),z);tri_(B,[P(ra,a,.03) for a in A[:-1]],PE,r.z,BC)
    for a,b_ in zip(A,A[1:]): g=(a+b_)/2;v=r.x*cos(g)+r.y*sin(g);tri_(B,[P(ra,a,.10),P(ra,b_,.10),P(ra+.24,b_,.10),P(ra+.24,a,.10)],PIE,r.z);tri_(B,[P(ra+.24,a,.10),P(ra+.24,b_,.10),P(ra+.24,b_,0),P(ra+.24,a,0)],PIE,v);tri_(B,[P(ra,a,.10),P(ra,b_,.10),P(ra,b_,.0),P(ra,a,.0)],PIE,-v)
    [B.barre(P(ra,a,.05),P(ra,a+pi,.05),r.z,.06,.04,PE,t,False) for a in(0,pi/4,pi/2,pi*.75)]
def joints(B,a,b_,n,h=.06,t=GC):
    """standing seams between two edges a=(p,q), b_=(p,q) of a metal roof"""
    if B.loin: return
    k=n if B.pres else max(2,n//3);[B.barre(u3(a[0])+(u3(a[1])-u3(a[0]))*s,u3(b_[0])+(u3(b_[1])-u3(b_[0]))*s,Z3,.05,h,PE,t,False) for s in np.linspace(0,1,k+1)]
def disque(B,r,ra,z,m,t=0,n=24,s=1,bute=False): tri_(B,[r.p(ra*cos(2*pi*i/n),ra*sin(2*pi*i/n),z) for i in range(n)],m,r.z*s,t,bute)
# ---------------------------------------------------------------- 1. LA CITERNE : chateau d'eau
def tour(B):
    c=(0.,0.);Ra,ep=4.5,.5;Ro=Ra+.22;Ri=Ra-ep;G,ZT=8.0,10.9;d=d_;n=48 if B.pres else 24;Pc=lambda q,a,z:(q*cos(a),q*sin(a),z)
    H=lambda g,w,z0,z1:(d(g)-w/2/Ra,d(g)+w/2/Ra,z0,z1);PO=[H(270,1.4,F,2.5),H(90,1.4,F,2.5)];FE=[H(0,.72,3.,4.4),H(60,.72,4.5,5.8),H(150,.72,1.5,2.9),H(210,.72,1.5,2.9),H(330,.72,2.2,3.6)];PH=[H(270,1.3,G,G+2.2),H(60,1.3,G,G+2.2)];FH=[H(g,.8,G+.95,G+2.05) for g in(0,120,180,225,330)]
    anneau(B,c,Ra,ep,-.5,ZT-.3,BRI,PO+FE+PH+FH,BPE,n)
    zs,zc,w=5.35,6.75,1.72;hw=w/2/Ro                  # arcades aveugles : une peau de brique devant le mur, percee de douze arcs
    if B.loin: anneau(B,c,Ro,.1,-.5,zc,BRI);[FA_(B,R(Pc(Ro,d(g),0),(-sin(d(g)),cos(d(g)),0),Z3),-.7,.7,0,2.6,0,.05,PE,'Z',GC) for g in(90,270)]
    else:
        ns=8 if B.pres else 4
        for k in range(12):
            g=d(30*k);pat(B,c,Ro,g+hw,g+d(30)-hw,-.5,zc,BRI,0,1,True);A=np.linspace(-hw,hw,ns+1);q=(w/2+.2)/(w/2);f=lambda a:zs+math.sqrt(max(0.,(w/2)**2-(a*Ro)**2));fo=lambda a:zs+math.sqrt(max(0.,(w/2+.2)**2-(a*q*Ro)**2));P=lambda u,a,z:Pc(u,g+a,z)
            for a,b_ in zip(A,A[1:]): e=-(a+b_)/2/hw;pat(B,c,Ro,g+a,g+b_,0,zc,BRI,0,1,False,f(a),f(b_));tri_(B,[P(Ro,a,f(a)),P(Ro,b_,f(b_)),P(Ra,b_,f(b_)),P(Ra,a,f(a))],BRI,(-sin(g)*e,cos(g)*e,-.6));tri_(B,[P(Ro+.035,a,f(a)),P(Ro+.035,b_,f(b_)),P(Ro+.035,b_*q,fo(b_)),P(Ro+.035,a*q,fo(a))],PIE,(cos(g),sin(g),0))
            for s in(-1,1): tri_(B,[P(Ro,s*hw,-.5),P(Ra-.02,s*hw,-.5),P(Ra-.02,s*hw,zs),P(Ro,s*hw,zs)],BRI,(s*sin(g),-s*cos(g),0),0,True)
            h=g+d(15);r=R(Pc(Ro,h,0),(-sin(h),cos(h),0),Z3);l=d(30)*Ro/2-w/2;FA_(B,r,-l-.04,l+.04,zs-.2,zs+.02,-.1,.09,PIE,'xXyYZ');FA_(B,r,-l-.02,l+.02,-.5,.95,-.22,.035,PIB,'xXYZ')
            if k not in(3,9): pat(B,c,Ra+.03,g-hw,g+hw,-.5,.95,PIB);secteur(B,c,Ra-.01,Ra+.03,g-hw,g+hw,.95,PIE,1,False)
        for h in PO:
            r=cad_r(B,c,Ra,h,VD,.09,ep,False);FA_(B,r,-.84,.84,2.5,2.78,-.1,.12,PIE,'xXyYZ')
            if B.pres: v=r.a(-.60,F+.02,-ep+.02).ry(d(82));B.boite(v,0,1.16,0,2.3,-.03,.03,BV,'xXyYzZ');[B.boite(v,.0,1.16,y,y+.14,.03,.05,PE,'xXyYZ',VD) for y in(.25,1.75)];lampion(B,r,1.24,2.2,1.2) if 0 else lampion(B,R(r.p(1.24,0,.22),r.x,r.y),0,2.2,1.2)
        for h in FE+FH: cad_r(B,c,Ra,h,VD,.07,ep)
        for h in PH: cad_r(B,c,Ra,h,VD,.08,ep,False)
    B.tour((0,0,zc-.05),[(Ro-.02,0),(Ro+.10,.05),(Ro+.10,.2),(Ro+.2,.26),(Ro+.2,.42),(Ra-.05,.46)],PIE,n if not B.loin else 16)
    # la galerie : plancher, consoles, garde-corps
    n2=24;A=[2*pi*i/n2+pi/24 for i in range(n2+1)];R2=6.3
    for a,b_ in zip(A,A[1:]):
        secteur(B,c,Ra-ep,R2,a,b_,G,PLA);secteur(B,c,Ra-.02,R2,a,b_,G-.14,BH,-1);h=(a+b_)/2;tri_(B,[Pc(R2,a,G-.2),Pc(R2,b_,G-.2),Pc(R2,b_,G+.02),Pc(R2,a,G+.02)],BRC,(cos(h),sin(h),0),0,True);[B.bute_barre(Pc(R2-.07,a,z),Pc(R2-.07,b_,z),.05) for z in(G+.55,G+1.05)]
        if B.loin: continue
        B.barre(Pc(Ra+.1,a,G-.24),Pc(R2-.05,a,G-.24),Z3,.14,.2,POU,0,True);B.barre(Pc(Ro+.1,a,zc+.38),Pc(R2-.35,a,G-.3),Z3,.12,.13,POU,0,False)
        B.barre(Pc(R2-.07,a,G),Pc(R2-.07,a,G+1.05),X3,.07,.07,PE,VD,False);B.barre(Pc(R2-.07,a,G+1.05),Pc(R2-.07,b_,G+1.05),Z3,.10,.07,POU,0,False);[B.barre(Pc(R2-.07,a,z),Pc(R2-.07,b_,z),Z3,.035,.05,PE,VD,False) for z in(G+.14,G+.92)];B.pres and [B.barre(Pc(R2-.07,a+(b_-a)*i/4,G+.14),Pc(R2-.07,a+(b_-a)*i/4,G+.92),X3,.03,.03,PE,VD,False) for i in(1,2,3)]
    # la cuve : douves de bois miel, cercles de fer
    Rt,Z1=5.35,15.5;nt=48 if B.pres else 24 if B.moyen else 14
    for i in range(nt): pat(B,c,Rt,2*pi*i/nt,2*pi*(i+1)/nt,ZT,Z1,BV)
    for i in range(16): a,b_=2*pi*i/16,2*pi*(i+1)/16;B.bute([Pc(Rt,a,ZT-.1),Pc(Rt,b_,ZT-.1),Pc(Rt,b_,Z1),Pc(Rt,a,Z1)]);secteur(B,c,0.,Rt+.12,a,b_,ZT-.12,BH,-1)
    B.tour((0,0,ZT-.12),[(Rt+.12,0),(Rt+.12,.14),(Rt,.14)],BRC,nt)
    if not B.loin: [B.tour((0,0,z),[(Rt,0),(Rt+.045,.0),(Rt+.045,.13),(Rt,.13)],PE,nt,GC) for z in(11.2,11.85,12.6,14.72,15.2)];[B.barre(Pc(Ra-.3,a,ZT-.23),Pc(Rt+.35,a,ZT-.23),Z3,.14,.2,POU,0,True) for a in A[:-1]]
    a0,a1,h0=d(168),d(268),12.95;L_=(a1-a0)*Rt;x,y,cw,ch=CEL['citerne'];hh=L_*ch/cw;nl=16 if B.pres else 8      # le nom, peint sur une bande creme qui suit la cuve ; la jauge
    if not B.loin:
        for i in range(nl): a,b_=a0+(a1-a0)*i/nl,a0+(a1-a0)*(i+1)/nl;U=[((x+4+(cw-8)*s)/2048,(y+(ch-4 if j==0 else 4))/2048) for s,j in((i/nl,0),((i+1)/nl,0),((i+1)/nl,1),(i/nl,1))];B.tri(SL,np.array([Pc(Rt+.055,g,z) for g,z in((a,h0),(b_,h0),(b_,h0+hh),(a,h0+hh))]),np.array([(cos(g),sin(g),0) for g in(a,b_,b_,a)]),np.array(U),0)
        g=d(290);r=R(Pc(Rt+.05,g,0),(-sin(g),cos(g),0),Z3);FA_(B,r,-.24,.24,11.3,15.,0,.05,BRC,'xXyYZ');lettre(B,r,'jauge',0,13.15,.31,.06)
    # le toit de zinc : un cone a peine evase, son lanterneau, sa girouette
    ro=6.05;ze=Z1-.12;C_=[(ro,ze),(3.1,ze+2.0),(.72,ze+3.75)];revol(B,SOL,C_,ZIN,nt);revol(B,SOL,[(Rt-.1,ze-.03),(ro,ze-.03)],BH,nt);B.tour((0,0,ze-.10),[(ro-.02,0),(ro+.05,0),(ro+.05,.14),(ro-.02,.14)],PE,nt,GC);k=24 if B.pres else 12
    for (q0,z0),(q1,z1) in zip(C_,C_[1:]):
        for i in range(12): a,b_=2*pi*i/12,2*pi*(i+1)/12;B.bute([Pc(q0,a,z0),Pc(q0,b_,z0),Pc(q1,b_,z1),Pc(q1,a,z1)])
        B.loin or [B.barre(Pc(q0,2*pi*i/k,z0+.02),Pc(q1,2*pi*i/k,z1+.02),(cos(2*pi*i/k),sin(2*pi*i/k),1),.05,.055,PE,GC,False) for i in range(k)]
    z=ze+3.68;B.tour((0,0,z),[(.86,0),(.86,.10),(.62,.12),(.62,.85),(.95,.85),(.95,.95),(.12,1.75)],ZIN,16 if not B.loin else 8);B.loin or [FA_(B,R(Pc(.625,a,0),(-sin(a),cos(a),0),Z3),-.13,.13,z+.25,z+.72,0,.02,NOI,'Z') for a in np.arange(0,6.2,pi/4)]
    if B.pres: B.tube([(0,0,z+1.7),(0,0,z+3.1)],.03,PE,6,GC);B.tour((0,0,z+1.9),[(0,0),(.12,.12),(0,.24)],PE,10,JAUNE);B.barre((-.7,0,z+2.75),(.55,0,z+2.75),Z3,.03,.04,PE,CUV,True);[tri_(B,[(-.75,0,z+2.55),(-.35,0,z+2.75),(-.75,0,z+2.97)],PE,(0,s,0),CUV) for s in(-1,1)]
    for s in(-1,1): y=s*.46;tuyau(B,[(.2,y,.72),(6.5,y,.72),*coude((6.5,y,.72),(7.3,y,.72),(7.3,y,-.6)),(7.3,y,-.6)],.29,BC,[((5.0,y,.72),X3),((7.3,y,.1),Z3)]);volant(B,(5.9,y,1.32),(0,0,1),.26)
    if B.loin: return
    # dedans : sol, grand tuyau, escalier tournant, plancher du haut
    B.dedans.append((-3.1,-3.1,3.1,3.1,F,ZT-.4))
    for i in range(16): a,b_=2*pi*i/16,2*pi*(i+1)/16;secteur(B,c,0,Ri+.05,a,b_,F,DL);secteur(B,c,0,Ri+.05,a,b_,ZT-.34,BH,-1,False)
    tuyau(B,[(0,0,F),(0,0,ZT-.34)],.36,BC,[((0,0,z),(0,0,1)) for z in(.35,2.9,5.5,8.12)]);volant(B,(-.70,0,1.35),(-1,0,0),.26);B.pres and [lampion(B,R((0,s*.36,0),(-s,0,0),Z3),0,z,1.3) for s,z in((-1,3.7),(1,4.6),(-1,6.4))]
    s0,s1,r0=300.,570.,2.55;zz=lambda g:F+(G-F)*min(1.,max(0.,(g-s0)/(s1-s0)));nm=44 if B.pres else 22
    for i in range(nm):
        a,b_=d(s0+(s1-s0)*i/nm),d(s0+(s1-s0)*(i+1)/nm);z=F+(G-F)*(i+1)/nm;zo=F+(G-F)*i/nm;secteur(B,c,r0,Ri,a,b_,z,PLA,1,False);tri_(B,[Pc(r0,a,zo-.03),Pc(Ri,a,zo-.03),Pc(Ri,a,z),Pc(r0,a,z)],BRC,(sin(a),-cos(a),0));pat(B,c,r0,a,b_,0,z,BRC,0,-1,False,max(F,zo-.24),max(F,z-.24));tri_(B,[Pc(r0,a,zo-.24),Pc(Ri,a,zo-.24),Pc(Ri,b_,z-.24),Pc(r0,b_,z-.24)],BH,(0,0,-1))
    for i in range(30):
        a,b_=s0+9*i,s0+9*(i+1);za,zb=zz(a),zz(b_);a,b_=d(a),d(b_);B.bute([Pc(r0,a,za),Pc(Ri,a,za),Pc(Ri,b_,zb),Pc(r0,b_,zb)]);B.bute([Pc(r0,a,za-.24),Pc(r0,b_,zb-.24),Pc(Ri,b_,zb-.24),Pc(Ri,a,za-.24)]);p,q=u3(Pc(r0+.05,a,za)),u3(Pc(r0+.05,b_,zb));[B.bute_barre(p+UP*h,q+UP*h,.04) for h in(.5,.98)]
        B.barre(p+UP*.98,q+UP*.98,Z3,.07,.06,POU,0,False);B.barre(p+UP*.52,q+UP*.52,Z3,.03,.04,PE,VD,False);i%2 or B.barre(p,p+UP*.98,X3,.045,.045,PE,VD,False)
    h0,h1=462.,570.                                   # la tremie : au-dessus de la fin de l'escalier
    for i in range(20): a,b_=d(h1+(h0+360-h1)*i/20),d(h1+(h0+360-h1)*(i+1)/20);secteur(B,c,0,Ri+.05,a,b_,G,PLA);secteur(B,c,0,Ri+.05,a,b_,G-.2,BH,-1)
    for i in range(8): a,b_=d(h0+(h1-h0)*i/8),d(h0+(h1-h0)*(i+1)/8);secteur(B,c,0,r0,a,b_,G,PLA);secteur(B,c,0,r0,a,b_,G-.2,BH,-1);pat(B,c,r0,a,b_,G-.2,G,BRC);garde_b(B,[Pc(r0-.05,a,G),Pc(r0-.05,b_,G)],1.,False,VD)
    q=d(h0);tri_(B,[Pc(r0,q,G-.2),Pc(Ri,q,G-.2),Pc(Ri,q,G),Pc(r0,q,G)],BRC,(-sin(q),cos(q),0));garde_b(B,[Pc(r0-.05,q-.02,G),Pc(Ri-.02,q-.02,G)],1.,False,VD)
    if B.pres: lampe(B,1.2,-1.2,G-.25,1.9,8.);lampe(B,-1.2,-1.2,ZT-.4,1.9,8.)
# ---------------------------------------------------------------- la maison de pompe : pignon sur la cour (y mini), faitage le long de y
def pompe(B):
    he,h,ep=3.5,3.0,.3;c=cotes((-4,4,-3,3));L=8.;TS=dict(S=[(2.8,5.2,F,3.27)],E=[(2.2,3.8,1.2,2.9)],N=[(3.3,4.7,F,2.4)],W=[(4.0,5.4,1.2,2.9)])
    dalle_poly(B,rect(-3.72,3.72,-2.72,2.72),F,.1,(),m=DL,mb=DL);B.dedans.append((-4,-3,4,3,F,he+2.))
    for s,T in TS.items():
        r,l=mur_p(B,*c[s],-.5,he,BRI,T,ep,BPE);socle(B,r,l,T);s in 'EW' and pilastres(B,r,(.32,l-.32),he-.1)
        if s=='E': baie(B,r,3.,1.6,1.2,2.1,BRI,BPE,ep,20)
        if s=='W': baie(B,r,4.7,1.4,1.2,2.2,BRI,BPE,ep,22)
        if s=='S':
            arche(B,r,4.,2.4,2.07,BRI,BPE,ep)
            if B.pres:
                for x0,g in((2.86,82),(5.14,98)): v=r.a(x0,F+.02,-ep+.02).ry(d_(g));B.boite(v,0,1.14,0,2.02,-.03,.03,BV,'xXyYzZ');[B.boite(v,.0,1.14,y,y+.14,-.05,.05,PE,'xXyYzZ',VD) for y in(.2,1.5)]
                lampion(B,r,2.1,2.4);lampion(B,r,5.9,2.4)
        if s=='N': huis(B,r,*T[0],VD,ep);B.loin or FA_(B,r,3.1,4.9,2.5,2.74,-.02,.1,PIE,'xXyYZ')
        if s in 'SN':
            for m,z,o in((BRI,0,r.z),(BPE,-ep,-r.z)): tri_(B,[r.p(0,he,z),r.p(L,he,z),r.p(L/2,he+h,z)],m,o,0,True)
            oculus(B,r,4.,he+1.15,.48);B.loin or [B.barre(r.p(x,he+.12,.05),r.p(4,he+h+.06,.05),r.z,.26,.12,PIE,0,False) for x in(-.12,L+.12)]
            if s=='S' and not B.loin: FA_(B,r,2.5,5.5,he+.16,he+.54,-.02,.08,PIE,'xXyYzZ') if 0 else None;FA_(B,r,2.86,5.14,3.64,4.12,-.02,.07,POU,'xXyYzZ');lettre(B,r,'pompes',4.,3.88,2.2,.085)
        else: B.loin or FA_(B,r,-.1,l+.1,he-.28,he,-.02,.16,PIE,'xXyYzZ')
    o,k=.62,h/4.;zb=he-.62*k+.14;zt=he+h+.14;y0,y1=-3.7,3.6
    for s in(-1,1): Q=[(s*(4+o),y0,zb),(s*(4+o),y1,zb),(0,y1,zt),(0,y0,zt)];tri_(B,Q,ZIN,(s*.6,0,.8),0,True);B.loin or tri_(B,[(x,y,z-.12) for x,y,z in Q],BH,(-s*.6,0,-.8));joints(B,(Q[0],Q[1]),(Q[3],Q[2]),12);B.loin or (B.barre(u3(Q[0])-UP*.06,u3(Q[1])-UP*.06,Z3,.07,.2,PE,VD,True),[B.barre((s*(4+o),y,zb-.04),(0,y,zt-.04),Y3,.22,.06,PE,VD,False) for y in(y0,y1)])
    bx(B,SOL,-.75,.75,-1.3,1.3,zt-.75,zt+.42,PE,'xXyY',VD);B.loin or [FA_(B,R((s*.76,0,0),(0,s,0),Z3),-1.15,1.15,z,z+.05,0,.05,PE,'xXyYZ',GC) for s in(-1,1) for z in np.arange(zt-.3,zt+.36,.13)]
    for s in(-1,1): tri_(B,[(s*1.0,-1.5,zt+.34),(s*1.0,1.5,zt+.34),(0,1.5,zt+.95),(0,-1.5,zt+.95)],ZIN,(s*.5,0,.85),0,True);tri_(B,[(-.75,s*1.3,zt+.42),(.75,s*1.3,zt+.42),(0,s*1.3,zt+.9)],PE,(0,s,0),VD)
    # la pompe : moteur, volant d'inertie, limacon ; ses deux gros tuyaux passent le mur l'un sur l'autre et plongent sous la cour
    z,y=1.07,.6;bx(B,SOL,-2.9,.9,-.35,1.55,-.02,.34,PIE,'xXyYZ',0,True)
    for P,br in(([(-2.2,y,z),(-4.9,y,z),*coude((-4.9,y,z),(-5.6,y,z),(-5.6,y,-.6)),(-5.6,y,-.6)],[((-3.,y,z),X3),((-4.45,y,z),X3),((-5.6,y,.1),Z3)]),([(-1.7,y,z+.3),*coude((-1.7,y,z),(-1.7,y,2.5),(-4.,y,2.5)),(-5.6,y,2.5),*coude((-5.6,y,2.5),(-6.5,y,2.5),(-6.5,y,-.6)),(-6.5,y,-.6)],[((-1.7,y,1.75),Z3),((-4.45,y,2.5),X3),((-6.5,y,.1),Z3)])): tuyau(B,P,.29,BC,br)
    if B.loin: return
    q=lambda x,l,ra,t:B.tube([(x,y,z),(x+l,y,z)],ra,PE,20 if B.pres else 10,t,True);q(-.9,1.5,.50,VD);B.pres and [q(-.78+.2*i,.06,.54,VD) for i in range(7)];q(-1.35,.45,.09,GC);q(-1.42,.14,.72,RG);q(-1.95,.50,.66,BC);q(-2.02,.07,.74,BC);q(-2.4,.4,.34,BC);B.bloc(SOL,-2.4,.65,y-.6,y+.6,.3,z+.6)
    [bx(B,SOL,a,b_,y-.42,y+.42,.34,z-.3,PE,'xXyYZ',GC) for a,b_ in((-.82,-.58),(.18,.42),(-1.9,-1.55))];volant(B,(-2.6,y,z+.58),(0,0,1),.26);bx(B,SOL,3.3,3.70,1.0,2.4,F,2.3,PE,'xXyYzZ',GC,True);lettre(B,R((3.29,1.7,0),(0,-1,0),Z3),'tableau',0,1.32,1.2,.01)
    if B.pres: lettre(B,R((-.15,y-.52,0),X3,Z3),'cadran',0,z+.12,.34,.02);lampe(B,1.9,-1.2,he+.6,1.9,8.);lampe(B,-1.6,-1.2,he+.6,1.9,8.)
    [ba(B,(-3.7,y_,he),(3.7,y_,he),.16,.22) for y_ in(-1.2,1.4)]
# ---------------------------------------------------------------- murs qui suivent un contour (coin arrondi)
class Fil:
    """an outline turning left, measured by the length along it"""
    def __init__(s,P):
        s.P=[np.array(p,float) for p in P];s.k=len(P);s.D,s.L,s.S=[],[],[0.]
        for i in range(s.k): v=s.P[(i+1)%s.k]-s.P[i];l=np.linalg.norm(v);s.D.append(v/l);s.L.append(l);s.S.append(s.S[-1]+l)
        s.N=[np.array((d[1],-d[0])) for d in s.D]
    def j(s,i): a,b_=s.N[(i-1)%s.k],s.N[i%s.k];m=(a+b_)/(1+a@b_);d=(a+b_)/np.linalg.norm(a+b_);return (m,d,d) if a@b_>.8 else (m,a,b_)
    def p(s,i,x,e,z): f=x/s.L[i];q=s.P[i]+s.D[i]*x+(s.j(i)[0]*(1-f)+s.j(i+1)[0]*f)*e;return (q[0],q[1],z)
    def n(s,i,x): f=x/s.L[i];q=s.j(i)[2]*(1-f)+s.j(i+1)[1]*f;q=q/np.linalg.norm(q);return (q[0],q[1],0.)
    def ou(s,g): i=next(i for i in range(s.k) if g<=s.S[i+1]+1e-6);return i,g-s.S[i]
    def cel(s,H=(),pas=1.15):
        for i in range(s.k):
            n=int(s.L[i]/pas);X=sorted({0.,s.L[i],*[h-s.S[i] for h in H if .01<h-s.S[i]<s.L[i]-.01]});X=sorted({*X,*[x for x in(s.L[i]*j/(n+1) for j in range(1,n+1)) if min(abs(x-y) for y in X)>.25]})
            for a,b_ in zip(X,X[1:]): yield i,a,b_,s.S[i]+(a+b_)/2
def f_(B,C,i,a,b_,e,z0,z1,m,t=0,s=1,bute=False):
    k=COTE.get(m,1);Q=[(a,z0),(b_,z0),(b_,z1),(a,z1)][::s];P=np.array([C.p(i,x,e,z) for x,z in Q]);B.tri(m,P,np.array([C.n(i,x) for x,_ in Q])*s,np.array([((C.S[i]+x)/k,-z/k) for x,z in Q]),t);bute and B.bute(list(P))
def ruban(B,C,z0,z1,m,T=(),mi=None,ep=.24,vit=(),tv=GC):
    """a wall along an outline; T: holes (s0,s1,z0,z1); vit: the glazed ones"""
    if B.loin:
        for i,a,b_,g in C.cel((),9.): f_(B,C,i,a,b_,0,z0,z1,m,0,1,True)
        for j in vit:
            for i,a,b_,g in C.cel(T[j][:2],9.): T[j][0]<g<T[j][1] and f_(B,C,i,a,b_,.03,T[j][2],T[j][3],PE,GC)
        return
    e=-ep*.45
    for i,a,b_,g in C.cel([v for h in T for v in h[:2]],1.15 if B.pres else 2.4):
        y=z0;q=lambda x,u,z:C.p(i,x,u,z)
        for h0,h1,k in sorted((h[2],h[3],j) for j,h in enumerate(T) if h[0]<g<h[1])+[(z1,None,None)]:
            if h0-y>.01: f_(B,C,i,a,b_,0,y,h0,m,0,1,True);f_(B,C,i,a,b_,-ep,y,h0,mi or m,0,-1,True)
            if h1 is not None:
                [tri_(B,[q(a,0,z),q(b_,0,z),q(b_,-ep,z),q(a,-ep,z)],m,(0,0,s),0,True) for z,s in((h0,1),(h1,-1))]
                if k in vit: tri_(B,[q(a,e,h0),q(b_,e,h0),q(b_,e,h1),q(a,e,h1)],FA.CLAIR,C.n(i,(a+b_)/2));zm=h0+(h1-h0)*.68;[B.barre(q(a,e,z),q(b_,e,z),Z3,.07,l,PE,tv,False) for z,l in((h0+.04,.08),(h1-.04,.08),(zm,.045))];[B.barre(q(x,e,h0),q(x,e,h1),C.n(i,x),.06,.07,PE,tv,False) for x in((a,b_) if g+(b_-a)>T[k][1]-.02 or 1 else (a,))]
            y=h1
    for h in T:
        for g,s in((h[0],1),(h[1],-1)): i,x=C.ou(g);w=C.D[i]*s;tri_(B,[C.p(i,x,0,h[2]),C.p(i,x,-ep,h[2]),C.p(i,x,-ep,h[3]),C.p(i,x,0,h[3])],m,(w[0],w[1],0),0,True)
def moul(B,C,z0,z1,e,m,t=0,sauf=(),de=None):
    """a band that stands e proud of the wall, cut at sauf (s0,s1); de: only between two lengths"""
    for i,a,b_,g in C.cel([v for h in sauf for v in h[:2]]+list(de or ()),2.4 if not B.loin else 9.):
        if any(h[0]<g<h[1] for h in sauf) or de and not de[0]<g<de[1]: continue
        f_(B,C,i,a,b_,e,z0,z1,m,t);B.loin or [tri_(B,[C.p(i,a,0,z),C.p(i,b_,0,z),C.p(i,b_,e,z),C.p(i,a,e,z)],m,(0,0,s),t) for z,s in((z0,-1),(z1,1))]
# ---------------------------------------------------------------- 2. L'ANTENNE : la station
def baie_r(B,x,y,z,a,k='baie'):
    r=sols(x,y,z,a);bx(B,r,-.42,.42,0,.5,0,1.95,PE,'xXyYZ',GC,True);lettre(B,R(r.p(0,-.001,0),r.x,Z3),k,0,1.02,.78 if k=='baie' else .8,.012)
def radio(B):
    G,Z1,ep=3.5,6.4,.24;P0=PL.RAD;P1=[q for q in P0 if q[0]<5]+[(1.6,-3.5),(1.6,3.5)];C0,C1=Fil(P0),Fil(P1);a0=C0.S[9]+3.   # s = x + a0 sur la facade
    T0=[(1.0,10.4,1.15,2.45),(a0+3.3,a0+4.8,F,2.45),(a0+5.15,a0+5.6,1.15,2.45),(C0.S[11]+2.0,C0.S[11]+3.4,F,2.45),(C0.S[10]+4.9,C0.S[10]+6.2,1.15,2.45)];T1=[(.8,C1.S[10]-.7,G+.95,G+2.3),(C1.S[10]+1.6,C1.S[10]+2.9,G+.02,G+2.3),(C1.S[10]+3.8,C1.S[10]+5.1,G+.95,G+2.1),(C1.S[11]+2.6,C1.S[11]+4.2,G+1.1,G+2.1)]
    ruban(B,C0,-.5,G-.25,BLC,T0,BLC,ep,(0,2,4));ruban(B,C1,G-.02,Z1-.02,BLC,T1,BLC,ep,(0,2,3));B.dedans+=[(-6,-3.5,6,3.5,F,G-.2),(-6,-3.5,1.6,3.5,G,Z1)]
    tre=(-4.4,-.3,1.95,3.22);dalle_poly(B,decale(P0,-ep+.02),F,.1,(),m=DL,mb=DL);dalle_poly(B,P1,G,.25,[tre],m=PLA,mb=PLAF);dalle_poly(B,rect(1.6,6,-3.5,3.5),G-.02,.23,(),m=DL,mb=PLAF)
    PT_=decale(P1,.55);dalle_poly(B,PT_,Z1+.2,.22,(),m=BLC,mb=PLAF);C2=Fil(PT_);moul(B,C2,Z1,Z1+.22,.02,BLE);moul(B,C2,Z1+.18,Z1+.32,.05,BLC)
    B.loin or [f_(B,C0,i,a,b_,-ep-.006,F,1.05,BLE,0,-1) for i,a,b_,g in C0.cel([v for h in T0[1::2] for v in h[:2]],2.4) if not any(h[0]<g<h[1] for h in T0[1::2])]
    # bandes bleues : pied du mur, sous et sur les fenetres, bord du plancher
    PO=[T0[1],T0[3]];moul(B,C0,-.5,.55,.03,BLE,0,PO);moul(B,C0,G-.30,G+.06,.09,BLE)
    if not B.loin: moul(B,C0,1.03,1.15,.08,BLC,0,(),(.9,10.5));moul(B,C0,2.45,2.58,.10,BLC,0,(),(.9,10.5));moul(B,C1,G+.83,G+.95,.08,BLC,0,(),(.7,C1.S[10]-.6));moul(B,C1,G+2.3,G+2.44,.16,BLC,0,(),(.7,C1.S[10]-.6));moul(B,C1,G+.42,G+.60,.03,BLE,0,(),(.02,C1.S[10]-.02))
    # l'aile bleue qui porte le nom, la petite tour ronde vitree au-dessus du coin
    bx(B,SOL,2.32,2.76,-4.45,-3.44,-.5,9.0,BLE,'xXyYZ',0,True);bx(B,SOL,2.26,2.82,-4.52,-3.38,9.0,9.16,BLC,'xXyYzZ');[lettre(B,R((x,-3.95,0),(0,s,0),Z3),'radio',0,6.55,.92,.012) for x,s in((2.32,-1),(2.76,1))]
    cr=(-3.,-.5);Zt=Z1+.2;TF=[(d_(g-15),d_(g+15),Zt+.35,Zt+1.05) for g in range(0,360,45)];anneau(B,cr,1.75,.16,Zt-.02,Zt+1.3,BLC,TF,PLAF,32,d_(-20))
    if not B.loin:
        for h in TF: cad_r(B,cr,1.75,h,GC,.05,.16)
    revol(B,R((*cr,0),X3,Y3),[(1.95,Zt+1.26),(1.98,Zt+1.36),(1.55,Zt+1.62),(.8,Zt+1.86),(0,Zt+1.95)],BLE,24 if B.pres else 12,0,8);revol(B,R((*cr,0),X3,Y3),[(1.6,Zt+1.26),(1.95,Zt+1.26)],BLC,24 if B.pres else 12)
    if B.pres: B.tube([(*cr,Zt+1.9),(*cr,Zt+3.3)],.03,PE,6,BLP);[B.tube([(cr[0]-l,cr[1],Zt+z),(cr[0]+l,cr[1],Zt+z)],.015,PE,4,BLP) for l,z in((.55,2.6),(.42,2.85),(.3,3.1))]
    # la terrasse et l'escalier de fer dehors, sans poteau
    k=.06;rampe(B,[(1.75,-3.5+k,G),(6-k,-3.5+k,G),(6-k,1.05,G)]);rampe(B,[(6-k,2.38,G),(6-k,3.5-k,G),(1.75,3.5-k,G)]);dalle_poly(B,rect(6.0,7.42,1.05,2.4),G-.02,.14,(),m=PLA,mb=PLAF);esc(B,(6.72,-3.45,0),(0,1),4.5,G-.02,1.3,(1,1),PLA,GC,BLP);rampe(B,[(6.02,2.36,G),(7.38,2.36,G),(7.38,1.05,G)])
    if not B.loin: [B.barre((6.02,y,G-.75),(7.2,y,G-.2),Y3,.08,.08,PE,GC,False) for y in(1.3,2.2)]
    # l'auvent rond de la porte, les portes
    n=12 if B.pres else 6;xc=4.05;A=[pi+pi*i/n for i in range(n+1)];V=[(xc+1.2*cos(a),-3.5+1.15*sin(a)) for a in A];r=C0;[tri_(B,[(*q,z) for q in V],m,(0,0,s),0,True) for z,s,m in((2.72,-1,PLAF),(2.88,1,BLC))]
    for a,b_ in zip(V,V[1:]): tri_(B,[(*a,2.72),(*b_,2.72),(*b_,2.88),(*a,2.88)],BLE,(a[0]+b_[0]-2*xc,a[1]+b_[1]+7,0))
    if B.loin: return
    rs,rn,re=FA.repere((-3,-3.5),(6,-3.5))[0],FA.repere((6,3.5),(-6,3.5))[0],FA.repere((1.6,-3.5),(1.6,3.5))[0]
    for r,x0,x1,y0 in((rs,6.3,7.8,F),(rn,2.,3.4,F),(re,1.6,2.9,G+.02)):
        h=2.45 if y0<1 else G+2.3;[FA_(B,r,*q,-ep-.02,.05,PE,'xXyYzZ',GC) for q in((x0,x0+.07,y0,h),(x1-.07,x1,y0,h),(x0,x1,h-.07,h))]
        if B.pres: v=r.a(x0+.08,y0+.02,-ep).ry(d_(84));w=x1-x0-.16;B.boite(v,0,w,0,h-y0-.12,-.025,.025,PE,'xXyYzZ',BC);FA.vitre(B,v,.2,w-.2,1.1,h-y0-.35,.03,(2,0),FA.CLAIR);lampion(B,r,x1+.35,y0+1.95)
    # dedans : l'escalier au fond, la cloison du studio, les baies de radio
    esc(B,(1.6,2.58,F),(-1,0),6.,G-F,1.22,(0,1),PLA,GC,BLP);rampe(B,[(-.26,3.2,G),(-.26,1.9,G),(-4.4,1.9,G)]);cl2(B,(-.4,-3.26),(-.4,1.80),F,G-.25,BLC,BLC,(3.1,),.12,1.3,2.3,GC)
    [baie_r(B,-1.07,y,F,-90) for y in(-2.75,-1.88,-1.01)];[baie_r(B,.84,y,G,-90) for y in(.45,1.32)];baie_r(B,5.24,-2.6,F,-90)
    if B.pres: [lampe(B,x,y,z,1.8,8.) for x,y,z in((-3.,-.4,G-.27),(2.8,-.6,G-.27),(-2.6,-.9,Z1-.04))]
# ---------------------------------------------------------------- le pylone de 30 m, ses haubans
ANC=[(9.2*cos(d_(g)),9.2*sin(d_(g))) for g in(150,270,30)]
def pylone(B):
    H,w=30.,.62;C4=[(-w,-w),(w,-w),(w,w),(-w,w)];col=lambda z:RG if int(z/5)%2==0 else BLP;bx(B,SOL,-1.05,1.05,-1.05,1.05,-.5,.42,PIE,'xXyYZ',0,True);nb=6 if B.loin else 20;h=(H-.4)/nb
    if B.loin:
        for i in range(nb): z=.4+i*h;[FA_(B,R((0,0,0),x,Z3),-w,w,z,z+h,-.02,.02,PE,'zZ',(3,BLP)[i%2]) for x in(X3,Y3)]
    else:
        for i in range(nb):
            z=.4+i*h;t=col(z+.1);[B.barre((x,y,z),(x,y,z+h),X3,.10,.10,PE,t,False) for x,y in C4]
            for k in range(4):
                a,b_=C4[k],C4[(k+1)%4];n=(a[1]-b_[1],b_[0]-a[0],0);B.barre((*a,z+h),(*b_,z+h),n,.05,.05,PE,t,False);a,b_=(a,b_) if (i+k)%2 else (b_,a);B.barre((*a,z),(*b_,z+h),n,.045,.045,PE,t,False)
        [bx(B,SOL,-w-.03,w+.03,-w-.03,w+.03,.42,2.5,PE,'xXyY',BLP)];[lettre(B,R((n[0]*(w+.04),n[1]*(w+.04),0),(-n[1],n[0],0),Z3),'danger',0,1.6,.7,.01) for n in((-1,0),(0,-1))];r=R((0,0,H),X3,Y3)
        bx(B,SOL,-1.,1.,-1.,1.,H-2.6,H-2.52,PE,'xXyYzZ',GC);rampe(B,[(-1,-1,H-2.5),(1,-1,H-2.5),(1,1,H-2.5),(-1,1,H-2.5),(-1,-1,H-2.5)],BLP,.9,2);B.tube([(0,0,H),(0,0,H+3.2)],.05,PE,6,BLP);B.pres and (B.tour((0,0,H+3.2),[(0,0),(.16,.05),(.16,.3),(0,.42)],PE,10,RG),[B.tube([(-l,0,H+z),(l,0,H+z)],.02,PE,4,BLP) for l,z in((.8,1.),(.65,1.5),(.5,2.),(.35,2.5))])
        for z,g in((22.,200),(18.,20),(24.5,110)):       # trois tambours de liaison
            u=(cos(d_(g)),sin(d_(g)),0);r=R((u[0]*.75,u[1]*.75,z),(-u[1],u[0],0),Z3);r=R(r.p(0,0,0),r.x,r.y);revol(B,r,[(.62,0),(.66,.05),(.66,.42),(.60,.48)],PE,16 if B.pres else 8,BLP);disque(B,r,.6,.48,BLE,0,16 if B.pres else 8)
    for x,y in ANC:
        d=N3((x,y,0));bx(B,sols(x,y,0,math.degrees(math.atan2(y,x))),-.5,.5,-.4,.4,-.5,.55,PIE,'xXyYZ',0,True)
        if not B.loin: [(B.tube([u3((x,y,.5))-d*(.12*i),u3((d[0]*w*1.3,d[1]*w*1.3,z))],.022,PE,4,GC),B.pres and B.tube([u3((x,y,.5))-d*(.12*i)+(u3((d[0]*w,d[1]*w,z))-u3((x,y,.5)))*f for f in(.02,.045)],.05,PE,5,BLP)) for i,z in enumerate((10.4,19.3,27.2))]
    [B.bute_barre((x,y,0),(x,y,H),.07) for x,y in C4];B.bloc(SOL,-w,w,-w,w,.4,2.6)
# ---------------------------------------------------------------- la parabole (elle regarde x negatif, vers le haut)
def parabole(B):
    e=d_(38);o=(-.35,0.,3.35);a=u3((-cos(e),0,sin(e)));y=u3((0,1.,0));r=R(o,np.cross(y,a),y);n=32 if B.pres else 16 if B.moyen else 10;q=[(2.7*i/6,.95*(i/6)**2) for i in range(7)] if not B.loin else [(0,0),(1.4,.27),(2.7,.95)]
    B.tour((0,0,-.5),[(1.35,0),(1.35,.95),(1.25,1.0),(0,1.0)],PIE,20 if not B.loin else 8);B.bloc(SOL,-1.15,1.15,-1.15,1.15,-.5,.5);B.tour((0,0,.5),[(.72,0),(.72,.12),(.5,.2),(.38,2.0),(.5,2.05),(.5,2.3),(0,2.3)],BLE,16 if not B.loin else 8);B.bloc(SOL,-.45,.45,-.45,.45,.5,2.8)
    revol(B,r,[(h_,z+.02) for h_,z in q][::-1],BLC,n,0,8);revol(B,r,[(h_,z-.05) for h_,z in q],BLC,n,0,8)
    if B.loin: return
    B.tube([r.p(2.7*cos(g),2.7*sin(g),.95) for g in np.linspace(0,2*pi,n+1)],.055,PE,6,BC);f=r.p(0,0,2.0);[B.tube([r.p(2.5*cos(g),2.5*sin(g),.85),f],.028,PE,5,BLP) for g in(pi/2,pi*7/6,pi*11/6)];B.tube([r.p(0,0,1.75),r.p(0,0,2.2)],.15,PE,10,BC,True)
    for k in range(8 if B.pres else 4): g=2*pi*k/(8 if B.pres else 4);[B.barre(r.p(q[i][0]*cos(g),q[i][0]*sin(g),q[i][1]-.12),r.p(q[i+2][0]*cos(g),q[i+2][0]*sin(g),q[i+2][1]-.12),r.z,.05,.14,PE,BLP,False) for i in(0,2,4)]
    B.tube([r.p(0,0,-.75),r.p(0,0,-.05)],.42,PE,14,BC,True);[bx(B,SOL,-.35,.45,s*.5-.07,s*.5+.07,2.5,3.7,PE,'xXyYzZ',BC) for s in(-1,1)];B.pres and volant(B,(.5,-.62,3.1),(0,-1,0),.24)
# ---------------------------------------------------------------- 3. LE TRANSFO : le poste, haut comme une chapelle, pignons a redents
def isolateur(B,p,h=.5,ra=.12,t=BLP,ax=None):
    p=u3(p);r=SOL.a(*p) if ax is None else R(p,autour(ax)[1],autour(ax)[2])
    if B.loin: return
    k=4 if B.pres else 2;q=[(ra*.45,0)]
    for i in range(k): z=h*(i+.2)/k;q+=[(ra*.5,z),(ra,z+.02),(ra*.8,z+h*.35/k),(ra*.45,z+h*.45/k)]
    revol(B,r,q+[(ra*.4,h),(0,h)],PE,10 if B.pres else 6,t)
def poste(B):
    he,k,ep=6.4,1.1,.35;hf=he+4*k;c=cotes((-6.5,6.5,-4,4));G=3.6;xb=(2.17,6.5,10.83);W1=[(x-.85,x+.85,1.5,5.15) for x in xb];T=dict(S=[W1[0],(5.7,7.3,F,3.1),W1[2]],N=W1,E=[(3.1,4.9,F,3.1),(3.3,4.7,4.5,6.1)],W=[(2.8,5.2,F,3.8)])
    dalle_poly(B,rect(-6.17,6.17,-3.67,3.67),F,.1,(),m=DL,mb=DL);B.dedans.append((-6.5,-4,6.5,4,F,he+2.5));BK=BRI
    for s,Q in T.items():
        r,L=mur_p(B,*c[s],-.5,he,BK,Q,ep,BPE);socle(B,r,L,Q,1.1)
        if s in 'SN':
            [baie(B,r,(q[0]+q[1])/2,1.7,1.5,4.3,BK,BPE,ep,30+i) for i,q in enumerate(Q) if q[2]>1]
            if s=='S': arche(B,r,6.5,1.6,2.3,BK,BPE,ep);oculus(B,r,6.5,4.55,.5);B.pres and (vant(B,r,5.74,7.26,2.26,ep),lampion(B,r,5.35,2.2),lampion(B,r,7.65,2.2))
            for x in(.32,4.33,8.67,L-.32):       # contreforts
                bx(B,R(r.p(x,0,0),r.x,Z3),-.32,.32,-.5,5.3,0,.34,BK,'xXyYZ',0,not B.loin)
                if not B.loin: FA_(B,r,x-.35,x+.35,-.5,1.1,-.02,.37,PIB,'xXYZ');v=[r.p(x-.36,5.26,.40),r.p(x+.36,5.26,.40),r.p(x+.36,5.85,0),r.p(x-.36,5.85,0)];tri_(B,v,PIE,r.z+UP);[tri_(B,[r.p(x+u*.36,5.26,.4),r.p(x+u*.36,5.26,0),r.p(x+u*.36,5.85,0)],PIE,r.x*u) for u in(-1,1)];FA_(B,r,x-.36,x+.36,5.16,5.26,0,.40,PIE,'xXyZ')
            FA_(B,r,0,L,he-.22,he+.05,-.02,.24,PIE,'xXyYZ');B.pres and [FA_(B,r,x,x+.2,he-.5,he-.22,-.02,.16,BK,'xXyZ') for x in np.arange(.2,L-.2,.44)];B.loin or FA_(B,r,0,L,he-.62,he-.5,-.02,.05,PIE,'yYZ')
        else:
            n=4;st=L/(2*n+1);top=lambda i:he+(i+1)*st*k+.42
            for i in range(2*n+1):
                j=min(i,2*n-i);zt=top(j) if j<n else top(n)-.25;a,b_=i*st,(i+1)*st;FA_(B,r,a,b_,he,zt,-.42,0,BK,'xXzZ');B.bloc(r,a,b_,he,zt,-.42,0);FA_(B,r,a-.07,b_+.07,zt,zt+.14,-.49,.07,PIE,'xXyYzZ')
            B.loin or tri_(B,[r.p(0,he-.05,-.44),r.p(L,he-.05,-.44),r.p(L/2,hf+.1,-.44)],BPE,-r.z)
            zt=top(n)-.11;xc=L/2
            if not B.loin: FA_(B,r,xc-.24,xc+.24,zt,zt+.3,-.45,.03,PIE,'xXYzZ');isolateur(B,r.p(xc,zt+.3,-.21),.8,.2,CUV) if 0 else revol(B,R(r.p(xc,0,-.21),X3,Y3),[(.2,zt+.3),(.3,zt+.55),(.2,zt+.82),(0,zt+.9)],PIE,12)
            if s=='W': arche(B,r,4.,2.4,2.6,BK,BPE,ep);B.pres and (vant(B,r,2.84,5.16,2.56,ep),lampion(B,r,2.2,2.6),lampion(B,r,5.8,2.6));oculus(B,r,4.,6.9,.8);B.loin or (FA_(B,r,2.35,5.65,4.75,5.35,-.02,.07,PIE,'xXyYzZ'),lettre(B,r,'transfo',4.,5.05,2.9,.085),FA_(B,r,0,L,he-.62,he-.5,-.02,.05,PIE,'yYZ'))
            else: arche(B,r,4.,1.8,2.2,BK,BPE,ep);baie(B,r,4.,1.4,4.5,5.4,BK,BPE,ep,36);oculus(B,r,4.,8.75,.42);B.pres and (vant(B,r,3.14,4.86,2.16,ep),lampion(B,r,2.6,2.3));[isolateur(B,r.p(4+y,7.9,0),.45,.13,BLP,r.z) for y in(-1.9,0,1.9)]
            for x in(.3,L-.3): B.loin or FA_(B,r,x-.3,x+.3,1.1,he-.62,-.02,.04,PIE,'xXyYZ') if 0 else None
    # toit de cuivre vert, son lanternon
    for s in(-1,1): Q=[(-6.1,s*4.3,he+.05),(6.1,s*4.3,he+.05),(6.1,0,hf+.12),(-6.1,0,hf+.12)];tri_(B,Q,CUI,(0,s*.7,.7),0,True);joints(B,(Q[0],Q[1]),(Q[3],Q[2]),20,.06,VD);B.loin or (tri_(B,[(x,y*.9,z-.25) for x,y,z in Q],BH,(0,-s*.7,-.7)),B.barre(u3(Q[0])-UP*.04,u3(Q[1])-UP*.04,Z3,.1,.16,PE,GC,True))
    z=hf-.5;bx(B,SOL,-.7,.7,-.7,.7,z,z+1.7,PE,'xXyY',VD,True);[tri_(B,[(x0*.98,y0*.98,z+1.66),(x1*.98,y1*.98,z+1.66),(0,0,z+3.3)],CUI,(x0+x1,y0+y1,1.5),0,True) for (x0,y0),(x1,y1) in zip(((-1,-1),(1,-1),(1,1),(-1,1)),((1,-1),(1,1),(-1,1),(-1,-1)))]
    if not B.loin: tri_(B,[(-.98,-.98,z+1.66),(.98,-.98,z+1.66),(.98,.98,z+1.66),(-.98,.98,z+1.66)],PE,-UP,GC);[FA_(B,R((n[0]*.71,n[1]*.71,0),(-n[1],n[0],0),Z3),-.5,.5,q,q+.05,0,.05,PE,'xXyYZ',GC) for n in((0,-1),(1,0),(0,1),(-1,0)) for q in np.arange(z+.75,z+1.5,.14)];B.tour((0,0,z+3.2),[(.08,0),(.14,.16),(.04,.3),(.03,1.3),(0,1.4)],PE,8,JAUNE)
    if B.loin: return
    # dedans : la galerie, l'escalier contre le mur du fond, la grosse machine, les tableaux de marbre, les barres de cuivre
    dalle_poly(B,rect(2.4,6.17,-3.67,3.67),G,.2,(),m=PLA,mb=BH);esc(B,(-3.7,3.02,F),(1,0),6.1,G-F,1.24,(0,1),PLA,GC,VD);rampe(B,[(2.46,2.38,G),(2.46,-3.6,G)],VD);[ba(B,(x,-3.6,G-.3),(x,3.6,G-.3),.18,.22) for x in(2.6,4.4)]
    x0,y,z=-3.1,-.35,1.25;q=lambda x,l,ra,t:B.tube([(x,y,z),(x+l,y,z)],ra,PE,24 if B.pres else 10,t,True);bx(B,SOL,x0,x0+3.4,y-.95,y+.95,-.02,.3,PIE,'xXyYZ',0,True);q(x0+.35,1.1,.86,VD);B.pres and [q(x0+.42+.24*i,.07,.92,VD) for i in range(5)];q(x0+1.5,.34,.52,CUV);q(x0+1.95,.5,.70,GC);q(x0+2.5,.16,.88,RG);q(x0+.1,2.9,.10,GC);[bx(B,SOL,x0+u,x0+u+.2,y-.3,y+.3,.3,z+.1,PE,'xXyYZ',GC) for u in(.12,2.8)];B.bloc(SOL,x0+.3,x0+2.7,y-.8,y+.8,.3,z+.75)
    for x in(-2.1,2.1): bx(B,SOL,x-.95,x+.95,-3.66,-3.2,F,2.55,PE,'xXyYZ',GC,True);lettre(B,R((x,-3.2,0),(-1,0,0),Z3),'tableau',0,1.4,1.62,.012)
    for i in range(3): z=5.45+.28*i;B.tube([(-6.1,3.3-.14*i,z),(6.1,3.3-.14*i,z)],.028,PE,6,CUV);B.pres and [isolateur(B,(x,3.66,z),.36-.0+.14*i,.09,BLP,(0,-1,0)) for x in(-4.33,0,4.33)]
    if B.pres: [lampe(B,x,0,he-.3,2.4,11.) for x in(-3.6,.4)];lampe(B,4.4,0,he-.3,2.,8.);lampe(B,4.4,-.6,G-.42,1.8,7.)
    [ba(B,(x,-3.66,he),(x,3.66,he),.2,.28) for x in(-3.6,.4,4.4)]
def vant(B,r,x0,x1,h,ep):
    """two open leaves of an arched door"""
    w=(x1-x0)/2-.02
    for x,g in((x0+.02,82),(x1-.02,98)): v=r.a(x,F+.02,-ep+.02).ry(d_(g));B.boite(v,0,w,0,h-.08,-.03,.03,BV,'xXyYzZ');[B.boite(v,.0,w,y,y+.14,-.05,.05,PE,'xXyYzZ',VD) for y in(.2,h-.6)]
# ---------------------------------------------------------------- 4. les sols : un seul morceau par lieu, jusque sous les murs
SOUS=dict(tour=.70,pompe=.28,radio=.22,poste=.33)
import sol_brun as SB
FRG='ind_grille_pu_frange';MATL[FRG]=dict(couleur='pu_frange_col.webp',rugosite=.95,metal=0.,verre=False);COTE[FRG]=1.      # terre brune et bord effiloche (sol_brun.py)
def sol(B,qui):
    os.environ['PU']=qui;import importlib;importlib.reload(PL);sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    ru=PL.surfaces(sh,AF)['ru'];pe=lambda c:float(PL.pente(*c[:2]));p=4. if B.pres else 8. if B.moyen else 40.;pos=lambda n:AF.translate(AF.rotate(sh.Polygon(PL.BAT[n]['P']).buffer(-SOUS[n],join_style='mitre'),PL.BAT[n]['a'],origin=(0,0)),PL.BAT[n]['u'],PL.BAT[n]['v']);ru=ru.difference(sh.union_all([pos(n) for n in PL.BAT if n in SOUS]))
    def pose_(G,m,z,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,0,bute=bute)
    A,Z_,_=PL.CHEM;SB.frange(B,sh,PL.surfaces(sh,AF)['ru'],lambda u,v:float(PL.pente(u,v)),FRG,qui,PL.surfaces(sh,AF)['bat'],None,sh.LineString([(Z_[0]-(Z_[1]-A[1]),Z_[1]+(Z_[0]-A[0])),(Z_[0]+(Z_[1]-A[1]),Z_[1]-(Z_[0]-A[0]))]));ch=sh.LineString((A,Z_)).buffer(3.4,cap_style='flat');pose_(ru.difference(ch),COU,0.);pose_(ru.intersection(ch),COU,0.,pas=2. if B.pres else 4.)
    if not B.loin:
        for g in sh.get_parts(ru.segmentize(2.)):
            c=list(sh.geometry.polygon.orient(g).exterior.coords)
            for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],-.4+pe(a)),(*b_[:2],-.4+pe(b_)),(*b_[:2],pe(b_)),(*a[:2],pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),COU)
        l=sh.LineString(dict(ci=[Z_,A,(6.,9.4),(-8.,10.4)],an=[Z_,A,(-7.,8.),(2.,8.2)],tr=[Z_,A,(10.,-7.8),(4.6,-2.),(-3.,-1.)])[qui]);l=sh.LineString([l.interpolate(q,True) for q in np.linspace(0,1,40)]);l=sh.LineString([np.mean([l.coords[max(0,min(39,i+j))] for j in range(-3,4)],0) for i in range(40)]);tr=sh.union_all([l.parallel_offset(.9,k).buffer(.17,cap_style='flat') for k in('left','right')]).intersection(ru.buffer(-.3));pose_(tr.difference(ch),TRA,.012,False,20.);pose_(tr.intersection(ch),TRA,.014,False,2. if B.pres else 4.)
    if qui=='an': grille(B)
    if qui=='tr': parc(B)
def mailles(B,r,L,z0,z1,n):
    """light wire mesh, two sheets back to back"""
    for i in range(n):
        a,b_=L*i/n,L*(i+1)/n
        for s in(1,-1): Q=[(a,z0),(b_,z0),(b_,z1),(a,z1)][::s];B.tri(FIN,np.array([r.p(x,z,.006*s) for x,z in Q]),r.z*s,np.array([(x/.5,-z/.5) for x,z in Q]),0)
def grille(B):
    """the wire fence of the antenna, two openings"""
    if B.loin: return
    c=PL.CLOT;x0,x1,y0,y1=c['x0'],c['x1'],c['y0'],c['y1'];H=2.3
    for a,b_ in(((x0,6.2),(x0,y0)),((x0,y0),(1.6,y0)),((6.,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,11.9))):
        r,L=FA.repere(a,b_);n=max(1,round(L/3.2));mailles(B,r,L,.08,H,n);[B.tube([r.p(0,z),r.p(L,z)],.022,PE,5,BC) for z in(.08,H*.5,H)];B.bloc(r,0,L,-.2,H,-.04,.04)
        for i in range(n+1): B.tube([r.p(L*i/n,-.4),r.p(L*i/n,H+.08)],.055 if i in(0,n) else .038,PE,7 if B.pres else 5,BLP if i in(0,n) else BC)
    B.pres and [lettre(B,FA.repere(a,b_)[0],'danger',1.6,1.5,.55,.05) for a,b_ in(((x0,6.2),(x0,y0)),((6.,y0),(x1,y0)))]
def parc(B):
    """the low fence of the transformers (brick piers, iron rails), and the wires"""
    c=PL.PARC;x0,x1,y0,y1=c['x0'],c['x1'],c['y0'],c['y1']
    for a,b_ in(((x0,y1),(x0,y0)),((x0,y0),(x1,y0)),((x1,y0),(x1,-8.6)),((x1,-5.9),(x1,y1)),((x1,y1),(-5.6,y1)),((-8.6,y1),(x0,y1))):
        r,L=FA.repere(a,b_);n=max(1,round(L/3.4));B.bloc(r,0,L,-.2,1.02,-.05,.05)
        for i in range(n+1):
            v=R(r.p(L*i/n,0,0),r.x,Z3);bx(B,v,-.21,.21,-.5,1.1,-.21,.21,BRI,'xXzZ',0,True);B.loin or bx(B,v,-.27,.27,1.1,1.22,-.27,.27,PIE,'xXyYzZ')
            if i==n or B.loin: continue
            p,q=L*i/n+.2,L*(i+1)/n-.2;[FA_(B,r,p,q,z,z+.05,-.025,.025,PE,'yYzZ',VD) for z in(.16,.94)];k=max(2,int((q-p)/(.30 if B.pres else .7)));[FA_(B,r,p+(q-p)*j/k-.014,p+(q-p)*j/k+.014,.2,1.04,-.014,.014,PE,'xXzZ',VD) for j in range(1,k)]
    if B.loin: return
    ho=lambda y:5.5+y
    for y in(-1.9,0,1.9): B.pres and (FA.cable(B,(8.2,ho(y),9.0),(.95,ho(y),7.9),.35,.018),FA.cable(B,(19.6,ho(y),8.8),(8.2,ho(y),9.0),.6,.018))
    for x in(-13.7,-7.1,-.5): B.pres and [FA.cable(B,(x+.55,-7.4+u,4.1),(max(-12.2,min(.2,x))+.3*j-.3,1.5,6.05),.25,.014) for j,u in enumerate((-1.1,0,1.1))]
def herbe(B): quad(B,[(-220,-200,-.03),(220,-200,-.03),(220,200,-.03),(-220,200,-.03)],Z3,'ind_herbe2')
# ---------------------------------------------------------------- 5. le petit kit
def transfo(B):
    """a transformer on its stone bed: tank, fins, oil drum, three horns"""
    bx(B,SOL,-1.95,1.95,-1.2,1.2,-.5,.28,PIE,'xXyYZ',0,True);bx(B,SOL,-1.7,1.7,-.95,.95,.38,2.75,PE,'xXyYzZ',VD,True);bx(B,SOL,-1.85,1.85,-1.1,1.1,2.72,2.86,PE,'xXyYzZ',BLP);B.bloc(SOL,-1.6,1.55,-1.6,1.6,.4,2.55)
    if B.loin: bx(B,SOL,-1.5,1.5,-1.6,1.6,.6,2.5,PE,'xXyYZ',VD)
    else:
        for s in(-1,1): [bx(B,SOL,x,x+(.07 if B.pres else .5),*sorted((s*.95,s*1.6)),.55,2.5,PE,'xXyYzZ',VD) for x in np.arange(-1.55,1.5,.26 if B.pres else .78)];[B.tube([(-1.6,s*1.35,h),(1.5,s*1.35,h)],.07,PE,6,VD) for h in(.62,2.42)]
        [bx(B,SOL,u-.12,u+.12,-1.2,1.2,.26,.4,PE,'xXyY',GC) for u in(-1.3,1.3)];[bx(B,SOL,u,u+.1,.45,.65,2.8,3.1,PE,'xXyY',GC) for u in(-1.4,.7)];lettre(B,R((1.71,0,0),Y3,Z3),'danger',0,1.6,.62,.01);lettre(B,R((-1.71,0,0),(0,-1,0),Z3),'danger',0,1.6,.62,.01);volant(B,(1.95,-.6,.9),X3,.18)
    B.tube([(-1.9,.55,3.45),(1.2,.55,3.45)],.36,PE,14 if B.pres else 6,BLP,True);[isolateur(B,(u,-.55,2.86),1.2,.2,CUV) for u in(-1.1,0.,1.1)]
def bobine(B):
    """a wooden cable drum standing on its rims"""
    r=R((0,0,.93),X3,Z3);n=20 if B.pres else 10;[revol(B,r,q,m,n,t) for q,m,t in(([(0,-.6),(.95,-.6),(.95,-.5),(.62,-.5)][::1],BRC,0),([(.62,-.5),(.62,.5)],PE,CUV),([(.62,.5),(.95,.5),(.95,.6),(0,.6)],BRC,0))]
    if B.pres: [B.tube([r.p(.62*cos(a),.62*sin(a),z) for a in np.linspace(0,2*pi,17)],.075,PE,5,CUV) for z in np.arange(-.42,.45,.168)];[disque(B,r,.13,z,PE,GC,10,s) for z,s in((.61,1),(-.61,-1))];[B.barre(r.p(-.9*cos(a),-.9*sin(a),z),r.p(.9*cos(a),.9*sin(a),z),r.z,.13,.03,POU,0,False) for a in(.5,2.07) for z in(-.61,.61)]
    H=[(.9*cos(pi/8+pi/4*i),.9*sin(pi/8+pi/4*i)) for i in range(8)];[B.bute([r.p(*H[i-1],-.6),r.p(*H[i],-.6),r.p(*H[i],.6),r.p(*H[i-1],.6)]) for i in range(8)];B.bute([r.p(*q,.6) for q in H]);B.bute([r.p(*q,-.6) for q in H[::-1]])
def tuyaux(B):
    """three spare pipes, two and one, held by wooden wedges"""
    ra=.42;L=2.2
    for y,z in((-.46,ra),(.46,ra),(0,ra+.80)):
        r=R((-L,y,z),Y3,Z3);n=16 if B.pres else 8 if B.moyen else 6;revol(B,r,[(ra,0),(ra,2*L)],PE,n,BC)
        for h,s in((0,-1),(2*L,1)): B.loin and disque(B,r,ra,h,PE,GC,n,s)
        if not B.loin: revol(B,r,[(ra-.06,2*L),(ra-.06,0)][::-1],PE,n,GC,0,-1);revol(B,r,[(ra-.06,0),(ra,0)],PE,n,BLP);revol(B,r,[(ra,2*L),(ra-.06,2*L)],PE,n,BLP);[revol(B,r,[(ra,h),(ra+.06,h),(ra+.06,h+.09),(ra,h+.09)],PE,n,BC) for h in(.02,2*L-.11)]
    if not B.loin: [bx(B,SOL,x-.07,x+.07,s*.98-.12,s*.98+.12,0,.22,POU,'xXyYZ') for x in(-1.4,1.4) for s in(-1,1)]
    P=lambda x:[(x,-.86,0),(x,.86,0),(x,.86,.62),(x,.36,1.6),(x,-.36,1.6),(x,-.86,.62)];a,b_=P(-L),P(L);B.bute(b_);B.bute(a[::-1]);[B.bute([a[i],b_[i],b_[(i+1)%6],a[(i+1)%6]][::-1]) for i in range(6)]
def muret(B,m=None,c=None,ch=None):
    r=R((0,0,0),X3,Z3);bx(B,SOL,-1.7,1.7,-.2,.2,-.5,.92,m or BRI,'xXyY',0,True);bx(B,SOL,-1.78,1.78,-.27,.27,.92,1.04,c or PIE,'xXyYzZ',0,True)
    if not B.loin: [bx(B,SOL,s*1.52-.24,s*1.52+.24,-.25,.25,-.5,.92,m or BRI,'xXyY') for s in(-1,1)];ch and bx(B,SOL,-1.72,1.72,-.22,.22,-.5,.3,ch,'xXyYZ')
def muret_b(B): muret(B,BLC,BLE,BLE)
def poteau(B):
    """an H-frame wooden pole, arm along y"""
    n=8 if B.pres else 5
    for s in(-1,1): B.tube([(0,s*1.15,-.28),(0,s*1.05,8.75)],.15,POU,n);B.bloc(SOL,-.13,.13,s*1.12-.13,s*1.12+.13,-.28,8.7);B.loin or B.tour((0,s*1.05,8.72),[(.17,0),(.17,.05),(0,.14)],PE,n,GC)
    [B.barre((x,-2.35,8.3),(x,2.35,8.3),Z3,.11,.18,POU,0,True) for x in((-.2,.2) if not B.loin else (0,))]
    if B.loin: return
    [B.barre((0,s*1.1,5.2),(0,-s*1.08,7.7),X3,.10,.10,POU,0,False) for s in(-1,1)];[isolateur(B,(0,y,8.4),.52,.15,BLP) for y in(-1.9,0,1.9)];[bx(B,SOL,-.2,.2,y-.06,y+.06,8.36,8.42,PE,'xXyYZ',GC) for y in(-1.9,0,1.9)];B.pres and lettre(B,R((-.16,-1.13,0),(0,-1,0),Z3),'danger',0,2.1,.3,.02)
KIT=dict(pu_transfo=transfo,pu_bobine=bobine,pu_tuyaux=tuyaux,pu_muret=muret,pu_muret_b=muret_b,pu_poteau=poteau)
BX_={}
def avec(n,f):
    """the furniture inside stops bullets with the building"""
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            import json
            for n_,a in json.load(open(D+'../manoir/pret/ml_kit_meubles.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in [q for l in PL.DEDAN.values() for q in l]:
            if b_!=n or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_chaisebureau':.48,'ml_mb_club':.55,'ml_mb_canape':.5}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(tour=tour,pompe=pompe,radio=radio,pylone=pylone,parabole=parabole,poste=poste,sol_ci=lambda B:sol(B,'ci'),sol_an=lambda B:sol(B,'an'),sol_tr=lambda B:sol(B,'tr'))
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pu_kit' if n=='kit' else 'entrepot_pu_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pu_'+n,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',[{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']} for a in P_.assets.values()],'col',[a['col']['n'] for a in P_.assets.values()],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-700:],flush=True)
