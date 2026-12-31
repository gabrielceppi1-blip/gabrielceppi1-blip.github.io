"""bat_pp.py [station garage motel sol kit herbe] : les 3 batiments de PLEIN-PHARE, son sol d'un seul morceau, le petit kit (pompe, totem) -> pret/entrepot_pp_<nom>, pret/pp_kit. Repere local de plan_pp.BAT, z = 0 au sol. bash py.sh bat_pp.py ..."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/phare/donnees')
from base_pp import *
import base_pp as BM,formes_pp as FM,plan_pp as PL,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/phare/';E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def mat(n,c,k,fil=None,nor='im_enduit_nor.webp',ar='im_enduit_arm.webp',ru=.85):
    m='ind_im_enduit_pp_'+n;MATL[m]=dict(couleur=c+'_col.webp',relief=nor,rugosite_metal=ar,rugosite=ru,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
EMA=dict(nor='pp_em_nor.webp',ar='pp_em_arm.webp',ru=.45);CR=mat('cr','pp_cr',3.);EM,RO=mat('em','pp_em',2.,**EMA),mat('ro','pp_ro',2.,**EMA);RU,TQ=[mat(n,'pp_'+n,2.,ar='pp_em_arm.webp',ru=.5) for n in('ru','tq')]
IN=mat('in','pp_in',3.);DAMI=mat('dam','pp_dam',2.,nor='pp_dam_nor.webp',ar='pp_dam_arm.webp',ru=.4);BE=mat('be','pp_be',4.,nor='pp_be_nor.webp',ar='pp_be_arm.webp');BI=mat('bi','pp_bi',5.,nor='pp_bi_nor.webp',ar='pp_bi_arm.webp',ru=.93);TO=mat('to','pp_to',2.,'v',nor='tf_tole_nor.webp',ar='tf_tole_arm.webp')
FM.TOLE[77]=TO;TUR=FA.T_BLEUCL;BM.PMAP.update({ROU:RU,TUR:TQ,OXY:RU});BRB=mat('bb','pp_bb',1.,'u','bo_br_nor.webp','bo_br_arm.webp');BRQ=mat('br','pp_br',1.,'u','bo_br_nor.webp','bo_br_arm.webp');rad=math.radians;NO=FA.T_NOIR;PA=PL.FOSSE

def garde(B,P,h=1.02,t=ROU,pas=1.7):
    """rail of the 1950s: round red top bar, three thin cream bars"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);B.barre(a+up,b_+up,Z3,.09,.07,PE,t,True)
        if B.loin: continue
        k=max(1,round(L/pas));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.06,.06,PE,CREM,False) for i in range(k+1)];[B.barre(a+up*q,b_+up*q,Z3,.03,.03,PE,CREM,False) for q in((.22,.46,.70) if B.pres else (.46,))]
def volee(B,p0,d,L,H,w,g=(1,1),mm=None,plein=False):
    """straight flight; p0: middle of the foot, d: the way one climbs; steps under 20 cm"""
    mm=mm or BE;d=u3((d[0],d[1],0));q=u3((-d[1],d[0],0));p0=u3(p0);r=R(p0,d,q);S_=d*L+u3((0,0,H));n=math.ceil(H/.195)
    if B.loin: B.face(r,[(0,-w/2,0),(L,-w/2,H),(L,w/2,H),(0,w/2,0)],mm)
    else:
        [B.barre(p0+q*e*(w/2-.03)-(0,0,.09),p0+q*e*(w/2-.03)-(0,0,.09)+S_,Z3,.06,.30,PE,ROU,True) for e in(-1,1)];m_=n if B.pres else n//2;[B.boite(r,L*i/m_,L*(i+1)/m_+.03,-w/2+.06,w/2-.06,H*(i+1)/m_-.06,H*(i+1)/m_,mm,'xXzZ') for i in range(m_)]
        if plein:
            for e in(-1,1): Q=[(0,e*w/2,0),(L,e*w/2,0),(L,e*w/2,H-.12)];B.face(r,Q if e<0 else Q[::-1],CR);W3=[r.p(*k) for k in Q];B.bute(W3 if e<0 else W3[::-1])
    B.bute([r.p(-.02,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(-.02,w/2,0)]);plein or B.bute([r.p(-.02,w/2,-.25),r.p(L,w/2,H-.25),r.p(L,-w/2,H-.25),r.p(-.02,-w/2,-.25)])
    for e,on in zip((1,-1),g): on and garde(B,[p0+q*e*(w/2-.03),p0+q*e*(w/2-.03)+S_],.95)
def baie(B,r,q,n,num=0,t=CREM,z=-.10,cadre=True):
    """large shop window: clear glass, thin bars, painted frame"""
    a,b_,c,d=q
    if B.loin: FA.vitre(B,r,a,b_,c,d,.03,(num,0));return
    FA.vitre(B,r,a,b_,c,d,z,(num,0),FA.CLAIR);[FA_(B,r,a+(b_-a)*k/n-.025,a+(b_-a)*k/n+.025,c,d,z-.04,z+.05,PE,'xXzZ',t) for k in range(n+1)];[FA_(B,r,a,b_,y-.03,y+.03,z-.04,z+.05,PE,'yYzZ',t) for y in(c+.03,d-.03)+((c+(d-c)*.74,) if B.pres else ())]
    cadre and cad(B,r,q,.09,-.06,.05,t,True)
def fen(B,r,q,num=0,t=CREM): baie(B,r,q,2,num,t)
def porte(B,r,a0,a1,h,m=None,t=ROU,ep=.22,z0=.04,vers=1):
    """a door standing open inside: frame, leaf with a round glass"""
    if B.loin: return
    m=m or TQ;cad(B,r,(a0,a1,z0,z0+h),.09,-ep-.02,.05,t)
    if B.pres: w=a1-a0-.05;f=r.a(a0+.03,z0+.02,-ep).ry(rad(84));B.boite(f,0,w,0,h-.05,-.025,.025,m,'xXyYzZ',0);[B.boite(f,w*.28,w*.72,h*.6,h*.6+w*.44,s,s+.012,PE,'xXyYzZ',CREM) for s in(-.04,.028)];B.tour(f.p(w-.12,1.,.05),[(.03,0),(.035,.03),(0,.05)],PE,6,ACI)
def lampe_mur(B,r,x,y):
    """a round enamel lamp on a bent arm"""
    if B.loin: return
    B.tube([r.p(x,y,0),r.p(x,y+.16,.10),r.p(x,y+.16,.30),r.p(x,y+.05,.36)],.018,PE,5 if B.pres else 4,CREM);B.tour(r.p(x,y-.12,.36),[(.20,0),(.17,.07),(.06,.15),(0,.17)],PE,10 if B.pres else 6,ROU);B.tour(r.p(x,y-.15,.36),[(0,0),(.09,.02),(.10,.05),(0,.09)],'ind_lampe',8 if B.pres else 5);B.lampes.append((*r.p(x,y-.35,.5),(1.35,1.15,.85),6.,False))
def etagere(B,x0,x1,y0,y1,z,n=3,h=1.25,double=True,k0=0):
    """a low tidy shelf along y: cans and boxes in straight rows"""
    FA2=lambda *q,**k:bx(B,SOL,*q,**k);xm=(x0+x1)/2;FA2(xm-.02,xm+.02,y0,y1,z,z+h,CRW,'xXyYZ');B.bloc(SOL,x0,x1,y0,y1,z,z+h)
    for i in range(n): FA2(x0,x1,y0,y1,z+.06+i*h/n,z+.10+i*h/n,CRW,'xXyYzZ')
    [FA2(x0,x1,y,y+.03,z,z+h,CRW,'xXyYZ') for y in(y0-.03,y1)]
    if not B.pres: return
    for s in((-1,1) if double else (1,)):
        for i in range(n):
            zz=z+.10+i*h/n;xa,xb=(x0+.05,xm-.06) if s<0 else (xm+.06,x1-.05);m=round((y1-y0-.2)/.36);k=k0+i*2+(s>0)
            for j in range(m):
                y=y0+.13+j*.36;co=((PE,ROU),(PE,CREM),(PE,TUR),(PE,FA.T_BLANC))[(k+j//3)%4]
                if (k+j//3)%2: B.tour(((xa+xb)/2,y+.13,zz),[(.09,0),(.09,.24),(0,.24)],co[0],7,co[1])
                else: FA2(xa,xb,y,y+.28,zz,zz+.25,co[0],'xXyYZ',co[1])
# ---------------------------------------------------------------- 1. la station : boutique a angle arrondi, auvent incline, tourelle-enseigne, toit terrasse
HT=3.85
def station(B):
    P=PL.BAT['station']['P'];ep=.22;zt=4.52;F=.04
    faces=[(P[i],P[(i+1)%len(P)]) for i in range(len(P))];n=len(faces);T={0:[(3.9,5.3,F,F+2.45),(.5,3.3,.62,2.9),(5.9,11.7,.62,2.9)],n-3:[(.35,2.75,.62,2.9)],n-2:[(13.0,14.1,F,F+2.4)],n-1:[(6.2,8.2,.95,2.6)]}
    for i,(p,q) in enumerate(faces):
        L=math.dist(p,q);rd=0<i<n-3
        if rd: T[i]=[(.0,L,.62,2.9)]
        dv=i<n-2;r,L=mur_p(B,p,q,-.3,zt,EM if dv else CR,T.get(i,[]),ep,IN);tt=T.get(i,[]);por=[t for t in tt if t[2]<.1]
        X=[-.0,*[v for t in por for v in(t[0]-.09,t[1]+.09)],L];[FA_(B,r,a,b_,-.35,.50,.0,.045,RU,'xXYZ') for a,b_ in zip(X[::2],X[1::2])]
        FA_(B,r,-.02 if rd else 0,L+.02 if rd else L,3.35,3.72,0,.06,RU,'xXyYZ');FA_(B,r,-.02,L+.02,zt,zt+.09,-ep-.04,.07,RU,'xXyYzZ')
        if B.loin: [FA.vitre(B,r,*t,.03,(i,0)) for t in tt];continue
        FA_(B,r,0,L,3.05,3.13,0,.03,TQ,'yYZ')
        for t in tt:
            if t[2]<.1: porte(B,r,t[0],t[1],t[3]-t[2],TQ if i==0 else RU,CREM,ep);continue
            baie(B,r,t,1 if rd else max(2,round((t[1]-t[0])/1.45)),i,CREM,-.10,not rd)
            if rd: FA_(B,r,-.02,L+.02,.50,.62,-ep-.02,.08,PE,'yYzZ',CREM);FA_(B,r,-.02,L+.02,2.9,2.98,-ep-.02,.05,PE,'yYzZ',CREM)
        if i==0: lampe_mur(B,r,3.6,2.35);lampe_mur(B,r,5.6,2.35)
        if i==n-2: lampe_mur(B,r,12.6,2.3);FA.coffret(B,r,9.5,1.15);[FA_(B,r,x-.05,x+.05,.5,3.35,.02,.10,PE,'xXZ',CREM) for x in(.25,)]
        if i==n-1: ens(B,r,'nom',3.1,1.95,4.6,.0) if 0 else lettre(B,r,'nom',3.05,2.0,4.4,.02)
    tr=(-.1,4.4,7.52,8.78);dalle_poly(B,P,HT,.2,[tr] if not B.loin else (),pas=3.,m=BE,mb=IN)
    # l'auvent : une grande aile inclinee sur deux poteaux
    xa,xb,ya,yb=-8.6,3.1,-12.7,-.06;zz=lambda y:3.98-y*.125;e=.34;ra=1.3;C=[(xa+ra*(1-math.cos(rad(a))),ya+ra*(1-math.sin(rad(a)))) for a in(0,30,60,90)]+[(xb-ra*(1-math.cos(rad(a))),ya+ra*(1-math.sin(rad(a)))) for a in(90,60,30,0)];C=[(xa,yb)]+C+[(xb,yb)]
    if B.loin: C=[(xa,yb),(xa,ya),(xb,ya),(xb,yb)]
    H_=[(x,y,zz(y)) for x,y in C];U_=[(x,y,z-e) for x,y,z in H_];nz=N3((0,.125,1.));FA._tri(B,H_,CR,0,nz);B.bute(H_);FA._tri(B,U_[::-1],EM,0,-nz);B.bute(U_[::-1])
    for a,b_ in zip(range(len(C)),[*range(1,len(C)),0]):
        p,q=C[a],C[b_];L=math.dist(p,q);nn=((q[1]-p[1])/L,-(q[0]-p[0])/L,0);quad(B,[U_[a],U_[b_],H_[b_],H_[a]],nn,RU,bute=True)
        if not B.loin and a<len(C)-1: k=u3(nn)*.02;B.barre(u3(H_[a])+k+(0,0,.03),u3(H_[b_])+k+(0,0,.03),Z3,.10,.07,PE,CREM,True);B.barre(u3(U_[a])+k*1.2+(0,0,.10),u3(U_[b_])+k*1.2+(0,0,.10),Z3,.03,.05,PE,CREM,True)
    for xc in(-6.,.5):
        zc=zz(-6.8)-e;n_=16 if B.pres else 8;B.tour((xc,-6.8,.15),[(.30,0),(.30,.5),(.19,.62)],PE,n_,ROU);B.tour((xc,-6.8,.7),[(.17,0),(.17,zc-1.35),(.55,zc-.72),(.55,zc-.60)] if not B.loin else [(.17,0),(.17,zc-.7)],PE,n_,CREM);B.bloc(SOL,xc-.2,xc+.2,-7.,-6.6,0,zc)
        O_=[(xc+s*1.75+.62*math.cos(rad(g)),-6.8+.62*math.sin(rad(g))) for s,G in((1,range(-90,91,30 if B.pres else 90)),(-1,range(90,271,30 if B.pres else 90))) for g in G];FA._tri(B,[(*o,.15) for o in O_],BE,0,Z3);B.bute([(*o,.15) for o in O_])      # l'ilot des pompes
        for p,q in zip(O_,O_[1:]+O_[:1]):
            L=math.dist(p,q)
            if L>.01: quad(B,[(*p,-.2),(*q,-.2),(*q,.15),(*p,.15)],((q[1]-p[1])/L,-(q[0]-p[0])/L,0),RU,bute=True)
        if not B.loin:
            for x in(xc-2.,xc+2.):
                for y in(-3.4,-10.): z=zz(y)-e;B.tour((x,y,z-.10),[(0,0),(.26,0),(.32,.05),(.32,.12)],'ind_lampe',12 if B.pres else 6);B.lampes.append((x,y,z-.6,(1.3,1.15,.9),8.,False))
    if not B.loin:      # le grand nom, debout sur l'auvent
        r=R((-2.75,-12.2,zz(-12.2)),(1,0,0),Z3);[B.barre(r.p(x,-.1,-.1),r.p(x,.5,-.1),X3,.08,.08,PE,CREM,False) for x in(-2.9,-1.,1.,2.9)];FA_(B,r,-3.75,3.75,.32,1.52,-.09,.05,RU,'xXyYzZ');lettre(B,r,'nom',0,.92,7.3,.06);lettre(B,R(r.p(0,0,-.0),-r.x,r.y),'nom',0,.92,7.3,.10)
    else: bx(B,SOL,-6.5,1.,-12.3,-12.15,5.8,7.,RU,'xXyYZ')
    # la tourelle : fut rond, trois ailettes, lanterne de phare ; la lame porte le nom
    cx,cy=4.9,2.6;n_=24 if B.pres else 14 if B.moyen else 8;cyl(B,cx,cy,1.2,HT-.05,9.3,EM,n_)
    for z in(5.6,7.0,8.4): B.tour((cx,cy,z),[(1.19,0),(1.52,.05),(1.52,.17),(1.19,.22)],PE,n_,ROU)
    B.tour((cx,cy,9.3),[(1.2,0),(1.45,.05),(1.45,.2),(.0,.24)],PE,n_,CREM);B.tour((cx,cy,9.54),[(.62,0),(.72,.3),(.72,.75),(.62,1.05)],'ind_lampe',14 if B.pres else 6);B.tour((cx,cy,10.58),[(1.0,-.05),(1.05,.05),(.85,.4),(.45,.66),(.12,.78),(.05,.9),(.03,2.1),(0,2.15)],PE,n_,ROU);B.bloc(SOL,cx-.7,cx+.7,cy-.7,cy+.7,9.5,11.)
    B.pres and [B.barre((cx+.93*math.cos(rad(g)),cy+.93*math.sin(rad(g)),9.5),(cx+.93*math.cos(rad(g)),cy+.93*math.sin(rad(g)),10.62),X3,.05,.05,PE,CREM,False) for g in range(0,360,45)]
    bx(B,SOL,cx-.12,cx+.12,cy-2.30,cy-1.1,4.75,11.2,RU,'xXyYzZ',0,True)
    if not B.loin: [lettre(B,R((cx+s*.12,cy-1.7,0),(0,s,0),Z3),'nomv',0,7.98,.78,.012) for s in(1,-1)];[bx(B,SOL,cx-.15,cx+.15,cy-2.33,cy-1.1,z,z+.1,CRW,'xXyYzZ') for z in(4.7,11.2)]
    # l'abri de l'escalier sur le toit : toit en pente turquoise
    zf=lambda x:5.35+(x+.3)*.27;Q_=[((-.3,7.3),(6.,7.3)),((6.,7.3),(6.,9.)),((6.,9.),(-.3,9.)),((-.3,9.),(-.3,7.3))]
    for k,(p,q) in enumerate(Q_):
        r,L=FA.repere(p,q);f=(lambda a,p=p,q=q:zf(p[0]+(q[0]-p[0])*a/math.dist(p,q))-.02);h_=[(4.85,6.05,HT,HT+2.4)] if k==0 else []
        if B.loin: B.face(r,[(0,HT,0),(L,HT,0),(L,f(L),0),(0,f(0),0)],CR);continue
        X=sorted({0.,L,*[v for t in h_ for v in t[:2]]})
        for a,b_ in zip(X,X[1:]):
            y=h_[0][3] if h_ and h_[0][0]<(a+b_)/2<h_[0][1] else HT;Q=[(a,y),(b_,y),(b_,f(b_)),(a,f(a))];B.face(r,[(*c,0.) for c in Q],CR);B.face(r,[(*c,-.12) for c in Q[::-1]],CR);B.bute([r.p(*c) for c in Q]);B.bute([r.p(*c,-.12) for c in Q[::-1]])
        for t in h_: B.tableau(r,*t,.12,CR,0);cad(B,r,t,.09,-.13,.05,ROU);lampe_mur(B,r,4.4,HT+2.0)
    nap(B,[(-.6,7.0,zf(-.6)),(6.3,7.0,zf(6.3)),(6.3,9.28,zf(6.3)),(-.6,9.28,zf(-.6))],CR,.12,TO)
    if B.loin: return
    [B.barre(a,b_,Z3,.06,.16,PE,CREM,True) for a,b_ in(((-.6,6.98,zf(-.6)-.05),(6.3,6.98,zf(6.3)-.05)),((6.32,6.98,zf(6.3)-.05),(6.32,9.3,zf(6.3)-.05)),((-.62,6.98,zf(-.6)-.05),(-.62,9.3,zf(-.6)-.05)))]
    # dedans : damier, comptoir, deux rayons bas, reserve, escalier du toit
    dalle_poly(B,P,F,.2,(),pas=3.,m=DAMI,mb=BE);B.dedans.append((-7.4,.1,7.4,8.9,F,3.6));[lampe(B,x,y,3.63,1.4,8.) for x,y in((-3.2,2.6),(1.6,2.6),(5.2,4.6),(-5.4,7.1))]
    cl2(B,(-7.3,5.2),(-3.1,5.2),F,3.65,IN,IN);cl2(B,(-3.1,5.2),(-3.1,8.8),F,3.65,IN,IN,(.45,),.14,1.15,2.4)
    [bx(B,SOL,*q,F,F+1.05,TQ,'xXyYZ') for q in((-3.04,-3.02,5.2,5.65),(-7.3,-3.02,5.13,5.2),(-7.28,-7.26,.3,5.1),(4.5,7.26,8.74,8.76),(7.26,7.28,5.9,8.7))]
    volee(B,(-1.4,8.15,F),(1,0),5.8,HT-F,1.2,(0,1),BE,True);garde(B,[(-1.3,7.5,HT),(3.1,7.5,HT)]) if 0 else None
    r=R((-4.6,1.0,F),(0,1,0),Z3);bx(B,SOL,-5.25,-4.65,1.0,4.1,F,F+.98,RO,'xXyYZ');bx(B,SOL,-5.35,-4.55,.95,4.15,F+.98,F+1.05,CRW,'xXyYzZ');bx(B,SOL,-4.64,-4.6,1.0,4.1,F+.42,F+.5,TQ,'XyYzZ');B.bloc(SOL,-5.3,-4.6,1.,4.1,F,F+1.05)
    if B.pres: bx(B,SOL,-5.2,-4.8,3.3,3.75,F+1.05,F+1.28,PE,'xXyYZ',TUR);bx(B,SOL,-5.15,-5.02,3.33,3.72,F+1.28,F+1.52,PE,'xXyYZ',CREM);[B.tour((-4.9,1.4+.28*i,F+1.05),[(.08,0),(.10,.2),(.10,.26),(0,.3)],PE,8,(ROU,CREM,TUR)[i]) for i in range(3)]
    for y in(.0,1.2,1.75): bx(B,SOL,-7.28,-6.95,1.5,4.6,F+y,F+(y+.05 if y else .9),CRW,'xXyYzZ')
    B.bloc(SOL,-7.28,-6.95,1.5,4.6,F,F+.9)
    if B.pres:
        for y in(1.25,1.8,.9): [B.tour((-7.11,1.62+.24*i,F+y),[(.07,0),(.07,.2),(.03,.27),(.03,.33),(0,.33)] if (i//4+int(y*4))%2 else [(.08,0),(.08,.22),(0,.22)],PE,6,(ROU,TUR,CREM)[(i//4+int(y*4))%3]) for i in range(12)]
    etagere(B,-.35,.45,2.4,5.3,F);etagere(B,2.5,3.3,2.4,5.3,F,k0=3)
    etagere(B,-7.25,-6.75,5.6,8.4,F,4,2.0,False,1) if 0 else etagere(B,-7.28,-6.48,5.5,7.9,F,4,1.9,True,1)
    r=FA.repere(P[-2],P[-1])[0]
# ---------------------------------------------------------------- 2. le garage : brique, deux grandes portes ouvertes, toit cintre turquoise, fosse, pont, mezzanine
def garage(B):
    he,fl=4.7,2.7;X0,Y1=7.,13.;ep=.28;F=.04;n=14 if B.pres else 10 if B.moyen else 6;A0=arc_(X0,fl,n);Rr=(X0*X0+fl*fl)/(2*fl);arc_h=lambda x:he+math.sqrt(max(0.,Rr*Rr-x*x))-Rr+fl
    fa=[(1.4,6.0,F,4.0),(8.0,12.6,F,4.0)];r,L=FA.repere((-X0,0),(X0,0));fn=lambda a:arc_h(a-X0)+.42
    tympan(B,r,0,14.,-.3,fn,BRQ,0,fa,(BRB,0),ep=ep,n=n*2);P2=[(x,z+.42+.05) for x,z in((x,arc_h(x)) for x,_ in A0)]
    for (xa,za),(xb,zb) in zip(P2,P2[1:]): B.barre((xa,.14,za),(xb,.14,zb),N3(u3((za-zb,0,xb-xa))),.42,.12,PIE,0,True)
    if B.loin: [FA_(B,r,*t,-.02,.02,'ind_noir','Z') for t in fa]
    else:
        for a,b_ in((0.,.85),(6.55,7.45),(13.15,14.)): FA_(B,r,a,b_,-.3,4.35,0,.16,BRQ,'xXyYZ');FA_(B,r,a-.05,b_+.05,4.35,4.55,0,.24,PIE,'xXyYzZ');FA_(B,r,a-.04,b_+.04,-.3,.7,0,.22,PIE,'xXYZ')
        FA_(B,r,1.1,12.9,4.0,4.32,-.02,.10,PIE,'xXyYZ');ens(B,r,'garage',7.,5.62,5.4,.03);[lampe_mur(B,r,x,4.95) for x in(2.6,11.4)]
        for t,s in((fa[0],-1),(fa[1],1)):      # les vantaux, replies a plat contre le mur du dedans, au-dessus de rien
            for e_ in(0,1): x=t[0]+.04 if e_==0 else t[1]-.10;f=R(r.p(x,F+.03,-ep-.05),(0,1,0),Z3);w=1.9;B.boite(f,0,w,0,3.85,0,.06,RU,'xXyYzZ',0);[B.boite(f,q0,q1,h0,h1,zz_,zz_+.03,PE,'xXyYzZ',CREM) for zz_ in(-.03,.06) for q0,q1,h0,h1 in((0,w,0,.14),(0,w,3.71,3.85),(0,w,1.9,2.04),(0,.12,.14,3.71),(w-.12,w,.14,3.71))];B.bloc(f,0,w,0,3.85,0,.06)
    # les cotes : fenetres d'atelier et contreforts ; porte de service a gauche
    for s in(1,-1):
        p,q=((X0,0),(X0,Y1)) if s>0 else ((-X0,Y1),(-X0,0));T=[(1.2+k*3.1,3.2+k*3.1,1.5,3.5) for k in range(4)]
        if s<0: T=[(1.9,3.1,F,F+2.4),(4.3,6.3,1.5,3.5),(7.4,9.4,1.5,3.5),(10.4,12.4,1.5,3.5)]
        rr,L=mur_p(B,p,q,-.3,he+.1,BRQ,T,ep,BRB);FA_(B,rr,0,L,he-.1,he+.12,0,.10,PIE,'xXyYZ')
        for i,t in enumerate(T):
            if t[2]<.1: porte(B,rr,t[0],t[1],2.4,TQ,CREM,ep);B.loin or lampe_mur(B,rr,t[1]+.45,2.4)
            else: verr(B,rr,t,i,CREM,PIE)
        if not B.loin: [(FA_(B,rr,a-.22,a+.22,-.3,he-.5,0,.18,BRQ,'xXyYZ'),FA_(B,rr,a-.27,a+.27,he-.5,he-.36,0,.24,PIE,'xXyYzZ')) for a in((.75,3.75,6.85,9.95,12.6) if s>0 else (.6,3.7,6.85,9.9,12.7))]
        if s<0: B.loin or lettre(B,rr,'motel',0,0,0) if 0 else None
    r,L=FA.repere((X0,Y1),(-X0,Y1));tb=[(2.,4.4,3.9,5.6),(5.6,8.4,3.9,5.9),(9.6,12.,3.9,5.6)];tympan(B,r,0,14.,-.3,lambda a:arc_h(a-X0)+.1,BRQ,0,tb,(BRB,0),ep=ep,n=n*2);[verr(B,r,t,i,CREM,PIE) for i,t in enumerate(tb)]
    a=X0+.42;P_=[(x*(a/X0),z-.0) for x,z in((x,arc_h(x)+.10) for x,_ in A0)];voute(B,P_,.34,Y1+.42,77,IN);[rive(B,P_,y,.08,.20,CREM,-.05) for y in(Y1+.44,)];B.loin or [B.tube([(s*(a+.07),.3,he+.04),(s*(a+.07),Y1+.42,he+.04)],.08,PE,6,CREM) for s in(-1,1)]
    if B.loin: return
    [ferme(B,[(x,arc_h(x)+.02) for x,_ in A0[::2 if not B.pres else 1]],y,.55,ROU) for y in(3.3,6.5,9.7)]
    # le sol, la fosse et ses marches
    x0,x1,y0,y1=PA;dalle_poly(B,rect(-6.95,6.95,.02,12.95),F,.2,[PA],pas=3.2,m=BE,mb=BE);zp=-1.16;ys=y0+1.8;quad(B,[(x0,ys-.3,zp),(x1,ys-.3,zp),(x1,y1,zp),(x0,y1,zp)],Z3,BE,bute=True)
    for Q,nn in(([(x0,y1,zp),(x0,y0,zp),(x0,y0,F),(x0,y1,F)],(1,0,0)),([(x1,y0,zp),(x1,y1,zp),(x1,y1,F),(x1,y0,F)],(-1,0,0)),([(x1,y1,zp),(x0,y1,zp),(x0,y1,F),(x1,y1,F)],(0,-1,0)),([(x0,y0,zp),(x1,y0,zp),(x1,y0,F),(x0,y0,F)],(0,1,0))): quad(B,Q,nn,CR,bute=True)
    [bx(B,SOL,x0,x1,y0+.3*i,y0+.3*(i+1),zp,F-.2*(i+1),BE,'YZ',0,True) for i in range(5)]
    [bx(B,SOL,*q,F-.02,F+.012,RU,'xXyYZ') for q in((x0-.12,x0,y0-.12,y1+.12),(x1,x1+.12,y0-.12,y1+.12),(x0,x1,y1,y1+.12))]
    # le pont : deux colonnes, quatre bras sous la voiture
    X_,Y_=-3.3,4.7
    for s in(-1,1):
        bx(B,SOL,X_+s*1.55-.16,X_+s*1.55+.16,Y_-.2,Y_+.2,F,3.5,PE,'xXyYZ',ROU,True);bx(B,SOL,X_+s*1.55-.3,X_+s*1.55+.3,Y_-.4,Y_+.4,F,F+.05,PE,'xXyYZ',ACI);bx(B,SOL,X_+s*1.40-.12,X_+s*1.40+.12,Y_-.3,Y_+.3,2.05,2.42,PE,'xXyYzZ',TUR,True)
        for e_ in(-1,1): p=u3((X_+s*1.3,Y_+e_*.2,2.24));q=u3((X_+s*.62,Y_+e_*1.05,2.24));B.barre(p,q,Z3,.12,.12,PE,TUR,True);bx(B,SOL,q[0]-.12,q[0]+.12,q[1]-.12,q[1]+.12,2.24,2.64,PE,'xXyYzZ',NO,True)
    bx(B,SOL,X_-1.6,X_+1.6,Y_-.06,Y_+.06,3.5,3.62,PE,'xXyYzZ',ROU)
    for m,P,N,U,I_ in lod('transport/pret/tv_kit','tv_citadine','near' if B.pres else 'moyen'): B.tri(m,np.stack([X_-P[:,1],Y_+P[:,0],P[:,2]+2.42],1),np.stack([-N[:,1],N[:,0],N[:,2]],1),U,0,I_)
    B.bloc(SOL,X_-.86,X_+.86,Y_-2.2,Y_+2.2,2.75,3.6)
    # la mezzanine et son escalier
    zm=3.0;dalle_poly(B,rect(-6.75,6.75,9.2,12.75),zm,.16,(),pas=3.4,m=PLA,mb=BH);[(pot(B,x,9.35,F,zm-.16,.2),) for x in(-6.55,-2.2,2.2,5.2)];ba(B,(-6.75,9.3,zm-.26),(6.75,9.3,zm-.26),.16,.24);garde(B,[(-6.7,9.26,zm),(5.35,9.26,zm)]);volee(B,(6.05,3.75,F),(0,1),5.45,zm-F,1.2,(1,0),PLA)
    # l'etabli, le panneau d'outils, le rayonnage des pneus, l'armoire rouge
    bx(B,SOL,-6.2,-2.6,12.0,12.68,F+.84,F+.92,PLA,'xXyYzZ');[bx(B,SOL,x-.05,x+.05,12.06,12.62,F,F+.84,PE,'xXyY',TUR) for x in(-6.1,-4.4,-2.7)];bx(B,SOL,-6.1,-2.7,12.1,12.6,F+.25,F+.29,PLA,'xXyYzZ');B.bloc(SOL,-6.2,-2.6,12.,12.7,F,F+.92);bx(B,SOL,-5.9,-2.9,12.66,12.71,F+1.25,F+2.15,TQ,'xXyYz')
    if B.pres:
        for i in range(9): x=-5.7+.33*i;h=.28+.06*(i*5%4);bx(B,SOL,x-.02,x+.02,12.63,12.66,F+1.95-h,F+1.95,PE,'xXyz',ACI);bx(B,SOL,x-.05-.01*(i%3),x+.05+.01*(i%3),12.62,12.66,F+1.88,F+1.98,PE,'xXyzZ',(ACI,ROU)[i%2])
        bx(B,SOL,-3.5,-3.1,12.2,12.5,F+.92,F+1.12,PE,'xXyYZ',ROU);B.tour((-5.6,12.3,F+.92),[(.12,0),(.12,.05),(.05,.08),(.05,.2),(.10,.22),(.10,.3),(0,.3)],PE,8,ACI)
    bx(B,SOL,-1.9,-.9,12.15,12.7,F,F+1.5,RU,'xXyYZ',0,True);[bx(B,SOL,-1.86,-.94,12.13,12.15,F+.12+.27*i,F+.35+.27*i,PE,'xXyzZ',CREM if i==4 else ROU) for i in range(5)]
    for k in(0,1): bx(B,SOL,1.2,4.9,12.0,12.6,F+.35+.85*k,F+.39+.85*k,PE,'xXyYzZ',TUR)
    [bx(B,SOL,x-.03,x+.03,y-.03,y+.03,F,F+2.0,PE,'xXyYZ',TUR) for x in(1.2,3.05,4.9) for y in(12.03,12.57)];B.bloc(SOL,1.2,4.9,12.,12.6,F,F+2.)
    if B.pres: [B.tube([(1.45+.24*i+(.12 if i>6 else 0),12.3,F+.72+.85*k),(1.63+.24*i+(.12 if i>6 else 0),12.3,F+.72+.85*k)],.32,PE,14,NO) for k in(0,1) for i in range(13)]
    # en haut : deux rangees de caisses basses le long du mur
    [bx(B,SOL,-5.6+1.15*i,-4.6+1.15*i,11.9,12.65,zm,zm+.62,BH,'xXyYZ',0,True) for i in range(4)]
    B.dedans.append((-6.7,.4,6.7,12.7,-1.2,7.));[lampe(B,x,y,z,1.8,11.) for x,y,z in((-3.3,1.9,6.),(3.2,5.,6.),(-3.3,7.6,6.),(-3.,11.,2.8),(3.,11.,2.8),(0.,11.,6.2))]
# ---------------------------------------------------------------- 3. le motel : en L, six chambres, galerie sur poteaux, deux escaliers, toit de tuiles
def lit(B,x,y,z,a,k=0):
    """a simple bed against the wall (head at +y), a blanket, a bedside table with its lamp"""
    r=sols(x,y,z,a);bx(B,r,-.7,.7,-1.95,0,.18,.34,BH,'xXyY');bx(B,r,-.7,.7,-1.95,-.04,.34,.54,CRW,'xXyYZ');bx(B,r,-.72,.72,-1.97,-.62,.36,.57,(TQ,RU)[k%2],'xXyYZ');bx(B,r,-.55,.55,-.52,-.12,.54,.66,CRW,'xXyYZ');bx(B,r,-.78,.78,-.05,.0,.0,1.05,BH,'xXyYZ');bx(B,r,.88,1.3,-.42,-.02,0,.52,BH,'xXyYZ');B.bloc(r,-.72,1.3,-1.97,0,0,.55)
    if B.pres: B.tour(r.p(1.09,-.22,.52),[(.07,0),(.03,.04),(.03,.2)],PE,6,CREM);B.tour(r.p(1.09,-.22,.70),[(.15,0),(.09,.2),(0,.2)],PE,8,ROU)
def meuble(B,x,y,z,a):
    """a chest of drawers with a mirror, a stool"""
    r=sols(x,y,z,a);bx(B,r,-.55,.55,-.48,0,.08,.86,BH,'xXyYzZ');bx(B,r,-.58,.58,-.5,0,.86,.9,CRW,'xXyYzZ');[bx(B,r,-.5,.5,-.5,-.48,.14+.24*i,.34+.24*i,PLA,'xXyzZ') for i in range(3)];bx(B,r,-.36,.36,-.04,0,1.1,1.9,BH,'xXyYzZ');bx(B,r,-.31,.31,-.05,-.04,1.15,1.85,PE,'xXyzZ',FA.T_GRIS);B.bloc(r,-.55,.55,-.48,0,0,.9)
def motel(B):
    F=.04;ZE=3.0;zm=6.27;ep=.22;pe=1.13/2.8;zr=7.4;P=PL.BAT['motel']['P'];S1=(PIB,CR)
    ext=[((0.,-15.2),(5.6,-15.2)),((5.6,-15.2),(5.6,-5.6)),((5.6,-5.6),(12.,-5.6)),((12.,-5.6),(12.,0.)),((12.,0.),(0.,0.)),((0.,0.),(0.,-15.2))]
    d=lambda a,z:(a,a+1.12,z,z+2.38);w=lambda a,z,l=1.5:(a,a+l,z+.86,z+2.2)
    TT=[[w(2.05,z) for z in(F,ZE)],[q for z in(F,ZE) for q in(d(1.0,z),w(2.75,z),d(5.8,z),w(7.55,z))],[q for z in(F,ZE) for q in(d(2.4,z),w(4.2,z))],[w(2.05,z) for z in(F,ZE)],[q for z in(F,ZE) for q in(w(2.,z),w(8.2,z,1.))],[q for z in(F,ZE) for q in(w(7.2,z,1.2),w(12.,z,1.2))]]
    num=[1,2,3]
    for i,((p,q),T) in enumerate(zip(ext,TT)):
        r,L=mur_p(B,p,q,-.3,zm,CR,T,ep,IN);por=sorted({(t[0],t[1]) for t in T if t[2] in(F,)and t[3]-t[2]>2.3});X=[0.,*[v for a,b_ in por for v in(a-.09,b_+.09)],L]
        [FA_(B,r,a-(.05 if a==0 and i in(0,3,4,5) else 0),b_+(.05 if b_==L and i in(3,4,5,2) else 0),-.35,.72,0,.055,BRQ,'xXYZ') for a,b_ in zip(X[::2],X[1::2])]
        if B.loin: [FA.vitre(B,r,*t,.03,(i,0)) for t in T if t[3]-t[2]<2.]
        else:
            for k,t in enumerate(T):
                if t[3]-t[2]>2.:
                    porte(B,r,t[0],t[1],t[3]-t[2],(TQ,RU)[t[2]>1],CREM,ep,t[2]);e_=t[2]>1;j={(1,1.0):1,(1,5.8):2,(2,2.4):3}[(i,t[0])]+3*e_;lettre(B,r,'n%d'%j,t[1]+.33,t[2]+1.75,.32,.03);lampe_mur(B,r,t[0]-.35,t[2]+2.1)
                else: fen(B,r,t,k+i,CREM)
        if i in(0,3):      # les pignons
            G_=[(0,zm,0),(5.6,zm,0),(2.8,zr,0)];B.face(r,G_,CR);B.bute([r.p(*g) for g in G_]);B.loin or (B.face(r,[(a,b_,-ep) for a,b_,_ in G_[::-1]],CR),ens(B,r,'motel',2.8,5.86,3.6,.02) if i==0 else ens(B,r,'motel',2.8,5.86,3.6,.02))
    # le toit : deux longs versants qui couvrent la galerie, noue et aretier
    z_=lambda k:zr-k*pe;o=.62;Yb,Xr=-15.2-.55,12.55;K=(2.8,-2.8,zr);e1,e2=z_(2.8+o),z_(4.95)
    Q_=[[(-o,Yb,e1),(-o,o,e1),K,(2.8,Yb,zr)],[(-o,o,e1),(Xr,o,e1),(Xr,-2.8,zr),K],[(7.75,Yb,e2),(7.75,-7.75,e2),K,(2.8,Yb,zr)],[(7.75,-7.75,e2),(Xr,-7.75,e2),(Xr,-2.8,zr),K]];[nap(B,q,BH,.13,TUI) for q in Q_]
    if not B.loin:
        riv_=lambda a,b_,up=Z3:B.barre(u3(a)-(0,0,.08),u3(b_)-(0,0,.08),up,.07,.24,PE,CREM,True)
        [riv_(*q) for q in(((-o,Yb,e1),(-o,o,e1)),((-o,o,e1),(Xr,o,e1)),((7.75,Yb,e2),(7.75,-7.75,e2)),((7.75,-7.75,e2),(Xr,-7.75,e2)),((-o,Yb,e1),(2.8,Yb,zr)),((7.75,Yb,e2),(2.8,Yb,zr)),((Xr,o,e1),(Xr,-2.8,zr)),((Xr,-7.75,e2),(Xr,-2.8,zr)))];[B.barre(u3(a)+(0,0,.05),u3(b_)+(0,0,.05),Z3,.24,.10,RU,0,True) for a,b_ in(((2.8,Yb,zr),K),(K,(Xr,-2.8,zr)),((-o,o,e1),K))]
    # la cheminee de brique, dans l'angle
    bx(B,SOL,.75,1.75,-1.75,-.75,5.6,8.7,BRQ,'xXyY',0,True);bx(B,SOL,.67,1.83,-1.83,-.67,8.7,8.86,PIE,'xXyYzZ');B.loin or [B.tour((1.05+.4*i,-1.25,8.86),[(.13,0),(.15,.35),(.0,.35)],BRQ,8) for i in(0,1)]
    # la galerie de l'etage, ses poteaux, ses rails, ses deux escaliers
    dalle_poly(B,rect(5.55,7.2,-15.2,-5.6),ZE,.2,(),pas=3.4,m=BE,mb=CR);dalle_poly(B,rect(7.2,12.,-7.2,-5.55),ZE,.2,(),pas=3.4,m=BE,mb=CR)
    if not B.loin: [B.barre(a,b_,Z3,.05,.26,PE,ROU,True) for a,b_ in(((7.22,-15.2,ZE-.1),(7.22,-7.2,ZE-.1)),((7.2,-7.22,ZE-.1),(12.,-7.22,ZE-.1)),((5.6,-15.22,ZE-.1),(7.22,-15.22,ZE-.1)),((12.02,-7.22,ZE-.1),(12.02,-5.6,ZE-.1)))]
    zh=lambda k:z_(k)-.16
    for x,y in[(7.08,-15.08),(7.08,-12.45),(7.08,-9.8),(7.08,-7.08),(9.5,-7.08),(11.9,-7.08)]:
        B.barre((x,y,-.2),(x,y,zh(4.28)),X3,.14,.14,PE,CREM,False);B.bloc(SOL,x-.07,x+.07,y-.07,y+.07,-.2,zh(4.28),'xXyY')
        if B.pres: [B.barre((x,y,z-.45),u3((x,y,z-.45))+u3(k)*.42+(0,0,.42),(0,0,1) if 0 else N3(np.cross(k,Z3)),.05,.07,PE,CREM,False) for z in(ZE-.2,zh(4.28)) for k in(((0,1,0),(0,-1,0)) if x<7.1 and y<-7.2 else ((1,0,0),(-1,0,0)))]
    garde(B,[(7.08,-15.08,ZE),(7.08,-7.08,ZE),(11.9,-7.08,ZE)]);volee(B,(6.36,-20.,0.),(0,1),4.8,ZE,1.36);volee(B,(16.8,-6.36,0.),(-1,0),4.8,ZE,1.36)
    if B.loin: return
    ens(B,R((7.24,-11.2,0),(0,1,0),Z3),'acc',0,ZE-.1,1.7,.0) if 0 else None
    # dedans : planchers, plafonds, cloisons, lits
    for z,mb in((F,BE),(ZE,CR)):
        mb=IN if z>1 else BE;dalle_poly(B,rect(.05,5.58,-15.15,0.),z,.2,(),pas=3.4,m=PLA,mb=mb);dalle_poly(B,rect(5.58,11.95,-5.58,0.),z,.2,(),pas=3.4,m=PLA,mb=mb)
        h=z+(2.76 if z<1 else 2.72);cl2(B,(.2,-10.4),(5.4,-10.4),z,h,IN,IN);cl2(B,(.2,-5.6),(5.6,-5.6),z,h,IN,IN);cl2(B,(5.5,-5.4),(5.5,-.2),z,h,IN,IN,(3.6,),.14,1.2,2.38)
        e_=z>1;lit(B,1.6,-10.62,z,0,e_);lit(B,1.6,-5.82,z,0,1-e_);lit(B,9.4,-.26,z,0,e_);meuble(B,.26,-13.4,z,90);meuble(B,.26,-8.9,z,90);meuble(B,11.74,-2.7,z,-90)
        bx(B,SOL,.3,1.1,-3.6,-1.9,z,z+.58,CRW,'xXyYZ',0,True);bx(B,SOL,.4,1.0,-3.5,-2.0,z+.585,z+.59,PE,'Z',TUR);bx(B,SOL,2.4,3.1,-.72,-.24,z+.72,z+.9,CRW,'xXyYzZ',0,True);bx(B,SOL,2.65,2.85,-.6,-.3,z,z+.72,CRW,'xXyY')      # la baignoire et le lavabo
        [lampe(B,x,y,h-.02,1.1,6.5) for x,y in((2.9,-12.8),(2.9,-8.),(2.9,-2.8),(8.4,-2.8))]
    plaf=5.74;[quad(B,[(a,d_,plaf),(b_,d_,plaf),(b_,c,plaf),(a,c,plaf)],(0,0,-1),IN,bute=True) for a,b_,c,d_ in((.1,5.5,-15.1,-.1),(5.5,11.9,-5.5,-.1))]
    B.dedans+=[(.0,-15.2,5.6,0.,F,5.8),(5.6,-5.6,12.,0.,F,5.8)]
# ---------------------------------------------------------------- 4. le sol, d'un seul morceau : bitume et beton au meme niveau, sans superposition
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);ru,da,bat,tot=Z_['ru'],Z_['da'],Z_['bat'],Z_['tot'];pe=lambda c:float(PL.pente(*c[:2]));p=4. if B.pres else 8. if B.moyen else 40.
    def pose_(G,m,z=0.,t=0,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)
    BA_=sh.box(-60,-31.4,60,-17.);pose_(ru.intersection(BA_),BI,pas=2. if B.pres else 4.);pose_(ru.difference(BA_),BI);pose_(sh.union_all([da,bat.buffer(.0).difference(bat.buffer(-.4))]).difference(sh.Polygon()),BE)
    if B.loin: return
    for g in sh.get_parts(tot.segmentize(3.)):
        c=list(sh.geometry.polygon.orient(g).exterior.coords)
        for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],pe(a)-.6),(*b_[:2],pe(b_)-.6),(*b_[:2],pe(b_)),(*a[:2],pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),BE)
    tr=lambda *q:quad(B,[(q[0],q[2],.014),(q[1],q[2],.014),(q[1],q[3],.014),(q[0],q[3],.014)],Z3,CRW)
    [tr(a,b_,v-.05,v+.05) for a,b_,v in PL.BAIES];[tr(u-.05,u+.05,1.4,6.6) for u in(5.3,8.1,10.9)];u0,u1,v0,v1=PL.CITERNE;[tr(*q) for q in((u0,u1,v0,v0+.1),(u0,u1,v1-.1,v1),(u0,u0+.1,v0+.1,v1-.1),(u1-.1,u1,v0+.1,v1-.1))]
    for u,s in((-21.5,1),(14.5,-1)): tr(u-.09,u+.09,-15.6,-13.2);FA._tri(B,[(u-.42,-14.4+1.2*s,.014),(u+.42,-14.4+1.2*s,.014),(u,-14.4+2.2*s,.014)][::s],CRW,0,Z3)
def herbe(B):
    z=np.load(D+'essai/terrain.npz');u,v,h,p=z['u'],z['v'],z['z'],z['p']
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1): I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));m=np.mean([v[k] for k in I_]);quad(B,[(u[k],v[k],h[k]) for k in I_],Z3,BI if np.mean([p[k] for k in I_])>120 and m<-26 else 'ind_herbe2')
# ---------------------------------------------------------------- 5. le petit kit : la pompe ronde des annees 1950, le grand totem des prix
def pompe(B):
    n=8 if B.pres else 4;bx(B,SOL,-.34,.34,-.24,.24,0,.10,PE,'xXyYZ',CREM);A=[math.pi*k/n for k in range(n+1)];Pf=[(.31,.10),(.31,1.15)]+[(.31*math.cos(a),1.15+.40*math.sin(a)) for a in A[1:-1]]+[(-.31,1.15),(-.31,.10)]
    for y,s in((-.21,-1),(.21,1)): Q=[(x,y,z) for x,z in Pf];FA._tri(B,Q,RU,0,(0,s,0))
    for (xa,za),(xb,zb) in zip(Pf,Pf[1:]): l=math.hypot(xb-xa,zb-za);quad(B,[(xa,.21,za),(xa,-.21,za),(xb,-.21,zb),(xb,.21,zb)],((zb-za)/l,0,-(xb-xa)/l),RU)
    B.bloc(SOL,-.32,.32,-.22,.22,0,1.55)
    if B.loin: return
    for s in(1,-1): r=R((0,-.21*s,0),(s,0,0),Z3);FA_(B,r,-.26,.26,.62,.70,0,.02,PE,'xXyYZ',CREM);FA_(B,r,-.25,.25,.72,1.36,0,.03,PE,'xXyYZ',CREM);lettre(B,r,'cad',0,1.04,.44,.034);lettre(B,r,'pom',0,.36,.34,.012)
    B.tour((0,0,1.52),[(.14,0),(.10,.06),(.10,.10)],PE,10 if B.pres else 6,CREM);c=[(.17*math.sin(a),.17-.17*math.cos(a)) for a in np.linspace(.35,math.pi,6 if B.pres else 4)];B.tour((0,0,1.60),c,'ind_lampe',12 if B.pres else 6);B.tour((0,0,1.755),[(.172,0),(.185,.01),(.185,.03),(.172,.04)],PE,12 if B.pres else 6,ROU)
    B.tube([(.31,.05,1.0),(.42,.05,1.05),(.46,.05,.75),(.44,.05,.35),(.38,.05,.3),(.36,.05,.6),(.355,.05,.95)],.018,PE,6 if B.pres else 3,NO);bx(B,SOL,.31,.39,.0,.10,.92,1.12,PE,'xXyYzZ',ACI)
def totem(B):
    for x in(-1.05,1.05): B.tube([(x,0,-.2),(x,0,7.4)],.11,PE,12 if B.pres else 6,CREM);B.bloc(SOL,x-.11,x+.11,-.11,.11,-.2,7.4,'xXyY');B.loin or B.tour((x,0,7.4),[(.16,0),(.16,.1),(.05,.2),(0,.2)],PE,8,ROU)
    bx(B,SOL,-.94,.94,-.13,.13,2.55,5.05,CRW,'xXyYzZ',0,True);bx(B,SOL,-1.55,1.55,-.16,.16,5.25,6.35,RU,'xXyYzZ',0,True);bx(B,SOL,-1.55,1.55,-.17,.17,6.35,6.45,CRW,'xXyYzZ')
    if B.loin: return
    for s in(1,-1): r=R((0,-.13*s,0),(s,0,0),Z3);lettre(B,r,'prix',0,3.8,1.84,.012);lettre(B,r.a(0,0,.03),'nom',0,5.8,3.0,.012)
    [B.tour((0,0,6.45),[(.0,0),(.5,0),(.52,.12),(.36,.34),(.0,.42)],'ind_lampe' if 0 else PE,14 if B.pres else 8,ROU)]
def lod(f,n,l):
    j=json.load(open(E_+f+'.json'));b_=open(E_+f+'.bin','rb').read();o=[]
    for p in j['assets'][n]['parts'][l]: g=lambda t,k,m:np.frombuffer(b_,t,p['n']*m,p[k]).reshape(-1,m).astype(float);o.append((p['m'],g('<u2','p',4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']),g('i1','r',4)[:,:3]/127.,g('<f4','u',2),np.frombuffer(b_,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)));MATL[p['m']]=j['mats'][p['m']];COTE[p['m']]=1.
    return o
def sans_sigle(P,U,I_,col):
    """drops the maker's badge: small bright separate pieces in the middle of the grille"""
    C=P[I_].mean(1);z=(abs(C[:,1])<.8)&(C[:,2]>1.)&(C[:,2]<2.3)&(C[:,0]>2.2);h,w=col.shape[:2];uv=U[I_].mean(1);cl=col[(uv[:,1]%1*h).astype(int)%h,(uv[:,0]%1*w).astype(int)%w].mean(-1)
    k=[tuple(q) for q in np.round(P*200).astype(int)];pa={}
    def r(a):
        while pa.setdefault(a,a)!=a: pa[a]=pa[pa[a]];a=pa[a]
        return a
    for t in I_[z]:
        for j in(1,2): pa[r(k[t[0]])]=r(k[t[j]])
    G={}
    for i in np.nonzero(z)[0]: G.setdefault(r(k[I_[i][0]]),[]).append(i)
    jete=[];inf=[]
    for g in G.values():
        Q=P[I_[g]].reshape(-1,3);e=np.ptp(Q,axis=0);cm=float(np.median(cl[g]));inf.append((len(g),e.round(2).tolist(),Q.mean(0).round(2).tolist(),round(cm)))
        if e[1]<.55 and e[2]<.42 and cm>95: jete+=g
    print('  calandre',len(I_),'triangles, morceaux clairs :',[q for q in inf if q[3]>95][:9],'otes',len(jete));return np.delete(I_,jete,0)
def camion(B):
    """the tanker: a real tractor (badge off, red paint) and its tank trailer with the name of the station"""
    from PIL import Image
    l='near' if B.pres else 'moyen' if B.moyen else 'far';f=D+'pret/pp_camion_col.webp';a=np.asarray(Image.open(E_+'transport/pret/tv_tracteur_col.webp').convert('RGB'),float)
    if not os.path.exists(f): r_,g,bl=a[...,0],a[...,1],a[...,2];bb=(bl>r_+18)&(bl>g+10);q=bl/np.median(bl[bb]);ro=np.stack([178*np.clip(q,.25,1.35),38*np.clip(q,.25,1.6),32*np.clip(q,.25,1.6)],-1);k=np.clip((bl-np.maximum(r_,g)-8)/20,0,1)[...,None];Image.fromarray(np.clip(a*(1-k)+ro*k,0,255).astype('u1')).save(f,quality=88,method=5)
    for m,P,N,U,I_ in lod('transport/pret/tv_kit','pr_tracteur',l): MATL['ind_tv_pp_camion']=dict(MATL[m],couleur='pp_camion_col.webp');COTE['ind_tv_pp_camion']=1.;B.tri('ind_tv_pp_camion',P+(3.7,0,0),N,U,0,sans_sigle(P,U,I_,a))
    for m,P,N,U,I_ in lod('transport/pret/tv_kit','tf_citerne',l): B.tri(m,P-(2.,0,0),N,U,0,I_)
    for s in(1,-1):
        r=R((-2.,-s*.93,0),(s,0,0),Z3)
        if not B.loin: FA_(B,r,-2.4,2.4,1.90,2.62,-.10,.05,RU,'xXyYzZ');lettre(B,r,'nom',0,2.26,4.6,.06)
    B.bloc(SOL,3.9,6.7,-1.25,1.25,.2,3.9);B.bloc(SOL,.3,3.9,-1.2,1.2,0,1.2);B.bloc(SOL,-6.4,2.4,-.98,.98,.95,3.05);B.bloc(SOL,-5.9,-2.6,-1.,1.,0,1.1)
KIT=dict(pp_pompe=pompe,pp_totem=totem,pp_camion=camion);BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            for q in('manoir/pret/ml_kit_meubles','place_cm/pret/cm_kit'):
                for n_,a in json.load(open(E_+q+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or not o.startswith('ml_') or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_lit_fer':.6}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(station=station,garage=garage,motel=motel,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pp_kit' if n=='kit' else 'entrepot_pp_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pp_'+n,rentre(avec(n,TOUS.get(n,herbe))),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
