"""lib_ml.py : outils de MORTE-LUNE : facades de pierre claire, combles d'ardoise, balustres, et de vrais meubles. Dos des meubles vers +y quand a = 0."""
from lib_fs import *
import lib_vt as V_, lib_fs as FS_
from lib_vt import fen,bx,offset,CR,VE,HF,ROSE,JPALE,CIELP,VTENDRE,BL_,PQ_,CA,DL,TO_
MATM={}
def _n(n,c,k,r=0,fil=None):
    MATM[n]=dict(couleur='ml_%s_col.webp'%c,**(dict(relief='ml_%s_nor.webp'%c,rugosite_metal='ml_%s_arm.webp'%c) if r==1 else dict(relief=r+'_nor.webp',rugosite_metal=r+'_arm.webp') if r else {}),rugosite=.85,metal=0.,verre=False);COTE[n]=k
    if fil: FIL[n]=fil
# les noms en ind_im_enduit_* passent par la matiere PROPRE du jeu (industrie.js : ni taches ni coulures)
PS,SL,MR,PH,AJ,PF,LV,SM='ind_im_enduit_mur','ind_im_enduit_ardoise','ind_im_enduit_marbre','ind_im_enduit_parquet','ind_im_enduit_acajou','ind_im_plafond','ind_ml_livres','ind_signes_ml';LAI='ind_im_enduit_laiton';MATM[LAI]=dict(couleur='ml_laiton_col.webp',rugosite=.35,metal=0.,verre=False);AJC='ind_im_enduit_acajou_c';TP,PLAN_,VEL='ind_im_enduit_taille','ind_im_enduit_plancher','ind_im_enduit_velours'
_n(PS,'pierre',3.,1);MATM[PS]['couleur']='ml_mur_col.webp';_n(SL,'ardoise',2.6,1);_n(MR,'marbre',2.4,1);MATM[MR]['couleur']='ml_marbre2_col.webp';_n(PH,'parquet2',2.2);_n(AJ,'acajou2',1.3,'tf_bois','v');_n(TP,'taille',2.,'im_enduit');_n(PLAN_,'plancher',1.8,'tf_bois','v');_n(VEL,'velours',.62);PQ_=PLAN_;MATM[PF]=dict(couleur='im_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[PF]=2.;_n(LV,'livres',1.36);_n(SM,'signes',1.);PA={};PLA='ind_im_enduit';MATM[PLA]=dict(MATM[PF],couleur='im_enduit_col.webp');COTE[PLA]=2.;PAI='ind_ml_paille';_n(PAI,'paille',.8)
for c,k in(('vert','sauge'),('bleu','bleu'),('corail','ocre')): PA[c]='ind_im_'+k;MATM[PA[c]]=dict(MATM[PF],couleur='im_%s_col.webp'%k);COTE[PA[c]]=2.
base.SANS=tuple(base.SANS)+(SM,VEL,LAI,AJC);MATM[AJC]=MATM[AJ];COTE[AJC]=COTE[AJ];FIL[AJC]=FIL[AJ];TO='ind_toile'
CT=__import__('json').load(open(D+'donnees/signes.json'))   # planche 2048 (signes_ml.py)
def si(B,r,k,x,y,w,dz=.012,h=None):
    a,b_,cw,ch=CT[k];h=h or w*ch/cw
    if B.loin or B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+1)/2048,(b_+1)/2048,(a+cw-1)/2048,(b_+ch-1)/2048;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SM,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def cous(B,r,x0,x1,y0,y1,z0,z1,m=TO,t=0,n=4,e=4.):
    """a soft box: cushion, mattress, dust sheet"""
    if B.loin: return
    if not B.pres: B.boite(r,x0,x1,y0,y1,z0,z1,m,"xXyYZ",t);return
    n=min(n,3);c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;M_=np.array([r.x,r.y,r.z],float);G_=np.linspace(-1,1,n+1)
    for ax in range(3):
        for s in(-1,1):
            i,j=[(1,2),(2,0),(0,1)][ax];Q=np.zeros(((n+1)**2,3));a,b_=np.meshgrid(G_,G_,indexing='ij');Q[:,ax]=s;Q[:,i],Q[:,j]=a.ravel(),b_.ravel();Q/=((abs(Q)**e).sum(1)**(1/e))[:,None];N=np.sign(Q)*abs(Q)**(e-1)/h;N/=np.linalg.norm(N,axis=1,keepdims=True)
            X=[q for u in range(n) for v in range(n) for q in((u*(n+1)+v,(u+1)*(n+1)+v,(u+1)*(n+1)+v+1),(u*(n+1)+v,(u+1)*(n+1)+v+1,u*(n+1)+v+1))];X=X if s>0 else [q[::-1] for q in X];P=np.array(r.o,float)+(c+Q*h)@M_;B.tri(m,P,N@M_,np.stack([(Q*h)[:,i],-(Q*h)[:,j]],1)/COTE.get(m,1.),t,X)
def rev(B,c,prof,m,n=16,t=0,sx=1.,sy=1.,a=0.):
    """turned on an ellipse"""
    if B.loin: return
    n=n if B.pres else 8;g=math.radians(a);V=[];U=[];k=len(prof)
    for i in range(n+1):
        w=2*math.pi*i/n
        for q,z in prof: x,y=q*sx*C_(w),q*sy*S__(w);V.append((c[0]+x*C_(g)-y*S__(g),c[1]+x*S__(g)+y*C_(g),c[2]+z));U.append((w*sx*.5,-z))
    X=[q for i in range(n) for j in range(k-1) for q in((i*k+j,(i+1)*k+j,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,i*k+j+1))];V=np.array(V);B.tri(m,V,lisse(V,X),np.array(U)/COTE.get(m,1.),t,X)
pat=lambda B,r,x,y,h,w=.035,m=AJ,z=0.,t=0:B.pres and B.tour(r.p(x,y,z),[(w*.55,0),(w*.8,h*.08),(w*.5,h*.14),(w,h*.62),(w*1.1,h*.82),(w*1.1,h)],m,5,t)
# ---------- meubles ----------
def chaise2(B,x,y,z,a,t=ROUGE):
    if not B.pres: return
    r=sols(x,y,z,a);[pat(B,r,u,-.2,.42,.028) for u in(-.2,.2)];[B.tube([r.p(u,.2,0),r.p(u,.2,.44),r.p(u*.92,.27,1.02)],.02,AJ,5) for u in(-.2,.2)];B.boite(r,-.24,.24,-.24,.23,.40,.45,AJ,"xXyYz");cous(B,r,-.23,.23,-.23,.21,.42,.52,TO,t,3);k=R(r.p(0,.245,.78),r.x,N3(r.z+r.y*.13));cous(B,k,-.17,.17,-.18,.18,-.03,.05,TO,t,3);B.barre(r.p(-.2,.27,1.02),r.p(.2,.27,1.02),(0,0,1),.03,.06,AJ)
def fauteuil(B,x,y,z,a,t,L=.8):
    """armchair (L .8) or sofa (L 1.9)"""
    r=sols(x,y,z,a);w=L/2;n=max(1,round((L-.2)/.62));B.bloc(r,-w,w,-.4,.42,0,.62,"xXyYZ");B.bloc(r,-w,w,.2,.42,.6,.98,"xXyYZ");[pat(B,r,u,v,.16,.04) for u in(-w+.07,w-.07) for v in(-.33,.33)];B.boite(r,-w+.02,w-.02,-.37,.38,.15,.27,AJ,"xXyYz");l=(L-.26)/n
    for i in range(n): cous(B,r,-w+.13+i*l+.005,-w+.13+(i+1)*l-.005,-.41,.24,.25,.48,TO,t);cous(B,r,-w+.13+i*l+.005,-w+.13+(i+1)*l-.005,.12,.42,.42,1.0,TO,t)
    [cous(B,r,*sorted((s*w,s*(w-.16))),-.4,.40,.24,.66,TO,t) for s in(-1,1)];L>1 and [cous(B,r.a(u,.02,.62).rz(g_),-.2,.2,-.07,.07,-.17,.19,TO,c) for u,g_,c in((-w+.4,.2,JPALE),(w-.42,-.25,BL_))]
canape2=lambda B,x,y,z,a,t:fauteuil(B,x,y,z,a,t,1.95)
def tapis2(B,x,y,z,a,t=ROUGE,L=3.2,W=2.1):
    if B.loin: return
    r=sols(x,y,z,a);[B.boite(r,-L/2+e,L/2-e,-W/2+e,W/2-e,0,.008+.003*i,TO,"xXyYZ",c) for i,(e,c) in enumerate(((0,OCRE),(.07,t),(.3,CREME),(.36,t)))]
def lit2(B,x,y,z,a,t):
    """four-poster bed: turned posts, canopy, curtains, quilt, pillows"""
    r=sols(x,y,z,a);B.bloc(r,-.95,.95,-1.08,1.1,0,.62,"xXyYZ");B.boite(r,-.92,.92,-1.03,1.03,.2,.38,AJ,"xXyYz",fil='x');cous(B,r,-.88,.88,-1.0,1.0,.3,.6,TO,BL_);cous(B,r,-.93,.93,-1.05,.42,.36,.66,TO,t);cous(B,r,-.93,.93,.30,.56,.4,.69,TO,CREME);[cous(B,r,u-.36,u+.36,.56,.98,.54,.76,TO,BL_) for u in(-.42,.42)]
    B.boite(r,-.92,.92,1.02,1.1,.2,1.35,AJ,"xXyYZ",fil='x');B.pres and cous(B,r,-.78,.78,.96,1.05,.72,1.26,TO,t)
    for u in(-.93,.93):
        for v in(-1.05,1.07): B.loin or B.tour(r.p(u,v,0),[(.05,0),(.06,.3),(.035,.42),(.05,1.1),(.03,1.3),(.042,2.2)],AJ,6 if B.pres else 4);B.bloc(r,u-.04,u+.04,v-.04,v+.04,0,2.2,"xXyY")
    B.loin or (B.boite(r,-1.02,1.02,-1.14,1.16,2.18,2.28,AJ,"xXyYzZ"),B.boite(r,-.98,.98,-1.1,1.12,1.98,2.18,TO,"xXyY",t),B.boite(r,-.96,.96,-1.08,1.1,2.15,2.17,TO,"z",CREME))
    if B.pres: [voile_b(B,*[tuple(r.p(u,v,0)[:2]) for v in vv],z+.12,z+2.1,int(u*3)+4,TO,False,.12,.02,t) for u,vv in((-.95,(1.06,.56)),(.95,(.56,1.06)))]
def armoire2(B,x,y,z,a,t=0,L=1.4,H=2.15):
    r=sols(x,y,z,a);w=L/2;B.bloc(r,-w,w,-.29,.29,0,H,"xXyYZ");B.boite(r,-w,w,-.27,.28,.1,H-.12,AJ,"xXyYZ",fil='z');B.loin or [B.boite(r,-w-e,w+e,-.27-e,.29,h0,h1,AJ,"xXyYzZ",fil='x') for e,h0,h1 in((.03,0,.12),(.04,H-.14,H-.07),(.08,H-.07,H))]
    if B.pres:
        for s in(-1,1):
            u0,u1=sorted((s*.02,s*(w-.05)));B.boite(r,u0,u1,-.29,-.27,.16,H-.2,AJ,"xXyYZz",fil='z')
            for h0,h1 in((.26,.92),(1.04,H-.32)): B.boite(r,u0+.09,u1-.09,-.31,-.29,h0,h1,AJ,"xXyYZz",fil='x');B.boite(r,u0+.14,u1-.14,-.318,-.31,h0+.05,h1-.05,AJ,"xXyZz",fil='z')
            B.tour(r.p(s*.07,-.31,1.0),[(.018,-.02),(.022,.0),(.018,.02)],PE,6,OCRE)
def commode2(B,x,y,z,a,t=CREME,L=1.2,dec=1):
    r=sols(x,y,z,a);w=L/2;B.bloc(r,-w,w,-.27,.26,0,.88,"xXyYZ");[pat(B,r,u,v,.14,.04) for u in(-w+.06,w-.06) for v in(-.2,.2)];B.boite(r,-w,w,-.24,.25,.13,.82,AJ,"xXyYz",fil='x');B.boite(r,-w-.03,w+.03,-.28,.26,.82,.86,MR,"xXyYzZ")
    if B.pres:
        for k in range(3): B.boite(r,-w+.04,w-.04,-.262,-.24,.17+.215*k,.365+.215*k,AJ,"xXyYzZ",fil='x');[B.boite(r,u-.06,u+.06,-.28,-.262,.26+.215*k,.275+.215*k,PE,"xXyYzZ",OCRE) for u in(-w*.5,w*.5)]
        if dec==1: B.tour(r.p(.3,0,.86),[(.05,0),(.10,.06),(.11,.16),(.05,.26),(.065,.3),(.05,.3)],PE,10,t);V_.touffe(B,*r.p(.3,0,0)[:2],z+1.12,.16,.16,.3,3)
        elif dec==2: B.tour(r.p(-.25,0,.86),[(.07,0),(.03,.05),(.045,.2),(.02,.3)],PE,8,OCRE);B.tour(r.p(-.25,0,1.14),[(.17,0),(.09,.22)],TO,10,CREME);B.lampes.append((*r.p(-.25,-.2,1.3),(1.1,.85,.5),4.5,False))
def table2(B,x,y,z,a,t=ROUGE,L=2.2,W=1.0,n=3,garnie=True):
    """a laid table with turned legs, its chairs a little askew"""
    r=sols(x,y,z,a);q=random.Random(int(x*7+y*3));B.bloc(r,-L/2,L/2,-W/2,W/2,0,.78,"xXyYZ");B.boite(r,-L/2,L/2,-W/2,W/2,.74,.78,AJ,"xXyYzZ",fil='x');B.loin or B.boite(r,-L/2+.08,L/2-.08,-W/2+.08,W/2-.08,.63,.74,AJ,"xXyY",fil='x');[pat(B,r,u,v,.68,.055) for u in(-L/2+.13,L/2-.13) for v in(-W/2+.13,W/2-.13)]
    if not B.pres: return
    B.boite(r,-L/2+.1,L/2-.1,-.2,.2,.781,.786,TO,"xXyYZ",t)
    for i in range(n):
        u=(i+.5)*L/n-L/2
        for s in(-1,1):
            chaise2(B,*r.p(u+q.uniform(-.06,.06),s*(W/2+q.uniform(.16,.36)),0)[:2],z,a+(0 if s>0 else 180)+q.uniform(-14,14),t)
            if garnie: B.tour(r.p(u,s*(W/2-.2),.78),[(.06,0),(.125,.018),(.13,.022),(0,.01)],PE,10,BL_);B.tour(r.p(u+.2,s*(W/2-.26),.78),[(.03,0),(.006,.02),(.006,.08),(.035,.12),(.03,.17)],PE,6,CIELP)
    garnie and chandelier(B,*r.p(0,0,.785))
def chandelier(B,x,y,z):
    B.tour((x,y,z),[(.07,0),(.02,.03),(.028,.14),(.012,.24)],PE,8,OCRE);[(B.tube([(x,y,z+.16),(x+u*.7,y,z+.13),(x+u,y,z+.24)],.008,PE,4,OCRE),B.tube([(x+u,y,z+.24),(x+u,y,z+.38)],.012,PE,5,BL_),B.tour((x+u,y,z+.38),[(.01,0),(.012,.02),(0,.05)],LA_,4)) for u in(-.13,0,.13)]
def biblio(B,x,y,z,a,L=2.4,H=3.2,g=0):
    """a true bookcase: plinth, uprights, shelves full of books, cornice"""
    r=sols(x,y,z,a);B.bloc(r,-L/2,L/2,-.2,.2,0,H,"xXyYZ");B.boite(r,-L/2,L/2,.14,.18,0,H,AJ,"yYxXZ");n=max(1,round(L/1.1));[B.boite(r,-L/2+i*(L-.05)/n,-L/2+i*(L-.05)/n+.05,-.18,.16,.1,H-.12,AJ,"xXyZ",fil='z') for i in range(n+1)];[B.boite(r,-L/2-e,L/2+e,-.2-e,.18,h0,h1,AJ,"xXyYzZ",fil='x') for e,h0,h1 in((.02,0,.12),(.03,H-.14,H-.07),(.07,H-.07,H))]
    k=int((H-.3)/.36);f=R(r.p(0,-.1,0),r.x,r.z);hh=(H-.28)/k
    for i in range(k):
        h=.12+hh*i;B.loin or B.boite(r,-L/2+.04,L/2-.04,-.17,.14,h+hh-.03,h+hh,AJ,"yzZ",fil='x')
        q=(i+g)%4;u0=.31*i+g*.17;B.face(f,[(-L/2+.05,h),(L/2-.05,h),(L/2-.05,h+hh-.06),(-L/2+.05,h+hh-.06)],LV,0,uv=np.array([(u0,(q+.97)/4),(u0+L/1.36,(q+.97)/4),(u0+L/1.36,(q+.10)/4),(u0,(q+.10)/4)]))
def chem2(B,x,y,z,a,zt,k='p1',feu=True):
    """marble fireplace: jambs, carved lintel, mantel, chimney breast with a picture, logs and fire"""
    r=sols(x,y,z,a);h=zt-z;B.bloc(r,-.95,.95,-.3,.32,0,1.2,"xXyYZ");B.bloc(r,-.72,.72,0.,.32,1.2,h,"xXyY");[(B.boite(r,*u,-.26,.3,0,1.02,MR,"xXyY"),B.pres and B.boite(r,u[0]+.05,u[1]-.05,-.285,-.26,.14,.9,MR,"xXyZz")) for u in((-.88,-.58),(.58,.88))];B.boite(r,-.9,.9,-.27,.3,1.0,1.18,MR,"xXyz");B.boite(r,-1.0,1.0,-.36,.3,1.18,1.24,MR,"xXyYzZ");B.boite(r,-.72,.72,0.,.3,1.24,h,PLA,"xXy")
    B.loin or (B.boite(r,-.58,.58,.2,.24,0,1.02,MQ,"y"),B.boite(r,-1.0,1.0,-.62,.3,0,.03,PS,"xXyZ"));f=R(r.p(0,0,0),r.x,r.z);si(B,f,k,0,1.24+(h-1.24)*.52,min(1.25,(h-1.5)*.95*CT[k][2]/CT[k][3]),.03)
    if B.pres:
        [B.tube([r.p(-.36,-.02+e*.1,.10+.09*(e==0)),r.p(.36,.02-e*.07,.12+.09*(e==0))],.055,W_,6,bouts=True) for e in(-1,0,1)];feu and [B.tour(r.p(u,0.,.16),[(.08,0),(.11,.12),(.05,.28),(0,.42+.08*(u==0))],LA_,6) for u in(-.18,0,.2)];chandelier(B,*r.p(-.7,-.14,1.24));B.tour(r.p(.62,-.14,1.24),[(.05,0),(.09,.07),(.04,.2),(.06,.24)],PE,8,CIELP)
    feu and B.lampes.append((*r.p(0,-.7,.6),(1.5,.95,.45),6.,False))
def lustre2(B,x,y,z,haut,rr=.62,n=8,f=1.7):
    B.lampes.append((x,y,z-.1,(f,f*.86,f*.62),10.,False))
    if not B.pres: return
    B.tube([(x,y,haut),(x,y,z+.3)],.012,LAI,4);B.tour((x,y,z-.2),[(0,0),(.07,.06),(.03,.14),(.09,.26),(.04,.4),(.02,.56)],LAI,8)
    for i in range(n): c,s=C_(2*math.pi*i/n),S__(2*math.pi*i/n);k=1. if i%2 else .72;B.tube([(x,y,z),(x+c*rr*k*.5,y+s*rr*k*.5,z-.13),(x+c*rr*k,y+s*rr*k,z+.06)],.012,LAI,3);B.tube([(x+c*rr*k,y+s*rr*k,z+.06),(x+c*rr*k,y+s*rr*k,z+.2)],.014,PE,4,BL_);B.tour((x+c*rr*k,y+s*rr*k,z+.2),[(.016,0),(0,.08)],LA_,4)
def piano(B,x,y,z,a):
    """a grand piano, its lid up"""
    r=sols(x,y,z,a);C=[(-.74,-.6),(.74,-.6),(.74,.1),(.70,.5),(.5,.78),(.2,.95),(0.,1.2),(-.2,1.4),(-.5,1.46),(-.74,1.3)];B.bloc(r,-.74,.74,-.6,.9,.0,1.,"xXyYZ");w=lambda p,h:tuple(r.p(p[0],p[1],h));E_=AJ
    B.loin or [quad(B,[w(p,.66),w(q,.66),w(q,.97),w(p,.97)],r.x*(q[1]-p[1])-r.y*(q[0]-p[0]),E_) for p,q in zip(C,C[1:]+C[:1])];quad(B,[w(p,.97) for p in C],(0,0,1),PQ_);quad(B,[w(p,.66) for p in C[::-1]],(0,0,-1),E_)
    if not B.pres: return
    c=math.radians(38);T=lambda p:tuple(r.p(-.74+(p[0]+.74)*C_(c),p[1],1.+(p[0]+.74)*S__(c)));L_=[(.74,-.2)]+[p for p in C if p[1]>-.2]+[(-.74,-.2)];n=N3(r.z*C_(c)-r.x*S__(c));quad(B,[T(p) for p in L_],n,E_);quad(B,[tuple(V3(*T(p))-n*.03) for p in L_[::-1]],-n,E_);B.tube([r.p(.62,.2,.97),r.p(.30,.2,1.76)],.012,AJ,4)
    B.boite(r,-.74,.74,-.78,-.58,.62,.72,E_,"xXyYzZ",fil='x');B.boite(r,-.66,.66,-.77,-.62,.72,.735,PE,"yZ",BL_);[B.boite(r,-.62+i*.0355,-.602+i*.0355,-.70,-.62,.735,.75,PE,"xXyZ",SOMBRE) for i in range(35) if i%7 not in(2,6)];[pat(B,r,u,v,.66,.07) for u,v in((-.6,-.45),(.6,-.45),(-.35,1.1))];B.boite(r,-.3,.3,-.42,-.38,.97,1.22,AJ,"xXyYZ");B.boite(r,-.26,.24,-.43,-.42,1.0,1.22,PE,"yZ",BL_)
    cous(B,r,-.4,.4,-1.32,-.98,.44,.54,TO,ROUGE);B.boite(r,-.4,.4,-1.32,-.98,.38,.46,AJ,"xXyYz");[pat(B,r,u,v,.4,.03) for u in(-.35,.35) for v in(-1.28,-1.02)]
def fourneau(B,x,y,z,a,zt):
    r=sols(x,y,z,a);B.bloc(r,-.95,.95,-.36,.36,0,.92,"xXyYZ");B.boite(r,-.95,.95,-.32,.36,.1,.86,PE,"xXyYz",BLEU);B.boite(r,-1.,1.,-.38,.38,.86,.92,PE,"xXyYzZ",GRIS);B.boite(r,-.9,.9,-.26,.34,0,.1,PE,"xXy",SOMBRE);B.loin or B.tube([r.p(.7,.2,.9),r.p(.7,.2,zt-z)],.09,PE,8,SOMBRE)
    if B.pres: [B.boite(r,u,u+.52,-.35,-.32,.2,.72,PE,"xXyYzZ",BLEU) for u in(-.88,-.28,.34)];[B.boite(r,u+.06,u+.46,-.39,-.35,.6,.63,PE,"xXyYzZ",OCRE) for u in(-.88,-.28,.34)];B.tube([r.p(-1.,-.44,.8),r.p(1.,-.44,.8)],.014,PE,6,OCRE);[B.tour(r.p(u,v,.92),[(.13,0),(.12,.012),(0,.012)],PE,10,SOMBRE) for u in(-.6,-.1,.35) for v in(-.12,.16)];[(B.tour(r.p(u,v,.93),[(R0*.9,0),(R0,.02),(R0,h),(R0*.92,h),(R0*.9,.03),(0,.03)],PE,12,ORANGE),B.tube([r.p(u-R0,v,.93+h*.8),r.p(u-R0-.2,v-.04,.95+h*.9)],.012,PE,4,SOMBRE)) for u,v,R0,h in((-.6,-.12,.13,.16),(.35,.14,.16,.22))]
def crochets(B,x,y,z,a,L=2.):
    """copper pans on a rail"""
    if B.pres: r=sols(x,y,z,a);B.tube([r.p(-L/2,-.06,0),r.p(L/2,-.06,0)],.014,PE,5,SOMBRE);[(B.tube([r.p(u,-.07,0),r.p(u,-.07,-.24)],.01,PE,4,SOMBRE),rev(B,r.p(u,-.10,-.24-R0),[(.0,-R0),(R0*.7,-R0*.7),(R0,0),(R0*.7,R0*.7),(0,R0)],PE,10,(ORANGE,OCRE)[i%2],1.,.35,a)) for i,(u,R0) in enumerate(zip(np.linspace(-L/2+.2,L/2-.2,6),(.17,.13,.15,.1,.14,.12)))]
def horloge(B,x,y,z,a):
    r=sols(x,y,z,a);B.bloc(r,-.27,.27,-.18,.18,0,2.2,"xXyYZ");[B.boite(r,-w,w,-d,.18,h0,h1,AJ,"xXyYzZ",fil='z') for w,d,h0,h1 in((.27,.18,0,.5),(.19,.13,.5,1.55),(.26,.18,1.55,2.1),(.31,.22,2.1,2.18))];f=R(r.p(0,-.18,0),r.x,r.z);si(B,f,'heure',0,1.83,.44,.01);f=R(r.p(0,-.13,0),r.x,r.z);B.pres and (B.boite(f,-.11,.11,.62,1.42,0,.008,PE,"xXyYZ",CREME),B.tube([f.p(0,1.38,.02),f.p(.03,.85,.02)],.006,PE,4,OCRE),B.boite(f,-.03,.09,.74,.86,.012,.024,PE,"xXyYZ",OCRE))
def globe(B,x,y,z): 
    if B.pres: r=sols(x,y,z,0);[B.tube([r.p(.26*C_(g),.26*S__(g),0),r.p(.1*C_(g),.1*S__(g),.5)],.018,AJ,5) for g in(0,2.1,4.2)];B.tour((x,y,z+.44),[(.0,0),(.19,.09),(.27,.27),(.19,.46),(0,.54)],PE,14,CIELP);B.tour((x,y,z+.69),[(.31,0),(.31,.03),(.28,.03)],AJ,14)
    B.bloc(SOL,x-.25,x+.25,y-.25,y+.25,z,z+.95,"xXyYZ")
def malle(B,x,y,z,a,t=0):
    r=sols(x,y,z,a);B.bloc(r,-.45,.45,-.26,.26,0,.55,"xXyYZ");B.boite(r,-.45,.45,-.26,.26,0,.36,W_ if t%2 else AJ,"xXyY",fil='x')
    if B.loin: return
    P=[(-.26,.36),(-.2,.47),(0,.54),(.2,.47),(.26,.36)];[quad(B,[r.p(-.45,p,h),r.p(.45,p,h),r.p(.45,q,k),r.p(-.45,q,k)],r.z+r.y*(p+q)*2,W_ if t%2 else AJ) for (p,h),(q,k) in zip(P,P[1:])];[quad(B,[r.p(s*.45,p,h) for p,h in P],r.x*s,AJ) for s in(-1,1)];B.pres and [B.boite(r,u-.03,u+.03,-.27,.27,0,.37,PE,"xXyY",OCRE) for u in(-.3,.3)]
def drap(B,x,y,z,a,L=1.6,H=1.05): r=sols(x,y,z,a);cous(B,r,-L/2,L/2,-.42,.42,-.1,H*.66,TO,BL_,5,7.);cous(B,r,-L/2,L/2,.1,.44,-.1,H,TO,BL_,5,6.);B.bloc(r,-L/2,L/2,-.4,.42,0,H*.7,"xXyYZ")
def baignoire(B,x,y,z,a): r=sols(x,y,z,a);rev(B,(x,y,z),[(.62,.14),(.9,.3),(1.,.62),(1.06,.64),(1.05,.67),(.95,.65),(.84,.34),(.0,.24)],PE,20,BL_,.86,.40,a);B.bloc(r,-.86,.86,-.4,.4,0,.66,"xXyYZ");B.pres and ([B.tour(r.p(u,v,0),[(.05,0),(.03,.06),(.06,.2)],PE,6,OCRE) for u in(-.5,.5) for v in(-.2,.2)],B.tube([r.p(.95,0,0),r.p(.95,0,.95),r.p(.74,0,.95),r.p(.74,0,.86)],.02,PE,6,OCRE))
def tonneaux(B,x,y,z,a,n=3):
    """lying casks on their beams"""
    r=sols(x,y,z,a);B.bloc(r,-.5*n,.5*n,-.55,.55,0,1.0,"xXyYZ")
    if B.loin: return
    [B.boite(r,-.5*n,.5*n,v-.07,v+.07,0,.14,W_,"xXyYZ",fil='x') for v in(-.36,.36)]
    for i in range(n):
        c=r.p(-.5*n+.5+i,0,.56);m=12 if B.pres else 7;K=((-.5,.34),(-.25,.42),(0,.45),(.25,.42),(.5,.34));f=lambda v,q,g:tuple(c+r.y*v+r.x*q*C_(g)+r.z*q*S__(g))
        for (v0,q0),(v1,q1) in zip(K,K[1:]):
            for j in range(m): g0,g1=2*math.pi*j/m,2*math.pi*(j+1)/m;quad(B,[f(v0,q0,g0),f(v1,q1,g0),f(v1,q1,g1),f(v0,q0,g1)],r.x*C_((g0+g1)/2)+r.z*S__((g0+g1)/2),W_)
        for s in(-1,1): quad(B,[f(s*.49,.33,2*math.pi*j/m) for j in range(m)],r.y*s,W_)
        if B.pres:
            for v,q in((-.42,.385),(-.2,.435),(.2,.435),(.42,.385)): B.tube([f(v,q,2*math.pi*j/12) for j in range(13)],.013,PE,4,SOMBRE)
def rideaux(B,r,q,t,ep=.45,zh=None):
    """two curtains inside a window"""
    if not B.pres: return
    a0,a1,b0,b1=q;f=R(r.p(0,0,-ep),-r.x,r.y);zb=zh if zh is not None else b0;B.tube([f.p(-a1-.3,b1+.12,.12),f.p(-a0+.3,b1+.12,.12)],.016,PE,5,OCRE)
    for u0,u1 in((-a1-.34,-a1+.05),(-a0-.05,-a0+.34)): p,q_=f.p(u0,0,.12),f.p(u1,0,.12);voile_b(B,tuple(p[:2]),tuple(q_[:2]),r.o[2]+zb+.05,r.o[2]+b1+.1,int(u0*3)%7,VEL,False,.10,.045,0)
# ---------- facades ----------
RANGS=lambda B,plus,f:f()
FAC=OUVRE=None      # facade_ml.py : le mur et la croisee du kit
def fen2(B,r,q,t,ouv,ep,g): return OUVRE(B,r,q,ouv,ep,g) if OUVRE else fen(B,r,q,t,ouv,ep,g)
DEHORS=None      # facade_ml.py : soubassement et travees closes
GEN={'D':(2.5,0,3.15,1),'d':(1.3,0,2.4,0),'P':(1.5,0,3.05,1),'A':(1.5,.8,3.05,1),'a':(1.5,.8,3.05,1),'F':(1.3,.8,2.75,0),'f':(1.3,.8,2.75,0),'B':(1.5,0,2.75,0),'s':(.9,1.1,2.2,1),'G':(2.3,.45,3.6,1),'g':(2.3,0,3.6,1),'E':(1.3,1.15,2.35,0)}
def fac(B,p,q,z0,z1,O,me=PS,mi=None,ep=.45,g=0,t=BL_,volet=None,coin=(1,1),band=True,sf=TP,rid=None,lam=None,socle=0.,sal=True,tp=None):
    """a wall with its openings (x, kind) framed in cut stone, corner stones, cornice, leaves, curtains; lam: panelling inside"""
    if FAC: return FAC(B,p,q,z0,z1,O,me,mi,ep,g,t,volet,coin,band,sf,rid,lam,socle,sal,tp)
    L=math.dist(p,q);T=[];mi=mi or me
    for x,k in O: w,b0,b1,ar=GEN[k];b1=min(b1,z1-z0-.35);T.append((x-w/2,x+w/2,z0+b0,z0+b1,k))
    T.sort();r=RANGS(B,(z0+.66,z0+1.5,z1-.5),lambda:mur6(B,p,q,z0-socle,z1,ep,me,mi,trous=[u[:4] for u in T]))
    for i,u in enumerate(T):
        k=u[4];w=u[1]-u[0]
        if GEN[k][3]: base27.arc(B,r,u[0],u[1],u[3]-w*.46,u[3],ep,me,jamb=u[2],mv=sf,l=.2,n=7,dos=False)
        else: base27.baie(B,r,*u[:4],.05,.17,sf,0,u[2]>z0+.3)
        if B.pres and GEN[k][3]: B.boite(r,(u[0]+u[1])/2-.13,(u[0]+u[1])/2+.13,u[3]-.02,u[3]+.34,0,.13,sf,"xXyYZ")
        if k in 'dD':
            if B.pres:
                n=2 if k=='D' else 1;l=w/n-.03;c_=tp if tp is not None else BLEU
                for s in((1,-1) if n==2 else (1,)):
                    e=r.a(u[0] if s>0 else u[1],0,-ep*.75).ry(math.radians(100 if s>0 else -100));a_,b_=sorted((0,s*l));B.boite(e,a_,b_,u[2]+.02,u[3]-(.5 if n==2 else .04),-.03,.03,PE,"xXyYzZ",c_);[B.boite(e,a_+.12,b_-.12,h0,h1,-.045,.045,PE,"xXyYzZ",c_) for h0,h1 in((u[2]+.2,u[2]+.95),(u[2]+1.1,u[3]-.7))]
        elif k in 'PBg': fen(B,r,u[:4],t,True,ep,i*3+g,croise=1);k=='B' and balustre(B,r,u[0]-.55,u[1]+.55,u[2])
        else:
            ou=k in 'afs';k!='s' and fen(B,r,u[:4],t,ou,ep,i*3+g,volet if w<1.45 else None,croise=1 if w<2 else 3)
            if B.pres and not ou and k!='s': [B.boite(r.a(0,0,-ep*.55),u[0]+.06,u[1]-.06,h-.018,h+.018,-.025,.025,PE,"yYzZ",t) for h in np.linspace(u[2],u[3],5 if w<2 else 6)[1:-1]]
        rid is not None and k in 'PAaFfB' and rideaux(B,r,u[:4],rid,ep,z0)
    if not B.loin:
        for on,x0,s in((coin[0],0.,1),(coin[1],L,-1)):
            z=z0-socle;i=0
            while on and z<z1-.3: l=.58 if i%2 else .36;a_,b_=sorted((x0-s*.05,x0+s*l));B.boite(r,a_,b_,z+.015,min(z+.46,z1),-.02,.05,sf,"xXyYZ" if B.pres else "xXZ");z+=.475;i+=1
    if band: B.boite(r,-.1,L+.1,z1-.34,z1-.2,0,.09,sf,"xXyYZ");B.boite(r,-.16,L+.16,z1-.2,z1+.02,0,.2,sf,"xXyYZ");B.pres and band=='c' and [B.boite(r,x-.07,x+.07,z1-.34,z1-.2,.08,.19,sf,"xXyZ") for x in np.arange(.25,L,.58)]
    if lam and B.pres:
        x=0.
        for u in T+[(L,L,-9e9,0,'')]:
            if u[4] and u[2]>z0+1.1: continue
            a_,b_=x+(ep if x==0 else .02),u[0]-(.02 if u[4] else ep);x=u[1]
            if b_-a_>.25: n=max(1,round((b_-a_)/.8));B.boite(r,a_,b_,z0,min(z0+.95,z0+.76 if any(v[0]<b_ and v[1]>a_ and v[2]>z0+.1 for v in T) else 9e9),-ep-.03,-ep,lam,"xXyYz",fil='y');[B.boite(r,a_+(b_-a_)*c/n+.08,a_+(b_-a_)*(c+1)/n-.08,z0+.16,z0+.64,-ep-.05,-ep-.03,lam,"xXyYz",fil='x') for c in range(n)]
        B.boite(r,ep,L-ep,z1-.46,z1-.3,-ep-.14,-ep,PLA,"yz");B.boite(r,ep,L-ep,z1-.58,z1-.46,-ep-.07,-ep,PLA,"yz")
    DEHORS and DEHORS(B,r,L,z0,z1,T,coin,socle,volet,g)
    sal and FS_.sale(B,r,L,z0-socle if z0<2 else z0,z1-.35,g,T);return r
def balustre(B,r,a0,a1,z,d=.95):
    """a small iron balcony on stone brackets"""
    B.boite(r,a0,a1,z-.2,z-.02,0,d,TP,"xXyYZ");B.bloc(r,a0,a1,z-.2,z-.02,0,d,"xXyYZ");P=[r.p(a0+.05,z,0),r.p(a0+.05,z,d-.05),r.p(a1-.05,z,d-.05),r.p(a1-.05,z,0)]
    for p,q in zip(P,P[1:]): grille_f(B,p,q,1.)
    B.pres and [B.boite(r,x-.1,x+.1,z-.55,z-.2,0,.45,PS,"xXyZ") for x in(a0+.2,a1-.2)]
def grille_f(B,p,q,h=1.,t=SOMBRE,bute=True):
    """a light iron rail, level or along a flight: a post every metre at most, top rail, foot rail"""
    p,q=V3(*p),V3(*q);L=np.linalg.norm(q-p);u=V3(0,0,h)
    if bute: B.bute_barre(p+u,q+u,.03);B.bute_barre(p+u*.52,q+u*.52,.03)
    if B.loin or L<.05: return
    k=max(1,math.ceil(L/1.05));[B.barre(p+u*k_,q+u*k_,(0,0,1),.045,.035,PE,t) for k_ in(1.,.1)];[B.tube([p+(q-p)*i/k-V3(0,0,.03),p+(q-p)*i/k+u*1.02],.024,PE,6 if B.pres else 4,t) for i in range(k+1)]
    if B.pres: n=max(2,round(L/.19));[B.tube([p+(q-p)*i/n+u*.1,p+(q-p)*i/n+u],.008,PE,3,t) for i in range(1,n)];[B.tour(p+(q-p)*i/k+u*1.02,[(.024,0),(.04,.03),(.03,.065),(0,.08)],PE,6,t) for i in range(k+1)]
def garde(B,P,h=1.05,t=VTENDRE,z=None,bute=True,pas=1.,plinthe=True):
    """a rail of tubes: posts every metre, top rail and middle rail that follow the steps and meet at the corners"""
    P=[V3(*p) for p in P];up=V3(0,0,h)
    for a,b_ in zip(P[:-1],P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        if bute: B.bute_barre(a+up,b_+up,.03);B.bute_barre(a+up*.52,b_+up*.52,.03)
        if B.loin: continue
        c=6 if B.pres else 4;k=max(1,math.ceil(L/1.05));B.tube([a+up,b_+up],.028,PE,c,t);B.tube([a+up*.52,b_+up*.52],.02,PE,c,t);[B.tube([a+(b_-a)*i/k-V3(0,0,.03),a+(b_-a)*i/k+up],.024,PE,c,t) for i in range(k+1)]
        plinthe and B.pres and abs(b_[2]-a[2])<.05 and B.barre(a+V3(0,0,.08),b_+V3(0,0,.08),(0,0,1),.02,.15,PE,t,False)
def balus(B,p,q,z0,z1=None,h=.95,m=TP):
    """a stone balustrade, level or along a flight"""
    z1=z0 if z1 is None else z1;a,b_=V3(*p[:2],z0),V3(*q[:2],z1);L=math.dist(p[:2],q[:2])
    if L<.3: return
    e=(b_-a)/L;k=R(a,e,V3(0,0,1),V3(e[1],-e[0],0));g=math.degrees(math.atan2(e[1],e[0]));B.boite(k,0,L,h-.13,h,-.13,.13,m,"xXyYzZ");B.boite(k,0,L,-.02,.12,-.12,.12,m,"xXYzZ");B.bloc(k,0,L,0,h,-.1,.1)
    if B.loin: return
    n=max(1,round(L/(.6 if B.pres else .8)))
    if B.pres: [B.tour(k.p((i+.5)*L/n,.12,0),[(.055,0),(.075,.2),(.035,.45),(.06,h-.27)],m,5) for i in range(n)]
    else: [B.boite(k,(i+.5)*L/n-.08,(i+.5)*L/n+.08,.12,h-.13,-.05,.05,m,"xXzZ") for i in range(n)]
    for x in(0,L): c=sols(*k.p(x,0,0),g);B.boite(c,-.17,.17,-.17,.17,-.05,h+.1,m,"xXyYZ");B.bloc(c,-.17,.17,-.17,.17,0,h+.1,"xXyYZ")
def boule(B,p,z,s=.24): B.loin or B.tour((p[0],p[1],z),[(s*.7,0),(s*.4,s*.3),(s,s*1.2),(s*.8,s*2),(0,s*2.4)],TP,10)
def brisis(B,p,q,p2,q2,z0,z1,LU=(),g=0,mi=W_):
    """one side of a mansard roof: slates from p-q (z0) up to p2-q2 (z1), with stone dormers at LU"""
    r,L=repere(p,q);e=((q[0]-p[0])/L,(q[1]-p[1])/L);H=z1-z0;pr=lambda s:((s[0]-p[0])*e[0]+(s[1]-p[1])*e[1]);xa,xb=pr(p2),pr(q2);D_=abs((p2[0]-p[0])*e[1]-(p2[1]-p[1])*e[0]);w=.86;ht=2.5
    P=lambda x,h:tuple(r.p(x,z0+h,-D_*h/H));nr=N3(r.z*H+r.y*D_);LU=sorted(LU)
    def pan(x0,x1,h0,h1,y0=None,y1=None):
        y0=x0 if y0 is None else y0;y1=x1 if y1 is None else y1;n=max(1,round((x1-x0)/(1.8 if B.pres else 5.)));m=2 if B.pres else 1
        for i in range(n):
            for j in range(m):
                a=lambda f,k:P((x0+(x1-x0)*f)*(1-k)+(y0+(y1-y0)*f)*k,h0+(h1-h0)*k);A=[a(i/n,j/m),a((i+1)/n,j/m),a((i+1)/n,(j+1)/m),a(i/n,(j+1)/m)];quad(B,A,nr,SL,bute=True)
                if not B.loin: quad(B,[tuple(V3(*k)-nr*.16) for k in A[::-1]],-nr,mi,bute=True)
    E=[(0.,xa)]+[(c+s*w,)*2 for c in LU for s in(-1,1)]+[(L,xb)]
    for i in range(0,len(E),2): pan(E[i][0],E[i+1][0],0,H,E[i][1],E[i+1][1])
    for c in LU:
        if not B.loin:      # la tranche des pans, de chaque cote de la lucarne et au-dessus
            e_=nr*.17;[quad(B,[P(c+s*w,0),P(c+s*w,ht),tuple(V3(*P(c+s*w,ht))-e_),tuple(V3(*P(c+s*w,0))-e_)],r.x*-s,mi) for s in(-1,1)];quad(B,[P(c-w,ht),P(c+w,ht),tuple(V3(*P(c+w,ht))-e_),tuple(V3(*P(c-w,ht))-e_)],r.y*-1,mi)
        pan(c-w,c+w,ht,H);dz=-D_*ht/H;O=(c-.55,c+.55,z0+.75,z0+2.1)
        for b_ in((c-w,c-.55,z0,z0+ht),(c+.55,c+w,z0,z0+ht),(c-.55,c+.55,z0,z0+.75),(c-.55,c+.55,z0+2.1,z0+ht)): B.boite(r,*b_,-.28,.03,TP,"xXyYzZ");B.bloc(r,*b_,-.28,.03,"xXyYzZ")
        fen2(B,r,O,BL_,(int(c*3)+g)%3!=0,.28,int(c)+g);B.boite(r,c-w-.1,c+w+.1,z0+ht-.02,z0+ht+.12,-.28,.14,TP,"xXyYZz")
        for s in(-1,1): T_=[r.p(c+s*w,z0,0),r.p(c+s*w,z0+ht,0),r.p(c+s*w,z0+ht,dz)];quad(B,T_,r.x*s,SL,bute=True);B.loin or quad(B,[tuple(V3(*k)-r.x*s*.1) for k in T_[::-1]],r.x*-s,PLA,bute=True)
        hr=.62;zr=lambda h_:-D_*min(1.,(h_-z0)/H)-.03;A=[(c-w-.14,z0+ht+.1),(c,z0+ht+.1+hr),(c+w+.14,z0+ht+.1)];quad(B,[r.p(*k,.06) for k in A[::1]],r.z,TP);si(B,r,'lune' if int(c)%2 else 'soleil',c,z0+ht+.32,.32,.075)
        for (x0,h0),(x1,h1) in zip(A,A[1:]): quad(B,[r.p(x0,h0,.16),r.p(x1,h1,.16),r.p(x1,h1,zr(h1)),r.p(x0,h0,zr(h0))],r.y*1.3-r.x*((h1-h0)/(x1-x0)),SL,bute=True)
        B.loin or quad(B,[r.p(c-w,z0+ht,-.2),r.p(c+w,z0+ht,-.2),r.p(c+w,z0+ht,dz),r.p(c-w,z0+ht,dz)],-r.y,PLA)
def N3_(v): v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def tete_feuilles(B,x,y,z,R0=.6,g=0):
    """a clipped round head of real leaves: a dark core and bunches of leaves turned outwards"""
    q=random.Random(g*31+7);k=.80 if B.pres else .92;P=[(R0*k*S__(math.pi*i/7),-R0*k*C_(math.pi*i/7)) for i in range(8)];n=12 if B.pres else 7 if B.moyen else 5;B.tour((x,y,z),[(max(a,.001),h) for a,h in P],HF,n)
    if B.loin: return
    N=58 if B.pres else 16
    for i in range(N):
        h=1-2*(i+.5)/N;a=i*2.39996+q.uniform(-.2,.2);c=math.sqrt(1-h*h);n_=V3(c*C_(a),c*S__(a),h);u=V3(-S__(a),C_(a),0);v=np.cross(n_,u);s=R0*(.86 if B.pres else 1.25)*q.uniform(.85,1.2);FS_.bouquet(B,R(tuple(V3(x,y,z)+n_*R0*.74),tuple(u),tuple(v)),0,0,s,s,int(q.random()<.3),q.uniform(.03,.1),q.uniform(.12,.22),q.uniform(-.05,.05),q.uniform(-.6,.6))
def foin(B,x,y,z,a,n=1):
    """golden straw bales, one to three, tied with two strings, loose straw on the floor"""
    r=sols(x,y,z,a);P=((0,0,0),(.12,.06,.44))[:n] if n<3 else ((-.52,0,0),(.5,.03,0),(.02,.04,.44))
    for i,(u,v,h) in enumerate(P):
        k=r.a(u,v,h);cous(B,k,-.49,.49,-.25,.25,-.01,.44,PAI,0,5,9.);B.loin and B.boite(k,-.49,.49,-.25,.25,0,.44,PAI,"xXyYZ");B.bloc(k,-.48,.48,-.24,.24,0,.44,"xXyYZ")
        B.pres and [B.tube([k.p(e,-.255,.02),k.p(e,-.255,.42),k.p(e,-.23,.445),k.p(e,.23,.445),k.p(e,.255,.42),k.p(e,.255,.02)],.008,PE,4,ORANGE) for e in(-.2,.2)]
    if B.pres:
        q=random.Random(int(x*7+y*5))
        for j in range(3): X,Y=r.p(q.uniform(-.8,.8),-.42+q.uniform(-.2,.2),0)[:2];w,g=q.uniform(.14,.3),q.uniform(0,6);quad(B,[(X+w*C_(g+t),Y+w*S__(g+t),z+.006+.002*j) for t in(0,1.2,2.6,4.1,5.2)],(0,0,1),PAI)
def chemi_toit(B,x,y,z,h=2.2,a=0,n=3):
    r=sols(x,y,z,a);w=.28*n;B.boite(r,-w,w,-.36,.36,-.1,h,MQ,"xXyY");B.bloc(r,-w,w,-.36,.36,0,h+.3,"xXyYZ");[B.boite(r,-w-e,w+e,-.36-e,.36+e,h0,h1,PS,"xXyYzZ") for e,h0,h1 in((.05,0,.3),(.06,h-.25,h-.1),(.11,h-.1,h+.08))];B.loin or [B.tour(r.p((i-(n-1)/2)*.5,0,h+.08),[(.14,0),(.11,.4),(.13,.46),(0,.44)],PE,8,ORANGE) for i in range(n)]
def ecrit(P,f): P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**MATB,**V_.MATV,**MATM})
