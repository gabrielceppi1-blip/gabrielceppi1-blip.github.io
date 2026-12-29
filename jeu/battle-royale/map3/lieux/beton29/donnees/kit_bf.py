"""Le kit neuf du chantier BETON-FRAIS : matieres, outils, petits objets, engins. x est, y nord, z haut ; chaque objet pose sur z=0.  py.sh kit_bf.py [vite] [noms…] -> pret/bf_kit.json/.bin (ou bf_essai si des noms sont donnes)"""
import sys,os,math,random,json
import numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';sys.path.insert(0,D+'donnees')
import kit31
from kit31 import *
from objets import table,chaise,casiers,sacs
import base
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/'
BB,BL,AG,PY,TR,SA_,BA,SB='ind_bf_banche','ind_bf_bloc','ind_bf_argile','ind_bf_ply','ind_bf_terre','ind_bf_sable','ind_bf_bache','ind_signes_bf'
MATB={};BLANC=20;KA=19
def _b(n,c,k,fil=None,plein=True):
    MATB[n]=dict(couleur='bf_%s_col.webp'%c,**(dict(relief='bf_%s_nor.webp'%c,rugosite_metal='bf_%s_arm.webp'%c) if plein else {}),rugosite=.9,metal=0.,verre=False);COTE[n]=k
    if fil: FIL[n]=fil
_b(BB,'banche',3.);_b(BL,'bloc',2.);_b(AG,'argile',2.);_b(PY,'ply',2.2,'v');_b(TR,'terre',2.6);_b(SA_,'sable',2.);_b(BA,'bache',2.4);_b(SB,'signes',1.,None,False)
SOB='ind_bf_sol';_b(SOB,'banche',3.);MATB[SOB]['couleur']='bf_sol_col.webp'      # dessus des dalles : beton poussiereux, plus chaud, pour ne pas bleuir a l'ombre
kit31.SG=SB;SG=SB;base.SANS=tuple(base.SANS)+(SB,);NEUVES.update({'ind_beton':BB,'ind_planches':WC,'ind_poutre':WC,'ind_brique':MQ,'ind_enduit':SA_,'kit_pierre_taille':BB,'ind_pierre':BB,'ind_moellon':BB,'ind_beton_use':BL})
ENG=('pelle','pelle_roues','bull','benne_jaune','benne_verte','toupie','grue_mobile','betonniere','rouleau')
for e in ENG: _b('ind_bf_'+e,e,1.,None,False)
def garde(s,P,h=1.05,t=JAUNE,z=None,bute=True,pas=1.9,plinthe=True):
    """a rail of tubes: two bars stop people, bullets go through between them"""
    P=[V3(*p) for p in P];up=V3(0,0,h)
    for a,b_ in zip(P[:-1],P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        if bute: s.bute_barre(a+up,b_+up,.03);s.bute_barre(a+up*.52,b_+up*.52,.03)
        if s.loin: continue
        s.tube([a+up,b_+up],.026,PE,6,t);s.pres and s.tube([a+up*.52,b_+up*.52],.02,PE,5,t);k=max(1,round(L/pas))
        if s.pres: [s.tube([a+(b_-a)*i/k,a+(b_-a)*i/k+up],.022,PE,5,t) for i in range(k+1)]
        if plinthe and s.pres and abs(b_[2]-a[2])<.05: s.barre(a+V3(0,0,.08),b_+V3(0,0,.08),(0,0,1),.02,.15,WC,0,False)
Kit.garde=garde
def pose(B,f,x,y,z=0.,a=0,mur=True):
    q=Kit(int(abs(x*7+y*13+z*3))+1,B.loin,B.moyen);f(q);g=math.radians(a);c,s=math.cos(g),math.sin(g);M=np.array([[c,s,0],[-s,c,0],[0,0,1]])
    for k,v in q.T.items():
        for A in v: A=A.copy();A[...,:3]=A[...,:3]@M+V3(x,y,z);A[...,3:6]=A[...,3:6]@M;B.T.setdefault(k,[]).append(A)
    mur and B.col.extend([[V3(*(np.asarray(p)@M+V3(x,y,z))) for p in t] for t in q.col])
    B.lampes+=[(*(V3(*l[:3])@M+V3(x,y,z)),*l[3:]) for l in q.lampes]
def net(q): return [p for i,p in enumerate(q) if math.dist(p,q[i-1])>1e-3]
def dalle_poly(B,P,z,ep=.28,T=(),m=BB,mb=BB,pas=2.2,bute=True,sauf=()):
    """a slab of any convex outline (turning left), with rectangular holes (x0,x1,y0,y1); sauf: edges not drawn"""
    xs,ys=[p[0] for p in P],[p[1] for p in P];cl=lambda v,E:min(max(v,min(E)),max(E));X=sorted({min(xs),max(xs),*[round(cl(t[i],xs),4) for t in T for i in(0,1)]});Y=sorted({min(ys),max(ys),*[round(cl(t[i],ys),4) for t in T for i in(2,3)]});H=[]
    for i,p in enumerate(P): q=P[(i+1)%len(P)];dx,dy=q[0]-p[0],q[1]-p[1];H.append((dy,-dx,dy*p[0]-dx*p[1]))
    def gr(E,p):
        o=[E[0]]
        for a,b_ in zip(E,E[1:]): n=max(1,round((b_-a)/p));o+=[a+(b_-a)*i/n for i in range(1,n+1)]
        return o
    def cel(X,Y):
        for a,b_ in zip(X,X[1:]):
            for c,d in zip(Y,Y[1:]):
                if any(t[0]<(a+b_)/2<t[1] and t[2]<(c+d)/2<t[3] for t in T): continue
                q=[(a,c),(b_,c),(b_,d),(a,d)]
                for h in H: q=base.coupe(q,*h) if len(q)>2 else q
                q=net(q) if len(q)>2 else q
                if len(q)>2 and abs(sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(len(q))))>2e-3: yield q
    p=pas if B.pres else 6. if B.moyen else 99.
    for q in cel(gr(X,p),gr(Y,p)): quad(B,[(*k,z) for k in q],(0,0,1),SOB if m==BB else m)
    if ep:
        for q in cel(gr(X,p*1.5),gr(Y,p*1.5)): quad(B,[(*k,z-ep) for k in q],(0,0,-1),mb)
        for i,a in enumerate(P):
            if i in sauf: continue
            b_=P[(i+1)%len(P)];quad(B,[(*a,z-ep),(*b_,z-ep),(*b_,z),(*a,z)],(b_[1]-a[1],a[0]-b_[0],0),mb,bute=bute)
        for a,b_,c,d in T: [quad(B,[(*u,z-ep),(*v,z-ep),(*v,z),(*u,z)],n,mb,bute=bute) for u,v,n in(((a,c),(b_,c),(0,1,0)),((a,d),(b_,d),(0,-1,0)),((a,c),(a,d),(1,0,0)),((b_,c),(b_,d),(-1,0,0)))]
    if bute:
        for q in cel(X,Y): B.bute([(*k,z) for k in q]);ep and B.bute([(*k,z-ep) for k in q[::-1]])
rect=lambda a,b_,c,d:[(a,c),(b_,c),(b_,d),(a,d)]
def fers(B,x,y,z,h=.85,e=.13,n=2): B.pres and [B.tube([(x+i*e,y+j*e,z-.05),(x+i*e*1.02+.02*j,y+j*e*.97,z+h+.09*(i-j*.5))],.013,PE,4,BRUN) for i in np.linspace(-1,1,n) for j in np.linspace(-1,1,n)]
def pilier(B,x,y,z0,z1,w=.42,a=0,m=BB,fer=False):
    r=sols(x,y,0,a);B.boite(r,-w/2,w/2,-w/2,w/2,z0,z1,m,"xXyY"+("Z" if fer else ""));B.bloc(r,-w/2,w/2,-w/2,w/2,z0,z1,"xXyYZ" if fer else "xXyY");fer and fers(B,x,y,z1)
def sale(B,r,L,z0,z1,g=0,T=()):
    """dirt at the foot of a wall, streaks from its top, never the same"""
    if not B.pres: return
    q=random.Random(g*7+1);x=.3+q.random()
    while x<L-.7:
        w=q.uniform(1.6,2.8);all(x+w*.4<t[0] or x-w*.4>t[1] or t[2]>z0+.8 for t in T) and sg(B,r,'bas',x,z0+.40,min(w,L-.1),q.uniform(.6,.95),.012);x+=w*q.uniform(.8,1.3)
    x=.6+q.random()*1.6 if z1-z0>1.2 else 1e9
    while x<L-.5:
        h=q.uniform(.9,1.9);all(x+.5<t[0] or x-.5>t[1] or t[3]<z1-h for t in T) and sg(B,r,'coule',x,z1-h/2-.03,q.uniform(.6,1.2),h,.014);x+=q.uniform(1.4,3.4)
def mur_m(B,p,q,z0,z1,m,T=(),ep=.2,g=0,mi=None,lint=True):
    """a wall of masonry (outside on the right hand of p->q) with its lintels and sills; openings (a0,a1,z0,z1)"""
    r=mur6(B,p,q,z0,z1,ep,m,mi or m,trous=list(T));L=math.dist(p,q)
    if B.pres and lint:
        for t in T:
            if t[3]<z1-.1: B.boite(r,max(0,t[0]-.22),min(L,t[1]+.22),t[3],min(t[3]+.2,z1),-ep-.015,.02,BB,"xXyYzZ")
            if t[2]>z0+.3: B.boite(r,t[0]-.06,t[1]+.06,t[2]-.07,t[2],-ep-.05,.06,BB,"xXyYzZ")
    sale(B,r,L,z0,z1,g+int(abs(p[0])*3),T);return r
def inacheve(B,p,q,z0,h,m,ep=.2,g=0,sens=1):
    """a wall still being laid: its top goes down in steps"""
    r,L=repere(p,q);k=random.Random(g+3);n=max(3,round(L/.8)) if not B.loin else 2
    for i in range(n):
        f=(i+.5)/n;f=f if sens>0 else 1-f;u=max(.4,round((h*(1-.85*f**1.3)+k.uniform(-.2,.2))/.2)*.2);u=min(u,h);a,b_=L*i/n,L*(i+1)/n;B.boite(r,a,b_,z0,z0+u,-ep,0,m,"xXYzZ",dec=(0,0));B.bloc(r,a,b_,z0,z0+u,-ep,0)
    sale(B,r,L,z0,z0+.9,g);return r
def lisse(P,X): 
    N=np.zeros_like(P)
    for t in X: c=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);N[list(t)]+=c
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
def voile_b(B,p,q,z0,z1,g=0,m=BA,bute=True,pas=.35,dz=.05,t=0):
    """a tarpaulin hung between two points, with folds"""
    r,L=repere(p,q);n=max(2,round(L/pas)) if B.pres else 4 if B.moyen else 1;f=lambda u,v:.09*math.sin(u*2.3+g)*(1-v*.6)+.05*math.sin(u*6.1+g*2+v*3)*(1-v*.5);bas=lambda u:z0+.10*math.sin(u*1.7+g)+.05*math.sin(u*5+g);V=[0,.35,.7,1.] if B.pres else [0,1.];P=[];U=[]
    for i in range(n+1):
        u=L*i/n
        for v in V: zz=bas(u)+(z1-bas(u))*v;P.append(r.p(u,zz,dz+f(u,v)));U.append((u/COTE[m],-zz/COTE[m]))
    k=len(V);X=[t for i in range(n) for j in range(k-1) for t in((i*k+j,(i+1)*k+j,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,i*k+j+1))];P=np.array(P);N=lisse(P,X);B.tri(m,P,N,U,t,X);B.tri(m,P-N*.012,-N,U,t,[v[::-1] for v in X])
    if bute: B.bloc(r,0,L,z0+.1,z1,0,.1)
def butte(B,rx,ry,h,m,g=1,x=0.,y=0.,z=0.,bute=True,raide_=1.25):
    """a heap: uneven, with its foot spread on the ground"""
    q=random.Random(g);ph=[q.uniform(0,6.28) for _ in range(6)];n=26 if B.pres else 12 if B.moyen else 7;F=[0,.14,.32,.52,.72,.9,1.06] if B.pres else [0,.35,.75,1.05] if B.moyen else [0,.5,1.04]
    ra=lambda a:1+.10*math.sin(2*a+ph[0])+.07*math.sin(3*a+ph[1])+.035*math.sin(7*a+ph[2]);za=lambda f,a:h*max(0,1-f**raide_)*(1+.12*math.sin(3*a+ph[3])*f)+.035*h*math.sin(9*a+11*f+ph[4])*min(1,f*3)-(.12 if f>1 else 0)
    pt=lambda f,a:(x+math.cos(a)*rx*f*ra(a)+max(0,1-f)*rx*.10*math.cos(ph[5]),y+math.sin(a)*ry*f*ra(a)+max(0,1-f)*ry*.10*math.sin(ph[5]),z+za(f,a));P=[pt(0,0)];X=[]
    for f in F[1:]: P+=[pt(f,2*math.pi*i/n) for i in range(n)]
    for i in range(n): X.append((0,1+i,1+(i+1)%n))
    for k in range(len(F)-2):
        o=1+k*n
        for i in range(n): j=(i+1)%n;X+=[(o+i,o+n+i,o+n+j),(o+i,o+n+j,o+j)]
    P=np.array(P);B.tri(m,P,lisse(P,X),np.stack([P[:,0]+.35*P[:,2],P[:,1]+.35*P[:,2]],1)/COTE[m],0,X)
    if bute:
        c=lambda f,i:pt(f,i*math.pi/5)
        for i in range(10): B.bute([c(0,0),c(.52,i),c(.52,i+1)]);B.bute([c(.52,i),c(1.02,i),c(1.02,i+1),c(.52,i+1)])
def tube_creux(B,x0,x1,yc,zc,ri,e,n=26,m=BB,casse=0,bute=True,rangs=3,col=12):
    """a pipe one can look through, or walk through"""
    n=n if B.pres else max(8,n//2) if B.moyen else 6;A=np.linspace(0,2*math.pi,n+1);re=ri+e;k=COTE[m];br=[0 if not casse else casse*max(0,.5+.6*math.sin(a+1.)+.35*math.sin(a*5+2)) for a in A];br[-1]=br[0]
    X=list(np.linspace(x0,x1,rangs if B.pres else 2));p=lambda x,r_,i:V3(x-br[i]*(x-x0)/(x1-x0),yc+math.sin(A[i])*r_,zc-math.cos(A[i])*r_)
    for r_,s in((re,1),(ri,-1)):
        for i in range(n):
            na,nb=(V3(0,math.sin(A[j]),-math.cos(A[j]))*s for j in(i,i+1))
            for a,b_ in zip(X,X[1:]):
                Q=np.array([p(a,r_,i),p(b_,r_,i),p(b_,r_,i+1),p(a,r_,i+1)]);N=[na,na,nb,nb];U=[(a/k,A[i]*r_/k),(b_/k,A[i]*r_/k),(b_/k,A[i+1]*r_/k),(a/k,A[i+1]*r_/k)];ok=np.cross(Q[1]-Q[0],Q[2]-Q[0])@na>0;B.tri(m,Q,N,U,0,[(0,1,2),(0,2,3)] if ok else [(0,2,1),(0,3,2)])
    for x,s in((x0,-1),(x1,1)): [quad(B,[p(x,ri,i),p(x,re,i),p(x,re,i+1),p(x,ri,i+1)],(s,0,0),m) for i in range(n)]
    if bute:
        C=np.linspace(0,2*math.pi,col+1);c=lambda x,r_,a:(x,yc+math.sin(a)*r_,zc-math.cos(a)*r_)
        for a,b_ in zip(C,C[1:]): B.bute([c(x0,ri,a),c(x1,ri,a),c(x1,ri,b_),c(x0,ri,b_)]);B.bute([c(x0,re,b_),c(x1,re,b_),c(x1,re,a),c(x0,re,a)]);[B.bute([c(x,ri,a),c(x,re,a),c(x,re,b_),c(x,ri,b_)]) for x in(x0,x1)]
# ---------- les objets ----------
def buse(B,casse=0,L=3.4):
    ri=1.27;tube_creux(B,-L/2,L/2,0,ri,ri,.17,28,BB,casse,col=14)
    if B.pres:
        B.tube([(-L/2+.05,math.sin(a)*(ri+.2),ri-math.cos(a)*(ri+.2)) for a in np.linspace(0,6.2832,29)],.055,BB,5);r=R((0,-(ri+.172),ri),(1,0,0),(0,0,1));sg(B,r,'n07' if casse else 'n12',.3,.1,.9,dz=.01);sg(B,R((0,0,.02),(1,0,0),(0,1,0)),'tache',.2,0,2.4,.9,.012)
        if casse: [B.tube([(L/2-.5,math.sin(a)*(ri+.08),ri-math.cos(a)*(ri+.08)),(L/2-.1+.25*math.sin(a*7),math.sin(a)*(ri+.10+.1*math.cos(a*5)),ri-math.cos(a)*(ri+.12))],.012,PE,4,BRUN) for a in np.arange(.5,3.4,.32)]
def buses_pile(B):
    q=random.Random(4);r_=.62;e=.10;R_=r_+e;Y=[(-1.5*2*R_,0),(-R_,0),(R_,0),(3*R_,0),(-2*R_,1),(0,1),(2*R_,1),(-R_,2)]
    for y,k in Y: d=q.uniform(-.16,.16);tube_creux(B,-1.25+d,1.25+d,y,R_+k*R_*1.74,r_,e,18,BB,bute=False,rangs=2)
    for k,w in((0,4*R_),(1,3*R_),(2,R_)): y=0 if k<2 else -R_;B.bloc(SOL,-1.3,1.3,y-w,y+w,k*R_*1.74+(0 if k==0 else .1),k*R_*1.74+R_*1.8)
    B.loin or [B.boite(SOL,x-.06,x+.06,s*(4*R_+.05)-.1,s*(4*R_+.05)+.1,0,.16,WC,"xXyYZ") for x in(-.9,.9) for s in(-1,1)]
def tubes_pvc(B,t=ORANGE,r_=.16,L=5.,N=(6,5,4,3),g=1):
    q=random.Random(g);W=N[0]*r_
    for k,n in enumerate(N):
        z=.12+r_+k*r_*1.74;B.bloc(SOL,-L/2,L/2,-n*r_,n*r_,0. if k==0 else z-r_,z+r_)
        if B.loin: B.boite(SOL,-L/2,L/2,-n*r_,n*r_,z-r_,z+r_,PE,"xXyYZ",t);continue
        for i in range(n):
            y=(i-(n-1)/2)*2*r_;d=q.uniform(-.22,.22)
            if B.moyen and 0<i<n-1 and k<len(N)-1: continue
            B.tube([(-L/2+d,y,z),(L/2+d,y,z)],r_,PE,10,t)
            if B.pres: [B.tri('ind_noir',[(x,y+math.cos(a)*r_*.9*s,z+math.sin(a)*r_*.9) for a in np.linspace(0,6.283,9)[:-1]],(s,0,0),np.zeros((8,2))) for x,s in((L/2+d-.01,1),(-L/2+d+.01,-1))]
    B.loin or [(B.boite(SOL,x-.05,x+.05,-W-.1,W+.1,0,.12,WC,"xXyYZ"),B.boite(SOL,x-.04,x+.04,-W-.14,-W-.05,0,1.0,WC,"xXyYZ"),B.boite(SOL,x-.04,x+.04,W+.05,W+.14,0,1.0,WC,"xXyYZ")) for x in(-L*.32,L*.32)]
def dalles(B,n=6,g=1,glisse=False):
    q=random.Random(g);z=.0;H=.21
    for i in range(n):
        d,e=q.uniform(-.14,.14),q.uniform(-.07,.07);a=14. if glisse and i==n-1 else q.uniform(-2.2,2.2);r=sols(d,e,0,a);B.loin or [B.boite(r,x-.05,x+.05,-.6,.6,z,z+.09,WC,"xXyY") for x in(-1.9,1.9)];z+=.09
        B.boite(r,-2.6,2.6,-.6,.6,z-(.09 if B.loin else 0),z+H,BB,"xXyYzZ");B.pres and [B.boite(r,s*2.6-.004,s*2.6+.004,y-.06,y+.06,z+.045,z+.165,'ind_noir',"xX") for s in(-1,1) for y in np.arange(-.46,.5,.184)];B.bloc(r,-2.6,2.6,-.6,.6,z-.09,z+H);z+=H
def ferraille(B,g=1):
    q=random.Random(g)
    if B.loin: B.boite(SOL,-2.9,2.9,-.9,.9,.1,.32,PE,"xXyYZ",BRUN);return
    [B.boite(SOL,x-.06,x+.06,-1.1,1.1,0,.12,WC,"xXyYZ") for x in(-2,0,2)]
    for y in(-.75,-.2):
        for i in range(12 if B.pres else 4): v=y+q.uniform(-.2,.2);z=.14+q.uniform(0,.13);d=q.uniform(-.3,.3);B.tube([(-3+d,v,z),(0,v+q.uniform(-.03,.03),z-.01),(3+d,v+q.uniform(-.05,.05),z)],.014 if B.pres else .03,PE,4,BRUN)
        B.bloc(SOL,-3,3,y-.22,y+.22,0,.3)
    c=lambda x,i:(x,.62+.19*(1 if i in(1,2) else -1),.33+.19*(1 if i in(2,3) else -1));[B.tube([c(-2.4,i),c(2.6,i)],.015 if B.pres else .025,PE,4,BRUN) for i in range(4)]
    if B.pres: [B.tube([c(x,i),c(x,(i+1)%4)],.007,PE,3,BRUN) for x in np.arange(-2.2,2.5,.24) for i in range(4)]
    B.bloc(SOL,-2.4,2.6,.42,.82,.0,.53)
def treillis(B):
    """steel mesh sheets leaning on a trestle"""
    for k in range(2 if B.pres else 1):
        r=R((-1.5+.06*k,-.35+.05*k,.02),(1,0,0),N3(V3(0,.32,1)));[B.tube([r.p(x,0,k*.02),r.p(x,2.1,k*.02)],.008,PE,3,BRUN) for x in np.arange(0,3.05,.2 if B.pres else .6)];[B.tube([r.p(0,y,k*.02),r.p(3,y,k*.02)],.008,PE,3,BRUN) for y in np.arange(0,2.15,.2 if B.pres else .6)]
    for a,b_ in(((-1.2,-.4,0),(-1.2,.28,1.9)),((-1.2,1.,0),(-1.2,.28,1.9)),((1.2,-.4,0),(1.2,.28,1.9)),((1.2,1.,0),(1.2,.28,1.9))): B.barre(a,b_,(1,0,0),.08,.08,WC);B.bute_barre(a,b_,.05)
    B.barre((-1.3,.28,1.85),(1.3,.28,1.85),(0,0,1),.08,.1,WC);B.bute_barre((-1.3,.28,1.85),(1.3,.28,1.85),.05)
def banche(B,n=2,g=0,H=2.7):
    """a shutter: yellow plywood, red ribs, two props"""
    w=2.4;x=-n*w/2;r=R((0,-.031,0),(1,0,0),(0,0,1))
    for k in range(n):
        a,b_=x+k*w+.01,x+(k+1)*w-.01;h=H-(.35 if (k+g)%2 else 0);B.boite(SOL,a,b_,-.03,.0,.06,h,PY,"xXyYZ",fil='z');sg(B,r,'coule',(a+b_)/2,h-.7,1.6,1.3,.004);sg(B,r,'bas',(a+b_)/2,.5,2.2,.8,.005);B.bloc(SOL,a,b_,-.03,.13,0,h)
        if not B.loin: [B.boite(SOL,u-.035,u+.035,0,.12,.04,h,PE,"xXyYZ",ROUGE) for u in np.linspace(a+.07,b_-.07,4)];[B.boite(SOL,a,b_,0,.09,z-.05,z+.05,PE,"yYzZ",ROUGE) for z in(.12,1.0,1.9,h-.06)]
    for u in np.linspace(x+.6,-x-.6,n):
        p,q=(u,.1,1.95),(u,1.45,.06);B.bute_barre(p,q,.04)
        if not B.loin: B.tube([p,q],.032,PE,6,JAUNE);B.tube([(u,.1,.5),q],.025,PE,5,JAUNE);B.boite(SOL,u-.14,u+.14,1.32,1.6,0,.05,WC,"xXyYZ")
def mur_coule(B,L=4.6):
    """a wall being poured: concrete between two shutters, its bars above"""
    B.boite(SOL,-L/2-.5,L/2-.95,-.11,.11,0,2.35,BB,"xXyYZ");B.bloc(SOL,-L/2-.5,L/2,-.24,.24,0,2.5)
    for s in(-1,1): r=R((0,s*.11,0),(-s,0,0),(0,0,1));B.boite(r,-L/2,L/2,.05,2.55,0,.035,PY,"xXyYzZ",fil='y');B.loin or [B.boite(r,u-.035,u+.035,.05,2.6,.035,.13,PE,"xXyYZ",ROUGE) for u in np.linspace(-L/2+.1,L/2-.1,7)];B.loin or [B.boite(r,-L/2,L/2,z,z+.1,.035,.10,PE,"yYZ",ROUGE) for z in(.3,1.2,2.1)];sg(B,r,'coule',.2,1.7,1.4,1.5,.036)
    B.pres and [B.tube([(x,y,2.3),(x+.02,y,2.95+.12*math.sin(x*9))],.012,PE,4,BRUN) for x in np.arange(-L/2-.4,L/2-1.,.24) for y in(-.07,.07)]
def palette_blocs(B,m=BL,n=(3,2,5),manque=0,g=1):
    q=random.Random(g);palette(B);w,d,h=.4,.4,.2;W,Dp=n[0]*w,n[1]*d
    if B.loin: B.boite(SOL,-W/2,W/2,-Dp/2,Dp/2,.144,.144+n[2]*h,m,"xXyYZ")
    else:
        for i in range(n[0]):
            for j in range(n[1]):
                k=n[2]-(q.randint(0,manque) if manque else 0);x0,y0=-W/2+i*w,-Dp/2+j*d;f="xXyY" if manque else("x" if i==0 else "")+("X" if i==n[0]-1 else "")+("y" if j==0 else "")+("Y" if j==n[1]-1 else "")
                if B.pres: [B.boite(SOL,x0+.007,x0+w-.007,y0+.007,y0+d-.007,.146+z*h,.144+(z+1)*h-.006,m,f+("Z" if z==k-1 else "")) for z in range(k)]
                else: B.boite(SOL,x0,x0+w,y0,y0+d,.146,.144+k*h,m,"xXyYZ")
    B.bloc(SOL,-W/2,W/2,-Dp/2,Dp/2,0,.144+(n[2]-manque*.4)*h)
def blocs(B,m=BL,g=1):
    """two pallets, one begun, some blocks on the ground"""
    pose(B,lambda b:palette_blocs(b,m,(3,2,6),0,g),-.72,.05,0,4+g*3);pose(B,lambda b:palette_blocs(b,m,(3,2,5),3,g+2),.78,-.12,0,-9+g*4);q=random.Random(g+9);B.pres and [B.boite(sols(q.uniform(-1.4,1.4),-.95+q.uniform(-.3,.2),0,q.uniform(0,180)),-.2,.2,-.1,.1,0,.2,m,"xXyYZ") for _ in range(4)]
def mur_dalle(B,k=0):
    """a slab of the fence, 2.5 m, drawn for this place: three tall hollows and a slanted rib. k=1: a corner is gone, one climbs through; k=2: with the name"""
    L=3.9;H=2.5;e=.07;coin=k==1
    for s in(-1,1):
        r=R((0,s*e,0),(-s,0,0),(0,0,1));c=[(1.5,H),(1.1,H-.35),(.55,H-.5),(0,H-1.25)];P=[(-L/2,.1),(L/2,.1),(L/2,H),(-L/2,H)] if not coin else [(-L/2,.1),(L/2,.1),(L/2,H)]+[(-L/2+a,z) for a,z in c] if s<0 else [(-L/2,.1),(L/2,.1)]+[(L/2-a,z) for a,z in c[::-1]]+[(-L/2,H)]
        B.face(r,P,BB,dec=(k*1.3+s,.4*k))
        if B.loin: continue
        for x0,x1 in((-1.87,-.70),(-.58,.58),(.70,1.87)):
            if coin and x0*s>.6 or coin and x1*s<-.6 and False: continue
            [B.boite(r,*q,0,.035,BB,"xXyYZ") for q in((x0,x1,.28,.36),(x0,x1,2.24,2.32),(x0,x0+.07,.36,2.24),(x1-.07,x1,.36,2.24))];B.pres and B.barre(r.p(x0+.07,.5,.012),r.p(x1-.07,2.05,.012),r.z,.09,.03,BB)
        sale(B,R(r.p(-L/2,0),r.x,r.y,r.z),L,.1,H-1.3 if coin else H,k*5+s);k==2 and sg(B,r,'nom',.1,1.35,2.9,.5,.045)
    B.boite(SOL,-L/2,L/2,-e,e,.1,H-(1.25 if coin else 0),BB,"xX"+("" if coin else "Z"));coin and B.pres and [B.tube([(-L/2+x,0,H-1.3+x*.7),(-L/2+x-.15,0,H-.7+x*.75)],.011,PE,4,BRUN) for x in(.1,.35,.6,.9,1.25)]
    for x in(-1.5,1.5): B.bloc(SOL,x-.17,x+.17,-.42,.42,0,.3);B.loin or prisme(B,[(-.42,-.12),(.42,-.12),(.42,.2),(.16,.42),(-.16,.42),(-.42,.2)],-.17,.17,BB,r=R((x,0,0),(0,1,0),(-1,0,0),(0,0,1)),bute=False)
    B.bloc(SOL,-L/2+(1.2 if coin else 0),L/2,-e,e,0,H);coin and B.bloc(SOL,-L/2,-L/2+1.2,-e,e,0,H-1.0)
def tole(B,k=0,t='vert'):
    """a panel of the green fence; k=1: one sheet hangs, one can slip through (1 m)"""
    H=2.25;m=PT[t]
    for a,b_ in([(-2,2)] if k==0 else [(-2,.2),(1.25,2)]): r=R((0,-.03,0),(1,0,0),(0,0,1));B.nappe(r,a,b_,.06,H,m,0,"tole",rangs=(.06,.7,1.5));B.nappe(R((0,.03,0),(-1,0,0),(0,0,1)),-b_,-a,.06,H,m,0,"plat",rangs=(.06,1.2));B.bloc(SOL,a,b_,-.06,.06,0,H);sale(B,R(r.p(a,0,.04),r.x,r.y,r.z),b_-a,.06,H,3+k);B.boite(SOL,a,b_,-.05,.05,H,H+.06,PE,"xXyYZ",BLANC)
    if k==0: sg(B,R((0,-.07,0),(1,0,0),(0,0,1)),'nom',.1,1.5,2.7,.42,.02)
    else: q=R((1.22,.02,.02),N3(V3(-.75,-.72,0)),V3(0,0,1));B.nappe(q,0,1.0,0,2.15,m,0,"tole",rangs=(0,1.));B.nappe(q,0,1.0,0,2.15,m,0,"plat",rangs=(0,1.),dz=-.02,envers=True);B.bloc(q,0,1.0,0,2.15,-.03,.03)
    B.loin or [(B.boite(SOL,x-.04,x+.04,.03,.11,-.3,H,PE,"xXyYZ",GRIS),B.barre((x,.08,1.7),(x,1.0,.02),(1,0,0),.05,.05,PE,GRIS)) for x in((-1.96,0.,1.96) if k==0 else (-1.96,1.96))];[B.bute_barre((x,.08,1.7),(x,1.,.02),.03) for x in(-1.96,1.96)];B.loin or B.boite(SOL,-2,2 if k==0 else .2,.03,.07,1.65,1.72,PE,"yYzZ",GRIS)
def palis(B,t='creme',bande=None,nom=None,cale=True):
    """the tall hoarding of the works, 2.9 m, full sheet, coloured band on top; its concrete foot goes 1.3 m into the ground: it never floats on a slope"""
    H=2.9;m=PT[t];bande=BLEU if bande is None else bande;B.boite(SOL,-2.03,2.03,-.09,.09,-1.3,.20,BB,"xXyYZ");r=R((0,-.03,0),(1,0,0),(0,0,1))
    B.nappe(r,-2.03,2.03,.20,H-.42,m,0,"tole",rangs=(.2,.9,1.7));B.nappe(R((0,.03,0),(-1,0,0),(0,0,1)),-2.03,2.03,.20,H-.42,m,0,"plat",rangs=(.2,1.3));B.boite(SOL,-2.03,2.03,-.05,.05,H-.42,H,PE,"xXyYZ",bande);B.bloc(SOL,-2.03,2.03,-.07,.07,-1.3,H);sale(B,R(r.p(-2.03,0,.04),r.x,r.y,r.z),4.06,.2,H-.42,len(t)+(5 if nom else 0))
    if nom: sg(B,R((0,-.07,0),(1,0,0),(0,0,1)),nom,.0,1.62,3.1,.5,.02)
    if not cale: B.loin or [B.boite(SOL,x-.045,x+.045,.03,.12,.2,H-.1,PE,"xXyYZ",GRIS) for x in(-1.,1.)];return
    B.loin or [(B.boite(SOL,x-.045,x+.045,.03,.12,.2,H-.1,PE,"xXyYZ",GRIS),B.barre((x,.09,2.1),(x,1.25,.02),(1,0,0),.06,.06,PE,GRIS),B.boite(SOL,x-.28,x+.28,1.0,1.5,-.3,.32,BB,"xXyYZ")) for x in(-1.,1.)];[B.bloc(SOL,x-.28,x+.28,1.0,1.5,0,.32) for x in(-1.,1.)]
def mur_l(B,k=0):
    """a precast retaining wall, 4.9 x 3.2 m, with its heel: deep foot, never floats"""
    L=4.9;H=3.2;B.boite(SOL,-L/2,L/2,-.13,.13,-1.3,H,BB,"xXyYZ",dec=(k*1.7,.6*k));B.bloc(SOL,-L/2,L/2,-.13,.13,-1.3,H);B.boite(SOL,-L/2,L/2,.13,1.15,-1.3,.10,BB,"xXYZ");B.bloc(SOL,-L/2,L/2,.13,1.15,-1.3,.10)
    if B.loin: return
    [B.boite(SOL,x-.09,x+.09,.13,.75,.1,1.5,BB,"xXYZ") for x in(-1.6,1.6)];[B.bloc(SOL,x-.09,x+.09,.13,.75,.1,1.5) for x in(-1.6,1.6)];r=R((0,-.13,0),(1,0,0),(0,0,1));sale(B,R(r.p(-L/2,0,.0),r.x,r.y,r.z),L,.0,H,7+k)
    if B.pres: [B.tube([(x-.09,0,H-.04),(x-.07,0,H+.13),(x+.07,0,H+.13),(x+.09,0,H-.04)],.014,PE,4,BRUN) for x in(-1.4,1.4)]
def pied(B,L,e=.07,m=None): B.boite(SOL,-L/2,L/2,-e,e,-.9,.1,m or BB,"xXyY")
def gros_sac(B):
    q=random.Random(3)
    for i,(x,y,s) in enumerate(((-.6,.1,1.),(.55,-.05,.94),(.0,1.02,.9))):
        h=.95*s;n=16 if B.pres else 8;Z=[(0,.42),(.12,.50),(.45,.545),(.8,.50),(.95,.42),(1.,.30)] if B.pres else [(0,.45),(.5,.54),(1.,.36)];a0=q.uniform(-.2,.2);P=[];X=[]
        for z,w in Z:
            for j in range(n): a=2*math.pi*j/n;c,s_=math.cos(a),math.sin(a);k=w*s/max(abs(c),abs(s_))**.72;u,v=c*k,s_*k;P.append((x+u*math.cos(a0)-v*math.sin(a0),y+u*math.sin(a0)+v*math.cos(a0),z*h+.02*math.sin(a*3+i)))
        for k in range(len(Z)-1):
            for j in range(n): o=k*n;l=(j+1)%n;X+=[(o+j,o+l,o+n+l),(o+j,o+n+l,o+n+j)]
        o=(len(Z)-1)*n;P.append((x,y,h*.93));X+=[(o+j,o+(j+1)%n,len(P)-1) for j in range(n)];P=np.array(P);B.tri('ind_toile',P,lisse(P,X),np.stack([P[:,0]+P[:,1],-P[:,2]],1)/.8,BLANC if i<2 else CREME,X);B.pres and [B.tube([(x+a*.38,y+b_*.38,h*.9),(x+a*.42,y+b_*.42,h*1.16),(x+a*.3,y+b_*.3,h*.95)],.022,PE,4,BLEU) for a in(-1,1) for b_ in(-1,1)];B.bloc(SOL,x-.46*s,x+.46*s,y-.46*s,y+.46*s,0,h)
def gravats(B,g=1,h=.62):
    butte(B,1.9,1.35,h,TR,g);q=random.Random(g)
    if B.loin: return
    for i in range(22 if B.pres else 6): a=q.uniform(0,6.28);f=q.uniform(.05,1.05);x,y=math.cos(a)*1.8*f,math.sin(a)*1.3*f;w=q.uniform(.16,.55);z=max(0,h*(1-f**1.25))-.04;r=sols(x,y,z,q.uniform(0,180)).rx(q.uniform(-.35,.35)).ry(q.uniform(-.3,.3));B.boite(r,-w/2,w/2,-w*.35,w*.35,-.05,w*q.uniform(.25,.5),(BB,BB,AG,BL)[i%4],"xXyYZ")
    if B.pres: [B.tube([(x,y,.2),(x+q.uniform(-.4,.4),y+q.uniform(-.3,.3),h+.35),(x+q.uniform(-.7,.7),y,h+.5)],.012,PE,4,BRUN) for x,y in((.3,.2),(-.5,.1),(-.2,-.4),(.8,-.1))]
def tas_bache(B): butte(B,1.9,1.5,1.35,BA,6,raide_=1.7);B.pres and [B.boite(sols(math.cos(a)*1.85,math.sin(a)*1.45,.02,a*57),-.2,.2,-.1,.1,0,.2,BL,"xXyYZ") for a in np.arange(.2,6.2,.9)]
def silo(B):
    """the cement silo of the mixing plant, 9 m"""
    ra=1.3;z0,z1=2.9,8.2;[(B.boite(SOL,x-.09,x+.09,y-.09,y+.09,0,3.4,PE,"xXyY",JAUNE),B.boite(SOL,x-.3,x+.3,y-.3,y+.3,-.3,.18,BB,"xXyYZ"),B.bloc(SOL,x-.13,x+.13,y-.13,y+.13,0,3.2)) for x in(-1.05,1.05) for y in(-1.05,1.05)]
    [B.tour((0,0,0),p,PE,24,t) for p,t in(([(.16,1.5),(.22,1.55),(ra,z0)],BLANC),([(ra,z0),(ra,4.6)],BLANC),([(ra+.004,4.6),(ra+.004,5.3)],ORANGE),([(ra,5.3),(ra,z1),(ra-.05,z1+.12),(.3,z1+.4),(0,z1+.42)],BLANC))]
    if not B.loin:
        [B.barre((-1.05*s,-1.05,.4),(1.05*s,-1.05,2.6),(0,1,0),.06,.06,PE,JAUNE) for s in(-1,1)];[B.barre((-1.05,1.05*s,2.7),(1.05,1.05*s,2.7),(0,0,1),.1,.14,PE,JAUNE) for s in(-1,1)];r=R((0,-ra-.01,0),(1,0,0),(0,0,1));sg(B,r,'danger',0,3.9,.5,.5,.02);[B.tube([(x,ra+.16,.4),(x,ra+.16,z1+.9)],.022,PE,5,JAUNE) for x in(-.22,.22)];B.pres and [B.tube([(-.22,ra+.16,z),(.22,ra+.16,z)],.013,PE,4,JAUNE) for z in np.arange(.6,z1+.8,.3)]
        B.tuyau([(-ra-.12,.3,.8),(-ra-.12,.3,z1+.1),(-.3,.3,z1+.75)],.06,PE,GRIS);B.boite(SOL,-.35,.35,-.35,.35,z1+.4,z1+1.1,PE,"xXyYZ",BLEU)
    B.boite(SOL,-.6,.6,-.6,.6,0,1.45,PE,"xXyYZ",GRIS);sg(B,R((0,-.6,0),(1,0,0),(0,0,1)),'danger',0,.8,.5,dz=.01);B.bloc(SOL,-.6,.6,-.6,.6,0,1.45);C=np.linspace(0,6.2832,11);[B.bute([(ra*math.cos(a),ra*math.sin(a),z0-.4),(ra*math.cos(b_),ra*math.sin(b_),z0-.4),(ra*math.cos(b_),ra*math.sin(b_),z1+.2),(ra*math.cos(a),ra*math.sin(a),z1+.2)]) for a,b_ in zip(C,C[1:])];B.bloc(SOL,-.92,.92,-.92,.92,z0-.4,z1+.3,"zZ")
def cabine(B,t='creme',bande=ORANGE,ouvert=True,g=0,meuble=True,L=6.,W=2.45,H=2.62):
    """a site cabin: corrugated walls, plywood inside, a door, windows"""
    X,Y=L/2,W/2;m=PT[t];T=dict(s=[(1.0,1.95,.16,2.2),(3.1,5.1,1.05,2.05)],n=[(1.2,2.6,1.05,2.05)] if g%2 else [(3.4,4.8,1.05,2.05)],e=[(.75,1.7,.16,2.2)] if g%3==1 else [],w=[]);B.boite(SOL,-X,X,-Y,Y,0,.16,PE,"xXyYz",SOMBRE);B.dalle(-X,-Y,X,Y,.16,PY,1.3);B.bloc(SOL,-X,X,-Y,Y,0,.16,"xXyY")
    for c,p,q in(("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y))):
        lg=L if c in"sn" else W;r=mur6(B,p,q,.14,H-.12,.07,m,PY,trous=T[c],prof="tole");B.boite(r,-.02,lg+.02,H-.32,H+.02,-.05,.05,PE,"xXyYZ",bande);[B.boite(r,x-.05,x+.05,0,H-.3,-.05,.05,PE,"xXyYZ",BLANC) for x in(0,lg)]
        for w in T[c]:
            if w[2]>.5: B.fenetre(r,*w,3,1,t=BLANC,prof=.03,casse=.12,appui=None,ep=.06);B.bloc(r,*w,-.06,.0,"zZ")
            elif not ouvert: B.boite(r,*w,-.05,.0,PE,"xXyYzZ",VERT);B.bloc(r,*w,-.05,0)
            else: B.cadre(r,*w,.05,.03,PE,VERT)
        sale(B,r,lg,.14,H-.3,g+len(T[c]),T[c]);c=='n' and sg(B,r,'brumal',lg*.28 if not g%2 else lg*.72,1.75,1.7,.46,.05)
    B.boite(SOL,-X-.04,X+.04,-Y-.04,Y+.04,H-.12,H,PE,"zZxXyY",BLANC);B.bloc(SOL,-X,X,-Y,Y,H-.12,H);B.dedans.append((-X,-Y,X,Y,.1,H-.1))
    if ouvert:
        B.lampes.append((0,0,H-.35,(2.2,2.0,1.6),7.,False));B.pres and B.boite(SOL,-.6,.6,-.08,.08,H-.17,H-.125,LA_,"xXyYz")
        if meuble and not B.loin: table(B,1.6,.72,.16,0,1.7,.75);casiers(B,-2.3,.95,.16,0,3,BLEU);chaise(B,1.5,.0,.16,170);sg(B,R((0,Y-.075,0),(-1,0,0),(0,0,1)),'atelier',-1.5,1.75,1.0,dz=.004)
def barriere(B):
    P=[(-.27,0),(.27,0),(.27,.1),(.12,.42),(.08,.95),(-.08,.95),(-.12,.42),(-.27,.1)];[B.profil((-1.9+i*1.28,0,0),(-.66+i*1.28,0,0),(0,0,1),P,PE,ROUGE if i%2==0 else BLANC,True) for i in range(3)];B.bloc(SOL,-1.9,1.9,-.2,.2,0,.95)
def etabli_scie(B):
    [B.boite(SOL,x-.05,x+.05,y-.05,y+.05,0,.82,WC,"xXyY") for x in(-1.1,1.1) for y in(-.45,.45)];B.boite(SOL,-1.3,1.3,-.62,.62,.82,.87,PY,"xXyYzZ",fil='x');B.bloc(SOL,-1.3,1.3,-.62,.62,.78,.87);[B.bloc(SOL,x-.06,x+.06,-.5,.5,0,.8) for x in(-1.1,1.1)];B.bloc(SOL,-.9,.7,-.3,.4,0,.35)
    if not B.loin: B.boite(SOL,-1.1,1.1,-.42,-.38,.3,.42,WC,"xXyYzZ");B.boite(sols(.3,.1,.87,20),-.9,.9,-.12,.12,0,.05,WC,"xXyYZ",fil='x');B.boite(sols(-.7,-.1,.87,-30),-.2,.2,-.14,.14,0,.22,PE,"xXyYZ",JAUNE);B.boite(SOL,-.9,.7,-.3,.4,0,.35,PY,"xXyYZ",fil='x')
def projecteur(B):
    """the light trailer: motor, mast, four lamps"""
    B.boite(SOL,-1.,1.,-.55,.55,.42,1.35,PE,"xXyYzZ",JAUNE);r=R((0,-.55,0),(1,0,0),(0,0,1));sg(B,r,'danger',.55,.95,.34,dz=.01);sg(B,r,'bas',0,.62,1.9,.4,.008);[grille_aer(B,R((0,s*.55,0),(-s,0,0),(0,0,1)),s*.35,.95,.7,.45) for s in(-1,1)]
    if not B.loin: [B.tube([(-.1,s*.62,.3),(-.1,s*.80,.3)],.3,'ind_toile',14,NOIR,bouts=True) for s in(-1,1)];B.barre((1,0,.5),(2.1,0,.45),(0,0,1),.09,.09,PE,SOMBRE);[B.barre((x,s*.6,.5),(x*1.45,s*1.2,.03),(0,0,1),.06,.06,PE,SOMBRE) for x in(-1,1) for s in(-1,1)]
    H=7.4;B.tube([(-.7,0,1.35),(-.7,0,4.4),(-.7,0,H)],[.085,.065,.05],PE,8,GRIS);B.boite(SOL,-.75,-.65,-.95,.95,H-.06,H+.04,PE,"xXyYzZ",GRIS)
    for y in(-.8,-.28,.28,.8): q=R((-.55,y,H+.18),(0,1,0),N3(V3(.45,0,.85)));B.boite(q,-.22,.22,-.17,.17,-.08,.09,PE,"xXyYzZ",SOMBRE);B.loin or B.face(q,[(-.18,-.13,.092),(.18,-.13,.092),(.18,.13,.092),(-.18,.13,.092)],LA_)
    B.bloc(SOL,-1.05,1.05,-.6,.6,0,1.35);B.bloc(SOL,-.78,-.62,-.08,.08,1.35,H)
def benne_beton(B,z=0.,mur=True):
    """the skip the crane carries"""
    B.tour((0,0,z),[(.22,.35),(.26,.5),(.75,1.35),(.75,1.75),(.78,1.78),(.72,1.78),(.70,1.4)],PE,18,JAUNE);B.loin or [B.tube([(math.cos(a)*.7,math.sin(a)*.7,z+.02),(math.cos(a)*.74,math.sin(a)*.74,z+1.4)],.035,PE,6,SOMBRE) for a in(.78,2.35,3.93,5.5)];B.pres and B.tube([(.7*math.cos(a),.7*math.sin(a),z+.05) for a in np.linspace(0,6.283,17)],.035,PE,5,SOMBRE);B.tour((0,0,z),[(.72,1.52),(0,1.55)],BB,18);mur and B.bloc(SOL,-.6,.6,-.6,.6,0,1.78)
def crochet(B):
    """what hangs from the jib: ropes, block, hook and the skip; its hanging point is at z=0 (to be swung by the game)"""
    z=-24.;[B.tube([(x,y*.6,0),(x*.6,y*.4,z+4.)],.022,PE,4,NOIR) for x in(-.35,.35) for y in(-.3,.3)];B.boite(SOL,-.32,.32,-.16,.16,z+3.2,z+4.1,PE,"xXyYzZ",JAUNE);B.tube([(0,0,z+3.2),(0,0,z+2.9),(.14,0,z+2.75),(.1,0,z+2.55),(-.08,0,z+2.55)],.05,PE,7,ROUGE);[B.tube([(0,0,z+2.6),(math.cos(a)*.74,math.sin(a)*.74,z+1.78)],.014,PE,4,SOMBRE) for a in(.78,2.35,3.93,5.5)];benne_beton(B,z,False)
def panneau_ch(B):
    """the board of the works, with the drawing of the project"""
    [(B.boite(SOL,x-.08,x+.08,.0,.16,-.3,4.6,WC,"xXyYZ"),B.barre((x,.14,2.6),(x,1.7,.0),(1,0,0),.09,.09,WC),B.bloc(SOL,x-.08,x+.08,0,.16,0,4.6),B.bute_barre((x,.14,2.6),(x,1.7,0),.05)) for x in(-2.2,0,2.2)];B.boite(SOL,-2.8,2.8,-.05,.0,1.5,4.5,PY,"xXyYzZ",fil='x');B.bloc(SOL,-2.8,2.8,-.06,.0,1.5,4.5);r=R((0,-.052,0),(1,0,0),(0,0,1));B.boite(r,-2.7,2.7,1.6,4.4,0,.012,PE,"Z",BLANC);sg(B,r,'nom',0,3.95,5.1,.64,.02);sg(B,r,'danger',-2.2,2.0,.62,dz=.02);sg(B,r,'marnac',-.2,2.0,2.5,.5,.02)
    if not B.loin: [B.boite(r,-1.9+.02*k,-.4-.02*k,2.42+k*.22,2.60+k*.22,.012,.02,PE,"Z",(CIEL,ORANGE)[k%2]) for k in range(5)];[B.boite(r,.2+.1*(k%2),1.7+.1*(k%2),2.42+k*.22,2.60+k*.22,.012,.02,PE,"Z",(ORANGE,CIEL)[k%2]) for k in range(4)];[sg(B,r,'coule',x,3.4,1.1,1.8,.024) for x in(-2.,.9,2.2)]
def wc(B):
    for x,y,a,t in((-.7,0,4,BLEU),(.75,.1,-6,KA)): toilettes(B,x,y,0,a,t);B.bloc(sols(x,y,0,a),-.58,.58,-.58,.58,0,2.24)
def masses(B,A,c=.4,h=.25):
    """solid boxes that follow an engine: columns of 40 cm, merged"""
    q=np.random.default_rng(2);T=A[...,:3].reshape(-1,3,3);s=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);n=np.maximum(1,(s*260).astype(int));T=np.repeat(T,n,0);a,b_=q.random(len(T)),q.random(len(T));w=a+b_>1;a[w],b_[w]=1-a[w],1-b_[w];P=T[:,0]+(T[:,1]-T[:,0])*a[:,None]+(T[:,2]-T[:,0])*b_[:,None];K=np.floor(P/[c,c,h]).astype(int);U,k=np.unique(K,axis=0,return_counts=True);C={}
    for (i,j,z),m in zip(U,k):
        if m>1: C.setdefault((i,j),[]).append(z)
    S={}
    for ij,Z in C.items():
        Z=sorted(Z);r=[[Z[0],Z[0]]]
        for z in Z[1:]:
            if z-r[-1][1]<=3: r[-1][1]=z
            else: r.append([z,z])
        for a,b_ in r: b_-a>=0 and S.setdefault((a,b_),set()).add(ij)
    # near heights are made equal so that boxes can merge
    R_=[]
    for (a,b_),E in sorted(S.items(),key=lambda q:-len(q[1])):
        for e in R_:
            if abs(e[0]-a)<=1 and abs(e[1]-b_)<=1: e[2]|=E;break
        else: R_.append([a,b_,set(E)])
    for a,b_,E in R_:
        while E:
            i,j=min(E);x=i
            while (x+1,j) in E: x+=1
            y=j
            while all((v,y+1) in E for v in range(i,x+1)): y+=1
            E-={(v,w) for v in range(i,x+1) for w in range(j,y+1)};B.bloc(SOL,i*c+.04,(x+1)*c-.04,j*c+.04,(y+1)*c-.04,max(0,a*h),(b_+1)*h-.06,"xXyYZ"+("z" if a>1 else ""))
def engin(nom):
    def f(B):
        z=np.load(D+'engins/%s.npz'%nom);A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);B.tri('ind_bf_'+nom,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
        if B.pres and nom!='benne_jaune': masses(B,z['n1'].astype(float),dict(betonniere=.2,pelle_roues=.3).get(nom,.4));return
        if B.pres: B.col+=[list(t) for t in z['n2'][...,:3].astype(float) if np.linalg.norm(np.cross(t[1]-t[0],t[2]-t[0]))>.02]
    return f
KBF=dict(bf_buse=buse,bf_buse_cassee=lambda B:buse(B,.9),bf_buses_pile=buses_pile,bf_tubes_orange=tubes_pvc,bf_tubes_gris=lambda B:tubes_pvc(B,GRIS,.22,5.6,(4,3,2),5),bf_dalles=dalles,bf_dalles_glisse=lambda B:dalles(B,4,7,True),bf_ferraille=ferraille,bf_treillis=treillis,bf_banche=lambda B:(banche(B),pied(B,4.7,.05)),bf_banche_seule=lambda B:banche(B,1,1),bf_mur_coule=lambda B:(mur_coule(B),pied(B,5.,.22)),
 bf_parpaings=blocs,bf_briques=lambda B:blocs(B,AG,2),bf_mur_dalle=lambda B:(mur_dalle(B),pied(B,3.9)),bf_mur_dalle_casse=lambda B:(mur_dalle(B,1),pied(B,3.9)),bf_mur_dalle_nom=lambda B:(mur_dalle(B,2),pied(B,3.9)),bf_tole=lambda B:(tole(B),pied(B,4.,.05)),bf_tole_trou=lambda B:(tole(B,1),pied(B,4.,.05)),bf_palis=palis,bf_palis_nom=lambda B:palis(B,'creme',BLEU,'nom'),bf_palis_vert=lambda B:palis(B,'vert',BLANC),bf_palis_nu=lambda B:palis(B,'creme',BLEU,None,False),bf_palis_vert_nu=lambda B:palis(B,'vert',BLANC,None,False),bf_mur_l=mur_l,bf_mur_l2=lambda B:mur_l(B,1),bf_gros_sacs=gros_sac,bf_gravats=gravats,bf_gravats2=lambda B:gravats(B,5,.95),bf_tas_sable=lambda B:butte(B,2.1,1.8,1.45,SA_,3),bf_tas_terre=lambda B:butte(B,2.7,2.1,1.7,TR,8),bf_tas_bache=tas_bache,
 bf_silo=silo,bf_cabine=lambda B:cabine(B,'creme',ORANGE,True,1),bf_cabine_verte=lambda B:cabine(B,'vert',BLANC,True,2),bf_barriere=barriere,bf_etabli=etabli_scie,bf_projecteur=projecteur,bf_benne_beton=benne_beton,bf_crochet=crochet,bf_panneau=panneau_ch,bf_wc=wc,**{'bf_'+e:engin(e) for e in ENG})
def ecrit(P,f): P.ecrit(D+'pret/'+f,{**b.MATS,**MATS31,**MATB})
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv;A_=[a for a in sys.argv[1:] if a!='vite'];N=[n for n in KBF if not A_ or n in A_]
    for n in N:
        try: fab(P,n,KBF[n],5 if v else 18)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
    ecrit(P,'bf_kit' if not A_ else 'bf_essai');print('ECRIT',len(P.assets))
