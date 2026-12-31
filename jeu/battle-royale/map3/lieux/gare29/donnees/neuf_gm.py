# neuf_gm.py (29 dec.) : FABRIQUE par assemble.py (gm_tete.py + fonctions de l'hopital + gm_formes.py) ; ne pas corriger ici. Trois couleurs : brique, pierre creme, vert bouteille.
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA
import kit31 as _k31
FA_='ind_gm_faience';PIB,PIR,_tri,_bo,ARD,PEI=FA.PIERRE,FA.ROUGE_B,FA._tri,FA._bo,FA.ARD,FA.PEINT;ENT,SAU,PLF,OCB='ind_im_enduit','ind_im_sauge','ind_im_plafond','ind_im_ocre'
[COTE.setdefault(m,2.5) for m in(ENT,SAU,PLF,OCB)];COTE.setdefault(ARD,1.);VB,RB,CB,WB=FA.T_VERT,FA.T_ROUGE,FA.T_CREME,FA.T_BLANC;BR=PIR;BLC=PIB;S_EN={};W14=lambda a,b_:(b_-a-.14)/2;rideau=lambda *a,**k:None
_co=base.couleurs;PROPRE={PIB:(.45,.3),PIR:(.6,.45),ENT:(.2,.1),SAU:(.2,.1),OCB:(.2,.1),PLF:(.2,.1)}      # moins de coulures noires
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*.85
    return K,C
base.couleurs=_coul
_s=lambda k,**o:{**FA.STYLES[k],'bandeau':(),**o}
S_GA=_s('rouge',bois=VB,linteau='arc',carreaux=2,corniche=PIB,chaine=True);S_CH=_s('rouge',bois=CB,linteau='cle',carreaux=2,corniche=PIB,chaine=True);S_AT=_s('rouge',bois=VB,linteau='arc',carreaux=3,corniche=VB,chaine=False);S_PI=_s('pierre',bois=VB,linteau='cle',carreaux=2,corniche=VB,chaine=True);S_TR=_s('rouge',bois=VB,linteau='chapeau',carreaux=2,corniche=PIB,chaine=True)
S_BL=S_GA;FAS=dict(aile_o=S_GA,aile_e=S_GA,cheminots=S_CH,maison=S_PI,atelier=S_AT,lampes=S_AT,cantine=S_PI,tri=S_TR,consigne=S_CH);DEDANS=dict(aile_o=ENT,aile_e=SAU,cheminots=OCB,maison=SAU,atelier=ENT,lampes=ENT,cantine=OCB,tri=ENT,consigne=SAU)
PORCHE=dict(cheminots=(0,1),cantine=(0,1),maison=(0,1));CUR=[''];STORE=dict(cantine=0,consigne=0)
def horloge(B,r,x,y,d,dz=.0):
    """a clock in its stone ring"""
    n=20 if B.pres else 10;W=[2*math.pi*i/n for i in range(n)];h=d/2;c=lambda k,z:[(x+k*h*math.cos(w),y+k*h*math.sin(w),z) for w in W];O,I,J=c(1.18,dz+.15),c(.97,dz+.15),c(1.18,dz-.02)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIB);B.face(r,[O[i],J[i],J[j],O[j]],PIB)
    sn(B,r,'horloge',x,y,d,None,dz+.13)

def feuille_v(B,r,W,h,t):
    """a glass leaf in its frame"""
    [B.boite(r,*q,-.025,.025,PE,"xXyYzZ",t) for q in((0,.09,.015,h),(W-.09,W,.015,h),(.09,W-.09,.015,.34),(.09,W-.09,h-.1,h),(.09,W-.09,1.0,1.07))];B.face(r,[(.09,.34,0),(W-.09,.34,0),(W-.09,h-.1,0),(.09,h-.1,0)],VE);[B.boite(r,W-.17,W-.13,.85,1.35,*sorted((s*.025,s*.075)),PE,"xXyYzZ",GRIS) for s in(-1,1)]
def fen2(B,r,q,st,num,ouv=False,ep=.17):
    """a sash window seen from both sides; ouv: its lower half is raised, one shoots through"""
    if not B.pres: FA.fenetre(B,r,q,st,num,ep=ep);return
    a0,a1,b0,b1=q;t=st['bois'];p=st['pierre'];m=(b0+b1)/2;z=-ep;e=.055;b=lambda x0,x1,y0,y1,z0,z1,f:_bo(B,r,x0,x1,y0,y1,z0,z1,PEI,f,t)
    b(a0,a0+e,b0,b1,z-.05,z+.085,'XzZ');b(a1-e,a1,b0,b1,z-.05,z+.085,'xzZ');b(a0+e,a1-e,b1-e,b1,z-.05,z+.085,'yzZ');b(a0+e,a1-e,b0,b0+.035,z-.05,z+.085,'YzZ')
    x0,x1=a0+e,a1-e;k=.042;dh=(m-b0)*.86 if ouv else 0.
    for y0,y1,zz,bas in((b0+.035+dh,m+.02+dh,z,.075),(m-.02,b1-e,z+.045,.04)):
        y1=min(y1,b1-e);b(x0,x0+k,y0,y1,zz-.02,zz+.018,'XzZ');b(x1-k,x1,y0,y1,zz-.02,zz+.018,'xzZ');b(x0+k,x1-k,y0,y0+bas,zz-.02,zz+.018,'yYzZ');b(x0+k,x1-k,y1-.04,y1,zz-.02,zz+.018,'yzZ')
        for i in range(1,st['carreaux'] if (st['carreaux']<3 or bas<.05) else 1): x=x0+k+(x1-x0-2*k)*i/st['carreaux'];b(x-.012,x+.012,y0+bas,y1-.04,zz-.012,zz+.014,'xXzZ')
        if st['carreaux']>=3 and bas<.05: b(x0+k,x1-k,(y0+y1)/2-.012,(y0+y1)/2+.012,zz-.012,zz+.014,'yYzZ')
        Q=[(x0+k,y0+bas,zz),(x1-k,y0+bas,zz),(x1-k,y1-.04,zz),(x0+k,y1-.04,zz)];B.face(r,Q,VE)
    ouv or B.bloc(r,a0,a1,b0,b1,z-.03,z+.03,'zZ')
    _bo(B,r,a0-.11,a1+.11,b0-.12,b0,-.03,.085,p);_bo(B,r,a0-.05,a1+.05,b0-.17,b0-.12,-.01,.04,p,'xXyZ');B.face(r,[(a0,b0+.001,.0),(a1,b0+.001,.0),(a1,b0+.035,z+.085),(a0,b0+.035,z+.085)],p)
    _bo(B,r,a0-.06,a1+.06,b0-.05,b0,-EP-.12,-EP+.09,PEI,'xXyYz',WB);FA.linteau(B,r,q,st)
def porche(B,r,x,y,w,st,h=3.0,prof=1.9,croix=False):
    """two stone columns, a stone beam and a small slate gable above a main door"""
    p=st['pierre'];a,b=x-w/2,x+w/2
    if not B.loin:
        for u in(a+.18,b-.18): c=r.p(u,y,prof-.25);B.tour(tuple(c),[(.2,-.6),(.2,.32),(.15,.36),(.14,h-.42),(.2,h-.36),(.2,h-.3)],p,10);B.bloc(r,u-.15,u+.15,y,y+h-.3,prof-.4,prof-.1);_bo(B,r,u-.14,u+.14,y,y+h-.3,-.02,.10,p,'xXZ')
    _bo(B,r,a-.05,b+.05,y+h-.32,y+h,0,prof,p,'xXyYZ');_bo(B,r,a-.15,b+.15,y+h,y+h+.09,0,prof+.12,p,'xXyYZ');B.bloc(r,a,b,y+h-.32,y+h+.09,0,prof);k=y+h+.09;f=w*.36
    B.face(r,[(a-.1,k,prof),(b+.1,k,prof),(x,k+f,prof)],p);s=lambda u,v,z:r.p(u,v,z);o=.22
    for sg in(-1,1): _tri(B,[s(x+sg*(w/2+.3),k-.04,prof+o),s(x,k+f+.05,prof+o),s(x,k+f+.05,0),s(x+sg*(w/2+.3),k-.04,0)],ARD,0,r.x*sg*.6+np.array([0,0,1.]));B.loin or B.barre(s(x+sg*(w/2+.3),k-.03,prof+o-.03),s(x,k+f+.03,prof+o-.03),r.z,.08,.13,PEI,VB,False)
    if B.pres: FA.lanterne_mur(B,r.a(0,0,-.1),x,y+h-.82) if 0 else (B.tube([r.p(x,y+h-.32,prof*.55),r.p(x,y+h-.55,prof*.55)],.014,PEI,5,FA.T_NOIR),B.tour(tuple(r.p(x,y+h-.92,prof*.55)),[(0,0),(.1,0),(.15,.3),(.05,.42),(0,.42)],'ind_lampe',6),B.lampes.append((*r.p(x,y+h-1.,prof*.55),(1.6,1.1,.6),6.5,False)))
def fronton(B,r,x0,x1,y,h,st,prof=1.7,genou=.55,quoi=None):
    """a gable standing on the cornice: knee wall, triangle, stone rakes, slate behind"""
    p=st['pierre'];m=st['mur'];c=(x0+x1)/2;g=y+genou
    for z,rv in((0,0),(-prof,1)): B.face(r,[(x0,y,z),(x1,y,z),(x1,g,z),(c,g+h,z),(x0,g,z)][::-1 if rv else 1],m)
    for x,s in((x0,-1),(x1,1)): _bo(B,r,min(x,x+.01),max(x,x+.01),y,g,-prof,0,m,'X' if s>0 else 'x');_bo(B,r,min(x-s*.45,x+s*.06),max(x-s*.45,x+s*.06),y,g+.02,-.02,.08,p,'xXyYZ')
    B.bloc(r,x0,x1,y,g,-prof,0);A=lambda u,v,z:r.p(u,v,z)
    for s in(-1,1):
        u=c+s*((x1-x0)/2+.32);Q=[A(u,g-.1,.18),A(c,g+h+.12,.18),A(c,g+h+.12,-prof-.1),A(u,g-.1,-prof-.1)];_tri(B,Q,ARD,0,r.x*s*.6+np.array([0,0,1.]));B.bute([np.array(v) for v in Q]);B.barre(A(u,g-.12,.10),A(c,g+h+.08,.10),r.z,.24,.2,p,0,True)
    B.bute([A(x0,g,0),A(x1,g,0),A(c,g+h,0)])
    if B.loin: return
    _bo(B,r,x0-.1,x1+.1,y-.02,y+.16,-.02,.12,p)
    if quoi=='croix': croix(B,r,c,g+h*.34,min(1.5,h*.62))
    elif quoi=='horloge': horloge(B,r,c,g+h*.36,min(1.9,h*.66))
def toit_p(B,Q,z,h,rec,luc={},st=S_BL,g=0,bord=.42,t=CB):
    """slate slopes over any convex outline (turning left), dormers on the sides given in luc, small flat top"""
    E,I=offset(Q,bord),offset(Q,-rec);n=len(Q)
    for i in range(n):
        p,q,a,d=E[i],E[(i+1)%n],I[i],I[(i+1)%n];r,L=repere(p,q);nn=r.z;P=[(*p,z+.06),(*q,z+.06),(*d,z+h),(*a,z+h)];_tri(B,P,ARD,0,(nn[0],nn[1],.5));B.bute([np.array(v,float) for v in P])
        if not B.loin: _bo(B,r,-.02,L+.02,z-.06,z+.12,-.14,.05,PEI,'xXyYZ',VB);r2,L2=repere(a,d);L2>.3 and _bo(B,r2,-.06,L2+.06,z+h-.06,z+h+.13,-.14,.09,PEI,'xXyYzZ',t);B.pres and B.barre(np.array((*p,z+.1)),np.array((*a,z+h+.05)),(0,0,1),.12,.06,PEI,FA.T_ACIER,False)
        r3,L3=repere(Q[i],Q[(i+1)%n]);k=luc.get(i,0)
        for j in range(k): u=(j+.5)*L3/k;v=r3.p(u,0,.02);FA.lucarne(B,(v[0],v[1]),(nn[0],nn[1]),z+.62,st=st,num=(g*7+i*5+j,3),t=t)
    _tri(B,[(*q,z+h) for q in I],'ind_vt_toit',0,(0,0,1));B.bute([np.array((*q,z+h),float) for q in I])
def chem(B,x,y,z,h=2.4,m=PIR,a=0):
    """a brick chimney with its stone cap and two pots"""
    r=sols(x,y,z,a);bx(B,r,-.62,.62,-.36,.36,0,h,m,"xXyY",0,True);B.boite(r,-.72,.72,-.46,.46,h,h+.16,PIB,"xXyYzZ");B.boite(r,-.68,.68,-.42,.42,h-.55,h-.42,PIB,"xXyYzZ");B.loin or [B.tour((*r.p(u,0,0)[:2],z+h+.16),[(.15,0),(.12,.5),(0,.5)],'ind_tuile' if 0 else PEI,8,FA.T_BRUN) for u in(-.32,.32)]
def lanterneau(B,x0,x1,y,z,st,w=1.5,h=.95):
    """a long raised light on a ridge, with its own slates"""
    r=R((0,y,z),(1,0,0),(0,0,1));_bo(B,r,x0,x1,0,h,-w/2,w/2,PEI,'xXzZ',CB);n=max(2,round((x1-x0)/1.1))
    for s in(-1,1):
        rr=R((x0 if s>0 else x1,y-s*w/2,z),(s,0,0),(0,0,1));L=x1-x0
        for i in range(n): FA.vitre(B,rr,L*i/n+.09,L*(i+1)/n-.09,.2,h-.1,.012,(int(i+z),2))
        _tri(B,[(x0-.25,y-s*(w/2+.25),z+h-.05),(x1+.25,y-s*(w/2+.25),z+h-.05),(x1+.25,y,z+h+.6),(x0-.25,y,z+h+.6)],ARD,0,(0,-s*.6,1.))
    [B.face(R((x,y,z),(0,s,0),(0,0,1)),[(-w/2,h,0),(w/2,h,0),(0,h+.55,0)],PEI,CB) for x,s in((x1,1),(x0,-1))];B.bloc(r,x0,x1,0,h+.4,-w/2,w/2)
def edicule(B,n,z,T,st,h=2.6,fl=1.9,tour=None):
    """the house of the stairs: brick, stone corners, pointed slate roof. tour: a second stage with a clock on its four sides"""
    a,b_,c,d=T;o=.12;X=b_-a-W14(a,b_)/2+o;r_=None
    for i,(p,q,t) in enumerate((((a-o,c),(b_+o,c),[(X-.65,X+.65,z,z+2.36)]),((b_+o,c),(b_+o,d+o),[]),((b_+o,d+o),(a-o,d+o),[]),((a-o,d+o),(a-o,c),[]))):
        r=mur6(B,p,q,z,z+h+.1,.14,st['mur'],ENT,trous=t);i==0 and not B.loin and [_bo(B,r,*k,-.02,.07,st['pierre'],'xXyYZ') for k in((X-.85,X-.65,z,z+2.36),(X+.65,X+.85,z,z+2.36),(X-.95,X+.95,z+2.36,z+2.56))]
    nm='entrepot_gm_'+n;B.pres and not B.moyen and nm not in BATT and batt(nm,b_-W14(a,b_)/2-.635,c-.07,z,0);R_=(a-o,b_+o,c,d+o);zc=z+h+.1
    bx(B,SOL,a-.42,b_+.42,c-.42,d+.42,zc,zc+.16,st['pierre'],'xXyYzZ',0,True)
    if tour:
        cx,cy=(a+b_)/2,(c+d)/2;w=(b_-a)/2-.05;Q=PG.rc(cx-w,cx+w,cy-w,cy+w);z1=zc+.16;FA.mansarde(B,R_,z1-.05,.8,.75,st)
        for p,q in zip(Q,Q[1:]+Q[:1]):
            r,L=repere(p,q);B.nappe(r,0,L,z1,z1+tour,st['mur'],0);B.bloc(r,0,L,z1,z1+tour,-.3,0);FA.corniche(B,r,L,z1+tour-.5,PIB,h=.6,pas=.9);B.loin or horloge(B,r,L/2,z1+tour*.55,L*.56)
            if not B.loin: [FA.chaine(B,r,x,s,z1+.8,z1+tour-.45,PIB) for x,s in((0.,1),(L,-1))];_bo(B,r,-.05,L+.05,z1+.74,z1+.9,-.02,.09,PIB)
        toit_p(B,Q,z1+tour+.1,1.2,.75,st=st,bord=.5);Q=PG.rc(cx-w+.75,cx+w-.75,cy-w+.75,cy+w-.75);toit_p(B,Q,z1+tour+1.25,3.8,w-.83,st=st,bord=.05);B.tour((cx,cy,z1+tour+5.),[(.1,0),(.16,.2),(.04,.34),(.025,1.7),(0,1.75)],PEI,8,VB)
    else: toit_p(B,PG.rc(a-o,b_+o,c,d+o),zc+.12,fl,min(b_-a,d-c)/2+o-.1,st=st,bord=.34);B.loin or B.tour(((a+b_)/2,(c+d)/2,zc+fl+.1),[(.07,0),(.12,.14),(.03,.26),(.02,.9),(0,.92)],PEI,8,VB)
def bords(B,P,z,st,sauf={},bal=False,h=1.05):
    """round a terrace: a stone rail with its small pillars, or a low brick wall with its cap"""
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);x=0.
        for a,b_ in sorted(sauf.get(i,[]))+[(L,L)]:
            a=min(a,L)
            if a-x>.2:
                if bal: FA.balustrade(B,r.a(0,0,-.2),x,a,z,h,pas=.4)
                else: _bo(B,r,x,a,z,z+h-.1,-.24,0,st['mur'],'xXzZ');_bo(B,r,x-.04,a+.04,z+h-.1,z+h,-.3,.06,st['pierre'],'xXyYzZ');B.bloc(r,x,a,z,z+h,-.24,0)
            x=max(x,b_)
def halle(B,x0,x1,y0,y1,z0,z1,h,rec,nx=4,ny=2,pied=.75):
    """green iron posts on stone feet, wooden ceiling, slate roof"""
    _bo(B,SOL,x0,x1,y0,y1,0,0,PEI,'') if 0 else None;bx(B,SOL,x0,x1,y0,y1,z1-.05,z1,'ind_planches','z');B.bloc(SOL,x0,x1,y0,y1,z1-.05,z1+.2,'xXyYzZ');X=np.linspace(x0+.55,x1-.55,nx);Y=np.linspace(y0+.6,y1-.6,ny) if ny>1 else [y0+.6]
    for i,(p,q) in enumerate(zip(*(lambda P:(P,P[1:]+P[:1]))(PG.rc(x0,x1,y0,y1)))): r,L=repere(p,q);_bo(B,r,-.04,L+.04,z1-.3,z1+.1,-.14,.05,PEI,'xXyYzZ',VB);B.pres and _bo(B,r,-.04,L+.04,z1-.12,z1-.06,.05,.07,PEI,'xXyYZ',CB)
    toit_p(B,PG.rc(x0,x1,y0,y1),z1+.06,h,rec,bord=.35)
    for x in X:
        for y in Y:
            B.tour((x,y,z0),[(.11,0),(.11,z1-z0-.2)],PEI,8,VB);B.loin or (bx(B,SOL,x-.26,x+.26,y-.26,y+.26,z0-.6,z0+pied,PIB,'xXyYZ'),B.tour((x,y,z1-.55),[(.11,0),(.19,.12),(.19,.25)],PEI,8,VB));B.bloc(SOL,x-.2,x+.2,y-.2,y+.2,z0-.5,z1-.1,'xXyY')
            if B.pres: [B.barre((x+s*.1,y,z1-1.05),(x+s*.85,y,z1-.2),(0,1,0),.07,.09,PEI,VB,False) for s in(-1,1) if x0<x+s*.8<x1]
def fac(B,p,q,z,zt,z2,mo,S,k,g=0,ext=(),cour=False):
    """one storey of one front with the kit of facades. bays: g pair of windows, G v tall row, f one, l high small one, a tall old one, c child window, b d D doors, O garage, n nothing (a bay window hangs there), m blind window"""
    n_=CUR[0];st=FAS.get(n_,S_BL);L=math.dist(p,q);n=len(mo);w=L/n;P_=BAT[n_]['P'];nb=len(BAT[n_]['Z'])-1;haut=k==nb-1;i_=next((j for j,v in enumerate(P_) if math.dist(v,p)<.02),0);O=[];X=[];lim=(z2-.78 if haut else zt)-.34
    if k==nb-1 and nb>2: st=dict(st,linteau='plat' if st['linteau']!='arc' else 'arc')
    for j,c in enumerate(mo):
        x=(j+.5)*w;D_=min(1.6,w*.42);H=[];o={'b':(x-.75,x+.75,z,z+2.35),'d':(x-.75,x+.75,z,z+2.45),'D':(x-D_,x+D_,z,z+2.8),'O':(x-w*.4,x+w*.4,z,z+3.3)}.get(c)
        if o: H=[o]
        else:
            m_,la,b0,ha={'g':(max(1,min(3,round(w/2.3))),1.12,.85,1.95 if k==0 else 1.8),'G':(max(1,round((w-.3)/1.55)),1.1,.5,2.35),'v':(max(1,round((w-.3)/1.5)),1.12,.55,2.3),'f':(1,1.12,.85,1.8),'l':(1,.9,1.5,.85),'a':(1,1.24,.9,2.05),'c':(1,1.12,.85,1.35)}.get(c,(0,0,0,0));e_=w/m_ if m_ and c=='g' else 1.5
            if m_ and c in 'Gv': e_=min(1.5,(w-.2)/m_)
            H=[(x+(a-(m_-1)/2)*e_-la/2,x+(a-(m_-1)/2)*e_+la/2,z+b0,min(z+b0+ha,lim)) for a in range(m_)]
        H=[h for h in H if not any(h[0]<e[1]+.2 and h[1]>e[0]-.2 for e in ext) and h[0]>.12 and h[1]<L-.12]
        X.append((x,c,H));O+=H
    al=sorted(O+list(ext));pr=st['pierre'];F='xXyYZ';e=((q[0]-p[0])/L,(q[1]-p[1])/L);pd=[(p[0]+e[0]*(o[0]+o[1])/2-e[1]*.5,p[1]+e[1]*(o[0]+o[1])/2+e[0]*.5) for o in al if o[2]<z+.3]
    if B.loin:
        r,_=repere(p,q);B.nappe(r,0,L,z-(1.2 if k==0 else 0),z2,st['mur'],0)
        for x,c,H in X:
            for j,h in enumerate(H): B.face(r,[(h[0],h[2],.02),(h[1],h[2],.02),(h[1],h[3],.02),(h[0],h[3],.02)],PEI,VB) if c in 'bdDO' else FA.vitre(B,r,*h,.02,(int(x*3)+j+g,k+1))
        haut and FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62);return pd
    r=mur6(B,p,q,z,zt,EP,st['mur'],DEDANS.get(n_,ENT),trous=al);FA.bandeau(B,r,L,zt-.01,dict(st),h=z2-zt+.0,s=.055);por=PORCHE.get(n_)
    if k==0:
        x0=0.;_bo(B,r,-.05,L+.05,-1.2,.0,-.05,.05,pr,'xXYZ')
        for o in sorted(o for o in al if o[2]<.3)+[(L,L)]:
            u=o[0]-(.3 if o[0]<L else 0);u-x0>.1 and (_bo(B,r,x0-(.05 if x0==0 else 0),u+(.05 if o[0]==L else 0),.0,.62,-.02,.05,pr,'xXZ'),_bo(B,r,x0-(.08 if x0==0 else 0),u+(.08 if o[0]==L else 0),.62,.69,-.02,.085,pr));x0=o[1]+.3
    if st['chaine'] and L>3.4: [FA.chaine(B,r,x,s,z+(.69 if k==0 else .02),zt-.02,pr) for x,s in((0.,1),(L,-1))]
    for j,(x,c,H) in enumerate(X):
        G=int(x*3+k*7+g*5+j)
        if c in 'gGvflac':
            s_=dict(st,linteau='arc') if c in 'ac' else st
            for a,h in enumerate(H): fen2(B,r,h,s_,(G+a*2,k+1),ouv=(G+a)%3==0 and c!='l')
            if c=='g' and G%4==1 and B.pres and H: q0,q1=r.p(H[0][0]-.1,0,-EP-.1),r.p(H[0][1]+.1,0,-EP-.1);rideau(B,q0[:2],q1[:2],z+.5,2.05,(BL_,VTENDRE,JPALE)[G%3],.45)
        elif c in 'dDb' and H:
            o=H[0];por_=por and k==0 and por==(i_,j)
            for b_ in((o[0]-.26,o[0],z,o[3]),(o[1],o[1]+.26,z,o[3]),(o[0]-.32,o[1]+.32,o[3],o[3]+.3)): _bo(B,r,*b_,-.02,.09,pr,F)
            _bo(B,r,o[0]-.42,o[1]+.42,o[3]+.3,o[3]+.4,-.02,.26,pr,F)
            if por_: porche(B,r,x,z,o[1]-o[0]+1.7,st,h=o[3]-z+.75)
            elif k==0 and n_[:4]!='aile':
                y=o[3]+.42;a,b=o[0]-.5,o[1]+.5;A=r.p      # un petit toit d'ardoise sur deux consoles
                _tri(B,[A(a,y,1.05),A(b,y,1.05),A(b-.25,y+.55,0),A(a+.25,y+.55,0)],ARD,0,r.z*.5+np.array([0,0,1.]));_bo(B,r,a,b,y-.12,y+.02,0,1.06,PEI,'xXyZ',VB);[_tri(B,[A(u,y,1.05),A(v,y+.55,0),A(u,y,0)],ARD,0,r.x*s+np.array([0,0,.3])) for u,v,s in((a,a+.25,-1),(b,b-.25,1))]
                if B.pres: [B.barre(A(u,y-.75,.08),A(u,y-.12,.85),r.x,.07,.09,PEI,VB,False) for u in(a+.1,b-.1)];FA.lanterne_mur(B,r,o[1]+.62,z+1.95);n_ not in('coeur',) and FA.coffret(B,r,o[0]-1.05 if o[0]>1.7 and not any(h[0]<o[0]-.7<h[1]+.5 for h in al if h!=o) else -99,z+1.0,haut=z+2.9) if o[0]>1.7 and not any(h[0]<o[0]-.7<h[1]+.5 for h in al if h!=o) else None
            if c in 'db' and B.pres: W_d=(o[1]-o[0])/2-.01;k_a=78 if c=='d' else 84;[feuille_v(B,R(r.p(u,z,-.16),*(lambda c_,s_:(r.x*s*c_-r.z*s_,r.y))(math.cos(math.radians(k_a)),math.sin(math.radians(k_a)))),W_d,o[3]-z-.02,VB) for u,s in((o[0]+.03,1),(o[1]-.03,-1))]
            if c=='D' and B.pres: [(B.face(r.a(0,0,-.16),[(u,z+.05),(u+.62,z+.05),(u+.62,z+2.7),(u,z+2.7)],VE),B.boite(r.a(0,0,-.16),u-.02,u+.64,z+.02,z+.12,-.03,.03,PEI,"xXyYzZ",VB),[B.boite(r.a(0,0,-.16),v-.03,v+.03,z+.02,z+2.75,-.03,.03,PEI,"xXzZ",VB) for v in(u,u+.62)]) for u in(o[0]+.03,o[1]-.65)]
            if c=='b' and k and not cour: FA.balcon_fer(B,r,o[0]-.55,o[1]+.55,z,VB,.95)
        elif c=='O' and H:
            o=H[0];_bo(B,r,o[0]-.02,o[1]+.02,o[3]-.42,o[3]+.02,-.2,.03,PEI,'xXyYzZ',VB);[_bo(B,r,u,v,z,o[3],-.03,.10,pr,F) for u,v in((o[0]-.34,o[0]),(o[1],o[1]+.34))];_bo(B,r,o[0]-.44,o[1]+.44,o[3],o[3]+.3,-.02,.14,pr,F);B.pres and [_bo(B,r,o[0],o[1],o[3]-.40+i*.1,o[3]-.34+i*.1,.03,.05,PEI,'yYZ',VB) for i in range(4)];FA.applique(B,r,x,o[3]+.42)
        elif c=='m':
            if k==0: FA.coffret(B,r,x-.5,z+1.,haut=zt-.2);FA.grille(B,r,x+.6,z+.95)
            for x in ([x] if w<3.6 else [x-w/4,x+w/4]) if k else []: h=(x-.56,x+.56,z+.85,min(z+2.6,lim));_bo(B,r,h[0]-.1,h[1]+.1,h[2]-.12,h[2],-.03,.085,pr);FA.linteau(B,r,h,st);[_bo(B,r,u,v,h[2],h[3],-.01,.03,pr,'xXZ') for u,v in((h[0]-.1,h[0]),(h[1],h[1]+.1))]
        if c=='v' and H and k==0 and n_ in STORE and j%2==STORE[n_]: FA.store(B,r,H[0][0]-.25,H[-1][1]+.25,H[0][3]+.36,VB,CB,1.15,.62)
    if haut:
        FA.corniche(B,r,L,z2-.55,st['corniche'],h=.62,pas=1.0)
        if L>6 and not ext: FA.descente(B,r,.32,.1,z2-.5,VB if st is not S_EN else RB)
    if cour:
        _bo(B,r,0,L,z-.24,z-.01,0,1.55,pr,'xXyYZ');B.bloc(r,0,L,z-.22,z-.01,0,1.55,"xXyYZ");Q=[r.p(u,0,v) for u,v in((.05,.1),(.05,1.5),(L-.05,1.5),(L-.05,.1))];garde(B,[(*q_[:2],z) for q_ in Q],1.05,VB,plinthe=False);_bo(B,r,-.03,L+.03,z-.34,z+.05,1.5,1.6,PEI,'xXyYZ',VB)
        zb=BAT[n_]['Z'][k-1]
        for u in np.linspace(.12,L-.12,n+1):       # les colonnes de la galerie, d'un etage a l'autre
            v=r.p(u,0,1.45);B.tour((v[0],v[1],zb if k>1 else -.5),[(.075,0),(.075,z-.3-(zb if k>1 else -.5))],PEI,8,VB);B.bloc(r,u-.08,u+.08,zb,z-.3,1.37,1.53,'xXzZ');B.pres and [B.barre(r.p(u+s*.05,z-1.0,1.5),r.p(u+s*.7,z-.32,1.5),r.z,.05,.07,PEI,VB,False) for s in(-1,1) if .1<u+s*.7<L-.1]
        if haut:      # le toit d'ardoise de la galerie, au-dessus du dernier etage
            y=zt-.5;_tri(B,[r.p(-.1,y,1.8),r.p(L+.1,y,1.8),r.p(L+.1,y+.62,.05),r.p(-.1,y+.62,.05)],ARD,0,r.z*.4+np.array([0,0,1.]));_bo(B,r,-.1,L+.1,y-.14,y+.03,1.68,1.83,PEI,'xXyYzZ',VB);_bo(B,r,0,L,y-.05,y-.02,.05,1.7,'ind_planches','y')
            for u in np.linspace(.12,L-.12,n+1): v=r.p(u,0,1.45);B.tour((v[0],v[1],z),[(.06,0),(.06,y-z-.05)],PEI,8,VB)
    if False:      # un peu de terre au pied du mur, plus de grosses taches
        Q=random.Random(g*7+1);x=.8+Q.random()*3
        while x<L-1.2: a=Q.uniform(1.4,2.2);all(x+a*.4<o[0] or x-a*.4>o[1] or o[2]>.8 for o in al) and sg(B,r,'bas',x,z+.3,a,Q.uniform(.4,.55),.055);x+=a*Q.uniform(3.,5.)
    return pd
def reste(P,Q):
    """on each side of P, the part that the outline Q already covers"""
    s={}
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);U=[u for v in Q for u,d in[((np.array([*v,0.])-r.p(0,0,0))@r.x,abs((np.array([*v,0.])-r.p(0,0,0))@r.z))] if d<.02 and -.02<u<L+.02]
        if len(U)>1 and max(U)-min(U)>.05: s[i]=[(min(U)-.0,max(U))]
    return s
# ---------- les formes de la gare ----------
RC=PG.rc
def verriere(B,l,f,z,y0,y1,n,t,clair=(1,),axe='y',bute=True):
    """a vault of glass and green tin with standing seams, boards underneath"""
    P=arc_(l,f,n);q=(lambda a,y,h:(a,y,h)) if axe=='y' else (lambda a,y,h:(y,a,h))
    for i,((a,h),(b_,k)) in enumerate(zip(P,P[1:])):
        v=i%3 in clair;N=q(-(k-h),0,b_-a);Q_=[q(a,y0,z+h),q(b_,y0,z+k),q(b_,y1,z+k),q(a,y1,z+h)];N_=np.array(N,float)/np.linalg.norm(N);quad(B,Q_,tuple(N_),VE if v else PEI,0 if v else VB,bute=bute);quad(B,[tuple(np.array(p,float)-N_*.03) for p in Q_],tuple(-N_),VE if v else PEI,0 if v else CB)
        if B.pres:
            m=max(2,round((y1-y0)/(1.3 if v else .65)))
            for j in range(m+1): y=y0+.02+(y1-y0-.04)*j/m;B.barre(q(a,y,z+h+.03),q(b_,y,z+k+.03),N,.03 if not v else .05,.07,PEI,VB,False)
    return P
def lampe(B,p,d=.3,port=7.):
    """a hanging lantern, p: where it hangs"""
    if B.pres: x,y,z=p;B.tube([(x,y,z),(x,y,z-d)],.014,PEI,5,FA.T_NOIR);B.tour((x,y,z-d-.42),[(0,0),(.12,0),(.18,.32),(.06,.42),(0,.42)],'ind_lampe',6);B.lampes.append((x,y,z-d-.5,(1.7,1.2,.7),port,False))
def marquise(B,r,x0,x1,y,prof=2.6,pend=True):
    """a canopy of green iron and glass: scrolls, tie rods, pointed valance, lanterns"""
    ya=y+prof*.17;A=lambda u,v,w:tuple(r.p(u,v,w));feuille(B,[A(x0,y+.05,prof),A(x1,y+.05,prof),A(x1,ya,.04),A(x0,ya,.04)],tuple(np.array(r.z)*.17+np.array([0,0,1.])),VE,0,True,VE)
    _bo(B,r,x0-.06,x1+.06,y-.16,y+.08,prof-.06,prof+.06,PEI,'xXyYzZ',VB);_bo(B,r,x0-.03,x1+.03,ya-.12,ya+.1,-.01,.1,PEI,'xXyYZ',VB)
    if B.loin: return
    n=max(2,round((x1-x0)/2.2))
    for k in range(n+1):
        x=x0+(x1-x0)*k/n;B.barre(A(x,y,prof),A(x,ya-.03,.05),(0,0,1),.06,.11,PEI,VB,False)
        if B.pres: B.tube([A(x,y-1.05,.04),A(x,y-.62,prof*.12),A(x,y-.24,prof*.34),A(x,y-.04,prof*.7)],.032,PEI,5,VB);B.tube([A(x,y-1.05,.05),A(x,ya-.1,.05)],.035,PEI,5,VB)
        if pend and k%2==0: B.tube([A(x,ya+1.35,.02),A(x,y+.1,prof*.86)],.014,PEI,4,FA.T_NOIR)
        if k<n and k%2==(n//2)%2: lampe(B,A(x+(x1-x0)/n/2,y-.02,prof*.55),.18)
    if B.pres:
        for j in range(1,n*2): B.barre(A(x0+(x1-x0)*j/n/2,y+.03,prof),A(x0+(x1-x0)*j/n/2,ya,.05),(0,0,1),.03,.05,PEI,VB,False) if j%2 else None
        m=round((x1-x0)/.36);z=prof+.065
        for j in range(m): a,b_=x0+(x1-x0)*j/m,x0+(x1-x0)*(j+1)/m;Q=[(a,y-.34,z),((a+b_)/2,y-.45,z),(b_,y-.34,z),(b_,y-.12,z),(a,y-.12,z)];B.face(r,Q,PEI,(VB,CB)[j%2]);B.face(r,[(u,v,z-.012) for u,v,_ in Q[::-1]],PEI,(VB,CB)[j%2])
def epi(B,x,y,z,h=1.):
    B.loin or B.tour((x,y,z),[(.1,0),(.15,.12*h),(.05,.26*h),(.09,.36*h),(.025,.46*h),(.02,h),(0,h+.02)],PEI,8,VB)
def crete(B,p,q,z):
    """iron lace along a ridge"""
    if not B.pres: return
    L=math.dist(p,q);n=max(2,round(L/.45));B.barre((*p,z+.04),(*q,z+.04),(0,0,1),.05,.05,PEI,VB);[B.tour((p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,z+.05),[(.02,0),(.05,.12),(.015,.2),(0,.34)],PEI,5,VB) for i in range(n+1)]
def toit_m(B,Q,z,st,luc={},g=0,h=2.7,rec=1.2,h2=1.35,bord=.42):
    """a French roof: a steep slope with dormers, then a gentle one up to a ridge with iron lace"""
    toit_p(B,Q,z,h,rec,luc,st,g,bord);I=offset(Q,-rec);xs,ys=[p[0] for p in I],[p[1] for p in I];dx,dy=max(xs)-min(xs),max(ys)-min(ys);w=min(dx,dy)/2-.12;toit_p(B,I,z+h+.02,h2,w,{},st,g,.1);k=offset(I,-w);X=sorted({round(p[0],2) for p in k});Y=sorted({round(p[1],2) for p in k});zz=z+h+h2+.05
    a,b_=((X[0],(Y[0]+Y[-1])/2),(X[-1],(Y[0]+Y[-1])/2)) if dx>dy else (((X[0]+X[-1])/2,Y[0]),((X[0]+X[-1])/2,Y[-1]));crete(B,a,b_,zz);epi(B,*a,zz,1.3);epi(B,*b_,zz,1.3)
def terrasse(B,P,z,st,couverts,gap={}):
    """stone rail wherever no roof stands on the edge"""
    s={k:list(v) for k,v in gap.items()}
    for Q in couverts: [s.setdefault(k,[]).extend(v) for k,v in reste(P,Q).items()]
    bords(B,P,z,st,s,True)
def pavillon(B,z,R_,T,st,cote,h=3.1,fl=3.9,luc=1,yp=None):
    """a corner pavilion: one more storey in brick and stone round the stairs, arched windows, steep slate roof. cote: 'E' or 'W', the side of its door to the terrace"""
    x0,x1,y0,y1=R_;Q=RC(x0,x1,y0,y1);z1=z+h;yp=T[2]-1.15 if yp is None else yp
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);por='SENW'[i]==cote;n=max(1,round(L/2.9));O=[(L*(j+.5)/n-.6,L*(j+.5)/n+.6,z+.8,z+2.35) for j in range(n)];D=[]
        if por: u=abs(yp-p[1]);D=[(u-.72,u+.72,z,z+2.35)];O=[o for o in O if o[0]-.3>D[0][1] or o[1]+.3<D[0][0]]
        r=mur6(B,p,q,z,z1,EP,st['mur'],ENT,trous=sorted(O+D))
        for j,o in enumerate(O): (fen2(B,r,o,st,(j+i*3,4),(i+j)%2==0) if not B.loin else FA.vitre(B,r,*o,.02,(j,4)))
        if not B.loin: [_bo(B,r,*k,-.02,.08,PIB) for d in D for k in((d[0]-.22,d[0],z,d[3]),(d[1],d[1]+.22,z,d[3]),(d[0]-.3,d[1]+.3,d[3],d[3]+.24))];_bo(B,r,-.06,L+.06,z-.02,z+.18,-.02,.1,PIB) if not D else None;[FA.chaine(B,r,x,s,z+.2,z1-.5,PIB) for x,s in((0.,1),(L,-1))];D and FA.lanterne_mur(B,r,D[0][1]+.55,z+1.95)
        FA.corniche(B,r,L,z1-.55,PIB,h=.75,pas=.8)
    bx(B,SOL,x0+.1,x1-.1,y0+.1,y1-.1,z1-.05,z1,PLF,'z');B.bloc(SOL,x0,x1,y0,y1,z1-.05,z1+.15,'xXyYzZ');toit_m(B,Q,z1+.14,st,{i:luc for i in range(4)},int(z),fl,1.35,1.6,.5)
    chem(B,x0+1.7 if cote=='E' else x1-1.7,(y0+y1)/2,z1+2.6,3.3);garde(B,[(T[0],T[2]+1.2,z),(T[0],T[3],z),(T[1],T[3],z),(T[1],T[2],z)],1.05,VERT,plinthe=False)
    if B.pres: lampe(B,((x0+x1)/2,(T[2]+y0)/2,z1-.05),.35);cartons(B,x0+1.1 if cote=='E' else x1-1.1,y1-1.1,z,15,0)
def frise(B,r,L,y0,y1,st):
    """the band under the eaves: brick panels between stone posts, set forward so that it takes the light"""
    Y_=np.linspace(y0,y1-.12,3);n=max(2,round(L/1.7))
    for j in range(n):
        for a,b_ in zip(Y_,Y_[1:]): B.face(r,[(L*j/n,a,.035),(L*(j+1)/n,a,.035),(L*(j+1)/n,b_,.035),(L*j/n,b_,.035)],PEI,CB)
    B.loin or [_bo(B,r,max(0,L*j/n-.13),min(L,L*j/n+.13),y0,y1-.1,.0,.09,st['pierre'],'xXZ') for j in range(n+1)]
def oculus(B,r,x,y,d=.8):
    """a round vent: stone ring, green slats"""
    if B.loin: return
    n=16 if B.pres else 8;W=[2*math.pi*i/n for i in range(n)];c=lambda k,z:[(x+k*d/2*math.cos(w),y+k*d/2*math.sin(w),z) for w in W];O,I,J=c(1.36,.09),c(1.,.09),c(1.36,.0);K=c(1.02,.03)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIB);B.face(r,[O[i],J[i],J[j],O[j]],PIB);B.face(r,[K[i],K[j],(x,y,.03)],PEI,VB)
    B.pres and [_bo(B,r,x-math.sqrt(max(.01,d*d/4-v*v))+.02,x+math.sqrt(max(.01,d*d/4-v*v))-.02,y+v-.012,y+v+.03,.03,.07,PEI,'yYZ',VB) for v in np.arange(-d/2+.08,d/2-.05,.1)]
def lucarne_c(B,x,s,yy,H,m,st,num,w=1.05,h=1.1):
    """a dormer that stops at the slates: nothing of it shows in the attic"""
    r=R((x,s*yy,0.),(-s,0,0),(0,0,1));z0=H(yy);q=w/2+.18;zs=z0+.28;zt=zs+h+.1;f=zt+.6;o=q+.14;ze=zt-.08;A=lambda u,v,d:r.p(u,v,-d);dep=lambda v:(v-z0)/m
    if not B.loin: [_bo(B,r,a,b_,z0-.02,zt,-.1,0,PEI,'xXZ',CB) for a,b_ in((-q,-w/2),(w/2,q))];_bo(B,r,-q,q,z0-.06,zs,-.03,.05,PEI,'xXYZ',CB);_bo(B,r,-w/2,w/2,zs+h,zt,-.1,0,PEI,'yZ',CB)
    FA.fenetre(B,r,(-w/2,w/2,zs,zs+h),dict(st,linteau=''),num,ep=.1);B.face(r,[(-q,zt,0),(q,zt,0),(0,f-.06,0)],PEI,CB)
    for g in(-1,1): _tri(B,[A(g*q,z0,0),A(g*q,zt,0),A(g*q,zt,dep(zt))],ARD,0,np.array(r.x)*g);_tri(B,[A(g*o,ze,-.16),A(0,f,-.16),A(0,f,dep(f)),A(g*o,ze,dep(ze))],ARD,0,np.array(r.x)*g*.6+np.array([0,0,1.]));B.pres and B.barre(A(g*o,ze-.02,-.14),A(0,f-.02,-.14),r.z,.05,.13,PEI,CB,False)
_mur_m0=mur_m
def lambris(B,r,x0,x1,z,h,d,s):
    """green panelling with its cream cap, on the front (s=1) or the back (s=-1) of a wall"""
    if x1-x0<.12: return
    a,b_=(d,d+.03) if s>0 else (d-.03,d);f='Z' if s>0 else 'z';_bo(B,r,x0,x1,z,z+h,a,b_,PEI,'xXY'+f,VB);_bo(B,r,x0,x1,z+h,z+h+.06,*((d,d+.05) if s>0 else (d-.05,d)),PEI,'xXyY'+f,CB)
    if B.pres:
        n=max(1,round((x1-x0)/.8));c,e=(d+.03,d+.045) if s>0 else (d-.045,d-.03)
        for i in range(n): u,v=x0+(x1-x0)*i/n+.07,x0+(x1-x0)*(i+1)/n-.07;v-u>.15 and h>.5 and _bo(B,r,u,v,z+.16,z+h-.09,c,e,PEI,'xXyY'+f,VB)
def mur_m(B,p,q,z0,z1,m,T=(),ep=.2,g=0,mi=None,lint=True):
    """an inner wall with its panelling and its green door frames"""
    _mur_m0(B,p,q,z0,z1,m,T,ep,g,mi,lint)
    if B.loin: return
    r,L=repere(p,q);x=0.
    for o in sorted(o for o in T if o[2]<z0+.3)+[(L,L,0,0)]: [lambris(B,r,x,min(L,o[0]-.09),z0,.92,0. if s>0 else -ep,s) for s in(1,-1)];x=o[1]+.09
    for o in T: [_bo(B,r,*k,-ep-.03,.03,PEI,'xXyYzZ',VB) for k in((o[0]-.09,o[0],o[2],o[3]),(o[1],o[1]+.09,o[2],o[3]),(o[0]-.09,o[1]+.09,o[3],o[3]+.1))]
def porte_p(B,r,o,g=1):
    """the stone frame of a plain door, and its lantern"""
    if B.loin: return
    [_bo(B,r,*k,-.02,.1,PIB) for k in((o[0]-.24,o[0],o[2],o[3]),(o[1],o[1]+.24,o[2],o[3]),(o[0]-.32,o[1]+.32,o[3],o[3]+.28))];g and FA.lanterne_mur(B,r,o[1]+.55,o[2]+1.95)
def comble(B,n,z,P,T,st,genou=1.2,h=3.5,luc=1,lant=False,che=None):
    """a real attic under a gable roof: brick gables with a window, knee walls, dormers, green barge boards. The stairs arrive inside"""
    x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P);Y=(y1-y0)/2;g=z+genou;m=h/Y;H=lambda y:g+h-m*abs(y);o=.45;w=.62;yb,yt=z+.95,z+2.55
    for s,x in((-1,x0),(1,x1)):
        r,L=repere((x,s*y0) if s>0 else (x,y1),(x,s*y1) if s>0 else (x,y0));u=lambda a:a+Y      # a : -Y..Y le long du mur
        pcs=[[(-Y,z),(-w,z),(-w,H(w)),(-Y,g)],[(w,z),(Y,z),(Y,g),(w,H(w))],[(-w,z),(w,z),(w,yb),(-w,yb)],[(-w,yt),(w,yt),(w,H(w)),(0,H(0)),(-w,H(w))]]
        for Q in pcs: B.face(r,[(u(a),v,0) for a,v in Q],st['mur']);B.face(r,[(u(a),v,-EP) for a,v in Q[::-1]],ENT);B.bute([np.array(r.p(u(a),v,0)) for a,v in Q]);B.bute([np.array(r.p(u(a),v,-EP)) for a,v in Q])
        q=(u(-w),u(w),yb,yt)
        if B.loin: FA.vitre(B,r,*q,.02,(2,3))
        else: B.tableau(r,*q,EP,st['mur'],0,True);fen2(B,r,q,st,(3,3),s>0);[_bo(B,r,a,b_,yb,yt,-.01,.05,st['pierre'],'xXZ') for a,b_ in((q[0]-.16,q[0]),(q[1],q[1]+.16))]
        for e in(-1,1): B.barre(r.p(u(e*(Y+o)),H(Y+o)-.02,.42),r.p(u(0),H(0)-.02,.42),r.z,.26,.07,PEI,VB);B.loin or [B.barre(r.p(u(e*a),H(a)-.55,.02),r.p(u(e*a),H(a)-.12,.42),r.x,.07,.09,PEI,VB,False) for a in(Y-.3,Y*.5)]
        B.loin or (_bo(B,r,0,L,z-.12,z+.1,-.02,.09,st['pierre'],'xXyYZ'),epi(B,*r.p(u(0),0,.42)[:2],H(0)+.05,1.1))
    for i,(p,q) in(((0,((x0,y0),(x1,y0)))),(1,((x1,y1),(x0,y1)))):
        r=mur6(B,p,q,z,g,EP,st['mur'],ENT,trous=[]);L=x1-x0;_bo(B,r,-.05,L+.05,z-.12,z+.1,-.02,.09,st['pierre'],'xXyYZ') if not B.loin else None;s=-1 if i==0 else 1;frise(B,r,L,z+.12,g-.02,st);A=lambda x,y,d=0.:(x,s*y,H(y)+d)
        _tri(B,[A(x0-.45,Y+o),A(x1+.45,Y+o),A(x1+.45,0),A(x0-.45,0)],ARD,0,(0,s*m,1.));B.bute([np.array(v,float) for v in(A(x0-.45,Y+o),A(x1+.45,Y+o),A(x1+.45,0),A(x0-.45,0))]);_tri(B,[A(x0-.45,Y+o,-.16),A(x1+.45,Y+o,-.16),A(x1+.45,0,-.16),A(x0-.45,0,-.16)],PLF,0,(0,-s*m,-1.))
        B.barre(A(x0-.45,Y+o+.05,-.03),A(x1+.45,Y+o+.05,-.03),(0,0,1),.16,.14,PEI,VB);nl=luc if isinstance(luc,int) else luc[i]
        for j in range(nl): x=x0+L*(j+.5)/nl;lucarne_c(B,x,s,Y-.3,H,m,st,(j*3+i,3))
    crete(B,(x0-.4,0),(x1+.4,0),H(0));che and chem(B,che[0],che[1],z,H(che[1])-z+1.5)
    if lant:      # un lanternon vitre sur le faitage
        c=(x0+x1)/2;Q=RC(c-.8,c+.8,-.8,.8);zz=H(.8)-.1
        for p,q in zip(Q,Q[1:]+Q[:1]): r,L=repere(p,q);_bo(B,r,0,L,zz,zz+1.75,-.05,0,PEI,'Z',CB);FA.vitre(B,r,.15,L-.15,zz+.75,zz+1.6,.012,(1,3));B.loin or _bo(B,r,-.05,L+.05,zz+1.7,zz+1.85,-.02,.08,PEI,'xXyYZ',VB)
        toit_p(B,Q,zz+1.8,1.5,.72,{},st,0,.3);epi(B,c,0,zz+3.3,1.2)
    garde(B,[(T[0],T[2]+1.2,z),(T[0],T[3],z),(T[1],T[3],z),(T[1],T[2],z)],1.05,VERT,plinthe=False)
    if B.pres: [lampe(B,(x,0,H(0)-.2),.5) for x in((x0+x1)/2-1.5,)];cartons(B,x0+1.6,1.4,z,20,0);x1-T[1]>3 and cartons(B,x1-1.5,-1.2,z,70,0)
def sheds(B,x0,x1,y0,y1,z,n,st,h=2.6):
    """a saw-tooth roof: glass standing on one side, green tin on the other"""
    d=(x1-x0)/n
    for k in range(n):
        a,b_=x0+k*d,x0+(k+1)*d;lo,hi=z+.5,z+h
        for s,y in((-1,y0),(1,y1)): r,L=repere((a,y),(b_,y)) if s<0 else repere((b_,y),(a,y));Q=[(0,z,0),(d,z,0),(d,lo,0),(0,hi,0)] if s<0 else [(0,z,0),(d,z,0),(d,hi,0),(0,lo,0)];B.face(r,Q,st['mur']);B.bute([np.array(r.p(*q)) for q in Q]);t=[Q[3],Q[2]];B.loin or (B.barre(r.p(t[0][0],t[0][1]+.02,.02),r.p(t[1][0],t[1][1]+.02,.02),r.z,.2,.3,PIB),_bo(B,r,-.02,d+.02,z-.1,z+.12,-.02,.1,PIB))
        r,L=repere((a,y1),(a,y0));_bo(B,r,0,L,z,lo,-.2,0,st['mur'],'Z');_bo(B,r,0,L,hi-.12,hi+.06,-.1,.12,PEI,'xXyYzZ',VB);B.bloc(r,0,L,z,hi,-.1,0);m=max(3,round(L/1.1))
        for j in range(m): FA.vitre(B,r,L*j/m+.05,L*(j+1)/m-.05,lo+.05,hi-.14,-.02,(j+k*3,3));B.loin or _bo(B,r,L*j/m-.05,L*j/m+.05,lo,hi-.1,-.06,.05,PEI,'xXZ',VB)
        B.loin or [_bo(B,r,0,L,v,v+.07,-.05,.06,PEI,'yYZ',VB) for v in(lo,(lo+hi)/2)];Q=[(a-.12,y0,hi+.04),(b_,y0,lo+.02),(b_,y1,lo+.02),(a-.12,y1,hi+.04)];_tri(B,Q,PEI,VB,(1.,0,1.6));B.bute([np.array(q,float) for q in Q])
        if B.pres: [B.barre((a-.1,y,hi+.07),(b_,y,lo+.05),(0,0,1),.035,.06,PEI,VB,False) for y in np.arange(y0+.4,y1,.75)]
# ---------- le toit de chaque batiment ----------
def toit_aile(B,n,z,P,T,st):
    if n=='aile_o': pv,rq,c,l=(-14.,-6.,-6.,6.),(-1.6,14.,-6.,6.),'E',{0:4,2:4}
    else: k=13-26/3;pv,rq,c,l=(k,13.,-6.,6.),(-13.,.2,-6.,6.),'W',{0:3,2:3}
    pavillon(B,z,pv,T,st,c);toit_m(B,RC(*rq),z,st,l,3);terrasse(B,P,z,st,[RC(*pv),RC(*rq)]);chem(B,(rq[0]+rq[1])/2+2.,0.,z+3.4,2.2);pots(B,(-5. if n=='aile_o' else 3.3),4.6,z,1,1.2,90,1.4)
def toit_chem(B,n,z,P,T,st):
    Q=[RC(-12,-5.8,-5.5,5.5),RC(.2,12,-5.5,5.5)];toit_m(B,Q[0],z,st,{0:1,2:1,3:3},1);toit_m(B,Q[1],z,st,{2:3,1:2},2);terrasse(B,P,z,st,Q);edicule(B,n,z,T,st,fl=2.6);r,_=repere(P[0],P[1]);fronton(B,r,15.2,21.,z+.06,2.2,st,2.,.95);FA.vitre(B,r,17.6,18.6,z+.75,z+1.95,.03,(4,4));B.loin or [_bo(B,r,*q,-.01,.08,PIB) for q in((17.45,17.6,z+.7,z+2.),(18.6,18.75,z+.7,z+2.),(17.4,18.8,z+1.95,z+2.15),(17.35,18.85,z+.58,z+.75))];chem(B,-8.9,1.2,z+2.9,2.6);chem(B,6.1,1.2,z+2.9,2.6)
    r2,_=repere(P[0],P[1]);FA.oriel(B,r2,18.,BAT[n]['Z'],1,4,dict(st,bois=VB),w=2.9,d=.85,num=5,t=VB)
def toit_tri(B,n,z,P,T,st):
    Q=RC(-6,6,-9,.4);toit_m(B,Q,z,st,{1:2,3:2},4);terrasse(B,P,z,st,[Q]);edicule(B,n,z,T,st,fl=3.);r,_=repere(P[0],P[1]);fronton(B,r,3.2,8.8,z+.06,2.1,st,2.2,1.3,None);horloge(B,r,6.,z+1.6,1.7,.06);chem(B,3.,-4.2,z+3.2,2.4)
def toit_atel(B,n,z,P,T,st): sheds(B,-11.,3.4,-5.5,5.5,z,4,st);terrasse(B,P,z,dict(st),[RC(-11.,3.4,-5.5,5.5)]);edicule(B,n,z,T,st,fl=2.2);chem(B,9.6,3.9,z,4.2)
_cb=lambda **k:lambda B,n,z,P,T,st:comble(B,n,z,P,T,st,**k)
TOITS=dict(aile_o=toit_aile,aile_e=toit_aile,cheminots=toit_chem,tri=toit_tri,atelier=toit_atel,maison=_cb(genou=1.3,h=3.7,luc=(1,2),che=(-2.6,1.2)),lampes=_cb(genou=1.2,h=3.6,luc=1,lant=True),cantine=_cb(genou=1.2,h=3.9,luc=(3,2),che=(-5.4,1.3)),consigne=_cb(genou=1.2,h=3.4,luc=(2,1),che=(-3.4,1.2)));COMB=('maison','lampes','cantine','consigne')
ST['cheminots']['mot']=['fbffnf','fff','ffffff','fff'];MARQ=dict(aile_o=[(2,.5,19.4,2.4),(0,.6,27.4,1.15)],aile_e=[(2,9.2,17.,2.4),(0,.6,25.4,1.15)],consigne=[],tri=[(3,3.,15.,1.6)])
def immeuble(n):
    S=ST[n];Z=BAT[n]['Z'];nb=len(Z)-1;P=[tuple(map(float,p)) for p in BAT[n]['P']]
    def f(B):
        CUR[0]=n;st=FAS[n];xc,ys=S['esc'];T=(xc-1.6,xc+1.6,ys,ys+4.45);sec=S.get('sec');g0=sum(map(ord,n));dalle_poly(B,P,0.,1.2,(),S['sol'],BB,2.6);n.startswith('aile') or trottoir(B,P)
        for k in range(1,nb): dalle_poly(B,P,Z[k],EP,[T],PQ_,PLF,2.6)
        if n=='aile_o': dalle_poly(B,RC(-14,-6,-6,6),Z[nb],EP,[T],PQ_,PLF,2.6);dalle_poly(B,RC(-6,14,-6,6),Z[nb],EP,[],DL,PLF,2.6)
        elif n=='aile_e': k=13-26/3;dalle_poly(B,RC(k,13,-6,6),Z[nb],EP,[T],PQ_,PLF,2.6);dalle_poly(B,RC(-13,k,-6,6),Z[nb],EP,[],DL,PLF,2.6)
        else: dalle_poly(B,P,Z[nb],EP,[T],PQ_ if n in COMB else DL,PLF,2.6)
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP;pd=[]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                L=math.dist(p,q);mo=(RDCF[n][i] if k==0 else S['mot'][i]).replace('q','v');ext=[]
                if k: mo=''.join('b' if c!='n' and S['balc'](k,i,j,len(mo)) else c for j,c in enumerate(mo))
                if sec and i==sec[0] and k: s=1 if (k-1)%2==0 else -1;c=sec[1]-s*3.2;ext=[(c-.62,c+.62,z,z+2.25)]
                pd+=fac(B,p,q,z,zt,Z[k+1],mo,S,k,g0+i,ext) or []
                if not B.loin:      # le lambris vert au bas des murs de facade, dedans
                    w=L/len(mo);E=sorted([((j+.5)*w-d,(j+.5)*w+d) for j,c in enumerate(mo) for d in[{'d':.78,'b':.78,'D':min(1.6,w*.42)+.03}.get(c,0)] if d]+[e[:2] for e in ext]);r_=repere(p,q)[0];x=EP
                    for a,b_ in E+[(L-EP,L)]: lambris(B,r_,x,a,z,.40 if any(c in 'vG' for c in mo) else .72,-EP,-1);x=max(x,b_)
            volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,Z[k+1]-z,1.45,BB)
            for x_,s in((T[0],-1),(T[1],1)):
                if k==0 or (k+s)%3: a_,b_=((x_-.07,T[2]+.1),(x_-.07,T[3])) if s<0 else ((x_+.07,T[3]),(x_+.07,T[2]+.1));mur_m(B,b_,a_,z,zt,(OCB,ENT)[k%2],[],.14,k,lint=False)
                elif k: garde(B,[(x_,T[2],z),(x_,T[3],z)],1.05,VERT,plinthe=False)
            salles(B,n,k,P,z,zt,T,pd,g0%17+k*2,S);B.pres and k%2==0 and B.lampes.append((xc,ys-.8,zt-.3,(1.8,1.6,1.3),7.,False))
        TOITS[n](B,n,Z[nb],P,T,st)
        for i,a,b_,d in MARQ.get(n,()): marquise(B,repere(P[i],P[(i+1)%4])[0],a,b_,3.22,d,pend=d>2)
        if n.startswith('aile') and not B.loin:      # le pavillon se lit du sol au toit : deux chaines de pierre
            for i,u in(((0,8.),(2,20.)) if n=='aile_o' else ((0,26-26/3),(2,26/3))): r,_=repere(P[i],P[(i+1)%4]);_bo(B,r,u-.24,u+.24,-.0,Z[nb],-.02,.12,PIB,'xXZ');_bo(B,r,u-.3,u+.3,-1.2,.7,-.02,.17,PIB)
        B.dedans.append((min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P),-.1,Z[nb]+(2. if n in COMB else -.3)))
        if n=='aile_o': B.dedans.append((-14,-6,-6,6,Z[nb]-.4,Z[nb]+3.))
        if n=='aile_e': B.dedans.append((13-26/3,-6,13,6,Z[nb]-.4,Z[nb]+3.))
        if sec: p,q=P[sec[0]],P[(sec[0]+1)%4];r,L=repere(p,q);o=r.p(sec[1],0,0);a=math.degrees(math.atan2(-r.x[0],r.x[1]))-90;pose(B,lambda b_:tour_esc(b_,list(Z)[:-1],.03,5.,1.3,VERT),o[0],o[1],0.,a)
    return f
SX=dict(cantine=.72)
def imm(n):
    g=immeuble(n)
    def f(B):
        g(B);P=BAT[n]['P'];z=BAT[n]['Z'][1]
        for i,k,w in SIGNE.get(n,()): r,L=repere(P[i],P[(i+1)%4]);plaque(B,r,k,L*SX.get(n,.5),z+.1,w*.86,VERT,.08)
    return f
# ---------- le grand hall : les deux facades ----------
def front_hall(B,_r,L,i,H,X,Y):
    """three doors under a canopy, three arched windows, stone pilasters, the glass half-moon of the vault, and in front of it a stone gable with the great clock"""
    st=S_GA;P=RC(-X,X,-Y,Y);C=[L/2+s*5.4 for s in(-1,0,1)];D=[(c-1.25,c+1.25,0,2.9) for c in C];F=[(c-1.15,c+1.15,4.75,7.15) for c in C];r=mur6(B,P[i],P[(i+1)%4],0,H,.4,PIR,ENT,trous=sorted(D+F));b=lambda x0,x1,y0,y1,z0,z1,f='xXyYZ',m=PIB,t=0:_bo(B,r,x0,x1,y0,y1,z0,z1,m,f,t);A=lambda *v:tuple(r.p(*v))
    b(0,L,-1.3,.0,-.05,.07,'xXYZ');x=0.
    for d in D+[(L+.28,0)]: b(x,d[0]-.28,0,.68,-.02,.08);x=d[1]+.28
    for u in(.5,L/2-2.7,L/2+2.7,L-.5): b(u-.4,u+.4,0,H-.4,0,.24,'xXZ');b(u-.5,u+.5,0,.8,0,.33);b(u-.5,u+.5,H-.85,H-.5,0,.34)
    for k,(c,d,f) in enumerate(zip(C,D,F)):
        if B.loin: b(c-1.25,c+1.25,0,2.9,.0,.02,'Z',PEI,VB);FA.vitre(B,r,*f,.02,(k,2));continue
        b(c-1.52,c-1.25,0,3.2,-.02,.13);b(c+1.25,c+1.52,0,3.2,-.02,.13);b(c-1.62,c+1.62,2.9,3.2,-.02,.17);B.face(r,[(c-1.25,2.3,-.2),(c+1.25,2.3,-.2),(c+1.25,2.9,-.2),(c-1.25,2.9,-.2)],VE);b(c-1.25,c+1.25,2.24,2.33,-.26,-.14,'yYzZ',PEI,VB)
        for u,s in((c-1.22,1),(c+1.22,-1)): c_,s_=math.cos(math.radians(80)),math.sin(math.radians(80));feuille_v(B,R(r.p(u,0,-.2),r.x*s*c_-r.z*s_,r.y),1.16,2.22,VB)
        fen2(B,r,f,dict(st,linteau='',carreaux=4),(k*2,2),False);b(c-1.42,c-1.15,4.6,7.3,-.02,.1);b(c+1.15,c+1.42,4.6,7.3,-.02,.1);b(c-1.5,c+1.5,4.5,4.72,-.02,.2);b(c-1.42,c+1.42,7.15,7.3,-.02,.1);W=arc_(1.2,.62,8)
        for (a,h),(a2,h2) in zip(W,W[1:]): B.face(r,[(c+a,7.3,.03),(c+a2,7.3,.03),(c+a2,7.3+h2,.03),(c+a,7.3+h,.03)],PEI,VB);B.barre(A(c+a*1.09,7.3+h+.09,.06),A(c+a2*1.09,7.3+h2+.09,.06),r.z,.24,.16,PIB)
        B.pres and [B.barre(A(c,7.32,.05),A(c+u,7.3+v,.05),r.z,.04,.04,PEI,CB,False) for u,v in W[1:-1:2]];b(c-.14,c+.14,7.78,8.2,0,.2)
    b(0,L,3.5,4.25,0,.15,'yYZ');sn(B,r,'gare',L/2,3.88,5.2,.65,.165);FA.corniche(B,r,L,H-.5,PIB,h=.8);W=arc_(X,4.2,14 if B.pres else 7);h0=H+.25
    for (a,h),(a2,h2) in zip(W,W[1:]):
        for s in(1,-1): Q=[A(L/2+a,h0,-.2),A(L/2+a2,h0,-.2),A(L/2+a2,max(h0,H+h2),-.2),A(L/2+a,max(h0,H+h),-.2)];quad(B,Q,tuple(np.array(r.z)*s),VE,bute=s>0)
        B.barre(A(L/2+a,H+h+.12,-.02),A(L/2+a2,H+h2+.12,-.02),r.z,.62,.5,PIB);B.loin or B.barre(A(L/2+a*1.035,H+h+.46,.02),A(L/2+a2*1.035,H+h2+.46,.02),r.z,.12,.66,PEI,VB)
    B.pres and ([B.barre(A(L/2+a,h0,-.16),A(L/2+a,H+h,-.16),r.z,.08,.1,PEI,VB) for a,h in W[1:-1]],B.barre(A(L/2-7.2,H+1.7,-.16),A(L/2+7.2,H+1.7,-.16),r.z,.08,.1,PEI,VB))
    c=L/2;rf=r.a(0,0,.34);fronton(B,rf,c-2.9,c+2.9,H+.3,1.75,st,.8,3.3);b(c-2.9,c+2.9,H+.3,H+.75,.3,.46);b(c-1.62,c+1.62,H+.8,H+3.45,.3,.42);horloge(B,r,c,H+2.12,2.35,.42);sn(B,R(r.p(c,H+2.12,-.5),-r.x,r.y),'horloge',0,0,2.2,None,.02);epi(B,*r.p(c,0,.2)[:2],H+5.55,1.5)
    for u in(.5,L-.5): b(u-.5,u+.5,H+.3,H+1.2,-.6,.3,'xXyYzZ');B.tour(A(u,H+1.2,-.15),[(.14,0),(.3,.12),(.4,.5),(.24,.85),(.08,.98),(.12,1.1),(0,1.3)],PIB,10 if B.pres else 6)
    marquise(B,r,1.05,L-1.05,3.3,3.2 if i==2 else 1.15,pend=i==2)
    if B.pres: [FA.lanterne_mur(B,r.a(0,0,.24),u,2.35) for u in(.5,L/2-2.7,L/2+2.7,L-.5)]
def coiffe(B,r,w,z,i):
    """one side of the pointed slate cap of the clock tower, with its dormer"""
    a,b_,t=r.p(-.6,z+3.95,.6),r.p(w+.6,z+3.95,.6),np.array([0,0,z+10.4]);_tri(B,[a,b_,t],ARD,0,np.array(r.z)+np.array([0,0,.5]));B.bute([np.array(a),np.array(b_),t]);B.loin or B.barre(np.array(a)+[0,0,.03],t,(0,0,1),.16,.08,PEI,VB);v=r.p(w/2,0,.12);FA.lucarne(B,(v[0],v[1]),(r.z[0],r.z[1]),z+4.75,w=.85,h=1.05,prof=1.25,st=S_GA,num=(i,3),t=CB)
    if i==0: B.dedans.append((-3.5,-3.5,3.5,3.5,z-.1,z+3.6))
def toit_poste(B,Z):
    z=Z[2]-.28;toit_p(B,RC(-4.5,4.5,-2.4,2.4),z+.02,1.8,2.15,{},S_AT,0,.85);bx(B,SOL,-5.3,5.3,-3.2,3.2,z-.04,z+.02,W_,'z');B.bloc(SOL,-5.2,5.2,-3.1,3.1,z-.04,z+.05,'xXyYzZ');chem(B,2.9,.7,z+.7,1.7);crete(B,(-2.3,0),(2.3,0),z+1.85);[epi(B,x,0,z+1.85,1.) for x in(-2.35,2.35)]
    B.loin or [B.barre((x,s*2.45,z-.75),(x,s*3.1,z-.05),(1,0,0),.07,.09,PEI,VB,False) for x in(-4.3,-1.5,1.5,4.3) for s in(-1,1)]
def fen_i(B,r,o,j):
    """a big workshop window: iron grid, arch in stone, sill ; a plain door gets its stone frame"""
    if o[2]<.5: return porte_p(B,r,o)
    if B.loin: return
    fen(B,r,o,VERT,False,.35,j,None,2);B.pres and [_bo(B,r,o[0]+.05,o[1]-.05,h,h+.05,-.25,-.16,PEI,'yYzZ',VB) for h in np.arange(o[2]+.75,o[3]-.3,.75)];FA.linteau(B,r,o,S_AT);_bo(B,r,o[0]-.12,o[1]+.12,o[2]-.16,o[2],-.02,.12,PIB)
def murs_depot(B,r,L,i):
    """what makes the long walls of the goods hall live: round vents, lanterns, boxes, the name of the hall"""
    if i==0:
        [oculus(B,r,x,4.3) for x in(3.2,9.2,15.1,26.5,32.7)];FA.lanterne_mur(B,r,22.2,2.35);FA.coffret(B,r,22.6,1.1,haut=4.9);FA.descente(B,r,6.75,.1,5.0,VB);FA.descente(B,r,29.05,.1,5.0,VB);plaque(B,r,'colis',20.7,4.3,2.9,VERT,.05);FA.grille(B,r,17.4,.3,.5,.4)
    if i==2: [oculus(B,r,x,4.35,.7) for x in(2.,13.8,26.3)];[FA.lanterne_mur(B,r,x,2.75) for x in(9.6,22.3 if False else 17.4,34.6)]
    if i in(1,3): [_bo(B,r,u,v,0,5.2,0,.16,PIB,'xXZ') for u,v in((0,.5),(L-.5,L))]
def toit_depot(B,X,Y,H):
    m=2.3/5.3;z=lambda y:H+2.42-m*y if y<=Y else H+.12-(y-Y)*.12;lanterneau(B,-9.,9.,0.,H+2.1,S_AT,1.8,1.);S_AT_=S_AT
    if B.loin: return
    for s in(-1,1):
        ye=Y+(2.6 if s>0 else .5);[B.barre((x,s*(Y+.5),z(Y)-.05),(x,0,H+2.44),(1,0,0),.3,.1,PEI,VB) for x in(-X-.4,X+.4)];B.barre((-X-.4,s*ye,z(ye)),(X+.4,s*ye,z(ye)),(0,0,1),.12,.16,PEI,VB)
        B.pres and [B.barre((x,s*a,z(a)+.035),(x,s*b_,z(b_)+.035),(0,0,1),.035,.07,PEI,VB,False) for x in np.arange(-X-.3,X+.4,.66) for a,b_ in((.0,1.6),(3.1,Y),(Y,ye))]
def ecrit(P,f): import batir as b;P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN})

# ==== dedans_gm.py (29 dec.) : TOUT L'INTERIEUR (murs propres, lampes, cloisons, meubles). Ajoute par assemble.py a la fin de neuf_gm.py
import json as _js,os as _os
EQ_=D+'../';KT_={}
for _f,_d in(('tv_kit','transport'),('ml_kit_meubles','manoir'),('sf_meubles','hopital'),('er_kit','ecole'),('gm_kit','gare29')): [KT_.setdefault(n,v['taille']) for n,v in _js.load(open(EQ_+_d+'/pret/'+_f+'.json'))['assets'].items()]
WALL=[];MEUB={};BIL=[]
CLAIR={ENT:.45,SAU:.45,OCB:.45,PLF:.35,PQ_:.55,CA:.6,FA_:.6}      # moins d'ombre sur les enduits, plafonds et planchers, aucune coulure
_co3=base.couleurs
def _coul3(B,*a,**k):
    K,C=_co3(B,*a,**k)
    for q,v in C.items():
        if q[1] in CLAIR: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]*=.3;A[...,1]*=0.;A[...,2]*=CLAIR[q[1]]
    return K,C
base.couleurs=_coul3
_mur6_0=mur6
def mur6(B,p,q,z0,z1,*a,**k): WALL.append((p,q,z0,z1,list(k.get('trous') or [])));return _mur6_0(B,p,q,z0,z1,*a,**k)
_mur_m0=lambda B,p,q,z0,z1,m,T=(),ep=.2,g=0,mi=None,lint=True: mur6(B,p,q,z0,z1,ep,m,mi or m,trous=list(T))      # cloison sans salissure
def lambris(B,r,x0,x1,z,h,d,s):
    """green panelling with its cream cap: light version, only the faces one sees"""
    if x1-x0<.12: return
    a,b_=(d,d+.03) if s>0 else (d-.03,d);f='Z' if s>0 else 'z';_bo(B,r,x0,x1,z,z+h,a,b_,PEI,'xX'+f,VB);_bo(B,r,x0,x1,z+h,z+h+.06,*((d,d+.05) if s>0 else (d-.05,d)),PEI,'Y'+f,CB)
    if B.pres and h>.5:
        n=max(1,round((x1-x0)/1.));e=d+.036 if s>0 else d-.036
        for i in range(n):
            u,v=x0+(x1-x0)*i/n+.09,x0+(x1-x0)*(i+1)/n-.09
            if v-u>.15: _bo(B,r,u,v,z+.17,z+h-.1,min(e,d),max(e,d),PEI,f,FA.T_VERT if 'x' else 0)
DEDANS.update({n:ENT for n in DEDANS});ACC=dict(aile_o=SAU,aile_e=OCB,cheminots=OCB,maison=SAU,atelier=SAU,lampes=OCB,cantine=SAU,tri=OCB,consigne=SAU)
VCL=FA.CLAIR
_fen2_0=fen2
def fen2(B,r,q,st,num,ouv=False,ep=.17):
    """the window of before with the clear glass of the school (one sees out, light comes in)"""
    global VE
    v=VE;VE=VCL
    try: return _fen2_0(B,r,q,st,num,ouv,ep)
    finally: VE=v
_fh0=front_hall
def front_hall(B,*a):
    global VE
    v=VE;VE=v if B.loin else VCL
    try: return _fh0(B,*a)
    finally: VE=v
def grille_m(B,r,x0,x1,y0,y1,z,T,m,pas=1.3):
    """a wall face in small pieces, so that the light of the lamps is seen on it"""
    c=lambda a,b_,E: (lambda K:[v for u,w in zip(K,K[1:]) for v in np.linspace(u,w,max(1,math.ceil((w-u)/pas))+1)[:-1]]+[b_])(sorted({a,b_,*[e for e in E if a<e<b_]}));X=c(x0,x1,[e for o in T for e in o[:2]]);Y=c(y0,y1,[e for o in T for e in o[2:]])
    for a,b_ in zip(X,X[1:]):
        for g,h in zip(Y,Y[1:]):
            if b_-a>.01 and h-g>.01 and not any(o[0]<(a+b_)/2<o[1] and o[2]<(g+h)/2<o[3] for o in T): B.face(r,[(a,g,z),(b_,g,z),(b_,h,z),(a,h,z)],m)
def plaf(B,x,y,z,f=1.5,port=12.,vu=True):
    """a round ceiling lamp and its light"""
    if B.loin: return
    if B.pres and vu: B.tour((x,y,z-.13),[(0,0),(.2,.0),(.23,.07)],'ind_lampe',8);B.tour((x,y,z-.08),[(.27,0),(.27,.08)],PE,8,SOMBRE)
    B.lampes.append((x,y,z-.4,(1.*f,.86*f,.64*f),port,False))
def jour(B,z,zt):
    """day light that comes in by the windows of this storey: a soft light one step inside each group of windows"""
    if B.loin: return
    for p,q,z0,z1,T in WALL:
        if abs(z0-z)>.05: continue
        L=math.dist(p,q);e=((q[0]-p[0])/L,(q[1]-p[1])/L);der=-9.
        for o in sorted(T):
            if o[2]<z+.3 or o[1]-o[0]<.8: continue
            c=(o[0]+o[1])/2
            if c-der<2.6: continue
            der=c;B.lampes.append((p[0]+e[0]*c-e[1]*1.25,p[1]+e[1]*c+e[0]*1.25,min(o[3],zt)-.35,(.95,.98,1.0),6.5,False))
def pm(B,n,x,y,z,a): B.pres and MEUB[CUR[0]].append([n,round(float(x),3),round(float(y),3),round(float(z),3),round(float(a)%360,1)])
class Piece:
    """a room: puts things in rows against its walls, never before a door, on the stairs or (if tall) before a window"""
    def __init__(s,B,Q,z,zt,T,n,k):
        s.B,s.Q,s.z,s.zt,s.n,s.k=B,Q,z,zt,n,k;s.occ=[(T[0]-.15,T[1]+.15,T[2]-1.5,T[3]+.12)] if T else [];s.fen=[]
        for p,q,z0,z1,O in WALL:
            if abs(z0-z)>.05: continue
            L=math.dist(p,q);e=((q[0]-p[0])/L,(q[1]-p[1])/L)
            for o in O:
                bas=o[2]<z+.3;m,d0,d1=(.18,-1.3,1.3) if bas else (.05,-.3,.9);X=[p[0]+e[0]*u-e[1]*d for u in(o[0]-m,o[1]+m) for d in(d0,d1)];Y=[p[1]+e[1]*u+e[0]*d for u in(o[0]-m,o[1]+m) for d in(d0,d1)];(s.occ if bas else s.fen).append((min(X),max(X),min(Y),max(Y)))
    def ok(s,x,y,hx,hy,h=1.):
        q=s.Q;c=lambda r,m:x-hx<r[1]+m and x+hx>r[0]-m and y-hy<r[3]+m and y+hy>r[2]-m
        return x-hx>=q[0]-.001 and x+hx<=q[1]+.001 and y-hy>=q[2]-.001 and y+hy<=q[3]+.001 and not any(c(r,.04) for r in s.occ) and not(h>1.12 and any(c(r,0.) for r in s.fen))
    def slots(s,w,hw,hd,h,nb,gap=.1,avant=0.,sens=1):
        q=s.Q;ox=w in 'SNC';lo,hi=(q[0],q[1]) if ox else (q[2],q[3]);o=[];t=lo+hw+.1;D_=hd+avant/2;N=[]
        while t<=hi-hw-.1: N.append(t);t+=.1
        for t in(N if sens>0 else N[::-1]):
            if len(o)>=nb: break
            if o and abs(t-o[-1][2])<2*hw+gap-.001: continue
            x,y={'S':(t,q[2]+.09+D_),'N':(t,q[3]-.09-D_),'W':(q[0]+.09+D_,t),'E':(q[1]-.09-D_,t),'C':(t,(q[2]+q[3])/2)}[w]
            if s.ok(x,y,*((hw,D_) if ox else (D_,hw)),h): o.append((x,y,t))
        for x,y,_ in o: s.occ.append((x-hw,x+hw,y-D_,y+D_) if ox else (x-D_,x+D_,y-hw,y+hw))
        d={'S':(0,-1),'N':(0,1),'W':(-1,0),'E':(1,0),'C':(0,0)}[w];len(o)<nb and BIL.append('%s %d %s %d/%d'%(s.n,s.k,w,len(o),nb))
        return [(x+d[0]*avant/2,y+d[1]*avant/2) for x,y,_ in o]
    def row(s,n,w,nb=1,gap=.1,sens=1,avant=0.):
        b_=KT_[n];hx,hy=(b_[3]-b_[0])/2,(b_[4]-b_[1])/2;c,dy=(b_[3]+b_[0])/2,(b_[4]+b_[1])/2;dos=180 if n.startswith(('sf_','er_four')) else 90;W_a={'S':270,'N':90,'E':0,'W':180,'C':90}[w];a=(W_a-dos)%360;hw,hd=(hx,hy) if dos==90 else (hy,hx);o=s.slots(w,hw,hd,b_[5],nb,gap,avant,sens);g=math.radians(a)
        for x,y in o: pm(s.B,n,x-c*math.cos(g)+dy*math.sin(g),y-c*math.sin(g)-dy*math.cos(g),s.z,a)
        return o
    def bureaux(s,w,nb,gap=1.):
        d={'S':(0,1),'N':(0,-1),'W':(1,0),'E':(-1,0)}[w]
        for x,y in s.row('sf_m_bureau',w,nb,gap,1,.95): pm(s.B,'sf_m_chaise',x+d[0]*.8,y+d[1]*.8,s.z,{'S':270,'N':90,'E':0,'W':180}[w])
    def etabli(s,w,nb,L=2.6,gap=.5,at=None,a=0,outils=1):
        P_=[(x,y,{'S':180,'N':0,'E':-90,'W':90,'C':0}[w]) for x,y in s.slots(w,L/2,.36,.9,nb,gap)] if at is None else [(x,y,a) for x,y in at if s.ok(x,y,*((L/2,.36) if a%180==0 else (.36,L/2)),.9)]
        for x,y,a_ in P_:
            r=sols(x,y,s.z,a_);B=s.B;at is not None and s.occ.append((x-L/2,x+L/2,y-.4,y+.4) if a_%180==0 else (x-.4,x+.4,y-L/2,y+L/2));bx(B,r,-L/2,L/2,-.36,.36,.82,.9,W_,"xXyYzZ");bx(B,r,-L/2+.08,L/2-.08,-.3,.3,.2,.24,W_,"xXyYZ");B.bloc(r,-L/2,L/2,-.36,.36,0,.9,"xXyYZ")
            for u in(-L/2+.08,L/2-.08): [bx(B,r,u-.045,u+.045,v-.045,v+.045,0,.82,PE,"xXyY",VERT) for v in(-.28,.28)]
            for i,(u,w_,h,c) in enumerate(((-L*.36,.42,.22,ROUGE),(-L*.05,.34,.16,VERT),(L*.3,.5,.12,OCRE)) if outils else ()): bx(B,r,u-w_/2,u+w_/2,-.02,.24,.9,.9+h,PE,"xXyZ",c)
    def tablee(s,L=2.4):
        """a long wooden table in the middle and its two benches"""
        x,y=(s.Q[0]+s.Q[1])/2,(s.Q[2]+s.Q[3])/2-.6
        if not s.ok(x,y,L/2,1.,.8): BIL.append('tablee '+s.n);return
        s.etabli(None,0,L,at=[(x,y)],outils=0);[pm(s.B,'er_banc',x,y+e*.66,s.z,0) for e in(-1,1)]
    def gueridon(s,x,y,ax=0,ch='ml_mb_chaise'):
        """a marble bistro table and its two chairs"""
        hx,hy=(1.02,.4) if ax==0 else (.4,1.02)
        if not s.ok(x,y,hx,hy,.8): BIL.append('table %s %.1f %.1f'%(s.n,x,y));return
        s.occ.append((x-hx,x+hx,y-hy,y+hy));B=s.B;B.tour((x,y,s.z),[(.25,0),(.23,.03),(.045,.07),(.04,.69),(.1,.71)],PE,8,SOMBRE);B.tour((x,y,s.z+.71),[(0,0),(.38,0),(.38,.04),(0,.04)],PIB,14);B.bloc(sols(x,y,s.z,0),-.3,.3,-.3,.3,0,.75,"xXyYZ")
        for e in(-1,1): pm(B,ch,x+(e*.74 if ax==0 else 0),y+(0 if ax==0 else e*.74),s.z,(-90*e if ax==0 else (0 if e>0 else 180)))
    def bar(s,o,ax,L,fond=1.8):
        """the bar of the station buffet: panelled counter, stone top, brass rail, shelves of bottles on the wall behind. o: foot of the counter, on the side of the guests"""
        B=s.B;z=s.z;r=R((o[0],o[1],z),ax,(0,0,1));_bo(B,r,0,L,0,1.02,-.5,0,PEI,'xXzZ',VB);_bo(B,r,-.06,L+.06,1.02,1.09,-.56,.1,PIB,'xXyYzZ');_bo(B,r,0,L,0,.1,0,.02,PE,'YZ',SOMBRE);B.bloc(r,0,L,0,1.09,-.55,.05,"xXYzZ");n=max(2,round(L/.95))
        for i in range(n): u,v=L*i/n+.08,L*(i+1)/n-.08;_bo(B,r,u,v,.2,.92,0,.015,PEI,'xXyYZ',CB);_bo(B,r,u+.05,v-.05,.25,.87,.015,.022,PEI,'Z',VB)
        B.tube([r.p(0,.2,.14),r.p(L,.2,.14)],.022,PE,6,OCRE);[B.tube([r.p(u,.2,.0),r.p(u,.2,.14)],.014,PE,5,OCRE) for u in np.linspace(.2,L-.2,4)]
        f=-fond+.02;_bo(B,r,.1,L-.1,0,.95,f,f+.42,PEI,'xXYZ',VB);_bo(B,r,.05,L-.05,.95,1.0,f,f+.46,PIB,'xXYZ');B.bloc(r,.1,L-.1,0,1.,f,f+.44,"xXYZ");_bo(B,r,.1,L-.1,1.0,2.5,f,f+.03,PEI,'Z',CB);_bo(B,r,.0,L,2.5,2.62,f,f+.36,PEI,'xXyYZ',VB)
        for h in(1.42,1.84,2.2): _bo(B,r,.1,L-.1,h,h+.03,f,f+.24,W_,'yYZ')
        [_bo(B,r,u-.04,u+.04,1.0,2.5,f,f+.28,PEI,'xXZ',VB) for u in np.linspace(.14,L-.14,max(3,round(L/1.7)))];g=random.Random(5)
        for h in(1.0,1.45,1.87):
            u=.3
            while u<L-.35: c=g.choice((VERT,VERT,OCRE,ROUGE,BL_,SOMBRE));H=g.uniform(.2,.28);_bo(B,r,u-.038,u+.038,h,h+H*.68,f+.08,f+.155,PE,'xXYZ',c);_bo(B,r,u-.014,u+.014,h+H*.68,h+H,f+.105,f+.133,PE,'xXYZ',c);u+=g.choice((.13,.13,.16,.42))
        _bo(B,r,L*.62,L*.62+.75,1.09,1.52,-.46,-.1,ACI,'xXYzZ');_bo(B,r,L*.62-.03,L*.62+.78,1.52,1.57,-.48,-.08,PE,'xXyYzZ',OCRE);[_bo(B,r,L*.62+u,L*.62+u+.1,1.2,1.3,-.1,-.04,PE,'xXyYZ',SOMBRE) for u in(.12,.5)];_bo(B,r,L*.2,L*.2+.36,1.09,1.4,-.42,-.12,PE,'xXYzZ',OCRE)
        for u in np.arange(.6,L-.3,1.05): a_=r.p(u,0,.62);B.tour(tuple(a_),[(.17,0),(.16,.03),(.03,.06),(.03,.68),(.17,.7),(.18,.76),(0,.78)],PE,8,ROUGE)
        A=[r.p(u,0,v) for u in(0,L) for v in(.85,-fond)];X,Y=[a[0] for a in A],[a[1] for a in A];s.occ.append((min(X),max(X),min(Y),max(Y)))
# ---- les cloisons, au droit des trumeaux ; une couleur d'accent par batiment
COUPE={'aile_o':(-6.,2.),('aile_e',0):(4.33,),'aile_e':(-4.33,4.33),('cheminots',0):(1.71,),'cheminots':(-8.,.1),'maison':(-1.83,),('atelier',0):(),'atelier':(2.2,),('lampes',0):(),'lampes':(-2.,),'cantine':(0.,),'tri':(),('consigne',0):(),'consigne':(-2.17,)}
def cafe(p):
    p.bar((p.Q[0]+1.8,-2.2,0),(0,1,0),4.6);[p.gueridon(p.Q[1]-.62,y,1) for y in(.2,)];B=p.B;plaque(B,R((p.Q[0]+.02,.1,p.z+3.1),(0,1,0),(0,0,1)),'cafe',0,0,2.2,VERT,.0,.05);[sn(B,R((p.Q[1]-.02,y,p.z+2.),(0,-1,0),(0,0,1)),'p%d'%k,0,0,1.05,None,.01) for k,y in((4,-1.2),(0,1.5))]
def attente(p):
    B,z=p.B,p.z
    for y in(-2.75,2.75):
        for x in((7.4,9.6) if y<0 else (7.4,9.6)): pm(B,'gm_banc',x,y-.49,z,0);pm(B,'gm_banc',x,y+.49,z,180)
        p.occ.append((6.4,12.8,y-1.,y+1.))
    w=R((p.Q[0]+.02,0,z),(0,1,0),(0,0,1));plaque(B,w,'attente',0,3.3,2.6,VERT,.0,.05);sn(B,w,'horloge',0,2.42,.95,None,.02);[sn(B,w,'p%d'%k,y,1.95,1.1,None,.015) for k,y in((1,-1.75),(3,1.75))];e=R((p.Q[1]-.02,0,z),(0,-1,0),(0,0,1));sn(B,e,'reseau',3.2,2.3,2.4,None,.015);[sn(B,e,'p%d'%k,y,2.,1.1,None,.015) for k,y in((2,-2.4),(5,-4.))]
    p.row('sf_m_fontaine_eau','W');pm(B,'sf_m_plante',p.Q[1]-.55,p.Q[2]+.55,z,90);p.row('er_banc','W',1,.3,-1)
def buffet(p):
    B,z=p.B,p.z;p.bar((-12.2,p.Q[3]-1.8,0),(1,0,0),7.2);[p.gueridon(x,-4.55) for x in(-11.4,-9.2,-7.,-4.8,1.)];[p.gueridon(x,4.55) for x in(-2.9,)];r=R((-8.6,p.Q[3]-.02,z),(1,0,0),(0,0,1));plaque(B,r,'buffet',0,3.2,2.6,VERT,.0,.05)
    e=R((p.Q[1]-.02,0,z),(0,-1,0),(0,0,1));sn(B,e,'horloge',0,2.55,1.,None,.02);[sn(B,e,'p%d'%k,y,1.95,1.1,None,.015) for k,y in((0,-1.7),(5,1.7))];p.row('ml_mb_bureau','E') if 0 else None;0
burA=lambda p:(p.bureaux('N',2),p.row('ml_mb_casier','E',1))
burB=lambda p:(p.bureaux('S',2),p.row('er_banc','N',1))
pal=lambda p:p.row('er_banc','N',1)
def dort(nb,ar=0): return lambda p:(p.row('sf_m_lit_vieux','N',nb,1.4),p.tablee(),p.row('ml_mb_armoire','E',ar) if ar else 0)
cas=lambda c,nb: lambda p:p.row('sf_m_casier',c,nb,.02)
SP={('aile_o',0):(pal,cafe,attente),('aile_o',1):(pal,burA,burB),('aile_e',0):(buffet,cas('W',3)),('aile_e',1):(burA,burB,pal),('aile_e',2):(burB,burA,pal),
 ('cheminots',0):(lambda p:(p.row('sf_m_sofa','W',1),p.row('er_banc','N',1)),lambda p:(p.row('er_four','N',1),p.row('sf_m_lavabo','N',1),p.row('er_tablecantine','C',1),p.row('ml_mb_casier','W',1))),
 ('cheminots',1):(lambda p:p.row('sf_m_lavabo','W',2,.6),cas('E',3),dort(2,1)),('cheminots',2):(lambda p:p.row('sf_m_lavabo','W',1),cas('E',2),dort(2)),('cheminots',3):(pal,cas('E',1),dort(1)),
 ('maison',0):(lambda p:(p.row('sf_m_sofa','W',1),p.row('ml_mb_voltaire','N',1)),lambda p:(p.row('er_four','N',1),)),('maison',1):(lambda p:(p.row('sf_m_lit_vieux','W',1),p.row('ml_mb_armoire','E',1)),lambda p:p.bureaux('N',1)),
 ('atelier',0):(lambda p:(p.etabli('N',3),p.etabli(None,0,3.,at=[(-7.6,-.2),(-2.6,-.2)]),p.row('ml_mb_casier','W',1),p.row('tf_palette','S',2,.1,-1)),),('atelier',1):(lambda p:(p.etabli('N',3),p.etabli('S',2),p.row('sf_m_casier','E',2,.02)),pal),('atelier',2):(lambda p:(p.bureaux('N',2),p.etabli('S',2)),pal),
 ('lampes',0):(lambda p:(p.etabli('N',2,2.2),p.row('ml_mb_casier','W',1),p.row('sf_m_casier','E',2,.02)),),('lampes',1):(lambda p:(p.row('ml_mb_casier','E',1),p.etabli('W',1,2.2)),pal),
 ('cantine',0):(lambda p:([pm(p.B,'er_tablecantine',-5.,y,p.z,0) for y in(-1.6,1.6)],p.row('er_banc','E',1)),lambda p:(p.row('er_four','N',1),p.row('sf_m_lavabo','N',1),p.etabli('W',1,2.2))),('cantine',1):(lambda p:(p.row('ml_mb_casier','E',1),p.etabli('S',1)),pal),
 ('tri',0):(lambda p:(p.etabli(None,0,3.,at=[(2.2,-5.4),(2.2,-1.6),(2.2,2.2)],a=90),p.row('ml_mb_casier','W',1),p.row('er_banc','N',1)),),('tri',1):(lambda p:(p.bureaux('E',3),p.row('ml_mb_casier','W',1),p.etabli('S',1)),),('tri',2):(lambda p:(p.bureaux('E',2),p.row('sf_m_sofa','S',1)),),
 ('consigne',0):(lambda p:(p.row('sf_m_casier','W',4,.02),p.etabli(None,0,3.2,at=[(-2.6,1.2)]),p.row('tf_palette','N',1)),),('consigne',1):(lambda p:p.row('ml_mb_casier','E',1),pal)}
def salles(B,n,k,P,z,zt,T,portes_,g,S):
    xs=[p[0] for p in P];ys_=[p[1] for p in P];X0,X1,Y0,Y1=min(xs)+EP,max(xs)-EP,min(ys_),max(ys_);cu=COUPE.get((n,k),COUPE.get(n,()));AC=ACC.get(n,SAU);c=(Y0+EP+T[2])/2
    for x in cu:
        y0,y1=portee(P,x,EP-.02);O=[(c-.7-y0,c+.7-y0,z,z+2.3)]
        if y1-y0>10.2: O.append((y1-y0-2.3,y1-y0-.95,z,z+2.3))
        mur_m(B,(x,y0),(x,y1),z,zt,AC,O,.14,g+k,AC,lint=False)
    jour(B,z,zt);E=[X0]+[v for x in cu for v in(x-.14,x)]+[X1]
    for i in range(0,len(E),2):
        a,b_=E[i],E[i+1];nx,ny=max(1,round((b_-a)/5.2)),max(1,round((Y1-Y0)/6.))
        for u in range(nx):
            for v in range(ny):
                x,y=a+(b_-a)*(u+.5)/nx,Y0+(Y1-Y0)*(v+.5)/ny
                if not(T[0]-.3<x<T[1]+.3 and T[2]-.3<y<T[3]+.3): plaf(B,x,y,zt)
        s_=SP.get((n,k));B.pres and s_ and i//2<len(s_) and s_[i//2](Piece(B,(a,b_,Y0+EP,Y1-EP),z,zt,T,n,k))
# ---- les anciens meubles faits main deviennent de vrais meubles, partout sauf la halle aux colis
_meu0,_car0=meuble,cartons
def meuble(B,x,y,z,a,t,L=1.8,H=1.9,n=4,plein=1,prof=.4):
    if CUR[0]=='depot': return _meu0(B,x,y,z,a,t,L,H,n,plein,prof)
    r=sols(x,y,z,a);[pm(B,'ml_mb_casier',*r.p(u,0,0)[:2],z,a) for u in((0,) if L<2.2 else (-.72,.72))]
def cartons(B,x,y,z,a,t):
    if CUR[0] in('depot','rotonde'): return _car0(B,x,y,z,a,t)
    pm(B,'ml_mb_drap',x,y,z,90)
def bureau(B,x,y,z,a,t): r=sols(x,y,z,a);pm(B,'sf_m_bureau',x,y,z,a-90);pm(B,'sf_m_chaise',*r.p(0,-.78,0)[:2],z,a+90+180)
_com0,_pav0=comble,pavillon
def comble(B,n,z,P,T,st,genou=1.2,h=3.5,luc=1,lant=False,che=None):
    _com0(B,n,z,P,T,st,genou,h,luc,lant,che);x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)
    [plaf(B,x,0,z+genou+h-.5,1.7,11.,False) for x in np.linspace(x0+1.8,x1-1.8,3)];[B.lampes.append((x,s*(y1-1.6),z+1.7,(.9,.92,.95),6.,False)) for x in np.linspace(x0+2,x1-2,3) for s in(-1,1)] if not B.loin else None
    if not B.loin:      # les deux pentes en petits morceaux, claires
        Y=(y1-y0)/2;m=h/Y;xs=np.linspace(x0+EP,x1-EP,7);ys=np.linspace(0,Y-EP,5);hz=lambda y:z+genou+h-m*y-.2
        for s in(-1,1):
            for a,b_ in zip(xs,xs[1:]):
                for u,v in zip(ys,ys[1:]): quad(B,[(a,s*u,hz(u)),(b_,s*u,hz(u)),(b_,s*v,hz(v)),(a,s*v,hz(v))],(0,-s*m,-1.),PLF)
    if B.pres: p=Piece(B,(x0+EP,x1-EP,y0+EP+.12,y1-EP-.12),z,z+2.5,T,n,9);p.occ+=[(x0+1.,x0+2.2,.6,2.2),(x1-2.1,x1-.9,-1.9,-.5)];p.row('ml_mb_drap','S',2,2.5);p.row('er_banc','N',1);n=='consigne' and p.row('ml_mb_malle','S',1);n in('maison','cantine') and p.row('sf_m_lit_vieux','S',2,1.) if 0 else None
def pavillon(B,z,R_,T,st,cote,h=3.1,fl=3.9,luc=1,yp=None):
    _pav0(B,z,R_,T,st,cote,h,fl,luc,yp);x0,x1,y0,y1=R_;jour(B,z,z+h);[plaf(B,(x0+x1)/2,y,z+h-.05) for y in(y0+1.6,y1-1.4)]
    if B.pres: p=Piece(B,(x0+EP,x1-EP,y0+EP,y1-EP),z,z+h,T,CUR[0],8);p.occ.append((x0+.3,x0+1.9,y1-1.9,y1) if cote=='E' else (x1-1.9,x1-.3,y1-1.9,y1));p.row('sf_m_sofa','S',1)
# ---- le grand hall
def verriere_h(B,l,f,z,y0,y1,n,t):
    """the same vault from outside; inside, white boards between the strips of glass"""
    if B.loin: return verriere(B,l,f,z,y0,y1,n,t)
    global quad,VE
    q0=quad
    def q1(B_,Q,N,m,t_=0,**k): return q0(B_,Q,N,PLF if m==PEI and N[2]<0 else m,0 if m==PEI and N[2]<0 else t_,**k)
    quad=q1;v_=VE;VE=VCL
    try: return verriere(B,l,f,z,y0,y1,n,t)
    finally: quad=q0;VE=v_
def escalier_hall(B,zm):
    """same steps and same solid as before; its side is now a green string board over a row of cream and green cupboards"""
    marches(B,(-7.35,8.6,0),(0,-1),7.2,zm,2.1,PIB,ENT,True)
    if B.loin: return
    r=R((-6.3,0,0),(0,1,0),(0,0,1));k=zm/7.2;B.barre((-6.27,8.75,-.12),(-6.27,1.4,zm-.14),(1,0,0),.36,.08,PEI,VB,False);B.barre((-6.25,8.75,.09),(-6.25,1.4,zm+.07),(1,0,0),.06,.14,PEI,CB,False)
    def placard(r,a,b_,h,bouton=1):
        _bo(B,r,a,b_,.0,h,.0,.035,PEI,'xXYZ',CB);_bo(B,r,a+.07,b_-.07,.1,h-.07,.035,.045,PEI,'xXyYZ',VB)
        if B.pres:
            for u,v in((.17,.5),(.54,.93)): h>1.2 and _bo(B,r,a+.15,b_-.15,h*u,h*v-.05,.045,.052,PEI,'xXyYZ',FA.T_VERT);_=0
            _bo(B,r,(b_-.16) if bouton>0 else (a+.12),(b_-.12) if bouton>0 else (a+.16),h*.5,h*.5+.09,.05,.085,PE,'xXyYZ',OCRE)
    y=1.48;j=0
    while True:
        h=min(2.35,k*(8.6-y-.9)-.42)
        if h<.75: break
        placard(r,y,y+.9,h,1 if j%2 else -1);j+=1;y+=.95
    _bo(B,r,1.42,8.5,0,.1,.0,.03,PEI,'xXYZ',SOMBRE);r2=R((-8.4,1.4,0),(1,0,0),(0,0,1));placard(r2,.1,1.04,2.35,1);placard(r2,1.06,2.0,2.35,-1);plaque(B,r2,'consigne',1.05,2.95,1.7,VERT,.0,.05);[sn(B,r,'p%d'%q,u,3.03,.62,None,.02) for q,u in((2,1.95),)]
def guichets_hall(B):
    """one long ticket office: panelled counter, stone shelf, posts, three glazed windows with their numbers; one walks in by the end near the tower"""
    L=6.8;r=R((7.0,4.4,0),(0,-1,0),(0,0,1));_bo(B,r,0,L,0,1.0,-.45,0,PEI,'xXzZ',VB);_bo(B,r,-.05,L+.05,1.0,1.07,-.5,.12,PIB,'xXyYzZ');B.bloc(r,0,L,0,1.07,-.48,.06,"xXYzZ");_bo(B,r,0,L,0,.12,0,.025,PE,'YZ',SOMBRE);w=L/3
    for i in range(9): u,v=L*i/9+.07,L*(i+1)/9-.07;_bo(B,r,u,v,.2,.9,0,.015,PEI,'xXyYZ',CB);_bo(B,r,u+.05,v-.05,.25,.85,.015,.022,PEI,'Z',VB)
    [_bo(B,r,u-.08,u+.08,1.07,2.62,-.14,.02,PEI,'xXzZ',VB) for u in(.08,w,2*w,L-.08)];_bo(B,r,0,L,2.62,3.06,-.16,.05,PEI,'xXyYzZ',VB);_bo(B,r,-.05,L+.05,3.06,3.13,-.2,.11,PEI,'xXyYzZ',CB)
    for i in range(3):
        a,b_=w*i+.08+(.08 if i==0 else 0),w*(i+1)-.08-(.08 if i==2 else 0);c=(a+b_)/2
        for u,v,h0 in((a,c-.36,1.07),(c-.36,c+.36,1.42),(c+.36,b_,1.07)): feuille(B,[r.p(u,h0,-.06),r.p(v,h0,-.06),r.p(v,2.62,-.06),r.p(u,2.62,-.06)],r.z,VE)
        [_bo(B,r,u-.02,u+.02,1.07,2.62,-.09,-.03,PEI,'xXzZ',VB) for u in(c-.36,c+.36)];_bo(B,r,a,b_,2.18,2.23,-.09,-.03,PEI,'yYzZ',VB);_bo(B,r,c-.36,c+.36,1.39,1.43,-.09,-.03,PE,'yYzZ',OCRE);sn(B,r,'q%d'%(i+1),c,2.84,.36,None,.065);plaf(B,7.8,4.4-c,3.96,1.8,9.)
    mur6(B,(7.0,-2.4),(8.6,-2.4),0,3.06,.1,ENT,ENT,trous=[])
LPS=dict(tour=[(0,2.9,z) for z in(3.8,7.5,11.2,14.9)]+[(-2.8,0,z) for z in(3.8,7.5,11.2,14.9)],poste=[(0.,-.4,3.2),(-2.6,.6,6.6),(2.6,.6,6.6)],depot=[(x,y,4.9) for x in(-15,-9,-3,3,9,15) for y in(-2.6,2.6)],hall=[(-7.35,-1.2,3.96),(-7.35,-6.,3.96),(7.35,-6.2,3.96),(-2.6,-8.4,3.96),(2.6,-8.4,3.96)])
def sup(B,n):
    """what is added once the building is done: lamps of the big halls, benches of the great hall"""
    if B.loin: return
    [plaf(B,*q,1.6,12.) for q in LPS.get(n,())]
    if n=='rotonde':
        for i in range(5): a=math.radians(PG.A0+(PG.A1-PG.A0)*(i+.5)/5);[plaf(B,q*math.cos(a),q*math.sin(a),5.6,2.4,13.,False) for q in(16.,24.)]
    if n=='hall':
        [plaf(B,x,y,7.6,2.7,15.,False) for x in(-3.4,3.4) for y in(-6.,-2.,2.,6.)];[plaf(B,x,y,10.4,2.4,13.,False) for x in(-4.5,0.,4.5) for y in(-8.2,0.,8.2)]
        for s in(-1,1):
            rs=R((s*8.6,0,0),(0,-s,0),(0,0,1));rn=R((0,s*9.6,0),(s,0,0),(0,0,1));y_=lambda a,b_:tuple(sorted((-s*a,-s*b_)));O=[(*y_(-4.67,-3.23),0,2.45),(*y_(-4.67,-3.23),4.2,6.5)]+([(*y_(4.98,6.42),0,2.45)] if s>0 else [(*y_(3.4,5.2),1.4,3.6),(*y_(6.8,8.6),1.4,3.6)])
            grille_m(B,rs,-9.6,9.6,1.45,8.5,.015,O,ENT);grille_m(B,rn,-8.6,8.6,1.58,8.5,.015,[(c-1.25,c+1.25,0,2.9) for c in(-5.4,0,5.4)]+[(c-1.15,c+1.15,4.75,7.15) for c in(-5.4,0,5.4)],ENT)
        for y in(-3.8,-.4,3.): [pm(B,'gm_banc',x,y,0,0) for x in(-3.75,-1.75,1.75,3.75)]
        for s,k in((-1,'attente'),(1,'buffet')): plaque(B,R((s*8.55,-3.95,2.98),(0,-s,0),(0,0,1)),k,0,0,2.,VERT,.0,.05)
        pm(B,'sf_m_fontaine_eau',-8.3,-1.9,0,0)
def nomme(n,f):
    def g(B):
        m=n[12:];CUR[0]=m;WALL.clear()
        if B.pres: MEUB[m]=[]
        f(B);CUR[0]=m;sup(B,m)
        if B.pres: _os.makedirs(D+'donnees/meubles',exist_ok=True);_js.dump(MEUB[m],open(D+'donnees/meubles/%s.json'%m,'w'))
    return g
import atexit;atexit.register(lambda:BIL and print('PAS PLACE',' ; '.join(dict.fromkeys(BIL))[:900]))
