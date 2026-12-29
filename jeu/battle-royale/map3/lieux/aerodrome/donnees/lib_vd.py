"""lib_vd.py : les outils de l'aerodrome, au-dessus de ceux du centre-ville (lib0_vd.py)."""
from lib0_vd import *
from lib0_vd import _v
from base27 import marches,banc
SM,FA,BT='ind_signes_vd','ind_gm_faience',0
_v(SM,'x',1.);MATV[SM]['couleur']='vd_signes_col.webp';base.SANS=tuple(base.SANS)+(SM,)
ACI='ind_gm_acier'
for m,n,k in((FA,'faience',1.6),(ACI,'acier',.9)): MATV[m]=dict(couleur='gm_%s_col.webp'%n,relief='gm_%s_nor.webp'%n,rugosite_metal='gm_%s_arm.webp'%n,rugosite=.9,metal=0.,verre=False);COTE[m]=k
S8=('tour','aeroclub','pompiers','pilotes','meteo','ecole','magasin','fret','moteurs','radar','arrivees','embarq','bar','carburant','ateliers','soufflerie')
CG={'gare':(0,0,1024,128),'nom':(0,0,1024,128),**{s:(i%4*256,128+i//4*62,256,60) for i,s in enumerate(S8)},**{'p%d'%i:(i*170+2,376,165,236) for i in range(6)},'n09':(0,616,160,200),'n27':(164,616,160,200),'cocarde':(328,616,120,120),'ta':(452,616,120,120),'tb':(576,616,120,120),'danger':(700,616,120,120),'usure':(824,616,196,200),'raies':(328,740,490,76),**{'im%d'%i:(i*256,824,254,56) for i in range(4)},'departs':(512,884,506,136),'carte':(0,884,250,136),'horloge':(256,884,136,136)}
def sn(B,r,k,x,y,w,h=None,dz=.012):
    a,b_,cw,ch=CG[k];h=h or w*ch/cw
    if B.loin and w*h<2.5 or B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SM,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def plaque(B,r,k,x,y,w,t=VERT,dz=.0,e=.08):
    """a sign on its board"""
    h=w*CG[k][3]/CG[k][2];B.loin or B.boite(r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,dz,dz+e,PE,"xXyYZ",t);sn(B,r,k,x,y,w,None,dz+e+.012)
def horloge(B,r,x,y,d_,dz=0.):
    n=20 if B.pres else 10;o=r.a(x,y,dz);P=[(d_/2*1.12*math.cos(2*math.pi*i/n),d_/2*1.12*math.sin(2*math.pi*i/n)) for i in range(n)];B.tube([o.p(0,0,0),o.p(0,0,.16)],d_/2*1.12,PE,n,VERT,True);sn(B,o,'horloge',0,0,d_,None,.175)
def arc_(l,f,n):
    """points of a flat arch of half span l and rise f"""
    R_=(l*l+f*f)/2/f;a=math.asin(l/R_);return [(R_*math.sin(-a+2*a*i/n),R_*math.cos(-a+2*a*i/n)-R_+f) for i in range(n+1)]
def fr(x,y,a=0.): return repere((x,y),(x+math.cos(math.radians(a)),y+math.sin(math.radians(a))))[0]
def feuille(B,P,n,m,t=0,bute=True,dos=None,e=.03):
    """a thin sheet with two sides"""
    n=np.array(n,float);n/=np.linalg.norm(n);quad(B,P,n,m,t,bute=bute);quad(B,[tuple(np.array(p,float)-n*e) for p in P],-n,dos if isinstance(dos,str) else m,dos if isinstance(dos,(int,np.integer)) else t)

def roue(B,x,y,r_=.34,l=.2,jambe=None,z=None):
    """a black tyre standing on the ground, its grey hub, its leg up to jambe=(x,y,z)"""
    n=16 if B.pres else 8;z=r_/math.cos(math.pi/n) if z is None else z;B.tube([(x,y-l/2,z),(x,y+l/2,z)],r_,PE,n,NOIR,True);B.loin or B.tube([(x,y-l/2-.012,z),(x,y+l/2+.012,z)],r_*.5,PE,10 if B.pres else 6,BL_,True)
    if jambe: B.tube([(x,y+(l/2+.05 if jambe[1]>=y else -l/2-.05) if abs(jambe[1]-y)>.01 else y,z),jambe],max(.045,r_*.16),PE,6 if B.pres else 4,GRIS)
def coque(B,ST_,n,coul,trous=(),ep=0.,ti=CREME,bute=True,m=None,fond=(1,1)):
    """a hull: stations (x, half width, half height, z of the axis); coul(i,j) colour of a panel; trous: panels left open {(i,j)}; ep: a skin inside too"""
    n=n if B.pres else max(8,n//2);k=2 if n!=0 and not B.pres else 1;A=[2*math.pi*(j+.5)/n for j in range(n+1)];p=lambda s,a,e=0.:V3(s[0],math.sin(a)*(s[1]-e),s[3]-math.cos(a)*(s[2]-e));no=lambda s,a:V3(0,math.sin(a)*s[2],-math.cos(a)*s[1])/max(1e-6,math.hypot(math.sin(a)*s[2],math.cos(a)*s[1]))
    for i,(s,t) in enumerate(zip(ST_,ST_[1:])):
        pe=(s[1]-t[1]+s[2]-t[2])/2/max(.01,t[0]-s[0])
        for j in range(n):
            if (i,j*k) in trous: continue
            Q=np.array([p(s,A[j]),p(t,A[j]),p(t,A[j+1]),p(s,A[j+1])]);N=[no(q,a)+V3(pe,0,0) for q,a in((s,A[j]),(t,A[j]),(t,A[j+1]),(s,A[j+1]))];N=[v/np.linalg.norm(v) for v in N];U=np.array([(q[0],a*s[1]) for q,a in zip(Q,(A[j],A[j],A[j+1],A[j+1]))])*.5;X=[(0,1,2),(0,2,3)] if np.cross(Q[1]-Q[0],Q[2]-Q[0])@N[0]>0 else [(0,2,1),(0,3,2)];B.tri(m or PE,Q,N,U,coul(i,j*k),X)
            if ep: Q2=np.array([p(s,A[j],ep),p(t,A[j],ep),p(t,A[j+1],ep),p(s,A[j+1],ep)]);B.tri(PE,Q2,[-v for v in N],U,ti,[x[::-1] for x in X])
            if bute and not B.loin: B.bute([tuple(q) for q in (Q if X[0]==(0,1,2) else Q[::-1])]);ep and B.bute([tuple(q) for q in (Q2[::-1] if X[0]==(0,1,2) else Q2)])
    for s,d,f in((ST_[0],-1,fond[0]),(ST_[-1],1,fond[1])):
        if f and s[1]>.03: Q=[tuple(p(s,a)) for a in A[:-1]];[quad(B,[Q[0],Q[j],Q[j+1]],(d,0,0),PE,coul(0 if d<0 else len(ST_)-2,n*k//2)) for j in range(1,n-1)]
        elif ep: [quad(B,[tuple(p(s,A[j])),tuple(p(s,A[j+1])),tuple(p(s,A[j+1],ep)),tuple(p(s,A[j],ep))],(d,0,0),PE,GRIS) for j in range(n) if (0 if d<0 else len(ST_)-2,j*k) not in trous]
def voilure(B,p,q,c0,c1,e0,e1,t,up=(0,0,1),bout=None,bute=True,g=.32):
    """a wing from p (leading edge at the root) to q (at the tip); chords backwards (-x)"""
    up=V3(*up)/np.linalg.norm(up);p,q=V3(*p),V3(*q);S_=lambda o,c,e:[o,o+V3(-c*g*.4,0,0)+up*e*.42,o+V3(-c*g,0,0)+up*e*.5,o+V3(-c,0,0)+up*.012,o+V3(-c,0,0)-up*.012,o+V3(-c*g,0,0)-up*e*.5];K=[0,1] if bout is None or B.loin else [0,.82,1];L=[S_(p+(q-p)*k,c0+(c1-c0)*k,e0+(e1-e0)*k) for k in K]
    for a,(A_,B_) in enumerate(zip(L,L[1:])):
        t_=bout if bout is not None and a==len(L)-2 and len(L)>2 else t
        for i in range(6):
            Q=[A_[i],B_[i],B_[(i+1)%6],A_[(i+1)%6]];N=np.cross(Q[1]-Q[0],Q[3]-Q[0]);w=np.mean(Q,0)-np.mean(np.concatenate([A_,B_]),0);N=N if N@w>0 else -N;np.linalg.norm(N)>1e-7 and quad(B,[tuple(v) for v in Q],tuple(N),PE,t_)
    e=(q-p)/np.linalg.norm(q-p);quad(B,[tuple(v) for v in L[-1]],tuple(e),PE,bout if bout is not None else t)
    if bute and not B.loin: a,b_=L[0],L[-1];B.bute([tuple(a[0]),tuple(b_[0]),tuple(b_[3]),tuple(a[3])]);B.bute([tuple(a[3]),tuple(b_[3]),tuple(b_[0]),tuple(a[0])])
def helice(B,x,y,z,r_=1.1,n=3,t=SOMBRE,a0=.4,cone=ROUGE):
    B.tour((x,y,z),[(.001,.0)],PE,4,t) if 0 else None;k=10 if B.pres else 6;B.tube([(x-.12,y,z),(x+.08,y,z)],.17,PE,k,cone,True);B.loin or B.tube([(x+.08,y,z),(x+.24,y,z)],.10,PE,k,cone,True)
    for i in range(n): a=a0+2*math.pi*i/n;c,s=math.cos(a),math.sin(a);u=V3(0,c,s);w=V3(.35,-s*.9,c*.9);o=V3(x,y,z);Q=[o+u*.12-w*.06,o+u*r_*.6-w*.11,o+u*r_-w*.05,o+u*r_+w*.05,o+u*r_*.6+w*.11,o+u*.12+w*.06];feuille(B,[tuple(v) for v in Q],tuple(np.cross(u,w)),PE,t,False,None,.02)
def cockpit(B,x0,x1,z,w,h,t=GRIS):
    """a small canopy of glass with its frame"""
    n=8 if B.pres else 4;X=[x0,x0+(x1-x0)*.25,x0+(x1-x0)*.65,x1];K=[.12,1.,.95,.05];f=lambda i,a:(X[i],math.cos(a)*w*(.55+.45*K[i]),z+math.sin(a)*h*K[i]);A=[math.pi*j/n for j in range(n+1)]
    for i in range(3): [quad(B,[f(i,A[j]),f(i+1,A[j]),f(i+1,A[j+1]),f(i,A[j+1])],(0,math.cos((A[j]+A[j+1])/2),math.sin((A[j]+A[j+1])/2)+.05),VE) for j in range(n)]
    B.pres and [B.tube([f(i,a) for a in A],.022,PE,4,t) for i in(1,2)];B.bloc(SOL,x0+.1,x1-.1,-w*.8,w*.8,z,z+h*.85)

LI='ind_vd_lisse';MATV[LI]=dict(couleur='vd_lisse_col.webp',rugosite=.9,metal=0.,verre=False);COTE[LI]=3.
def cage(B,T,y0,z,zt,toit=False):
    """a closed stair well: full walls on both sides and at the back, a wall between the two flights, one framed opening per floor in front (y0)"""
    x0,x1,y1=T[0],T[1],T[3];e=.14;xm=(x0+x1)/2;h=min(z+2.3,zt-.1)
    for a,b_,c,d in((x0-e,x0,y0-.02,y1+e),(x1,x1+e,y0-.02,y1+e),(x0,x1,y1,y1+e),(xm-.075,xm+.075,y0-.02,y1-1.44)): B.boite(SOL,a,b_,c,d,z,zt,LI,"xXyY"+("Z" if toit else ""));B.bloc(SOL,a,b_,c,d,z,zt,"xXyYZ")
    B.boite(SOL,x0,x1,y0-.02,y0+.12,h,zt,LI,"yYz");B.bloc(SOL,x0,x1,y0-.02,y0+.12,h,zt,"yYz")
    if not B.loin: [B.boite(SOL,a,b_,y0-.07,y0+.14,z,h+.12,PE,"xXyYZ",BLEU) for a,b_ in((x0-.1,x0+.05),(x1-.05,x1+.1),(xm-.11,xm+.11))];B.boite(SOL,x0-.1,x1+.1,y0-.07,y0+.14,h,h+.12,PE,"xXyYzZ",BLEU)
    if toit: B.boite(SOL,x0-.4,x1+.4,y0-.5,y1+.4,zt,zt+.16,BB,"xXyYzZ");B.bloc(SOL,x0-.4,x1+.4,y0-.5,y1+.4,zt,zt+.16)
def volees(B,x0,x1,y0,ym,yn,zk,h,w=1.45,m=BB):
    """two flights and their landing in a closed well; a hand rail held by the side walls, one bracket every metre"""
    w=1.62;T=(x0-.9,x1+.9,y0,yn);marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);dalle_poly(B,rect(T[0],T[1],ym,yn),zk+h/2,.2,(),m,LI);marches(B,(x1,ym,zk+h/2),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2);cage(B,T,y0,zk,zk+h-.02)
    if B.loin: return
    zm=zk+h/2;P=[(T[0]+.09,y0+.15,zk+.95),(T[0]+.09,ym,zm+.95),(T[0]+.09,yn-.09,zm+.95),(T[1]-.09,yn-.09,zm+.95),(T[1]-.09,ym,zm+.95),(T[1]-.09,y0+.15,zk+h+.95)];B.tube(P,.026,PE,6,ORANGE)
    if B.pres:
        for a,b_ in zip(P,P[1:]):
            n=max(1,round(math.dist(a,b_)))
            for i in range(n+1): q=[a[k]+(b_[k]-a[k])*i/n for k in range(3)];dx=-.09 if q[0]<T[0]+.2 else .09 if q[0]>T[1]-.2 else 0;B.tube([tuple(q),(q[0]+dx,q[1]+(0 if dx else .09),q[2]-.07)],.013,PE,4,GRIS)
