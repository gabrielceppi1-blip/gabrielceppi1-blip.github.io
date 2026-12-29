"""bat_fs.py [vite] [noms] : les batiments de FORT-SILENCE d'apres plan_fs.py -> pret/entrepot_fs_*.json/.bin (py.sh bat_fs.py). ORIG : origine locale (u,v,z,tour) de chaque piece."""
from lib_fs import *
A16=rd(11.25);HF=.7
# ---------- 1. la grande tour ----------
ESC=(9,1);PORTES_D={12:2.2,4:2.,8:1.8,14:1.8}
def secteur(k):
    def f(B):
        y=lambda r_:r_*math.tan(A16);Z=F.ZD;RI,RD,RC=F.RI,F.RD,F.RC;q=random.Random(k);tr=(13.46,17.34,-1.94,1.94)
        for l in range(4):
            z=Z[l];dalle_poly(B,[(RI if l else RI-.02,-y(RI)),(RD,-y(RD)),(RD,y(RD)),(RI if l else RI-.02,y(RI))],z,.3 if l else 1.2,[tr] if k in ESC and l else [],PV,PI_,2.2)
            if l==3: break
            zt=Z[l+1]-.3;s=y(RI)
            o=[(s-1.25,s+1.25,z,z+3.2,'p')] if l==0 else [(s-1.25,s+1.25,z+.95,z+3.2,'f')];mp(B,(RI,s),(RI,-s),z,zt,.75,o,PI_,g=k+l,ch=.5,l=.3)
            s=y(RC);T=[(s-.75,s+.75,z,z+2.5,'p')] if k in ESC or (k+l)%3!=1 else [(s-1.6,s-.2,z,z+2.5,'p'),(s+.5,s+1.7,z+1.,z+2.2,'f')]
            if not(k not in ESC and (k*3+l)%7==0): mp(B,(RC,s),(RC,-s),z,zt,.42,T,VI if (k+l)%2 else PI_,VI,g=k*3+l)
            s=y(RD);T=[]
            if l==0: T=[(s-PORTES_D[k]/2,s+PORTES_D[k]/2,z,z+2.9,'p')] if k in PORTES_D else [(s-1.9,s-1.55,z+1.05,z+2.7,'s'),(s+1.5,s+1.85,z+1.05,z+2.7,'s')]
            elif k in ESC: T=[(s-.2,s+.2,z+1.,z+2.7,'s')]
            elif l==1: T=[(s-1.9,s-.8,z+.95,z+2.7,'f'),(s+.8,s+1.9,z+.95,z+2.7,'f')]
            else: T=[(s-1.,s+1.,z+.95,z+3.1,'f')] if k%2 else [(s-2.2,s-1.2,z+.95,z+2.6,'f'),(s+1.1,s+2.1,z+.95,z+2.6,'f')]
            r=mp(B,(RD,-s),(RD,s),z if l else -1.6,zt+.3,1.2,T,PI_,VI,g=k*5+l,bande=[zt+.02])
            if k in ESC or k-1 in ESC or (k*5+l*3)%4==0:       # a wall across the ring of rooms, with its way through
                a=(RC*C_(-A16)*1.01,RC*S__(-A16)*1.01);a=(RC+.42,-y(RC+.42));b_=(RD-1.2,-y(RD-1.2));L=math.dist(a,b_);mp(B,a,b_,z,zt,.4,[] if k in ESC or k-1 in ESC else [(L/2-.7,L/2+.7,z,z+2.4,'p')],VI,VI,g=k+l*7)
            B.pres and (k*2+l)%3==0 and B.lampes.append((11.2,0.,z+3.1,(2.2,1.75,1.15),9.,False))
            B.pres and k%2==0 and B.lampes.append((15.4,0.,z+3.,(2.,1.7,1.2),8.,False))
            if B.pres:       # a pillar stone and its base at each pier of the gallery
                for s_ in(-1,1): B.boite(SOL,RI-.1,RI+.05,s_*y(RI)-.42,s_*y(RI)+.42,z,z+.28,PI_,"xyYZ");B.boite(SOL,RI-.1,RI+.05,s_*y(RI)-.42,s_*y(RI)+.42,z+2.,z+2.18,PI_,"xyYzZ")
                for x in(10.6,12.):  B.boite(SOL,x-.11,x+.11,-y(x),y(x),zt-.24,zt,W_,"xXz",fil='y')
        s=y(RD);r,L=repere((RD,-s),(RD,s));contrefort(B,r,0.,-1.6,9.6 if k%2 else 7.2,1.15,.95);pied(B,r,L,.02,k,1.,1.1);k in(2,6,7,11,13) and lierre(B,r,L*.5,(9.4,7.6,11.2,8.6,10.4)[k%5],L*.8,6.6,k)
        zt=Z[3];base27.creneaux(B,(RD,-s),(RD,s),zt,.6,1.,1.9,PI_,1.3,.85,sail=.3) if k not in(5,) else ruine(B,(RD,-s),(RD,s),zt,1.5,.6,PI_,k)
        s=y(RI);r=mur_bas(B,(RI,s),(RI,-s),zt,.95,.45)
        if k in(3,4,14,15,0):        # a lean-to of tiles on posts over the terrace
            h0,h1=zt+3.3,zt+2.5;a=[(10.4,-y(10.4),h0),(16.6,-y(16.6),h1),(16.6,y(16.6),h1),(10.4,y(10.4),h0)];quad(B,a,(0,0,1),TL,bute=True);quad(B,[(p[0],p[1],p[2]-.12) for p in a],(0,0,-1),W_,bute=True);[B.barre(V3(*a[i])-V3(0,0,.06),V3(*a[j])-V3(0,0,.06),(0,0,1),.16,.2,W_) for i,j in((0,3),(1,2))]
            for x,h in((10.6,h0),(16.3,h1)): y_=-y(x)+.1;B.boite(SOL,x-.1,x+.1,y_-.1,y_+.1,zt,h-.1,W_,"xXyY",fil='y');B.bloc(SOL,x-.1,x+.1,y_-.1,y_+.1,zt,h-.1,"xXyY")
        elif k in(6,11,13): ruine(B,(12.,-2.2),(15.6,-.6),zt,1.7,.5,PI_,k)
    return f
def escaliers(B,k):
    c=(15.4,0.);K=[(210,F.ZD[0])];top=17. if k==9 else F.ZD[3];Z=[*F.ZD[1:],*([top] if k==9 else [])];a=150
    for z in Z: a+=360;K+=[(a,z),(a+60,z)]
    base27.colimacon(B,c,.25,1.9,K,m=PV,mb=PI_,noyau=(F.ZD[0],top+1.));zt=F.ZD[3]
    if k==9: rot=0;ou={0.:[(1.3,zt,zt+2.4,'p')] if 0 else [], 180.:[(1.3,zt,zt+2.4,'p')],90.:[(.4,zt+1.3,zt+2.8,'s')],270.:[(.4,zt+1.3,zt+2.8,'s')]};base27.tour_murs(B,c,2.75,.6,zt,top,8,0.,ou,me=PI_,mi=VI,chaine=True,bandes=[top-.3]);base27.couronne(B,c,2.75,top,8,0.,.28,.4,.95,1.7,m=PI_);base27.anneau(B,c,2.76,top,8,0.,1.95,PV,.25);base27.rond_garde(B,c,1.98,top,-120,130,.95);B.loin or B.tube([(c[0]+2.2,0,top),(c[0]+2.2,0,top+5.4)],.05,PE,6,GRIS);[B.boite(R((c[0]+2.2,0,top+3.8),(0,1,0),(0,0,1)),.05,2.1,0,1.3,-.01,.01,'ind_toile',"zZ",ORANGE)] if not B.loin else 0;B.lampes+=[(c[0]-1.3,0,zt+2.6,(2.,1.6,1.),7.,False)] if B.pres else []
    else:
        for x,y_ in((-2.,-2.),(2.,-2.),(2.,2.),(-2.,2.)): B.boite(SOL,c[0]+x-.1,c[0]+x+.1,y_-.1,y_+.1,zt,zt+2.5,W_,"xXyY",fil='y');B.bloc(SOL,c[0]+x-.1,c[0]+x+.1,y_-.1,y_+.1,zt,zt+2.5,"xXyY")
        base27.cone_toit(B,c,2.2,zt+2.5,1.7,4,0.,.35,TL,fleche=False);[mur_bas(B,p,q,zt,1.,.3) for p,q in(((17.6,-2.1),(17.6,2.1)),((13.6,-2.35),(17.6,-2.35)),((17.6,2.1),(13.6,2.1)))]
def ronde(B):
    for k in range(16): pose(B,secteur(k),0,0,0,22.5*k)
    for k in ESC: pose(B,lambda q,k=k:escaliers(q,k),0,0,0,22.5*k)
    # the court: paved, with a round eye of light and a stair to the hall below
    P=[((F.RI/C_(A16))*C_(A16*(2*i+1)),(F.RI/C_(A16))*S__(A16*(2*i+1))) for i in range(16)];oc=(-1.9,1.9,-1.9,1.9);es=(-2.4,2.3,-5.15,-3.3);dalle_poly(B,P,.3,.4,[oc,es],PV,PI_,2.)
    Q=[(-1.9,-1.9),(-1.9,1.9),(1.9,1.9),(1.9,-1.9)];[mur_bas(B,Q[i],Q[(i+1)%4],.3,(.9,.7,.9,.45)[i],.4,PI_) for i in range(4)];[mur_bas(B,p,q,.3,.85,.3,VI) for p,q in(((-2.4,-3.3),(2.3,-3.3)),((2.3,-3.3),(2.3,-5.15)),((2.3,-5.15),(-2.4,-5.15)))]
    marches(B,(3.4,-4.22,F.ZT),(-1,0),5.8,.3-F.ZT,1.75,PV,PI_,plein=True)
    noeud(B,(0,0),[math.degrees(math.atan2(n[1]-F.DON[1],n[0]-F.DON[0]))%360 for n in(F.N1,F.N3)],6.5,puits=0,extra=(0,22,82,110,138,215,240,265,292,318,342),zc=-.1,couv=False,g=4)
    for a in(40,140,222,318):        # pillars of the hall below, light bags of the court above
        x,y=4.3*C_(rd(a)),4.0*S__(rd(a));y=max(y,-2.6);B.boite(sols(x,y,0,a),-.42,.42,-.42,.42,F.ZT,-.1,PI_,"xXyY");B.bloc(sols(x,y,0,a),-.42,.42,-.42,.42,F.ZT,-.1,"xXyY");B.loin or [B.boite(sols(x,y,0,a),-.56,.56,-.56,.56,*z,PI_,"xXyYzZ") for z in((F.ZT,F.ZT+.35),(-.55,-.1))]
    ruine(B,(-7.6,2.),(-4.2,5.6),.3,1.7,.5,PI_,3);ruine(B,(4.,6.2),(6.6,3.),.3,1.5,.5,PI_,6);pierres(B,-5.,5.4,.3,1.4,1.4,9,.6,2);pierres(B,5.8,-4.6,.3,1.2,1.6,8,.6,3);B.pres and [touffe(B,x,y,.3,.9,3) for x,y in((-6.6,1.6),(-8.4,-2.2),(6.8,5.4),(3.6,7.4),(-2.6,8.),(8.2,-1.2),(-5.6,-6.2),(1.8,-7.6))]
# ---------- 2. le mur d'enceinte ----------
SEG={0:dict(a=4.2,b=5.,niches=(9.,14.5),esc=(16.5,1)),1:dict(a=5.,niches=(9.,21.5),esc=(11.6,1)),2:dict(b=4.6,niches=(5.,),breche=F.BRECHE[1:],esc=None),3:dict(a=4.6,niches=(8.,26.5),esc=(11.,1)),4:dict(b=4.4,niches=(7.5,22.5),portail=.4786),5:dict(a=4.4,niches=(8.,13.5,25.5),esc=None),6:dict(b=5.8,niches=(5.5,11.,22.),esc=(13.4,1)),7:dict(a=5.8,niches=(10.5,),esc=(13.5,1)),8:dict(niches=(7.,),portail=None),9:dict(a=14.,b=1.4,niches=(18.5,24.,35.),esc=(26.,1))}
SEG[8]['portail']=math.dist(F.MUR[8],F.PW)/math.dist(F.MUR[8],F.MUR[9]);SEG[8]['b']=0.
def rempart(B,i):
    p,q=F.MUR[i],F.MUR[(i+1)%len(F.MUR)];r,L=repere(p,q);o=SEG[i];a,b_=o.get('a',0.),L-o.get('b',0.);H=F.HR;E=F.EPR;br=o.get('breche');po=o.get('portail');po=po and po*L;xy=lambda x,d=0.:tuple(r.p(x,0,d)[:2])
    for x0,x1 in(((a,br[0]),(br[1],b_)) if br else ((a,b_),)):
        me=[x for x in np.arange(x0+2.6,x1-1.,4.4)];T=[(x-.17,x+.17,1.1,2.6,'s') for x in me if not po or abs(x-po)>3.2];N=[(x-1.35,x+1.35,-.3,3.5,'p') for x in o['niches'] if x0+1.6<x<x1-1.6]
        if po and x0<po<x1: T.append((po-1.5,po+1.5,F.ZT,F.ZT+2.9,'p'));N.append((po-1.5,po+1.5,F.ZT,F.ZT+2.95,'p'))
        f=lambda l:[(t[0]-x0,t[1]-x0,*t[2:]) for t in l];mp(B,xy(x0),xy(x1),-4.8,H,1.2,f(T),PI_,VI,i*3,dos=False,bande=[H-.4]);r2=R(r.p(x0,0,-E),-r.x,r.y);l=x1-x0
        mp(B,xy(x1,-E),xy(x0,-E),-4.8 if po else -.6,H,E-1.2,[(x1-t[1],x1-t[0],*t[2:]) for t in N],VI if i%2 else PI_,VI,i*5+1,dos=False)
        dalle_poly(B,[xy(x0,-E),xy(x0,0),xy(x1,0),xy(x1,-E)],H,.0,(),PV);base27.creneaux(B,xy(x0),xy(x1),H,.5,1.,1.85,PI_,1.25,.8,sail=.22)
        quad(B,[r.p(x0,-4.8,.7),r.p(x1,-4.8,.7),r.p(x1,-.5,.02),r.p(x0,-.5,.02)],r.z,VI) if not po else [quad(B,[r.p(u,-4.8,.7),r.p(v,-4.8,.7),r.p(v,-.5,.02),r.p(u,-.5,.02)],r.z,VI) for u,v in((x0,po-2.1),(po+2.1,x1))]
        for j,x in enumerate(me):
            x+=2.1
            if x<x1-.8 and (not po or abs(x-po)>2.6): contrefort(B,r,x,-4.8,(3.9,3.1,4.3)[(j+i)%3],1.05,.95,VI if j%2 else PI_)
        rr=R(r.p(x0,0,0),r.x,r.y);pied(B,rr,l,-.9,i,.9,1.);pied(B,R(r.p(x1,0,-E),-r.x,r.y),l,.0,i+20,1.2,.3);q_=random.Random(i*3+int(x0))
        for x in np.arange(x0+3,x1-2,8.5): q_.random()<.62 and lierre(B,r,x+q_.uniform(-1.5,1.5),q_.uniform(3.6,6.2),q_.uniform(2.2,4.4),q_.uniform(2.6,5.),i+int(x));x_=x1-x+x0;q_.random()<.5 and all(abs(x_-n)>2.6 for n in(*o['niches'],po or -9)) and lierre(B,r2,x1-x0-(x_-x0)+0*q_.random(),4.9,2.4,q_.uniform(2.,4.),i+int(x))
        if br:       # the broken end: steps of stones
            s=1 if x0==a else -1;e=x1 if s>0 else x0;kk=random.Random(int(e))
            for j,h in enumerate((4.3,3.,2.2,1.1)): u,v=sorted((e+s*j*.85,e+s*(j+1)*.85));bloc_p(B,r,u,v,-4.8,h+kk.uniform(-.25,.25),-E+.25*(j%2),-.15*j,(PI_,VI)[j%2])
        B.pres and [B.lampes.append((*r.p(x,2.6,-E+.6),(1.9,1.6,1.1),6.,False)) for x in o['niches'] if x0<x<x1]
    if br: c=r.p(sum(br)/2,0,-1.4);butte(B,4.6,3.6,.9,VI,3,c[0],c[1],-.35,True);pierres(B,c[0],c[1],.1,4.6,5.,26,.8,2);pierres(B,*r.p(sum(br)/2,0,5.)[:2],-1.7,3.5,2.6,14,.8,6)
    if o.get('esc'): x,s=o['esc'];f=r.p(x,0,-E-.8);marches(B,(f[0],f[1],.0),r.x*s,7.6,H,1.6,PV,VI,plein=True,z0=-.6);e=r.p(x+s*8.3,0,-E-.8);bloc_p(B,R(r.p(x+s*8.35,0,0),r.x,r.y),-.75,.75,-.6,H,-E-1.6,-E,VI,"xXyYzZ")
    if i==5:         # a way of planks from the wall down to the upper floor of the barracks
        z1=3.72;g=rd(F.CASERNE[2]);t0=(F.CASERNE[0]+2.5*C_(g)-4.75*S__(g),F.CASERNE[1]+2.5*S__(g)+4.75*C_(g));k=(V3(*t0,0)-V3(*p,0))@r.x;h=r.p(k,0,-E);d=V3(t0[0]-h[0],t0[1]-h[1],z1-H);l=np.linalg.norm(d);R_=R((h[0],h[1],H),N3(d),N3(np.cross(N3(d),(0,0,1)))*-1.);w=.8;Q=[tuple(R_.p(x,y,0)) for x,y in((-.2,-w),(l+.1,-w),(l+.1,w),(-.2,w))];quad(B,Q,(0,0,1),W_,bute=True);quad(B,[(a,b_,c-.12) for a,b_,c in Q],(0,0,-1),W_,bute=True);[base27.rambarde(B,[Q[i_],Q[j_]],1.) for i_,j_ in((0,1),(3,2))]
def bastion(B):
    p8,p9,p0=F.MUR[8],F.MUR[9],F.MUR[10];r1,l1=repere(p8,p9);r2,l2=repere(p9,p0);A=tuple(r1.p(l1-13.5,0,-F.EPR)[:2]);V=tuple((V3(*r1.p(l1,0,-F.EPR))+V3(*r2.p(0,0,-F.EPR)))[:2]/2);C=tuple(r2.p(14.,0,-F.EPR)[:2]);E=(-37.2,-27.6);dalle_poly(B,[A,(p9[0]+.4,p9[1]+.6),C,E],5.02,.4,(),PV,PI_,2.2)
    for a,b_,g in((E,A,1),(C,E,2)): L=math.dist(a,b_);mp(B,a,b_,-.5,4.65,.8,[(L*.27-1.3,L*.27+1.3,-.3,3.4,'p'),(L*.74-1.3,L*.74+1.3,-.3,3.4,'p')],PI_,VI,g);r=mur_bas(B,a,b_,5.02,.7,.5,VI);lierre(B,r,L/2,5.6,2.6,3.4,g)
    B.boite(SOL,-45.6,-44.6,-30.4,-29.4,-.5,4.65,PI_,"xXyY");B.bloc(SOL,-45.6,-44.6,-30.4,-29.4,-.5,4.65,"xXyY");rr=repere(p9,p0)[0];mp(B,tuple(rr.p(1.4,0)[:2]),tuple(rr.p(14.,0)[:2]),-4.8,5.,1.2,[(4.,4.35,1.1,2.6,'s'),(9.,9.35,1.1,2.6,'s')],PI_,VI,3,bande=[4.6]);base27.creneaux(B,tuple(rr.p(0,0)[:2]),tuple(rr.p(14.,0)[:2]),5.,.5,1.,1.85,PI_,1.25,.8,sail=.22);contrefort(B,rr,6.8,-4.8,4.2,1.1,.95);contrefort(B,rr,.4,-4.8,4.6,1.6,1.2);pied(B,rr,14.,-.9,4,.9,1.)
    B.pres and B.lampes.append((-43.,-30.,3.2,(2.2,1.8,1.2),10.,False))
# ---------- 3. la porte et le pont ----------
def porte(B):
    Z=[.1,5.,9.4];ap=3.9;n=12
    for s in(-1,1):
        c=(s*6.6,1.2);fa=0. if s>0 else 180.;fi=180.-fa;ou={}
        for k in range(n):
            a=30.*k;v=ou.setdefault(a,[])
            if a==fi: v+=[(1.25,Z[0],Z[0]+2.4,'p'),(1.25,Z[1],Z[1]+2.35,'p')]
            elif a==fa: v+=[(1.25,Z[1],Z[1]+2.35,'p')]
            elif a==90.: v+=[(1.25,Z[0],Z[0]+2.4,'p'),(.9,Z[1]+1.,Z[1]+2.4,'f')]
            else: v+=[(.3,1.2,2.6,'s'),(.3,6.1,7.6,'s')] if k%2 else [(.3,2.6,3.9,'s'),(.8,6.2,7.6,'f')]
        FA=base27.tour_murs(B,c,ap,.9,-6.5,Z[2],n,0.,ou,me=PI_,mi=VI,bandes=[4.75,9.1]);base27.anneau(B,c,ap-.88,Z[0],n,0.,0,PV,.3);base27.anneau(B,c,ap-.88,Z[1],n,0.,1.74,W_,.24,W_);base27.anneau(B,c,ap+.02,Z[2],n,0.,1.74,PV,.24,W_)
        base27.colimacon(B,c,.24,1.68,[(0,Z[0]),(315,Z[1]),(360,Z[1]),(675,Z[2]),(720,Z[2])],m=PV,mb=PI_,noyau=(Z[0],10.4));base27.rond_garde(B,c,1.78,Z[2],50,300,1.);base27.rond_garde(B,c,1.78,Z[1],50,300,.95);base27.couronne(B,c,ap,Z[2],n,0.,m=PI_,sauf=(fi,));B.pres and [B.lampes.append((c[0]+1.2,c[1]+1.8,z+2.7,(2.2,1.7,1.05),8.,False)) for z in Z[:2]]
        for k,(p,q) in FA.items(): r,L=repere(p,q);quad(B,[r.p(-.2,-6.5,.7),r.p(L+.2,-6.5,.7),r.p(L,-.6,.02),r.p(0,-.6,.02)],r.z,VI);k in(8,10) and lierre(B,r,L/2,8.6 if s>0 else 6.6,L*1.6,5.,k+s)
        r=mp(B,(s*2.7,-2.2 if s>0 else 4.6),(s*2.7,4.6 if s>0 else -2.2),-6.5,9.4,.6,[((3.4 if s>0 else 3.4)-.62,(3.4)+.62,z,z+2.4,'p') for z in Z[:2]],PI_,PI_,s+4) if 0 else None
        for y0,y1 in((-2.2,.55),(1.85,4.6)): B.boite(SOL,*sorted((s*2.1,s*2.75)),y0,y1,-6.5,5.,PI_,"xXyY");B.bloc(SOL,*sorted((s*2.1,s*2.75)),y0,y1,-6.5,5.,"xXyY");B.loin or B.boite(SOL,*sorted((s*2.02,s*2.1)),y0,y1,.1,.5,PI_,"xXyYZ")
        B.boite(SOL,*sorted((s*2.1,s*2.75)),.5,1.9,2.5,5.,PI_,"xXyYz");B.bloc(SOL,*sorted((s*2.1,s*2.75)),.5,1.9,2.5,5.,"xXyYz")
    dalle_poly(B,rect(-2.8,2.8,-2.2,4.6),Z[0],.6,(),PV,PV);dalle_poly(B,rect(-2.8,2.8,-2.2,4.6),Z[1],.5,[(-.5,.5,-1.4,-.6)],W_,PI_);dalle_poly(B,rect(-2.8,2.8,-2.2,4.6),Z[2],.4,(),PV,W_)
    for (p,q),T in((((-2.8,-2.2),(2.8,-2.2)),[(.7,4.9,.1,4.3,'p'),(1.1,1.9,6.1,7.8,'f'),(3.7,4.5,6.1,7.8,'f')]),(((2.8,4.6),(-2.8,4.6)),[(.7,4.9,.1,4.3,'p'),(1.8,3.8,6.,8.,'f')])): r=mp(B,p,q,.1 if 1 else 0,Z[2],.6,T,PI_,VI,int(p[1])+7,bande=[4.75],ch=.5,l=.42);base27.creneaux(B,p,q,Z[2],.45,1.,1.8,PI_,1.1,.9,sail=.3)
    r=R((-2.8,-1.5,0),(1,0,0),(0,0,1));base27.grille(B,r,.75,4.85,3.1,4.9,0.,.3,PE,False,True) if not B.loin else 0;r=R((0,-2.2,0),(1,0,0),(0,0,1))
    if not B.loin: [base27.banniere(B,r,x,5.2,8.,.9,ROUGE,CREME,0,.12) for x in(-2.2,2.2)];[B.boite(R((s*2.02,-1.1,.1),(0,-1,0) if 0 else (-s*.18,-1,0),(0,0,1)),0,2.05,0,3.5,-.06,.06,W_,"xXyYzZ",fil='y') for s in(-1,1)]
    B.pres and B.lampes.append((0.,1.2,3.6,(2.4,1.9,1.2),10.,False));B.pres and B.lampes.append((0.,1.2,8.6,(2.2,1.8,1.2),9.,False))
    # the bridge: two arches, a deck that goes down to the outside
    y0,y1=-2.3,-19.5;w=2.3;z=lambda y:.1-2.3*(y0-y)/(y0-y1);Y=np.linspace(y0,y1,9 if not B.loin else 3)
    for a,b_ in zip(Y,Y[1:]): q=[(-w,a,z(a)),(w,a,z(a)),(w,b_,z(b_)),(-w,b_,z(b_))];quad(B,q,(0,0,1),PV,bute=True);quad(B,[(x,y,k-.7) for x,y,k in q],(0,0,-1),PI_,bute=True)
    quad(B,[(-w,-19.5,z(-19.5)),(w,-19.5,z(-19.5)),(w+.4,-21.9,-2.8),(-w-.4,-21.9,-2.8)],(0,0,1),PV,bute=True)
    for s in(-1,1):
        for j,(a,b_) in enumerate(((-2.3,-7.6),(-8.6,-12.6),(-13.6,-19.5))): d=N3(V3(0,b_-a,z(b_)-z(a)));r=R((s*w,a,z(a)),d,N3(V3(0,0,1)-d*d[2]));l=math.hypot(b_-a,z(b_)-z(a));bloc_p(B,r,0,l,-.7,(.95,.6,.95)[j] if s>0 else (.6,.95,.95)[j],*sorted((0.,(.35 if r.z[0]*s>0 else -.35))),PI_ if j%2 else VI,"xXyYzZ")
        for a,b_ in((-3.6,-9.9),(-11.7,-18.)):
            m,h=(a+b_)/2,(a-b_)/2;n_=8 if B.pres else 4;PA=[(m+h*C_(math.pi*i/n_),-5.2+S__(math.pi*i/n_)*3.1) for i in range(n_+1)]
            for (u,k),(v,l) in zip(PA,PA[1:]): quad(B,[(s*w,u,k),(s*w,v,l),(s*w,v,z(v)-.6),(s*w,u,z(u)-.6)],(s,0,0),PI_);s>0 and quad(B,[(-w,u,k),(w,u,k),(w,v,l),(-w,v,l)],(0,m-(u+v)/2,-1.6),VI)
    for a,b_ in((-2.2,-3.6),(-9.9,-11.7),(-18.,-20.4)): bloc_p(B,SOL,-w,w,b_,a,-8.5,z((a+b_)/2)-.55,VI,"xXyY");B.loin or [B.boite(SOL,*sorted((s*w,s*(w+.5))),b_+.2,a-.2,-8.5,-3.4,PI_,"xXyYZ") for s in(-1,1)]
# ---------- 4. la caserne, la chapelle ----------
def caserne(B):
    X,Y=F.CASERNE[3:];z0,z1,he,hf=.3,3.7,6.6,9.9;xr=5.6;tr=(-8.6,-3.4,1.9,3.5);dalle_poly(B,rect(-X,X,-Y,Y),z0,1.,(),PV,PV);dalle_poly(B,rect(-X+.4,X-.4,-Y+.4,Y-.4),z1,.26,[tr],W_,W_,2.4)
    P=lambda c,w,z,h,k:(c-w/2,c+w/2,z,z+h,k);S1=[P(3.4,1.5,z0,2.4,'p'),P(8.2,1.1,z0+.95,1.5,'f'),P(12.6,1.1,z0+.95,1.5,'f'),P(17.6,1.6,z0,2.4,'p')];S2=[P(c,1.1,z1+.95,1.45,'f') for c in(2.6,7.4,11.8)]+[P(16.8,1.3,z1,2.3,'p')];N1=[P(4.,1.1,z0+.95,1.5,'f'),P(9.4,1.4,z0,2.4,'p'),P(16.,1.1,z0+.95,1.5,'f')];N2=[P(8.5,1.5,z1,2.3,'p'),P(3.4,1.1,z1+.95,1.4,'f'),P(14.,1.1,z1+.95,1.4,'f'),P(18.6,1.1,z1+.95,1.4,'f')]
    for p,q,T,g in(((-X,-Y),(X,-Y),S1+S2,1),((X,Y),(-X,Y),N1+N2,2)): mp(B,p,q,-1.2,he,.55,T,PI_,'ind_tf_chaux',g,bande=[z1-.2]);r,L=repere(p,q);pied(B,r,L,.0,g,1.,.4);[contrefort(B,r,x,-1.2,3.2,.8,.55) for x in(5.8,14.9)];lierre(B,r,(L-3.,6.4)[g-1],6.2,3.4,4.6,g)
    for p,q,T,g in(((X,-Y),(X,Y),[P(4.4,1.6,z0,2.4,'p'),P(2.6,1.1,z1+.95,1.4,'f'),P(6.2,1.1,z1+.95,1.4,'f')],3),((-X,Y),(-X,-Y),[P(3.,1.1,z0+.95,1.5,'f'),P(6.4,1.1,z0+.95,1.5,'f'),P(4.4,1.2,z1+.95,1.5,'f')],4)): r=mp(B,p,q,-1.2,he,.55,T,PI_,'ind_tf_chaux',g);pied(B,r,8.8,0.,g,1.,.4)
    base27.pignon(B,(-X,Y),(-X,-Y),he,hf-he,.55,PI_);base27.toit2(B,-X,xr,-Y,Y,he,hf,'x',.45,.35,TL,W_);[base27.fermes(B,x,0,Y-.4,he,hf) for x in(-7.,-2.6,1.8,5.4)];ruine(B,(X,-Y),(X,Y),he-.1,2.4,.55,PI_,3)
    for x in(-6.8,-2.,2.8,7.6): B.boite(SOL,x-.12,x+.12,-Y+.5,Y-.5,z1-.5,z1-.26,W_,"xXz",fil='y')
    marches(B,(-3.4,2.7,z0),(-1,0),5.2,z1-z0,1.5,W_,W_,plein=False);[base27.rambarde(B,l) for l in([(-3.35,1.85,z1),(-8.6,1.85,z1)],[(-3.35,1.85,z1),(-3.35,3.6,z1)])];V='ind_tf_chaux'
    mp(B,(1.2,-Y+.5),(1.2,Y-.5),z0,z1-.26,.3,[(2.8,4.2,z0,z0+2.3,'r'),(5.6,6.8,z0+1.,z0+2.1,'r')],V,V,5);mp(B,(-3.,-Y+.5),(-3.,-.2),z0,z1-.26,.3,[(1.2,2.6,z0,z0+2.3,'r')],V,V,6);mp(B,(-.6,-Y+.5),(-.6,1.2),z1,he-.1,.3,[(1.8,3.2,z1,z1+2.3,'r')],V,V,7);mp(B,(5.8,Y-.5),(5.8,-Y+.5),z1,he,.3,[(4.4,5.8,z1,z1+2.3,'r')],V,V,8);mp(B,(6.,-Y+.5),(6.,.4),z0,z1-.26,.3,[(2.4,3.8,z0,z0+2.3,'r')],V,V,9)
    pose(B,KIT['tf_caisse_g'],4.,2.4,z0,14);pose(B,KIT['tf_caisse_p'],-9.6,-2.4,z0,40);pose(B,KIT['tf_caisse_g'],8.4,-2.2,z1,-20);pose(B,KIT['tf_caisse_p'],2.6,-2.8,z1,60);pose(B,KIT['tf_caisse_g'],-6.4,-2.4,z1,8);[base27.lit_bois(B,x,y,z1,a,t,2.,.95) for x,y,a,t in((2.,3.,0,BLEU),(-1.6,-3.,90,ROUGE))]
    [dalle_poly(B,rect(*q),z0-.02 if 0 else z0,.0,(),PV) for q in()];B.pres and B.lampes.extend((x,y,z+2.6,(2.2,1.9,1.4),9.,False) for x,y,z in((-6.,-1.6,z0),(3.6,0,z0),(8.6,0,z0),(-6.,-1.,z1),(2.6,0,z1)))
    for x,y,a in((-7.6,-Y,-90),(6.6,-Y,-90),(X,0,0),(1.6,Y,90)): coin_=sols(x,y,0,a);rampe(B,coin_,1.1,1.7,z0)
def chapelle(B):
    X,Y=F.CHAP[3:];z0,he,hf=.3,5.2,8.8;tr=(-4.2,.3,-.95,.95);dalle_poly(B,rect(-X,X,-Y,Y),z0,.4,[tr],PV,PI_,2.);d0=22.8;P=lambda c,w,z,h,k:(c-w/2,c+w/2,z,z+h,k)
    for p,q,T,g in(((-X,-Y),(X,-Y),[P(2.4,1.,z0+1.2,2.8,'f'),P(7.2,1.,z0+1.2,2.8,'f'),P(11.8,1.4,z0,2.4,'p')],1),((X,Y),(-X,Y),[P(2.6,1.,z0+1.2,2.8,'f'),P(7.2,1.,z0+1.2,2.8,'f'),P(12.,1.,z0+1.2,2.8,'f')],2)): r=mp(B,p,q,-1.2,he,.7,T,PI_,'ind_tf_chaux',g,bande=[he-.3]);L=2*X;[contrefort(B,r,x,-1.2,4.4,.8,.8) for x in(.4,4.8,9.6,14.)];pied(B,r,L,0.,g,.9,.5);lierre(B,r,(10.,3.4)[g-1],5.,3.4,4.2,g)
    mp(B,(X,-Y),(X,Y),-1.2,he,.7,[P(4.3,1.7,z0+1.1,3.2,'f')],PI_,'ind_tf_chaux',3);r=mp(B,(-X,Y),(-X,-Y),-1.2,he,.7,[P(4.3,1.7,z0,2.9,'p')],PI_,'ind_tf_chaux',4,l=.4);base27.pignon(B,(X,-Y),(X,Y),he,hf-he,.7,PI_);base27.pignon(B,(-X,Y),(-X,-Y),he,hf-he,.7,PI_)
    base27.toit2(B,-X+.1,.6,-Y,Y,he,hf,'x',.4,.3,TL,W_);[base27.fermes(B,x,0,Y-.5,he,hf) for x in(-4.6,-1.2,2.2,5.)]
    mp(B,(-X+.02,1.5),(-X+.02,-1.5),hf-.6,hf+2.5,.7,[(.85,2.15,hf+.3,hf+1.9,'f')],PI_,PI_,5);B.loin or (B.tour((-X+.35,0,hf+.85),[(.42,0.),(.36,.12),(.27,.45),(.2,.62),(.02,.7)],PE,10,OCRE),B.barre((-X+.35,-.7,hf+1.6),(-X+.35,.7,hf+1.6),(0,0,1),.12,.12,W_));base27.toit2(B,-X-.7,-X+.1,-1.6,1.6,hf+2.5,hf+3.3,'x',.12,.05,TL,W_)
    marches(B,(-5.6,0,F.ZT),(1,0),5.9,z0-F.ZT,1.8,PV,VI,plein=True)
    for s in(-1,1): r=mp(B,(-X-.4,s*.95) if s>0 else (.4,-.95),(.4,.95) if s>0 else (-X-.4,-.95),F.ZT-.3,-.1,.45,[],VI,VI,s+3)
    r=mp(B,(-5.6,1.4),(-5.6,-1.4),-.7,-.1,.4,[],PI_,PI_,2) if 0 else None;dalle_poly(B,rect(-X-1.6,-5.55,-1.5,1.5),F.ZT,.3,(),PV,PV)
    for p,q,h in(((-4.2,.95),(.3,.95),.8),((.3,-.95),(-4.2,-.95),.6),((-4.2,-.95),(-4.2,.95),.8)): mur_bas(B,p,q,z0,h,.25)
    B.boite(SOL,4.4,5.5,-1.1,1.1,z0,z0+1.05,PI_,"xXyYZ");B.bloc(SOL,4.4,5.5,-1.1,1.1,z0,z0+1.05);[base27.tonneau(B,x,y,z0,0,False,a) for x,y,a in((5.9,-3.,0),(5.2,-3.1,20),(6.,3.,40),(-6.2,3.,10))];[pose(B,KIT[n],x,y,z0,a) for n,x,y,a in(('tf_caisse_p',2.6,2.7,12),('tf_caisse_g',-2.4,-2.6,4))];pierres(B,3.,-1.6,z0,2.6,1.4,10,.5,3);[base27.banc(B,x,y,z0,90,2.) for x,y in((1.8,2.4),(-1.2,2.5))]
    B.pres and B.lampes.extend(((-2.,2.4,3.4,(2.2,1.8,1.2),9.,False),(4.,0,3.8,(2.,1.9,1.7),9.,False),(-5.9,0.,-1.4,(2.4,1.8,1.1),7.,False)));q=sols(-X,0,0,180);rampe(B,q,1.3,1.8,z0);q=sols(4.6,-Y,0,-90);rampe(B,q,1.,1.6,z0)
# ---------- 5. les couloirs ----------
an=lambda p,q:math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))%360
def vers(p,q,d): l=math.dist(p,q);return (p[0]+(q[0]-p[0])*d/l,p[1]+(q[1]-p[1])*d/l)
CR=(F.CHAP[0]-(F.CHAP[3]+1.5)*C_(rd(F.CHAP[2])),F.CHAP[1]-(F.CHAP[3]+1.5)*S__(rd(F.CHAP[2])))
def ouest(B): D_=F.DON;couloir(B,vers(D_,F.N1,6.5),vers(F.N1,D_,2.75),g=1);noeud(B,F.N1,[an(F.N1,D_),an(F.N1,F.PM),an(F.N1,CR)],g=1);couloir(B,vers(F.N1,F.PM,2.75),vers(F.PM,F.N1,2.75),g=2);noeud(B,F.PM,[an(F.PM,F.N1),an(F.PM,F.PW)],g=2,extra=(100,285));couloir(B,vers(F.PM,F.PW,2.75),vers(F.PW,F.PM,2.4),g=3);couloir(B,vers(F.N1,CR,2.75),CR,g=4)
def nord(B): D_=F.DON;couloir(B,vers(D_,F.N3,6.5),vers(F.N3,D_,2.75),g=5);noeud(B,F.N3,[an(F.N3,D_),an(F.N3,F.PQ)],g=3,extra=(145,325));couloir(B,vers(F.N3,F.PQ,2.75),vers(F.PQ,F.N3,2.75),g=6);noeud(B,F.PQ,[an(F.PQ,F.N3),an(F.PQ,F.PN)],g=4,extra=(148,328));couloir(B,vers(F.PQ,F.PN,2.75),vers(F.PN,F.PQ,2.4),g=7)
def refends(l):
    def f(B):
        for i in l:
            a,b_,h=F.REFENDS[i];L=math.dist(a,b_);k_=F.PORTE_R[i];x=L*(k_ or 0);ruine(B,a,b_,0.,h,.75,(PI_,VI)[i%2],i,k_ and (x-1.1,x+1.1,2.5),**(dict(prof=(1.,.9,.96,.86,.93,.88,.97)) if h>4.4 else {}));pierres(B,*vers(a,b_,L*.8),0.,2.2,2.2,8,.6,i)
    return f
moy=lambda l:(round(sum(F.REFENDS[i][0][0]+F.REFENDS[i][1][0] for i in l)/2/len(l),1),round(sum(F.REFENDS[i][0][1]+F.REFENDS[i][1][1] for i in l)/2/len(l),1))
G_=dict(sud=[0,8,11],ouest=[1,2,3],est=[4,5,9],nord=[6,7,10]);mil=lambda l:(round(sum(F.MUR[i][0] for i in l)/len(l),1),round(sum(F.MUR[i][1] for i in l)/len(l),1))
RP=dict(a=[0,1],b=[2,3,4],c=[5,6],d=[7,8,9]);ORIG={'entrepot_fs_ronde':(*F.DON,0.,0.),'entrepot_fs_porte':(*F.PORTE[:2],0.,F.PORTE[2]),'entrepot_fs_caserne':(*F.CASERNE[:2],0.,F.CASERNE[2]),'entrepot_fs_chapelle':(*F.CHAP[:2],0.,F.CHAP[2]),'entrepot_fs_bastion':(-44.,-31.,0.,0.),'entrepot_fs_couloir_o':(-28.,2.,0.,0.),'entrepot_fs_couloir_n':(20.,28.,0.,0.),**{'entrepot_fs_tour_'+k:(*t['c'],0.,0.) for k,t in F.TOURS.items()},**{'entrepot_fs_refend_'+k:(*moy(l),0.,0.) for k,l in G_.items()},**{'entrepot_fs_mur_'+k:(*mil([*l,l[-1]+1]),0.,0.) for k,l in RP.items()}}
def murs(l): return lambda B:[rempart(B,i) for i in l]
def ab(f,n): return ici(f,ORIG[n][:2])
FN={'entrepot_fs_ronde':ronde,'entrepot_fs_porte':porte,'entrepot_fs_caserne':caserne,'entrepot_fs_chapelle':chapelle,'entrepot_fs_bastion':ab(bastion,'entrepot_fs_bastion'),'entrepot_fs_couloir_o':ab(ouest,'entrepot_fs_couloir_o'),'entrepot_fs_couloir_n':ab(nord,'entrepot_fs_couloir_n'),**{'entrepot_fs_tour_'+k:(lambda B,k=k,g=g:tour(B,k,g)) for g,k in enumerate(F.TOURS)},**{'entrepot_fs_refend_'+k:ab(refends(l),'entrepot_fs_refend_'+k) for k,l in G_.items()},**{'entrepot_fs_mur_'+k:ab(murs(l),'entrepot_fs_mur_'+k) for k,l in RP.items()}}
# ---------- 6. les portes : deux vantaux de planches, le haut suit l'arc. d = milieu de la porte (sans lui le joueur ne peut pas l'ouvrir)
def vantail(w,h,s):
    def f(B):
        ri=min(2*w*.42,h*.45);zs=h-ri;n=5;l=w-.02
        for i in range(n):
            x0,x1=.01+l*i/n,.01+l*(i+1)/n;xm=(x0+x1)/2;top=zs+ri*math.sqrt(max(0.,1-((w-xm)/w)**2))-.03;B.boite(SOL,*sorted((s*(x0+.004),s*(x1-.004))),-.032-.006*(i%2),.032+.006*(i%2),.03,top,W_,"xXyYzZ",fil='y')
        for z in(.38,1.42): B.loin or [B.boite(SOL,*sorted((s*.02,s*(w-.1))),*sorted((e*.034,e*.052)),z,z+.075,PE,"xXyYzZ",SOMBRE) for e in(-1,1)]
        if B.pres: [(B.boite(SOL,*sorted((s*(w-.17),s*(w-.09))),*sorted((e*.034,e*.05)),.95,1.12,PE,"xXyYzZ",SOMBRE),B.tube([(s*(w-.13),e*.06,1.03),(s*(w-.13)+.05,e*.075,.97),(s*(w-.13),e*.075,.91),(s*(w-.13)-.05,e*.075,.97),(s*(w-.13),e*.06,1.03)],.009,PE,5,GRIS)) for e in(-1,1)];[B.boite(SOL,s*x-.018,s*x+.018,*sorted((e*.05,e*.062)),z+.02,z+.056,PE,"xXyYzZ",SOMBRE) for x in(.12,.36,.58) for z in(.38,1.42) for e in(-1,1)]
    return f
VANT={'fs_vantail_%d%s'%(round(w*100),c):vantail(w,h,s) for w,h in((.75,2.4),(.8,2.4),(.7,2.4),(.85,2.9)) for c,s in(('g',1),('d',-1))}
def double(x,y,z,a,w,h,v):
    '''two leaves in the opening of width w whose middle is (x, y)'''
    c,s=C_(rd(a)),S__(rd(a));n=round(w*50);return [dict(x=round(x-e*c*w/2,3),y=round(y-e*s*w/2,3),z=z,a=a,w=w/2,h=h,s=e,o=95,m='fs_vantail_%d%s'%(n,'g' if e>0 else 'd'),t='bois',d=[round(x,3),round(y,3)],v=v) for e in(1,-1)]
_X,_Y=F.CASERNE[3:];_U,_V=F.CHAP[3:]
BATT={'entrepot_fs_caserne':[*double(-_X+3.4,-_Y+.27,.3,0,1.5,2.4,'s'),*double(-_X+17.6,-_Y+.27,.3,0,1.6,2.4,'s'),*double(_X-9.4,_Y-.27,.3,0,1.4,2.4,'n'),*double(_X-.27,-_Y+4.4,.3,90,1.6,2.4,'e')],
 'entrepot_fs_chapelle':[*double(-_U+11.8,-_V+.35,.3,0,1.4,2.4,'s'),*double(-_U+.35,_V-4.3,.3,90,1.7,2.9,'w')]}
# ---------- 7. une pierre par batiment : meme photo, autre teinte (aucun programme de plus)
TEINTES=dict(g=[.84,.87,.93],o=[1.06,.93,.79],c=[1.12,1.11,1.09]);QUI={**{'entrepot_fs_mur_'+k:'g' for k in 'abcd'},'entrepot_fs_bastion':'g','entrepot_fs_porte':'g','entrepot_fs_tour_se':'g','entrepot_fs_tour_nw':'g','entrepot_fs_tour_est':'o','entrepot_fs_tour_nord':'o','entrepot_fs_caserne':'o','entrepot_fs_chapelle':'c','entrepot_fs_refend_est':'o','entrepot_fs_refend_ouest':'g'}
def reteinte(n):
    k=QUI.get(n)
    if not k: return
    f=D+'pret/'+n+'.json';j=json.load(open(f))
    for a in j['assets'].values():
        for L in a['parts'].values():
            for p in L: p['m']={PI_:PI_+'_'+k,VI:VI+'_'+k,'ind_tf_chaux':'ind_fs_chaux'}.get(p['m'],p['m'])
    for m in(PI_,VI):
        if m in j['mats']: j['mats'][m+'_'+k]={**j['mats'].pop(m),'teinte':TEINTES[k]}
    if 'ind_tf_chaux' in j['mats']: j['mats']['ind_fs_chaux']={**j['mats'].pop('ind_tf_chaux'),'teinte':[1.04,1.08,1.2]}
    json.dump(j,open(f,'w'),separators=(',',':'))
def vieux_bois(n):
    '''le jeu dessine les vantaux avec son ancien catalogue de matieres seulement : une matiere neuve sur une porte la rend invisible'''
    if n not in BATT: return
    f=D+'pret/'+n+'.json';j=json.load(open(f));import batir
    for m,a in j['assets'].items():
        if m.startswith('fs_vantail'):
            for L in a['parts'].values():
                for p in L: p['m']={'ind_tf_bois':'ind_planches'}.get(p['m'],p['m'])
    j['mats']['ind_planches']=batir.MATS.get('ind_planches') or dict(couleur='kit_planches_col.webp',relief='kit_planches_nor.webp',rugosite_metal='kit_planches_arm.webp',rugosite=.9,metal=0.,verre=False);json.dump(j,open(f,'w'),separators=(',',':'))
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(FN)
    json.dump(ORIG,open(D+'donnees/origines.json','w'))
    for n in N:
        try: P=Paquet();fab(P,n,FN[n],5 if vite else 14,plus=dict(battants=BATT[n]) if n in BATT else None);[fab(P,m,VANT[m],6) for m in sorted({q['m'] for q in BATT.get(n,[])})];ecrit(P,n);reteinte(n);vieux_bois(n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-700:],flush=True)
