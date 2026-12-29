"""kit_ht.py : les objets de HAUTE-TENSION, chacun pose sur z = 0.  py.sh kit_ht.py [noms] -> pret/ht_kit"""
from lib_ht import *
def roue(B,x,y,r=.5,l=.32,t=GRIS):
    """rubber tyre, metal hub: never wood"""
    s=1 if y>0 else -1;B.tube([V3(x,y-l/2,r),V3(x,y+l/2,r)],r,PE,18 if B.pres else 8,NOIR,True);B.loin or B.tube([V3(x,y+s*l/2,r),V3(x,y+s*(l/2+.03),r)],r*.56,PE,14 if B.pres else 6,t,True);B.pres and B.tube([V3(x,y+s*(l/2+.03),r),V3(x,y+s*(l/2+.08),r)],r*.2,PE,8,SOMBRE,True)
def cabine_c(B,x,t,t2=BL_):
    """the cab of a lorry, its nose at x"""
    b3(B,x-2.,x-.05,-1.22,1.22,.62,1.55,PE,"xXyYzZ",t,ch=.06);P=[(x-2.,1.55),(x-.05,1.55),(x-.45,2.75),(x-2.,2.75)]
    for s in(-1,1): quad(B,[(a,s*1.2,z) for a,z in P],(0,s,0),PE,t);quad(B,[(x-1.75,s*1.215,1.65),(x-.42,s*1.215,1.65),(x-.66,s*1.215,2.5),(x-1.75,s*1.215,2.5)],(0,s,0),VE);B.pres and(b3(B,x-1.9,x-1.55,*sorted((s*1.22,s*1.3)),1.2,1.3,PE,"xXyYzZ",SOMBRE,c=False),b3(B,x-.5,x-.3,*sorted((s*1.25,s*1.5)),1.7,2.2,PE,"xXyYzZ",SOMBRE,c=False))
    quad(B,[(x-.05,-1.2,1.55),(x-.05,1.2,1.55),(x-.45,1.2,2.75),(x-.45,-1.2,2.75)],(1,0,.3),PE,t);quad(B,[(x-.07,-1.05,1.68),(x-.07,1.05,1.68),(x-.40,1.05,2.6),(x-.40,-1.05,2.6)],(1,0,.33),VE);quad(B,[(x-2.,-1.2,1.55),(x-2.,1.2,1.55),(x-2.,1.2,2.75),(x-2.,-1.2,2.75)],(-1,0,0),PE,t);quad(B,[(x-2.,-1.2,2.75),(x-.45,-1.2,2.75),(x-.45,1.2,2.75),(x-2.,1.2,2.75)],(0,0,1),PE,t2,bute=True)
    b3(B,x-.05,x+.12,-1.22,1.22,.45,.85,PE,"xXyYzZ",SOMBRE,c=False);B.loin or[b3(B,x-.04,x+.05,*sorted((s*.75,s*1.1)),1.,1.25,PE,"xXyYzZ",BL_,c=False) for s in(-1,1)];B.pres and b3(B,x-.04,x+.03,-.6,.6,1.,1.4,PE,"xXyYzZ",SOMBRE,c=False);B.bloc(SOL,x-2.,x,-1.2,1.2,.3,2.75)
def chassis(B,x0,x1,t=SOMBRE): b3(B,x0,x1,-.55,.55,.62,.95,PE,"xXyYzZ",t,c=False);B.pres and [b3(B,(x0+x1)/2-1.1,(x0+x1)/2+1.1,*sorted((s*.6,s*1.15)),.45,.9,PE,"xXyYzZ",GRIS,c=False) for s in(-1,1)]
def essieux(B,X,t=GRIS): [roue(B,x,s*1.,.5,.34,t) for x in X for s in(-1,1)];B.loin or [B.tube([V3(x,-.9,.5),V3(x,.9,.5)],.08,PE,6,SOMBRE) for x in X]
def camion(B):
    """tanker"""
    cabine_c(B,5.4,ORANGE);chassis(B,-5.3,3.4);essieux(B,(4.,-1.6,-3.,-4.4));n=20 if B.pres else 10;B.tube([V3(-5.2,0,2.05),V3(3.,0,2.05)],1.12,PE,n,BL_,True);[B.tube([V3(x,0,2.05),V3(x+.14,0,2.05)],1.16,PE,n,ORANGE,True) for x in(-4.6,-2.1,.4,2.5)];b3(B,-4.8,2.6,-.35,.35,3.12,3.2,PE,"xXyYZ",GRIS,c=False);B.bloc(SOL,-5.2,3.,-1.1,1.1,.6,3.15);[b3(B,x-.35,x+.35,-.35,.35,3.2,3.35,PE,"xXyYZ",SOMBRE,c=False) for x in(-3.4,-.8,1.6)];eh(B,R((-1.,-1.13,2.05),(1,0,0),(0,0,1)),'kw',0,0,3.6,.6,.03);eh(B,R((-1.,1.13,2.05),(-1,0,0),(0,0,1)),'kw',0,0,3.6,.6,.03);garde(B,[(-4.8,.4,3.2),(2.6,.4,3.2)],.5,BL_,plinthe=False,bute=False) if B.pres else None
def camion2(B):
    """a lorry full of logs"""
    cabine_c(B,5.6,VERT);chassis(B,-5.6,3.6);essieux(B,(4.2,-1.8,-3.2,-4.6));b3(B,-5.6,3.3,-1.2,1.2,.95,1.1,PE,"xXyYzZ",SOMBRE,c=False);[b3(B,x-.06,x+.06,s*1.18-.06,s*1.18+.06,1.1,3.,PE,"xXyYZ",ORANGE,c=False) for x in(-5.3,-2.8,-.4,2.,3.2) for s in(-1,1)];buches(B,-5.3,3.,2.2,1.1,1.75);B.bloc(SOL,-5.6,3.3,-1.2,1.2,.6,2.9)
def camion3(B):
    """the works lorry of the electricians: box body, folded arm and basket"""
    cabine_c(B,4.6,BL_,BLEU);chassis(B,-4.4,2.8);essieux(B,(3.2,-2.1,-3.4));b3(B,-4.4,2.3,-1.22,1.22,.95,2.5,PE,"xXyYzZ",BL_,ch=.04);b3(B,-4.42,2.32,-1.24,1.24,1.35,1.7,PE,"xXyY",BLEU,c=False);[(eh(B,R((-1.,s*1.25,2.1),(-s,0,0),(0,0,1)),'nom',0,0,3.6,.56,.01),eh(B,R((-3.8,s*1.25,2.05),(-s,0,0),(0,0,1)),'danger',0,0,.6,.6,.01)) for s in(-1,1)];b3(B,-4.1,-3.1,-.5,.5,2.5,2.9,PE,"xXyYZ",ORANGE);tub(B,[(-3.6,0,2.95),(2.2,0,3.35),(-1.6,.35,3.75)],.16,ORANGE,PE,8);b3(B,-2.6,-1.5,-.1,.9,3.3,4.25,PE,"xXyYz",JAUNE);[b3(B,x-.2,x+.2,*sorted((s*1.2,s*1.5)),.02,.75,PE,"xXyYzZ",JAUNE,c=False) for x in(-.4,) for s in(-1,1)]
def buches(B,x0,x1,w,z0,h,g=1,r=.2):
    """a stack of logs along x"""
    q=random.Random(g);n=round(w/(2*r));m=max(2,round((h-2*r)/(r*1.74))+1)
    if B.loin or B.moyen:
        b3(B,x0,x1,-w/2,w/2,z0,z0+h,W_,"xXyYZ",c=False,);return
    for j in range(m):
        for i in range(n-(j%2)):
            y=-w/2+r+(i+.5*(j%2))*2*r;z=z0+r+j*r*1.74;ri=r*q.uniform(.86,1.02);d=q.uniform(-.12,.12);ext=j==m-1 or i in(0,n-1-(j%2));B.tube([V3(x0+d,y,z),V3(x1+d,y,z)],ri,W_ if ext else W_,7,0,False)
            for x,s in((x0+d,-1),(x1+d,1)): c=[(x,y+ri*math.cos(a),z+ri*math.sin(a)) for a in np.linspace(0,6.283,8)[:-1]];[quad(B,[(x,y,z),c[k],c[(k+1)%7],c[(k+1)%7]],(s,0,0),PE,OCRE if (i+j)%3 else CREME) for k in range(7)]
def bois(B,k=0):
    L=8.;h=(2.7,2.45)[k];buches(B,-3.9,3.9,1.75,.12,h,3+k,(.2,.17)[k]);[b3(B,x-.09,x+.09,s*.98-.09,s*.98+.09,-.3,h+.35,PE,"xXyYZ",(ORANGE,VERT)[k],c=False) for x in(-3.2,0,3.2) for s in(-1,1)];[b3(B,x-.12,x+.12,-1.05,1.05,-.05,.14,PE,"xXyYzZ",(ORANGE,VERT)[k],c=False) for x in(-3.2,0,3.2)];B.bloc(SOL,-4.,4.,-1.,1.,0,h)
    if B.pres: pan(B,R((-3.2,-1.08,1.7),(1,0,0),(0,0,1)),('n2','n3')[k],0,0,.5,.03);[b3(B,x,x+.7,-1.6,-1.35,0,.22,W_,"xXyYZ") for x in(1.,)]
def bobine(B,x,t,r=1.35,w=1.25):
    n=22 if B.pres else 10
    for s in(-1,1): B.tube([V3(x,s*w/2-.06,r),V3(x,s*w/2+.06,r)],r,PE,n,t,True);B.loin or B.tube([V3(x,s*(w/2+.06),r),V3(x,s*(w/2+.09),r)],r*.34,PE,12,BL_,True)
    B.tube([V3(x,-w/2,r),V3(x,w/2,r)],r*.78,PE,n,(ROUGE,SOMBRE,ORANGE)[int(abs(x))%3],True)
    if B.pres: [B.tube([V3(x+r*.8*math.cos(a),y,r+r*.8*math.sin(a)) for a in np.linspace(0,6.283,17)],.035,PE,4,NOIR) for y in np.arange(-w/2+.12,w/2-.05,.15)]
    B.bloc(SOL,x-r*.82,x+r*.82,-w/2,w/2,0,2*r)
def bobines(B):
    b3(B,-4.3,4.3,-.95,.95,-.4,.06,BB,"xXyYZ");[bobine(B,x,t) for x,t in((-2.85,BLEU),(0.,JAUNE),(2.85,VERT))];[b3(B,x-.14,x+.14,s*.55-.12,s*.55+.12,.05,.24,PE,"xXyYZ",ORANGE,c=False) for x in(-4.05,-1.42,1.42,4.05) for s in(-1,1)]
def cuve(B):
    n=20 if B.pres else 10;b3(B,-2.4,2.4,-2.4,2.4,-.25,.2,BB);[b3(B,x*1.6-.2,x*1.6+.2,y*1.6-.2,y*1.6+.2,.2,.75,PE,"xXyY",GRIS,c=False) for x in(-1,1) for y in(-1,1)];B.tour((0,0,0),[(.1,.55),(1.9,.7),(2.1,1.)],PE,n,BL_);B.tour((0,0,0),[(2.1,1.),(2.1,2.1)],PE,n,BL_);B.tour((0,0,0),[(2.11,2.1),(2.11,2.9)],PE,n,TURQ);B.tour((0,0,0),[(2.1,2.9),(2.1,4.9),(1.7,5.3),(.05,5.5)],PE,n,BL_);B.bloc(SOL,-1.75,1.75,-1.75,1.75,.2,5.3);B.bloc(SOL,-2.05,2.05,-.9,.9,.2,5.);B.bloc(SOL,-.9,.9,-2.05,2.05,.2,5.)
    B.loin or [tub(B,[(2.2,s*.22,.2),(2.2,s*.22,5.4)],.03,JAUNE,PE,5) for s in(-1,1)];B.pres and [tub(B,[(2.2,-.22,z),(2.2,.22,z)],.02,JAUNE,PE,4) for z in np.arange(.5,5.3,.32)];tub(B,[(0,-1.9,1.2),(0,-2.35,1.2),(0,-2.35,0.)],.16,TURQ,PE,8);pan(B,R((0,-2.13,3.6),(1,0,0),(0,0,1)),'danger',0,0,.9,.05)
def cuve2(B):
    n=20 if B.pres else 10;b3(B,-3.8,3.8,-1.2,1.2,-.25,.12,BB);[b3(B,x-.25,x+.25,-1.1,1.1,.1,1.05,BB) for x in(-2.4,2.4)];B.tube([V3(-3.4,0,1.95),V3(3.4,0,1.95)],1.35,PE,n,CREME,True);[B.tube([V3(s*a,0,1.95),V3(s*b_,0,1.95)],r_,PE,n,CREME,True) for s in(-1,1) for a,b_,r_ in((3.4,3.52,1.24),(3.52,3.62,1.02),(3.62,3.69,.7))];[B.tube([V3(x-.12,0,1.95),V3(x+.12,0,1.95)],1.39,PE,n,ROUGE,True) for x in(-2.4,0,2.4)];B.bloc(SOL,-3.6,3.6,-1.2,1.2,.1,3.2);B.tour((1.2,0,3.2),[(.4,0),(.4,.35),(.05,.4)],PE,10,ROUGE);eh(B,R((0,-1.36,1.95),(1,0,0),(0,0,1)),'eau',1.2,0,2.,.3,.04);tub(B,[(-1.2,-.9,1.),(-1.2,-1.5,1.),(-1.2,-1.5,0.)],.12,ROUGE,PE,8)
def mur_b(B,k=0):
    """a wall of concrete slabs between posts, planted at its foot"""
    L=9.2;H=2.75
    for i in range(3):
        x0=-L/2+.1+i*3.03;q=(i==1);b3(B,x0,x0+2.94,-.09,.09,-.3,H-(.0 if (i+k)%3 else .35),(TC,CB,CJ)[(k+i)%3] if k else TC,"xXyYZ");B.loin or b3(B,x0,x0+2.94,-.1,.1,1.7,2.05,PE,"yY",(BLEU,ORANGE)[k],c=False)
    [b3(B,x-.16,x+.16,-.18,.18,-.4,H+.12,BB,"xXyYZ") for x in(-L/2,-L/2+3.05,-L/2+6.1,L/2)]
    if not B.loin:
        for s in(-1,1): r=R((0,s*.1,0),(-s,0,0),(0,0,1));sale2(B,r.a(-L/2,0,0),L,0,H,k+s+2,());eh(B,r,('danger','grimper')[k],(2.8,0.)[k],1.1,(.8,2.4)[k])
        for x,y in((-3.4,-.55),(2.6,.5)): touffe(B,x,y,0,1.1,.42,.9,k+int(x))
def mur_r(B,k=0):
    """two slabs across half of the road: the check-points"""
    H=2.75;[b3(B,x0,x0+2.94,-.12,.12,0,H,(TC,CJ)[(i+k)%2],"xXyYZ") for i,x0 in enumerate((-3.,.06))];[b3(B,x-.2,x+.2,-.34,.34,0,.5,BB,"xXyYZ") for x in(-2.6,-.4,.4,2.6)];[b3(B,x-.14,x+.14,-.18,.18,0,H+.1,BB,"xXyYZ") for x in(-3.05,0,3.05)]
    if not B.loin:
        for s in(-1,1): r=R((0,s*.125,0),(-s,0,0),(0,0,1));[eh(B,r,'raies',x,1.05,2.8,.34,.01) for x in(-1.53,1.53)];eh(B,r,('danger','grimper')[k],-1.5,1.9,(.8,2.2)[k],None,.01);sale2(B,r.a(-3.,0,0),6.,0,H,k+s+5,())
def groupe(B,t=JAUNE):
    b3(B,-3.05,3.05,-1.15,1.15,-.4,.15,BB);b3(B,-2.9,2.9,-1.05,1.05,.15,2.55,PE,"xXyYzZ",t,ch=.05);b3(B,-2.95,2.95,-1.1,1.1,2.55,2.66,PE,"xXyYzZ",SOMBRE)
    if not B.loin:
        for s in(-1,1): r=R((0,s*1.05,0),(-s,0,0),(0,0,1));[B.boite(r,x-.55,x+.55,.5,2.3,0,.03,PE,"xXyYZ",SOMBRE) for x in(-1.9,-.6)];B.pres and [B.boite(r,x-.5,x+.5,z,z+.05,.03,.07,PE,"xXyYZ",t) for x in(-1.9,-.6) for z in np.arange(.6,2.25,.18)];eh(B,r,'danger',1.,1.6,.7,None,.02);eh(B,r,'kw',1.6,.7,2.2,None,.02)
    tub(B,[(1.9,0,2.66),(1.9,0,3.4),(2.2,0,3.55)],.14,GRIS,PE,8);tub(B,[(-2.95,.5,.8),(-3.4,.5,.8),(-3.4,.5,-.1)],.09,NOIR,PE,6)
def tuyaux(B):
    n=20 if B.pres else 9;[b3(B,x-.12,x+.12,-1.75,1.75,-.1,.12,WC) for x in(-2.4,0,2.4)]
    for y,z,t in((-1.12,.72,TUR),(0.,.72,BLC),(1.12,.72,TUR),(-.56,1.7,BLC),(.56,1.7,TUR)):
        B.tube([V3(-3.5,y,z+.1),V3(3.5,y,z+.1)],.55,t,n);B.tube([V3(-3.49,y,z+.1),V3(3.49,y,z+.1)][::-1],.46,PE,n,SOMBRE);B.loin or [B.tube([V3(s*3.3,y,z+.1),V3(s*3.52,y,z+.1)],.6,PE,n,JAUNE) for s in(-1,1)]
    B.bloc(SOL,-3.5,3.5,-1.65,1.65,0,1.3);B.bloc(SOL,-3.5,3.5,-1.05,1.05,1.3,2.35);[b3(B,x-.15,x+.15,*sorted((s*1.68,s*1.9)),0,.35,WC,c=False) for x in(-2.4,0,2.4) for s in(-1,1)]
def rotor(B):
    """a spare rotor on its cradles"""
    n=24 if B.pres else 10;[b3(B,x-.35,x+.35,-1.15,1.15,-.3,.9,PE,"xXyYzZ",BLEU) for x in(-2.9,2.9)];B.tube([V3(-3.6,0,1.35),V3(3.6,0,1.35)],.28,PE,12,GRIS,True)
    for i in range(9): r_=.62+.62*abs(i-4)/4;x=-2.+i*.5;B.tube([V3(x-.07,0,1.35),V3(x+.07,0,1.35)],r_,PE,n,(GRIS,BL_)[i%2],True);B.pres and [B.tube([V3(x-.02,r_*.8*math.cos(a),1.35+r_*.8*math.sin(a)),V3(x+.02,(r_+.1)*math.cos(a+.08),1.35+(r_+.1)*math.sin(a+.08))],.03,PE,3,CIELP) for a in np.arange(0,6.28,.26)]
    B.bloc(SOL,-2.4,2.4,-1.,1.,.1,2.5);[b3(B,x-.4,x+.4,-1.3,1.3,.12,.3,PE,"xXyYzZ",JAUNE,c=False) for x in(-2.9,2.9)]
def remorque(B):
    """a low trailer with a transformer on it, flat on its wheels, resting on its legs"""
    b3(B,-5.6,4.2,-1.4,1.4,.72,1.02,PE,"xXyYzZ",ROUGE);essieux(B,(-4.9,-3.8,-2.7),BL_);[b3(B,x-.12,x+.12,s*1.05-.12,s*1.05+.12,0,.75,PE,"xXyYzZ",GRIS) for x in(3.4,) for s in(-1,1)];b3(B,4.2,5.7,-.5,.5,.85,1.02,PE,"xXyYzZ",ROUGE);b3(B,5.3,5.6,-.15,.15,0,.86,PE,"xXyYzZ",GRIS)
    r0=dict(z=1.02-.28);transfo(B,-.6,0,.76,0,VTENDRE,'t3');[eh(B,R((-5.61,0,.86),(0,-1,0),(0,0,1)),'raies',0,0,2.6,.26,.01)]
def armoires(B):
    b3(B,-2.2,2.2,-.45,.45,-.3,.12,BB)
    for i,t in enumerate((CIELP,BL_,CIELP,VTENDRE)): x=-1.55+i*1.03;b3(B,x-.5,x+.5,-.35,.35,.12,2.1+.12*(i%2),PE,"xXyYZ",t);eh(B,R((x,-.355,1.5),(1,0,0),(0,0,1)),('pup','danger','pup','e3')[i],0,0,(.8,.5,.8,.8)[i],.4,.01);B.pres and b3(B,x+.36,x+.4,-.4,-.35,.9,1.15,PE,"xXyYzZ",SOMBRE,c=False)
def haie(B,g=0):
    """one length of the hedge of the road: one tier, uneven, leaves down to the ground"""
    q=random.Random(g+11);n=(9,5,3)[0 if B.pres else 1 if B.moyen else 2];X=np.linspace(-1.75,1.75,n)
    for i,x in enumerate(X): touffe(B,x,q.uniform(-.08,.08),-.3,.62 if n>5 else .9,.66,q.uniform(1.75,2.15),g*9+i,q.uniform(0,180),HF)
    B.bloc(SOL,-2.1,2.1,-.5,.5,-.1,1.75)
def bosquet(B,g=0):
    """a clump on a small mound: low bushes round two boulders"""
    q=random.Random(g+5);L_=[(-2.2,.2,1.05,.8,1.7),(-.7,-.35,1.1,.9,2.1),(.9,.3,1.1,.85,1.85),(2.2,-.2,1.,.75,1.55),(0.,.9,.9,.6,1.2),(1.7,-1.,.8,.55,1.1),(-1.6,1.05,.8,.55,1.05)]
    for i,(x,y,a,b_,h) in enumerate(L_ if not B.loin else L_[:4]): touffe(B,x*(1 if g==0 else -1),y,-.2,a,b_,h*(1.06 if g else 1.),g*7+i,q.uniform(0,90),HF)
    B.bloc(SOL,-2.9,2.9,-.75,.75,-.1,1.6);B.bloc(SOL,-1.6,1.8,-1.1,1.2,-.1,1.05)
    if not B.loin:
        for x,y,s in((3.1,.9,.55),(-3.,-1.,.65)):
            V=[];n=7;K=[(1.,-.3),(1.08,.25),(.8,.75),(.3,1.05)];V=[(x+s*r_*math.cos(6.283*i/n+j*.3)*q.uniform(.85,1.15),y+s*r_*.8*math.sin(6.283*i/n+j*.3)*q.uniform(.85,1.15),s*z) for j,(r_,z) in enumerate(K) for i in range(n)];X=[t for j in range(3) for i in range(n) for t in((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n),(j*n+i,(j+1)*n+(i+1)%n,(j+1)*n+i))]+[(3*n,3*n+i,3*n+i+1) for i in range(1,n-1)];V=np.array(V);B.tri(MC,V,lisse(V,X),V[:,[0,2]]/2.,0,X);B.bloc(SOL,x-s*.8,x+s*.8,y-s*.65,y+s*.65,-.1,s)
def lampadaire(B):
    b3(B,-.22,.22,-.22,.22,-.2,.3,BB);tub(B,[(0,0,.2),(0,0,6.2),(.25,0,6.7),(1.3,0,6.85)],.07,BLEU,PE,8);b3(B,.9,1.75,-.16,.16,6.74,6.86,PE,"xXyYzZ",BL_,c=False);B.bloc(SOL,-.12,.12,-.12,.12,0,6.);B.lampes.append((1.3,0,6.5,(1.9,1.6,1.15),13.,True))
def banc_(B): [b3(B,x-.12,x+.12,-.25,.25,-.1,.42,BB) for x in(-.75,.75)];b3(B,-1.,1.,-.25,.25,.42,.5,W_,"xXyYzZ");b3(B,-1.,1.,.22,.28,.62,.95,W_,"xXyYzZ");B.pres and [b3(B,x-.03,x+.03,.2,.26,.4,.95,PE,"xXyYZ",SOMBRE,c=False) for x in(-.75,.75)]
def bac(B): b3(B,-1.1,1.1,-.45,.45,-.1,.55,BLC,"xXyYZ");B.loin or b3(B,-1.13,1.13,-.48,.48,.45,.56,PE,"xXyYzZ",ORANGE,c=False);touffe(B,0,0,.5,.95,.36,.75,4);B.pres and [B.tour((x,y,1.02+.12*(i%3)),[(.02,-.2),(.09,0),(.05,.07)],PE,6,(ROUGE,JAUNE,ROSE)[i%3]) for i,(x,y) in enumerate(((-.8,.1),(-.5,-.2),(-.15,.2),(.2,-.15),(.5,.18),(.8,-.1)))]
def chantier(B):
    """red and white barriers"""
    for x in(-1.05,1.05): [b3(B,x-.95,x+.95,-.03,.03,z,z+.22,PE,"xXyYzZ",(ROUGE,BL_)[k],c=False) for k,z in enumerate((.45,.8))];B.loin or [eh(B,R((x,s*.031,.91),(-s,0,0),(0,0,1)),'raies',0,0,1.8,.2,.004) for s in(-1,1)];[b3(B,x+u-.04,x+u+.04,-.3,.3,0,.06,PE,"xXyYZ",SOMBRE,c=False) for u in(-.8,.8)];[b3(B,x+u-.03,x+u+.03,-.05,.05,0,1.05,PE,"xXyYZ",GRIS,c=False) for u in(-.8,.8)]
    B.bloc(SOL,-2.,2.,-.08,.08,0,1.05)
def palette_i(B): [b3(B,-.6,.6,y-.08,y+.08,0,.1,WC,c=False) for y in(-.42,0,.42)];b3(B,-.6,.6,-.5,.5,.1,.15,WC);[isol(B,x,y,.15,1.,.17,(BRUN,CIELP)[k%2]) for k,(x,y) in enumerate(((-.35,-.25),(0.,-.25),(.35,-.25),(-.35,.25),(0.,.25),(.35,.25)))];B.bloc(SOL,-.5,.5,-.42,.42,0,1.1)
KHT=dict(ht_bois=bois,ht_bois2=lambda B:bois(B,1),ht_camion=camion,ht_camion2=camion2,ht_camion3=camion3,ht_bobines=bobines,ht_cuve=cuve,ht_cuve2=cuve2,ht_mur=mur_b,ht_mur2=lambda B:mur_b(B,1),ht_groupe=groupe,ht_barrage=mur_r,ht_barrage2=lambda B:mur_r(B,1),ht_tuyaux=tuyaux,ht_rotor=rotor,ht_remorque=remorque,ht_armoires=armoires,ht_haie=haie,ht_haie2=lambda B:haie(B,1),ht_haie3=lambda B:haie(B,2),ht_bosquet=bosquet,ht_bosquet2=lambda B:bosquet(B,1),ht_lampe=lampadaire,ht_banc=banc_,ht_bac=bac,ht_chantier=chantier,ht_isolateurs=palette_i)
if __name__=='__main__':
    P=Paquet();A=sys.argv[1:]
    for n in KHT:
        if A and n not in A: continue
        try: fab(P,n,KHT[n],10)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-420:],flush=True)
    ecrit(P,'ht_kit' if not A else '../essai/ht_kit_essai')
