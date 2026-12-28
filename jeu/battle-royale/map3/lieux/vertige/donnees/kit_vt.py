"""kit_vt.py : le mobilier de ville de VERTIGE. x devant/long, z haut, pose sur z=0.  py.sh kit_vt.py [vite] -> pret/vt_kit.json/.bin"""
from lib_vt import *
from base26 import prisme
def roue(B,x,y,r_=.46,l=.26):
    r=R((x,y,r_),(1,0,0),(0,0,1));A=[(x,y-l/2,r_),(x,y+l/2,r_)];B.tube(A,r_,PE,14 if B.pres else 9,NOIR,True);B.pres and B.tube([(x,y-l/2-.012,r_),(x,y+l/2+.012,r_)],r_*.58,PE,10,GRIS,True)
def bus(B,t=ORANGE,ky='ligne'):
    L,w=5.9,1.27;S1=[(-w,.32),(w,.32),(w+.02,.75),(w,1.30),(-w,1.30),(-w-.02,.75)];S2=[(-w+.02,2.42),(w-.02,2.42),(w-.05,2.80),(w-.28,3.0),(-w+.28,3.0),(-w+.05,2.80)]
    for S_,c in((S1,t),(S2,BL_)): B.profil((-L,0,0),(L,0,0),(0,0,1),S_,PE,c,True)
    bx(B,SOL,-L+.04,L-.04,-w+.09,w-.09,1.30,2.42,'ind_noir',"xXyY");bx(B,SOL,-L-.03,L+.03,-w-.03,w+.03,.98,1.14,PE,"xXyYzZ",BL_)
    for s in(-1,1):
        r=R((0,s*w,0),(-s,0,0),(0,0,1));B.face(r,[(-L+.1,1.3,-.015),(L-.1,1.3,-.015),(L-.1,2.42,-.015),(-L+.1,2.42,-.015)],VE)
        for x in np.linspace(-L+.05,L-.05,8): B.boite(r,x-.05,x+.05,1.28,2.44,-.06,.0,PE,"xXZ",SOMBRE)
        if s<0 and not B.loin:
            for x in(-4.6,.4): B.boite(r,x-.62,x+.62,.42,2.40,-.02,.02,PE,"xXyYZ",SOMBRE);[B.face(r,[(x+u,.6,.024),(x+u+.5,.6,.024),(x+u+.5,2.3,.024),(x+u,2.3,.024)],VE) for u in(-.55,.05)]
        en(B,r,'ligne' if ky=='ligne' else 'bus',-3.1*s,.72,.9,dz=.03);B.pres and B.boite(r,(-L-.0)*1,(-L+.0)+.0001,2,2,0,0,PE,"") if 0 else None
        for x in(-3.7,3.6): B.boite(R((x,s*w,.42),(-s,0,0),(0,0,1)),-.58,.58,-.12,.66,-.02,.012,PE,"xXYZ",NOIR);roue(B,x,s*(w-.12))
    for s in(-1,1):
        r=R((s*L,0,0),(0,s,0),(0,0,1));B.face(r,[(-w+.1,1.2,.02),(w-.1,1.2,.02),(w-.14,2.62,.02),(-w+.14,2.62,.02)],VE if s>0 else 'ind_noir');B.boite(r,-w+.12,w-.12,2.5,2.86,0,.05,PE,"xXyYZ",SOMBRE);en(B,r,'bus',0,2.68,.62,dz=.055);B.boite(r,-w-.0,w,.3,.52,0,.1,PE,"xXyYZ",SOMBRE)
        for u in(-.95,.95): B.boite(r,u-.2,u+.2,.68,.86,0,.05,PE,"xXyYZ",BL_ if s>0 else ROUGE)
    B.pres and [bx(B,SOL,x-.8,x+.8,-.6,.6,3.,3.22,PE,"xXyYZ",GRIS) for x in(-3.,2.4)];B.bloc(SOL,-L,L,-w,w,0,3.,"xXyYZ")
def camionnette(B,t=BL_,glace=False):
    w=.98;Q=[(-2.65,.34),(2.62,.34),(2.66,.98),(2.1,1.22),(1.42,2.12),(1.2,2.24),(-2.6,2.24),(-2.66,2.1)];prisme(B,Q,-w,w,PE,t,bute=False);B.bloc(SOL,-2.65,1.5,-w,w,0,2.24);B.bloc(SOL,1.5,2.65,-w,w,0,1.15)
    d=N3(V3(-.68,0,.90));r=R((2.1,0,1.22),(0,1,0),d);B.face(r,[(-w+.1,.08,.012),(w-.1,.08,.012),(w-.14,1.06,.012),(-w+.14,1.06,.012)],VE)
    for s in(-1,1):
        r=R((0,s*w,0),(-s,0,0),(0,0,1));f=lambda P,m,z,c=0:B.face(r,[(-s*x,y,z) for x,y in(P if -s>0 else P[::-1])],m,c);f([(1.05,1.22),(1.92,1.22),(1.38,2.0),(1.05,2.0)],VE,.012)
        if not B.loin: [f([(x0,.5),(x1,.5),(x1,.52),(x0,.52)],PE,.012,SOMBRE) for x0,x1 in((-2.5,2.4),)];[f([(x,.5),(x+.02,.5),(x+.02,2.1),(x,2.1)],PE,.012,SOMBRE) for x in(.95,-.6)]
        glace or f([(-2.4,1.3),(.7,1.3),(.7,1.62),(-2.4,1.62)],PE,.01,(ORANGE if t!=ORANGE else BL_));en(B,r,'e10' if not glace else 'menu',-s*-1.,1.9 if not glace else .85,1.9 if not glace else .7,dz=.02)
        [(roue(B,x,s*(w-.08),.35,.22),B.boite(R((x,s*w,.36),(-s,0,0),(0,0,1)),-.44,.44,-.1,.5,-.02,.008,PE,"xXYZ",NOIR)) for x in(-1.75,1.75)]
        B.boite(R((1.3,s*w,1.25),(-s,0,0),(0,0,1)),-.06,.06,0,.26,.05,.22,PE,"xXyYzZ",SOMBRE);[B.boite(R((q*2.65,s*.72,.82),(0,q,0),(0,0,1)),-.14,.14,-.1,.1,0,.03,PE,"xXyYZ",BL_ if q>0 else ROUGE) for q in(-1,1)]
    B.boite(R((2.64,0,0),(0,1,0),(0,0,1)),-w,w,.3,.52,0,.08,PE,"xXyYZ",SOMBRE)
    r=R((-2.655,0,0),(0,-1,0),(0,0,1));t2=SOMBRE
    if not B.loin:
        for s in(-1,1): B.boite(r,s*.47-.43,s*.47+.43,.56,2.06,.0,.022,PE,"xXyYZ",t);B.boite(r,s*.47-.33,s*.47+.33,1.36,1.92,.02,.03,'ind_noir',"xXyYZ");B.face(r,[(s*.47-.31,1.38,.036),(s*.47+.31,1.38,.036),(s*.47+.31,1.90,.036),(s*.47-.31,1.90,.036)],VE);[B.boite(r,s*.92-.05,s*.92+.05,y,y+.12,.0,.05,PE,"xXyYZ",t2) for y in(.72,1.12,1.86)];B.boite(r,s*.90-.07,s*.90+.07,.62,1.02,.0,.045,PE,"xXyYZ",ROUGE);B.boite(r,s*.90-.07,s*.90+.07,1.02,1.12,.0,.045,PE,"xXyYZ",ORANGE)
        B.boite(r,-.008,.008,.56,2.06,.0,.026,PE,"xXZ",t2);B.boite(r,.05,.09,1.02,1.26,.02,.06,PE,"xXyYZ",t2);B.boite(r,-.26,.26,.74,.86,.02,.034,PE,"xXyYZ",BL_)
    B.boite(r,-w,w,.30,.50,0,.10,PE,"xXyYZ",t2)
    if glace:
        r=R((-.8,-w,0),(1,0,0),(0,0,1));B.boite(r,-1.2,1.2,1.12,1.98,-.02,.012,'ind_noir',"Z");B.boite(r,-1.25,1.25,1.05,1.12,0,.34,W_,"xXyYzZ");store(B,r,-1.3,1.3,2.3,ROSE,1.1);bx(B,SOL,-1.7,.4,-.6,.6,2.24,2.75,PE,"xXyYZ",ROSE);en(B,R((-.65,-.6,2.24),(1,0,0),(0,0,1)),'e6',0,.26,2.,.4);B.loin or B.tour((-2.1,0,2.24),[(.05,0),(.26,.5),(.3,.55),(.2,.85),(0,.95)],PE,10,JPALE)
def kiosque(B):
    n=8;P=[(1.45*math.cos(math.radians(22.5+45*i)),1.45*math.sin(math.radians(22.5+45*i))) for i in range(n)]
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,L=repere(p,q);B.boite(r,0,L,0,.75,-.05,0,PE,"YZ",VERT)
        if i in(5,): B.boite(r,0,L,1.0,1.06,-.3,.3,W_,"xXyYzZ");B.boite(r,0,L,.75,2.5,-.5,-.4,'ind_noir',"Z")
        elif i%2==0: B.boite(r,0,L,.75,2.5,-.05,0,PE,"Z",VERT);en(B,r,'a%d'%(i//2),L/2,1.6,.95)
        else: B.boite(r,0,L,.75,2.5,-.06,-.03,PE,"Z",CREME);B.pres and [B.boite(r,.1+u*.32,.34+u*.32,y,y+.3,-.03,-.01,PE,"xXYZ",(ROUGE,CIELP,JPALE,VTENDRE,ORANGE,BL_)[(u*2+int(y*7)+i)%6]) for u in(0,1,2) for y in(.85,1.25,1.65,2.05)]
        B.boite(r,-.02,.05,0,2.5,-.06,.04,PE,"xXZ",VERT);B.boite(r,0,L,2.5,2.72,-.06,.05,PE,"xXyYZ",VERT)
    B.tour((0,0,2.72),[(1.95,-.04),(1.95,.04),(1.3,.42),(.5,.72),(.12,.82),(.1,1.05),(0,1.1)],PE,n,VERT);B.tour((0,0,2.66),[(0,0),(1.95,0)],PE,n,CREME);B.bloc(SOL,-1.3,1.3,-1.3,1.3,0,2.8,"xXyYZ")
def colonne(B,g=0,t=VERT):
    B.tour((0,0,0),[(.82,0),(.82,.22),(.72,.3),(.66,.36),(.66,2.55),(.78,2.62),(.8,2.75),(.7,2.85),(.62,3.05),(.3,3.35),(.1,3.45),(.05,3.8),(0,3.82)],PE,16,t);n=10
    if not B.loin: [en(B,R((.672*math.cos(a),.672*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)),'a%d'%((i*(5 if g else 1)+g)%12),0,1.45 if i%2 else 1.55,.415,1.7,.004) for i in range(n) for a in(2*math.pi*i/n,)]
    B.bloc(SOL,-.62,.62,-.62,.62,0,3.,"xXyYZ")
def haie(B,n,g=1):
    L=n*3.9
    for i in range(n):
        x=-L/2+3.9*(i+.5);l=1.86;bx(B,SOL,x-l,x+l,-.5,.5,0,.52,(BB,MQ)[(i+g)%2],"xXyYZ",0,True);bx(B,SOL,x-l-.04,x+l+.04,-.54,.54,.52,.6,BB,"xXyYzZ");h=1.55+.16*((i*7+g)%3-1);m=9 if B.pres else 4 if B.moyen else 1;q=random.Random(i+g*9);V=[];X=[]
        S_=[(-.44,0),(-.52,.5),(-.48,1.),(-.34,1.),(.34,1.),(.48,1.),(.52,.5),(.44,0)] if not B.loin else [(-.48,0),(-.46,1),(.46,1),(.48,0)];k=len(S_);U=[]
        for a in range(m+1):
            e=1-.10*(a in(0,m));u=x-l+.06+(2*l-.12)*a/m
            for j,(y,z) in enumerate(S_): o=q.uniform(-.08,.08) if B.pres else 0;V.append((u+o*.4,y*e+o,.55+z*h*(1 if z<.9 else 1+o)));U.append(((u)/1.1,-(j*.42)/1.1))
        for a in range(m):
            for j in range(k-1): X+=[(a*k+j,(a+1)*k+j+1,(a+1)*k+j),(a*k+j,a*k+j+1,(a+1)*k+j+1)]
        V=np.array(V);N=lisse(V,X);s_=np.sign((N*(V-V3(x,0,1.2))).sum(1).mean());X=X if s_>0 else [t[::-1] for t in X];B.tri(HF,V,lisse(V,X),U,0,X)
        for a,s in((0,-1),(m,1)): Q=V[a*k:(a+1)*k];B.tri(HF,Q if s<0 else Q[::-1],(s,0,0),np.stack([Q[:,1],-Q[:,2]],1)/1.1)
        B.bloc(SOL,x-l,x+l,-.42,.42,.5,.55+h)
def mur_j(B,n,g=0):
    """a garden wall: plaster, tiles on top, a pier at each module, posters, ivy"""
    L=n*4.1;c=(CR['jaune'],CR['corail'],CR['bleu'],CR['blanc'])
    for i in range(n):
        x0=-L/2+4.1*i;h=2.15+.18*((i+g)%2);m=c[(g*2+(i+1)//2)%4] if g<2 else (CR['menthe'],'ind_tf_brique',CR['rose'],'ind_tf_brique')[(g+i)%4]
        for s in(-1,1): r=R((x0 if s<0 else x0+4.1,s*.13,0),(-s,0,0),(0,0,1));B.nappe(r,0,4.1,-.4,h,m,0,pas=1.4);B.boite(r,0,4.1,-.4,.42,0,.03,BB,"YZ");sale2(B,r,4.1,0,h,i+g+s);(en(B,r,'a%d'%((i*2+g*3+s+3)%12),1.2+(i*1.1)%1.6,1.35,.95) if (i+g+s)%3 else en(B,r,'tag%d'%((g+i)%4),2.05,1.15,2.1 if (g+i)%4!=3 else 1.1)) if g<2 or i else en(B,r,'fis%d'%(g%3),2.2,1.2,1.1)
        bx(B,SOL,x0-.02,x0+4.12,-.22,.22,h,h+.07,MQ,"xXyYzZ");bx(B,SOL,x0+.05,x0+4.05,-.14,.14,h+.07,h+.14,MQ,"xXyYZ");bx(B,SOL,x0-.17,x0+.17,-.2,.2,-.4,h+.28,BB,"xXyYZ",0,True);B.bloc(SOL,x0,x0+4.1,-.13,.13,-.4,h+.1)
        if (i+g)%2==0 and not B.loin: [masse(B,x0+1.05+k*.85,.55-.12*k,.0,h*(1.02-.27*k),.10,k+g+i*5+60,.17*(1 if g%2 else -1),3) for k in range(2)]
    bx(B,SOL,L/2-.17,L/2+.17,-.2,.2,-.4,2.5,BB,"xXyYZ",0,True)
def etals(B):
    for i,(x,t) in enumerate(((-2.3,ROUGE),(0.05,VERT),(2.35,ORANGE))):
        [B.tube([(x+u,v,0),(x+u,v,2.35-.25*(v<0))],.025,PE,5,GRIS) for u in(-1.05,1.05) for v in(-.95,.8)];r=R((x,.8,0),(1,0,0),(0,0,1));store(B,r,-1.12,1.12,2.62,t,1.9);quad(B,[(x-1.05,.82,.05),(x+1.05,.82,.05),(x+1.05,.82,2.3),(x-1.05,.82,2.3)],(0,1,0),'ind_toile',t);quad(B,[(x-1.05,.80,.05),(x+1.05,.80,.05),(x+1.05,.80,2.3),(x-1.05,.80,2.3)],(0,-1,0),'ind_toile',BL_);B.bloc(SOL,x-1.05,x+1.05,.76,.84,0,2.3,"yYXx")
        d=N3(V3(0,.94,.34));r=R((x,-.75,.72),(1,0,0),d);B.boite(r,-1.,1.,0,1.2,-.06,0,W_,"xXyYzZ");bx(B,SOL,x-.98,x+.98,-.7,.3,0,.7,W_,"xXyY");B.bloc(SOL,x-1.,x+1.,-.75,.4,0,1.05,"xXyYZ");q=random.Random(i)
        for u in range(3):
            for v in range(2):
                a,b_=-.96+u*.65,.05+v*.58;c=((ROUGE,ORANGE,VTENDRE),(JPALE,VERT,BORDEAUX),(ORANGE,CREME,ROSE))[i][(u+v)%3];B.boite(r,a,a+.6,b_,b_+.52,0,.16,W_,"xXyY")
                if B.pres: [B.tour(tuple(r.p(a+.1+.13*k+.03*(j%2),b_+.09+.115*j,.10)),[(.075,0),(.085,.055),(0,.125)],PE,5,c) for k in(0,1,3) for j in(0,1,3)]
                else: B.boite(r,a+.03,a+.57,b_+.03,b_+.49,.0,.19,PE,"Z",c)
def abribus(B):
    for x in(-2.1,2.1): B.boite(SOL,x-.05,x+.05,.62,.72,0,2.4,PE,"xXyYZ",SOMBRE);B.boite(SOL,x-.03,x+.03,-.5,.62,.12,2.25,VE,"xX")
    bx(B,SOL,-2.35,2.35,-.85,.9,2.4,2.54,PE,"xXyYzZ",VERT,True);r=R((0,.66,0),(1,0,0),(0,0,1))
    for s,rr in((1,R((0,.63,0),(1,0,0),(0,0,1))),(-1,R((0,.70,0),(-1,0,0),(0,0,1)))): B.boite(rr,-2.05,2.05,.15,2.3,-.03,.0,PE,"Z",CREME);[en(B,rr,'a%d'%k,x,1.25,1.25,1.78,.01) for k,x in((0,-1.32),(3,0.),(5,1.32))]
    B.bloc(SOL,-2.1,2.1,.6,.72,0,2.4);bx(B,SOL,-1.4,1.4,.1,.5,.42,.48,W_,"xXyYzZ",0,True);[bx(B,SOL,x-.04,x+.04,.2,.4,0,.42,PE,"xXyY",SOMBRE) for x in(-1.1,1.1)];B.tube([(2.75,-.6,0),(2.75,-.6,2.7)],.04,PE,6,SOMBRE);[en(B,rr,'bus',0,2.45,.62,dz=.02) for rr in(R((2.75,-.6,0),(1,0,0),(0,0,1)),R((2.75,-.6,0),(-1,0,0),(0,0,1)))]
def banc_(B): [bx(B,SOL,-.95,.95,y,y+.11,.42,.46,W_,"xXyYzZ") for y in(-.24,-.10,.04)];r=R((0,.2,.46),(1,0,0),N3(V3(0,.18,1)));[bx(B,r,-.95,.95,y,y+.12,-.03,.02,W_,"xXyYzZ") for y in(.10,.28)];[(bx(B,SOL,x-.03,x+.03,-.24,.2,0,.42,PE,"xXyY",VERT),bx(B,r,x-.03,x+.03,-.05,.44,-.06,-.03,PE,"xXyYzZ",VERT)) for x in(-.7,.7)];B.bloc(SOL,-.95,.95,-.24,.26,0,.46,"xXyYZ");B.bloc(SOL,-.95,.95,.2,.3,.46,.9)
def lampadaire(B): B.tour((0,0,0),[(.16,0),(.15,.5),(.07,.62),(.055,4.6),(.075,4.65)],PE,10,VERT);[(B.tube([(0,0,4.5),(s*.35,0,4.85),(s*.8,0,4.72)],.03,PE,6,VERT),B.tour((s*.8,0,4.28),[(.05,0),(.2,.12),(.22,.4),(.08,.5),(0,.52)],PE,8,BL_)) for s in(-1,1)];B.bloc(SOL,-.12,.12,-.12,.12,0,4.6,"xXyY")
def bac(B): bx(B,SOL,-1.,1.,-.55,.55,0,.62,MQ,"xXyY",0,True);bx(B,SOL,-1.06,1.06,-.61,.61,.62,.7,BB,"xXyYzZ");bx(B,SOL,-.94,.94,-.49,.49,.60,.64,'ind_bf_terre',"Z");B.bloc(SOL,-.7,.7,-.35,.35,.6,1.3)
def terrasse(B): tab(B,0,0,0,8,ORANGE,1.2);B.tube([(0,0,0),(0,0,2.4)],.03,PE,6,GRIS);N_=8;B.tour((0,0,2.05),[(1.5,0),(0,.5)],'ind_toile',N_,ROUGE);B.tour((0,0,2.02),[(0,.5),(1.5,0)],'ind_toile',N_,BL_);bx(B,SOL,-.25,.25,-.25,.25,0,.08,BB,"xXyYZ")
def poubelles(B): [(bx(B,SOL,x-.3,x+.3,-.36,.36,.08,1.0,PE,"xXyY",c,True),bx(B,SOL,x-.33,x+.33,-.4,.4,1.0,1.08,PE,"xXyYzZ",c),B.pres and [B.tube([(x-.26,.3,.1),(x-.2,.3,.1)],.09,PE,8,NOIR,True)]) for x,c in((-.75,VERT),(0,JPALE),(.72,BLEU))]
def fontaine(B):
    """a round basin and our own sculpture: three leaning blades of colour round a column of water"""
    B.tour((0,0,0),[(3.3,0),(3.3,.5),(3.36,.52),(3.36,.62),(2.95,.62),(2.95,.3),(0,.3)],BB,28);B.tour((0,0,0),[(2.94,.42),(0,.42)],PE,24,CIELP);A=np.linspace(0,2*math.pi,13);[B.bloc(R((3.15*math.cos(a),3.15*math.sin(a),0),(-math.sin(a),math.cos(a),0),(math.cos(a),math.sin(a),0)),-.86,.86,-.2,.2,0,.62,"xXyYZ") for a in A[:-1]];B.tour((0,0,.3),[(1.,0),(.9,.7),(.7,.8),(0,.8)],BB,14);B.bloc(SOL,-.7,.7,-.7,.7,0,1.1,"xXyYZ")
    for i,(t,h) in enumerate(((ORANGE,4.6),(CIELP,3.9),(JPALE,3.2))):
        a=2.1*i;c,s=math.cos(a),math.sin(a);V=[];m=10 if B.pres else 4
        for j in range(m+1): f=j/m;g_=a+f*1.5;w=.52*(1-f)**.7+.05;rr=.42+.5*math.sin(f*2.4);V+=[(rr*math.cos(g_)-w*math.sin(g_)*k,rr*math.sin(g_)+w*math.cos(g_)*k,1.05+h*f) for k in(-1,1)]
        X=[q for j in range(m) for q in((2*j,2*j+1,2*j+3),(2*j,2*j+3,2*j+2))];V=np.array(V);N=lisse(V,X);U=np.zeros((len(V),2));B.tri(PE,V,N,U,t,X);B.tri(PE,V-N*.05,-N,U,t,[q[::-1] for q in X])
    B.bloc(SOL,-.45,.45,-.45,.45,1.,4.,"xXyY")
def travaux(B): bx(B,SOL,-1.6,1.6,-1.1,1.1,.0,.05,'ind_bf_terre',"xXyYZ");butte(B,1.1,.8,.75,'ind_bf_terre',4);[(B.tour((x,y,0),[(.2,0),(.2,.04),(.13,.05),(.05,.62),(0,.64)],PE,8,ORANGE),B.tour((x,y,0),[(.105,.25),(.08,.42)],PE,8,BL_)) for x,y in((-2.,-1.3),(1.9,-1.4),(2.1,1.2),(-1.9,1.4))];[B.barre((s*2.,-1.2,.8),(s*2.,1.2,.8),(0,0,1),.03,.18,PE,ROUGE) for s in(-1,1)]
def velos(B):
    for x in(-1.4,-.5,.4,1.3): B.tube([(x,-.4,0),(x,-.4,.75),(x,.4,.75),(x,.4,0)],.025,PE,6,GRIS)
    for x,t in((-1.2,ROUGE),(.6,CIELP)):
        for y in(-.52,.52): B.tube([(x+.0,y+.32*math.cos(a),.34+.32*math.sin(a)) for a in np.linspace(0,2*math.pi,15 if B.pres else 8)],.02,PE,4,NOIR)
        B.tube([(x,-.52,.34),(x,-.12,.34),(x,.38,.82),(x,.52,.34)],.018,PE,5,t);B.tube([(x,-.12,.34),(x,-.2,.86)],.018,PE,5,t);B.tube([(x,-.2,.78),(x,.38,.82)],.018,PE,5,t);bx(B,SOL,x-.06,x+.06,-.32,-.08,.86,.92,PE,"xXyYzZ",SOMBRE);B.tube([(x-.24,.36,.98),(x+.24,.36,.98)],.014,PE,4,SOMBRE)
def potelets(B): [(B.tour((x,0,0),[(.07,0),(.06,.8),(.09,.84),(.07,.95),(0,.98)],PE,8,SOMBRE),B.bloc(SOL,x-.07,x+.07,-.07,.07,0,.95,"xXyYZ")) for x in(-2.4,-.8,.8,2.4)]
def passage(B): bx(B,SOL,-3.2,3.2,-1.6,1.6,-.4,.07,'ind_tf_sol',"xXyYZ",0,True);[bx(B,SOL,x-.25,x+.25,-1.45,1.45,.07,.078,PE,"Z",BL_) for x in np.arange(-2.8,2.9,.8)]
def claustra(B,g=0):
    """a tall screen of slats with climbing plants, on a low wall"""
    L=5.2;c=(VERT,CREME,CIELP)[g];bx(B,SOL,-L/2,L/2,-.16,.16,-.4,.5,(MQ,BB)[g%2],"xXyYZ",0,True)
    for x in np.linspace(-L/2+.08,L/2-.08,4): bx(B,SOL,x-.06,x+.06,-.06,.06,.5,2.55,PE,"xXyYZ",c)
    bx(B,SOL,-L/2-.05,L/2+.05,-.09,.09,2.5,2.6,W_,"xXyYzZ")
    if B.loin: bx(B,SOL,-L/2+.1,L/2-.1,-.02,.02,.55,2.5,W_,"yY")
    else: [bx(B,SOL,-L/2+.1,L/2-.1,-.025,.025,z,z+.105,W_,"yYzZ") for z in np.arange(.58,2.45,.145)]
    B.bloc(SOL,-L/2,L/2,-.08,.08,.5,2.6);[masse(B,-L/2+.75+k*1.25,(.62,.45,.55,.35)[(k+g)%4],.40,(2.15,1.2,1.75,.8)[(k+g)%4],.12,k+g*3+90,(.10 if (k+g)%2 else -.10),3) for k in range(4)]
def chantier(B,g=0):
    """a site fence: painted boards, posters and tags on both faces, struts and lamps"""
    L=6.4;n=4
    for i in range(n):
        x=-L/2+L/n*i;w=L/n;c=((BL_,CIELP),(JPALE,BL_))[g][i%2];bx(B,SOL,x+.015,x+w-.015,-.035,.035,-.3,2.35,PE,"xXyYZ",c)
        for s in(-1,1): r=R((x if s<0 else x+w,s*.036,0),(-s,0,0),(0,0,1));B.boite(r,0,w,.0,.28,0,.012,PE,"YZ",(BLEU,ORANGE)[g]);h=(i*3+g*5+s)%7;en(B,r,'a%d'%((i*5+g*3+s+2)%12),w/2,1.35,.95,None,.016) if h in(0,1,2,5) else en(B,r,'tag%d'%((i+g+s)%4),w/2,1.2,1.4 if (i+g+s)%4!=3 else .9,None,.016) if h in(3,4) else None
    for x in np.linspace(-L/2,L/2,n+1): bx(B,SOL,x-.04,x+.04,-.07,.07,-.3,2.42,W_,"xXyYZ")
    B.bloc(SOL,-L/2,L/2,-.07,.07,-.3,2.4);[(B.tube([(x,.07,1.7),(x,1.0,.06)],.03,PE,5,GRIS),bx(B,SOL,x-.25,x+.25,.8,1.2,0,.22,BB,"xXyYZ",0,True)) for x in(-L/4,L/4)];B.loin or [B.tour((x,0,2.42),[(.06,0),(.09,.05),(.07,.17),(0,.2)],PE,8,ORANGE) for x in(-L/2,0,L/2)]
def totem(B):
    """town clock and map: a slim post, four small dials, a panel on each face"""
    bx(B,SOL,-.5,.5,-.14,.14,0,2.35,PE,"xXyYZ",BLEU,True);bx(B,SOL,-.62,.62,-.24,.24,0,.16,BB,"xXyYZ")
    for s in(-1,1): r=R((0,s*.14,0),(-s,0,0),(0,0,1));B.boite(r,-.42,.42,.7,1.9,0,.015,PE,"Z",CREME);en(B,r,'a7' if s>0 else 'a10',0,1.32,.76,1.1,.02);en(B,r,'P' if s>0 else 'bus',0,2.12,.3 if s>0 else .6,None,.012);q=R((0,s*.13,3.0),(-s,0,0),(0,0,1));B.boite(q,-.32,.32,-.32,.32,-.13,.0,PE,"xXyYZ",BLEU,ch=.06);B.boite(q,-.26,.26,-.26,.26,0,.012,PE,"Z",BL_);[bx(B,q,*k_,.012,.02,PE,"Z",NOIR) for k_ in((-.015,.015,-.02,.2),(-.02,.15,-.015,.015))]
    B.tube([(0,0,2.35),(0,0,2.7)],.05,PE,8,BLEU)
def grand_haie(B):
    """clipped trees on trunks joined by a hedge: hides 2.9 m high"""
    haie(B,1,0);[(B.tube([(x,0,.5),(x,0,2.2)],.05,W_,6),masse(B,x,.62,1.65,1.65,.56,int(x*3)+9,0.,4)) for x in(-1.2,0.,1.2)];B.bloc(SOL,-1.7,1.7,-.4,.4,2.0,3.2)
def plaque(B):
    """a cast iron cover and its frame, level with the road"""
    B.tour((0,0,0),[(.60,-.03),(.47,.04),(.41,.046),(.40,.036),(.37,.036),(.36,.05),(0,.05)],PE,20 if B.pres else 10,GRIS)
    if B.pres: [bx(B,SOL,x-.02,x+.02,-(.31**2-x*x)**.5,(.31**2-x*x)**.5,.05,.058,PE,"xXZ",SOMBRE) for x in(-.22,-.13,-.04,.05,.14,.23)]
def grille(B): bx(B,SOL,-.40,.40,-.21,.21,-.05,.04,PE,"xXyYZ",GRIS);bx(B,SOL,-.34,.34,-.16,.16,.04,.044,PE,"Z",NOIR);[bx(B,SOL,x-.02,x+.02,-.16,.16,.04,.055,PE,"xXyYZ",SOMBRE) for x in np.arange(-.3,.31,.1)]
def masse(B,x,l,z0,h,w,g,y0=0.,m=None):
    """a clipped mass of leaves, a little uneven: x centre, l half length, w half width"""
    q=random.Random(g);m=((m if B.pres else 2 if B.moyen else 1) if m else (7 if B.pres else 3 if B.moyen else 1));S_=[(-.6,0),(-.95,.10),(-1.04,.45),(-1.,.82),(-.72,1.),(0,1.05),(.72,1.),(1.,.82),(1.04,.45),(.95,.10),(.6,0)] if not B.loin else [(-.9,0),(-1,.5),(-.8,1),(.8,1),(1,.5),(.9,0)];k=len(S_);V=[];X=[];U=[]
    for a in range(m+1):
        e=(.80 if a in(0,m) else 1.)*(1+q.uniform(-.05,.05));u=x-l+2*l*a/m
        for j,(y,z) in enumerate(S_): o=q.uniform(-.10,.10) if B.pres else 0;V.append((u+o*.5,y*w*e+o*w,z0+z*h*(1 if z<.9 else e)+o*.6));U.append((u/1.1,-(j*.55)/1.1))
    for a in range(m):
        for j in range(k-1): X+=[(a*k+j,(a+1)*k+j+1,(a+1)*k+j),(a*k+j,a*k+j+1,(a+1)*k+j+1)]
    X+=[t for a in range(m) for t in((a*k,(a+1)*k,(a+1)*k+k-1),(a*k,(a+1)*k+k-1,a*k+k-1))]
    V=np.array(V);n_=len(V);c=V3(x,0,z0+h/2);X=[t if np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]])@((V[t[0]]+V[t[1]]+V[t[2]])/3-V3(V[t[0]][0],0,z0+h/2))>0 else t[::-1] for t in X];V[:,1]+=y0;B.tri(HF,V,lisse(V,X),U,0,X)
    for a,s in((0,-1),(m,1)): Q=V[a*k:(a+1)*k];o=Q.mean(0);[B.tri(HF,np.array([o,Q[j],Q[(j+1)%k]] if (np.cross(Q[j]-o,Q[(j+1)%k]-o)[0]*s>0) else [o,Q[(j+1)%k],Q[j]]),(s,0,0),np.array([(o[1],-o[2]),(Q[j][1],-Q[j][2]),(Q[(j+1)%k][1],-Q[(j+1)%k][2])])/1.1) for j in range(k)]
def rideau(B,g=0):
    """a curtain of clipped lime trees over a low hedge, as on a town promenade: 8.6 m long, 4.3 m high"""
    for i in range(4): x=-3.15+2.1*i;B.tour((x,0,-.2),[(.13,0),(.10,.3),(.085,1.7),(.07,2.2)],W_,8 if B.pres else 5,0);B.bloc(SOL,x-.1,x+.1,-.1,.1,0,1.6,"xXyY")
    for i in range(2): masse(B,-2.15+4.3*i,2.22,1.45,2.75+.12*((i+g)%2),.62,g*5+i+3);masse(B,-2.15+4.3*i,2.1,.0,1.12,.40,g*7+i+40);B.bloc(SOL,-4.25+4.3*i,.05+4.3*i,-.45,.45,1.35,4.2);B.bloc(SOL,-4.2+4.3*i,.05+4.3*i,-.34,.34,0,1.15)
def affiche4(B):
    """a painted end wall left standing, with two large bills: 8.4 m long, 4.3 m high"""
    L=8.4;h=4.05
    for s in(-1,1):
        r=R((-L/2 if s<0 else L/2,s*.17,0),(-s,0,0),(0,0,1));m=CR['bleu'] if s<0 else CR['jaune'];B.nappe(r,0,L,-.4,h,m,0,pas=1.4);B.boite(r,0,L,-.4,.5,0,.04,BB,"YZ");sale2(B,r,L,0,h,7+s)
        for i in(0,1): x=2.25+3.9*i;k='a%d'%((i*4+(7 if s>0 else 2))%12);B.boite(r,x-1.55,x+1.55,.92,3.72,0,.06,PE,"xXyYZ",(VERT,BLEU)[(i+(s>0))%2]);[en(B,r,'a%d'%((i*4+j*5+(7 if s>0 else 2))%12),x-.73+1.46*j,2.32,1.40,2.58,.07) for j in(0,1)]
        en(B,r,'tag%d'%(1 if s>0 else 2),4.2,.95,1.6,None,.075);en(B,r,'coul0',.7,h-.75,1.,1.4,.014);en(B,r,'fis1',7.8,2.9,1.,1.4,.014)
    bx(B,SOL,-L/2-.05,L/2+.05,-.26,.26,h,h+.08,MQ,"xXyYzZ");bx(B,SOL,-L/2+.02,L/2-.02,-.16,.16,h+.08,h+.18,MQ,"xXyYZ");[bx(B,SOL,x-.22,x+.22,-.28,.28,-.4,h+.32,'ind_tf_brique',"xXyYZ",0,False) for x in(-L/2,L/2)];B.bloc(SOL,-L/2-.2,L/2+.2,-.2,.2,-.4,h+.15)
KV=dict(vt_bus=bus,vt_bus2=lambda B:bus(B,CIELP,'bus'),vt_camionnette=camionnette,vt_camionnette2=lambda B:camionnette(B,VTENDRE),vt_camion_glace=lambda B:camionnette(B,CREME,True),vt_kiosque=kiosque,vt_colonne=colonne,vt_haie2=lambda B:haie(B,2,2),vt_haie3=lambda B:haie(B,3,1),vt_mur2=lambda B:mur_j(B,2,1),vt_mur3=lambda B:mur_j(B,3,0),vt_etals=etals,vt_abribus=abribus,vt_banc=banc_,vt_lampadaire=lampadaire,vt_bac=bac,vt_terrasse=terrasse,vt_poubelles=poubelles,vt_fontaine=fontaine,vt_travaux=travaux,vt_velos=velos,vt_potelets=potelets,vt_passage=passage,vt_colonne2=lambda B:colonne(B,7,BLEU),vt_colonne3=lambda B:colonne(B,4,BORDEAUX),vt_mur2b=lambda B:mur_j(B,2,2),vt_mur3b=lambda B:mur_j(B,3,3),vt_claustra=claustra,vt_claustra2=lambda B:claustra(B,1),vt_chantier=chantier,vt_chantier2=lambda B:chantier(B,1),vt_totem=totem,vt_haut=grand_haie,vt_plaque=plaque,vt_grille=grille,vt_rideau=rideau,vt_rideau2=lambda B:rideau(B,1),vt_affiche4=affiche4)
if __name__=='__main__':
    P=Paquet();v='vite' in sys.argv
    for n in KV:
        try: fab(P,n,KV[n],5 if v else 14)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-600:],flush=True)
    [q.pop('vieux',None) for q in P.assets.values()];ecrit(P,'vt_kit');print('ECRIT',len(P.assets))
