"""bat_pk.py [noms] : les batiments des trois petits lieux, leurs sols et le petit kit -> pret/entrepot_pk_<nom>, pret/pk_kit. z = 0 au sol. UN SEUL SOL (regle 11) : le sol du lieu passe sous les murs, aucun batiment n'a de dalle ni de socle dehors. bash py.sh bat_pk.py [tour pompe radio pylone parabole poste sol_ci sol_an sol_tr kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/petits4/donnees')
from formes_pk import *
import plan_pk as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits4/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pk_'+n;q=nor or c;MATL[m]=dict(couleur='pk_%s_col.webp'%c,relief='pk_%s_nor.webp'%q,rugosite_metal='pk_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
def _e(n,k,c=None):
    m='ind_im_enduit_pk_'+n;MATL[m]=dict(couleur='pk_%s_col.webp'%(c or n),relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.85,metal=0.,verre=False);COTE[m]=k;return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);COU=_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
ZIN,CUI=_m('zinc','zinc',2.4),_m('cuivre','cuivre',2.4,None,'zinc');BLC,BLE=_e('blanc',3.),_e('bleu',3.);PLAF=_e('plaf',2.,'plafond');OV.PLAF=PLAF
_dl=b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);DLO=DL;DL='ind_im_enduit_pk_dal';MATL[DL]=dict(_dl);COTE[DL]=1.5;BPE=FA.BLANC_B      # carrelage qui reste clair dedans ; brique peinte en blanc
FIN='ind_grille_pk_fil';MATL[FIN]=dict(couleur='pk_fil_col.webp',rugosite=.9,metal=0.,verre=False);COTE[FIN]=1.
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
sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
_n=lambda n,c,k,nor,arm='pk_terre_arm.webp':(MATL.__setitem__(n,dict(couleur=c,relief=nor,rugosite_metal=arm,rugosite=.95,metal=0.,verre=False)),COTE.__setitem__(n,k),n)[-1]
TERR=_n('ind_im_enduit_pk_terre','pk_terre_col.webp',4.6,'pk_terre_nor.webp');BITU=_n('ind_im_enduit_pk_bitume','pk_bitume_col.webp',6.2,'pk_bitume_nor.webp');JEU=_n('ind_im_enduit_pk_jeu','pk_jeu_col.webp',6.2,'pk_bitume_nor.webp');CLEF=_n('ind_im_enduit_pk_cle','pk_cle_col.webp',6.2,'pk_bitume_nor.webp');FRQ='ind_signes_pk_fresque';MATL[FRQ]=dict(couleur='pk_fresque_col.webp',rugosite=.9,metal=0.,verre=False);COTE[FRQ]=1.;base.SANS=tuple(base.SANS)+(FRQ,)
JA,ROU_,NOR_,GBL='','','','';JA,ROU_,NOR_=1,3,13;SOLB=_n('ind_im_enduit_pk_sol','pk_sol_col.webp',6.2,'pk_bitume_nor.webp')
for _k,_t in((GC,'bleue'),(BC,'claire')): _q='ind_pk_t'+_t;MATL[_q]=dict(MATL['ind_pk_vert'],couleur='pk_tole_%s_col.webp'%_t);COTE[_q]=2.;FIL[_q]='v';TOLE[_k]=_q
# ---------------------------------------------------------------- murs decoupes : un contour quelconque, avec de vrais trous cintres
def morceaux(G,pas):
    for g0 in sh.get_parts(G):
        x0,y0,x1,y1=g0.bounds
        for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
            for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                    if g.geom_type!='Polygon' or g.area<.002: continue
                    for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))):
                        if q.area>1e-4: yield list(sh.geometry.polygon.orient(q).exterior.coords)[:-1]
def mur_poly(B,r,G,ep,m,mi,sauf=lambda a,b_:False,pas=1.7):
    """a wall cut out of any outline: both faces, and the thickness all along its edges and holes"""
    p=pas if B.pres else 3.4 if B.moyen else 60.
    for Q in morceaux(G,p):
        B.face(r,[(x,y,0) for x,y in Q],m);B.face(r,[(x,y,-ep) for x,y in Q[::-1]],mi);B.bute([r.p(x,y,0) for x,y in Q]);B.bute([r.p(x,y,-ep) for x,y in Q[::-1]])
    if B.loin: return
    for g in sh.get_parts(G):
        g=sh.geometry.polygon.orient(g)
        for R_ in[g.exterior,*g.interiors]:
            c=list(R_.coords)
            for a,b_ in zip(c,c[1:]):
                if max(a[1],b_[1])<-.3 or math.dist(a,b_)<.01 or sauf(a,b_): continue
                l=math.dist(a,b_);tri_(B,[r.p(*a,0),r.p(*b_,0),r.p(*b_,-ep),r.p(*a,-ep)],m,r.x*((b_[1]-a[1])/l)-r.y*((b_[0]-a[0])/l),0,True)
def arc_p(xc,w,y0,ys,n=12): return sh.Polygon([(xc-w/2,y0),(xc+w/2,y0),*[(xc+w/2*cos(a),ys+w/2*sin(a)) for a in np.linspace(0,pi,n+1)]])
def cintre(B,r,xc,w,y0,ys,ep):
    """stone around an empty arched window: ring, keystone, springers, sill"""
    if B.loin: return
    q=w/2;n=12 if B.pres else 6;A=np.linspace(pi,0,n+1);e=.05;P=lambda k,a,z:r.p(xc+k*cos(a),ys+k*sin(a),z)
    for a,b_ in zip(A,A[1:]): g=(a+b_)/2;v=r.x*cos(g)+r.y*sin(g);tri_(B,[P(q,a,e),P(q,b_,e),P(q+.26,b_,e),P(q+.26,a,e)],PIE,r.z);tri_(B,[P(q+.26,a,e),P(q+.26,b_,e),P(q+.26,b_,0),P(q+.26,a,0)],PIE,v);tri_(B,[P(q,a,e),P(q,b_,e),P(q,b_,-.12),P(q,a,-.12)],PIE,-v)
    [FA_(B,r,x-.16,x+.16,ys-.22,ys,-.02,.09,PIE,'xXyYZ') for x in(xc-q-.13,xc+q+.13)];FA_(B,r,xc-.14,xc+.14,ys+q-.04,ys+q+.36,-.10,.11,PIE,'xXyYZ');y0>.3 and FA_(B,r,xc-q-.16,xc+q+.16,y0-.17,y0+.01,-ep-.06,.14,PIE,'xXyYzZ')
def casse(C,a0,a1,g,pas=.44):
    """the broken top of a wall: steps of whole courses along the line C"""
    q=random.Random(g);o=[];a=a0
    while a<a1-.05: b_=min(a1,a+pas*q.uniform(.7,1.4));o.append((a,b_,round((np.interp((a+b_)/2,*zip(*C))+q.uniform(-.16,.16))/.134)*.134));a=b_
    return o
def contour_m(E,bas=-.5): return sh.Polygon([(E[0][0],bas),(E[-1][1],bas),*[p for a,b_,h in E[::-1] for p in((b_,h),(a,h))]]).buffer(0)
# ---------------------------------------------------------------- LE TERRAIN VAGUE : la belle ruine
def usine(B):
    ep=.45;H=8.2;K=[(2,1.6,.9,2.9),(6,1.6,.9,2.9),(14,1.6,.9,2.9),(18,1.6,.9,2.9)];up=lambda x:(x,1.3,4.85,6.3)
    S=[(0,11.2,H),*casse([(11.2,7.9),(12.2,6.5),(13.4,5.3),(16.,4.8),(19.,4.4),(20.,3.4)],11.2,20.,4)];NO=[*casse([(0,3.9),(3.4,4.7),(5.4,5.6),(7.4,7.1),(8.9,8.)],0.,8.9,7),(8.9,20.,H)]
    for nom,p,q,E,W1,D_ in(('S',(-10,-5.5),(10,-5.5),S,[*K,*map(up,(2,6,10))],[(10,2.4,-.6,2.5)]),('N',(10,5.5),(-10,5.5),NO,[K[1],(10,1.6,.9,2.9),K[2],K[3],*map(up,(10,14,18))],[(2,1.8,-.6,2.4)]),('W',(-10,5.5),(-10,-5.5),None,[(2.75,1.5,.9,2.9),(8.25,1.5,.9,2.9),up(2.75),up(8.25)],[(5.5,1.8,-.6,2.4)])):
        r,L=repere(p,q)
        if E: G=contour_m(E)
        else: k=3.1/5.5;G=sh.Polygon([(ep,-.5),(L-ep,-.5),(L-ep,H+k*ep),(L/2,H+3.1),(ep,H+k*ep)]).difference(sh.Point(L/2,8.75).buffer(.8,quad_segs=4))
        G=G.difference(sh.union_all([arc_p(*w) for w in W1+D_]));mur_poly(B,r,G,ep,BRI,BPE,(lambda a,b_:abs(a[0]-b_[0])<1e-6 and (a[0]<ep+.01 or a[0]>L-ep-.01)) if not E else (lambda a,b_:False));[cintre(B,r,*w,ep) for w in W1+D_];haut=lambda a:min(next((h for a0,b0,h in E if a0<=a+.31<=b0),H),next((h for a0,b0,h in E if a0<=a-.31<=b0),H)) if E else H
        socle(B,r,L,[(d[0]-d[1]/2,d[0]+d[1]/2,-.6,3.) for d in D_],.7)
        if B.loin: continue
        for a in((.3,4,8,12,16,L-.3) if E else(.3,4.1,6.9,L-.3)):
            h=haut(a);z=min(h-.25,7.72)
            if E or a in(.3,L-.3): FA_(B,r,a-.3,a+.3,-.5,z,-.02,.14,BRI,'xXyYZ');h>=H and FA_(B,r,a-.36,a+.36,7.5,7.72,-.02,.2,PIE,'xXyYzZ');B.bloc(r,a-.3,a+.3,-.5,z,0,.14)
        a0,a1=(0,13.) if nom=='S' else (5.6,L) if nom=='N' else (0,L);FA_(B,r,a0,a1,4.3,4.48,-.02,.08,PIE,'xXyYzZ')
        if E: a0,a1=(0,11.2) if nom=='S' else (8.9,L);FA_(B,r,a0,a1,7.98,8.26,-ep-.04,.24,PIE,'xXyYzZ');B.pres and [FA_(B,r,a,a+.17,7.72,7.98,-.02,.17,BRI,'xXy') for a in np.arange(a0+.15,a1-.1,.5)]
        else:
            for s in(0,1): a,b_=(r.p(-.2 if s==0 else L+.2,H+.0,-ep/2),r.p(L/2,H+3.24,-ep/2));B.barre(a,b_,(0,0,1),.62,.16,PIE,0,True)
            P=lambda k,a,z:r.p(L/2+k*cos(a),8.75+k*sin(a),z);n=16 if B.pres else 8;A=np.linspace(0,2*pi,n+1);[(tri_(B,[P(.8,a,.06),P(.8,b_,.06),P(1.06,b_,.06),P(1.06,a,.06)],PIE,r.z),tri_(B,[P(1.06,a,.06),P(1.06,b_,.06),P(1.06,b_,0),P(1.06,a,0)],PIE,r.x*cos(a)+r.y*sin(a))) for a,b_ in zip(A,A[1:])]
    r,L=repere((10,-5.5),(10,5.5))
    for E in(casse([(ep,2.9),(1.7,1.4),(3.2,.55)],ep,3.2,3),casse([(7.8,.5),(9.3,1.3),(L-ep,3.3)],7.8,L-ep,5)): mur_poly(B,r,contour_m(E),ep,BRI,BPE)
    # le sol de la fabrique, au ras de la cour, et le demi-etage avec son bord casse
    Q=[(-9.55,-5.05),(9.5,-5.05),(9.7,-2.2),(9.2,-1.),(9.75,.4),(9.3,1.6),(9.7,2.4),(9.5,5.05),(-9.55,5.05)];[quad(B,[(x,y,F) for x,y in q],Z3,SOLB,0,bute=True) if len(q)==4 else tri_(B,[(x,y,F) for x,y in q],SOLB,Z3,0,True) for q in morceaux(sh.Polygon(Q),2.4 if B.pres else 5. if B.moyen else 40.)]
    Z=3.95;Q=sh.Polygon([(-9.6,-5.1),(-2.3,-5.1),(-1.9,-4.1),(-2.5,-3.2),(-2.2,-2.),(-3.,-1.),(-3.2,.2),(-2.5,1.1),(-2.6,2.4),(-2.,2.8),(-2.,5.1),(-9.6,5.1)])
    for q in morceaux(Q,2.4 if B.pres else 5. if B.moyen else 40.): tri_(B,[(x,y,Z) for x,y in q],PLA,Z3,0,True);tri_(B,[(x,y,Z-.28) for x,y in q],SOLB,-UP,0,True)
    c=list(Q.exterior.coords)
    for a,b_ in zip(c,c[1:]):
        if max(a[0],b_[0])>-4: tri_(B,[(*a,Z),(*b_,Z),(*b_,Z-.28),(*a,Z-.28)],SOLB,(1,0,0),0,True)
    if B.loin: pass
    else:
        for x in(-7.3,-4.9,-3.6): B.barre((x,-5.1,Z-.42),(x,5.1,Z-.42),Z3,.16,.28,PE,ROU_,False)
        for x in(-7.3,-3.6):
            for y in(-1.75,1.75): B.tour((x,y,0),[(.2,0),(.2,.18),(.11,.26),(.1,Z-.75),(.2,Z-.6),(.2,Z-.55)],PE,8 if B.pres else 6,ROU_);B.bloc(SOL,x-.11,x+.11,y-.11,y+.11,0,Z-.5)
        esc(B,(4.2,3.9,F),(-1,0),6.2,Z-F,1.6,(1,1),PLA,ROU_)
        # la charpente nue
        for x in(-8.,-5.,-2.):
            T_=lambda y:(x,y,H+.28+(5.3-abs(y))*.555);[ba(B,T_(s*5.3),T_(0),.18,.26,POU) for s in(-1,1)];ba(B,(x,-5.3,H+.36),(x,5.3,H+.36),.18,.24,POU);ba(B,(x,0,H+.4),T_(0),.18,.18,POU,0,X3);[ba(B,(x,0,H+.6),T_(s*2.6),.14,.16,POU) for s in(-1,1)]
        for y,x1 in((0,-1.2),(-2.7,-1.),(2.7,-1.5),(-5.1,-1.4),(5.1,-1.2)): ba(B,(-10. if abs(y)<4 else -9.9,y,H+.5+(5.3-abs(y))*.555),(x1,y,H+.5+(5.3-abs(y))*.555),.16,.18,POU,0,Z3,True)
        for x,y in((-6.2,-1.2),(1.6,-1.6)): bx(B,SOL,x-1.3,x+1.3,y-.7,y+.7,-.1,.86,BRI,'xXyY',0,True);bx(B,SOL,x-1.38,x+1.38,y-.78,y+.78,.86,1.,PIE,'xXyYzZ',0,True)
    # la cheminee ronde
    x,y=12.5,3.1;bx(B,SOL,x-1.45,x+1.45,y-1.45,y+1.45,-.5,2.5,BRI,'xXyY',0,True);bx(B,SOL,x-1.56,x+1.56,y-1.56,y+1.56,2.5,2.72,PIE,'xXyYzZ',0,True);r=R((x,y,0),X3,Y3);n=16 if B.pres else 10 if B.moyen else 8;ra=lambda z:1.16-(z-2.7)*.0275;E=np.linspace(2.7,16.,8 if B.pres else 4 if B.moyen else 2);revol(B,r,[(ra(z),z) for z in E],BRI,n,0,1)
    revol(B,r,[(ra(16.),16.),(1.02,16.25),(1.02,16.75),(.92,16.75)],PIE,n);revol(B,r,[(.92,16.75),(.86,17.3),(.6,17.3),(.6,16.6)],BRI,n);disque(B,r,.62,16.7,PE,NOR_,n)
    if not B.loin: [revol(B,r,[(ra(z),z),(ra(z)+.035,z),(ra(z)+.035,z+.14),(ra(z),z+.14)],PE,n,ROU_) for z in(4.6,7.,9.4,11.8,14.2)];bx(B,SOL,x-1.52,x+1.52,y-1.52,y+1.52,-.5,.7,PIB,'xXyYZ')
    B.dedans.append((-10,-5.5,-3,5.5,F,3.6))
def fresque(B):
    """the painted wall, 13 m x 2.5 m; the picture looks to -y"""
    bx(B,SOL,-6.5,6.5,-.16,.16,-.5,2.55,BRI,'xXyY',0,True);bx(B,SOL,-6.66,6.66,-.26,.26,2.55,2.68,PIE,'xXyYzZ',0,True);r=R((0,-.17,0),X3,Z3);n=6 if B.pres else 3 if B.moyen else 1
    for i in range(n): a,b_=i/n,(i+1)/n;P=[(-6.5+13*a,.05,0),(-6.5+13*b_,.05,0),(-6.5+13*b_,2.55,0),(-6.5+13*a,2.55,0)];B.face(r,P,FRQ,0,uv=np.array([(a,.998),(b_,.998),(b_,.002),(a,.002)]))
    [bx(B,SOL,s*6.62-.27,s*6.62+.27,-.3,.3,-.5,2.72,BRI,'xXyY',0,True) or bx(B,SOL,s*6.62-.33,s*6.62+.33,-.36,.36,2.72,2.86,PIE,'xXyYzZ') for s in(-1,1)]
def panier(B):
    """post outside the court, board and hoop towards +x"""
    n=8 if B.pres else 6;B.tube([(0,0,-.4),(0,0,3.),(.35,0,3.5),(1.25,0,3.5)],.085,PE,n,GC);B.tube([(0,0,2.5),(1.2,0,3.2)],.045,PE,6,GC);B.bloc(SOL,-.1,.1,-.1,.1,-.4,3.4);bx(B,SOL,1.25,1.3,-.9,.9,2.9,3.95,PE,'xXyYzZ',BLP,True);r=R((1.3,0,0),Y3,Z3)
    if B.loin: return
    for q in((-.86,.86,2.93,2.99),(-.86,.86,3.86,3.92),(-.86,-.8,2.93,3.92),(.8,.86,2.93,3.92),(-.3,.3,3.1,3.15),(-.3,.3,3.52,3.57),(-.3,-.25,3.1,3.57),(.25,.3,3.1,3.57)): FA_(B,r,*q,0,.008,PE,'Z',RG)
    m=14 if B.pres else 8;c=lambda a,k,z:(1.3+.4+k*cos(a),k*sin(a),z);B.tube([c(2*pi*i/m,.235,3.05) for i in range(m+1)],.016,PE,5,RG);bx(B,SOL,1.3,1.48,-.07,.07,3.0,3.06,PE,'xXyYzZ',RG)
    if B.pres: [B.tube([c(a,.232,3.04),c(a+.5*s,.17,2.82),c(a+.9*s,.13,2.6)],.006,PE,3,BLP) for a in np.arange(0,2*pi,pi/4) for s in(-1,1)]
# ---------------------------------------------------------------- LA CASSE : l'atelier a dents de scie
ZV,ZP=5.6,8.5
def rideau(B,r,a,b_,h):
    """a wide workshop door: steel frame, the iron curtain rolled up over it"""
    [FA_(B,r,*q,-.36,.07,PE,'xXyYzZ',JA) for q in((a-.16,a,0,h+.1),(b_,b_+.16,0,h+.1),(a-.16,b_+.16,h,h+.16))];FA_(B,r,a-.1,b_+.1,h+.16,h+.72,-.02,.42,PE,'xXyYzZ',GC)
    if B.loin: return
    FA_(B,r,a,b_,h-.22,h,-.2,-.12,PE,'xXyzZ',GC);B.pres and [raies(B,R(r.p(x,0,s),r.y,-r.x) if 0 else r,a+.02,b_-.02,h-.2,.17,-.11) for x,s in((0,0),)]
def atelier(B):
    ep=.25;f2=lambda a,b_,c,d:(a,b_,c,d);T=dict(S=[(1.,5.2,-.1,4.),(6.75,8.25,1.1,3.3),(9.75,11.25,1.1,3.3),(12.8,17.,-.1,4.)],E=[(1.2,2.5,-.1,2.4),(4.6,6.,1.2,3.1),(8.2,9.6,1.2,2.5),(8.2,9.6,3.9,5.1)],N=[(1.4,2.8,3.9,5.1),(4.4,5.8,3.9,5.1),(1.4,2.8,1.1,2.5),(4.4,5.8,1.1,2.5),(14.6,16.,1.2,3.2)],W=[(1.5,2.9,1.2,3.3),(9.1,10.5,1.2,3.3)]);c=cotes((-9,9,-6,6));B.dedans.append((-9,-6,9,6,F,ZV+1.4))
    for s,Q in T.items():
        r,L=mur_p(B,*c[s],-.5,ZV,BRI,Q,ep,BPE);socle(B,r,L,[q for q in Q if q[2]<.5],.8)
        for i,q in enumerate(Q): q[2]>.5 and verr(B,r,q,20+i,GC)
        if B.loin: continue
        FA_(B,r,-.04,L+.04,ZV-.3,ZV,-.02,.12,PIE,'xXyYzZ');[FA_(B,r,a-.28,a+.28,-.5,ZV-.3,-.02,.13,BRI,'xXyYZ') for a in((.28,6.,12.,L-.28) if L>14 else (.28,3.6 if s=='E' else 6.,L-.28))]
    r,L=repere(*c['S']);[rideau(B,r,a,b_,4.) for a,b_ in((1.,5.2),(12.8,17.))];B.loin or (FA_(B,r,7.05,10.95,4.1,4.95,-.02,.07,PE,'xXyYzZ',GC),lettre(B,r,'atelier',9.,4.52,3.8,.085),[lampion(B,r,x,3.7) for x in(6.35,11.65)]);r,L=repere(*c['E']);huis(B,r,1.2,2.5,F,2.4,GC,ep)
    for i in range(3):
        x0=-9+6*i;x1=x0+6
        for nom,m_ in(('S',1),('N',-1)):
            r,L=repere(*c[nom]);Q=[(6*i,ZV,0),(6*i+6,ZV,0),(6*i,ZP,0)] if m_==1 else [(18-6*i-6,ZV,0),(18-6*i,ZV,0),(18-6*i,ZP,0)];B.face(r,Q,*TL(OND,GC));B.bute([r.p(*q) for q in Q]);B.face(r,[(a,z,-.12) for a,z,_ in Q[::-1]],'ind_im_enduit_pk_plaf')
            if not B.loin: h=[q for q in Q if q[1]==ZP][0][0];l=6*i+6 if m_==1 else 18-6*i-6;B.barre(r.p(h,ZP+.06,-.02),r.p(l,ZV+.06,-.02),Z3,.3,.12,PE,BLP,True);B.barre(r.p(h,ZV,-.02),r.p(h,ZP+.1,-.02),r.z,.2,.22,PE,BLP,True)
        pan(B,(x1,-6.12,ZV),(x1,6.12,ZV),(x0,-6.12,ZP),GC,'ind_im_enduit_pk_plaf',BLP,'onde',.14,(0,0));r,L=repere((x0,5.95),(x0,-5.95))
        FA_(B,r,0,L,ZV-.02,ZV+.34,-.12,.04,PE,'xXyYzZ',GC);FA_(B,r,0,L,ZP-.14,ZP+.12,-.14,.16,PE,'xXyYzZ',BLP);verr(B,r,(.05,L-.05,ZV+.34,ZP-.14),40+i,GC,None);B.bute([r.p(0,ZV),r.p(L,ZV),r.p(L,ZP),r.p(0,ZP)])
        if B.loin: continue
        [B.barre((x0+.12,y,ZP-.3),(x1-.05,y,ZV-.26),Z3,.1,.2,PE,BLP,False) for y in(-3.,0.,3.)]
        if i: B.barre((x0,-5.8,ZV-.24),(x0,5.8,ZV-.24),Z3,.2,.42,PE,BLP,False)
    n=2. if B.pres else 4.;[quad(B,[(x,y,F) for x,y in q],Z3,SOLB,0,bute=True) for q in morceaux(sh.box(-8.8,-5.8,8.8,5.8),n if not B.loin else 40.)]
    if B.loin: return
    bas_mur(B,(-8.74,8.74,-5.74,5.74),F,[(-8.25,-3.55,-6,-5.5),(3.55,8.25,-6,-5.5),(8.5,9,-4.95,-3.35)],GC,1.,JA)
    for x,y,a,b_ in((-1.75,-4.75,3.1,5.1),(4.4,-5.2,3.,5.4)): [bx(B,SOL,*q,F-.01,F+.011,PE,'Z',JA) for q in((x,x+a,y,y+.09),(x,x+a,y+b_-.09,y+b_),(x,x+.09,y,y+b_),(x+a-.09,x+a,y,y+b_))]
    # le bureau en mezzanine, ses fenetres sur l'atelier, son escalier
    G=3.;dalle_poly(B,rect(0,8.75,1.3,5.75),G,.2,(),m=PLA,mb=BH);[ba(B,(x,1.35,G-.31),(x,5.7,G-.31),.12,.2,PE,GC) for x in(.1,3.,5.9,8.6)];ba(B,(0,1.36,G-.28),(8.75,1.36,G-.28),.12,.26,PE,JA);[pot(B,x,1.38,0,G-.4,.16,PE,GC) for x in(.1,4.4)]
    esc(B,(-4.7,5.05,F),(1,0),4.7,G-F,1.35,(0,1),PLA,GC,JA);rampe(B,[(.06,4.3,G),(.06,1.38,G),(1.6,1.38,G)],JA)
    r,L=repere((1.6,1.38),(8.75,1.38));FA_(B,r,0,L,G,G+.95,-.1,0,BV,'xXyYzZ');B.bloc(r,0,L,G,G+.95,-.1,0);verr(B,r,(.05,L-.05,G+.95,G+2.05),60,GC,None);FA_(B,r,-.05,L,G+2.05,G+2.22,-.2,0,PE,'xXyYzZ',GC)
    r,L=repere((1.6,5.75),(1.6,1.38));[(FA_(B,r,a,b_,z0,z1,-.1,0,BV,'xXyYzZ'),B.bloc(r,a,b_,z0,z1,-.1,0)) for a,b_,z0,z1 in((0,.25,G,G+2.35),(1.5,L,G,G+.95),(.25,1.5,G+2.3,G+2.45))];verr(B,r,(1.55,L-.05,G+.95,G+2.05),61,GC,None);FA_(B,r,1.5,L,G+2.05,G+2.22,-.2,0,PE,'xXyYzZ',GC);[FA_(B,r,a,a+.08,G,G+2.4,-.14,.04,PE,'xXyYzZ',GC) for a in(.2,1.47)]
    lettre(B,R((-8.73,-1.3,0),Y3,Z3),'outils',0,1.95,1.9,.012);lettre(B,R((-3.,5.73,0),(-1,0,0),Z3),'numero',1.,3.9,1.7,.012)
    if B.pres: [lampe(B,x,y,ZV-.48,2.3,11.) for x,y in((-3.,-2.6),(-3.,2.6),(3.,-2.8))];lampe(B,5.9,3.4,G-.42,1.7,7.);lampe(B,3.,3.4,ZV-.48,1.8,7.)
# ---------------------------------------------------------------- la grue a aimant : portique jaune de 18,6 m
def grue(B):
    Y=8.1;Hb=8.4;br=lambda a,b_,w,t=JA,h=None,up=X3:B.barre(a,b_,up,w,h or w,PE,t,True)
    for s in(-1,1):
        y=s*Y;br((-1.75,y,.62),(-.55,y,Hb),.3);br((1.75,y,.62),(.55,y,Hb),.3);br((-2.1,y,.55),(2.1,y,.55),.34,JA,.36,Z3);[B.bloc(SOL,q-.2,q+.2,y-.18,y+.18,0,4.) for q in(-1.5,1.5)];B.bloc(SOL,-2.1,2.1,y-.17,y+.17,.3,.75)
        if B.loin: continue
        br((-1.42,y,2.9),(1.42,y,2.9),.16);br((-1.4,y,3.),(.82,y,6.6),.12);br((-.8,y,6.7),(.8,y,6.7),.14)
        for q in(-1.6,1.6): B.tube([(q,y-.13,.24),(q,y+.13,.24)],.24,PE,12 if B.pres else 8,GC,True)
    a,b_=-Y-1.4,Y+1.4
    for x in(-.62,.62):
        br((x,a,Hb+.1),(x,b_,Hb+.1),.2,JA,None,Z3);br((x,a,Hb+1.3),(x,b_,Hb+1.3),.16,JA,None,Z3)
        n=16 if not B.loin else 6;y=np.linspace(a,b_,n+1);[br((x,y[i],Hb+(.16 if i%2 else 1.26)),(x,y[i+1],Hb+(1.26 if i%2 else .16)),.1) for i in range(n)];B.bute([(x,a,Hb),(x,b_,Hb),(x,b_,Hb+1.4),(x,a,Hb+1.4)])
    if not B.loin: [br((-.62,q,Hb+1.3),(.62,q,Hb+1.3),.1,JA,None,Z3) for q in np.linspace(a,b_,9)]
    bx(B,SOL,-.85,.85,-.8,.8,Hb+1.38,Hb+2.1,PE,'xXyYzZ',GC);bx(B,SOL,-.3,.3,-1.3,-.8,Hb+1.38,Hb+1.8,PE,'xXyYzZ',NOR_)
    # la cabine du grutier, sous la poutre
    x0,x1,y0,y1,z0,z1=-.95,.95,-6.8,-5.,5.95,8.15;bx(B,SOL,x0,x1,y0,y1,z0,z0+.75,PE,'xXyYzZ',JA);bx(B,SOL,x0-.1,x1+.1,y0-.1,y1+.1,z1-.12,z1+.06,PE,'xXyYzZ',BLP);bx(B,SOL,-.5,.5,-6.3,-5.5,z1,Hb+.05,PE,'xXyY',GC);B.bloc(SOL,x0,x1,y0,y1,z0,z1)
    for p,q in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): r,L=repere(p,q);FA.vitre(B,r,.05,L-.05,z0+.75,z1-.12,-.04,(3,0));FA_(B,r,-.02,.1,z0+.7,z1-.1,-.1,.02,PE,'xXzZ',JA);B.loin or FA_(B,r,L/2-.03,L/2+.03,z0+.7,z1-.1,-.05,.0,PE,'xXzZ',JA)
    # cables, aimant, epave suspendue (posee par autos_pk.py)
    [B.tube([(x,y,Hb+1.4),(x*.5,y*.5,4.95)],.028 if B.pres else .04,PE,4,NOR_) for x in(-.35,.35) for y in(-.35,.35)];B.tour((0,0,4.42),[(0,0),(.82,0),(.86,.06),(.86,.3),(.7,.4),(.3,.44),(.24,.62),(0,.62)],PE,18 if B.pres else 10,GC);B.loin or B.tour((0,0,4.5),[(.875,0),(.875,.12)],PE,18 if B.pres else 10,JA)
# ---------------------------------------------------------------- petit kit de la casse
def traverses(B): [bx(B,SOL,x-.1,x+.1,-.85,.85,-.05,.2,POU,'xXyYZ') for x in(-.55,.55)]
def cales(B): [bx(B,SOL,x-.09,x+.09,y-.11,y+.11,-.02,.14,POU,'xXyYZ') for x in(-.86,.86) for y in(-.68,.68)]
def pneus(B):
    """a square pile of tyres, 3 by 3, all the same height"""
    k=7;n=9 if B.pres else 6
    for i in(-1,0,1):
        for j in(-1,0,1):
            r=R((i*.67,j*.67,0),X3,Y3)
            if i or j: revol(B,r,[q for t in range(k) for q in((.285,.205*t),(.33,.205*t+.10))]+[(.285,.205*k)] if not B.loin else [(.33,0),(.33,.205*k)],PE,n,NOR_)
            revol(B,r,[(.285,.205*k),(.19,.205*k),(.19,.205*k-.3)],PE,n,NOR_);disque(B,r,.2,.205*k-.3,PE,NOR_,n)
    B.bloc(SOL,-1.,1.,-1.,1.,0,.205*k)
def etabli(B):
    bx(B,SOL,-1.5,1.5,-.35,.35,.84,.92,BRC,'xXyYzZ');[bx(B,SOL,x-.05,x+.05,y-.05,y+.05,0,.84,PE,'xXyY',GC) for x in(-1.4,1.4) for y in(-.28,.28)];bx(B,SOL,-1.4,1.4,-.3,.3,.22,.27,BRC,'xXyYzZ');bx(B,SOL,-1.35,-.55,-.28,.28,.27,.62,PE,'xXyYzZ',RG);bx(B,SOL,-.4,.2,-.25,.25,.27,.55,PE,'xXyYzZ',GC);B.bloc(SOL,-1.5,1.5,-.35,.35,0,.92)
    if not B.loin: bx(B,SOL,.86,1.02,.0,.34,.92,1.1,PE,'xXyYZ',4);bx(B,SOL,.74,1.14,.24,.32,1.02,1.18,PE,'xXyYzZ',4);B.tube([(.94,.3,1.04),(.94,.52,1.04)],.018,PE,6,BLP);bx(B,SOL,-1.1,-.5,-.2,.12,.92,1.16,PE,'xXyYZ',RG)
def pont(B):
    """a two-post lift; the car comes from autos_pk.py"""
    for s in(-1,1):
        y=s*1.42;bx(B,SOL,-.17,.17,y-.13,y+.13,0,3.7,PE,'xXyYZ',JA,True);bx(B,SOL,-.4,.4,y-.24,y+.24,-.02,.05,PE,'xXyYZ',GC);bx(B,SOL,-.24,.24,s*1.2-.1,s*1.2+.1,2.2,2.75,PE,'xXyYzZ',GC)
        for x in(-1.,1.): B.barre((x*.15,s*1.16,2.36),(x,s*.62,2.40),Z3,.13,.11,PE,GC,True);bx(B,SOL,x-.1,x+.1,s*.62-.1,s*.62+.1,2.4,2.56,PE,'xXyYzZ',NOR_)
    bx(B,SOL,-.12,.12,-1.42,1.42,3.7,3.82,PE,'xXyYzZ',JA)
# ---------------------------------------------------------------- les sols : un seul morceau par lieu, jusque sous les murs
SOUS=dict(atelier=.22,usine=.42)
def sol(B,qui):
    os.environ['PU']=qui;import importlib;importlib.reload(PL);ru=PL.surfaces(sh,AF)['ru'];pe=lambda c:float(PL.pente(*c[:2]));p=4. if B.pres else 8. if B.moyen else 40.;SO=BITU if qui=='cs' else TERR
    pos=lambda n:AF.translate(sh.Polygon(PL.BAT[n]['P']).buffer(-SOUS[n],join_style='mitre'),PL.BAT[n]['u'],PL.BAT[n]['v']);ru=ru.difference(sh.union_all([pos(n) for n in PL.BAT if n in SOUS]));T=PL.TER;J=sh.box(T['u']-T['lx'],T['v']-T['ly'],T['u']+T['lx'],T['v']+T['ly']);qui=='tg' and (ru:=ru.difference(J))
    def pose_(G,m,z,bute=True,pas=None):
        for q in morceaux(G,pas or p): quad(B,[(*c[:2],z+pe(c)) for c in q],Z3,m,0,bute=bute)
    A,Z_,_=PL.CHEM;ch=sh.LineString((A,Z_)).buffer(3.4,cap_style='flat');pose_(ru.difference(ch),SO,0.);pose_(ru.intersection(ch),SO,0.,pas=2. if B.pres else 4.)
    if not B.loin:
        for g in sh.get_parts(ru.segmentize(2.)):
            c=list(sh.geometry.polygon.orient(g).exterior.coords)
            for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],-.4+pe(a)),(*b_[:2],-.4+pe(b_)),(*b_[:2],pe(b_)),(*a[:2],pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),SO)
    if qui=='tg':
        u,v,lx,ly=T['u'],T['v'],T['lx'],T['ly'];C=sh.union_all([sh.box(u+s*lx-(4.6 if s>0 else 0),v-1.8,u+s*lx+(4.6 if s<0 else 0),v+1.8) for s in(-1,1)]);pose_(J.difference(C),JEU,0.);pose_(C,CLEF,0.)
        if B.loin: return
        li=lambda L_,w=.07:sh.LineString(L_).buffer(w/2,cap_style='square',join_style='mitre');ar=lambda x,y,ra,a,b_,n=22:li([(x+ra*cos(t),y+ra*sin(t)) for t in np.linspace(a,b_,n if B.pres else n//2)]);E=[sh.LineString(list(J.buffer(-.12,join_style='mitre').exterior.coords)).buffer(.045,join_style='mitre'),li([(u,v-ly+.1),(u,v+ly-.1)]),ar(u,v,1.6,0,2*pi)]
        for s in(-1,1): x=u+s*lx;E+=[li([(x,v-1.8),(x-s*4.6,v-1.8),(x-s*4.6,v+1.8),(x,v+1.8)]),ar(x-s*4.6,v,1.6,pi/2 if s>0 else -pi/2,3*pi/2 if s>0 else pi/2,14),ar(x-s*.6,v,4.75,pi/2 if s>0 else -pi/2,3*pi/2 if s>0 else pi/2,24)]
        for g in sh.get_parts(sh.union_all(E).intersection(J)):
            for q in sh.get_parts(sh.constrained_delaunay_triangles(g)): quad(B,[(*c,.012) for c in list(sh.geometry.polygon.orient(q).exterior.coords)[:-1]],Z3,PE,BLP,bute=False) if q.area>1e-4 else None
    else:
        for y in(-12-8.1,-12+8.1): bx(B,SOL,-15.,11.,y-.05,y+.05,-.02,.012,PE,'Z',GC)
        if not B.loin:
            for v in PL._V: E=sh.box(-14.4,v-1.2,1.2,v+1.2);[bx(B,SOL,*q,.0,.011,PE,'Z',JA) for q in((-14.4,1.2,v-1.25,v-1.15),(-14.4,1.2,v+1.15,v+1.25),(1.1,1.2,v-1.15,v+1.15),(-14.4,-14.3,v-1.15,v+1.15))]
        cloture_(B)
def cloture_(B):
    """painted corrugated iron, posts and rail; the gate with its sign on the cut corner, a second opening to the east"""
    P=PL.CLOP;H=2.3;A=PL.CHEM[0];SEG=[(P[0],P[1]),(P[1],(PL.X1,PL.OUVRE[0])),((PL.X1,PL.OUVRE[1]),P[2]),(P[2],P[3])];r,L=repere(P[3],P[4]);m=L/2 if 0 else float(np.dot(np.array((*A,0))-r.p(0,0,0),r.x));g=2.9;SEG+=[(P[3],tuple(r.p(m-g,0,0)[:2])),(tuple(r.p(m+g,0,0)[:2]),P[4]),(P[4],P[0])];k_=0
    for a,b_ in SEG:
        q,l=repere(a,b_);n=max(1,round(l/2.5));B.bloc(q,0,l,-.3,H,-.05,.05)
        if B.loin: B.face(q,[(0,-.2,0),(l,-.2,0),(l,H,0),(0,H,0)],*TL(OND,GC));B.face(q,[(l,-.2,-.03),(0,-.2,-.03),(0,H,-.03),(l,H,-.03)],*TL(OND,GC));continue
        for i in range(n):
            x0,x1=l*i/n,l*(i+1)/n;t=(GC,GC,BC)[k_%3];k_+=1;B.face(q,[(x0,-.25,.03),(x1,-.25,.03),(x1,H,.03),(x0,H,.03)],*TL(OND,t));B.face(q,[(x1,-.25,-.03),(x0,-.25,-.03),(x0,H,-.03),(x1,H,-.03)],*TL(OND,t));[FA_(B,q,x0,x1,z,z+.09,-.1,-.03,PE,'yYz',GC) for z in(.5,1.75)]
        for i in range(n+1): FA_(B,q,l*i/n-.06,l*i/n+.06,-.4,H+.08,-.14,.05,PE,'xXzZY',GC)
        FA_(B,q,0,l,H,H+.08,-.07,.07,PE,'xXyYzZ',JA)
    for s in(-1,1):
        x=m+s*(g+.02);FA_(B,r,x-.18,x+.18,-.7,5.3,-.18,.18,PE,'xXyYzZ',GC);B.bloc(r,x-.18,x+.18,-.7,5.3,-.18,.18)
        if not B.loin: h=R(r.p(x-s*.22,0,-.2),-r.z*.985-r.x*s*.17,Z3);[B.face(h,Q,*TL(OND,BC)) for Q in([(0,.05,.02),(2.6,.05,.02),(2.6,2.25,.02),(0,2.25,.02)],[(2.6,.05,-.02),(0,.05,-.02),(0,2.25,-.02),(2.6,2.25,-.02)])];[FA_(B,h,*q,-.05,.05,PE,'xXyYzZ',JA) for q in((0,2.6,.03,.13),(0,2.6,2.2,2.3),(0,.1,.03,2.3),(2.5,2.6,.03,2.3))];B.bloc(h,0,2.6,.03,2.3,-.04,.04)
    FA_(B,r,m-g-.2,m+g+.2,4.1,5.12,-.07,.07,PE,'xXyYzZ',GC);lettre(B,r,'casse',m,4.61,5.5,.085);lettre(B,R(r.p(m,0,0),-r.x,Z3),'casse',0,4.61,5.5,.085);B.loin or [FA_(B,r,m-g,m+g,z,z+.12,-.1,.1,PE,'xXyYzZ',JA) for z in(3.98,5.12)]
KIT=dict(pk_auto=cales,pk_pneus=pneus,pk_etabli=etabli,pk_pont=pont,pk_fresque=fresque,pk_panier=panier,**{'pk_pile_%d'%i:traverses for i in range(1,6)})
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
TOUS=dict(usine=usine,atelier=atelier,grue=grue,sol_cs=lambda B:sol(B,'cs'),sol_tg=lambda B:sol(B,'tg'))
if __name__=='__main__':
    import traceback,json,autos_pk;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'kit']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pk_kit' if n=='kit' else 'entrepot_pk_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pk_'+n,rentre(avec(n,TOUS[n])),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);n in('kit','grue') and autos_pk.ajoute(f);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',[{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']} for a in P_.assets.values()],'col',[a['col']['n'] for a in P_.assets.values()],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-700:],flush=True)
