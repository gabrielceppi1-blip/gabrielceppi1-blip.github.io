"""bat_er.py [noms] : les 5 batiments de l'ecole, sa cloture et son sol (29 dec.) -> pret/entrepot_er_<nom>. Repere local de plan_er.BAT ; z = 0 au sol. bash py.sh bat_er.py [principal gymnase …]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/ecole/donnees')
from formes_er import *
import plan_er as PL
PLAF='ind_im_enduit_er_plaf';MATL[PLAF]=dict(couleur='er_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5      # plafonds clairs ; dalles deux fois plus petites
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/ecole/';SAU,OCR,BLE='ind_im_sauge','ind_im_ocre','ind_im_bleu';BOI='ind_tf_bois'
import lib_vt as LV_;_dp=dalle_poly;LV_.JAUNE=VE_;OV.BB=PIE;OV.dalle_poly=lambda B,P,z,ep=.28,T=(),m=PIE,mb=PLAF,**k:_dp(B,P,z,ep,T,m,mb,**k)      # cages d'escalier : marches de pierre, rampe verte (avant : beton et jaune)
class Dep:
    def __init__(s,z0,b_,rec,h): s.z0,s.b,s.rec,s.h=z0,b_,rec,h
    def __call__(s,h): return -s.b+(s.rec+s.b)*h/s.h
def arcade(B,p,q,z0,z1,A,zb,m,ep=.5,mi=None,l=.26,n=10,imp=True):
    """a wall opened by round arches; A: (a0,a1,spring)"""
    T=[(a,b_,zb,zs+(b_-a)/2) for a,b_,zs in A];r,L=mur_p(B,p,q,z0,z1,m,T,ep,mi or m)
    if B.loin: [FA._bo(B,r,a,b_,c,d-.2,0,.02,PE,'Z',SOMBRE) for a,b_,c,d in T];return r,L
    for (a,b_,c,d),(_,_,zs) in zip(T,A):
        arc(B,r,a,b_,zs,d,ep,m,0,n,mv=PIE,l=l);w=(b_-a)/2
        for k in range(4): g=math.pi*k/4;g1=math.pi*(k+1)/4;x0,x1=a+w-math.cos(g)*w,a+w-math.cos(g1)*w;B.bloc(r,x0,x1,zs+w*min(math.sin(g),math.sin(g1)),d,-ep,0)
        if imp: [FA._bo(B,r,u,v,zs-.16,zs+.02,-ep-.05,.07,PIE,'xXyYzZ') for u,v in((a-.32,a+.04),(b_-.04,b_+.32))]
    return r,L
def double(B,r,a,b_,c,d,ep=.24,t=VE_):
    """two open leaves, pushed inside"""
    if not B.pres: return
    w=(b_-a)/2-.05;hh=d-c-.05
    for x,g in((a+.04,84),(b_-.04,96)):
        h=r.a(x,c+.02,-ep).ry(math.radians(g));B.boite(h,0,w,0,hh,-.03,.03,PE,'xXyYzZ',t)
        for s in(.03,-.042): [B.boite(h,.12,w-.12,u,v,s,s+.012,PE,'xXyYzZ',CREM if k else VE_) for k,(u,v) in enumerate(((.2,.95),(1.1,hh-.2)))]
def numero(B,r,k,x,y,w=.34): B.pres and (FA._bo(B,r,x-w*.62,x+w*.62,y-w*.6,y+w*.6,0,.02,PE,'xXyYZ',VE_),lettre(B,r,k,x,y,w,.024))
def panneau(B,r,k,x,y,w,h,z=.0,t=VE_):
    if B.loin: return
    FA._bo(B,r,x-w/2,x+w/2,y-h/2,y+h/2,z,z+.06,PE,'xXyYZ',t);FA._bo(B,r,x-w/2-.05,x+w/2+.05,y+h/2,y+h/2+.07,z,z+.10,PE,'xXyYZ',CREM);FA._bo(B,r,x-w/2-.05,x+w/2+.05,y-h/2-.07,y-h/2,z,z+.10,PE,'xXyYZ',CREM);lettre(B,r,k,x,y,w*.86,z+.075)
def tableau_n(B,r,x,z,w=3.4):
    if B.pres: FA._bo(B,r,x-w/2,x+w/2,z+.85,z+2.1,0,.03,PE,'xXyYZ',W_ and FA.T_BRUN);FA._bo(B,r,x-w/2+.07,x+w/2-.07,z+.92,z+2.03,.03,.034,PE,'Z',VE_);FA._bo(B,r,x-w/2,x+w/2,z+.80,z+.86,0,.11,PE,'xXyYZ',FA.T_BRUN)
def dl(B,R_,z,m,ep=.28,T=(),mb=PLAF,sauf=(0,1,2,3)): dalle_poly(B,rect(*R_),z,ep,list(T),m=m,mb=mb,sauf=sauf)
# ---------------------------------------------------------------- 1. le batiment principal
def principal(B):
    Z=Z0,Z1,Z2=[.45,4.65,8.65];U=PL.U_;st=S_('rouge',pierre=PIE,bois=CREM,linteau='cle',carreaux=3,corniche=PIE,bandeau=(1,),chaine=True);sp=S_('pierre',mur=MUE,pierre=PIE,bois=CREM,linteau='cle',carreaux=3,corniche=PIE,bandeau=(1,),chaine=False);kw=dict(mi=ENDUIT,ferme={0,1},larg=1.25,haut=2.,appui=.85)
    dr=lambda c,z=Z0,w=.65,h=2.45:(c-w,c+w,z,z+h);X,xi,xr=25.76,14.24,17.1
    G=dict(A=((-26,-24),(-14,-24),['fmf.','fmff'],[dr(10.4)],(1,1),st),B=((-14,-24),(-14,0),['ffffffmf','f'*8],[],(1,0),st),C=((-14,0),(-5.5,0),['f.f','f.f'],[dr(4.25),dr(4.25,Z1)],(0,0),st),V1=((-5.5,0),(-5.5,-4.4),['.','f'],[dr(1.7)],(0,1),sp),V2=((-5.5,-4.4),(5.5,-4.4),['...','fff'],[(1.08,2.58,Z0,3.65),(4.35,6.65,Z0,3.65),(8.42,9.92,Z0,3.65)],(1,1),sp),V3=((5.5,-4.4),(5.5,0),['.','f'],[dr(2.7)],(1,0),sp),
        C2=((5.5,0),(14,0),['f.f','f.f'],[dr(4.25),dr(4.25,Z1)],(0,0),st),D=((14,0),(14,-24),['fmffffff','f'*8],[],(0,1),st),E=((14,-24),(26,-24),['.fmf','ffff'],[dr(1.6)],(1,1),st),F=((26,-24),(26,12),['f'*12]*2,[],(1,1),st),G=((26,12),(-26,12),['f'*8+'..'+'f'*8,'f'*18],[(25.2,26.8,Z0,Z0+2.6)],(1,1),st),H=((-26,12),(-26,-24),['f'*12]*2,[],(1,1),st))
    TU=dict(A=(.25,),B=(.3,),D=(23.7,),E=(11.75,),F=(12.,24.),G=(.3,17.35,34.65,51.7),H=(12.,24.));o={}
    for g,(n,(p,q,plan,T,co,s)) in enumerate(G.items()):
        r,Hh=FA.facade(B,p,q,Z,s,plan,troue=T,coins=co,g=300+g,tuyaux=TU.get(n,()),clims=0,**kw);o[n]=r;L=math.dist(p,q)
        if '.' in plan[0]: FA.soubassement(B,r,L,Z0,.75,.06,PIE,[(a,b_) for a,b_,c,_ in T if c<1.],co)
        if B.pres: [dos_f(B,r,h,CREM) for h in Hh]
        if n!='V2': [porte_x(B,r,t_,s,perron=1.1 if n=='G' else 0.,pas=2 if n in'AEG' else 0) if n in'AEG' else (B.loin or (huis(B,r,*t_,VE_,.24,n not in('V1','V3')),FA._bo(B,r,t_[0],t_[1],t_[2]-.3,t_[2]+.005,-.26,.03,PIE,'xXYZ'))) for t_ in T]
    rA=o['V2'];[(arc(B,rA,a,b_,3.65-(b_-a)/2,3.65,.24,PIE,0,12,mv=PIE,l=.3,jamb=Z0,rel=.09),B.loin or FA._bo(B,rA,a,b_,Z0-.4,Z0+.005,-.26,.06,PIE,'xXYZ')) for a,b_,_,_ in G['V2'][3]];double(B,rA,4.35,6.65,Z0,Z0+2.05)
    if B.loin: [FA._bo(B,rA,a,b_,Z0,3.4,0,.02,PE,'Z',SOMBRE) for a,b_,_,_ in G['V2'][3]]
    else: [verr(B,rA,(a,b_,Z0+.7,3.62),310+int(a),CREM,None) or FA._bo(B,rA,a,b_,Z0,Z0+.7,-.2,-.06,PIE,'yYzZ') or B.bloc(rA,a,b_,Z0,Z0+.7,-.2,-.05) for a,b_ in((1.08,2.58),(8.42,9.92))];panneau(B,rA,'ecole',5.5,4.22,6.9,.56,.14);[FA.lanterne_mur(B,rA,x,2.7,1.3,8.) for x in(3.45,7.55)];[FA._bo(B,rA,x-.3,x+.3,Z0-.4 if 0 else -.4,Z2-.95,-.02,.13,PIE,'xXyYZ') for x in(.3,3.47,7.53,10.7)]
    # la galerie : preau a arcades, terrasse dessus
    for s in(-1,1):
        x0=-14. if s<0 else 5.5;a=[x0+.35+2.6*k+.26 for k in range(3)];r,L=arcade(B,(x0,-4.),(x0+8.5,-4.),-.4,Z1-.25,[(.55+2.62*k,.55+2.62*k+2.16,2.72) for k in range(3)],Z0,BRI,.45);dl(B,(x0,x0+8.5,-4.3,0.),Z1,DL,.3,sauf=(1,2,3));dl(B,(x0,x0+8.5,-4.,0.),Z0,DL,.4,mb=PIE,sauf=(1,2,3))
        if B.loin: continue
        FA._bo(B,r,0,L,Z1-.42,Z1-.02,-.02,.24,PIE,'yYZ');FA._bo(B,r,0,L,Z1-.62,Z1-.42,-.02,.12,PIE,'yYZ');FA.balustrade(B,r,.05,L-.05,Z1,1.0,PIE);emmarch(B,r,0,L,Z0,2,0.);B.pres and [lampe(B,x0+1.6+2.62*k,-1.9,Z1-.3,1.5,7.) for k in range(3)]
        w=R((x0+(0 if s<0 else 8.5),0,0),(0,-1,0) if s<0 else (0,1,0),Z3)
    bx(B,SOL,-4.4,4.4,-5.9,-4.38,-.4,Z0,PIE,'xXyZ',0,True);rp=R((0,-5.9,0),(1,0,0),Z3);emmarch(B,rp,-4.4,4.4,Z0,2,0.);[bx(B,SOL,s*4.75-.35,s*4.75+.35,-6.6,-4.4,-.4,.95,PIE,'xXyYZ',0,True) for s in(-1,1)]
    # le toit : brisis d'ardoise a lucarnes, terrasson, faitage
    E_,I_,K_=decale(U,.30),decale(U,-1.35),decale(U,-6.);h,hr=3.4,1.5;dep=Dep(Z2,.30,1.35,h);LU=[[4.5,7.5],[4.5,10.5,16.5],[4.25,23.75],[7.5,13.5,19.5],[4.5,7.5],[4.5,13.5,22.5,31.5],[4.33,13.,21.67,30.33,39.,47.67],[4.5,13.5,22.5,31.5]]
    for i in range(8):
        j=(i+1)%8;p,q=U[i],U[j];r,L=repere(p,q);off=(np.array(p)-np.array(E_[i]))@r.x[:2];Wd=math.hypot(1.65,h);T=[(off+u-.79,off+u+.79,.66*Wd/h,2.44*Wd/h) for u in LU[i]]
        pan_ard(B,(*E_[i],Z2),(*E_[j],Z2),(*I_[j],Z2+h),(*I_[i],Z2+h),[] if B.loin else T,PLAF);pan_ard(B,(*I_[i],Z2+h),(*I_[j],Z2+h),(*K_[j],Z2+h+hr),(*K_[i],Z2+h+hr));[lucarne_o(B,r,u,Z2+.9,st,(330+i*7+k,3),dep) for k,u in enumerate(LU[i])]
        if B.loin: continue
        r2,L2=repere(E_[i],E_[j]);FA._bo(B,r2,0,L2,Z2-.16,Z2+.07,-.16,.04,PE,'xXyYZ',VE_);r3,L3=repere(I_[i],I_[j]);FA._bo(B,r3,0,L3,Z2+h-.10,Z2+h+.10,-.14,.09,PE,'xXyYzZ',CREM);math.dist(I_[i],K_[i])>.1 and B.barre(u3((*I_[i],Z2+h+.06)),u3((*K_[i],Z2+h+hr+.04)),Z3,.2,.09,PE,ACI,False);B.barre(u3((*E_[i],Z2+.06)),u3((*I_[i],Z2+h+.06)),Z3,.2,.09,PE,ACI,False)
    zt=Z2+h+hr;[B.barre(u3((*a,zt+.04)),u3((*b_,zt+.04)),Z3,.26,.12,PE,ACI,True) for a,b_ in(((-20,-18),(-20,6)),((-20,6),(20,6)),((20,6),(20,-18)))];[cheminee_(B,x,y,zt-1.2,zt+1.5) for x,y in((-20,-7),(20,-7),(-20,3.5),(20,3.5),(-9.5,6),(9.5,6))]
    J_=decale(U,-.25)
    if not B.loin:      # la jambette des combles : un petit mur sous la pente, plus de jour au pied du toit
        for i in range(8): a,b_=J_[i],J_[(i+1)%8];r4,L4=repere(b_,a);B.nappe(r4,0,L4,Z2-.02,Z2+.84,ENDUIT,0,'plat',(),rangs=(Z2-.02,),pas=1.8);FA._bo(B,r4,0,L4,Z2,Z2+.12,0,.024,PE,'xXYZ',SOMBRE);B.bute([r4.p(0,Z2,0),r4.p(L4,Z2,0),r4.p(L4,Z2+.84,0),r4.p(0,Z2+.84,0)])
    # le fronton, son horloge
    k=3.43/6.1;yb=lambda hh:-.30+1.65*min(hh,h)/h
    for s in(-1,1):
        e,f=(s*6.1,-4.95,Z2+.12),(0,-4.95,Z2+3.55);Q=[e,f,(0,yb(3.55),Z2+3.55),(s*6.1,yb(.12),Z2+.12)];FA._tri(B,Q,FA.ARD,0,(s*k,0,1));B.bute([u3(v) for v in Q])
        if not B.loin: FA._tri(B,[(v[0],v[1],v[2]-.16) for v in Q],PE,CREM,(-s*k,0,-1));B.barre(u3(e)-(0,-.03,.12),u3(f)-(0,-.03,.12),Z3,.2,.30,PIE,0,True);B.barre(u3(e)-(0,-.34,.34),u3(f)-(0,-.34,.34),Z3,.42,.18,PIE,0,True);w=R((s*5.5,-4.4 if s>0 else 0,0),(0,s,0),Z3);B.nappe(w,0,4.4,Z2-.05,Z2+.42,MUE,0)
    B.barre(u3((0,-4.98,Z2+3.58)),u3((0,1.4,Z2+3.58)),Z3,.24,.1,PE,ACI,True);B.face(rA,[(0,Z2-.05,0),(11,Z2-.05,0),(11,Z2+.42,0),(5.5,Z2+3.42,0),(0,Z2+.42,0)],MUE);lettre(B,rA,'hor',5.5,Z2+1.42,1.9,.10);B.loin or B.tube([rA.p(5.5+math.cos(g)*1.02,Z2+1.42+math.sin(g)*1.02,.05) for g in np.linspace(0,2*math.pi,25)],.09,PIE,6)
    # le clocheton
    zc=zt+.75;bx(B,SOL,-1.5,1.5,4.5,7.5,zt-1.3,zc,PIE,'xXyY',0,True);bx(B,SOL,-1.68,1.68,4.32,7.68,zc,zc+.2,PIE,'xXyYzZ')
    for p,q in zip(rect(-1.35,1.35,4.65,7.35),rect(-1.35,1.35,4.65,7.35)[1:]+[(-1.35,4.65)]): r,L=arcade(B,p,q,zc+.2,zc+3.0,[(.55,2.15,zc+1.75)],zc+.75,PIE,.25,None,.2,8);B.loin or FA._bo(B,r,.5,2.2,zc+.62,zc+.75,-.3,.08,PIE,'xXyYzZ')
    bx(B,SOL,-1.65,1.65,4.35,7.65,zc+3.,zc+3.28,PIE,'xXyYzZ');pyramide(B,0,6.,1.8,zc+3.28,4.4);B.loin or (B.tour((0,6.,zc+1.35),[(.52,0),(.46,.1),(.34,.55),(.2,.75),(0,.8)],PE,12,JAUNE),B.tube([(-1.1,6.,zc+2.2),(1.1,6.,zc+2.2)],.06,PE,6,FA.T_BRUN))
    if B.loin: return
    # planchers : rez-de-chaussee, etage, combles
    tr=[(-13.95,-10.85,3.1,8.85),(10.85,13.95,3.1,8.85)];ys=(-23.76,11.76)
    for z,ep,k in((Z0,.3,0),(Z1,.28,1),(Z2,.28,2)):
        for s in(-1,1): dl(B,(*sorted((s*X,s*xr)),*ys),z,PQ_ if k<2 else BOI,ep);dl(B,(*sorted((s*xr,s*xi)),*ys),z,DAM if k<2 else BOI,ep)
        dl(B,(-xi,xi,.24,3.1),z,DAM if k<2 else BOI,ep,sauf=(1,2,3))
        if k==0: dl(B,(-5.5,5.5,3.1,11.76),z,DAM,ep);dl(B,(-5.26,5.26,-4.16,.24),z,DAM,ep);[dl(B,(*sorted((s*5.5,s*xi)),3.1,11.76),z,PQ_,ep) for s in(-1,1)]
        else: dl(B,(-xi,xi,3.1,11.76),z,PQ_ if k<2 else BOI,ep,tr);k==2 and dl(B,(-5.26,5.26,-4.16,.24),z,BOI,ep)
    for q in((-24.8,-15.2,-22.8,10.8),(15.2,24.8,-22.8,10.8),(-15.2,15.2,1.2,10.8)): quad(B,[(*p,Z2+3.02) for p in rect(*q)[::-1]],(0,0,-1),PLAF)
    B.dedans+=[(-26,-24,-14,12,0.,Z2+3.),(14,-24,26,12,0.,Z2+3.),(-14,0,14,12,0.,Z2+3.),(-5.5,-4.4,5.5,0,0.,Z2)]
    CAGE[0]=ENDUIT;[escalier(B,xa,3.1,[Z0,Z1],Z2,3.1,VE_,(0,1)) for xa in(-13.95,10.85)];B.couche='in'
    for z,z1,k in((Z0,Z1-.28,0),(Z1,Z2-.28,1)):
        for s in(-1,1):
            SE=[(-23.76,-12.,ENDUIT if s<0 else OCR,1),(-12.,0.,SAU if s<0 else BLE,2),(0.,11.76,OCR if s<0 else SAU,3)];n0=(1 if s<0 else 4) if k==0 else (5 if s<0 else 0);bib=s>0 and k==0
            if bib: SE=[SE[0],(-12.,11.76,SAU,2)]
            for i,(ya,yb_,m,_) in enumerate(SE):
                L=yb_-ya;pp=(1.2,L-2.35);p,q=((s*xr,ya),(s*xr,yb_))[::-s];r=cl2(B,p,q,z,z1,ENDUIT,m,pp);u=(s*xr+s*.14,s*X);R_=(*sorted(u),ya+(.14 if i else 0),yb_);do=[(*sorted((s*xr-.3,s*xr+.3)),(ya+a if s<0 else yb_-a-1.15),(ya+a+1.15 if s<0 else yb_-a)) for a in pp];cr=[(*sorted((s*24.7,s*23.55)),y-.2,y+.2) for y in(-12.,0.)]
                bas_mur(B,R_,z,do+cr,m=ACJ,h=.8,cap=FA.T_BRUN);[lampe(B,s*21.4,ya+L*(j+.5)/(4 if bib else 2),z1,1.8,10.) for j in range(4 if bib else 2)]
                if n0 and not(bib and i==1): numero(B,r,'c%d'%min(7,n0+i),pp[0]+1.55 if 1 else 0,z+1.75);tableau_n(B,R((s*(20.4 if i else 21.5),ya+(.145 if i else .005),0),(-1,0,0),Z3),0,z)
                if bib and i==1: panneau(B,r,'bib',L/2,z+2.75,3.,.44)
                if i: r2=cl2(B,(-X,ya),(-xr-.14,ya),z,z1,SE[i-1][2],m,(1.06,)) if s<0 else cl2(B,(xr+.14,ya),(X,ya),z,z1,SE[i-1][2],m,(X-xr-.14-2.21,))
        # la partie du milieu
        C_=dict(m1=ENDUIT,m2=(OCR,BLE)[k]);hx=5.5
        ra=cl2(B,(-10.85,3.1),(-hx,3.1),z,z1,ENDUIT,(OCR,BLE)[k],(2.,));rb=cl2(B,(hx,3.1),(10.85,3.1),z,z1,ENDUIT,(SAU,OCR)[k],(2.2,));cl2(B,(-13.95,11.76),(-13.95,8.85),z,z1,ENDUIT,(OCR,BLE)[k]);cl2(B,(13.95,8.85),(13.95,11.76),z,z1,ENDUIT,(SAU,OCR)[k]);k==0 and panneau(B,ra,'dir',2.6,z+2.7,2.4,.38)
        cl2(B,(-hx,3.1),(-hx,11.76),z,z1,ENDUIT,(OCR,BLE)[k],(5.,));cl2(B,(hx,11.76),(hx,3.1),z,z1,ENDUIT,(SAU,OCR)[k],(2.5,))
        if k: cl2(B,(-hx,3.1),(hx,3.1),z,z1,ENDUIT,ENDUIT,(3.6,6.25))
        [huisserie(B,(xa,3.1),(xa+3.1,3.1),.95,2.05,z,2.12) for xa in(-13.95,10.85)]
        cor=[(-xr,-xi,*ys),(xi,xr,*ys)]
        for s,R_ in zip((-1,1),cor): do=[(*sorted((s*xr-.3,s*xr+.3)),(ya+a if s<0 else yb_-a-1.15),(ya+a+1.15 if s<0 else yb_-a)) for ya,yb_ in(((-23.76,-12.),(-12.,0.),(0.,11.76)) if not(s>0 and k==0) else ((-23.76,-12.),(-12.,11.76))) for a in(1.2,yb_-ya-2.35)];bas_mur(B,R_,z,do+[(*sorted((s*xi-.3,s*xi+.3)),.24,3.1)]+([(*sorted((s*15.0,s*16.3)),-24.2,-23.4)] if k==0 else []));[lampe(B,s*15.67,y,z1,.95,8.) for y in(-21.,-15.,-9.,-3.,2.,8.)]
        W_x=[(-14.6,-13.9,.24,3.1),(13.9,14.6,.24,3.1),(-13.,-11.9,2.8,3.3),(11.8,12.9,2.8,3.3),(-8.85,-7.7,2.8,3.3),(7.7,8.85,2.8,3.3),(-10.4,-9.1,0,.5),(9.1,10.4,0,.5)]+([(-5.5,5.5,2.8,3.3),(-5.3,5.3,-.2,.5)] if k==0 else [(-1.9,-.75,2.8,3.3),(.75,1.9,2.8,3.3),(-5.5,5.5,-.2,.5)]);bas_mur(B,(-xi,xi,.24,3.1),z,W_x);[lampe(B,x,1.7,z1,.95,8.) for x in(-10.,-5.,0.,5.,10.)]
        [lampe(B,s*8.,y,z1,1.8,9.) for s in(-1,1) for y in(5.8,10.)];bas_mur(B,(-hx,hx,3.1,11.76),z,([(-5.5,5.5,2.9,3.3),(-.8,.8,11.5,12.),(-5.8,-5.2,8.1,9.25),(5.2,5.8,8.1,9.25)] if k==0 else [(-1.9,-.75,2.9,3.3),(.75,1.9,2.9,3.3),(-5.8,-5.2,8.1,9.25),(5.2,5.8,8.1,9.25)]),t=VE_);[lampe(B,x,8.,z1,1.1,10.) for x in(-2.6,2.6)]
    # le hall : colonnes, vide sur l'entree, balustrade ; combles : poteaux et entraits
    for x in(-3.1,3.1):
        for y in(.12,3.1): B.tour((x,y,Z0),[(.30,0),(.30,.14),(.20,.2),(.18,3.55),(.30,3.75),(.30,3.92)],PIE,14);bx(B,SOL,x-.15,x+.15,y-.15,y+.15,Z0,Z1-.28,PE,'',0,True)
    bx(B,SOL,-5.26,5.26,-.02,.26,Z1-.62,Z1-.27,PIE,'yYz');B.couche='near';FA.balustrade(B,R((-5.26,.12,0),(1,0,0),Z3),0,10.52,Z1,1.0,PIE);B.couche='in';B.lampes+=[(0,-2.2,Z2-.6,(1.3,1.1,.8),12.,True),(0,-2.,3.4,(.7,.6,.42),9.,False)];bas_mur(B,(-5.26,5.26,-4.16,.24),Z0,[(-5.6,-5.1,-2.4,-1.05),(5.1,5.6,-2.4,-1.05),(-1.2,1.2,-4.5,-4.),(-5.26,5.26,.1,.4),(-4.45,-2.9,-4.5,-4.),(2.9,4.45,-4.5,-4.)],h=.7)
    P_=lambda x,y:(bx(B,SOL,x-.1,x+.1,y-.1,y+.1,Z2,Z2+3.02,BOI,'xXyY',0,True,fil='z'))
    for s in(-1,1):
        for y in(-19.5,-13.5,-7.5,-1.5): B.barre((s*24.7,y,Z2+2.9),(s*15.3,y,Z2+2.9),Z3,.2,.24,BOI,0,False);[P_(s*x,y) for x in(17.6,22.4)];lampe(B,s*20.,y+3.,Z2+3.02,1.7,10.)
    for x in(-9.,-4.5,0.,4.5,9.): B.barre((x,1.3,Z2+2.9),(x,10.7,Z2+2.9),Z3,.2,.24,BOI,0,False);abs(x)<9 and P_(x,3.4);lampe(B,x+2.,5.6,Z2+3.02,1.7,10.)
    B.couche='near'
# ---------------------------------------------------------------- 2. le gymnase (facade : y mini ; soleil : +x)
def gymnase(B):
    a_,Y,H=10.,14.,5.6;P=[(x,H+z) for x,z in arc_(10.55,3.8,16)];fn=lambda a:float(np.interp(a-a_,[k[0] for k in P],[k[1] for k in P]))-.06;voute(B,P,-Y-.7,Y+.7,VE_);[rive(B,P,y,.24,.42) for y in(-Y-.7,Y+.7)];st=S_('rouge',pierre=PIE)
    # les longs cotes : piles, hautes fenetres par deux
    for s in(1,-1):
        p,q=((a_,-Y),(a_,Y)) if s>0 else ((-a_,Y),(-a_,-Y));T=[(2*Y/7*k+c-.62,2*Y/7*k+c+.62,2.3 if s>0 else 3.95,4.9) for k in range(7) for c in(1.28,2.72)];D_=[(13.2,14.8,.10,2.55)] if s>0 else [(5.,6.2,.10,2.4),(14.,15.2,.10,2.4),(22.,23.2,.10,2.4)];T=[t for t in T if not(s>0 and 12.<(t[0]+t[1])/2<16.)]+D_
        r,L=mur_p(B,p,q,-.5,H+.40,BRI,T,.3,OCR);[verr(B,r,k,360+i,t=CREM) for i,k in enumerate(T[:-len(D_)])];pilastres(B,r,[2*Y/7*k for k in range(1,7)],H,BRI);soubas(B,r,L,.95,T,PIE);B.loin or FA._bo(B,r,-.1,L+.1,H-.05,H+.30,-.02,.2,PIE,'xXyYzZ')
        if s>0: porte_x(B,r,D_[0],st,.3);[FA.descente(B,r,x,.1,H-.3) for x in(.35,L-.35)];FA.coffret(B,r,11.4)
        else: B.loin or [FA._bo(B,r,a,b_,-.2,.135,-.32,.02,PIE,'Z') for a,b_,_,_ in D_]
    # pignon d'entree : grande baie en arc, porche ; pignon du fond
    for s in(-1,1):
        p,q=((-a_,-Y),(a_,-Y)) if s<0 else ((a_,Y),(-a_,Y));T=[(8.7,11.3,.10,2.7),(6.4,13.6,4.6,7.4)] if s<0 else [(3.4,4.6,.10,2.5),(8.6,11.4,5.6,7.6)];T+=[(a-.62,a+.62,1.5,3.5) for a in((2.4,4.6,15.4,17.6) if s<0 else (7.4,10.,12.6,16.4))]
        r,L=FA.repere(p,q);tympan(B,r,.02,L-.02,-.5,fn,BRI,0,T,(OCR,0));[verr(B,r,k,380+i,t=CREM) for i,k in enumerate(T[1:])];soubas(B,r,L,.95,T,PIE)
        if not B.loin: FA._bo(B,r,-.1,L+.1,3.95,4.25,-.02,.14,PIE,'xXyYZ');[FA._bo(B,r,a,a+.6,-.4,H-.1,-.02,.16,PIE,'xXyYZ') for a in(-.05,L-.55)]
        if s<0: lettre(B,r,'gym',10.,8.35,3.9,.05) if 0 else None;double(B,r,8.7,11.3,.10,2.6,.26);B.loin or [FA._bo(B,r,a,b_,.1,2.8,-.28,.05,PE,'xXzZ',VE_) for a,b_ in((8.58,8.7),(11.3,11.42))]
        else: porte_x(B,r,T[0],st,.26)
    # le porche
    dalle_poly(B,rect(-3.2,3.2,-17.4,-Y),.10,.5,(),m=DL,mb=PIE);pignon_y(B,(-3.,3.,-17.2,-Y+.02),3.25,1.75,.4,PIE)
    for x in(-2.6,2.6): bx(B,SOL,x-.28,x+.28,-17.,-16.44,0,3.0,BRI,'xXyY',0,True);bx(B,SOL,x-.36,x+.36,-17.08,-16.36,0,.8,PIE,'xXyYZ');bx(B,SOL,x-.36,x+.36,-17.08,-16.36,2.86,3.06,PIE,'xXyYzZ')
    rp=R((0,-17.2,0),(1,0,0),Z3);FA._bo(B,rp,-3.05,3.05,3.02,3.32,-.35,.02,PE,'xXyYzZ',VE_);[bx(B,SOL,s*2.9-.12,s*2.9+.12,-17.1,-Y,3.02,3.3,PE,'xXyz',VE_) for s in(-1,1)];panneau(B,rp,'gym',0,3.72,2.5,.5,.02);lampe(B,0,-15.6,3.1,1.8,8.) if not B.loin else None;B.loin or quad(B,[(*p,3.1) for p in rect(-2.9,2.9,-17.1,-Y)[::-1]],(0,0,-1),PLAF)
    # l'appentis des vestiaires
    xa=-14.6;Q=[(xa,9.),(xa,-11.),(-a_,-11.),(-a_,9.)];T1=[(1.6+3.4*k,2.8+3.4*k,1.3,2.4) for k in range(6)];r,L=mur_p(B,Q[0],Q[1],-.5,2.95,BRI,T1,.24);[verr(B,r,k,395+i,t=CREM) for i,k in enumerate(T1)];soubas(B,r,L,.7,T1,PIE)
    for p,q,s in((Q[1],Q[2],-1),(Q[3],Q[0],1)):
        T=[(1.7,2.9,.10,2.4)] if s>0 else [];r,L=mur_p(B,p,q,-.5,2.95,BRI,T,.24);G_=[(0,2.95,0),(L,2.95,0),(L,3.78,0)] if s<0 else [(0,2.95,0),(L,2.95,0),(0,3.78,0)];B.face(r,G_,BRI);[porte_x(B,r,t_,st) for t_ in T]
    pan_ard(B,(xa-.4,9.4,2.88),(xa-.4,-11.4,2.88),(-a_-.02,-11.4,3.82),(-a_-.02,9.4,3.82),(),PLAF);B.loin or (B.tube([(xa-.46,9.4,2.84),(xa-.46,-11.4,2.84)],.07,PE,8,VE_),[B.barre((xa-.4,y,2.80),(-a_,y,3.74),Z3,.08,.2,PE,CREM,True) for y in(9.4,-11.4)])
    [B.tour((0,y,H+3.75),[(.34,0),(.34,.5),(.62,.55),(.62,.72),(0,1.1)],PE,12,CREM) for y in(-8.,0.,8.)]
    if B.loin: return
    dl(B,(-9.7,9.7,-13.74,13.74),.13,BOI,.3);dl(B,(xa+.24,-10.3,-10.76,8.76),.13,CA,.3);B.dedans+=[(-a_,-Y,a_,Y,0.,H+2.),(xa,-11.,-a_,9.,0.,2.9)];[(ferme(B,[(x,float(np.interp(x,[k[0] for k in P],[k[1] for k in P]))-.05) for x in np.linspace(-9.72,9.72,17)],y,.6),[bx(B,SOL,*sorted((s*9.72,s*9.3)),y-.16,y+.16,H-.62,H-.30,PIE,'xXyYzZ') for s in(-1,1)]) for y in(-10.,-6.,-2.,2.,6.,10.)];[lampe_halle(B,x,y,7.05) for x in(-4.8,4.8) for y in(-10.,-3.3,3.3,10.)]
    ln=lambda x0,x1,y0,y1,t=BLA:trait(B,x0,x1,y0,y1,.136,t);[ln(-6.5,6.5,y-.04,y+.04) for y in(-12.,12.,0.)];[ln(x-.04,x+.04,-12.,12.) for x in(-6.5,6.5)]
    for s in(-1,1): ln(-1.8,1.8,*sorted((s*12.,s*7.2)),VE_);[B.face(SOLH(.139),[(x*q,s*(y)*q_,0) for x,y,q,q_ in()],PE,BLA) for _ in()];arcl(B,0,s*10.4,5.6,math.pi*(0 if s<0 else 1),math.pi*(1 if s<0 else 2),.138);arcl(B,0,s*7.2,1.8,0,2*math.pi,.139)
    arcl(B,0,0,1.8,0,2*math.pi,.138,JAUNE)
    B.couche='in';bas_mur(B,(-9.7,9.7,-13.74,13.74),.13,[(-10.2,-9.5,y0,y1) for y0,y1 in((7.8,9.),(-1.2,0.),(-9.2,-8.))]+[(9.5,10.2,-.8,.8),(-1.3,1.3,-14.2,-13.5),(5.4,6.6,13.5,14.2)],t=VE_,h=1.7);[cl2(B,(-a_-.3,y),(xa+.24,y),.13,2.86,m,m,(1.2,)) for y,m in((3.6,SAU),(-4.4,OCR))];[lampe(B,-12.4,y,2.9,1.6,8.) for y in(6.4,-.4,-7.6)];quad(B,[(*p,2.9) for p in rect(xa+.24,-10.3,-10.76,8.76)[::-1]],(0,0,-1),PLAF);B.couche='near'
    # la tribune du fond, son escalier contre le mur
    dl(B,(-9.7,9.7,10.6,13.74),3.35,BOI,.26,mb=PE,sauf=(1,2,3));[bx(B,SOL,x-.13,x+.13,10.75,11.01,.13,3.1,PE,'xXyY',VE_,True) for x in(-6.4,-2.2,2.2,6.4)];B.garde([(-7.9,10.64,3.35),(9.7,10.64,3.35)],1.05,VE_);B.escalier((-8.8,4.9,.13),(0,1),5.7,3.22,1.6,VE_,SOMBRE)
def SOLH(z): return R((0,0,z),(1,0,0),(0,1,0))
def arcl(B,x,y,ra,g0,g1,z,t=BLA,e=.04):
    if B.loin: return
    n=max(6,int(ra*(g1-g0)*1.6))
    for a,b_ in zip(np.linspace(g0,g1,n+1),np.linspace(g0,g1,n+1)[1:]): c=lambda g,q:(x+math.cos(g)*q,y+math.sin(g)*q,z);quad(B,[c(a,ra-e),c(a,ra+e),c(b_,ra+e),c(b_,ra-e)],Z3,PE,t)
# ---------------------------------------------------------------- 3. la cantine (verriere : x mini)
def cantine(B):
    R_=(-6.,6.,-10.,10.);Z=[.10,3.8];st=S_('pierre',mur=MUE,pierre=PIE,bois=VE_,linteau='plat',carreaux=2,bandeau=(),chaine=False,corniche=VE_);kw=dict(mi=ENDUIT,ferme={0},cor=False,soub=0,larg=1.3,haut=1.75,appui=.95)
    F=dict(S=('f.f',[(5.35,6.65,.10,2.55)]),E=('ffFfFff',[]),N=('f.f',[(5.4,6.6,.10,2.45)]),W=('.......',[(4.,7.6,.10,2.9),(8.2,11.8,.10,2.9),(12.4,16.,.10,2.9)]))
    for i,(c,(p,q)) in enumerate(cotes(R_).items()):
        r,Hh=FA.facade(B,p,q,Z,st,[F[c][0]],troue=F[c][1],g=400+i,**kw);L=math.dist(p,q);T=F[c][1];FA.soubassement(B,r,L,.0,.85,.08,BRI,[(a,b_) for a,b_,*_ in T]);B.pres and [dos_f(B,r,h,VE_) for h in Hh];B.loin or (FA._bo(B,r,-.1,L+.1,.84,.95,-.02,.13,PIE,'xXyYZ') if c!='W' and not T else None)
        if c in'SN': [porte_x(B,r,t_,st) for t_ in T];FA.pignon_facade(B,r,L,3.8,{**st,'mur':MUE,'bois':VE_},3.5,0,.3,406+i)
        if c=='W' and not B.loin: [FA._bo(B,r,a-.05,b_+.05,2.9,3.15,-.28,.06,PE,'xXyYzZ',VE_) for a,b_,*_ in T];[FA._bo(B,r,a,b_,-.2,.135,-.26,.02,PIE,'Z') for a,b_,*_ in T]
        if c=='E': FA.grille(B,r,17.,2.9);FA.coffret(B,r,18.4);FA.descente(B,r,.3,.1,3.7)
    toit_pente(B,R_,3.8,3.5,'y',.7,cotes=(0,0));B.loin or [B.barre((s*6.72,-10.,3.36),(s*6.72,10.,3.36),Z3,.10,.22,PE,VE_,True) for s in(-1,1)]
    # le lanterneau, la cheminee de la cuisine
    for x,s in((-.9,-1),(.9,1)): r=R((x,-3.5*(-s if s<0 else 1) if 0 else (3.5 if s<0 else -3.5),0),(0,s,0),Z3);FA._bo(B,r,0,7.,6.4,6.95,-.1,0,PE,'xXyYZ',CREM);[verr(B,r,(.1+1.7*k,1.7+1.7*k,6.95,7.7),410+k,VE_,None) for k in range(4)];FA._bo(B,r,0,7.,7.7,7.82,-.1,.02,PE,'xXyYZ',CREM)
    for y,s in((-3.5,-1),(3.5,1)): r=R((-.9 if s<0 else .9,y,0),(-s,0,0),Z3);B.face(r,[(0,6.4,0),(1.8,6.4,0),(1.8,7.8,0),(.9,8.35,0),(0,7.8,0)],PE,CREM)
    toit_pente(B,(-.9,.9,-3.5,3.5),7.8,.62,'y',.25);cheminee_(B,2.6,7.4,4.6,8.3,BRI)
    # la verriere : muret de brique, montants verts, toit de verre
    xv,y0,y1,h0,h1=-8.6,-6.5,6.5,2.6,3.45;Q=[(-6.,y0) ,(xv,y0),(xv,y1),(-6.,y1)]
    for i,(p,q,n) in enumerate((((-6.,y1),(xv,y1),2),((xv,y1),(xv,y0),9),((xv,y0),(-6.,y0),2))):
        r,L=FA.repere(p,q);w=L/n;dn=(4,) if i==1 else ()
        for k in range(n):
            a,b_=k*w,(k+1)*w;zt=(lambda u:h0) if i==1 else (lambda u:h0+(h1-h0)*((L-u)/L if i==0 else u/L)) 
            if k in dn: [FA._bo(B,r,u,v,.1,2.5,-.10,.02,PE,'xXzZ',VE_) for u,v in((a,a+.09),(b_-.09,b_))];continue
            FA._bo(B,r,a,b_,-.4,.7,-.16,0,BRI,'zZ');FA._bo(B,r,a-.02,b_+.02,.7,.78,-.2,.05,PIE,'yYzZ');B.bloc(r,a,b_,-.4,.75,-.16,0);FA.vitre(B,r,a,b_,.78,min(zt(a),zt(b_)),-.05,(420+i*9+k,0),FA.CLAIR);B.loin or [FA._bo(B,r,u-.03,u+.03,.78,zt(u),-.09,-.02,PE,'xXzZ',VE_) for u in(a,(a+b_)/2)];B.loin or FA._bo(B,r,a,b_,1.9,1.95,-.08,-.02,PE,'yYzZ',VE_)
        i==1 and FA._bo(B,r,-.1,L+.1,h0-.08,h0+.10,-.14,.10,PE,'xXyYzZ',VE_)
    n=10;q0=lambda y,o=0:u3((xv-.08,y,h0+.08+o));q1=lambda y,o=0:u3((-6.02,y,h1+.08+o));ss=N3(V3(-(h1-h0),0,2.58));rr=R(q0(y1),(0,-1,0),N3(q1(y1)-q0(y1)));LL=float(np.linalg.norm(q1(0)-q0(0)));B.face(rr,[(0,0,0),(13,0,0),(13,LL,0),(0,LL,0)],FA.CLAIR if not B.loin else PE,0 if not B.loin else VE_);B.bute([q0(y0),q0(y1),q1(y1),q1(y0)])
    B.loin or [B.barre(q0(y),q1(y),ss,.07,.10,PE,VE_,False) for y in np.linspace(y0,y1,n+1)];B.loin or [B.barre(u3((xv+2.58*f,y0,h0+.08+(h1-h0)*f)),u3((xv+2.58*f,y1,h0+.08+(h1-h0)*f)),Z3,.05,.07,PE,VE_,False) for f in(.0,.5,1.)]
    dalle_poly(B,rect(xv-.2,-6.,y0-.1,y1+.1),.10,.5,(),m=DL,mb=PIE);r=R((xv-.05,0,0),(0,-1,0),Z3);panneau(B,r,'cant',0,3.02,3.6,.62)
    if B.loin: return
    dl(B,(-5.76,5.76,-9.76,9.76),.13,DAM,.3);quad(B,[(*p,3.66) for p in rect(-5.76,5.76,-9.76,9.76)[::-1]],(0,0,-1),PLAF);B.dedans.append((-6,-10,6,10,0.,3.8));B.couche='in'
    r=cl2(B,(-5.76,3.4),(5.76,3.4),.13,3.66,ENDUIT,SAU,(9.4,));cl2(B,(1.2,3.54),(1.2,9.76),.13,3.66,SAU,OCR,(3.9,)) if 0 else None;FA._bo(B,r,2.2,7.2,1.1,2.3,.0,.03,PE,'xXyYZ',CREM) if 0 else None
    bas_mur(B,(-5.76,5.76,-9.76,3.4),.13,[(3.6,4.85,3.2,3.6),(-.65,.65,-10.2,-9.5),*[(-6.3,-5.5,10-b_,10-a) for a,b_,*_ in F['W'][1]]],h=.8);bas_mur(B,(-5.76,5.76,3.54,9.76),.13,[(3.6,4.85,3.2,3.7),(-.6,.6,9.5,10.2),(-6.3,-5.5,3.4,6.)],t=CREM,h=1.5,m=PE) if 0 else bas_mur(B,(-5.76,5.76,3.54,9.76),.13,[(3.6,4.85,3.2,3.7),(-.6,.6,9.5,10.2),(-6.3,-5.5,3.4,6.)],h=0)
    [lampe(B,x,y,3.66,1.2,10.) for x in(-2.8,2.8) for y in(-7.4,-2.6,1.4,6.6)];[bx(B,SOL,x-.16,x+.16,-3.1,-2.78,.13,3.66,PIE,'xXyY',0,True) for x in(-2.,2.)];B.couche='near'
# ---------------------------------------------------------------- 4. l'internat (facade : y mini, vers la cour)
def internat(B):
    R_=(-11.,11.,-5.,5.);Z=[.10,3.7,6.8,9.9];st=S_('rouge',pierre=PIE,bois=CREM,linteau='arc',carreaux=2,corniche=PIE,bandeau=(1,),chaine=True);c=cotes(R_);T=[(10.35,11.65,.10,2.75)]
    r,_=FA.facade(B,*c['S'],Z,st,['fff.fff','fffmfff','fffmfff'],g=440,troue=T,clims=0);FA.soubassement(B,r,22.,.10,.7,.06,PIE,[T[0][:2]]);FA.porte_immeuble(B,r,11.,.10,st,VE_,1.3,2.35);FA.oriel(B,r,11.,Z,1,3,{**st,'bois':CREM},2.9,.85,441);[FA.lanterne_mur(B,r,x,2.7) for x in(9.85,12.15)];lettre(B,r,'inter',11.,3.42,2.3,.12) if 0 else None
    FA.facade(B,*c['N'],Z,st,['ffffffff']*3,g=442,cor=True,clims=.0,tuyaux=(.3,21.7))
    for s in'EW': r2,_=FA.facade(B,*c[s],Z,st,['fmf','fff','fff'],g=443+(s=='W'),cor=False,clims=0);FA.pignon_facade(B,r2,10.,Z[-1],st,5.,6,.35,446)
    toit_pente(B,(-10.7,10.7,-5.,5.),Z[-1]+.1,4.3,'x',.35,cotes=(0,0));dep=Dep(Z[-1],.35,5.,4.7);[FA.lucarne(B,(u,s*4.75),(0,s),Z[-1]+.85,1.1,1.35,2.6,{**st,'bois':CREM},(448+i,4)) for i,u in enumerate((-7.,0.,7.)) for s in(-1,1)];[cheminee_(B,x,0.,Z[-1]+3.2,Z[-1]+5.9,BRI,.75,.34,3) for x in(-4.,4.)]
    if not B.loin: panneau(B,r,'gard',0,0,0,0) if 0 else None;FA.coffret(B,FA.repere(*c['N'])[0],6.9);bx(B,SOL,8.8-11+9.6-8.2+.0 if 0 else -1.6,1.6,-6.2,-5.,-.3,.10,PIE,'xXyZ',0,True)
# ---------------------------------------------------------------- 5. la maison du gardien (facade : y mini, vers l'allee)
def gardien(B):
    R_=(-4.2,4.2,-3.6,3.6);Z=[.10,3.2];st=S_('pierre',mur=PIE,pierre=PIE,bois=CREM,linteau='plat',carreaux=2,bandeau=(),chaine=False,corniche=CREM);c=cotes(R_);kw=dict(cor=False,clims=0,larg=1.05,haut=1.5,appui=.9)
    r,H=FA.facade(B,*c['S'],Z,st,['f.f'],g=460,troue=[(3.65,4.75,.10,2.4)],**kw);[volets(B,r,h) for h in H];FA.porte_immeuble(B,r,4.2,.10,st,VE_,1.05,2.2);FA.soubassement(B,r,8.4,.0,.7,.07,BRI,[(3.5,4.9)])
    for i,s in enumerate('ENW'): r2,H=FA.facade(B,*c[s],Z,st,['f.f' if s=='N' else 'ff'],g=461+i,**kw);[volets(B,r2,h) for h in H];FA.soubassement(B,r2,math.dist(*c[s]),.0,.7,.07,BRI);s!='N' and FA.pignon_facade(B,r2,7.2,3.2,{**st,'mur':BRI,'bois':CREM},3.4,0,.3,464+i)
    toit_pente(B,R_,3.2,3.4,'x',.5);cheminee_(B,2.4,.4,5.2,7.6,BRI,.42,.34,1)
    # le petit pignon de l'entree et son porche de bois
    pignon_y(B,(-1.7,1.7,-3.62,.2),3.75,1.75,.35,BRI);rf=R((0,-3.62,0),(1,0,0),Z3);FA._bo(B,rf,-1.7,1.7,3.1,3.78,-.3,.0,BRI,'xXZ');B.loin or FA.vitre(B,rf,-.35,.35,4.05,4.75,.02,(468,2));B.loin or [FA._bo(B,rf,*q,.0,.06,PE,'xXyYZ',CREM) for q in((-.43,-.35,3.97,4.83),(.35,.43,3.97,4.83),(-.43,.43,3.97,4.05),(-.43,.43,4.75,4.83),(-.02,.02,4.05,4.75))]
    pan_ard(B,(-1.9,-5.1,2.62),(1.9,-5.1,2.62),(1.9,-3.6,3.12),(-1.9,-3.6,3.12),(),PE and BOI,.08)
    for x in(-1.65,1.65): bx(B,SOL,x-.08,x+.08,-4.96,-4.80,0,2.6,PE,'xXyY',VE_,True);B.pres and B.barre((x,-4.88,1.9),(x,-4.2,2.62),(1,0,0),.07,.07,PE,VE_,False)
    B.loin or B.barre((-1.85,-4.95,2.55),(1.85,-4.95,2.55),Z3,.1,.16,PE,VE_,True);dalle_poly(B,rect(-1.9,1.9,-5.1,-3.6),.10,.45,(),m=DL,mb=PIE);B.loin or (panneau(B,R((0,-5.12,0),(1,0,0),Z3),'gard',0,2.36,1.5,.30),FA.descente(B,r,.2,.1,3.),FA.coffret(B,r2,3.6))
# ---------------------------------------------------------------- 6. la cloture (un modele par cote) ; repere : u, v du lieu
def pile(B,x,y,h=2.35,w=.29,boule=True): bx(B,SOL,x-w,x+w,y-w,y+w,-.6,h,BRI,'xXyY',0,True);bx(B,SOL,x-w-.05,x+w+.05,y-w-.05,y+w+.05,-.6,.5,PIE,'xXyYZ');bx(B,SOL,x-w-.09,x+w+.09,y-w-.09,y+w+.09,h,h+.16,PIE,'xXyYzZ');boule and not B.loin and B.tour((x,y,h+.16),[(.12,0),(.10,.06),(.19,.2),(.17,.34),(.08,.43),(0,.45)],PIE,10 if B.pres else 6)
def grille_(B,p,q):
    """low stone wall, iron bars, a brick pier every 5 m or so"""
    r,L=repere(p,q);n=max(1,round(L/5.4));[pile(B,*r.p(L*k/n,0,0)[:2],2.2) for k in range(n+1)];FA._bo(B,r,0,L,-.6,.5,-.16,.16,PIE,'zZ');FA._bo(B,r,0,L,.5,.6,-.21,.21,PIE,'yYzZ');B.bloc(r,0,L,-.6,2.05,-.12,.12)
    if B.loin: return
    [FA._bo(B,r,0,L,y,y+.05,-.025,.025,PE,'yYzZ',VE_) for y in(.72,1.78)];pa=.15 if B.pres else .45;e=.011 if B.pres else .02
    for k in range(n): a,b_=L*k/n+.34,L*(k+1)/n-.34;m=max(1,int((b_-a)/pa));[FA._bo(B,r,x-e,x+e,.6,2.02,-e,e,PE,'xXzZ',VE_) for x in np.linspace(a,b_,m+1)]
def vantail(B,r,x,g,w,h=2.3):
    f=r.a(x,.12,0).ry(math.radians(g));[B.boite(f,*q,-.03,.03,PE,'xXyYzZ',VE_) for q in((0,.07,0,h),(w-.07,w,0,h),(0,w,.05,.13),(0,w,.95,1.03),(0,w,h-.12,h-.04))];B.pres and [B.boite(f,u-.012,u+.012,.13,h+(.12 if i%2 else .02),-.012,.012,PE,'xXzZ',VE_) for i,u in enumerate(np.arange(.17,w-.1,.13))];B.boite(f,.07,w-.07,.13,.95,-.012,.012,PE,'zZ',VE_);B.bloc(f,0,w,0,h,-.04,.04)
def cloture(c):
    def f(B):
        u0,u1,v0,v1=PL.GRILLE;P=PL.PORTES
        if c=='sud':
            m=P['sud'];g=3.5;grille_(B,(u0,v0),(m-g-1.6,v0));grille_(B,(m+g+1.6,v0),(u1,v0));r=R((m,v0,0),(1,0,0),Z3)
            for s in(-1,1): pile(B,m+s*g,v0,3.5,.48);pile(B,m+s*(g+1.6),v0,2.6,.32);(lambda a,b_:(FA._bo(B,r,a,b_,-.6,1.9,-.18,.18,BRI,'zZ'),FA._bo(B,r,a,b_,1.9,2.02,-.24,.24,PIE,'yYzZ'),B.bloc(r,a,b_,-.6,2.,-.18,.18)))(*sorted((s*(g+.4),s*(g+1.4))));B.loin or vantail(B,r,s*(g-.5),-80 if s<0 else -100,2.9);B.pres and FA.lanterne_mur(B,r,s*g,2.2,1.3,7.) if 0 else None
            # l'arc de fer et le nom
            n=16 if B.pres else 8;A=[(-g+2*g*k/n,3.75+1.05*math.sin(math.pi*k/n)) for k in range(n+1)]
            if not B.loin: [B.barre(r.p(*a,s),r.p(*b_,s),Z3,.07,.09,PE,VE_,False) for a,b_ in zip(A,A[1:]) for s in(-.12,.12)];[B.barre(r.p(-2.7,y,0),r.p(2.7,y,0),Z3,.08,.06,PE,VE_,True) for y in(3.72,)];FA._bo(B,r,-2.35,2.35,3.76,4.36,-.05,.05,PE,'xXyYzZ',VE_);lettre(B,r,'nom',0,4.06,4.3,.06);lettre(B,R((m,v0,0),(-1,0,0),Z3),'nom',0,4.06,4.3,.06);[B.barre(r.p(s*2.6,3.72,0),r.p(s*3.3,3.72,0),Z3,.06,.06,PE,VE_,False) for s in(-1,1)]
        else:
            if c=='nord': m=P['nord'];a,b_=PL.COIN_NE[1],PL.COIN_NO[0];k=a[0]-m;grille_(B,*PL.COIN_NE)
            elif c=='est': m=P['est'];a,b_=(u1,v0),PL.COIN_NE[0];k=m-v0
            else: a,b_=PL.COIN_NO[1],(u0,v0);k=None;grille_(B,*PL.COIN_NO)
            if k is None: grille_(B,a,b_);return
            r,L=repere(a,b_);q=lambda x:tuple(r.p(x,0,0)[:2]);grille_(B,a,q(k-1.3));grille_(B,q(k+1.3),b_);[pile(B,*q(k+s*1.3),2.7,.32) for s in(-1,1)];B.loin or vantail(B,r,k-1.,84,1.9,2.1)
    return f
# ---------------------------------------------------------------- 7. le sol : rue, cours, allees, terrains peints
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);Z_=PL.surfaces(sh,AF);bat,ru,bk,al,sp,da,bouts,jonc=[Z_[k] for k in('bat','ru','bk','al','sp','da','bouts','jonc')];pe=lambda c:float(PL.pente(*c[:2]));fin=1.5 if B.pres else 3. if B.moyen else 8.
    p=5. if B.pres else 10. if B.moyen else 40.
    def pose_(G,m,z,t=0,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)
    def bord(G,z):
        if B.loin: return
        for g in sh.get_parts(G):
            c=list(sh.geometry.polygon.orient(g).exterior.coords)
            for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],z-.4+pe(a)),(*b_[:2],z-.4+pe(b_)),(*b_[:2],z+pe(b_)),(*a[:2],z+pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),PIE)
    pose_(ru.difference(bouts),BIT,0.);pose_(ru.intersection(bouts),BIT,0.,pas=fin);pose_(da,DL,.03);pose_(al,PV,.03);pose_(bk,BIT,.03);pose_(sp,TER,.02);[bord(g,z) for g,z in((ru.segmentize(3.),0.),(sh.union_all([da,al,bk]),.03),(sp,.02))]
    if B.loin: return
    tout=sh.union_all([da,al,bk]);liser=lambda G,w=.16:G.difference(G.buffer(-w,join_style='mitre'))
    pose_(liser(tout).difference(bat.buffer(.5)),PIE,.045,0,False,20.);pose_(sh.union_all([liser(al,.22),liser(bk,.18)]),PIE,.044,0,False,20.);pose_(liser(sp,.22),PIE,.035,0,False,20.);bd=ru.buffer(.16,join_style='mitre').difference(ru).difference(tout).difference(jonc);pose_(bd.difference(bouts),PIE,.05,0,True,20.);pose_(bd.intersection(bouts),PIE,.05,0,True,fin)
    M=lambda G,t=BLA,z=.040:pose_(G,PE,z,t,False,20.);li=lambda *P,w=.05:sh.LineString(P).buffer(w,cap_style='square');an=lambda x,y,ra,w=.05,cl=None:(lambda k:k.intersection(cl) if cl else k)(sh.Point(x,y).buffer(ra+w,quad_segs=16).difference(sh.Point(x,y).buffer(ra-w,quad_segs=16)))
    # basket : raquettes vertes, rond central jaune, lignes blanches
    x0,x1,y0,y1=PL.BASKET;xc,yc=(x0+x1)/2,(y0+y1)/2;hx,hy=6.6,12.9;co=sh.box(xc-hx,yc-hy,xc+hx,yc+hy);M(sh.union_all([sh.box(xc-2.45,yc-hy,xc+2.45,yc-hy+5.8),sh.box(xc-2.45,yc+hy-5.8,xc+2.45,yc+hy)]),VE_,.036);M(sh.Point(xc,yc).buffer(1.8,quad_segs=10),JAUNE,.036)
    M(sh.union_all([liser(co.buffer(.05),.10),li((xc-hx,yc),(xc+hx,yc)),an(xc,yc,1.8)]+[g for s in(-1,1) for g in(an(xc,yc+s*(hy-5.8),1.8),an(xc,yc+s*(hy-1.57),6.1,.05,co),liser(sh.box(xc-2.5,*sorted((yc+s*hy,yc+s*(hy-5.8)))[:1],xc+2.5,sorted((yc+s*hy,yc+s*(hy-5.8)))[1]),.10))]))
    # terre battue : hand
    x0,x1,y0,y1=PL.SPORT;yc=(y0+y1)/2;xc=(x0+x1)/2;co=sh.box(x0+2,y0+2,x1-2,y1-2);M(sh.union_all([liser(co,.10),li((xc,y0+2),(xc,y1-2)),an(xc,yc,3.),*[an(x,yc,6.+k,.05,co) for x in(x0+2,x1-2) for k in(0,3)]]),BLA,.026)
    # places des cars, bord de rue
    x0,x1,y0,y1=PL.CARS;[M(li((x,y0+1.4),(x,y1-1.6),w=.07),BLA,.010) for x in(9.9,14.5,19.1,23.7)];M(li((9.9,y0+1.4),(23.7,y0+1.4),w=.07),BLA,.010);[lettre(B,sols(x,y1-3.4,0,0),'cars',0,0,2.6,.012) for x in(12.2,16.8,21.4)];M(sh.union_all([li((x,-44.),(x+2.,-44.),w=.05) for x in np.arange(-56.,18.,5.)]),BLA,.010);M(sh.union_all([sh.box(-29.+k*1.,-46.4,-28.5+k*1.,-41.6) for k in range(6)]),BLA,.011)
def herbe(B): quad(B,[(-220,-200,-.03),(220,-200,-.03),(220,200,-.03),(-220,200,-.03)],Z3,'ind_herbe2')
BX_={}
def boites():
    """collision box of every piece of furniture that has none of its own (kits of the manor and the hospital)"""
    import json
    for f in('manoir/pret/ml_kit_meubles','hopital/pret/sf_meubles'):
        for n,a in json.load(open(D+'../'+f+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        BX_ or boites()
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or o not in BX_ or o=='sf_m_pc': continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_chaisebureau':.48,'sf_m_chaise_b':.48,'ml_mb_club':.55,'ml_mb_chester':.55,'ml_mb_lit_fer':.62,'sf_m_lit_vieux':.62,'ml_mb_globe':.9}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(principal=principal,gymnase=gymnase,cantine=cantine,internat=internat,gardien=gardien,sol=sol,**{'grille_'+c:cloture(c) for c in('sud','nord','est','ouest')})
if __name__=='__main__':
    import traceback,json
    for n in sys.argv[1:] or [*TOUS,'herbe']:
        t0=time.time()
        try:
            P_=Paquet();fab(P_,'entrepot_er_'+n,rentre(avec(n,TOUS.get(n,herbe))),8);[q.pop('vieux',None) for q in P_.assets.values()];f=D+('pret/' if n!='herbe' else 'essai/')+'entrepot_er_'+n;P_.ecrit(f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL});print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
