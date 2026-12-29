"""bat_cm.py : les maisons de CENT-MARCHES (generateur « maison » : devant au niveau k, derriere au niveau k+1), l'hotel de ville a beffroi, le theatre, le garage, la halle.  py.sh bat_cm.py [vite] [noms]"""
from lib_cm import *
import plan_cm as PC
PV_=PC;BAT=PC.BAT;RDCF={};EP=.26;HE_=PC.HE
_s=open(D+'donnees/bat_vt.py',encoding='utf8').read();exec('BATT={}'+_s.split('BATT={}')[1].split('def garde_c')[0]);_z='def salles('+_s.split('def salles(')[1].split('\nPLUS=')[0]
for a,b_ in(("MU={'appart':","MU={**MUS,'appart':"),("(5.2 if u!='atelier' else 8.)","(4.6 if u in('logis','chambre') else 9.5)"),("u=S['usage'] if k else (","u=S['usage'] if k>=S.get('k1',1) else S['usage0'] if 1 else ("),("u in('appart','hotel') and","u in('logis','chambre','attente') and")): assert _z.count(a)==1,a;_z=_z.replace(a,b_)
_z=_z.replace('T[2]-1.7-m*.6','T[2]-2.7-m*.6').replace('T[2]-1.8-d','T[2]-2.7-d')
exec(_z)
_tap=tapis
def tapis(B,x,y,z,a,t):       # carpets lie square to the room and stay inside it
    P,T=B.piece;all(dans(P,x+u,y+v,EP+.05) and not(T[0]-.3<x+u<T[1]+.3 and T[2]-1.6<y+v<T[3]+.3) for u in(-1.3,0,1.3) for v in(-.9,0,.9)) and _tap(B,x,y,z,0,t)
def cage(B,T,z,zt,k,cote=False):
    """closed stair well: three solid walls, one framed opening per floor; the landing reaches the walls"""
    a,b_,c,d=T[0]-.07,T[1]+.07,T[2]-1.35,T[3]+.14;m=(EN['creme'],EN['ciel'],EN['ocre'],EN['eau'])[k%4];L=b_-a
    for p,q,t in(((a,d),(a,c),[]),((b_,c),(b_,d),[(.12,1.3,z,z+2.35)] if cote else []),((b_,d),(a,d),[])): mur_m(B,p,q,z,zt,EN['blanc'],t,.14,k,m)
    mur_m(B,(a,c),(b_,c),z,zt,EN['blanc'],[] if cote else [(L/2-.75,L/2+.75,z,z+2.35)],.14,k,m);B.pres and B.lampes.append(((a+b_)/2,c+.7,zt-.25,(2.6,2.4,2.),7.,False))
def ouv(c,x,w,z): return {'f':(x-.52,x+.52,z+.92,z+2.5),'b':(x-.58,x+.58,z,z+2.5),'d':(x-.75,x+.75,z,z+2.45),'D':(x-1.15,x+1.15,z,z+2.8),'v':(x-w*.43,x+w*.43,z+.06,z+2.6),'a':(x-.85,x+.85,z+.8,z+2.8),'o':(x-.34,x+.34,z+1.5,z+2.2),'G':(x-w*.42,x+w*.42,z+.7,z+2.75)}.get(c)
def lanterne_(B,r,x,y): bx(B,r,x-.02,x+.02,y+.1,y+.14,0,.3,PE,"xXyYZ",SOMBRE);bx(B,r,x-.09,x+.09,y-.22,y+.06,.2,.38,PE,"xXyYzZ",SOMBRE);bx(B,r,x-.075,x+.075,y-.19,y+.03,.185,.395,PE,"xXzZ",JPALE)
def facade(B,n,S,i,k,p,q,z,zt,mo,mat,rue):
    """one side of one floor; rue: this floor stands on a street here (shops, awnings, signs)"""
    L=math.dist(p,q);w=L/max(1,len(mo));O=[];X=[]
    for j,c in enumerate(mo): x=(j+.5)*w;o=ouv(c,x,w,z);X.append((c,x,o));o and O.append(o)
    r=mur6(B,p,q,z,zt,EP,mat,EN['blanc'] if k%2==0 else EN[S.get('ded','creme')],trous=sorted(O));tv,vo=S['tv'],S['vol'];g0=sum(map(ord,n))+i*3+k*5
    for j,(c,x,o) in enumerate(X):
        g=g0+j
        if o is None:
            if B.loin or w<1.5: continue
            if rue and c=='p': ec(B,r,'af%d'%(g%4),x,z+1.65,1.0,1.5,.02)
            elif c=='t': ec(B,r,'rue%d'%min(3,BAT[n]['k']+(k>0)),x,z+2.5,.62,dz=.02)
            continue
        if c in 'aD': arc(B,r,o[0],o[1],o[3]-min(.85,(o[1]-o[0])/2),o[3],EP,mat,mv=PI_,l=.17,jamb=o[2]);c=='a' and (B.loin or B.boite(r,o[0]-.2,o[1]+.2,o[2]-.12,o[2],0,.14,PI_,"xXyYZ"))
        elif c!='v': baie(B,r,*o,ep=.05,l=.13 if c!='d' else .17,m=PI_,appui=c in 'foG')
        if c=='f': fen(B,r,o,BL_,g%3==0,EP,g,vo if w>1.9 else None);k and g%3==1 and jard(B,r,x,o[2],.95,.2,g)
        elif c=='b': fen(B,r,o,BL_,g%2==0,EP,g,vo if w>2.0 else None);(k==1 and S.get('arc') and i==0) or ferronnerie(B,r,x-.95,x+.95,z,.72,SOMBRE,g%2==1)
        elif c in 'aGo': fen(B,r,o,tv,c=='a' and g%3==0,EP,g,croise=1 if c!='G' else max(2,round((o[1]-o[0])/.8)))
        elif c in 'dD':
            B.pres and (B.boite(r.a(o[0]+.03,0,-.13).ry(math.radians(-80)),0,min(1.1,(o[1]-o[0])*.75),z+.02,z+2.4,-.03,.03,W_ if c=='D' else PE,"xXyYzZ",0 if c=='D' else tv),lanterne_(B,r,o[1]+.42,z+2.25));B.boite(r,o[0]-.2,o[1]+.2,z-.4,z-.005,-.02,.35,PI_,"xXyYZ")
        elif c=='v': vitrine(B,r,o,tv,False,EP,g*3+1)
    sale2(B,r,L,z,zt,g0,sorted(O),rue)
    if rue:
        E_=S['ens'].get((k,i),[]);e=0
        for j,(c,x,o) in enumerate(X):
            if c!='v': continue
            a,b_=o[:2];y=z+2.90;B.loin or B.boite(r,a-.05,b_+.05,y-.24,y+.24,0,.10,W_ if S.get('bois') else PE,"xXyYZ",tv)
            if e<len(E_): f=C_[E_[e]][3]/C_[E_[e]][2];w2=min(.40/f,b_-a);ec(B,r,E_[e],(a+b_)/2,y,w2,w2*f,.112)
            e+=1;not(S.get('arc') and i==0) and (j+i)%2==0 and store(B,r,a,b_,z+2.66,S['st'][(j//2)%len(S['st'])],1.25,j)
    return r,O
def maison(n):
    S=ST[n];b_=BAT[n];Z=b_['Z'];P=[tuple(map(float,p)) for p in b_['P']];nb=len(Z)-1;row=b_['g']=='M';X0,X1,Y0,Y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)
    KR=[k if k=='m' or i not in(len(P)-(2 if S.get('esc')!='x' else 9),1 if S.get('esc','e')=='e' else len(P)-1) else 'w' for i,k in enumerate(S['K'])]      # no slope over the stair well: the wall goes straight up at the back and on the side of the stairs
    def f(B):
        dz=S.get('dz',round(Z[nb]-Z[nb-1]-HE_,2));dz=0 if dz<.2 else dz;zs=Z[nb]-dz;e=S.get('esc','e');xc={'e':X1-EP-1.78,'o':X0+EP+1.78}.get(e,e);ys=S.get('ys',Y1-EP-4.61);T=(xc-1.6,xc+1.6,ys,ys+4.45);sol=S.get('sol',PQ_)
        dalle_poly(B,P,Z[0],1.2+Z[0],(),S.get('sol0',TM_),PI_,2.6)
        if row: r,L=repere(P[0],P[1]);bx(B,r,0,L,-.9,0,0,4.6 if S.get('arc') else 1.9,DL,"xXYZ",0,True)
        elif not S.get('perron'): trottoir(B,P,1.7,-.01)
        for k in range(1,nb): dalle_poly(B,P,Z[k],EP,[T],sol if k%2 else PQ_,EN['blanc'],2.6)
        dalle_poly(B,P,zs,EP,[T],TM_,EN['blanc'],2.6)
        B.piece=(P,T)
        for k in range(nb):
            z=Z[k];z1=Z[k+1] if k<nb-1 else zs;zt=z1-EP;pd=[];mat=S['m'][min(k,len(S['m'])-1)]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                mo=S['mo'][min(k,len(S['mo'])-1)][i];rue=k==0 and (i==0 or not row) or row and k==1 and i==2;cave=row and k==0 and i in(1,2,3);r,O=facade(B,n,S,i,k,p,q,z,zt,mo,PI_ if cave else mat,rue);L=math.dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);pd+=[(p[0]+u[0]*(o[0]+o[1])/2-u[1]*.5,p[1]+u[1]*(o[0]+o[1])/2+u[0]*.5) for o in O if o[2]<z+.3]
                if S['K'][i]=='m' or cave and i==2: B.boite(r,0,L,zt,z1,-.02,0,PI_,"Z");continue
                bandeau(B,r,L,zt,EP+.02,.09 if k<nb-1 else .16);S.get('ch') and chaine(B,r,L,z,zt)
                if not B.loin and i%2==0 and L>6: x=.2 if i%4 else L-.2;B.tube([r.p(x,z,.12),r.p(x,zt+EP,.12)],.05,PE,5,(BRUN,GRIS)[nb%2])
            volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,Z[k+1]-z,1.45,BB);cage(B,T,z,zt,k,S.get('cote'));salles(B,n,k,P,z,zt,T,pd,sum(map(ord,n))%17+k*2+S.get('gr',0),S)
        if dz: [mur_m(B,p,q,zs-EP,Z[nb]-.02,EN['blanc'],[],.14,0,EN['creme']) for a,b2,c,d in((T[0]-.07,T[1]+.07,T[2]-.02,T[3]+.14),) for p,q in(((a,d),(a,c)),((b2,c),(b2,d)),((b2,d),(a,d)),((a,c),(b2,c)))]
        if S.get('ens_h'): i,ky,w,y=S['ens_h'];r,L=repere(P[i],P[(i+1)%len(P)]);enseigne(B,r,ky,L/2,y,w,S['tv'])
        S.get('arc') and arcade(B,P[0],P[1],Z[0],Z[1]);S.get('perron') and perron(B,P,Z[0])
        if dz: toit_v(B,P,zs,dz,KR,[T])
        else: [balustre(B,*(repere(p,q)[0].p(u,0,-.16)[:2] for u in(0.,math.dist(p,q))),zs) for p,q in zip(P,P[1:]+P[:1])]
        if S.get('tour'): beffroi(B,T,Z[nb])
        else: dessus(B,n,Z[nb],dec(P,[-2.3 if dz and k=='s' else -.4 for k in KR]),T,S)
        B.dedans.append((X0,Y0,X1,Y1,-.1,zs-.3))
    return f
def arcade(B,p,q,z,z1):
    """a covered walk in front: stone arches, a terrace with a balustrade above"""
    r,L=repere(p,q);l=2.8;n=max(2,round(L/3.1));w=L/n;m=lambda x,d:tuple(r.p(x,0,d)[:2]);a,b_=m(0,l),m(L,l);O=[(w*i+.42,w*(i+1)-.42,z,z+2.85) for i in range(n)];f=mur6(B,a,b_,z,z1-EP,.44,TA_,TA_,trous=O);[arc(B,f,o[0],o[1],z+1.95,z+2.85,.44,TA_,n=12,mv=PI_,l=.18,jamb=z) for o in O];B.boite(f,0,L,z1-EP,z1,-.02,.14,PI_,"xXyYZ")
    for u,v in((b_,tuple(q)),(tuple(p),a)): g=mur6(B,u,v,z,z1-EP,.44,TA_,TA_,trous=[(.5,l-.5,z,z+2.7)]);arc(B,g,.5,l-.5,z+1.8,z+2.7,.44,TA_,n=10,mv=PI_,l=.14,jamb=z)
    dalle_poly(B,[a,b_,tuple(q),tuple(p)],z1,EP,(),TM_,EN['blanc'],2.6);[balustre(B,u,v,z1) for u,v in((m(.0,l-.16),m(L,l-.16)),(m(L-.16,l-.3),m(L-.16,.1)),(m(.16,.1),m(.16,l-.3)))]
    if B.pres: [B.lampes.append((*m(w*(i+.5),l*.5),z1-.5,(.42,.38,.30),6.,False)) for i in range(0,n,2)]
def perron(B,P,z):
    """16 broad steps (the last of the hundred), stone cheeks with bowls of flowers, a landing as wide as the front"""
    y=P[0][1];marches(B,(0,y-6.5,0),(0,1),4.8,z,10.,PI_,PI_,z0=-.8,h_=.12);bx(B,SOL,-14.,14.,y-1.72,y+.02,-.8,z,PI_,"xXyYZ",0,True)
    for s in(-1,1):
        x0,x1=sorted((s*5.,s*5.9))
        for y0,y1,h in((y-6.8,y-4.3,z*.5),(y-4.3,y-1.72,z+.75)): bx(B,SOL,x0,x1,y0,y1,-.8,h,PI_,"xXyYZ",0,True);B.tour((s*5.45,y0+.55,h),[(.18,0),(.12,.14),(.42,.42),(.42,.5),(0,.5)],PI_,10);B.loin or touffe(B,s*5.45,y0+.55,h+.45,.38,.38,.5,int(y0*3))
        balustre(B,*(((6.,y-1.56),(14.,y-1.56)) if s>0 else ((-14.,y-1.56),(-6.,y-1.56))),z);balustre(B,*(((13.84,y-1.4),(13.84,y)) if s>0 else ((-13.84,y),(-13.84,y-1.4))),z)
def dessus(B,n,z,P,T,S,nmax=3):
    """on the roof: the little house of the stairs (one true door), chimneys, washing, an arbour, a dovecote"""
    h=2.5;a,b_,c,d=T;o=.12;nm='entrepot_cm_'+n
    for p,q,t in(((a-o,c),(b_+o,c),[(1.8,3.1,z,z+2.36)]),((b_+o,c),(b_+o,d+o),[]),((b_+o,d+o),(a-o,d+o),[(1.2,2.2,z+1.2,z+1.9)]),((a-o,d+o),(a-o,c),[])): mur_m(B,p,q,z,z+h+.1,S['m'][-1],t,.14,3,EN['blanc'])
    B.loin or [B.boite(repere((a-o,c),(b_+o,c))[0],*q_,-.12,.03,PE,'xXyYzZ',S['tv']) for q_ in((1.8,1.84,z,z+2.36),(2.83,3.1,z,z+2.36),(1.84,2.83,z+2.11,z+2.36))];B.pres and not B.moyen and nm not in BATT and batt(nm,a-o+1.83,c-.07,z,0)
    toit_v(B,PC.rc(a-.2,b_+.2,c-.14,d+.2),z+h+.12,.6,'ssss',(),TU_,.35,1.6);xs=[p[0] for p in P];ys=[p[1] for p in P];q=random.Random(len(n)*5+int(z));occ=[((a+b_)/2,(c+d)/2-.4,2.9)];K=['cheminee','linge','cheminee','pots'];i=len(n);g=0 if max(xs)-min(xs)>max(ys)-min(ys) else 90
    for e in range(260):
        if len(occ)>nmax: break
        x,y=q.uniform(min(xs),max(xs)),q.uniform(min(ys),max(ys));k=K[i%len(K)];m={'linge':1.8,'treille':1.6}.get(k,.8)
        if not dans(P,x,y,m*.7) or any(math.hypot(x-u,y-v)<w+m+.7 for u,v,w in occ): continue
        occ.append((x,y,m));i+=1;r=sols(x,y,z,g)
        if k=='cheminee': bx(B,r,-.6,.6,-.35,.35,-.3,1.7,S['m'][-1],"xXyY",0,True);bx(B,r,-.68,.68,-.43,.43,1.7,1.82,PI_,"xXyYzZ");B.loin or [B.tour(tuple(r.p(u,0,1.82)),[(.15,0),(.12,.4),(0,.4)],PE,8,ORANGE) for u in(-.3,.3)]
        elif k=='pots': pots(B,x,y,z,i,1.3,g,1.5)
        elif k=='table': parasol(B,x,y,z,g,(ROUGE,JPALE,BLEU)[i%3])
        elif k=='linge': linge(B,r,3.)
        elif k=='treille': treille(B,r,2.6,2.)
        else: bx(B,r,-.7,.7,-.5,.5,.5,1.8,W_,"xXyYzZ",0,True);[bx(B,r,u-.05,u+.05,v-.05,v+.05,0,.5,W_,"xXyY") for u in(-.6,.6) for v in(-.4,.4)];B.pres and [B.boite(R(tuple(r.p(0,-.5,0)),tuple(r.x),(0,0,1)),-.55+j*.4,-.33+j*.4,.8+h_*.5,1.05+h_*.5,0,.012,PE,"Z",SOMBRE) for j in range(3) for h_ in(0,1)];q4=[r.p(-.85,-.7,1.8),r.p(.85,-.7,1.8),r.p(.85,.7,2.15),r.p(-.85,.7,2.15)];quad(B,q4,(0,0,1),TU_,bute=True);quad(B,[tuple(np.array(e_)-(0,0,.04)) for e_ in q4],(0,0,-1),W_)
def parasol(B,x,y,z,a,t):
    if B.pres: tab(B,x,y,z,a,CIELP,1.1,4)
    B.tube([(x,y,z),(x,y,z+2.35)],.03,PE,6,BL_);n=8
    for i in range(n): a0,a1=[2*math.pi*(i+e)/n for e in(0,1)];q=[(x+1.35*math.cos(a0),y+1.35*math.sin(a0),z+1.98),(x+1.35*math.cos(a1),y+1.35*math.sin(a1),z+1.98),(x,y,z+2.45)];c=t if i%2 else BL_;quad(B,q,(0,0,1),'ind_toile',c);B.loin or quad(B,[(u,v,w-.012) for u,v,w in q],(0,0,-1),'ind_toile',c)
def linge(B,r,L=3.,h=2.):
    [B.tube([r.p(s*L/2,0,0),r.p(s*L/2,0,h)],.03,W_,5) for s in(-1,1)]
    if B.loin: return
    B.tube([r.p(-L/2,0,h-.05),r.p(L/2,0,h-.05)],.008,PE,3,BL_)
    for u,w,l,c in((-.46,.2,.9,BL_),(-.23,.13,.6,ROUGE),(-.07,.22,1.05,CIELP),(.18,.12,.55,JPALE),(.32,.14,.8,BL_)): q=[r.p(L*u,0,h-.05-l),r.p(L*(u+w),0,h-.05-l),r.p(L*(u+w),0,h-.05),r.p(L*u,0,h-.05)];quad(B,q,-np.array(r.y),'ind_toile',c);quad(B,[tuple(np.array(e)+np.array(r.y)*.005) for e in q],np.array(r.y),'ind_toile',c)
def treille(B,r,L,P_,h=2.5):
    for u in(-L/2,L/2):
        for v in(-P_/2,P_/2): bx(B,r,u-.06,u+.06,v-.06,v+.06,0,h,W_,"xXyY",0,True)
    [bx(B,r,-L/2-.25,L/2+.25,v-.05,v+.05,h,h+.12,W_,"xXyYzZ") for v in(-P_/2,P_/2)];B.loin or [bx(B,r,u-.03,u+.03,-P_/2-.25,P_/2+.25,h+.12,h+.2,W_,"xXyYz") for u in np.linspace(-L/2,L/2,max(3,round(L/.6)))];n=max(2,round(L/1.1));[touffe(B,*r.p(-L/2+L*(i+.5)/n,(i%2-.5)*P_*.4,h+.12),L/n*.62,P_*.42,.55,i*3+int(L*7)) for i in range(n)]
    B.pres and [B.tour(tuple(r.p(-L/2+L*(i+.5)/7,((i*3)%5-2)*P_*.2,h-.22)),[(0,0),(.10,.12),(.07,.28),(0,.34)],PE,5,(BL_,ROSE,VTENDRE)[i%3]) for i in range(7)]
def dome(B,c,z,R_,h,n=20,m=None,t=0):
    """dome with ribs and a lantern"""
    m=m or EN['blanc'];k=8 if B.pres else 5 if B.moyen else 4;n=n if B.pres else 14 if B.moyen else 10;Q=[(R_*math.cos(math.pi/2*i/k),h*math.sin(math.pi/2*i/k)) for i in range(k)]+[(0.,h)];pt=lambda q,j:(c[0]+q[0]*math.cos(2*math.pi*j/n),c[1]+q[0]*math.sin(2*math.pi*j/n),z+q[1]);B.tour((*c,z),Q,m,n,t);B.tour((*c,z-.25),[(R_+.25,0),(R_+.25,.2),(R_,.25)],PI_,n)
    if B.pres: [B.tube([(c[0]+(a_+.03)*math.cos(t),c[1]+(a_+.03)*math.sin(t),z+b2) for a_,b2 in Q[:-1]],.07,PI_,5) for t in np.arange(0,2*math.pi,math.pi/4)]
    B.tour((*c,z+h-.15),[(.75,0),(.75,.3),(.5,.35),(.5,1.5),(.75,1.55),(.75,1.7),(.35,2.1),(.05,2.5),(.03,3.6),(0,3.6)],PI_,10);B.tour((*c,z+h+3.3),[(0,0),(.16,.16),(0,.32)],PE,8,JAUNE);[B.bute([pt(Q[i],j),pt(Q[i],j+1),pt(Q[i+1],j+1),pt(Q[i+1],j)]) for i in range(k-1) for j in range(n)]
def beffroi(B,T,z):
    """the belfry over the stair well: three more floors, clocks, the bell room with its arches, a white dome"""
    x=(T[0]+T[1])/2;y=(T[2]-1.35+T[3])/2;w=3.35;P=PC.rc(x-w,x+w,y-w,y+w);Z=[z,z+3.4,z+6.8,z+10.2];ys=T[2]
    for k in range(3):
        a,zt=Z[k],Z[k+1]-EP;m=TA_
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            O=[(w-.75,w+.75,a,a+2.45)] if (k,i)==(0,0) else [(w-.4,w+.4,a+.9,a+2.3)] if k==1 else [];r=mur6(B,p,q,a,zt,EP,m,EN['blanc'],trous=O);[baie(B,r,*o,ep=.05,l=.15,m=PI_,appui=o[2]>a) for o in O];bandeau(B,r,2*w,zt,EP+.02,.14);k==1 and vit(B,r,O[0],TAILLE_S,i)
            if k==2: ec(B,r,'horloge',w,a+1.75,2.35,dz=.05);B.loin or B.tube([r.p(w+1.24*math.cos(t),a+1.75+1.24*math.sin(t),.05) for t in np.linspace(0,2*math.pi,25)],.07,PI_,5)
        dalle_poly(B,P,Z[k+1],EP,[T],PQ_ if k<2 else TM_,EN['blanc'],2.6);volees(B,x-.775,x+.775,ys,ys+3.,T[3],a,3.4,1.45,BB);cage(B,T,a,zt,k+1)
    a=Z[3];h=3.4
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])): O=[(.7,2.9,a+.95,a+2.95),(3.8,6.,a+.95,a+2.95)];r=mur6(B,p,q,a,a+h,.4,TA_,EN['blanc'],trous=O);[arc(B,r,o[0],o[1],a+1.95,a+2.95,.4,TA_,mv=PI_,l=.16,jamb=a+.95) for o in O];bandeau(B,r,2*w,a+h,.3,.3)
    garde(B,[(x-.05,T[2],a),(T[0],T[2],a),(T[0],T[3],a)],1.05,JAUNE,plinthe=False);garde(B,[(T[1],T[3],a),(T[1],T[2],a)],1.05,JAUNE,plinthe=False);dalle_poly(B,P,a+h+.3,.3,(),PI_,EN['blanc'],3.);B.barre((x-w+.3,y+.8,a+3.),(x+w-.3,y+.8,a+3.),(0,0,1),.24,.24,W_)
    B.tour((x,y+.8,a+1.9),[(.62,0),(.55,.12),(.38,.55),(.34,.9),(.15,1.05),(0,1.05)],PE,16,OCRE);B.pres and B.tour((x,y+.8,a+1.91),[(0,.9),(.5,.12),(.6,0)],PE,16,BRUN);dome(B,(x,y),a+h+.55,3.05,3.3,20,'ind_peint',FA.T_VERTCL)
def theatre(B):
    """foyer, stalls stepping down to the stage, a balcony over the foyer, a dome; the roof is a terrace round the dome"""
    X0,X1,Y0,Y1=-9.8,9.8,-6.,6.;P=PC.rc(X0,X1,Y0,Y1);h=8.0;tv=BORDEAUX;ys=Y1-EP-4.61;xc=X0+EP+1.78;T=(xc-1.6,xc+1.6,ys,ys+4.45);dalle_poly(B,P,0.,1.2,(),PQ_,PI_,2.6);r,L=repere(P[0],P[1]);bx(B,r,0,L,-.9,0,0,2.,DL,"xXYZ",0,True)
    OU=[[(1.2,2.9,0,2.6),(4.0,5.7,0,2.6),(8.,9.2,1.2,2.7),(11.8,13.,1.2,2.7),(1.4,2.7,4.3,6.6),(4.2,5.5,4.3,6.6),(8.,9.2,4.8,6.6),(11.6,12.8,4.8,6.6),(15.2,16.4,4.8,6.6)],[],[(14.2,15.5,3.4,5.8),(10.4,11.6,4.6,6.4),(6.2,7.4,4.6,6.4)],[(6.6,7.8,4.3,6.4)]]
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        L=math.dist(p,q);O=OU[i];r=mur6(B,p,q,0,3.4,EP,FA.CHAMOIS_B,EN['corail'],trous=sorted(o for o in O if o[3]<3.4));mur6(B,p,q,3.4,h-EP,EP,FA.CHAMOIS_B,EN['corail'],trous=sorted(o for o in O if o[2]>=3.4));soub(B,r,L,0,O);bandeau(B,r,L,3.2,.2,.10);bandeau(B,r,L,h-.3,.32,.24);chaine(B,r,L,0,3.2);chaine(B,r,L,3.4,h-.3)
        for o in O: arc(B,r,o[0],o[1],o[3]-(o[1]-o[0])/2,o[3],EP,FA.CHAMOIS_B,mv=PI_,l=.17,jamb=o[2]);o[2]>.5 and o[2]!=3.4 and vit(B,r,o,dict(CHAM_S,linteau='non'),int(o[0]*3))
        if i==0:
            enseigne(B,r,'theatre',3.5,3.72,4.6,tv);[ec(B,r,'af%d'%k,x,1.75,.95,1.42,.02) for k,x in((0,6.9),(3,10.5))];store(B,r,.8,6.1,3.05,BORDEAUX,1.5,0)
            for x in(.55,3.45,6.3): B.tour(tuple(r.p(x,.0,.22)),[(.26,0),(.26,.2),(.18,.26),(.15,2.9),(.26,3.02),(.26,3.1)],PI_,10)
    dalle_poly(B,PC.rc(X0+EP,-3.,Y0+EP,Y1-EP),3.4,EP,[T],PQ_,EN['blanc'],2.6)
    for z,H_,k in((0,3.4,0),(3.4,4.6,1)): cage(B,T,z,z+H_-EP,k);volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,H_,1.45,BB)
    mur_m(B,(-3.1,Y0+EP),(-3.1,Y1-EP),0,3.4-EP,EN['corail'],[(.1,1.5,0,2.4),(10.,11.4,0,2.4)],.16,1,EN['creme']);garde(B,[(-3.05,Y0+EP+.05,3.4),(-3.05,Y1-EP-.05,3.4)],1.05,JAUNE);bx(B,SOL,-3.02,-2.98,Y0+EP,Y1-EP,3.12,4.,'ind_toile',"xXYZ",ROUGE,True)
    for k in range(5):
        x=-1.3+k*1.2;z=.9-.225*k;z>.05 and bx(B,SOL,x-.60,x+.60,Y0+1.8,Y1-1.8,0,z,PQ_,"xXyYZ",0,True)
        for y in np.arange(-3.9,3.91,.6):
            if abs(y)>.4: bx(B,SOL,x-.25,x+.2,y-.26,y+.26,z+.06,z+.44,'ind_toile',"xXyYZ",ROUGE);bx(B,SOL,x-.33,x-.22,y-.26,y+.26,z+.06,z+.95,'ind_toile',"xXyYZ",ROUGE)
        [B.bloc(SOL,x-.33,x+.2,*c,z,z+.8) for c in((-4.15,-.6),(.6,4.15))]
    bx(B,SOL,5.4,X1-EP,Y0+EP,Y1-EP,0,1.0,PQ_,"xZ",0,True);[bx(B,SOL,4.5,5.4,s*5.-.6,s*5.+.6,0,.5,PQ_,"xyYZ",0,True) for s in(-1,1)]
    mur_m(B,(5.7,Y1-EP),(5.7,Y0+EP),1.,h-EP,EN['creme'],[(.9,10.6,1.,5.8)],.2,2,EN['blanc']);[bx(B,SOL,5.75,5.82,*sorted((s*4.8,s*3.7)),1.02,5.8,'ind_toile',"xXyYz",ROUGE) for s in(-1,1)];r=R((X1-EP-.03,0,0),(0,-1,0),(0,0,1));ec(B,r,'fresque',0,3.0,10.6,3.4,.02)
    [bx(B,SOL,x-.5,x+.5,y-.4,y+.4,1.,1.+h_,PE,"xXyYZ",c,True) for x,y,h_,c in((7.8,-3.6,.9,CIELP),(8.4,3.4,1.3,ORANGE))];piano(B,7.6,-.4,1.,200,0);comptoir(B,-6.2,-3.1,0,90,BORDEAUX,2.4);[canape(B,-3.9,y,3.4,-90,ROUGE) for y in(-3.6,1.6)]
    dalle_poly(B,P,h,EP,[T],TM_,EN['blanc'],2.6);[balustre(B,*(repere(p,q)[0].p(u,0,-.16)[:2] for u in(0,math.dist(p,q))),h) for p,q in zip(P,P[1:]+P[:1])];c=(2.6,0);B.tour((*c,h),[(4.2,0),(4.2,.9),(4.35,.95)],PI_,20 if B.pres else 12)
    for t in np.arange(0,2*math.pi,math.pi/8): r=R((c[0]+4.2*math.cos(t),4.2*math.sin(t),0),(-math.sin(t),math.cos(t),0),(0,0,1));B.bloc(r,-.85,.85,h,h+1.2,-.1,.02);B.pres and B.boite(r,-.4,.4,h+.25,h+.75,-.06,.04,VE,"xXyYZ")
    dome(B,c,h+1.2,4.1,3.2,20,'ind_peint',FA.T_VERTCL);B.dedans.append((X0,Y0,X1,Y1,-.1,h-.3));B.pres and [B.lampes.append((x,0,z,(2.4,2.2,1.8),12.,False)) for x,z in((1.,6.6),(7.2,5.),(-6.,2.8))];dessus(B,'theatre',h,PC.rc(X0+.5,-3.,Y0+.6,Y1-.6),T,dict(m=[FA.CHAMOIS_B],tv=tv),3)
def garage(B):
    """vaulted garage under the terrace: its roof is the street above"""
    X0,X1,Y0,Y1=-8.,8.,-6.,6.;P=PC.rc(X0,X1,Y0,Y1);h=3.4;dalle_poly(B,P,0.,1.2,(),MS,PI_,2.6);O=[(.9,4.5,0,2.75),(5.9,9.5,0,2.75),(11.,12.2,0,2.4),(12.9,15.2,.9,2.5)];r=mur6(B,P[0],P[1],0,h-EP,.5,TA_,EN['blanc'],trous=O);[arc(B,r,o[0],o[1],1.75,2.75,.5,TA_,n=12,mv=PI_,l=.24,jamb=0) for o in O[:2]];[baie(B,r,*o,ep=.05,l=.15,m=PI_) for o in O[2:]];vit(B,r,O[3],TAILLE_S,3);bx(B,r,0,16,-.9,0,0,2.,DL,"XxYZ",0,True)
    [mur6(B,p,q,0,h-EP,.4,TA_,EN['blanc'],trous=[]) for p,q in((P[1],P[2]),(P[2],P[3]),(P[3],P[0]))];dalle_poly(B,P,h,EP,(),DL,EN['blanc'],2.6);bandeau(B,r,16.,h-EP,EP+.02,.2);balustre(B,(X0,Y0+.16),(X1,Y0+.16),h);enseigne(B,r.a(0,0,.3),'garage',5.2,3.62,3.2,FA.T_ROUGE)
    for x in(-2.7,2.7): [bx(B,SOL,x-.25,x+.25,y-.25,y+.25,0,h-EP,PI_,"xXyY",0,True) for y in(-1.6,2.6)];bx(B,SOL,x-.2,x+.2,Y0+.5,Y1-.4,h-.6,h-EP,PI_,"xXz",0,True)
    [bx(B,SOL,x-.12,x+.12,.0,.3,0,2.6,PE,"xXyYZ",BLEU,True) for x in(-6.8,-4.)];[bx(B,SOL,-6.8,-4.,y,y+.3,1.2,1.3,PE,"xXyYzZ",BLEU,True) for y in(-.9,1.)];etabli_(B,5.6,5.1,0,0,0);etabli_(B,3.6,5.1,0,0,0);armoire(B,-1.,5.2,0,0,0);comptoir(B,6.,-1.4,0,-90,ORANGE,2.2)
    [B.tour((6.9,2.+j*.8,k*.22),[(.18,0),(.33,.02),(.33,.2),(.18,.22)],PE,12,NOIR) for j in range(3) for k in range(4-j)];[B.tour((-7.1+i*.62,5.1,0),[(.28,0),(.28,.86),(0,.86)],PE,10,(BLEU,ORANGE,VERT)[i]) for i in range(3)];B.bloc(SOL,-7.4,-5.5,4.8,5.4,0,.86);B.bloc(SOL,6.55,7.25,1.65,3.95,0,.7);f=R((X1-.42,0,0),(0,-1,0),(0,0,1));ec(B,f,'af2',3.4,1.7,.95,1.42,.02);B.dedans.append((X0,Y0,X1,Y1,-.1,h-.3));B.pres and [B.lampes.append((x,0,2.8,(2.6,2.4,2.),10.,False)) for x in(-5.,0,5.)]
def voiture(B,x,y,z,a,t):
    """a small rounded town car, ours"""
    r=sols(x,y,z,a);X=np.array(r.x);Y=np.array(r.y);U3=V3(0,0,1);K=[(-1.76,.36),(-1.80,.68),(-1.62,.86),(-1.05,.92),(.98,.92),(1.62,.80),(1.78,.62),(1.76,.36)];C=[(-1.02,.92),(-.72,1.30),(-.40,1.40),(.28,1.40),(.92,.92)]
    for s in(-1,1): quad(B,[r.p(u,s*.76,v) for u,v in K],Y*s,PE,t);quad(B,[r.p(u,s*(.74 if v<1 else .62),v) for u,v in C],Y*s+U3*.2,VE);[(B.tube([r.p(u,s*.60,.31),r.p(u,s*.80,.31)],.31,PE,14,NOIR,True),B.tube([r.p(u,s*.79,.31),r.p(u,s*.815,.31)],.17,PE,10,BL_,True)) for u in(-1.12,1.12)];B.tube([r.p(1.72,s*.52,.66),r.p(1.80,s*.52,.66)],.11,PE,8,BL_,True);[B.barre(r.p(u,s*.74,.92),r.p(v,s*.62,1.40),(0,0,1),.06,.05,PE,t) for u,v in((-1.02,-.40),(.92,.28),(-.1,-.1))]
    for A,g in((K,0),(C,1)):
        for (u,v),(u2,v2) in zip(A,A[1:]): w1,w2=[(.62 if g and k>1 else .74 if g else .76) for k in(v,v2)];quad(B,[r.p(u,-w1,v),r.p(u2,-w2,v2),r.p(u2,w2,v2),r.p(u,w1,v)],X*(v-v2)+U3*(u2-u),VE if g and abs(v2-v)>.2 else PE,t)
    quad(B,[r.p(-1.76,-.76,.36),r.p(1.76,-.76,.36),r.p(1.76,.76,.36),r.p(-1.76,.76,.36)],(0,0,-1),PE,SOMBRE);[bx(B,r,e-.05,e+.05,-.76,.76,.36,.48,PE,"xXyYzZ",GRIS) for e in(-1.82,1.82)];B.bloc(r,-1.8,1.8,-.78,.78,0,1.36)
def halle(B):
    """flower market hall: iron posts, brackets, a two-step tiled roof, a stone rim"""
    X,Y=11.,5.;bx(B,SOL,-X-.6,X+.6,-Y-.6,Y+.6,-.9,.09,PI_,"xXyY",0,False);dalle_poly(B,PC.rc(-X-.6,X+.6,-Y-.6,Y+.6),.10,.3,(),PV,PV,2.6)
    for x in np.linspace(-X,X,6):
        for y in(-Y,Y): B.tour((x,y,.1),[(.26,0),(.26,.4),(.11,.5),(.09,3.3),(.2,3.45),(.2,3.6)],PE,10,VERT);B.bloc(SOL,x-.14,x+.14,y-.14,y+.14,0,3.6);B.pres and [B.tube([(x,y,2.7),(x+s*.45,y,3.35),(x+s*.95,y,3.6)],.035,PE,5,VERT) for s in(-1,1) if abs(x+s*.95)<X]
        B.barre((x,-Y,3.7),(x,Y,3.7),(0,0,1),.12,.2,PE,VERT);[(B.barre((x,s*Y,3.6),(x,s*1.9,5.15),(0,0,1),.10,.14,PE,VERT),B.barre((x,s*1.9,3.7),(x,s*1.9,6.1),(0,1,0),.10,.10,PE,VERT)) for s in(-1,1)]
    [B.barre((-X,y,3.7),(X,y,3.7),(0,0,1),.12,.24,PE,VERT) for y in(-Y,Y)]
    def pan(q):
        q=[V3(*c) for c in q];q=q if np.cross(q[1]-q[0],q[2]-q[0])[2]>0 else q[::-1];k=6 if B.pres else 1;[quad(B,[tuple(q[0]+(q[1]-q[0])*i/k),tuple(q[0]+(q[1]-q[0])*(i+1)/k),tuple(q[3]+(q[2]-q[3])*(i+1)/k),tuple(q[3]+(q[2]-q[3])*i/k)],(0,0,1),TU_) for i in range(k)];quad(B,[tuple(c-V3(0,0,.1)) for c in q],(0,0,-1),W_);B.bute(q);B.bute([c-V3(0,0,.1) for c in q[::-1]])
    for s in(-1,1): pan([(-X-.8,s*(Y+.8),3.72),(X+.8,s*(Y+.8),3.72),(X+.8,s*1.7,5.35),(-X-.8,s*1.7,5.35)]);pan([(-X-.5,s*2.5,5.95),(X+.5,s*2.5,5.95),(X+.5,0,7.),(-X-.5,0,7.)]);r=repere(*(((-X-.8,-Y-.8),(X+.8,-Y-.8)) if s<0 else ((X+.8,Y+.8),(-X-.8,Y+.8))))[0];B.boite(r,0,2*X+1.6,3.55,3.75,-.02,.03,PE,"xXyYZ",VERT);bx(B,SOL,-X-.2,X+.2,*sorted((s*1.86,s*1.92)),5.3,6.1,VE,"yY");enseigne(B,r,'halle',X+.8,4.06,5.6,VERT)
    for x,y,i in((-8.,-2.2,0),(-4.,-2.2,1),(4.,-2.2,2),(8.,-2.2,3),(-8.,2.4,4),(-4.,2.4,5),(4.,2.4,0),(8.,2.4,1)): etal(B,x,y,.1,0 if y<0 else 180,i)
def etal(B,x,y,z,a,g=0,toile=False):
    """flower stall: a trestle in three steps, buckets of flowers, a striped cloth outdoors"""
    r=sols(x,y,z,a);[bx(B,r,-1.4,1.4,-.75+.5*k,-.25+.5*k,0,.35+.3*k,W_,"xXyYZ",0,True) for k in range(3)]
    for k in range(3):
        for i in range(6 if B.pres else 0): c=(ROUGE,JPALE,BL_,ORANGE,ROSE,CIELP)[(i*2+k+g)%6];p=r.p(-1.18+i*.47,-.5+.5*k,.35+.3*k);B.tour(tuple(p),[(.12,0),(.15,.26),(0,.26)],PE,7,(GRIS,VERT)[g%2]);B.tour((p[0],p[1],p[2]+.24),[(.1,0),(.24,.14),(.2,.30),(.06,.38)],PE,7,c);B.tour((p[0],p[1],p[2]+.18),[(.2,0),(.26,.10),(.1,.16)],HF,6)
        B.moyen and B.boite(r,-1.35,1.35,.35+.3*k,.9+.3*k,-.7+.5*k,-.3+.5*k,PE,"xXyYZ",(ROUGE,JPALE,ROSE)[(k+g)%3]) if 0 else None
    if toile:
        [B.tube([r.p(u,v,0),r.p(u,v,2.15 if v<0 else 2.55)],.03,W_,5) for u in(-1.45,1.45) for v in(-.95,.95)];n=8 if B.pres else 2
        for i in range(n): u0,u1=-1.55+3.1*i/n,-1.55+3.1*(i+1)/n;c=(ROUGE,VERT,BLEU,ORANGE)[g%4] if i%2==0 else BL_;q=[r.p(u0,-1.15,2.12),r.p(u1,-1.15,2.12),r.p(u1,1.,2.6),r.p(u0,1.,2.6)];quad(B,q,(0,0,1),'ind_toile',c);quad(B,[tuple(np.array(k)-(0,0,.01)) for k in q],(0,0,-1),'ind_toile',c);bx(B,r,u0,u1,-1.17,-1.15,1.9,2.13,'ind_toile',"yYzZ",c)
exec(open(D+'donnees/neuf_cm.py',encoding='utf8').read())
_d=dict(vol=VERT,tv=VERT,st=[ROUGE],ens={},K='ssss',usage='logis')
ST=dict(
 banque=dict(_d,m=[PI_,EN['creme'],EN['creme']],vol=GRIS,arc=1,ch=1,K='sssm',esc='o',usage0='banque',usage='coffre',mo=[['vdvD','','',''],['bbbbb','ff','ffvdm',''],['fafaf','ff','fdffm','']],ens={(0,0):['guichets'],(1,2):['coffres']},st=[VERT],ens_h=(0,'banque',4.4,6.66)),
 librairie=dict(_d,m=[EN['ciel']],tv=BLEU,vol=BL_,arc=1,K='smsm',esc='o',usage0='livres',usage='livres',sol0=PQ_,mo=[['vdv','','',''],['bbb','','vdm',''],['fbf','','ffm','']],ens={(0,0):['librairie','librairie'],(1,2):['librairie']},st=[BLEU,ORANGE]),
 boulangerie=dict(_d,m=[EN['ocre'],EN['corail']],tv=BRUN,arc=1,K='smss',esc='o',usage0='boulange',bois=1,mo=[['vdv','','',''],['fbf','','fdm','ff']],ens={(0,0):['boulangerie','boulangerie']},st=[ORANGE]),
 biblio=dict(_d,m=[PI_,EN['blanc'],EN['blanc']],tv=BLEU,vol=None,arc=1,ch=1,usage0='livres',usage='livres',sol0=PQ_,mo=[['vDvv','','',''],['bbbbb','aa','mdafa','aa'],['fafaf','ff','mfff','ff']],ens={(0,0):['guichets','attente']},st=[BLEU],ens_h=(0,'biblio',4.6,6.62)),
 corail=dict(_d,m=[EN['corail']],usage0='mercerie',mo=[['vdv','','','o'],['dfb','ff','mfdf','ff'],['fbf','f','mdff','ff']],ens={(0,0):['mercerie','mercerie']}),
 pension=dict(_d,m=[EN['eau'],EN['blanc'],EN['eau']],tv=BLEU,vol=BLEU,esc='o',usage0='cafe',usage='chambre',mo=[['fvdvf','','',''],['bfbfb','ff','fdfm','ff'],['fffff','ff','ffdm','ff']],ens={(0,0):['pension','caisse']},st=[BLEU,JAUNE],ch=1),
 luthier=dict(_d,m=[EN['creme'],EN['ocre']],tv=BRUN,vol=ROUGE,usage0='luthier',usage='luthier',bois=1,mo=[['vdv','','',''],['fbf','ff','mfdf','ff']],ens={(0,0):['luthier','luthier']},st=[OCRE]),
 horloger=dict(_d,m=[EN['ciel'],EN['creme']],tv=SOMBRE,vol=BLEU,usage0='horloger',mo=[['vdv','','',''],['dbf','ff','mfdf','ff']],ens={(0,0):['horloger','horloger']},st=[BLEU]),
 jaune=dict(_d,m=[EN['ocre'],EN['ocre']],tv=BORDEAUX,vol=BORDEAUX,esc='o',usage0='musique',usage='musique',mo=[['fdvf','','','o'],['aba','ff','fdfm','ff']],ens={(0,0):['musique']},st=[BORDEAUX],ch=1),
 dispensaire=dict(_d,m=[EN['blanc'],EN['ciel']],vol=VTENDRE,esc='o',usage0='docteur',mo=[['fdvf','','','t'],['bffd','ff','fdfm','ff']],ens={(0,0):['docteur']},st=[VERT]),
 atelier=dict(_d,m=[EN['creme'],EN['corail']],esc='o',usage0='peintre',usage='peintre',sol0=PQ_,mo=[['Gdv','GG','fm','f'],['fbf','GG','fm','ff']],ens={(0,0):['atelier']},st=[ORANGE]),
 cafe=dict(_d,m=[EN['corail'],EN['creme'],EN['creme']],tv=BORDEAUX,vol=BORDEAUX,K='sssss',esc='o',usage0='cafe',usage='chambre',mo=[['fvd','vv','d','vdvm','fpo'],['fbf','bb','b','bffm','fff'],['fff','ff','f','fffm','fff']],ens={(0,1):['cafe','cafe'],(0,3):['cafe'],(0,0):['cafe']},st=[BORDEAUX,OCRE]),
 poste=dict(_d,gr=3,m=[EN['ocre'],EN['blanc']],tv=BLEU,vol=BLEU,usage0='poste',mo=[['fpdf','tf','mvDv','vf'],['ffff','ff','mbfb','ff']],ens={(0,2):['poste','guichets'],(0,3):['poste']},st=[BLEU,JAUNE],ch=1),
 bains=dict(_d,m=[EN['ciel'],EN['blanc'],EN['ciel']],tv=BLEU,vol=None,usage0='bains',usage='bains',sol0=CA,sol=CA,mo=[['vdf','fp','mdv','vf'],['fbf','ff','mbf','ff']],ens={(0,0):['bains'],(0,2):['coiffeur'],(0,3):['coiffeur']},st=[CIELP,ROUGE],ch=1),
 gare=dict(_d,cote=1,m=[PI_],tv=BLEU,vol=None,esc='o',dz=0,usage0='attente',ch=1,mo=[['fdv','v','dfm','f']],ens={(0,0):['funi'],(0,1):['funi']},st=[BLEU]),
 mairie=dict(_d,m=[PI_,EN['blanc']],tv=BLEU,vol=None,esc=0.,ys=-1.9,dz=0,perron=1,tour=1,ch=1,usage0='mairie',usage='mairie',sol0=CA,mo=[['aaaDaaa','aa','aaadaaa','aa'],['fbaaabf','aa','fffafff','aa']],ens_h=(0,'mairie',5.6,5.75)))
FB={**{n:maison(n) for n in ST},'theatre':theatre,'garage':garage,'halle':halle}
def fabrique(L_,v=False):
    for n in L_:
        nm='entrepot_cm_'+n
        try: BATT.pop(nm,None);P=Paquet();fab(P,nm,FB[n],4 if v else 14);nm in BATT and P.assets[nm].update(battants=BATT[nm][:1]);nm in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,nm)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
if __name__=='__main__': fabrique([a for a in sys.argv[1:] if a!='vite'] or list(FB),'vite' in sys.argv)
