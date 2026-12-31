"""lib_vt.py : outils des batiments et du mobilier de VERTIGE, au-dessus du kit du chantier (kit_bf.py) : crepis colores, fenetres, vitrines, stores, balcons, meubles."""
import re
from kit_bf import *
import kit31,kit_bf,base
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/gare30/'
_s=open(D+'../beton/donnees/bat_bf.py',encoding='utf8').read();exec('def volees'+_s.split('def volees')[1].split('def ronde')[0].replace('x3=x2+1.15','x3=x2+1.4'))
MATV={};VT='ind_signes_vt'
def _v(n,c,k,r=None,fil=None):
    MATV[n]=dict(couleur='vt_%s_col.webp'%c,**(dict(relief=r+'_nor.webp',rugosite_metal=r+'_arm.webp') if r else {}),rugosite=.9,metal=0.,verre=False);COTE[n]=k
    if fil: FIL[n]=fil
CR={c:'ind_vt_'+c for c in('jaune','corail','bleu','menthe','blanc','rose')}
for c in CR: _v(CR[c],c,3.4,'tf_chaux')
DL,CA,PV,TO_,PQ_='ind_vt_dalle','ind_vt_carreau','ind_vt_pave','ind_vt_toit','ind_vt_parquet'
_v(DL,'dalle',3.,'vt_dalle');_v(CA,'carreau',2.4,'vt_carreau');_v(PV,'pave',1.6,'vt_pave');_v(TO_,'toit',3.);_v(PQ_,'parquet',1.8,'tf_bois','v');_v(VT,'signes',1.);base.SANS=tuple(base.SANS)+(VT,)
MATV['ind_vt_feuille']=dict(couleur='vt_feuille_col.webp',relief='vt_feuille_nor.webp',rugosite_metal='vt_feuille_arm.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_vt_feuille']=1.1;HF='ind_vt_feuille'
VE='ind_verre_wire glass';ROSE,JPALE,CIELP,VTENDRE,BL_=16,17,18,19,20
CV={**{'e%d'%i:(i%2*512,i//2*80,512,80) for i in range(12)},'hotel':(0,480,512,96),'halle':(512,480,512,96),'parking':(0,576,512,80),'toits':(512,576,512,80),'P':(0,656,128,128),**{s:(128*i+128,656,128,64) for i,s in enumerate(('N1','N2','N3','sortie','bus','ligne','taxi'))},**{s:(128*i+128,720,128,64) for i,s in enumerate(('ouvert','ferme','soldes','louer','menu','caisse','accueil'))},**{'a%d'%i:(i*170+1,785,167,237) for i in range(6)}}
CV.update({'e%d'%(i+12):(i%2*512,1024+i//2*64,512,64) for i in range(8)});CV.update({'a%d'%(i+6):(i*170+1,1535,167,237) for i in range(6)});CV.update(tag0=(0,1281,330,250),tag1=(332,1281,270,250),tag2=(604,1281,250,250),tag3=(856,1281,166,250),fis0=(0,1780,200,260),fis1=(204,1780,200,260),fis2=(408,1780,200,260),coul0=(612,1780,200,260),coul1=(816,1780,200,260))
def en(B,r,k,x,y,w,h=None,dz=.012):
    a,b_,cw,ch=CV[k];h=h or w*ch/cw
    if B.loin and w*h<2.5 or B.moyen and w*h<.4: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/2048,(a+cw-1)/1024,(b_+ch-1)/2048;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],VT,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def bx(B,r,x0,x1,y0,y1,z0,z1,m,f="xXyYZ",t=0,c=False,fil=None): B.boite(r,x0,x1,y0,y1,z0,z1,m,f,t,fil=fil);c and B.bloc(r,x0,x1,y0,y1,z0,z1,"xXyYZ")
# ---------- ouvertures ----------
def fen(B,r,q,t=BL_,ouvert=False,ep=.25,g=0,volet=None,croise=1):
    """a window: frame, one or two leaves, sill, shutters. open: the leaves are turned inside, one shoots through"""
    a0,a1,b0,b1=q
    if B.loin: return
    f=r.a(0,0,-ep*.55);m=.06;F="Zz" if B.pres else "Z"
    for x0,x1,y0,y1 in((a0,a1,b0,b0+m),(a0,a1,b1-m,b1),(a0,a0+m,b0+m,b1-m),(a1-m,a1,b0+m,b1-m)): B.boite(f,x0,x1,y0,y1,-.035,.035,PE,F+("Y" if y0==b0 else ""),t)
    if ouvert and B.pres:
        for s,x in((1,a0+m),(-1,a1-m)):
            w=(a1-a0)/2-m;h=f.a(x,0,-.02).ry(s*math.radians(74+g*7%22) if s>0 else -math.radians(74+g*11%22));u0,u1=sorted((0,s*w));[B.boite(h,*b,-.018,.018,PE,"Zz",t) for b in((u0,u1,b0+m,b0+m+.05),(u0,u1,b1-m-.05,b1-m),(u0,u0+.05,b0+m,b1-m),(u1-.05,u1,b0+m,b1-m))];B.face(h,[(u0,b0+m),(u1,b0+m),(u1,b1-m),(u0,b1-m)],VE)
    else:
        B.face(f,[(a0,b0),(a1,b0),(a1,b1),(a0,b1)],VE)
        if B.pres:
            for i in range(1,croise+1): x=a0+(a1-a0)*i/(croise+1);B.boite(f,x-.035,x+.035,b0+m,b1-m,-.03,.03,PE,"Zz",t)
        B.pres and B.bloc(f,a0,a1,b0,b1,-.03,.03,"zZ")
    if b0>.4 and (b0%1)>=0: B.boite(r,a0-.08,a1+.08,b0-.09,b0,-.02,.10,BB,"xXyYZ")
    if volet is not None:
        w=min((a1-a0)/2,.62)
        for s,x in((-1,a0-.03),(1,a1+.03)): u0,u1=sorted((x,x+s*w));B.boite(r,u0,u1,b0-.02,b1+.02,.02,.06,PE,"xXyYZ",volet);B.pres and [B.boite(r,u0+.06,u1-.06,y,y+.03,.06,.075,PE,"yYZ",volet) for y in np.linspace(b0+.2,b1-.2,4)]
def store(B,r,a0,a1,h,t=ROUGE,l=1.35,g=0):
    """an awning of cloth in stripes"""
    n=max(3,round((a1-a0)/.5)) if B.pres else 1;p=lambda x,k:r.p(x,h-.62*k,.06+l*k);N=N3(r.y*l+r.z*.62)
    for i in range(n):
        x0,x1=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;c=t if i%2==0 else BL_;Q=[p(x0,1),p(x1,1),p(x1,0),p(x0,0)];U=np.array([(0,1),(.5,1),(.5,0),(0,0)])*.8;B.tri('ind_toile',np.array(Q),N,U,c);B.tri('ind_toile',np.array(Q[::-1])-N*.01,-N,U,c);q0=[r.p(x0,h-.86,.06+l),r.p(x1,h-.86,.06+l),r.p(x1,h-.62,.06+l),r.p(x0,h-.62,.06+l)];B.tri('ind_toile',np.array(q0),r.z,U*.4,c);B.pres and B.tri('ind_toile',np.array(q0[::-1])-r.z*.01,-r.z,U*.4,c)
    if B.pres: [B.tube([r.p(x,h-.62,.05+l),r.p(x,h-.75,.06)],.014,PE,4,GRIS) for x in(a0+.04,a1-.04)];B.bute([p(a0,1),p(a1,1),p(a1,0),p(a0,0)])
def vitrine(B,r,q,t=SOMBRE,casse=False,ep=.25,g=0):
    a0,a1,b0,b1=q
    if B.loin: return
    f=r.a(0,0,-.10);y1=b0+(.02 if casse else .5);m=.07
    if not casse: B.boite(f,a0,a1,b0,y1,-.05,.05,PE,"YZz",t);B.pres and [B.boite(f,a0+(a1-a0)*(i+.12)/2,a0+(a1-a0)*(i+.88)/2,b0+.1,y1-.08,.05,.065,PE,"xXyYZ",t) for i in(0,1)]
    for x0,x1,z0,z1 in((a0,a0+m,y1,b1),(a1-m,a1,y1,b1),(a0,a1,b1-m,b1),(a0+m,a1-m,b1-.62,b1-.56)): B.boite(f,x0,x1,z0,z1,-.04,.05,PE,"xXyYZz" if B.pres else "Z",t)
    if casse:
        if B.pres:
            k=random.Random(g)
            for i in range(9): x=a0+m+(a1-a0-2*m)*i/9;l=k.uniform(.08,.55);z=b1-.62;B.face(f,[(x,z),(x+k.uniform(.0,.3),z-l),(x+.33,z)],VE)
            for i in range(10): B.face(R(r.p(k.uniform(a0+.2,a1-.2),b0+.012+i*.001,k.uniform(-.8,1.1)),r.x,-r.z),[(0,0),(k.uniform(.08,.3),.05),(.1,k.uniform(.1,.25))],VE)
        B.face(f,[(a0,b1-.56),(a1,b1-.56),(a1,b1),(a0,b1)],VE);B.bloc(f,a0,a1,b1-.6,b1,-.03,.03,"zZy")
    else:
        B.face(f,[(a0,y1),(a1,y1),(a1,b1),(a0,b1)],VE);B.bloc(f,a0,a1,b0,b1,-.03,.04,"zZY")
        if B.pres and (a1-a0)>2.2: x=(a0+a1)/2;B.boite(f,x-.03,x+.03,y1,b1-.6,-.03,.04,PE,"xXZz",t)
        if B.pres and g%3!=1: en(B,f,('ouvert','soldes','menu','louer','ferme')[g%5],a0+.7,b0+1.75,.62,dz=.012)
def balcon(B,r,a0,a1,z,style=0,t=ROUGE,l=1.15,g=0):
    B.boite(r,a0,a1,z-.18,z-.01,0,l,BB,"xXyYZ");B.pres and B.bloc(r,a0,a1,z-.18,z-.01,0,l,"xXyYZ")
    P=[(a0+.04,.0),(a0+.04,l-.05),(a1-.04,l-.05),(a1-.04,.0)]
    for (x0,d0),(x1,d1) in zip(P,P[1:]):
        p,q=r.p(x0,z,d0),r.p(x1,z,d1);L=np.linalg.norm(q-p);e=(q-p)/L
        if style==1 or B.loin: B.boite(R(p,e,V3(0,0,1)),0,L,.02,.98,-.03,.03,PE if style!=2 else VE,"YzZ" if B.pres else "zZ",t);B.pres and B.bloc(R(p,e,V3(0,0,1)),0,L,0,1.,-.03,.03,"zZY")
        else:
            B.boite(R(p,e,V3(0,0,1)),0,L,.94,1.,-.025,.025,PE,"yYzZ",t);B.pres and (B.bute_barre(p+V3(0,0,.97),q+V3(0,0,.97),.03),B.bute_barre(p+V3(0,0,.5),q+V3(0,0,.5),.03))
            if style==2: B.boite(R(p,e,V3(0,0,1)),.05,L-.05,.10,.90,-.008,.008,VE,"zZ")
            elif B.pres: n=max(2,round(L/.24));[B.boite(R(p+(q-p)*i/n,e,V3(0,0,1)),-.011,.011,0,.95,-.011,.011,PE,"xXzZ",t) for i in range(1,n)];B.boite(R(p,e,V3(0,0,1)),0,L,.07,.11,-.015,.015,PE,"YzZ",t)
            else: B.boite(R(p,e,V3(0,0,1)),0,L,.30,.50,-.01,.01,PE,"zZ",t)
def offset(P,l):
    n=len(P);o=[]
    for i in range(n):
        a,b_,c=[np.array(q,float) for q in(P[i-1],P[i],P[(i+1)%n])];u=(b_-a)/np.linalg.norm(b_-a);v=(c-b_)/np.linalg.norm(c-b_);n1,n2=np.array([u[1],-u[0]]),np.array([v[1],-v[0]]);m=n1+n2;m/=np.linalg.norm(m);o.append(tuple(b_+m*l/max(.6,m@n1)))
    return o
def trottoir(B,P,l=2.5,z=-.02): return      # regle 11 : le sol du lieu vient jusqu'au mur
def _trottoir_ancien(B,P,l=2.5,z=-.02):
    """the pavement round a house, its kerb of stone"""
    Q=offset(P,l)
    for i in range(len(P)):
        p,q,a,b_=P[i],P[(i+1)%len(P)],Q[i],Q[(i+1)%len(P)];n=max(1,round(math.dist(a,b_)/2.6)) if not B.loin else 1;f=lambda u,v,t:(u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t,z);[quad(B,[f(p,q,k/n),f(a,b_,k/n),f(a,b_,(k+1)/n),f(p,q,(k+1)/n)],(0,0,1),DL,bute=True) for k in range(n)];r,L=repere(a,b_);B.boite(r,-.05,L+.05,z-.9,z+.03,-.02,.16,BB,"yYZ" if B.pres else "YZ");B.bloc(r,0,L,z-.9,z+.03,-.02,.16,"YZ")
def pots(B,x,y,z,g=0,h=.9,a=0,l=.9):
    """a box of plants"""
    r=sols(x,y,z,a);bx(B,r,-l/2,l/2,-.22,.22,0,.42,(PE,W_,BB)[g%3],"xXyYZ",(OCRE,0,0)[g%3],True)
    if not B.loin: touffe(B,x,y,z+.42,l*.52,.34,h-.42,g,a)
def touffe(B,x,y,z,rx,ry,h,g=0,a=0,m=None):
    """a loose bush: three or four rough lobes of different heights"""
    q=random.Random(g*17+int(x*3));c,s=math.cos(math.radians(a)),math.sin(math.radians(a));nl=max(2,round(rx/max(ry,.2))+1) if B.pres else 1
    for e in range(nl):
        o=(e-(nl-1)/2)/max(1,nl-1)*rx*1.25 if nl>1 else 0;w=(ry*q.uniform(.95,1.25),ry*q.uniform(.9,1.15)) if nl>1 else (rx,ry);H_=h*q.uniform(.72,1.08);V=[];U=[];n,k=(8,4) if B.pres else (6,2);cx,cy=o+q.uniform(-.05,.05),q.uniform(-.06,.06)
        for j in range(k+1):
            f=j/k;p=(.72+.55*math.sin(math.pi*min(1,f*1.02)**.8))*(1. if j<k else .28)*(.8 if j==0 else 1)
            for i in range(n): t=2*math.pi*(i+.5*(j%2))/n;d=1+q.uniform(-.2,.2);u,v=cx+math.cos(t)*w[0]*p*d,cy+math.sin(t)*w[1]*p*d;V.append((x+u*c-v*s,y+u*s+v*c,z+H_*f*(1+q.uniform(-.07,.07))));U.append((i*2.4*w[0]/n,-f*H_))
        X=[t for j in range(k) for i in range(n) for t in((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n),(j*n+i,(j+1)*n+(i+1)%n,(j+1)*n+i))]+[(k*n,k*n+i,k*n+i+1) for i in range(1,n-1)];V=np.array(V);B.tri(m or HF,V,lisse(V,X),np.array(U)/COTE[HF],0,X)
def sale2(B,r,L,z0,z1,g=0,T=(),pied=True):
    """dirt: at the foot of the house only, and a few pale streaks from the cornice"""
    if not B.pres: return
    q=random.Random(g*7+1);x=.4+q.random()*1.5
    while pied and x<L-1.:
        w=q.uniform(1.6,2.6);all(x+w*.4<t[0] or x-w*.4>t[1] or t[2]>z0+.8 for t in T) and sg(B,r,'bas',x,z0+.33,min(w,L-.1),q.uniform(.45,.7),.012);x+=w*q.uniform(1.2,2.2)
    x=.8+q.random()*4
    while x<L-.6: h=q.uniform(.7,1.3);all(x+.4<t[0] or x-.4>t[1] or t[3]<z1-h for t in T) and sg(B,r,'coule',x,z1-h/2-.03,q.uniform(.4,.8),h,.014);x+=q.uniform(4.,8.)
# ---------- meubles, dos vers +y quand a = 0 ----------
def _m(B,x,y,z,a): return sols(x,y,z,a)
def canape(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-1.,1.,-.42,.42,.08,.42,'ind_toile',"xXyYZ",t,True);bx(B,r,-1.,1.,.2,.45,.42,.86,'ind_toile',"xXyYZ",t,True);[bx(B,r,u,v,-.42,.3,.42,.62,'ind_toile',"xXyYZ",t) for u,v in((-1.,-.8),(.8,1.))]
def lit(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.8,.8,-1.,1.,.06,.34,W_,"xXyYZ",0,True);bx(B,r,-.76,.76,-.97,.92,.34,.54,'ind_toile',"xXyYZ",BL_,True);bx(B,r,-.79,.79,-.99,.35,.42,.58,'ind_toile',"xXyYZ",t);[bx(B,r,u-.3,u+.3,.5,.86,.54,.66,'ind_toile',"xXyYZ",BL_) for u in(-.38,.38)];bx(B,r,-.85,.85,.95,1.02,0,1.05,W_,"xXyYZ")
def tab(B,x,y,z,a,t,L=1.5,ch=4):
    r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.4,.4,.70,.75,W_,"xXyYzZ");B.bloc(r,-L/2,L/2,-.4,.4,.0,.75,"xXyYZ");[bx(B,r,u-.03,u+.03,v-.03,v+.03,0,.7,PE,"xXyY",SOMBRE) for u in(-L/2+.08,L/2-.08) for v in(-.32,.32)]
    for i in range(ch): s=1 if i%2 else -1;chaise_(B,*r.p((i//2-.5)*.8+(.1 if i%3 else -.06),s*.66,0)[:2],z,a+(0 if s>0 else 180)+(i*37%30-15),t)
def chaise_(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.21,.21,-.21,.21,.42,.46,PE,"yZ",t);bx(B,r,-.21,.21,.18,.21,.5,.88,PE,"yYZ",t);[bx(B,r,u-.012,u+.012,-.19,.19,.02,.42,PE,"xX",SOMBRE) for u in(-.19,.19)]
def meuble(B,x,y,z,a,t,L=1.8,H=1.9,n=4,plein=1,prof=.4):
    """shelves with things on them"""
    r=_m(B,x,y,z,a);q=random.Random(int(x*31+y*7+z));p=prof/2;[bx(B,r,u,u+.03,-p,p,0,H,W_,"xXyYZ") for u in(-L/2,L/2-.03)];bx(B,r,-L/2,L/2,p-.02,p,0,H,W_,"yYZ");[bx(B,r,-L/2,L/2,-p,p,h,h+.03,W_,"yzZ") for h in np.linspace(.08,H-.04,n)];B.bloc(r,-L/2,L/2,-p,p,0,H,"xXyYZ")
    if plein:
        for h in np.linspace(.08,H-.04,n)[:-1]:
            u=-L/2+.08
            while u<L/2-.3: w=q.uniform(.24,.6);q.random()<.7 and bx(B,r,u,u+w-.03,-p+.03,p-.06,h+.03,h+.03+q.uniform(.16,.36),PE,"XyZ",q.choice((ROUGE,BLEU,VERT,CREME,ORANGE,JPALE,CIELP,VTENDRE,ROSE)));u+=w
def gondole(B,x,y,z,a,t,L=3.2): r=_m(B,x,y,z,a);meuble(B,*r.p(0,-.21,0)[:2],z,a,t,L,1.75,4);meuble(B,*r.p(0,.21,0)[:2],z,a+180,t,L,1.75,4)
def comptoir(B,x,y,z,a,t,L=2.4): r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.3,.3,0,.98,PE,"xXyY",t,False);bx(B,r,-L/2-.04,L/2+.04,-.36,.34,.98,1.04,W_,"xXyYzZ");B.bloc(r,-L/2,L/2,-.33,.33,0,1.04,"xXyYZ");bx(B,r,.3,.72,-.15,.2,1.04,1.32,PE,"xXyYZ",SOMBRE);[bx(B,r,-L/2+.1+i*.55,-L/2+.55+i*.55,-.33,-.3,.12,.86,PE,"xXyYZ",BL_) for i in range(int((L-.1)/.55))]
def cuisine(B,x,y,z,a,t,L=2.6): r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.3,.3,.08,.88,PE,"xXyYZ",BL_,True);bx(B,r,-L/2,L/2,-.32,.3,.88,.92,W_,"xXyYZ");bx(B,r,-L/2,L/2-.7,-.05,.3,1.5,2.15,PE,"xXyYzZ",t,True);bx(B,r,L/2+.05,L/2+.7,-.34,.3,0,1.8,PE,"xXyYZ",BL_,True);[bx(B,r,-L/2+.06+i*.6,-L/2+.6+i*.6,-.32,-.3,.16,.82,PE,"xXyYZ",t) for i in range(int(L/.6))]
def bureau(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.8,.8,-.38,.38,.7,.74,W_,"xXyYzZ");[bx(B,r,u,u+.4,-.3,.34,0,.7,PE,"xXyY",GRIS) for u in(-.76,.36)];B.bloc(r,-.8,.8,-.38,.38,0,.74,"xXyYZ");bx(B,r,-.35,.25,.08,.12,.82,1.2,PE,"xXyYZ",SOMBRE);bx(B,r,-.08,-.0,.06,.14,.74,.9,PE,"xXy",SOMBRE);chaise_(B,*r.p(0,-.72,0)[:2],z,a+170,t)
def cartons(B,x,y,z,a,t): r=_m(B,x,y,z,a);[bx(B,r.a(u,v,h).rz(g_),-w/2,w/2,-w*.38,w*.38,0,e,WC,"xXyYZ",0,True) for u,v,h,g_,w,e in((-.3,0,0,.1,.7,.5),(.45,.1,0,-.2,.6,.45),(-.2,.02,.5,.4,.55,.4))]
def tapis(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-1.3,1.3,-.9,.9,0,.012,'ind_toile',"xXyYZ",t);bx(B,r,-1.1,1.1,-.7,.7,.012,.016,'ind_toile',"Z",BL_)
TAILLE={canape:(1.05,.5),lit:(.88,1.05),tab:(1.0,1.0),meuble:(.95,.24),gondole:(1.7,.5),comptoir:(1.3,.4),cuisine:(1.75,.4),bureau:(.85,.95),cartons:(.8,.4),pots:(.5,.3)}
def ecrit(P,f): P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
