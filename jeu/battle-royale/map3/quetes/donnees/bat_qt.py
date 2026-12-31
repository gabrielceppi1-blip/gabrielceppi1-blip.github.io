"""bat_qt.py [cave abri coffre] : les modeles des trois quetes -> pret/entrepot_qt_<nom>. Reperes : cave = celui de la maison entrepot_cl_bois1 ; abri = porte vers y mini, sol z 0 ; coffre = porte vers y mini."""
import sys,os;os.environ['PT']='kiosque';sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/petits1/donnees')
from formes_pt import *
import json,traceback
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/quetes/';FIL=base.FIL
ARM=lambda c,n=None,r=.9,m=0.:dict(couleur=c+'_col.webp',relief=(n or c)+'_nor.webp',rugosite_metal=(n or c)+'_arm.webp',rugosite=r,metal=m,verre=False)
def _m(n,o,k,fil=None):
    m='ind_im_enduit_qt_'+n;MATL[m]=o;COTE[m]=k
    if fil: FIL[m]=fil
    return m
SG='ind_signes_qt';MATL[SG]=dict(couleur='qt_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[SG]=1.
BE_=_m('beton',ARM('tf_beton'),3.);DA_=_m('dal',ARM('cl_dal','im_enduit'),2.4);BO_=_m('pou',ARM('pt_pou'),.8,'v');PL_=_m('pl',ARM('pt_pl'),1.5,'u');BH_=_m('bh',ARM('pt_bh'),1.87,'u');PI_=_m('pie',ARM('pt_pie'),2.);RC_=_m('roche',ARM('pf_roche'),1.6);TE_=_m('terre',dict(couleur='pf_herbe_col.webp',relief='pf_foret_nor.webp',rugosite=.96,metal=0.,verre=False),3.2);RO_=_m('rouille',ARM('qt_rouille'),1.1);BA_=_m('banche',ARM('bf_banche'),2.4)
X3,Y3,Z3_=(1,0,0),(0,1,0),(0,0,1);CEL_=dict(six=(0,0,256,256),acces=(256,0,512,256),photo=(0,256,256,320),plan=(256,256,512,384),radio=(0,640,384,224),mun=(384,640,384,224),cadran=(768,640,256,256),raies=(0,896,1024,64),billets=(768,0,256,128),or_=(768,128,256,128))
def sig(B,r,k,x0,x1,y0,y1,dz=.02,part=1.):
    a,b_,w,h=CEL_[k];u0,v0,u1,v1=(a+2)/1024,(b_+2)/1024,(a+w*part-2)/1024,(b_+h-2)/1024;B.face(r,[(x0,y0,dz),(x1,y0,dz),(x1,y1,dz),(x0,y1,dz)],SG,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
bo=lambda B,x0,x1,y0,y1,z0,z1,m,t=0,c=True,f='xXyYzZ':bx(B,SOL,x0,x1,y0,y1,z0,z1,m,f,t,c)
def plat(B,x0,x1,y0,y1,z,m,t=0,bute=True):
    r=R((x0,y0,z),X3,Y3);B.face(r,[(0,0,0),(x1-x0,0,0),(x1-x0,y1-y0,0),(0,y1-y0,0)],m,t);bute and B.bloc(SOL,x0,x1,y0,y1,z-.12,z)
def plafond(B,x0,x1,y0,y1,z,m,t=0): r=R((x0,y1,z),X3,(0,-1,0));B.face(r,[(0,0,0),(x1-x0,0,0),(x1-x0,y1-y0,0),(0,y1-y0,0)],m,t);B.bloc(SOL,x0,x1,y0,y1,z,z+.15)
def mur(B,p,q,z0,z1,m,T=(),t=0): r,L=FA.repere(p,q);B.nappe(r,0,L,z0,z1,m,t,'plat',list(T),rangs=(z0,z0+1.2));blocs(B,r,L,z0,z1,T,.2);return r,L
def caisse(B,x,y,z,a,l=.8,w=.5,h=.36,k=None,t=FA.T_VERT):
    r=sols(x,y,z,a);bx(B,r,-l/2,l/2,-w/2,w/2,0,h,PE if k=='mun' else PL_,'xXyYZ',t if k=='mun' else 0,True)
    if B.pres:
        [bx(B,r,e-.03,e+.03,-w/2-.015,w/2+.015,0,h+.012,PE,'xXyYZ',FA.T_NOIR) for e in(-l*.36,l*.36)];f=R(r.p(-l/2,-w/2-.0,0),r.x,Z3_);k=='mun' and sig(B,f,'mun',l*.22,l*.78,h*.2,h*.86,.006)
def vis(B,p,rad=.035,n=6): B.tour(p,[(0,.03),(rad,.02),(rad,0)],PE,n,FA.T_ACIER)
# ---------------------------------------------------------------- la cave
ZF,ZP=-3.2,-.60;TX=(1.0,7.2);TY=(4.65,5.95);XM=2.6;PX=(1.1,2.5);SA=(-4.,4.,-2.7,3.0);HP=2.35;YD=3.2
def cave(B):
    z=.05;x0,x1=.27,9.1;y0,y1=4.52,7.5                            # la terrasse, d'un seul morceau avec celle de la maison
    for q in((x0,TX[0]-.0,y0,y1),(TX[0],XM,y0,y1),(XM,TX[1],TY[1]+.0,y1),(XM,TX[1],y0,TY[0]),(TX[1],x1,y0,y1),(6.05,x1,3.0,y0)): plat(B,*q,z,DA_)
    for p,q in(((x0,y1),(x0,y0+2.5)),((x1,y1),(x0,y1)),((x1,3.0),(x1,y1)),((6.05,3.0),(x1,3.0))): r,L=FA.repere(p,q);B.nappe(r,0,L,z-.7,z,BE_,0)
    if B.loin: return
    n=18;h=(z-ZF)/n;t=(TX[1]-XM)/n;y0,y1=TY
    for i in range(n): a=TX[1]-(i+1)*t;zz=z-(i+1)*h;bx(B,SOL,a,a+t+.02,y0,y1,max(zz-.35,ZF),zz,BE_,'xXyYZ')
    if B.pres: [bx(B,SOL,TX[1]-(i+1)*t+t-.035,TX[1]-i*t+.004,y0+.02,y1-.02,z-(i+1)*h-.02,z-(i+1)*h+.004,PE,'xXyYZ',FA.T_JAUNE if hasattr(FA,'T_JAUNE') else FA.T_CREME) for i in range(-1,n-1) if i>=0]
    B.bute([np.array(p,float) for p in((TX[1]+.05,y0,z),(TX[1]+.05,y1,z),(XM-.02,y1,ZF),(XM-.02,y0,ZF))])
    plat(B,TX[0],XM,y0,y1,ZF,BE_);plafond(B,TX[0]-.1,XM,y0-.1,y1+.1,z-.18,BE_);bx(B,SOL,XM-.02,XM,y0,y1,z-.18,z,BE_,'X')
    T_=(PX[0],PX[1],ZF,ZF+HP);mur(B,(TX[1]+.1,y0),(TX[0],y0),ZF,z,BE_,[(TX[1]+.1-PX[1],TX[1]+.1-PX[0],ZF,ZF+HP)]);mur(B,(TX[0],y1),(TX[1]+.1,y1),ZF,z,BE_);mur(B,(TX[0],y0),(TX[0],y1),ZF,z,BE_)
    bo(B,XM-.12,TX[1]+.16,y1,y1+.16,z,z+.22,BE_);bo(B,XM-.12,XM,y0,y1+.16,z,z+.22,BE_)       # la bordure
    a,b_=PX;plat(B,a,b_,YD-.2,y0,ZF,BE_);plafond(B,a,b_,YD-.2,y0,ZF+HP,BE_);mur(B,(a,YD+.15),(a,y0),ZF,ZF+HP,BE_);mur(B,(b_,y0),(b_,YD+.15),ZF,ZF+HP,BE_)
    for u,v in((a-.0,a+.09),(b_-.09,b_)): bo(B,u,v,YD+.13,YD+.24,ZF,ZF+HP,PE,FA.T_ACIER,False)
    bo(B,a,b_,YD+.13,YD+.24,ZF+HP-.16,ZF+HP,PE,FA.T_ACIER,False);r,L=FA.repere((b_,YD+.24),(a,YD+.24));sig(B,r,'raies',.0,L,ZF+HP-.15,ZF+HP-.03,.012,.6)
    bo(B,b_-.09,b_-.02,3.72,3.98,ZF+1.12,ZF+1.52,PE,FA.T_NOIR,False);bo(B,b_-.115,b_-.08,3.76,3.94,ZF+1.16,ZF+1.24,PE,FA.T_CREME,False)         # le lecteur de carte
    # les fondations : quatre plots sur la terre du fond ; une longrine sous le mur de la maison
    [bo(B,x-.3,x+.3,y-.3,y+.3,ZF-.35,ZF-.12,BE_,0,False) for x in(-2.,2.) for y in(-1.,1.5)]
    for q in((-5.,PX[0]-.02,4.18,4.52),(PX[0]-.02,PX[1]+.02,4.18,4.52),(PX[1]+.02,6.02,4.18,4.52),(5.70,6.02,1.6,4.2)): bo(B,*q,-.84,-.68,BE_)
    B.bloc(SOL,-5.75,5.75,-4.25,4.5,-.42,-.02)      # la voute : la maison repose dessus
    # la salle
    X0,X1,Y0,Y1=SA;plat(B,X0,X1,Y0,Y1,ZF,DA_);plafond(B,X0,X1,Y0,Y1,ZP,BE_);mur(B,(X1,Y0),(X0,Y0),ZF,ZP,BE_);mur(B,(X0,Y0),(X0,Y1),ZF,ZP,BE_);mur(B,(X1,Y1),(X1,Y0),ZF,ZP,BE_);mur(B,(X0,Y1),(X1,Y1),ZF,ZP,BE_,[(PX[0]-X0,PX[1]-X0,ZF,ZF+HP)])
    bo(B,PX[0]-.1,PX[1]+.1,Y1-.05,Y1+.06,ZF+HP,ZF+HP+.12,PE,FA.T_ACIER,False)
    for x in(-2.7,0.,2.7): bo(B,x-.11,x+.11,Y0,Y1,ZP-.24,ZP,BE_,0,False)
    B.dedans.append((X0-.35,Y0-.35,X1+.35,Y1+.35,ZF-.1,ZP+.1));B.dedans.append((PX[0]-.35,YD-.3,PX[1]+.35,TY[0]+.2,ZF-.1,ZF+HP))
    for x in(-1.6,1.6): lampe(B,x,.1,ZP-.06,1.45,9.,False)
    FA.lanterne_mur(B,FA.repere((TX[0],y0),(TX[0],y1))[0],.65,ZF+1.75,.8,5.)
    # rateliers du fond : panneau de bois, tasseaux
    r,L=FA.repere((X1,Y0),(X0,Y0))
    for a,b_ in((.7,3.3),(4.7,7.3)):
        bx(B,r,a,b_,ZF+.75,ZF+2.15,0,.05,BH_,'xXyYZ');bx(B,r,a-.05,b_+.05,ZF+2.15,ZF+2.22,0,.09,BO_,'xXyYZ');bx(B,r,a-.05,b_+.05,ZF+.68,ZF+.75,0,.09,BO_,'xXyYZ')
        if B.pres: [bx(B,r,a+.2+k*.55,a+.25+k*.55,yy,yy+.05,.05,.19,PE,'xXyYZ',FA.T_NOIR) for k in range(5) for yy in(ZF+1.12,ZF+1.72)]
    bo(B,-1.05,1.05,Y0+.02,Y0+.5,ZF,ZF+.92,PE,FA.T_VERT);[bo(B,-1.0+.68*k,-.36+.68*k,Y0+.5,Y0+.52,ZF+.08+.42*j,ZF+.46+.42*j,PE,FA.T_ACIER,False) for k in range(3) for j in range(2)];sig(B,r,'plan',3.35,4.65,ZF+1.3,ZF+2.25,.03)
    # socle du minigun
    bo(B,-.85,.85,-.75,.15,ZF,ZF+.30,BE_);r2=FA.repere((-.85,-.75),(.85,-.75))[0];[sig(B,q,'raies',.0,l,ZF+.09,ZF+.21,.012,p_) for q,l,p_ in((r2,1.7,.9),(FA.repere((.85,.15),(-.85,.15))[0],1.7,.9),(FA.repere((.85,-.75),(.85,.15))[0],.9,.5),(FA.repere((-.85,.15),(-.85,-.75))[0],.9,.5))]
    # l'etabli, sa lampe et la vieille radio (mur ouest)
    bo(B,X0,X0+.75,-2.1,1.0,ZF+.84,ZF+.92,BH_);[bo(B,X0+.05,X0+.15,y-.05,y+.05,ZF,ZF+.84,BO_) for y in(-1.95,.85)];[bo(B,X0+.6,X0+.7,y-.05,y+.05,ZF,ZF+.84,BO_) for y in(-1.95,.85)];bo(B,X0,X0+.7,-2.0,.9,ZF+.24,ZF+.29,PL_)
    w=ZF+.92;bo(B,X0+.10,X0+.34,.10,.62,w,w+.32,BO_,0,False);rr=FA.repere((X0+.34,.10),(X0+.34,.62))[0];sig(B,rr,'radio',.02,.50,w+.02,w+.30,.006);B.pres and B.tube([(X0+.2,.56,w+.32),(X0+.14,.75,w+.85)],.006,PE,5,FA.T_ACIER)
    if B.pres:
        B.tube([(X0+.12,-1.2,w),(X0+.14,-1.2,w+.42),(X0+.42,-1.1,w+.62)],.016,PE,6,FA.T_NOIR);B.tour((X0+.44,-1.09,w+.46),[(.13,0),(.05,.16),(.0,.17)],PE,10,FA.T_VERT);B.tour((X0+.44,-1.09,w+.455),[(0,0),(.10,.0),(.1,.02)],'ind_lampe',10)
        B.boite(sols(X0+.45,-.45,w,12),-.16,.16,-.05,.05,0,.05,PE,'xXyYZ',FA.T_ACIER);[B.tour((X0+.2+.09*k,-1.75+.05*(k%2),w),[(.032,0),(.032,.12),(.015,.14),(0,.14)],PE,8,FA.T_CREME) for k in range(4)]
    B.lampes.append((X0+.5,-1.08,w+.38,(1.9,1.4,.75),4.5,False))
    # etagere de fer (mur est), bidons, tabouret, tapis
    [bo(B,X1-.5,X1-.02,.35,2.0,ZF+h_,ZF+h_+.03,PE,FA.T_ACIER) for h_ in(.12,.68,1.24,1.80)];[bo(B,x-.02,x+.02,y-.02,y+.02,ZF,ZF+1.86,PE,FA.T_NOIR,False) for x in(X1-.48,X1-.04) for y in(.37,1.98)]
    if B.pres:
        for h_,L_ in((.15,((.6,.42,.3,PL_,0),(1.2,.5,.34,PE,FA.T_VERT),(1.72,.34,.26,PL_,0))),(.71,((.62,.4,.24,PE,FA.T_VERT),(1.1,.34,.3,PE,FA.T_CREME),(1.6,.5,.22,PL_,0))),(1.27,((.75,.6,.18,PL_,0),(1.5,.36,.28,PE,FA.T_ROUGE)))): [bx(B,SOL,X1-.42,X1-.10,y-l/2,y+l/2,ZF+h_,ZF+h_+k,m,'xXyYZ',t_) for y,l,k,m,t_ in L_]
        [B.tour((X1-.45+.02*k,-.15+.0*k,ZF),[(.0,0),(.22,.0),(.23,.03),(.215,.3),(.23,.32),(.215,.6),(.23,.62),(.2,.64),(0,.64)],PE,14,FA.T_ROUGE) for k in range(1)];B.tour((X0+1.15,-.5,ZF),[(0,.44),(.17,.44),(.17,.48),(0,.485)],BO_,12);[B.tube([(X0+1.15+.13*u,-.5+.13*v,ZF),(X0+1.15+.08*u,-.5+.08*v,ZF+.45)],.014,PE,5,FA.T_NOIR) for u in(-1,1) for v in(-1,1)]
    # caisses, armoire
    caisse(B,3.45,-2.05,ZF,90,k='mun');caisse(B,3.45,-2.05,ZF+.36,82,k='mun');caisse(B,3.5,-.95,ZF,90,k='mun');caisse(B,3.3,2.45,ZF,8,.9,.6,.5);caisse(B,-3.3,2.45,ZF,-6,.9,.6,.5);caisse(B,-3.35,2.42,ZF+.5,10,.6,.45,.34)
    B.pres and [B.tube([(X0+.1+.12*k,Y1-.1,ZP-.02),(X0+.1+.12*k,Y0+.1,ZP-.02)],.035,PE,7,(FA.T_ROUGE,FA.T_ACIER)[k%2]) for k in range(2)]
    # dehors : deux battants de bois ouverts, la main courante, la plaque et le boitier du voyant
    for i in range(2):
        a=XM+.12+i*2.2;f=R((a,TY[0]-.03,z+.02),X3,(0,-.10,.995));g=R((a+2.08,y1+.18,z+.20),(-1,0,0),(0,.955,-.296))
        for q in(f,g):
            [bx(B,q,.01+k*.42,.41+k*.42,0,.72,-.02,.025,BH_,'xXyYzZ') for k in range(5)]
            if B.pres: [bx(B,q,.08,2.02,e,e+.09,.025,.06,BO_,'xXyYZ') for e in(.10,.54)];bx(B,q,.95,1.13,.30,.33,.03,.075,PE,'xXyYZ',FA.T_NOIR)
    if B.pres: B.tube([(TX[1]+.05,y1-.07,z+.95),(TX[1]-.1,y1-.07,z+.9),(XM,y1-.07,ZF+.95)],.022,PE,7,FA.T_NOIR);[B.tube([(x,y1-.07,z+(x-TX[1])*(z-ZF)/(TX[1]-XM)+.92),(x,y1-.01,z+(x-TX[1])*(z-ZF)/(TX[1]-XM)+.86)],.014,PE,5,FA.T_NOIR) for x in(3.1,4.6,6.1)]
    r,_=FA.repere((6.,4.5),(-6.,4.5));bx(B,r,.28,.42,1.20,1.42,.05,.12,PE,'xXyYZ',FA.T_NOIR);sig(B,r,'six',.21,.49,1.56,1.84,.075);bx(B,r,.20,.50,1.55,1.85,.03,.07,PE,'xXyY',FA.T_BLEU)
    r,_=FA.repere((-6.,-4.5),(1.2,-4.5));bx(B,r,5.70,6.04,1.55,1.89,.03,.07,PE,'xXyY',FA.T_BLEU);sig(B,r,'six',5.71,6.03,1.56,1.88,.075)
def porte_blindee(B):
    SOL=sols(-.1,0,0)
    w,h=1.6,HP;bx(B,SOL,0,w,-.07,.07,.01,h-.01,PE,'xXyYzZ',FA.T_GRIS if hasattr(FA,'T_GRIS') else FA.T_ACIER)
    for s in(1,-1):
        r=R((w-.1,.07,0),(-1,0,0),Z3_) if s>0 else R((-.1,-.07,0),X3,Z3_)
        for q in((.10,w-.10,.10,.20),(.10,w-.10,h-.24,h-.14),(.10,.20,.20,h-.24),(w-.20,w-.10,.20,h-.24)): bx(B,r,*q,0,.045,PE,'xXyYZ',FA.T_ACIER)
        sig(B,r,'raies',.20,w-.20,.22,.40,.006,.7);s>0 and sig(B,r,'acces',.42,1.18,1.62,2.0,.02)
        if B.pres and s>0:
            c=np.array(r.p(w/2,1.10,.13));P=[c+np.array(r.x)*.25*math.cos(a)+np.array(r.y)*.25*math.sin(a) for a in np.linspace(0,2*math.pi,17)];B.tube(P,.026,PE,7,FA.T_ROUGE);[B.tube([c,c+np.array(r.x)*.25*math.cos(a)+np.array(r.y)*.25*math.sin(a)],.016,PE,6,FA.T_ROUGE) for a in np.arange(5)*2*math.pi/5];B.tube([r.p(w/2,1.10,0),r.p(w/2,1.10,.17)],.05,PE,9,FA.T_ACIER)
            for a in(.15,w-.15):
                for y in(.32,.75,1.2,1.65,2.0): bx(B,r,a-.025,a+.025,y-.025,y+.025,.045,.065,PE,'xXyYZ',FA.T_NOIR)
# ---------------------------------------------------------------- l'abri de la foret
NOI='ind_noir';NOI_=BO_;AX,AY=2.1,(-1.6,1.9);AH=2.15;YF=-2.15
_q=np.random.default_rng(11);_nb=_q.uniform(0,6.28,(6,2));_fr=[(.7,.4),(.35,.8),(1.3,.9),(.9,1.5),(1.9,.6),(.5,1.9)]
def bosse(x,y):
    """height of the mound over the ground of the door"""
    d=math.hypot(max(0,abs(x)-1.9),max(0,y-1.7,-1.9-y));k=min(1,d/5.0);s=k*k*(3-2*k);n=sum(math.sin(a*x+p)*math.sin(c*y+q) for(a,c),(p,q) in zip(_fr,_nb))/2.4;return 2.95-4.3*s+.16*n*(1-.3*k)
bord=lambda y:.82+.22*max(0,YF-y)
def abri(B):
    pas=.8 if B.pres else 1.6 if not B.loin else 2.4;V=lambda x,y:np.array((x,y,bosse(x,y)))
    def patch(G):
        for i in range(len(G)-1):
            for j in range(len(G[0])-1):
                a,b_,c,d=G[i][j],G[i][j+1],G[i+1][j+1],G[i+1][j]
                for t in((a,b_,c),(a,c,d)):
                    n=np.cross(t[1]-t[0],t[2]-t[0]);l=np.linalg.norm(n)
                    if l<1e-6: continue
                    n=n/l;t=t if n[2]>0 else t[::-1];n=n if n[2]>0 else -n;e=N3(np.cross((0,1,0),n));r=R(t[0],e,np.cross(n,e));B.face(r,[((p-t[0])@r.x,(p-t[0])@r.y,0) for p in t],TE_,0,uv=np.array([(p[0]/3.4+.21*p[2],p[1]/3.4) for p in t]));B.bute(list(t))
    li=lambda a,b_,s:np.linspace(a,b_,max(2,int(round(abs(b_-a)/s))+1));patch([[V(x,y) for x in li(-7.4,7.4,pas)] for y in li(YF,7.4,pas)])
    for s in(-1,1): patch([[V(s*(bord(y)+(7.4-bord(y))*k),y) for k in(li(0,1,pas/6.6) if s>0 else li(1,0,pas/6.6))] for y in li(-7.0,YF,pas)])
    if B.loin: return
    # les cotes de l'entree : pierres seches qui suivent la butte
    Y=li(-6.2,YF,.5)
    for s in(-1,1):
        for a,b_ in zip(Y,Y[1:]):
            za,zb=max(.0,bosse(bord(a),a) if s>0 else bosse(-bord(a),a)),max(.0,bosse(s*bord(b_),b_));zz=max(za,zb)
            if zz<.1: continue
            p,q,zp,zq=((s*bord(b_),b_),(s*bord(a),a),zb,za) if s>0 else ((s*bord(a),a),(s*bord(b_),b_),za,zb);r,L=FA.repere(p,q);zp+=.06;zq+=.06
            B.face(r,[(0,-.4,0),(L,-.4,0),(L,zq,0),(0,zp,0)],RC_,0);B.face(R(r.p(0,zp,0),N3(r.p(L,zq,0)-r.p(0,zp,0)),(-r.z)),[(0,0,0),(math.hypot(L,zq-zp),0,0),(math.hypot(L,zq-zp),.3,0),(0,.3,0)],RC_,0);B.bloc(r,0,L,-.4,min(zp,zq),-.3,0)
    # facade : linteau de rondin, montants, pierre au-dessus
    r,L=FA.repere((-bord(YF),YF),(bord(YF),YF));T=[(L/2-.5,L/2+.5,-.1,1.93)];B.nappe(r,0,L,-.1,bosse(0,YF)+.06,RC_,0,'plat',T,rangs=(0,1));blocs(B,r,L,-.1,2.9,T,.5);B.pres and [B.tableau(r,*h_,.5,RC_,0) for h_ in T]
    B.tube([(-1.05,YF-.02,2.06),(1.05,YF-.02,2.06)],.14,BO_,9);[B.tube([(e,YF+.02,-.2),(e,YF+.02,1.95)],.10,BO_,8) for e in(-.62,.62)]
    # dedans : rondins couches, plancher, plafond de rondins sur une poutre
    a,(y0,y1)=AX,AY;plat(B,-.5,.5,YF-.1,y0,.02,PI_);plat(B,-a,a,y0,y1,.02,PL_);plafond(B,-a,a,y0,y1,AH,BO_);RT=.135;n=8
    for x0,x1,yy,o in((-a,a,y1,'n'),(-a,-.5,y0,'s'),(.5,a,y0,'s')):
        s_=1 if o=='n' else -1;[B.tube([(x0,yy+s_*.05,.12+k*RT*2),(x1,yy+s_*.05,.12+k*RT*2)],RT,BO_,8 if B.pres else 5) for k in range(n)];B.bloc(SOL,x0,x1,min(yy,yy+s_*.2),max(yy,yy+s_*.2),0,AH)
    for s in(-1,1): [B.tube([(s*(a+.05),y0,.12+k*RT*2),(s*(a+.05),y1,.12+k*RT*2)],RT,BO_,8 if B.pres else 5) for k in range(n)];B.bloc(SOL,min(s*a,s*(a+.2)),max(s*a,s*(a+.2)),y0,y1,0,AH)
    [B.tube([(x,y0,AH+.02),(x,y1,AH+.02)],.10,BO_,7) for x in np.linspace(-a+.2,a-.2,10 if B.pres else 5)];B.tube([(-a,.1,AH-.16),(a,.1,AH-.16)],.11,BO_,9);[B.tube([(e,.1,0),(e,.1,AH-.2)],.09,BO_,8) for e in(-a+.12,a-.12)]
    B.dedans.append((-a-.3,y0-.3,a+.3,y1+.3,-.1,AH+.1))
    for p,q in(((a+.12,y0-.12),(-a-.12,y0-.12)),((-a-.12,y0-.12),(-a-.12,y1+.12)),((-a-.12,y1+.12),(a+.12,y1+.12)),((a+.12,y1+.12),(a+.12,y0-.12))): r,L=FA.repere(p,q);B.nappe(r,0,L,-.05,AH+.12,NOI_,0,'plat',[(L/2-.62,L/2+.62,-.05,1.98)] if p[1]==q[1]<0 else [],rangs=(0,));
    bo(B,-a-.12,a+.12,y0-.12,y1+.12,AH+.10,AH+.14,BO_,0,False)
    [bo(B,x-.25,x+.25,y-.25,y+.25,-1.9,-.12,BO_,0,False) for x in(-.9,.9) for y in(1.2,)]
    # lit de camp a gauche
    bx(B,SOL,-1.95,-1.2,-.3,1.65,.36,.42,'ind_toile','xXyYzZ',FA.T_VERT,True);[B.tube([(e,-.32,.42),(e,1.67,.42)],.022,BO_,6) for e in(-1.96,-1.19)]
    if B.pres: [B.tube([(-1.96+.77*u,y,0.02),(-1.96+.77*(1-u),y,.42)],.018,BO_,5) for y in(-.2,.68,1.55) for u in(0,1)];bx(B,SOL,-1.9,-1.25,1.25,1.6,.42,.53,'ind_toile','xXyYZ',FA.T_CREME);bx(B,SOL,-1.97,-1.18,-.3,.55,.425,.46,'ind_toile','xXyYZ',FA.T_ROUGE)
    # table faite d'une caisse, lampe tempete ; etagere et conserves
    caisse(B,1.55,1.35,.02,4,.8,.7,.62);B.lampes.append((1.5,1.2,1.05,(2.0,1.35,.65),5.5,False))
    if B.pres: B.tour((1.5,1.3,.64),[(.08,0),(.085,.03),(.05,.05),(.05,.07)],PE,10,FA.T_ROUGE);B.tour((1.5,1.3,.71),[(.05,0),(.065,.07),(.045,.15)],'ind_lampe',9);B.tour((1.5,1.3,.86),[(.05,0),(.06,.02),(.02,.07),(0,.07)],PE,9,FA.T_ROUGE)
    bo(B,1.72,2.0,-1.2,.0,1.18,1.22,BH_,0,False);B.pres and [B.tour((1.86,-1.05+.17*k,1.22),[(.045,0),(.045,.12),(0,.12)],PE,8,(FA.T_ROUGE,FA.T_CREME,FA.T_VERT)[k%3]) for k in range(6)]
    r,_=FA.repere((-a,y1),(a,y1));bx(B,r,1.72,2.18,1.22,1.80,.09,.13,BH_,'xXyYZ');sig(B,r,'photo',1.75,2.15,1.25,1.77,.135);caisse(B,1.5,-1.1,.02,92,k='mun')
    # trois pierres empilees, l'indice
    for z_,q,h_ in((0,.42,.30),(.27,.31,.24),(.49,.19,.19)): B.tour((-2.35+.03*z_,-6.35,z_-.03),[(0,0),(q*.8,.02),(q,h_*.4),(q*.86,h_*.8),(q*.4,h_),(0,h_)],RC_,8 if B.pres else 6)
    B.bloc(SOL,-2.65,-2.05,-6.65,-6.05,0,.5)
def porte_rouille(B):
    w,h=1.0,1.9;bx(B,SOL,0,w,-.03,.03,.02,h,RO_,'xXyYzZ')
    for s in(1,-1):
        r=R((w,.03,0),(-1,0,0),Z3_) if s>0 else R((0,-.03,0),X3,Z3_);[bx(B,r,.02,w-.02,y,y+.10,0,.022,RO_,'xXyYZ') for y in(.22,.95,1.62)];[bx(B,r,x,x+.06,.05,h-.05,0,.018,RO_,'xXyYZ') for x in(.02,w-.08)];k=.10 if s<0 else w-.22;k=w-.24 if s<0 else .12;bx(B,r,k,k+.12,.98,1.22,.02,.06,PE,'xXyYZ',FA.T_NOIR);bx(B,r,k+.05,k+.075,1.04,1.10,.06,.064,NOI,'Z')
        if B.pres: [bx(B,r,x-.012,x+.012,y-.012,y+.012,.02,.034,RO_,'xXyYZ') for y in(.27,1.0,1.67) for x in np.arange(.1,.95,.16)]
# ---------------------------------------------------------------- le coffre de la banque
def coffre(B):
    w,d,h=.55,.42,1.42;G=FA.T_VERT
    for q in((-w,-w+.09,-d,d,0,h),(w-.09,w,-d,d,0,h),(-w+.09,w-.09,d-.09,d,0,h),(-w+.09,w-.09,-d,d-.09,0,.12),(-w+.09,w-.09,-d,d-.09,h-.10,h)): bx(B,SOL,*q,PE,'xXyYzZ',G,True)
    bx(B,SOL,-w-.04,w+.04,-d-.03,d+.02,-.02,.06,PE,'xXyYZ',FA.T_NOIR)
    if B.loin: return
    for z in(.50,.88): bx(B,SOL,-w+.09,w-.09,-d+.06,d-.09,z,z+.025,PE,'xXyYzZ',FA.T_ACIER)
    if B.pres:
        for z,x,y in((.12,-.25,.0),(.12,.02,.05),(.12,.27,-.02),(.21,-.12,.02),(.21,.15,.02)): bx(B,SOL,x-.11,x+.11,y-.05,y+.05,z,z+.075,PE,'xXyY',FA.T_CREME);r=R((x-.11,y-.05,z+.075),X3,Y3);sig(B,r,'or_',0,.22,0,.10,.001)
        for z in(.525,.905):
            for k in range(3):
                for j in range(2+k%2): x=-.27+k*.27;bx(B,SOL,x-.10,x+.10,-.06,.05,z+j*.05,z+j*.05+.045,PE,'xXyY',FA.T_VERT);r=R((x-.10,-.06,z+j*.05+.045),X3,Y3);sig(B,r,'billets',0,.20,0,.11,.001)
def porte_coffre(B):
    w,h=.92,1.20;bx(B,SOL,0,w,-.055,.055,0,h,PE,'xXyYzZ',FA.T_VERT);r=R((0,-.055,0),X3,Z3_)
    for q in((.05,w-.05,.05,.08),(.05,w-.05,h-.08,h-.05),(.05,.08,.08,h-.08),(w-.08,w-.05,.08,h-.08)): bx(B,r,*q,0,.014,PE,'xXyYZ',FA.T_CREME)
    sig(B,r,'cadran',.34,.58,.68,.92,.012)
    if B.pres: B.tube([r.p(.46,.80,0),r.p(.46,.80,.06)],.045,PE,12,FA.T_ACIER);[B.tube([r.p(.46,.42,.05),r.p(.46+.13*math.cos(a),.42+.13*math.sin(a),.07)],.013,PE,6,FA.T_ACIER) for a in(.5,2.6,4.7)];B.tube([r.p(.46,.42,0),r.p(.46,.42,.08)],.03,PE,8,FA.T_ACIER);[B.tube([(.0,-.05,z),(.0,-.05,z+.16)],.03,PE,7,FA.T_ACIER) for z in(.15,.85)]
BATT=dict(cave=[dict(x=PX[0],y=YD,z=ZF,a=0,w=1.4,h=HP,s=1,o=0,gl=1.62,m='qt_porte_blindee',t='metal',d=[1.8,YD],v='n')],abri=[dict(x=-.5,y=YF+.30,z=.02,a=0,w=1.0,h=1.9,s=1,o=100,m='qt_porte_rouille',t='metal',d=[0,YF+.30],v='s')],coffre=[dict(x=-.46,y=-.42,z=.12,a=0,w=.92,h=1.2,s=1,o=-115,m='qt_porte_coffre',t='metal',d=[0,-.42],v='s')])
TOUS=dict(cave=(cave,'qt_porte_blindee',porte_blindee),abri=(abri,'qt_porte_rouille',porte_rouille),coffre=(coffre,'qt_porte_coffre',porte_coffre))
if __name__=='__main__':
    MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS]:
        t0=time.time()
        try:
            f,pn,pf=TOUS[n];P_=Paquet();fab(P_,'entrepot_qt_'+n,rentre(f),8);P_.assets['entrepot_qt_'+n]['battants']=BATT[n];fab(P_,pn,pf,6);[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+'pret/entrepot_qt_'+n,MT)
            for k,a in P_.assets.items(): print('OK',k,round(time.time()-t0),'s',os.path.getsize(D+'pret/entrepot_qt_'+n+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']},'col',a['col']['n'],'taille',a['taille'],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1500:],flush=True)
