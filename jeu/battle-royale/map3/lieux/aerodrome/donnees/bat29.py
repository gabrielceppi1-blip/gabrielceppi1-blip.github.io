"""bat29.py [noms] : les 8 batiments de VENT-DEBOUT et son sol (29 dec.) -> pret/entrepot_vd_<nom>. Repere local de plan29.BAT. bash py.sh bat29.py [hangar tour …]"""
import sys,os,math,random,time
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees')
from outils_vt import *
import outils_vt as OV
import plan29 as PL
from lettres_vd import CEL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';FA=OV.FA;VE_,CREM,ROU,BLA,ACI=FA.T_VERT,FA.T_CREME,FA.T_ROUGE,FA.T_BLANC,FA.T_ACIER;OND='ind_ondulee';BET='ind_beton';SL='ind_signes_vl';BIT='ind_vd_bitume';BRI=FA.ROUGE_B;CRB=FA.BLANC_B;PIE=FA.PIERRE;Z3=(0,0,1)
MATL={SL:dict(couleur='vd_lettres_col.webp',rugosite=.85,metal=0.,verre=False),BIT:dict(couleur='route.webp',relief='route_relief.webp',rugosite=.95,metal=0.,verre=False)};COTE[SL]=1.;COTE[BIT]=8.;TOLE={VE_:'ind_vd_vert',CREM:'ind_vd_creme'};MATL.update({m:dict(couleur='vd_tole_%s_col.webp'%c,relief='tf_tole_nor.webp',rugosite_metal='tf_tole_arm.webp',rugosite=.9,metal=0.,verre=False) for m,c in(('ind_vd_vert','verte'),('ind_vd_creme','creme'))});[(COTE.__setitem__(m,2.),FIL.__setitem__(m,'v')) for m in TOLE.values()];TL=lambda m,t:(TOLE.get(t,OND),0) if m==OND else (m,t);base.SANS=tuple(base.SANS)+(SL,)
SE,MO,PI,PO,FE=BET,BET,PE,PE,PE
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/donnees/base27.py',encoding='utf8').read();exec('def colimacon'+_t.split('\ndef colimacon')[1].split('\ndef marches')[0])
u3=lambda a:np.array(a,float)
def lettre(B,r,k,x,y,w,dz=.03):
    a,b_,cw,ch=CEL[k];h=w*ch/cw
    if B.loin and w*h<5 or B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+2)/2048,(b_+2)/2048,(a+cw-2)/2048,(b_+ch-2)/2048;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SL,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def raies(B,r,x0,x1,y,h,dz=.03):
    n=max(1,round((x1-x0)/(h*16)));w=(x1-x0)/n;a,b_,cw,ch=CEL['raie']
    if B.loin: return
    for i in range(n): B.face(r,[(x0+i*w,y,dz),(x0+i*w+w,y,dz),(x0+i*w+w,y+h,dz),(x0+i*w,y+h,dz)],SL,0,uv=np.array([(0,(b_+ch-3)/2048),(1,(b_+ch-3)/2048),(1,(b_+3)/2048),(0,(b_+3)/2048)]))
def blocs(B,r,L,z0,z1,T,ep):
    X=sorted({0.,L,*[v for h in T for v in h[:2]]})
    for a,b_ in zip(X,X[1:]):
        m=(a+b_)/2;y=z0
        for y0,y1 in sorted((h[2],h[3]) for h in T if h[0]<m<h[1])+[(z1,z1)]:
            if y0-y>.02 and b_-a>.01: B.bloc(r,a,b_,y,y0,-ep,0.)
            y=y1
def mur_p(B,p,q,z0,z1,m,T=(),ep=.24,mi=ENDUIT,t=0):
    r,L=FA.repere(p,q)
    if B.loin: B.nappe(r,0,L,z0,z1,m,t);return r,L
    B.nappe(r,0,L,z0,z1,m,t,'plat',list(T),rangs=(z0,z0+.9));[B.tableau(r,*h,ep,m,t) for h in T]
    if mi: B.nappe(r,ep*.4,L-ep*.4,z0,z1,mi,0,'plat',list(T),rangs=(z0,),dz=-ep,envers=True)
    blocs(B,r,L,z0,z1,T,ep);return r,L
def verr(B,r,q,num=0,t=VE_,p=PIE,plein=False):
    """a steel window with small panes"""
    a,b_,c0,c1=q
    if B.loin: FA.vitre(B,r,a,b_,c0,c1,.03,(num,0));return
    FA.vitre(B,r,a,b_,c0,c1,-.13,(num,0),FA.CLAIR);plein and B.bloc(r,a,b_,c0,c1,-.16,-.12,'zZ');nx=max(2,round((b_-a)/.6));ny=max(2,round((c1-c0)/.55))
    p and (FA._bo(B,r,a-.1,b_+.1,c0-.13,c0,-.03,.09,p,'xXyYZ'),FA._bo(B,r,a-.14,b_+.14,c1,c1+.24,-.03,.05,p,'xXyYZ'))
    [FA._bo(B,r,a+(b_-a)*k/nx-.02,a+(b_-a)*k/nx+.02,c0,c1,-.17,-.09,PE,'xXzZ',t) for k in range(nx+1)];[FA._bo(B,r,a,b_,c0+(c1-c0)*k/ny-.02,c0+(c1-c0)*k/ny+.02,-.17,-.09,PE,'yYzZ',t) for k in range(ny+1)]
def huis(B,r,a0,a1,y0,y1,t=VE_,ep=.24,lampe_=True,s=1):
    """an outside door: frame, open leaf, lantern"""
    if B.loin: return
    for q in((a0-.09,a0,y0,y1+.1),(a1,a1+.09,y0,y1+.1),(a0,a1,y1,y1+.1)): FA._bo(B,r,*q,-ep-.02,.05,PE,'xXyYzZ',t)
    if B.pres:
        w=a1-a0-.04;h=r.a(a0+.03,y0+.02,-ep).ry(math.radians(82));B.boite(h,0,w,0,y1-y0-.04,-.025,.025,PE,'xXyYzZ',t);B.boite(h,.12,w-.12,1.1,y1-y0-.2,.025,.035,PE,'xXyYZ',CREM)
        lampe_ and FA.lanterne_mur(B,r,a1+.45,y0+1.75,.9)
def pan(B,A,Bb,D_,t=VE_,ds=PLAF,bord=CREM,prof='onde',ep=.16,cotes_=(1,1),dt=0):
    """one slope of corrugated iron: A, Bb = the eave from left to right seen from outside, D_ above A"""
    A,Bb,D_=u3(A),u3(Bb),u3(D_);L,l=np.linalg.norm(Bb-A),np.linalg.norm(D_-A);r=R(A,(Bb-A)/L,(D_-A)/l);B.nappe(r,0,L,0,l,*TL(OND,t),prof,rangs=(0,l/2));B.bute([r.p(0,0),r.p(L,0),r.p(L,l),r.p(0,l)])
    if B.loin: return r
    B.nappe(r,0,L,0,l,ds,dt,'plat',dz=-.07,envers=True,rangs=(0,3.));B.boite(r,-.02,L+.02,-.04,.05,-ep,.035,PE,'xXyYzZ',bord);[B.boite(r,a,b_,0,l,-ep,.04,PE,'xXyYzZ',bord) for a,b_,c in((-.05,.06,cotes_[0]),(L-.06,L+.05,cotes_[1])) if c]
    if B.pres: B.tube([r.p(-.05,-.10,-.012),r.p(L+.05,-.10,-.012)],.075,PE,8,ACI)
    return r
def pente(B,P,t=VE_,m=OND):
    P=[u3(p) for p in P];x=N3(P[1]-P[0]);n=N3(np.cross(P[1]-P[0],P[2]-P[0]));r=R(P[0],x,np.cross(n,x));B.face(r,[((p-P[0])@r.x,(p-P[0])@r.y,0) for p in P],*TL(m,t));B.bute(P)
def hip(B,R_,z,h,deb=.9,t=VE_):
    """a four-sided roof with a wide edge"""
    x0,x1,y0,y1=R_;x0-=deb;x1+=deb;y0-=deb;y1+=deb;xc,yc=(x0+x1)/2,(y0+y1)/2;e=min(x1-x0,y1-y0)/2;a,b_=((x0+e,yc),(x1-e,yc)) if x1-x0>=y1-y0 else ((xc,y0+e),(xc,y1-e));T_=z+h;C=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];a,b_=(*a,T_),(*b_,T_);lx=x1-x0>=y1-y0
    F=[[C[0],C[1],b_,a],[C[1],C[2],b_],[C[2],C[3],a,b_],[C[3],C[0],a]] if lx else [[C[0],C[1],a],[C[1],C[2],b_,a],[C[2],C[3],b_],[C[3],C[0],a,b_]]
    for f in F: f=[p for i,p in enumerate(f) if math.dist(p,f[i-1])>.01];pente(B,f,t)
    FA._tri(B,C[::-1],PE,CREM,(0,0,-1))
    if B.loin: return
    [B.barre(u3(C[i])-(0,0,.06),u3(C[(i+1)%4])-(0,0,.06),Z3,.08,.2,PE,CREM,True) for i in range(4)];[B.barre(u3(C[i])+(0,0,.03),u3(p)+(0,0,.03),Z3,.16,.07,PE,ACI,False) for i,p in enumerate((a,b_,b_,a) if lx else (a,a,b_,b_))];math.dist(a,b_)>.1 and B.barre(u3(a)+(0,0,.03),u3(b_)+(0,0,.03),Z3,.2,.08,PE,ACI,True)
def toit2p(B,R_,z,h,deb=.7,t=VE_,mg=BRI,mi=ENDUIT,num=0):
    """two slopes, ridge along x, gables of wall"""
    x0,x1,y0,y1=R_;yc=(y0+y1)/2;w=(y1-y0)/2;p=h/w;zb=z-p*deb;d=deb;pan(B,(x0-d,y0-d,zb),(x1+d,y0-d,zb),(x0-d,yc,z+h));pan(B,(x1+d,y1+d,zb),(x0-d,y1+d,zb),(x1+d,yc,z+h));bx(B,SOL,x0-d,x1+d,yc-.2,yc+.2,z+h-.04,z+h+.06,PE,'xXyYZ',ACI)
    for x,s in((x0,-1),(x1,1)):
        r=R((x,yc,z),(0,s,0),Z3);Q=[(-w,0,0),(w,0,0),(0,h,0)];B.face(r,Q,mg);B.bute([r.p(*q) for q in Q]);B.loin or B.face(r,[(a,b_,-.24) for a,b_,_ in Q[::-1]],mi)
        if not B.loin: FA._bo(B,r,-w-.02,w+.02,-.12,.1,-.02,.09,PIE);FA.vitre(B,r,-.55,.55,h*.22,h*.22+1.1,.02,(num,2));[FA._bo(B,r,*q,.0,.07,PE,'xXyYZ',CREM) for q in((-.62,-.52,h*.22-.06,h*.22+1.16),(.52,.62,h*.22-.06,h*.22+1.16),(-.62,.62,h*.22-.1,h*.22),(-.62,.62,h*.22+1.1,h*.22+1.2),(-.03,.03,h*.22,h*.22+1.1))]
def arc_(a,f,n): Rr=(a*a+f*f)/(2*f);t=math.asin(a/Rr);return [(Rr*math.sin(g),Rr*math.cos(g)-Rr+f) for g in np.linspace(-t,t,n+1)]
def voute(B,P,y0,y1,t,ds=PLAF,dt=0):
    """a barrel of corrugated iron along y; P: points (x, z) from left to right"""
    if B.loin: P=P[::2] if len(P)%2 else P
    for (xa,za),(xb,zb) in zip(P,P[1:]):
        l=math.hypot(xb-xa,zb-za);r=R((xa,y1,za),(0,-1,0),((xb-xa)/l,0,(zb-za)/l));B.nappe(r,0,y1-y0,0,l,*TL(OND,t),'onde',rangs=(0,));B.loin or B.nappe(r,0,y1-y0,0,l,ds,dt,'plat',dz=-.08,envers=True,rangs=(0,));B.bute([r.p(0,0),r.p(y1-y0,0),r.p(y1-y0,l),r.p(0,l)])
def rive(B,P,y,w,h,t=CREM,dz=0.): B.loin or [B.barre((xa,y,za+dz),(xb,y,zb+dz),N3(V3(za-zb,0,xb-xa)),w,h,PE,t,True) for (xa,za),(xb,zb) in zip(P,P[1:])]
def ferme(B,P,y,h=.7,t=VE_):
    """a curved truss under the barrel"""
    if B.loin: return
    n=len(P);O=[u3((x,y,z-.22)) for x,z in P];I=[]
    for i in range(n): a,b_=P[max(0,i-1)],P[min(n-1,i+1)];v=N3(V3(-(b_[1]-a[1]),0,b_[0]-a[0]));I.append(O[i]-v*h)
    for i in range(n-1):
        q=lambda a,b_,w:B.barre(a,b_,(0,1,0),w,w,PE,t,False);q(O[i],O[i+1],.14);q(I[i],I[i+1],.12)
        if B.pres: q(O[i],I[i+1],.055) if i%2 else q(I[i],O[i+1],.055);q(O[i],I[i],.05)
def tympan(B,r,a0,a1,bas,fn,m,t=0,T=(),mi=(ENDUIT,0),prof='plat',ep=.26,n=26):
    """the wall under an arch: fn(a) = its height"""
    m,t=TL(m,t)
    if B.pres: B.nappe(r,a0,a1,bas,fn,m,t,prof,list(T),rangs=(bas,),pas=.8);B.nappe(r,a0,a1,bas,fn,*mi,'plat',list(T),rangs=(bas,),dz=-ep,envers=True,pas=.8)
    E=sorted({round(float(v),4) for v in [*np.linspace(a0,a1,(10 if B.loin else n)+1),*[v for h in T for v in h[:2]]]})
    for a,b_ in zip(E,E[1:]):
        if b_-a<.01: continue
        c=(a+b_)/2;y=bas
        for y0,y1 in sorted((h[2],h[3]) for h in T if h[0]<c<h[1])+[(None,None)]:
            Q=[(a,y),(b_,y),(b_,y0),(a,y0)] if y0 is not None else [(a,y),(b_,y),(b_,fn(b_)),(a,fn(a))]
            if min(Q[2][1],Q[3][1])>y-.001 and max(Q[2][1],Q[3][1])>y+.02:
                B.pres or B.face(r,Q,m,t);B.moyen and B.face(r,[(u,v,-ep) for u,v in Q[::-1]],*mi);W3=[r.p(*k) for k in Q];B.bute(W3);B.bute([r.p(u,v,-ep) for u,v in Q[::-1]])
            y=y1
    B.loin or [B.tableau(r,*h,ep,m,t) for h in T]
def vantaux(B,r,x0,x1,y0,h,w,n,t=VE_,dedans=False,pas=.45):
    """sliding doors, n leaves pushed to each side; dedans: they stay inside the opening"""
    if B.loin: return
    za=(lambda k:-.18-.17*k) if dedans else (lambda k:.20+.17*k);zz=[za(k) for k in range(n)];zl,zh=min(zz)-.1,max(zz)+.1;FA._bo(B,r,(x0 if dedans else x0-w-.3),(x1 if dedans else x1+w+.3),y0+h,y0+h+.26,zl,zh,PE,'xXyYzZ',ACI);dedans and FA._bo(B,r,x0,x1,y0-.02,y0+.02,zl,zh,PE,'Y',ACI)
    for s in(0,1):
        for k in range(n):
            a=(x0+.05+pas*k if dedans else x0-w+.12+pas*k) if s==0 else (x1-.05-pas*k-w if dedans else x1-.12-pas*k);z=zz[k];f=r.a(a,y0,z);B.nappe(f,0,w,.03,h,*TL(OND,t),'onde',rangs=(0,),dz=.02);B.nappe(f,0,w,.03,h,*TL(OND,t),'plat',rangs=(0,),dz=-.02,envers=True)
            for q in((0,.12,0,h),(w-.12,w,0,h),(0,w,h-.14,h),(0,w,0,.14),(0,w,h*.5-.06,h*.5+.06)): FA._bo(B,f,*q,-.05,.05,PE,'xXyYzZ',CREM)
            raies(B,f,.12,w-.12,.16,.34,.055);B.bloc(f,0,w,0,h,-.05,.05)
            if B.pres: [B.boite(f,u-.05,u+.05,h-.02,h+.12,-.03,.03,PE,'xXzZ',FA.T_NOIR) for u in(.4,w-.4)]
def pylone(B,x0,x1,y0,y1,h,m=BRI):
    f='xXyY';bx(B,SOL,x0,x1,y0,y1,0,h,m,f,0,True);bx(B,SOL,x0-.08,x1+.08,y0-.08,y1+.08,0,1.0,PIE,'xXyYZ');bx(B,SOL,x0-.10,x1+.10,y0-.10,y1+.10,h,h+.26,PIE,'xXyYzZ');bx(B,SOL,x0+.18,x1-.18,y0+.18,y1-.18,h+.26,h+.62,PIE,'xXyYZ');B.loin or bx(B,SOL,x0-.05,x1+.05,y0-.05,y1+.05,h-1.5,h-1.2,PIE,'xXyYzZ')
def halo(B,x,y,z): lampe_halle(B,x,y,z);B.lampes.append((x,y,z-1.,(1.5,1.36,1.1),15.,False))
def pilastres(B,r,A,h,m=BRI): B.loin or [(FA._bo(B,r,a-.28,a+.28,.0,h-.35,-.02,.20,m,'xXyYZ'),FA._bo(B,r,a-.34,a+.34,h-.35,h-.12,-.02,.27,PIE,'xXyYzZ')) for a in A]
def soubas(B,r,L,h,T=(),m='ind_beton_use'): FA.soubassement(B,r,L,.0,h,.07,m,[(a,b_) for a,b_,c,_ in T if c<h])
def trait(B,x0,x1,y0,y1,z,t): bx(B,SOL,x0,x1,y0,y1,z-.001,z,PE,'Z',t)
# ---------------------------------------------------------------- 1. le grand hangar voute (facade : +y)
def hangar(B):
    X,Y,h,f=20.,15.,6.6,6.;Z=[.10,h];st=S_('rouge',bandeau=(),chaine=False);kw=dict(mi=ENDUIT,ferme={0},cor=False,ep=.3,soub=0);hau=[(k*6+1.8,k*6+4.2,4.5,5.7) for k in range(5)]
    # rear, two sides
    T=[(17.8,22.2,.10,4.4)];r,L=FA.repere((-X,-Y),(X,-Y));r,_=FA.facade(B,(-X,-Y),(X,-Y),Z,st,['FFFmmFFF'],troue=T,g=1,**kw);soubas(B,r,L,.72,T);pilastres(B,r,(5,10,15,25,30,35),h);fn=lambda a:h-.02+max(0.,_h(a-20));_A=arc_(20.4,f,40);_h=lambda x:float(np.interp(x,[p[0] for p in _A],[p[1] for p in _A]))
    Tb=[(12.4,17.4,7.4,9.),(22.6,27.6,7.4,9.)];tympan(B,r,.02,39.98,h,fn,OND,VE_,Tb,prof='onde');[verr(B,r,q,i,p=None) for i,q in enumerate(Tb)];vantaux(B,r,17.8,22.2,.10,4.3,2.4,1);FA.coffret(B,r,24.);lettre(B,r,'n1',20,9.6,1.7,.05)
    T=[(14.4,15.6,.10,2.4)]+hau;r,_=FA.facade(B,(-X,Y),(-X,-Y),Z,st,['FFmFF'],troue=T,g=2,**kw);soubas(B,r,30,.72,T);pilastres(B,r,(.4,6,12,18,24,29.6),h);[verr(B,r,q,9+i) for i,q in enumerate(hau)];huis(B,r,14.4,15.6,.10,2.4);[FA.descente(B,r,x,.1,h-.2) for x in(6.5,24.5)];FA.grille(B,r,16.9,3.1)
    T=[(9.4,10.6,.10,2.4),(20.4,21.6,.10,2.4)]+hau;r,_=FA.facade(B,(X,-Y),(X,Y),Z,st,['mmmmm'],troue=T,g=3,**kw);[verr(B,r,q,19+i) for i,q in enumerate(hau)];[huis(B,r,q[0],q[1],q[2],q[3],lampe_=False) for q in T[:2]]
    # front: two brick towers, a wide opening, the arch of green iron with the name
    r,L=FA.repere((X,Y),(-X,Y));Tb=[(11.2,16.6,7.15,8.45),(17.3,22.7,7.15,8.45),(23.4,28.8,7.15,8.45)];tympan(B,r,.02,39.98,h,fn,OND,VE_,Tb,prof='onde');[verr(B,r,q,30+i,p=None,t=CREM) for i,q in enumerate(Tb)]
    [pylone(B,s*18-2.2,s*18+2.2,Y-1.1,Y+.75,9.4) for s in(-1,1)];FA._bo(B,r,4.2,35.8,5.9,h+.1,-.5,.10,PE,'xXyYzZ',CREM);B.bloc(r,4.2,35.8,5.9,h+.1,-.5,.1);raies(B,r,4.4,35.6,6.0,.5,.115);lettre(B,r,'nom',20,9.95,13.,.10);vantaux(B,r,4.2,35.8,.10,5.8,3.9,4,dedans=True,pas=.42)
    if not B.loin: [FA.lanterne_mur(B,R(r.p(a,0,.75),r.x,r.y),0,3.2,1.2,8.) for a in(2.,38.)]
    P=[(x,h+z) for x,z in arc_(20.75,f+.12,14)];voute(B,P,-Y-.7,Y+1.0,VE_);rive(B,P,Y+1.0,.24,.5);rive(B,P,-Y-.7,.2,.4);[B.loin or B.tube([(s*20.8,-Y-.7,h-.02),(s*20.8,Y+1.,h-.02)],.1,PE,8,ACI) for s in(-1,1)]
    # the lantern along the ridge
    zt=h+f-.05
    for s in(-1,1): q=R((s*1.7,-12*s,zt),(0,s,0),Z3);FA.vitre(B,q,0,24,0,.85,0,(3,0));B.loin or [FA._bo(B,q,k*1.5-.03,k*1.5+.03,0,.9,-.02,.05,PE,'xXyYZ',CREM) for k in range(17)]
    for s in(-1,1): q=R((0,s*12,zt),(-s,0,0),Z3);B.face(q,[(-1.7,0),(1.7,0),(1.7,.85),(0,1.35),(-1.7,.85)],PE,CREM)
    pan(B,(2.,-12.4,zt+.78),(2.,12.4,zt+.78),(0,-12.4,zt+1.36));pan(B,(-2.,12.4,zt+.78),(-2.,-12.4,zt+.78),(0,12.4,zt+1.36))
    # the side offices, one low slope
    x0,x1,y0,y1=X+.3,X+5.6,-13.,9.;Za=[.10,3.5];sa=S_('rouge',bandeau=(),bois=VE_)
    for i,(p,q,pl,T) in enumerate((((x1,y0),(x1,y1),'FFmFF',[(10.4,11.6,.10,2.4)]),((x1,y1),(x0,y1),'F',[]),((x0,y0),(x1,y0),'F',[]))):
        r,L=FA.repere(p,q);r,_=FA.facade(B,p,q,Za,sa,[pl],troue=T,g=5+i,mi=ENDUIT,ferme={0},cor=False,soub=0);soubas(B,r,L,.72,T);T and (huis(B,r,10.4,11.6,.10,2.4),FA.coffret(B,r,8.3))
        if i: Q=[(0,3.5),(L,3.5),(L,5.55) if i==1 else (0,5.55)];B.face(r,Q if i==1 else [Q[0],Q[1],Q[2]],BRI);B.loin or B.face(r,[(a,b_,-.24) for a,b_ in Q[::-1]],ENDUIT);B.bute([r.p(*k) for k in Q])
    pan(B,(x1+.55,y0-.45,3.3),(x1+.55,y1+.45,3.3),(x0-.1,y0-.45,5.6))
    if B.loin: return
    dalle_poly(B,rect(-X+.3,X-.3,-Y+.3,Y+.2),.13,.2,(),m='ind_tf_sol',mb=BB);dalle_poly(B,rect(x0,x1-.24,y0+.24,y1-.24),.13,.2,(),m=PQ_,mb=BB);[ferme(B,P[1:-1],y) for y in(-10.,-5.,0.,5.,10.)]
    for y in(-10.,-5.,0.,5.,10.):
        for s in(-1,1): bx(B,SOL,s*19.5-.16,s*19.5+.16,y-.14,y+.14,.1,8.,PE,'xXyY',VE_,True)
    [trait(B,x-.07,x+.07,-13,14.6,.137,JAUNE) for x in(-13.5,13.)];trait(B,-.09,.09,-11,14.6,.137,JAUNE);[halo(B,x,y,7.8) for x in(-12,-4,4,12) for y in(-7.5,2.5,10.)]
    # a steel floor along one side, three rooms under it
    a,b_,z=-19.6,-14.4,3.45;dalle_poly(B,rect(a,b_,-14.65,6.6),z,.16,(),m='ind_larmee',mb=PLAF);cloison(B,(b_,6.6),(b_,-14.65),.13,z-.16,CR['menthe'],(3.,10.,17.),1);cloison(B,(b_,6.6),(a,6.6),.13,z-.16,CR['menthe'],(),2);[cloison(B,(a,y),(b_,y),.13,z-.16,ENDUIT,(),3) for y in(-7.6,1.4)]
    B.garde([(b_-.06,-14.6,z),(b_-.06,6.54,z),(b_-1.55,6.54,z)],1.05,JAUNE);B.garde([(a+1.9,6.54,z),(a,6.54,z)],1.05,JAUNE);B.escalier((-17.2,12.,.13),(0,-1),5.4,z-.13,1.6,JAUNE,SOMBRE);[lampe(B,-17,y,z-.16) for y in(-11,-3,4)];[lampe(B,x0+2.6,y,4.2) for y in(-9,-2,5)]
    cloison(B,(x0,-2.),(x1-.24,-2.),.13,4.3,CR['jaune'],(2.2,),4);B.dedans.append((-X,-Y,X,Y,0.,h+3));B.dedans.append((x0,y0,x1,y1,0.,4.))
# ---------------------------------------------------------------- 2. hangar de brique a deux pentes (facade : +x)
def hangar2(B):
    st=S_('rouge',bandeau=(),chaine=False);v=lambda *A:[(a,a+1.3,1.35,3.35) for a in A]
    o=halle_(B,(-10,10,-12,12),6.,9.9,st,dict(E=[(4.,20.,.10,5.2)],W=[*v(1.6,4.6,7.6),(11.,13.,.10,2.5),*v(15.1,18.1,21.1)],S=v(1.6,4.8,8.,11.2,14.4,17.4),N=[*v(1.6,4.8),(9.4,10.6,.10,2.4),*v(14.4,17.4)]),'V-2',VE_,70,'E','ind_tf_sol')
    vantaux(B,o['E'],4.,20.,.10,5.05,4.1,2);pilastres(B,o['S'],(.3,4.,7.3,10.4,13.6,16.6,19.7),6.);pilastres(B,o['N'],(.3,4.,7.3,13.,16.6,19.7),6.);pilastres(B,o['W'],(.3,9.6,14.4,23.7),6.)
    B.loin or (FA.coffret(B,o['W'],10.2),[FA.descente(B,o['S'],x,.1,5.4) for x in(3.4,17.)],[FA.lanterne_mur(B,o['E'],a,3.7,1.1,7.) for a in(.45,23.55)])
    for x in(-6.,0.,6.): B.tour((x,0,9.85),[(.38,0),(.38,.75),(.72,.80),(.72,1.0),(0,1.45)],PE,12,CREM)
    # the shelter of the tractors on one side
    pan(B,(8.3,15.5,3.05),(-8.3,15.5,3.05),(8.3,12.05,4.7))
    if B.loin: return
    for x in(-8.,-2.7,2.7,8.): bx(B,SOL,x-.1,x+.1,15.1,15.3,0,3.1,PE,'xXyY',VE_,True);B.barre((x,15.2,3.02),(x,12.05,4.45),Z3,.1,.18,PE,VE_,False)
    B.barre((-8.3,15.2,3.02),(8.3,15.2,3.02),Z3,.12,.2,PE,VE_,False);dalle_poly(B,rect(-8.3,8.3,12.,15.6),.05,.2,(),m='ind_tf_sol',mb=BB)
# ---------------------------------------------------------------- 3. hangar en demi-lune, tole creme (facade : +y)
def hangar3(B):
    a_,b_,Y=11.6,8.9,10.;P=[(-a_*math.cos(g),b_*math.sin(g)) for g in np.linspace(0,math.pi,19)];fn=lambda a:b_*math.sqrt(max(0.,1-((a-a_)/a_)**2))-.05;voute(B,P,-Y-.6,Y+.7,CREM);[rive(B,P,y,.22 if abs(y)<9.9 else .3,.18 if abs(y)<9.9 else .42,VE_,.05) for y in(-Y-.6,-5.,0.,5.,Y+.7)]
    for s in(-1,1): bx(B,SOL,s*11.75-.35,s*11.75+.35,-Y-.7,Y+.8,0,.95,'ind_beton_use','xXyYZ',0,True)
    r,L=FA.repere((a_,Y),(-a_,Y));T=[(5.6,17.6,.10,5.1),(8.1,15.1,5.95,7.15)];tympan(B,r,.05,2*a_-.05,.0,fn,BRI,0,T);verr(B,r,T[1],40,t=VE_);B.loin or (FA._bo(B,r,5.3,17.9,5.1,5.5,-.3,.08,PE,'xXyYzZ',CREM),raies(B,r,5.4,17.8,5.14,.3,.09));vantaux(B,r,5.6,17.6,.10,4.95,3.1,2);lettre(B,r,'n3',11.6,7.85,.95,.05)
    if not B.loin: soubas(B,r,2*a_,.7,T);[FA.lanterne_mur(B,r,a,3.3,1.1,7.) for a in(2.2,21.)]
    r,L=FA.repere((-a_,-Y),(a_,-Y));T=[(11.,12.2,.10,2.4),(5.6,6.9,1.3,3.2),(8.1,9.4,1.3,3.2),(13.8,15.1,1.3,3.2),(16.3,17.6,1.3,3.2),(9.6,13.6,5.2,6.8)];tympan(B,r,.05,2*a_-.05,.0,fn,BRI,0,T);[verr(B,r,q,44+i) for i,q in enumerate(T[1:])];huis(B,r,11.,12.2,.10,2.4);soubas(B,r,2*a_,.7,T)
    for y in(-6.,0.,6.): B.tour((0,y,b_-.05),[(.34,0),(.34,.5),(.62,.55),(.62,.72),(0,1.1)],PE,12,VE_)
    if B.loin: return
    dalle_poly(B,rect(-11.35,11.35,-Y+.05,Y+.1),.13,.2,(),m='ind_tf_sol',mb=BB);[rive(B,[(x*.985,z*.985) for x,z in P],y,.14,.2,VE_,-.05) for y in(-7.5,-2.5,2.5,7.5)];[halo(B,x,y,6.3) for x in(-5,5) for y in(-6,0,6)];[trait(B,x-.06,x+.06,-8,9.8,.137,JAUNE) for x in(-6.,6.)];B.dedans.append((-10,-Y,10,Y,0.,6.))
# ---------------------------------------------------------------- 4. la tour de controle
def poly(ra,n=16): k=ra/math.cos(math.pi/n);return [(k*math.cos(2*math.pi*(i-.5)/n),k*math.sin(2*math.pi*(i-.5)/n)) for i in range(n)]
def tour(B):
    n=16;st=S_('blanc',bois=VE_,linteau='plat',bandeau=());zv=16.8;H=[(0,.13),(320,4.33),(370,4.33),(690,8.5),(730,8.5),(1050,12.7),(1090,12.7),(1400,zv),(1470,zv)];hz=lambda g:float(np.interp(g,[a for a,_ in H],[z for _,z in H]))
    # the round foot, in brick, its roof is a terrace
    Pb=poly(6.6)
    for i in range(n):
        p,q=Pb[i],Pb[(i+1)%n];L=math.dist(p,q);T=[(L/2-.7,L/2+.7,.10,2.5)] if i in(4,12) else [(L/2-.6,L/2+.6,1.0,2.9)] if i%2==0 else []
        r,_=mur_p(B,p,q,-.6,4.05,BRI,T,.26);B.loin or (FA._bo(B,r,-.02,L+.02,4.05,4.33,-.3,.16,PIE,'xXyYzZ'),FA._bo(B,r,-.02,L+.02,0,.8,-.02,.07,PIE,'xXyYZ') if i not in(4,12) else None)
        if i in(4,12): huis(B,r,L/2-.7,L/2+.7,.10,2.5);B.loin or (FA._bo(B,r,-.1,L+.1,2.95,3.6,.0,.12,PE,'xXyYZ',VE_));lettre(B,r,'tour',L/2,3.27,2.5,.13)
        elif T: B.loin or FA.fenetre(B,r,T[0],st,(i,0),fausse=False);B.pres and FA.vitre(B,r,T[0][0]+.05,T[0][1]-.05,1.05,2.85,-.174,(i,0),FA.CLAIR);B.loin and FA.vitre(B,r,*T[0],.02,(i,0))
    Q=[(x*1.02,y*1.02) for x,y in Pb];dalle_poly(B,Pb,.13,.3,(),m=CA,mb=BB)
    for i in range(n):
        p,q=Pb[i],Pb[(i+1)%n];k=2.98/6.6;a,c=(p[0]*k,p[1]*k),(q[0]*k,q[1]*k);quad(B,[(*a,4.33),(*p,4.33),(*q,4.33),(*c,4.33)],Z3,DL,bute=True);B.loin or quad(B,[(*a,4.08),(*c,4.08),(*q,4.08),(*p,4.08)],(0,0,-1),PLAF,bute=True)
    B.loin or B.garde([(x*.985,y*.985,4.33) for x,y in Pb+Pb[:1]],1.05,BLA)
    # the shaft: windows follow the stairs
    Ps=poly(3.22);O={i:[] for i in range(n)}
    for i in range(n):
        L=math.dist(Ps[0],Ps[1]);g0=360*i/n
        if i in(0,1): O[i].append((.02 if i else .12,L-.12 if i else L-.02,.13,2.35))      # in from the ground floor
        if i==15: O[i].append((.13,L-.13,4.33,6.5))                                        # out to the terrace
        if i%4==2:
            for k in range(4):
                z=hz(g0+360*k)+1.0
                if z>5.6 and z+1.7<15.6: O[i].append((L/2-.42,L/2+.42,z,z+1.6))
        p,q=Ps[i],Ps[(i+1)%n];r,_=mur_p(B,p,q,0,13.5,CRB,[t for t in O[i]],.24)
        for t in O[i]:
            if t[1]-t[0]<.9: B.loin and FA.vitre(B,r,*t,.02,(i,1));B.loin or (FA.fenetre(B,r,t,{**st,'carreaux':1},(i,2),fausse=False),B.pres and FA.vitre(B,r,t[0]+.05,t[1]-.05,t[2]+.05,t[3]-.05,-.174,(i,2),FA.CLAIR))
        [FA._bo(B,r,-.01,L+.01,z,z+.55,-.02,.035,PE,'yYZ',ROU) for z in(8.35,12.55)]
        # the flare under the glass room: red and white squares
        F_=[(3.22,13.5),(4.0,14.6),(4.8,15.7),(5.45,zv-.3)]
        for j,((ra,za),(rb,zb)) in enumerate(zip(F_,F_[1:])):
            a,c,d,e=[(v[0]/3.22*s,v[1]/3.22*s,z) for v,s,z in((p,ra,za),(q,ra,za),(q,rb,zb),(p,rb,zb))];pente(B,[a,c,d,e],ROU if (i+j)%2 else BLA,PE)
        if not B.loin: B.nappe(r,.05,L-.05,13.5,zv,ENDUIT,0,rangs=(13.5,),dz=-.24,envers=True)
        B.bloc(r,0,L,13.5,zv,-.24,0)
    # the glass room with its gallery outside
    k=lambda s:[(x/3.22*s,y/3.22*s) for x,y in Ps];A,G,V0,V1,R1=k(2.98),k(6.35),k(5.2),k(5.9),k(6.7)
    for i in range(n):
        j=(i+1)%n;quad(B,[(*A[i],zv),(*V0[i],zv),(*V0[j],zv),(*A[j],zv)],Z3,PQ_,bute=True);quad(B,[(*V0[i],zv),(*G[i],zv),(*G[j],zv),(*V0[j],zv)],Z3,'ind_larmee',bute=True);quad(B,[(*k(5.4)[i],zv-.3),(*k(5.4)[j],zv-.3),(*G[j],zv-.3),(*G[i],zv-.3)],(0,0,-1),PE,CREM,bute=True);r,L=FA.repere(G[i],G[j]);B.boite(r,0,L,zv-.3,zv,-.05,0,PE,'Z',ROU if i%2 else BLA)
        porte=i in(4,12);r,L=FA.repere(V0[i],V0[j])
        if not porte: B.boite(r,0,L,zv,zv+.95,-.14,0,PE,'yYzZ',CREM);B.bloc(r,0,L,zv,zv+.95,-.14,0);B.loin or B.boite(r,-.02,L+.02,zv+.95,zv+1.03,-.2,.05,PE,'xXyYzZ',VE_)
        f=.95/3.8;a,c=[tuple(u3(V0[m])*(1-f)+u3(V1[m])*f) for m in(i,j)];zz=zv+(1.03 if not porte else 0.);a,c=(a,c) if not porte else (V0[i],V0[j]);W4=[(*a,zz),(*c,zz),(*V1[j],zv+3.8),(*V1[i],zv+3.8)];P4=[u3(w) for w in W4];x=N3(P4[1]-P4[0]);nn=N3(np.cross(P4[1]-P4[0],P4[2]-P4[0]));rr=R(P4[0],x,np.cross(nn,x))
        if not porte: q4=[((w-P4[0])@rr.x,(w-P4[0])@rr.y,0) for w in P4];B.face(rr,q4,FA.CLAIR if not B.loin else FA.PIECE,0,uv=np.array([(i+.2,1.4),(i+.8,1.4),(i+.8,1.9),(i+.2,1.9)]))
        B.loin or B.barre(P4[0],P4[3],x,.09,.09,PE,VE_,False)
    B.loin or B.garde([(x*.985,y*.985,zv) for x,y in G+G[:1]],1.05,BLA)
    zr=zv+3.8;C1=k(6.6)
    for i in range(n):
        j=(i+1)%n;pente(B,[(*C1[i],zr+.25),(*C1[j],zr+.25),(*k(1.)[j],zr+1.5),(*k(1.)[i],zr+1.5)]);quad(B,[(*C1[i],zr),(*C1[i],zr+.25),(*C1[j],zr+.25),(*C1[j],zr)][::-1],(C1[i][0]+C1[j][0],C1[i][1]+C1[j][1],0),PE,CREM);quad(B,[(0,0,zr),(*C1[j],zr),(*C1[i],zr)],(0,0,-1),PLAF if not B.loin else PE)
    B.tour((0,0,zr+1.45),[(1.05,0),(1.05,.5),(.9,.6),(0,.62)],PE,12,CREM);[B.tour((0,0,zr+2.0+q*.9),[(.13-.012*q,0),(.12-.012*q,.9)],PE,8,ROU if q%2==0 else BLA) for q in range(6)];B.loin or (B.tour((0,0,zr+7.4),[(0,0),(.16,.02),(.18,.2),(0,.36)],'ind_lampe',8),[B.tour((x,y,zr+1.3),[(.05,0),(.04,2.2)],PE,6,ACI) for x,y in((1.8,.6),(-1.5,-1.2))])
    if B.loin: return
    colimacon(B,(0,0),.42,2.95,H,m='ind_larmee',mb=PE,noyau=(0,zv+1.),marche=.17,tn=CREM);rond_garde(B,(0,0),2.93,zv,32,318)
    q=[(math.cos(math.radians(32))*s,math.sin(math.radians(32))*s,zv) for s in(.45,2.93)];rambarde(B,[V3(*v) for v in q]);[lampe(B,4.8*math.cos(g),4.8*math.sin(g),4.08) for g in(.8,2.4,3.9,5.5)];[lampe(B,4.2*math.cos(g),4.2*math.sin(g),zr,1.2) for g in(.4,2.5,4.6)];B.lampes+=[(1.6*math.cos(g),1.6*math.sin(g),z,(1.2,1.,.72),7.,False) for g,z in((1.,4.),(4.,8.),(1.,12.),(4.,15.5))]
    B.dedans+=[(-6,-6,6,6,0.,4.),(-2.9,-2.9,2.9,2.9,0.,zv),(-5,-5,5,5,zv,zr)]
# ---------------------------------------------------------------- 5. l'aerogare (facade : -y, vers la piste)
def aerogare(B):
    X,Y=21.,7.;Z=[.10,4.5];st=S_('blanc',bois=VE_,linteau='plat',bandeau=(),carreaux=2);kw=dict(mi=ENDUIT,ferme={0},cor=False,soub=0);tr=(-5.7,-1.4,-4.05,-2.35)
    G=dict(S=((-X,-Y),(X,-Y),'FFmFFFFFmmmFFF',[(6.9,8.1,.10,2.5),(25.3,32.7,.10,4.2)]),E=((X,-Y),(X,Y),'FmF',[(6.4,7.6,.10,2.5)]),N=((X,Y),(-X,Y),'FFFmmmFFFFmFFF',[(30.9,32.1,.10,2.5),(9.3,16.7,.10,4.2)]),W=((-X,Y),(-X,-Y),'FmF',[(6.4,7.6,.10,2.5)]))
    for i,(c,(p,q,pl,T)) in enumerate(G.items()):
        r,_=FA.facade(B,p,q,Z,st,[pl],troue=T,g=50+i,**kw);L=math.dist(p,q);FA.soubassement(B,r,L,0,.8,.08,BRI,[(a,b_) for a,b_,*_ in T]);huis(B,r,*T[0]);B.loin or FA._bo(B,r,-.1,L+.1,4.2,4.55,-.02,.14,PE,'xXyYZ',CREM);c in'SN' and [FA.descente(B,r,x,.1,4.1) for x in(.3,L-.3,18.)];c in'NW' and FA.coffret(B,r,5.6 if c=='W' else 29.6)
    # the hall: a tall brick pavilion under a small barrel, its clock on both sides
    x0,x1,yp,zt=4.,12.,8.,9.4;P=[(x+8.,zt+z) for x,z in arc_(4.5,1.9,10)]
    for c,(p,q) in cotes((x0,x1,-yp,yp)).items():
        if c in'SN':
            T=[(1.2,6.8,.10,3.2),(1.2,2.8,4.6,8.),(3.2,4.8,4.6,8.),(5.2,6.8,4.6,8.)];r,L=mur_p(B,p,q,-.6,zt,BRI,T,.3);[verr(B,r,k,60+i,t=CREM) for i,k in enumerate(T[1:])];fn=lambda a:zt+float(np.interp(a+4.,[k[0] for k in P],[k[1]-zt for k in P]))-.06;tympan(B,r,.02,L-.02,zt,fn,BRI,0);lettre(B,r,'hor',4.,9.75,1.75,.10)
            if not B.loin:
                [FA._bo(B,r,a,a+.42,0,zt-.1,-.02,.14,PIE,'xXyYZ') for a in(.0,L-.42)];FA._bo(B,r,-.1,L+.1,zt-.32,zt-.05,-.02,.2,PIE,'xXyYzZ');[FA._bo(B,r,a,b_,.10,3.2,-.28,-.08,PE,'xXzZ',VE_) for a,b_ in((1.2,1.32),(2.98,3.08),(4.92,5.02),(6.68,6.8))];FA._bo(B,r,1.2,6.8,2.55,2.67,-.28,-.08,PE,'yYzZ',VE_);[FA.vitre(B,r,a,b_,c0,c1,-.18,(66,0),FA.CLAIR) for a,b_,c0,c1 in((1.32,2.98,.15,2.55),(5.02,6.68,.15,2.55),(1.32,6.68,2.67,3.2))]
                [B.bloc(r,a,b_,.1,3.2,-.2,-.16,'xXzZ') for a,b_ in((1.2,3.08),(4.92,6.8))]
        else: r,L=mur_p(B,p,q,-.6,zt,BRI,[(1.02,14.98,-.6,4.25)],.3);B.loin or FA._bo(B,r,-.1,L+.1,zt-.32,zt-.05,-.02,.2,PIE,'xXyYzZ')
    voute(B,P,-yp-.55,yp+.55,VE_);[rive(B,P,y,.2,.36) for y in(-yp-.55,yp+.55)];[B.tour((8.,0,zt+1.9+k*1.1),[(.07,0),(.06,1.1)],PE,8,ROU if k%2==0 else BLA) for k in range(5)]
    # the terrace and the upper room, set back, under a wide green roof
    for i,q in enumerate((rect(-X-.2,x0,-Y-.2,Y+.2),rect(x1,X+.2,-Y-.2,Y+.2))): dalle_poly(B,q,4.57,.3,[tr] if i==0 else (),m=DL,mb=PLAF)
    zs=4.57;su=(-16.,1.2,-4.4,4.4);s2=S_('blanc',bois=VE_,linteau='plat',bandeau=())
    for i,(c,(p,q)) in enumerate(cotes(su).items()): T=[(3.8,5.,zs,zs+2.3)] if c in'EW' else [(8.,9.2,zs,zs+2.3)];r,L=FA.repere(p,q);FA.facade(B,p,q,[zs,8.],s2,['fmf' if c in'EW' else 'FFmFF'],troue=T,g=58+i,bas=0.,**kw);huis(B,r,*T[0])
    hip(B,su,7.95,2.5,1.15);B.loin or dalle_poly(B,rect(su[0]+.24,su[1]-.24,su[2]+.24,su[3]-.24),7.9,.12,(),m=BB,mb=PLAF);B.loin or [B.barre((u*1.,v,7.75),(u,v+(1. if v>0 else -1.)*1.0,7.75),Z3,.09,.14,PE,VE_,False) for u in np.arange(-15.5,1.2,1.65) for v in(-4.4,4.4)]
    if not B.loin:
        e=.06;B.garde([(x0,-Y-e,zs),(-X-e,-Y-e,zs),(-X-e,Y+e,zs),(x0,Y+e,zs)],1.05,BLA);B.garde([(x1,-Y-e,zs),(X+e,-Y-e,zs),(X+e,-.9,zs)],1.05,BLA);B.garde([(X+e,.9,zs),(X+e,Y+e,zs),(x1,Y+e,zs)],1.05,BLA)
        # stairs outside, from the apron to the terrace
        bx(B,SOL,X+.05,X+1.95,-.9,.9,zs-.2,zs,BET,'xXyYzZ',0,True);[bx(B,SOL,u-.14,u+.14,v-.14,v+.14,0,zs-.2,PIE,'xXyY',0,True) for u,v in((X+1.75,-.7),(X+1.75,.7))];B.escalier((X+1.05,-7.8,.0),(0,1),6.9,zs,1.7,BLA,VE_);B.garde([(X+1.9,-.9,zs),(X+1.9,.9,zs),(X+.05,.9,zs)],1.05,BLA)
    # the long canopy on the apron side
    q=[(-19.2,-7.02),(-20.,-7.8),(-20.,-9.4)]+[(-18.5-1.5*math.cos(g),-9.4-1.5*math.sin(g)) for g in np.linspace(0,math.pi/2,6)][1:]+[(18.5+1.5*math.sin(g),-9.4-1.5*math.cos(g)) for g in np.linspace(0,math.pi/2,6)]+[(20.,-8.02)]
    for k,p in enumerate(([(-20.,-8.02),(-20.,-9.4),*q[4:-1],(20.,-8.02)],rect(-20.,x0-.02,-8.02,-7.02),rect(x1+.02,20.,-8.02,-7.02))): dalle_poly(B,p,3.72,.26,(),m=PE if B.loin else TO_,mb=PE)
    if not B.loin:
        o=[(-20.,-8.02),(-20.,-9.4),*q[4:-1],(20.,-8.02)]
        for a,c in zip(o,o[1:]): r,L=FA.repere(a,c);B.boite(r,-.01,L+.01,3.40,3.80,-.06,.05,PE,'yYzZ',CREM);B.boite(r,-.01,L+.01,3.54,3.63,.05,.065,PE,'yYZ',ROU)
        for u in(-18.4,-14.,-9.6,-5.2,-.8,3.2,12.8,16.,18.6): B.tour((u,-9.9,0),[(.2,0),(.2,.12),(.1,.18),(.09,3.2),(.17,3.46)],PE,10,VE_);bx(B,SOL,u-.09,u+.09,-9.99,-9.81,0,3.46,PE,'',0,True)
        r=R((8.,-10.96,0),(1,0,0),Z3);FA._bo(B,r,-2.6,2.6,3.9,4.95,-.08,.0,PE,'xXyYzZ',VE_);lettre(B,r,'gare',0,4.42,4.7,.02);[lampe(B,u,-9.,3.46,1.4) for u in(-16,-8,0,8,16)]
    r=R((8.,yp+1.6,0),(-1,0,0),Z3);bx(B,SOL,4.6,11.4,yp,yp+1.6,3.45,3.72,PE,'xXyYzZ',CREM,True);B.loin or (FA._bo(B,r,-2.2,2.2,3.8,4.7,-.08,.0,PE,'xXyYzZ',VE_),lettre(B,r,'gare',0,4.25,4.,.02))
    if B.loin: return
    dalle_poly(B,rect(-X+.24,X-.24,-Y+.24,Y-.24),.13,.2,(),m=CA,mb=BB);[bx(B,SOL,4.3,11.7,*q,.0,.13,CA,'Z',0,True) for q in((-7.9,-6.76),(6.76,7.9))]
    cloison(B,(-9.,-6.76),(-9.,6.76),.13,4.27,CR['menthe'],(2.4,9.6),1);cloison(B,(-20.76,.2),(-9.,.2),.13,4.27,ENDUIT,(5.4,),2);cloison(B,(13.6,6.76),(13.6,-6.76),.13,4.27,CR['jaune'],(6.1,),3)
    B.escalier((.7,-3.2,.13),(-1,0),6.4,zs-.13,1.6,VE_,SOMBRE);B.garde([(-1.4,-4.02,zs+.03),(-1.4,-2.38,zs+.03),(-5.6,-2.38,zs+.03)],1.,VE_);B.garde([(-1.4,-4.02,zs+.03),(-5.6,-4.02,zs+.03)],1.,VE_);dalle_poly(B,rect(su[0]+.24,su[1]-.24,su[2]+.24,su[3]-.24),zs+.03,.03,[tr],m=PQ_,mb=PQ_)
    [B.tour((u,v,.13),[(.3,0),(.3,.1),(.2,.16),(.18,3.7),(.3,4.1)],PE,12,CREM) for u in(2.4,-3.2) for v in(1.6,)];[bx(B,SOL,u-.16,u+.16,1.44,1.76,.1,4.2,PE,'',0,True) for u in(2.4,-3.2)]
    [lampe(B,u,v,4.27) for u in(-17,-12,-5.5,0,17.) for v in(-4,4)];[halo(B,8.,v,7.2) for v in(-4,0,4)];[lampe(B,u,0,7.78) for u in(-13,-7.4,-2)];plinthe(B,su[0]+.24,su[1]-.24,su[2]+.24,su[3]-.24,zs+.03);B.dedans+=[(-X,-Y,X,Y,0.,4.4),(su[0],su[2],su[1],su[3],zs,7.8),(x0,-yp,x1,yp,0.,zt)]
# ---------------------------------------------------------------- 6. les pompiers (facade : +y)
def pompiers(B):
    X,Y=11.,6.5;Z=[.10,4.9,8.2];st=S_('rouge',chaine=True,bois=CREM);kw=dict(mi=ENDUIT,ferme={0,1},cor=False);tr=(9.0,10.7,-1.85,1.6);bay=[(5.7,9.9),(11.1,15.3),(16.5,20.7)]
    T=[(a,b_,.10,4.2) for a,b_ in bay]+[(.75,1.95,.10,2.5),(3.0,4.3,1.,2.9)];r,_=FA.facade(B,(X,Y),(-X,Y),Z,st,['......','ffffffff'],troue=T,g=80,**kw);verr(B,r,T[4],81,t=CREM);huis(B,r,.75,1.95,.10,2.5,ROU);soubas(B,r,22,.8,T,PIE)
    if not B.loin:
        for i,(a,b_) in enumerate(bay):      # red doors, rolled up under the lintel
            FA._bo(B,r,a-.2,b_+.2,4.2,4.5,-.26,.10,PIE,'xXyYzZ');[FA._bo(B,r,u,u+.16,.1,4.2,-.25,.04,PE,'xXzZ',ROU) for u in(a,b_-.16)];FA._bo(B,r,a,b_,3.35,4.2,-.24,-.10,PE,'xXyYzZ',ROU);B.bloc(r,a,b_,3.35,4.2,-.24,-.1);[FA._bo(B,r,a+.3+k*.95,a+1.05+k*.95,3.55,4.0,-.11,-.085,FA.CLAIR if 0 else PE,'xXyYZ',CREM) for k in range(4)];raies(B,r,a+.17,b_-.17,3.36,.14,-.095)
            FA.lanterne_mur(B,r,b_+.6 if i<2 else b_+.7,3.1,1.1,7.)
        FA._bo(B,r,10.7,15.7,4.58,5.4,-.02,.13,PE,'xXyYzZ',ROU);lettre(B,r,'pomp',13.2,4.99,4.0,.14)
    else: [B.face(r,[(a,.1,.02),(b_,.1,.02),(b_,4.2,.02),(a,4.2,.02)],PE,ROU) for a,b_ in bay]
    T=[(8.6,9.8,.10,2.4)];r,_=FA.facade(B,(-X,-Y),(X,-Y),Z,st,['FFmFFF','ffffffff'],troue=T,g=81,**kw,soub=0);huis(B,r,*T[0],ROU);soubas(B,r,22,.8,T,PIE);FA.descente(B,r,.4,.1,7.6)
    FA.facade(B,(X,-Y),(X,Y),Z,st,['ffff','ffff'],g=82,**kw);r,_=FA.facade(B,(-X,Y),(-X,-Y),Z,st,['fmmf','fmmf'],g=83,**kw)
    toit2p(B,(-X,X,-Y,Y),8.2,3.9,.8,num=84);r,_=FA.repere((X,Y),(-X,Y));FA.pignon_facade(B,r.a(8.8,0,0),8.8,8.2,{**st,'bois':CREM},3.3,4)
    # the tower where the hoses dry
    x0,x1,y0,y1=-15.2,-11.,-1.,3.2;Zt=[.10,4.9,8.2,11.6];s2={**st,'bandeau':(1,2)}
    for i,(c,(p,q)) in enumerate(cotes((x0,x1,y0,y1)).items()):
        if c=='E': r,L=mur_p(B,p,q,8.2,11.6,BRI,(),.24,None);continue
        FA.facade(B,p,q,Zt,s2,['m','f','f'],g=86+i,cor=False)
    bx(B,SOL,x0-.15,x1+.15,y0-.15,y1+.15,11.6,11.85,PIE,'xXyYzZ',0,True);[bx(B,SOL,u-.28,u+.28,v-.28,v+.28,11.85,14.2,BRI,'xXyY',0,True) for u in(x0+.28,x1-.28) for v in(y0+.28,y1-.28)];bx(B,SOL,x0-.12,x1+.12,y0-.12,y1+.12,14.2,14.45,PIE,'xXyYzZ');hip(B,(x0,x1,y0,y1),14.5,2.3,.6)
    if B.loin: return
    B.garde([(x0+.15,y0+.15,11.85),(x1-.15,y0+.15,11.85),(x1-.15,y1-.15,11.85),(x0+.15,y1-.15,11.85),(x0+.15,y0+.15,11.85)],.95,CREM);xc,yc=(x0+x1)/2,(y0+y1)/2;B.tour((xc,yc,11.85),[(.3,0),(.3,.9),(.55,1.0),(.6,1.25),(.35,1.55),(0,1.6)],PE,12,ROU)
    i=(-X+.24,X-.24,-Y+.24,Y-.24);dalle_poly(B,rect(*i),.13,.22,(),m='ind_tf_sol',mb=BB);dalle_poly(B,rect(*i),4.9,.24,[tr],m=PQ_,mb=PLAF);dalle_poly(B,rect(*i),8.2,.2,(),m=BB,mb=PLAF)
    cloison(B,(5.8,-6.26),(5.8,6.26),.13,4.66,ENDUIT,(2.,9.),1);B.escalier((9.85,4.9,.13),(0,-1),6.7,4.77,1.5,ROU,SOMBRE);B.garde([(9.05,-1.8,4.9),(9.05,1.6,4.9),(10.7,1.6,4.9)],1.02,ROU);cloison(B,(5.8,6.26),(5.8,-6.26),4.9,8.,CR['jaune'],(5.4,),2);cloison(B,(-3.,-6.26),(-3.,6.26),4.9,8.,ENDUIT,(5.4,),3)
    [trait(B,x-.07,x+.07,-5,6.2,.137,JAUNE) for x in(-3.8,1.7)];[lampe(B,x,y,4.66) for x in(-8,-2,3.2,8.3) for y in(-3.5,3)];[lampe(B,x,y,8.) for x in(-7,1.4,8.4) for y in(-3,3)];plinthe(B,*i,4.9);B.dedans+=[(-X,-Y,X,Y,0.,4.7),(-X,-Y,X,Y,4.9,8.)]
# ---------------------------------------------------------------- 7. l'atelier en dents de scie (facade : -y)
def atelier(B):
    X,Y,h,s=12.,7.5,4.7,2.7;Z=[.10,h];st=S_('rouge',bandeau=(),bois=CREM);kw=dict(mi=ENDUIT,ferme={0},cor=False,soub=0)
    G=dict(S=((-X,-Y),(X,-Y),'FFmmFFmF',[(6.9,11.1,.10,3.9),(18.9,20.1,.10,2.4)]),E=((X,-Y),(X,Y),'FFF',[]),N=((X,Y),(-X,Y),'FFFFmFFF',[(12.9,14.1,.10,2.4)]),W=((-X,Y),(-X,-Y),'FmF',[(5.4,9.6,.10,3.9)]))
    for i,(c,(p,q,pl,T)) in enumerate(G.items()):
        r,_=FA.facade(B,p,q,Z,st,[pl],troue=T,g=90+i,**kw);L=math.dist(p,q);soubas(B,r,L,.72,T);A=(6,12,18) if c in'SN' else (5,10);A=[a for a in A if not any(t[0]-.4<a<t[1]+.4 for t in T)];pilastres(B,r,[.35,*A,L-.35],h)
        if c in'SW': vantaux(B,r,T[0][0],T[0][1],.10,3.8,2.3,1);B.loin or FA._bo(B,r,T[0][0]-.25,T[0][1]+.25,3.95,4.62,-.02,.12,PE,'xXyYzZ',VE_);lettre(B,r,'atel',(T[0][0]+T[0][1])/2,4.29,2.9,.13)
        if c=='S': huis(B,r,*T[1]);FA.coffret(B,r,17.4)
        if c=='N': huis(B,r,*T[0]);FA.grille(B,r,16.,3.3)
        if c in'SN':
            for k in range(4):
                a,b_=(6*k,6*k+6) if c=='S' else (24-6*k-6,24-6*k);Q=[(a,h),(b_,h),(a if c=='S' else b_,h+s)];B.face(r,Q,BRI);B.bute([r.p(*v) for v in Q]);B.loin or (B.face(r,[(u,v,-.24) for u,v in Q[::-1]],ENDUIT),FA._bo(B,r,(a+b_)/2-.35+(-1.3 if c=='S' else 1.3),(a+b_)/2+.35+(-1.3 if c=='S' else 1.3),h+.35,h+.95,-.02,.05,PE,'xXyYZ',CREM))
    for k in range(4):
        x=-X+6*k;pan(B,(x+6.05,-Y-.5,h+.06),(x+6.05,Y+.5,h+.06),(x-.3,-Y-.5,h+s+.14));r,L=FA.repere((x,Y),(x,-Y));B.boite(r,0,L,h-.05,h+.42,-.12,0,PE,'yYzZ',CREM);B.boite(r,0,L,h+s-.2,h+s+.05,-.12,.02,PE,'yYzZ',CREM);[verr(B,r,q,95+k,p=None,plein=True) for q in((.15,4.95,h+.42,h+s-.2),(5.1,9.9,h+.42,h+s-.2),(10.05,14.85,h+.42,h+s-.2))]
        B.loin or bx(B,SOL,x+5.75,x+6.1,-Y-.4,Y+.4,h-.12,h+.05,PE,'xXyYzZ',ACI)
    B.tour((9.,Y+1.5,0),[(1.15,0),(1.15,1.3),(1.0,1.4),(.72,13.6),(.92,13.75),(.92,14.3),(.7,14.35)],BRI,14);B.tour((9.,Y+1.5,14.3),[(.7,0),(.5,.02),(.5,-1.)],'ind_noir',10);bx(B,SOL,8.1,9.9,Y+.6,Y+2.4,0,14.,BRI,'',0,True);B.loin or [B.tour((9.,Y+1.5,z),[(a,0),(a,.1)],PE,14,t) for z,a,t in((5.,.96,ACI),(9.,.86,ACI),(12.,.8,ROU),(12.5,.79,BLA),(13.,.78,ROU))]
    if B.loin: return
    dalle_poly(B,rect(-X+.2,X-.2,-Y+.1,Y-.2),.13,.2,(),m='ind_tf_sol',mb=BB)
    for x in(-6.,0.,6.): [bx(B,SOL,x-.13,x+.13,y-.13,y+.13,.1,h-.1,PE,'xXyY',VE_,True) for y in(-3.6,3.6)];B.barre((x,-Y+.2,h-.22),(x,Y-.2,h-.22),Z3,.16,.3,PE,VE_,False)
    for k in range(4): [B.barre((-X+6*k+.1,y,h+s-.25),(-X+6*k+5.8,y,h-.12),Z3,.09,.16,PE,VE_,False) for y in(-3.6,0.,3.6)]
    cloison(B,(7.4,Y-.24),(7.4,-Y+.24),.13,4.5,CR['jaune'],(8.6,),1);[halo(B,x,y,4.3) for x in(-9,-3,3) for y in(-3.6,3.6)];[lampe(B,9.6,y,4.4) for y in(-4,3)];[trait(B,-11,6.8,y-.06,y+.06,.137,JAUNE) for y in(-2.2,2.2)];B.dedans.append((-X,-Y,X,Y,0.,h))
# ---------------------------------------------------------------- 8. l'aeroclub en bois (facade : -y)
def aeroclub(B):
    X,Y=8.,4.5;zf=.5;Z=[zf,3.9];st=dict(ST['rouge'],mur=W_,pierre=PE,bois=VE_,linteau='plat',carreaux=2,bandeau=(),chaine=False);kw=dict(mi=ENDUIT,ferme={0},cor=False,soub=0,bas=0.)
    G=dict(S=((-X,-Y),(X,-Y),'FFmFF',[(7.1,8.9,zf,zf+2.4)]),E=((X,-Y),(X,Y),'fmf',[(4.,5.,zf,zf+2.3)]),N=((X,Y),(-X,Y),'FFFF',[]),W=((-X,Y),(-X,-Y),'fmf',[]))
    for i,(c,(p,q,pl,T)) in enumerate(G.items()):
        r,_=FA.facade(B,p,q,Z,st,[pl],troue=T,g=100+i,**kw);L=math.dist(p,q);T and huis(B,r,*T[0]);B.loin or [FA._bo(B,r,a-.09,a+.09,zf,3.9,-.02,.06,PE,'xXyYZ',CREM) for a in(.09,L-.09)]
    bx(B,SOL,-X-.12,X+.12,-Y-.12,Y+.12,-.6,zf,'ind_beton_use','xXyYZ',0,True);toit2p(B,(-X,X,-Y,Y),3.9,3.9,.75,mg=W_,num=104)
    [FA.lucarne(B,(x,-3.5),(0,-1),4.75,1.2,1.45,2.,{**st,'bois':CREM},(105,2),CREM) for x in(-4.,4.)]
    # the porch along the front, its steps
    dalle_poly(B,rect(-X,X,-7.6,-Y-.1),zf,.18,(),m=W_,mb=W_);bx(B,SOL,-X+.1,X-.1,-7.5,-Y,-.4,zf-.18,'ind_beton_use','xXy',0,True);pan(B,(-X-.4,-7.95,2.95),(X+.4,-7.95,2.95),(-X-.4,-Y+.02,3.85),ds=W_)
    for u in(-7.8,-4.7,-1.5,1.5,4.7,7.8): bx(B,SOL,u-.08,u+.08,-7.5,-7.34,zf,3.02,PE,'xXyY',CREM,True);B.pres and [B.barre((u+s*.08,-7.42,2.45),(u+s*.62,-7.42,2.95),(0,1,0),.07,.07,PE,CREM,False) for s in(-1,1)]
    B.loin or (B.barre((-8.1,-7.42,3.02),(8.1,-7.42,3.02),Z3,.12,.18,PE,CREM,False),[B.garde([(a,-7.42,zf),(b_,-7.42,zf)],.95,CREM) for a,b_ in((-7.8,-1.5),(1.5,7.8))],[B.garde([(s*7.8,-7.42,zf),(s*7.8,-Y-.1,zf)],.95,CREM) for s in(-1,1)]);[bx(B,SOL,-1.4,1.4,-7.6-.34*(3-k),-7.5,-.2,zf*k/3-.02,BET,'xXyYZ',0,True) for k in(1,2)]
    r=R((0,-7.97,0),(1,0,0),Z3);B.loin or (FA._bo(B,r,-2.1,2.1,3.05,3.9,-.05,.03,PE,'xXyYzZ',VE_));lettre(B,r,'club',0,3.48,3.9,.05)
    bx(B,SOL,-9.2,-X,-1.2,1.2,0,2.4,BRI,'xXyY',0,True);bx(B,SOL,-8.9,-X,-.65,.65,2.4,9.1,BRI,'xXyY',0,True);bx(B,SOL,-9.0,-X+.1,-.75,.75,9.1,9.28,PIE,'xXyYzZ');bx(B,SOL,-9.28,-X,-1.28,1.28,2.4,2.55,PIE,'xXyYZ');B.pres and [B.tour((-8.45,v,9.28),[(.15,0),(.13,.45),(.16,.48),(.11,.5)],PE,8,FA.T_BRUN) for v in(-.32,.32)]
    if B.loin: return
    dalle_poly(B,rect(-X+.24,X-.24,-Y+.24,Y-.24),zf+.02,.1,(),m=PQ_,mb=BB);dalle_poly(B,rect(-X+.24,X-.24,-Y+.24,Y-.24),3.9,.14,(),m=BB,mb=PLAF);cloison(B,(2.6,-Y+.24),(2.6,Y-.24),zf,3.76,CR['jaune'],(5.2,),1);[lampe(B,x,0,3.76) for x in(-5,-.8,5.4)];[lampe(B,x,-6.1,3.2,1.2) for x in(-5,0,5)];plinthe(B,-X+.24,X-.24,-Y+.24,Y-.24,zf+.02);B.dedans.append((-X,-Y,X,Y,zf-.1,3.8))
# ---------------------------------------------------------------- le sol : piste, voie, aire, rue, parvis et leurs marques
def sol(B):
    sys.path.insert(0,D+'pylib');import shapely as sh
    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);pi=bo(PL.PISTE);ta=sh.union_all([bo(PL.TAXI)]+[sh.box(u-5,PL.PISTE[3]-.5,u+5,PL.TAXI[2]+.5) for u in PL.BRETELLES]).union(pi).buffer(5).buffer(-5);ru=sh.union_all([sh.LineString(PL.RUE).buffer(PL.RUE_L,cap_style='flat',join_style='round'),bo(PL.PARVIS)]).buffer(3).buffer(-3);ai=sh.union_all([bo(PL.AIRE),bo(PL.PORTAIL)]).buffer(2).buffer(-2).difference(ru).difference(ta);tr=sh.box(43,31.5,88,34.4);ru=ru.difference(tr);pad=sh.box(120.5,14.9,139.5,16.4)
    p=5. if B.pres else 10. if B.moyen else 40.;al=lambda P:(lambda c:abs(sum(c[i][0]*c[i+1][1]-c[i+1][0]*c[i][1] for i in range(len(c)-1)))/2)(P)
    for G,m,z in((ta,BIT,0.),(ru,BIT,.0),(ai,'ind_tf_sol',.01),(tr,DL,.12),(pad,DL,.02)):
        x0,y0,x1,y1=G.bounds
        for u in np.arange(math.floor(x0/p)*p,x1,p):
            for v in np.arange(math.floor(y0/p)*p,y1,p):
                for g in sh.get_parts(G.intersection(sh.box(u,v,u+p,v+p))):
                    if g.geom_type!='Polygon' or g.area<.01: continue
                    for t in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else [q for q in sh.get_parts(sh.constrained_delaunay_triangles(g))]): t=sh.geometry.polygon.orient(t);quad(B,[(*c,z) for c in list(t.exterior.coords)[:-1]],Z3,m,bute=True)
        if not B.loin:
            for g in sh.get_parts(G):
                c=list(sh.geometry.polygon.orient(g).exterior.coords)
                for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a,z-.4),(*b_,z-.4),(*b_,z),(*a,z)],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),BB)
    if not B.loin:
        rg=np.random.default_rng(4);tout=sh.union_all([ta,ru,ai]).buffer(.05).buffer(-.05);bat=sh.union_all([sh.Polygon([(b_['u']+x*math.cos(math.radians(b_['a']))-y*math.sin(math.radians(b_['a'])),b_['v']+x*math.sin(math.radians(b_['a']))+y*math.cos(math.radians(b_['a']))) for x,y in b_['P']]) for b_ in PL.BAT.values()]).buffer(1.2)
        for g in sh.get_parts(tout.boundary.difference(sh.union_all([tr,pad,bat]).buffer(.4))):
            n=int(g.length/(.55 if B.pres else 1.4));w_=np.convolve(rg.random(n+9),np.ones(5)/5,'valid')[:n] if n>8 else []
            T_=[g.interpolate(i*g.length/n).buffer(max(.04,(w-.36)*2.6)*(1. if B.pres else 1.2),quad_segs=2) for i,w in enumerate(w_) if w>.40]
            for q in sh.get_parts(sh.union_all(T_).intersection(tout).simplify(.05)) if T_ else []:
                if q.geom_type!='Polygon' or q.area<.02: continue
                for s in sh.get_parts(sh.constrained_delaunay_triangles(q)): s=sh.geometry.polygon.orient(s);quad(B,[(*c,.03) for c in list(s.exterior.coords)[:-1]],Z3,'ind_herbe2')
    if B.loin: return
    u0,u1,v0,v1=PL.PISTE;vc=(v0+v1)/2;T=lambda a,b_,c,d,t=BLA,z=.014:trait(B,a,b_,c,d,z,t)
    [T(u0+1,u1-1,v,v+.35) for v in(v0+.7,v1-1.05)];[T(u,u+9,vc-.22,vc+.22) for u in np.arange(u0+38,u1-44,15)];[T(e,e+11,vc+k*2.1-.6,vc+k*2.1+.6) for e in(u0+3,u1-14) for k in(-4,-3,-2,-1,1,2,3,4)]
    for k,x,a in(('p09',u0+24,-90),('p27',u1-24,90)): lettre(B,sols(x,vc,0,a),k,0,0,9.,.016)
    [T(x-7,x+7,vc+s*5.-.9,vc+s*5.+.9) for x in(u0+46,u1-46) for s in(-1,1)];vt=(PL.TAXI[2]+PL.TAXI[3])/2;T(PL.TAXI[0]+2,PL.TAXI[1]-2,vt-.1,vt+.1,JAUNE)
    for u in PL.BRETELLES: T(u-.1,u+.1,v1-4,vt,JAUNE);[T(u-4.8,u+4.8,v,v+.18,JAUNE) for v in(v1+3.2,v1+3.6)]
    a0,a1,b0,b1=PL.AIRE;T(a0+1,a1-1,b0+1.4,b0+1.55,JAUNE,.026);[T(u-6.4,u+6.4,b1-1.6,b1-1.42,ROU,.026) for u in(-76.,8.5,-35.)]
    for u,v in PL.POSTES: T(u-.1,u+.1,vt,v+2,JAUNE,.026);T(u-3.,u+3.,v+1.9,v+2.1,JAUNE,.026);T(u-.8,u+.8,v-.1,v+.1,JAUNE,.026);[T(u+s*6.4-.06,u+s*6.4+.06,b0+2,b1-4,BLA,.026) for s in(-1,1)]
    p0,p1,q0,q1=PL.PARVIS;[T(x-.06,x+.06,q1-7.2,q1-2.2,BLA,.016) for x in np.arange(p0+2,p0+2+2.7*7,2.7)];[T(x,x+2.,49.95,50.05,BLA,.016) for x in np.arange(-116,116,5.)]
    B.loin or [quad(B,[],Z3,DL) for _ in()]
def herbe(B): quad(B,[(-200,-130,-.012),(200,-130,-.012),(200,130,-.012),(-200,130,-.012)],Z3,'ind_herbe2')
_coul=base.couleurs;CLAIRS={CRB,BRI,ENDUIT,PLAF,W_,'ind_tf_bois',*CR.values()}
def claire(B,*a):
    """29 dec. : channels are damp, streaks, shade (1 = dark), tint. The corners of the windows sit inside the lintels and came out black: on every ind_im_* wall and light material the shade is capped, damp and streaks almost gone"""
    K,C=_coul(B,*a)
    for k,c in C.items():
        if k[1] in CLAIRS or k[1].startswith('ind_im_') or k[1]==PE:
            A,E_=c if isinstance(c,(tuple,list)) else (c,None)
            if A is not None: A[...,0]*=.30;A[...,1]*=.15;A[...,2]=np.minimum(A[...,2]*.5,.16)
            if E_ is not None:
                for i in range(3): q=np.median(E_[...,i]);E_[...,i]=np.clip(E_[...,i],q*.6,max(q*2.2,.25*float(E_[...,i].max())))
    return K,C
base.couleurs=claire
def rentre(f):
    """the 'inside' boxes stop 40 cm before the walls: else the outside of the walls is baked black"""
    def g(B): f(B);B.dedans=[(a+.4,b_+.4,c-.4,d-.4,e,h) for a,b_,c,d,e,h in B.dedans]
    return g
TOUS=dict(hangar=hangar,hangar2=hangar2,hangar3=hangar3,tour=tour,aerogare=aerogare,pompiers=pompiers,atelier=atelier,aeroclub=aeroclub,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'herbe']:
        try: P_=Paquet();fab(P_,'entrepot_vd_'+n,rentre(TOUS.get(n,herbe)),8);P_.ecrit(D+('pret/' if n!='herbe' else 'essai/')+'entrepot_vd_'+n,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL})
        except Exception: print('RATE',n,traceback.format_exc()[-700:])
