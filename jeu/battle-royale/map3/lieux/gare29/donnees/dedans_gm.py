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
