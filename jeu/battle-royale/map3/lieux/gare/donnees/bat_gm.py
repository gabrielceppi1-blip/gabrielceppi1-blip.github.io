"""bat_gm.py : les batiments de la gare, d'apres plan_gm.py.  py.sh bat_gm.py [vite] [noms] -> pret/entrepot_gm_<nom>.json/.bin (immeubles simples : imm_gm.py)"""
from lib_gm import *
import plan_gm as PG
exec(open(D+'donnees/imm_gm.py',encoding='utf8').read())
rc=PG.rc;F_=lambda *a:False;BLC=CR['blanc'];BR=MQ
def porte1(n,x,y,z,a): BATT.setdefault('entrepot_gm_'+n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.0,h=2.1,s=1,o=95,m='tf_porte',t='metal',d=[round(x+.5*math.cos(math.radians(a)),3),round(y+.5*math.sin(math.radians(a)),3)],v='s'))
ST.clear();_c=dict(volet=None,balc=lambda *a:False,bs=0,bt=SOMBRE)
ST.update(aile_o=dict(_c,m0=BR,m=lambda k,i:BR,bande=BLC,t=BL_,tv=VERT,mot=['fgfgfgf','mom','fgfgfgf','fff'],esc=(-9.,-1.4),sol=CA,ens=[],usage='bureau',st=[VERT]),
 aile_e=dict(_c,m0=BR,m=lambda k,i:BR if k<2 else BLC,bande=BLC,t=BL_,tv=VERT,mot=['fgffgf','fff','gfffmm','mom'],esc=(8.6,-1.4),sol=CA,ens=[],usage='bureau',st=[ROUGE,VERT]),
 cheminots=dict(_c,m0=AG,m=lambda k,i:CR['jaune'] if k<3 else BLC,bande=BLC,t=BL_,tv=BLEU,volet=BLEU,balc=lambda k,i,j,n:i==0 and j%3==1,mot=['fbffbf','fff','ffffff','fff'],esc=(-3.,-1.6),sec=(1,5.5),sol=PQ_,ens=[2],usage='appart',st=[BLEU,ORANGE]),
 maison=dict(_c,m0=MC,m=lambda k,i:CR['rose'],bande=None,t=BL_,tv=VERT,volet=VERT,balc=lambda k,i,j,n:i==2 and j==1,mot=['fff','ff','fbf','ff'],esc=(3.2,-2.2),sol=PQ_,ens=[],usage='appart',st=[VERT]),
 atelier=dict(_c,m0=BR,m=lambda k,i:BR if k<2 else CR['menthe'],bande=BB,t=VERT,tv=VERT,mot=['GGfGG','GG','GGGGG','GG'],esc=(6.4,-1.6),sec=(0,8.),sol=MS,ens=[],usage='atelier',st=[OCRE],big=1),
 lampes=dict(_c,m0=BL,m=lambda k,i:W_,bande=SOMBRE,t=ROUGE,tv=ROUGE,mot=['ggg','fg','fff','ff'],esc=(3.4,-2.2),sol=MS,ens=[],usage='atelier',st=[ROUGE]),
 cantine=dict(_c,m0=BLC,m=lambda k,i:CR['bleu'],bande=JPALE,t=BL_,tv=ORANGE,balc=lambda k,i,j,n:i==0 and j%2==0,bs=2,bt=BLEU,mot=['bgbg','fg','ffff','gf'],esc=(5.4,-2.2),sol=CA,ens=[],usage='magasin',st=[ORANGE,BL_]),
 tri=dict(_c,m0=CR['corail'],m=lambda k,i:CR['corail'] if i%2 else BLC,bande=BLC,t=BL_,tv=OCRE,mot=['fgf','ffgff','fgf','ffgf'],esc=(-2.6,1.6),sec=(1,9.),sol=CA,ens=[],usage='bureau',st=[OCRE]),
 consigne=dict(_c,m0=CR['bleu'],m=lambda k,i:CR['bleu'],bande=BB,t=BL_,tv=JAUNE,mot=['ggf','fg','fff','ff'],esc=(3.8,-2.2),sol=CA,ens=[],usage='magasin',st=[JPALE]))
SIGNE=dict(aile_o=[(0,'cafe',4.6),(2,'guichets',4.4)],aile_e=[(0,'buffet',4.4),(2,'consigne',3.6)],cheminots=[(0,'chef',4.4)],atelier=[(0,'atelier',3.6),(2,'atelier',3.6)],lampes=[(0,'lampes',3.4)],cantine=[(0,'cantine',3.6)],tri=[(0,'tri',3.6),(3,'tri',4.)],consigne=[(0,'consigne',3.4)])
def imm(n):
    g=immeuble(n)
    def f(B):
        g(B);P=BAT[n]['P'];z=BAT[n]['Z'][1]
        for i,k,w in SIGNE.get(n,()): r,L=repere(P[i],P[(i+1)%4]);plaque(B,r,k,L/2,z+.1,w,VERT if n[0]!='t' else BLEU,.1)
    return f
# ---------- le grand hall ----------
def verriere(B,l,f,z,y0,y1,n,t,clair=(1,),axe='y',bute=True):
    """a vault of glass and metal; clair: which of 3 strips are glass"""
    P=arc_(l,f,n);q=(lambda a,y,h:(a,y,h)) if axe=='y' else (lambda a,y,h:(y,a,h))
    for i,((a,h),(b_,k)) in enumerate(zip(P,P[1:])):
        v=i%3 in clair;N=q(-(k-h),0,b_-a);Q=[q(a,y0,z+h),q(b_,y0,z+k),q(b_,y1,z+k),q(a,y1,z+h)];feuille(B,Q,N,VE if v else MT,0 if v else t,bute,VE if v else PE)
    return P
def hall(B):
    X,Y,H=9.,10.,8.8;P=rc(-X,X,-Y,Y);dalle_poly(B,P,0,1.3,(),CA,BB,2.6);zm=4.2
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q)
        if i%2==0:       # the two great fronts : three doors, three tall windows, stone pilasters
            C=[L/2-5.4*(1 if i==0 else -1)*s for s in(1,0,-1)];O=[(c-1.25,c+1.25,0,2.9) for c in C]+[(c-1.7,c+1.7,4.7,8.3) for c in C];r=mur6(B,p,q,0,H,.4,BR,BLC,trous=sorted(O))
            for c in C:
                B.loin or [B.boite(r,*b_,-.06,.1,BLC,"xXyYZ") for b_ in((c-1.5,c-1.25,0,3.1),(c+1.25,c+1.5,0,3.1),(c-1.5,c+1.5,2.9,3.2),(c-1.95,c-1.7,4.5,8.5),(c+1.7,c+1.95,4.5,8.5),(c-1.95,c+1.95,8.3,8.6),(c-1.95,c+1.95,4.45,4.7))];fen(B,r,(c-1.7,c+1.7,4.7,8.3),VERT,False,.4,2,None,3);B.pres and [B.boite(r,c-1.64,c+1.64,h,h+.07,-.26,-.18,PE,"yYzZ",VERT) for h in(5.9,7.1)]
                B.face(r,[(c-1.2,2.25,-.2),(c+1.2,2.25,-.2),(c+1.2,2.9,-.2),(c-1.2,2.9,-.2)],VE);B.loin or [B.boite(r.a(c+s*1.2,0,-.2).ry(math.radians(s*(-1)*(80 if s<0 else 74))),*((0,1.12) if s<0 else (-1.12,0)),.05,2.22,-.025,.025,PE,"xXyYzZ",VERT) for s in(-1,1)]
            [B.boite(r,x-.32,x+.32,0,H,0,.22,BLC,"xXZ") for x in(.32,L/2-2.7,L/2+2.7,L-.32)];B.boite(r,-.1,L+.1,H-.25,H+.25,-.1,.35,BLC,"xXyYzZ");B.boite(r,0,L,3.45,4.25,0,.16,BLC,"yYZ" if B.pres else "Z");sn(B,r,'gare',L/2,3.86,5.9,.72,.175);B.boite(r,0,L,-1.3,.0,-.05,.06,BB,"YZ");sale2(B,r,L,0,H,i+3,sorted(O))
            # the round gable of glass
            A=arc_(X,4.2,12 if B.pres else 6);Q=[(L/2+a,H+h) for a,h in A];B.tri(VE,np.array([r.p(L/2,H+.2,-.2)]+[r.p(u,h,-.2) for u,h in Q]),r.z,np.zeros((len(Q)+1,2)),0,[(0,j+1,j) for j in range(1,len(Q))]) if 0 else [quad(B,[r.p(a,H+.2,-.2),r.p(b_,H+.2,-.2),r.p(b_,max(k,H+.2),-.2),r.p(a,max(h,H+.2),-.2)],r.z*s,VE,bute=s>0) for (a,h),(b_,k) in zip(Q,Q[1:]) for s in(1,-1)]
            for (a,h),(b_,k) in zip(Q,Q[1:]): B.barre(r.p(a,h,-.1),r.p(b_,k,-.1),r.z,.5,.22,BLC if 0 else PE,VERT)
            B.pres and [B.barre(r.p(L/2+a,H+.2,-.16),r.p(L/2+a,H+h,-.16),r.z,.09,.09,PE,VERT) for a,h in A[2:-1:2]];horloge(B,r,L/2,H+2.05,2.3,-.12);sn(B,R(r.p(L/2,H+2.05,-.3),-r.x,r.y),'horloge',0,0,2.2,None,.01)
        else:            # sides : doors to the wings below and above, clerestory
            d=L/2-3.95 if i==1 else L/2+3.95;O=[(d-.72,d+.72,0,2.45),(d-.72,d+.72,zm,zm+2.3)]+([(L/2+5.7-.72,L/2+5.7+.72,0,2.45)] if i==1 else [(L/2-5.2,L/2-3.4,1.4,3.6),(L/2-8.6,L/2-6.8,1.4,3.6)]);r=mur6(B,p,q,0,H,.4,BR,BLC,trous=sorted(O));B.boite(r,-.1,L+.1,H-.25,H+.25,-.1,.2,BLC,"xXyYzZ");i==3 and [fen(B,r,o,VERT,False,.4,3,None,2) for o in O[2:]]
    verriere(B,X,4.2,H+.2,-Y,Y,12 if not B.loin else 6,VERT)
    for y in((-10,-6.67,-3.33,0,3.33,6.67,10) if B.pres else (-10,0,10)): A=arc_(X-.1,4.1,12 if B.pres else 6);[B.barre((a,y,H+.12+h),(b_,y,H+.12+k),(0,1,0),.12,.2,PE,VERT) for (a,h),(b_,k) in zip(A,A[1:])]
    B.loin or [B.barre((a,-Y,H+.1+h),(a,Y,H+.1+h),(0,0,1),.08,.12,PE,VERT) for a,h in arc_(X,4.2,6)[1:-1]]
    # gallery on three sides, its stairs
    x=X-.4;xi=6.1
    for Q in(rc(-x,-xi,-Y+.4,1.4),rc(xi,x,-Y+.4,8.),rc(-xi,xi,-Y+.4,-7.2)): dalle_poly(B,Q,zm,.24,(),PQ_,BLC,2.4)
    garde(B,[(-xi+.06,1.4,zm),(-xi+.06,-7.2,zm),(xi-.06,-7.2,zm),(xi-.06,8.,zm),(x,8.,zm)],1.05,VERT,plinthe=False);marches(B,(-7.35,8.6,0),(0,-1),7.2,zm,2.1,CA,BLC,True);garde(B,[(-6.25,8.6,0),(-6.25,1.4,zm)],1.05,VERT,plinthe=False)
    for a,y in((-xi,-7.2),(xi,-7.2),(xi,-1.8),(xi,3.4),(xi,8.),(-xi,-2.8),(-2.,-7.2),(2.,-7.2)): B.tour((a,y,0),[(.26,0),(.26,.3),(.15,.45),(.12,3.4),(.24,3.75),(.24,zm-.24)],PE,12 if B.pres else 7,VERT);B.bloc(SOL,a-.16,a+.16,y-.16,y+.16,0,zm-.24,"xXyY")
    if not B.pres: B.dedans.append((-X,-Y,X,Y,-.1,H+3.6));return
    # desks, board, benches
    for j,y in enumerate((-.6,1.9,4.4)):
        if j==2: y=3.9
        r=sols(7.3,y,0,-90);bx(B,r,-1.15,1.15,-.35,.35,0,1.02,W_,"xXyY",0,True);bx(B,r,-1.2,1.2,-.42,.42,1.02,1.08,BB,"xXyYzZ");feuille(B,[r.p(-1.1,.05,1.08),r.p(1.1,.05,1.08),r.p(1.1,.05,2.),r.p(-1.1,.05,2.)],-r.y,VE)
    plaque(B,R((xi-.08,1.6,3.62),(0,-1,0),(0,0,1)),'guichets',0,0,3.,VERT);r=R((0,-7.12,4.72),(-1,0,0),(0,0,1))
    r=R((0,-6.9,6.55),(-1,0,0),(0,0,1));B.boite(r,-2.7,2.7,-1.4,1.4,-.12,0,PE,"xXyYzZ",SOMBRE);sn(B,r,'departs',0,0,5.2,2.6,.012);[B.tube([r.p(u,1.4,-.06),r.p(u,4.,-.06)],.025,PE,5,SOMBRE) for u in(-2.2,2.2)];r2=R((-8.58,-1.,2.2),(0,1,0) if 0 else (0,-1,0),(0,0,1));sn(B,R((-8.57,6.8,5.9),(0,-1,0),(0,0,1)),'reseau',0,0,3.4,None,.02);[sn(B,R((-8.57,-6.6+j*1.45,1.75),(0,-1,0),(0,0,1)),'p%d'%j,0,0,1.15,None,.02) for j in(0,1)];sn(B,R((8.57,-6.6,1.75),(0,1,0),(0,0,1)),'p3',0,0,1.15,None,.02)
    xi_,yi_=8.6,9.6
    for s in(-1,1):       # the two fronts seen from inside, then the two sides
        rn=R((0,s*yi_,0),(s,0,0),(0,0,1))
        for c,d in((-8.6,-6.95),(-3.85,-1.55),(1.55,3.85),(6.95,8.6)): B.boite(rn,c,d,0,1.5,0,.05,FA,"xXZ");B.boite(rn,c,d,1.5,1.62,0,.09,PE,"xXyYZ",VERT)
        for x in(-8.3,-2.7,2.7,8.3): B.boite(rn,x-.3,x+.3,1.62,H-.3,0,.12,BLC,"xXZ")
        s>0 and B.boite(rn,-8.6,8.6,4.1,4.4,0,.2,BLC,"yYZ");B.boite(rn,-8.6,8.6,H-.35,H+.1,0,.28,BLC,"yYZ");[sn(B,rn,'p%d'%k,x,2.86,1.25,None,.14) for k,x in(((0,-2.7),(5,2.7)) if s>0 else ((2,-2.7),(4,2.7)))]
        rs=R((s*xi_,0,0),(0,-s,0),(0,0,1));V_=[(-9.6,-4.67),(-3.23,4.98),(6.42,9.6)] if s>0 else [(-9.6,-4.67),(-3.23,9.6)]
        for c,d in V_: c,d=(-d,-c) if s>0 else (c,d);B.boite(rs,c,d,0,1.38,0,.05,FA,"xXZ");B.boite(rs,c,d,1.38,1.5,0,.09,PE,"xXyYZ",VERT)
        B.boite(rs,-9.6,9.6,H-.35,H+.1,0,.28,BLC,"yYZ");[B.boite(rs,y-.3,y+.3,zm+.02,H-.3,0,.12,BLC,"xXZ") for y in(-9.2,-6.4,-1.6,2.6,6.6,9.2)];[sn(B,rs,'p%d'%k,y,6.4,1.7,None,.03) for k,y in(((1,-4.),(3,.6),(0,4.6)) if s>0 else ((5,-4.),(2,.6)))]
    for a,y in((-4.4,8.4),(4.6,8.5),(-4.6,-8.6),(4.4,-5.)): pots(B,a,y,0,int(a*3),1.7,20,1.2)
    [B.lampes.append((a,y,h,(2.2,1.95,1.5),14.,False)) for a,y,h in((0,-4.,7.),(0,4.,7.),(-7.,-3.,3.6),(7.,-3.,3.6))]
    for y in(-3.4,3.4): B.tube([(0,y,H+4.1),(0,y,7.4)],.02,PE,4,SOMBRE);B.tour((0,y,6.9),[(0,0),(.7,.12),(.75,.3),(.2,.55),(0,.6)],PE,14,BL_)
    B.dedans.append((-X,-Y,X,Y,-.1,H+3.6))
def tour(B):
    P=BAT['tour']['P'];Z=BAT['tour']['Z'];T=(-1.6,1.6,-2.2,2.25);n=len(Z)-1;dalle_poly(B,P,0,1.3,(),CA,BB,2.6)
    for k in range(1,n+1): dalle_poly(B,P,Z[k],.26,[T],PQ_ if k<n else DL,BLC,2.6)
    for k in range(n):
        z,zt=Z[k],Z[k+1]-.26;w=7.4
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            O=[(w/2-.72,w/2+.72,z,z+2.45)] if k==0 and i in(2,3) else [] if (k<3 and i==0) or (k<2 and i==3) else [(w/2-.55,w/2+.55,z+.95,z+2.45)] if k!=4 else [(.9,1.7,z+.9,z+2.4),(5.7,6.5,z+.9,z+2.4)];r=mur6(B,p,q,z,zt,.35,BR if k<4 else BLC,BLC,trous=O);[fen(B,r,o,VERT,(k+i)%2==0,.35,k,None,1) for o in O if o[2]>z+.5];B.boite(r,0,w,zt,Z[k+1]+.02,0,.14,BLC,"xXyYZ" if B.pres else "Z");[B.boite(r,x0,x1,z,zt,0,.1,BLC,"xXZ") for x0,x1 in((-.1,.5),(w-.5,w+.1))] if not B.loin else None
            if k==0: B.boite(r,0,w,-1.3,0,-.05,.06,BB,"YZ")
            k==4 and horloge(B,r,w/2,z+1.75,2.9,.02);k==2 and i in(2,1) and sn(B,r,'p%d'%(i+1),1.4,z+1.5,1.2) if 0 else None
        RUN=3.;volees(B,-.775,.775,T[2],T[2]+RUN,T[3],z,Z[k+1]-z,1.45,BB);garde(B,[(T[0],T[2]+.2,z),(T[0],T[3],z)],1.05,VERT,plinthe=False) if k else None;garde(B,[(T[1],T[3],z),(T[1],T[2]+1.2,z)],1.05,VERT,plinthe=False) if k else None;B.pres and B.lampes.append((0,-2.6,zt-.3,(1.8,1.6,1.3),7.,False))
        if B.pres and k: [meuble(B,-2.6+5.2*(k%2),-2.9 if 0 else 2.95,z,0,0,1.3,1.8,4) if k in(1,3) else None,cartons(B,2.6 if k%2 else -2.6,-2.6,z,40,0) if k in(2,) else None]
    z=Z[n];garde(B,[(T[0],T[2]+1.2,z),(T[0],T[3],z),(T[1],T[3],z),(T[1],T[2],z)],1.05,VERT,plinthe=False)
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):       # the belvedere : parapet, arches, slate cap
        r,w=repere(p,q);B.boite(r,0,w,z,z+1.,-.3,0,BLC,"xXzZ");B.boite(r,-.1,w+.1,z+1.,z+1.1,-.38,.1,BB,"xXyYzZ");B.bloc(r,0,w,z,z+1.1,-.3,0);[(B.boite(r,x-.25,x+.25,z+1.1,z+3.4,-.45,.0,BLC,"xXzZ"),B.bloc(r,x-.25,x+.25,z+1.1,z+3.4,-.45,0,"xXzZ")) for x in(.25,2.55,4.85)];B.boite(r,-.25,w+.25,z+3.4,z+3.9,-.6,.25,BLC,"xXyYzZ")
        a,b_=r.p(-.35,z+3.9,.35),r.p(w+.35,z+3.9,.35);quad(B,[tuple(a),tuple(b_),(0,0,z+8.6)],tuple(r.z+V3(0,0,.7)),PE,VERT,bute=True)
    dalle_poly(B,rc(-3.5,3.5,-3.5,3.5),z+3.62,.15,(),W_,W_,2.4);B.tube([(0,0,z+8.4),(0,0,z+10.2)],.05,PE,6,OCRE);B.tour((0,0,z+9.),[(0,0),(.22,.18),(0,.42)],PE,10,OCRE);B.dedans.append((-3.7,-3.7,3.7,3.7,-.1,Z[n]-.3))
# ---------- la halle des quais : travee de 16 m, deux arcs ----------
HL,HF,HZ=16.4,6.6,5.6
def travee(B):
    P=verriere(B,HL,HF,HZ+.32,-8.,8.,15 if B.pres else 9 if not B.loin else 6,VERT,(1,),'x')
    for x in(-4.,4.):
        A=arc_(HL,HF,16 if B.pres else 8);I=arc_(HL,HF-.75,16 if B.pres else 8)
        for j,((a,h),(b_,k)) in enumerate(zip(A,A[1:])):
            B.barre((x,a,HZ+h+.18),(x,b_,HZ+k+.18),(1,0,0),.14,.2,PE,VERT)
            if B.loin: continue
            (c,e),(d,g)=I[j],I[j+1];B.barre((x,c,HZ+e-.1),(x,d,HZ+g-.1),(1,0,0),.12,.12,PE,VERT);B.pres and B.tube([(x,c,HZ+e-.1),(x,b_,HZ+k+.1)] if j%2 else [(x,a,HZ+h+.1),(x,d,HZ+g-.1)],.035,PE,5,VERT)
        for s in(-1,1):
            y=s*HL;B.tour((x,y,0),[(.34,0),(.34,.55),(.2,.7),(.15,4.7),(.32,5.1),(.32,HZ+.1)],PE,12 if B.pres else 7,VERT);B.bloc(SOL,x-.24,x+.24,y-.24,y+.24,0,HZ,"xXyY");B.loin or [B.tube([(x,y,3.9),(x+e*1.2,y,5.),(x+e*2.6,y,HZ-.05)],.06,PE,6,VERT) for e in(-1,1)]
        if B.pres: B.tube([(x,-4.9,HZ+5.3),(x,-4.9,5.3)],.015,PE,4,SOMBRE);B.tour((x,-4.9,4.9),[(0,0),(.45,.1),(.12,.4),(0,.42)],PE,12,BL_);B.tube([(x,6.35,HZ+5.),(x,6.35,5.3)],.015,PE,4,SOMBRE);B.tour((x,6.35,4.9),[(0,0),(.45,.1),(.12,.4),(0,.42)],PE,12,BL_)
    for s in(-1,1): bx(B,SOL,-8,8,s*HL-.12,s*HL+.12,HZ+.0,HZ+.42,PE,"yYz",VERT)
    B.loin or [B.barre((-8,a,HZ+h+.2),(8,a,HZ+h+.2),(0,0,1),.08,.14,PE,VERT) for a,h in arc_(HL,HF,8 if B.pres else 4)[1:-1]]
    if B.pres: n=round(16/.5);[B.face(R((0,s*(HL+.13),0),(-s,0,0),(0,0,1)),[(-8+16*j/n,HZ-.3+(.0 if j%2 else .1)),(-8+16*(j+1)/n,HZ-.3+(.0 if j%2 else .1)),(-8+16*(j+1)/n,HZ+.02),(-8+16*j/n,HZ+.02)],PE,(CREME,VERT)[j%2]) for s in(-1,1) for j in range(n)]
def pignon(B):
    """the glazed end of the train shed, open below"""
    A=arc_(HL,HF,16 if B.pres else 8);z=HZ+.1;bx(B,SOL,-.16,.16,-HL,HL,HZ-.2,HZ+.25,PE,"xXzZ",VERT,True)
    for (a,h),(b_,k) in zip(A,A[1:]):
        [quad(B,[(s*.02,a,z),(s*.02,b_,z),(s*.02,b_,HZ+k),(s*.02,a,HZ+h)],(s,0,0),VE,bute=s>0) for s in(-1,1)];B.barre((0,a,HZ+h+.2),(0,b_,HZ+k+.2),(1,0,0),.34,.34,PE,VERT);B.loin or B.barre((0,b_,z),(0,b_,HZ+k),(1,0,0),.07,.09,PE,VERT)
    B.loin or [B.barre((0,-w,HZ+h),(0,w,HZ+h),(0,0,1),.08,.08,PE,VERT) for h,w in((1.9,14.6),(3.8,11.2),(5.4,6.6))]
    for s in(-1,1): r=R((s*.1,0,HZ+2.7),(0,s,0),(0,0,1));horloge(B,r,0,0,3.);B.boite(r,-5.2,5.2,-2.6,-1.75,0,.08,PE,"xXyYZ",VERT);sn(B,r,'gare',0,-2.17,6.,.76,.1)
    for s in(-1,1): y=s*HL;B.tour((0,y,0),[(.4,0),(.4,.55),(.24,.7),(.2,4.7),(.38,5.1),(.38,HZ)],PE,12 if B.pres else 7,VERT);B.bloc(SOL,-.28,.28,y-.28,y+.28,0,HZ,"xXyY")
# ---------- le passage souterrain ----------
def tunnel(B):
    """origin: middle of the passage at the level of the ground; x along the tracks, y north"""
    U0=PG.BAT_T;y0,y1=U0['y0'],U0['y1'];zf,zc=-2.9,-.3;w=1.7;ES=U0['esc']
    dalle_poly(B,rc(-w-.3,w+.3,y0-.3,y1+.3),zf,.45,(),CA,BB,2.2);dalle_poly(B,rc(-w-.3,w+.3,y0-.3,y1+.3),zc+.24,.24,(),BB,BLC,2.4)
    TR=[(c-1.1,c+1.1) for c in ES];TW=[(y1-b_,y1-a,zf,zc-.02) for a,b_ in TR];TW=[(max(.0,a),b_,c,d) for a,b_,c,d in TW]
    for p,q,O in(((-w,y1),(-w,y0),TW),((w,y0),(w,y1),[]),((-w-.2,y0),(w+.2,y0),[]),((w+.2,y1),(-w-.2,y1),[])):       # inside faces look in: thick walls seen from both sides
        mur6(B,q,p,zf-.1,zc,.22,FA,BB,trous=[(math.dist(p,q)-o[1],math.dist(p,q)-o[0],o[2],o[3]) for o in O][::-1])
    for c in ES:
        marches(B,(-w-.25,c,zf),(-1,0),6.2,-zf+1.2,2.2,DL,FA,True)
        for s in(-1,1): p,q=((-w-6.6,c+s*1.1),(-w-.2,c+s*1.1));p,q=(p,q) if s>0 else (q,p);mur6(B,p,q,zf-.1,.95,.2,FA,BB,trous=[]);garde(B,[(-w-.4,c+s*1.02,zf),(-w-6.4,c+s*1.02,1.2)],.92,VERT,plinthe=False) if s>0 else None
        r=repere((-w-6.5,c-1.1),(-w-6.5,c+1.1))[0];B.lampes.append((-w-3.2,c,.4,(1.9,1.8,1.5),7.,False));B.boite(SOL,-w-6.6,-w-6.4,c-1.1,c+1.1,zf,.95,FA,"xX")
    L=y1-y0
    for j,y in enumerate(np.arange(y0+1.6,y1-.6,3.2)): bx(B,SOL,-.5,.5,y-.09,y+.09,zc-.09,zc-.02,PE,"xXyYz",BL_);B.lampes.append((0,y,zc-.35,(2.3,2.2,1.9),6.5,False));bx(B,SOL,-w+.0,w,y+1.55,y+1.65,zc-.12,zc,PE,"yYz",VERT) if B.pres else None
    r=R((w,0,0),(0,1,0),(0,0,1));r=R((w-.0,0,0),(0,-1,0) if 0 else (0,1,0),(0,0,1));r=R((w-.23,0,0),(0,-1,0),(0,0,1)) if 0 else R((w,0,0),(0,1,0),(0,0,1))
    rf=R((w,0,0),(0,1,0),(0,0,1),(-1,0,0))
    for j,y in enumerate(np.arange(y0+3.,y1-2,4.3)):
        k='p%d'%(j%6) if j%3 else 'reseau';a,b_,cw,ch=CG[k];h=1.45;l=h*cw/ch;u0,v0,u1,v1=a/1024,b_/1024,(a+cw)/1024,(b_+ch)/1024;x=w-.02;B.loin or B.tri(SM,np.array([(x,y+l/2,zf+.75),(x,y-l/2,zf+.75),(x,y-l/2,zf+.75+h),(x,y+l/2,zf+.75+h)]),(-1,0,0),np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]),0,[(0,1,2),(0,2,3)])
    if B.pres: [banc(B,w-.35,y,zf,-90,1.6) for y in(y0+7.,y1-13.)]
    B.dedans.append((-w-6.5,y0,w,y1,zf-.1,zc+.1))
def pontrail(B):
    """the plate that carries the true track over the underpass; its top is the ground that was there"""
    dalle_poly(B,rc(-5.6,5.6,-3.4,3.4),0,.2,(),BT,BB,2.4)
# ---------- la passerelle ----------
def passerelle(B):
    """origin: the ground at the middle; deck at 7.2 m, y north"""
    PA=PG.PASS;y0,y1,z=PA['y0'],PA['y1'],7.2;w=1.6;B.tablier(-w,y0,w,y1,z,LM,.16,VERT);ST_=PA['esc'];BLO=[(y-.85,y+.85) for y in ST_]
    n=round((y1-y0)/3.4);Y=np.linspace(y0,y1,n+1)
    for s in(-1,1):
        for j,(a,b_) in enumerate(zip(Y,Y[1:])):
            ouv=s<0 and any(a<o[1] and b_>o[0] for o in BLO) or s>0 and a<PA['sud']+.8 and b_>PA['sud']-.8;B.tube([(s*w,a,z),(s*w,a,z+2.65)],.055,PE,6,VERT);k=(j*3+(s>0))%5
            if ouv:
                o=next((o for o in BLO if a<o[1] and b_>o[0]),(PA['sud']-.8,PA['sud']+.8));[c<d and garde(B,[(s*w,c,z),(s*w,d,z)],1.05,VERT,plinthe=False) for c,d in((a,o[0]),(o[1],b_)) if d-c>.12]
            elif k<2: bx(B,SOL,s*w-.04,s*w+.04,a,b_,z+.05,z+1.15,PT[('vert','creme')[k]],"xXyYZz",0,True)
            else: garde(B,[(s*w,a,z),(s*w,b_,z)],1.1,VERT,plinthe=False);k==2 and (feuille(B,[(s*w,a,z+.1),(s*w,b_,z+.1),(s*w,b_,z+1.05),(s*w,a,z+1.05)],(s,0,0),VE,0,False))
            B.loin or B.tube([(s*w,a,z-.05 if j%2 else z-.75),(s*w,b_,z-.75 if j%2 else z-.05)],.05,PE,5,VERT)
        bx(B,SOL,s*w-.08,s*w+.08,y0,y1,z+2.6,z+2.75,PE,"xXyYzZ",VERT);bx(B,SOL,s*w-.09,s*w+.09,y0,y1,z-.9,z-.72,PE,"xXyYzZ",VERT)
    A=arc_(w+.35,.6,6)
    for i,((a,h),(b_,k)) in enumerate(zip(A,A[1:])): feuille(B,[(a,y0-.2,z+2.75+h),(b_,y0-.2,z+2.75+k),(b_,y1+.2,z+2.75+k),(a,y1+.2,z+2.75+h)],(-(k-h),0,b_-a),VE if i in(2,3) else PE,CREME,True)
    [garde(B,[(-w,y,z),(w,y,z)],1.05,VERT,plinthe=False) for y in(y0,y1)]
    for y in PA['pieds']:
        [(B.tube([(s*1.35,y,-.4),(s*1.35,y,z-.7)],.14,PE,10,VERT),B.bloc(SOL,s*1.35-.15,s*1.35+.15,y-.15,y+.15,-.3,z-.7,"xXyY"),bx(B,SOL,s*1.35-.35,s*1.35+.35,y-.35,y+.35,-.4,1.75 if PA['sud']+4<y else .35,BB,"xXyYZ",0,True)) for s in(-1,1)];B.loin or [B.tube([(-1.35,y,1.9),(1.35,y,z-1.)],.04,PE,5,VERT),B.tube([(1.35,y,1.9),(-1.35,y,z-1.)],.04,PE,5,VERT)]
    for y in ST_: B.escalier((-w-8.7,y,1.2),(1,0),8.7,6.0,1.5,VERT,SOMBRE,marche=.19)
    B.escalier((w+10.2,PA['sud'],0),(-1,0),10.2,7.2,1.5,VERT,SOMBRE,marche=.19);[(B.tube([(s,y,1.2 if s<0 else 0),(s,y,4.1)],.07,PE,6,VERT)) for y in ST_ for s in(-w-4.4,)]
    if B.pres: [plaque(B,R((s*(w+.06),y,z+1.75),(0,s,0),(0,0,1)),'gare',0,0,3.,VERT,-.04) for s,y in((-1,-3.2),(1,-9.))];[B.lampes.append((0,y,z+2.4,(1.6,1.5,1.2),7.,False)) for y in np.arange(y0+3,y1,8.)]
# ---------- le poste d'aiguillage ----------
def poste(B):
    P=BAT['poste']['P'];Z=BAT['poste']['Z'];dalle_poly(B,P,0,.9,(),MS,BB,2.6);dalle_poly(B,P,Z[1],.24,(),PQ_,BLC,2.6);z=Z[1];zt=Z[2]-.3
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);O=[(1.,2.3,1.1,2.4),(L-2.22,L-.78,0,2.4)] if i==0 else [(.4,1.84,0,2.4) if 0 else (L-1.84,L-.4,0,2.4),(2.,3.4,1.1,2.4)] if i==2 else [(1.6,2.8,1.2,2.4)];r=mur6(B,p,q,0,z-.24,.28,BR,BLC,trous=sorted(O));[fen(B,r,o,VERT,i==2,.28,i,None,1) for o in O if o[2]>.5];B.boite(r,0,L,z-.3,z+.1,0,.12,BLC,"xXyYZ")
        n=3 if i%2==0 else 2;w=L/n;O=[(j*w+.12,(j+1)*w-.12,z+.95,zt-.25) for j in range(n)]
        if i==2: O[0]=(2.12,3.32,z,z+2.3);O[1]=(3.62,5.85,z+.95,zt-.25)
        r=mur6(B,p,q,z,zt,.16,PT['vert'],PT['creme'],trous=O);[fen(B,r,o,BL_,(j+i)%3==0,.16,j,None,2) for j,o in enumerate(O) if o[2]>z+.5]
    dalle_poly(B,rc(-5.2,5.2,-3.1,2.62),Z[2],.3,(),TO_,BLC,2.6);[garde_c(B,p,q,Z[2],VERT,'fer') for p,q in(((-5.1,-3.),(5.1,-3.)),((5.1,-3.),(5.1,2.54)),((5.1,2.54),(-3.9,2.54)),((-5.1,2.54),(-5.1,-3.)))]
    # outside stairs : ground to cabin, cabin to roof
    B.escalier((8.3,3.35,0),(-1,0),5.7,z,1.2,VERT,SOMBRE,marche=.19);B.tablier(1.,2.4,2.65,3.95,z,LM,.12,SOMBRE);garde(B,[(2.6,3.95,z),(1.2,3.95,z)],1.05,VERT,plinthe=False);B.escalier((1.2,3.35,z),(-1,0),5.1,Z[2]-z,1.2,VERT,SOMBRE,marche=.2);B.tablier(-5.1,2.62,-3.9,3.95,Z[2],LM,.12,SOMBRE);garde(B,[(-3.9,3.95,Z[2]),(-5.1,3.95,Z[2]),(-5.1,2.62,Z[2])],1.05,VERT,plinthe=False);[B.tube([(x,3.9,0),(x,3.9,h)],.05,PE,6,VERT) for x,h in((2.6,z),(1.25,z),(-3.95,Z[2]),(-5.05,Z[2]))]
    r=repere(P[0],P[1])[0];plaque(B,r,'poste',4.5,z+.45,2.2,VERT,.02)
    if B.pres:
        for i in range(9): x=-3.2+i*.32;B.tube([(x,-1.3,z+.3),(x,-1.5+.14*(i%3),z+1.5)],.022,PE,6,(ROUGE,BLEU,JAUNE,VERT)[i%4]);
        bx(B,SOL,-3.5,-.3,-1.55,-1.05,z,z+.35,PE,"xXyYZ",SOMBRE,True);bureau(B,2.6,-1.2,z,180,VERT);meuble(B,-3.6,1.95 if 0 else 1.9,z,0,0,1.2,1.7,4);meuble(B,-1.6,-1.8,0,180,0,2.4,2.,5);cartons(B,-3.4,-1.2,0,20,0);[B.lampes.append((x,0,h,(1.8,1.6,1.2),6.,False)) for x in(-2.2,2.2) for h in(3.,zt-.3)]
    B.dedans.append((-4.5,-2.4,4.5,2.4,-.1,zt))
# ---------- la rotonde ----------
def rotonde(B):
    R0,R1=PG.R0,PG.R1;n=5;a0,a1=PG.A0,PG.A1;da=(a1-a0)/n;pt=lambda r_,a:(r_*math.cos(math.radians(a)),r_*math.sin(math.radians(a)));H0,H1=7.2,5.8
    for k in range(n):
        a,b_=a0+k*da,a0+(k+1)*da;m=(a+b_)/2;A,B_,C_,D_=pt(R0,a),pt(R1,a),pt(R1,b_),pt(R0,b_);dalle_poly(B,[A,B_,C_,D_],0,.6,(),MS,BB,3.2)
        # back wall : brick, one great window or a door
        L=math.dist(B_,C_);O=[(.9,3.1,1.2,4.6),(L/2-1.4,L/2+1.4,1.2,4.8),(L-3.1,L-.9,1.2,4.6)]
        if k in(1,4): O[1]=(L/2-.72,L/2+.72,0,2.4)
        r=mur6(B,B_,C_,-.6,H1,.35,BR,BLC,trous=O);[fen(B,r,o,VERT,(j+k)%4==0,.35,j,None,2) for j,o in enumerate(O) if o[2]>.5];[B.boite(r,x-.28,x+.28,-.6,H1,0,.2,BR,"xXZ") for x in(.0,L/2-2.1,L/2+2.1)];B.boite(r,-.1,L+.1,H1-.3,H1+.35,-.1,.3,BLC,"xXyYzZ");sale2(B,r,L,0,H1,k,O)
        # front : posts and a lintel, folding doors in three colours, one shut
        L0=math.dist(D_,A);r=mur6(B,D_,A,3.9+.6,H0,.3,BR,BLC,trous=[]);[B.boite(r,x0,x1,0,4.5,-.3,.0,BLC,"xXzZ") for x0,x1 in((0,.42),(L0-.42,L0))];[B.bloc(r,x0,x1,0,4.5,-.3,0) for x0,x1 in((0,.42),(L0-.42,L0))];B.boite(r,0,L0,4.4,4.75,-.35,.1,PE,"xXyYzZ",VERT);sn(B,r,'q%d'%(k+1) if k<4 else 'atelier',L0/2,5.75,1.1 if k<4 else 2.6,None,.02);c=PT[('vert','bleu','orange','vert','bleu')[k]]
        for s in(-1,1):
            if k==3 and s<0: B.boite(r,.42,L0/2,.05,4.4,-.2,-.12,c,"xXyYzZ");B.bloc(r,.42,L0/2,0,4.4,-.2,-.12);continue
            h=r.a(.44 if s<0 else L0-.44,0,.02).ry(math.radians(s*(-1)*(-(98+k*5)) if s<0 else -(100-k*4)));u=(0,2.4) if s<0 else (-2.4,0);h=r.a(.44,0,.02).ry(math.radians(-(95+k*4))) if s<0 else r.a(L0-.44,0,.02).ry(math.radians(95+k*3));B.boite(h,*u,.05,4.35,-.04,.04,c,"xXyYzZ");B.bloc(h,*u,.05,4.35,-.04,.04);B.pres and [B.boite(h,u[0]+.1,u[1]-.1,y,y+.12,.04,.07,PE,"yYZ",SOMBRE) for y in(.5,2.2,3.9)]
        # roof : slope to the back, a glass strip
        P3=lambda r_,a_,z:(*pt(r_,a_),z);g=lambda f:H0+.25+(H1+.35-H0-.25)*f;S_=[0,.36,.62,1.]
        for f0,f1,v in((S_[0],S_[1],0),(S_[1],S_[2],1),(S_[2],S_[3],0)): q0,q1=R0-.4+(R1+.5-R0+.4)*f0,R0-.4+(R1+.5-R0+.4)*f1;feuille(B,[P3(q0,a,g(f0)),P3(q1,a,g(f1)),P3(q1,b_,g(f1)),P3(q0,b_,g(f0))],(0,0,1),VE if v else MT,0,True,VE if v else W_)
        for a_ in([a,b_] if k==n-1 else [a]):       # radial frame between two stalls
            B.barre(P3(R0,a_,g(0)-.25),P3(R1,a_,g(1)-.2),(0,0,1),.24,.4,PE,VERT);[(B.tube([P3(q,a_,0),P3(q,a_,g((q-R0)/(R1-R0))-.3)],.13,PE,9,VERT),B.bloc(SOL,pt(q,a_)[0]-.15,pt(q,a_)[0]+.15,pt(q,a_)[1]-.15,pt(q,a_)[1]+.15,0,5.5,"xXyY")) for q in(17.6,22.4)] if a_ not in(a0,a1) else None
        o=sols(0,0,0,m);[bx(B,o,8.6,R1-3.,s*.755-.035,s*.755+.035,.0,.14,PE,"xXyYZ",GRIS,True) for s in(-1,1)];bx(B,o,8.6,R0,-1.5,1.5,-.5,.03,BT,"xXyYZ",0,True)
        if B.pres:
            B.lampes.append((*pt(19,m),5.2,(2.2,2.,1.6),12.,False));x,y=pt(R1-1.2,a+4.5);[(bureau,meuble,cartons,meuble,bureau)[k](B,x,y,0,m-90,VERT) if k!=3 else meuble(B,x,y,0,m-90,0,1.8,2.,5)];x,y=pt(20.,a+2.6);bx(B,sols(x,y,0,a+90),-.7,.7,-.35,.35,0,.9,PE,"xXyYZ",(ROUGE,BLEU,JAUNE,ORANGE,VERT)[k],True);x,y=pt(16.5,b_-3.);bx(B,sols(x,y,0,b_),-.8,.8,-.5,.5,0,1.1,WC,"xXyYZ",0,True)
    for a_,s in((a0,1),(a1,-1)):      # end walls
        p,q=pt(R0,a_),pt(R1,a_);p,q=(p,q) if s>0 else (q,p);L=R1-R0;O=[(2.5,4.9,1.2,4.2),(9.,11.4,1.2,4.2)] if s>0 else [(2.5,4.9,1.2,4.2),(8.,9.44,0,2.4)];r=mur6(B,p,q,-.6,H1,.35,BR,BLC,trous=O);[fen(B,r,o,VERT,j==1,.35,j,None,2) for j,o in enumerate(O) if o[2]>.5];r2,_=repere(p,q);e=(H1,H0+.1) if s<0 else (H0+.1,H1);quad(B,[r.p(0,H1,0),r.p(L,H1,0),r.p(L,e[1],0),r.p(0,e[0],0)],r.z,BR,bute=True);quad(B,[r.p(0,H1,-.3),r.p(L,H1,-.3),r.p(L,e[1],-.3),r.p(0,e[0],-.3)],-r.z,BLC);B.loin or plaque(B,r,'rotonde',7.,5.,3.4,VERT)
    p,q=pt(R0,a0),pt(R1,a0);r=repere(p,q)[0];o=r.p(14.4,0,1.25);d=-r.x;B.escalier(tuple(o),(d[0],d[1]),10.4,H0-.5,1.2,VERT,SOMBRE,marche=.19);t_=[r.p(x_,H0-.5+.26,y_) for x_,y_ in((4.05,1.9),(4.05,-.2),(2.6,-.2),(2.6,1.9))];quad(B,[tuple(v) for v in t_],(0,0,1),LM,bute=True);quad(B,[tuple(v-V3(0,0,.1)) for v in t_],(0,0,-1),PE,SOMBRE);garde(B,[tuple(t_[0]),tuple(t_[3]),tuple(r.p(2.6,H0-.24,.1))],1.05,VERT,plinthe=False)
    B.dedans.append((-R1,-6.,R1*.5,R1,-.1,5.6))
# ---------- le depot de colis ----------
def depot(B):
    X,Y=18.,5.3;Q=rc(-X,X,-Y,Y);H=5.2;dalle_poly(B,Q,0,1.4,(),MS,BB,3.);dalle_poly(B,rc(-X,X,Y,Y+2.1),0,1.4,(),DL,BB,3.);x_=lambda c:c
    DO=[-14.6,-2.,10.4]
    for i,(p,q) in enumerate(zip(Q,Q[1:]+Q[:1])):
        r,L=repere(p,q);O=[(x+X-.62,x+X+.62,1.1,2.5) for x in(-15.,-11.,-6.,8.,12.)]+[(X+3-.72,X+3+.72,0,2.4)] if i==0 else [(X-x-1.4,X-x+1.4,0,3.) for x in DO]+[(X-x-.62,X-x+.62,1.1,2.4) for x in(-8.3,4.2,16.)] if i==2 else [(Y+1.5-.72,Y+1.5+.72,0,2.4),(2.,3.6,1.2,2.6)] if i==1 else [(Y+1.-.72,Y+1.+.72,0,2.4),(8.4,9.8,1.2,2.6)];r=mur6(B,p,q,0,H,.3,(CR['jaune'],BR)[i%2],BLC,trous=sorted(O));[fen(B,r,o,BL_,j%3==0,.3,j,None,1) for j,o in enumerate(O) if o[2]>.5];B.boite(r,0,L,-1.4,.9 if 0 else 0,-.05,.05,BB,"YZ");B.boite(r,0,L,3.3,3.5,0,.08,BR if i%2==0 else BLC,"yYZ");sale2(B,r,L,0,H,i+2,sorted(O))
        [B.boite(r,x-.22,x+.22,0,H,0,.14,BR,"xXZ") for x in((.22,6.2,12.2,18.,23.4,29.6,L-.22) if i%2==0 else ())]
        if i==2:
            for j,x in enumerate(DO): u=X-x;B.boite(r,u-1.55,u-1.4,0,3.15,-.1,.1,PE,"xXyYZ",BLEU);B.boite(r,u+1.4,u+1.55,0,3.15,-.1,.1,PE,"xXyYZ",BLEU);B.boite(r,u+1.6,u+4.3,.05,3.05,.1,.17,PT['bleu'],"xXyYZ");B.boite(r,u-1.8,u+4.5,3.08,3.2,.05,.2,PE,"xXyYzZ",SOMBRE)
            plaque(B,r,'colis',X-4.2+.0,4.1,3.6,BLEU,.05)
        if i in(1,3): pignon_=[r.p(0,H,0),r.p(L,H,0),r.p(L/2,H+2.3,0)];quad(B,pignon_,r.z,BR,bute=True);quad(B,[v-r.z*.3 for v in pignon_],-r.z,BLC);horloge(B,r,L/2,H+.9,1.1) if i==1 else plaque(B,r,'colis',L/2,H+.7,2.4,BLEU)
    for s in(-1,1):       # tin roof with two glass strips, long eave over the dock
        ye=Y+(2.6 if s>0 else .5);m=2.3/5.3;z=lambda y:H+2.42-m*y if y<=Y else H+.12-(y-Y)*.12
        for y0,y1,v in((0,1.6,0),(1.6,3.1,1),(3.1,Y,0),(Y,ye,0)): feuille(B,[(-X-.4,s*y0,z(y0)),(X+.4,s*y0,z(y0)),(X+.4,s*y1,z(y1)),(-X-.4,s*y1,z(y1))],(0,s*.4,1),VE if v else MT,0,True,VE if v else W_)
    for x in np.arange(-15,15.1,6.): B.loin or [B.barre((x,s*5.1,H+.1),(x,0,H+2.3),(0,0,1),.14,.2,W_) for s in(-1,1)];B.loin or B.barre((x,-5.1,H),(x,5.1,H),(0,0,1),.16,.22,W_);B.loin or B.barre((x,Y,3.7),(x,Y+2.3,H-.25),(0,0,1),.12,.14,PE,VERT)
    # office upstairs at the east end
    zo=3.0;dalle_poly(B,rc(11.6,X-.3,-Y+.3,Y-.3-1.3),zo,.2,(),PQ_,BLC,2.4);mur_m(B,(11.6,Y-1.6),(11.6,-Y+.3),0,zo-.2,BLC,[(3.6,5.2,0,2.3)],.14,3,lint=False);garde(B,[(11.65,-Y+1.75,zo),(11.65,Y-1.7,zo),(16.2,Y-1.7,zo)],1.05,VERT,plinthe=False);B.escalier((12.2,Y-.95,0),(1,0),4.4,zo,1.1,VERT,SOMBRE,marche=.2) if 0 else B.escalier((6.4,-Y+1.05,0),(1,0),5.2,zo,1.2,VERT,SOMBRE,marche=.2)
    if B.pres:
        for x,y,a in((-14.,-2.6,90),(-10.6,-2.6,90),(-7.2,-2.6,90),(-3.2,-2.4,90)): meuble(B,x-.21,y,0,90,0,3.6,2.3,5,1,.42);meuble(B,x+.21,y,0,-90,0,3.6,2.3,5,1,.42)
        [cartons(B,x,y,0,a,0) for x,y,a in((-9.,3.,10),(-4.8,3.7,60),(4.8,2.8,30),(14.,1.,80),(14.5,-3.4,10))];comptoir(B,-.6 if 0 else 1.8,-1.4,0,90,VERT);bx(B,sols(6.,.4,0,0),-3.2,3.2,-.45,.45,.62,.74,PE,"xXyYzZ",SOMBRE,True);[bx(B,sols(6.+u,.4+w,.74,u*9),-.3,.3,-.22,.22,0,.36,WC,"xXyYZ",0,True) for u,w in((-2.4,0),(-.8,.05),(1.,-.05),(2.5,0))];bureau(B,15.4,-3.6,zo,0,BLEU);meuble(B,17.3,-.4,zo,-90,0,2.4,1.8,4);[B.lampes.append((x,0,H-.3,(2.,1.8,1.4),10.,False)) for x in(-12,-3,6,14)]
    for s,x in((-1,-X),(1,X)): marches(B,(x+s*2.4,Y+1.05,-1.25),(-s,0),2.4,1.25,1.9,DL,BB,True)
    marches(B,(3.,-Y-1.9,-1.1),(0,1),1.9,1.1,2.2,DL,BB,True);marches(B,(X+2.,1.5,-1.1),(-1,0),2.,1.1,2.,DL,BB,True);marches(B,(-X-2.,-1.,-1.1),(1,0),2.,1.1,2.,DL,BB,True);B.dedans.append((-X,-Y,X,Y,-.1,H+1.6))
F={**{'entrepot_gm_'+n:imm(n) for n in ST},**{'entrepot_gm_'+f.__name__:f for f in(hall,tour,travee,pignon,tunnel,pontrail,passerelle,poste,rotonde,depot)}}
for n,x,y,z,a in(('tour',-.5,3.6,0,0),('depot',2.5,-5.2,0,0)): porte1(n,x,y,z,a)
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F)
    for n in N:
        n=n if n in F else 'entrepot_gm_'+n
        try:
            P=Paquet();fab(P,n,F[n],5 if vite else 14);n in BATT and P.assets[n].update(battants=BATT[n][:2]);n in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-1000:],flush=True)
