"""fab_ev.py [epave cabane ballon camp...] : tous les objets de l evasion -> ../pret/ev_kit.json|bin. bash py.sh fab_ev.py. Origine au sol."""
import sys,os,json,math,random,numpy as np
os.environ['PV']='potager';Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,Q+'evasion/donnees');sys.path.insert(0,Q+'petits3/donnees')
from bat_pv import *
sys.path.append(Q+'aerodrome/pylib');import plan_ev as EV
D=Q+'evasion/';rad=math.radians
import glob as _g
for _k in MATL:       # les bois du kit : les memes images existent deja dans le jeu sous leur nom d origine (bo_)
    for _c in('couleur','relief','rugosite_metal'):
        _v=str(MATL[_k].get(_c));
        if _v.startswith('pv_') and _g.glob(Q+'ferme/pret/bo_'+_v[3:]): MATL[_k][_c]='bo_'+_v[3:]
def tex(n,cote,col=None,nor=None,ar=None,rug=.75,metal=0.):
    m='ind_im_enduit_ev_'+n;MATL[m]=dict(couleur=col or 'ev_%s_col.webp'%n,relief=nor or 'ev_%s_nor.webp'%n,rugosite_metal=ar or 'ev_%s_arm.webp'%n,rugosite=rug,metal=metal,verre=False);COTE[m]=cote;return m
PLA=tex('pl',1.5,nor='bo_pl_nor.webp',ar='bo_pl_arm.webp');BV=tex('bv',2.,nor='bo_bv_nor.webp',ar='bo_bv_arm.webp');BH=tex('bh',1.87,nor='bo_bh_nor.webp',ar='bo_bh_arm.webp');POU=tex('pou',.8,nor='bo_pou_nor.webp',ar='bo_pou_arm.webp');FIL.update({PLA:'u',BV:'v',BH:'u',POU:'v'});import formes_pv as _F
_G=globals();
_c=dict(nor='ev_coque_nor.webp',ar='ev_coque_arm.webp');ROG,BLN,RUI=tex('rouge',4.,**_c),tex('blanc',4.,**_c),tex('roui',3.,**_c)
_t=dict(nor='ev_toile_nor.webp',ar='ev_toile_arm.webp');OSI=tex('osier',1.,ar='ev_toile_arm.webp');TOI,BAL=tex('toile',1.,**_t),tex('ballon',1.,**_t);BAR=tex('bard',2.4,nor='bo_tav_nor.webp',ar='bo_tav_arm.webp')
NOM_='ind_grille_ev_nom';MATL[NOM_]=dict(couleur='ev_nom_col.webp',rugosite=.8,metal=0.,verre=False);COTE[NOM_]=1.
JAU,BLEU,OR,GRF,NOIR,TAN,OLI,GRI=1,4,9,6,13,14,7,5
_b=open(Q+'rue/donnees/base27.py',encoding='utf8').read();exec('def colimacon'+_b.split('\ndef colimacon')[1].split('\ndef marches')[0])
_b=open(Q+'lac/donnees/bat_lc.py',encoding='utf8').read();exec('def anneau'+_b.split('\ndef anneau')[1].split('\ndef lod')[0])
s01=lambda t:(lambda t:t*t*(3-2*t))(min(1.,max(0.,t)))
_J={}
def lod(B,f,n,x=0,y=0,z=0,a=0,s=1.,col=False,inc=None):
    """a free model of another kit set inside our object"""
    if f not in _J: _J[f]=(json.load(open(Q+f+'.json')),open(Q+f+'.bin','rb').read())
    j,b_=_J[f];P_=j['assets'][n]['parts'];l='near' if B.pres else 'far' if B.loin else 'moyen';L=P_.get(l) or P_.get('mid') or P_['near'];c,s_=math.cos(rad(a)),math.sin(rad(a));R3=np.array([[c,-s_,0],[s_,c,0],[0,0,1]]);R3=(inc@R3 if inc is not None else R3);mi,ma=np.full(3,9e9),-np.full(3,9e9)
    for p in L:
        g=lambda t,k,m:np.frombuffer(b_,t,p['n']*m,p[k]).reshape(-1,m).astype(float);V=(g('<u2','p',4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']))*s;MATL.setdefault(p['m'],j['mats'][p['m']]);COTE.setdefault(p['m'],1.);cl=np.frombuffer(b_,'u1',p['n']*4,p['c']).reshape(-1,4)[:,3];X=np.frombuffer(b_,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)
        V=V@R3.T+np.array([x,y,z]);mi,ma=np.minimum(mi,V.min(0)),np.maximum(ma,V.max(0));N=g('i1','r',4)[:,:3]/127.@R3.T;U=g('<f4','u',2)
        for t in np.unique(cl): w=(cl[X[:,0]]==t);B.tri(p['m'],V,N,U,int(t),X[w])
    if col and B.pres: B.bloc(SOL,mi[0]+.05,ma[0]-.05,mi[1]+.05,ma[1]-.05,mi[2],ma[2]-.03)
def drap(B,P,N=None,c=0,nc=4,m=None,pas=1.2,deux=True,bute=False):
    """cloth: grid P[i][j] ; column c of the picture ; j runs along V ; smooth normals"""
    P=np.array(P,float);m=m or TOI;n,k,_=P.shape;du,dv=np.gradient(P,axis=0),np.gradient(P,axis=1);M=np.cross(du,dv);M/=np.linalg.norm(M,axis=2,keepdims=True)+1e-9;L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P[n//2],axis=0),axis=1))])/pas
    U=np.zeros((n,k,2));U[...,0]=(c+.06+.88*np.linspace(0,1,n)[:,None])/nc;U[...,1]=L[None];I=np.arange(n*k).reshape(n,k);X=[t for i in range(n-1) for j in range(k-1) for t in((I[i,j],I[i+1,j],I[i+1,j+1]),(I[i,j],I[i+1,j+1],I[i,j+1]))]
    B.tri(m,P.reshape(-1,3),M.reshape(-1,3),U.reshape(-1,2),0,X)
    if deux and not B.loin: B.tri(m,(P-M*.012).reshape(-1,3),-M.reshape(-1,3),U.reshape(-1,2),0,[q[::-1] for q in X])
    if bute:
        for i in range(n-1):
            for j in range(k-1): q=[P[i,j],P[i+1,j],P[i+1,j+1],P[i,j+1]];B.bute(q);B.bute(q[::-1])
def corde(B,a,b_,r=.018,mou=0.,t=TAN,n=6):
    if B.loin: return
    a,b_=u3(a),u3(b_);k=n if mou and B.pres else 3 if mou else 1;B.tube([a+(b_-a)*i/k-(0,0,mou*4*(i/k)*(1-i/k)) for i in range(k+1)],r,PE,5 if B.pres else 3,t)
def tore(B,c,ax,R0,r,m=PE,t=NOIR,n=16,k=8):
    c=u3(c);ax=N3(u3(ax));e=N3(np.cross(ax,Z3 if abs(ax[2])<.9 else X3));f=np.cross(ax,e);n=n if B.pres else 8;B.tube([c+(e*math.cos(2*math.pi*i/n)+f*math.sin(2*math.pi*i/n))*R0 for i in range(n+1)],r,m,k,t)
def tourne(B,R3,d):
    for k,v in B.T.items(): B.T[k]=[np.concatenate([A[...,:3]@R3.T+d,A[...,3:6]@R3.T,A[...,6:]],-1) for A in v]
    B.col=[[R3@np.asarray(p,float)+d for p in t] for t in B.col]
# ------------------------------------------------------------------ 1. l epave
ZF,ZD,ZP,ZG=EV.ZF,EV.ZD,EV.ZP,EV.ZG
def XX(xm,z): return xm+((xm-6)/11)**2*(2.9*z/6.9-2.) if xm>6 else xm-(-12-xm)/5*.06*z if xm<-12 else xm
def YY(xm,z):
    f,n=1.,5.
    if xm>5: t=(xm-5)/12;f=1-t**(1.9+1.3*min(z/5,1.2));n=5-3.6*t
    if xm<-12: t=(-12-xm)/5;f=1-.24*t*t;n=5-2.4*t
    return max(4.2*f*(1+.012*max(z-2,0))*(min(z,2.)/2.)**(1/n),.03)
def HT(xm): return 5.5+1.4*s01((xm-8.7)/2.4)+.25*s01((-13-xm)/3.5)
def PC(xm,z,sg,e=0.):
    """a point of the hull and its outward normal, moved in by e"""
    d=.02;p=lambda a,b_:np.array([XX(a,b_),YY(a,b_),b_]);n=np.cross(p(xm+d,z)-p(xm-d,z),p(xm,z+d)-p(xm,max(z-d,.01)));n=-n if n[1]<0 else n;n/=np.linalg.norm(n)+1e-9;q=(p(xm,z)-n*e);return q*(1,sg,1),n*(1,sg,1)
BRE=[(-1.5,.9),(1.4,.9),(1.5,1.35),(1.85,1.7),(1.35,2.05),(1.45,2.5),(1.2,2.75),(1.7,3.25),(1.0,3.4),(.85,3.85),(.45,3.55),(.1,3.62),(-.4,4.0),(-.6,3.55),(-1.05,3.45),(-1.85,3.3),(-1.45,2.8),(-1.7,2.3),(-1.35,1.95),(-1.6,1.4)]
import shapely as sh_
def panneau_b(n):
    """the port side round the breach: cells kept, their edge pulled onto the torn line"""
    po=sh_.Polygon(BRE);nx,nz=n;xs,zs=np.linspace(-2.4,2.4,nx+1),np.linspace(.5,4.4,nz+1);O=[]
    def f(x,z):
        if po.contains(sh_.Point(x,z)): q=po.exterior.interpolate(po.exterior.project(sh_.Point(x,z)));return q.x,q.y
        return x,z
    for i in range(nx):
        for j in range(nz):
            if po.contains(sh_.Point((xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2)): continue
            q=[f(xs[i],zs[j]),f(xs[i+1],zs[j]),f(xs[i+1],zs[j+1]),f(xs[i],zs[j+1])];O.append(q)
    return O
def peau(B,cols,niv,sg,e=0.,mats=None,envers=False,saute=None,haut=True):
    """one side of the hull (e: set in by e, envers: seen from inside)"""
    for a,b_ in zip(cols,cols[1:]):
        if saute and a>=saute[0]-1e-6 and b_<=saute[1]+1e-6: continue
        for z0,z1 in zip(niv,niv[1:]):
            za,zb=((z1 if z1<4.7 else HT(a)),(z1 if z1<4.7 else HT(b_)));K=[PC(a,z0,sg,e),PC(b_,z0,sg,e),PC(b_,zb,sg,e),PC(a,za,sg,e)];cell(B,K,mats(z0) if mats else RUI,envers,sg)
def cell(B,K,m,envers,sg):
    P=np.array([k[0] for k in K]);N=np.array([k[1] for k in K])*(-1 if envers else 1);k_=COTE[m];U=np.array([(p[0]/k_,-p[2]/k_) for p in P]);o=[0,1,2,3] if (np.cross(P[1]-P[0],P[2]-P[0])+np.cross(P[2]-P[0],P[3]-P[0]))@N.mean(0)>0 else [3,2,1,0];B.tri(m,P[o],N[o],U[o],0)
def bute_peau(B,cols,niv,sg,e=0.,envers=False,saute=None):
    for a,b_ in zip(cols,cols[1:]):
        if saute and a>=saute[0]-1e-6 and b_<=saute[1]+1e-6: continue
        for z0,z1 in zip(niv,niv[1:]):
            K=[PC(a,z0,sg,e),PC(b_,z0,sg,e),PC(b_,z1 if z1<4.7 else HT(b_),sg,e),PC(a,z1 if z1<4.7 else HT(a),sg,e)];P=np.array([k[0] for k in K]);w=(np.cross(P[1]-P[0],P[2]-P[0])@K[0][1]>0)!=envers;B.bute(P if w else P[::-1])
def pont(B,xs,z,trous,m,ds=None,ep=.12,marge=.1):
    """a deck between the two sides, with square holes (x0,x1,y0,y1)"""
    X_=sorted({round(x,3) for x in[*xs,*[v for q in trous for v in q[:2] if xs[0]<v<xs[-1]]]})
    for a,b_ in zip(X_,X_[1:]):
        T=sorted((q[2],q[3]) for q in trous if q[0]<(a+b_)/2<q[1]);ya,yb=YY(a,z)-marge,YY(b_,z)-marge;E=[(-ya,-yb)]+[(v,v) for q in T for v in q]+[(ya,yb)]
        for k in range(0,len(E),2):
            (p0,p1),(q0,q1)=E[k],E[k+1]
            if q0-p0<.02 and q1-p1<.02: continue
            quad(B,[(a,p0,z),(b_,p1,z),(b_,q1,z),(a,q0,z)],Z3,m,0,'u',True)
            if ds and not B.loin: quad(B,[(a,p0,z-ep),(b_,p1,z-ep),(b_,q1,z-ep),(a,q0,z-ep)],(0,0,-1),ds,0,None,True)
def cloison_(B,x,z0,z1,m,sx,ep=.08):
    n=4;Zs=np.linspace(z0,z1,n+1)
    for a,b_ in zip(Zs,Zs[1:]): quad(B,[(x,-YY(x,a)+ep,a),(x,YY(x,a)-ep,a),(x,YY(x,b_)-ep,b_),(x,-YY(x,b_)+ep,b_)],(sx,0,0),m,0,None,True)
def hublot(B,r,x,y,ra=.21):
    if B.loin: return
    n=12 if B.pres else 7;B.face(r,[(x+ra*math.cos(2*math.pi*i/n),y+ra*math.sin(2*math.pi*i/n),.012) for i in range(n)],PE,NOIR);B.pres and B.tube([r.p(x+ra*math.cos(2*math.pi*i/n),y+ra*math.sin(2*math.pi*i/n),.02) for i in range(n+1)],.032,PE,5,TAN)
def cadre(B,r,q,l=.058,t=ROU,z0=-.13,z1=.04):
    if B.loin: return
    a,b_,c,d=q;[FA._bo(B,r,*k,z0,z1,PE,'xXyYzZ',t) for k in((a-l,a,c-l,d+l),(b_,b_+l,c-l,d+l),(a,b_,d,d+l),(a,b_,c-l,c)) if k[3]>.02 or c>.1]
def garde_f(B,P,h=1.,t=CREM,pas=1.4):
    """steel rail"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a);B.bute([a,b_,b_+up,a+up]);B.bute([a+up,b_+up,b_,a])
        if B.loin: continue
        k=max(1,round(L/pas));[B.tube([a+up*q,b_+up*q],.026 if q==1 else .017,PE,6 if B.pres else 3,t) for q in((1,.66,.33) if B.pres else (1,.5))];[B.tube([a+(b_-a)*i/k,a+(b_-a)*i/k+up],.024,PE,5,t) for i in range(k+1)]
def escal_f(B,p0,d,L,H,w,g=(1,1),t=GRF):
    """steel stair"""
    d=u3((d[0],d[1],0));q=u3((-d[1],d[0],0));p0=u3(p0);r=R(p0,d,q);S_=d*L+u3((0,0,H));n=round(H/(.19 if B.pres else .38))
    if B.loin: quad(B,[p0-q*w/2,p0+q*w/2,p0+q*w/2+S_,p0-q*w/2+S_],Z3-d*.7,RUI)
    else: [B.barre(p0+q*e*(w/2-.03)-(0,0,.09),p0+q*e*(w/2-.03)-(0,0,.09)+S_,Z3,.05,.24,RUI,0,True) for e in(-1,1)];[B.boite(r,L*i/n,L*(i+1)/n+.03,-w/2+.05,w/2-.05,H*(i+1)/n-.035,H*(i+1)/n,PLA,'xXzZ') for i in range(n)]
    B.bute([r.p(-.02,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(-.02,w/2,0)]);B.bute([r.p(-.02,w/2,-.25),r.p(L,w/2,H-.25),r.p(L,-w/2,H-.25),r.p(-.02,-w/2,-.25)])
    for e,on in zip((1,-1),g): on and garde_f(B,[p0+q*e*(w/2-.03),p0+q*e*(w/2-.03)+S_],.95,t)
def epave(B):
    P_,M_=B.pres,B.moyen;COL=[-17,-15.5,-14,-12,-9.5,-7,-4.5,-2.4,2.4,4.5,6,7.5,9,10.3,11.6,12.8,13.9,14.9,15.7,16.4,16.8,17.] if P_ else [-17,-14,-12,-7,-2.4,2.4,6,9,10.3,11.6,13.4,15,16.2,17.] if M_ else [-17,-12,-2.4,2.4,6,9,11.6,14.4,17.]
    NIV=[.1,.4,.9,1.6,2.1,2.6,3.6,4.6,9.] if P_ else [.1,.9,1.8,2.6,4.6,9.] if M_ else [.1,1.4,2.6,9.];mt=lambda z:ROG if z<2.55 else BLN
    for sg in(1,-1):
        peau(B,COL,NIV,sg,0.,mt,saute=(-2.4,2.4) if sg>0 else None);bute_peau(B,[-17,-14,-12,-7,-2.4,2.4,6,9,11.6,13.9,15.7,17],[.1,1.,2.6,4.6,9.],sg,0.,False,(-2.4,2.4) if sg>0 else None)
    F=panneau_b((22,18) if P_ else (10,8) if M_ else (6,5))
    peau(B,[-2.4,2.4],[.1,.5],1,0.,mt);peau(B,[-2.4,2.4],[4.4,9.],1,0.,mt);bute_peau(B,[-2.4,2.4],[4.4,9.],1)
    for q in F:
        zm=sum(p[1] for p in q)/4;cell(B,[PC(x,z,1) for x,z in q],mt(zm),False,1)
        if not B.loin: cell(B,[PC(x,z,1,.13) for x,z in q],RUI,True,1)
        if P_: p=[PC(x,z,1)[0] for x,z in q];i=[PC(x,z,1,.13)[0] for x,z in q];B.bute(p);B.bute(p[::-1]);B.bute(i);B.bute(i[::-1])
    # bord dechire de la breche
    if not B.loin:
        q_=random.Random(3);po=sh_.LinearRing(BRE);n=20 if P_ else 10
        for a,b_ in zip(BRE,BRE[1:]+BRE[:1]): quad(B,[PC(*a,1)[0],PC(*b_,1)[0],PC(*b_,1,.13)[0],PC(*a,1,.13)[0]],(0,.01,0) if 0 else tuple(N3(u3((0-(a[0]+b_[0])/2,0,2.3-(a[1]+b_[1])/2)))),RUI)
    # poupe, pavois interieur, liston
    for z0,z1 in zip(NIV,NIV[1:]): z1=min(z1,HT(-17));quad(B,[(XX(-17,z0),-YY(-17,z0),z0),(XX(-17,z0),YY(-17,z0),z0),(XX(-17,z1),YY(-17,z1),z1),(XX(-17,z1),-YY(-17,z1),z1)],(-1,0,0),mt(z0),0,None,True)
    C1=[c for c in COL if c<=10.3]+[10.5];C2=[10.5]+[c for c in COL if c>10.6 and c<16.9]
    for sg in(1,-1):
        for cols,zb in((C1,ZD),(C2,ZG)):
            for a,b_ in zip(cols,cols[1:]):
                p=[u3((XX(a,zb),sg*(YY(a,zb)-.1),zb)),u3((XX(b_,zb),sg*(YY(b_,zb)-.1),zb)),u3((XX(b_,HT(b_)),sg*(max(YY(b_,HT(b_))-.1,.02)),HT(b_))),u3((XX(a,HT(a)),sg*(YY(a,HT(a))-.1),HT(a)))]
                if B.loin and zb==ZG: continue
                quad(B,p,(0,-sg,0),BLN);P_ and quad(B,p,(0,-sg,0),BLN,0,None,True) if 0 else B.bute(p if np.cross(p[1]-p[0],p[2]-p[0])[1]*-sg>0 else p[::-1])
                B.loin or B.barre(p[3]+(0,sg*.05,.02),p[2]+(0,sg*.05,.02),Z3,.2,.07,PE,ROU,True)
            if not B.loin and cols is C1:
                for a,b_ in zip(cols,cols[1:]): B.barre(PC(a,ZD-.05,sg)[0],PC(b_,ZD-.05,sg)[0],Z3,.12,.16,PE,ROU,False)
    B.loin or [B.barre((XX(17,a),0,a),(XX(17,b_),0,b_),X3,.14,.16,ROG if b_<2.7 else BLN,0,True) for a,b_ in((.2,2.6),(2.6,6.9))]
    B.loin or quad(B,[(XX(-17,HT(-17)),y,z) for y,z in((-3.1,ZD),(3.1,ZD),(3.1,HT(-17)),(-3.1,HT(-17)))] and [(-16.95,-3.05,ZD),(-16.95,3.05,ZD),(-17.1,3.05,HT(-17)),(-17.1,-3.05,HT(-17))],(1,0,0),BLN,0,None,True)
    # ponts : bois du pont, cale, gaillard
    HA_=(1.5,6.6,-1.5,1.5);HE=(-4.2,-.85,-3.25,-1.8);xs=[c for c in COL if c<=10.3]+[10.5];pont(B,xs,ZD,[HA_,HE],PLA,RUI);pont(B,[c for c in[10.5,*COL] if c>=10.5 and c<16.9],ZG,[],PLA,None,.12,.08)
    quad(B,[(10.5,-YY(10.5,ZD)+.05,ZD),(10.5,YY(10.5,ZD)-.05,ZD),(10.5,YY(10.5,ZG)-.05,ZG),(10.5,-YY(10.5,ZG)+.05,ZG)],(-1,0,0),BLN,0,None,True)
    if not B.loin:
        pont(B,[-6,-2.4,2.4,6,10],ZF,[],PLA,None,.1,.12);cloison_(B,-6,ZF-.2,ZD-.1,RUI,1);cloison_(B,10,ZF-.2,ZD-.1,RUI,-1)
        for sg in(1,-1):
            sa=(-2.4,2.4) if sg>0 else None;peau(B,[-6,-4.5,-2.4,2.4,4.5,6,8,10],[1.,1.6,2.2,3.3,4.5],sg,.13,None,True,sa);bute_peau(B,[-6,-2.4,2.4,6,10],[1.,1.6,2.6,4.5],sg,.13,True,sa)
            for x in np.arange(-5.4,10,1.55):
                if sg>0 and abs(x)<1.9: continue
                L_=[PC(x,z,sg,.2)[0] for z in((1.1,1.6,2.3,4.5) if P_ else (1.1,2.,4.5))];[B.barre(a,b_,X3,.16,.08,RUI,0,False) for a,b_ in zip(L_,L_[1:])]
        for x in np.arange(-5.4,10,1.55):
            y=YY(x,4.4)-.15;S_=[(-y,y)]
            for q in(HA_,HE): S_=[w for a,b_ in S_ for w in(((a,q[2]),(q[3],b_)) if q[0]-.1<x<q[1]+.1 and a<q[2] and b_>q[3] else ((a,b_),))]
            [B.barre((x,a,ZD-.22),(x,b_,ZD-.22),Z3,.09,.2,RUI,0,False) for a,b_ in S_]
        # panneau de cale et trou d escalier : hiloires
        for q,h in((HA_,.5),(HE,.0)):
            a,b_,c,d=q
            for k in((a-.1,a,c-.1,d+.1),(b_,b_+.1,c-.1,d+.1),(a,b_,c-.1,c),(a,b_,d,d+.1)): bx(B,SOL,*k,ZD-.24,ZD+h+.005,RUI if h==0 else BLN,'xXyYzZ',0,h>0)
        [bx(B,SOL,6.7+.06*k,8.0+.06*k,-1.4+.1*k,1.4+.1*k,ZD+.0+.09*k,ZD+.08+.09*k,PLA,'xXyYZ',0,k==2) for k in range(3)]       # panneaux de cale empiles
        escal_f(B,(.4,-2.52,ZF),(-1,0),4.6,ZD-ZF,1.3,(0,0));garde_f(B,[(.35,-1.86,ZF),(-3.2,-1.86,ZF+2.66)],.95,GRF);garde_f(B,[(-4.2,-1.74,ZD),(-.75,-1.74,ZD),(-.75,-3.35,ZD)],1.,CREM)
        # cale : caisses, tonneaux, filets, planches tombees
        lod(B,'port/pret/pr_kit','pr_caisses2',6.6,2.6,ZF,4,1.,True);lod(B,'campagne/pret/ca_kit','ca_tonneau',8.9,-1.2,ZF,0,1.,True);lod(B,'campagne/pret/ca_kit','ca_tonneau',8.9,-2.1,ZF,70,1.,True);lod(B,'guerre/pret/gu_kit','gu_caisses',4.6,-2.6,ZF,90,1.,True)
        [B.barre(a,b_,Z3,.22,.04,PLA,0,True) for a,b_ in(((2.2,1.4,ZF+.03),(4.6,.6,ZF+.03)),((2.6,.3,ZF+.03),(3.9,1.6,ZF+.09)))] if P_ else 0
    # le chateau : poste d equipage, passerelle, timonerie
    X0,X1,Y1=-13.6,-6.6,2.65;Z1=ZP-.12
    TT=dict(W=[],S=[],N=[],E=[(2.9,4.1,0+ZD,ZD+2.15)]);K_=dict(S=((X0,-Y1),(X1,-Y1)),E=((X1,-Y1),(X1,Y1)),N=((X1,Y1),(X0,Y1)),W=((X0,Y1),(X0,-Y1)))
    for k,(p,q) in K_.items():
        r,L=mur_p(B,p,q,ZD,Z1,BLN,TT[k],.1,BLN);[cadre(B,r,t) for t in TT[k]];[hublot(B,r,x,ZD+1.55) for x in({'S':(1.2,2.9,4.6,6.1),'N':(1.2,5.6),'E':(1.1,),'W':(1.3,4.)}[k])]
    dk=(X0-.25,X1+.3,-Y1-.25,Y1+.25);bx(B,SOL,*dk,Z1,ZP,PLA,'Z',0,False);bx(B,SOL,*dk,Z1,ZP,PE,'xXyY',ROU);bx(B,SOL,*dk,Z1-.001,ZP,BLN,'z');B.bloc(SOL,*dk,Z1,ZP);pl=(-11.3,-9.75,Y1+.25,4.12);bx(B,SOL,*pl,Z1,ZP,PLA,'xXyYzZ',0,True)
    escal_f(B,(-6.15,3.47,ZD),(-1,0),3.6,ZP-ZD,1.24,(1,0),CREM);B.loin or [pot(B,x,4.0,ZD,Z1,.09,RUI) for x in(-11.2,-9.85)]
    ga=[(-9.75,4.08),(-9.75,4.08)];garde_f(B,[(-11.3,Y1+.2,ZP),(-11.3,4.08,ZP),(-9.8,4.08,ZP)],1.);garde_f(B,[(-9.7,Y1+.2,ZP),(X1+.25,Y1+.2,ZP),(X1+.25,-Y1-.2,ZP),(X0-.2,-Y1-.2,ZP),(X0-.2,Y1+.2,ZP),(-11.3,Y1+.2,ZP)],1.)
    if not B.loin: lod(B,'manoir/pret/ml_kit_meubles','ml_mb_lit_fer',-12.6,-1.5,ZD,0,1.,True);lod(B,'guerre/pret/gu_kit','gu_caisse_m',-10.6,-2.2,ZD,0,1.,True);bx(B,SOL,-9.6,-8.1,-2.5,-1.8,ZD+.72,ZD+.78,PLA,'xXyYzZ',0,True);[pot(B,x,y,ZD,ZD+.72,.07) for x in(-9.5,-8.2) for y in(-2.42,-1.88)];lod(B,'manoir/pret/ml_kit_meubles','ml_mb_chaise',-8.9,-1.35,ZD,170);[bx(B,SOL,-13.45,-13.1,.4,2.4,ZD+z,ZD+z+.04,PLA,'xXyYzZ',0,True) for z in(.4,1.,1.6)]
    A0,A3,A2=-12.3,-7.7,2.05;Z2=ZP+2.4;T2=dict(E=[(.25+.93*i,1.05+.93*i,ZP+1.02,ZP+2.0) for i in range(4)],N=[(2.35,3.6,ZP,ZP+2.15),(.45,1.75,ZP+1.02,ZP+2.0)],S=[(.6,1.9,ZP+1.02,ZP+2.0),(2.7,4.0,ZP+1.02,ZP+2.0)],W=[(1.4,2.7,ZP+1.1,ZP+1.9)]);K2=dict(S=((A0,-A2),(A3,-A2)),E=((A3,-A2),(A3,A2)),N=((A3,A2),(A0,A2)),W=((A0,A2),(A0,-A2)))
    for k,(p,q) in K2.items(): r,L=mur_p(B,p,q,ZP,Z2,BLN,T2[k],.1,BLN);[cadre(B,r,t) for t in T2[k]]
    to=(A0-.35,A3+.55,-A2-.35,A2+.35);bx(B,SOL,*to,Z2,Z2+.12,BLN,'zZ',0);bx(B,SOL,*to,Z2-.02,Z2+.14,PE,'xXyY',ROU);B.bloc(SOL,*to,Z2,Z2+.12)
    if not B.loin:
        bx(B,SOL,A3-.75,A3-.12,-1.7,1.7,ZP,ZP+.95,BH,'xXyYZ',0,True);bx(B,SOL,A3-.8,A3-.1,-1.75,1.75,ZP+.95,ZP+1.0,PE,'xXyYZ',ROU);bx(B,SOL,A3-.6,A3-.25,-1.3,-.7,ZP+1.,ZP+1.4,PE,'xXyYZ',GRF);bx(B,SOL,A3-.62,A3-.6,-1.24,-.76,ZP+1.06,ZP+1.34,PE,'x',NOIR)
        c=(A3-1.0,.25,ZP+1.02);tore(B,c,(1,0,.25),.4,.028,PE,TAN);[B.tube([u3(c)-u3((0,math.cos(k),math.sin(k)))*.52,u3(c)+u3((0,math.cos(k),math.sin(k)))*.52],.018,PE,5,TAN) for k in(0,1.05,2.09)] if P_ else 0;B.tube([c,(A3-.7,.25,ZP+.94)],.04,PE,6,OR);bx(B,SOL,-12.15,-11.75,.2,1.6,ZP,ZP+.45,BH,'xXyYZ',0,True)
    # cheminee, mats, bome, portique de poupe
    n=16 if P_ else 9;c=lambda z0,z1,r0,t:B.tour((-12.95,0,z0),[(r0,0),(r0,z1-z0)],ROG if t==0 else PE,n,t);cy=(-13.05,0)
    [B.tour((*cy,z0),[(ra,0),(ra,z1-z0)],m,n,t) for z0,z1,ra,m,t in((ZP,ZP+2.2,.5,ROG,0),(ZP+2.2,ZP+2.75,.505,BLN,0),(ZP+2.75,ZP+3.2,.5,PE,NOIR))];B.tour((*cy,ZP+3.2),[(.5,0),(.56,.05),(.5,.12),(.36,.12),(.36,0),(0,-.1)],PE,n,NOIR);B.bloc(SOL,cy[0]-.42,cy[0]+.42,-.42,.42,ZP,ZP+3.2,'xXyYZ')
    mz=Z2+.12;B.tube([(-9.6,0,mz),(-9.6,0,mz+4.2)],[.09,.05],PE,8,CREM);B.loin or [B.tube([(-9.6,-1.1,mz+2.9),(-9.6,1.1,mz+2.9)],.035,PE,5,CREM),bx(B,SOL,-9.75,-9.2,-.75,.75,mz+1.5,mz+1.66,PE,'xXyYzZ',CREM),B.tube([(-9.6,0,mz+1.45),(-9.4,0,mz+1.5)],.05,PE,5,GRF),corde(B,(-9.6,0,mz+4.1),(7.9,0,13.4),.012,.5,NOIR),corde(B,(-9.6,1.,mz+2.9),(-13.6,2.6,ZP+1),.01,0,NOIR),corde(B,(-9.6,-1.,mz+2.9),(-13.6,-2.6,ZP+1),.01,0,NOIR)]
    B.tube([(8.6,0,ZD),(8.6,0,14.)],[.2,.11],BLN,12,0);B.bloc(SOL,8.42,8.78,-.18,.18,ZD,12.);B.tour((8.6,0,ZD),[(.42,0),(.42,.25),(.2,.4)],PE,12,ROU);bo=((8.35,0,ZD+1.1),(1.2,1.1,11.6));B.tube(bo,[.13,.08],PE,8,ROU)
    if not B.loin:
        corde(B,(8.6,0,13.8),bo[1],.018,0,NOIR);corde(B,bo[1],(1.35,1.1,6.4),.018,0,NOIR);bx(B,SOL,1.25,1.45,1.02,1.18,6.1,6.45,PE,'xXyYzZ',JAU);tore(B,(1.35,1.1,5.95),(0,1,0),.12,.03,PE,NOIR,10,5);[corde(B,(8.6,0,13.6),(x,y,HT(x)),.014,0,NOIR) for x,y in((5.2,4.1),(5.2,-4.1),(15.2,0))];B.tube([(8.6,-1.3,11.4),(8.6,1.3,11.4)],.05,PE,6,CREM)
    for y in(-2.3,2.3): B.tube([(-15.6,y,ZD),(-16.1,y*.9,ZD+3.6)],.1,RUI,8,0);B.bute_barre((-15.6,y,ZD),(-16.1,y*.9,ZD+3.6),.09)
    B.tube([(-16.1,-2.4,ZD+3.6),(-16.1,2.4,ZD+3.6)],.12,RUI,8,0)
    if not B.loin:
        [tore(B,(-16.15,y,ZD+3.25),(1,0,0),.17,.045,PE,NOIR,10,5) for y in(-1.5,1.5)]
        # treuils, bittes, manches a air
        for x,y,z in((12.4,0,ZG),(-14.9,0,ZD)): bx(B,SOL,x-.45,x+.45,-1.0,1.0,z,z+.14,PE,'xXyYZ',GRF,True);[bx(B,SOL,x-.35,x+.35,s*.85-.07,s*.85+.07,z+.14,z+.95,PE,'xXyYZ',ROU) for s in(-1,1)];B.tube([(x,-.82,z+.6),(x,.82,z+.6)],.2,RUI,12,0);[B.tube([(x,s*.55-.05,z+.6),(x,s*.55+.05,z+.6)],.36,RUI,14,0,True) for s in(-1,1)];B.bloc(SOL,x-.4,x+.4,-.9,.9,z,z+.95)
        for x,y,z in((14.2,-.7,ZG),(14.2,.7,ZG),(-16.2,2.2,ZD),(-16.2,-2.2,ZD),(4.4,3.5,ZD),(4.4,-3.5,ZD)): B.tour((x,y,z),[(.13,0),(.13,.42),(.19,.44),(.19,.52),(0,.54)],PE,10,NOIR);B.bloc(SOL,x-.12,x+.12,y-.12,y+.12,z,z+.5)
        for x,y in((-5.6,-3.4),(9.6,2.6)): B.tube([(x,y,ZD),(x,y,ZD+1.),(x+.05,y,ZD+1.25),(x+.3,y,ZD+1.4)],[.16,.16,.2,.32],PE,10,CREM);B.bloc(SOL,x-.15,x+.15,y-.15,y+.15,ZD,ZD+1.3)
        escal_f(B,(8.75,2.0 if 0 else -2.0,ZD),(1,0),1.75,ZG-ZD,1.25,(1,1),CREM);garde_f(B,[(10.55,-1.3,ZG),(10.55,3.5,ZG)],1.);garde_f(B,[(10.55,-3.6,ZG),(10.55,-2.7,ZG)],1.)
        lod(B,'port/pret/pr_kit','pr_casiers',-1.4,3.25,ZD,0,.8,True);tore(B,(-6.52,-1.9,ZD+1.45),(1,0,0),.3,.07,PE,ROU,16,8)
        # nom, des deux cotes de la proue et a la poupe
        for sg in(1,-1):
            k=6 if P_ else 3;x0,x1,z0,z1=10.7,14.7,4.75,5.75;G=[]
            for i in range(k+1): a=x0+(x1-x0)*i/k;G.append([PC(a,z,sg,-.02) for z in(z0,z1)])
            for i in range(k): u0,u1=(i/k,(i+1)/k) if sg<0 else (1-i/k,1-(i+1)/k);p=np.array([G[i][0][0],G[i+1][0][0],G[i+1][1][0],G[i][1][0]]);u=np.array([(u0,1),(u1,1),(u1,0),(u0,0)],float);o=[0,1,2,3] if np.cross(p[1]-p[0],p[2]-p[0])@G[i][0][1]>0 else [3,2,1,0];B.tri(NOM_,p[o],G[i][0][1],u[o],0)
        p=np.array([(XX(-17,z)-.03,y,z) for y,z in((1.9,4.5),(-1.9,4.5),(-1.9,5.45),(1.9,5.45))]);B.tri(NOM_,p,(-1,0,0),np.array([(0,1),(1,1),(1,0),(0,0)],float),0)
    tourne(B,EV.ROT,EV.DEC)
    # chaine d ancre : dans le repere du sol
    if not B.loin:
        a=u3(EV.nav(XX(15.2,4.4),YY(15.2,4.4)+.05,4.4));tore(B,a,(0,1,0),.2,.06,PE,NOIR,12,6);b_=u3((19.65,5.2,.12));L_=[];n=26
        for i in range(n+1): s=i/n;p=a+(b_-a)*s;p[2]=a[2]+(b_[2]-a[2])*(1-(1-min(s/.62,1))**1.6);L_.append(p)
        if P_:
            for i,(p,q) in enumerate(zip(L_,L_[1:])): d=N3(q-p);e=N3(np.cross(d,Z3));f=np.cross(d,e);w=(e if i%2 else f);l=np.linalg.norm(q-p)*.68;c=(p+q)/2;B.tube([c+d*l*math.cos(k)+w*.085*math.sin(k) for k in np.linspace(0,2*math.pi,7)],.032,RUI,4,0)
        else: B.tube(L_[::3],.06,RUI,4,0)
# ------------------------------------------------------------------ 2. la cabane dans les arbres (suite de fab_ev.py)
def feuillage(B,L,cx=0,cy=0,cz=0):
    for i,(x,y,z,s) in enumerate(L):
        if B.loin and i%2: continue
        if cx>5 and z<14.6 and math.hypot(x-18.6,y+4.4)<4.4: continue      # rien ne pend sur le depart de la tyrolienne
        d=u3((x-cx,y-cy,(z-cz)*.9+.15));h=np.linalg.norm(d[:2])+1e-6;th=min(1.35,math.atan2(h,max(d[2],.02)));ax=np.array([-d[1]/h,d[0]/h,0]);k_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);inc=np.eye(3)+math.sin(th)*k_+(1-math.cos(th))*k_@k_;o=inc@np.array([0,0,-s*.5])
        lod(B,'campagne/pret/ca_kit','ca_buisson_'+'abcb'[i%4],x+o[0],y+o[1],z+o[2],i*77%360,s*(1.25 if B.loin else 1.),False,inc)
def tronc(B,x,y,H,r,br,g=0):
    q=random.Random(int(x*7)+5);n=14 if B.pres else 9;P=[(x,y,-1.2),(x,y,0.),(x+.03,y,.5),(x+.05,y-.03,2.5),(x+.02,y+.04,5.),(x-.05,y+.02,8.),(x+.05,y,H)];B.tube(P,[r*1.9,r*1.55,r*1.12,r,r*.93,r*.72,r*.4],ECO,n);[B.bloc(SOL,x-r*.72,x+r*.72,y-r*.72,y+r*.72,0,H-1.,'xXyYZ')]
    if not B.loin: [B.tube([(x+math.cos(k)*r*.8,y+math.sin(k)*r*.8,.55),(x+math.cos(k)*r*1.9,y+math.sin(k)*r*1.9,.12),(x+math.cos(k)*r*3.,y+math.sin(k)*r*3.,-.2)],[r*.5,r*.34,r*.14],ECO,6) for k in np.arange(0,6.2,1.25)+g]
    for a,z0,l,z1 in br: c,s=math.cos(rad(a)),math.sin(rad(a));B.tube([(x,y,z0),(x+c*l*.5,y+s*l*.5,z0+(z1-z0)*.42),(x+c*l,y+s*l,z1)],[r*.42,r*.3,r*.13],ECO,7)
def cabane(B):
    HA,HB_=EV.HA,EV.HB_;P_=B.pres;(x2,y2)=EV.A2
    tronc(B,0,0,13.2,.62,[(20,8.6,3.4,11.),(140,8.2,3.6,10.7),(255,8.9,3.2,11.2),(80,10.,2.4,12.6),(310,10.2,2.4,12.7)]);tronc(B,x2,y2,14.6,.52,[(35,11.6,3.2,13.4),(150,11.4,3.6,13.2),(270,11.8,3.3,13.6),(215,13,2.2,15.)],.6)
    def couronne(cx,cy,z,R0,g,n):
        q=random.Random(g);L=[]
        for ring,(ra,dz,k,s) in enumerate(((R0,.2,n+1,3.1),(R0*.72,1.9,n-1,3.2),(R0*.32,3.1,4,3.2),(R0*.6,-.2,5,2.6))): L+=[(cx+ra*q.uniform(.86,1.12)*math.cos(2*math.pi*(i+ring*.5)/k+g),cy+ra*q.uniform(.86,1.12)*math.sin(2*math.pi*(i+ring*.5)/k+g),z+dz+q.uniform(-.35,.45),s*q.uniform(.88,1.15)) for i in range(k)]
        feuillage(B,L,cx,cy,z-.4)
    couronne(0,0,11.2,4.3,3,8);couronne(x2,y2,13.6,4.1,8,8)
    # escalier tournant, 28 marches de 18 cm
    G0=-180-22*28+720;G1=G0+22*28;colimacon(B,(0,0),.60,1.98,[(G0,0.),(G1,HA),(G1+44,HA)],PLA,POU,(0,.3),[(G0+20,G1-26)],.18)
    if not B.loin: [B.barre((.5*math.cos(rad(g)),.5*math.sin(rad(g)),z-.45),(1.85*math.cos(rad(g)),1.85*math.sin(rad(g)),z-.12),Z3,.09,.12,POU,0,False) for g,z in[(G0+22*k,HA*k/28) for k in range(3,29,3)]]
    c_=EV.PA;fo=lambda g:c_/max(abs(math.cos(rad(g))),abs(math.sin(rad(g))));anneau(B,2.02,fo,HA,.12,PLA,POU,(0,0),24,7.5)
    ro=[(2.02*math.cos(rad(g)),2.02*math.sin(rad(g)),HA) for g in np.linspace(G1+46,G1+360-24,14 if P_ else 8)];garde_c(B,ro)
    gA=[(c_,-.75,HA),(c_,-c_,HA),(-c_,-c_,HA),(-c_,c_,HA),(c_,c_,HA),(c_,.75,HA)];garde_c(B,gA)
    # charpente : poutres sous la plateforme, jambes de force depuis le tronc, 4 poteaux
    if not B.loin:
        for s in(-1,1):
            for q in(2.15,3.75): ba(B,(-c_,s*q,HA-.24),(c_,s*q,HA-.24),.16,.24);ba(B,(s*q,-c_,HA-.42),(s*q,c_,HA-.42),.14,.2) if P_ or q>3 else 0
        [ba(B,(math.cos(rad(g))*.5,math.sin(rad(g))*.5,HA-2.3),(math.cos(rad(g))*3.6,math.sin(rad(g))*3.6,HA-.4),.16,.18,None,0,X3) for g in(45,135,225,315)]
    X0,X1=EV.PBX;Y0,Y1=EV.PBY;bx(B,SOL,X0,X1,Y0,Y1,HB_-.1,HB_,PLA,'xXyYZ',0,True,'u');bx(B,SOL,X0,X1,Y0,Y1,HB_-.101,HB_,BH,'z')
    if not B.loin:
        [ba(B,(x,Y0,HB_-.24),(x,Y1,HB_-.24),.16,.26) for x in np.arange(X0+.2,X1,1.6 if P_ else 3.2)];[ba(B,(X0,y,HB_-.5),(X1,y,HB_-.5),.18,.26) for y in(Y0+.5,Y1-.5)]
    for x,y in((X0+.5,Y0+.5),(X0+.5,Y1-.5),(X1-.5,Y0+.5),(X1-.5,Y1-.5)):
        B.tube([(x,y,-1.5),(x,y,HB_-.6)],.17,ECO,9);B.bloc(SOL,x-.14,x+.14,y-.14,y+.14,-1,HB_-.6,'xXyY');B.loin or [ba(B,(x,y,HB_-2.),(x+dx,y+dy,HB_-.55),.12,.14,None,0,X3) for dx,dy in((1.3 if x<12 else -1.3,0),(0,1.3 if y<0 else -1.3))]
    B.loin or [ba(B,(X0+.5,s*(Y1-.5),1.2),(X1-.5,s*(Y1-.5),5.4),.1,.12) for s in(-1,1)]
    garde_c(B,[(X0,.75,HB_),(X0,Y1,HB_),(X1,Y1,HB_),(X1,-2.5,HB_)]);garde_c(B,[(X1-1.5,Y0,HB_),(X0,Y0,HB_),(X0,-.75,HB_)])
    B.loin or [pot(B,x,y,HB_,HB_+2.3,.14,None,0,True) for x,y in((X1,-2.5),(X1-1.5,Y0))]
    # pont de cordes
    a,b_=u3((c_,0,HA)),u3((X0,0,HB_));n=19 if P_ else 9;f=lambda s:a+(b_-a)*s-u3((0,0,.42*4*s*(1-s)));w=.66
    for i in range(n):
        if B.loin: break
        p,q=f((i+.12)/n),f((i+.86)/n);B.barre(p-(0,0,.03),q-(0,0,.03),Z3,2*w+(.1 if i%3 else .0),.05,PLA,0,True)
    S_=[f(i/8) for i in range(9)]
    for p,q in zip(S_,S_[1:]):
        k=[p-(0,w,0),q-(0,w,0),q+(0,w,0),p+(0,w,0)];B.bute(k);B.bute([v-(0,0,.12) for v in k[::-1]])
        if B.loin: quad(B,k,Z3,PLA)
        for s in(-1,1): g=[p+(0,s*w,0),q+(0,s*w,0),q+(0,s*w,1.05),p+(0,s*w,1.05)];B.bute(g);B.bute(g[::-1])
    if not B.loin:
        for s in(-1,1): [B.tube([p+(0,s*w,h) for p in(S_ if P_ else S_[::2])],r,PE,6,TAN) for h,r in((-.02,.035),(.55,.018),(1.05,.032))];[B.tube([f(i/n)+(0,s*w,0),f(i/n)+(0,s*(w+.02),1.05)],.013,PE,4,TAN) for i in range(0,n+1,2 if P_ else 4)]
        for x,z in((c_,HA),(X0,HB_)): [pot(B,x,s*.72,z,z+1.35,.15,None,0,True) for s in(-1,1)]
    # la cabane : planches, 4 ouvertures sans verre, toit moussu, le tronc passe dedans
    x0,x1,y0,y1=EV.CAB;zs,ze,zf=HB_,HB_+2.45,HB_+4.15;K=dict(W=((x0,y1),(x0,y0)),S=((x0,y0),(x1,y0)),E=((x1,y0),(x1,y1)),N=((x1,y1),(x0,y1)));T=dict(W=[(2.55,3.8,zs,zs+2.2),(.55,1.65,zs+.95,zs+1.95)],S=[(.8,1.9,zs+.95,zs+1.95),(3.4,4.5,zs+.95,zs+1.95)],E=[(1.6,2.6,zs+.95,zs+1.95)],N=[(1.2,2.3,zs+.95,zs+1.95)])
    for k,(p,q) in K.items():
        r,L=mur_p(B,p,q,zs,ze,BV,T[k],.1,BH)
        for i,t in enumerate(T[k]):
            cadre(B,r,t,.1,VE_,-.12,.05)
            if t[2]>zs+.2 and not B.loin:
                a_,b2,c,d=t;ww=(b2-a_)/2
                for x in(a_-.14-ww,b2+.14): FA._bo(B,r,x,x+ww,c-.03,d+.03,.02,.06,PE,'xXyYZ',VE_);P_ and [FA._bo(B,r,x+.03,x+ww-.03,yy,yy+.07,.06,.085,PE,'xXyYZ',CREM) for yy in(c+.12,d-.2)]
                FA._bo(B,r,a_-.12,b2+.12,c-.17,c-.1,.0,.2,PLA,'xXyYzZ');P_ and [B.tour(tuple(r.p(a_+.2+.33*j,c-.1,.1)),[(.06,0),(.09,.14),(0,.13)],PE,7,ROU) for j in range(3)]
        if k in 'EW': G_=[(0,ze,0),(L,ze,0),(L/2,zf,0)];B.face(r,G_,BV);B.bute([r.p(*g) for g in G_]);B.loin or (B.face(r,[(a_,b2,-.1) for a_,b2,_ in G_[::-1]],BH),cadre(B,r,(L/2-.28,L/2+.28,ze+.35,ze+.8),.07,VE_,.0,.05),B.face(r,[(L/2-.28,ze+.35,.02),(L/2+.28,ze+.35,.02),(L/2+.28,ze+.8,.02),(L/2-.28,ze+.8,.02)],PE,NOIR))
    d=.55;ym=(y0+y1)/2;h=zf-ze;zb=ze-h/(ym-y0)*d;A_,E_=x0-1.0,x1+.45
    for s,ye in((-1,y0-d),(1,y1+d)): nap(B,[(A_,ye,zb),(E_,ye,zb),(E_,ym,zf),(A_,ym,zf)],BH,.12,BAR);B.loin or [B.barre((x,ye,zb-.05),(x,ym,zf-.05),X3,.06,.2,PE,VE_,True) for x in(A_,E_)]
    B.loin or (B.barre((A_,ym,zf+.03),(E_,ym,zf+.03),Z3,.26,.09,POU,0,True),[ba(B,(x0-.75,y,zs),(x0-.75,y,ze+.05 if y!=ym else zf-.1),.12,.12,None,0,X3) for y in(y0+.05,y1-.05)],ba(B,(x0-.75,y0-.2,ze),(x0-.75,y1+.2,ze),.13,.16))
    if not B.loin:
        r,L=FA.repere(*K['W']);FA.lanterne_mur(B,r,2.2,zs+1.75,.9,5.)
        # dedans : tablette sous la fenetre, etageres, tapis, hamac sur la plateforme basse
        bx(B,SOL,13.,14.6,y1-.75,y1-.14,zs+.72,zs+.78,PLA,'xXyYzZ',0,True);[pot(B,x,y1-.68,zs,zs+.72,.07,None,0,False) for x in(13.1,14.5)];[bx(B,SOL,x1-.36,x1-.12,y0+.2,y0+1.5,zs+z-.03,zs+z+.04,PE,'xXyYzZ',VE_,True) for z in(.5,1.05)];P_ and [B.tour((x1-.25,y0+.4+.28*i,zs+1.09),[(.07,0),(.07,.16+.05*(i%2)),(.04,.2+.05*(i%2)),(0,.21)],PE,8,(ROU,OLI,CREM,TAN)[i]) for i in range(4)]
        bx(B,SOL,12.7,14.9,-1.2,.6,zs+.005,zs+.02,PE,'Z',ROU);bx(B,SOL,12.85,14.75,-1.05,.45,zs+.005,zs+.024,PE,'Z',CREM);bx(B,SOL,13.,14.6,-.9,.3,zs+.005,zs+.028,PE,'Z',ROU)
        h_=[[(-3.6+.62*math.cos(k)*0+ (j-1)*.42*math.sin(math.pi*min(max(i/8,.0),1)) ,-2.6+5.2*i/8,HA+1.25-.72*math.sin(math.pi*i/8)+abs(j-1)*.16) for i in range(9)] for k in(0,) for j in(0,1,2)];drap(B,h_,c=2);[corde(B,(-3.6,s*2.6,HA+1.25),(-3.75,s*3.75,HA+1.6),.02) for s in(-1,1)];[pot(B,-3.8,s*3.8,HA,HA+1.8,.14) for s in(-1,1)]
        # guirlande de fanions entre les deux arbres
        a_,b2=u3((3.9,-.72,HA+1.35)),u3((9.6,-.72,HB_+1.35))
        # balancoire de pneu
        ba(B,(-2.15,-2.6,HA-.24),(-6.2,-2.6,HA-.05),.18,.2);pp=(-5.8,-2.6,.95);corde(B,(-5.8,-2.6,HA-.1),(-5.8,-2.6,1.3),.028);B.tube([(-5.8,-2.6,HA-.22),(-5.8,-2.6,HA+.1)],.1,PE,6,TAN);tore(B,pp,(0,1,.0),.33,.13,PE,NOIR,18,9);P_ and [tore(B,(pp[0],pp[1]+s*.075,pp[2]),(0,1,0),.36,.085,PE,GRF,18,6) for s in(-1,1)]
def garde_c(B,P,h=1.0):
    """rail of round branches"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for i,(a,b_) in enumerate(zip(P,P[1:])):
        B.bute([a,b_,b_+up,a+up]);B.bute([a+up,b_+up,b_,a]);L=np.linalg.norm(b_-a)
        if B.loin: B.barre(a+up,b_+up,Z3,.09,.09,POU);continue
        k=max(1,round(L/1.5));[B.tube([a+(b_-a)*j/k,a+(b_-a)*j/k+up*1.04],.055,ECO,6) for j in range(k+(i==len(P)-2))];[B.tube([a+up*q,b_+up*q],.048 if q==1 else .032,ECO,6) for q in((1,.62,.3) if B.pres else (1,.5))]
# ------------------------------------------------------------------ 3. le campement
def ficelles(B,L):
    for a,b_ in L: corde(B,a,b_,.012,0,CREM);B.pres and B.tube([u3(b_)+(0,0,.12),u3(b_)-(0,0,.15)],.022,PE,5,TAN)
def tente_a(B):
    """prospector's tent: cream canvas, walls 1.5 m, ridge 2.75 m, open front (x -) ; 4.4 x 3.4 m"""
    X,Y,zm,zr=2.2,1.7,1.5,2.8;n=6 if B.pres else 3;t=np.linspace(-X,X,n+1);mou=lambda x,k:-k*(1-(x/X)**2)
    for s in(-1,1):
        L=[[(x,s*(Y+.32),zm-.2+mou(x,.03)),(x,s*Y,zm+mou(x,.05)),(x,s*Y*.5,(zm+zr)/2+mou(x,.09)-.06),(x,0,zr+mou(x,.05))] for x in t];drap(B,L if s>0 else L[::-1],c=0,bute=True) if 0 else drap(B,L[::-1] if s>0 else L,c=0,bute=B.pres)
        W=[[(x,s*(Y+.05),.0),(x,s*(Y-.02),zm*.5),(x,s*Y,zm-.02)] for x in t];drap(B,W[::-1] if s>0 else W,c=0,bute=B.pres)
    fo=lambda x,y0,y1,k=4:[[(x,y,0.),(x,y,zm+(zr-zm)*(1-abs(y)/Y)*.5),(x,y,zm+(zr-zm)*(1-abs(y)/Y)-.03)] for y in np.linspace(y0,y1,k+1)];drap(B,fo(X,Y,-Y,6),c=0,bute=B.pres)
    for s in(-1,1):       # front flaps, tied back
        drap(B,(fo(-X,s*Y,s*.95,2))[::s],c=0,bute=B.pres)
        if not B.loin: drap(B,[[(-X-.03,s*.95,.05),(-X-.05,s*.95,1.2),(-X,s*.95,2.05)],[(-X-.22,s*1.05,.05),(-X-.1,s*.98,1.2),(-X-.12,s*.9,2.08)],[(-X-.12,s*1.28,.05),(-X-.06,s*1.04,1.2),(-X-.02,s*.8,2.12)]][::-s],c=0)
    if B.loin: return
    [B.tube([(x,0,-.1),(x,0,zr+.12)],.035,ECO,6) for x in(-X-.03,X-.05)];B.tube([(-X-.4,0,zr+.02),(X+.3,0,zr+.02)],.035,ECO,6);ficelles(B,[((x,s*(Y+.32),zm-.2),(x*1.04,s*(Y+1.35),0)) for s in(-1,1) for x in(-X,0,X)])
    bx(B,SOL,-1.9,2.05,-1.5,1.5,-.05,.05,PE,'xXyYZ',TAN)
    for s in(-1,1): lit_camp(B,.75,s*1.12,(OLI,ROU)[s>0])
    lanterne(B,1.75,0,.0);bx(B,SOL,1.45,1.95,-.3,.3,0,.42,BH,'xXyYZ',0,True);lanterne(B,1.7,0,.42)
def lit_camp(B,x,y,t):
    bx(B,SOL,x-.95,x+.95,y-.33,y+.33,.34,.38,PE,'xXyYzZ',OLI,True);bx(B,SOL,x-.6,x+.92,y-.31,y+.31,.38,.47,PE,'xXyYZ',t);bx(B,SOL,x-.92,x-.62,y-.24,y+.24,.38,.5,PE,'xXyYZ',CREM);B.pres and [ba(B,(x+k,y-.33,0),(x+k,y+.33,.36),.04,.04) or ba(B,(x+k,y+.33,0),(x+k,y-.33,.36),.04,.04) for k in(-.85,0,.85)]
def lanterne(B,x,y,z):
    if B.loin: return B.tour((x,y,z),[(.07,0),(.07,.3),(0,.3)],PE,4,ROU)
    B.tour((x,y,z),[(.075,0),(.075,.05),(.05,.07)],PE,10,GRF);B.tour((x,y,z+.07),[(.045,0),(.055,.05),(.045,.12)],PE,10,CREM);B.tour((x,y,z+.19),[(.065,0),(.05,.035),(.025,.06),(0,.07)],PE,10,GRF);B.pres and ([B.tube([(x+.058*math.cos(k),y+.058*math.sin(k),z+.05),(x+.058*math.cos(k),y+.058*math.sin(k),z+.2)],.005,PE,3,GRF) for k in(0,1.57,3.14,4.71)],B.tube([(x-.06,y,z+.2),(x-.05,y,z+.31),(x+.05,y,z+.31),(x+.06,y,z+.2)],.006,PE,4,GRF))
def tente_b(B):
    """olive tunnel tent open at both ends, 4.6 x 3.4 x 2.65 m"""
    X,Y,H=2.3,1.75,2.7;k=12 if B.pres else 8 if B.moyen else 6;arc=lambda x,e=1.:[(x,Y*e*math.copysign(abs(math.cos(a))**.72,math.cos(a)),max(0,H*e*math.sin(a)**.8)) for a in np.linspace(0,math.pi,k+1)]
    A=[arc(x,1.-(.025 if i%2 else 0)) for i,x in enumerate(np.linspace(-X,X,9 if B.pres else 5 if B.moyen else 2))];drap(B,A,c=1,pas=1.4,bute=B.pres)
    if B.loin: return
    [B.tube([(p[0],p[1]*1.012,p[2]*1.012) for p in arc(x)],.024,PE,5,GRF) for x in np.linspace(-X,X,5 if B.pres else 3)]
    for sx in(-1,1):      # half walls each side of the ends
        for s in(-1,1):
            p=[q for q in arc(sx*X,1.) if s*q[1]>.6];p=sorted(p,key=lambda q:q[2]);y_=[(sx*X,s*.68,q[2]) for q in p];g=[[q for q in p],[q for q in y_]];drap(B,g if sx*s<0 else g[::-1],c=1,bute=B.pres)
    ficelles(B,[((x,s*Y*.93,1.6),(x*1.02,s*(Y+1.1),0)) for s in(-1,1) for x in(-X,X)]);bx(B,SOL,-2.1,2.1,-1.55,1.55,-.05,.05,PE,'xXyYZ',GRF);lit_camp(B,.4,1.02,BLEU);bx(B,SOL,-1.4,.6,-1.5,-.75,.02,.16,PE,'xXyYZ',ROU,True);bx(B,SOL,-1.38,-1.0,-1.42,-.83,.16,.27,PE,'xXyYZ',CREM)
def tente_c(B):
    """closed dome tent, orange with a blue band"""
    R0,H=1.45,1.5;n=16 if B.pres else 10 if B.moyen else 8;m=6 if B.pres else 4
    for i in range(n):
        G=[[(R0*(1+.05*math.cos(4*a))*math.cos(f),1.1*R0*(1+.05*math.cos(4*a))*math.sin(f)*1.0,0) for _ in(0,)] for a in(0,) for f in(0,)];a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n;pt=lambda a,j:(lambda t:(R0*1.15*math.cos(a)*math.cos(t)**.8,R0*math.sin(a)*math.cos(t)**.8,H*math.sin(t)))(math.pi/2*.97*j/m)
        drap(B,[[pt(a0,j) for j in range(m+1)],[pt((a0+a1)/2,j) for j in range(m+1)],[pt(a1,j) for j in range(m+1)]],c=3 if i%4==0 else 2,deux=False)
    B.bloc(SOL,-1.2,1.2,-1.05,1.05,0,1.1,'xXyYZ');B.tour((0,0,H*.965),[(.2,0),(.12,.05),(0,.07)],PE,10,BLEU)
    if B.loin: return
    for g in(45,135): B.tube([(R0*1.17*math.cos(rad(g))*math.cos(t),R0*1.02*math.sin(rad(g))*math.cos(t),H*1.015*abs(math.sin(t))) for t in np.linspace(0,math.pi,13)],.014,PE,4,NOIR)
    ficelles(B,[((1.2*c,1.*s,.9),(2.3*c,2.*s,0)) for c in(-1,1) for s in(-1,1)])
def tente_d(B):
    """tipi: poles that cross, cream with a red foot"""
    n=10;R0,H=1.75,3.5
    for i in range(n):
        a=2*math.pi*(i-.5)/n;b_=2*math.pi*(i+.5)/n;q=lambda t,z:(R0*(1-z/(H+.35))*math.cos(t),R0*(1-z/(H+.35))*math.sin(t),z)
        if i==0: L=[[(q(a,z)) for z in(1.75,2.6,H)],[q(b_,z) for z in(1.75,2.6,H)]];drap(B,L,c=0);[drap(B,[[q(s*b_,z) for z in(0,.9,1.75)],[u3(q(s*b_*.15,z))+(-.02,0,0) for z in(0,.9,1.75)]][::-s],c=0) for s in(-1,1)]
        else: drap(B,[[q(a,z) for z in(.55,1.6,2.6,H)],[q(b_,z) for z in(.55,1.6,2.6,H)]],c=0);drap(B,[[u3(q(a,z)) for z in(0,.55)],[u3(q(b_,z)) for z in(0,.55)]],c=2)
    B.loin or [B.tube([(R0*1.0*math.cos(2*math.pi*(i-.5)/n),R0*math.sin(2*math.pi*(i-.5)/n),0),(-.32*math.cos(2*math.pi*(i-.5)/n),-.32*math.sin(2*math.pi*(i-.5)/n),H+1.0)],.028,ECO,5) for i in range(0,n,1 if B.pres else 2)];B.bloc(SOL,-1.1,1.1,-1.1,1.1,0,1.6,'xXyYZ')
def feu(B):
    q=random.Random(4)
    for i in range(11): a=2*math.pi*i/11;r=q.uniform(.13,.19);B.tour((.72*math.cos(a),.72*math.sin(a),-.05),[(r*1.15,0),(r*1.1,r*.8),(r*.6,r*1.35),(0,r*1.4)],PE,7,GRI if i%3 else TAN)
    for i in range(6): a=math.pi*i/3+.2;rondin(B,(.46*math.cos(a),.46*math.sin(a),.07),(-.05*math.cos(a),-.05*math.sin(a),.42),.05,i)
    if B.loin: return
    B.tour((0,0,.01),[(.62,0),(.3,.05),(0,.07)],PE,12,NOIR)
    [B.tube([(1.0*math.cos(a),1.0*math.sin(a),0),(-.04*math.cos(a),-.04*math.sin(a),1.75)],.022,PE,5,NOIR) for a in(.5,2.6,4.7)];corde(B,(0,0,1.7),(0,0,1.12),.01,0,NOIR);B.tour((0,0,.78),[(0,0),(.17,.02),(.2,.12),(.19,.27),(.21,.28)],PE,12,GRF);tore(B,(0,0,1.03),(0,1,0),.19,.012,PE,GRF,12,4)
def banc_rondin(k):
    def f(B): L=(1.05,.9)[k];rondin(B,(-L,0,.24),(L,0,.24),.24+.02*k,.5);B.bloc(SOL,-L,L,-.2,.2,0,.44);B.loin or [rondin(B,(s*.62,-.28,.05),(s*.62,.28,.05),.07) for s in(-1,1)]
    return f
def coquec(t,s): b=.44*max(1-abs(2*t-1)**2.4,.0)**.8+.004;return np.array([(-2.45+4.9*t)*(1-.16*(1-s)**1.6*abs(2*t-1)**7),b*math.sin(s*math.pi/2)**.8,.40-.38*math.cos(s*math.pi/2)**.7+.2*abs(2*t-1)**3*1.])
def canoe(B):
    """red canoe upside down on two trestles"""
    n,m=(18,6) if B.pres else (10,4) if B.moyen else (6,2);z=lambda p,s:(p[0],s*p[1],1.32-p[2])
    for s in(1,-1):
        P=[[z(coquec(i/n,j/m),s) for j in range(m+1)] for i in range(n+1)];drap(B,P if s>0 else P[::-1],c=0,nc=3,m=BAL,pas=9.)
        B.loin or B.tube([z(coquec(i/n,1.),s) for i in range(n+1)],.022,PE,5,CREM)
    for x in(-1.3,1.3):
        if not B.loin: ba(B,(x,-.62,.86),(x,.62,.86),.08,.09);[ba(B,(x+e*.28,s*.5,0),(x,s*.42,.86),.06,.07,None,0,X3) for e in(-1,1) for s in(-1,1)];[ba(B,(x-.18,s*.47,.3),(x+.18,s*.47,.3),.04,.05) for s in(-1,1)]
    B.bloc(SOL,-2.1,2.1,-.42,.42,0,1.3)
    if B.pres:
        for k,(x,l) in enumerate(((-.5,.0),(.45,.06))): B.tube([(x,.62,.02),(x+.12,.50,1.25)],.02,PE,6,TAN);bx(B,SOL,x+.03,x+.23,.46,.50,1.2,1.7,PE,'xXyYzZ',(CREM,JAU)[k])
def glaciere(B): bx(B,SOL,-.36,.36,-.22,.22,.02,.36,PE,'xXyYZ',ROU,True);bx(B,SOL,-.38,.38,-.24,.24,.36,.45,PE,'xXyYzZ',CREM);B.loin or (B.tube([(-.4,0,.3),(-.42,0,.52),(.42,0,.52),(.4,0,.3)],.014,PE,5,GRF),bx(B,SOL,-.1,.1,-.255,-.24,.28,.4,PE,'xXyYZ',GRF))
def sac_dos(t):
    def f(B): B.tour((0,0,0),[(0,.01),(.2,.02),(.23,.2),(.21,.5),(.13,.62),(0,.64)],PE,10,t);bx(B,SOL,-.14,.14,-.29,-.16,.08,.34,PE,'xXyYZ',TAN);B.loin or B.tube([(-.32,.0,.7),(.32,.0,.7)],.085,PE,9,OLI if t!=OLI else ROU,True);B.bloc(SOL,-.2,.2,-.2,.2,0,.6)
    return f
# ------------------------------------------------------------------ 4. la montgolfiere
def ballon(B):
    P_=B.pres;zc,Rb=15.6,7.5;t0=rad(-42);n1=11 if P_ else 8 if B.moyen else 6;pr=[(1.3,5.84)]+[(1.3+(Rb*math.cos(t0)-1.3)*k/3,5.84+(zc+Rb*math.sin(t0)-5.84)*k/3) for k in(1,2)]+[(Rb*math.cos(t),zc+Rb*math.sin(t)) for t in np.linspace(t0,math.pi/2*.985,n1)];ng=24 if not B.loin else 12;sub=3 if P_ else 2 if B.moyen else 1
    for g in range(ng):
        A=[2*math.pi*(g+k/sub)/ng for k in range(sub+1)];bo=lambda k:1+(.028*math.sin(math.pi*k/sub) if sub>1 else 0);G=[[(r*bo(k)*math.cos(a),r*bo(k)*math.sin(a),z) for r,z in pr] for k,a in enumerate(A)];drap(B,G,c=(0,1,2,1)[g%4],nc=3,m=BAL,pas=6.)
        if not B.loin: K=[[(r*math.cos(a)*q,r*math.sin(a)*q,z) for q,(r,z) in((1.,pr[0]),(1.06,(1.3,5.42)))][::-1] for a in A];drap(B,K,c=0,nc=3,m=BAL)
    B.tour((0,0,zc+Rb*math.sin(math.pi/2*.985)),[(.2,.0),(.0,.03)],PE,12,ROU)
    if P_:
        C_=[pr[0],pr[3],pr[5],pr[7],pr[9],pr[-1]]
        for g in range(12):
            a,b_=2*math.pi*g/12,2*math.pi*(g+1)/12
            for (r0,z0),(r1,z1) in zip(C_,C_[1:]): q=[(r0*math.cos(a),r0*math.sin(a),z0),(r0*math.cos(b_),r0*math.sin(b_),z0),(r1*math.cos(b_),r1*math.sin(b_),z1),(r1*math.cos(a),r1*math.sin(a),z1)];B.bute(q);B.bute(q[::-1])
    # nacelle d osier : 3 x 2,4 m, plancher a 2,5 m, entree cote x -
    z0=EV.NZ_;X,Y,h=1.5,1.2,1.1;bx(B,SOL,-X,X,-Y,Y,z0-.12,z0,PLA,'Z');bx(B,SOL,-X,X,-Y,Y,z0-.12,z0,OSI,'xXyYz');B.bloc(SOL,-X,X,-Y,Y,z0-.12,z0)
    W=[(-X,X,-Y,-Y+.09),(-X,X,Y-.09,Y),(X-.09,X,-Y+.09,Y-.09),(-X,-X+.09,-Y+.09,-.64),(-X,-X+.09,.64,Y-.09)]
    for q in W: bx(B,SOL,*q,z0,z0+h,OSI,'xXyY',0,True);bx(B,SOL,q[0]-.04,q[1]+.04,q[2]-.04,q[3]+.04,z0+h,z0+h+.09,PE,'xXyYzZ',TAN);B.loin or bx(B,SOL,q[0]-.015,q[1]+.015,q[2]-.015,q[3]+.015,z0-.13,z0+.08,PE,'xXyYZ',TAN)
    zb=4.85
    for sx in(-1,1):
        for sy in(-1,1):
            B.loin or B.tube([(sx*(X-.06),sy*(Y-.06),z0),(sx*(X-.06),sy*(Y-.06),z0+1.5),(sx*.75,sy*.62,zb)],.035,PE,6,TAN)
            corde(B,(sx*.75,sy*.62,zb),(sx*8.2,sy*6.4,.18),.022,.12);B.barre((sx*8.12,sy*6.34,.42),(sx*8.42,sy*6.57,-.3),X3,.09,.09,POU,0,True)
            if P_: tore(B,(sx*8.2,sy*6.4,.22),(sx,sy,-1),.09,.02,PE,TAN,8,4);[B.tour((sx*8.5+a,sy*6.0+b_,0),[(0,0),(.17,.02),(.19,.1),(.1,.24),(.05,.27),(.08,.32),(0,.33)],PE,8,(OLI,TAN)[k]) for k,(a,b_) in enumerate(((0,0),(.34,.12)))]
    if not B.loin:
        [B.tube([a,b_],.035,PE,6,GRF) for a,b_ in(((-.75,-.62,zb),(.75,-.62,zb)),((.75,-.62,zb),(.75,.62,zb)),((.75,.62,zb),(-.75,.62,zb)),((-.75,.62,zb),(-.75,-.62,zb)),((-.75,0,zb),(.75,0,zb)))];[(B.tour((x,0,zb-.12),[(.05,0),(.17,.05),(.17,.32),(.14,.34),(.14,.1),(0,.08)],PE,12,GRI)) for x in(-.3,.3)]
        for i in range(16 if P_ else 8): a=2*math.pi*i/(16 if P_ else 8)+.2;corde(B,(.75*max(-1,min(1,1.4*math.cos(a))),.62*max(-1,min(1,1.4*math.sin(a))),zb),(1.38*math.cos(a),1.38*math.sin(a),5.44),.011,0,GRF)
        [B.tour((1.12,s*.85,z0),[(.15,0),(.16,.04),(.16,.62),(.09,.72),(.05,.74),(.05,.8),(0,.8)],PE,10,GRI) for s in(-1,1)];B.bloc(SOL,.97,1.27,-1.,-.7,z0,z0+.75);B.bloc(SOL,.97,1.27,.7,1.,z0,z0+.75);[B.tour((X+.12,s*.7,z0+.35),[(0,0),(.12,.02),(.15,.12),(.13,.36),(.06,.42),(0,.43)],PE,8,TAN) for s in(-1,0,1)]
    escal(B,(-X-2.75,0,0),(1,0),2.72,z0,1.26,(1,1))
    if P_:       # fanions le long des deux cordes de devant
        for sy in(-1,1):
            a,b_=u3((-.75,sy*.62,zb)),u3((-8.2,sy*6.4,.18))
            for i in range(3,17): s=i/20;p=a+(b_-a)*s-u3((0,0,.48*s*(1-s)));d=(b_-a)/np.linalg.norm(b_-a)*.17;q=[p-d,p+d,p-u3((0,0,.36))];nn=N3(np.cross(q[1]-q[0],q[2]-q[0]));[FA._tri(B,[v+nn*e*.004 for v in q],PE,(ROU,CREM,BLEU)[i%3],tuple(nn*e)) for e in(-1,1)]
def remorque(B):
    """small flat trailer, folded envelope bag on it. drawbar towards x +"""
    bx(B,SOL,-1.5,1.3,-.8,.8,.55,.63,PLA,'xXyYzZ',0,True)
    for q in((-1.5,1.3,-.83,-.79),(-1.5,1.3,.79,.83),(1.27,1.31,-.8,.8),(-1.54,-1.5,-.8,.8)): bx(B,SOL,*q,.56,1.0,PE,'xXyYzZ',VE_)
    for s in(-1,1): B.tube([(-.1,s*.86,.33),(-.1,s*1.04,.33)],.33,PE,16,NOIR,True);B.tube([(-.1,s*1.035,.33),(-.1,s*1.055,.33)],.18,PE,12,CREM,True);bx(B,SOL,-.52,.32,s*.95-.13,s*.95+.13,.72,.76,PE,'xXyYzZ',GRF)
    B.barre((1.3,0,.55),(2.5,0,.5),Z3,.08,.09,PE,GRF,True);B.loin or (B.tube([(2.25,0,0),(2.25,0,.55)],.03,PE,6,GRF),[corde(B,(x,-.8,1.),(x,.8,1.),.014,-.36) for x in(-.9,0,.9)]);B.bloc(SOL,-1.5,1.3,-.95,.95,0,1.2)
    n=9 if B.pres else 6;P=[[(-1.25+2.4*i/8,.62*math.cos(a)*(1-.35*abs(i/4-1)**5),.95+.42*math.sin(a)*(1-.5*abs(i/4-1)**5)) for a in np.linspace(-.5,math.pi+.5,n)] for i in range(9)];drap(B,P,c=0,nc=3,m=BAL,pas=2.,deux=False);[quad(B,[(x,-.5,.7),(x,.5,.7),(x,.35,1.15),(x,-.35,1.15)],(s,0,0),PE,ROU) for x,s in((-1.24,-1),(1.14,1))]
def ventilo(B):
    """the inflator fan: cage, blades, engine, looks to x +"""
    z=.72;[tore(B,(x,0,z),(1,0,0),.58,.022,PE,ROU,20,6) for x in(-.13,.13)];n=16 if B.pres else 8
    if not B.loin:
        for x in(-.14,.14): [tore(B,(x,0,z),(1,0,0),r,.008,PE,GRF,16,4) for r in(.2,.4)] if B.pres else 0;[B.tube([(x,.06*math.cos(a),z+.06*math.sin(a)),(x,.57*math.cos(a),z+.57*math.sin(a))],.007,PE,3,GRF) for a in np.arange(n)*2*math.pi/n]
        [quad(B,[u3((e*(-.03+.06*k),0,z))+u3((0,math.cos(a+w)*r,math.sin(a+w)*r)) for r,w,k in((.07,-.25,0),(.52,-.16,0),(.52,.16,1),(.07,.25,1))],(e,0,0),PE,TAN) for a in(0,2.094,4.189) for e in(-1,1)]
    B.tube([(-.42,0,z-.05),(-.1,0,z-.05)],.13,PE,10,GRF,True);[B.tube([(x,s*.42,z-.42),(x*2.2,s*.5,0)],.024,PE,5,ROU) for x in(-.15,.15) for s in(-1,1)];bx(B,SOL,-.45,.3,-.3,.3,.18,.22,PE,'xXyYzZ',ROU);B.bloc(SOL,-.4,.25,-.55,.55,0,1.3)
def bache(B):
    """a tarpaulin on the grass"""
    q=random.Random(2);n,m=(9,7) if B.pres else (4,3);P=[[(-2.6+5.2*i/(n-1),-1.9+3.8*j/(m-1)+.06*math.sin(i*1.9),(.02 if i in(0,n-1) or j in(0,m-1) else q.uniform(.03,.075))) for j in range(m)] for i in range(n)];drap(B,P,c=3,pas=2.,deux=False)
def panier(k):
    def f(B):
        a,h=((.3,.38),(.24,.5),(.36,.26))[k];B.tour((0,0,0),[(a*.75,0),(a,h*.55),(a*.94,h),(a*.86,h),(a*.8,h*.35),(0,h*.3)],OSI,14);tore(B,(0,0,h),(0,0,1),a*.93,.022,PE,TAN,16,5);k!=1 and tore(B,(0,0,h),(0,1,0),a*.9,.016,PE,TAN,16,5);B.bloc(SOL,-a*.7,a*.7,-a*.7,a*.7,0,h)
        if k==0 and not B.loin: [B.tour((x,y,h*.55),[(0,0),(.07,.05),(.075,.1),(.03,.15),(0,.15)],PE,8,t) for x,y,t in((-.1,.05,ROU),(.1,.07,ROU),(.02,-.1,JAU))]
    return f
def bombonnes(B):
    for i,(x,y,t) in enumerate(((0,0,GRI),(.38,.05,ROU),(.16,.36,GRI))): B.tour((x,y,0),[(.15,0),(.165,.04),(.165,.7),(.1,.82),(.05,.84),(.05,.92),(0,.92)],PE,12,t);tore(B,(x,y,.92),(0,0,1),.11,.014,PE,GRF,10,4)
    B.bloc(SOL,-.15,.5,-.15,.5,0,.85)
def ancre(B):
    """the old anchor of the port kit, lying in the sand"""
    lod(B,'port/pret/pr_kit','pr_ancre',0,0,0,0,1.);r=rad(86);R3=np.array([[1,0,0],[0,math.cos(r),-math.sin(r)],[0,math.sin(r),math.cos(r)]]);k=rad(32);R4=np.array([[math.cos(k),0,math.sin(k)],[0,1,0],[-math.sin(k),0,math.cos(k)]]);tourne(B,R4@R3,np.array([0,1.2,.2]));B.bloc(SOL,-.6,.6,-1.,.7,0,.45)
KIT=dict(epave=epave,ancre=ancre,cabane=cabane,tente_a=tente_a,tente_b=tente_b,tente_c=tente_c,tente_d=tente_d,feu=feu,rondin_a=banc_rondin(0),rondin_b=banc_rondin(1),canoe=canoe,glaciere=glaciere,bagages=lambda B:lod(B,'guerre/pret/gu_kit','gu_bagages',col=True),caisse=lambda B:lod(B,'guerre/pret/gu_kit','gu_caisse_v',col=True),lanterne=lambda B:lanterne(B,0,0,0),ballon=ballon,remorque=remorque,ventilo=ventilo,bache=bache,panier_a=panier(0),panier_b=panier(1),panier_c=panier(2),bombonnes=bombonnes)
if __name__=='__main__':
    import traceback
    NO_=sys.argv[1:];nom='pret/ev_kit' if not NO_ else 'essai/ev_part';P_=Paquet()
    for k,q in KIT.items():
        if NO_ and k not in NO_: continue
        try: t0=time.time();fab(P_,'ev_'+k,q,8);a=P_.assets['ev_'+k];print(k,round(time.time()-t0),'s',{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']},'col',a['col']['n'],flush=True)
        except Exception: print('RATE',k,traceback.format_exc()[-700:],flush=True)
    MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+nom,MT)
    j=json.load(open(D+nom+'.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats'].update({m:MATL[m] for m in u if m in MATL});json.dump(j,open(D+nom+'.json','w'),ensure_ascii=False,separators=(',',':'));print('sans matiere',u-set(j['mats']),'Mo %.2f'%(os.path.getsize(D+nom+'.bin')/1e6))
    IM={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v};import glob;print('images',len(IM),'nulle part',[n for n in sorted(IM) if not glob.glob(Q+'*/pret/'+n)])
